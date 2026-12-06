# Devirtualized pseudocode — chain driver_140433223

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140433223` |
| seed | `0x89c73b47ef114403` |
| insns_emulated | `3617` |
| expected_insns | `1001` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 977 |
| raw mem_writes | 6267 |
| stmts after lifting | 2294 |
| constant-only writes before fold | 1212 |
| constant-only writes after fold  | 1212 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 596 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x7fff001ff078
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259be
```

## CSE common sub-expressions

```
    t1 = (v4767 ^ v4763)
    t2 = (v4769 * v4763)
    t3 = (v4780 >> 0x3c)
    t4 = (v4789 >> 0x20)
    t5 = (v4791 >> (zext<64>(extract<7:0>(v4782)) & 0x3f))
    t6 = (v4798 ^ v4776)
    t7 = (v4814 ^ v4812)
    t8 = (v4816 * v4812)
    t9 = (v4827 >> 0x3c)
   t10 = (v4836 >> 0x20)
   t11 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t12 = (v4805 * v4763)
   t13 = (v4845 ^ v4823)
   t14 = (v4856 * v4812)
   t15 = (v4852 ^ v4863)
   t16 = (v4876 ^ v4874)
   t17 = (v4878 * v4874)
   t18 = (v4889 >> 0x3c)
   t19 = (v4898 >> 0x20)
   t20 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t21 = (v4914 ^ v4867)
   t22 = (v4907 ^ v4885)
   t23 = (v4923 * v4874)
   t24 = (v4930 ^ v4863)
   t25 = (v4941 ^ v4934)
   t26 = (v4943 | v4916)
   t27 = concat(extract<63:8>(v4994), ((v4999 == 1) ? 0x1 : 0x0))
   t28 = (v5005 ^ v5003)
   t29 = (v5009 * v5003)
   t30 = (v5020 >> 0x3c)
   t31 = (v5029 >> 0x20)
   t32 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
   t33 = concat(extract<63:8>(v4994), (((v4999 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v5038 ^ v5016)
   t35 = (v5052 * v5003)
   t36 = (v5059 ^ v4863)
   t37 = concat(0x0, ((v5085 == 1) ? 0x1 : 0x0))
   t38 = (v5093 ^ v5091)
   t39 = (v5095 * v5091)
   t40 = (v5106 >> 0x3c)
   t41 = (v5115 >> 0x20)
   t42 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
   t43 = zext<?>(v5132)
   t44 = zext<?>(v5135)
   t45 = (v5124 ^ v5102)
   t46 = (v5154 * v5091)
   t47 = (v5161 ^ v4863)
   t48 = (v5191 - v5183)
   t49 = (v5201 + v5193)
   t50 = (v5203 * v5136)
   t51 = (v5211 + v5183)
   t52 = (v5430 - v5215)
   t53 = (v5656 - v5215)
   t54 = (v5658 - v5457)
   t55 = (v5689 ^ v5685)
   t56 = (v5691 * v5685)
   t57 = (v5702 >> 0x3c)
   t58 = (v5711 >> 0x20)
   t59 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
   t60 = (v5727 + v5677)
   t61 = (v5720 ^ v5698)
   t62 = (v5737 * v5685)
   t63 = (v5750 ^ v5748)
   t64 = (v5752 * v5748)
   t65 = (v5763 >> 0x3c)
   t66 = (v5772 >> 0x20)
   t67 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
   t68 = (v5781 ^ v5759)
   t69 = (v5788 * v5748)
   t70 = (v5812 + v5215)
   t71 = (v5822 - v5814)
   t72 = (v5795 ^ v5744)
   t73 = (v5895 ^ v5893)
   t74 = (v5897 * v5893)
   t75 = (v5908 >> 0x3c)
   t76 = (v5917 >> 0x20)
   t77 = (v5919 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
   t78 = (v5926 ^ v5904)
   t79 = (v5950 * v5893)
   t80 = (v5957 ^ v5744)
   t81 = concat(0x2607623f42578c, ((v5976 == 1) ? 0x1 : 0x0))
   t82 = (v5986 ^ v5984)
   t83 = (v5988 * v5984)
   t84 = (v5999 >> 0x3c)
   t85 = (v6008 >> 0x20)
   t86 = (v6010 >> (zext<64>(extract<7:0>(v6001)) & 0x3f))
   t87 = (v6017 ^ v5995)
   t88 = (v6024 * v5984)
   t89 = (v6031 ^ v5744)
   t90 = concat(extract<63:8>(v5457), ((v6050 == 1) ? 0x1 : 0x0))
   t91 = (v6060 ^ v6058)
   t92 = (v6062 * v6058)
   t93 = (v6073 >> 0x3c)
   t94 = (v6082 >> 0x20)
   t95 = (v6084 >> (zext<64>(extract<7:0>(v6075)) & 0x3f))
   t96 = (v6091 ^ v6069)
   t97 = (v6115 * v6058)
   t98 = (v6122 ^ v5744)
   t99 = (v6126 - v5215)
  t100 = (v6144 - v5457)
  t101 = (v6160 - v5845)
  t102 = (v6176 + v6168)
  t103 = (v5814 + v2792)
  t104 = (v6186 + v5845)
  t105 = (v6202 + v6194)
  t106 = concat(0x2607623f42578c, (((v5976 == 1) ? 0x1 : 0x0) & ((v5864 == 1) ? 0x1 : 0x0)))
  t107 = concat(0x2607623f42578c, ((((v5976 == 1) ? 0x1 : 0x0) & ((v5864 == 1) ? 0x1 : 0x0)) & ((v6050 == 1) ? 0x1 : 0x0)))
  t108 = zext<?>(v6227)
  t109 = zext<?>(v6230)
  t110 = (v6178 * v6231)
  t111 = (v6204 + v6238)
  t112 = (v6301 | v5136)
  t113 = (v6328 * v6321)
  t114 = (v6342 - v6334)
  t115 = (v6330 + v6354)
  t116 = (v6293 - v6384)
  t117 = -(v6334)
  t118 = (v6334 + v6354)
  t119 = (v6406 - v6354)
  t120 = (v6414 - v6354)
  t121 = (v6452 + v6478)
  t122 = (v6468 - v6478)
  t123 = (v6490 * v6231)
  t124 = (v6498 + v6482)
  t125 = (v6534 - v6536)
  t126 = (v6546 * v6538)
  t127 = (v6552 - v6536)
  t128 = (v6554 - v6548)
  t129 = (v6570 + v6548)
  t130 = (v6536 + v6574)
  t131 = (v6538 - v6574)
  t132 = (v6618 | v6476)
  t133 = -(v6610)
  t134 = (v6638 * v6620)
  t135 = (v6646 + v6602)
  t136 = (v6671 >> 0x25)
  t137 = (0x48 + v6669)
  t138 = (v6680 & v6684)
  t139 = zext<?>(v6701)
  t140 = (v6702 << 0x25)
  t141 = (v6710 | v6686)
  t142 = (v6724 - v6717)
  t143 = (v6736 | v6321)
  t144 = (v6743 * v6726)
  t145 = (v6758 - v6717)
  t146 = (v6717 + v6750)
  t147 = (v6766 - v6750)
  t148 = (v6726 - v6750)
  t149 = (v6774 + v6798)
  t150 = (v6790 - v6798)
  t151 = (v6810 * v6231)
  t152 = (v6818 + v6802)
  t153 = (v6841 * v6682)
  t154 = (v6843 * v6231)
  t155 = (v6847 + v6682)
  t156 = (v6872 * v6231)
  t157 = (v6876 + v6756)
  t158 = (v6912 - v6903)
  t159 = (v6931 & v6684)
  t160 = (v6940 >> 0x25)
  t161 = zext<?>(v6960)
  t162 = zext<?>(v6976)
  t163 = (v6684 & v6914)
  t164 = zext<?>(v7000)
  t165 = (v7001 << 0x25)
  t166 = (v7009 | v6985)
  t167 = (v7023 - v7016)
  t168 = (v7033 * v6321)
  t169 = (v7039 - v7016)
  t170 = (v7035 + v7016)
  t171 = (v7041 - v7035)
  t172 = (v7035 + v7059)
  t173 = (v7025 - v7063)
  t174 = (v7049 + v7059)
  t175 = (v6910 & v7095)
  t176 = (v6901 >> 0x2a)
  t177 = zext<?>(v7129)
  t178 = zext<?>(v7145)
  t179 = (v6914 & v7095)
  t180 = zext<?>(v7169)
  t181 = (v7170 << 0x2a)
  t182 = (v7178 | v7154)
  t183 = (v7192 * v7185)
  t184 = (v7185 - v7049)
  t185 = (v7194 - v7049)
  t186 = (v7198 - v7059)
  t187 = (v7206 - v7059)
  t188 = (v7087 + v7248)
  t189 = (v7238 - v7248)
  t190 = (v7260 * v6231)
  t191 = (v7268 + v7252)
  t192 = (v7335 * v7324)
  t193 = (v7343 + v7333)
  t194 = concat(extract<63:8>(v7324), ((v5864 == 1) ? 0x1 : 0x0))
  t195 = concat(extract<63:8>(v7324), (((v5864 == 1) ? 0x1 : 0x0) & ((v6050 == 1) ? 0x1 : 0x0)))
  t196 = concat(extract<63:8>(v7324), ((((v5864 == 1) ? 0x1 : 0x0) & ((v6050 == 1) ? 0x1 : 0x0)) & ((v5976 == 1) ? 0x1 : 0x0)))
  t197 = zext<?>(v7396)
  t198 = zext<?>(v7399)
  t199 = zext<?>(v7407)
  t200 = (v6321 * v7476)
  t201 = (v7490 - v7484)
  t202 = (v7508 + v7484)
  t203 = (v7476 - v7512)
  t204 = -(v7548)
  t205 = (v7556 * v7322)
  t206 = (v7564 + v7540)
  t207 = (v7600 + v6126)
  t208 = (v7646 + v7638)
  t209 = (v7648 * v6231)
  t210 = (v7666 + v7674)
  t211 = (v7697 + v5165)
  t212 = (v7699 * v5136)
  t213 = (v7725 + v7707)
  t214 = (v7768 * v6303)
  t215 = -(v7776)
  t216 = (v7788 + v7780)
  t217 = (v7780 - v7798)
  t218 = (v7802 + v7810)
  t219 = (v7826 + v7818)
  t220 = (v7818 - v7836)
  t221 = (v7840 + v7810)
  t222 = (v7848 * v6231)
  t223 = (v7860 + v7776)
  t224 = (v7868 + v7798)
  t225 = (v7884 + v7836)
  t226 = (v7892 + v7856)
  t227 = (v7908 + v7900)
  t228 = (v7910 + v6242)
  t229 = (v8094 * v8092)
  t230 = (v8100 >> 0x20)
  t231 = (v8109 >> 0x3c)
  t232 = (v8102 >> (zext<64>(extract<7:0>(v8111)) & 0x3f))
  t233 = (v8118 ^ v8096)
  t234 = (v8127 * v8092)
  t235 = (v8134 ^ v8088)
  t236 = (v8090 << 0x30)
  t237 = (v8145 | v7984)
  t238 = (v8159 * v8138)
  t239 = -(v8161)
  t240 = (v8177 * v8138)
  t241 = (v8183 ^ v8088)
  t242 = (v8185 ^ v8179)
  t243 = (v8199 * v8138)
  t244 = (v8205 - v8201)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2805)
  t330 = extract<55:48>(v2805)
  t331 = extract<47:40>(v2805)
  t332 = extract<39:32>(v2805)
  t333 = extract<31:24>(v2805)
  t334 = extract<23:16>(v2805)
  t335 = extract<15:8>(v2805)
  t336 = extract<63:56>(v2818)
  t337 = extract<55:48>(v2818)
  t338 = extract<47:40>(v2818)
  t339 = extract<39:32>(v2818)
  t340 = extract<31:24>(v2818)
  t341 = extract<23:16>(v2818)
  t342 = extract<15:8>(v2818)
  t343 = extract<63:56>(v2936)
  t344 = extract<55:48>(v2936)
  t345 = extract<47:40>(v2936)
  t346 = extract<39:32>(v2936)
  t347 = extract<31:24>(v2936)
  t348 = extract<23:16>(v2936)
  t349 = extract<15:8>(v2936)
  t350 = extract<63:56>(v2949)
  t351 = extract<55:48>(v2949)
  t352 = extract<47:40>(v2949)
  t353 = extract<39:32>(v2949)
  t354 = extract<31:24>(v2949)
  t355 = extract<23:16>(v2949)
  t356 = extract<15:8>(v2949)
  t357 = extract<63:56>(v2975)
  t358 = extract<55:48>(v2975)
  t359 = extract<47:40>(v2975)
  t360 = extract<39:32>(v2975)
  t361 = extract<31:24>(v2975)
  t362 = extract<23:16>(v2975)
  t363 = extract<15:8>(v2975)
  t364 = extract<63:56>(v2990)
  t365 = extract<55:48>(v2990)
  t366 = extract<47:40>(v2990)
  t367 = extract<39:32>(v2990)
  t368 = extract<31:24>(v2990)
  t369 = extract<23:16>(v2990)
  t370 = extract<15:8>(v2990)
  t371 = extract<63:56>(v3003)
  t372 = extract<55:48>(v3003)
  t373 = extract<47:40>(v3003)
  t374 = extract<39:32>(v3003)
  t375 = extract<31:24>(v3003)
  t376 = extract<23:16>(v3003)
  t377 = extract<15:8>(v3003)
  t378 = extract<63:56>(v3016)
  t379 = extract<55:48>(v3016)
  t380 = extract<47:40>(v3016)
  t381 = extract<39:32>(v3016)
  t382 = extract<31:24>(v3016)
  t383 = extract<23:16>(v3016)
  t384 = extract<15:8>(v3016)
  t385 = extract<63:56>(v3055)
  t386 = extract<55:48>(v3055)
  t387 = extract<47:40>(v3055)
  t388 = extract<39:32>(v3055)
  t389 = extract<31:24>(v3055)
  t390 = extract<23:16>(v3055)
  t391 = extract<15:8>(v3055)
  t392 = (v5063 - v5070)
  t393 = (((v4999 == 1) ? 0x1 : 0x0) & 0x1)
  t394 = zext<?>(v5131)
  t395 = (extract<31:0>(v5089) & v5132)
  t396 = extract<63:56>(v5136)
  t397 = extract<55:48>(v5136)
  t398 = extract<47:40>(v5136)
  t399 = extract<39:32>(v5136)
  t400 = extract<31:24>(v5135)
  t401 = extract<23:16>(v5135)
  t402 = extract<15:8>(v5135)
  t403 = extract<63:56>(v5165)
  t404 = extract<55:48>(v5165)
  t405 = extract<47:40>(v5165)
  t406 = extract<39:32>(v5165)
  t407 = extract<31:24>(v5165)
  t408 = extract<23:16>(v5165)
  t409 = extract<15:8>(v5165)
  t410 = extract<63:56>(v5457)
  t411 = extract<55:48>(v5457)
  t412 = extract<47:40>(v5457)
  t413 = extract<39:32>(v5457)
  t414 = extract<31:24>(v5457)
  t415 = extract<23:16>(v5457)
  t416 = extract<15:8>(v5457)
  t417 = (v5849 - v5856)
  t418 = (v5961 - v5968)
  t419 = (v6035 - v6042)
  t420 = ((v6050 == 1) ? 0x1 : 0x0)
  t421 = extract<63:56>(v6126)
  t422 = extract<55:48>(v6126)
  t423 = extract<47:40>(v6126)
  t424 = extract<39:32>(v6126)
  t425 = extract<31:24>(v6126)
  t426 = extract<23:16>(v6126)
  t427 = extract<15:8>(v6126)
  t428 = ((((v5976 == 1) ? 0x1 : 0x0) & ((v5864 == 1) ? 0x1 : 0x0)) & ((v6050 == 1) ? 0x1 : 0x0))
  t429 = zext<?>(v6226)
  t430 = (v6227 & 0x1)
  t431 = extract<63:56>(v6242)
  t432 = extract<55:48>(v6242)
  t433 = extract<47:40>(v6242)
  t434 = extract<39:32>(v6242)
  t435 = extract<31:24>(v6242)
  t436 = extract<23:16>(v6242)
  t437 = extract<15:8>(v6242)
  t438 = extract<63:56>(v6303)
  t439 = extract<55:48>(v6303)
  t440 = extract<47:40>(v6303)
  t441 = extract<39:32>(v6303)
  t442 = extract<31:24>(v6303)
  t443 = extract<23:16>(v6303)
  t444 = extract<15:8>(v6303)
  t445 = extract<63:56>(v6250)
  t446 = extract<55:48>(v6250)
  t447 = extract<47:40>(v6250)
  t448 = extract<39:32>(v6250)
  t449 = extract<31:24>(v6250)
  t450 = extract<23:16>(v6250)
  t451 = extract<15:8>(v6250)
  t452 = extract<63:56>(v6502)
  t453 = extract<55:48>(v6502)
  t454 = extract<47:40>(v6502)
  t455 = extract<39:32>(v6502)
  t456 = extract<31:24>(v6502)
  t457 = extract<23:16>(v6502)
  t458 = extract<15:8>(v6502)
  t459 = extract<63:56>(v6620)
  t460 = extract<55:48>(v6620)
  t461 = extract<47:40>(v6620)
  t462 = extract<39:32>(v6620)
  t463 = extract<31:24>(v6620)
  t464 = extract<23:16>(v6620)
  t465 = extract<15:8>(v6620)
  t466 = extract<63:56>(v6650)
  t467 = extract<55:48>(v6650)
  t468 = extract<47:40>(v6650)
  t469 = extract<39:32>(v6650)
  t470 = extract<31:24>(v6650)
  t471 = extract<23:16>(v6650)
  t472 = extract<15:8>(v6650)
  t473 = (v6686 - 0x48)
  t474 = (extract<31:0>(v6673) + zext<?>(v6695))
  t475 = extract<63:56>(v6822)
  t476 = extract<55:48>(v6822)
  t477 = extract<47:40>(v6822)
  t478 = extract<39:32>(v6822)
  t479 = extract<31:24>(v6822)
  t480 = extract<23:16>(v6822)
  t481 = extract<15:8>(v6822)
  t482 = extract<63:56>(v6851)
  t483 = extract<55:48>(v6851)
  t484 = extract<47:40>(v6851)
  t485 = extract<39:32>(v6851)
  t486 = extract<31:24>(v6851)
  t487 = extract<23:16>(v6851)
  t488 = extract<15:8>(v6851)
  t489 = extract<63:56>(v6880)
  t490 = extract<55:48>(v6880)
  t491 = extract<47:40>(v6880)
  t492 = extract<39:32>(v6880)
  t493 = extract<31:24>(v6880)
  t494 = extract<23:16>(v6880)
  t495 = extract<15:8>(v6880)
  t496 = extract<31:0>(v6942)
  t497 = (extract<31:0>(v6942) + zext<?>(v6970))
  t498 = (v6933 - v6985)
  t499 = (v6976 - (v6960 + zext<?>(v6994)))
  t500 = extract<31:0>(v7120)
  t501 = (extract<31:0>(v7120) + zext<?>(v7139))
  t502 = (v7106 - v7154)
  t503 = (v7145 - (v7129 + zext<?>(v7163)))
  t504 = extract<63:56>(v7272)
  t505 = extract<55:48>(v7272)
  t506 = extract<47:40>(v7272)
  t507 = extract<39:32>(v7272)
  t508 = extract<31:24>(v7272)
  t509 = extract<23:16>(v7272)
  t510 = extract<15:8>(v7272)
  t511 = ((((v5864 == 1) ? 0x1 : 0x0) & ((v6050 == 1) ? 0x1 : 0x0)) & ((v5976 == 1) ? 0x1 : 0x0))
  t512 = zext<?>(v7395)
  t513 = (v7396 | 0xe3770a11)
  t514 = (v7399 & 0x1)
  t515 = extract<63:56>(v7347)
  t516 = extract<55:48>(v7347)
  t517 = extract<47:40>(v7347)
  t518 = extract<39:32>(v7347)
  t519 = extract<31:24>(v7347)
  t520 = extract<23:16>(v7347)
  t521 = extract<15:8>(v7347)
  t522 = extract<63:56>(v7568)
  t523 = extract<55:48>(v7568)
  t524 = extract<47:40>(v7568)
  t525 = extract<39:32>(v7568)
  t526 = extract<31:24>(v7568)
  t527 = extract<23:16>(v7568)
  t528 = extract<15:8>(v7568)
  t529 = extract<63:56>(v7678)
  t530 = extract<55:48>(v7678)
  t531 = extract<47:40>(v7678)
  t532 = extract<39:32>(v7678)
  t533 = extract<31:24>(v7678)
  t534 = extract<23:16>(v7678)
  t535 = extract<15:8>(v7678)
  t536 = extract<63:56>(v7733)
  t537 = extract<55:48>(v7733)
  t538 = extract<47:40>(v7733)
  t539 = extract<39:32>(v7733)
  t540 = extract<31:24>(v7733)
  t541 = extract<23:16>(v7733)
  t542 = extract<15:8>(v7733)
  t543 = extract<63:56>(v7966)
  t544 = extract<55:48>(v7966)
  t545 = extract<47:40>(v7966)
  t546 = extract<39:32>(v7966)
  t547 = extract<31:24>(v7966)
  t548 = extract<23:16>(v7966)
  t549 = extract<15:8>(v7966)
  t550 = extract<63:56>(v7974)
  t551 = extract<55:48>(v7974)
  t552 = extract<47:40>(v7974)
  t553 = extract<39:32>(v7974)
  t554 = extract<31:24>(v7974)
  t555 = extract<23:16>(v7974)
  t556 = extract<15:8>(v7974)
  t557 = extract<63:56>(v8006)
  t558 = extract<55:48>(v8006)
  t559 = extract<47:40>(v8006)
  t560 = extract<39:32>(v8006)
  t561 = extract<31:24>(v8006)
  t562 = extract<23:16>(v8006)
  t563 = extract<15:8>(v8006)
  t564 = extract<63:56>(v8004)
  t565 = extract<55:48>(v8004)
  t566 = extract<47:40>(v8004)
  t567 = extract<39:32>(v8004)
  t568 = extract<31:24>(v8004)
  t569 = extract<23:16>(v8004)
  t570 = extract<15:8>(v8004)
  t571 = extract<7:0>(v8152)
  t572 = (0x2 * extract<7:0>(v8152))
  t573 = (0x3 * extract<7:0>(v8152))
  t574 = (0x4 * extract<7:0>(v8152))
  t575 = (0x5 * extract<7:0>(v8152))
  t576 = (0x6 * extract<7:0>(v8152))
  t577 = (0x7 * extract<7:0>(v8152))
  t578 = (0x8 * extract<7:0>(v8152))
  t579 = (0x9 * extract<7:0>(v8152))
  t580 = (0xa * extract<7:0>(v8152))
  t581 = (0xb * extract<7:0>(v8152))
  t582 = (0xc * extract<7:0>(v8152))
  t583 = (0xd * extract<7:0>(v8152))
  t584 = (0xe * extract<7:0>(v8152))
  t585 = (0xf * extract<7:0>(v8152))
  t586 = (0x10 * extract<7:0>(v8152))
  t587 = (0x11 * extract<7:0>(v8152))
  t588 = (0x12 * extract<7:0>(v8152))
  t589 = (0x13 * extract<7:0>(v8152))
  t590 = (0x14 * extract<7:0>(v8152))
  t591 = (0x15 * extract<7:0>(v8152))
  t592 = (0x16 * extract<7:0>(v8152))
  t593 = (0x17 * extract<7:0>(v8152))
  t594 = (0x18 * extract<7:0>(v8152))
  t595 = (0x19 * extract<7:0>(v8152))
  t596 = (0x1a * extract<7:0>(v8152))
  t597 = (0x1b * extract<7:0>(v8152))
  t598 = (0x1c * extract<7:0>(v8152))
  t599 = (0x1d * extract<7:0>(v8152))
  t600 = (0x1e * extract<7:0>(v8152))
  t601 = (0x1f * extract<7:0>(v8152))
  t602 = (0x20 * extract<7:0>(v8152))
  t603 = (0x21 * extract<7:0>(v8152))
  t604 = (0x22 * extract<7:0>(v8152))
  t605 = (0x23 * extract<7:0>(v8152))
  t606 = (0x24 * extract<7:0>(v8152))
  t607 = (0x25 * extract<7:0>(v8152))
  t608 = (0x26 * extract<7:0>(v8152))
  t609 = (0x27 * extract<7:0>(v8152))
  t610 = (0x28 * extract<7:0>(v8152))
  t611 = (0x29 * extract<7:0>(v8152))
  t612 = (0x2a * extract<7:0>(v8152))
  t613 = (0x2b * extract<7:0>(v8152))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423cb7ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e48548: mov rbp, rsp
    rbp = v2770;

    // 0x140e48552: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e4855d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e48569: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e4857b: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140e48583: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140e4859d: mov rsi, rcx
    rsi = v2865;

    // 0x140e485a7: mov rax, rbx
    rax = v2844;

    // 0x140e485d2: imul rdx, rsi
    rdx = v2911;

    // 0x140e485d6: mov r9, rsi
    r9 = v2867;

    // 0x140e485e7: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140e485f0: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140e485ff: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140e4860e: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x140e4861d: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140e48625: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140e48634: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140e48643: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140e48670: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140e4869f: imul rsi, r9
    rsi = v3094;

    // 0x140e48704: imul rsi, r9
    rsi = v3201;

    // 0x140e48736: imul rax, r9
    rax = v3256;

    // 0x140e4875b: mov r10, rdi
    r10 = v2846;

    // 0x140e48761: mov rdi, rdx
    rdi = v3315;

    // 0x140e48764: mov rax, rcx
    rax = v2869;

    // 0x140e4876a: mov rdx, rax
    rdx = v3321;

    // 0x140e4877d: imul rsi, rdi
    rsi = v3341;

    // 0x140e48781: mov r15, rdi
    r15 = v3317;

    // 0x140e487aa: imul rdi, r9
    rdi = v3382;

    // 0x140e487d2: imul rdx, r15
    rdx = v3448;

    // 0x140e48800: imul rsi, r9
    rsi = v3498;

    // 0x140e4881b: mov rax, rcx
    rax = v3554;

    // 0x140e48841: mov r8, rsi
    r8 = v3599;

    // 0x140e48862: mov rax, rsi
    rax = v3631;

    // 0x140e48865: or rax, r9
    rax = v2917;

    // 0x140e4886c: imul rax, rdx
    rax = v3574;

    // 0x140e488c3: imul rsi, r15
    rsi = v3766;

    // 0x140e488d4: mov r12, r10
    r12 = v3313;

    // 0x140e488ea: imul rcx, r8
    rcx = v3807;

    // 0x140e48914: imul rdx, r9
    rdx = v3846;

    // 0x140e48924: mov rbx, r11
    rbx = v2988;

    // 0x140e48927: mov r13, r11
    r13 = v2988;

    // 0x140e4892d: mov rax, r11
    rax = v2988;

    // 0x140e4893e: mov rcx, r9
    rcx = v3922;

    // 0x140e4894c: mov rdx, r11
    rdx = v3935;

    // 0x140e4895a: add rdx, r15
    rdx = v3948;

    // 0x140e48961: add rcx, rdx
    rcx = v3952;

    // 0x140e4897b: mov r10, rsi
    r10 = v3960;

    // 0x140e48984: add rsi, rsi
    rsi = v3996;

    // 0x140e48987: mov r14, rcx
    r14 = v3970;

    // 0x140e4898a: sub rcx, rsi
    rcx = v3970;

    // 0x140e489d1: mov rax, rbx
    rax = v3895;

    // 0x140e489d4: mov r13, rbx
    r13 = v3895;

    // 0x140e489e7: mov r11, rdi
    r11 = v3987;

    // 0x140e48a35: mov rax, qword ptr [rbp - 0xa0]
    rax = v2962;

    // 0x140e48a3f: mov rcx, r11
    rcx = v4264;

    // 0x140e48a5f: mov rbx, r12
    rbx = v3788;

    // 0x140e48a65: mov r15, qword ptr [rbp - 0x10]
    r15 = v3599;

    // 0x140e48a69: imul rdx, r15
    rdx = v4304;

    // 0x140e48a8d: mov r12, qword ptr [rbp - 0x60]
    r12 = v2917;

    // 0x140e48a91: imul rsi, r12
    rsi = v4347;

    // 0x140e48aa9: mov r9, qword ptr [rbp - 0x80]
    r9 = v2831;

    // 0x140e48aad: mov rdx, r9
    rdx = v4400;

    // 0x140e48ab7: mov rcx, rdx
    rcx = v4411;

    // 0x140e48abe: mov rdi, rdx
    rdi = v4411;

    // 0x140e48ad5: mov r8, r9
    r8 = v4400;

    // 0x140e48adf: mov rcx, r8
    rcx = v4458;

    // 0x140e48ae6: mov rdx, r8
    rdx = v4458;

    // 0x140e48b08: mov r8, r9
    r8 = v4400;

    // 0x140e48b0b: mov r10, r9
    r10 = v4400;

    // 0x140e48b15: mov rcx, r8
    rcx = v4522;

    // 0x140e48b1c: mov r9, r8
    r9 = v4522;

    // 0x140e48b54: mov r8, r10
    r8 = v4513;

    // 0x140e48b5e: mov rcx, r8
    rcx = v4599;

    // 0x140e48b65: mov r9, r8
    r9 = v4599;

    // 0x140e48b98: mov r8, r10
    r8 = v4513;

    // 0x140e48ba2: mov rcx, r8
    rcx = v4682;

    // 0x140e48ba9: mov r9, r8
    r9 = v4682;

    // 0x140e48bd4: mov r11, rcx
    r11 = v4743;

    // 0x140e48be8: mov r10, qword ptr [rbp - 0x88]
    r10 = v3055;

    // 0x140e48bef: mov rdi, r10
    rdi = v4765;

    // 0x140e48bf2: xor rdi, rdx
    rdi = t1;

    // 0x140e48bf5: imul rdi, rdx
    rdi = t2;

    // 0x140e48bf9: mov rcx, rdi
    rcx = v4776;

    // 0x140e48bfc: shr rcx, 0x3c
    rcx = t3;

    // 0x140e48c00: mov rax, rdi
    rax = v4776;

    // 0x140e48c03: shr rax, 0x20
    rax = t4;

    // 0x140e48c07: shr rax, cl
    rax = t5;

    // 0x140e48c0a: xor rax, rdi
    rax = t6;

    // 0x140e48c17: mov r9, r10
    r9 = v4765;

    // 0x140e48c1a: xor r9, r8
    r9 = t7;

    // 0x140e48c1d: imul r9, r8
    r9 = t8;

    // 0x140e48c21: mov rcx, r9
    rcx = v4823;

    // 0x140e48c24: shr rcx, 0x3c
    rcx = t9;

    // 0x140e48c28: mov rdi, r9
    rdi = v4823;

    // 0x140e48c2b: shr rdi, 0x20
    rdi = t10;

    // 0x140e48c2f: shr rdi, cl
    rdi = t11;

    // 0x140e48c32: imul rax, rdx
    rax = t12;

    // 0x140e48c36: xor rdi, r9
    rdi = t13;

    // 0x140e48c39: imul rdi, r8
    rdi = t14;

    // 0x140e48c3d: xor rax, rdi
    rax = t15;

    // 0x140e48c4a: mov r8, r10
    r8 = v4765;

    // 0x140e48c4d: xor r8, rdx
    r8 = t16;

    // 0x140e48c50: imul r8, rdx
    r8 = t17;

    // 0x140e48c54: mov rcx, r8
    rcx = v4885;

    // 0x140e48c57: shr rcx, 0x3c
    rcx = t18;

    // 0x140e48c5b: mov r9, r8
    r9 = v4885;

    // 0x140e48c5e: shr r9, 0x20
    r9 = t19;

    // 0x140e48c62: shr r9, cl
    r9 = t20;

    // 0x140e48c6f: xor rcx, rax
    rcx = t21;

    // 0x140e48c72: xor r9, r8
    r9 = t22;

    // 0x140e48c75: imul r9, rdx
    r9 = t23;

    // 0x140e48c79: xor r9, rdi
    r9 = t24;

    // 0x140e48c86: xor rax, r9
    rax = t25;

    // 0x140e48c8d: mov r14, qword ptr [rbp - 0x20]
    r14 = v3353;

    // 0x140e48c94: mov r11, rbx
    r11 = v4321;

    // 0x140e48ca4: sub r8, rsi
    r8 = v4967;

    // 0x140e48cae: imul r8, rdx
    r8 = v4969;

    // 0x140e48cb2: or rax, rcx
    rax = t26;

    // 0x140e48cb5: sete al
    rax = t27;

    // 0x140e48cc2: mov r9, r10
    r9 = v4765;

    // 0x140e48cc5: mov rbx, r10
    rbx = v4765;

    // 0x140e48cc8: xor r9, rdx
    r9 = t28;

    // 0x140e48ccb: imul r9, rdx
    r9 = t29;

    // 0x140e48ccf: mov rcx, r9
    rcx = v5016;

    // 0x140e48cd2: shr rcx, 0x3c
    rcx = t30;

    // 0x140e48cd6: mov r10, r9
    r10 = v5016;

    // 0x140e48cd9: shr r10, 0x20
    r10 = t31;

    // 0x140e48cdd: shr r10, cl
    r10 = t32;

    // 0x140e48ce0: and al, r14b
    rax = t33;

    // 0x140e48ce3: xor r10, r9
    r10 = t34;

    // 0x140e48ce6: imul r10, rdx
    r10 = t35;

    // 0x140e48cea: xor r10, rdi
    r10 = t36;

    // 0x140e48cfc: sete dl
    rdx = t37;

    // 0x140e48cff: mov r10, rdx
    r10 = v5087;

    // 0x140e48d0c: mov r9, rbx
    r9 = v5007;

    // 0x140e48d0f: xor r9, rdx
    r9 = t38;

    // 0x140e48d12: imul r9, rdx
    r9 = t39;

    // 0x140e48d16: mov rcx, r9
    rcx = v5102;

    // 0x140e48d19: shr rcx, 0x3c
    rcx = t40;

    // 0x140e48d1d: mov rbx, r9
    rbx = v5102;

    // 0x140e48d20: shr rbx, 0x20
    rbx = t41;

    // 0x140e48d24: shr rbx, cl
    rbx = t42;

    // 0x140e48d27: movzx eax, al
    rax = t43;

    // 0x140e48d2a: and r10d, eax
    r10 = t44;

    // 0x140e48d31: xor rbx, r9
    rbx = t45;

    // 0x140e48d34: imul rbx, rdx
    rbx = t46;

    // 0x140e48d38: xor rbx, rdi
    rbx = t47;

    // 0x140e48d42: add r8, rsi
    r8 = v4990;

    // 0x140e48d45: mov rax, rbx
    rax = v5165;

    // 0x140e48d48: sub rax, r8
    rax = t48;

    // 0x140e48d55: add r14, rax
    r14 = t49;

    // 0x140e48d58: imul r14, r10
    r14 = t50;

    // 0x140e48d5c: add r14, r8
    r14 = t51;

    // 0x140e48d69: mov rdi, r13
    rdi = v4110;

    // 0x140e48d6c: xor rdi, rsi
    rdi = v5223;

    // 0x140e48d73: mov rcx, rdi
    rcx = v5234;

    // 0x140e48d7a: mov rax, rdi
    rax = v5234;

    // 0x140e48d81: shr rax, cl
    rax = v5249;

    // 0x140e48d8e: mov r10, r13
    r10 = v4110;

    // 0x140e48d91: xor r10, r8
    r10 = v5263;

    // 0x140e48d98: mov rcx, r10
    rcx = v5274;

    // 0x140e48d9f: mov rdx, r10
    rdx = v5274;

    // 0x140e48dd1: mov rdi, r13
    rdi = v4110;

    // 0x140e48dd4: xor rdi, rax
    rdi = v5341;

    // 0x140e48ddb: mov rcx, rdi
    rcx = v5352;

    // 0x140e48de2: mov r8, rdi
    r8 = v5352;

    // 0x140e48e0a: mov r9, r15
    r9 = v4331;

    // 0x140e48e1a: sub rdi, r14
    rdi = t52;

    // 0x140e48e24: imul rdi, rcx
    rdi = v5432;

    // 0x140e48e28: mov r10, rdi
    r10 = v5453;

    // 0x140e48e3b: mov rdi, r13
    rdi = v4110;

    // 0x140e48e45: xor rdi, rsi
    rdi = v5468;

    // 0x140e48e4c: mov rcx, rdi
    rcx = v5490;

    // 0x140e48e53: mov r8, rdi
    r8 = v5490;

    // 0x140e48e7d: mov r9, rsi
    r9 = v5561;

    // 0x140e48e8a: mov rdi, r13
    rdi = v4110;

    // 0x140e48e8d: xor rdi, rsi
    rdi = v5565;

    // 0x140e48e94: mov rcx, rdi
    rcx = v5576;

    // 0x140e48e9b: mov r8, rdi
    r8 = v5576;

    // 0x140e48eab: mov rax, r9
    rax = v5607;

    // 0x140e48ec3: mov rdx, r8
    rdx = v5638;

    // 0x140e48ec6: sub rdx, r14
    rdx = t53;

    // 0x140e48ed0: sub rdx, r10
    rdx = t54;

    // 0x140e48edd: mov r13, qword ptr [rbp - 0x48]
    r13 = v2936;

    // 0x140e48ee1: mov rdi, r13
    rdi = v5687;

    // 0x140e48ee4: xor rdi, rsi
    rdi = t55;

    // 0x140e48ee7: imul rdi, rsi
    rdi = t56;

    // 0x140e48eeb: mov rcx, rdi
    rcx = v5698;

    // 0x140e48eee: shr rcx, 0x3c
    rcx = t57;

    // 0x140e48ef2: mov r8, rdi
    r8 = v5698;

    // 0x140e48ef5: shr r8, 0x20
    r8 = t58;

    // 0x140e48ef9: shr r8, cl
    r8 = t59;

    // 0x140e48f06: add r9, rdx
    r9 = t60;

    // 0x140e48f09: xor r8, rdi
    r8 = t61;

    // 0x140e48f0c: imul r8, rsi
    r8 = t62;

    // 0x140e48f1a: mov rsi, r13
    rsi = v5687;

    // 0x140e48f1d: xor rsi, rdx
    rsi = t63;

    // 0x140e48f20: imul rsi, rdx
    rsi = t64;

    // 0x140e48f24: mov rcx, rsi
    rcx = v5759;

    // 0x140e48f27: shr rcx, 0x3c
    rcx = t65;

    // 0x140e48f2b: mov rdi, rsi
    rdi = v5759;

    // 0x140e48f2e: shr rdi, 0x20
    rdi = t66;

    // 0x140e48f32: shr rdi, cl
    rdi = t67;

    // 0x140e48f35: xor rdi, rsi
    rdi = t68;

    // 0x140e48f38: imul rdi, rdx
    rdi = t69;

    // 0x140e48f46: lea rdx, [r10 + r9]
    rdx = v5457;

    // 0x140e48f4a: add rdx, r14
    rdx = t70;

    // 0x140e48f57: sub rsi, rdx
    rsi = t71;

    // 0x140e48f61: imul rsi, rax
    rsi = v5824;

    // 0x140e48f65: xor rdi, r8
    rdi = t72;

    // 0x140e48f7f: mov rax, qword ptr [rbp - 0x18]
    rax = v3410;

    // 0x140e48f91: mov rax, qword ptr [rbp - 0x40]
    rax = v3526;

    // 0x140e48fab: mov rax, r13
    rax = v5687;

    // 0x140e48fae: xor rax, r11
    rax = t73;

    // 0x140e48fb1: imul rax, r11
    rax = t74;

    // 0x140e48fb5: mov rcx, rax
    rcx = v5904;

    // 0x140e48fb8: shr rcx, 0x3c
    rcx = t75;

    // 0x140e48fbc: mov rbx, rax
    rbx = v5904;

    // 0x140e48fbf: shr rbx, 0x20
    rbx = t76;

    // 0x140e48fc3: shr rbx, cl
    rbx = t77;

    // 0x140e48fd0: mov r12, qword ptr [rbp - 0x30]
    r12 = v3687;

    // 0x140e48fd4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3717;

    // 0x140e48fdc: xor rbx, rax
    rbx = t78;

    // 0x140e48fdf: imul rbx, r11
    rbx = t79;

    // 0x140e48fe3: xor rbx, r8
    rbx = t80;

    // 0x140e48ff3: sete r12b
    r12 = t81;

    // 0x140e49005: mov r11, r13
    r11 = v5687;

    // 0x140e49008: xor r11, rax
    r11 = t82;

    // 0x140e4900b: imul r11, rax
    r11 = t83;

    // 0x140e4900f: mov rcx, r11
    rcx = v5995;

    // 0x140e49012: shr rcx, 0x3c
    rcx = t84;

    // 0x140e49016: mov rbx, r11
    rbx = v5995;

    // 0x140e49019: shr rbx, 0x20
    rbx = t85;

    // 0x140e4901d: shr rbx, cl
    rbx = t86;

    // 0x140e49020: xor rbx, r11
    rbx = t87;

    // 0x140e49023: imul rbx, rax
    rbx = t88;

    // 0x140e49027: xor rbx, r8
    rbx = t89;

    // 0x140e49037: sete r10b
    r10 = t90;

    // 0x140e49049: mov r11, r13
    r11 = v5687;

    // 0x140e4904c: xor r11, rdi
    r11 = t91;

    // 0x140e4904f: imul r11, rdi
    r11 = t92;

    // 0x140e49053: mov rcx, r11
    rcx = v6069;

    // 0x140e49056: shr rcx, 0x3c
    rcx = t93;

    // 0x140e4905a: mov rax, r11
    rax = v6069;

    // 0x140e4905d: shr rax, 0x20
    rax = t94;

    // 0x140e49061: shr rax, cl
    rax = t95;

    // 0x140e4906e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3874;

    // 0x140e49072: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4379;

    // 0x140e4907d: xor rax, r11
    rax = t96;

    // 0x140e49080: imul rax, rdi
    rax = t97;

    // 0x140e49084: xor rax, r8
    rax = t98;

    // 0x140e4908b: sub rax, r14
    rax = t99;

    // 0x140e4908e: sub rax, qword ptr [rbp - 0xb0]
    rax = t100;

    // 0x140e49095: sub rax, r9
    rax = v6152;

    // 0x140e49098: sub rax, rsi
    rax = t101;

    // 0x140e490a5: add rcx, rax
    rcx = t102;

    // 0x140e490a8: add rdx, qword ptr [rbp - 0xa8]
    rdx = t103;

    // 0x140e490af: add rdx, rsi
    rdx = t104;

    // 0x140e490bc: add rsi, rdx
    rsi = t105;

    // 0x140e490bf: and r12b, byte ptr [rbp - 0x18]
    r12 = t106;

    // 0x140e490c3: and r12b, r10b
    r12 = t107;

    // 0x140e490c6: movzx r13d, r12b
    r13 = t108;

    // 0x140e490ca: and r13d, dword ptr [rbp - 0x60]
    r13 = t109;

    // 0x140e490ce: imul rcx, r13
    rcx = t110;

    // 0x140e490d2: add rsi, rcx
    rsi = t111;

    // 0x140e490d5: mov rdi, rsi
    rdi = v6242;

    // 0x140e490dc: mov r8, qword ptr [rbp - 0x70]
    r8 = v4958;

    // 0x140e490e9: mov rdx, r15
    rdx = v5870;

    // 0x140e490ef: mov rax, qword ptr [rbp - 0xf0]
    rax = v2805;

    // 0x140e490f6: sub rax, rdx
    rax = v6291;

    // 0x140e490f9: mov r12, qword ptr [rbp - 0x58]
    r12 = v4977;

    // 0x140e490fd: or r12, qword ptr [rbp - 0x20]
    r12 = t112;

    // 0x140e49105: or r12, qword ptr [rbp - 0x90]
    r12 = v6303;

    // 0x140e4910c: mov rsi, rax
    rsi = v6293;

    // 0x140e4910f: imul rsi, r12
    rsi = t113;

    // 0x140e49113: add rdx, rsi
    rdx = v6330;

    // 0x140e49116: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2990;

    // 0x140e4911d: sub r9, rdx
    r9 = t114;

    // 0x140e49120: mov r11, qword ptr [rbp - 0x78]
    r11 = v5440;

    // 0x140e49124: imul r9, r11
    r9 = v6344;

    // 0x140e49131: mov r8, r15
    r8 = v5870;

    // 0x140e49137: add rsi, r9
    rsi = t115;

    // 0x140e4913a: sub rax, rsi
    rax = t116;

    // 0x140e4914b: sub r8, rdx
    r8 = t117;

    // 0x140e4914e: sub rcx, rdx
    rcx = t117;

    // 0x140e49151: add rdx, r9
    rdx = t118;

    // 0x140e49154: sub r8, r9
    r8 = t119;

    // 0x140e49157: sub rcx, r9
    rcx = t120;

    // 0x140e4915a: mov r9, qword ptr [rbp - 0x10]
    r9 = v5607;

    // 0x140e49162: add rdx, rax
    rdx = v6422;

    // 0x140e49165: sub r8, rax
    r8 = v6430;

    // 0x140e49168: sub rcx, rax
    rcx = v6438;

    // 0x140e4916b: mov r10, qword ptr [rbp - 0x68]
    r10 = v5832;

    // 0x140e4916f: imul r8, r10
    r8 = v6460;

    // 0x140e49173: add rdx, r8
    rdx = t121;

    // 0x140e49176: sub rcx, r8
    rcx = t122;

    // 0x140e49179: imul rcx, r13
    rcx = t123;

    // 0x140e4917d: add rcx, rdx
    rcx = t124;

    // 0x140e49180: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x140e4918e: mov rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x140e49192: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3003;

    // 0x140e49199: sub rax, rsi
    rax = t125;

    // 0x140e4919c: mov rcx, r12
    rcx = v6321;

    // 0x140e4919f: imul rcx, rax
    rcx = t126;

    // 0x140e491a3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3717;

    // 0x140e491a7: sub rdx, rsi
    rdx = t127;

    // 0x140e491aa: sub rdx, rcx
    rdx = t128;

    // 0x140e491ad: imul rdx, r11
    rdx = v6562;

    // 0x140e491b1: add rdx, rcx
    rdx = t129;

    // 0x140e491b4: add rsi, rdx
    rsi = t130;

    // 0x140e491b7: sub rax, rdx
    rax = t131;

    // 0x140e491be: add rsi, rax
    rsi = v6582;

    // 0x140e491c1: add rax, rdx
    rax = v6574;

    // 0x140e491c4: mov rcx, r13
    rcx = v6231;

    // 0x140e491c7: or rcx, r10
    rcx = t132;

    // 0x140e491ce: neg rax
    rax = t133;

    // 0x140e491d1: imul rax, rcx
    rax = t134;

    // 0x140e491d5: add rax, rsi
    rax = t135;

    // 0x140e491dc: mov rax, qword ptr [rbp - 0x100]
    rax = v2949;

    // 0x140e491e3: mov rsi, rax
    rsi = v6669;

    // 0x140e491e6: shr rsi, 0x25
    rsi = t136;

    // 0x140e491ea: lea r8, [rax + 0x48]
    r8 = t137;

    // 0x140e491ee: mov rcx, rax
    rcx = v6669;

    // 0x140e491fb: and r8, rdx
    r8 = t138;

    // 0x140e49202: adc esi, 0
    rsi = t139;

    // 0x140e49205: shl rsi, 0x25
    rsi = t140;

    // 0x140e49209: or rsi, r8
    rsi = t141;

    // 0x140e4920c: mov rax, qword ptr [rbp - 0x80]
    rax = v2831;

    // 0x140e49210: sub rax, rsi
    rax = t142;

    // 0x140e49213: mov r8, r11
    r8 = v6352;

    // 0x140e49216: or r8, r9
    r8 = v6734;

    // 0x140e49219: or r8, r12
    r8 = t143;

    // 0x140e4921c: imul r8, rax
    r8 = t144;

    // 0x140e49220: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2892;

    // 0x140e49227: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2844;

    // 0x140e49231: sub rdi, rsi
    rdi = t145;

    // 0x140e49234: add rsi, r8
    rsi = t146;

    // 0x140e49237: sub rdi, r8
    rdi = t147;

    // 0x140e4923a: sub rax, r8
    rax = t148;

    // 0x140e4923d: imul rdi, r10
    rdi = v6782;

    // 0x140e49241: add rsi, rdi
    rsi = t149;

    // 0x140e49244: sub rax, rdi
    rax = t150;

    // 0x140e49247: imul rax, r13
    rax = t151;

    // 0x140e4924b: add rax, rsi
    rax = t152;

    // 0x140e4925c: imul rsi, rcx
    rsi = t153;

    // 0x140e49260: imul rsi, r13
    rsi = t154;

    // 0x140e49264: add rsi, rcx
    rsi = t155;

    // 0x140e4927c: imul rsi, r13
    rsi = t156;

    // 0x140e49280: add rsi, r9
    rsi = t157;

    // 0x140e4928a: mov r9, r15
    r9 = v5870;

    // 0x140e4928d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3016;

    // 0x140e49294: or r9, rdi
    r9 = v6901;

    // 0x140e49297: lea r8, [r15 + rdi]
    r8 = v6901;

    // 0x140e4929b: mov rsi, r8
    rsi = v6910;

    // 0x140e4929e: sub rsi, r9
    rsi = t158;

    // 0x140e492a1: mov r9, r15
    r9 = v5870;

    // 0x140e492a7: mov r10, r8
    r10 = v6910;

    // 0x140e492aa: and r10, rdx
    r10 = t159;

    // 0x140e492ad: mov rbx, rdi
    rbx = v6901;

    // 0x140e492b0: shr rbx, 0x25
    rbx = t160;

    // 0x140e492b4: mov r14, r15
    r14 = v5870;

    // 0x140e492be: or eax, ebx
    rax = t161;

    // 0x140e492c3: adc r14d, ebx
    r14 = t162;

    // 0x140e492c6: and rdx, rsi
    rdx = t163;

    // 0x140e492cc: sbb r14d, eax
    r14 = t164;

    // 0x140e492cf: shl r14, 0x25
    r14 = t165;

    // 0x140e492d3: or r14, rdx
    r14 = t166;

    // 0x140e492d6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2975;

    // 0x140e492dd: sub rcx, r14
    rcx = t167;

    // 0x140e492e0: mov rax, rcx
    rax = v7025;

    // 0x140e492e3: imul rax, r12
    rax = t168;

    // 0x140e492e7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3717;

    // 0x140e492eb: sub rdx, r14
    rdx = t169;

    // 0x140e492ee: lea r10, [rax + r14]
    r10 = t170;

    // 0x140e492f2: sub rdx, rax
    rdx = t171;

    // 0x140e492f5: imul rdx, r11
    rdx = v7051;

    // 0x140e492f9: add rax, rdx
    rax = t172;

    // 0x140e492fc: sub rcx, rax
    rcx = t173;

    // 0x140e492ff: mov r11, qword ptr [rbp - 0x10]
    r11 = v5607;

    // 0x140e49307: lea r9, [r10 + rdx]
    r9 = t174;

    // 0x140e4930b: add r9, rcx
    r9 = v7085;

    // 0x140e49318: mov rbx, r15
    rbx = v5870;

    // 0x140e4931e: and r8, rax
    r8 = t175;

    // 0x140e49325: shr rdi, 0x2a
    rdi = t176;

    // 0x140e4932c: or r14d, edi
    r14 = t177;

    // 0x140e49332: adc r15d, edi
    r15 = t178;

    // 0x140e49335: and rsi, rax
    rsi = t179;

    // 0x140e4933b: sbb r15d, r14d
    r15 = t180;

    // 0x140e4933e: shl r15, 0x2a
    r15 = t181;

    // 0x140e49342: or r15, rsi
    r15 = t182;

    // 0x140e4934f: imul rax, r15
    rax = t183;

    // 0x140e49353: sub r15, r10
    r15 = t184;

    // 0x140e49356: sub rax, r10
    rax = t185;

    // 0x140e49359: sub r15, rdx
    r15 = t186;

    // 0x140e4935c: sub rax, rdx
    rax = t187;

    // 0x140e4935f: sub r15, rcx
    r15 = v7214;

    // 0x140e49362: sub rax, rcx
    rax = v7222;

    // 0x140e49365: mov r14, qword ptr [rbp - 0x68]
    r14 = v5832;

    // 0x140e49369: imul r15, r14
    r15 = v7230;

    // 0x140e4936d: add r9, r15
    r9 = t188;

    // 0x140e49370: sub rax, r15
    rax = t189;

    // 0x140e49373: imul rax, r13
    rax = t190;

    // 0x140e49377: add rax, r9
    rax = t191;

    // 0x140e4937a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x140e49388: mov r10, qword ptr [rbp - 0x70]
    r10 = v4958;

    // 0x140e49397: or rax, qword ptr [rbp - 0x108]
    rax = v3631;

    // 0x140e4939e: or rax, r11
    rax = v7079;

    // 0x140e493a1: mov r15, qword ptr [rbp - 0x50]
    r15 = v6620;

    // 0x140e493a5: or rax, r15
    rax = v7322;

    // 0x140e493a8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4110;

    // 0x140e493af: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4264;

    // 0x140e493b9: imul rdx, rax
    rdx = t192;

    // 0x140e493bd: add rdx, rcx
    rdx = t193;

    // 0x140e493c0: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3042;

    // 0x140e493c7: mov r8, qword ptr [rbp - 0x128]
    r8 = v3117;

    // 0x140e493ce: sub r8, rdi
    r8 = v7357;

    // 0x140e493d1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3029;

    // 0x140e493d8: mov r9, qword ptr [rbp - 0x130]
    r9 = v3138;

    // 0x140e493df: sbb r9, rsi
    r9 = v7369;

    // 0x140e493e2: mov al, byte ptr [rbp - 0x18]
    rax = t194;

    // 0x140e493e5: and al, byte ptr [rbp - 1]
    rax = t195;

    // 0x140e493e8: and al, byte ptr [rbp - 0x30]
    rax = t196;

    // 0x140e493eb: movzx eax, al
    rax = t197;

    // 0x140e493ee: or eax, r10d
    rax = t198;

    // 0x140e493f1: and eax, dword ptr [rbp - 0x60]
    rax = t199;

    // 0x140e493fc: add r8, rdi
    r8 = v7355;

    // 0x140e49417: mov rax, qword ptr [rbp - 0x88]
    rax = v3055;

    // 0x140e4941e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5876;

    // 0x140e49422: sub rax, rdx
    rax = v7472;

    // 0x140e49425: imul r12, rax
    r12 = t200;

    // 0x140e49429: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3717;

    // 0x140e4942d: sub rcx, rdx
    rcx = v7488;

    // 0x140e49430: sub rcx, r12
    rcx = t201;

    // 0x140e49433: mov r8, qword ptr [rbp - 0x78]
    r8 = v5440;

    // 0x140e49437: imul rcx, r8
    rcx = v7498;

    // 0x140e4943b: add rcx, r12
    rcx = t202;

    // 0x140e4943e: add rdx, rcx
    rdx = v7512;

    // 0x140e49441: sub rax, rcx
    rax = t203;

    // 0x140e49448: add rdx, rax
    rdx = v7520;

    // 0x140e4944b: add rax, rcx
    rax = v7512;

    // 0x140e4944e: neg rax
    rax = t204;

    // 0x140e49451: imul rax, r15
    rax = t205;

    // 0x140e49455: add rax, rdx
    rax = t206;

    // 0x140e4946c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x140e49473: mov rcx, rdi
    rcx = v7596;

    // 0x140e4948d: add rcx, qword ptr [rbp - 0x38]
    rcx = t207;

    // 0x140e49495: sub rcx, rdx
    rcx = v7626;

    // 0x140e494a2: add rsi, rcx
    rsi = t208;

    // 0x140e494a5: add rdx, rax
    rdx = v7589;

    // 0x140e494b5: imul rsi, r13
    rsi = t209;

    // 0x140e494b9: add rax, rsi
    rax = t210;

    // 0x140e494cd: add rax, qword ptr [rbp - 0xd0]
    rax = t211;

    // 0x140e494d4: imul rax, qword ptr [rbp - 0x20]
    rax = t212;

    // 0x140e494d9: mov rdx, rdi
    rdx = v7596;

    // 0x140e494dc: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2962;

    // 0x140e494f3: add rcx, rax
    rcx = t213;

    // 0x140e49507: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4743;

    // 0x140e4952a: add rdx, rcx
    rdx = v7766;

    // 0x140e4952d: imul rdx, qword ptr [rbp - 0x58]
    rdx = t214;

    // 0x140e49532: sub rcx, rdx
    rcx = t215;

    // 0x140e4953f: add rsi, rcx
    rsi = t216;

    // 0x140e49542: imul rsi, r8
    rsi = v7790;

    // 0x140e49546: sub rcx, rsi
    rcx = t217;

    // 0x140e49553: lea r8, [rcx + rdi]
    r8 = t218;

    // 0x140e4955b: sub rcx, r8
    rcx = v7802;

    // 0x140e49568: add r9, rcx
    r9 = t219;

    // 0x140e4956b: imul r9, r14
    r9 = v7828;

    // 0x140e4956f: sub rcx, r9
    rcx = t220;

    // 0x140e49572: add rcx, rdi
    rcx = t221;

    // 0x140e49575: imul rcx, r13
    rcx = t222;

    // 0x140e49579: add rax, r10
    rax = v7713;

    // 0x140e4957c: add rax, rdx
    rax = t223;

    // 0x140e4957f: add rax, rsi
    rax = t224;

    // 0x140e49582: add rax, r8
    rax = v7876;

    // 0x140e49585: add rax, r9
    rax = t225;

    // 0x140e49588: add rax, rcx
    rax = t226;

    // 0x140e49595: add rcx, rax
    rcx = t227;

    // 0x140e49598: add rcx, qword ptr [rbp - 0x48]
    rcx = t228;

    // 0x140e4959c: mov r12, rbx
    r12 = v7280;

    // 0x140e495a6: pop rbp
    rbp = v2057;

    // 0x1404834aa: mov rsp, r12
    rsp = v7926;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6502;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6650;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6822;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6851;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7272;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7347;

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
    rdx = v7568;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7960;

    // 0x14014ff7b: mov rax, rcx
    rax = v7954;

    // 0x14014ff88: mov r10, rsi
    r10 = v8088;

    // 0x14014ff8b: imul r10, r8
    r10 = t229;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8096;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t230;

    // 0x14014ff96: mov rcx, r10
    rcx = v8096;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t231;

    // 0x14014ff9d: shr rbx, cl
    rbx = t232;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8010;

    // 0x14014ffa3: xor rbx, r10
    rbx = t233;

    // 0x14014ffa6: imul rbx, r8
    rbx = t234;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t235;

    // 0x14014ffad: shl rax, 0x30
    rax = t236;

    // 0x14014ffb1: or rax, r9
    rax = t237;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t238;

    // 0x14014ffc9: neg rcx
    rcx = t239;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t240;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t241;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t242;

    // 0x14014fff8: imul rdx, rbx
    rdx = t243;

    // 0x140150003: sub r9, rdx
    r9 = t244;

    // 0x140150006: mov rdx, rax
    rdx = v8152;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x14043323a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423cb7df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423cb7f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e48547: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e48556: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x21;
    *(uint8_t*)0x7fff001fed8e = 0x59;
    *(uint8_t*)0x7fff001fed8d = 0xb4;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x12;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xc9;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x140e48562: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t329;
    *(uint8_t*)0x7fff001fed46 = t330;
    *(uint8_t*)0x7fff001fed45 = t331;
    *(uint8_t*)0x7fff001fed44 = t332;
    *(uint8_t*)0x7fff001fed43 = t333;
    *(uint8_t*)0x7fff001fed42 = t334;
    *(uint8_t*)0x7fff001fed41 = t335;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140e4856e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t336;
    *(uint8_t*)0x7fff001fede6 = t337;
    *(uint8_t*)0x7fff001fede5 = t338;
    *(uint8_t*)0x7fff001fede4 = t339;
    *(uint8_t*)0x7fff001fede3 = t340;
    *(uint8_t*)0x7fff001fede2 = t341;
    *(uint8_t*)0x7fff001fede1 = t342;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x140e48577: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x140e48597: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1d59da82dc1b6a6;

    // 0x140e485c7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2892;

    // 0x140e485ec: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t343;
    *(uint8_t*)0x7fff001fedee = t344;
    *(uint8_t*)0x7fff001feded = t345;
    *(uint8_t*)0x7fff001fedec = t346;
    *(uint8_t*)0x7fff001fedeb = t347;
    *(uint8_t*)0x7fff001fedea = t348;
    *(uint8_t*)0x7fff001fede9 = t349;
    *(uint64_t*)0x7fff001fede8 = v2936;

    // 0x140e485f8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t350;
    *(uint8_t*)0x7fff001fed36 = t351;
    *(uint8_t*)0x7fff001fed35 = t352;
    *(uint8_t*)0x7fff001fed34 = t353;
    *(uint8_t*)0x7fff001fed33 = t354;
    *(uint8_t*)0x7fff001fed32 = t355;
    *(uint8_t*)0x7fff001fed31 = t356;
    *(uint64_t*)0x7fff001fed30 = v2949;

    // 0x140e48607: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2962;

    // 0x140e48616: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t357;
    *(uint8_t*)0x7fff001fed16 = t358;
    *(uint8_t*)0x7fff001fed15 = t359;
    *(uint8_t*)0x7fff001fed14 = t360;
    *(uint8_t*)0x7fff001fed13 = t361;
    *(uint8_t*)0x7fff001fed12 = t362;
    *(uint8_t*)0x7fff001fed11 = t363;
    *(uint64_t*)0x7fff001fed10 = v2975;

    // 0x140e4862d: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t364;
    *(uint8_t*)0x7fff001fed4e = t365;
    *(uint8_t*)0x7fff001fed4d = t366;
    *(uint8_t*)0x7fff001fed4c = t367;
    *(uint8_t*)0x7fff001fed4b = t368;
    *(uint8_t*)0x7fff001fed4a = t369;
    *(uint8_t*)0x7fff001fed49 = t370;
    *(uint64_t*)0x7fff001fed48 = v2990;

    // 0x140e4863c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t371;
    *(uint8_t*)0x7fff001fed3e = t372;
    *(uint8_t*)0x7fff001fed3d = t373;
    *(uint8_t*)0x7fff001fed3c = t374;
    *(uint8_t*)0x7fff001fed3b = t375;
    *(uint8_t*)0x7fff001fed3a = t376;
    *(uint8_t*)0x7fff001fed39 = t377;
    *(uint64_t*)0x7fff001fed38 = v3003;

    // 0x140e4864b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t378;
    *(uint8_t*)0x7fff001fed1e = t379;
    *(uint8_t*)0x7fff001fed1d = t380;
    *(uint8_t*)0x7fff001fed1c = t381;
    *(uint8_t*)0x7fff001fed1b = t382;
    *(uint8_t*)0x7fff001fed1a = t383;
    *(uint8_t*)0x7fff001fed19 = t384;
    *(uint64_t*)0x7fff001fed18 = v3016;

    // 0x140e4865a: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3029;

    // 0x140e48669: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3042;

    // 0x140e48678: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t385;
    *(uint8_t*)0x7fff001fedae = t386;
    *(uint8_t*)0x7fff001fedad = t387;
    *(uint8_t*)0x7fff001fedac = t388;
    *(uint8_t*)0x7fff001fedab = t389;
    *(uint8_t*)0x7fff001fedaa = t390;
    *(uint8_t*)0x7fff001feda9 = t391;
    *(uint64_t*)0x7fff001feda8 = v3055;

    // 0x140e4867f: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x30;
    *(uint32_t*)0x7fff001ff078 = 0x30;

    // 0x140e486bd: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3117;

    // 0x140e486cd: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3138;

    // 0x140e486e2: movdqu xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x140e48716: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x2;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint32_t*)0x7fff001ff090 = 0x200;

    // 0x140e4873a: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x140e48758: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb99ef6aee9f8bc4e;

    // 0x140e487b1: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x46;
    *(uint8_t*)0x7fff001fee1e = 0xe;
    *(uint8_t*)0x7fff001fee1d = 0x5a;
    *(uint8_t*)0x7fff001fee1c = 0xde;
    *(uint8_t*)0x7fff001fee1b = 0xdc;
    *(uint8_t*)0x7fff001fee1a = 0x36;
    *(uint8_t*)0x7fff001fee19 = 0xfa;
    *(uint64_t*)0x7fff001fee18 = v3410;

    // 0x140e487d6: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3353;

    // 0x140e48807: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3526;

    // 0x140e4883a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8820fc0a8f42c6b6;

    // 0x140e48844: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3599;

    // 0x140e48854: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8820fc0a8f42c6b5;

    // 0x140e4885b: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3631;

    // 0x140e48868: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2917;

    // 0x140e48873: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2844;

    // 0x140e4887d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x26;
    *(uint8_t*)0x7fff001fee06 = 0x7;
    *(uint8_t*)0x7fff001fee05 = 0x62;
    *(uint8_t*)0x7fff001fee04 = 0x3f;
    *(uint8_t*)0x7fff001fee03 = 0x42;
    *(uint8_t*)0x7fff001fee02 = 0x57;
    *(uint8_t*)0x7fff001fee01 = 0x8c;
    *(uint64_t*)0x7fff001fee00 = v3687;

    // 0x140e4889b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xf;
    *(uint8_t*)0x7fff001fee0e = 0x5;
    *(uint8_t*)0x7fff001fee0d = 0x23;
    *(uint8_t*)0x7fff001fee0c = 0xfc;
    *(uint8_t*)0x7fff001fee0b = 0xad;
    *(uint8_t*)0x7fff001fee0a = 0xb8;
    *(uint8_t*)0x7fff001fee09 = 0x75;
    *(uint64_t*)0x7fff001fee08 = v3717;

    // 0x140e488af: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140e4891b: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3874;

    // 0x140e489af: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e489f1: cmp r15, rdx
    *(bytes<0>*)<sym> = v3948;

    // 0x140e489f8: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3987;

    // 0x140e48a17: cmp r14, r10
    *(bytes<0>*)<sym> = v4030;

    // 0x140e48a2e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x13;
    *(uint8_t*)0x7fff001fed56 = 0xd7;
    *(uint8_t*)0x7fff001fed55 = 0x55;
    *(uint8_t*)0x7fff001fed54 = 0x1e;
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0xd2;
    *(uint8_t*)0x7fff001fed51 = 0x42;
    *(uint64_t*)0x7fff001fed50 = v4264;

    // 0x140e48a98: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v4379;

    // 0x140e48bc7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa242d7afdb9da1eb;

    // 0x140e48bd7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4743;

    // 0x140e48caa: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4977;

    // 0x140e48cf9: cmp r10, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x140e48d27: movzx eax, al
    *(bytes<0>*)<sym> = t393;
    *(bytes<0>*)<sym> = t394;

    // 0x140e48d2a: and r10d, eax
    *(bytes<0>*)<sym> = t395;

    // 0x140e48d2d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t396;
    *(uint8_t*)0x7fff001fee16 = t397;
    *(uint8_t*)0x7fff001fee15 = t398;
    *(uint8_t*)0x7fff001fee14 = t399;
    *(uint8_t*)0x7fff001fee13 = t400;
    *(uint8_t*)0x7fff001fee12 = t401;
    *(uint8_t*)0x7fff001fee11 = t402;
    *(uint64_t*)0x7fff001fee10 = v5136;

    // 0x140e48d3b: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t403;
    *(uint8_t*)0x7fff001fed66 = t404;
    *(uint8_t*)0x7fff001fed65 = t405;
    *(uint8_t*)0x7fff001fed64 = t406;
    *(uint8_t*)0x7fff001fed63 = t407;
    *(uint8_t*)0x7fff001fed62 = t408;
    *(uint8_t*)0x7fff001fed61 = t409;
    *(uint64_t*)0x7fff001fed60 = v5165;

    // 0x140e48e06: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xf3;
    *(uint8_t*)0x7fff001fedc6 = 0x71;
    *(uint8_t*)0x7fff001fedc5 = 0x7c;
    *(uint8_t*)0x7fff001fedc4 = 0x29;
    *(uint8_t*)0x7fff001fedc3 = 0xe3;
    *(uint8_t*)0x7fff001fedc2 = 0x77;
    *(uint8_t*)0x7fff001fedc1 = 0xa;
    *(uint64_t*)0x7fff001fedc0 = v4958;

    // 0x140e48e20: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5440;

    // 0x140e48e3e: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4110;

    // 0x140e48e76: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x910de10bef662455;

    // 0x140e48eae: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5607;

    // 0x140e48ebc: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x5c;
    *(uint8_t*)0x7fff001fed76 = 0x18;
    *(uint8_t*)0x7fff001fed75 = 0x9e;
    *(uint8_t*)0x7fff001fed74 = 0x12;
    *(uint8_t*)0x7fff001fed73 = 0x43;
    *(uint8_t*)0x7fff001fed72 = 0x16;
    *(uint8_t*)0x7fff001fed71 = 0x5f;
    *(uint64_t*)0x7fff001fed70 = v5638;

    // 0x140e48ec9: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t410;
    *(uint8_t*)0x7fff001fed86 = t411;
    *(uint8_t*)0x7fff001fed85 = t412;
    *(uint8_t*)0x7fff001fed84 = t413;
    *(uint8_t*)0x7fff001fed83 = t414;
    *(uint8_t*)0x7fff001fed82 = t415;
    *(uint8_t*)0x7fff001fed81 = t416;
    *(uint64_t*)0x7fff001fed80 = v5457;

    // 0x140e48f5d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5832;

    // 0x140e48f72: cmp rdi, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x140e48f99: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5876;

    // 0x140e48fd8: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001fece7 = 0xf;
    *(uint8_t*)0x7fff001fece6 = 0x5;
    *(uint8_t*)0x7fff001fece5 = 0x23;
    *(uint8_t*)0x7fff001fece4 = 0xfc;
    *(uint8_t*)0x7fff001fece3 = 0xad;
    *(uint8_t*)0x7fff001fece2 = 0xb8;
    *(uint8_t*)0x7fff001fece1 = 0x75;
    *(uint64_t*)0x7fff001fece0 = v5937;

    // 0x140e48ff0: cmp rbx, rax
    *(bytes<0>*)<sym> = t418;

    // 0x140e49034: cmp rbx, rax
    *(bytes<0>*)<sym> = t419;

    // 0x140e4903b: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t420;
    *(uint8_t*)0x7fff001fee2f = t420;

    // 0x140e49079: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6102;

    // 0x140e49087: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t421;
    *(uint8_t*)0x7fff001fedfe = t422;
    *(uint8_t*)0x7fff001fedfd = t423;
    *(uint8_t*)0x7fff001fedfc = t424;
    *(uint8_t*)0x7fff001fedfb = t425;
    *(uint8_t*)0x7fff001fedfa = t426;
    *(uint8_t*)0x7fff001fedf9 = t427;
    *(uint64_t*)0x7fff001fedf8 = v6126;

    // 0x140e490c6: movzx r13d, r12b
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x140e490ca: and r13d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t430;

    // 0x140e490d8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
    *(uint64_t*)0x7fff001fede8 = v6242;

    // 0x140e49101: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t438;
    *(uint8_t*)0x7fff001fedde = t439;
    *(uint8_t*)0x7fff001feddd = t440;
    *(uint8_t*)0x7fff001feddc = t441;
    *(uint8_t*)0x7fff001feddb = t442;
    *(uint8_t*)0x7fff001fedda = t443;
    *(uint8_t*)0x7fff001fedd9 = t444;
    *(uint64_t*)0x7fff001fedd8 = v6303;

    // 0x140e49187: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v6250;

    // 0x140e4918a: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
    *(uint64_t*)0x7fff001fee48 = v6502;

    // 0x140e491ca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t459;
    *(uint8_t*)0x7fff001fede6 = t460;
    *(uint8_t*)0x7fff001fede5 = t461;
    *(uint8_t*)0x7fff001fede4 = t462;
    *(uint8_t*)0x7fff001fede3 = t463;
    *(uint8_t*)0x7fff001fede2 = t464;
    *(uint8_t*)0x7fff001fede1 = t465;
    *(uint64_t*)0x7fff001fede0 = v6620;

    // 0x140e491d8: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t466;
    *(uint8_t*)0x7fff001fee76 = t467;
    *(uint8_t*)0x7fff001fee75 = t468;
    *(uint8_t*)0x7fff001fee74 = t469;
    *(uint8_t*)0x7fff001fee73 = t470;
    *(uint8_t*)0x7fff001fee72 = t471;
    *(uint8_t*)0x7fff001fee71 = t472;
    *(uint64_t*)0x7fff001fee70 = v6650;

    // 0x140e491fe: cmp r8, 0x48
    *(bytes<0>*)<sym> = t473;

    // 0x140e49202: adc esi, 0
    *(bytes<0>*)<sym> = t474;

    // 0x140e4924e: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t475;
    *(uint8_t*)0x7fff001fee8e = t476;
    *(uint8_t*)0x7fff001fee8d = t477;
    *(uint8_t*)0x7fff001fee8c = t478;
    *(uint8_t*)0x7fff001fee8b = t479;
    *(uint8_t*)0x7fff001fee8a = t480;
    *(uint8_t*)0x7fff001fee89 = t481;
    *(uint64_t*)0x7fff001fee88 = v6822;

    // 0x140e49267: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t482;
    *(uint8_t*)0x7fff001feece = t483;
    *(uint8_t*)0x7fff001feecd = t484;
    *(uint8_t*)0x7fff001feecc = t485;
    *(uint8_t*)0x7fff001feecb = t486;
    *(uint8_t*)0x7fff001feeca = t487;
    *(uint8_t*)0x7fff001feec9 = t488;
    *(uint64_t*)0x7fff001feec8 = v6851;

    // 0x140e49283: mov qword ptr [r14 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t489;
    *(uint8_t*)0x7fff001feeee = t490;
    *(uint8_t*)0x7fff001feeed = t491;
    *(uint8_t*)0x7fff001feeec = t492;
    *(uint8_t*)0x7fff001feeeb = t493;
    *(uint8_t*)0x7fff001feeea = t494;
    *(uint8_t*)0x7fff001feee9 = t495;
    *(uint64_t*)0x7fff001feee8 = v6880;

    // 0x140e492be: or eax, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x140e492c0: cmp r10, r9
    *(bytes<0>*)<sym> = v6933;

    // 0x140e492c3: adc r14d, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x140e492c9: cmp r10, rdx
    *(bytes<0>*)<sym> = t498;

    // 0x140e492cc: sbb r14d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x140e4932c: or r14d, edi
    *(bytes<0>*)<sym> = t500;

    // 0x140e4932f: cmp r8, rbx
    *(bytes<0>*)<sym> = v7106;

    // 0x140e49332: adc r15d, edi
    *(bytes<0>*)<sym> = t501;

    // 0x140e49338: cmp r8, rsi
    *(bytes<0>*)<sym> = t502;

    // 0x140e4933b: sbb r15d, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x140e49381: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t504;
    *(uint8_t*)0x7fff001fef2e = t505;
    *(uint8_t*)0x7fff001fef2d = t506;
    *(uint8_t*)0x7fff001fef2c = t507;
    *(uint8_t*)0x7fff001fef2b = t508;
    *(uint8_t*)0x7fff001fef2a = t509;
    *(uint8_t*)0x7fff001fef29 = t510;
    *(uint64_t*)0x7fff001fef28 = v7272;

    // 0x140e493eb: movzx eax, al
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x140e493ee: or eax, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x140e493f1: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t514;

    // 0x140e49402: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t515;
    *(uint8_t*)0x7fff001fef36 = t516;
    *(uint8_t*)0x7fff001fef35 = t517;
    *(uint8_t*)0x7fff001fef34 = t518;
    *(uint8_t*)0x7fff001fef33 = t519;
    *(uint8_t*)0x7fff001fef32 = t520;
    *(uint8_t*)0x7fff001fef31 = t521;
    *(uint64_t*)0x7fff001fef30 = v7347;

    // 0x140e49409: mov qword ptr [rbx + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v7431;

    // 0x140e49410: mov qword ptr [rbx + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7423;

    // 0x140e49458: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t522;
    *(uint8_t*)0x7fff001fefb6 = t523;
    *(uint8_t*)0x7fff001fefb5 = t524;
    *(uint8_t*)0x7fff001fefb4 = t525;
    *(uint8_t*)0x7fff001fefb3 = t526;
    *(uint8_t*)0x7fff001fefb2 = t527;
    *(uint8_t*)0x7fff001fefb1 = t528;
    *(uint64_t*)0x7fff001fefb0 = v7568;

    // 0x140e494bc: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t529;
    *(uint8_t*)0x7fff001fefde = t530;
    *(uint8_t*)0x7fff001fefdd = t531;
    *(uint8_t*)0x7fff001fefdc = t532;
    *(uint8_t*)0x7fff001fefdb = t533;
    *(uint8_t*)0x7fff001fefda = t534;
    *(uint8_t*)0x7fff001fefd9 = t535;
    *(uint64_t*)0x7fff001fefd8 = v7678;

    // 0x140e494f6: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t536;
    *(uint8_t*)0x7fff001fefe6 = t537;
    *(uint8_t*)0x7fff001fefe5 = t538;
    *(uint8_t*)0x7fff001fefe4 = t539;
    *(uint8_t*)0x7fff001fefe3 = t540;
    *(uint8_t*)0x7fff001fefe2 = t541;
    *(uint8_t*)0x7fff001fefe1 = t542;
    *(uint64_t*)0x7fff001fefe0 = v7733;

    // 0x1404834ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x1404834b2;

    // 0x1404834ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x1404834be;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t543;
    *(uint8_t*)0x7fff001feff6 = t544;
    *(uint8_t*)0x7fff001feff5 = t545;
    *(uint8_t*)0x7fff001feff4 = t546;
    *(uint8_t*)0x7fff001feff3 = t547;
    *(uint8_t*)0x7fff001feff2 = t548;
    *(uint8_t*)0x7fff001feff1 = t549;
    *(uint64_t*)0x7fff001feff0 = v7966;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t550;
    *(uint8_t*)0x7fff001fefee = t551;
    *(uint8_t*)0x7fff001fefed = t552;
    *(uint8_t*)0x7fff001fefec = t553;
    *(uint8_t*)0x7fff001fefeb = t554;
    *(uint8_t*)0x7fff001fefea = t555;
    *(uint8_t*)0x7fff001fefe9 = t556;
    *(uint64_t*)0x7fff001fefe8 = v7974;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v8006;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v8004;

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
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;
```
