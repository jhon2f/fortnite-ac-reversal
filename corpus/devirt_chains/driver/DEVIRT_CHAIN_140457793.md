# Devirtualized pseudocode — chain driver_140457793

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140457793` |
| seed | `0xc34c403912c00e81` |
| insns_emulated | `3673` |
| expected_insns | `1004` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3921e7ef7c9a5e2c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 937 |
| raw mem_writes | 6383 |
| stmts after lifting | 2190 |
| constant-only writes before fold | 1171 |
| constant-only writes after fold  | 1171 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 563 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x3921e7ef7c9a49ce
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3921e7ef7c9a5e2e
```

## CSE common sub-expressions

```
    t1 = (v2889 - v2870)
    t2 = (v3263 - v3011)
    t3 = (v3286 + v3278)
    t4 = (v3288 - v3256)
    t5 = (v3278 + v2891)
    t6 = (v3488 - v3256)
    t7 = (v3496 - v3471)
    t8 = (v3256 + v3265)
    t9 = (v3512 + v3471)
   t10 = (v3520 + v3530)
   t11 = (v5008 ^ v5004)
   t12 = (v5010 * v5004)
   t13 = (v5021 >> 0x3c)
   t14 = (v5030 >> 0x20)
   t15 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t16 = (v5048 ^ v5046)
   t17 = (v5052 * v5046)
   t18 = (v5063 >> 0x3c)
   t19 = (v5072 >> 0x20)
   t20 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
   t21 = (v5039 ^ v5017)
   t22 = (v5088 * v5004)
   t23 = (v5081 ^ v5059)
   t24 = (v5099 * v5046)
   t25 = (v5095 ^ v5106)
   t26 = (v5117 ^ v5110)
   t27 = (v5141 ^ v5139)
   t28 = (v5143 * v5139)
   t29 = (v5154 >> 0x3c)
   t30 = (v5163 >> 0x20)
   t31 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
   t32 = (v5172 ^ v5150)
   t33 = (v5179 * v5139)
   t34 = (v5186 ^ v5106)
   t35 = (v5197 ^ v5190)
   t36 = (v5253 | v5126)
   t37 = concat(0x0, ((v5260 == 1) ? 0x1 : 0x0))
   t38 = (v5266 ^ v5264)
   t39 = (v5268 * v5264)
   t40 = (v5279 >> 0x3c)
   t41 = (v5288 >> 0x20)
   t42 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
   t43 = (v5297 ^ v5275)
   t44 = (v5304 * v5264)
   t45 = (v5311 ^ v5106)
   t46 = (v5322 ^ v5315)
   t47 = concat(0x0, ((v5336 == 1) ? 0x1 : 0x0))
   t48 = (v5355 ^ v5353)
   t49 = (v5357 * v5353)
   t50 = (v5368 >> 0x3c)
   t51 = (v5377 >> 0x20)
   t52 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
   t53 = zext<?>(v5393)
   t54 = (v5386 ^ v5364)
   t55 = (v5412 * v5353)
   t56 = (v5419 ^ v5106)
   t57 = (v5430 + v5423)
   t58 = (v5444 ^ v5440)
   t59 = (v5446 * v5440)
   t60 = (v5457 >> 0x3c)
   t61 = (v5466 >> 0x20)
   t62 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
   t63 = (v5475 ^ v5453)
   t64 = (v5491 ^ v5489)
   t65 = (v5493 * v5489)
   t66 = (v5504 >> 0x3c)
   t67 = (v5513 >> 0x20)
   t68 = (v5515 >> (zext<64>(extract<7:0>(v5506)) & 0x3f))
   t69 = (v5482 * v5440)
   t70 = (v5522 ^ v5500)
   t71 = (v5533 * v5489)
   t72 = (v5529 ^ v5540)
   t73 = (v5553 ^ v5551)
   t74 = (v5555 * v5551)
   t75 = (v5566 >> 0x3c)
   t76 = (v5575 >> 0x20)
   t77 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t78 = (v5591 ^ v5544)
   t79 = (v5584 ^ v5562)
   t80 = (v5600 * v5551)
   t81 = (v5607 ^ v5540)
   t82 = (v5618 ^ v5611)
   t83 = (v5432 + v5629)
   t84 = (v5633 * v5394)
   t85 = (v5629 - v5641)
   t86 = (v5686 + v5678)
   t87 = (v5620 | v5593)
   t88 = concat(extract<63:8>(v5700), ((v5705 == 1) ? 0x1 : 0x0))
   t89 = (v5711 ^ v5709)
   t90 = (v5713 * v5709)
   t91 = (v5724 >> 0x3c)
   t92 = (v5733 >> 0x20)
   t93 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
   t94 = (v5742 ^ v5720)
   t95 = (v5749 * v5709)
   t96 = concat(0x0, (0x1 & ((v5705 == 1) ? 0x1 : 0x0)))
   t97 = (v5756 ^ v5540)
   t98 = concat(0x0, ((v5791 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5798)
  t100 = (v5803 ^ v5801)
  t101 = (v5805 * v5801)
  t102 = (v5816 >> 0x3c)
  t103 = (v5825 >> 0x20)
  t104 = (v5827 >> (zext<64>(extract<7:0>(v5818)) & 0x3f))
  t105 = zext<?>(v5841)
  t106 = (v5834 ^ v5812)
  t107 = (v5860 * v5801)
  t108 = (v5867 ^ v5540)
  t109 = (v5871 + v5678)
  t110 = (v5878 - v5696)
  t111 = (v5894 + v5886)
  t112 = (v5896 * v5842)
  t113 = (v5696 + v5904)
  t114 = (v5910 - v5908)
  t115 = (v5924 ^ v5920)
  t116 = (v5926 * v5920)
  t117 = (v5937 >> 0x3c)
  t118 = (v5946 >> 0x20)
  t119 = (v5948 >> (zext<64>(extract<7:0>(v5939)) & 0x3f))
  t120 = (v5962 + v5912)
  t121 = (v5955 ^ v5933)
  t122 = (v5972 * v5920)
  t123 = (v5985 ^ v5983)
  t124 = (v5987 * v5983)
  t125 = (v5998 >> 0x3c)
  t126 = (v6007 >> 0x20)
  t127 = (v6009 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
  t128 = (v6016 ^ v5994)
  t129 = (v6023 * v5983)
  t130 = (v5979 ^ v6030)
  t131 = (v6043 ^ v6041)
  t132 = (v6045 * v6041)
  t133 = (v6056 >> 0x3c)
  t134 = (v6065 >> 0x20)
  t135 = (v6067 >> (zext<64>(extract<7:0>(v6058)) & 0x3f))
  t136 = (v6081 ^ v6034)
  t137 = (v6074 ^ v6052)
  t138 = (v6090 * v6041)
  t139 = (v6097 ^ v6030)
  t140 = (v6108 ^ v6101)
  t141 = (v6110 | v6083)
  t142 = concat(extract<63:8>(v6134), ((v6139 == 1) ? 0x1 : 0x0))
  t143 = (v6145 ^ v6143)
  t144 = (v6147 * v6143)
  t145 = (v6158 >> 0x3c)
  t146 = (v6167 >> 0x20)
  t147 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
  t148 = concat(extract<63:8>(v6134), 0x0)
  t149 = (v6176 ^ v6154)
  t150 = (v6190 * v6143)
  t151 = (v6197 ^ v6030)
  t152 = concat(0x0, ((v6223 == 1) ? 0x1 : 0x0))
  t153 = (v5922 ^ v6236)
  t154 = (v6238 * v6236)
  t155 = (v6249 >> 0x3c)
  t156 = (v6258 >> 0x20)
  t157 = (v6260 >> (zext<64>(extract<7:0>(v6251)) & 0x3f))
  t158 = (v6267 ^ v6245)
  t159 = (v6274 * v6236)
  t160 = (v6281 ^ v6030)
  t161 = (v6285 + v5678)
  t162 = (v6292 - v5696)
  t163 = (v6300 - v5904)
  t164 = (v6324 + v6316)
  t165 = (v6336 + v5641)
  t166 = (v6344 + v5908)
  t167 = (v6370 + v6368)
  t168 = (v6497 & 0xffffffffffffff00)
  t169 = (v6506 | v6499)
  t170 = (v6515 * v6508)
  t171 = (v6561 * v6508)
  t172 = (v6598 | v6605)
  t173 = (v6605 | v6589)
  t174 = (v6682 * v6638)
  t175 = (v6517 + v6690)
  t176 = (v6563 - v6690)
  t177 = (v6710 + v6702)
  t178 = (v6702 + v6495)
  t179 = (v6712 * v6621)
  t180 = (v6694 + v6728)
  t181 = (v6720 - v6728)
  t182 = (v6760 | v5119)
  t183 = (v6769 - v6771)
  t184 = (v6762 | v5199)
  t185 = concat(0x0, ((v6793 == 0) ? 0x1 : 0x0))
  t186 = zext<?>(v6797)
  t187 = (v6798 | v6607)
  t188 = (v6773 * v6805)
  t189 = (v6812 + v6771)
  t190 = (v6607 | v6636)
  t191 = (v6849 * v6842)
  t192 = (v6855 + v6851)
  t193 = (v6857 * v2844)
  t194 = zext<?>(v6873)
  t195 = zext<?>(v6881)
  t196 = zext<?>(v6894)
  t197 = zext<?>(v6899)
  t198 = zext<?>(v6907)
  t199 = (v6933 >> 0x1e)
  t200 = zext<?>(v6942)
  t201 = zext<?>(v6945)
  t202 = zext<?>(v6953)
  t203 = zext<?>(v6956)
  t204 = concat(0x0, (((~(v6990) & ~(v6994)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7016)
  t206 = (v7017 << 0x1e)
  t207 = zext<?>(v7043)
  t208 = zext<?>(v7051)
  t209 = (v6871 >> 0x3c)
  t210 = concat(0x0, extract<7:0>(v7066))
  t211 = concat(extract<63:8>(v6946), 0x0)
  t212 = concat(extract<63:8>(v7044), (((~(v7125) & ~(v7129)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v7139)
  t214 = zext<?>(v7148)
  t215 = concat(0x3a68b2b0e59e3b, ((v7162 == 1) ? 0x1 : 0x0))
  t216 = concat(0x0, ((((~(v6990) & ~(v6994)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)))
  t217 = concat(0x0, (((((~(v6990) & ~(v6994)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)) | (((~(v7125) & ~(v7129)) == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, ((((((~(v6990) & ~(v6994)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)) | (((~(v7125) & ~(v7129)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7066)))
  t219 = concat(0x0, (extract<7:0>(v7066) - ((((((~(v6990) & ~(v6994)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)) | (((~(v7125) & ~(v7129)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7066))))
  t220 = zext<?>(v7213)
  t221 = (v7214 << 0x3c)
  t222 = (v7034 & v7223)
  t223 = (v7225 | v7216)
  t224 = (v7239 - v7232)
  t225 = (v7241 * v6805)
  t226 = (v7249 + v7232)
  t227 = concat(extract<63:8>(v7426), 0x1)
  t228 = (v7547 * v7555)
  t229 = -(v7561)
  t230 = (v7614 * v6805)
  t231 = (v7647 - v7645)
  t232 = (v7682 * v6805)
  t233 = (v7760 * v5394)
  t234 = (v7754 - v7768)
  t235 = (v7780 + v7772)
  t236 = (v7782 * v7555)
  t237 = (v7772 - v7790)
  t238 = (v7804 + v7802)
  t239 = (v7818 + v7768)
  t240 = (v7826 + v7790)
  t241 = (v7850 + v7842)
  t242 = (v7852 + v7402)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v2818)
  t328 = extract<55:48>(v2818)
  t329 = extract<47:40>(v2818)
  t330 = extract<39:32>(v2818)
  t331 = extract<31:24>(v2818)
  t332 = extract<23:16>(v2818)
  t333 = extract<15:8>(v2818)
  t334 = extract<63:56>(v2831)
  t335 = extract<55:48>(v2831)
  t336 = extract<47:40>(v2831)
  t337 = extract<39:32>(v2831)
  t338 = extract<31:24>(v2831)
  t339 = extract<23:16>(v2831)
  t340 = extract<15:8>(v2831)
  t341 = extract<63:56>(v2857)
  t342 = extract<55:48>(v2857)
  t343 = extract<47:40>(v2857)
  t344 = extract<39:32>(v2857)
  t345 = extract<31:24>(v2857)
  t346 = extract<23:16>(v2857)
  t347 = extract<15:8>(v2857)
  t348 = extract<63:56>(v2870)
  t349 = extract<55:48>(v2870)
  t350 = extract<47:40>(v2870)
  t351 = extract<39:32>(v2870)
  t352 = extract<31:24>(v2870)
  t353 = extract<23:16>(v2870)
  t354 = extract<15:8>(v2870)
  t355 = extract<63:56>(v2972)
  t356 = extract<55:48>(v2972)
  t357 = extract<47:40>(v2972)
  t358 = extract<39:32>(v2972)
  t359 = extract<31:24>(v2972)
  t360 = extract<23:16>(v2972)
  t361 = extract<15:8>(v2972)
  t362 = extract<63:56>(v2998)
  t363 = extract<55:48>(v2998)
  t364 = extract<47:40>(v2998)
  t365 = extract<39:32>(v2998)
  t366 = extract<31:24>(v2998)
  t367 = extract<23:16>(v2998)
  t368 = extract<15:8>(v2998)
  t369 = extract<63:56>(v3013)
  t370 = extract<55:48>(v3013)
  t371 = extract<47:40>(v3013)
  t372 = extract<39:32>(v3013)
  t373 = extract<31:24>(v3013)
  t374 = extract<23:16>(v3013)
  t375 = extract<15:8>(v3013)
  t376 = extract<63:56>(v3026)
  t377 = extract<55:48>(v3026)
  t378 = extract<47:40>(v3026)
  t379 = extract<39:32>(v3026)
  t380 = extract<31:24>(v3026)
  t381 = extract<23:16>(v3026)
  t382 = extract<15:8>(v3026)
  t383 = extract<63:56>(v3039)
  t384 = extract<55:48>(v3039)
  t385 = extract<47:40>(v3039)
  t386 = extract<39:32>(v3039)
  t387 = extract<31:24>(v3039)
  t388 = extract<23:16>(v3039)
  t389 = extract<15:8>(v3039)
  t390 = extract<63:56>(v3011)
  t391 = extract<55:48>(v3011)
  t392 = extract<47:40>(v3011)
  t393 = extract<39:32>(v3011)
  t394 = extract<31:24>(v3011)
  t395 = extract<23:16>(v3011)
  t396 = extract<15:8>(v3011)
  t397 = extract<63:56>(v5119)
  t398 = extract<55:48>(v5119)
  t399 = extract<47:40>(v5119)
  t400 = extract<39:32>(v5119)
  t401 = extract<31:24>(v5119)
  t402 = extract<23:16>(v5119)
  t403 = extract<15:8>(v5119)
  t404 = extract<63:56>(v5199)
  t405 = extract<55:48>(v5199)
  t406 = extract<47:40>(v5199)
  t407 = extract<39:32>(v5199)
  t408 = extract<31:24>(v5199)
  t409 = extract<23:16>(v5199)
  t410 = extract<15:8>(v5199)
  t411 = extract<63:56>(v5331)
  t412 = extract<55:48>(v5331)
  t413 = extract<47:40>(v5331)
  t414 = extract<39:32>(v5331)
  t415 = extract<31:24>(v5331)
  t416 = extract<23:16>(v5331)
  t417 = extract<15:8>(v5331)
  t418 = (extract<31:0>(v5351) & extract<31:0>(v5262))
  t419 = extract<63:56>(v5394)
  t420 = extract<55:48>(v5394)
  t421 = extract<47:40>(v5394)
  t422 = extract<39:32>(v5394)
  t423 = extract<31:24>(v5393)
  t424 = extract<23:16>(v5393)
  t425 = extract<15:8>(v5393)
  t426 = extract<63:56>(v5641)
  t427 = extract<55:48>(v5641)
  t428 = extract<47:40>(v5641)
  t429 = extract<39:32>(v5641)
  t430 = extract<31:24>(v5641)
  t431 = extract<23:16>(v5641)
  t432 = extract<15:8>(v5641)
  t433 = (v5769 - v5776)
  t434 = (0x1 & ((v5705 == 1) ? 0x1 : 0x0))
  t435 = zext<?>(v5797)
  t436 = (extract<31:0>(v5795) & v5798)
  t437 = extract<63:56>(v5842)
  t438 = extract<55:48>(v5842)
  t439 = extract<47:40>(v5842)
  t440 = extract<39:32>(v5842)
  t441 = extract<31:24>(v5841)
  t442 = extract<23:16>(v5841)
  t443 = extract<15:8>(v5841)
  t444 = (v6201 - v6208)
  t445 = extract<63:56>(v6384)
  t446 = extract<55:48>(v6384)
  t447 = extract<47:40>(v6384)
  t448 = extract<39:32>(v6384)
  t449 = extract<31:24>(v6384)
  t450 = extract<23:16>(v6384)
  t451 = extract<15:8>(v6384)
  t452 = extract<63:56>(v6614)
  t453 = extract<55:48>(v6614)
  t454 = extract<47:40>(v6614)
  t455 = extract<39:32>(v6614)
  t456 = extract<31:24>(v6614)
  t457 = extract<23:16>(v6614)
  t458 = extract<15:8>(v6614)
  t459 = extract<63:56>(v6638)
  t460 = extract<55:48>(v6638)
  t461 = extract<47:40>(v6638)
  t462 = extract<39:32>(v6638)
  t463 = (extract<31:0>(v6795) & 0x1)
  t464 = extract<63:56>(v6816)
  t465 = extract<55:48>(v6816)
  t466 = extract<47:40>(v6816)
  t467 = extract<39:32>(v6816)
  t468 = extract<31:24>(v6816)
  t469 = extract<23:16>(v6816)
  t470 = extract<15:8>(v6816)
  t471 = extract<31:0>(v6871)
  t472 = (v6894 & 0x3fffffff)
  t473 = (v6881 & 0x3fffffff)
  t474 = extract<31:0>(v6935)
  t475 = (v6942 & 0x3fffffff)
  t476 = -(v6907)
  t477 = -(extract<31:0>(v6996))
  t478 = (v6953 & 0x3fffffff)
  t479 = (v7016 & 0x3fffffff)
  t480 = (v7051 - v7043)
  t481 = (v6956 + extract<31:0>(v6996))
  t482 = -(v7139)
  t483 = (v7148 & 0x3fffffff)
  t484 = (extract<7:0>(v7066) - ((((((~(v6990) & ~(v6994)) == 1) ? 0x1 : 0x0) & ((v7162 == 1) ? 0x1 : 0x0)) | (((~(v7125) & ~(v7129)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7066)))
  t485 = zext<?>(v7212)
  t486 = extract<63:56>(v7402)
  t487 = extract<55:48>(v7402)
  t488 = extract<47:40>(v7402)
  t489 = extract<39:32>(v7402)
  t490 = extract<31:24>(v7402)
  t491 = extract<23:16>(v7402)
  t492 = extract<15:8>(v7402)
  t493 = extract<63:56>(v6752)
  t494 = extract<55:48>(v6752)
  t495 = extract<47:40>(v6752)
  t496 = extract<39:32>(v6752)
  t497 = extract<31:24>(v6752)
  t498 = extract<23:16>(v6752)
  t499 = extract<15:8>(v6752)
  t500 = extract<63:56>(v7426)
  t501 = extract<55:48>(v7426)
  t502 = extract<47:40>(v7426)
  t503 = extract<39:32>(v7426)
  t504 = extract<31:24>(v7426)
  t505 = extract<23:16>(v7426)
  t506 = extract<15:8>(v7426)
  t507 = extract<63:56>(v6865)
  t508 = extract<55:48>(v6865)
  t509 = extract<47:40>(v6865)
  t510 = extract<39:32>(v6865)
  t511 = extract<31:24>(v6865)
  t512 = extract<23:16>(v6865)
  t513 = extract<15:8>(v6865)
  t514 = extract<63:56>(v7261)
  t515 = extract<55:48>(v7261)
  t516 = extract<47:40>(v7261)
  t517 = extract<39:32>(v7261)
  t518 = extract<31:24>(v7261)
  t519 = extract<23:16>(v7261)
  t520 = extract<15:8>(v7261)
  t521 = extract<63:56>(v7591)
  t522 = extract<55:48>(v7591)
  t523 = extract<47:40>(v7591)
  t524 = extract<39:32>(v7591)
  t525 = extract<31:24>(v7591)
  t526 = extract<23:16>(v7591)
  t527 = extract<15:8>(v7591)
  t528 = extract<63:56>(v7626)
  t529 = extract<55:48>(v7626)
  t530 = extract<47:40>(v7626)
  t531 = extract<39:32>(v7626)
  t532 = extract<31:24>(v7626)
  t533 = extract<23:16>(v7626)
  t534 = extract<15:8>(v7626)
  t535 = extract<63:56>(v7661)
  t536 = extract<55:48>(v7661)
  t537 = extract<47:40>(v7661)
  t538 = extract<39:32>(v7661)
  t539 = extract<31:24>(v7661)
  t540 = extract<23:16>(v7661)
  t541 = extract<15:8>(v7661)
  t542 = extract<63:56>(v7694)
  t543 = extract<55:48>(v7694)
  t544 = extract<47:40>(v7694)
  t545 = extract<39:32>(v7694)
  t546 = extract<31:24>(v7694)
  t547 = extract<23:16>(v7694)
  t548 = extract<15:8>(v7694)
  t549 = extract<7:0>(v7926)
  t550 = (0x2 * extract<7:0>(v7926))
  t551 = (0x3 * extract<7:0>(v7926))
  t552 = (0x4 * extract<7:0>(v7926))
  t553 = (0x5 * extract<7:0>(v7926))
  t554 = (0x6 * extract<7:0>(v7926))
  t555 = (0x7 * extract<7:0>(v7926))
  t556 = (0x8 * extract<7:0>(v7926))
  t557 = (0x9 * extract<7:0>(v7926))
  t558 = (0xa * extract<7:0>(v7926))
  t559 = (0xb * extract<7:0>(v7926))
  t560 = (0xc * extract<7:0>(v7926))
  t561 = (0xd * extract<7:0>(v7926))
  t562 = (0xe * extract<7:0>(v7926))
  t563 = (0xf * extract<7:0>(v7926))
  t564 = (0x10 * extract<7:0>(v7926))
  t565 = (0x11 * extract<7:0>(v7926))
  t566 = (0x12 * extract<7:0>(v7926))
  t567 = (0x13 * extract<7:0>(v7926))
  t568 = (0x14 * extract<7:0>(v7926))
  t569 = (0x15 * extract<7:0>(v7926))
  t570 = (0x16 * extract<7:0>(v7926))
  t571 = (0x17 * extract<7:0>(v7926))
  t572 = (0x18 * extract<7:0>(v7926))
  t573 = (0x19 * extract<7:0>(v7926))
  t574 = (0x1a * extract<7:0>(v7926))
  t575 = (0x1b * extract<7:0>(v7926))
  t576 = (0x1c * extract<7:0>(v7926))
  t577 = (0x1d * extract<7:0>(v7926))
  t578 = (0x1e * extract<7:0>(v7926))
  t579 = (0x1f * extract<7:0>(v7926))
  t580 = (0x20 * extract<7:0>(v7926))
  t581 = (0x21 * extract<7:0>(v7926))
  t582 = (0x22 * extract<7:0>(v7926))
  t583 = (0x23 * extract<7:0>(v7926))
  t584 = (0x24 * extract<7:0>(v7926))
  t585 = (0x25 * extract<7:0>(v7926))
  t586 = (0x26 * extract<7:0>(v7926))
  t587 = (0x27 * extract<7:0>(v7926))
  t588 = (0x28 * extract<7:0>(v7926))
  t589 = (0x29 * extract<7:0>(v7926))
  t590 = (0x2a * extract<7:0>(v7926))
  t591 = (0x2b * extract<7:0>(v7926))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400667d4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142268afd: mov rbp, rsp
    rbp = v2783;

    // 0x142268b07: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142268b0f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142268b1b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142268b30: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142268b39: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142268b41: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142268b4d: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x142268b5c: mov rax, rdx
    rax = v2887;

    // 0x142268b5f: mov r13, rdx
    r13 = v2887;

    // 0x142268b62: sub rax, rcx
    rax = t1;

    // 0x142268b65: mov rdx, rcx
    rdx = v2870;

    // 0x142268b82: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142268b96: imul rax, rsi
    rax = v2893;

    // 0x142268b9a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142268ba9: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142268bb5: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142268bc1: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x142268bc9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142268bd8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142268be4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142268bf3: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142268c10: mov rdx, rbx
    rdx = v3065;

    // 0x142268c13: xor rdx, rax
    rdx = v3067;

    // 0x142268c1a: mov rcx, rdx
    rcx = v3078;

    // 0x142268c21: mov r8, rdx
    r8 = v3078;

    // 0x142268c35: mov rdi, rbx
    rdi = v3065;

    // 0x142268c38: xor rdi, rsi
    rdi = v3107;

    // 0x142268c3f: mov rcx, rdi
    rcx = v3118;

    // 0x142268c46: mov r9, rdi
    r9 = v3118;

    // 0x142268c78: mov rdx, rbx
    rdx = v3065;

    // 0x142268c7b: xor rdx, rax
    rdx = v3185;

    // 0x142268c82: mov rcx, rdx
    rcx = v3196;

    // 0x142268c89: mov rsi, rdx
    rsi = v3196;

    // 0x142268caa: mov rcx, rax
    rcx = v3245;

    // 0x142268cc4: mov r9, r10
    r9 = v3011;

    // 0x142268cce: sub rax, r10
    rax = t2;

    // 0x142268cd5: add rdx, rax
    rdx = t3;

    // 0x142268cd8: sub rdx, rsi
    rdx = t4;

    // 0x142268ce2: mov r14, r10
    r14 = v3306;

    // 0x142268cef: or rcx, rdi
    rcx = v3178;

    // 0x142268d0b: mov r10, rbx
    r10 = v3065;

    // 0x142268d0e: xor r10, rdi
    r10 = v3362;

    // 0x142268d15: mov rcx, r10
    rcx = v3373;

    // 0x142268d1c: mov r11, r10
    r11 = v3373;

    // 0x142268d59: imul rdx, rcx
    rdx = v3296;

    // 0x142268d5d: mov r10, rcx
    r10 = v3464;

    // 0x142268d64: add rax, r13
    rax = t5;

    // 0x142268d67: sub rax, rsi
    rax = t6;

    // 0x142268d6a: sub rax, rdx
    rax = t7;

    // 0x142268d6d: add rsi, r9
    rsi = t8;

    // 0x142268d70: add rsi, rdx
    rsi = t9;

    // 0x142268d73: mov r11, qword ptr [rbp - 0x10]
    r11 = v2955;

    // 0x142268d77: imul rax, r11
    rax = v3504;

    // 0x142268d7b: add rsi, rax
    rsi = t10;

    // 0x142268d8f: mov rdx, rbx
    rdx = v3065;

    // 0x142268dad: or rax, rdx
    rax = v3555;

    // 0x142268db3: mov rdx, rbx
    rdx = v3065;

    // 0x142268de0: or rax, rcx
    rax = v3670;

    // 0x142268dea: imul rcx, r10
    rcx = v3686;

    // 0x142268dee: mov r9, r13
    r9 = v2891;

    // 0x142268e02: mov r13, rsi
    r13 = v3649;

    // 0x142268e1c: imul r9, r11
    r9 = v3721;

    // 0x142268e2d: mov r9, rdi
    r9 = v3769;

    // 0x142268f5d: mov r15, qword ptr [rbp - 0x50]
    r15 = v2885;

    // 0x142268f68: mov rax, r9
    rax = v4340;

    // 0x142268f6b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2942;

    // 0x142268f83: mov r10, qword ptr [rbp - 0x38]
    r10 = v3464;

    // 0x142268f87: imul rdx, r10
    rdx = v4364;

    // 0x142268f92: mov rsi, rbx
    rsi = v4372;

    // 0x142268fa4: mov r13, qword ptr [rbp - 0x10]
    r13 = v2955;

    // 0x142268fa8: imul rcx, r13
    rcx = v4392;

    // 0x142268fd6: mov rdx, r10
    rdx = v4366;

    // 0x142268fd9: imul rax, r10
    rax = v4460;

    // 0x142268fe3: mov r10, rdi
    r10 = v4344;

    // 0x142268fe9: imul rcx, r13
    rcx = v4482;

    // 0x14226900e: mov r8, qword ptr [rbp - 0x18]
    r8 = v2872;

    // 0x14226901b: imul r9, rdx
    r9 = v4560;

    // 0x14226901f: mov r11, rdx
    r11 = v4476;

    // 0x142269042: imul rcx, r13
    rcx = v4601;

    // 0x142269079: add rsi, rax
    rsi = v4691;

    // 0x142269083: mov r8, qword ptr [rbp - 0x60]
    r8 = v2985;

    // 0x142269087: mov rcx, r8
    rcx = v4722;

    // 0x142269098: mov rax, rcx
    rax = v4726;

    // 0x14226909e: mov rdi, rax
    rdi = v4737;

    // 0x1422690cb: add rax, rdi
    rax = v4742;

    // 0x1422690dd: add rdi, rdi
    rdi = v4789;

    // 0x1422690ea: lea rsi, [rax + r8]
    rsi = v4804;

    // 0x1422690ee: mov r9, rsi
    r9 = v4806;

    // 0x1422690f1: sub rsi, rdi
    rsi = v4806;

    // 0x1422690fa: mov rdi, rax
    rdi = v4771;

    // 0x14226913e: mov rax, rdi
    rax = v4925;

    // 0x14226915e: imul rdx, r13
    rdx = v4963;

    // 0x142269176: mov rax, qword ptr [rbp - 0x58]
    rax = v2857;

    // 0x14226917a: mov rdi, rax
    rdi = v5006;

    // 0x14226917d: xor rdi, rsi
    rdi = t11;

    // 0x142269180: imul rdi, rsi
    rdi = t12;

    // 0x142269184: mov rcx, rdi
    rcx = v5017;

    // 0x142269187: shr rcx, 0x3c
    rcx = t13;

    // 0x14226918b: mov rdx, rdi
    rdx = v5017;

    // 0x14226918e: shr rdx, 0x20
    rdx = t14;

    // 0x142269192: shr rdx, cl
    rdx = t15;

    // 0x14226919f: mov r9, rax
    r9 = v5006;

    // 0x1422691a2: mov r10, rax
    r10 = v5006;

    // 0x1422691a5: xor r9, r8
    r9 = t16;

    // 0x1422691a8: imul r9, r8
    r9 = t17;

    // 0x1422691ac: mov rcx, r9
    rcx = v5059;

    // 0x1422691af: shr rcx, 0x3c
    rcx = t18;

    // 0x1422691b3: mov rax, r9
    rax = v5059;

    // 0x1422691b6: shr rax, 0x20
    rax = t19;

    // 0x1422691ba: shr rax, cl
    rax = t20;

    // 0x1422691bd: xor rdx, rdi
    rdx = t21;

    // 0x1422691c0: imul rdx, rsi
    rdx = t22;

    // 0x1422691c4: xor rax, r9
    rax = t23;

    // 0x1422691c7: imul rax, r8
    rax = t24;

    // 0x1422691cb: xor rdx, rax
    rdx = t25;

    // 0x1422691d8: xor rcx, rdx
    rcx = t26;

    // 0x1422691db: mov r8, rcx
    r8 = v5119;

    // 0x1422691ef: mov rsi, r10
    rsi = v5050;

    // 0x1422691f2: xor rsi, rdx
    rsi = t27;

    // 0x1422691f5: imul rsi, rdx
    rsi = t28;

    // 0x1422691f9: mov rcx, rsi
    rcx = v5150;

    // 0x1422691fc: shr rcx, 0x3c
    rcx = t29;

    // 0x142269200: mov rdi, rsi
    rdi = v5150;

    // 0x142269203: shr rdi, 0x20
    rdi = t30;

    // 0x142269207: shr rdi, cl
    rdi = t31;

    // 0x14226920a: xor rdi, rsi
    rdi = t32;

    // 0x14226920d: imul rdi, rdx
    rdi = t33;

    // 0x142269211: xor rdi, rax
    rdi = t34;

    // 0x14226921e: xor rsi, rdi
    rsi = t35;

    // 0x14226923a: mov rbx, r11
    rbx = v4572;

    // 0x14226923d: imul rcx, r11
    rcx = v5221;

    // 0x14226924a: mov rcx, rsi
    rcx = v5199;

    // 0x14226924d: or rcx, r8
    rcx = t36;

    // 0x142269250: sete dl
    rdx = t37;

    // 0x14226925d: mov r8, r10
    r8 = v5050;

    // 0x142269260: xor r8, rsi
    r8 = t38;

    // 0x142269263: imul r8, rsi
    r8 = t39;

    // 0x142269267: mov rcx, r8
    rcx = v5275;

    // 0x14226926a: shr rcx, 0x3c
    rcx = t40;

    // 0x14226926e: mov r9, r8
    r9 = v5275;

    // 0x142269271: shr r9, 0x20
    r9 = t41;

    // 0x142269275: shr r9, cl
    r9 = t42;

    // 0x142269278: xor r9, r8
    r9 = t43;

    // 0x14226927b: imul r9, rsi
    r9 = t44;

    // 0x14226927f: xor r9, rax
    r9 = t45;

    // 0x14226928e: xor rsi, r9
    rsi = t46;

    // 0x142269298: sete cl
    rcx = t47;

    // 0x14226929b: mov rdi, rcx
    rdi = v5349;

    // 0x1422692a8: mov r8, r10
    r8 = v5050;

    // 0x1422692ab: xor r8, rsi
    r8 = t48;

    // 0x1422692ae: imul r8, rsi
    r8 = t49;

    // 0x1422692b2: mov rcx, r8
    rcx = v5364;

    // 0x1422692b5: shr rcx, 0x3c
    rcx = t50;

    // 0x1422692b9: mov r9, r8
    r9 = v5364;

    // 0x1422692bc: shr r9, 0x20
    r9 = t51;

    // 0x1422692c0: shr r9, cl
    r9 = t52;

    // 0x1422692c3: and edi, edx
    rdi = t53;

    // 0x1422692c9: xor r9, r8
    r9 = t54;

    // 0x1422692cc: imul r9, rsi
    r9 = t55;

    // 0x1422692d0: xor r9, rax
    r9 = t56;

    // 0x1422692dd: add r8, r9
    r8 = t57;

    // 0x1422692ea: mov r12, qword ptr [rbp - 0x20]
    r12 = v3026;

    // 0x1422692ee: mov rax, r12
    rax = v5442;

    // 0x1422692f1: xor rax, rsi
    rax = t58;

    // 0x1422692f4: imul rax, rsi
    rax = t59;

    // 0x1422692f8: mov rcx, rax
    rcx = v5453;

    // 0x1422692fb: shr rcx, 0x3c
    rcx = t60;

    // 0x1422692ff: mov rdx, rax
    rdx = v5453;

    // 0x142269302: shr rdx, 0x20
    rdx = t61;

    // 0x142269306: shr rdx, cl
    rdx = t62;

    // 0x142269309: xor rdx, rax
    rdx = t63;

    // 0x142269316: mov r10, r12
    r10 = v5442;

    // 0x142269319: xor r10, r9
    r10 = t64;

    // 0x14226931c: imul r10, r9
    r10 = t65;

    // 0x142269320: mov rcx, r10
    rcx = v5500;

    // 0x142269323: shr rcx, 0x3c
    rcx = t66;

    // 0x142269327: mov rax, r10
    rax = v5500;

    // 0x14226932a: shr rax, 0x20
    rax = t67;

    // 0x14226932e: shr rax, cl
    rax = t68;

    // 0x142269331: imul rdx, rsi
    rdx = t69;

    // 0x142269335: xor rax, r10
    rax = t70;

    // 0x142269338: imul rax, r9
    rax = t71;

    // 0x14226933c: xor rdx, rax
    rdx = t72;

    // 0x142269349: mov r9, r12
    r9 = v5442;

    // 0x14226934c: xor r9, rsi
    r9 = t73;

    // 0x14226934f: imul r9, rsi
    r9 = t74;

    // 0x142269353: mov rcx, r9
    rcx = v5562;

    // 0x142269356: shr rcx, 0x3c
    rcx = t75;

    // 0x14226935a: mov r10, r9
    r10 = v5562;

    // 0x14226935d: shr r10, 0x20
    r10 = t76;

    // 0x142269361: shr r10, cl
    r10 = t77;

    // 0x14226936e: xor rcx, rdx
    rcx = t78;

    // 0x142269371: xor r10, r9
    r10 = t79;

    // 0x142269374: imul r10, rsi
    r10 = t80;

    // 0x142269378: xor r10, rax
    r10 = t81;

    // 0x142269385: xor rdx, r10
    rdx = t82;

    // 0x142269392: imul rbx, rsi
    rbx = v5627;

    // 0x142269396: add r8, rbx
    r8 = t83;

    // 0x142269399: imul r8, rdi
    r8 = t84;

    // 0x1422693a4: mov r10, r15
    r10 = v4331;

    // 0x1422693b4: sub rbx, r8
    rbx = t85;

    // 0x1422693c1: add r14, rbx
    r14 = t86;

    // 0x1422693c4: imul r14, rsi
    r14 = v5688;

    // 0x1422693c8: or rdx, rcx
    rdx = t87;

    // 0x1422693cb: sete dl
    rdx = t88;

    // 0x1422693d8: mov r11, r12
    r11 = v5442;

    // 0x1422693db: xor r11, r9
    r11 = t89;

    // 0x1422693de: imul r11, r9
    r11 = t90;

    // 0x1422693e2: mov rcx, r11
    rcx = v5720;

    // 0x1422693e5: shr rcx, 0x3c
    rcx = t91;

    // 0x1422693e9: mov r15, r11
    r15 = v5720;

    // 0x1422693ec: shr r15, 0x20
    r15 = t92;

    // 0x1422693f0: shr r15, cl
    r15 = t93;

    // 0x1422693f3: xor r15, r11
    r15 = t94;

    // 0x1422693f6: imul r15, r9
    r15 = t95;

    // 0x1422693fa: mov rsi, r13
    rsi = v4416;

    // 0x1422693fd: and sil, dl
    rsi = t96;

    // 0x142269400: xor r15, rax
    r15 = t97;

    // 0x142269412: sete dl
    rdx = t98;

    // 0x142269415: mov rdi, rdx
    rdi = v5793;

    // 0x142269418: movzx edx, sil
    rdx = t99;

    // 0x142269426: mov rsi, r12
    rsi = v5442;

    // 0x142269429: xor rsi, r9
    rsi = t100;

    // 0x14226942c: imul rsi, r9
    rsi = t101;

    // 0x142269430: mov rcx, rsi
    rcx = v5812;

    // 0x142269433: shr rcx, 0x3c
    rcx = t102;

    // 0x142269437: mov r11, rsi
    r11 = v5812;

    // 0x14226943a: shr r11, 0x20
    r11 = t103;

    // 0x14226943e: shr r11, cl
    r11 = t104;

    // 0x142269441: and edi, edx
    rdi = t105;

    // 0x142269447: xor r11, rsi
    r11 = t106;

    // 0x14226944a: imul r11, r9
    r11 = t107;

    // 0x14226944e: xor r11, rax
    r11 = t108;

    // 0x142269451: add r11, rbx
    r11 = t109;

    // 0x142269454: sub r11, r14
    r11 = t110;

    // 0x142269461: add r9, r11
    r9 = t111;

    // 0x142269464: imul r9, rdi
    r9 = t112;

    // 0x142269468: lea r15, [r14 + r9]
    r15 = t113;

    // 0x14226946c: mov rax, rbx
    rax = v5678;

    // 0x14226946f: sub rax, r15
    rax = t114;

    // 0x14226947c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2998;

    // 0x142269480: mov r13, rdi
    r13 = v5922;

    // 0x142269483: xor r13, r12
    r13 = t115;

    // 0x142269486: imul r13, r12
    r13 = t116;

    // 0x14226948a: mov rcx, r13
    rcx = v5933;

    // 0x14226948d: shr rcx, 0x3c
    rcx = t117;

    // 0x142269491: mov r11, r13
    r11 = v5933;

    // 0x142269494: shr r11, 0x20
    r11 = t118;

    // 0x142269498: shr r11, cl
    r11 = t119;

    // 0x1422694a5: add r8, rax
    r8 = t120;

    // 0x1422694a8: xor r11, r13
    r11 = t121;

    // 0x1422694ab: imul r11, r12
    r11 = t122;

    // 0x1422694b9: mov r13, rdi
    r13 = v5922;

    // 0x1422694bc: xor r13, r12
    r13 = t123;

    // 0x1422694bf: imul r13, r12
    r13 = t124;

    // 0x1422694c3: mov rcx, r13
    rcx = v5994;

    // 0x1422694c6: shr rcx, 0x3c
    rcx = t125;

    // 0x1422694ca: mov rdx, r13
    rdx = v5994;

    // 0x1422694cd: shr rdx, 0x20
    rdx = t126;

    // 0x1422694d1: shr rdx, cl
    rdx = t127;

    // 0x1422694d4: xor rdx, r13
    rdx = t128;

    // 0x1422694d7: imul rdx, r12
    rdx = t129;

    // 0x1422694db: xor r11, rdx
    r11 = t130;

    // 0x1422694e8: mov rax, rdi
    rax = v5922;

    // 0x1422694eb: xor rax, r12
    rax = t131;

    // 0x1422694ee: imul rax, r12
    rax = t132;

    // 0x1422694f2: mov rcx, rax
    rcx = v6052;

    // 0x1422694f5: shr rcx, 0x3c
    rcx = t133;

    // 0x1422694f9: mov r13, rax
    r13 = v6052;

    // 0x1422694fc: shr r13, 0x20
    r13 = t134;

    // 0x142269500: shr r13, cl
    r13 = t135;

    // 0x14226950d: xor rcx, r11
    rcx = t136;

    // 0x142269510: xor r13, rax
    r13 = t137;

    // 0x142269513: imul r13, r12
    r13 = t138;

    // 0x142269517: xor r13, rdx
    r13 = t139;

    // 0x142269524: xor rax, r13
    rax = t140;

    // 0x14226952a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4630;

    // 0x14226953c: or rax, rcx
    rax = t141;

    // 0x14226953f: sete al
    rax = t142;

    // 0x14226954c: mov r10, rdi
    r10 = v5922;

    // 0x14226954f: xor r10, r11
    r10 = t143;

    // 0x142269552: imul r10, r11
    r10 = t144;

    // 0x142269556: mov rcx, r10
    rcx = v6154;

    // 0x142269559: shr rcx, 0x3c
    rcx = t145;

    // 0x14226955d: mov r12, r10
    r12 = v6154;

    // 0x142269560: shr r12, 0x20
    r12 = t146;

    // 0x142269564: shr r12, cl
    r12 = t147;

    // 0x142269567: and al, sil
    rax = t148;

    // 0x14226956a: xor r12, r10
    r12 = t149;

    // 0x14226956d: imul r12, r11
    r12 = t150;

    // 0x142269571: xor r12, rdx
    r12 = t151;

    // 0x142269584: sete r10b
    r10 = t152;

    // 0x142269598: xor rdi, rax
    rdi = t153;

    // 0x14226959b: imul rdi, rax
    rdi = t154;

    // 0x14226959f: mov rcx, rdi
    rcx = v6245;

    // 0x1422695a2: shr rcx, 0x3c
    rcx = t155;

    // 0x1422695a6: mov r12, rdi
    r12 = v6245;

    // 0x1422695a9: shr r12, 0x20
    r12 = t156;

    // 0x1422695ad: shr r12, cl
    r12 = t157;

    // 0x1422695b0: xor r12, rdi
    r12 = t158;

    // 0x1422695b3: imul r12, rax
    r12 = t159;

    // 0x1422695b7: xor r12, rdx
    r12 = t160;

    // 0x1422695ba: add r12, rbx
    r12 = t161;

    // 0x1422695bd: sub r12, r14
    r12 = t162;

    // 0x1422695c0: sub r12, r9
    r12 = t163;

    // 0x1422695c3: sub r12, r8
    r12 = v6308;

    // 0x1422695d0: add rax, r12
    rax = t164;

    // 0x1422695d3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5231;

    // 0x1422695de: add rcx, qword ptr [rbp - 0x88]
    rcx = t165;

    // 0x1422695e5: add rcx, r15
    rcx = t166;

    // 0x1422695e8: add rcx, r8
    rcx = v6352;

    // 0x1422695eb: mov rdx, rcx
    rdx = v6360;

    // 0x1422695f8: add rcx, rdx
    rcx = t167;

    // 0x1422695ff: add rcx, rax
    rcx = v6372;

    // 0x142269606: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3442;

    // 0x142269610: mov r8, qword ptr [rbp - 0x100]
    r8 = v3306;

    // 0x14226961e: mov rdx, rcx
    rdx = v6416;

    // 0x14226962b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3708;

    // 0x142269632: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3777;

    // 0x14226964c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2818;

    // 0x142269653: mov rax, rdi
    rax = v6495;

    // 0x142269656: and rax, 0xffffffffffffff00
    rax = t168;

    // 0x14226965f: or rcx, rax
    rcx = t169;

    // 0x14226966c: imul r9, rcx
    r9 = t170;

    // 0x142269676: mov rax, qword ptr [rbp - 0x28]
    rax = v3422;

    // 0x14226967a: or rax, qword ptr [rbp - 0x30]
    rax = v3333;

    // 0x142269688: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4422;

    // 0x1422696a6: imul r11, rcx
    r11 = t171;

    // 0x1422696aa: mov rcx, r10
    rcx = v6229;

    // 0x1422696ad: or rcx, r13
    rcx = v6128;

    // 0x1422696b0: mov rbx, rcx
    rbx = v6569;

    // 0x1422696b7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5660;

    // 0x1422696be: or r13, rcx
    r13 = v6589;

    // 0x1422696c1: or r13, r10
    r13 = v6591;

    // 0x1422696c4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5842;

    // 0x1422696c8: or r13, rdx
    r13 = t172;

    // 0x1422696cb: or rdx, rcx
    rdx = t173;

    // 0x1422696ce: mov r10, rdx
    r10 = v6614;

    // 0x1422696d5: mov r14, rax
    r14 = v6554;

    // 0x1422696d8: mov r8, qword ptr [rbp - 0x18]
    r8 = v5394;

    // 0x1422696dc: or r14, r8
    r14 = v6636;

    // 0x1422696e3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2885;

    // 0x1422696ed: mov rdx, rsi
    rdx = v6548;

    // 0x1422696f3: add rdx, r11
    rdx = v6563;

    // 0x1422696f6: imul rdx, r14
    rdx = t174;

    // 0x1422696fa: add r9, rdx
    r9 = t175;

    // 0x1422696fd: sub r11, rdx
    r11 = t176;

    // 0x142269700: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2870;

    // 0x142269707: add rcx, r11
    rcx = t177;

    // 0x14226970a: add r11, rdi
    r11 = t178;

    // 0x14226970d: imul rcx, r10
    rcx = t179;

    // 0x142269711: add r9, rcx
    r9 = t180;

    // 0x142269714: sub r11, rcx
    r11 = t181;

    // 0x14226971b: add r11, r9
    r11 = v6732;

    // 0x14226971e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5331;

    // 0x142269725: or rdi, qword ptr [rbp - 0xb0]
    rdi = t182;

    // 0x14226972c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x142269730: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2857;

    // 0x142269734: sub rcx, rdx
    rcx = t183;

    // 0x14226973a: or rdi, qword ptr [rbp - 0xb8]
    rdi = t184;

    // 0x142269741: setne r14b
    r14 = t185;

    // 0x142269745: and r14d, dword ptr [rbp - 0x38]
    r14 = t186;

    // 0x142269749: or r14, r13
    r14 = t187;

    // 0x14226974c: imul rcx, r14
    rcx = t188;

    // 0x142269750: add rcx, rdx
    rcx = t189;

    // 0x142269757: or r13, r8
    r13 = t190;

    // 0x14226975a: or r13, rax
    r13 = v6835;

    // 0x142269767: imul rax, r13
    rax = t191;

    // 0x142269775: add r15, rax
    r15 = t192;

    // 0x142269778: imul r15, qword ptr [rbp - 0x138]
    r15 = t193;

    // 0x142269782: mov r8, qword ptr [rbp - 0x130]
    r8 = v3013;

    // 0x142269789: or eax, r8d
    rax = t194;

    // 0x14226978c: lea r9d, [rsi + r8]
    r9 = t195;

    // 0x142269790: mov ecx, r9d
    rcx = t195;

    // 0x142269796: mov edx, r8d
    rdx = t196;

    // 0x14226979e: and edx, eax
    rdx = t197;

    // 0x1422697a0: and ecx, eax
    rcx = t198;

    // 0x1422697aa: mov rax, rsi
    rax = v6548;

    // 0x1422697b1: mov r13, r8
    r13 = v6871;

    // 0x1422697b4: shr r13, 0x1e
    r13 = t199;

    // 0x1422697b8: mov edi, r13d
    rdi = t200;

    // 0x1422697bb: and edi, ebx
    rdi = t201;

    // 0x1422697bd: lea r10d, [rax + r13]
    r10 = t202;

    // 0x1422697c1: or r13d, eax
    r13 = t203;

    // 0x1422697d1: seta r12b
    r12 = t204;

    // 0x1422697d5: add r10d, ebx
    r10 = t202;

    // 0x1422697d8: mov ecx, r10d
    rcx = t202;

    // 0x1422697de: sub r10d, r12d
    r10 = t205;

    // 0x1422697e1: mov edx, r10d
    rdx = t205;

    // 0x1422697e4: shl r10, 0x1e
    r10 = t206;

    // 0x1422697e8: or r9, r10
    r9 = v7027;

    // 0x1422697f1: and ecx, r10d
    rcx = t207;

    // 0x1422697f4: and edx, r10d
    rdx = t208;

    // 0x1422697fb: shr r8, 0x3c
    r8 = t209;

    // 0x142269802: or r10b, r8b
    r10 = t210;

    // 0x142269807: seta dil
    rdi = t211;

    // 0x14226981c: seta cl
    rcx = t212;

    // 0x142269829: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4512;

    // 0x142269834: add r13d, r12d
    r13 = t213;

    // 0x142269837: neg r13d
    r13 = t214;

    // 0x142269841: sete dl
    rdx = t215;

    // 0x142269844: add sil, r8b
    rsi = t210;

    // 0x142269847: add sil, bl
    rsi = t210;

    // 0x14226984a: and r12b, dl
    r12 = t216;

    // 0x14226984d: or r12b, cl
    r12 = t217;

    // 0x142269850: add r12b, r10b
    r12 = t218;

    // 0x142269853: sub sil, r12b
    rsi = t219;

    // 0x142269856: movzx ecx, sil
    rcx = t220;

    // 0x14226985a: shl rcx, 0x3c
    rcx = t221;

    // 0x142269868: and r9, rdx
    r9 = t222;

    // 0x14226986b: or r9, rcx
    r9 = t223;

    // 0x14226986e: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2972;

    // 0x142269875: sub rcx, r9
    rcx = t224;

    // 0x142269878: imul rcx, r14
    rcx = t225;

    // 0x14226987c: add rcx, r9
    rcx = t226;

    // 0x14226987f: mov r9, rcx
    r9 = v7253;

    // 0x14226988c: mov r10, qword ptr [rbp - 0x118]
    r10 = v3769;

    // 0x1422698b2: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4703;

    // 0x1422698b9: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4985;

    // 0x1422698c8: mov rdi, rsi
    rdi = v7338;

    // 0x1422698cf: or r10, rdi
    r10 = v7348;

    // 0x1422698d2: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3729;

    // 0x1422698e0: mov r13, rbx
    r13 = v7364;

    // 0x1422698ea: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x1422698f1: mov r8, qword ptr [rbp - 0x10]
    r8 = v6384;

    // 0x1422698fe: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6816;

    // 0x14226991a: sete sil
    rsi = t227;

    // 0x142269925: mov rsi, r10
    rsi = v7355;

    // 0x14226993c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2985;

    // 0x142269940: sub rsi, rdx
    rsi = v7499;

    // 0x142269943: add rsi, rcx
    rsi = v7508;

    // 0x14226994b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4925;

    // 0x142269952: sub rcx, rdx
    rcx = v7537;

    // 0x142269955: sub rcx, rsi
    rcx = v7539;

    // 0x142269958: mov r10, qword ptr [rbp - 0x30]
    r10 = v6614;

    // 0x14226995c: imul rcx, r10
    rcx = t228;

    // 0x142269960: add rcx, rsi
    rcx = v7557;

    // 0x142269963: add rdx, rcx
    rdx = v7561;

    // 0x142269966: neg rcx
    rcx = t229;

    // 0x142269969: mov r9, qword ptr [rbp - 8]
    r9 = v6569;

    // 0x142269971: add rcx, rdx
    rcx = v7569;

    // 0x14226997c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2998;

    // 0x142269980: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3065;

    // 0x142269987: sub rcx, rdx
    rcx = v7610;

    // 0x14226998a: imul rcx, r14
    rcx = t230;

    // 0x14226998e: add rcx, rdx
    rcx = v7622;

    // 0x142269999: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3011;

    // 0x1422699a0: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3052;

    // 0x1422699a7: sub rdx, rcx
    rdx = t231;

    // 0x1422699ae: add rdx, rcx
    rdx = v7645;

    // 0x1422699b9: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3039;

    // 0x1422699c0: sub rcx, rax
    rcx = v7680;

    // 0x1422699c3: imul rcx, r14
    rcx = t232;

    // 0x1422699c7: add rcx, rax
    rcx = v7690;

    // 0x1422699fa: mov rax, qword ptr [rbp - 0x38]
    rax = v3464;

    // 0x1422699fe: imul rdi, rax
    rdi = v7738;

    // 0x142269a0c: imul rdx, rax
    rdx = v7752;

    // 0x142269a1d: imul rax, qword ptr [rbp - 0x18]
    rax = t233;

    // 0x142269a22: sub rdx, rax
    rdx = t234;

    // 0x142269a2f: add rcx, rdx
    rcx = t235;

    // 0x142269a32: imul rcx, r10
    rcx = t236;

    // 0x142269a36: sub rdx, rcx
    rdx = t237;

    // 0x142269a39: mov rsi, rdx
    rsi = v7794;

    // 0x142269a46: add rdx, rsi
    rdx = t238;

    // 0x142269a51: add rdi, rax
    rdi = t239;

    // 0x142269a54: add rdi, rcx
    rdi = t240;

    // 0x142269a57: add rdi, rdx
    rdi = v7834;

    // 0x142269a64: add rax, rdi
    rax = t241;

    // 0x142269a67: add rax, r8
    rax = t242;

    // 0x142269a71: pop rbp
    rbp = v2057;

    // 0x1403ba7f2: mov rsp, r12
    rsp = v7400;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6752;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7426;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6865;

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
    r9 = v7261;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7591;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7626;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7661;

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
    rdx = v7694;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ba802: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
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
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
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

    // 0x1404577aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400667e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400667f3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140066808: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x6d;
    *(uint8_t*)0x7fff001fefe6 = 0x9e;
    *(uint8_t*)0x7fff001fefe5 = 0x20;
    *(uint8_t*)0x7fff001fefe4 = 0x9d;
    *(uint8_t*)0x7fff001fefe3 = 0x23;
    *(uint8_t*)0x7fff001fefe2 = 0x62;
    *(uint8_t*)0x7fff001fefe1 = 0x34;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142268afc: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142268b0b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x63;
    *(uint8_t*)0x7fff001fedbe = 0x23;
    *(uint8_t*)0x7fff001fedbd = 0x3a;
    *(uint8_t*)0x7fff001fedbc = 0x9f;
    *(uint8_t*)0x7fff001fedbb = 0x21;
    *(uint8_t*)0x7fff001fedba = 0x90;
    *(uint8_t*)0x7fff001fedb9 = 0x29;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x142268b14: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t327;
    *(uint8_t*)0x7fff001fed16 = t328;
    *(uint8_t*)0x7fff001fed15 = t329;
    *(uint8_t*)0x7fff001fed14 = t330;
    *(uint8_t*)0x7fff001fed13 = t331;
    *(uint8_t*)0x7fff001fed12 = t332;
    *(uint8_t*)0x7fff001fed11 = t333;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x142268b20: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t334;
    *(uint8_t*)0x7fff001fedf6 = t335;
    *(uint8_t*)0x7fff001fedf5 = t336;
    *(uint8_t*)0x7fff001fedf4 = t337;
    *(uint8_t*)0x7fff001fedf3 = t338;
    *(uint8_t*)0x7fff001fedf2 = t339;
    *(uint8_t*)0x7fff001fedf1 = t340;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x142268b29: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v2844;

    // 0x142268b35: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t341;
    *(uint8_t*)0x7fff001fedde = t342;
    *(uint8_t*)0x7fff001feddd = t343;
    *(uint8_t*)0x7fff001feddc = t344;
    *(uint8_t*)0x7fff001feddb = t345;
    *(uint8_t*)0x7fff001fedda = t346;
    *(uint8_t*)0x7fff001fedd9 = t347;
    *(uint64_t*)0x7fff001fedd8 = v2857;

    // 0x142268b49: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2872;

    // 0x142268b68: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t348;
    *(uint8_t*)0x7fff001fed0e = t349;
    *(uint8_t*)0x7fff001fed0d = t350;
    *(uint8_t*)0x7fff001fed0c = t351;
    *(uint8_t*)0x7fff001fed0b = t352;
    *(uint8_t*)0x7fff001fed0a = t353;
    *(uint8_t*)0x7fff001fed09 = t354;
    *(uint64_t*)0x7fff001fed08 = v2870;

    // 0x142268b7b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x316228a24ef8a95e;

    // 0x142268b7e: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x6d;
    *(uint8_t*)0x7fff001fede6 = 0x9e;
    *(uint8_t*)0x7fff001fede5 = 0x20;
    *(uint8_t*)0x7fff001fede4 = 0x9d;
    *(uint8_t*)0x7fff001fede3 = 0x23;
    *(uint8_t*)0x7fff001fede2 = 0x62;
    *(uint8_t*)0x7fff001fede1 = 0x34;
    *(uint64_t*)0x7fff001fede0 = v2885;

    // 0x142268b8a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2942;

    // 0x142268b92: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2955;

    // 0x142268ba2: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t355;
    *(uint8_t*)0x7fff001fece6 = t356;
    *(uint8_t*)0x7fff001fece5 = t357;
    *(uint8_t*)0x7fff001fece4 = t358;
    *(uint8_t*)0x7fff001fece3 = t359;
    *(uint8_t*)0x7fff001fece2 = t360;
    *(uint8_t*)0x7fff001fece1 = t361;
    *(uint64_t*)0x7fff001fece0 = v2972;

    // 0x142268bb1: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2985;

    // 0x142268bbd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t362;
    *(uint8_t*)0x7fff001fedc6 = t363;
    *(uint8_t*)0x7fff001fedc5 = t364;
    *(uint8_t*)0x7fff001fedc4 = t365;
    *(uint8_t*)0x7fff001fedc3 = t366;
    *(uint8_t*)0x7fff001fedc2 = t367;
    *(uint8_t*)0x7fff001fedc1 = t368;
    *(uint64_t*)0x7fff001fedc0 = v2998;

    // 0x142268bd1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t369;
    *(uint8_t*)0x7fff001fed06 = t370;
    *(uint8_t*)0x7fff001fed05 = t371;
    *(uint8_t*)0x7fff001fed04 = t372;
    *(uint8_t*)0x7fff001fed03 = t373;
    *(uint8_t*)0x7fff001fed02 = t374;
    *(uint8_t*)0x7fff001fed01 = t375;
    *(uint64_t*)0x7fff001fed00 = v3013;

    // 0x142268be0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t376;
    *(uint8_t*)0x7fff001fee16 = t377;
    *(uint8_t*)0x7fff001fee15 = t378;
    *(uint8_t*)0x7fff001fee14 = t379;
    *(uint8_t*)0x7fff001fee13 = t380;
    *(uint8_t*)0x7fff001fee12 = t381;
    *(uint8_t*)0x7fff001fee11 = t382;
    *(uint64_t*)0x7fff001fee10 = v3026;

    // 0x142268bec: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t383;
    *(uint8_t*)0x7fff001fecd6 = t384;
    *(uint8_t*)0x7fff001fecd5 = t385;
    *(uint8_t*)0x7fff001fecd4 = t386;
    *(uint8_t*)0x7fff001fecd3 = t387;
    *(uint8_t*)0x7fff001fecd2 = t388;
    *(uint8_t*)0x7fff001fecd1 = t389;
    *(uint64_t*)0x7fff001fecd0 = v3039;

    // 0x142268bfb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xf2;
    *(uint8_t*)0x7fff001fecde = 0xa2;
    *(uint8_t*)0x7fff001fecdd = 0x6d;
    *(uint8_t*)0x7fff001fecdc = 0x98;
    *(uint8_t*)0x7fff001fecdb = 0x21;
    *(uint8_t*)0x7fff001fecda = 0xb3;
    *(uint8_t*)0x7fff001fecd9 = 0xf6;
    *(uint64_t*)0x7fff001fecd8 = v3052;

    // 0x142268cc7: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t390;
    *(uint8_t*)0x7fff001fecee = t391;
    *(uint8_t*)0x7fff001feced = t392;
    *(uint8_t*)0x7fff001fecec = t393;
    *(uint8_t*)0x7fff001feceb = t394;
    *(uint8_t*)0x7fff001fecea = t395;
    *(uint8_t*)0x7fff001fece9 = t396;
    *(uint64_t*)0x7fff001fece8 = v3011;

    // 0x142268ce5: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3306;

    // 0x142268cf2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3333;

    // 0x142268cfd: mov dword ptr [rbp - 0x44], r10d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x142268d3d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3422;

    // 0x142268d4a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3442;

    // 0x142268d60: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3464;

    // 0x142268d92: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3065;

    // 0x142268da2: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x30;

    // 0x142268dba: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268df8: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xed;
    *(uint64_t*)0x7fff001fed50 = v3708;

    // 0x142268e17: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x14;
    *(uint32_t*)0x7fff001fede8 = 0x14;

    // 0x142268e20: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v3777;

    // 0x142268e30: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3769;

    // 0x142268e4d: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3729;

    // 0x142268e70: cmp si, di
    *(bytes<0>*)<sym> = 0xffec;

    // 0x142268e79: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268e83: cmp r10w, di
    *(bytes<0>*)<sym> = 0xffec;

    // 0x142268e9c: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x142268eaf: cmp ax, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268edf: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268ee9: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268ef8: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268f03: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268f0f: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268f1c: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268f23: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142268f50: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x142268faf: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xd8;
    *(uint8_t*)0x7fff001fed76 = 0xde;
    *(uint8_t*)0x7fff001fed75 = 0x87;
    *(uint8_t*)0x7fff001fed74 = 0x69;
    *(uint8_t*)0x7fff001fed73 = 0x2f;
    *(uint8_t*)0x7fff001fed72 = 0xca;
    *(uint8_t*)0x7fff001fed71 = 0xd8;
    *(uint64_t*)0x7fff001fed70 = v4422;

    // 0x142268ff0: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x3a;
    *(uint8_t*)0x7fff001fed46 = 0x68;
    *(uint8_t*)0x7fff001fed45 = 0xb2;
    *(uint8_t*)0x7fff001fed44 = 0xb0;
    *(uint8_t*)0x7fff001fed43 = 0xe5;
    *(uint8_t*)0x7fff001fed42 = 0x9e;
    *(uint8_t*)0x7fff001fed41 = 0x3b;
    *(uint64_t*)0x7fff001fed40 = v4512;

    // 0x142269052: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdfee19ccab3aaed2;

    // 0x142269059: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4630;

    // 0x14226907c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x31;
    *(uint8_t*)0x7fff001fed4e = 0x31;
    *(uint8_t*)0x7fff001fed4d = 0xda;
    *(uint8_t*)0x7fff001fed4c = 0xc6;
    *(uint8_t*)0x7fff001fed4b = 0xaf;
    *(uint8_t*)0x7fff001fed4a = 0x75;
    *(uint8_t*)0x7fff001fed49 = 0xc3;
    *(uint64_t*)0x7fff001fed48 = v4703;

    // 0x142269119: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142269122: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142269134: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x39;
    *(uint8_t*)0x7fff001fed66 = 0x21;
    *(uint8_t*)0x7fff001fed65 = 0xe7;
    *(uint8_t*)0x7fff001fed64 = 0xef;
    *(uint8_t*)0x7fff001fed63 = 0x7c;
    *(uint8_t*)0x7fff001fed62 = 0x9a;
    *(uint8_t*)0x7fff001fed61 = 0x49;
    *(uint64_t*)0x7fff001fed60 = v4925;

    // 0x142269165: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x39;
    *(uint8_t*)0x7fff001fed6e = 0x21;
    *(uint8_t*)0x7fff001fed6d = 0xe7;
    *(uint8_t*)0x7fff001fed6c = 0xef;
    *(uint8_t*)0x7fff001fed6b = 0x7c;
    *(uint8_t*)0x7fff001fed6a = 0x9a;
    *(uint8_t*)0x7fff001fed69 = 0x49;
    *(uint64_t*)0x7fff001fed68 = v4985;

    // 0x1422691de: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t397;
    *(uint8_t*)0x7fff001fed86 = t398;
    *(uint8_t*)0x7fff001fed85 = t399;
    *(uint8_t*)0x7fff001fed84 = t400;
    *(uint8_t*)0x7fff001fed83 = t401;
    *(uint8_t*)0x7fff001fed82 = t402;
    *(uint8_t*)0x7fff001fed81 = t403;
    *(uint64_t*)0x7fff001fed80 = v5119;

    // 0x142269221: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t404;
    *(uint8_t*)0x7fff001fed7e = t405;
    *(uint8_t*)0x7fff001fed7d = t406;
    *(uint8_t*)0x7fff001fed7c = t407;
    *(uint8_t*)0x7fff001fed7b = t408;
    *(uint8_t*)0x7fff001fed7a = t409;
    *(uint8_t*)0x7fff001fed79 = t410;
    *(uint64_t*)0x7fff001fed78 = v5199;

    // 0x142269241: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x33;
    *(uint8_t*)0x7fff001fed9e = 0x2a;
    *(uint8_t*)0x7fff001fed9d = 0x38;
    *(uint8_t*)0x7fff001fed9c = 0x36;
    *(uint8_t*)0x7fff001fed9b = 0xb8;
    *(uint8_t*)0x7fff001fed9a = 0x23;
    *(uint8_t*)0x7fff001fed99 = 0xc0;
    *(uint64_t*)0x7fff001fed98 = v5231;

    // 0x142269291: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t411;
    *(uint8_t*)0x7fff001fed8e = t412;
    *(uint8_t*)0x7fff001fed8d = t413;
    *(uint8_t*)0x7fff001fed8c = t414;
    *(uint8_t*)0x7fff001fed8b = t415;
    *(uint8_t*)0x7fff001fed8a = t416;
    *(uint8_t*)0x7fff001fed89 = t417;
    *(uint64_t*)0x7fff001fed88 = v5331;

    // 0x1422692c3: and edi, edx
    *(bytes<0>*)<sym> = t418;

    // 0x1422692c5: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t419;
    *(uint8_t*)0x7fff001fee1e = t420;
    *(uint8_t*)0x7fff001fee1d = t421;
    *(uint8_t*)0x7fff001fee1c = t422;
    *(uint8_t*)0x7fff001fee1b = t423;
    *(uint8_t*)0x7fff001fee1a = t424;
    *(uint8_t*)0x7fff001fee19 = t425;
    *(uint64_t*)0x7fff001fee18 = v5394;

    // 0x14226939d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v5641;

    // 0x1422693ad: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5660;

    // 0x14226940f: cmp r15, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x142269418: movzx edx, sil
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x142269441: and edi, edx
    *(bytes<0>*)<sym> = t436;

    // 0x142269443: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t437;
    *(uint8_t*)0x7fff001fee16 = t438;
    *(uint8_t*)0x7fff001fee15 = t439;
    *(uint8_t*)0x7fff001fee14 = t440;
    *(uint8_t*)0x7fff001fee13 = t441;
    *(uint8_t*)0x7fff001fee12 = t442;
    *(uint8_t*)0x7fff001fee11 = t443;
    *(uint64_t*)0x7fff001fee10 = v5842;

    // 0x142269581: cmp r12, rcx
    *(bytes<0>*)<sym> = t444;

    // 0x142269602: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t445;
    *(uint8_t*)0x7fff001fee26 = t446;
    *(uint8_t*)0x7fff001fee25 = t447;
    *(uint8_t*)0x7fff001fee24 = t448;
    *(uint8_t*)0x7fff001fee23 = t449;
    *(uint8_t*)0x7fff001fee22 = t450;
    *(uint8_t*)0x7fff001fee21 = t451;
    *(uint64_t*)0x7fff001fee20 = v6384;

    // 0x142269625: cmp r8b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x14226963c: mov dword ptr [rdi + rsi], ebx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x14226963f: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422696b3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6569;

    // 0x1422696d1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t452;
    *(uint8_t*)0x7fff001fee06 = t453;
    *(uint8_t*)0x7fff001fee05 = t454;
    *(uint8_t*)0x7fff001fee04 = t455;
    *(uint8_t*)0x7fff001fee03 = t456;
    *(uint8_t*)0x7fff001fee02 = t457;
    *(uint8_t*)0x7fff001fee01 = t458;
    *(uint64_t*)0x7fff001fee00 = v6614;

    // 0x1422696df: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t459;
    *(uint8_t*)0x7fff001fee0e = t460;
    *(uint8_t*)0x7fff001fee0d = t461;
    *(uint8_t*)0x7fff001fee0c = t462;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v6638;

    // 0x142269745: and r14d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t463;

    // 0x142269753: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t464;
    *(uint8_t*)0x7fff001fedf6 = t465;
    *(uint8_t*)0x7fff001fedf5 = t466;
    *(uint8_t*)0x7fff001fedf4 = t467;
    *(uint8_t*)0x7fff001fedf3 = t468;
    *(uint8_t*)0x7fff001fedf2 = t469;
    *(uint8_t*)0x7fff001fedf1 = t470;
    *(uint64_t*)0x7fff001fedf0 = v6816;

    // 0x142269789: or eax, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x14226978c: lea r9d, [rsi + r8]
    *(bytes<0>*)<sym> = t471;

    // 0x142269796: mov edx, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x14226979e: and edx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x1422697a0: and ecx, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1422697b8: mov edi, r13d
    *(bytes<0>*)<sym> = t474;

    // 0x1422697bb: and edi, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1422697bd: lea r10d, [rax + r13]
    *(bytes<0>*)<sym> = t474;

    // 0x1422697c1: or r13d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1422697c6: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422697ce: cmp r9d, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x1422697de: sub r10d, r12d
    *(bytes<0>*)<sym> = t477;

    // 0x1422697f1: and ecx, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x1422697f4: and edx, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x142269805: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226980d: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226981a: cmp edx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x142269834: add r13d, r12d
    *(bytes<0>*)<sym> = t481;

    // 0x142269837: neg r13d
    *(bytes<0>*)<sym> = t482;

    // 0x14226983a: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t483;

    // 0x142269856: movzx ecx, sil
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x142269898: cmp ecx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422698a2: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x1422698c0: mov qword ptr [rsi + rdi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x39;
    *(uint8_t*)0x7fff001ff00e = 0x21;
    *(uint8_t*)0x7fff001ff00d = 0xe7;
    *(uint8_t*)0x7fff001ff00c = 0xef;
    *(uint8_t*)0x7fff001ff00b = 0x7c;
    *(uint8_t*)0x7fff001ff00a = 0x9a;
    *(uint8_t*)0x7fff001ff009 = 0x49;
    *(uint64_t*)0x7fff001ff008 = v7323;

    // 0x1422698e8: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422698f5: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t486;
    *(uint8_t*)0x7fff001fee46 = t487;
    *(uint8_t*)0x7fff001fee45 = t488;
    *(uint8_t*)0x7fff001fee44 = t489;
    *(uint8_t*)0x7fff001fee43 = t490;
    *(uint8_t*)0x7fff001fee42 = t491;
    *(uint8_t*)0x7fff001fee41 = t492;
    *(uint64_t*)0x7fff001fee40 = v7402;

    // 0x1422698f9: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
    *(uint64_t*)0x7fff001fee48 = v6752;

    // 0x142269902: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t500;
    *(uint8_t*)0x7fff001fee76 = t501;
    *(uint8_t*)0x7fff001fee75 = t502;
    *(uint8_t*)0x7fff001fee74 = t503;
    *(uint8_t*)0x7fff001fee73 = t504;
    *(uint8_t*)0x7fff001fee72 = t505;
    *(uint8_t*)0x7fff001fee71 = t506;
    *(uint64_t*)0x7fff001fee70 = v7426;

    // 0x142269907: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t507;
    *(uint8_t*)0x7fff001fee8e = t508;
    *(uint8_t*)0x7fff001fee8d = t509;
    *(uint8_t*)0x7fff001fee8c = t510;
    *(uint8_t*)0x7fff001fee8b = t511;
    *(uint8_t*)0x7fff001fee8a = t512;
    *(uint8_t*)0x7fff001fee89 = t513;
    *(uint64_t*)0x7fff001fee88 = v6865;

    // 0x14226990c: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t514;
    *(uint8_t*)0x7fff001fef2e = t515;
    *(uint8_t*)0x7fff001fef2d = t516;
    *(uint8_t*)0x7fff001fef2c = t517;
    *(uint8_t*)0x7fff001fef2b = t518;
    *(uint8_t*)0x7fff001fef2a = t519;
    *(uint8_t*)0x7fff001fef29 = t520;
    *(uint64_t*)0x7fff001fef28 = v7261;

    // 0x142269974: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t521;
    *(uint8_t*)0x7fff001fef36 = t522;
    *(uint8_t*)0x7fff001fef35 = t523;
    *(uint8_t*)0x7fff001fef34 = t524;
    *(uint8_t*)0x7fff001fef33 = t525;
    *(uint8_t*)0x7fff001fef32 = t526;
    *(uint8_t*)0x7fff001fef31 = t527;
    *(uint64_t*)0x7fff001fef30 = v7591;

    // 0x142269991: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t528;
    *(uint8_t*)0x7fff001fef3e = t529;
    *(uint8_t*)0x7fff001fef3d = t530;
    *(uint8_t*)0x7fff001fef3c = t531;
    *(uint8_t*)0x7fff001fef3b = t532;
    *(uint8_t*)0x7fff001fef3a = t533;
    *(uint8_t*)0x7fff001fef39 = t534;
    *(uint64_t*)0x7fff001fef38 = v7626;

    // 0x1422699b1: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t535;
    *(uint8_t*)0x7fff001fef46 = t536;
    *(uint8_t*)0x7fff001fef45 = t537;
    *(uint8_t*)0x7fff001fef44 = t538;
    *(uint8_t*)0x7fff001fef43 = t539;
    *(uint8_t*)0x7fff001fef42 = t540;
    *(uint8_t*)0x7fff001fef41 = t541;
    *(uint64_t*)0x7fff001fef40 = v7661;

    // 0x1422699ca: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
    *(uint64_t*)0x7fff001fefb0 = v7694;

    // 0x1422699e0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf8;
    *(uint8_t*)0x7fff001fefde = 0xe4;
    *(uint8_t*)0x7fff001fefdd = 0x91;
    *(uint8_t*)0x7fff001fefdc = 0x2;
    *(uint8_t*)0x7fff001fefdb = 0x36;
    *(uint8_t*)0x7fff001fefda = 0x54;
    *(uint8_t*)0x7fff001fefd9 = 0xd;
    *(uint64_t*)0x7fff001fefd8 = v7715;

    // 0x1403ba7f5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ba7fa;

    // 0x1403ba802: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ba806;

    // 0x3921e7ef7c9a49ce: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t549;
    *(uint8_t*)0x3921e7ef7c9a49ce = t549;

    // 0x3921e7ef7c9a49d0: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t550;
    *(uint8_t*)0x3921e7ef7c9a49ce = t550;

    // 0x3921e7ef7c9a49d2: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t551;
    *(uint8_t*)0x3921e7ef7c9a49ce = t551;

    // 0x3921e7ef7c9a49d4: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t552;
    *(uint8_t*)0x3921e7ef7c9a49ce = t552;

    // 0x3921e7ef7c9a49d6: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t553;
    *(uint8_t*)0x3921e7ef7c9a49ce = t553;

    // 0x3921e7ef7c9a49d8: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t554;
    *(uint8_t*)0x3921e7ef7c9a49ce = t554;

    // 0x3921e7ef7c9a49da: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t555;
    *(uint8_t*)0x3921e7ef7c9a49ce = t555;

    // 0x3921e7ef7c9a49dc: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t556;
    *(uint8_t*)0x3921e7ef7c9a49ce = t556;

    // 0x3921e7ef7c9a49de: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t557;
    *(uint8_t*)0x3921e7ef7c9a49ce = t557;

    // 0x3921e7ef7c9a49e0: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t558;
    *(uint8_t*)0x3921e7ef7c9a49ce = t558;

    // 0x3921e7ef7c9a49e2: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t559;
    *(uint8_t*)0x3921e7ef7c9a49ce = t559;

    // 0x3921e7ef7c9a49e4: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t560;
    *(uint8_t*)0x3921e7ef7c9a49ce = t560;

    // 0x3921e7ef7c9a49e6: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t561;
    *(uint8_t*)0x3921e7ef7c9a49ce = t561;

    // 0x3921e7ef7c9a49e8: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t562;
    *(uint8_t*)0x3921e7ef7c9a49ce = t562;

    // 0x3921e7ef7c9a49ea: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t563;
    *(uint8_t*)0x3921e7ef7c9a49ce = t563;

    // 0x3921e7ef7c9a49ec: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t564;
    *(uint8_t*)0x3921e7ef7c9a49ce = t564;

    // 0x3921e7ef7c9a49ee: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t565;
    *(uint8_t*)0x3921e7ef7c9a49ce = t565;

    // 0x3921e7ef7c9a49f0: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t566;
    *(uint8_t*)0x3921e7ef7c9a49ce = t566;

    // 0x3921e7ef7c9a49f2: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t567;
    *(uint8_t*)0x3921e7ef7c9a49ce = t567;

    // 0x3921e7ef7c9a49f4: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t568;
    *(uint8_t*)0x3921e7ef7c9a49ce = t568;

    // 0x3921e7ef7c9a49f6: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t569;
    *(uint8_t*)0x3921e7ef7c9a49ce = t569;

    // 0x3921e7ef7c9a49f8: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t570;
    *(uint8_t*)0x3921e7ef7c9a49ce = t570;

    // 0x3921e7ef7c9a49fa: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t571;
    *(uint8_t*)0x3921e7ef7c9a49ce = t571;

    // 0x3921e7ef7c9a49fc: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t572;
    *(uint8_t*)0x3921e7ef7c9a49ce = t572;

    // 0x3921e7ef7c9a49fe: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t573;
    *(uint8_t*)0x3921e7ef7c9a49ce = t573;

    // 0x3921e7ef7c9a4a00: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t574;
    *(uint8_t*)0x3921e7ef7c9a49ce = t574;

    // 0x3921e7ef7c9a4a02: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t575;
    *(uint8_t*)0x3921e7ef7c9a49ce = t575;

    // 0x3921e7ef7c9a4a04: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t576;
    *(uint8_t*)0x3921e7ef7c9a49ce = t576;

    // 0x3921e7ef7c9a4a06: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t577;
    *(uint8_t*)0x3921e7ef7c9a49ce = t577;

    // 0x3921e7ef7c9a4a08: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t578;
    *(uint8_t*)0x3921e7ef7c9a49ce = t578;

    // 0x3921e7ef7c9a4a0a: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t579;
    *(uint8_t*)0x3921e7ef7c9a49ce = t579;

    // 0x3921e7ef7c9a4a0c: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t580;
    *(uint8_t*)0x3921e7ef7c9a49ce = t580;

    // 0x3921e7ef7c9a4a0e: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t581;
    *(uint8_t*)0x3921e7ef7c9a49ce = t581;

    // 0x3921e7ef7c9a4a10: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t582;
    *(uint8_t*)0x3921e7ef7c9a49ce = t582;

    // 0x3921e7ef7c9a4a12: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t583;
    *(uint8_t*)0x3921e7ef7c9a49ce = t583;

    // 0x3921e7ef7c9a4a14: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t584;
    *(uint8_t*)0x3921e7ef7c9a49ce = t584;

    // 0x3921e7ef7c9a4a16: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t585;
    *(uint8_t*)0x3921e7ef7c9a49ce = t585;

    // 0x3921e7ef7c9a4a18: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t586;
    *(uint8_t*)0x3921e7ef7c9a49ce = t586;

    // 0x3921e7ef7c9a4a1a: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t587;
    *(uint8_t*)0x3921e7ef7c9a49ce = t587;

    // 0x3921e7ef7c9a4a1c: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t588;
    *(uint8_t*)0x3921e7ef7c9a49ce = t588;

    // 0x3921e7ef7c9a4a1e: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t589;
    *(uint8_t*)0x3921e7ef7c9a49ce = t589;

    // 0x3921e7ef7c9a4a20: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t590;
    *(uint8_t*)0x3921e7ef7c9a49ce = t590;

    // 0x3921e7ef7c9a4a22: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = t591;
    *(uint8_t*)0x3921e7ef7c9a49ce = t591;
```
