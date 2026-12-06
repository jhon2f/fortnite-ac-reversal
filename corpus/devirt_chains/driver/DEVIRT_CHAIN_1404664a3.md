# Devirtualized pseudocode — chain driver_1404664a3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404664a3` |
| seed | `0xb75eb7019238eb2d` |
| insns_emulated | `3560` |
| expected_insns | `855` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc255d063594a0ad8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 842 |
| raw mem_writes | 6280 |
| stmts after lifting | 1974 |
| constant-only writes before fold | 1069 |
| constant-only writes after fold  | 1069 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 494 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x590a58b1401dbed
   rdx = 0xc255d0635949f668
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc255d063594a0ada
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2879)
    t2 = (v2946 + v2939)
    t3 = (v2954 - v2889)
    t4 = (v2985 + v2977)
    t5 = (v3016 - v3014)
    t6 = (v3085 + v3361)
    t7 = (v3493 + v3485)
    t8 = (v3517 + v3361)
    t9 = (v3524 - v3532)
   t10 = (v3544 + v3536)
   t11 = (v3532 + v3014)
   t12 = (v4822 ^ v4818)
   t13 = (v4824 * v4818)
   t14 = (v4835 >> 0x3c)
   t15 = (v4844 >> 0x20)
   t16 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t17 = (v4853 ^ v4831)
   t18 = (v4870 * v4818)
   t19 = (v4883 ^ v4881)
   t20 = (v4887 * v4881)
   t21 = (v4898 >> 0x3c)
   t22 = (v4907 >> 0x20)
   t23 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t24 = (v4916 ^ v4894)
   t25 = (v4923 * v4881)
   t26 = (v4877 ^ v4930)
   t27 = (v4943 ^ v4941)
   t28 = (v4947 * v4941)
   t29 = (v4958 >> 0x3c)
   t30 = (v4967 >> 0x20)
   t31 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
   t32 = (v4983 ^ v4934)
   t33 = (v4976 ^ v4954)
   t34 = (v4992 * v4941)
   t35 = (v4999 ^ v4930)
   t36 = (v5010 ^ v5003)
   t37 = (v5012 | v4985)
   t38 = concat(0x0, ((v5074 == 1) ? 0x1 : 0x0))
   t39 = (v5091 ^ v5089)
   t40 = (v5093 * v5089)
   t41 = (v5104 >> 0x3c)
   t42 = (v5113 >> 0x20)
   t43 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
   t44 = (v5122 ^ v5100)
   t45 = (v5129 * v5089)
   t46 = concat(0x0, (0x1 & ((v5074 == 1) ? 0x1 : 0x0)))
   t47 = (v5136 ^ v4930)
   t48 = (v5154 ^ v5147)
   t49 = concat(0x0, ((v5161 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v5179)
   t51 = zext<?>(v5182)
   t52 = (v5205 ^ v5203)
   t53 = (v5207 * v5203)
   t54 = (v5218 >> 0x3c)
   t55 = (v5227 >> 0x20)
   t56 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
   t57 = (v5236 ^ v5214)
   t58 = (v5243 * v5203)
   t59 = (v5250 ^ v4930)
   t60 = (v5254 - v4727)
   t61 = (v5261 - v4796)
   t62 = (v5285 + v5277)
   t63 = (v5287 * v5190)
   t64 = (v5312 + v5295)
   t65 = (v5332 ^ v5328)
   t66 = (v5334 * v5328)
   t67 = (v5345 >> 0x3c)
   t68 = (v5354 >> 0x20)
   t69 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t70 = (v5370 - v5320)
   t71 = (v5363 ^ v5341)
   t72 = (v5380 * v5328)
   t73 = (v5393 ^ v5391)
   t74 = (v5395 * v5391)
   t75 = (v5406 >> 0x3c)
   t76 = (v5415 >> 0x20)
   t77 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
   t78 = (v5424 ^ v5402)
   t79 = (v5431 * v5391)
   t80 = (v5438 ^ v5387)
   t81 = (v5449 ^ v5442)
   t82 = (v5460 ^ v5458)
   t83 = (v5462 * v5458)
   t84 = (v5473 >> 0x3c)
   t85 = (v5482 >> 0x20)
   t86 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t87 = (v5491 ^ v5469)
   t88 = (v5498 * v5458)
   t89 = (v5505 ^ v5387)
   t90 = (v5516 ^ v5509)
   t91 = (v5518 | v5451)
   t92 = concat(0xc5338084fb5f92, ((v5558 == 1) ? 0x1 : 0x0))
   t93 = concat(0xc5338084fb5f92, (((v5558 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v5571 ^ v5569)
   t95 = (v5573 * v5569)
   t96 = (v5584 >> 0x3c)
   t97 = (v5593 >> 0x20)
   t98 = (v5595 >> (zext<64>(extract<7:0>(v5586)) & 0x3f))
   t99 = (v5602 ^ v5580)
  t100 = (v5609 * v5569)
  t101 = (v5616 ^ v5387)
  t102 = concat(0x0, ((v5642 == 1) ? 0x1 : 0x0))
  t103 = (v5330 ^ v5648)
  t104 = (v5650 * v5648)
  t105 = (v5661 >> 0x3c)
  t106 = (v5670 >> 0x20)
  t107 = (v5672 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
  t108 = zext<?>(v5687)
  t109 = zext<?>(v5690)
  t110 = (v5679 ^ v5657)
  t111 = (v5698 * v5648)
  t112 = (v5705 ^ v5387)
  t113 = (v5709 - v4727)
  t114 = (v5716 - v4796)
  t115 = (v5732 - v5295)
  t116 = (v5740 - v5549)
  t117 = (v5756 + v5748)
  t118 = (v5774 + v5295)
  t119 = (v5782 + v5549)
  t120 = (v5758 * v5691)
  t121 = (v5790 + v5798)
  t122 = (v5816 & v5812)
  t123 = (v5818 + v5818)
  t124 = (v5814 + v5812)
  t125 = (v5833 - v5825)
  t126 = (v5835 & v5845)
  t127 = (v5854 >> 0x2a)
  t128 = (v5814 >> 0x29)
  t129 = zext<?>(v5870)
  t130 = (v5837 & v5845)
  t131 = concat(0x0, (((~(v5894) & ~(v5898)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5902)
  t133 = zext<?>(v5918)
  t134 = zext<?>(v5927)
  t135 = zext<?>(v5936)
  t136 = (v5937 << 0x2a)
  t137 = (v5878 - v5952)
  t138 = (v5954 + v5945)
  t139 = concat(extract<63:8>(v5691), 0x0)
  t140 = zext<?>(v6010)
  t141 = (v5962 * v6011)
  t142 = (v6024 - v5952)
  t143 = (v6026 - v6018)
  t144 = (v6044 + v6018)
  t145 = (v6022 + v6048)
  t146 = -(v6048)
  t147 = (v6064 * v5802)
  t148 = (v6085 + v6056)
  t149 = (v6200 - v6193)
  t150 = (v6210 | v6042)
  t151 = (v6221 | v5069)
  t152 = (0x24fe3 + (v6230 + v5804))
  t153 = concat(extract<63:8>(v6089), ((v6228 == 0) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v6232), 0xb6)
  t155 = concat(extract<63:8>(v5691), 0xb6)
  t156 = zext<?>(v6299)
  t157 = zext<?>(v6302)
  t158 = (v6303 | v6212)
  t159 = (v6310 * v6202)
  t160 = (v6317 + v6193)
  t161 = (v6356 | v6212)
  t162 = -(v6374)
  t163 = (v6363 | v5183)
  t164 = (v6391 * v6376)
  t165 = (v6400 + v6374)
  t166 = (v6453 * v6434)
  t167 = (v6563 - v6577)
  t168 = (v6587 * v6011)
  t169 = -(v6577)
  t170 = (v6601 - v6595)
  t171 = (v6619 + v6595)
  t172 = (v6577 + v6623)
  t173 = -(v6623)
  t174 = (v6639 * v6451)
  t175 = (v6647 + v6631)
  t176 = (v6672 + v2831)
  t177 = (v6689 - v6679)
  t178 = (v6699 + v6691)
  t179 = (v6701 + v4645)
  t180 = (v6691 + v4746)
  t181 = (v6717 - v6727)
  t182 = (v6739 + v6731)
  t183 = (v6727 + v6679)
  t184 = (v6757 + v6749)
  t185 = (v6919 * v5183)
  t186 = (v6909 - v6927)
  t187 = (v6939 + v6931)
  t188 = (v6931 - v6949)
  t189 = (v6953 + v6879)
  t190 = (v6961 * v6451)
  t191 = (v6997 + v6927)
  t192 = (v7005 + v6949)
  t193 = (v7013 + v6969)
  t194 = (v7029 + v7021)
  t195 = (v7031 + v6232)
  t196 = (v7189 * v7187)
  t197 = (v7195 >> 0x20)
  t198 = (v7204 >> 0x3c)
  t199 = (v7197 >> (zext<64>(extract<7:0>(v7206)) & 0x3f))
  t200 = (v7213 ^ v7191)
  t201 = (v7220 * v7187)
  t202 = (v7227 ^ v7131)
  t203 = concat(extract<63:8>(v7125), 0x0)
  t204 = (v7242 * v7231)
  t205 = (v7248 ^ v7131)
  t206 = (v7250 ^ v7244)
  t207 = (v7264 * v7231)
  t208 = (v7270 - v7266)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2403)
  t273 = extract<55:48>(v2403)
  t274 = extract<47:40>(v2403)
  t275 = extract<39:32>(v2403)
  t276 = extract<31:24>(v2403)
  t277 = extract<23:16>(v2403)
  t278 = extract<15:8>(v2403)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2805)
  t294 = extract<55:48>(v2805)
  t295 = extract<47:40>(v2805)
  t296 = extract<39:32>(v2805)
  t297 = extract<31:24>(v2805)
  t298 = extract<23:16>(v2805)
  t299 = extract<15:8>(v2805)
  t300 = extract<63:56>(v2831)
  t301 = extract<55:48>(v2831)
  t302 = extract<47:40>(v2831)
  t303 = extract<39:32>(v2831)
  t304 = extract<31:24>(v2831)
  t305 = extract<23:16>(v2831)
  t306 = extract<15:8>(v2831)
  t307 = extract<63:56>(v2962)
  t308 = extract<55:48>(v2962)
  t309 = extract<47:40>(v2962)
  t310 = extract<39:32>(v2962)
  t311 = extract<31:24>(v2962)
  t312 = extract<23:16>(v2962)
  t313 = extract<15:8>(v2962)
  t314 = extract<63:56>(v3001)
  t315 = extract<55:48>(v3001)
  t316 = extract<47:40>(v3001)
  t317 = extract<39:32>(v3001)
  t318 = extract<31:24>(v3001)
  t319 = extract<23:16>(v3001)
  t320 = extract<15:8>(v3001)
  t321 = extract<63:56>(v3031)
  t322 = extract<55:48>(v3031)
  t323 = extract<47:40>(v3031)
  t324 = extract<39:32>(v3031)
  t325 = extract<31:24>(v3031)
  t326 = extract<23:16>(v3031)
  t327 = extract<15:8>(v3031)
  t328 = extract<63:56>(v3044)
  t329 = extract<55:48>(v3044)
  t330 = extract<47:40>(v3044)
  t331 = extract<39:32>(v3044)
  t332 = extract<31:24>(v3044)
  t333 = extract<23:16>(v3044)
  t334 = extract<15:8>(v3044)
  t335 = extract<63:56>(v3057)
  t336 = extract<55:48>(v3057)
  t337 = extract<47:40>(v3057)
  t338 = extract<39:32>(v3057)
  t339 = extract<31:24>(v3057)
  t340 = extract<23:16>(v3057)
  t341 = extract<15:8>(v3057)
  t342 = extract<63:56>(v3014)
  t343 = extract<55:48>(v3014)
  t344 = extract<47:40>(v3014)
  t345 = extract<39:32>(v3014)
  t346 = extract<31:24>(v3014)
  t347 = extract<23:16>(v3014)
  t348 = extract<15:8>(v3014)
  t349 = extract<63:56>(v3554)
  t350 = extract<55:48>(v3554)
  t351 = extract<47:40>(v3554)
  t352 = extract<39:32>(v3554)
  t353 = extract<31:24>(v3554)
  t354 = extract<23:16>(v3554)
  t355 = extract<15:8>(v3554)
  t356 = extract<63:56>(v3575)
  t357 = extract<55:48>(v3575)
  t358 = extract<47:40>(v3575)
  t359 = extract<39:32>(v3575)
  t360 = extract<31:24>(v3575)
  t361 = extract<23:16>(v3575)
  t362 = extract<15:8>(v3575)
  t363 = extract<63:56>(v5069)
  t364 = extract<55:48>(v5069)
  t365 = extract<47:40>(v5069)
  t366 = extract<39:32>(v5069)
  t367 = extract<31:24>(v5069)
  t368 = extract<23:16>(v5069)
  t369 = extract<15:8>(v5069)
  t370 = extract<63:56>(v5156)
  t371 = extract<55:48>(v5156)
  t372 = extract<47:40>(v5156)
  t373 = extract<39:32>(v5156)
  t374 = extract<31:24>(v5156)
  t375 = extract<23:16>(v5156)
  t376 = extract<15:8>(v5156)
  t377 = (0x1 & ((v5074 == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v5178)
  t379 = (extract<31:0>(v5176) & v5179)
  t380 = extract<63:56>(v5183)
  t381 = extract<55:48>(v5183)
  t382 = extract<47:40>(v5183)
  t383 = extract<39:32>(v5183)
  t384 = extract<31:24>(v5182)
  t385 = extract<23:16>(v5182)
  t386 = extract<15:8>(v5182)
  t387 = (v5620 - v5627)
  t388 = (((v5558 == 1) ? 0x1 : 0x0) & 0x1)
  t389 = zext<?>(v5686)
  t390 = (extract<31:0>(v5646) & v5687)
  t391 = (extract<31:0>(v5863) & 0x100592)
  t392 = (v5878 - v5847)
  t393 = (extract<31:0>(v5900) | v5870)
  t394 = (v5847 - v5812)
  t395 = (extract<31:0>(v5856) + zext<?>(v5912))
  t396 = (v5918 - v5902)
  t397 = (v5927 + 0x802c9)
  t398 = (0x1 | v5182)
  t399 = extract<63:56>(v5802)
  t400 = extract<55:48>(v5802)
  t401 = extract<47:40>(v5802)
  t402 = extract<39:32>(v5802)
  t403 = extract<31:24>(v5690)
  t404 = extract<23:16>(v5690)
  t405 = extract<15:8>(v5690)
  t406 = extract<63:56>(v6232)
  t407 = extract<55:48>(v6232)
  t408 = extract<47:40>(v6232)
  t409 = extract<39:32>(v6232)
  t410 = extract<31:24>(v6232)
  t411 = extract<23:16>(v6232)
  t412 = extract<15:8>(v6232)
  t413 = extract<63:56>(v6089)
  t414 = extract<55:48>(v6089)
  t415 = extract<47:40>(v6089)
  t416 = extract<39:32>(v6089)
  t417 = extract<31:24>(v6089)
  t418 = extract<23:16>(v6089)
  t419 = extract<15:8>(v6089)
  t420 = ((v6228 == 0) ? 0x1 : 0x0)
  t421 = zext<?>(v6298)
  t422 = (v6299 & 0xb6)
  t423 = extract<63:56>(v6321)
  t424 = extract<55:48>(v6321)
  t425 = extract<47:40>(v6321)
  t426 = extract<39:32>(v6321)
  t427 = extract<31:24>(v6321)
  t428 = extract<23:16>(v6321)
  t429 = extract<15:8>(v6321)
  t430 = extract<63:56>(v6404)
  t431 = extract<55:48>(v6404)
  t432 = extract<47:40>(v6404)
  t433 = extract<39:32>(v6404)
  t434 = extract<31:24>(v6404)
  t435 = extract<23:16>(v6404)
  t436 = extract<15:8>(v6404)
  t437 = extract<63:56>(v6464)
  t438 = extract<55:48>(v6464)
  t439 = extract<47:40>(v6464)
  t440 = extract<39:32>(v6464)
  t441 = extract<31:24>(v6464)
  t442 = extract<23:16>(v6464)
  t443 = extract<15:8>(v6464)
  t444 = extract<63:56>(v6651)
  t445 = extract<55:48>(v6651)
  t446 = extract<47:40>(v6651)
  t447 = extract<39:32>(v6651)
  t448 = extract<31:24>(v6651)
  t449 = extract<23:16>(v6651)
  t450 = extract<15:8>(v6651)
  t451 = extract<63:56>(v6771)
  t452 = extract<55:48>(v6771)
  t453 = extract<47:40>(v6771)
  t454 = extract<39:32>(v6771)
  t455 = extract<31:24>(v6771)
  t456 = extract<23:16>(v6771)
  t457 = extract<15:8>(v6771)
  t458 = extract<63:56>(v7095)
  t459 = extract<55:48>(v7095)
  t460 = extract<47:40>(v7095)
  t461 = extract<39:32>(v7095)
  t462 = extract<31:24>(v7095)
  t463 = extract<23:16>(v7095)
  t464 = extract<15:8>(v7095)
  t465 = extract<63:56>(v7125)
  t466 = extract<55:48>(v7125)
  t467 = extract<47:40>(v7125)
  t468 = extract<39:32>(v7125)
  t469 = extract<31:24>(v7125)
  t470 = extract<23:16>(v7125)
  t471 = extract<15:8>(v7125)
  t472 = extract<7:0>(v7266)
  t473 = (0x2 * extract<7:0>(v7266))
  t474 = (0x3 * extract<7:0>(v7266))
  t475 = (0x4 * extract<7:0>(v7266))
  t476 = (0x5 * extract<7:0>(v7266))
  t477 = (0x6 * extract<7:0>(v7266))
  t478 = (0x7 * extract<7:0>(v7266))
  t479 = (0x8 * extract<7:0>(v7266))
  t480 = (0x9 * extract<7:0>(v7266))
  t481 = (0xa * extract<7:0>(v7266))
  t482 = (0xb * extract<7:0>(v7266))
  t483 = (0xc * extract<7:0>(v7266))
  t484 = (0xd * extract<7:0>(v7266))
  t485 = (0xe * extract<7:0>(v7266))
  t486 = (0xf * extract<7:0>(v7266))
  t487 = (0x10 * extract<7:0>(v7266))
  t488 = (0x11 * extract<7:0>(v7266))
  t489 = (0x12 * extract<7:0>(v7266))
  t490 = (0x13 * extract<7:0>(v7266))
  t491 = (0x14 * extract<7:0>(v7266))
  t492 = (0x15 * extract<7:0>(v7266))
  t493 = (0x16 * extract<7:0>(v7266))
  t494 = (0x17 * extract<7:0>(v7266))
  t495 = (0x18 * extract<7:0>(v7266))
  t496 = (0x19 * extract<7:0>(v7266))
  t497 = (0x1a * extract<7:0>(v7266))
  t498 = (0x1b * extract<7:0>(v7266))
  t499 = (0x1c * extract<7:0>(v7266))
  t500 = (0x1d * extract<7:0>(v7266))
  t501 = (0x1e * extract<7:0>(v7266))
  t502 = (0x1f * extract<7:0>(v7266))
  t503 = (0x20 * extract<7:0>(v7266))
  t504 = (0x21 * extract<7:0>(v7266))
  t505 = (0x22 * extract<7:0>(v7266))
  t506 = (0x23 * extract<7:0>(v7266))
  t507 = (0x24 * extract<7:0>(v7266))
  t508 = (0x25 * extract<7:0>(v7266))
  t509 = (0x26 * extract<7:0>(v7266))
  t510 = (0x27 * extract<7:0>(v7266))
  t511 = (0x28 * extract<7:0>(v7266))
  t512 = (0x29 * extract<7:0>(v7266))
  t513 = (0x2a * extract<7:0>(v7266))
  t514 = (0x2b * extract<7:0>(v7266))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142664fdd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b5ff7b: mov rbp, rsp
    rbp = v2770;

    // 0x141b5ff85: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b5ff8d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b5ff99: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141b5ffa5: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141b5ffb4: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141b5ffeb: imul rcx, r13
    rcx = v2881;

    // 0x141b60025: sub rsi, rax
    rsi = t1;

    // 0x141b60028: add rsi, rdx
    rsi = t2;

    // 0x141b6002b: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141b6003b: sub rsi, rcx
    rsi = t3;

    // 0x141b60048: add rcx, rsi
    rcx = t4;

    // 0x141b60050: imul rcx, r8
    rcx = v2987;

    // 0x141b60054: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141b60060: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141b60068: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141b60070: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141b6007c: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141b60088: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141b60094: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141b600e3: mov r10, r8
    r10 = v3081;

    // 0x141b600e6: mov r12, r8
    r12 = v3081;

    // 0x141b600e9: xor r10, r9
    r10 = v3128;

    // 0x141b600f0: mov rcx, r10
    rcx = v3141;

    // 0x141b600f7: mov r8, r10
    r8 = v3141;

    // 0x141b6010e: mov r14, r12
    r14 = v3132;

    // 0x141b60111: xor r14, r11
    r14 = v3177;

    // 0x141b60118: mov rcx, r14
    rcx = v3188;

    // 0x141b6011f: mov r10, r14
    r10 = v3188;

    // 0x141b60141: mov r11, r12
    r11 = v3132;

    // 0x141b60148: xor r11, r9
    r11 = v3239;

    // 0x141b6014f: mov rcx, r11
    rcx = v3261;

    // 0x141b60156: mov r14, r11
    r14 = v3261;

    // 0x141b6016d: mov r10, rcx
    r10 = v3292;

    // 0x141b6019c: sub rdx, rbx
    rdx = t5;

    // 0x141b601b3: mov r11, r12
    r11 = v3132;

    // 0x141b601b6: xor r11, r10
    r11 = v3385;

    // 0x141b601bd: mov rcx, r11
    rcx = v3396;

    // 0x141b601c4: mov r14, r11
    r14 = v3396;

    // 0x141b601fb: add rsi, rdx
    rsi = t6;

    // 0x141b60208: add r9, rsi
    r9 = t7;

    // 0x141b6020f: add r9, rdi
    r9 = v3495;

    // 0x141b6021f: add rcx, rdx
    rcx = t8;

    // 0x141b60222: imul r9, r13
    r9 = v3507;

    // 0x141b60226: sub rcx, r9
    rcx = t9;

    // 0x141b60233: add rdx, rcx
    rdx = t10;

    // 0x141b60236: add r9, rbx
    r9 = t11;

    // 0x141b60240: mov r14, qword ptr [rbp - 0x18]
    r14 = v2924;

    // 0x141b60244: imul rdx, r14
    rdx = v3546;

    // 0x141b6024f: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2818;

    // 0x141b60260: mov rsi, rbx
    rsi = v3590;

    // 0x141b60289: mov r10, rbx
    r10 = v3590;

    // 0x141b602e4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3018;

    // 0x141b602fe: imul rdx, r13
    rdx = v3780;

    // 0x141b60315: imul rcx, r14
    rcx = v3827;

    // 0x141b60319: mov r10, rcx
    r10 = v3835;

    // 0x141b60326: mov r9, rax
    r9 = v2995;

    // 0x141b60330: mov rcx, r9
    rcx = v3852;

    // 0x141b60337: mov rdx, r9
    rdx = v3852;

    // 0x141b6035c: mov rdi, rax
    rdi = v2995;

    // 0x141b60366: mov rcx, rdi
    rcx = v3922;

    // 0x141b6036d: mov r9, rdi
    r9 = v3922;

    // 0x141b6037a: mov r11, r9
    r11 = v3951;

    // 0x141b60387: mov r10, rax
    r10 = v2995;

    // 0x141b60391: mov rcx, r10
    rcx = v3971;

    // 0x141b60398: mov rdi, r10
    rdi = v3971;

    // 0x141b603ba: mov r9, rax
    r9 = v2995;

    // 0x141b603c4: mov rcx, r9
    rcx = v4033;

    // 0x141b603cb: mov r10, r9
    r10 = v4033;

    // 0x141b6042a: mov rcx, rax
    rcx = v4151;

    // 0x141b60431: mov r10, rax
    r10 = v4151;

    // 0x141b60457: mov r10, rcx
    r10 = v4215;

    // 0x141b6045a: mov rax, rbx
    rax = v3590;

    // 0x141b60467: xor rax, r9
    rax = v4221;

    // 0x141b6046e: mov rcx, rax
    rcx = v4230;

    // 0x141b60475: mov rdx, rax
    rdx = v4230;

    // 0x141b60490: mov rdi, rbx
    rdi = v3590;

    // 0x141b6049d: xor rdi, r9
    rdi = v4290;

    // 0x141b604a4: mov rcx, rdi
    rcx = v4299;

    // 0x141b604ab: mov rax, rdi
    rax = v4299;

    // 0x141b604dc: mov rdx, rbx
    rdx = v3590;

    // 0x141b604e9: xor rdx, r10
    rdx = v4381;

    // 0x141b604f0: mov rcx, rdx
    rcx = v4390;

    // 0x141b604f7: mov r11, rdx
    r11 = v4390;

    // 0x141b60526: or rcx, rdi
    rcx = v4359;

    // 0x141b6052c: mov rdi, rbx
    rdi = v3590;

    // 0x141b60539: xor rdi, r10
    rdi = v4484;

    // 0x141b60540: mov rcx, rdi
    rcx = v4493;

    // 0x141b60547: mov r11, rdi
    r11 = v4493;

    // 0x141b6057f: mov r9, rcx
    r9 = v4574;

    // 0x141b60589: mov rdx, rbx
    rdx = v3590;

    // 0x141b60596: xor rdx, rdi
    rdx = v4596;

    // 0x141b6059d: mov rcx, rdx
    rcx = v4605;

    // 0x141b605a4: mov r10, rdx
    r10 = v4605;

    // 0x141b605bf: mov rax, r10
    rax = v4645;

    // 0x141b605c2: sub rax, rsi
    rax = v4663;

    // 0x141b605d2: imul rdi, r9
    rdi = v4675;

    // 0x141b605e0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3132;

    // 0x141b605e4: xor rdx, rax
    rdx = v4687;

    // 0x141b605eb: mov rcx, rdx
    rcx = v4698;

    // 0x141b605f2: mov r9, rdx
    r9 = v4698;

    // 0x141b605fc: add rdi, rsi
    rdi = v4683;

    // 0x141b60610: mov r10, r15
    r10 = v2844;

    // 0x141b6062a: imul r11, rax
    r11 = v4788;

    // 0x141b6062e: mov rax, r9
    rax = v4746;

    // 0x141b60641: mov r9, qword ptr [rbp - 0x10]
    r9 = v3031;

    // 0x141b60645: mov r8, r9
    r8 = v4820;

    // 0x141b60648: xor r8, rdx
    r8 = t12;

    // 0x141b6064b: imul r8, rdx
    r8 = t13;

    // 0x141b6064f: mov rcx, r8
    rcx = v4831;

    // 0x141b60652: shr rcx, 0x3c
    rcx = t14;

    // 0x141b60656: mov rsi, r8
    rsi = v4831;

    // 0x141b60659: shr rsi, 0x20
    rsi = t15;

    // 0x141b6065d: shr rsi, cl
    rsi = t16;

    // 0x141b6066d: xor rsi, r8
    rsi = t17;

    // 0x141b60670: imul rsi, rdx
    rsi = t18;

    // 0x141b6067e: mov r8, r9
    r8 = v4820;

    // 0x141b60681: mov rbx, r9
    rbx = v4820;

    // 0x141b60684: xor r8, rax
    r8 = t19;

    // 0x141b60687: imul r8, rax
    r8 = t20;

    // 0x141b6068b: mov rcx, r8
    rcx = v4894;

    // 0x141b6068e: shr rcx, 0x3c
    rcx = t21;

    // 0x141b60692: mov rdx, r8
    rdx = v4894;

    // 0x141b60695: shr rdx, 0x20
    rdx = t22;

    // 0x141b60699: shr rdx, cl
    rdx = t23;

    // 0x141b6069c: xor rdx, r8
    rdx = t24;

    // 0x141b6069f: imul rdx, rax
    rdx = t25;

    // 0x141b606a3: xor rsi, rdx
    rsi = t26;

    // 0x141b606b0: mov rax, rbx
    rax = v4885;

    // 0x141b606b3: mov r12, rbx
    r12 = v4885;

    // 0x141b606b6: xor rax, r9
    rax = t27;

    // 0x141b606b9: imul rax, r9
    rax = t28;

    // 0x141b606bd: mov rcx, rax
    rcx = v4954;

    // 0x141b606c0: shr rcx, 0x3c
    rcx = t29;

    // 0x141b606c4: mov r8, rax
    r8 = v4954;

    // 0x141b606c7: shr r8, 0x20
    r8 = t30;

    // 0x141b606cb: shr r8, cl
    r8 = t31;

    // 0x141b606d8: xor rcx, rsi
    rcx = t32;

    // 0x141b606db: xor r8, rax
    r8 = t33;

    // 0x141b606de: imul r8, r9
    r8 = t34;

    // 0x141b606e2: xor r8, rdx
    r8 = t35;

    // 0x141b606ef: xor rsi, r8
    rsi = t36;

    // 0x141b606f5: mov rbx, r10
    rbx = v4764;

    // 0x141b60701: mov rax, qword ptr [rbp - 0x28]
    rax = v3467;

    // 0x141b60710: or rsi, rcx
    rsi = t37;

    // 0x141b60717: sete al
    rax = t38;

    // 0x141b60724: mov r8, r12
    r8 = v4945;

    // 0x141b60727: xor r8, rsi
    r8 = t39;

    // 0x141b6072a: imul r8, rsi
    r8 = t40;

    // 0x141b6072e: mov rcx, r8
    rcx = v5100;

    // 0x141b60731: shr rcx, 0x3c
    rcx = t41;

    // 0x141b60735: mov r9, r8
    r9 = v5100;

    // 0x141b60738: shr r9, 0x20
    r9 = t42;

    // 0x141b6073c: shr r9, cl
    r9 = t43;

    // 0x141b6073f: xor r9, r8
    r9 = t44;

    // 0x141b60742: imul r9, rsi
    r9 = t45;

    // 0x141b60746: and r13b, al
    r13 = t46;

    // 0x141b60749: xor r9, rdx
    r9 = t47;

    // 0x141b60756: xor rax, r9
    rax = t48;

    // 0x141b60762: sete cl
    rcx = t49;

    // 0x141b60765: movzx eax, r13b
    rax = t50;

    // 0x141b60769: and ecx, eax
    rcx = t51;

    // 0x141b6076b: mov r8, rcx
    r8 = v5183;

    // 0x141b6077c: mov rsi, r12
    rsi = v4945;

    // 0x141b6077f: xor rsi, rax
    rsi = t52;

    // 0x141b60782: imul rsi, rax
    rsi = t53;

    // 0x141b60786: mov rcx, rsi
    rcx = v5214;

    // 0x141b60789: shr rcx, 0x3c
    rcx = t54;

    // 0x141b6078d: mov r9, rsi
    r9 = v5214;

    // 0x141b60790: shr r9, 0x20
    r9 = t55;

    // 0x141b60794: shr r9, cl
    r9 = t56;

    // 0x141b60797: xor r9, rsi
    r9 = t57;

    // 0x141b6079a: imul r9, rax
    r9 = t58;

    // 0x141b6079e: xor r9, rdx
    r9 = t59;

    // 0x141b607a1: sub r9, rdi
    r9 = t60;

    // 0x141b607a4: sub r9, r11
    r9 = t61;

    // 0x141b607a7: sub r9, r15
    r9 = v5269;

    // 0x141b607b4: add r10, r9
    r10 = t62;

    // 0x141b607b7: imul r10, r8
    r10 = t63;

    // 0x141b607bb: lea rax, [r11 + r15]
    rax = v4796;

    // 0x141b607c6: add rax, r10
    rax = t64;

    // 0x141b607d3: mov r12, qword ptr [rbp - 0x50]
    r12 = v3044;

    // 0x141b607d7: mov r13, r12
    r13 = v5330;

    // 0x141b607da: xor r13, r9
    r13 = t65;

    // 0x141b607dd: imul r13, r9
    r13 = t66;

    // 0x141b607e1: mov rcx, r13
    rcx = v5341;

    // 0x141b607e4: shr rcx, 0x3c
    rcx = t67;

    // 0x141b607e8: mov rdx, r13
    rdx = v5341;

    // 0x141b607eb: shr rdx, 0x20
    rdx = t68;

    // 0x141b607ef: shr rdx, cl
    rdx = t69;

    // 0x141b607fc: sub r8, rax
    r8 = t70;

    // 0x141b607ff: xor rdx, r13
    rdx = t71;

    // 0x141b60802: imul rdx, r9
    rdx = t72;

    // 0x141b60810: mov r9, r12
    r9 = v5330;

    // 0x141b60813: xor r9, rax
    r9 = t73;

    // 0x141b60816: imul r9, rax
    r9 = t74;

    // 0x141b6081a: mov rcx, r9
    rcx = v5402;

    // 0x141b6081d: shr rcx, 0x3c
    rcx = t75;

    // 0x141b60821: mov r13, r9
    r13 = v5402;

    // 0x141b60824: shr r13, 0x20
    r13 = t76;

    // 0x141b60828: shr r13, cl
    r13 = t77;

    // 0x141b6082b: xor r13, r9
    r13 = t78;

    // 0x141b6082e: imul r13, rax
    r13 = t79;

    // 0x141b60832: xor r13, rdx
    r13 = t80;

    // 0x141b6083f: xor rsi, r13
    rsi = t81;

    // 0x141b6084c: mov rax, r12
    rax = v5330;

    // 0x141b6084f: xor rax, r9
    rax = t82;

    // 0x141b60852: imul rax, r9
    rax = t83;

    // 0x141b60856: mov rcx, rax
    rcx = v5469;

    // 0x141b60859: shr rcx, 0x3c
    rcx = t84;

    // 0x141b6085d: mov r13, rax
    r13 = v5469;

    // 0x141b60860: shr r13, 0x20
    r13 = t85;

    // 0x141b60864: shr r13, cl
    r13 = t86;

    // 0x141b60867: xor r13, rax
    r13 = t87;

    // 0x141b6086a: imul r13, r9
    r13 = t88;

    // 0x141b6086e: xor r13, rdx
    r13 = t89;

    // 0x141b6087b: xor rax, r13
    rax = t90;

    // 0x141b60880: mov r9, r14
    r9 = v3573;

    // 0x141b6088d: imul r8, rcx
    r8 = v5372;

    // 0x141b60891: or rax, rsi
    rax = t91;

    // 0x141b60894: sete bl
    rbx = t92;

    // 0x141b60897: and bl, r9b
    rbx = t93;

    // 0x141b608a4: mov r13, r12
    r13 = v5330;

    // 0x141b608a7: xor r13, rsi
    r13 = t94;

    // 0x141b608aa: imul r13, rsi
    r13 = t95;

    // 0x141b608ae: mov rcx, r13
    rcx = v5580;

    // 0x141b608b1: shr rcx, 0x3c
    rcx = t96;

    // 0x141b608b5: mov r9, r13
    r9 = v5580;

    // 0x141b608b8: shr r9, 0x20
    r9 = t97;

    // 0x141b608bc: shr r9, cl
    r9 = t98;

    // 0x141b608bf: xor r9, r13
    r9 = t99;

    // 0x141b608c2: imul r9, rsi
    r9 = t100;

    // 0x141b608c6: xor r9, rdx
    r9 = t101;

    // 0x141b608d8: sete al
    rax = t102;

    // 0x141b608db: mov r14, rax
    r14 = v5644;

    // 0x141b608e8: xor r12, rsi
    r12 = t103;

    // 0x141b608eb: imul r12, rsi
    r12 = t104;

    // 0x141b608ef: mov rcx, r12
    rcx = v5657;

    // 0x141b608f2: shr rcx, 0x3c
    rcx = t105;

    // 0x141b608f6: mov r9, r12
    r9 = v5657;

    // 0x141b608f9: shr r9, 0x20
    r9 = t106;

    // 0x141b608fd: shr r9, cl
    r9 = t107;

    // 0x141b60900: movzx ecx, bl
    rcx = t108;

    // 0x141b60903: and r14d, ecx
    r14 = t109;

    // 0x141b60906: xor r9, r12
    r9 = t110;

    // 0x141b60909: imul r9, rsi
    r9 = t111;

    // 0x141b6090d: xor r9, rdx
    r9 = t112;

    // 0x141b60910: sub r9, rdi
    r9 = t113;

    // 0x141b60913: sub r9, r11
    r9 = t114;

    // 0x141b60916: sub r9, r15
    r9 = v5724;

    // 0x141b60919: sub r9, r10
    r9 = t115;

    // 0x141b6091c: sub r9, r8
    r9 = t116;

    // 0x141b60929: add rax, r9
    rax = t117;

    // 0x141b60934: add rdi, r10
    rdi = t118;

    // 0x141b60937: add rdi, r8
    rdi = t119;

    // 0x141b6093a: imul rax, r14
    rax = t120;

    // 0x141b6093e: mov r10, r14
    r10 = v5691;

    // 0x141b60941: add rdi, rax
    rdi = t121;

    // 0x141b6094e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3031;

    // 0x141b60952: mov rdx, rsi
    rdx = v5814;

    // 0x141b60955: and rdx, rcx
    rdx = t122;

    // 0x141b60958: add rdx, rdx
    rdx = t123;

    // 0x141b6095b: lea rax, [rsi + rcx]
    rax = t124;

    // 0x141b6095f: mov r8, rax
    r8 = v5833;

    // 0x141b60962: sub rax, rdx
    rax = t125;

    // 0x141b6096f: and r8, r11
    r8 = t126;

    // 0x141b60972: mov rdx, rsi
    rdx = v5814;

    // 0x141b60975: shr rdx, 0x2a
    rdx = t127;

    // 0x141b60979: shr rsi, 0x29
    rsi = t128;

    // 0x141b6097d: and esi, 0x100592
    rsi = t129;

    // 0x141b60983: and rax, r11
    rax = t130;

    // 0x141b6098b: seta bl
    rbx = t131;

    // 0x141b6098e: or ebx, esi
    rbx = t132;

    // 0x141b60993: adc edx, 0
    rdx = t133;

    // 0x141b60996: sub edx, ebx
    rdx = t134;

    // 0x141b60998: add edx, 0x802c9
    rdx = t135;

    // 0x141b6099e: shl rdx, 0x2a
    rdx = t136;

    // 0x141b609a2: mov r8, qword ptr [rbp - 0x108]
    r8 = v2805;

    // 0x141b609a9: sub rax, r8
    rax = t137;

    // 0x141b609ac: add rax, rdx
    rax = t138;

    // 0x141b609af: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3445;

    // 0x141b609c7: mov r14b, byte ptr [rbp - 2]
    r14 = t139;

    // 0x141b609d2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4768;

    // 0x141b609d9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5183;

    // 0x141b609dd: or r13d, ecx
    r13 = t140;

    // 0x141b609e0: imul rax, r13
    rax = t141;

    // 0x141b609e4: mov rcx, r8
    rcx = v5952;

    // 0x141b609e7: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3001;

    // 0x141b609ee: sub rbx, r8
    rbx = t142;

    // 0x141b609f1: sub rbx, rax
    rbx = t143;

    // 0x141b609f4: mov r12, qword ptr [rbp - 0x70]
    r12 = v5536;

    // 0x141b609f8: imul rbx, r12
    rbx = v6034;

    // 0x141b609fc: add rbx, rax
    rbx = t144;

    // 0x141b609ff: add rcx, rbx
    rcx = t145;

    // 0x141b60a02: neg rbx
    rbx = t146;

    // 0x141b60a05: mov rdx, r10
    rdx = v5802;

    // 0x141b60a0c: imul rbx, r10
    rbx = t147;

    // 0x141b60a10: add rbx, rcx
    rbx = t148;

    // 0x141b60a13: mov rax, qword ptr [rbp - 0x38]
    rax = v4764;

    // 0x141b60a1f: mov r8, qword ptr [rbp - 0x30]
    r8 = v3132;

    // 0x141b60a23: mov r10, r8
    r10 = v6116;

    // 0x141b60a34: add r8, rax
    r8 = v6127;

    // 0x141b60a37: mov r9, r8
    r9 = v6129;

    // 0x141b60a47: mov rax, qword ptr [rbp - 0xe0]
    rax = v3554;

    // 0x141b60a4e: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3575;

    // 0x141b60a55: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3881;

    // 0x141b60a6a: mov rax, qword ptr [rbp - 0x118]
    rax = v2962;

    // 0x141b60a71: sub rax, r10
    rax = t149;

    // 0x141b60a74: mov r11, rdx
    r11 = v6072;

    // 0x141b60a77: or r11, r12
    r11 = t150;

    // 0x141b60a7a: mov rdx, r12
    rdx = v6042;

    // 0x141b60a7d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5156;

    // 0x141b60a81: or rcx, qword ptr [rbp - 0x80]
    rcx = t151;

    // 0x141b60a8f: lea rcx, [r12 + rdi + 0x24fe3]
    rcx = t152;

    // 0x141b60a9b: mov r15, qword ptr [rbp - 0x110]
    r15 = v2673;

    // 0x141b60aa9: setne bl
    rbx = t153;

    // 0x141b60aac: or bl, r14b
    rbx = t153;

    // 0x141b60aaf: mov cl, byte ptr [rbp - 1]
    rcx = t154;

    // 0x141b60ab2: or r14b, cl
    r14 = t155;

    // 0x141b60ab9: mov r14, qword ptr [rbp - 0x28]
    r14 = v5047;

    // 0x141b60ac0: movzx r9d, bl
    r9 = t156;

    // 0x141b60ac4: and r9d, edi
    r9 = t157;

    // 0x141b60ac7: or r9, r11
    r9 = t158;

    // 0x141b60aca: imul r9, rax
    r9 = t159;

    // 0x141b60ace: add r9, r10
    r9 = t160;

    // 0x141b60ad5: mov r10, qword ptr [rbp - 0x88]
    r10 = v4366;

    // 0x141b60adc: or r10, rsi
    r10 = v5999;

    // 0x141b60adf: or r10, qword ptr [rbp - 0xa0]
    r10 = v6342;

    // 0x141b60ae6: or r10, qword ptr [rbp - 0x90]
    r10 = v6349;

    // 0x141b60aed: or r10, r11
    r10 = t161;

    // 0x141b60af0: mov rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x141b60af4: mov rdi, rax
    rdi = v6370;

    // 0x141b60af7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3014;

    // 0x141b60afe: sub rdi, r9
    rdi = t162;

    // 0x141b60b01: or r10, qword ptr [rbp - 0x20]
    r10 = t163;

    // 0x141b60b05: or r10, r14
    r10 = v6384;

    // 0x141b60b08: mov r11, r14
    r11 = v6289;

    // 0x141b60b0b: imul r10, rdi
    r10 = t164;

    // 0x141b60b0f: add r10, r9
    r10 = t165;

    // 0x141b60b19: or cl, byte ptr [rbp - 3]
    rcx = t154;

    // 0x141b60b1e: mov rax, qword ptr [rbp - 0x50]
    rax = v3044;

    // 0x141b60b22: sub rax, rdi
    rax = v6432;

    // 0x141b60b2d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5802;

    // 0x141b60b31: or r9, rcx
    r9 = v6451;

    // 0x141b60b34: imul r9, rax
    r9 = t166;

    // 0x141b60b38: add r9, rdi
    r9 = v6460;

    // 0x141b60b4b: mov rdi, r8
    rdi = v6483;

    // 0x141b60b83: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3057;

    // 0x141b60b8a: sub rdi, rsi
    rdi = t167;

    // 0x141b60b8d: add rdi, r10
    rdi = v6579;

    // 0x141b60b90: imul rdi, r13
    rdi = t168;

    // 0x141b60b94: mov rax, qword ptr [rbp - 0x30]
    rax = v3132;

    // 0x141b60b98: sub rax, rsi
    rax = t169;

    // 0x141b60b9b: sub rax, rdi
    rax = t170;

    // 0x141b60b9e: mov r14, rdx
    r14 = v6219;

    // 0x141b60ba1: imul rax, rdx
    rax = v6609;

    // 0x141b60ba5: add rax, rdi
    rax = t171;

    // 0x141b60ba8: add rsi, rax
    rsi = t172;

    // 0x141b60bab: neg rax
    rax = t173;

    // 0x141b60bae: imul rax, rcx
    rax = t174;

    // 0x141b60bb2: add rax, rsi
    rax = t175;

    // 0x141b60bca: add rdx, qword ptr [rbp - 0x128]
    rdx = t176;

    // 0x141b60bd1: mov r9, qword ptr [rbp - 0x60]
    r9 = v2792;

    // 0x141b60bd5: mov rsi, r9
    rsi = v6687;

    // 0x141b60bd8: sub rsi, rdx
    rsi = t177;

    // 0x141b60be5: add rdi, rsi
    rdi = t178;

    // 0x141b60be8: add rdi, qword ptr [rbp - 0xb0]
    rdi = t179;

    // 0x141b60bef: add rsi, qword ptr [rbp - 0x98]
    rsi = t180;

    // 0x141b60bf6: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4574;

    // 0x141b60bfd: imul rdi, r10
    rdi = v6709;

    // 0x141b60c01: sub rsi, rdi
    rsi = t181;

    // 0x141b60c0e: add r8, rsi
    r8 = t182;

    // 0x141b60c11: add rdi, rdx
    rdi = t183;

    // 0x141b60c1e: add rdx, rdi
    rdx = t184;

    // 0x141b60c25: add rdx, r8
    rdx = v6759;

    // 0x141b60c40: mov rdi, r9
    rdi = v6687;

    // 0x141b60c43: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3018;

    // 0x141b60c57: mov rax, qword ptr [rbp - 0xc0]
    rax = v4259;

    // 0x141b60c62: add rsi, rdx
    rsi = v6814;

    // 0x141b60c88: add r12, rsi
    r12 = v6230;

    // 0x141b60c8b: imul r12, r10
    r12 = v6859;

    // 0x141b60ca0: imul rdi, qword ptr [rbp - 0x40]
    rdi = v6881;

    // 0x141b60cb9: sub rsi, r8
    rsi = v6887;

    // 0x141b60cc9: imul r10, qword ptr [rbp - 0x20]
    r10 = t185;

    // 0x141b60cce: sub rsi, r10
    rsi = t186;

    // 0x141b60cdb: add r11, rsi
    r11 = t187;

    // 0x141b60cde: imul r11, r14
    r11 = v6941;

    // 0x141b60ce2: sub rsi, r11
    rsi = t188;

    // 0x141b60ce5: add rsi, r9
    rsi = t189;

    // 0x141b60ce8: imul rsi, rcx
    rsi = t190;

    // 0x141b60cec: add rdx, rbx
    rdx = v6802;

    // 0x141b60cf5: add rdx, r8
    rdx = v6989;

    // 0x141b60cf8: add rdx, r10
    rdx = t191;

    // 0x141b60cfb: add rdx, r11
    rdx = t192;

    // 0x141b60cfe: add rdx, rsi
    rdx = t193;

    // 0x141b60d0b: add rcx, rdx
    rcx = t194;

    // 0x141b60d0e: add rcx, qword ptr [rbp - 0x10]
    rcx = t195;

    // 0x141b60d12: mov r12, r15
    r12 = v6245;

    // 0x141b60d1c: pop rbp
    rbp = v2057;

    // 0x14042a541: mov rsp, r12
    rsp = v7047;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6089;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6321;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6404;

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
    rdi = v6464;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6651;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v7075;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v7131;

    // 0x14000b692: imul r9, r8
    r9 = t196;

    // 0x14000b696: mov r10, r9
    r10 = v7191;

    // 0x14000b699: shr r10, 0x20
    r10 = t197;

    // 0x14000b69d: mov rcx, r9
    rcx = v7191;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t198;

    // 0x14000b6a4: shr r10, cl
    r10 = t199;

    // 0x14000b6a7: xor r10, r9
    r10 = t200;

    // 0x14000b6aa: imul r10, r8
    r10 = t201;

    // 0x14000b6ae: xor r10, rdx
    r10 = t202;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t203;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t204;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t205;

    // 0x14000b6d8: xor rcx, rax
    rcx = t206;

    // 0x14000b6e5: imul rax, r10
    rax = t207;

    // 0x14000b6f0: sub rdx, rax
    rdx = t208;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee77 = t216;
    *(uint8_t*)0x7fff001fee76 = t217;
    *(uint8_t*)0x7fff001fee75 = t218;
    *(uint8_t*)0x7fff001fee74 = t219;
    *(uint8_t*)0x7fff001fee73 = t220;
    *(uint8_t*)0x7fff001fee72 = t221;
    *(uint8_t*)0x7fff001fee71 = t222;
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
    *(uint8_t*)0x7fff001fee97 = t223;
    *(uint8_t*)0x7fff001fee96 = t224;
    *(uint8_t*)0x7fff001fee95 = t225;
    *(uint8_t*)0x7fff001fee94 = t226;
    *(uint8_t*)0x7fff001fee93 = t227;
    *(uint8_t*)0x7fff001fee92 = t228;
    *(uint8_t*)0x7fff001fee91 = t229;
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
    *(uint8_t*)0x7fff001feecf = t230;
    *(uint8_t*)0x7fff001feece = t231;
    *(uint8_t*)0x7fff001feecd = t232;
    *(uint8_t*)0x7fff001feecc = t233;
    *(uint8_t*)0x7fff001feecb = t234;
    *(uint8_t*)0x7fff001feeca = t235;
    *(uint8_t*)0x7fff001feec9 = t236;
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
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t258;
    *(uint8_t*)0x7fff001fef46 = t259;
    *(uint8_t*)0x7fff001fef45 = t260;
    *(uint8_t*)0x7fff001fef44 = t261;
    *(uint8_t*)0x7fff001fef43 = t262;
    *(uint8_t*)0x7fff001fef42 = t263;
    *(uint8_t*)0x7fff001fef41 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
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
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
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

    // 0x1404664ba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142664fee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142664fff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b5ff7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b5ff89: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xd7;
    *(uint8_t*)0x7fff001fedd6 = 0xd7;
    *(uint8_t*)0x7fff001fedd5 = 0x26;
    *(uint8_t*)0x7fff001fedd4 = 0xd8;
    *(uint8_t*)0x7fff001fedd3 = 0xfc;
    *(uint8_t*)0x7fff001fedd2 = 0xf4;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141b5ff92: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t293;
    *(uint8_t*)0x7fff001fed2e = t294;
    *(uint8_t*)0x7fff001fed2d = t295;
    *(uint8_t*)0x7fff001fed2c = t296;
    *(uint8_t*)0x7fff001fed2b = t297;
    *(uint8_t*)0x7fff001fed2a = t298;
    *(uint8_t*)0x7fff001fed29 = t299;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x141b5ffa1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141b5ffad: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t300;
    *(uint8_t*)0x7fff001fed0e = t301;
    *(uint8_t*)0x7fff001fed0d = t302;
    *(uint8_t*)0x7fff001fed0c = t303;
    *(uint8_t*)0x7fff001fed0b = t304;
    *(uint8_t*)0x7fff001fed0a = t305;
    *(uint8_t*)0x7fff001fed09 = t306;
    *(uint64_t*)0x7fff001fed08 = v2831;

    // 0x141b5ffc6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5f9423dea448ebc5;

    // 0x141b5ffc9: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141b5ffda: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5f9423dea448ebc6;

    // 0x141b5fff9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x140be1d0a81320a1;

    // 0x141b5fffc: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141b6000d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x140be1d0a81320a2;

    // 0x141b60014: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2924;

    // 0x141b60030: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t307;
    *(uint8_t*)0x7fff001fed1e = t308;
    *(uint8_t*)0x7fff001fed1d = t309;
    *(uint8_t*)0x7fff001fed1c = t310;
    *(uint8_t*)0x7fff001fed1b = t311;
    *(uint8_t*)0x7fff001fed1a = t312;
    *(uint8_t*)0x7fff001fed19 = t313;
    *(uint64_t*)0x7fff001fed18 = v2962;

    // 0x141b60059: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t314;
    *(uint8_t*)0x7fff001fed36 = t315;
    *(uint8_t*)0x7fff001fed35 = t316;
    *(uint8_t*)0x7fff001fed34 = t317;
    *(uint8_t*)0x7fff001fed33 = t318;
    *(uint8_t*)0x7fff001fed32 = t319;
    *(uint8_t*)0x7fff001fed31 = t320;
    *(uint64_t*)0x7fff001fed30 = v3001;

    // 0x141b60078: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3018;

    // 0x141b60084: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
    *(uint64_t*)0x7fff001fee20 = v3031;

    // 0x141b60090: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t328;
    *(uint8_t*)0x7fff001fede6 = t329;
    *(uint8_t*)0x7fff001fede5 = t330;
    *(uint8_t*)0x7fff001fede4 = t331;
    *(uint8_t*)0x7fff001fede3 = t332;
    *(uint8_t*)0x7fff001fede2 = t333;
    *(uint8_t*)0x7fff001fede1 = t334;
    *(uint64_t*)0x7fff001fede0 = v3044;

    // 0x141b6009c: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v3057;

    // 0x141b600a3: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141b60144: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3132;

    // 0x141b60170: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x8;
    *(uint8_t*)0x7fff001fed46 = 0x62;
    *(uint8_t*)0x7fff001fed45 = 0xf0;
    *(uint8_t*)0x7fff001fed44 = 0xba;
    *(uint8_t*)0x7fff001fed43 = 0x6;
    *(uint8_t*)0x7fff001fed42 = 0xc4;
    *(uint8_t*)0x7fff001fed41 = 0xab;
    *(uint64_t*)0x7fff001fed40 = v3292;

    // 0x141b6018e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xb3;
    *(uint8_t*)0x7fff001fed4e = 0xa8;
    *(uint8_t*)0x7fff001fed4d = 0x1;
    *(uint8_t*)0x7fff001fed4c = 0x5;
    *(uint8_t*)0x7fff001fed4b = 0x9;
    *(uint8_t*)0x7fff001fed4a = 0x63;
    *(uint8_t*)0x7fff001fed49 = 0x36;
    *(uint64_t*)0x7fff001fed48 = v3332;

    // 0x141b60195: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t342;
    *(uint8_t*)0x7fff001fed3e = t343;
    *(uint8_t*)0x7fff001fed3d = t344;
    *(uint8_t*)0x7fff001fed3c = t345;
    *(uint8_t*)0x7fff001fed3b = t346;
    *(uint8_t*)0x7fff001fed3a = t347;
    *(uint8_t*)0x7fff001fed39 = t348;
    *(uint64_t*)0x7fff001fed38 = v3014;

    // 0x141b601e5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x67;
    *(uint8_t*)0x7fff001fed6e = 0x8;
    *(uint8_t*)0x7fff001fed6d = 0x2b;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc1;
    *(uint8_t*)0x7fff001fed6a = 0xc3;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint64_t*)0x7fff001fed68 = v3445;

    // 0x141b601f7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3467;

    // 0x141b60239: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t349;
    *(uint8_t*)0x7fff001fed56 = t350;
    *(uint8_t*)0x7fff001fed55 = t351;
    *(uint8_t*)0x7fff001fed54 = t352;
    *(uint8_t*)0x7fff001fed53 = t353;
    *(uint8_t*)0x7fff001fed52 = t354;
    *(uint8_t*)0x7fff001fed51 = t355;
    *(uint64_t*)0x7fff001fed50 = v3554;

    // 0x141b60248: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t356;
    *(uint8_t*)0x7fff001fed5e = t357;
    *(uint8_t*)0x7fff001fed5d = t358;
    *(uint8_t*)0x7fff001fed5c = t359;
    *(uint8_t*)0x7fff001fed5b = t360;
    *(uint8_t*)0x7fff001fed5a = t361;
    *(uint8_t*)0x7fff001fed59 = t362;
    *(uint64_t*)0x7fff001fed58 = v3575;

    // 0x141b60269: cmp ecx, 0xde527d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b60293: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b602a2: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b60344: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3881;

    // 0x141b603fc: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xbd;
    *(uint8_t*)0x7fff001fed66 = 0xa7;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x3a;
    *(uint8_t*)0x7fff001fed62 = 0xb;
    *(uint8_t*)0x7fff001fed61 = 0x7;
    *(uint64_t*)0x7fff001fed60 = v4098;

    // 0x141b60451: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9835d5748b3b6a76;

    // 0x141b60482: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4259;

    // 0x141b604d5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4366;

    // 0x141b6051d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4453;

    // 0x141b60567: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b6056e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4557;

    // 0x141b60582: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4574;

    // 0x141b605b8: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x50;
    *(uint8_t*)0x7fff001fed86 = 0xd2;
    *(uint8_t*)0x7fff001fed85 = 0x21;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0x86;
    *(uint8_t*)0x7fff001fed82 = 0xa3;
    *(uint8_t*)0x7fff001fed81 = 0xf2;
    *(uint64_t*)0x7fff001fed80 = v4645;

    // 0x141b60609: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x1a;
    *(uint8_t*)0x7fff001fed9e = 0xa9;
    *(uint8_t*)0x7fff001fed9d = 0xc3;
    *(uint8_t*)0x7fff001fed9c = 0x43;
    *(uint8_t*)0x7fff001fed9b = 0x27;
    *(uint8_t*)0x7fff001fed9a = 0x59;
    *(uint8_t*)0x7fff001fed99 = 0xa0;
    *(uint64_t*)0x7fff001fed98 = v4746;

    // 0x141b60619: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4768;

    // 0x141b606f8: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xc5;
    *(uint8_t*)0x7fff001fedfe = 0x33;
    *(uint8_t*)0x7fff001fedfd = 0x80;
    *(uint8_t*)0x7fff001fedfc = 0x84;
    *(uint8_t*)0x7fff001fedfb = 0xfb;
    *(uint8_t*)0x7fff001fedfa = 0x5f;
    *(uint8_t*)0x7fff001fedf9 = 0x92;
    *(uint64_t*)0x7fff001fedf8 = v4764;

    // 0x141b606fe: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xb6;

    // 0x141b60708: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5047;

    // 0x141b60713: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t363;
    *(uint8_t*)0x7fff001fedb6 = t364;
    *(uint8_t*)0x7fff001fedb5 = t365;
    *(uint8_t*)0x7fff001fedb4 = t366;
    *(uint8_t*)0x7fff001fedb3 = t367;
    *(uint8_t*)0x7fff001fedb2 = t368;
    *(uint8_t*)0x7fff001fedb1 = t369;
    *(uint64_t*)0x7fff001fedb0 = v5069;

    // 0x141b60759: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t370;
    *(uint8_t*)0x7fff001fedbe = t371;
    *(uint8_t*)0x7fff001fedbd = t372;
    *(uint8_t*)0x7fff001fedbc = t373;
    *(uint8_t*)0x7fff001fedbb = t374;
    *(uint8_t*)0x7fff001fedba = t375;
    *(uint8_t*)0x7fff001fedb9 = t376;
    *(uint64_t*)0x7fff001fedb8 = v5156;

    // 0x141b60765: movzx eax, r13b
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x141b60769: and ecx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x141b6076e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t380;
    *(uint8_t*)0x7fff001fee16 = t381;
    *(uint8_t*)0x7fff001fee15 = t382;
    *(uint8_t*)0x7fff001fee14 = t383;
    *(uint8_t*)0x7fff001fee13 = t384;
    *(uint8_t*)0x7fff001fee12 = t385;
    *(uint8_t*)0x7fff001fee11 = t386;
    *(uint64_t*)0x7fff001fee10 = v5183;

    // 0x141b607bf: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xcd;
    *(uint8_t*)0x7fff001fedce = 0x4f;
    *(uint8_t*)0x7fff001fedcd = 0x52;
    *(uint8_t*)0x7fff001fedcc = 0x91;
    *(uint8_t*)0x7fff001fedcb = 0x1d;
    *(uint8_t*)0x7fff001fedca = 0x1e;
    *(uint8_t*)0x7fff001fedc9 = 0x38;
    *(uint64_t*)0x7fff001fedc8 = v5299;

    // 0x141b60889: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5536;

    // 0x141b608d5: cmp r9, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x141b60900: movzx ecx, bl
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x141b60903: and r14d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x141b6097d: and esi, 0x100592
    *(bytes<0>*)<sym> = t391;

    // 0x141b60988: cmp rax, r8
    *(bytes<0>*)<sym> = t392;

    // 0x141b6098e: or ebx, esi
    *(bytes<0>*)<sym> = t393;

    // 0x141b60990: cmp r8, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x141b60993: adc edx, 0
    *(bytes<0>*)<sym> = t395;

    // 0x141b60996: sub edx, ebx
    *(bytes<0>*)<sym> = t396;

    // 0x141b60998: add edx, 0x802c9
    *(bytes<0>*)<sym> = t397;

    // 0x141b609dd: or r13d, ecx
    *(bytes<0>*)<sym> = t398;

    // 0x141b60a08: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t399;
    *(uint8_t*)0x7fff001fee1e = t400;
    *(uint8_t*)0x7fff001fee1d = t401;
    *(uint8_t*)0x7fff001fee1c = t402;
    *(uint8_t*)0x7fff001fee1b = t403;
    *(uint8_t*)0x7fff001fee1a = t404;
    *(uint8_t*)0x7fff001fee19 = t405;
    *(uint64_t*)0x7fff001fee18 = v5802;

    // 0x141b60a3d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b60a5c: mov qword ptr [r11 + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v6166;

    // 0x141b60a97: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
    *(uint64_t*)0x7fff001fee20 = v6232;

    // 0x141b60aa2: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t406;
    *(uint8_t*)0x7fff001fee46 = t407;
    *(uint8_t*)0x7fff001fee45 = t408;
    *(uint8_t*)0x7fff001fee44 = t409;
    *(uint8_t*)0x7fff001fee43 = t410;
    *(uint8_t*)0x7fff001fee42 = t411;
    *(uint8_t*)0x7fff001fee41 = t412;
    *(uint64_t*)0x7fff001fee40 = v6232;

    // 0x141b60aa5: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
    *(uint64_t*)0x7fff001fee48 = v6089;

    // 0x141b60ac0: movzx r9d, bl
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x141b60ac4: and r9d, edi
    *(bytes<0>*)<sym> = t422;

    // 0x141b60ad1: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
    *(uint64_t*)0x7fff001fee70 = v6321;

    // 0x141b60b12: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v6404;

    // 0x141b60b3b: mov qword ptr [r15 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
    *(uint64_t*)0x7fff001fef98 = v6464;

    // 0x141b60b64: cmp r8, r9
    *(bytes<0>*)<sym> = 0xf821ad83;

    // 0x141b60b6b: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf821bfff;

    // 0x141b60bb5: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
    *(uint64_t*)0x7fff001fefb0 = v6651;

    // 0x141b60c28: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t451;
    *(uint8_t*)0x7fff001fefde = t452;
    *(uint8_t*)0x7fff001fefdd = t453;
    *(uint8_t*)0x7fff001fefdc = t454;
    *(uint8_t*)0x7fff001fefdb = t455;
    *(uint8_t*)0x7fff001fefda = t456;
    *(uint8_t*)0x7fff001fefd9 = t457;
    *(uint64_t*)0x7fff001fefd8 = v6771;

    // 0x141b60c65: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0x37;
    *(uint64_t*)0x7fff001fefe0 = v6828;

    // 0x14042a544: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14042a549;

    // 0x14042a551: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14042a555;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t458;
    *(uint8_t*)0x7fff001feff6 = t459;
    *(uint8_t*)0x7fff001feff5 = t460;
    *(uint8_t*)0x7fff001feff4 = t461;
    *(uint8_t*)0x7fff001feff3 = t462;
    *(uint8_t*)0x7fff001feff2 = t463;
    *(uint8_t*)0x7fff001feff1 = t464;
    *(uint64_t*)0x7fff001feff0 = v7095;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t465;
    *(uint8_t*)0x7fff001fefee = t466;
    *(uint8_t*)0x7fff001fefed = t467;
    *(uint8_t*)0x7fff001fefec = t468;
    *(uint8_t*)0x7fff001fefeb = t469;
    *(uint8_t*)0x7fff001fefea = t470;
    *(uint8_t*)0x7fff001fefe9 = t471;
    *(uint64_t*)0x7fff001fefe8 = v7125;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xc255d0635949f668: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xc255d0635949f66a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xc255d0635949f66c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xc255d0635949f66e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xc255d0635949f670: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xc255d0635949f672: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xc255d0635949f674: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xc255d0635949f676: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xc255d0635949f678: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xc255d0635949f67a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xc255d0635949f67c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xc255d0635949f67e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xc255d0635949f680: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xc255d0635949f682: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xc255d0635949f684: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xc255d0635949f686: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xc255d0635949f688: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xc255d0635949f68a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xc255d0635949f68c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xc255d0635949f68e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xc255d0635949f690: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xc255d0635949f692: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xc255d0635949f694: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xc255d0635949f696: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xc255d0635949f698: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xc255d0635949f69a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xc255d0635949f69c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xc255d0635949f69e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xc255d0635949f6a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xc255d0635949f6a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xc255d0635949f6a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xc255d0635949f6a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xc255d0635949f6a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0xc255d0635949f6aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xc255d0635949f6ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xc255d0635949f6ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xc255d0635949f6b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xc255d0635949f6b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xc255d0635949f6b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xc255d0635949f6b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xc255d0635949f6b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xc255d0635949f6ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xc255d0635949f6bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;
```
