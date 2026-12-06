# Devirtualized pseudocode — chain driver_14039eaaa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039eaaa` |
| seed | `0x9e3f79d0a14fb053` |
| insns_emulated | `3400` |
| expected_insns | `929` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048a8b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 5856 |
| stmts after lifting | 2179 |
| constant-only writes before fold | 1196 |
| constant-only writes after fold  | 1196 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 665 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048a8d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3099)
    t2 = zext<?>(v3904)
    t3 = zext<?>(v3913)
    t4 = zext<?>(v3926)
    t5 = (v4767 ^ v4763)
    t6 = (v4769 * v4763)
    t7 = (v4780 >> 0x3c)
    t8 = (v4789 >> 0x20)
    t9 = (v4791 >> (zext<64>(extract<7:0>(v4782)) & 0x3f))
   t10 = (v4807 ^ v4805)
   t11 = (v4809 * v4805)
   t12 = (v4820 >> 0x3c)
   t13 = (v4829 >> 0x20)
   t14 = (v4831 >> (zext<64>(extract<7:0>(v4822)) & 0x3f))
   t15 = (v4798 ^ v4776)
   t16 = (v4845 * v4763)
   t17 = (v4838 ^ v4816)
   t18 = (v4856 * v4805)
   t19 = (v4852 ^ v4863)
   t20 = (v4874 ^ v4867)
   t21 = (v4885 ^ v4883)
   t22 = (v4887 * v4883)
   t23 = (v4898 >> 0x3c)
   t24 = (v4907 >> 0x20)
   t25 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t26 = (v4916 ^ v4894)
   t27 = (v4923 * v4883)
   t28 = (v4930 ^ v4863)
   t29 = (v4941 ^ v4934)
   t30 = (v4952 ^ v4950)
   t31 = (v4954 * v4950)
   t32 = (v4965 >> 0x3c)
   t33 = (v4974 >> 0x20)
   t34 = (v4976 >> (zext<64>(extract<7:0>(v4967)) & 0x3f))
   t35 = (v4943 | v4876)
   t36 = (v4983 ^ v4961)
   t37 = (v4997 * v4950)
   t38 = (v5004 ^ v4863)
   t39 = (v5015 ^ v5008)
   t40 = (v5017 | v4990)
   t41 = concat(0x0, ((v5071 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5077)
   t43 = (v5100 ^ v5098)
   t44 = (v5102 * v5098)
   t45 = (v5113 >> 0x3c)
   t46 = (v5122 >> 0x20)
   t47 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t48 = (v5131 ^ v5109)
   t49 = (v5138 * v5098)
   t50 = (v5145 ^ v4863)
   t51 = (v5149 - v5156)
   t52 = (v5172 + v5164)
   t53 = (v5174 * v5085)
   t54 = (v5182 + v5156)
   t55 = (v5309 - v5228)
   t56 = (v5601 - v5228)
   t57 = (v5603 - v5332)
   t58 = (v5621 ^ v5619)
   t59 = (v5623 * v5619)
   t60 = (v5634 >> 0x3c)
   t61 = (v5643 >> 0x20)
   t62 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
   t63 = (v5659 + v5611)
   t64 = (v5652 ^ v5630)
   t65 = (v5669 * v5619)
   t66 = (v5682 ^ v5680)
   t67 = (v5684 * v5680)
   t68 = (v5695 >> 0x3c)
   t69 = (v5704 >> 0x20)
   t70 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
   t71 = (v5713 ^ v5691)
   t72 = (v5720 * v5680)
   t73 = (v5727 ^ v5676)
   t74 = (v5738 ^ v5731)
   t75 = (v5749 ^ v5747)
   t76 = (v5751 * v5747)
   t77 = (v5762 >> 0x3c)
   t78 = (v5771 >> 0x20)
   t79 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t80 = (v5780 ^ v5758)
   t81 = (v5787 * v5747)
   t82 = (v5794 ^ v5676)
   t83 = (v5807 ^ v5805)
   t84 = (v5809 * v5805)
   t85 = (v5820 >> 0x3c)
   t86 = (v5829 >> 0x20)
   t87 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
   t88 = (v5845 ^ v5798)
   t89 = (v5847 | v5740)
   t90 = (v5838 ^ v5816)
   t91 = (v5861 * v5805)
   t92 = (v5868 ^ v5676)
   t93 = (v5879 ^ v5872)
   t94 = (v5914 + v5228)
   t95 = (v5924 - v5916)
   t96 = (v5881 | v5854)
   t97 = concat(0x0, ((v5956 == 1) ? 0x1 : 0x0))
   t98 = (v5971 ^ v5969)
   t99 = (v5973 * v5969)
  t100 = (v5984 >> 0x3c)
  t101 = (v5993 >> 0x20)
  t102 = (v5995 >> (zext<64>(extract<7:0>(v5986)) & 0x3f))
  t103 = (v6002 ^ v5980)
  t104 = (v6009 * v5969)
  t105 = (v6016 ^ v5676)
  t106 = (v6020 - v5228)
  t107 = (v6038 - v5332)
  t108 = (v6070 + v6062)
  t109 = (v5916 + v2792)
  t110 = (v6096 + v6088)
  t111 = -(v6163)
  t112 = (v6175 | v5034)
  t113 = (v6156 | v6177)
  t114 = (v6202 * v6167)
  t115 = (v6213 & v4765)
  t116 = (v6215 + v6215)
  t117 = (v6230 + v4765)
  t118 = (v6240 - v6222)
  t119 = (v6250 >> 0x25)
  t120 = (v4765 >> 0x24)
  t121 = zext<?>(v6268)
  t122 = zext<?>(v6276)
  t123 = (v6259 & v6294)
  t124 = (v6303 & v6294)
  t125 = (v6232 & v6294)
  t126 = zext<?>(v6327)
  t127 = (v6242 - 0x1)
  t128 = (v6336 & v6294)
  t129 = concat(0x0, ((v6363 == 0) ? 0x1 : 0x0))
  t130 = zext<?>(v6375)
  t131 = zext<?>(v6384)
  t132 = zext<?>(v6387)
  t133 = zext<?>(v6398)
  t134 = zext<?>(v6414)
  t135 = zext<?>(v6440)
  t136 = (v6441 << 0x25)
  t137 = (v6385 << 0x25)
  t138 = (v6456 | v6305)
  t139 = (v6305 - v6163)
  t140 = (v6481 + v6449)
  t141 = (v6489 - v6209)
  t142 = (v6509 + v6163)
  t143 = (v6562 - v6564)
  t144 = (v6566 - v6555)
  t145 = (v6582 + v6574)
  t146 = (v6670 * v5078)
  t147 = (v6660 - v6678)
  t148 = (v6701 + v6693)
  t149 = (v6693 - v6713)
  t150 = (v6736 + v6728)
  t151 = (v6621 * v6787)
  t152 = (v6779 - v6789)
  t153 = (v6801 + v6793)
  t154 = (v6584 - v6789)
  t155 = (v6835 + v6789)
  t156 = (v6819 - v6851)
  t157 = (v6843 + v6851)
  t158 = (v6871 + v6863)
  t159 = (v6926 - v6919)
  t160 = (v6936 + v6928)
  t161 = (v6979 * v6787)
  t162 = (v7000 - v6987)
  t163 = (v7016 + v7008)
  t164 = (v6938 - v6987)
  t165 = (v6987 + v6961)
  t166 = (v7034 - v7050)
  t167 = (v7042 + v7050)
  t168 = (v7070 + v7062)
  t169 = (v3102 + v4469)
  t170 = (v7139 * v6787)
  t171 = (v7155 - v7147)
  t172 = (v7171 - v7147)
  t173 = (v7189 + v7147)
  t174 = (v7179 - v7205)
  t175 = (v7197 + v7205)
  t176 = (v7252 * v6177)
  t177 = (v7283 >> 0x3f)
  t178 = (v7266 - v7260)
  t179 = (v7285 + v7121)
  t180 = (v7312 - v7260)
  t181 = (v7320 - v7300)
  t182 = (v7340 + v7260)
  t183 = (v7348 + v7300)
  t184 = (v7385 - v7383)
  t185 = (v7395 + v7387)
  t186 = (v7460 + v7452)
  t187 = (v7482 + v7474)
  t188 = (v7504 + v6678)
  t189 = (v7512 + v6713)
  t190 = (v7552 + v7544)
  t191 = (v7554 + v6121)
  t192 = (v7807 * v7805)
  t193 = (v7813 >> 0x20)
  t194 = (v7822 >> 0x3c)
  t195 = (v7815 >> (zext<64>(extract<7:0>(v7824)) & 0x3f))
  t196 = (v7831 ^ v7809)
  t197 = (v7838 * v7805)
  t198 = (v7845 ^ v7799)
  t199 = (v7856 * v7849)
  t200 = (v7862 ^ v7858)
  t201 = (v7864 * v7797)
  t202 = (v7875 * v7849)
  t203 = -(v7877)
  t204 = (v7893 * v7849)
  t205 = -(v7895)
  t206 = (v7911 * v7849)
  t207 = (v7917 ^ v7799)
  t208 = (v7919 ^ v7913)
  t209 = (v7801 * v7849)
  t210 = (v7953 - v7949)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v2403)
  t275 = extract<55:48>(v2403)
  t276 = extract<47:40>(v2403)
  t277 = extract<39:32>(v2403)
  t278 = extract<31:24>(v2403)
  t279 = extract<23:16>(v2403)
  t280 = extract<15:8>(v2403)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v2805)
  t296 = extract<55:48>(v2805)
  t297 = extract<47:40>(v2805)
  t298 = extract<39:32>(v2805)
  t299 = extract<31:24>(v2805)
  t300 = extract<23:16>(v2805)
  t301 = extract<15:8>(v2805)
  t302 = extract<63:56>(v3002)
  t303 = extract<55:48>(v3002)
  t304 = extract<47:40>(v3002)
  t305 = extract<39:32>(v3002)
  t306 = extract<31:24>(v3002)
  t307 = extract<23:16>(v3002)
  t308 = extract<15:8>(v3002)
  t309 = extract<63:56>(v3042)
  t310 = extract<55:48>(v3042)
  t311 = extract<47:40>(v3042)
  t312 = extract<39:32>(v3042)
  t313 = extract<31:24>(v3042)
  t314 = extract<23:16>(v3042)
  t315 = extract<15:8>(v3042)
  t316 = extract<63:56>(v3071)
  t317 = extract<55:48>(v3071)
  t318 = extract<47:40>(v3071)
  t319 = extract<39:32>(v3071)
  t320 = extract<31:24>(v3071)
  t321 = extract<23:16>(v3071)
  t322 = extract<15:8>(v3071)
  t323 = extract<31:0>(v2059)
  t324 = extract<63:56>(v3102)
  t325 = extract<55:48>(v3102)
  t326 = extract<47:40>(v3102)
  t327 = extract<39:32>(v3102)
  t328 = extract<31:24>(v3102)
  t329 = extract<23:16>(v3102)
  t330 = extract<15:8>(v3102)
  t331 = extract<63:56>(v3097)
  t332 = extract<55:48>(v3097)
  t333 = extract<47:40>(v3097)
  t334 = extract<39:32>(v3097)
  t335 = extract<31:24>(v3097)
  t336 = extract<23:16>(v3097)
  t337 = extract<15:8>(v3097)
  t338 = (0x5b7b5f7b - v3099)
  t339 = (v3904 + 0xa48eb2a5)
  t340 = (v3913 + v3099)
  t341 = extract<63:56>((v3102 + v4469))
  t342 = extract<55:48>((v3102 + v4469))
  t343 = extract<47:40>((v3102 + v4469))
  t344 = extract<39:32>((v3102 + v4469))
  t345 = extract<31:24>((v3102 + v4469))
  t346 = extract<23:16>((v3102 + v4469))
  t347 = extract<15:8>((v3102 + v4469))
  t348 = extract<31:24>(v3926)
  t349 = extract<23:16>(v3926)
  t350 = extract<15:8>(v3926)
  t351 = extract<7:0>(v3926)
  t352 = (extract<31:0>(v5075) & 0x1)
  t353 = extract<63:56>(v5078)
  t354 = extract<55:48>(v5078)
  t355 = extract<47:40>(v5078)
  t356 = extract<39:32>(v5078)
  t357 = extract<31:24>(v5077)
  t358 = extract<23:16>(v5077)
  t359 = extract<15:8>(v5077)
  t360 = extract<63:56>(v6020)
  t361 = extract<55:48>(v6020)
  t362 = extract<47:40>(v6020)
  t363 = extract<39:32>(v6020)
  t364 = extract<31:24>(v6020)
  t365 = extract<23:16>(v6020)
  t366 = extract<15:8>(v6020)
  t367 = extract<63:56>(v6121)
  t368 = extract<55:48>(v6121)
  t369 = extract<47:40>(v6121)
  t370 = extract<39:32>(v6121)
  t371 = extract<31:24>(v6121)
  t372 = extract<23:16>(v6121)
  t373 = extract<15:8>(v6121)
  t374 = extract<63:56>(v6177)
  t375 = extract<55:48>(v6177)
  t376 = extract<47:40>(v6177)
  t377 = extract<39:32>(v6177)
  t378 = extract<31:24>(v6177)
  t379 = extract<23:16>(v6177)
  t380 = extract<15:8>(v6177)
  t381 = (extract<31:0>(v6261) & 0x6e8fe3f)
  t382 = (extract<31:0>(v6252) - v6268)
  t383 = (v6312 - v6296)
  t384 = (v6276 + zext<?>(v6321))
  t385 = (v6343 - v6294)
  t386 = (v6312 - v6305)
  t387 = (v6327 - zext<?>(v6369))
  t388 = extract<31:0>((0x3747f1f + v6376))
  t389 = (v6375 + extract<31:0>(v6365))
  t390 = (v6384 | 0xf)
  t391 = (v6343 - v6305)
  t392 = (v6387 - (v6398 + zext<?>(v6408)))
  t393 = (v6414 + 0x3747f2e)
  t394 = extract<63:56>(v6463)
  t395 = extract<55:48>(v6463)
  t396 = extract<47:40>(v6463)
  t397 = extract<39:32>(v6463)
  t398 = extract<31:24>(v6463)
  t399 = extract<23:16>(v6463)
  t400 = extract<15:8>(v6463)
  t401 = extract<63:56>(v6527)
  t402 = extract<55:48>(v6527)
  t403 = extract<47:40>(v6527)
  t404 = extract<39:32>(v6527)
  t405 = extract<31:24>(v6527)
  t406 = extract<23:16>(v6527)
  t407 = extract<15:8>(v6527)
  t408 = extract<63:56>(v6517)
  t409 = extract<55:48>(v6517)
  t410 = extract<47:40>(v6517)
  t411 = extract<39:32>(v6517)
  t412 = extract<31:24>(v6517)
  t413 = extract<23:16>(v6517)
  t414 = extract<15:8>(v6517)
  t415 = extract<63:56>(v6678)
  t416 = extract<55:48>(v6678)
  t417 = extract<47:40>(v6678)
  t418 = extract<39:32>(v6678)
  t419 = extract<31:24>(v6678)
  t420 = extract<23:16>(v6678)
  t421 = extract<15:8>(v6678)
  t422 = extract<63:56>(v6713)
  t423 = extract<55:48>(v6713)
  t424 = extract<47:40>(v6713)
  t425 = extract<39:32>(v6713)
  t426 = extract<31:24>(v6713)
  t427 = extract<23:16>(v6713)
  t428 = extract<15:8>(v6713)
  t429 = extract<63:56>(v6896)
  t430 = extract<55:48>(v6896)
  t431 = extract<47:40>(v6896)
  t432 = extract<39:32>(v6896)
  t433 = extract<31:24>(v6896)
  t434 = extract<23:16>(v6896)
  t435 = extract<15:8>(v6896)
  t436 = extract<63:56>(v7084)
  t437 = extract<55:48>(v7084)
  t438 = extract<47:40>(v7084)
  t439 = extract<39:32>(v7084)
  t440 = extract<31:24>(v7084)
  t441 = extract<23:16>(v7084)
  t442 = extract<15:8>(v7084)
  t443 = extract<63:56>(v7231)
  t444 = extract<55:48>(v7231)
  t445 = extract<47:40>(v7231)
  t446 = extract<39:32>(v7231)
  t447 = extract<31:24>(v7231)
  t448 = extract<23:16>(v7231)
  t449 = extract<15:8>(v7231)
  t450 = extract<63:56>(v7364)
  t451 = extract<55:48>(v7364)
  t452 = extract<47:40>(v7364)
  t453 = extract<39:32>(v7364)
  t454 = extract<31:24>(v7364)
  t455 = extract<23:16>(v7364)
  t456 = extract<15:8>(v7364)
  t457 = extract<63:56>(v7634)
  t458 = extract<55:48>(v7634)
  t459 = extract<47:40>(v7634)
  t460 = extract<39:32>(v7634)
  t461 = extract<31:24>(v7634)
  t462 = extract<23:16>(v7634)
  t463 = extract<15:8>(v7634)
  t464 = extract<63:56>(v7610)
  t465 = extract<55:48>(v7610)
  t466 = extract<47:40>(v7610)
  t467 = extract<39:32>(v7610)
  t468 = extract<31:24>(v7610)
  t469 = extract<23:16>(v7610)
  t470 = extract<15:8>(v7610)
  t471 = extract<63:56>(v7632)
  t472 = extract<55:48>(v7632)
  t473 = extract<47:40>(v7632)
  t474 = extract<39:32>(v7632)
  t475 = extract<31:24>(v7632)
  t476 = extract<23:16>(v7632)
  t477 = extract<15:8>(v7632)
  t478 = extract<63:56>(v7618)
  t479 = extract<55:48>(v7618)
  t480 = extract<47:40>(v7618)
  t481 = extract<39:32>(v7618)
  t482 = extract<31:24>(v7618)
  t483 = extract<23:16>(v7618)
  t484 = extract<15:8>(v7618)
  t485 = extract<63:56>(v7650)
  t486 = extract<55:48>(v7650)
  t487 = extract<47:40>(v7650)
  t488 = extract<39:32>(v7650)
  t489 = extract<31:24>(v7650)
  t490 = extract<23:16>(v7650)
  t491 = extract<15:8>(v7650)
  t492 = extract<63:56>(v7640)
  t493 = extract<55:48>(v7640)
  t494 = extract<47:40>(v7640)
  t495 = extract<39:32>(v7640)
  t496 = extract<31:24>(v7640)
  t497 = extract<23:16>(v7640)
  t498 = extract<15:8>(v7640)
  t499 = extract<63:56>(v7648)
  t500 = extract<55:48>(v7648)
  t501 = extract<47:40>(v7648)
  t502 = extract<39:32>(v7648)
  t503 = extract<31:24>(v7648)
  t504 = extract<23:16>(v7648)
  t505 = extract<15:8>(v7648)
  t506 = extract<63:56>(v7654)
  t507 = extract<55:48>(v7654)
  t508 = extract<47:40>(v7654)
  t509 = extract<39:32>(v7654)
  t510 = extract<31:24>(v7654)
  t511 = extract<23:16>(v7654)
  t512 = extract<15:8>(v7654)
  t513 = extract<7:0>(v7955)
  t514 = (0x2 * extract<7:0>(v7955))
  t515 = (0x3 * extract<7:0>(v7955))
  t516 = (0x4 * extract<7:0>(v7955))
  t517 = (0x5 * extract<7:0>(v7955))
  t518 = (0x6 * extract<7:0>(v7955))
  t519 = (0x7 * extract<7:0>(v7955))
  t520 = (0x8 * extract<7:0>(v7955))
  t521 = (0x9 * extract<7:0>(v7955))
  t522 = (0xa * extract<7:0>(v7955))
  t523 = (0xb * extract<7:0>(v7955))
  t524 = (0xc * extract<7:0>(v7955))
  t525 = (0xd * extract<7:0>(v7955))
  t526 = (0xe * extract<7:0>(v7955))
  t527 = (0xf * extract<7:0>(v7955))
  t528 = (0x10 * extract<7:0>(v7955))
  t529 = (0x11 * extract<7:0>(v7955))
  t530 = (0x12 * extract<7:0>(v7955))
  t531 = (0x13 * extract<7:0>(v7955))
  t532 = (0x14 * extract<7:0>(v7955))
  t533 = (0x15 * extract<7:0>(v7955))
  t534 = (0x16 * extract<7:0>(v7955))
  t535 = (0x17 * extract<7:0>(v7955))
  t536 = (0x18 * extract<7:0>(v7955))
  t537 = (0x19 * extract<7:0>(v7955))
  t538 = (0x1a * extract<7:0>(v7955))
  t539 = (0x1b * extract<7:0>(v7955))
  t540 = (0x1c * extract<7:0>(v7955))
  t541 = (0x1d * extract<7:0>(v7955))
  t542 = (0x1e * extract<7:0>(v7955))
  t543 = (0x1f * extract<7:0>(v7955))
  t544 = (0x20 * extract<7:0>(v7955))
  t545 = (0x21 * extract<7:0>(v7955))
  t546 = (0x22 * extract<7:0>(v7955))
  t547 = (0x23 * extract<7:0>(v7955))
  t548 = (0x24 * extract<7:0>(v7955))
  t549 = (0x25 * extract<7:0>(v7955))
  t550 = (0x26 * extract<7:0>(v7955))
  t551 = (0x27 * extract<7:0>(v7955))
  t552 = (0x28 * extract<7:0>(v7955))
  t553 = (0x29 * extract<7:0>(v7955))
  t554 = (0x2a * extract<7:0>(v7955))
  t555 = (0x2b * extract<7:0>(v7955))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140194129: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bd330c: mov rbp, rsp
    rbp = v2770;

    // 0x140bd3316: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bd3321: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140bd332a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140bd3332: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140bd335a: mov rdi, rsi
    rdi = v2848;

    // 0x140bd337a: imul rsi, rdi
    rsi = v2871;

    // 0x140bd337e: mov r13, rdi
    r13 = v2850;

    // 0x140bd33b5: imul rcx, r14
    rcx = v2931;

    // 0x140bd33cb: mov r11, rax
    r11 = v2960;

    // 0x140bd33d5: mov r8, rdi
    r8 = v2964;

    // 0x140bd33ee: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140bd3401: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140bd3414: mov rbx, r11
    rbx = v2962;

    // 0x140bd3417: add rsi, r10
    rsi = v3034;

    // 0x140bd341a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140bd3422: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140bd3431: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140bd343d: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140bd3445: mov r8d, dword ptr [r12 + 0x158]
    r8 = t1;

    // 0x140bd344d: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140bd3495: imul rsi, r13
    rsi = v3158;

    // 0x140bd34b9: imul r15, r14
    r15 = v3197;

    // 0x140bd34c0: mov r11, rdi
    r11 = v3209;

    // 0x140bd34e4: add rsi, r12
    rsi = v3264;

    // 0x140bd351f: imul r10, r13
    r10 = v3325;

    // 0x140bd3523: mov rax, r13
    rax = v2883;

    // 0x140bd3546: imul r11, r14
    r11 = v3366;

    // 0x140bd354a: mov rsi, rdi
    rsi = v3209;

    // 0x140bd356a: mov r13, rbx
    r13 = v3059;

    // 0x140bd356d: add r10, r15
    r10 = v3414;

    // 0x140bd35c5: imul rbx, rax
    rbx = v3464;

    // 0x140bd35c9: mov r15, r12
    r15 = v3502;

    // 0x140bd35cf: imul r15, r14
    r15 = v3527;

    // 0x140bd363a: mov rsi, rax
    rsi = v3337;

    // 0x140bd363d: imul r10, rax
    r10 = v3649;

    // 0x140bd3661: imul r15, r14
    r15 = v3690;

    // 0x140bd3665: mov r11, rdi
    r11 = v3209;

    // 0x140bd3681: mov rbx, r13
    rbx = v3426;

    // 0x140bd3688: add r10, r12
    r10 = v3738;

    // 0x140bd36b5: imul r11, rax
    r11 = v3788;

    // 0x140bd36d9: mov rax, r14
    rax = v2902;

    // 0x140bd36dc: imul r12, r14
    r12 = v3827;

    // 0x140bd36fd: add r11, r15
    r11 = v3875;

    // 0x140bd370a: sub r15d, r8d
    r15 = t2;

    // 0x140bd370d: add r15d, 0xa48eb2a5
    r15 = t3;

    // 0x140bd3714: imul r15d, eax
    r15 = t3;

    // 0x140bd3718: add r15d, r8d
    r15 = t4;

    // 0x140bd3745: imul r14, rsi
    r14 = v3963;

    // 0x140bd376d: imul r12, rax
    r12 = v4013;

    // 0x140bd37a3: add r14, r13
    r14 = v4079;

    // 0x140bd37db: imul rcx, rsi
    rcx = v4160;

    // 0x140bd37ff: imul r12, rax
    r12 = v4199;

    // 0x140bd3836: mov rdi, rdx
    rdi = v4264;

    // 0x140bd3847: mov rax, qword ptr [rbp - 0x68]
    rax = v3084;

    // 0x140bd384b: mov r12, rax
    r12 = v4280;

    // 0x140bd384e: xor r12, r13
    r12 = v4278;

    // 0x140bd3855: mov rcx, r12
    rcx = v4291;

    // 0x140bd385c: mov rdx, r12
    rdx = v4291;

    // 0x140bd3866: add rdi, r8
    rdi = v4272;

    // 0x140bd387e: mov r12, rax
    r12 = v4280;

    // 0x140bd3881: mov r9, rax
    r9 = v4280;

    // 0x140bd3884: xor r12, r8
    r12 = v4350;

    // 0x140bd388b: mov rcx, r12
    rcx = v4363;

    // 0x140bd3892: mov r13, r12
    r13 = v4363;

    // 0x140bd38bd: xor rax, r12
    rax = v4420;

    // 0x140bd38c4: mov rcx, rax
    rcx = v4429;

    // 0x140bd38cb: mov r13, rax
    r13 = v4429;

    // 0x140bd38dc: mov rax, qword ptr [rbp - 0x70]
    rax = v3602;

    // 0x140bd3907: mov rax, r9
    rax = v4354;

    // 0x140bd390a: xor rax, r12
    rax = v4524;

    // 0x140bd3911: mov rcx, rax
    rcx = v4535;

    // 0x140bd3918: mov r13, rax
    r13 = v4535;

    // 0x140bd392c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3568;

    // 0x140bd396b: mov rsi, r9
    rsi = v4354;

    // 0x140bd396e: xor rsi, rax
    rsi = v4642;

    // 0x140bd3975: mov rcx, rsi
    rcx = v4653;

    // 0x140bd397c: mov r9, rsi
    r9 = v4653;

    // 0x140bd39c2: mov rbx, rax
    rbx = v4743;

    // 0x140bd39d6: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3042;

    // 0x140bd39dd: mov r12, r14
    r12 = v4765;

    // 0x140bd39e0: xor r12, r11
    r12 = t5;

    // 0x140bd39e3: imul r12, r11
    r12 = t6;

    // 0x140bd39e7: mov rcx, r12
    rcx = v4776;

    // 0x140bd39ea: shr rcx, 0x3c
    rcx = t7;

    // 0x140bd39ee: mov r15, r12
    r15 = v4776;

    // 0x140bd39f1: shr r15, 0x20
    r15 = t8;

    // 0x140bd39f5: shr r15, cl
    r15 = t9;

    // 0x140bd3a02: mov rdx, r14
    rdx = v4765;

    // 0x140bd3a05: xor rdx, rax
    rdx = t10;

    // 0x140bd3a08: imul rdx, rax
    rdx = t11;

    // 0x140bd3a0c: mov rcx, rdx
    rcx = v4816;

    // 0x140bd3a0f: shr rcx, 0x3c
    rcx = t12;

    // 0x140bd3a13: mov r10, rdx
    r10 = v4816;

    // 0x140bd3a16: shr r10, 0x20
    r10 = t13;

    // 0x140bd3a1a: shr r10, cl
    r10 = t14;

    // 0x140bd3a1d: xor r15, r12
    r15 = t15;

    // 0x140bd3a20: imul r15, r11
    r15 = t16;

    // 0x140bd3a24: xor r10, rdx
    r10 = t17;

    // 0x140bd3a27: imul r10, rax
    r10 = t18;

    // 0x140bd3a2b: xor r15, r10
    r15 = t19;

    // 0x140bd3a38: xor r11, r15
    r11 = t20;

    // 0x140bd3a45: mov rdx, r14
    rdx = v4765;

    // 0x140bd3a48: xor rdx, rax
    rdx = t21;

    // 0x140bd3a4b: imul rdx, rax
    rdx = t22;

    // 0x140bd3a4f: mov rcx, rdx
    rcx = v4894;

    // 0x140bd3a52: shr rcx, 0x3c
    rcx = t23;

    // 0x140bd3a56: mov r9, rdx
    r9 = v4894;

    // 0x140bd3a59: shr r9, 0x20
    r9 = t24;

    // 0x140bd3a5d: shr r9, cl
    r9 = t25;

    // 0x140bd3a60: xor r9, rdx
    r9 = t26;

    // 0x140bd3a63: imul r9, rax
    r9 = t27;

    // 0x140bd3a67: xor r9, r10
    r9 = t28;

    // 0x140bd3a74: xor r15, r9
    r15 = t29;

    // 0x140bd3a81: mov rdx, r14
    rdx = v4765;

    // 0x140bd3a84: xor rdx, rax
    rdx = t30;

    // 0x140bd3a87: imul rdx, rax
    rdx = t31;

    // 0x140bd3a8b: mov rcx, rdx
    rcx = v4961;

    // 0x140bd3a8e: shr rcx, 0x3c
    rcx = t32;

    // 0x140bd3a92: mov r9, rdx
    r9 = v4961;

    // 0x140bd3a95: shr r9, 0x20
    r9 = t33;

    // 0x140bd3a99: shr r9, cl
    r9 = t34;

    // 0x140bd3a9c: or r15, r11
    r15 = t35;

    // 0x140bd3a9f: xor r9, rdx
    r9 = t36;

    // 0x140bd3aa2: imul r9, rax
    r9 = t37;

    // 0x140bd3aa6: xor r9, r10
    r9 = t38;

    // 0x140bd3ab3: xor rax, r9
    rax = t39;

    // 0x140bd3aba: mov r13, qword ptr [rbp - 0x30]
    r13 = v2820;

    // 0x140bd3ac1: mov rdx, qword ptr [rbp - 8]
    rdx = v3657;

    // 0x140bd3ad5: sub r11, r8
    r11 = v5052;

    // 0x140bd3ad8: imul r11, rcx
    r11 = v5054;

    // 0x140bd3adc: or rax, r15
    rax = t40;

    // 0x140bd3ae4: sete al
    rax = t41;

    // 0x140bd3ae7: and eax, edx
    rax = t42;

    // 0x140bd3ae9: mov rsi, rax
    rsi = v5078;

    // 0x140bd3afa: mov rdx, r14
    rdx = v4765;

    // 0x140bd3afd: xor rdx, rax
    rdx = t43;

    // 0x140bd3b00: imul rdx, rax
    rdx = t44;

    // 0x140bd3b04: mov rcx, rdx
    rcx = v5109;

    // 0x140bd3b07: shr rcx, 0x3c
    rcx = t45;

    // 0x140bd3b0b: mov r9, rdx
    r9 = v5109;

    // 0x140bd3b0e: shr r9, 0x20
    r9 = t46;

    // 0x140bd3b12: shr r9, cl
    r9 = t47;

    // 0x140bd3b15: xor r9, rdx
    r9 = t48;

    // 0x140bd3b18: imul r9, rax
    r9 = t49;

    // 0x140bd3b1c: xor r9, r10
    r9 = t50;

    // 0x140bd3b1f: add r11, r8
    r11 = v5062;

    // 0x140bd3b22: sub r9, r11
    r9 = t51;

    // 0x140bd3b2f: add rdi, r9
    rdi = t52;

    // 0x140bd3b32: imul rdi, rsi
    rdi = t53;

    // 0x140bd3b40: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3117;

    // 0x140bd3b44: mov rdx, rbx
    rdx = v5188;

    // 0x140bd3b47: xor rdx, rax
    rdx = v5186;

    // 0x140bd3b4e: mov rcx, rdx
    rcx = v5199;

    // 0x140bd3b55: mov r12, rdx
    r12 = v5199;

    // 0x140bd3b5f: add rdi, r11
    rdi = t54;

    // 0x140bd3b73: mov r8, rbx
    r8 = v5188;

    // 0x140bd3b76: xor r8, rax
    r8 = v5247;

    // 0x140bd3b7d: mov rcx, r8
    rcx = v5258;

    // 0x140bd3b84: mov rdx, r8
    rdx = v5258;

    // 0x140bd3b95: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3835;

    // 0x140bd3ba8: sub r15, rdi
    r15 = t55;

    // 0x140bd3bb2: imul r15, rax
    r15 = v5311;

    // 0x140bd3bd7: mov r9, rbx
    r9 = v5188;

    // 0x140bd3bda: xor r9, rax
    r9 = v5362;

    // 0x140bd3be1: mov rcx, r9
    rcx = v5373;

    // 0x140bd3be8: mov r11, r9
    r11 = v5373;

    // 0x140bd3c1b: mov r11, rbx
    r11 = v5188;

    // 0x140bd3c1e: xor r11, r9
    r11 = v5446;

    // 0x140bd3c25: mov rcx, r11
    rcx = v5457;

    // 0x140bd3c2c: mov r12, r11
    r12 = v5457;

    // 0x140bd3c64: mov r9, rbx
    r9 = v5188;

    // 0x140bd3c67: xor r9, rax
    r9 = v5525;

    // 0x140bd3c6e: mov rcx, r9
    rcx = v5536;

    // 0x140bd3c75: mov r11, r9
    r11 = v5536;

    // 0x140bd3c90: mov r8, r11
    r8 = v5583;

    // 0x140bd3c93: sub r8, rdi
    r8 = t56;

    // 0x140bd3c96: sub r8, r15
    r8 = t57;

    // 0x140bd3ca3: mov r11, r14
    r11 = v4765;

    // 0x140bd3ca6: xor r11, r9
    r11 = t58;

    // 0x140bd3ca9: imul r11, r9
    r11 = t59;

    // 0x140bd3cad: mov rcx, r11
    rcx = v5630;

    // 0x140bd3cb0: shr rcx, 0x3c
    rcx = t60;

    // 0x140bd3cb4: mov rdx, r11
    rdx = v5630;

    // 0x140bd3cb7: shr rdx, 0x20
    rdx = t61;

    // 0x140bd3cbb: shr rdx, cl
    rdx = t62;

    // 0x140bd3cc8: add rsi, r8
    rsi = t63;

    // 0x140bd3ccb: xor rdx, r11
    rdx = t64;

    // 0x140bd3cce: imul rdx, r9
    rdx = t65;

    // 0x140bd3cdc: mov r9, r14
    r9 = v4765;

    // 0x140bd3cdf: xor r9, r8
    r9 = t66;

    // 0x140bd3ce2: imul r9, r8
    r9 = t67;

    // 0x140bd3ce6: mov rcx, r9
    rcx = v5691;

    // 0x140bd3ce9: shr rcx, 0x3c
    rcx = t68;

    // 0x140bd3ced: mov r11, r9
    r11 = v5691;

    // 0x140bd3cf0: shr r11, 0x20
    r11 = t69;

    // 0x140bd3cf4: shr r11, cl
    r11 = t70;

    // 0x140bd3cf7: xor r11, r9
    r11 = t71;

    // 0x140bd3cfa: imul r11, r8
    r11 = t72;

    // 0x140bd3cfe: xor r11, rdx
    r11 = t73;

    // 0x140bd3d0b: xor r8, r11
    r8 = t74;

    // 0x140bd3d18: mov r12, r14
    r12 = v4765;

    // 0x140bd3d1b: xor r12, r9
    r12 = t75;

    // 0x140bd3d1e: imul r12, r9
    r12 = t76;

    // 0x140bd3d22: mov rcx, r12
    rcx = v5758;

    // 0x140bd3d25: shr rcx, 0x3c
    rcx = t77;

    // 0x140bd3d29: mov r11, r12
    r11 = v5758;

    // 0x140bd3d2c: shr r11, 0x20
    r11 = t78;

    // 0x140bd3d30: shr r11, cl
    r11 = t79;

    // 0x140bd3d33: xor r11, r12
    r11 = t80;

    // 0x140bd3d36: imul r11, r9
    r11 = t81;

    // 0x140bd3d3a: xor r11, rdx
    r11 = t82;

    // 0x140bd3d47: mov r12, r14
    r12 = v4765;

    // 0x140bd3d4a: xor r12, r9
    r12 = t83;

    // 0x140bd3d4d: imul r12, r9
    r12 = t84;

    // 0x140bd3d51: mov rcx, r12
    rcx = v5816;

    // 0x140bd3d54: shr rcx, 0x3c
    rcx = t85;

    // 0x140bd3d58: mov r13, r12
    r13 = v5816;

    // 0x140bd3d5b: shr r13, 0x20
    r13 = t86;

    // 0x140bd3d5f: shr r13, cl
    r13 = t87;

    // 0x140bd3d6c: xor rcx, r11
    rcx = t88;

    // 0x140bd3d6f: or rcx, r8
    rcx = t89;

    // 0x140bd3d72: xor r13, r12
    r13 = t90;

    // 0x140bd3d75: imul r13, r9
    r13 = t91;

    // 0x140bd3d79: xor r13, rdx
    r13 = t92;

    // 0x140bd3d86: xor r9, r13
    r9 = t93;

    // 0x140bd3d94: mov r13, qword ptr [rbp - 0x18]
    r13 = v3746;

    // 0x140bd3d9f: lea r8, [r15 + rsi]
    r8 = v5332;

    // 0x140bd3da3: add r8, rdi
    r8 = t94;

    // 0x140bd3db0: sub r11, r8
    r11 = t95;

    // 0x140bd3dc2: or r9, rcx
    r9 = t96;

    // 0x140bd3dca: sete bl
    rbx = t97;

    // 0x140bd3dda: mov rax, r14
    rax = v4765;

    // 0x140bd3ddd: xor rax, r9
    rax = t98;

    // 0x140bd3de0: imul rax, r9
    rax = t99;

    // 0x140bd3de4: mov rcx, rax
    rcx = v5980;

    // 0x140bd3de7: shr rcx, 0x3c
    rcx = t100;

    // 0x140bd3deb: mov r13, rax
    r13 = v5980;

    // 0x140bd3dee: shr r13, 0x20
    r13 = t101;

    // 0x140bd3df2: shr r13, cl
    r13 = t102;

    // 0x140bd3df5: xor r13, rax
    r13 = t103;

    // 0x140bd3df8: imul r13, r9
    r13 = t104;

    // 0x140bd3dfc: xor r13, rdx
    r13 = t105;

    // 0x140bd3e06: sub r13, rdi
    r13 = t106;

    // 0x140bd3e09: sub r13, r15
    r13 = t107;

    // 0x140bd3e0c: sub r13, rsi
    r13 = v6046;

    // 0x140bd3e0f: sub r13, r11
    r13 = v6054;

    // 0x140bd3e1c: add rax, r13
    rax = t108;

    // 0x140bd3e1f: add r8, qword ptr [rbp - 0x88]
    r8 = t109;

    // 0x140bd3e26: add r8, r11
    r8 = v6080;

    // 0x140bd3e33: add rcx, r8
    rcx = t110;

    // 0x140bd3e41: add rcx, rax
    rcx = v6098;

    // 0x140bd3e48: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4726;

    // 0x140bd3e53: or r11, qword ptr [rbp - 0xc0]
    r11 = v6142;

    // 0x140bd3e5e: mov r15, qword ptr [rbp - 0x50]
    r15 = v2805;

    // 0x140bd3e62: mov rax, qword ptr [rbp - 0x10]
    rax = v3117;

    // 0x140bd3e66: sub rax, r15
    rax = t111;

    // 0x140bd3e69: mov rcx, qword ptr [rbp - 8]
    rcx = v5078;

    // 0x140bd3e6d: or rcx, qword ptr [rbp - 0x20]
    rcx = t112;

    // 0x140bd3e75: or r11, rcx
    r11 = t113;

    // 0x140bd3e78: or r11, r10
    r11 = v6195;

    // 0x140bd3e7b: imul r11, rax
    r11 = t114;

    // 0x140bd3e89: and rax, r14
    rax = t115;

    // 0x140bd3e8c: add rax, rax
    rax = t116;

    // 0x140bd3e99: add r8, r14
    r8 = t117;

    // 0x140bd3e9c: mov rdx, r8
    rdx = v6232;

    // 0x140bd3e9f: sub rdx, rax
    rdx = t118;

    // 0x140bd3ea2: mov rax, r14
    rax = v4765;

    // 0x140bd3ea5: shr rax, 0x25
    rax = t119;

    // 0x140bd3ea9: mov r9, r14
    r9 = v4765;

    // 0x140bd3eac: shr r14, 0x24
    r14 = t120;

    // 0x140bd3eb0: and r14d, 0x6e8fe3f
    r14 = t121;

    // 0x140bd3eb7: sub eax, r14d
    rax = t122;

    // 0x140bd3eba: or rbx, r12
    rbx = v5934;

    // 0x140bd3ebd: mov r12, rbx
    r12 = v6285;

    // 0x140bd3eca: and r9, r10
    r9 = t123;

    // 0x140bd3ecd: mov rcx, rdx
    rcx = v6242;

    // 0x140bd3ed0: and rcx, r10
    rcx = t124;

    // 0x140bd3ed3: and r8, r10
    r8 = t125;

    // 0x140bd3ed9: adc eax, 0
    rax = t126;

    // 0x140bd3edc: dec rdx
    rdx = t127;

    // 0x140bd3edf: and rdx, r10
    rdx = t128;

    // 0x140bd3ee7: setne bl
    rbx = t129;

    // 0x140bd3eed: sbb eax, 0
    rax = t130;

    // 0x140bd3ef0: lea r8d, [rax + 0x3747f1f]
    r8 = t131;

    // 0x140bd3ef7: add eax, ebx
    rax = t132;

    // 0x140bd3ef9: mov ebx, r8d
    rbx = t131;

    // 0x140bd3efc: or ebx, 0xf
    rbx = t133;

    // 0x140bd3f02: sbb eax, ebx
    rax = t134;

    // 0x140bd3f0e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4320;

    // 0x140bd3f12: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4102;

    // 0x140bd3f1d: add eax, 0x3747f2e
    rax = t135;

    // 0x140bd3f22: shl rax, 0x25
    rax = t136;

    // 0x140bd3f26: shl r8, 0x25
    r8 = t137;

    // 0x140bd3f2a: or r8, rcx
    r8 = t138;

    // 0x140bd3f31: sub rcx, r15
    rcx = t139;

    // 0x140bd3f34: add rcx, rax
    rcx = t140;

    // 0x140bd3f37: sub rcx, r11
    rcx = t141;

    // 0x140bd3f3e: add rcx, r11
    rcx = v6209;

    // 0x140bd3f41: add rcx, r15
    rcx = t142;

    // 0x140bd3f44: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x140bd3f48: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6121;

    // 0x140bd3f5d: mov r14, qword ptr [rbp - 0x30]
    r14 = v2820;

    // 0x140bd3f64: mov rax, qword ptr [rbp - 0x58]
    rax = v3002;

    // 0x140bd3f68: mov r8, qword ptr [rbp - 0x60]
    r8 = v2818;

    // 0x140bd3f6c: sub rax, r8
    rax = t143;

    // 0x140bd3f6f: sub rax, rcx
    rax = t144;

    // 0x140bd3f7c: add rdx, rax
    rdx = t145;

    // 0x140bd3f7f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4743;

    // 0x140bd3f86: mov r9, r10
    r9 = v6592;

    // 0x140bd3f9a: lea r15, [rcx + r9]
    r15 = v6555;

    // 0x140bd3fc6: add rax, rsi
    rax = v6635;

    // 0x140bd3fc9: imul rax, qword ptr [rbp - 0x20]
    rax = v6637;

    // 0x140bd3fe2: imul rax, qword ptr [rbp - 8]
    rax = t146;

    // 0x140bd3feb: sub rsi, rax
    rsi = t147;

    // 0x140bd3ff8: add r11, rsi
    r11 = t148;

    // 0x140bd3ffb: mov rax, qword ptr [rbp - 0x28]
    rax = v5319;

    // 0x140bd3fff: imul r11, rax
    r11 = v6703;

    // 0x140bd4007: sub rsi, r11
    rsi = t149;

    // 0x140bd4014: add rbx, rsi
    rbx = t150;

    // 0x140bd4017: mov r13, qword ptr [rbp - 0x90]
    r13 = v5565;

    // 0x140bd4026: or r13, rax
    r13 = v6711;

    // 0x140bd4039: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6177;

    // 0x140bd403d: imul rdi, rbx
    rdi = t151;

    // 0x140bd4041: sub rax, rdi
    rax = t152;

    // 0x140bd404e: add r15, rax
    r15 = t153;

    // 0x140bd4051: sub rdx, rdi
    rdx = t154;

    // 0x140bd4054: sub rdx, r9
    rdx = v6811;

    // 0x140bd405a: add rcx, r9
    rcx = v6827;

    // 0x140bd405d: add rcx, rdi
    rcx = t155;

    // 0x140bd4060: imul r15, r13
    r15 = v6803;

    // 0x140bd4064: sub rdx, r15
    rdx = t156;

    // 0x140bd4067: add rcx, r15
    rcx = t157;

    // 0x140bd4074: add rax, rcx
    rax = t158;

    // 0x140bd407f: add rax, rdx
    rax = v6873;

    // 0x140bd4082: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x140bd4097: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3071;

    // 0x140bd409e: sub rdx, rax
    rdx = t159;

    // 0x140bd40ab: add rcx, rdx
    rcx = t160;

    // 0x140bd40ae: mov rdx, r10
    rdx = v6592;

    // 0x140bd40c2: add rax, rdx
    rax = v6919;

    // 0x140bd40d5: imul r9, rbx
    r9 = t161;

    // 0x140bd40e9: sub rdi, r9
    rdi = t162;

    // 0x140bd40f6: add r15, rdi
    r15 = t163;

    // 0x140bd40f9: sub rcx, r9
    rcx = t164;

    // 0x140bd40fc: sub rcx, rdx
    rcx = v7026;

    // 0x140bd40ff: add r9, rax
    r9 = t165;

    // 0x140bd4102: imul r15, r13
    r15 = v7018;

    // 0x140bd4106: sub rcx, r15
    rcx = t166;

    // 0x140bd4109: add r9, r15
    r9 = t167;

    // 0x140bd4116: add rax, r9
    rax = t168;

    // 0x140bd411d: add rax, rcx
    rax = v7072;

    // 0x140bd4127: mov r14, r8
    r14 = v6904;

    // 0x140bd412a: mov r15, qword ptr [rbp - 0x80]
    r15 = t169;

    // 0x140bd412e: mov rcx, r10
    rcx = v6592;

    // 0x140bd4143: mov r9, qword ptr [rbp - 0x68]
    r9 = v3084;

    // 0x140bd4147: mov r12, qword ptr [rbp - 0x70]
    r12 = v3602;

    // 0x140bd414b: add r9, r12
    r9 = v7121;

    // 0x140bd4152: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3464;

    // 0x140bd4159: mov rdx, r11
    rdx = v7135;

    // 0x140bd415c: sub rdx, rcx
    rdx = v7137;

    // 0x140bd415f: imul rdx, rbx
    rdx = t170;

    // 0x140bd4163: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3502;

    // 0x140bd416a: mov rdi, r8
    rdi = v7151;

    // 0x140bd416d: sub rdi, rcx
    rdi = v7153;

    // 0x140bd4170: sub rdi, rdx
    rdi = t171;

    // 0x140bd4173: sub r9, rcx
    r9 = v7123;

    // 0x140bd4176: sub r9, rdx
    r9 = t172;

    // 0x140bd4179: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3541;

    // 0x140bd4180: add rcx, rbx
    rcx = v7187;

    // 0x140bd4183: add rcx, rdx
    rcx = t173;

    // 0x140bd4186: imul rdi, r13
    rdi = v7163;

    // 0x140bd418a: sub r9, rdi
    r9 = t174;

    // 0x140bd418d: add rcx, rdi
    rcx = t175;

    // 0x140bd4190: mov r10, qword ptr [rbp - 0x38]
    r10 = v6292;

    // 0x140bd4198: add rcx, r9
    rcx = v7217;

    // 0x140bd41a2: mov rdx, r15
    rdx = v7109;

    // 0x140bd41a5: sub r11, r15
    r11 = v7135;

    // 0x140bd41a8: imul r11, qword ptr [rbp - 0x10]
    r11 = t176;

    // 0x140bd41ad: mov r9, r8
    r9 = v7151;

    // 0x140bd41b0: sub r9, r15
    r9 = v7264;

    // 0x140bd41b3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x140bd41ba: mov r8, qword ptr [rbp - 0x48]
    r8 = v6463;

    // 0x140bd41be: shr r8, cl
    r8 = t177;

    // 0x140bd41c1: sub r9, r11
    r9 = t178;

    // 0x140bd41c4: imul r9, r13
    r9 = v7292;

    // 0x140bd41c8: add r8, r12
    r8 = t179;

    // 0x140bd41cb: sub r8, r15
    r8 = v7304;

    // 0x140bd41ce: sub r8, r11
    r8 = t180;

    // 0x140bd41d1: sub r8, r9
    r8 = t181;

    // 0x140bd41d8: add rdx, rbx
    rdx = v7187;

    // 0x140bd41db: add rdx, r11
    rdx = t182;

    // 0x140bd41de: add rdx, r9
    rdx = t183;

    // 0x140bd41e1: add rdx, r8
    rdx = v7356;

    // 0x140bd41eb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5583;

    // 0x140bd41ef: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6020;

    // 0x140bd41f6: sub rdi, rdx
    rdi = t184;

    // 0x140bd4203: add rcx, rdi
    rcx = t185;

    // 0x140bd420d: mov rdi, rdx
    rdi = v7405;

    // 0x140bd421d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5962;

    // 0x140bd4228: add rdx, rcx
    rdx = v7417;

    // 0x140bd4232: mov r8, qword ptr [rbp - 0x50]
    r8 = v6748;

    // 0x140bd4236: sub rsi, r8
    rsi = v6728;

    // 0x140bd4243: add rcx, rsi
    rcx = t186;

    // 0x140bd424e: sub rsi, rcx
    rsi = v7452;

    // 0x140bd425b: add rdx, rsi
    rdx = t187;

    // 0x140bd4262: add rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x140bd426a: add rax, qword ptr [rbp - 8]
    rax = t188;

    // 0x140bd426e: add rax, qword ptr [rbp - 0x58]
    rax = t189;

    // 0x140bd4272: add rax, r8
    rax = v7520;

    // 0x140bd4275: add rax, rcx
    rax = v7528;

    // 0x140bd4278: add rax, rdx
    rax = v7536;

    // 0x140bd4285: add rcx, rax
    rcx = t190;

    // 0x140bd4288: add rcx, qword ptr [rbp - 0x18]
    rcx = t191;

    // 0x140bd428c: mov r12, r14
    r12 = v7103;

    // 0x140bd4296: pop rbp
    rbp = v2057;

    // 0x1404194f7: mov rsp, r12
    rsp = v7570;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6517;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6896;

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
    r9 = v7084;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7231;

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
    rdx = v7364;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7628;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7604;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7598;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t4;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3097;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7799;

    // 0x1401c0827: imul r8, rdx
    r8 = t192;

    // 0x1401c082b: mov r13, r8
    r13 = v7809;

    // 0x1401c082e: shr r13, 0x20
    r13 = t193;

    // 0x1401c0832: mov rcx, r8
    rcx = v7809;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t194;

    // 0x1401c0839: shr r13, cl
    r13 = t195;

    // 0x1401c083c: xor r13, r8
    r13 = t196;

    // 0x1401c083f: imul r13, rdx
    r13 = t197;

    // 0x1401c0843: xor r13, rbx
    r13 = t198;

    // 0x1401c0850: imul rcx, r13
    rcx = t199;

    // 0x1401c085e: xor r14, rcx
    r14 = t200;

    // 0x1401c0861: imul r14, rax
    r14 = t201;

    // 0x1401c086f: imul rax, r13
    rax = t202;

    // 0x1401c087a: neg rax
    rax = t203;

    // 0x1401c088b: imul rax, r13
    rax = t204;

    // 0x1401c0896: neg rax
    rax = t205;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t206;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t207;

    // 0x1401c08b8: xor rbp, rax
    rbp = t208;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7891;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t209;

    // 0x1401c08d0: sub rax, r12
    rax = t210;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7926;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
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
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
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
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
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
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t253;
    *(uint8_t*)0x7fff001fef3e = t254;
    *(uint8_t*)0x7fff001fef3d = t255;
    *(uint8_t*)0x7fff001fef3c = t256;
    *(uint8_t*)0x7fff001fef3b = t257;
    *(uint8_t*)0x7fff001fef3a = t258;
    *(uint8_t*)0x7fff001fef39 = t259;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t260;
    *(uint8_t*)0x7fff001fef46 = t261;
    *(uint8_t*)0x7fff001fef45 = t262;
    *(uint8_t*)0x7fff001fef44 = t263;
    *(uint8_t*)0x7fff001fef43 = t264;
    *(uint8_t*)0x7fff001fef42 = t265;
    *(uint8_t*)0x7fff001fef41 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef97 = t274;
    *(uint8_t*)0x7fff001fef96 = t275;
    *(uint8_t*)0x7fff001fef95 = t276;
    *(uint8_t*)0x7fff001fef94 = t277;
    *(uint8_t*)0x7fff001fef93 = t278;
    *(uint8_t*)0x7fff001fef92 = t279;
    *(uint8_t*)0x7fff001fef91 = t280;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t281;
    *(uint8_t*)0x7fff001fef9e = t282;
    *(uint8_t*)0x7fff001fef9d = t283;
    *(uint8_t*)0x7fff001fef9c = t284;
    *(uint8_t*)0x7fff001fef9b = t285;
    *(uint8_t*)0x7fff001fef9a = t286;
    *(uint8_t*)0x7fff001fef99 = t287;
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
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039eac1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019413a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019414b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bd330b: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bd331a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x51;
    *(uint8_t*)0x7fff001fedad = 0x51;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0x17;
    *(uint8_t*)0x7fff001feda9 = 0xf4;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140bd3326: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t295;
    *(uint8_t*)0x7fff001fede6 = t296;
    *(uint8_t*)0x7fff001fede5 = t297;
    *(uint8_t*)0x7fff001fede4 = t298;
    *(uint8_t*)0x7fff001fede3 = t299;
    *(uint8_t*)0x7fff001fede2 = t300;
    *(uint8_t*)0x7fff001fede1 = t301;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140bd3353: cmp r9, rax
    *(bytes<0>*)<sym> = 0x74ba75951928e8e2;

    // 0x140bd338e: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x25f22bfc67b8088;

    // 0x140bd33c5: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xee292a2b9dfed7ba;

    // 0x140bd33f3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t302;
    *(uint8_t*)0x7fff001fedde = t303;
    *(uint8_t*)0x7fff001feddd = t304;
    *(uint8_t*)0x7fff001feddc = t305;
    *(uint8_t*)0x7fff001feddb = t306;
    *(uint8_t*)0x7fff001fedda = t307;
    *(uint8_t*)0x7fff001fedd9 = t308;
    *(uint64_t*)0x7fff001fedd8 = v3002;

    // 0x140bd33fa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140bd3409: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t309;
    *(uint8_t*)0x7fff001fed7e = t310;
    *(uint8_t*)0x7fff001fed7d = t311;
    *(uint8_t*)0x7fff001fed7c = t312;
    *(uint8_t*)0x7fff001fed7b = t313;
    *(uint8_t*)0x7fff001fed7a = t314;
    *(uint8_t*)0x7fff001fed79 = t315;
    *(uint64_t*)0x7fff001fed78 = v3042;

    // 0x140bd342a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t316;
    *(uint8_t*)0x7fff001fed46 = t317;
    *(uint8_t*)0x7fff001fed45 = t318;
    *(uint8_t*)0x7fff001fed44 = t319;
    *(uint8_t*)0x7fff001fed43 = t320;
    *(uint8_t*)0x7fff001fed42 = t321;
    *(uint8_t*)0x7fff001fed41 = t322;
    *(uint64_t*)0x7fff001fed40 = v3071;

    // 0x140bd3439: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3084;

    // 0x140bd3445: mov r8d, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t323;

    // 0x140bd3455: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t324;
    *(uint8_t*)0x7fff001fedb6 = t325;
    *(uint8_t*)0x7fff001fedb5 = t326;
    *(uint8_t*)0x7fff001fedb4 = t327;
    *(uint8_t*)0x7fff001fedb3 = t328;
    *(uint8_t*)0x7fff001fedb2 = t329;
    *(uint8_t*)0x7fff001fedb1 = t330;
    *(uint64_t*)0x7fff001fedb0 = v3102;

    // 0x140bd3467: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3117;

    // 0x140bd34c9: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140bd34f1: mov qword ptr [r11 + rsi], r10
    *(uint8_t*)0x7fff001ff03f = t331;
    *(uint8_t*)0x7fff001ff03e = t332;
    *(uint8_t*)0x7fff001ff03d = t333;
    *(uint8_t*)0x7fff001ff03c = t334;
    *(uint8_t*)0x7fff001ff03b = t335;
    *(uint8_t*)0x7fff001ff03a = t336;
    *(uint8_t*)0x7fff001ff039 = t337;
    *(uint64_t*)0x7fff001ff038 = v3097;

    // 0x140bd359a: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x36;
    *(uint8_t*)0x7fff001fed56 = 0xbf;
    *(uint8_t*)0x7fff001fed55 = 0x7c;
    *(uint8_t*)0x7fff001fed54 = 0x3d;
    *(uint8_t*)0x7fff001fed53 = 0x72;
    *(uint8_t*)0x7fff001fed52 = 0x3;
    *(uint8_t*)0x7fff001fed51 = 0x72;
    *(uint64_t*)0x7fff001fed50 = v3464;

    // 0x140bd35be: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x2f;
    *(uint8_t*)0x7fff001fed4e = 0x5c;
    *(uint8_t*)0x7fff001fed4d = 0xf3;
    *(uint8_t*)0x7fff001fed4c = 0x8f;
    *(uint8_t*)0x7fff001fed4b = 0x28;
    *(uint8_t*)0x7fff001fed4a = 0xb4;
    *(uint8_t*)0x7fff001fed49 = 0x8e;
    *(uint64_t*)0x7fff001fed48 = v3502;

    // 0x140bd35e0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xd0;
    *(uint8_t*)0x7fff001fed5e = 0xa3;
    *(uint8_t*)0x7fff001fed5d = 0xc;
    *(uint8_t*)0x7fff001fed5c = 0x70;
    *(uint8_t*)0x7fff001fed5b = 0xd7;
    *(uint8_t*)0x7fff001fed5a = 0x4b;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v3541;

    // 0x140bd35ed: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3568;

    // 0x140bd35fb: mov qword ptr [r15 + r10], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3568;

    // 0x140bd360c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x2f;
    *(uint8_t*)0x7fff001fedc6 = 0x5c;
    *(uint8_t*)0x7fff001fedc5 = 0xf3;
    *(uint8_t*)0x7fff001fedc4 = 0x8f;
    *(uint8_t*)0x7fff001fedc3 = 0x28;
    *(uint8_t*)0x7fff001fedc2 = 0xb4;
    *(uint8_t*)0x7fff001fedc1 = 0x8e;
    *(uint64_t*)0x7fff001fedc0 = v3602;

    // 0x140bd370a: sub r15d, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x140bd370d: add r15d, 0xa48eb2a5
    *(bytes<0>*)<sym> = t339;

    // 0x140bd3718: add r15d, r8d
    *(bytes<0>*)<sym> = t340;

    // 0x140bd3749: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3657;

    // 0x140bd3771: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3835;

    // 0x140bd379f: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3746;

    // 0x140bd37a6: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xe6;
    *(uint8_t*)0x7fff001fed6e = 0xc3;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0x6a;
    *(uint8_t*)0x7fff001fed6b = 0xbd;
    *(uint8_t*)0x7fff001fed6a = 0xa3;
    *(uint8_t*)0x7fff001fed69 = 0x7;
    *(uint64_t*)0x7fff001fed68 = v4102;

    // 0x140bd37c7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xc0;
    *(uint8_t*)0x7fff001fee06 = 0x15;
    *(uint8_t*)0x7fff001fee05 = 0x5;
    *(uint8_t*)0x7fff001fee04 = 0x1b;
    *(uint8_t*)0x7fff001fee03 = 0xd5;
    *(uint8_t*)0x7fff001fee02 = 0x28;
    *(uint8_t*)0x7fff001fee01 = 0x24;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x140bd3869: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4320;

    // 0x140bd38e0: add qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t341;
    *(uint8_t*)0x7fff001fedb6 = t342;
    *(uint8_t*)0x7fff001fedb5 = t343;
    *(uint8_t*)0x7fff001fedb4 = t344;
    *(uint8_t*)0x7fff001fedb3 = t345;
    *(uint8_t*)0x7fff001fedb2 = t346;
    *(uint8_t*)0x7fff001fedb1 = t347;
    *(uint64_t*)0x7fff001fedb0 = t169;

    // 0x140bd38f9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4511;

    // 0x140bd3930: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4566;

    // 0x140bd3950: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4613;

    // 0x140bd3990: mov dword ptr [rcx + r11], r15d
    *(uint8_t*)0x7fff001ff023 = t348;
    *(uint8_t*)0x7fff001ff022 = t349;
    *(uint8_t*)0x7fff001ff021 = t350;
    *(uint8_t*)0x7fff001ff020 = t351;
    *(uint32_t*)0x7fff001ff020 = v3926;

    // 0x140bd39aa: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe54e5957a534650d;

    // 0x140bd39b0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4726;

    // 0x140bd39c5: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4743;

    // 0x140bd3ac7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5034;

    // 0x140bd3ae7: and eax, edx
    *(bytes<0>*)<sym> = t352;

    // 0x140bd3aec: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t353;
    *(uint8_t*)0x7fff001fee2e = t354;
    *(uint8_t*)0x7fff001fee2d = t355;
    *(uint8_t*)0x7fff001fee2c = t356;
    *(uint8_t*)0x7fff001fee2b = t357;
    *(uint8_t*)0x7fff001fee2a = t358;
    *(uint8_t*)0x7fff001fee29 = t359;
    *(uint64_t*)0x7fff001fee28 = v5078;

    // 0x140bd3bae: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5319;

    // 0x140bd3bc6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x642c0230c0c77d6;

    // 0x140bd3c0b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9007e151f087531d;

    // 0x140bd3c4a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x866a5db7b74dcc2f;

    // 0x140bd3c8c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xea;
    *(uint8_t*)0x7fff001fedf6 = 0x35;
    *(uint8_t*)0x7fff001fedf5 = 0xc;
    *(uint8_t*)0x7fff001fedf4 = 0x10;
    *(uint8_t*)0x7fff001fedf3 = 0xb0;
    *(uint8_t*)0x7fff001fedf2 = 0x61;
    *(uint8_t*)0x7fff001fedf1 = 0x85;
    *(uint64_t*)0x7fff001fedf0 = v5583;

    // 0x140bd3d89: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5565;

    // 0x140bd3dbb: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5934;

    // 0x140bd3dff: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t360;
    *(uint8_t*)0x7fff001fed86 = t361;
    *(uint8_t*)0x7fff001fed85 = t362;
    *(uint8_t*)0x7fff001fed84 = t363;
    *(uint8_t*)0x7fff001fed83 = t364;
    *(uint8_t*)0x7fff001fed82 = t365;
    *(uint8_t*)0x7fff001fed81 = t366;
    *(uint64_t*)0x7fff001fed80 = v6020;

    // 0x140bd3e36: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5962;

    // 0x140bd3e44: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t367;
    *(uint8_t*)0x7fff001fee1e = t368;
    *(uint8_t*)0x7fff001fee1d = t369;
    *(uint8_t*)0x7fff001fee1c = t370;
    *(uint8_t*)0x7fff001fee1b = t371;
    *(uint8_t*)0x7fff001fee1a = t372;
    *(uint8_t*)0x7fff001fee19 = t373;
    *(uint64_t*)0x7fff001fee18 = v6121;

    // 0x140bd3e71: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
    *(uint64_t*)0x7fff001fee20 = v6177;

    // 0x140bd3eb0: and r14d, 0x6e8fe3f
    *(bytes<0>*)<sym> = t381;

    // 0x140bd3eb7: sub eax, r14d
    *(bytes<0>*)<sym> = t382;

    // 0x140bd3ed6: cmp r8, r9
    *(bytes<0>*)<sym> = t383;

    // 0x140bd3ed9: adc eax, 0
    *(bytes<0>*)<sym> = t384;

    // 0x140bd3ee4: cmp rdx, r10
    *(bytes<0>*)<sym> = t385;

    // 0x140bd3eea: cmp r8, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x140bd3eed: sbb eax, 0
    *(bytes<0>*)<sym> = t387;

    // 0x140bd3ef0: lea r8d, [rax + 0x3747f1f]
    *(bytes<0>*)<sym> = t388;

    // 0x140bd3ef7: add eax, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x140bd3efc: or ebx, 0xf
    *(bytes<0>*)<sym> = t390;

    // 0x140bd3eff: cmp rdx, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x140bd3f02: sbb eax, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x140bd3f19: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6425;

    // 0x140bd3f1d: add eax, 0x3747f2e
    *(bytes<0>*)<sym> = t393;

    // 0x140bd3f2d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v6463;

    // 0x140bd3f4c: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v6527;

    // 0x140bd3f4f: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v6517;

    // 0x140bd3fce: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x4c;
    *(uint8_t*)0x7fff001fee16 = 0xf2;
    *(uint8_t*)0x7fff001fee15 = 0x20;
    *(uint8_t*)0x7fff001fee14 = 0xb4;
    *(uint8_t*)0x7fff001fee13 = 0x4e;
    *(uint8_t*)0x7fff001fee12 = 0xc2;
    *(uint8_t*)0x7fff001fee11 = 0x27;
    *(uint64_t*)0x7fff001fee10 = v6645;

    // 0x140bd3fe7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t415;
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2d = t417;
    *(uint8_t*)0x7fff001fee2c = t418;
    *(uint8_t*)0x7fff001fee2b = t419;
    *(uint8_t*)0x7fff001fee2a = t420;
    *(uint8_t*)0x7fff001fee29 = t421;
    *(uint64_t*)0x7fff001fee28 = v6678;

    // 0x140bd4003: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t422;
    *(uint8_t*)0x7fff001fedde = t423;
    *(uint8_t*)0x7fff001feddd = t424;
    *(uint8_t*)0x7fff001feddc = t425;
    *(uint8_t*)0x7fff001feddb = t426;
    *(uint8_t*)0x7fff001fedda = t427;
    *(uint8_t*)0x7fff001fedd9 = t428;
    *(uint64_t*)0x7fff001fedd8 = v6713;

    // 0x140bd4022: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6748;

    // 0x140bd4077: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6292;

    // 0x140bd4086: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
    *(uint64_t*)0x7fff001fee70 = v6896;

    // 0x140bd4120: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v7084;

    // 0x140bd419b: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t443;
    *(uint8_t*)0x7fff001fef36 = t444;
    *(uint8_t*)0x7fff001fef35 = t445;
    *(uint8_t*)0x7fff001fef34 = t446;
    *(uint8_t*)0x7fff001fef33 = t447;
    *(uint8_t*)0x7fff001fef32 = t448;
    *(uint8_t*)0x7fff001fef31 = t449;
    *(uint64_t*)0x7fff001fef30 = v7231;

    // 0x140bd41e4: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v7364;

    // 0x140bd422b: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7431;

    // 0x1404194fa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1404194ff;

    // 0x140419507: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x14041950b;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t457;
    *(uint8_t*)0x7fff001feff6 = t458;
    *(uint8_t*)0x7fff001feff5 = t459;
    *(uint8_t*)0x7fff001feff4 = t460;
    *(uint8_t*)0x7fff001feff3 = t461;
    *(uint8_t*)0x7fff001feff2 = t462;
    *(uint8_t*)0x7fff001feff1 = t463;
    *(uint64_t*)0x7fff001feff0 = v7634;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t464;
    *(uint8_t*)0x7fff001fefee = t465;
    *(uint8_t*)0x7fff001fefed = t466;
    *(uint8_t*)0x7fff001fefec = t467;
    *(uint8_t*)0x7fff001fefeb = t468;
    *(uint8_t*)0x7fff001fefea = t469;
    *(uint8_t*)0x7fff001fefe9 = t470;
    *(uint64_t*)0x7fff001fefe8 = v7610;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t471;
    *(uint8_t*)0x7fff001fefe6 = t472;
    *(uint8_t*)0x7fff001fefe5 = t473;
    *(uint8_t*)0x7fff001fefe4 = t474;
    *(uint8_t*)0x7fff001fefe3 = t475;
    *(uint8_t*)0x7fff001fefe2 = t476;
    *(uint8_t*)0x7fff001fefe1 = t477;
    *(uint64_t*)0x7fff001fefe0 = v7632;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7608;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t478;
    *(uint8_t*)0x7fff001fefd6 = t479;
    *(uint8_t*)0x7fff001fefd5 = t480;
    *(uint8_t*)0x7fff001fefd4 = t481;
    *(uint8_t*)0x7fff001fefd3 = t482;
    *(uint8_t*)0x7fff001fefd2 = t483;
    *(uint8_t*)0x7fff001fefd1 = t484;
    *(uint64_t*)0x7fff001fefd0 = v7618;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t485;
    *(uint8_t*)0x7fff001fefce = t486;
    *(uint8_t*)0x7fff001fefcd = t487;
    *(uint8_t*)0x7fff001fefcc = t488;
    *(uint8_t*)0x7fff001fefcb = t489;
    *(uint8_t*)0x7fff001fefca = t490;
    *(uint8_t*)0x7fff001fefc9 = t491;
    *(uint64_t*)0x7fff001fefc8 = v7650;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t492;
    *(uint8_t*)0x7fff001fefc6 = t493;
    *(uint8_t*)0x7fff001fefc5 = t494;
    *(uint8_t*)0x7fff001fefc4 = t495;
    *(uint8_t*)0x7fff001fefc3 = t496;
    *(uint8_t*)0x7fff001fefc2 = t497;
    *(uint8_t*)0x7fff001fefc1 = t498;
    *(uint64_t*)0x7fff001fefc0 = v7640;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t499;
    *(uint8_t*)0x7fff001fefbe = t500;
    *(uint8_t*)0x7fff001fefbd = t501;
    *(uint8_t*)0x7fff001fefbc = t502;
    *(uint8_t*)0x7fff001fefbb = t503;
    *(uint8_t*)0x7fff001fefba = t504;
    *(uint8_t*)0x7fff001fefb9 = t505;
    *(uint64_t*)0x7fff001fefb8 = v7648;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t506;
    *(uint8_t*)0x7fff001fef16 = t507;
    *(uint8_t*)0x7fff001fef15 = t508;
    *(uint8_t*)0x7fff001fef14 = t509;
    *(uint8_t*)0x7fff001fef13 = t510;
    *(uint8_t*)0x7fff001fef12 = t511;
    *(uint8_t*)0x7fff001fef11 = t512;
    *(uint64_t*)0x7fff001fef10 = v7654;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t513;
    *(uint8_t*)0xc7ac146427047829 = t513;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t514;
    *(uint8_t*)0xc7ac146427047829 = t514;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t515;
    *(uint8_t*)0xc7ac146427047829 = t515;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t516;
    *(uint8_t*)0xc7ac146427047829 = t516;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t517;
    *(uint8_t*)0xc7ac146427047829 = t517;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t518;
    *(uint8_t*)0xc7ac146427047829 = t518;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t519;
    *(uint8_t*)0xc7ac146427047829 = t519;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t520;
    *(uint8_t*)0xc7ac146427047829 = t520;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t521;
    *(uint8_t*)0xc7ac146427047829 = t521;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t522;
    *(uint8_t*)0xc7ac146427047829 = t522;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t523;
    *(uint8_t*)0xc7ac146427047829 = t523;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t524;
    *(uint8_t*)0xc7ac146427047829 = t524;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t525;
    *(uint8_t*)0xc7ac146427047829 = t525;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t526;
    *(uint8_t*)0xc7ac146427047829 = t526;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t527;
    *(uint8_t*)0xc7ac146427047829 = t527;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t528;
    *(uint8_t*)0xc7ac146427047829 = t528;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t529;
    *(uint8_t*)0xc7ac146427047829 = t529;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t530;
    *(uint8_t*)0xc7ac146427047829 = t530;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t531;
    *(uint8_t*)0xc7ac146427047829 = t531;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t532;
    *(uint8_t*)0xc7ac146427047829 = t532;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t533;
    *(uint8_t*)0xc7ac146427047829 = t533;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t534;
    *(uint8_t*)0xc7ac146427047829 = t534;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t535;
    *(uint8_t*)0xc7ac146427047829 = t535;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t536;
    *(uint8_t*)0xc7ac146427047829 = t536;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t537;
    *(uint8_t*)0xc7ac146427047829 = t537;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t538;
    *(uint8_t*)0xc7ac146427047829 = t538;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t539;
    *(uint8_t*)0xc7ac146427047829 = t539;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t540;
    *(uint8_t*)0xc7ac146427047829 = t540;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t541;
    *(uint8_t*)0xc7ac146427047829 = t541;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t554;
    *(uint8_t*)0xc7ac146427047829 = t554;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t555;
    *(uint8_t*)0xc7ac146427047829 = t555;
```
