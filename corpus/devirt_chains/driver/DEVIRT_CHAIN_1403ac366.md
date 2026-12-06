# Devirtualized pseudocode — chain driver_1403ac366

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac366` |
| seed | `0x3129d58374213dcf` |
| insns_emulated | `3732` |
| expected_insns | `1289` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cd2d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1176 |
| raw mem_writes | 6309 |
| stmts after lifting | 2807 |
| constant-only writes before fold | 1636 |
| constant-only writes after fold  | 1636 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 895 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.87 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cd2f
```

## CSE common sub-expressions

```
    t1 = (v4725 ^ v4721)
    t2 = (v4727 * v4721)
    t3 = (v4738 >> 0x3c)
    t4 = (v4747 >> 0x20)
    t5 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
    t6 = (v4756 ^ v4734)
    t7 = (v4786 * v4721)
    t8 = (v4801 ^ v4799)
    t9 = (v4803 * v4799)
   t10 = (v4814 >> 0x3c)
   t11 = (v4823 >> 0x20)
   t12 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
   t13 = (v4841 ^ v4839)
   t14 = (v4843 * v4839)
   t15 = (v4854 >> 0x3c)
   t16 = (v4863 >> 0x20)
   t17 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t18 = (v4832 ^ v4810)
   t19 = (v4879 * v4799)
   t20 = (v4872 ^ v4850)
   t21 = (v4890 * v4839)
   t22 = (v4797 ^ v4886)
   t23 = (v4919 + v4901)
   t24 = (v4897 ^ v4886)
   t25 = concat(0x0, ((v4951 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v4955)
   t27 = (v4967 ^ v4965)
   t28 = (v4969 * v4965)
   t29 = (v4980 >> 0x3c)
   t30 = (v4989 >> 0x20)
   t31 = (v4991 >> (zext<64>(extract<7:0>(v4982)) & 0x3f))
   t32 = (v4998 ^ v4976)
   t33 = (v5005 * v4965)
   t34 = (v5012 ^ v4886)
   t35 = concat(0x0, ((v5038 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v5042)
   t37 = (v5054 ^ v5052)
   t38 = (v5056 * v5052)
   t39 = (v5067 >> 0x3c)
   t40 = (v5076 >> 0x20)
   t41 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
   t42 = (v5085 ^ v5063)
   t43 = (v5092 * v5052)
   t44 = (v5099 ^ v4886)
   t45 = zext<?>(v5110)
   t46 = concat(0x0, ((v5133 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5417)
   t48 = (v4921 * v5418)
   t49 = (v5451 - v5436)
   t50 = (v5474 + v5436)
   t51 = (v5666 - v5673)
   t52 = (v5689 + v5681)
   t53 = -(v5850)
   t54 = (v5860 - v5703)
   t55 = (v6244 - v5887)
   t56 = (v6258 + v6248)
   t57 = (v5852 - v5887)
   t58 = (v6294 + v6286)
   t59 = (v6791 - v5703)
   t60 = (v6793 - v6246)
   t61 = (v6801 - v6432)
   t62 = (v6825 + v6817)
   t63 = (v5703 + v2792)
   t64 = (v6835 + v6246)
   t65 = (v6851 + v6432)
   t66 = (v6867 + v6859)
   t67 = (v6950 - v6943)
   t68 = (v6943 + v7022)
   t69 = (v7028 - v7022)
   t70 = (v7059 + v7036)
   t71 = (v7152 - v7150)
   t72 = (v7211 + v7150)
   t73 = (v7234 - v6939)
   t74 = concat(extract<63:8>(v7150), 0x1)
   t75 = concat(extract<63:8>(v7215), 0x0)
   t76 = (v7300 - v7302)
   t77 = (v7312 + v7302)
   t78 = (v7339 + v6939)
   t79 = zext<?>(v7483)
   t80 = zext<?>(v7491)
   t81 = zext<?>(v7498)
   t82 = zext<?>(v7509)
   t83 = zext<?>(v7512)
   t84 = zext<?>(v7520)
   t85 = zext<?>(v7528)
   t86 = (v7545 >> 0x15)
   t87 = zext<?>(v7554)
   t88 = zext<?>(v7557)
   t89 = zext<?>(v7565)
   t90 = zext<?>(v7568)
   t91 = concat(0x0, (((~(v7585) & ~(v7589)) == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, (((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7617)
   t94 = zext<?>(v7628)
   t95 = zext<?>(v7637)
   t96 = (v7638 << 0x15)
   t97 = (v7529 | v7648)
   t98 = zext<?>(v7662)
   t99 = zext<?>(v7670)
  t100 = (v7481 >> 0x2a)
  t101 = zext<?>(v7685)
  t102 = zext<?>(v7688)
  t103 = zext<?>(v7723)
  t104 = zext<?>(v7726)
  t105 = concat(0x0, (((~(v7743) & ~(v7747)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v7775)
  t107 = concat(0x0, ((v7796 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v7800)
  t109 = zext<?>(v7803)
  t110 = zext<?>(v7811)
  t111 = concat(0x0, (((~(v7828) & ~(v7832)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7836)
  t113 = zext<?>(v7839)
  t114 = zext<?>(v7848)
  t115 = concat(0x0, ((v7869 == 1) ? 0x1 : 0x0))
  t116 = (v7873 & v7655)
  t117 = zext<?>(v7882)
  t118 = zext<?>(v7885)
  t119 = zext<?>(v7893)
  t120 = zext<?>(v7901)
  t121 = zext<?>(v7912)
  t122 = zext<?>(v7920)
  t123 = zext<?>(v7929)
  t124 = zext<?>(v7938)
  t125 = (v7930 << 0x2a)
  t126 = (v7875 | v7946)
  t127 = (v7969 >> 0x3f)
  t128 = zext<?>(v7978)
  t129 = concat(extract<63:8>(v7979), extract<7:0>(v7971))
  t130 = concat(extract<63:8>(v7988), (extract<7:0>(v7988) ^ extract<7:0>(v7971)))
  t131 = concat(extract<63:8>(v7979), (((~(v8004) & ~(v8008)) == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((v7796 == 1) ? 0x1 : 0x0) & v7772))
  t133 = concat(0x0, ((((~(v7743) & ~(v7747)) == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & v7772)))
  t134 = zext<?>(v8026)
  t135 = concat(0x0, ((v8040 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((v8040 == 1) ? 0x1 : 0x0) & ((((~(v7743) & ~(v7747)) == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & v7772))))
  t137 = concat(0x0, ((((v8040 == 1) ? 0x1 : 0x0) & ((((~(v7743) & ~(v7747)) == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & v7772))) | (((~(v8004) & ~(v8008)) == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, (((((v8040 == 1) ? 0x1 : 0x0) & ((((~(v7743) & ~(v7747)) == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & v7772))) | (((~(v8004) & ~(v8008)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7988) ^ extract<7:0>(v7971))))
  t139 = concat(extract<63:8>(v7988), (((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((v7869 == 1) ? 0x1 : 0x0) & (((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0)))
  t141 = concat(0x0, ((((~(v7828) & ~(v7832)) == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & (((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0))))
  t142 = zext<?>(v8195)
  t143 = zext<?>(v8204)
  t144 = concat(0x0, ((v8218 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((v8218 == 1) ? 0x1 : 0x0) & ((((~(v7828) & ~(v7832)) == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & (((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0)))))
  t146 = concat(0x0, ((((v8218 == 1) ? 0x1 : 0x0) & ((((~(v7828) & ~(v7832)) == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & (((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0)))) | (((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((v8218 == 1) ? 0x1 : 0x0) & ((((~(v7828) & ~(v7832)) == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & (((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0)))) | (((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0)) ^ (((((v8040 == 1) ? 0x1 : 0x0) & ((((~(v7743) & ~(v7747)) == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & v7772))) | (((~(v8004) & ~(v8008)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7988) ^ extract<7:0>(v7971)))))
  t148 = zext<?>(v8244)
  t149 = (v8245 << 0x3f)
  t150 = ((extract<0:0>((v7953 >> 0x3f)) == 0) ? v7953 : (v7953 & (v7953 - 0x8000000000000000)))
  t151 = (v8255 | v8247)
  t152 = (v8264 - v8257)
  t153 = (v8274 + v8257)
  t154 = (v8332 * v8340)
  t155 = (v8310 - v8342)
  t156 = (v8346 - v8362)
  t157 = (v8366 + v4663)
  t158 = (v8342 + v8301)
  t159 = (v8390 + v8362)
  t160 = (v8382 - v8408)
  t161 = (v8398 + v8408)
  t162 = (v8428 + v8420)
  t163 = (v8430 + v8440)
  t164 = (v8463 - v8465)
  t165 = (v8477 + v8465)
  t166 = (v8500 - v8502)
  t167 = (v8512 + v8502)
  t168 = (v8535 - v8537)
  t169 = (v8547 + v8537)
  t170 = (v8581 - v8257)
  t171 = (v8595 - v8257)
  t172 = (v8605 + v8623)
  t173 = (v8615 - v8623)
  t174 = (v8643 + v8627)
  t175 = concat(extract<63:8>(v8647), 0x0)
  t176 = concat(extract<63:8>(v8668), 0x0)
  t177 = (v8666 - v8672)
  t178 = (v8682 * v8340)
  t179 = (v8672 + v8684)
  t180 = -(v8688)
  t181 = (v8674 - v8684)
  t182 = (v8688 + v8708)
  t183 = (v8712 - v8708)
  t184 = (v8745 + v8720)
  t185 = zext<?>(v8768)
  t186 = zext<?>(v8771)
  t187 = zext<?>(v8779)
  t188 = (v8798 + v4901)
  t189 = zext<?>(v8930)
  t190 = zext<?>(v8935)
  t191 = zext<?>(v8940)
  t192 = zext<?>(v8949)
  t193 = zext<?>(v8981)
  t194 = zext<?>(v8990)
  t195 = zext<?>(v8999)
  t196 = zext<?>(v9014)
  t197 = (v8806 >> 0x20)
  t198 = zext<?>(v9057)
  t199 = zext<?>(v9066)
  t200 = zext<?>(v9071)
  t201 = zext<?>(v9087)
  t202 = zext<?>(v9107)
  t203 = zext<?>(v9116)
  t204 = zext<?>(v9125)
  t205 = (v9380 * v9382)
  t206 = (v9388 + v9384)
  t207 = (v9384 - v9398)
  t208 = (v9410 + v9402)
  t209 = (v9402 - v9420)
  t210 = (v9432 + v9424)
  t211 = (v9382 * v9446)
  t212 = (v9424 - v9442)
  t213 = (v9452 + v9446)
  t214 = (v9448 + v9032)
  t215 = (v9472 + v9398)
  t216 = (v9480 + v9420)
  t217 = (v9488 + v9442)
  t218 = (v9504 + v8075)
  t219 = (v9520 + v9512)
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
  t304 = extract<63:56>(v2805)
  t305 = extract<55:48>(v2805)
  t306 = extract<47:40>(v2805)
  t307 = extract<39:32>(v2805)
  t308 = extract<31:24>(v2805)
  t309 = extract<23:16>(v2805)
  t310 = extract<15:8>(v2805)
  t311 = extract<63:56>(v2948)
  t312 = extract<55:48>(v2948)
  t313 = extract<47:40>(v2948)
  t314 = extract<39:32>(v2948)
  t315 = extract<31:24>(v2948)
  t316 = extract<23:16>(v2948)
  t317 = extract<15:8>(v2948)
  t318 = extract<63:56>(v2989)
  t319 = extract<55:48>(v2989)
  t320 = extract<47:40>(v2989)
  t321 = extract<39:32>(v2989)
  t322 = extract<31:24>(v2989)
  t323 = extract<23:16>(v2989)
  t324 = extract<15:8>(v2989)
  t325 = extract<63:56>(v3002)
  t326 = extract<55:48>(v3002)
  t327 = extract<47:40>(v3002)
  t328 = extract<39:32>(v3002)
  t329 = extract<31:24>(v3002)
  t330 = extract<23:16>(v3002)
  t331 = extract<15:8>(v3002)
  t332 = extract<63:56>(v3054)
  t333 = extract<55:48>(v3054)
  t334 = extract<47:40>(v3054)
  t335 = extract<39:32>(v3054)
  t336 = extract<31:24>(v3054)
  t337 = extract<23:16>(v3054)
  t338 = extract<15:8>(v3054)
  t339 = extract<63:56>(v3080)
  t340 = extract<55:48>(v3080)
  t341 = extract<47:40>(v3080)
  t342 = extract<39:32>(v3080)
  t343 = extract<31:24>(v3080)
  t344 = extract<23:16>(v3080)
  t345 = extract<15:8>(v3080)
  t346 = extract<63:56>(v3093)
  t347 = extract<55:48>(v3093)
  t348 = extract<47:40>(v3093)
  t349 = extract<39:32>(v3093)
  t350 = extract<31:24>(v3093)
  t351 = extract<23:16>(v3093)
  t352 = extract<15:8>(v3093)
  t353 = extract<63:56>(v3106)
  t354 = extract<55:48>(v3106)
  t355 = extract<47:40>(v3106)
  t356 = extract<39:32>(v3106)
  t357 = extract<31:24>(v3106)
  t358 = extract<23:16>(v3106)
  t359 = extract<15:8>(v3106)
  t360 = extract<63:56>(v3119)
  t361 = extract<55:48>(v3119)
  t362 = extract<47:40>(v3119)
  t363 = extract<39:32>(v3119)
  t364 = extract<31:24>(v3119)
  t365 = extract<23:16>(v3119)
  t366 = extract<15:8>(v3119)
  t367 = extract<63:56>(v3132)
  t368 = extract<55:48>(v3132)
  t369 = extract<47:40>(v3132)
  t370 = extract<39:32>(v3132)
  t371 = extract<31:24>(v3132)
  t372 = extract<23:16>(v3132)
  t373 = extract<15:8>(v3132)
  t374 = extract<63:56>(v4901)
  t375 = extract<55:48>(v4901)
  t376 = extract<47:40>(v4901)
  t377 = extract<39:32>(v4901)
  t378 = extract<31:24>(v4901)
  t379 = extract<23:16>(v4901)
  t380 = extract<15:8>(v4901)
  t381 = (v4929 - v4936)
  t382 = extract<31:0>(v4953)
  t383 = ((v4951 == 1) ? 0x1 : 0x0)
  t384 = (v5016 - v5023)
  t385 = extract<31:0>(v5040)
  t386 = ((v5038 == 1) ? 0x1 : 0x0)
  t387 = (v5042 & v4955)
  t388 = (v5103 - v5118)
  t389 = ((v5133 == 1) ? 0x1 : 0x0)
  t390 = extract<31:0>(v5135)
  t391 = (v5110 & extract<31:0>(v5135))
  t392 = extract<63:56>(v5418)
  t393 = extract<55:48>(v5418)
  t394 = extract<47:40>(v5418)
  t395 = extract<39:32>(v5418)
  t396 = extract<31:24>(v5417)
  t397 = extract<23:16>(v5417)
  t398 = extract<15:8>(v5417)
  t399 = extract<63:56>(v6892)
  t400 = extract<55:48>(v6892)
  t401 = extract<47:40>(v6892)
  t402 = extract<39:32>(v6892)
  t403 = extract<31:24>(v6892)
  t404 = extract<23:16>(v6892)
  t405 = extract<15:8>(v6892)
  t406 = extract<63:56>(v7063)
  t407 = extract<55:48>(v7063)
  t408 = extract<47:40>(v7063)
  t409 = extract<39:32>(v7063)
  t410 = extract<31:24>(v7063)
  t411 = extract<23:16>(v7063)
  t412 = extract<15:8>(v7063)
  t413 = extract<63:56>(v7215)
  t414 = extract<55:48>(v7215)
  t415 = extract<47:40>(v7215)
  t416 = extract<39:32>(v7215)
  t417 = extract<31:24>(v7215)
  t418 = extract<23:16>(v7215)
  t419 = extract<15:8>(v7215)
  t420 = extract<63:56>(v7316)
  t421 = extract<55:48>(v7316)
  t422 = extract<47:40>(v7316)
  t423 = extract<39:32>(v7316)
  t424 = extract<31:24>(v7316)
  t425 = extract<23:16>(v7316)
  t426 = extract<15:8>(v7316)
  t427 = extract<63:56>(v7343)
  t428 = extract<55:48>(v7343)
  t429 = extract<47:40>(v7343)
  t430 = extract<39:32>(v7343)
  t431 = extract<31:24>(v7343)
  t432 = extract<23:16>(v7343)
  t433 = extract<15:8>(v7343)
  t434 = (0xbe97d20c | extract<31:0>(v7481))
  t435 = extract<31:0>((v6939 + v7481))
  t436 = (v7491 - v7483)
  t437 = extract<31:0>(v7481)
  t438 = (v7509 & 0x1fffff)
  t439 = (v7491 & 0x1fffff)
  t440 = (v7498 & 0x1fffff)
  t441 = extract<31:0>(v7547)
  t442 = (v7554 & 0x1fffff)
  t443 = extract<31:0>((v7538 + v7547))
  t444 = (extract<31:0>(v7547) | 0xc6a965f4)
  t445 = (v7512 - v7520)
  t446 = (v7528 - v7520)
  t447 = extract<31:0>(v7608)
  t448 = (v7565 + extract<31:0>(v7591))
  t449 = (v7617 - v7568)
  t450 = (v7628 - extract<31:0>(v7608))
  t451 = (v7617 & 0x1fffff)
  t452 = (v7637 & 0x1fffff)
  t453 = extract<31:0>(v7678)
  t454 = (v7685 & 0x1fffff)
  t455 = extract<31:24>(v7688)
  t456 = extract<23:16>(v7688)
  t457 = extract<15:8>(v7688)
  t458 = extract<31:0>((v7705 + v7678))
  t459 = (extract<31:0>(v7678) | 0x14ae35)
  t460 = (v7557 - v7662)
  t461 = extract<31:0>(v7591)
  t462 = (0xc6a965f4 + extract<31:0>(v7591))
  t463 = (v7775 & 0x1fffff)
  t464 = extract<31:0>(v7798)
  t465 = (v7800 & extract<31:0>(v7591))
  t466 = (v7803 | extract<31:0>(v7749))
  t467 = (v7670 - v7662)
  t468 = (v7568 + v7836)
  t469 = -(v7839)
  t470 = (v7848 & 0x1fffff)
  t471 = extract<31:0>(v7871)
  t472 = (v7882 & v7836)
  t473 = (v7885 | extract<31:0>(v7834))
  t474 = (v7723 + v7811)
  t475 = (v7901 & 0x1fffff)
  t476 = (v7901 - v7726)
  t477 = (v7920 - v7893)
  t478 = (0x1fffff & v7929)
  t479 = extract<31:0>(v7971)
  t480 = (v7688 - v7912)
  t481 = (v7811 + 0x14ae35)
  t482 = (v8026 & 0x1fffff)
  t483 = (v7938 - v7912)
  t484 = extract<63:56>(v8075)
  t485 = extract<55:48>(v8075)
  t486 = extract<47:40>(v8075)
  t487 = extract<39:32>(v8075)
  t488 = extract<31:24>(v8075)
  t489 = extract<23:16>(v8075)
  t490 = extract<15:8>(v8075)
  t491 = extract<63:56>(v8088)
  t492 = extract<55:48>(v8088)
  t493 = extract<47:40>(v8088)
  t494 = extract<39:32>(v8088)
  t495 = extract<31:24>(v8088)
  t496 = extract<23:16>(v8088)
  t497 = extract<15:8>(v8088)
  t498 = extract<63:56>(v8101)
  t499 = extract<55:48>(v8101)
  t500 = extract<47:40>(v8101)
  t501 = extract<39:32>(v8101)
  t502 = extract<31:24>(v8101)
  t503 = extract<23:16>(v8101)
  t504 = extract<15:8>(v8101)
  t505 = extract<63:56>(v8127)
  t506 = extract<55:48>(v8127)
  t507 = extract<47:40>(v8127)
  t508 = extract<39:32>(v8127)
  t509 = extract<31:24>(v8127)
  t510 = extract<23:16>(v8127)
  t511 = extract<15:8>(v8127)
  t512 = extract<63:56>(v8140)
  t513 = extract<55:48>(v8140)
  t514 = extract<47:40>(v8140)
  t515 = extract<39:32>(v8140)
  t516 = extract<31:24>(v8140)
  t517 = extract<23:16>(v8140)
  t518 = extract<15:8>(v8140)
  t519 = (v7893 + v7726)
  t520 = -(v8195)
  t521 = (v8204 & 0x1fffff)
  t522 = (((((v8218 == 1) ? 0x1 : 0x0) & ((((~(v7828) & ~(v7832)) == 1) ? 0x1 : 0x0) | (((v7869 == 1) ? 0x1 : 0x0) & (((~(v7602) & ~(v7606)) == 1) ? 0x1 : 0x0)))) | (((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0)) ^ (((((v8040 == 1) ? 0x1 : 0x0) & ((((~(v7743) & ~(v7747)) == 1) ? 0x1 : 0x0) | (((v7796 == 1) ? 0x1 : 0x0) & v7772))) | (((~(v8004) & ~(v8008)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7988) ^ extract<7:0>(v7971))))
  t523 = zext<?>(v8243)
  t524 = extract<63:56>(v8278)
  t525 = extract<55:48>(v8278)
  t526 = extract<47:40>(v8278)
  t527 = extract<39:32>(v8278)
  t528 = extract<31:24>(v8278)
  t529 = extract<23:16>(v8278)
  t530 = extract<15:8>(v8278)
  t531 = extract<63:56>(v8444)
  t532 = extract<55:48>(v8444)
  t533 = extract<47:40>(v8444)
  t534 = extract<39:32>(v8444)
  t535 = extract<31:24>(v8444)
  t536 = extract<23:16>(v8444)
  t537 = extract<15:8>(v8444)
  t538 = extract<63:56>(v8481)
  t539 = extract<55:48>(v8481)
  t540 = extract<47:40>(v8481)
  t541 = extract<39:32>(v8481)
  t542 = extract<31:24>(v8481)
  t543 = extract<23:16>(v8481)
  t544 = extract<15:8>(v8481)
  t545 = extract<63:56>(v8516)
  t546 = extract<55:48>(v8516)
  t547 = extract<47:40>(v8516)
  t548 = extract<39:32>(v8516)
  t549 = extract<31:24>(v8516)
  t550 = extract<23:16>(v8516)
  t551 = extract<15:8>(v8516)
  t552 = extract<63:56>(v8551)
  t553 = extract<55:48>(v8551)
  t554 = extract<47:40>(v8551)
  t555 = extract<39:32>(v8551)
  t556 = extract<31:24>(v8551)
  t557 = extract<23:16>(v8551)
  t558 = extract<15:8>(v8551)
  t559 = extract<63:56>(v8647)
  t560 = extract<55:48>(v8647)
  t561 = extract<47:40>(v8647)
  t562 = extract<39:32>(v8647)
  t563 = extract<31:24>(v8647)
  t564 = extract<23:16>(v8647)
  t565 = extract<15:8>(v8647)
  t566 = extract<63:56>(v8749)
  t567 = extract<55:48>(v8749)
  t568 = extract<47:40>(v8749)
  t569 = extract<39:32>(v8749)
  t570 = extract<31:24>(v8749)
  t571 = extract<23:16>(v8749)
  t572 = extract<15:8>(v8749)
  t573 = (v8768 & extract<31:0>(v4953))
  t574 = (v8771 & extract<31:0>(v5040))
  t575 = extract<31:24>(v8779)
  t576 = extract<23:16>(v8779)
  t577 = extract<15:8>(v8779)
  t578 = extract<7:0>(v8779)
  t579 = extract<31:0>((v8922 + v8806))
  t580 = (v8930 * v8779)
  t581 = (0xa0d60681 - v8935)
  t582 = (v8935 + 0x4a8fd858)
  t583 = (v8940 + 0x90d6f77b)
  t584 = (v8981 - v8940)
  t585 = (v8949 + v8940)
  t586 = (v8999 + 0x149a2127)
  t587 = extract<31:24>(v9014)
  t588 = extract<23:16>(v9014)
  t589 = extract<15:8>(v9014)
  t590 = (extract<31:0>(v9050) - 0xe01d4da2)
  t591 = (v9057 * v8779)
  t592 = (v9066 + 0xe01d4da2)
  t593 = -(v9071)
  t594 = (0xe3a8a7f2 - v9071)
  t595 = (v9071 + v9087)
  t596 = (v9107 - v9087)
  t597 = extract<31:24>(v9116)
  t598 = extract<23:16>(v9116)
  t599 = extract<15:8>(v9116)
  t600 = extract<7:0>(v9116)
  t601 = extract<7:0>(v9588)
  t602 = (0x2 * extract<7:0>(v9588))
  t603 = (0x3 * extract<7:0>(v9588))
  t604 = (0x4 * extract<7:0>(v9588))
  t605 = (0x5 * extract<7:0>(v9588))
  t606 = (0x6 * extract<7:0>(v9588))
  t607 = (0x7 * extract<7:0>(v9588))
  t608 = (0x8 * extract<7:0>(v9588))
  t609 = (0x9 * extract<7:0>(v9588))
  t610 = (0xa * extract<7:0>(v9588))
  t611 = (0xb * extract<7:0>(v9588))
  t612 = (0xc * extract<7:0>(v9588))
  t613 = (0xd * extract<7:0>(v9588))
  t614 = (0xe * extract<7:0>(v9588))
  t615 = (0xf * extract<7:0>(v9588))
  t616 = (0x10 * extract<7:0>(v9588))
  t617 = (0x11 * extract<7:0>(v9588))
  t618 = (0x12 * extract<7:0>(v9588))
  t619 = (0x13 * extract<7:0>(v9588))
  t620 = (0x14 * extract<7:0>(v9588))
  t621 = (0x15 * extract<7:0>(v9588))
  t622 = (0x16 * extract<7:0>(v9588))
  t623 = (0x17 * extract<7:0>(v9588))
  t624 = (0x18 * extract<7:0>(v9588))
  t625 = (0x19 * extract<7:0>(v9588))
  t626 = (0x1a * extract<7:0>(v9588))
  t627 = (0x1b * extract<7:0>(v9588))
  t628 = (0x1c * extract<7:0>(v9588))
  t629 = (0x1d * extract<7:0>(v9588))
  t630 = (0x1e * extract<7:0>(v9588))
  t631 = (0x1f * extract<7:0>(v9588))
  t632 = (0x20 * extract<7:0>(v9588))
  t633 = (0x21 * extract<7:0>(v9588))
  t634 = (0x22 * extract<7:0>(v9588))
  t635 = (0x23 * extract<7:0>(v9588))
  t636 = (0x24 * extract<7:0>(v9588))
  t637 = (0x25 * extract<7:0>(v9588))
  t638 = (0x26 * extract<7:0>(v9588))
  t639 = (0x27 * extract<7:0>(v9588))
  t640 = (0x28 * extract<7:0>(v9588))
  t641 = (0x29 * extract<7:0>(v9588))
  t642 = (0x2a * extract<7:0>(v9588))
  t643 = (0x2b * extract<7:0>(v9588))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a04cdf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14269e8b7: mov rbp, rsp
    rbp = v2770;

    // 0x14269e8c1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14269e8cc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14269e8d8: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14269e8e0: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14269e920: mov rdi, rsi
    rdi = v2864;

    // 0x14269e92a: mov rcx, r13
    rcx = v2868;

    // 0x14269e930: mov rdx, rcx
    rdx = v2872;

    // 0x14269e943: imul rsi, rdi
    rsi = v2892;

    // 0x14269e947: mov r15, rdi
    r15 = v2866;

    // 0x14269e96d: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14269e97d: mov rbx, r9
    rbx = v2961;

    // 0x14269e98d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14269e999: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14269e9a5: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14269e9d2: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14269e9e1: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14269e9f0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14269e9ff: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14269ea0e: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14269ea1d: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14269ea2c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14269ea77: mov rax, rcx
    rax = v2872;

    // 0x14269ea91: imul rsi, rax
    rsi = v3200;

    // 0x14269ead0: mov rdx, rcx
    rdx = v2872;

    // 0x14269eae3: imul rsi, rax
    rsi = v3292;

    // 0x14269eafe: mov rdx, rcx
    rdx = v2872;

    // 0x14269eb11: imul rsi, rax
    rsi = v3352;

    // 0x14269eb2c: mov rdx, rcx
    rdx = v2872;

    // 0x14269eb3f: imul rsi, rax
    rsi = v3412;

    // 0x14269eb5a: mov rdx, rcx
    rdx = v2872;

    // 0x14269eb6d: imul rsi, rax
    rsi = v3472;

    // 0x14269eb88: mov rdx, rcx
    rdx = v2872;

    // 0x14269eb9b: imul rsi, rax
    rsi = v3532;

    // 0x14269ebb6: mov rdx, rcx
    rdx = v2872;

    // 0x14269ebc9: imul rsi, rax
    rsi = v3592;

    // 0x14269ebe4: mov rdx, rcx
    rdx = v2872;

    // 0x14269ebf7: imul rsi, rax
    rsi = v3652;

    // 0x14269ec05: mov rax, r8
    rax = v3015;

    // 0x14269ec2f: imul rdx, r15
    rdx = v3720;

    // 0x14269ec79: imul rbx, r9
    rbx = v3820;

    // 0x14269ec9d: imul rax, r15
    rax = v3859;

    // 0x14269ecdb: imul rdx, r9
    rdx = v3906;

    // 0x14269ecf6: mov r15, rdx
    r15 = v3975;

    // 0x14269ed0d: imul rax, rcx
    rax = v3987;

    // 0x14269ed24: mov r10, qword ptr [rbp - 0x70]
    r10 = v2961;

    // 0x14269ed28: imul rcx, r10
    rcx = v4018;

    // 0x14269ed3b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3067;

    // 0x14269ed42: mov rcx, rsi
    rcx = v4061;

    // 0x14269ed48: mov rdx, rsi
    rdx = v4061;

    // 0x14269ed4b: mov r8, rsi
    r8 = v4061;

    // 0x14269ed5c: mov rsi, rdi
    rsi = v4090;

    // 0x14269ed6a: mov r11, rax
    r11 = v4103;

    // 0x14269ed78: add r11, r13
    r11 = v4116;

    // 0x14269ed7b: mov r9, r11
    r9 = v4120;

    // 0x14269ed7e: add r11, rsi
    r11 = v4096;

    // 0x14269ed87: mov rsi, r8
    rsi = v4074;

    // 0x14269edaa: mov rcx, rbx
    rcx = v3832;

    // 0x14269edbe: imul rcx, r10
    rcx = v4228;

    // 0x14269edc9: imul r15, r10
    r15 = v3983;

    // 0x14269edd1: mov r15, r10
    r15 = v4034;

    // 0x14269ee23: mov r12, rax
    r12 = v4286;

    // 0x14269eed7: mov rax, rcx
    rax = v4663;

    // 0x14269eef7: mov r8, rax
    r8 = v4711;

    // 0x14269ef04: mov r12, qword ptr [rbp - 0x78]
    r12 = v3002;

    // 0x14269ef08: mov rsi, r12
    rsi = v4723;

    // 0x14269ef0b: xor rsi, rax
    rsi = t1;

    // 0x14269ef0e: imul rsi, rax
    rsi = t2;

    // 0x14269ef12: mov rcx, rsi
    rcx = v4734;

    // 0x14269ef15: shr rcx, 0x3c
    rcx = t3;

    // 0x14269ef19: mov rdi, rsi
    rdi = v4734;

    // 0x14269ef1c: shr rdi, 0x20
    rdi = t4;

    // 0x14269ef20: shr rdi, cl
    rdi = t5;

    // 0x14269ef23: imul rdx, r15
    rdx = v4701;

    // 0x14269ef31: xor rdi, rsi
    rdi = t6;

    // 0x14269ef34: imul rdi, rax
    rdi = t7;

    // 0x14269ef38: mov r10, rdi
    r10 = v4793;

    // 0x14269ef45: mov rsi, r12
    rsi = v4723;

    // 0x14269ef48: xor rsi, rdx
    rsi = t8;

    // 0x14269ef4b: imul rsi, rdx
    rsi = t9;

    // 0x14269ef4f: mov rcx, rsi
    rcx = v4810;

    // 0x14269ef52: shr rcx, 0x3c
    rcx = t10;

    // 0x14269ef56: mov rax, rsi
    rax = v4810;

    // 0x14269ef59: shr rax, 0x20
    rax = t11;

    // 0x14269ef5d: shr rax, cl
    rax = t12;

    // 0x14269ef6a: mov r8, r12
    r8 = v4723;

    // 0x14269ef6d: xor r8, rdi
    r8 = t13;

    // 0x14269ef70: imul r8, rdi
    r8 = t14;

    // 0x14269ef74: mov rcx, r8
    rcx = v4850;

    // 0x14269ef77: shr rcx, 0x3c
    rcx = t15;

    // 0x14269ef7b: mov r9, r8
    r9 = v4850;

    // 0x14269ef7e: shr r9, 0x20
    r9 = t16;

    // 0x14269ef82: shr r9, cl
    r9 = t17;

    // 0x14269ef85: xor rax, rsi
    rax = t18;

    // 0x14269ef88: imul rax, rdx
    rax = t19;

    // 0x14269ef8c: xor r9, r8
    r9 = t20;

    // 0x14269ef8f: imul r9, rdi
    r9 = t21;

    // 0x14269ef93: xor r10, rax
    r10 = t22;

    // 0x14269efa7: add rdx, r10
    rdx = t23;

    // 0x14269efaa: xor r9, rax
    r9 = t24;

    // 0x14269efbc: sete sil
    rsi = t25;

    // 0x14269efc0: mov r9d, esi
    r9 = t26;

    // 0x14269efd3: mov rdi, r12
    rdi = v4723;

    // 0x14269efd6: xor rdi, rsi
    rdi = t27;

    // 0x14269efd9: imul rdi, rsi
    rdi = t28;

    // 0x14269efdd: mov rcx, rdi
    rcx = v4976;

    // 0x14269efe0: shr rcx, 0x3c
    rcx = t29;

    // 0x14269efe4: mov r8, rdi
    r8 = v4976;

    // 0x14269efe7: shr r8, 0x20
    r8 = t30;

    // 0x14269efeb: shr r8, cl
    r8 = t31;

    // 0x14269efee: xor r8, rdi
    r8 = t32;

    // 0x14269eff1: imul r8, rsi
    r8 = t33;

    // 0x14269eff5: xor r8, rax
    r8 = t34;

    // 0x14269f007: sete sil
    rsi = t35;

    // 0x14269f00b: mov ebx, esi
    rbx = t36;

    // 0x14269f01d: mov rdi, r12
    rdi = v4723;

    // 0x14269f020: xor rdi, rsi
    rdi = t37;

    // 0x14269f023: imul rdi, rsi
    rdi = t38;

    // 0x14269f027: mov rcx, rdi
    rcx = v5063;

    // 0x14269f02a: shr rcx, 0x3c
    rcx = t39;

    // 0x14269f02e: mov r8, rdi
    r8 = v5063;

    // 0x14269f031: shr r8, 0x20
    r8 = t40;

    // 0x14269f035: shr r8, cl
    r8 = t41;

    // 0x14269f038: xor r8, rdi
    r8 = t42;

    // 0x14269f03b: imul r8, rsi
    r8 = t43;

    // 0x14269f03f: xor r8, rax
    r8 = t44;

    // 0x14269f042: and ebx, r9d
    rbx = t45;

    // 0x14269f055: sete r15b
    r15 = t46;

    // 0x14269f07a: mov rdi, r10
    rdi = v5148;

    // 0x14269f084: mov rcx, rdi
    rcx = v5163;

    // 0x14269f08b: mov rax, rdi
    rax = v5163;

    // 0x14269f09f: mov r8, qword ptr [rbp - 0x60]
    r8 = v3312;

    // 0x14269f0ba: mov rdi, r10
    rdi = v5148;

    // 0x14269f0c4: mov rcx, rdi
    rcx = v5220;

    // 0x14269f0cb: mov r8, rdi
    r8 = v5220;

    // 0x14269f0f6: mov r9, r10
    r9 = v5148;

    // 0x14269f100: mov rcx, r9
    rcx = v5287;

    // 0x14269f107: mov rdi, r9
    rdi = v5287;

    // 0x14269f125: mov r9, r10
    r9 = v5148;

    // 0x14269f12f: mov rcx, r9
    rcx = v5345;

    // 0x14269f136: mov r11, r9
    r11 = v5345;

    // 0x14269f167: and ebx, r15d
    rbx = t47;

    // 0x14269f171: imul rdx, rbx
    rdx = t48;

    // 0x14269f175: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2904;

    // 0x14269f18c: sub rsi, rdx
    rsi = t49;

    // 0x14269f197: imul rsi, r8
    rsi = v5453;

    // 0x14269f1a8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3372;

    // 0x14269f1ac: mov rcx, qword ptr [rcx + rdi]
    rcx = v3250;

    // 0x14269f1c1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3432;

    // 0x14269f1c5: mov rcx, qword ptr [rcx + rdi]
    rcx = v3250;

    // 0x14269f1da: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3492;

    // 0x14269f1de: mov rcx, qword ptr [rcx + rdi]
    rcx = v3250;

    // 0x14269f1f3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3552;

    // 0x14269f1f7: mov rcx, qword ptr [rcx + rdi]
    rcx = v3250;

    // 0x14269f20c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3612;

    // 0x14269f210: mov rcx, qword ptr [rcx + rdi]
    rcx = v3250;

    // 0x14269f225: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3672;

    // 0x14269f229: mov rcx, qword ptr [rcx + rdi]
    rcx = v3250;

    // 0x14269f234: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4209;

    // 0x14269f238: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4236;

    // 0x14269f23f: mov r11, qword ptr [rdi + rcx]
    r11 = v3250;

    // 0x14269f24e: mov r9, rcx
    r9 = v5597;

    // 0x14269f266: mov rcx, r10
    rcx = v5626;

    // 0x14269f26d: mov r8, r10
    r8 = v5626;

    // 0x14269f281: add rsi, rdx
    rsi = t50;

    // 0x14269f284: sub r8, rsi
    r8 = t51;

    // 0x14269f291: add rdx, r8
    rdx = t52;

    // 0x14269f298: add rdx, rsi
    rdx = v5673;

    // 0x14269f2a5: mov rdi, r11
    rdi = v5591;

    // 0x14269f2af: mov rcx, rdi
    rcx = v5722;

    // 0x14269f2b6: mov rsi, rdi
    rsi = v5722;

    // 0x14269f2ca: mov r9, r11
    r9 = v5591;

    // 0x14269f2cd: mov rbx, r11
    rbx = v5591;

    // 0x14269f2d7: mov rcx, r9
    rcx = v5764;

    // 0x14269f2de: mov r10, r9
    r10 = v5764;

    // 0x14269f308: mov r11, qword ptr [rbp - 0x120]
    r11 = v3170;

    // 0x14269f312: mov rdi, rdx
    rdi = v5703;

    // 0x14269f315: neg rdi
    rdi = t53;

    // 0x14269f322: sub r8, rdx
    r8 = t54;

    // 0x14269f32f: imul r8, rax
    r8 = v5862;

    // 0x14269f333: mov r13, r8
    r13 = v5883;

    // 0x14269f365: mov r9, rbx
    r9 = v5755;

    // 0x14269f36f: mov rcx, r9
    rcx = v5945;

    // 0x14269f376: mov r10, r9
    r10 = v5945;

    // 0x14269f3c0: mov r10, rbx
    r10 = v5755;

    // 0x14269f3ca: mov rcx, r10
    rcx = v6061;

    // 0x14269f3d1: mov r11, r10
    r11 = v6061;

    // 0x14269f40e: mov r11, rbx
    r11 = v5755;

    // 0x14269f418: mov rcx, r11
    rcx = v6157;

    // 0x14269f41f: mov r14, r11
    r14 = v6157;

    // 0x14269f432: mov rax, rcx
    rax = v6195;

    // 0x14269f44a: mov rcx, rdi
    rcx = v5852;

    // 0x14269f44d: mov r12, r13
    r12 = v5887;

    // 0x14269f450: sub rcx, r13
    rcx = t55;

    // 0x14269f460: add r9, rcx
    r9 = t56;

    // 0x14269f467: sub rdi, r13
    rdi = t57;

    // 0x14269f46a: sub rdi, r9
    rdi = v6278;

    // 0x14269f477: add r15, rdi
    r15 = t58;

    // 0x14269f484: mov r14, qword ptr [rbp - 0x68]
    r14 = v2976;

    // 0x14269f488: mov r10, r14
    r10 = v6306;

    // 0x14269f492: mov rcx, r10
    rcx = v6317;

    // 0x14269f499: mov rsi, r10
    rsi = v6317;

    // 0x14269f4b0: mov r11, r14
    r11 = v6306;

    // 0x14269f4ba: mov rcx, r11
    rcx = v6364;

    // 0x14269f4c1: mov r13, r11
    r13 = v6364;

    // 0x14269f4c8: shr r13, cl
    r13 = v6379;

    // 0x14269f4d6: mov r11, qword ptr [rbp - 0x70]
    r11 = v2961;

    // 0x14269f4ea: imul r15, rcx
    r15 = v6296;

    // 0x14269f510: mov rdi, r14
    rdi = v6306;

    // 0x14269f51a: mov rcx, rdi
    rcx = v6480;

    // 0x14269f521: mov r10, rdi
    r10 = v6480;

    // 0x14269f554: mov rdi, r14
    rdi = v6306;

    // 0x14269f55e: mov rcx, rdi
    rcx = v6564;

    // 0x14269f565: mov r10, rdi
    r10 = v6564;

    // 0x14269f586: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3946;

    // 0x14269f58a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4251;

    // 0x14269f5a9: mov r11, rsi
    r11 = v6663;

    // 0x14269f5ac: mov r8, qword ptr [rbp - 0x28]
    r8 = v5597;

    // 0x14269f5b0: mov rsi, r8
    rsi = v6672;

    // 0x14269f5b3: or rsi, qword ptr [rbp - 0x60]
    rsi = v5461;

    // 0x14269f5bb: mov rdi, r14
    rdi = v6306;

    // 0x14269f5be: imul rsi, r14
    rsi = v6306;

    // 0x14269f5d3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5557;

    // 0x14269f5ee: mov rcx, rdi
    rcx = v6733;

    // 0x14269f5f5: mov rax, rdi
    rax = v6733;

    // 0x14269f60d: mov rcx, rax
    rcx = v6773;

    // 0x14269f610: sub rcx, rdx
    rcx = t59;

    // 0x14269f613: sub rcx, r12
    rcx = t60;

    // 0x14269f616: sub rcx, r15
    rcx = t61;

    // 0x14269f619: sub rcx, r9
    rcx = v6809;

    // 0x14269f626: add rdi, rcx
    rdi = t62;

    // 0x14269f629: add rdx, qword ptr [rbp - 0x108]
    rdx = t63;

    // 0x14269f630: add rdx, r12
    rdx = t64;

    // 0x14269f633: add rdx, r9
    rdx = v6843;

    // 0x14269f636: add rdx, r15
    rdx = t65;

    // 0x14269f643: add rax, rdx
    rax = t66;

    // 0x14269f651: add rax, rdi
    rax = v6869;

    // 0x14269f65b: mov r12, qword ptr [rbp - 0x18]
    r12 = v6195;

    // 0x14269f65f: or r12, qword ptr [rbp - 0x88]
    r12 = v5870;

    // 0x14269f666: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2820;

    // 0x14269f676: mov r15, qword ptr [rbp - 0x20]
    r15 = v5755;

    // 0x14269f67a: mov rax, r15
    rax = v6939;

    // 0x14269f680: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x14269f687: sub rdx, rax
    rdx = t67;

    // 0x14269f6a4: mov rdi, r12
    rdi = v6913;

    // 0x14269f6ab: or rdi, rcx
    rdi = v6991;

    // 0x14269f6ae: mov rcx, rdi
    rcx = v7004;

    // 0x14269f6b1: mov r13, rdi
    r13 = v7004;

    // 0x14269f6b4: or rcx, r8
    rcx = v7011;

    // 0x14269f6b7: imul rcx, rdx
    rcx = v6952;

    // 0x14269f6bb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6625;

    // 0x14269f6c2: add rax, rcx
    rax = t68;

    // 0x14269f6c5: sub rdx, rcx
    rdx = t69;

    // 0x14269f6c8: or r11, qword ptr [rbp - 0x58]
    r11 = v6419;

    // 0x14269f6cc: imul rdx, r11
    rdx = v7044;

    // 0x14269f6d0: add rdx, rax
    rdx = t70;

    // 0x14269f6e8: mov rax, r14
    rax = v6716;

    // 0x14269f6ee: imul rax, r12
    rax = v7090;

    // 0x14269f6f8: imul rcx, r11
    rcx = v7110;

    // 0x14269f706: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6117;

    // 0x14269f711: mov rax, qword ptr [rbp - 0x138]
    rax = v3106;

    // 0x14269f718: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2948;

    // 0x14269f71f: sub rcx, rax
    rcx = t71;

    // 0x14269f722: mov rdx, r11
    rdx = v7052;

    // 0x14269f72c: or rdx, r8
    rdx = v7162;

    // 0x14269f740: imul rcx, r13
    rcx = v7154;

    // 0x14269f744: add rcx, rax
    rcx = t72;

    // 0x14269f74e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2989;

    // 0x14269f755: sub rdx, r15
    rdx = t73;

    // 0x14269f75f: setne al
    rax = t74;

    // 0x14269f762: mov cl, byte ptr [rbp - 0xc8]
    rcx = t75;

    // 0x14269f768: or al, cl
    rax = t74;

    // 0x14269f774: mov r8, rax
    r8 = v7278;

    // 0x14269f777: or r8, r11
    r8 = v7052;

    // 0x14269f781: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3002;

    // 0x14269f785: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5540;

    // 0x14269f78c: sub rcx, rsi
    rcx = t76;

    // 0x14269f78f: imul rcx, r8
    rcx = v7304;

    // 0x14269f793: add rcx, rsi
    rcx = t77;

    // 0x14269f79f: mov rcx, rdx
    rcx = v7236;

    // 0x14269f7a2: imul rcx, r8
    rcx = v7337;

    // 0x14269f7a6: add rcx, r15
    rcx = t78;

    // 0x14269f7b5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3041;

    // 0x14269f7c4: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3028;

    // 0x14269f7e6: or rsi, rax
    rsi = v7415;

    // 0x14269f7e9: mov rax, r8
    rax = v7378;

    // 0x14269f7ec: imul rax, rsi
    rax = v7429;

    // 0x14269f7f0: imul rsi, rdi
    rsi = v7366;

    // 0x14269f808: mov rsi, r15
    rsi = v6939;

    // 0x14269f80d: mov r13, qword ptr [rbp - 0x100]
    r13 = v3119;

    // 0x14269f814: or eax, r13d
    rax = t79;

    // 0x14269f817: lea edx, [r15 + r13]
    rdx = t80;

    // 0x14269f81b: mov rdi, r15
    rdi = v6939;

    // 0x14269f81e: mov r8d, edx
    r8 = t80;

    // 0x14269f821: sub edx, eax
    rdx = t81;

    // 0x14269f829: mov eax, r13d
    rax = t82;

    // 0x14269f82c: and eax, r11d
    rax = t83;

    // 0x14269f82f: and r8d, r11d
    r8 = t84;

    // 0x14269f832: and edx, r11d
    rdx = t85;

    // 0x14269f835: mov rcx, r15
    rcx = v6939;

    // 0x14269f83c: mov rbx, r13
    rbx = v7481;

    // 0x14269f83f: shr rbx, 0x15
    rbx = t86;

    // 0x14269f843: mov esi, ebx
    rsi = t87;

    // 0x14269f845: and esi, r11d
    rsi = t88;

    // 0x14269f848: lea r9d, [rcx + rbx]
    r9 = t89;

    // 0x14269f84c: or ebx, ecx
    rbx = t90;

    // 0x14269f854: seta r10b
    r10 = t91;

    // 0x14269f85d: seta al
    rax = t92;

    // 0x14269f863: add r9d, r10d
    r9 = t93;

    // 0x14269f866: mov r8d, r9d
    r8 = t93;

    // 0x14269f869: sub r9d, ebx
    r9 = t94;

    // 0x14269f86c: sub r9d, eax
    r9 = t95;

    // 0x14269f86f: mov r15d, r9d
    r15 = t95;

    // 0x14269f872: shl r9, 0x15
    r9 = t96;

    // 0x14269f876: or rdx, r9
    rdx = t97;

    // 0x14269f879: and r8d, r11d
    r8 = t98;

    // 0x14269f87c: and r15d, r11d
    r15 = t99;

    // 0x14269f87f: shr r13, 0x2a
    r13 = t100;

    // 0x14269f883: mov eax, r13d
    rax = t101;

    // 0x14269f886: and eax, r11d
    rax = t102;

    // 0x14269f88f: mov r9, rdi
    r9 = v7494;

    // 0x14269f89d: lea eax, [r9 + r13]
    rax = t103;

    // 0x14269f8a1: or r13d, r9d
    r13 = t104;

    // 0x14269f8aa: seta r14b
    r14 = t105;

    // 0x14269f8b8: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4040;

    // 0x14269f8bf: mov r12, qword ptr [rbp - 0x180]
    r12 = v4767;

    // 0x14269f8ce: add ecx, r10d
    rcx = t106;

    // 0x14269f8d9: sete dil
    rdi = t107;

    // 0x14269f8dd: mov esi, edi
    rsi = t108;

    // 0x14269f8df: and esi, r10d
    rsi = t109;

    // 0x14269f8e2: or esi, r14d
    rsi = t110;

    // 0x14269f8eb: seta r12b
    r12 = t111;

    // 0x14269f8ef: mov r15d, dword ptr [rbp - 0x80]
    r15 = t112;

    // 0x14269f8f3: add ebx, r15d
    rbx = t113;

    // 0x14269f8f6: neg ebx
    rbx = t114;

    // 0x14269f901: sete r9b
    r9 = t115;

    // 0x14269f90f: and rbx, rdx
    rbx = t116;

    // 0x14269f912: mov r8d, r9d
    r8 = t117;

    // 0x14269f915: and r8d, r15d
    r8 = t118;

    // 0x14269f918: or r8d, r12d
    r8 = t119;

    // 0x14269f91b: add eax, esi
    rax = t120;

    // 0x14269f91d: mov r10d, eax
    r10 = t120;

    // 0x14269f920: and r10d, r11d
    r10 = t121;

    // 0x14269f923: sub eax, r13d
    rax = t122;

    // 0x14269f926: sub eax, r8d
    rax = t123;

    // 0x14269f929: and r11d, eax
    r11 = t124;

    // 0x14269f92c: shl rax, 0x2a
    rax = t125;

    // 0x14269f930: or rbx, rax
    rbx = t126;

    // 0x14269f933: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5755;

    // 0x14269f93b: mov rax, qword ptr [rbp - 0x100]
    rax = v3119;

    // 0x14269f942: shr rax, 0x3f
    rax = t127;

    // 0x14269f946: mov edx, eax
    rdx = t128;

    // 0x14269f948: xor dl, cl
    rdx = t129;

    // 0x14269f94a: or al, cl
    rax = v7971;

    // 0x14269f94c: xor al, dl
    rax = t130;

    // 0x14269f955: seta dl
    rdx = t131;

    // 0x14269f958: and dil, byte ptr [rbp - 8]
    rdi = t132;

    // 0x14269f95c: or r14b, dil
    r14 = t133;

    // 0x14269f95f: add esi, dword ptr [rbp - 0xa8]
    rsi = t134;

    // 0x14269f96b: sete cl
    rcx = t135;

    // 0x14269f96e: and cl, r14b
    rcx = t136;

    // 0x14269f971: or cl, dl
    rcx = t137;

    // 0x14269f973: xor cl, al
    rcx = t138;

    // 0x14269f978: mov r14, qword ptr [rbp - 0x190]
    r14 = v2673;

    // 0x14269f97f: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6892;

    // 0x14269f989: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7063;

    // 0x14269f994: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7215;

    // 0x14269f99f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v7122;

    // 0x14269f9aa: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7343;

    // 0x14269f9b5: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7316;

    // 0x14269f9c0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7439;

    // 0x14269f9ce: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7458;

    // 0x14269f9dc: seta al
    rax = t139;

    // 0x14269f9df: and r9b, r15b
    r9 = t140;

    // 0x14269f9e2: or r12b, r9b
    r12 = t141;

    // 0x14269f9e5: add r8d, r13d
    r8 = t142;

    // 0x14269f9e8: neg r8d
    r8 = t143;

    // 0x14269f9f2: sete dl
    rdx = t144;

    // 0x14269f9f5: and dl, r12b
    rdx = t145;

    // 0x14269f9f8: or dl, al
    rdx = t146;

    // 0x14269f9fa: xor dl, cl
    rdx = t147;

    // 0x14269f9fc: movzx eax, dl
    rax = t148;

    // 0x14269f9ff: shl rax, 0x3f
    rax = t149;

    // 0x14269fa03: btr rbx, 0x3f
    rbx = t150;

    // 0x14269fa08: or rbx, rax
    rbx = t151;

    // 0x14269fa0b: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3054;

    // 0x14269fa12: sub rax, rbx
    rax = t152;

    // 0x14269fa15: imul rax, qword ptr [rbp - 0x98]
    rax = v8266;

    // 0x14269fa1d: add rax, rbx
    rax = t153;

    // 0x14269fa31: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2820;

    // 0x14269fa52: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3067;

    // 0x14269fa6b: add rdi, rax
    rdi = v8310;

    // 0x14269fa6e: mov r11, qword ptr [rbp - 0x128]
    r11 = v5418;

    // 0x14269fa75: imul rdi, r11
    rdi = t154;

    // 0x14269fa79: sub rax, rdi
    rax = t155;

    // 0x14269fa7c: add rdx, rax
    rdx = v8346;

    // 0x14269fa7f: imul rdx, qword ptr [rbp - 0x50]
    rdx = v8354;

    // 0x14269fa84: sub rax, rdx
    rax = t156;

    // 0x14269fa87: add rsi, rax
    rsi = v8366;

    // 0x14269fa8a: add rax, qword ptr [rbp - 0x188]
    rax = t157;

    // 0x14269fa91: add rdi, rcx
    rdi = t158;

    // 0x14269fa94: add rdi, rdx
    rdi = t159;

    // 0x14269fa97: mov r8, qword ptr [rbp - 0x18]
    r8 = v6913;

    // 0x14269fa9b: imul rsi, r8
    rsi = v8374;

    // 0x14269fa9f: sub rax, rsi
    rax = t160;

    // 0x14269faa2: add rdi, rsi
    rdi = t161;

    // 0x14269faaf: add rcx, rdi
    rcx = t162;

    // 0x14269fab2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7052;

    // 0x14269fab9: imul rax, r10
    rax = v8412;

    // 0x14269fabd: add rcx, rax
    rcx = t163;

    // 0x14269fac7: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3080;

    // 0x14269face: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5574;

    // 0x14269fad5: sub rax, rcx
    rax = t164;

    // 0x14269fad8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7282;

    // 0x14269fadf: imul rax, rdx
    rax = v8467;

    // 0x14269fae3: add rax, rcx
    rax = t165;

    // 0x14269faed: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3093;

    // 0x14269faf4: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5506;

    // 0x14269fafb: sub rax, rcx
    rax = t166;

    // 0x14269fafe: imul rax, rdx
    rax = v8504;

    // 0x14269fb02: add rax, rcx
    rax = t167;

    // 0x14269fb0c: mov rax, qword ptr [rbp - 0x138]
    rax = v3106;

    // 0x14269fb13: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5489;

    // 0x14269fb1a: sub rax, rcx
    rax = t168;

    // 0x14269fb1d: imul rax, rdx
    rax = v8539;

    // 0x14269fb21: add rax, rcx
    rax = t169;

    // 0x14269fb2b: mov r12, r14
    r12 = v8073;

    // 0x14269fb2e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5597;

    // 0x14269fb32: or rdx, qword ptr [rbp - 0xc0]
    rdx = v6973;

    // 0x14269fb39: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3119;

    // 0x14269fb40: sub rcx, rbx
    rcx = t170;

    // 0x14269fb47: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5523;

    // 0x14269fb4e: sub rsi, rbx
    rsi = t171;

    // 0x14269fb51: lea rax, [rdx + rbx]
    rax = v8257;

    // 0x14269fb55: sub rsi, rdx
    rsi = v8597;

    // 0x14269fb58: sub rcx, rdx
    rcx = v8583;

    // 0x14269fb5b: imul rsi, r8
    rsi = v8607;

    // 0x14269fb5f: add rax, rsi
    rax = t172;

    // 0x14269fb62: sub rcx, rsi
    rcx = t173;

    // 0x14269fb65: imul rcx, r10
    rcx = v8635;

    // 0x14269fb69: add rcx, rax
    rcx = t174;

    // 0x14269fb73: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3132;

    // 0x14269fb7a: mov rax, rsi
    rax = v8666;

    // 0x14269fb7d: mov cl, byte ptr [rbp - 1]
    rcx = t175;

    // 0x14269fb80: mov al, cl
    rax = t176;

    // 0x14269fb82: sub rsi, rax
    rsi = t177;

    // 0x14269fb85: mov rcx, rsi
    rcx = v8674;

    // 0x14269fb88: imul rcx, r11
    rcx = t178;

    // 0x14269fb8c: add rax, rcx
    rax = t179;

    // 0x14269fb8f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6625;

    // 0x14269fb93: mov rdx, rbx
    rdx = v8696;

    // 0x14269fb96: sub rdx, rax
    rdx = t180;

    // 0x14269fb99: imul rdx, qword ptr [rbp - 0x60]
    rdx = v8700;

    // 0x14269fb9e: sub rsi, rcx
    rsi = t181;

    // 0x14269fba1: add rax, rdx
    rax = t182;

    // 0x14269fba4: sub rsi, rdx
    rsi = t183;

    // 0x14269fba7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7175;

    // 0x14269fbb1: imul rsi, rcx
    rsi = v8728;

    // 0x14269fbb5: add rsi, rax
    rsi = t184;

    // 0x14269fbbf: mov eax, dword ptr [rbp - 0xc]
    rax = t185;

    // 0x14269fbc2: and eax, dword ptr [rbp - 0x114]
    rax = t186;

    // 0x14269fbc8: and eax, dword ptr [rbp - 0x118]
    rax = t187;

    // 0x14269fbdb: mov r8, qword ptr [rbp - 0x108]
    r8 = v2792;

    // 0x14269fbe5: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t188;

    // 0x14269fbec: mov rdi, r9
    rdi = v8299;

    // 0x14269fbf2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3170;

    // 0x14269fc60: lea r10d, [r9 + rcx]
    r10 = t189;

    // 0x14269fc64: mov eax, dword ptr [rbp - 0xc]
    rax = t187;

    // 0x14269fc67: imul r10d, eax
    r10 = t190;

    // 0x14269fc6b: sub r9d, r10d
    r9 = t191;

    // 0x14269fc6e: add r10d, edi
    r10 = t192;

    // 0x14269fc77: mov rsi, rbx
    rsi = v8696;

    // 0x14269fc7a: add ebx, r9d
    rbx = t191;

    // 0x14269fc7d: imul ebx, edi
    rbx = t191;

    // 0x14269fc80: add r9d, edx
    r9 = t193;

    // 0x14269fc83: sub r9d, ebx
    r9 = t194;

    // 0x14269fc86: add r10d, ebx
    r10 = t195;

    // 0x14269fc8d: lea ebx, [r9 + r10]
    rbx = t195;

    // 0x14269fc91: add ebx, 0x149a2127
    rbx = t196;

    // 0x14269fca9: mov r10, qword ptr [rbp - 0x140]
    r10 = v3015;

    // 0x14269fcb6: shr rcx, 0x20
    rcx = t197;

    // 0x14269fcba: sub ecx, r9d
    rcx = t198;

    // 0x14269fcbd: imul ecx, eax
    rcx = t199;

    // 0x14269fcc0: add ecx, r9d
    rcx = t200;

    // 0x14269fcc7: sub esi, ecx
    rsi = t201;

    // 0x14269fcc9: imul esi, edi
    rsi = t201;

    // 0x14269fcd0: sub edx, ecx
    rdx = t202;

    // 0x14269fcd2: add ecx, esi
    rcx = t203;

    // 0x14269fcd4: sub edx, esi
    rdx = t204;

    // 0x14269fcda: add edx, ecx
    rdx = t203;

    // 0x14269fd08: mov r8, qword ptr [rbp - 0x108]
    r8 = v2792;

    // 0x14269fd93: mov r8, qword ptr [rbp - 0x128]
    r8 = v5418;

    // 0x14269fd9a: imul rax, r8
    rax = t205;

    // 0x14269fda8: add rcx, rax
    rcx = t206;

    // 0x14269fdab: imul rcx, qword ptr [rbp - 0x50]
    rcx = v9390;

    // 0x14269fdb0: sub rax, rcx
    rax = t207;

    // 0x14269fdbd: add rdx, rax
    rdx = t208;

    // 0x14269fdc0: imul rdx, qword ptr [rbp - 0x18]
    rdx = v9412;

    // 0x14269fdc5: sub rax, rdx
    rax = t209;

    // 0x14269fdd2: add rsi, rax
    rsi = t210;

    // 0x14269fdd5: imul rsi, qword ptr [rbp - 0x58]
    rsi = v9434;

    // 0x14269fde4: imul r8, rdi
    r8 = t211;

    // 0x14269fde8: sub rax, rsi
    rax = t212;

    // 0x14269fdeb: add rax, rdi
    rax = t213;

    // 0x14269fdf6: add r8, r10
    r8 = t214;

    // 0x14269fdf9: add r8, rcx
    r8 = t215;

    // 0x14269fdfc: add r8, rdx
    r8 = t216;

    // 0x14269fdff: add r8, rsi
    r8 = t217;

    // 0x14269fe02: add r8, rax
    r8 = v9496;

    // 0x14269fe05: add r8, qword ptr [r12]
    r8 = t218;

    // 0x14269fe13: add rax, r8
    rax = t219;

    // 0x14269fe1d: pop rbp
    rbp = v2057;

    // 0x14043ee6d: mov rsp, r12
    rsp = v8570;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8088;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8101;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8114;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8127;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8140;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8278;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8444;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8481;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8516;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8551;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8647;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8749;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043ee7d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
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

    // 0x1403ac37d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a04cf0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a04d01: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14269e8b6: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14269e8c5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x33;
    *(uint8_t*)0x7fff001fed2e = 0xad;
    *(uint8_t*)0x7fff001fed2d = 0x73;
    *(uint8_t*)0x7fff001fed2c = 0x11;
    *(uint8_t*)0x7fff001fed2b = 0xc1;
    *(uint8_t*)0x7fff001fed2a = 0x8d;
    *(uint8_t*)0x7fff001fed29 = 0x71;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x14269e8d1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t304;
    *(uint8_t*)0x7fff001fed66 = t305;
    *(uint8_t*)0x7fff001fed65 = t306;
    *(uint8_t*)0x7fff001fed64 = t307;
    *(uint8_t*)0x7fff001fed63 = t308;
    *(uint8_t*)0x7fff001fed62 = t309;
    *(uint8_t*)0x7fff001fed61 = t310;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x14269e8ff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa3d4cb41e48195d3;

    // 0x14269e919: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa3d4cb41e48195d4;

    // 0x14269e96a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x333b5b0a24b9cba6;

    // 0x14269e972: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t311;
    *(uint8_t*)0x7fff001fed4e = t312;
    *(uint8_t*)0x7fff001fed4d = t313;
    *(uint8_t*)0x7fff001fed4c = t314;
    *(uint8_t*)0x7fff001fed4b = t315;
    *(uint8_t*)0x7fff001fed4a = t316;
    *(uint8_t*)0x7fff001fed49 = t317;
    *(uint64_t*)0x7fff001fed48 = v2948;

    // 0x14269e980: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2961;

    // 0x14269e989: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2976;

    // 0x14269e992: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t318;
    *(uint8_t*)0x7fff001fed46 = t319;
    *(uint8_t*)0x7fff001fed45 = t320;
    *(uint8_t*)0x7fff001fed44 = t321;
    *(uint8_t*)0x7fff001fed43 = t322;
    *(uint8_t*)0x7fff001fed42 = t323;
    *(uint8_t*)0x7fff001fed41 = t324;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x14269e9a1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t325;
    *(uint8_t*)0x7fff001fedbe = t326;
    *(uint8_t*)0x7fff001fedbd = t327;
    *(uint8_t*)0x7fff001fedbc = t328;
    *(uint8_t*)0x7fff001fedbb = t329;
    *(uint8_t*)0x7fff001fedba = t330;
    *(uint8_t*)0x7fff001fedb9 = t331;
    *(uint64_t*)0x7fff001fedb8 = v3002;

    // 0x14269e9ad: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3015;

    // 0x14269e9bc: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v3028;

    // 0x14269e9cb: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3041;

    // 0x14269e9da: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t332;
    *(uint8_t*)0x7fff001fec8e = t333;
    *(uint8_t*)0x7fff001fec8d = t334;
    *(uint8_t*)0x7fff001fec8c = t335;
    *(uint8_t*)0x7fff001fec8b = t336;
    *(uint8_t*)0x7fff001fec8a = t337;
    *(uint8_t*)0x7fff001fec89 = t338;
    *(uint64_t*)0x7fff001fec88 = v3054;

    // 0x14269e9e9: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3067;

    // 0x14269e9f8: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t339;
    *(uint8_t*)0x7fff001fec86 = t340;
    *(uint8_t*)0x7fff001fec85 = t341;
    *(uint8_t*)0x7fff001fec84 = t342;
    *(uint8_t*)0x7fff001fec83 = t343;
    *(uint8_t*)0x7fff001fec82 = t344;
    *(uint8_t*)0x7fff001fec81 = t345;
    *(uint64_t*)0x7fff001fec80 = v3080;

    // 0x14269ea07: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t346;
    *(uint8_t*)0x7fff001fec7e = t347;
    *(uint8_t*)0x7fff001fec7d = t348;
    *(uint8_t*)0x7fff001fec7c = t349;
    *(uint8_t*)0x7fff001fec7b = t350;
    *(uint8_t*)0x7fff001fec7a = t351;
    *(uint8_t*)0x7fff001fec79 = t352;
    *(uint64_t*)0x7fff001fec78 = v3093;

    // 0x14269ea16: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t353;
    *(uint8_t*)0x7fff001fecfe = t354;
    *(uint8_t*)0x7fff001fecfd = t355;
    *(uint8_t*)0x7fff001fecfc = t356;
    *(uint8_t*)0x7fff001fecfb = t357;
    *(uint8_t*)0x7fff001fecfa = t358;
    *(uint8_t*)0x7fff001fecf9 = t359;
    *(uint64_t*)0x7fff001fecf8 = v3106;

    // 0x14269ea25: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t360;
    *(uint8_t*)0x7fff001fed36 = t361;
    *(uint8_t*)0x7fff001fed35 = t362;
    *(uint8_t*)0x7fff001fed34 = t363;
    *(uint8_t*)0x7fff001fed33 = t364;
    *(uint8_t*)0x7fff001fed32 = t365;
    *(uint8_t*)0x7fff001fed31 = t366;
    *(uint64_t*)0x7fff001fed30 = v3119;

    // 0x14269ea34: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t367;
    *(uint8_t*)0x7fff001fec76 = t368;
    *(uint8_t*)0x7fff001fec75 = t369;
    *(uint8_t*)0x7fff001fec74 = t370;
    *(uint8_t*)0x7fff001fec73 = t371;
    *(uint8_t*)0x7fff001fec72 = t372;
    *(uint8_t*)0x7fff001fec71 = t373;
    *(uint64_t*)0x7fff001fec70 = v3132;

    // 0x14269ea48: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14269ea58: cmp r14, rax
    *(bytes<0>*)<sym> = 0x645804c858a8adb0;

    // 0x14269ea69: cmp r14, rax
    *(bytes<0>*)<sym> = 0x645804c858a8adaf;

    // 0x14269eabf: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fec67 = 0x52;
    *(uint8_t*)0x7fff001fec66 = 0xb8;
    *(uint8_t*)0x7fff001fec65 = 0xd5;
    *(uint8_t*)0x7fff001fec64 = 0x2c;
    *(uint8_t*)0x7fff001fec63 = 0xbe;
    *(uint8_t*)0x7fff001fec62 = 0x97;
    *(uint8_t*)0x7fff001fec61 = 0xd2;
    *(uint64_t*)0x7fff001fec60 = v3250;

    // 0x14269eaed: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3312;

    // 0x14269eb1b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3372;

    // 0x14269eb49: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3432;

    // 0x14269eb77: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x17;
    *(uint8_t*)0x7fff001fedee = 0xd9;
    *(uint8_t*)0x7fff001feded = 0xd;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint64_t*)0x7fff001fede8 = v3492;

    // 0x14269eba5: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x75;
    *(uint8_t*)0x7fff001fedf6 = 0x88;
    *(uint8_t*)0x7fff001fedf5 = 0x19;
    *(uint8_t*)0x7fff001fedf4 = 0x6e;
    *(uint64_t*)0x7fff001fedf0 = v3552;

    // 0x14269ebd3: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3612;

    // 0x14269ec01: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3672;

    // 0x14269ec28: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v2904;

    // 0x14269ecd4: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3170;

    // 0x14269ece2: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3946;

    // 0x14269ed2f: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x99;
    *(uint8_t*)0x7fff001fec9e = 0xaa;
    *(uint8_t*)0x7fff001fec9d = 0x1c;
    *(uint8_t*)0x7fff001fec9c = 0x2e;
    *(uint8_t*)0x7fff001fec9b = 0x81;
    *(uint8_t*)0x7fff001fec9a = 0x48;
    *(uint8_t*)0x7fff001fec99 = 0x68;
    *(uint64_t*)0x7fff001fec98 = v4040;

    // 0x14269edb7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4209;

    // 0x14269edc2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x93;
    *(uint8_t*)0x7fff001fed86 = 0x77;
    *(uint8_t*)0x7fff001fed85 = 0xd3;
    *(uint8_t*)0x7fff001fed84 = 0x35;
    *(uint64_t*)0x7fff001fed80 = v4236;

    // 0x14269edcd: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x64;
    *(uint8_t*)0x7fff001fedfe = 0xa8;
    *(uint8_t*)0x7fff001fedfd = 0x2a;
    *(uint8_t*)0x7fff001fedfc = 0xc5;
    *(uint64_t*)0x7fff001fedf8 = v4251;

    // 0x14269ee1c: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x14269ee2d: cmp r13, r9
    *(bytes<0>*)<sym> = v4116;

    // 0x14269ee34: cmp rax, r9
    *(bytes<0>*)<sym> = v4286;

    // 0x14269ee49: cmp edx, esi
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x14269ee54: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269ee90: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269eea3: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x39f73d6;

    // 0x14269eec9: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xb4;
    *(uint8_t*)0x7fff001fecae = 0x73;
    *(uint8_t*)0x7fff001fecad = 0xee;
    *(uint8_t*)0x7fff001fecac = 0x7a;
    *(uint8_t*)0x7fff001fecab = 0xc7;
    *(uint8_t*)0x7fff001fecaa = 0xc8;
    *(uint8_t*)0x7fff001feca9 = 0xba;
    *(uint64_t*)0x7fff001feca8 = v4663;

    // 0x14269ef2a: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0xb4;
    *(uint8_t*)0x7fff001fecb6 = 0x73;
    *(uint8_t*)0x7fff001fecb5 = 0xee;
    *(uint8_t*)0x7fff001fecb4 = 0x7a;
    *(uint8_t*)0x7fff001fecb3 = 0xc7;
    *(uint8_t*)0x7fff001fecb2 = 0xc8;
    *(uint8_t*)0x7fff001fecb1 = 0xba;
    *(uint64_t*)0x7fff001fecb0 = v4767;

    // 0x14269ef96: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t374;
    *(uint8_t*)0x7fff001fec96 = t375;
    *(uint8_t*)0x7fff001fec95 = t376;
    *(uint8_t*)0x7fff001fec94 = t377;
    *(uint8_t*)0x7fff001fec93 = t378;
    *(uint8_t*)0x7fff001fec92 = t379;
    *(uint8_t*)0x7fff001fec91 = t380;
    *(uint64_t*)0x7fff001fec90 = v4901;

    // 0x14269efb9: cmp r9, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x14269efc0: mov r9d, esi
    *(bytes<0>*)<sym> = t382;

    // 0x14269efc3: mov dword ptr [rbp - 0x114], esi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = t383;
    *(uint32_t*)0x7fff001fed1c = t382;

    // 0x14269f004: cmp r8, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x14269f00b: mov ebx, esi
    *(bytes<0>*)<sym> = t385;

    // 0x14269f00d: mov dword ptr [rbp - 0x118], esi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = t386;
    *(uint32_t*)0x7fff001fed18 = t385;

    // 0x14269f042: and ebx, r9d
    *(bytes<0>*)<sym> = t387;

    // 0x14269f052: cmp r8, rax
    *(bytes<0>*)<sym> = t388;

    // 0x14269f059: mov dword ptr [rbp - 0xc], r15d
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint32_t*)0x7fff001fee24 = t390;

    // 0x14269f167: and ebx, r15d
    *(bytes<0>*)<sym> = t391;

    // 0x14269f16a: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t392;
    *(uint8_t*)0x7fff001fed0e = t393;
    *(uint8_t*)0x7fff001fed0d = t394;
    *(uint8_t*)0x7fff001fed0c = t395;
    *(uint8_t*)0x7fff001fed0b = t396;
    *(uint8_t*)0x7fff001fed0a = t397;
    *(uint8_t*)0x7fff001fed09 = t398;
    *(uint64_t*)0x7fff001fed08 = v5418;

    // 0x14269f193: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5461;

    // 0x14269f1b0: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x52;
    *(uint8_t*)0x7fff001fecc6 = 0xb8;
    *(uint8_t*)0x7fff001fecc5 = 0xd5;
    *(uint8_t*)0x7fff001fecc4 = 0x2c;
    *(uint8_t*)0x7fff001fecc3 = 0xbe;
    *(uint8_t*)0x7fff001fecc2 = 0x97;
    *(uint8_t*)0x7fff001fecc1 = 0xd2;
    *(uint64_t*)0x7fff001fecc0 = v5489;

    // 0x14269f1c9: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x52;
    *(uint8_t*)0x7fff001fecce = 0xb8;
    *(uint8_t*)0x7fff001feccd = 0xd5;
    *(uint8_t*)0x7fff001feccc = 0x2c;
    *(uint8_t*)0x7fff001feccb = 0xbe;
    *(uint8_t*)0x7fff001fecca = 0x97;
    *(uint8_t*)0x7fff001fecc9 = 0xd2;
    *(uint64_t*)0x7fff001fecc8 = v5506;

    // 0x14269f1e2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x52;
    *(uint8_t*)0x7fff001fecbe = 0xb8;
    *(uint8_t*)0x7fff001fecbd = 0xd5;
    *(uint8_t*)0x7fff001fecbc = 0x2c;
    *(uint8_t*)0x7fff001fecbb = 0xbe;
    *(uint8_t*)0x7fff001fecba = 0x97;
    *(uint8_t*)0x7fff001fecb9 = 0xd2;
    *(uint64_t*)0x7fff001fecb8 = v5523;

    // 0x14269f1fb: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5540;

    // 0x14269f214: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5557;

    // 0x14269f22d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x52;
    *(uint8_t*)0x7fff001fecd6 = 0xb8;
    *(uint8_t*)0x7fff001fecd5 = 0xd5;
    *(uint8_t*)0x7fff001fecd4 = 0x2c;
    *(uint8_t*)0x7fff001fecd3 = 0xbe;
    *(uint8_t*)0x7fff001fecd2 = 0x97;
    *(uint8_t*)0x7fff001fecd1 = 0xd2;
    *(uint64_t*)0x7fff001fecd0 = v5574;

    // 0x14269f251: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5597;

    // 0x14269f2f6: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0xc3;
    *(uint8_t*)0x7fff001fed56 = 0xfe;
    *(uint8_t*)0x7fff001fed55 = 0xbd;
    *(uint8_t*)0x7fff001fed54 = 0x4;
    *(uint8_t*)0x7fff001fed53 = 0xcd;
    *(uint8_t*)0x7fff001fed52 = 0xfc;
    *(uint8_t*)0x7fff001fed51 = 0x76;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x14269f328: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5870;

    // 0x14269f348: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5905;

    // 0x14269f355: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14269f39f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0xd8;
    *(uint8_t*)0x7fff001feda5 = 0x1;
    *(uint8_t*)0x7fff001feda4 = 0x6a;
    *(uint64_t*)0x7fff001feda0 = v6010;

    // 0x14269f3ac: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14269f3bc: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x52;
    *(uint8_t*)0x7fff001fee16 = 0xb8;
    *(uint8_t*)0x7fff001fee15 = 0xd5;
    *(uint8_t*)0x7fff001fee14 = 0x2c;
    *(uint8_t*)0x7fff001fee13 = 0xbe;
    *(uint8_t*)0x7fff001fee12 = 0x97;
    *(uint8_t*)0x7fff001fee11 = 0xd2;
    *(uint64_t*)0x7fff001fee10 = v5755;

    // 0x14269f3f4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x1f;
    *(uint8_t*)0x7fff001fedb6 = 0x13;
    *(uint8_t*)0x7fff001fedb5 = 0xd7;
    *(uint8_t*)0x7fff001fedb4 = 0x7f;
    *(uint64_t*)0x7fff001fedb0 = v6117;

    // 0x14269f3fe: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14269f435: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6195;

    // 0x14269f443: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x4d;
    *(uint8_t*)0x7fff001fed7e = 0x6f;
    *(uint8_t*)0x7fff001fed7d = 0x64;
    *(uint8_t*)0x7fff001fed7c = 0xfd;
    *(uint8_t*)0x7fff001fed7b = 0xd7;
    *(uint8_t*)0x7fff001fed7a = 0xa1;
    *(uint8_t*)0x7fff001fed79 = 0x3c;
    *(uint64_t*)0x7fff001fed78 = v6226;

    // 0x14269f4e6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6419;

    // 0x14269f4fd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x61ba6a60b5cd94c7;

    // 0x14269f503: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14269f541: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbb28718a5e38c349;

    // 0x14269f547: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14269f583: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3394b60f81ec25ea;

    // 0x14269f592: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6625;

    // 0x14269f59f: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14269f5b7: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6676;

    // 0x14269f609: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x52;
    *(uint8_t*)0x7fff001fedce = 0xc7;
    *(uint8_t*)0x7fff001fedcd = 0xe7;
    *(uint8_t*)0x7fff001fedcc = 0xa2;
    *(uint8_t*)0x7fff001fedcb = 0x14;
    *(uint8_t*)0x7fff001fedca = 0x6f;
    *(uint8_t*)0x7fff001fedc9 = 0x5e;
    *(uint64_t*)0x7fff001fedc8 = v6773;

    // 0x14269f646: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6670;

    // 0x14269f654: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t399;
    *(uint8_t*)0x7fff001fece6 = t400;
    *(uint8_t*)0x7fff001fece5 = t401;
    *(uint8_t*)0x7fff001fece4 = t402;
    *(uint8_t*)0x7fff001fece3 = t403;
    *(uint8_t*)0x7fff001fece2 = t404;
    *(uint8_t*)0x7fff001fece1 = t405;
    *(uint64_t*)0x7fff001fece0 = v6892;

    // 0x14269f69d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6973;

    // 0x14269f6a7: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6913;

    // 0x14269f6d3: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t406;
    *(uint8_t*)0x7fff001fedae = t407;
    *(uint8_t*)0x7fff001fedad = t408;
    *(uint8_t*)0x7fff001fedac = t409;
    *(uint8_t*)0x7fff001fedab = t410;
    *(uint8_t*)0x7fff001fedaa = t411;
    *(uint8_t*)0x7fff001feda9 = t412;
    *(uint64_t*)0x7fff001feda8 = v7063;

    // 0x14269f6ff: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v7122;

    // 0x14269f725: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7052;

    // 0x14269f72f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7175;

    // 0x14269f739: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7193;

    // 0x14269f747: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t413;
    *(uint8_t*)0x7fff001fed4e = t414;
    *(uint8_t*)0x7fff001fed4d = t415;
    *(uint8_t*)0x7fff001fed4c = t416;
    *(uint8_t*)0x7fff001fed4b = t417;
    *(uint8_t*)0x7fff001fed4a = t418;
    *(uint8_t*)0x7fff001fed49 = t419;
    *(uint64_t*)0x7fff001fed48 = v7215;

    // 0x14269f77a: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7282;

    // 0x14269f796: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t420;
    *(uint8_t*)0x7fff001fedbe = t421;
    *(uint8_t*)0x7fff001fedbd = t422;
    *(uint8_t*)0x7fff001fedbc = t423;
    *(uint8_t*)0x7fff001fedbb = t424;
    *(uint8_t*)0x7fff001fedba = t425;
    *(uint8_t*)0x7fff001fedb9 = t426;
    *(uint64_t*)0x7fff001fedb8 = v7316;

    // 0x14269f7a9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t427;
    *(uint8_t*)0x7fff001fed46 = t428;
    *(uint8_t*)0x7fff001fed45 = t429;
    *(uint8_t*)0x7fff001fed44 = t430;
    *(uint8_t*)0x7fff001fed43 = t431;
    *(uint8_t*)0x7fff001fed42 = t432;
    *(uint8_t*)0x7fff001fed41 = t433;
    *(uint64_t*)0x7fff001fed40 = v7343;

    // 0x14269f7f7: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7439;

    // 0x14269f801: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7458;

    // 0x14269f814: or eax, r13d
    *(bytes<0>*)<sym> = t434;

    // 0x14269f817: lea edx, [r15 + r13]
    *(bytes<0>*)<sym> = t435;

    // 0x14269f821: sub edx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x14269f829: mov eax, r13d
    *(bytes<0>*)<sym> = t437;

    // 0x14269f82c: and eax, r11d
    *(bytes<0>*)<sym> = t438;

    // 0x14269f82f: and r8d, r11d
    *(bytes<0>*)<sym> = t439;

    // 0x14269f832: and edx, r11d
    *(bytes<0>*)<sym> = t440;

    // 0x14269f843: mov esi, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x14269f845: and esi, r11d
    *(bytes<0>*)<sym> = t442;

    // 0x14269f848: lea r9d, [rcx + rbx]
    *(bytes<0>*)<sym> = t443;

    // 0x14269f84c: or ebx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x14269f851: cmp eax, r8d
    *(bytes<0>*)<sym> = t445;

    // 0x14269f85a: cmp edx, r8d
    *(bytes<0>*)<sym> = t446;

    // 0x14269f860: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t447;

    // 0x14269f863: add r9d, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x14269f869: sub r9d, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x14269f86c: sub r9d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x14269f879: and r8d, r11d
    *(bytes<0>*)<sym> = t451;

    // 0x14269f87c: and r15d, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x14269f883: mov eax, r13d
    *(bytes<0>*)<sym> = t453;

    // 0x14269f886: and eax, r11d
    *(bytes<0>*)<sym> = t454;

    // 0x14269f889: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = t455;
    *(uint8_t*)0x7fff001feda2 = t456;
    *(uint8_t*)0x7fff001feda1 = t457;
    *(uint32_t*)0x7fff001feda0 = v7688;

    // 0x14269f896: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x14;
    *(uint8_t*)0x7fff001fed89 = 0xae;
    *(uint64_t*)0x7fff001fed88 = v7705;

    // 0x14269f89d: lea eax, [r9 + r13]
    *(bytes<0>*)<sym> = t458;

    // 0x14269f8a1: or r13d, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x14269f8a7: cmp esi, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x14269f8c6: mov qword ptr [rsi + rdi], r12
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v7755;

    // 0x14269f8ca: mov dword ptr [rbp - 8], r10d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = t461;

    // 0x14269f8ce: add ecx, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x14269f8d3: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t463;

    // 0x14269f8dd: mov esi, edi
    *(bytes<0>*)<sym> = t464;

    // 0x14269f8df: and esi, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x14269f8e2: or esi, r14d
    *(bytes<0>*)<sym> = t466;

    // 0x14269f8e8: cmp r15d, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x14269f8ef: mov r15d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t447;

    // 0x14269f8f3: add ebx, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x14269f8f6: neg ebx
    *(bytes<0>*)<sym> = t469;

    // 0x14269f8fb: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t470;

    // 0x14269f912: mov r8d, r9d
    *(bytes<0>*)<sym> = t471;

    // 0x14269f915: and r8d, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x14269f918: or r8d, r12d
    *(bytes<0>*)<sym> = t473;

    // 0x14269f91b: add eax, esi
    *(bytes<0>*)<sym> = t474;

    // 0x14269f920: and r10d, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x14269f923: sub eax, r13d
    *(bytes<0>*)<sym> = t476;

    // 0x14269f926: sub eax, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x14269f929: and r11d, eax
    *(bytes<0>*)<sym> = t478;

    // 0x14269f946: mov edx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x14269f94e: cmp dword ptr [rbp - 0x90], r10d
    *(bytes<0>*)<sym> = t480;

    // 0x14269f95f: add esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t481;

    // 0x14269f965: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t482;

    // 0x14269f975: cmp r11d, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x14269f986: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t484;
    *(uint8_t*)0x7fff001fee46 = t485;
    *(uint8_t*)0x7fff001fee45 = t486;
    *(uint8_t*)0x7fff001fee44 = t487;
    *(uint8_t*)0x7fff001fee43 = t488;
    *(uint8_t*)0x7fff001fee42 = t489;
    *(uint8_t*)0x7fff001fee41 = t490;
    *(uint64_t*)0x7fff001fee40 = v8075;

    // 0x14269f990: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v8088;

    // 0x14269f99b: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v8101;

    // 0x14269f9a6: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8114;

    // 0x14269f9b1: mov qword ptr [r14 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
    *(uint64_t*)0x7fff001fee90 = v8127;

    // 0x14269f9b9: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t512;
    *(uint8_t*)0x7fff001feece = t513;
    *(uint8_t*)0x7fff001feecd = t514;
    *(uint8_t*)0x7fff001feecc = t515;
    *(uint8_t*)0x7fff001feecb = t516;
    *(uint8_t*)0x7fff001feeca = t517;
    *(uint8_t*)0x7fff001feec9 = t518;
    *(uint64_t*)0x7fff001feec8 = v8140;

    // 0x14269f9c7: mov qword ptr [r14 + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8153;

    // 0x14269f9d5: mov qword ptr [r14 + 0xe0], rsi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8166;

    // 0x14269f9e5: add r8d, r13d
    *(bytes<0>*)<sym> = t519;

    // 0x14269f9e8: neg r8d
    *(bytes<0>*)<sym> = t520;

    // 0x14269f9eb: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t521;

    // 0x14269f9fc: movzx eax, dl
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x14269fa20: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t524;
    *(uint8_t*)0x7fff001fef2e = t525;
    *(uint8_t*)0x7fff001fef2d = t526;
    *(uint8_t*)0x7fff001fef2c = t527;
    *(uint8_t*)0x7fff001fef2b = t528;
    *(uint8_t*)0x7fff001fef2a = t529;
    *(uint8_t*)0x7fff001fef29 = t530;
    *(uint64_t*)0x7fff001fef28 = v8278;

    // 0x14269fac0: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v8444;

    // 0x14269fae6: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t538;
    *(uint8_t*)0x7fff001fef3e = t539;
    *(uint8_t*)0x7fff001fef3d = t540;
    *(uint8_t*)0x7fff001fef3c = t541;
    *(uint8_t*)0x7fff001fef3b = t542;
    *(uint8_t*)0x7fff001fef3a = t543;
    *(uint8_t*)0x7fff001fef39 = t544;
    *(uint64_t*)0x7fff001fef38 = v8481;

    // 0x14269fb05: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t545;
    *(uint8_t*)0x7fff001fef66 = t546;
    *(uint8_t*)0x7fff001fef65 = t547;
    *(uint8_t*)0x7fff001fef64 = t548;
    *(uint8_t*)0x7fff001fef63 = t549;
    *(uint8_t*)0x7fff001fef62 = t550;
    *(uint8_t*)0x7fff001fef61 = t551;
    *(uint64_t*)0x7fff001fef60 = v8516;

    // 0x14269fb24: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t552;
    *(uint8_t*)0x7fff001fef96 = t553;
    *(uint8_t*)0x7fff001fef95 = t554;
    *(uint8_t*)0x7fff001fef94 = t555;
    *(uint8_t*)0x7fff001fef93 = t556;
    *(uint8_t*)0x7fff001fef92 = t557;
    *(uint8_t*)0x7fff001fef91 = t558;
    *(uint64_t*)0x7fff001fef90 = v8551;

    // 0x14269fb6c: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t559;
    *(uint8_t*)0x7fff001fef9e = t560;
    *(uint8_t*)0x7fff001fef9d = t561;
    *(uint8_t*)0x7fff001fef9c = t562;
    *(uint8_t*)0x7fff001fef9b = t563;
    *(uint8_t*)0x7fff001fef9a = t564;
    *(uint8_t*)0x7fff001fef99 = t565;
    *(uint64_t*)0x7fff001fef98 = v8647;

    // 0x14269fbb8: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t566;
    *(uint8_t*)0x7fff001fefb6 = t567;
    *(uint8_t*)0x7fff001fefb5 = t568;
    *(uint8_t*)0x7fff001fefb4 = t569;
    *(uint8_t*)0x7fff001fefb3 = t570;
    *(uint8_t*)0x7fff001fefb2 = t571;
    *(uint8_t*)0x7fff001fefb1 = t572;
    *(uint64_t*)0x7fff001fefb0 = v8749;

    // 0x14269fbbf: mov eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t390;

    // 0x14269fbc2: and eax, dword ptr [rbp - 0x114]
    *(bytes<0>*)<sym> = t573;

    // 0x14269fbc8: and eax, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t574;

    // 0x14269fbce: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint32_t*)0x7fff001fee24 = v8779;

    // 0x14269fc60: lea r10d, [r9 + rcx]
    *(bytes<0>*)<sym> = t579;

    // 0x14269fc67: imul r10d, eax
    *(bytes<0>*)<sym> = t580;

    // 0x14269fc6b: sub r9d, r10d
    *(bytes<0>*)<sym> = t581;

    // 0x14269fc6e: add r10d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x14269fc80: add r9d, edx
    *(bytes<0>*)<sym> = t583;

    // 0x14269fc83: sub r9d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x14269fc86: add r10d, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x14269fc91: add ebx, 0x149a2127
    *(bytes<0>*)<sym> = t586;

    // 0x14269fc97: mov dword ptr [r12 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t587;
    *(uint8_t*)0x7fff001fefda = t588;
    *(uint8_t*)0x7fff001fefd9 = t589;
    *(uint32_t*)0x7fff001fefd8 = v9014;

    // 0x14269fcba: sub ecx, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x14269fcbd: imul ecx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x14269fcc0: add ecx, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x14269fcc7: sub esi, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x14269fcd0: sub edx, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x14269fcd2: add ecx, esi
    *(bytes<0>*)<sym> = t595;

    // 0x14269fcd4: sub edx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x14269fcdc: mov dword ptr [r12 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint32_t*)0x7fff001fefdc = v9116;

    // 0x14269fd00: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = 0xbe;
    *(uint8_t*)0x7fff001fefe2 = 0x98;
    *(uint8_t*)0x7fff001fefe1 = 0x70;
    *(uint8_t*)0x7fff001fefe0 = 0x44;
    *(uint32_t*)0x7fff001fefe0 = 0xbe987044;

    // 0x14269fd32: mov dword ptr [r12 + 0x1a4], edx
    *(uint8_t*)0x7fff001fefe7 = 0x92;
    *(uint8_t*)0x7fff001fefe6 = 0x98;
    *(uint8_t*)0x7fff001fefe5 = 0xb3;
    *(uint8_t*)0x7fff001fefe4 = 0x15;
    *(uint32_t*)0x7fff001fefe4 = 0x9298b315;

    // 0x14269fd69: mov dword ptr [r12 + 0x1a8], esi
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0x3e;
    *(uint8_t*)0x7fff001fefe8 = 0xcc;
    *(uint32_t*)0x7fff001fefe8 = 0x403a3ecc;

    // 0x14269fd81: mov dword ptr [r12 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x14043ee70: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x14043ee75;

    // 0x14043ee7d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x14043ee81;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t602;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t602;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t603;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t603;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t604;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t604;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t605;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t605;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t606;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t606;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t607;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t607;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t608;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t608;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t609;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t609;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t610;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t610;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t611;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t611;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t612;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t612;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t613;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t613;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t614;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t614;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t615;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t615;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t616;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t616;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t627;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t627;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t628;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t628;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t629;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t629;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t630;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t630;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t631;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t631;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t632;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t632;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t633;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t633;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t634;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t634;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t635;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t635;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t636;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t636;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t637;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t637;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t638;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t638;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t639;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t639;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t640;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t640;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t641;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t641;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t642;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t642;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t643;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t643;
```
