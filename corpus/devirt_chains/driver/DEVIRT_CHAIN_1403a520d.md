# Devirtualized pseudocode — chain driver_1403a520d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a520d` |
| seed | `0x633f9f2976820218` |
| insns_emulated | `10000` |
| expected_insns | `1001` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d2881c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 940 |
| raw mem_writes | 19060 |
| stmts after lifting | 20000 |
| constant-only writes before fold | 19120 |
| constant-only writes after fold  | 19120 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 18498 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.52 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d2881e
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
   t81 = concat(0x2607623f425790, ((v5976 == 1) ? 0x1 : 0x0))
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
  t101 = (v6176 + v6168)
  t102 = (v5814 + v2792)
  t103 = (v6202 + v6194)
  t104 = concat(0x2607623f425790, (((v5976 == 1) ? 0x1 : 0x0) & ((v5864 == 1) ? 0x1 : 0x0)))
  t105 = concat(0x2607623f425790, ((((v5976 == 1) ? 0x1 : 0x0) & ((v5864 == 1) ? 0x1 : 0x0)) & ((v6050 == 1) ? 0x1 : 0x0)))
  t106 = zext<?>(v6227)
  t107 = (v6290 - v6283)
  t108 = (v6300 | v5136)
  t109 = (v6327 * v6320)
  t110 = (v6283 + v6329)
  t111 = (v6341 - v6333)
  t112 = (v6329 + v6353)
  t113 = (v6292 - v6383)
  t114 = (v6376 - v6333)
  t115 = (v6401 - v6333)
  t116 = (v6333 + v6353)
  t117 = (v6405 - v6353)
  t118 = (v6413 - v6353)
  t119 = (v6533 - v6535)
  t120 = (v6545 * v6537)
  t121 = -(v6535)
  t122 = (v6553 - v6547)
  t123 = (v6569 + v6547)
  t124 = (v6535 + v6573)
  t125 = (v6537 - v6573)
  t126 = -(v6609)
  t127 = (v6670 >> 0x25)
  t128 = (0x48 + v6668)
  t129 = (v6679 & v6683)
  t130 = zext<?>(v6700)
  t131 = (v6701 << 0x25)
  t132 = (v6709 | v6685)
  t133 = (v6723 - v6716)
  t134 = (v6735 | v6320)
  t135 = (v6742 * v6725)
  t136 = (v6757 - v6716)
  t137 = (v6716 + v6749)
  t138 = (v6765 - v6749)
  t139 = (v6725 - v6749)
  t140 = (v6840 * v6681)
  t141 = (v6898 | v6900)
  t142 = (v5870 + v6900)
  t143 = (v6911 - v6902)
  t144 = (v6930 & v6683)
  t145 = (v6939 >> 0x25)
  t146 = zext<?>(v6959)
  t147 = zext<?>(v6975)
  t148 = (v6683 & v6913)
  t149 = zext<?>(v6999)
  t150 = (v7000 << 0x25)
  t151 = (v7008 | v6984)
  t152 = (v7022 - v7015)
  t153 = (v7032 * v6320)
  t154 = -(v7015)
  t155 = (v7034 + v7015)
  t156 = (v7040 - v7034)
  t157 = (v7034 + v7058)
  t158 = (v7024 - v7062)
  t159 = (v7048 + v7058)
  t160 = (v6909 & v7094)
  t161 = (v6900 >> 0x2a)
  t162 = zext<?>(v7128)
  t163 = zext<?>(v7144)
  t164 = (v6913 & v7094)
  t165 = zext<?>(v7168)
  t166 = (v7169 << 0x2a)
  t167 = (v7177 | v7153)
  t168 = (v7191 * v7184)
  t169 = (v7184 - v7048)
  t170 = (v7193 - v7048)
  t171 = (v7197 - v7058)
  t172 = (v7205 - v7058)
  t173 = concat(0x0, ((v5864 == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, (((v5864 == 1) ? 0x1 : 0x0) & ((v6050 == 1) ? 0x1 : 0x0)))
  t175 = concat(0x0, ((((v5864 == 1) ? 0x1 : 0x0) & ((v6050 == 1) ? 0x1 : 0x0)) & ((v5976 == 1) ? 0x1 : 0x0)))
  t176 = zext<?>(v7395)
  t177 = zext<?>(v7398)
  t178 = (v7470 - v7472)
  t179 = (v6320 * v7474)
  t180 = (v7488 - v7482)
  t181 = (v7506 + v7482)
  t182 = (v7472 + v7510)
  t183 = (v7474 - v7510)
  t184 = -(v7546)
  t185 = (v7598 + v6126)
  t186 = (v7644 + v7636)
  t187 = (v7695 + v5165)
  t188 = (v7697 * v5136)
  t189 = (v7723 + v7705)
  t190 = (v7766 * v6302)
  t191 = -(v7774)
  t192 = (v7786 + v7778)
  t193 = (v7778 - v7796)
  t194 = (v7800 + v7808)
  t195 = (v7824 + v7816)
  t196 = (v7838 + v7808)
  t197 = (v7858 + v7774)
  t198 = (v7866 + v7796)
  t199 = (v7906 + v7898)
  t200 = (v7908 + v6241)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2805)
  t286 = extract<55:48>(v2805)
  t287 = extract<47:40>(v2805)
  t288 = extract<39:32>(v2805)
  t289 = extract<31:24>(v2805)
  t290 = extract<23:16>(v2805)
  t291 = extract<15:8>(v2805)
  t292 = extract<63:56>(v2818)
  t293 = extract<55:48>(v2818)
  t294 = extract<47:40>(v2818)
  t295 = extract<39:32>(v2818)
  t296 = extract<31:24>(v2818)
  t297 = extract<23:16>(v2818)
  t298 = extract<15:8>(v2818)
  t299 = extract<63:56>(v2936)
  t300 = extract<55:48>(v2936)
  t301 = extract<47:40>(v2936)
  t302 = extract<39:32>(v2936)
  t303 = extract<31:24>(v2936)
  t304 = extract<23:16>(v2936)
  t305 = extract<15:8>(v2936)
  t306 = extract<63:56>(v2949)
  t307 = extract<55:48>(v2949)
  t308 = extract<47:40>(v2949)
  t309 = extract<39:32>(v2949)
  t310 = extract<31:24>(v2949)
  t311 = extract<23:16>(v2949)
  t312 = extract<15:8>(v2949)
  t313 = extract<63:56>(v2975)
  t314 = extract<55:48>(v2975)
  t315 = extract<47:40>(v2975)
  t316 = extract<39:32>(v2975)
  t317 = extract<31:24>(v2975)
  t318 = extract<23:16>(v2975)
  t319 = extract<15:8>(v2975)
  t320 = extract<63:56>(v2990)
  t321 = extract<55:48>(v2990)
  t322 = extract<47:40>(v2990)
  t323 = extract<39:32>(v2990)
  t324 = extract<31:24>(v2990)
  t325 = extract<23:16>(v2990)
  t326 = extract<15:8>(v2990)
  t327 = extract<63:56>(v3003)
  t328 = extract<55:48>(v3003)
  t329 = extract<47:40>(v3003)
  t330 = extract<39:32>(v3003)
  t331 = extract<31:24>(v3003)
  t332 = extract<23:16>(v3003)
  t333 = extract<15:8>(v3003)
  t334 = extract<63:56>(v3016)
  t335 = extract<55:48>(v3016)
  t336 = extract<47:40>(v3016)
  t337 = extract<39:32>(v3016)
  t338 = extract<31:24>(v3016)
  t339 = extract<23:16>(v3016)
  t340 = extract<15:8>(v3016)
  t341 = extract<63:56>(v3055)
  t342 = extract<55:48>(v3055)
  t343 = extract<47:40>(v3055)
  t344 = extract<39:32>(v3055)
  t345 = extract<31:24>(v3055)
  t346 = extract<23:16>(v3055)
  t347 = extract<15:8>(v3055)
  t348 = (v5063 - v5070)
  t349 = (((v4999 == 1) ? 0x1 : 0x0) & 0x1)
  t350 = zext<?>(v5131)
  t351 = (extract<31:0>(v5089) & v5132)
  t352 = extract<63:56>(v5136)
  t353 = extract<55:48>(v5136)
  t354 = extract<47:40>(v5136)
  t355 = extract<39:32>(v5136)
  t356 = extract<31:24>(v5135)
  t357 = extract<23:16>(v5135)
  t358 = extract<15:8>(v5135)
  t359 = extract<63:56>(v5165)
  t360 = extract<55:48>(v5165)
  t361 = extract<47:40>(v5165)
  t362 = extract<39:32>(v5165)
  t363 = extract<31:24>(v5165)
  t364 = extract<23:16>(v5165)
  t365 = extract<15:8>(v5165)
  t366 = extract<63:56>(v5457)
  t367 = extract<55:48>(v5457)
  t368 = extract<47:40>(v5457)
  t369 = extract<39:32>(v5457)
  t370 = extract<31:24>(v5457)
  t371 = extract<23:16>(v5457)
  t372 = extract<15:8>(v5457)
  t373 = (v5849 - v5856)
  t374 = (v5961 - v5968)
  t375 = (v6035 - v6042)
  t376 = ((v6050 == 1) ? 0x1 : 0x0)
  t377 = extract<63:56>(v6126)
  t378 = extract<55:48>(v6126)
  t379 = extract<47:40>(v6126)
  t380 = extract<39:32>(v6126)
  t381 = extract<31:24>(v6126)
  t382 = extract<23:16>(v6126)
  t383 = extract<15:8>(v6126)
  t384 = ((((v5976 == 1) ? 0x1 : 0x0) & ((v5864 == 1) ? 0x1 : 0x0)) & ((v6050 == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v6226)
  t386 = extract<63:56>(v6241)
  t387 = extract<55:48>(v6241)
  t388 = extract<47:40>(v6241)
  t389 = extract<39:32>(v6241)
  t390 = extract<31:24>(v6241)
  t391 = extract<23:16>(v6241)
  t392 = extract<15:8>(v6241)
  t393 = extract<63:56>(v6302)
  t394 = extract<55:48>(v6302)
  t395 = extract<47:40>(v6302)
  t396 = extract<39:32>(v6302)
  t397 = extract<31:24>(v6302)
  t398 = extract<23:16>(v6302)
  t399 = extract<15:8>(v6302)
  t400 = extract<63:56>(v6249)
  t401 = extract<55:48>(v6249)
  t402 = extract<47:40>(v6249)
  t403 = extract<39:32>(v6249)
  t404 = extract<31:24>(v6249)
  t405 = extract<23:16>(v6249)
  t406 = extract<15:8>(v6249)
  t407 = extract<63:56>(v6501)
  t408 = extract<55:48>(v6501)
  t409 = extract<47:40>(v6501)
  t410 = extract<39:32>(v6501)
  t411 = extract<31:24>(v6501)
  t412 = extract<23:16>(v6501)
  t413 = extract<15:8>(v6501)
  t414 = extract<63:56>(v6649)
  t415 = extract<55:48>(v6649)
  t416 = extract<47:40>(v6649)
  t417 = extract<39:32>(v6649)
  t418 = extract<31:24>(v6649)
  t419 = extract<23:16>(v6649)
  t420 = extract<15:8>(v6649)
  t421 = (v6685 - 0x48)
  t422 = (extract<31:0>(v6672) + zext<?>(v6694))
  t423 = extract<63:56>(v6821)
  t424 = extract<55:48>(v6821)
  t425 = extract<47:40>(v6821)
  t426 = extract<39:32>(v6821)
  t427 = extract<31:24>(v6821)
  t428 = extract<23:16>(v6821)
  t429 = extract<15:8>(v6821)
  t430 = extract<63:56>(v6850)
  t431 = extract<55:48>(v6850)
  t432 = extract<47:40>(v6850)
  t433 = extract<39:32>(v6850)
  t434 = extract<31:24>(v6850)
  t435 = extract<23:16>(v6850)
  t436 = extract<15:8>(v6850)
  t437 = (0x7b955df | extract<31:0>(v6941))
  t438 = (v6932 - v6923)
  t439 = ((0x7b955df + extract<31:0>(v6941)) + zext<?>(v6969))
  t440 = (v6932 - v6984)
  t441 = (v6975 - (v6959 + zext<?>(v6993)))
  t442 = (0x3dcaae | extract<31:0>(v7119))
  t443 = (v7105 - v7098)
  t444 = ((0x3dcaae + extract<31:0>(v7119)) + zext<?>(v7138))
  t445 = (v7105 - v7153)
  t446 = (v7144 - (v7128 + zext<?>(v7162)))
  t447 = extract<63:56>(v7271)
  t448 = extract<55:48>(v7271)
  t449 = extract<47:40>(v7271)
  t450 = extract<39:32>(v7271)
  t451 = extract<31:24>(v7271)
  t452 = extract<23:16>(v7271)
  t453 = extract<15:8>(v7271)
  t454 = ((((v5864 == 1) ? 0x1 : 0x0) & ((v6050 == 1) ? 0x1 : 0x0)) & ((v5976 == 1) ? 0x1 : 0x0))
  t455 = zext<?>(v7394)
  t456 = (v7395 | 0x3130bf71)
  t457 = extract<63:56>(v7566)
  t458 = extract<55:48>(v7566)
  t459 = extract<47:40>(v7566)
  t460 = extract<39:32>(v7566)
  t461 = extract<31:24>(v7566)
  t462 = extract<23:16>(v7566)
  t463 = extract<15:8>(v7566)
  t464 = extract<63:56>(v7731)
  t465 = extract<55:48>(v7731)
  t466 = extract<47:40>(v7731)
  t467 = extract<39:32>(v7731)
  t468 = extract<31:24>(v7731)
  t469 = extract<23:16>(v7731)
  t470 = extract<15:8>(v7731)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412dc96a: mov rax, qword ptr [r12]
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

    // 0x140e487ae: add r14, rdi
    r14 = v3398;

    // 0x140e487d2: imul rdx, r15
    rdx = v3448;

    // 0x140e48804: add rdi, rsi
    rdi = v3514;

    // 0x140e4881b: mov rax, rcx
    rax = v3554;

    // 0x140e48841: mov r8, rsi
    r8 = v3599;

    // 0x140e48862: mov rax, rsi
    rax = v3631;

    // 0x140e48865: or rax, r9
    rax = v2917;

    // 0x140e4887a: add rdi, rax
    rdi = v3668;

    // 0x140e488c3: imul rsi, r15
    rsi = v3766;

    // 0x140e488d4: mov r12, r10
    r12 = v3313;

    // 0x140e488ea: imul rcx, r8
    rcx = v3807;

    // 0x140e48918: add rsi, rdx
    rsi = v3862;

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

    // 0x140e48a95: add rax, rsi
    rax = v4365;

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
    rax = v6160;

    // 0x140e490a5: add rcx, rax
    rcx = t101;

    // 0x140e490a8: add rdx, qword ptr [rbp - 0xa8]
    rdx = t102;

    // 0x140e490af: add rdx, rsi
    rdx = v6186;

    // 0x140e490bc: add rsi, rdx
    rsi = t103;

    // 0x140e490bf: and r12b, byte ptr [rbp - 0x18]
    r12 = t104;

    // 0x140e490c3: and r12b, r10b
    r12 = t105;

    // 0x140e490c6: movzx r13d, r12b
    r13 = t106;

    // 0x140e490d2: add rsi, rcx
    rsi = v6204;

    // 0x140e490d5: mov rdi, rsi
    rdi = v6241;

    // 0x140e490dc: mov r8, qword ptr [rbp - 0x70]
    r8 = v4958;

    // 0x140e490e9: mov rdx, r15
    rdx = v5870;

    // 0x140e490ef: mov rax, qword ptr [rbp - 0xf0]
    rax = v2805;

    // 0x140e490f6: sub rax, rdx
    rax = t107;

    // 0x140e490f9: mov r12, qword ptr [rbp - 0x58]
    r12 = v4977;

    // 0x140e490fd: or r12, qword ptr [rbp - 0x20]
    r12 = t108;

    // 0x140e49105: or r12, qword ptr [rbp - 0x90]
    r12 = v6302;

    // 0x140e4910c: mov rsi, rax
    rsi = v6292;

    // 0x140e4910f: imul rsi, r12
    rsi = t109;

    // 0x140e49113: add rdx, rsi
    rdx = t110;

    // 0x140e49116: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2990;

    // 0x140e4911d: sub r9, rdx
    r9 = t111;

    // 0x140e49120: mov r11, qword ptr [rbp - 0x78]
    r11 = v5440;

    // 0x140e49124: imul r9, r11
    r9 = v6343;

    // 0x140e49131: mov r8, r15
    r8 = v5870;

    // 0x140e49137: add rsi, r9
    rsi = t112;

    // 0x140e4913a: sub rax, rsi
    rax = t113;

    // 0x140e4914b: sub r8, rdx
    r8 = t114;

    // 0x140e4914e: sub rcx, rdx
    rcx = t115;

    // 0x140e49151: add rdx, r9
    rdx = t116;

    // 0x140e49154: sub r8, r9
    r8 = t117;

    // 0x140e49157: sub rcx, r9
    rcx = t118;

    // 0x140e4915a: mov r9, qword ptr [rbp - 0x10]
    r9 = v5607;

    // 0x140e49162: add rdx, rax
    rdx = v6421;

    // 0x140e49165: sub r8, rax
    r8 = v6429;

    // 0x140e49168: sub rcx, rax
    rcx = v6437;

    // 0x140e4916b: mov r10, qword ptr [rbp - 0x68]
    r10 = v5832;

    // 0x140e49173: add rdx, r8
    rdx = v6451;

    // 0x140e49176: sub rcx, r8
    rcx = v6467;

    // 0x140e4917d: add rcx, rdx
    rcx = v6481;

    // 0x140e49180: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x140e4918e: mov rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x140e49192: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3003;

    // 0x140e49199: sub rax, rsi
    rax = t119;

    // 0x140e4919c: mov rcx, r12
    rcx = v6320;

    // 0x140e4919f: imul rcx, rax
    rcx = t120;

    // 0x140e491a3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3717;

    // 0x140e491a7: sub rdx, rsi
    rdx = t121;

    // 0x140e491aa: sub rdx, rcx
    rdx = t122;

    // 0x140e491ad: imul rdx, r11
    rdx = v6561;

    // 0x140e491b1: add rdx, rcx
    rdx = t123;

    // 0x140e491b4: add rsi, rdx
    rsi = t124;

    // 0x140e491b7: sub rax, rdx
    rax = t125;

    // 0x140e491be: add rsi, rax
    rsi = v6581;

    // 0x140e491c1: add rax, rdx
    rax = v6573;

    // 0x140e491c4: mov rcx, r13
    rcx = v6230;

    // 0x140e491c7: or rcx, r10
    rcx = v6475;

    // 0x140e491ce: neg rax
    rax = t126;

    // 0x140e491d5: add rax, rsi
    rax = v6601;

    // 0x140e491dc: mov rax, qword ptr [rbp - 0x100]
    rax = v2949;

    // 0x140e491e3: mov rsi, rax
    rsi = v6668;

    // 0x140e491e6: shr rsi, 0x25
    rsi = t127;

    // 0x140e491ea: lea r8, [rax + 0x48]
    r8 = t128;

    // 0x140e491ee: mov rcx, rax
    rcx = v6668;

    // 0x140e491fb: and r8, rdx
    r8 = t129;

    // 0x140e49202: adc esi, 0
    rsi = t130;

    // 0x140e49205: shl rsi, 0x25
    rsi = t131;

    // 0x140e49209: or rsi, r8
    rsi = t132;

    // 0x140e4920c: mov rax, qword ptr [rbp - 0x80]
    rax = v2831;

    // 0x140e49210: sub rax, rsi
    rax = t133;

    // 0x140e49213: mov r8, r11
    r8 = v6351;

    // 0x140e49216: or r8, r9
    r8 = v6733;

    // 0x140e49219: or r8, r12
    r8 = t134;

    // 0x140e4921c: imul r8, rax
    r8 = t135;

    // 0x140e49220: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2892;

    // 0x140e49227: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2844;

    // 0x140e49231: sub rdi, rsi
    rdi = t136;

    // 0x140e49234: add rsi, r8
    rsi = t137;

    // 0x140e49237: sub rdi, r8
    rdi = t138;

    // 0x140e4923a: sub rax, r8
    rax = t139;

    // 0x140e49241: add rsi, rdi
    rsi = v6773;

    // 0x140e49244: sub rax, rdi
    rax = v6789;

    // 0x140e4924b: add rax, rsi
    rax = v6801;

    // 0x140e4925c: imul rsi, rcx
    rsi = t140;

    // 0x140e49264: add rsi, rcx
    rsi = v6681;

    // 0x140e49280: add rsi, r9
    rsi = v6755;

    // 0x140e4928a: mov r9, r15
    r9 = v5870;

    // 0x140e4928d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3016;

    // 0x140e49294: or r9, rdi
    r9 = t141;

    // 0x140e49297: lea r8, [r15 + rdi]
    r8 = t142;

    // 0x140e4929b: mov rsi, r8
    rsi = v6909;

    // 0x140e4929e: sub rsi, r9
    rsi = t143;

    // 0x140e492a1: mov r9, r15
    r9 = v5870;

    // 0x140e492a7: mov r10, r8
    r10 = v6909;

    // 0x140e492aa: and r10, rdx
    r10 = t144;

    // 0x140e492ad: mov rbx, rdi
    rbx = v6900;

    // 0x140e492b0: shr rbx, 0x25
    rbx = t145;

    // 0x140e492b4: mov r14, r15
    r14 = v5870;

    // 0x140e492be: or eax, ebx
    rax = t146;

    // 0x140e492c3: adc r14d, ebx
    r14 = t147;

    // 0x140e492c6: and rdx, rsi
    rdx = t148;

    // 0x140e492cc: sbb r14d, eax
    r14 = t149;

    // 0x140e492cf: shl r14, 0x25
    r14 = t150;

    // 0x140e492d3: or r14, rdx
    r14 = t151;

    // 0x140e492d6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2975;

    // 0x140e492dd: sub rcx, r14
    rcx = t152;

    // 0x140e492e0: mov rax, rcx
    rax = v7024;

    // 0x140e492e3: imul rax, r12
    rax = t153;

    // 0x140e492e7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3717;

    // 0x140e492eb: sub rdx, r14
    rdx = t154;

    // 0x140e492ee: lea r10, [rax + r14]
    r10 = t155;

    // 0x140e492f2: sub rdx, rax
    rdx = t156;

    // 0x140e492f5: imul rdx, r11
    rdx = v7050;

    // 0x140e492f9: add rax, rdx
    rax = t157;

    // 0x140e492fc: sub rcx, rax
    rcx = t158;

    // 0x140e492ff: mov r11, qword ptr [rbp - 0x10]
    r11 = v5607;

    // 0x140e49307: lea r9, [r10 + rdx]
    r9 = t159;

    // 0x140e4930b: add r9, rcx
    r9 = v7084;

    // 0x140e49318: mov rbx, r15
    rbx = v5870;

    // 0x140e4931e: and r8, rax
    r8 = t160;

    // 0x140e49325: shr rdi, 0x2a
    rdi = t161;

    // 0x140e4932c: or r14d, edi
    r14 = t162;

    // 0x140e49332: adc r15d, edi
    r15 = t163;

    // 0x140e49335: and rsi, rax
    rsi = t164;

    // 0x140e4933b: sbb r15d, r14d
    r15 = t165;

    // 0x140e4933e: shl r15, 0x2a
    r15 = t166;

    // 0x140e49342: or r15, rsi
    r15 = t167;

    // 0x140e4934f: imul rax, r15
    rax = t168;

    // 0x140e49353: sub r15, r10
    r15 = t169;

    // 0x140e49356: sub rax, r10
    rax = t170;

    // 0x140e49359: sub r15, rdx
    r15 = t171;

    // 0x140e4935c: sub rax, rdx
    rax = t172;

    // 0x140e4935f: sub r15, rcx
    r15 = v7213;

    // 0x140e49362: sub rax, rcx
    rax = v7221;

    // 0x140e49365: mov r14, qword ptr [rbp - 0x68]
    r14 = v5832;

    // 0x140e4936d: add r9, r15
    r9 = v7086;

    // 0x140e49370: sub rax, r15
    rax = v7237;

    // 0x140e49377: add rax, r9
    rax = v7251;

    // 0x140e4937a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x140e49388: mov r10, qword ptr [rbp - 0x70]
    r10 = v4958;

    // 0x140e49397: or rax, qword ptr [rbp - 0x108]
    rax = v3631;

    // 0x140e4939e: or rax, r11
    rax = v7078;

    // 0x140e493a1: mov r15, qword ptr [rbp - 0x50]
    r15 = v6619;

    // 0x140e493a5: or rax, r15
    rax = v7321;

    // 0x140e493a8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4110;

    // 0x140e493af: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4264;

    // 0x140e493bd: add rdx, rcx
    rdx = v7332;

    // 0x140e493c0: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3042;

    // 0x140e493c7: mov r8, qword ptr [rbp - 0x128]
    r8 = v3117;

    // 0x140e493ce: sub r8, rdi
    r8 = v7356;

    // 0x140e493d1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3029;

    // 0x140e493d8: mov r9, qword ptr [rbp - 0x130]
    r9 = v3138;

    // 0x140e493df: sbb r9, rsi
    r9 = v7368;

    // 0x140e493e2: mov al, byte ptr [rbp - 0x18]
    rax = t173;

    // 0x140e493e5: and al, byte ptr [rbp - 1]
    rax = t174;

    // 0x140e493e8: and al, byte ptr [rbp - 0x30]
    rax = t175;

    // 0x140e493eb: movzx eax, al
    rax = t176;

    // 0x140e493ee: or eax, r10d
    rax = t177;

    // 0x140e493fc: add r8, rdi
    r8 = v7354;

    // 0x140e49417: mov rax, qword ptr [rbp - 0x88]
    rax = v3055;

    // 0x140e4941e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5876;

    // 0x140e49422: sub rax, rdx
    rax = t178;

    // 0x140e49425: imul r12, rax
    r12 = t179;

    // 0x140e49429: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3717;

    // 0x140e49430: sub rcx, r12
    rcx = t180;

    // 0x140e49433: mov r8, qword ptr [rbp - 0x78]
    r8 = v5440;

    // 0x140e49437: imul rcx, r8
    rcx = v7496;

    // 0x140e4943b: add rcx, r12
    rcx = t181;

    // 0x140e4943e: add rdx, rcx
    rdx = t182;

    // 0x140e49441: sub rax, rcx
    rax = t183;

    // 0x140e49448: add rdx, rax
    rdx = v7518;

    // 0x140e4944b: add rax, rcx
    rax = v7510;

    // 0x140e4944e: neg rax
    rax = t184;

    // 0x140e49455: add rax, rdx
    rax = v7538;

    // 0x140e4946c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x140e49473: mov rcx, rdi
    rcx = v7594;

    // 0x140e4948d: add rcx, qword ptr [rbp - 0x38]
    rcx = t185;

    // 0x140e49495: sub rcx, rdx
    rcx = v7624;

    // 0x140e494a2: add rsi, rcx
    rsi = t186;

    // 0x140e494a5: add rdx, rax
    rdx = v7587;

    // 0x140e494b9: add rax, rsi
    rax = v7664;

    // 0x140e494cd: add rax, qword ptr [rbp - 0xd0]
    rax = t187;

    // 0x140e494d4: imul rax, qword ptr [rbp - 0x20]
    rax = t188;

    // 0x140e494d9: mov rdx, rdi
    rdx = v7594;

    // 0x140e494dc: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2962;

    // 0x140e494f3: add rcx, rax
    rcx = t189;

    // 0x140e49507: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4743;

    // 0x140e4952a: add rdx, rcx
    rdx = v7764;

    // 0x140e4952d: imul rdx, qword ptr [rbp - 0x58]
    rdx = t190;

    // 0x140e49532: sub rcx, rdx
    rcx = t191;

    // 0x140e4953f: add rsi, rcx
    rsi = t192;

    // 0x140e49542: imul rsi, r8
    rsi = v7788;

    // 0x140e49546: sub rcx, rsi
    rcx = t193;

    // 0x140e49553: lea r8, [rcx + rdi]
    r8 = t194;

    // 0x140e4955b: sub rcx, r8
    rcx = v7800;

    // 0x140e49568: add r9, rcx
    r9 = t195;

    // 0x140e4956f: sub rcx, r9
    rcx = v7816;

    // 0x140e49572: add rcx, rdi
    rcx = t196;

    // 0x140e49579: add rax, r10
    rax = v7711;

    // 0x140e4957c: add rax, rdx
    rax = t197;

    // 0x140e4957f: add rax, rsi
    rax = t198;

    // 0x140e49582: add rax, r8
    rax = v7874;

    // 0x140e49585: add rax, r9
    rax = v7882;

    // 0x140e49588: add rax, rcx
    rax = v7890;

    // 0x140e49595: add rcx, rax
    rcx = t199;

    // 0x140e49598: add rcx, qword ptr [rbp - 0x48]
    rcx = t200;

    // 0x140e4959c: mov r12, rbx
    r12 = v7279;

    // 0x140e495a6: pop rbp
    rbp = v2057;

    // 0x14040e42c: mov rsp, r12
    rsp = v7924;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6501;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6649;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6821;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6850;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7271;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7346;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7566;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040e43c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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

    // 0x1403a5224: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412dc97b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412dc98c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e48547: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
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
    *(uint8_t*)0x7fff001fed47 = t285;
    *(uint8_t*)0x7fff001fed46 = t286;
    *(uint8_t*)0x7fff001fed45 = t287;
    *(uint8_t*)0x7fff001fed44 = t288;
    *(uint8_t*)0x7fff001fed43 = t289;
    *(uint8_t*)0x7fff001fed42 = t290;
    *(uint8_t*)0x7fff001fed41 = t291;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140e4856e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t292;
    *(uint8_t*)0x7fff001fede6 = t293;
    *(uint8_t*)0x7fff001fede5 = t294;
    *(uint8_t*)0x7fff001fede4 = t295;
    *(uint8_t*)0x7fff001fede3 = t296;
    *(uint8_t*)0x7fff001fede2 = t297;
    *(uint8_t*)0x7fff001fede1 = t298;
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
    *(bytes<0>*)<sym> = 0xd2b0c1a27b7b6c06;

    // 0x140e485c7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xe;
    *(uint8_t*)0x7fff001fed26 = 0xe5;
    *(uint8_t*)0x7fff001fed25 = 0x3b;
    *(uint8_t*)0x7fff001fed24 = 0xfa;
    *(uint8_t*)0x7fff001fed23 = 0x2e;
    *(uint8_t*)0x7fff001fed22 = 0x3e;
    *(uint8_t*)0x7fff001fed21 = 0xb3;
    *(uint64_t*)0x7fff001fed20 = v2892;

    // 0x140e485ec: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t299;
    *(uint8_t*)0x7fff001fedee = t300;
    *(uint8_t*)0x7fff001feded = t301;
    *(uint8_t*)0x7fff001fedec = t302;
    *(uint8_t*)0x7fff001fedeb = t303;
    *(uint8_t*)0x7fff001fedea = t304;
    *(uint8_t*)0x7fff001fede9 = t305;
    *(uint64_t*)0x7fff001fede8 = v2936;

    // 0x140e485f8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t306;
    *(uint8_t*)0x7fff001fed36 = t307;
    *(uint8_t*)0x7fff001fed35 = t308;
    *(uint8_t*)0x7fff001fed34 = t309;
    *(uint8_t*)0x7fff001fed33 = t310;
    *(uint8_t*)0x7fff001fed32 = t311;
    *(uint8_t*)0x7fff001fed31 = t312;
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
    *(uint8_t*)0x7fff001fed17 = t313;
    *(uint8_t*)0x7fff001fed16 = t314;
    *(uint8_t*)0x7fff001fed15 = t315;
    *(uint8_t*)0x7fff001fed14 = t316;
    *(uint8_t*)0x7fff001fed13 = t317;
    *(uint8_t*)0x7fff001fed12 = t318;
    *(uint8_t*)0x7fff001fed11 = t319;
    *(uint64_t*)0x7fff001fed10 = v2975;

    // 0x140e4862d: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t320;
    *(uint8_t*)0x7fff001fed4e = t321;
    *(uint8_t*)0x7fff001fed4d = t322;
    *(uint8_t*)0x7fff001fed4c = t323;
    *(uint8_t*)0x7fff001fed4b = t324;
    *(uint8_t*)0x7fff001fed4a = t325;
    *(uint8_t*)0x7fff001fed49 = t326;
    *(uint64_t*)0x7fff001fed48 = v2990;

    // 0x140e4863c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t327;
    *(uint8_t*)0x7fff001fed3e = t328;
    *(uint8_t*)0x7fff001fed3d = t329;
    *(uint8_t*)0x7fff001fed3c = t330;
    *(uint8_t*)0x7fff001fed3b = t331;
    *(uint8_t*)0x7fff001fed3a = t332;
    *(uint8_t*)0x7fff001fed39 = t333;
    *(uint64_t*)0x7fff001fed38 = v3003;

    // 0x140e4864b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t334;
    *(uint8_t*)0x7fff001fed1e = t335;
    *(uint8_t*)0x7fff001fed1d = t336;
    *(uint8_t*)0x7fff001fed1c = t337;
    *(uint8_t*)0x7fff001fed1b = t338;
    *(uint8_t*)0x7fff001fed1a = t339;
    *(uint8_t*)0x7fff001fed19 = t340;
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
    *(uint8_t*)0x7fff001fedaf = t341;
    *(uint8_t*)0x7fff001fedae = t342;
    *(uint8_t*)0x7fff001fedad = t343;
    *(uint8_t*)0x7fff001fedac = t344;
    *(uint8_t*)0x7fff001fedab = t345;
    *(uint8_t*)0x7fff001fedaa = t346;
    *(uint8_t*)0x7fff001feda9 = t347;
    *(uint64_t*)0x7fff001feda8 = v3055;

    // 0x140e486bd: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xf7;
    *(uint8_t*)0x7fff001fed0e = 0x2a;
    *(uint8_t*)0x7fff001fed0d = 0xbb;
    *(uint8_t*)0x7fff001fed0c = 0xf4;
    *(uint8_t*)0x7fff001fed0b = 0xae;
    *(uint8_t*)0x7fff001fed0a = 0x47;
    *(uint8_t*)0x7fff001fed09 = 0x4c;
    *(uint64_t*)0x7fff001fed08 = v3117;

    // 0x140e486cd: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v3138;

    // 0x140e48716: mov dword ptr [rsi + rcx], edx
    *(uint32_t*)0x7fff001fece0 = 0xae3a96a0;

    // 0x140e4873a: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint8_t*)0x7fff001fece8 = 0xff;
    *(uint8_t*)0x7fff001fece7 = 0xf7;
    *(uint8_t*)0x7fff001fece6 = 0x2a;
    *(uint8_t*)0x7fff001fece5 = 0xbb;
    *(uint8_t*)0x7fff001fece4 = 0xf4;
    *(uint8_t*)0x7fff001fece3 = 0xae;
    *(uint8_t*)0x7fff001fece2 = 0x47;
    *(uint8_t*)0x7fff001fece1 = 0x4c;
    *(uint128_t*)0x7fff001fece0 = 0xfffffffffffffffff72abbf4ae474ca0;

    // 0x140e48758: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8a7a1aa937b271ae;

    // 0x140e487b1: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x46;
    *(uint8_t*)0x7fff001fee1e = 0xe;
    *(uint8_t*)0x7fff001fee1d = 0xda;
    *(uint8_t*)0x7fff001fee1c = 0xdc;
    *(uint8_t*)0x7fff001fee1b = 0x9c;
    *(uint8_t*)0x7fff001fee1a = 0x23;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v3410;

    // 0x140e487d6: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3353;

    // 0x140e48807: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3526;

    // 0x140e4883a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x58fc2004dcfc7c16;

    // 0x140e48844: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3599;

    // 0x140e48854: cmp r10, rax
    *(bytes<0>*)<sym> = 0x58fc2004dcfc7c15;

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
    *(uint8_t*)0x7fff001fee01 = 0x90;
    *(uint64_t*)0x7fff001fee00 = v3687;

    // 0x140e4889b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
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
    *(uint8_t*)0x7fff001fed6f = 0x13;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x55;
    *(uint8_t*)0x7fff001fed6c = 0x1e;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0xd2;
    *(uint8_t*)0x7fff001fed69 = 0x42;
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
    *(bytes<0>*)<sym> = t348;

    // 0x140e48d27: movzx eax, al
    *(bytes<0>*)<sym> = t349;
    *(bytes<0>*)<sym> = t350;

    // 0x140e48d2a: and r10d, eax
    *(bytes<0>*)<sym> = t351;

    // 0x140e48d2d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t352;
    *(uint8_t*)0x7fff001fee16 = t353;
    *(uint8_t*)0x7fff001fee15 = t354;
    *(uint8_t*)0x7fff001fee14 = t355;
    *(uint8_t*)0x7fff001fee13 = t356;
    *(uint8_t*)0x7fff001fee12 = t357;
    *(uint8_t*)0x7fff001fee11 = t358;
    *(uint64_t*)0x7fff001fee10 = v5136;

    // 0x140e48d3b: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t359;
    *(uint8_t*)0x7fff001fed66 = t360;
    *(uint8_t*)0x7fff001fed65 = t361;
    *(uint8_t*)0x7fff001fed64 = t362;
    *(uint8_t*)0x7fff001fed63 = t363;
    *(uint8_t*)0x7fff001fed62 = t364;
    *(uint8_t*)0x7fff001fed61 = t365;
    *(uint64_t*)0x7fff001fed60 = v5165;

    // 0x140e48e06: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xc4;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0x24;
    *(uint8_t*)0x7fff001fedc3 = 0x31;
    *(uint8_t*)0x7fff001fedc2 = 0x30;
    *(uint8_t*)0x7fff001fedc1 = 0xbf;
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
    *(uint8_t*)0x7fff001fed87 = t366;
    *(uint8_t*)0x7fff001fed86 = t367;
    *(uint8_t*)0x7fff001fed85 = t368;
    *(uint8_t*)0x7fff001fed84 = t369;
    *(uint8_t*)0x7fff001fed83 = t370;
    *(uint8_t*)0x7fff001fed82 = t371;
    *(uint8_t*)0x7fff001fed81 = t372;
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
    *(bytes<0>*)<sym> = t373;

    // 0x140e48f99: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xf7;
    *(uint8_t*)0x7fff001fedf6 = 0x2a;
    *(uint8_t*)0x7fff001fedf5 = 0xbb;
    *(uint8_t*)0x7fff001fedf4 = 0xf4;
    *(uint8_t*)0x7fff001fedf3 = 0xae;
    *(uint8_t*)0x7fff001fedf2 = 0x47;
    *(uint8_t*)0x7fff001fedf1 = 0x4c;
    *(uint64_t*)0x7fff001fedf0 = v5876;

    // 0x140e48fd8: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5937;

    // 0x140e48ff0: cmp rbx, rax
    *(bytes<0>*)<sym> = t374;

    // 0x140e49034: cmp rbx, rax
    *(bytes<0>*)<sym> = t375;

    // 0x140e4903b: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t376;
    *(uint8_t*)0x7fff001fee2f = t376;

    // 0x140e49079: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v6102;

    // 0x140e49087: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t377;
    *(uint8_t*)0x7fff001fedfe = t378;
    *(uint8_t*)0x7fff001fedfd = t379;
    *(uint8_t*)0x7fff001fedfc = t380;
    *(uint8_t*)0x7fff001fedfb = t381;
    *(uint8_t*)0x7fff001fedfa = t382;
    *(uint8_t*)0x7fff001fedf9 = t383;
    *(uint64_t*)0x7fff001fedf8 = v6126;

    // 0x140e490c6: movzx r13d, r12b
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x140e490d8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t386;
    *(uint8_t*)0x7fff001fedee = t387;
    *(uint8_t*)0x7fff001feded = t388;
    *(uint8_t*)0x7fff001fedec = t389;
    *(uint8_t*)0x7fff001fedeb = t390;
    *(uint8_t*)0x7fff001fedea = t391;
    *(uint8_t*)0x7fff001fede9 = t392;
    *(uint64_t*)0x7fff001fede8 = v6241;

    // 0x140e49101: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t393;
    *(uint8_t*)0x7fff001fedde = t394;
    *(uint8_t*)0x7fff001feddd = t395;
    *(uint8_t*)0x7fff001feddc = t396;
    *(uint8_t*)0x7fff001feddb = t397;
    *(uint8_t*)0x7fff001fedda = t398;
    *(uint8_t*)0x7fff001fedd9 = t399;
    *(uint64_t*)0x7fff001fedd8 = v6302;

    // 0x140e49187: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = t400;
    *(uint8_t*)0x7fff001fee46 = t401;
    *(uint8_t*)0x7fff001fee45 = t402;
    *(uint8_t*)0x7fff001fee44 = t403;
    *(uint8_t*)0x7fff001fee43 = t404;
    *(uint8_t*)0x7fff001fee42 = t405;
    *(uint8_t*)0x7fff001fee41 = t406;
    *(uint64_t*)0x7fff001fee40 = v6249;

    // 0x140e4918a: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
    *(uint64_t*)0x7fff001fee48 = v6501;

    // 0x140e491ca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6619;

    // 0x140e491d8: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t414;
    *(uint8_t*)0x7fff001fee76 = t415;
    *(uint8_t*)0x7fff001fee75 = t416;
    *(uint8_t*)0x7fff001fee74 = t417;
    *(uint8_t*)0x7fff001fee73 = t418;
    *(uint8_t*)0x7fff001fee72 = t419;
    *(uint8_t*)0x7fff001fee71 = t420;
    *(uint64_t*)0x7fff001fee70 = v6649;

    // 0x140e491fe: cmp r8, 0x48
    *(bytes<0>*)<sym> = t421;

    // 0x140e49202: adc esi, 0
    *(bytes<0>*)<sym> = t422;

    // 0x140e4924e: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t423;
    *(uint8_t*)0x7fff001fee8e = t424;
    *(uint8_t*)0x7fff001fee8d = t425;
    *(uint8_t*)0x7fff001fee8c = t426;
    *(uint8_t*)0x7fff001fee8b = t427;
    *(uint8_t*)0x7fff001fee8a = t428;
    *(uint8_t*)0x7fff001fee89 = t429;
    *(uint64_t*)0x7fff001fee88 = v6821;

    // 0x140e49267: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
    *(uint64_t*)0x7fff001feec8 = v6850;

    // 0x140e49283: mov qword ptr [r14 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6879;

    // 0x140e492be: or eax, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x140e492c0: cmp r10, r9
    *(bytes<0>*)<sym> = t438;

    // 0x140e492c3: adc r14d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x140e492c9: cmp r10, rdx
    *(bytes<0>*)<sym> = t440;

    // 0x140e492cc: sbb r14d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x140e4932c: or r14d, edi
    *(bytes<0>*)<sym> = t442;

    // 0x140e4932f: cmp r8, rbx
    *(bytes<0>*)<sym> = t443;

    // 0x140e49332: adc r15d, edi
    *(bytes<0>*)<sym> = t444;

    // 0x140e49338: cmp r8, rsi
    *(bytes<0>*)<sym> = t445;

    // 0x140e4933b: sbb r15d, r14d
    *(bytes<0>*)<sym> = t446;

    // 0x140e49381: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t447;
    *(uint8_t*)0x7fff001fef2e = t448;
    *(uint8_t*)0x7fff001fef2d = t449;
    *(uint8_t*)0x7fff001fef2c = t450;
    *(uint8_t*)0x7fff001fef2b = t451;
    *(uint8_t*)0x7fff001fef2a = t452;
    *(uint8_t*)0x7fff001fef29 = t453;
    *(uint64_t*)0x7fff001fef28 = v7271;

    // 0x140e493eb: movzx eax, al
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x140e493ee: or eax, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x140e49402: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x13;
    *(uint8_t*)0x7fff001fef36 = 0xd7;
    *(uint8_t*)0x7fff001fef35 = 0x55;
    *(uint8_t*)0x7fff001fef34 = 0x1e;
    *(uint8_t*)0x7fff001fef33 = 0x38;
    *(uint8_t*)0x7fff001fef32 = 0xd2;
    *(uint8_t*)0x7fff001fef31 = 0x42;
    *(uint64_t*)0x7fff001fef30 = v7346;

    // 0x140e49409: mov qword ptr [rbx + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7429;

    // 0x140e49410: mov qword ptr [rbx + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7421;

    // 0x140e49458: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
    *(uint64_t*)0x7fff001fefb0 = v7566;

    // 0x140e494bc: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8b;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xf3;
    *(uint8_t*)0x7fff001fefdc = 0xb2;
    *(uint8_t*)0x7fff001fefdb = 0xd3;
    *(uint8_t*)0x7fff001fefda = 0x3b;
    *(uint8_t*)0x7fff001fefd9 = 0xc2;
    *(uint64_t*)0x7fff001fefd8 = v7676;

    // 0x140e494f6: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t464;
    *(uint8_t*)0x7fff001fefe6 = t465;
    *(uint8_t*)0x7fff001fefe5 = t466;
    *(uint8_t*)0x7fff001fefe4 = t467;
    *(uint8_t*)0x7fff001fefe3 = t468;
    *(uint8_t*)0x7fff001fefe2 = t469;
    *(uint8_t*)0x7fff001fefe1 = t470;
    *(uint64_t*)0x7fff001fefe0 = v7731;

    // 0x14040e42f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x14040e434;

    // 0x14040e43c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x14040e440;

    // 0x13d7551e38d2881c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = 0xa4;
```
