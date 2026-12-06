# Devirtualized pseudocode — chain driver_140422676

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140422676` |
| seed | `0x4528c09dca75846f` |
| insns_emulated | `3864` |
| expected_insns | `1177` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcb892ccad70af408` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1109 |
| raw mem_writes | 6720 |
| stmts after lifting | 2725 |
| constant-only writes before fold | 1356 |
| constant-only writes after fold  | 1356 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 776 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xcb892ccad70adfc4
   rcx = 0xbc7ec4c8bf544292
   rdx = 0x71d109d9b31e6a26
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcb892ccad70af40a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3104)
    t2 = (v3158 * v3112)
    t3 = (v3426 - v3160)
    t4 = (v3160 + v3084)
    t5 = (v3456 - v3442)
    t6 = (v3463 - v3450)
    t7 = (v3479 + v3471)
    t8 = (v3442 + v3405)
    t9 = (v3491 + v3450)
   t10 = (v3634 * v3636)
   t11 = (v3650 - v3638)
   t12 = (v3638 + v3605)
   t13 = (v3693 - v3666)
   t14 = (v3695 + v3686)
   t15 = (v3703 - v3711)
   t16 = (v3723 + v3715)
   t17 = (v3733 + v3612)
   t18 = (v3735 + v3711)
   t19 = (v3793 * v3636)
   t20 = (v3801 - v3811)
   t21 = (v3811 + v3776)
   t22 = (v3676 - v3823)
   t23 = (v3840 + v3833)
   t24 = (v3848 - v3856)
   t25 = (v3868 + v3860)
   t26 = (v3823 + v3612)
   t27 = (v3878 + v3856)
   t28 = (v3940 * v3809)
   t29 = (v3921 + v3948)
   t30 = (v3954 - v3961)
   t31 = (v3977 + v3969)
   t32 = (v3987 - v3948)
   t33 = (v3995 - v4003)
   t34 = (v3961 + v3489)
   t35 = (v4015 + v4003)
   t36 = (v4414 * v4410)
   t37 = (v4412 * v4431)
   t38 = (v4455 + v4433)
   t39 = (v4457 + v4437)
   t40 = (v4612 ^ v4608)
   t41 = (v4614 * v4608)
   t42 = (v4625 >> 0x3c)
   t43 = (v4651 >> 0x20)
   t44 = zext<?>(v4662)
   t45 = (v4655 >> (zext<64>(extract<7:0>(v4627)) & 0x3f))
   t46 = (v4665 ^ v4621)
   t47 = (v4672 * v4608)
   t48 = (v4685 ^ v4683)
   t49 = (v4689 * v4683)
   t50 = (v4700 >> 0x3c)
   t51 = (v4709 >> 0x20)
   t52 = zext<?>(v4720)
   t53 = (v4713 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
   t54 = (v4723 ^ v4696)
   t55 = (v4730 * v4683)
   t56 = (v4679 ^ v4737)
   t57 = (v4748 ^ v4741)
   t58 = (v4772 ^ v4770)
   t59 = (v4774 * v4770)
   t60 = (v4785 >> 0x3c)
   t61 = (v4794 >> 0x20)
   t62 = zext<?>(v4805)
   t63 = (v4798 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t64 = (v4808 ^ v4781)
   t65 = (v4815 * v4770)
   t66 = (v4822 ^ v4737)
   t67 = (v4833 ^ v4826)
   t68 = (v4913 + v4905)
   t69 = (v4929 | v4842)
   t70 = concat(extract<63:8>(v4923), ((v4936 == 1) ? 0x1 : 0x0))
   t71 = (v4687 ^ v4940)
   t72 = (v4944 * v4940)
   t73 = (v4955 >> 0x3c)
   t74 = (v4964 >> 0x20)
   t75 = zext<?>(v4975)
   t76 = (v4968 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
   t77 = (v4978 ^ v4951)
   t78 = (v4985 * v4940)
   t79 = concat(0x0, (0x1 & ((v4936 == 1) ? 0x1 : 0x0)))
   t80 = (v4992 ^ v4737)
   t81 = (v5010 ^ v5003)
   t82 = concat(0x0, ((v5024 == 1) ? 0x1 : 0x0))
   t83 = (v5043 ^ v5041)
   t84 = (v5045 * v5041)
   t85 = (v5056 >> 0x3c)
   t86 = (v5065 >> 0x20)
   t87 = zext<?>(v5076)
   t88 = (v5069 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
   t89 = zext<?>(v5087)
   t90 = zext<?>(v5090)
   t91 = (v5079 ^ v5052)
   t92 = (v5109 * v5041)
   t93 = (v5116 ^ v4737)
   t94 = (v5120 + v4905)
   t95 = (v5127 - v4927)
   t96 = (v5154 + v5146)
   t97 = (v5156 * v5091)
   t98 = (v5164 + v4927)
   t99 = (v5198 - v5179)
  t100 = (v5273 + v5200)
  t101 = (v4905 + v5650)
  t102 = (v5668 - v4927)
  t103 = (v5676 - v5164)
  t104 = (v5700 + v5692)
  t105 = (v5710 + v3208)
  t106 = (v5720 + v5179)
  t107 = (v5736 + v5748)
  t108 = (v5843 - v5803)
  t109 = (v5866 * v5845)
  t110 = (v5899 | v4887)
  t111 = (v6693 + v6675)
  t112 = (v6685 - v6693)
  t113 = (v6705 - v6693)
  t114 = (v6697 * v6715)
  t115 = (v6695 + v6717)
  t116 = (v6707 - v6717)
  t117 = (v6783 - v6785)
  t118 = (v6795 * v6787)
  t119 = (v6801 - v6785)
  t120 = (v6785 + v6797)
  t121 = (v6803 + v6821)
  t122 = (v6839 - v6797)
  t123 = (v6787 - v6797)
  t124 = (v6847 * v6715)
  t125 = (v6811 + v6863)
  t126 = (v6877 - v6863)
  t127 = (v6945 | v6947)
  t128 = (v6947 + v5569)
  t129 = (v6956 - v6949)
  t130 = (v6968 - v6947)
  t131 = (v7001 - v7003)
  t132 = (v6958 & v7036)
  t133 = (v6947 >> 0x28)
  t134 = zext<?>(v7070)
  t135 = zext<?>(v7086)
  t136 = (v6960 & v7036)
  t137 = zext<?>(v7110)
  t138 = (v7111 << 0x28)
  t139 = (v7119 | v7095)
  t140 = (v7133 - v7126)
  t141 = (v7147 | v6867)
  t142 = (v7170 * v7135)
  t143 = (v7177 + v7126)
  t144 = zext<?>(v7202)
  t145 = concat(extract<63:8>(v7240), (extract<7:0>(v3104) ^ 0x1))
  t146 = concat(extract<63:8>(v7054), 0x0)
  t147 = concat(extract<63:8>(v7143), 0x64)
  t148 = zext<?>(v7261)
  t149 = concat(extract<63:8>(v7264), (v7260 & 0x64))
  t150 = (v7275 - v7273)
  t151 = (v7303 | v4835)
  t152 = (v7305 | v4750)
  t153 = concat(0xcbfdd45602e63e, ((v7317 == 0) ? 0x1 : 0x0))
  t154 = concat(0xcbfdd45602e63e, (((v7317 == 0) ? 0x1 : 0x0) & (v7260 & 0x64)))
  t155 = zext<?>(v7353)
  t156 = zext<?>(v7356)
  t157 = (v7364 * v7277)
  t158 = (v7371 + v7273)
  t159 = (v6775 - v7394)
  t160 = (v7396 + v6821)
  t161 = (v7404 * v6867)
  t162 = (v7416 - v7394)
  t163 = (v7394 + v7412)
  t164 = (v7418 - v7412)
  t165 = (v7465 - v7467)
  t166 = (v7513 * v7200)
  t167 = (v7262 | v6867)
  t168 = (v7526 * v7200)
  t169 = (v7539 * v7533)
  t170 = (v7541 + v7515)
  t171 = (v7200 * v7537)
  t172 = (v7553 + v3549)
  t173 = (v7533 * v7511)
  t174 = (v7565 + v7557)
  t175 = (v7589 - v7323)
  t176 = (v7610 * v7591)
  t177 = zext<?>(v7629)
  t178 = zext<?>(v7632)
  t179 = zext<?>(v7640)
  t180 = zext<?>(v7651)
  t181 = zext<?>(v7656)
  t182 = zext<?>(v7664)
  t183 = zext<?>(v7673)
  t184 = zext<?>(v7676)
  t185 = zext<?>(v7685)
  t186 = (v7693 >> 0x15)
  t187 = (v7702 >> 0x14)
  t188 = zext<?>(v7711)
  t189 = concat(0x0, ((v7728 == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((~(v7745) & ~(v7749)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7753)
  t192 = zext<?>(v7762)
  t193 = zext<?>(v7774)
  t194 = zext<?>(v7779)
  t195 = zext<?>(v7788)
  t196 = (v7789 << 0x15)
  t197 = (v7686 | v7799)
  t198 = zext<?>(v7815)
  t199 = zext<?>(v7823)
  t200 = (v7831 >> 0x2a)
  t201 = (v7840 >> 0x29)
  t202 = zext<?>(v7849)
  t203 = concat(0x0, ((v7869 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7873)
  t205 = zext<?>(v7876)
  t206 = concat(0x0, ((v7893 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7901)
  t208 = concat(0x0, (((~(v7918) & ~(v7922)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7943)
  t210 = zext<?>(v7952)
  t211 = concat(0x0, ((v7973 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7977)
  t213 = (v7806 & v7986)
  t214 = zext<?>(v7995)
  t215 = zext<?>(v7998)
  t216 = zext<?>(v8006)
  t217 = zext<?>(v8016)
  t218 = zext<?>(v8023)
  t219 = zext<?>(v8031)
  t220 = zext<?>(v8040)
  t221 = zext<?>(v8049)
  t222 = (v8041 << 0x2a)
  t223 = (v7988 | v8064)
  t224 = (v8078 >> 0x3f)
  t225 = (v7627 >> 0x3e)
  t226 = zext<?>(v8094)
  t227 = concat(0x1c74, ((v8106 == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, (((v7869 == 1) ? 0x1 : 0x0) & v7769))
  t229 = concat(0x0, (((v7893 == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & v7769)))
  t230 = concat(extract<63:8>(v8080), ((v8133 == 1) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v8080), (((v8133 == 1) ? 0x1 : 0x0) & (((v7893 == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & v7769))))
  t232 = concat(extract<63:8>(v8080), ((((v8133 == 1) ? 0x1 : 0x0) & (((v7893 == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & v7769))) | ((v8106 == 1) ? 0x1 : 0x0)))
  t233 = concat(extract<63:8>(v8080), (((((v8133 == 1) ? 0x1 : 0x0) & (((v7893 == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & v7769))) | ((v8106 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8094)))
  t234 = concat(0x0, (((v7973 == 1) ? 0x1 : 0x0) & (((~(v7745) & ~(v7749)) == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, ((((~(v7918) & ~(v7922)) == 1) ? 0x1 : 0x0) | (((v7973 == 1) ? 0x1 : 0x0) & (((~(v7745) & ~(v7749)) == 1) ? 0x1 : 0x0))))
  t236 = zext<?>(v8172)
  t237 = zext<?>(v8180)
  t238 = concat(0x1c74, ((v8194 == 1) ? 0x1 : 0x0))
  t239 = concat(0x1c74, (((v8194 == 1) ? 0x1 : 0x0) & ((((~(v7918) & ~(v7922)) == 1) ? 0x1 : 0x0) | (((v7973 == 1) ? 0x1 : 0x0) & (((~(v7745) & ~(v7749)) == 1) ? 0x1 : 0x0)))))
  t240 = concat(extract<63:8>(v8345), (((~(v8207) & ~(v8211)) == 1) ? 0x1 : 0x0))
  t241 = concat(extract<63:8>(v8345), ((((~(v8207) & ~(v8211)) == 1) ? 0x1 : 0x0) | (((v8194 == 1) ? 0x1 : 0x0) & ((((~(v7918) & ~(v7922)) == 1) ? 0x1 : 0x0) | (((v7973 == 1) ? 0x1 : 0x0) & (((~(v7745) & ~(v7749)) == 1) ? 0x1 : 0x0))))))
  t242 = concat(extract<63:8>(v8345), (((((~(v8207) & ~(v8211)) == 1) ? 0x1 : 0x0) | (((v8194 == 1) ? 0x1 : 0x0) & ((((~(v7918) & ~(v7922)) == 1) ? 0x1 : 0x0) | (((v7973 == 1) ? 0x1 : 0x0) & (((~(v7745) & ~(v7749)) == 1) ? 0x1 : 0x0))))) ^ (((((v8133 == 1) ? 0x1 : 0x0) & (((v7893 == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & v7769))) | ((v8106 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8094))))
  t243 = zext<?>(v8386)
  t244 = (v8387 << 0x3f)
  t245 = ((extract<0:0>((v8071 >> 0x3f)) == 0) ? v8071 : (v8071 & (v8071 - 0x8000000000000000)))
  t246 = (v8397 | v8389)
  t247 = (v8399 - v8406)
  t248 = (v8408 - v8416)
  t249 = (v8418 * v5901)
  t250 = (v8430 - v8416)
  t251 = (v8416 + v8406)
  t252 = (v8440 + v8426)
  t253 = (v8432 - v8426)
  t254 = (v8711 * v8719)
  t255 = (v8727 * v8719)
  t256 = (v8739 + v8735)
  t257 = (v8761 + v8753)
  t258 = (v8753 - v8771)
  t259 = (v8783 + v8775)
  t260 = (v8785 * v5091)
  t261 = (v8775 - v8793)
  t262 = (v8807 + v8805)
  t263 = (v8721 + v8670)
  t264 = (v8829 + v8771)
  t265 = (v8837 + v8793)
  t266 = (v8861 + v8853)
  t267 = (v8863 + v8215)
  t268 = (v9047 * v9045)
  t269 = (v9053 >> 0x20)
  t270 = (v9062 >> 0x3c)
  t271 = (v9055 >> (zext<64>(extract<7:0>(v9064)) & 0x3f))
  t272 = (v9071 ^ v9049)
  t273 = (v9078 * v9045)
  t274 = (v9085 ^ v8961)
  t275 = (v9109 * v9089)
  t276 = (v9115 ^ v8961)
  t277 = (v9117 ^ v9111)
  t278 = (v9089 * v9043)
  t279 = (v9135 - v9131)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2403)
  t344 = extract<55:48>(v2403)
  t345 = extract<47:40>(v2403)
  t346 = extract<39:32>(v2403)
  t347 = extract<31:24>(v2403)
  t348 = extract<23:16>(v2403)
  t349 = extract<15:8>(v2403)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v3091)
  t365 = extract<55:48>(v3091)
  t366 = extract<47:40>(v3091)
  t367 = extract<39:32>(v3091)
  t368 = extract<31:24>(v3091)
  t369 = extract<23:16>(v3091)
  t370 = extract<15:8>(v3091)
  t371 = (extract<31:0>(v3091) >> 0x1f)
  t372 = extract<63:56>(v3105)
  t373 = extract<55:48>(v3105)
  t374 = extract<47:40>(v3105)
  t375 = extract<39:32>(v3105)
  t376 = extract<31:24>(v3104)
  t377 = extract<23:16>(v3104)
  t378 = extract<15:8>(v3104)
  t379 = extract<63:56>(v3221)
  t380 = extract<55:48>(v3221)
  t381 = extract<47:40>(v3221)
  t382 = extract<39:32>(v3221)
  t383 = extract<31:24>(v3221)
  t384 = extract<23:16>(v3221)
  t385 = extract<15:8>(v3221)
  t386 = extract<63:56>(v3234)
  t387 = extract<55:48>(v3234)
  t388 = extract<47:40>(v3234)
  t389 = extract<39:32>(v3234)
  t390 = extract<31:24>(v3234)
  t391 = extract<23:16>(v3234)
  t392 = extract<15:8>(v3234)
  t393 = extract<63:56>(v3260)
  t394 = extract<55:48>(v3260)
  t395 = extract<47:40>(v3260)
  t396 = extract<39:32>(v3260)
  t397 = extract<31:24>(v3260)
  t398 = extract<23:16>(v3260)
  t399 = extract<15:8>(v3260)
  t400 = extract<63:56>(v3273)
  t401 = extract<55:48>(v3273)
  t402 = extract<47:40>(v3273)
  t403 = extract<39:32>(v3273)
  t404 = extract<31:24>(v3273)
  t405 = extract<23:16>(v3273)
  t406 = extract<15:8>(v3273)
  t407 = extract<63:56>(v3299)
  t408 = extract<55:48>(v3299)
  t409 = extract<47:40>(v3299)
  t410 = extract<39:32>(v3299)
  t411 = extract<31:24>(v3299)
  t412 = extract<23:16>(v3299)
  t413 = extract<15:8>(v3299)
  t414 = extract<63:56>(v3325)
  t415 = extract<55:48>(v3325)
  t416 = extract<47:40>(v3325)
  t417 = extract<39:32>(v3325)
  t418 = extract<31:24>(v3325)
  t419 = extract<23:16>(v3325)
  t420 = extract<15:8>(v3325)
  t421 = extract<63:56>(v3338)
  t422 = extract<55:48>(v3338)
  t423 = extract<47:40>(v3338)
  t424 = extract<39:32>(v3338)
  t425 = extract<31:24>(v3338)
  t426 = extract<23:16>(v3338)
  t427 = extract<15:8>(v3338)
  t428 = extract<63:56>(v3351)
  t429 = extract<55:48>(v3351)
  t430 = extract<47:40>(v3351)
  t431 = extract<39:32>(v3351)
  t432 = extract<31:24>(v3351)
  t433 = extract<23:16>(v3351)
  t434 = extract<15:8>(v3351)
  t435 = extract<63:56>(v3364)
  t436 = extract<55:48>(v3364)
  t437 = extract<47:40>(v3364)
  t438 = extract<39:32>(v3364)
  t439 = extract<31:24>(v3364)
  t440 = extract<23:16>(v3364)
  t441 = extract<15:8>(v3364)
  t442 = extract<63:56>(v3377)
  t443 = extract<55:48>(v3377)
  t444 = extract<47:40>(v3377)
  t445 = extract<39:32>(v3377)
  t446 = extract<31:24>(v3377)
  t447 = extract<23:16>(v3377)
  t448 = extract<15:8>(v3377)
  t449 = extract<63:56>(v3755)
  t450 = extract<55:48>(v3755)
  t451 = extract<47:40>(v3755)
  t452 = extract<39:32>(v3755)
  t453 = extract<31:24>(v3755)
  t454 = extract<23:16>(v3755)
  t455 = extract<15:8>(v3755)
  t456 = extract<63:56>(v3900)
  t457 = extract<55:48>(v3900)
  t458 = extract<47:40>(v3900)
  t459 = extract<39:32>(v3900)
  t460 = extract<31:24>(v3900)
  t461 = extract<23:16>(v3900)
  t462 = extract<15:8>(v3900)
  t463 = extract<63:56>(v4035)
  t464 = extract<55:48>(v4035)
  t465 = extract<47:40>(v4035)
  t466 = extract<39:32>(v4035)
  t467 = extract<31:24>(v4035)
  t468 = extract<23:16>(v4035)
  t469 = extract<15:8>(v4035)
  t470 = extract<63:56>(v4416)
  t471 = extract<55:48>(v4416)
  t472 = extract<47:40>(v4416)
  t473 = extract<39:32>(v4416)
  t474 = extract<31:24>(v4416)
  t475 = extract<23:16>(v4416)
  t476 = extract<15:8>(v4416)
  t477 = extract<31:0>(v4627)
  t478 = extract<31:0>(v4702)
  t479 = extract<63:56>(v4750)
  t480 = extract<55:48>(v4750)
  t481 = extract<47:40>(v4750)
  t482 = extract<39:32>(v4750)
  t483 = extract<31:24>(v4750)
  t484 = extract<23:16>(v4750)
  t485 = extract<15:8>(v4750)
  t486 = extract<31:0>(v4787)
  t487 = extract<63:56>(v4835)
  t488 = extract<55:48>(v4835)
  t489 = extract<47:40>(v4835)
  t490 = extract<39:32>(v4835)
  t491 = extract<31:24>(v4835)
  t492 = extract<23:16>(v4835)
  t493 = extract<15:8>(v4835)
  t494 = extract<31:0>(v4957)
  t495 = extract<63:56>(v5019)
  t496 = extract<55:48>(v5019)
  t497 = extract<47:40>(v5019)
  t498 = extract<39:32>(v5019)
  t499 = extract<31:24>(v5019)
  t500 = extract<23:16>(v5019)
  t501 = extract<15:8>(v5019)
  t502 = extract<31:0>(v5058)
  t503 = (0x1 & ((v4936 == 1) ? 0x1 : 0x0))
  t504 = zext<?>(v5086)
  t505 = (extract<31:0>(v5039) & v5087)
  t506 = extract<63:56>(v5091)
  t507 = extract<55:48>(v5091)
  t508 = extract<47:40>(v5091)
  t509 = extract<39:32>(v5091)
  t510 = extract<31:24>(v5090)
  t511 = extract<23:16>(v5090)
  t512 = extract<15:8>(v5090)
  t513 = extract<63:56>(v4927)
  t514 = extract<55:48>(v4927)
  t515 = extract<47:40>(v4927)
  t516 = extract<39:32>(v4927)
  t517 = extract<31:24>(v4927)
  t518 = extract<23:16>(v4927)
  t519 = extract<15:8>(v4927)
  t520 = extract<63:56>(v5164)
  t521 = extract<55:48>(v5164)
  t522 = extract<47:40>(v5164)
  t523 = extract<39:32>(v5164)
  t524 = extract<31:24>(v5164)
  t525 = extract<23:16>(v5164)
  t526 = extract<15:8>(v5164)
  t527 = extract<63:56>(v5179)
  t528 = extract<55:48>(v5179)
  t529 = extract<47:40>(v5179)
  t530 = extract<39:32>(v5179)
  t531 = extract<31:24>(v5179)
  t532 = extract<23:16>(v5179)
  t533 = extract<15:8>(v5179)
  t534 = extract<63:56>(v5758)
  t535 = extract<55:48>(v5758)
  t536 = extract<47:40>(v5758)
  t537 = extract<39:32>(v5758)
  t538 = extract<31:24>(v5758)
  t539 = extract<23:16>(v5758)
  t540 = extract<15:8>(v5758)
  t541 = extract<63:56>(v5845)
  t542 = extract<55:48>(v5845)
  t543 = extract<47:40>(v5845)
  t544 = extract<39:32>(v5845)
  t545 = extract<31:24>(v5845)
  t546 = extract<23:16>(v5845)
  t547 = extract<15:8>(v5845)
  t548 = extract<63:56>(v5866)
  t549 = extract<55:48>(v5866)
  t550 = extract<47:40>(v5866)
  t551 = extract<39:32>(v5866)
  t552 = extract<63:56>(v5884)
  t553 = extract<55:48>(v5884)
  t554 = extract<47:40>(v5884)
  t555 = extract<39:32>(v5884)
  t556 = extract<31:24>(v5884)
  t557 = extract<23:16>(v5884)
  t558 = extract<15:8>(v5884)
  t559 = extract<63:56>(v5901)
  t560 = extract<55:48>(v5901)
  t561 = extract<47:40>(v5901)
  t562 = extract<39:32>(v5901)
  t563 = extract<31:24>(v5901)
  t564 = extract<23:16>(v5901)
  t565 = extract<15:8>(v5901)
  t566 = extract<63:56>(v6754)
  t567 = extract<55:48>(v6754)
  t568 = extract<47:40>(v6754)
  t569 = extract<39:32>(v6754)
  t570 = extract<31:24>(v6754)
  t571 = extract<23:16>(v6754)
  t572 = extract<15:8>(v6754)
  t573 = extract<63:56>(v6891)
  t574 = extract<55:48>(v6891)
  t575 = extract<47:40>(v6891)
  t576 = extract<39:32>(v6891)
  t577 = extract<31:24>(v6891)
  t578 = extract<23:16>(v6891)
  t579 = extract<15:8>(v6891)
  t580 = extract<63:56>(v6982)
  t581 = extract<55:48>(v6982)
  t582 = extract<47:40>(v6982)
  t583 = extract<39:32>(v6982)
  t584 = extract<31:24>(v6982)
  t585 = extract<23:16>(v6982)
  t586 = extract<15:8>(v6982)
  t587 = extract<63:56>(v7017)
  t588 = extract<55:48>(v7017)
  t589 = extract<47:40>(v7017)
  t590 = extract<39:32>(v7017)
  t591 = extract<31:24>(v7017)
  t592 = extract<23:16>(v7017)
  t593 = extract<15:8>(v7017)
  t594 = (0x5f5fb6 | extract<31:0>(v7054))
  t595 = (v7047 - v7040)
  t596 = ((0x5f5fb6 + extract<31:0>(v7054)) + zext<?>(v7080))
  t597 = (v7047 - v7095)
  t598 = (v7086 - (v7070 + zext<?>(v7104)))
  t599 = extract<63:56>(v7181)
  t600 = extract<55:48>(v7181)
  t601 = extract<47:40>(v7181)
  t602 = extract<39:32>(v7181)
  t603 = extract<31:24>(v7181)
  t604 = extract<23:16>(v7181)
  t605 = extract<15:8>(v7181)
  t606 = (extract<31:0>(v7200) * 0x2d7ba7)
  t607 = (extract<7:0>(v3104) ^ 0x1)
  t608 = zext<?>(v7260)
  t609 = (((v7317 == 0) ? 0x1 : 0x0) & (v7260 & 0x64))
  t610 = zext<?>(v7352)
  t611 = (v7353 & 0x1)
  t612 = extract<63:56>(v7375)
  t613 = extract<55:48>(v7375)
  t614 = extract<47:40>(v7375)
  t615 = extract<39:32>(v7375)
  t616 = extract<31:24>(v7375)
  t617 = extract<23:16>(v7375)
  t618 = extract<15:8>(v7375)
  t619 = extract<63:56>(v7446)
  t620 = extract<55:48>(v7446)
  t621 = extract<47:40>(v7446)
  t622 = extract<39:32>(v7446)
  t623 = extract<31:24>(v7446)
  t624 = extract<23:16>(v7446)
  t625 = extract<15:8>(v7446)
  t626 = extract<63:56>(v7492)
  t627 = extract<55:48>(v7492)
  t628 = extract<47:40>(v7492)
  t629 = extract<39:32>(v7492)
  t630 = extract<31:24>(v7492)
  t631 = extract<23:16>(v7492)
  t632 = extract<15:8>(v7492)
  t633 = extract<63:56>(v7591)
  t634 = extract<55:48>(v7591)
  t635 = extract<47:40>(v7591)
  t636 = extract<39:32>(v7591)
  t637 = extract<31:24>(v7591)
  t638 = extract<23:16>(v7591)
  t639 = extract<15:8>(v7591)
  t640 = extract<63:56>(v7612)
  t641 = extract<55:48>(v7612)
  t642 = extract<47:40>(v7612)
  t643 = extract<39:32>(v7612)
  t644 = extract<31:24>(v7612)
  t645 = extract<23:16>(v7612)
  t646 = extract<15:8>(v7612)
  t647 = extract<31:0>(v7627)
  t648 = (v7629 & 0xe6a26)
  t649 = (v7632 + v7632)
  t650 = extract<31:0>((v7627 + v7649))
  t651 = (v7651 & 0x1fffff)
  t652 = -(v7640)
  t653 = extract<31:0>((v7627 + v7665))
  t654 = (v7673 + 0x1e6a26)
  t655 = (v7676 & 0x1fffff)
  t656 = (extract<31:0>(v7704) & 0x1d9b31)
  t657 = (v7656 - 0x1e6a26)
  t658 = (v7685 - v7656)
  t659 = (extract<31:0>(v7695) + extract<31:0>(v7734))
  t660 = extract<31:0>(v7734)
  t661 = extract<31:0>((v7754 + v7772))
  t662 = (v7774 - v7711)
  t663 = (v7779 - extract<31:0>(v7751))
  t664 = (v7774 & 0x1fffff)
  t665 = (v7788 & 0x1fffff)
  t666 = (extract<31:0>(v7842) & 0x18e884)
  t667 = (v7753 & 0x1fffff)
  t668 = extract<31:0>(v7871)
  t669 = (v7873 & v7762)
  t670 = (v7815 - 0xecd98)
  t671 = (v7876 | extract<31:0>(v7899))
  t672 = (v7823 - v7815)
  t673 = (v7711 + extract<31:0>(v7751))
  t674 = -(v7943)
  t675 = (v7952 & 0x1fffff)
  t676 = (v7901 + extract<31:0>(v7833))
  t677 = extract<31:0>(v7975)
  t678 = (v7995 & extract<31:0>(v7751))
  t679 = (v7998 | extract<31:0>(v7924))
  t680 = extract<31:0>((v7978 + v8014))
  t681 = (v8016 & 0x1fffff)
  t682 = (v8016 - v7849)
  t683 = (v8031 - v8006)
  t684 = (0x1fffff & v8040)
  t685 = extract<31:24>(v8049)
  t686 = extract<23:16>(v8049)
  t687 = extract<15:8>(v8049)
  t688 = (extract<31:0>(v8087) ^ extract<31:0>(v8080))
  t689 = (v8023 - 0x1c7442)
  t690 = (v7977 & 0x1fffff)
  t691 = (v8006 | v7849)
  t692 = -(v8172)
  t693 = (v8180 & 0x1fffff)
  t694 = (v8049 - v8023)
  t695 = extract<63:56>(v8215)
  t696 = extract<55:48>(v8215)
  t697 = extract<47:40>(v8215)
  t698 = extract<39:32>(v8215)
  t699 = extract<31:24>(v8215)
  t700 = extract<23:16>(v8215)
  t701 = extract<15:8>(v8215)
  t702 = extract<63:56>(v8228)
  t703 = extract<55:48>(v8228)
  t704 = extract<47:40>(v8228)
  t705 = extract<39:32>(v8228)
  t706 = extract<31:24>(v8228)
  t707 = extract<23:16>(v8228)
  t708 = extract<15:8>(v8228)
  t709 = extract<63:56>(v8241)
  t710 = extract<55:48>(v8241)
  t711 = extract<47:40>(v8241)
  t712 = extract<39:32>(v8241)
  t713 = extract<31:24>(v8241)
  t714 = extract<23:16>(v8241)
  t715 = extract<15:8>(v8241)
  t716 = extract<63:56>(v8267)
  t717 = extract<55:48>(v8267)
  t718 = extract<47:40>(v8267)
  t719 = extract<39:32>(v8267)
  t720 = extract<31:24>(v8267)
  t721 = extract<23:16>(v8267)
  t722 = extract<15:8>(v8267)
  t723 = extract<63:56>(v8280)
  t724 = extract<55:48>(v8280)
  t725 = extract<47:40>(v8280)
  t726 = extract<39:32>(v8280)
  t727 = extract<31:24>(v8280)
  t728 = extract<23:16>(v8280)
  t729 = extract<15:8>(v8280)
  t730 = extract<63:56>(v8293)
  t731 = extract<55:48>(v8293)
  t732 = extract<47:40>(v8293)
  t733 = extract<39:32>(v8293)
  t734 = extract<31:24>(v8293)
  t735 = extract<23:16>(v8293)
  t736 = extract<15:8>(v8293)
  t737 = extract<63:56>(v8319)
  t738 = extract<55:48>(v8319)
  t739 = extract<47:40>(v8319)
  t740 = extract<39:32>(v8319)
  t741 = extract<31:24>(v8319)
  t742 = extract<23:16>(v8319)
  t743 = extract<15:8>(v8319)
  t744 = extract<63:56>(v8332)
  t745 = extract<55:48>(v8332)
  t746 = extract<47:40>(v8332)
  t747 = extract<39:32>(v8332)
  t748 = extract<31:24>(v8332)
  t749 = extract<23:16>(v8332)
  t750 = extract<15:8>(v8332)
  t751 = extract<63:56>(v8345)
  t752 = extract<55:48>(v8345)
  t753 = extract<47:40>(v8345)
  t754 = extract<39:32>(v8345)
  t755 = extract<31:24>(v8345)
  t756 = extract<23:16>(v8345)
  t757 = extract<15:8>(v8345)
  t758 = extract<63:56>(v7581)
  t759 = extract<55:48>(v7581)
  t760 = extract<47:40>(v7581)
  t761 = extract<39:32>(v7581)
  t762 = extract<31:24>(v7581)
  t763 = extract<23:16>(v7581)
  t764 = extract<15:8>(v7581)
  t765 = (((((~(v8207) & ~(v8211)) == 1) ? 0x1 : 0x0) | (((v8194 == 1) ? 0x1 : 0x0) & ((((~(v7918) & ~(v7922)) == 1) ? 0x1 : 0x0) | (((v7973 == 1) ? 0x1 : 0x0) & (((~(v7745) & ~(v7749)) == 1) ? 0x1 : 0x0))))) ^ (((((v8133 == 1) ? 0x1 : 0x0) & (((v7893 == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & v7769))) | ((v8106 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8094)))
  t766 = zext<?>(v8385)
  t767 = extract<63:56>(v8470)
  t768 = extract<55:48>(v8470)
  t769 = extract<47:40>(v8470)
  t770 = extract<39:32>(v8470)
  t771 = extract<31:24>(v8470)
  t772 = extract<23:16>(v8470)
  t773 = extract<15:8>(v8470)
  t774 = extract<63:56>(v8917)
  t775 = extract<55:48>(v8917)
  t776 = extract<47:40>(v8917)
  t777 = extract<39:32>(v8917)
  t778 = extract<31:24>(v8917)
  t779 = extract<23:16>(v8917)
  t780 = extract<15:8>(v8917)
  t781 = extract<63:56>(v8925)
  t782 = extract<55:48>(v8925)
  t783 = extract<47:40>(v8925)
  t784 = extract<39:32>(v8925)
  t785 = extract<31:24>(v8925)
  t786 = extract<23:16>(v8925)
  t787 = extract<15:8>(v8925)
  t788 = extract<63:56>(v8957)
  t789 = extract<55:48>(v8957)
  t790 = extract<47:40>(v8957)
  t791 = extract<39:32>(v8957)
  t792 = extract<31:24>(v8957)
  t793 = extract<23:16>(v8957)
  t794 = extract<15:8>(v8957)
  t795 = extract<63:56>(v8955)
  t796 = extract<55:48>(v8955)
  t797 = extract<47:40>(v8955)
  t798 = extract<39:32>(v8955)
  t799 = extract<31:24>(v8955)
  t800 = extract<23:16>(v8955)
  t801 = extract<15:8>(v8955)
  t802 = extract<63:56>(v9041)
  t803 = extract<55:48>(v9041)
  t804 = extract<47:40>(v9041)
  t805 = extract<39:32>(v9041)
  t806 = extract<31:24>(v9041)
  t807 = extract<23:16>(v9041)
  t808 = extract<15:8>(v9041)
  t809 = extract<7:0>(v9137)
  t810 = (0x2 * extract<7:0>(v9137))
  t811 = (0x3 * extract<7:0>(v9137))
  t812 = (0x4 * extract<7:0>(v9137))
  t813 = (0x5 * extract<7:0>(v9137))
  t814 = (0x6 * extract<7:0>(v9137))
  t815 = (0x7 * extract<7:0>(v9137))
  t816 = (0x8 * extract<7:0>(v9137))
  t817 = (0x9 * extract<7:0>(v9137))
  t818 = (0xa * extract<7:0>(v9137))
  t819 = (0xb * extract<7:0>(v9137))
  t820 = (0xc * extract<7:0>(v9137))
  t821 = (0xd * extract<7:0>(v9137))
  t822 = (0xe * extract<7:0>(v9137))
  t823 = (0xf * extract<7:0>(v9137))
  t824 = (0x10 * extract<7:0>(v9137))
  t825 = (0x11 * extract<7:0>(v9137))
  t826 = (0x12 * extract<7:0>(v9137))
  t827 = (0x13 * extract<7:0>(v9137))
  t828 = (0x14 * extract<7:0>(v9137))
  t829 = (0x15 * extract<7:0>(v9137))
  t830 = (0x16 * extract<7:0>(v9137))
  t831 = (0x17 * extract<7:0>(v9137))
  t832 = (0x18 * extract<7:0>(v9137))
  t833 = (0x19 * extract<7:0>(v9137))
  t834 = (0x1a * extract<7:0>(v9137))
  t835 = (0x1b * extract<7:0>(v9137))
  t836 = (0x1c * extract<7:0>(v9137))
  t837 = (0x1d * extract<7:0>(v9137))
  t838 = (0x1e * extract<7:0>(v9137))
  t839 = (0x1f * extract<7:0>(v9137))
  t840 = (0x20 * extract<7:0>(v9137))
  t841 = (0x21 * extract<7:0>(v9137))
  t842 = (0x22 * extract<7:0>(v9137))
  t843 = (0x23 * extract<7:0>(v9137))
  t844 = (0x24 * extract<7:0>(v9137))
  t845 = (0x25 * extract<7:0>(v9137))
  t846 = (0x26 * extract<7:0>(v9137))
  t847 = (0x27 * extract<7:0>(v9137))
  t848 = (0x28 * extract<7:0>(v9137))
  t849 = (0x29 * extract<7:0>(v9137))
  t850 = (0x2a * extract<7:0>(v9137))
  t851 = (0x2b * extract<7:0>(v9137))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022711a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405a4e6c: mov rbp, rsp
    rbp = v2770;

    // 0x1405a4e76: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1405a4e7e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1405a4e98: mov r8, rcx
    r8 = v2813;

    // 0x1405a4ea2: mov rcx, rdx
    rcx = v2792;

    // 0x1405a4ea5: mov r15, rdx
    r15 = v2792;

    // 0x1405a4ecc: mov rdx, r8
    rdx = v2815;

    // 0x1405a4fab: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1405a4fba: shr ecx, 0x1f
    rcx = t1;

    // 0x1405a4fbd: mov rax, rcx
    rax = v3105;

    // 0x1405a4fd2: mov rcx, r12
    rcx = v2673;

    // 0x1405a4fe6: imul r15, rax
    r15 = t2;

    // 0x1405a5014: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x1405a501e: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x1405a5026: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x1405a503c: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2054;

    // 0x1405a5047: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x1405a5055: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x1405a5063: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1405a5071: mov rsi, qword ptr [rcx + 0xf0]
    rsi = v2406;

    // 0x1405a507c: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x1405a508a: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2057;

    // 0x1405a5098: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x1405a50a6: mov rsi, qword ptr [rcx + 0x158]
    rsi = v2059;

    // 0x1405a50b4: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x1405a50c2: mov rax, qword ptr [rbp - 0x38]
    rax = v2897;

    // 0x1405a50ca: mov rcx, r14
    rcx = v2817;

    // 0x1405a50cd: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1405a50db: sub r12, r15
    r12 = t3;

    // 0x1405a50de: add r15, r13
    r15 = t4;

    // 0x1405a50e1: imul r12, rdx
    r12 = v3434;

    // 0x1405a50f2: sub rsi, r15
    rsi = t5;

    // 0x1405a50f5: sub rsi, r12
    rsi = t6;

    // 0x1405a5102: add r10, rsi
    r10 = t7;

    // 0x1405a5105: mov r13, rax
    r13 = v3405;

    // 0x1405a5108: add r15, rax
    r15 = t8;

    // 0x1405a510b: add r15, r12
    r15 = t9;

    // 0x1405a510e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2815;

    // 0x1405a5116: add r15, r10
    r15 = v3499;

    // 0x1405a5119: mov rax, qword ptr [rbp - 0x40]
    rax = v2943;

    // 0x1405a511d: mov rsi, qword ptr [rax + r14]
    rsi = v3390;

    // 0x1405a5125: mov rsi, qword ptr [r8 + r14]
    rsi = v3390;

    // 0x1405a512d: mov rax, qword ptr [r9 + r14]
    rax = v3390;

    // 0x1405a5135: mov rsi, qword ptr [r11 + r14]
    rsi = v3390;

    // 0x1405a5140: mov rsi, qword ptr [rdi + r14]
    rsi = v3390;

    // 0x1405a5155: mov rax, qword ptr [rsi + r15]
    rax = v3390;

    // 0x1405a516a: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3286;

    // 0x1405a518c: mov rax, qword ptr [rbp - 0x50]
    rax = v3105;

    // 0x1405a5190: imul r11, rax
    r11 = t10;

    // 0x1405a519a: sub r8, r11
    r8 = t11;

    // 0x1405a519d: add r11, rsi
    r11 = t12;

    // 0x1405a51a0: mov rdi, r13
    rdi = v3489;

    // 0x1405a51b3: mov r10, rdi
    r10 = v3676;

    // 0x1405a51b6: sub r10, r11
    r10 = t13;

    // 0x1405a51b9: add r10, rsi
    r10 = t14;

    // 0x1405a51bc: imul r8, rdx
    r8 = v3658;

    // 0x1405a51c0: sub r10, r8
    r10 = t15;

    // 0x1405a51cd: add rsi, r10
    rsi = t16;

    // 0x1405a51d0: mov r10, r11
    r10 = v3666;

    // 0x1405a51d3: add r10, r9
    r10 = t17;

    // 0x1405a51d6: add r10, r8
    r10 = t18;

    // 0x1405a51dd: add r10, rsi
    r10 = v3743;

    // 0x1405a5204: mov r14, rax
    r14 = v3636;

    // 0x1405a5207: imul r15, rax
    r15 = t19;

    // 0x1405a520b: sub r8, r15
    r8 = t20;

    // 0x1405a520e: add r15, rsi
    r15 = t21;

    // 0x1405a521e: sub rdi, r15
    rdi = t22;

    // 0x1405a5221: add rdi, rax
    rdi = t23;

    // 0x1405a5224: imul r8, rdx
    r8 = v3815;

    // 0x1405a5228: sub rdi, r8
    rdi = t24;

    // 0x1405a5235: add rax, rdi
    rax = t25;

    // 0x1405a5238: add r15, r9
    r15 = t26;

    // 0x1405a523b: add r15, r8
    r15 = t27;

    // 0x1405a5242: mov r11, rcx
    r11 = v3507;

    // 0x1405a5245: add r15, rax
    r15 = v3886;

    // 0x1405a5269: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3127;

    // 0x1405a5270: imul rcx, r14
    rcx = t28;

    // 0x1405a5281: add r8, rcx
    r8 = t29;

    // 0x1405a5284: sub rsi, r8
    rsi = t30;

    // 0x1405a5291: add rdi, rsi
    rdi = t31;

    // 0x1405a5298: sub rax, rcx
    rax = t32;

    // 0x1405a529b: imul rdi, rdx
    rdi = v3979;

    // 0x1405a529f: sub rax, rdi
    rax = t33;

    // 0x1405a52a2: add r8, r13
    r8 = t34;

    // 0x1405a52a5: add r8, rdi
    r8 = t35;

    // 0x1405a52ac: add r8, rax
    r8 = v4023;

    // 0x1405a52d0: mov r14, rbx
    r14 = v2794;

    // 0x1405a52f3: mov rsi, rcx
    rsi = v4102;

    // 0x1405a52f6: imul rdi, rdx
    rdi = v4084;

    // 0x1405a52fa: mov r12, rdx
    r12 = v3195;

    // 0x1405a5307: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3590;

    // 0x1405a530b: mov r10, rbx
    r10 = v4120;

    // 0x1405a5315: mov rdx, r10
    rdx = v4131;

    // 0x1405a5323: mov r9, r10
    r9 = v4131;

    // 0x1405a5344: mov r11, rbx
    r11 = v4120;

    // 0x1405a534e: mov rdx, r11
    rdx = v4211;

    // 0x1405a5355: mov rdi, r11
    rdi = v4211;

    // 0x1405a537a: mov r8, rbx
    r8 = v4120;

    // 0x1405a5384: mov rdx, r8
    rdx = v4277;

    // 0x1405a538b: mov r10, r8
    r10 = v4277;

    // 0x1405a53b9: mov r10, rbx
    r10 = v4120;

    // 0x1405a53c3: mov rdx, r10
    rdx = v4348;

    // 0x1405a53ca: mov r11, r10
    r11 = v4348;

    // 0x1405a53ee: mov rsi, rcx
    rsi = v4401;

    // 0x1405a53fb: mov r10, qword ptr [rbp - 0x50]
    r10 = v3105;

    // 0x1405a53ff: mov rcx, r10
    rcx = v4412;

    // 0x1405a5402: imul rcx, rdx
    rcx = t36;

    // 0x1405a5414: imul r10, rdx
    r10 = t37;

    // 0x1405a542c: add rcx, r10
    rcx = t38;

    // 0x1405a542f: add rcx, r9
    rcx = t39;

    // 0x1405a5432: mov r13, rcx
    r13 = v4465;

    // 0x1405a5450: mov r8, rbx
    r8 = v4120;

    // 0x1405a545a: mov rdx, r8
    rdx = v4513;

    // 0x1405a5461: mov r15, r8
    r15 = v4513;

    // 0x1405a5497: mov rbx, rax
    rbx = v4588;

    // 0x1405a54a8: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3273;

    // 0x1405a54af: mov rdi, r9
    rdi = v4610;

    // 0x1405a54b2: xor rdi, rsi
    rdi = t40;

    // 0x1405a54b5: imul rdi, rsi
    rdi = t41;

    // 0x1405a54b9: mov rdx, rdi
    rdx = v4621;

    // 0x1405a54bc: shr rdx, 0x3c
    rdx = t42;

    // 0x1405a54c7: mov r8, rdi
    r8 = v4621;

    // 0x1405a54cc: shr r8, cl
    r8 = t43;

    // 0x1405a54cf: mov ecx, edx
    rcx = t44;

    // 0x1405a54d1: shr r8, cl
    r8 = t45;

    // 0x1405a54d4: xor r8, rdi
    r8 = t46;

    // 0x1405a54d7: imul r8, rsi
    r8 = t47;

    // 0x1405a54e5: mov r11, r9
    r11 = v4610;

    // 0x1405a54e8: mov r15, r9
    r15 = v4610;

    // 0x1405a54eb: xor r11, rsi
    r11 = t48;

    // 0x1405a54ee: imul r11, rsi
    r11 = t49;

    // 0x1405a54f2: mov rdx, r11
    rdx = v4696;

    // 0x1405a54f5: shr rdx, 0x3c
    rdx = t50;

    // 0x1405a54f9: mov rdi, r11
    rdi = v4696;

    // 0x1405a54fe: shr rdi, cl
    rdi = t51;

    // 0x1405a5501: mov ecx, edx
    rcx = t52;

    // 0x1405a5503: shr rdi, cl
    rdi = t53;

    // 0x1405a5506: xor rdi, r11
    rdi = t54;

    // 0x1405a5509: imul rdi, rsi
    rdi = t55;

    // 0x1405a550d: xor r8, rdi
    r8 = t56;

    // 0x1405a551a: xor rcx, r8
    rcx = t57;

    // 0x1405a551d: mov r9, rcx
    r9 = v4750;

    // 0x1405a5531: mov r8, r15
    r8 = v4687;

    // 0x1405a5534: xor r8, rsi
    r8 = t58;

    // 0x1405a5537: imul r8, rsi
    r8 = t59;

    // 0x1405a553b: mov rdx, r8
    rdx = v4781;

    // 0x1405a553e: shr rdx, 0x3c
    rdx = t60;

    // 0x1405a5542: mov r11, r8
    r11 = v4781;

    // 0x1405a5547: shr r11, cl
    r11 = t61;

    // 0x1405a554a: mov ecx, edx
    rcx = t62;

    // 0x1405a554c: shr r11, cl
    r11 = t63;

    // 0x1405a554f: xor r11, r8
    r11 = t64;

    // 0x1405a5552: imul r11, rsi
    r11 = t65;

    // 0x1405a5556: xor r11, rdi
    r11 = t66;

    // 0x1405a5563: xor rcx, r11
    rcx = t67;

    // 0x1405a5566: mov rdx, rcx
    rdx = v4835;

    // 0x1405a5584: mov rbx, r12
    rbx = v4116;

    // 0x1405a5590: sub r10, r13
    r10 = v4433;

    // 0x1405a559d: add rsi, r10
    rsi = t68;

    // 0x1405a55a0: imul rsi, rcx
    rsi = v4915;

    // 0x1405a55a4: mov r13, rsi
    r13 = v4923;

    // 0x1405a55a7: mov rcx, r9
    rcx = v4757;

    // 0x1405a55aa: or rcx, rdx
    rcx = t69;

    // 0x1405a55ad: sete sil
    rsi = t70;

    // 0x1405a55bb: mov r11, r15
    r11 = v4687;

    // 0x1405a55be: xor r15, r8
    r15 = t71;

    // 0x1405a55c1: imul r15, r8
    r15 = t72;

    // 0x1405a55c5: mov rdx, r15
    rdx = v4951;

    // 0x1405a55c8: shr rdx, 0x3c
    rdx = t73;

    // 0x1405a55cc: mov r12, r15
    r12 = v4951;

    // 0x1405a55d1: shr r12, cl
    r12 = t74;

    // 0x1405a55d4: mov ecx, edx
    rcx = t75;

    // 0x1405a55d6: shr r12, cl
    r12 = t76;

    // 0x1405a55d9: xor r12, r15
    r12 = t77;

    // 0x1405a55dc: imul r12, r8
    r12 = t78;

    // 0x1405a55e0: and bl, sil
    rbx = t79;

    // 0x1405a55e3: xor r12, rdi
    r12 = t80;

    // 0x1405a55f2: xor rdx, r12
    rdx = t81;

    // 0x1405a55fc: sete cl
    rcx = t82;

    // 0x1405a55ff: mov r9, rcx
    r9 = v5037;

    // 0x1405a560c: mov r8, r11
    r8 = v4942;

    // 0x1405a560f: xor r8, rsi
    r8 = t83;

    // 0x1405a5612: imul r8, rsi
    r8 = t84;

    // 0x1405a5616: mov rdx, r8
    rdx = v5052;

    // 0x1405a5619: shr rdx, 0x3c
    rdx = t85;

    // 0x1405a561d: mov r15, r8
    r15 = v5052;

    // 0x1405a5622: shr r15, cl
    r15 = t86;

    // 0x1405a5625: mov ecx, edx
    rcx = t87;

    // 0x1405a5627: shr r15, cl
    r15 = t88;

    // 0x1405a562a: movzx eax, bl
    rax = t89;

    // 0x1405a562d: and r9d, eax
    r9 = t90;

    // 0x1405a5637: xor r15, r8
    r15 = t91;

    // 0x1405a563a: imul r15, rsi
    r15 = t92;

    // 0x1405a563e: xor r15, rdi
    r15 = t93;

    // 0x1405a5641: add r15, r10
    r15 = t94;

    // 0x1405a564b: sub r15, r13
    r15 = t95;

    // 0x1405a5658: add rax, r15
    rax = t96;

    // 0x1405a565b: imul rax, r9
    rax = t97;

    // 0x1405a5666: add rax, r13
    rax = t98;

    // 0x1405a566d: mov r8, r10
    r8 = v4905;

    // 0x1405a5670: sub r8, rax
    r8 = t99;

    // 0x1405a567d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3549;

    // 0x1405a5681: mov r12, rdi
    r12 = v5210;

    // 0x1405a568b: mov rdx, r12
    rdx = v5221;

    // 0x1405a5695: mov r13, r14
    r13 = v4072;

    // 0x1405a569c: mov rsi, r12
    rsi = v5221;

    // 0x1405a56b3: add rbx, r8
    rbx = t100;

    // 0x1405a56c0: mov rdx, rdi
    rdx = v5210;

    // 0x1405a56ca: mov r15, rdx
    r15 = v5294;

    // 0x1405a56d1: mov r8, rdx
    r8 = v5294;

    // 0x1405a56fa: mov r14, rdi
    r14 = v5210;

    // 0x1405a5704: mov rdx, r14
    rdx = v5367;

    // 0x1405a570b: mov r15, r14
    r15 = v5367;

    // 0x1405a573c: mov r11, r13
    r11 = v5236;

    // 0x1405a5749: mov r12, qword ptr [rbp - 0x10]
    r12 = v2815;

    // 0x1405a5770: mov r14, rdi
    r14 = v5210;

    // 0x1405a577a: mov rdx, r14
    rdx = v5497;

    // 0x1405a5781: mov r15, r14
    r15 = v5497;

    // 0x1405a57b2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3755;

    // 0x1405a57b6: mov r13, qword ptr [rcx + rdx]
    r13 = v3390;

    // 0x1405a57c8: mov r14, rdx
    r14 = v5577;

    // 0x1405a57e0: mov rdx, rdi
    rdx = v5606;

    // 0x1405a57e7: mov r15, rdi
    r15 = v5606;

    // 0x1405a5805: add r10, r15
    r10 = t101;

    // 0x1405a5808: sub r10, qword ptr [rbp - 0x88]
    r10 = t102;

    // 0x1405a580f: sub r10, qword ptr [rbp - 0x90]
    r10 = t103;

    // 0x1405a5816: sub r10, rbx
    r10 = v5684;

    // 0x1405a5823: add rax, r10
    rax = t104;

    // 0x1405a5826: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4416;

    // 0x1405a582a: add rcx, qword ptr [rbp - 0x100]
    rcx = t105;

    // 0x1405a5831: add rcx, qword ptr [rbp - 0x58]
    rcx = v5712;

    // 0x1405a5835: add rcx, qword ptr [rbp - 0x18]
    rcx = t106;

    // 0x1405a5839: add rcx, rbx
    rcx = v5728;

    // 0x1405a584a: add rcx, rdx
    rcx = t107;

    // 0x1405a584d: add rcx, rax
    rcx = v5750;

    // 0x1405a585d: mov rax, r13
    rax = v5569;

    // 0x1405a5863: mov rdi, rax
    rdi = v5796;

    // 0x1405a5872: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3312;

    // 0x1405a5876: mov rsi, rcx
    rsi = v5818;

    // 0x1405a5883: mov rax, qword ptr [rbp - 0x48]
    rax = v3221;

    // 0x1405a5887: sub rax, rdi
    rax = t108;

    // 0x1405a588e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4588;

    // 0x1405a5892: or rdx, qword ptr [rbp - 0x50]
    rdx = v3105;

    // 0x1405a589a: imul rdx, rax
    rdx = t109;

    // 0x1405a58a5: mov rax, qword ptr [rbp - 0xe8]
    rax = v5091;

    // 0x1405a58ac: or rax, qword ptr [rbp - 0xf0]
    rax = t110;

    // 0x1405a58be: mov rbx, r9
    rbx = v5919;

    // 0x1405a58d3: add rbx, rax
    rbx = v5932;

    // 0x1405a58dd: mov r8, rdx
    r8 = v5955;

    // 0x1405a58e4: add r8, rbx
    r8 = v5947;

    // 0x1405a5920: mov rax, r14
    rax = v5985;

    // 0x1405a5981: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3312;

    // 0x1405a599e: mov r11, r14
    r11 = v5985;

    // 0x1405a5aad: btr r10, 0x3f
    r10 = v6483;

    // 0x1405a5ab2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5796;

    // 0x1405a5abf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5884;

    // 0x1405a5ac6: lea rax, [rdx + rcx]
    rax = t111;

    // 0x1405a5aca: sub r10, rdx
    r10 = t112;

    // 0x1405a5acd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5845;

    // 0x1405a5ad1: sub rcx, rdx
    rcx = t113;

    // 0x1405a5ad4: mov r8, qword ptr [rbp - 0x58]
    r8 = v5901;

    // 0x1405a5ad8: imul r10, r8
    r10 = t114;

    // 0x1405a5adc: add rax, r10
    rax = t115;

    // 0x1405a5adf: sub rcx, r10
    rcx = t116;

    // 0x1405a5ae2: mov r9, qword ptr [rbp - 0x60]
    r9 = v5577;

    // 0x1405a5ae6: mov r12, r9
    r12 = v6737;

    // 0x1405a5ae9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5460;

    // 0x1405a5af0: or r12, r10
    r12 = v6741;

    // 0x1405a5af7: add rcx, rax
    rcx = v6721;

    // 0x1405a5b0c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3234;

    // 0x1405a5b13: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3325;

    // 0x1405a5b1a: sub rsi, rdx
    rsi = t117;

    // 0x1405a5b1d: mov rax, qword ptr [rbp - 0x10]
    rax = v5866;

    // 0x1405a5b21: imul rax, rsi
    rax = t118;

    // 0x1405a5b25: mov rcx, rbx
    rcx = v6775;

    // 0x1405a5b28: sub rcx, rdx
    rcx = t119;

    // 0x1405a5b2b: add rdx, rax
    rdx = t120;

    // 0x1405a5b46: add rcx, r11
    rcx = t121;

    // 0x1405a5b49: sub rcx, rax
    rcx = t122;

    // 0x1405a5b4c: sub rsi, rax
    rsi = t123;

    // 0x1405a5b4f: imul rcx, r8
    rcx = t124;

    // 0x1405a5b53: mov r11, r8
    r11 = v6715;

    // 0x1405a5b56: add rdx, rcx
    rdx = t125;

    // 0x1405a5b59: mov rax, rsi
    rax = v6855;

    // 0x1405a5b5c: sub rax, rcx
    rax = t126;

    // 0x1405a5b63: add rax, rdx
    rax = v6869;

    // 0x1405a5b6d: mov rax, qword ptr [rbp - 0xb8]
    rax = v3575;

    // 0x1405a5b74: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3247;

    // 0x1405a5b82: add rax, rcx
    rax = v6912;

    // 0x1405a5b8c: mov rcx, r13
    rcx = v5569;

    // 0x1405a5b8f: mov r8, qword ptr [rbp - 0x150]
    r8 = v3260;

    // 0x1405a5b96: or rcx, r8
    rcx = t127;

    // 0x1405a5b99: lea rax, [r8 + r13]
    rax = t128;

    // 0x1405a5b9d: mov rdx, rax
    rdx = v6956;

    // 0x1405a5ba0: sub rax, rcx
    rax = t129;

    // 0x1405a5ba3: mov rcx, r13
    rcx = v5569;

    // 0x1405a5ba6: sub rcx, r8
    rcx = t130;

    // 0x1405a5bad: add rcx, r8
    rcx = v6947;

    // 0x1405a5bb4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3562;

    // 0x1405a5bbb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3273;

    // 0x1405a5bc2: sub rcx, rsi
    rcx = t131;

    // 0x1405a5bc9: add rcx, rsi
    rcx = v7003;

    // 0x1405a5bdd: mov rsi, r13
    rsi = v5569;

    // 0x1405a5be3: and rdx, rcx
    rdx = t132;

    // 0x1405a5be6: shr r8, 0x28
    r8 = t133;

    // 0x1405a5bf1: or edi, r8d
    rdi = t134;

    // 0x1405a5bf7: adc r13d, r8d
    r13 = t135;

    // 0x1405a5bfa: and rax, rcx
    rax = t136;

    // 0x1405a5c00: sbb r13d, edi
    r13 = t137;

    // 0x1405a5c03: shl r13, 0x28
    r13 = t138;

    // 0x1405a5c07: or r13, rax
    r13 = t139;

    // 0x1405a5c0a: mov rax, qword ptr [rbp - 0x160]
    rax = v3299;

    // 0x1405a5c11: sub rax, r13
    rax = t140;

    // 0x1405a5c14: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3105;

    // 0x1405a5c18: mov rdx, r10
    rdx = v6741;

    // 0x1405a5c1b: or rdx, rcx
    rdx = v7143;

    // 0x1405a5c1e: or rdx, r11
    rdx = t141;

    // 0x1405a5c21: or rdx, r9
    rdx = v7154;

    // 0x1405a5c24: mov r9, qword ptr [rbp - 0x20]
    r9 = v4588;

    // 0x1405a5c28: or rdx, r9
    rdx = v7161;

    // 0x1405a5c2b: imul rdx, rax
    rdx = t142;

    // 0x1405a5c2f: add rdx, r13
    rdx = t143;

    // 0x1405a5c39: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3364;

    // 0x1405a5c40: imul edx, edi, 0x2d7ba7
    rdx = t144;

    // 0x1405a5c46: mov rax, qword ptr [rbp - 0x30]
    rax = v3312;

    // 0x1405a5c4a: sub rdx, rax
    rdx = v7203;

    // 0x1405a5c51: add rdx, rax
    rdx = v7207;

    // 0x1405a5c58: mov eax, ecx
    rax = t1;

    // 0x1405a5c5a: xor al, 1
    rax = t145;

    // 0x1405a5c5c: mov r8b, byte ptr [rbp - 1]
    r8 = t146;

    // 0x1405a5c60: mov cl, byte ptr [rbp - 0x70]
    rcx = t147;

    // 0x1405a5c63: or cl, r8b
    rcx = t147;

    // 0x1405a5c66: movzx r10d, al
    r10 = t148;

    // 0x1405a5c6a: mov eax, r10d
    rax = t148;

    // 0x1405a5c6d: and al, cl
    rax = t149;

    // 0x1405a5c6f: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3091;

    // 0x1405a5c76: mov r15, qword ptr [rbp - 0x78]
    r15 = v3590;

    // 0x1405a5c7a: sub r15, rsi
    r15 = t150;

    // 0x1405a5c7f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4566;

    // 0x1405a5c90: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5019;

    // 0x1405a5c97: or rdx, qword ptr [rbp - 0x118]
    rdx = t151;

    // 0x1405a5c9e: or rdx, qword ptr [rbp - 0x120]
    rdx = t152;

    // 0x1405a5caf: mov r14, qword ptr [rbp - 0x140]
    r14 = v3900;

    // 0x1405a5cb6: mov r14, qword ptr [rdx + r14]
    r14 = v3390;

    // 0x1405a5cbe: setne dl
    rdx = t153;

    // 0x1405a5cc1: or dl, r8b
    rdx = t153;

    // 0x1405a5cc4: and dl, al
    rdx = t154;

    // 0x1405a5cc6: movzx eax, dl
    rax = t155;

    // 0x1405a5cc9: and eax, ecx
    rax = t156;

    // 0x1405a5ccb: or rax, r12
    rax = v7357;

    // 0x1405a5cce: imul rax, r15
    rax = t157;

    // 0x1405a5cd2: add rax, rsi
    rax = t158;

    // 0x1405a5cd9: mov rax, qword ptr [rbp - 0x188]
    rax = v3338;

    // 0x1405a5ce0: sub rbx, rax
    rbx = t159;

    // 0x1405a5ce3: add rbx, qword ptr [rbp - 0x98]
    rbx = t160;

    // 0x1405a5cea: imul rbx, r11
    rbx = t161;

    // 0x1405a5cee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3536;

    // 0x1405a5cf2: sub rcx, rax
    rcx = t162;

    // 0x1405a5cf5: add rax, rbx
    rax = t163;

    // 0x1405a5cf8: sub rcx, rbx
    rcx = t164;

    // 0x1405a5cff: add rcx, rax
    rcx = v7426;

    // 0x1405a5d06: mov rax, qword ptr [rbp - 0x40]
    rax = v3523;

    // 0x1405a5d0a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3351;

    // 0x1405a5d11: sub rax, rcx
    rax = t165;

    // 0x1405a5d1c: add rax, rcx
    rax = v7467;

    // 0x1405a5d31: imul rcx, rdi
    rcx = t166;

    // 0x1405a5d35: or r10, r11
    r10 = t167;

    // 0x1405a5d38: or r10, r9
    r10 = v7519;

    // 0x1405a5d3b: imul r10, rdi
    r10 = t168;

    // 0x1405a5d4d: imul rsi, r10
    rsi = t169;

    // 0x1405a5d51: add rsi, rcx
    rsi = t170;

    // 0x1405a5d54: imul rdi, rdx
    rdi = t171;

    // 0x1405a5d58: add rdi, qword ptr [rbp - 0x68]
    rdi = t172;

    // 0x1405a5d5c: imul r10, rax
    r10 = t173;

    // 0x1405a5d60: add r10, rdi
    r10 = t174;

    // 0x1405a5d67: add r10, rsi
    r10 = v7545;

    // 0x1405a5d6a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3377;

    // 0x1405a5d71: sub rax, r14
    rax = t175;

    // 0x1405a5d7b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5866;

    // 0x1405a5d7f: imul rcx, rax
    rcx = t176;

    // 0x1405a5d87: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3273;

    // 0x1405a5d8e: mov eax, r11d
    rax = t177;

    // 0x1405a5d91: and eax, 0xe6a26
    rax = t178;

    // 0x1405a5d96: add eax, eax
    rax = t179;

    // 0x1405a5d9d: lea esi, [r11 + rdx]
    rsi = t180;

    // 0x1405a5da6: and esi, ecx
    rsi = t181;

    // 0x1405a5da8: neg eax
    rax = t182;

    // 0x1405a5daa: lea ebx, [r11 + rax]
    rbx = t183;

    // 0x1405a5dae: add ebx, 0x1e6a26
    rbx = t184;

    // 0x1405a5db4: and ebx, ecx
    rbx = t185;

    // 0x1405a5db6: mov rcx, r11
    rcx = v7627;

    // 0x1405a5db9: shr rcx, 0x15
    rcx = t186;

    // 0x1405a5dbd: mov rax, r11
    rax = v7627;

    // 0x1405a5dc0: shr rax, 0x14
    rax = t187;

    // 0x1405a5dc4: and eax, 0x1d9b31
    rax = t188;

    // 0x1405a5dcd: setb dil
    rdi = t189;

    // 0x1405a5dd6: seta r13b
    r13 = t190;

    // 0x1405a5dda: add ecx, edi
    rcx = t191;

    // 0x1405a5ddc: mov r9d, edi
    r9 = t192;

    // 0x1405a5de7: lea r8d, [rcx + rdi]
    r8 = t193;

    // 0x1405a5deb: mov edx, r8d
    rdx = t193;

    // 0x1405a5dee: sub r8d, eax
    r8 = t194;

    // 0x1405a5df1: sub r8d, r13d
    r8 = t195;

    // 0x1405a5df4: mov esi, r8d
    rsi = t195;

    // 0x1405a5df7: shl r8, 0x15
    r8 = t196;

    // 0x1405a5dfb: or rbx, r8
    rbx = t197;

    // 0x1405a5e04: and edx, r8d
    rdx = t198;

    // 0x1405a5e07: and esi, r8d
    rsi = t199;

    // 0x1405a5e0a: mov r8, r11
    r8 = v7627;

    // 0x1405a5e0d: shr r8, 0x2a
    r8 = t200;

    // 0x1405a5e11: mov r14, r11
    r14 = v7627;

    // 0x1405a5e14: shr r14, 0x29
    r14 = t201;

    // 0x1405a5e18: and r14d, 0x18e884
    r14 = t202;

    // 0x1405a5e28: sete r15b
    r15 = t203;

    // 0x1405a5e2c: mov r12d, r15d
    r12 = t204;

    // 0x1405a5e2f: and r12d, r9d
    r12 = t205;

    // 0x1405a5e37: setb r9b
    r9 = t206;

    // 0x1405a5e3b: or r12d, r9d
    r12 = t207;

    // 0x1405a5e42: seta dil
    rdi = t208;

    // 0x1405a5e50: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4035;

    // 0x1405a5e57: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4181;

    // 0x1405a5e62: add eax, r13d
    rax = t209;

    // 0x1405a5e65: neg eax
    rax = t210;

    // 0x1405a5e6e: sete dl
    rdx = t211;

    // 0x1405a5e71: add r12d, r8d
    r12 = t212;

    // 0x1405a5e7e: and rbx, rax
    rbx = t213;

    // 0x1405a5e81: mov ecx, edx
    rcx = t214;

    // 0x1405a5e83: and ecx, r13d
    rcx = t215;

    // 0x1405a5e86: or ecx, edi
    rcx = t216;

    // 0x1405a5e8d: lea r8d, [r12 + rax]
    r8 = t217;

    // 0x1405a5e91: mov esi, r8d
    rsi = t217;

    // 0x1405a5e99: and esi, eax
    rsi = t218;

    // 0x1405a5e9b: sub r8d, r14d
    r8 = t219;

    // 0x1405a5e9e: sub r8d, ecx
    r8 = t220;

    // 0x1405a5ea1: and eax, r8d
    rax = t221;

    // 0x1405a5eaa: shl r8, 0x2a
    r8 = t222;

    // 0x1405a5eae: or rbx, r8
    rbx = t223;

    // 0x1405a5eb1: mov r8, r11
    r8 = v7627;

    // 0x1405a5eb4: shr r8, 0x3f
    r8 = t224;

    // 0x1405a5eb8: shr r11, 0x3e
    r11 = t225;

    // 0x1405a5ebc: xor r11d, r8d
    r11 = t226;

    // 0x1405a5ec6: setb al
    rax = t227;

    // 0x1405a5ec9: and r15b, byte ptr [rbp - 0x68]
    r15 = t228;

    // 0x1405a5ecd: or r9b, r15b
    r9 = t229;

    // 0x1405a5ed7: sete r8b
    r8 = t230;

    // 0x1405a5edb: and r8b, r9b
    r8 = t231;

    // 0x1405a5ede: or r8b, al
    r8 = t232;

    // 0x1405a5ee1: xor r8b, r11b
    r8 = t233;

    // 0x1405a5ee4: and dl, r13b
    rdx = t234;

    // 0x1405a5ee7: or dil, dl
    rdi = t235;

    // 0x1405a5eea: or ecx, r14d
    rcx = t236;

    // 0x1405a5eed: neg ecx
    rcx = t237;

    // 0x1405a5ef5: sete al
    rax = t238;

    // 0x1405a5ef8: and al, dil
    rax = t239;

    // 0x1405a5f01: mov r12, qword ptr [rbp - 0x190]
    r12 = v3146;

    // 0x1405a5f08: mov r11, qword ptr [rbp - 0x28]
    r11 = v5758;

    // 0x1405a5f10: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6754;

    // 0x1405a5f19: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6891;

    // 0x1405a5f25: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6926;

    // 0x1405a5f31: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6982;

    // 0x1405a5f3a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7017;

    // 0x1405a5f49: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7181;

    // 0x1405a5f58: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7221;

    // 0x1405a5f64: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7375;

    // 0x1405a5f70: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7446;

    // 0x1405a5f7c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7492;

    // 0x1405a5f90: seta cl
    rcx = t240;

    // 0x1405a5f93: or cl, al
    rcx = t241;

    // 0x1405a5f95: xor cl, r8b
    rcx = t242;

    // 0x1405a5f98: movzx eax, cl
    rax = t243;

    // 0x1405a5f9b: shl rax, 0x3f
    rax = t244;

    // 0x1405a5f9f: btr rbx, 0x3f
    rbx = t245;

    // 0x1405a5fa4: or rbx, rax
    rbx = t246;

    // 0x1405a5fa7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7323;

    // 0x1405a5fab: sub rbx, rdx
    rbx = t247;

    // 0x1405a5fae: mov rax, qword ptr [rbp - 0x10]
    rax = v7612;

    // 0x1405a5fb2: sub rbx, rax
    rbx = t248;

    // 0x1405a5fb5: imul rbx, qword ptr [rbp - 0x58]
    rbx = t249;

    // 0x1405a5fba: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7591;

    // 0x1405a5fc1: sub rcx, rax
    rcx = t250;

    // 0x1405a5fc4: add rax, rdx
    rax = t251;

    // 0x1405a5fc7: add rax, rbx
    rax = t252;

    // 0x1405a5fca: sub rcx, rbx
    rcx = t253;

    // 0x1405a5fcd: mov r10, qword ptr [rbp - 0x18]
    r10 = v6743;

    // 0x1405a5fd5: add rcx, rax
    rcx = v8448;

    // 0x1405a5fea: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3208;

    // 0x1405a5ff4: mov r9, qword ptr [rbp - 0x20]
    r9 = v4588;

    // 0x1405a5ffc: mov rcx, rdx
    rcx = v8406;

    // 0x1405a6002: sub rcx, rax
    rcx = v8509;

    // 0x1405a6005: mov rdx, rcx
    rdx = v8517;

    // 0x1405a6015: add rax, rsi
    rax = v8491;

    // 0x1405a6029: add rdx, rcx
    rdx = v8547;

    // 0x1405a6048: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4437;

    // 0x1405a6073: add rax, rcx
    rax = v8625;

    // 0x1405a6094: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3286;

    // 0x1405a60ab: add rcx, rax
    rcx = v8682;

    // 0x1405a60c7: mov rax, qword ptr [rbp - 0x50]
    rax = v3105;

    // 0x1405a60cb: imul r8, rax
    r8 = t254;

    // 0x1405a60e0: imul rsi, rax
    rsi = t255;

    // 0x1405a60ee: add rax, rsi
    rax = t256;

    // 0x1405a60f5: sub rsi, rax
    rsi = v8735;

    // 0x1405a6102: add rcx, rsi
    rcx = t257;

    // 0x1405a6105: imul rcx, qword ptr [rbp - 0xf0]
    rcx = v8763;

    // 0x1405a610d: sub rsi, rcx
    rsi = t258;

    // 0x1405a611a: add rdx, rsi
    rdx = t259;

    // 0x1405a611d: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t260;

    // 0x1405a6125: sub rsi, rdx
    rsi = t261;

    // 0x1405a6128: mov r9, rsi
    r9 = v8797;

    // 0x1405a6135: add rsi, r9
    rsi = t262;

    // 0x1405a613c: add r8, rdi
    r8 = t263;

    // 0x1405a613f: add r8, rax
    r8 = v8821;

    // 0x1405a6142: add r8, rcx
    r8 = t264;

    // 0x1405a6145: add r8, rdx
    r8 = t265;

    // 0x1405a6148: add r8, rsi
    r8 = v8845;

    // 0x1405a6155: add rax, r8
    rax = t266;

    // 0x1405a6158: add rax, r11
    rax = t267;

    // 0x1405a6162: pop rbp
    rbp = v2057;

    // 0x14047eaeb: mov rsp, r12
    rsp = v8213;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8228;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8241;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8254;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8267;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8280;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8293;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8306;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8319;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8332;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8345;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7581;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008ec85: mov rsi, r8
    rsi = v8911;

    // 0x14008ec88: mov rax, rcx
    rax = v8905;

    // 0x14008ec8b: movabs r8, 0xb28ddc4173785ab
    r8 = 0xb28ddc4173785ab;

    // 0x14008ec95: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008ec9f: mov r10, rdx
    r10 = v8961;

    // 0x14008eca2: imul r10, r9
    r10 = t268;

    // 0x14008eca6: mov rbx, r10
    rbx = v9049;

    // 0x14008eca9: shr rbx, 0x20
    rbx = t269;

    // 0x14008ecad: mov rcx, r10
    rcx = v9049;

    // 0x14008ecb0: shr rcx, 0x3c
    rcx = t270;

    // 0x14008ecb4: shr rbx, cl
    rbx = t271;

    // 0x14008ecb7: xor rbx, r10
    rbx = t272;

    // 0x14008ecba: imul rbx, r9
    rbx = t273;

    // 0x14008ecbe: xor rbx, rdx
    rbx = t274;

    // 0x14008ecc4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008ecd7: imul rax, rbx
    rax = t275;

    // 0x14008ece5: xor rdi, rdx
    rdi = t276;

    // 0x14008ece8: xor rdi, rax
    rdi = t277;

    // 0x14008eceb: imul rbx, r8
    rbx = t278;

    // 0x14008ecf6: sub rax, rbx
    rax = t279;

    // 0x14008ecf9: mov rcx, rdi
    rcx = v9124;

    // 0x14008ecfc: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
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
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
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
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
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
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t322;
    *(uint8_t*)0x7fff001fef3e = t323;
    *(uint8_t*)0x7fff001fef3d = t324;
    *(uint8_t*)0x7fff001fef3c = t325;
    *(uint8_t*)0x7fff001fef3b = t326;
    *(uint8_t*)0x7fff001fef3a = t327;
    *(uint8_t*)0x7fff001fef39 = t328;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t329;
    *(uint8_t*)0x7fff001fef46 = t330;
    *(uint8_t*)0x7fff001fef45 = t331;
    *(uint8_t*)0x7fff001fef44 = t332;
    *(uint8_t*)0x7fff001fef43 = t333;
    *(uint8_t*)0x7fff001fef42 = t334;
    *(uint8_t*)0x7fff001fef41 = t335;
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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t350;
    *(uint8_t*)0x7fff001fef9e = t351;
    *(uint8_t*)0x7fff001fef9d = t352;
    *(uint8_t*)0x7fff001fef9c = t353;
    *(uint8_t*)0x7fff001fef9b = t354;
    *(uint8_t*)0x7fff001fef9a = t355;
    *(uint8_t*)0x7fff001fef99 = t356;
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
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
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

    // 0x14042268d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022712b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022713c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405a4e6b: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405a4e92: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd85596fbaa0f1106;

    // 0x1405a4ea8: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1405a4ecf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2815;

    // 0x1405a4ef1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x1405a4f16: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2943;

    // 0x1405a4fb3: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t364;
    *(uint8_t*)0x7fff001fecb6 = t365;
    *(uint8_t*)0x7fff001fecb5 = t366;
    *(uint8_t*)0x7fff001fecb4 = t367;
    *(uint8_t*)0x7fff001fecb3 = t368;
    *(uint8_t*)0x7fff001fecb2 = t369;
    *(uint8_t*)0x7fff001fecb1 = t370;
    *(uint64_t*)0x7fff001fecb0 = v3091;

    // 0x1405a4fba: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t371;

    // 0x1405a4fc0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t372;
    *(uint8_t*)0x7fff001fede6 = t373;
    *(uint8_t*)0x7fff001fede5 = t374;
    *(uint8_t*)0x7fff001fede4 = t375;
    *(uint8_t*)0x7fff001fede3 = t376;
    *(uint8_t*)0x7fff001fede2 = t377;
    *(uint8_t*)0x7fff001fede1 = t378;
    *(uint64_t*)0x7fff001fede0 = v3105;

    // 0x1405a4fce: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3127;

    // 0x1405a4ff4: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x38b3bbd846b0d29d;

    // 0x1405a4ff7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1405a5007: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x38b3bbd846b0d29e;

    // 0x1405a500d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v3146;

    // 0x1405a5017: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xb8;
    *(uint8_t*)0x7fff001fed36 = 0x1;
    *(uint8_t*)0x7fff001fed35 = 0x84;
    *(uint8_t*)0x7fff001fed34 = 0x16;
    *(uint8_t*)0x7fff001fed33 = 0x31;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0x37;
    *(uint64_t*)0x7fff001fed30 = v3208;

    // 0x1405a5022: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t379;
    *(uint8_t*)0x7fff001fedee = t380;
    *(uint8_t*)0x7fff001feded = t381;
    *(uint8_t*)0x7fff001fedec = t382;
    *(uint8_t*)0x7fff001fedeb = t383;
    *(uint8_t*)0x7fff001fedea = t384;
    *(uint8_t*)0x7fff001fede9 = t385;
    *(uint64_t*)0x7fff001fede8 = v3221;

    // 0x1405a502a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t386;
    *(uint8_t*)0x7fff001fed76 = t387;
    *(uint8_t*)0x7fff001fed75 = t388;
    *(uint8_t*)0x7fff001fed74 = t389;
    *(uint8_t*)0x7fff001fed73 = t390;
    *(uint8_t*)0x7fff001fed72 = t391;
    *(uint8_t*)0x7fff001fed71 = t392;
    *(uint64_t*)0x7fff001fed70 = v3234;

    // 0x1405a5035: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3247;

    // 0x1405a5040: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t393;
    *(uint8_t*)0x7fff001fece6 = t394;
    *(uint8_t*)0x7fff001fece5 = t395;
    *(uint8_t*)0x7fff001fece4 = t396;
    *(uint8_t*)0x7fff001fece3 = t397;
    *(uint8_t*)0x7fff001fece2 = t398;
    *(uint8_t*)0x7fff001fece1 = t399;
    *(uint64_t*)0x7fff001fece0 = v3260;

    // 0x1405a504e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t400;
    *(uint8_t*)0x7fff001fed86 = t401;
    *(uint8_t*)0x7fff001fed85 = t402;
    *(uint8_t*)0x7fff001fed84 = t403;
    *(uint8_t*)0x7fff001fed83 = t404;
    *(uint8_t*)0x7fff001fed82 = t405;
    *(uint8_t*)0x7fff001fed81 = t406;
    *(uint64_t*)0x7fff001fed80 = v3273;

    // 0x1405a505c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3286;

    // 0x1405a506a: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t407;
    *(uint8_t*)0x7fff001fecd6 = t408;
    *(uint8_t*)0x7fff001fecd5 = t409;
    *(uint8_t*)0x7fff001fecd4 = t410;
    *(uint8_t*)0x7fff001fecd3 = t411;
    *(uint8_t*)0x7fff001fecd2 = t412;
    *(uint8_t*)0x7fff001fecd1 = t413;
    *(uint64_t*)0x7fff001fecd0 = v3299;

    // 0x1405a5078: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3312;

    // 0x1405a5083: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t414;
    *(uint8_t*)0x7fff001fed9e = t415;
    *(uint8_t*)0x7fff001fed9d = t416;
    *(uint8_t*)0x7fff001fed9c = t417;
    *(uint8_t*)0x7fff001fed9b = t418;
    *(uint8_t*)0x7fff001fed9a = t419;
    *(uint8_t*)0x7fff001fed99 = t420;
    *(uint64_t*)0x7fff001fed98 = v3325;

    // 0x1405a5091: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t421;
    *(uint8_t*)0x7fff001fecae = t422;
    *(uint8_t*)0x7fff001fecad = t423;
    *(uint8_t*)0x7fff001fecac = t424;
    *(uint8_t*)0x7fff001fecab = t425;
    *(uint8_t*)0x7fff001fecaa = t426;
    *(uint8_t*)0x7fff001feca9 = t427;
    *(uint64_t*)0x7fff001feca8 = v3338;

    // 0x1405a509f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t428;
    *(uint8_t*)0x7fff001fed96 = t429;
    *(uint8_t*)0x7fff001fed95 = t430;
    *(uint8_t*)0x7fff001fed94 = t431;
    *(uint8_t*)0x7fff001fed93 = t432;
    *(uint8_t*)0x7fff001fed92 = t433;
    *(uint8_t*)0x7fff001fed91 = t434;
    *(uint64_t*)0x7fff001fed90 = v3351;

    // 0x1405a50ad: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t435;
    *(uint8_t*)0x7fff001fecce = t436;
    *(uint8_t*)0x7fff001feccd = t437;
    *(uint8_t*)0x7fff001feccc = t438;
    *(uint8_t*)0x7fff001feccb = t439;
    *(uint8_t*)0x7fff001fecca = t440;
    *(uint8_t*)0x7fff001fecc9 = t441;
    *(uint64_t*)0x7fff001fecc8 = v3364;

    // 0x1405a50bb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t442;
    *(uint8_t*)0x7fff001fed66 = t443;
    *(uint8_t*)0x7fff001fed65 = t444;
    *(uint8_t*)0x7fff001fed64 = t445;
    *(uint8_t*)0x7fff001fed63 = t446;
    *(uint8_t*)0x7fff001fed62 = t447;
    *(uint8_t*)0x7fff001fed61 = t448;
    *(uint64_t*)0x7fff001fed60 = v3377;

    // 0x1405a50c6: mov qword ptr [r10 + r14], rax
    *(uint8_t*)0x7fff001fec97 = 0x5f;
    *(uint8_t*)0x7fff001fec96 = 0x5f;
    *(uint8_t*)0x7fff001fec95 = 0xb6;
    *(uint8_t*)0x7fff001fec94 = 0x49;
    *(uint8_t*)0x7fff001fec93 = 0x6a;
    *(uint8_t*)0x7fff001fec92 = 0xf0;
    *(uint8_t*)0x7fff001fec91 = 0x73;
    *(uint64_t*)0x7fff001fec90 = v3390;

    // 0x1405a50d4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3407;

    // 0x1405a5121: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3523;

    // 0x1405a5129: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3536;

    // 0x1405a5131: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x5f;
    *(uint8_t*)0x7fff001fedce = 0x5f;
    *(uint8_t*)0x7fff001fedcd = 0xb6;
    *(uint8_t*)0x7fff001fedcc = 0x49;
    *(uint64_t*)0x7fff001fedc8 = v3549;

    // 0x1405a5139: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3562;

    // 0x1405a5144: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x1405a5159: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3590;

    // 0x1405a51e0: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t449;
    *(uint8_t*)0x7fff001fedd6 = t450;
    *(uint8_t*)0x7fff001fedd5 = t451;
    *(uint8_t*)0x7fff001fedd4 = t452;
    *(uint8_t*)0x7fff001fedd3 = t453;
    *(uint8_t*)0x7fff001fedd2 = t454;
    *(uint8_t*)0x7fff001fedd1 = t455;
    *(uint64_t*)0x7fff001fedd0 = v3755;

    // 0x1405a5248: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t456;
    *(uint8_t*)0x7fff001fecf6 = t457;
    *(uint8_t*)0x7fff001fecf5 = t458;
    *(uint8_t*)0x7fff001fecf4 = t459;
    *(uint8_t*)0x7fff001fecf3 = t460;
    *(uint8_t*)0x7fff001fecf2 = t461;
    *(uint8_t*)0x7fff001fecf1 = t462;
    *(uint64_t*)0x7fff001fecf0 = v3900;

    // 0x1405a52af: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t463;
    *(uint8_t*)0x7fff001fecc6 = t464;
    *(uint8_t*)0x7fff001fecc5 = t465;
    *(uint8_t*)0x7fff001fecc4 = t466;
    *(uint8_t*)0x7fff001fecc3 = t467;
    *(uint8_t*)0x7fff001fecc2 = t468;
    *(uint8_t*)0x7fff001fecc1 = t469;
    *(uint64_t*)0x7fff001fecc0 = v4035;

    // 0x1405a5333: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x8;
    *(uint8_t*)0x7fff001fecd9 = 0xec;
    *(uint64_t*)0x7fff001fecd8 = v4181;

    // 0x1405a5406: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t470;
    *(uint8_t*)0x7fff001fee0e = t471;
    *(uint8_t*)0x7fff001fee0d = t472;
    *(uint8_t*)0x7fff001fee0c = t473;
    *(uint8_t*)0x7fff001fee0b = t474;
    *(uint8_t*)0x7fff001fee0a = t475;
    *(uint8_t*)0x7fff001fee09 = t476;
    *(uint64_t*)0x7fff001fee08 = v4416;

    // 0x1405a541b: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0xcb;
    *(uint8_t*)0x7fff001fecbe = 0xd8;
    *(uint8_t*)0x7fff001fecbd = 0xae;
    *(uint8_t*)0x7fff001fecbc = 0x9f;
    *(uint8_t*)0x7fff001fecbb = 0xf6;
    *(uint8_t*)0x7fff001fecba = 0x2a;
    *(uint8_t*)0x7fff001fecb9 = 0x3e;
    *(uint64_t*)0x7fff001fecb8 = v4437;

    // 0x1405a543b: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xfe;
    *(uint8_t*)0x7fff001fecfe = 0x7f;
    *(uint8_t*)0x7fff001fecfd = 0xf4;
    *(uint8_t*)0x7fff001fecfc = 0x2f;
    *(uint8_t*)0x7fff001fecfb = 0xee;
    *(uint8_t*)0x7fff001fecfa = 0xbf;
    *(uint8_t*)0x7fff001fecf9 = 0xbc;
    *(uint64_t*)0x7fff001fecf8 = v4482;

    // 0x1405a5485: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x40;
    *(uint8_t*)0x7fff001fed0e = 0x76;
    *(uint8_t*)0x7fff001fed0d = 0xf9;
    *(uint8_t*)0x7fff001fed0c = 0x31;
    *(uint8_t*)0x7fff001fed0b = 0xbd;
    *(uint8_t*)0x7fff001fed0a = 0xaa;
    *(uint8_t*)0x7fff001fed09 = 0xd4;
    *(uint64_t*)0x7fff001fed08 = v4566;

    // 0x1405a549a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4588;

    // 0x1405a54cf: mov ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1405a5501: mov ecx, edx
    *(bytes<0>*)<sym> = t478;

    // 0x1405a5520: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t479;
    *(uint8_t*)0x7fff001fed16 = t480;
    *(uint8_t*)0x7fff001fed15 = t481;
    *(uint8_t*)0x7fff001fed14 = t482;
    *(uint8_t*)0x7fff001fed13 = t483;
    *(uint8_t*)0x7fff001fed12 = t484;
    *(uint8_t*)0x7fff001fed11 = t485;
    *(uint64_t*)0x7fff001fed10 = v4750;

    // 0x1405a554a: mov ecx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x1405a5569: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t487;
    *(uint8_t*)0x7fff001fed1e = t488;
    *(uint8_t*)0x7fff001fed1d = t489;
    *(uint8_t*)0x7fff001fed1c = t490;
    *(uint8_t*)0x7fff001fed1b = t491;
    *(uint8_t*)0x7fff001fed1a = t492;
    *(uint8_t*)0x7fff001fed19 = t493;
    *(uint64_t*)0x7fff001fed18 = v4835;

    // 0x1405a5574: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4855;

    // 0x1405a5589: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4887;

    // 0x1405a55d4: mov ecx, edx
    *(bytes<0>*)<sym> = t494;

    // 0x1405a55f5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t495;
    *(uint8_t*)0x7fff001fed26 = t496;
    *(uint8_t*)0x7fff001fed25 = t497;
    *(uint8_t*)0x7fff001fed24 = t498;
    *(uint8_t*)0x7fff001fed23 = t499;
    *(uint8_t*)0x7fff001fed22 = t500;
    *(uint8_t*)0x7fff001fed21 = t501;
    *(uint64_t*)0x7fff001fed20 = v5019;

    // 0x1405a5625: mov ecx, edx
    *(bytes<0>*)<sym> = t502;

    // 0x1405a562a: movzx eax, bl
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x1405a562d: and r9d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x1405a5630: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t506;
    *(uint8_t*)0x7fff001fed4e = t507;
    *(uint8_t*)0x7fff001fed4d = t508;
    *(uint8_t*)0x7fff001fed4c = t509;
    *(uint8_t*)0x7fff001fed4b = t510;
    *(uint8_t*)0x7fff001fed4a = t511;
    *(uint8_t*)0x7fff001fed49 = t512;
    *(uint64_t*)0x7fff001fed48 = v5091;

    // 0x1405a5644: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t513;
    *(uint8_t*)0x7fff001fedae = t514;
    *(uint8_t*)0x7fff001fedad = t515;
    *(uint8_t*)0x7fff001fedac = t516;
    *(uint8_t*)0x7fff001fedab = t517;
    *(uint8_t*)0x7fff001fedaa = t518;
    *(uint8_t*)0x7fff001feda9 = t519;
    *(uint64_t*)0x7fff001feda8 = v4927;

    // 0x1405a565f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t520;
    *(uint8_t*)0x7fff001feda6 = t521;
    *(uint8_t*)0x7fff001feda5 = t522;
    *(uint8_t*)0x7fff001feda4 = t523;
    *(uint8_t*)0x7fff001feda3 = t524;
    *(uint8_t*)0x7fff001feda2 = t525;
    *(uint8_t*)0x7fff001feda1 = t526;
    *(uint64_t*)0x7fff001feda0 = v5164;

    // 0x1405a5669: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t527;
    *(uint8_t*)0x7fff001fee1e = t528;
    *(uint8_t*)0x7fff001fee1d = t529;
    *(uint8_t*)0x7fff001fee1c = t530;
    *(uint8_t*)0x7fff001fee1b = t531;
    *(uint8_t*)0x7fff001fee1a = t532;
    *(uint8_t*)0x7fff001fee19 = t533;
    *(uint64_t*)0x7fff001fee18 = v5179;

    // 0x1405a573f: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x7a;
    *(uint8_t*)0x7fff001fed56 = 0xd5;
    *(uint8_t*)0x7fff001fed55 = 0x78;
    *(uint8_t*)0x7fff001fed54 = 0xf5;
    *(uint8_t*)0x7fff001fed53 = 0x43;
    *(uint8_t*)0x7fff001fed52 = 0x61;
    *(uint8_t*)0x7fff001fed51 = 0x72;
    *(uint64_t*)0x7fff001fed50 = v5236;

    // 0x1405a5754: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5460;

    // 0x1405a57a5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x988a257f5c25b876;

    // 0x1405a57cb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5577;

    // 0x1405a57fe: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0xf5;
    *(uint8_t*)0x7fff001fed06 = 0x66;
    *(uint8_t*)0x7fff001fed05 = 0xd;
    *(uint8_t*)0x7fff001fed04 = 0x64;
    *(uint8_t*)0x7fff001fed03 = 0xef;
    *(uint8_t*)0x7fff001fed02 = 0xba;
    *(uint8_t*)0x7fff001fed01 = 0x94;
    *(uint64_t*)0x7fff001fed00 = v5650;

    // 0x1405a5850: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t534;
    *(uint8_t*)0x7fff001fee0e = t535;
    *(uint8_t*)0x7fff001fee0d = t536;
    *(uint8_t*)0x7fff001fee0c = t537;
    *(uint8_t*)0x7fff001fee0b = t538;
    *(uint8_t*)0x7fff001fee0a = t539;
    *(uint8_t*)0x7fff001fee09 = t540;
    *(uint64_t*)0x7fff001fee08 = v5758;

    // 0x1405a5866: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5796;

    // 0x1405a588a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t541;
    *(uint8_t*)0x7fff001fedee = t542;
    *(uint8_t*)0x7fff001feded = t543;
    *(uint8_t*)0x7fff001fedec = t544;
    *(uint8_t*)0x7fff001fedeb = t545;
    *(uint8_t*)0x7fff001fedea = t546;
    *(uint8_t*)0x7fff001fede9 = t547;
    *(uint64_t*)0x7fff001fede8 = v5845;

    // 0x1405a5896: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t548;
    *(uint8_t*)0x7fff001fee26 = t549;
    *(uint8_t*)0x7fff001fee25 = t550;
    *(uint8_t*)0x7fff001fee24 = t551;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
    *(uint64_t*)0x7fff001fee20 = v5866;

    // 0x1405a589e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t552;
    *(uint8_t*)0x7fff001fedae = t553;
    *(uint8_t*)0x7fff001fedad = t554;
    *(uint8_t*)0x7fff001fedac = t555;
    *(uint8_t*)0x7fff001fedab = t556;
    *(uint8_t*)0x7fff001fedaa = t557;
    *(uint8_t*)0x7fff001feda9 = t558;
    *(uint64_t*)0x7fff001feda8 = v5884;

    // 0x1405a58b3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t559;
    *(uint8_t*)0x7fff001fedde = t560;
    *(uint8_t*)0x7fff001feddd = t561;
    *(uint8_t*)0x7fff001feddc = t562;
    *(uint8_t*)0x7fff001feddb = t563;
    *(uint8_t*)0x7fff001fedda = t564;
    *(uint8_t*)0x7fff001fedd9 = t565;
    *(uint64_t*)0x7fff001fedd8 = v5901;

    // 0x1405a58cc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5932;

    // 0x1405a5935: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a593c: mov dword ptr [rbp - 0x18], r12d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1405a5943: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a59a7: cmp qword ptr [rbp - 0x108], rbx
    *(bytes<0>*)<sym> = v5932;

    // 0x1405a59b1: cmp r14, rbx
    *(bytes<0>*)<sym> = v5985;

    // 0x1405a59c0: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a59d6: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a59f7: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a59ff: mov dword ptr [rbp - 0xd4], r15d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1405a5a60: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a5a72: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a5a8e: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a5a99: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a5afa: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v6754;

    // 0x1405a5b3f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x6b;
    *(uint8_t*)0x7fff001fed9e = 0xe1;
    *(uint8_t*)0x7fff001fed9d = 0x86;
    *(uint8_t*)0x7fff001fed9c = 0x66;
    *(uint8_t*)0x7fff001fed9b = 0xc4;
    *(uint8_t*)0x7fff001fed9a = 0x67;
    *(uint8_t*)0x7fff001fed99 = 0x6d;
    *(uint64_t*)0x7fff001fed98 = v6821;

    // 0x1405a5b66: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t573;
    *(uint8_t*)0x7fff001fed76 = t574;
    *(uint8_t*)0x7fff001fed75 = t575;
    *(uint8_t*)0x7fff001fed74 = t576;
    *(uint8_t*)0x7fff001fed73 = t577;
    *(uint8_t*)0x7fff001fed72 = t578;
    *(uint8_t*)0x7fff001fed71 = t579;
    *(uint64_t*)0x7fff001fed70 = v6891;

    // 0x1405a5b85: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v6926;

    // 0x1405a5bb0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t580;
    *(uint8_t*)0x7fff001fedb6 = t581;
    *(uint8_t*)0x7fff001fedb5 = t582;
    *(uint8_t*)0x7fff001fedb4 = t583;
    *(uint8_t*)0x7fff001fedb3 = t584;
    *(uint8_t*)0x7fff001fedb2 = t585;
    *(uint8_t*)0x7fff001fedb1 = t586;
    *(uint64_t*)0x7fff001fedb0 = v6982;

    // 0x1405a5bcc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t587;
    *(uint8_t*)0x7fff001fed6e = t588;
    *(uint8_t*)0x7fff001fed6d = t589;
    *(uint8_t*)0x7fff001fed6c = t590;
    *(uint8_t*)0x7fff001fed6b = t591;
    *(uint8_t*)0x7fff001fed6a = t592;
    *(uint8_t*)0x7fff001fed69 = t593;
    *(uint64_t*)0x7fff001fed68 = v7017;

    // 0x1405a5bf1: or edi, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x1405a5bf4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t595;

    // 0x1405a5bf7: adc r13d, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x1405a5bfd: cmp rdx, rax
    *(bytes<0>*)<sym> = t597;

    // 0x1405a5c00: sbb r13d, edi
    *(bytes<0>*)<sym> = t598;

    // 0x1405a5c32: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t599;
    *(uint8_t*)0x7fff001fed8e = t600;
    *(uint8_t*)0x7fff001fed8d = t601;
    *(uint8_t*)0x7fff001fed8c = t602;
    *(uint8_t*)0x7fff001fed8b = t603;
    *(uint8_t*)0x7fff001fed8a = t604;
    *(uint8_t*)0x7fff001fed89 = t605;
    *(uint64_t*)0x7fff001fed88 = v7181;

    // 0x1405a5c40: imul edx, edi, 0x2d7ba7
    *(bytes<0>*)<sym> = t606;

    // 0x1405a5c54: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7221;

    // 0x1405a5c66: movzx r10d, al
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x1405a5cba: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x5f;
    *(uint8_t*)0x7fff001fedc6 = 0x5f;
    *(uint8_t*)0x7fff001fedc5 = 0xb6;
    *(uint8_t*)0x7fff001fedc4 = 0x49;
    *(uint8_t*)0x7fff001fedc3 = 0x6a;
    *(uint8_t*)0x7fff001fedc2 = 0xf0;
    *(uint8_t*)0x7fff001fedc1 = 0x73;
    *(uint64_t*)0x7fff001fedc0 = v7323;

    // 0x1405a5cc6: movzx eax, dl
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x1405a5cc9: and eax, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x1405a5cd5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t612;
    *(uint8_t*)0x7fff001fedbe = t613;
    *(uint8_t*)0x7fff001fedbd = t614;
    *(uint8_t*)0x7fff001fedbc = t615;
    *(uint8_t*)0x7fff001fedbb = t616;
    *(uint8_t*)0x7fff001fedba = t617;
    *(uint8_t*)0x7fff001fedb9 = t618;
    *(uint64_t*)0x7fff001fedb8 = v7375;

    // 0x1405a5d02: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t619;
    *(uint8_t*)0x7fff001fedfe = t620;
    *(uint8_t*)0x7fff001fedfd = t621;
    *(uint8_t*)0x7fff001fedfc = t622;
    *(uint8_t*)0x7fff001fedfb = t623;
    *(uint8_t*)0x7fff001fedfa = t624;
    *(uint8_t*)0x7fff001fedf9 = t625;
    *(uint64_t*)0x7fff001fedf8 = v7446;

    // 0x1405a5d18: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6743;

    // 0x1405a5d1f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t626;
    *(uint8_t*)0x7fff001fedf6 = t627;
    *(uint8_t*)0x7fff001fedf5 = t628;
    *(uint8_t*)0x7fff001fedf4 = t629;
    *(uint8_t*)0x7fff001fedf3 = t630;
    *(uint8_t*)0x7fff001fedf2 = t631;
    *(uint8_t*)0x7fff001fedf1 = t632;
    *(uint64_t*)0x7fff001fedf0 = v7492;

    // 0x1405a5d74: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t633;
    *(uint8_t*)0x7fff001fed66 = t634;
    *(uint8_t*)0x7fff001fed65 = t635;
    *(uint8_t*)0x7fff001fed64 = t636;
    *(uint8_t*)0x7fff001fed63 = t637;
    *(uint8_t*)0x7fff001fed62 = t638;
    *(uint8_t*)0x7fff001fed61 = t639;
    *(uint64_t*)0x7fff001fed60 = v7591;

    // 0x1405a5d83: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t640;
    *(uint8_t*)0x7fff001fee26 = t641;
    *(uint8_t*)0x7fff001fee25 = t642;
    *(uint8_t*)0x7fff001fee24 = t643;
    *(uint8_t*)0x7fff001fee23 = t644;
    *(uint8_t*)0x7fff001fee22 = t645;
    *(uint8_t*)0x7fff001fee21 = t646;
    *(uint64_t*)0x7fff001fee20 = v7612;

    // 0x1405a5d8e: mov eax, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x1405a5d91: and eax, 0xe6a26
    *(bytes<0>*)<sym> = t648;

    // 0x1405a5d96: add eax, eax
    *(bytes<0>*)<sym> = t649;

    // 0x1405a5d9d: lea esi, [r11 + rdx]
    *(bytes<0>*)<sym> = t650;

    // 0x1405a5da6: and esi, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1405a5da8: neg eax
    *(bytes<0>*)<sym> = t652;

    // 0x1405a5daa: lea ebx, [r11 + rax]
    *(bytes<0>*)<sym> = t653;

    // 0x1405a5dae: add ebx, 0x1e6a26
    *(bytes<0>*)<sym> = t654;

    // 0x1405a5db4: and ebx, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x1405a5dc4: and eax, 0x1d9b31
    *(bytes<0>*)<sym> = t656;

    // 0x1405a5dcb: cmp esi, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1405a5dd4: cmp ebx, esi
    *(bytes<0>*)<sym> = t658;

    // 0x1405a5dda: add ecx, edi
    *(bytes<0>*)<sym> = t659;

    // 0x1405a5ddc: mov r9d, edi
    *(bytes<0>*)<sym> = t660;

    // 0x1405a5ddf: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = t660;

    // 0x1405a5de7: lea r8d, [rcx + rdi]
    *(bytes<0>*)<sym> = t661;

    // 0x1405a5dee: sub r8d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x1405a5df1: sub r8d, r13d
    *(bytes<0>*)<sym> = t663;

    // 0x1405a5e04: and edx, r8d
    *(bytes<0>*)<sym> = t664;

    // 0x1405a5e07: and esi, r8d
    *(bytes<0>*)<sym> = t665;

    // 0x1405a5e18: and r14d, 0x18e884
    *(bytes<0>*)<sym> = t666;

    // 0x1405a5e22: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t667;

    // 0x1405a5e2c: mov r12d, r15d
    *(bytes<0>*)<sym> = t668;

    // 0x1405a5e2f: and r12d, r9d
    *(bytes<0>*)<sym> = t669;

    // 0x1405a5e35: cmp edx, edi
    *(bytes<0>*)<sym> = t670;

    // 0x1405a5e3b: or r12d, r9d
    *(bytes<0>*)<sym> = t671;

    // 0x1405a5e40: cmp esi, edx
    *(bytes<0>*)<sym> = t672;

    // 0x1405a5e5e: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xec;
    *(uint64_t*)0x7fff001ff008 = v7930;

    // 0x1405a5e62: add eax, r13d
    *(bytes<0>*)<sym> = t673;

    // 0x1405a5e65: neg eax
    *(bytes<0>*)<sym> = t674;

    // 0x1405a5e69: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t675;

    // 0x1405a5e71: add r12d, r8d
    *(bytes<0>*)<sym> = t676;

    // 0x1405a5e81: mov ecx, edx
    *(bytes<0>*)<sym> = t677;

    // 0x1405a5e83: and ecx, r13d
    *(bytes<0>*)<sym> = t678;

    // 0x1405a5e86: or ecx, edi
    *(bytes<0>*)<sym> = t679;

    // 0x1405a5e8d: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t680;

    // 0x1405a5e99: and esi, eax
    *(bytes<0>*)<sym> = t681;

    // 0x1405a5e9b: sub r8d, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x1405a5e9e: sub r8d, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x1405a5ea1: and eax, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x1405a5ea4: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t685;
    *(uint8_t*)0x7fff001fed92 = t686;
    *(uint8_t*)0x7fff001fed91 = t687;
    *(uint32_t*)0x7fff001fed90 = v8049;

    // 0x1405a5ebc: xor r11d, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x1405a5ec4: cmp esi, eax
    *(bytes<0>*)<sym> = t689;

    // 0x1405a5ed0: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t690;

    // 0x1405a5eea: or ecx, r14d
    *(bytes<0>*)<sym> = t691;

    // 0x1405a5eed: neg ecx
    *(bytes<0>*)<sym> = t692;

    // 0x1405a5eef: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t693;

    // 0x1405a5efb: cmp dword ptr [rbp - 0xa0], esi
    *(bytes<0>*)<sym> = t694;

    // 0x1405a5f0c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t695;
    *(uint8_t*)0x7fff001fee46 = t696;
    *(uint8_t*)0x7fff001fee45 = t697;
    *(uint8_t*)0x7fff001fee44 = t698;
    *(uint8_t*)0x7fff001fee43 = t699;
    *(uint8_t*)0x7fff001fee42 = t700;
    *(uint8_t*)0x7fff001fee41 = t701;
    *(uint64_t*)0x7fff001fee40 = v8215;

    // 0x1405a5f14: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t702;
    *(uint8_t*)0x7fff001fee4e = t703;
    *(uint8_t*)0x7fff001fee4d = t704;
    *(uint8_t*)0x7fff001fee4c = t705;
    *(uint8_t*)0x7fff001fee4b = t706;
    *(uint8_t*)0x7fff001fee4a = t707;
    *(uint8_t*)0x7fff001fee49 = t708;
    *(uint64_t*)0x7fff001fee48 = v8228;

    // 0x1405a5f20: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t709;
    *(uint8_t*)0x7fff001fee76 = t710;
    *(uint8_t*)0x7fff001fee75 = t711;
    *(uint8_t*)0x7fff001fee74 = t712;
    *(uint8_t*)0x7fff001fee73 = t713;
    *(uint8_t*)0x7fff001fee72 = t714;
    *(uint8_t*)0x7fff001fee71 = t715;
    *(uint64_t*)0x7fff001fee70 = v8241;

    // 0x1405a5f2c: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8254;

    // 0x1405a5f35: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t716;
    *(uint8_t*)0x7fff001fee96 = t717;
    *(uint8_t*)0x7fff001fee95 = t718;
    *(uint8_t*)0x7fff001fee94 = t719;
    *(uint8_t*)0x7fff001fee93 = t720;
    *(uint8_t*)0x7fff001fee92 = t721;
    *(uint8_t*)0x7fff001fee91 = t722;
    *(uint64_t*)0x7fff001fee90 = v8267;

    // 0x1405a5f41: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t723;
    *(uint8_t*)0x7fff001feece = t724;
    *(uint8_t*)0x7fff001feecd = t725;
    *(uint8_t*)0x7fff001feecc = t726;
    *(uint8_t*)0x7fff001feecb = t727;
    *(uint8_t*)0x7fff001feeca = t728;
    *(uint8_t*)0x7fff001feec9 = t729;
    *(uint64_t*)0x7fff001feec8 = v8280;

    // 0x1405a5f50: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t730;
    *(uint8_t*)0x7fff001fef2e = t731;
    *(uint8_t*)0x7fff001fef2d = t732;
    *(uint8_t*)0x7fff001fef2c = t733;
    *(uint8_t*)0x7fff001fef2b = t734;
    *(uint8_t*)0x7fff001fef2a = t735;
    *(uint8_t*)0x7fff001fef29 = t736;
    *(uint64_t*)0x7fff001fef28 = v8293;

    // 0x1405a5f5c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8306;

    // 0x1405a5f68: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t737;
    *(uint8_t*)0x7fff001fef3e = t738;
    *(uint8_t*)0x7fff001fef3d = t739;
    *(uint8_t*)0x7fff001fef3c = t740;
    *(uint8_t*)0x7fff001fef3b = t741;
    *(uint8_t*)0x7fff001fef3a = t742;
    *(uint8_t*)0x7fff001fef39 = t743;
    *(uint64_t*)0x7fff001fef38 = v8319;

    // 0x1405a5f74: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t744;
    *(uint8_t*)0x7fff001fef66 = t745;
    *(uint8_t*)0x7fff001fef65 = t746;
    *(uint8_t*)0x7fff001fef64 = t747;
    *(uint8_t*)0x7fff001fef63 = t748;
    *(uint8_t*)0x7fff001fef62 = t749;
    *(uint8_t*)0x7fff001fef61 = t750;
    *(uint64_t*)0x7fff001fef60 = v8332;

    // 0x1405a5f80: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t751;
    *(uint8_t*)0x7fff001fef96 = t752;
    *(uint8_t*)0x7fff001fef95 = t753;
    *(uint8_t*)0x7fff001fef94 = t754;
    *(uint8_t*)0x7fff001fef93 = t755;
    *(uint8_t*)0x7fff001fef92 = t756;
    *(uint8_t*)0x7fff001fef91 = t757;
    *(uint64_t*)0x7fff001fef90 = v8345;

    // 0x1405a5f88: mov qword ptr [r12 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t758;
    *(uint8_t*)0x7fff001fef9e = t759;
    *(uint8_t*)0x7fff001fef9d = t760;
    *(uint8_t*)0x7fff001fef9c = t761;
    *(uint8_t*)0x7fff001fef9b = t762;
    *(uint8_t*)0x7fff001fef9a = t763;
    *(uint8_t*)0x7fff001fef99 = t764;
    *(uint64_t*)0x7fff001fef98 = v7581;

    // 0x1405a5f98: movzx eax, cl
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x1405a5fd8: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t767;
    *(uint8_t*)0x7fff001fefb6 = t768;
    *(uint8_t*)0x7fff001fefb5 = t769;
    *(uint8_t*)0x7fff001fefb4 = t770;
    *(uint8_t*)0x7fff001fefb3 = t771;
    *(uint8_t*)0x7fff001fefb2 = t772;
    *(uint8_t*)0x7fff001fefb1 = t773;
    *(uint64_t*)0x7fff001fefb0 = v8470;

    // 0x1405a602c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8559;

    // 0x1405a6076: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8637;

    // 0x1405a60ae: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8690;

    // 0x14047eaee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x14047eaf3;

    // 0x14047eafb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x14047eaff;

    // 0x14008ec7c: push r14
    *(uint8_t*)0x7fff001feff7 = t774;
    *(uint8_t*)0x7fff001feff6 = t775;
    *(uint8_t*)0x7fff001feff5 = t776;
    *(uint8_t*)0x7fff001feff4 = t777;
    *(uint8_t*)0x7fff001feff3 = t778;
    *(uint8_t*)0x7fff001feff2 = t779;
    *(uint8_t*)0x7fff001feff1 = t780;
    *(uint64_t*)0x7fff001feff0 = v8917;

    // 0x14008ec7e: push rsi
    *(uint8_t*)0x7fff001fefef = t781;
    *(uint8_t*)0x7fff001fefee = t782;
    *(uint8_t*)0x7fff001fefed = t783;
    *(uint8_t*)0x7fff001fefec = t784;
    *(uint8_t*)0x7fff001fefeb = t785;
    *(uint8_t*)0x7fff001fefea = t786;
    *(uint8_t*)0x7fff001fefe9 = t787;
    *(uint64_t*)0x7fff001fefe8 = v8925;

    // 0x14008ec7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t788;
    *(uint8_t*)0x7fff001fefe6 = t789;
    *(uint8_t*)0x7fff001fefe5 = t790;
    *(uint8_t*)0x7fff001fefe4 = t791;
    *(uint8_t*)0x7fff001fefe3 = t792;
    *(uint8_t*)0x7fff001fefe2 = t793;
    *(uint8_t*)0x7fff001fefe1 = t794;
    *(uint64_t*)0x7fff001fefe0 = v8957;

    // 0x14008ec80: push rbx
    *(uint8_t*)0x7fff001fefdf = t795;
    *(uint8_t*)0x7fff001fefde = t796;
    *(uint8_t*)0x7fff001fefdd = t797;
    *(uint8_t*)0x7fff001fefdc = t798;
    *(uint8_t*)0x7fff001fefdb = t799;
    *(uint8_t*)0x7fff001fefda = t800;
    *(uint8_t*)0x7fff001fefd9 = t801;
    *(uint64_t*)0x7fff001fefd8 = v8955;

    // 0x14008ecc1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff06f = t802;
    *(uint8_t*)0x7fff001ff06e = t803;
    *(uint8_t*)0x7fff001ff06d = t804;
    *(uint8_t*)0x7fff001ff06c = t805;
    *(uint8_t*)0x7fff001ff06b = t806;
    *(uint8_t*)0x7fff001ff06a = t807;
    *(uint8_t*)0x7fff001ff069 = t808;
    *(uint64_t*)0x7fff001ff068 = v9041;

    // 0x14008ecfc: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xec;
    *(uint64_t*)0x7fff001fefa8 = 0x14008ecfe;

    // 0xcb892ccad70adfc4: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t809;
    *(uint8_t*)0xcb892ccad70adfc4 = t809;

    // 0xcb892ccad70adfc6: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t810;
    *(uint8_t*)0xcb892ccad70adfc4 = t810;

    // 0xcb892ccad70adfc8: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t811;
    *(uint8_t*)0xcb892ccad70adfc4 = t811;

    // 0xcb892ccad70adfca: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t812;
    *(uint8_t*)0xcb892ccad70adfc4 = t812;

    // 0xcb892ccad70adfcc: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t813;
    *(uint8_t*)0xcb892ccad70adfc4 = t813;

    // 0xcb892ccad70adfce: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t814;
    *(uint8_t*)0xcb892ccad70adfc4 = t814;

    // 0xcb892ccad70adfd0: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t815;
    *(uint8_t*)0xcb892ccad70adfc4 = t815;

    // 0xcb892ccad70adfd2: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t816;
    *(uint8_t*)0xcb892ccad70adfc4 = t816;

    // 0xcb892ccad70adfd4: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t817;
    *(uint8_t*)0xcb892ccad70adfc4 = t817;

    // 0xcb892ccad70adfd6: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t818;
    *(uint8_t*)0xcb892ccad70adfc4 = t818;

    // 0xcb892ccad70adfd8: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t819;
    *(uint8_t*)0xcb892ccad70adfc4 = t819;

    // 0xcb892ccad70adfda: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t820;
    *(uint8_t*)0xcb892ccad70adfc4 = t820;

    // 0xcb892ccad70adfdc: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t821;
    *(uint8_t*)0xcb892ccad70adfc4 = t821;

    // 0xcb892ccad70adfde: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t822;
    *(uint8_t*)0xcb892ccad70adfc4 = t822;

    // 0xcb892ccad70adfe0: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t823;
    *(uint8_t*)0xcb892ccad70adfc4 = t823;

    // 0xcb892ccad70adfe2: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t824;
    *(uint8_t*)0xcb892ccad70adfc4 = t824;

    // 0xcb892ccad70adfe4: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t825;
    *(uint8_t*)0xcb892ccad70adfc4 = t825;

    // 0xcb892ccad70adfe6: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t826;
    *(uint8_t*)0xcb892ccad70adfc4 = t826;

    // 0xcb892ccad70adfe8: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t827;
    *(uint8_t*)0xcb892ccad70adfc4 = t827;

    // 0xcb892ccad70adfea: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t828;
    *(uint8_t*)0xcb892ccad70adfc4 = t828;

    // 0xcb892ccad70adfec: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t829;
    *(uint8_t*)0xcb892ccad70adfc4 = t829;

    // 0xcb892ccad70adfee: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t830;
    *(uint8_t*)0xcb892ccad70adfc4 = t830;

    // 0xcb892ccad70adff0: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t831;
    *(uint8_t*)0xcb892ccad70adfc4 = t831;

    // 0xcb892ccad70adff2: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t832;
    *(uint8_t*)0xcb892ccad70adfc4 = t832;

    // 0xcb892ccad70adff4: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t833;
    *(uint8_t*)0xcb892ccad70adfc4 = t833;

    // 0xcb892ccad70adff6: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t834;
    *(uint8_t*)0xcb892ccad70adfc4 = t834;

    // 0xcb892ccad70adff8: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t835;
    *(uint8_t*)0xcb892ccad70adfc4 = t835;

    // 0xcb892ccad70adffa: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t836;
    *(uint8_t*)0xcb892ccad70adfc4 = t836;

    // 0xcb892ccad70adffc: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t837;
    *(uint8_t*)0xcb892ccad70adfc4 = t837;

    // 0xcb892ccad70adffe: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t838;
    *(uint8_t*)0xcb892ccad70adfc4 = t838;

    // 0xcb892ccad70ae000: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t839;
    *(uint8_t*)0xcb892ccad70adfc4 = t839;

    // 0xcb892ccad70ae002: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t840;
    *(uint8_t*)0xcb892ccad70adfc4 = t840;

    // 0xcb892ccad70ae004: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t841;
    *(uint8_t*)0xcb892ccad70adfc4 = t841;

    // 0xcb892ccad70ae006: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t842;
    *(uint8_t*)0xcb892ccad70adfc4 = t842;

    // 0xcb892ccad70ae008: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t843;
    *(uint8_t*)0xcb892ccad70adfc4 = t843;

    // 0xcb892ccad70ae00a: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t844;
    *(uint8_t*)0xcb892ccad70adfc4 = t844;

    // 0xcb892ccad70ae00c: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t845;
    *(uint8_t*)0xcb892ccad70adfc4 = t845;

    // 0xcb892ccad70ae00e: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t846;
    *(uint8_t*)0xcb892ccad70adfc4 = t846;

    // 0xcb892ccad70ae010: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t847;
    *(uint8_t*)0xcb892ccad70adfc4 = t847;

    // 0xcb892ccad70ae012: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t848;
    *(uint8_t*)0xcb892ccad70adfc4 = t848;

    // 0xcb892ccad70ae014: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t849;
    *(uint8_t*)0xcb892ccad70adfc4 = t849;

    // 0xcb892ccad70ae016: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t850;
    *(uint8_t*)0xcb892ccad70adfc4 = t850;

    // 0xcb892ccad70ae018: add byte ptr [rax], al
    *(uint8_t*)0xcb892ccad70adfc4 = t851;
    *(uint8_t*)0xcb892ccad70adfc4 = t851;
```
