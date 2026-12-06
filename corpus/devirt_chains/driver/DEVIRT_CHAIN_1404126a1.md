# Devirtualized pseudocode — chain driver_1404126a1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404126a1` |
| seed | `0x5326257b1a872b73` |
| insns_emulated | `3834` |
| expected_insns | `1188` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x103c1ae4313bde59` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1107 |
| raw mem_writes | 6534 |
| stmts after lifting | 2557 |
| constant-only writes before fold | 1318 |
| constant-only writes after fold  | 1318 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x103c1ae4313bca29
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x103c1ae4313bde5b
```

## CSE common sub-expressions

```
    t1 = (v3061 * v3027)
    t2 = (v3063 - v3054)
    t3 = (v3075 + v3067)
    t4 = (v4862 ^ v4858)
    t5 = (v4864 * v4858)
    t6 = (v4875 >> 0x3c)
    t7 = (v4884 >> 0x20)
    t8 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
    t9 = (v4902 ^ v4900)
   t10 = (v4906 * v4900)
   t11 = (v4917 >> 0x3c)
   t12 = (v4926 >> 0x20)
   t13 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t14 = (v4893 ^ v4871)
   t15 = (v4942 * v4858)
   t16 = (v4935 ^ v4913)
   t17 = (v4953 * v4900)
   t18 = (v4949 ^ v4960)
   t19 = (v4971 + v4964)
   t20 = (v4983 ^ v4981)
   t21 = (v4985 * v4981)
   t22 = (v4996 >> 0x3c)
   t23 = (v5005 >> 0x20)
   t24 = (v5007 >> (zext<64>(extract<7:0>(v4998)) & 0x3f))
   t25 = (v5014 ^ v4992)
   t26 = (v5021 * v4981)
   t27 = (v5028 ^ v4960)
   t28 = (v5039 ^ v5032)
   t29 = (v5050 ^ v5048)
   t30 = (v5052 * v5048)
   t31 = (v5063 >> 0x3c)
   t32 = (v5072 >> 0x20)
   t33 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
   t34 = (v5081 ^ v5059)
   t35 = (v5088 * v5048)
   t36 = (v5095 ^ v4960)
   t37 = (v5106 ^ v5099)
   t38 = (v5108 | v5041)
   t39 = concat(0x0, ((v5127 == 1) ? 0x1 : 0x0))
   t40 = (v5133 ^ v5131)
   t41 = (v5135 * v5131)
   t42 = (v5146 >> 0x3c)
   t43 = (v5155 >> 0x20)
   t44 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t45 = (v5164 ^ v5142)
   t46 = (v5171 * v5131)
   t47 = (v5178 ^ v4960)
   t48 = concat(0x0, ((v5204 == 1) ? 0x1 : 0x0))
   t49 = (v5210 ^ v5208)
   t50 = (v5212 * v5208)
   t51 = (v5223 >> 0x3c)
   t52 = (v5232 >> 0x20)
   t53 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
   t54 = zext<?>(v5248)
   t55 = (v5249 * v4973)
   t56 = (v5241 ^ v5219)
   t57 = (v5260 * v5208)
   t58 = (v5273 ^ v5271)
   t59 = (v5275 * v5271)
   t60 = (v5286 >> 0x3c)
   t61 = (v5295 >> 0x20)
   t62 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t63 = (v5304 ^ v5282)
   t64 = (v5311 * v5271)
   t65 = (v5335 - v5256)
   t66 = (v5337 + 0xc0fdd)
   t67 = (v5318 ^ v5267)
   t68 = concat(0x0, ((v5410 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5414)
   t70 = (v5426 ^ v5424)
   t71 = (v5428 * v5424)
   t72 = (v5439 >> 0x3c)
   t73 = (v5448 >> 0x20)
   t74 = (v5450 >> (zext<64>(extract<7:0>(v5441)) & 0x3f))
   t75 = (v5457 ^ v5435)
   t76 = (v5464 * v5424)
   t77 = (v5471 ^ v5267)
   t78 = concat(extract<63:8>(v5099), ((v5490 == 1) ? 0x1 : 0x0))
   t79 = (v5500 ^ v5498)
   t80 = (v5502 * v5498)
   t81 = (v5513 >> 0x3c)
   t82 = (v5522 >> 0x20)
   t83 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t84 = (v5531 ^ v5509)
   t85 = (v5538 * v5498)
   t86 = concat(extract<63:8>(v5549), (((v5410 == 1) ? 0x1 : 0x0) & ((v5490 == 1) ? 0x1 : 0x0)))
   t87 = concat(extract<63:8>(v5549), ((((v5410 == 1) ? 0x1 : 0x0) & ((v5490 == 1) ? 0x1 : 0x0)) & 0x1))
   t88 = (v5545 ^ v5267)
   t89 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5591)
   t91 = (v5605 ^ v5601)
   t92 = (v5607 * v5601)
   t93 = (v5618 >> 0x3c)
   t94 = (v5627 >> 0x20)
   t95 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
   t96 = (v5636 ^ v5614)
   t97 = (v5643 * v5601)
   t98 = (v5650 ^ v5267)
   t99 = (v5672 + v5256)
  t100 = (v5256 + v5384)
  t101 = (v5701 - v5693)
  t102 = (v5713 ^ v5711)
  t103 = (v5715 * v5711)
  t104 = (v5726 >> 0x3c)
  t105 = (v5735 >> 0x20)
  t106 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
  t107 = (v5751 + v5703)
  t108 = (v5744 ^ v5722)
  t109 = (v5763 * v5711)
  t110 = (v5776 ^ v5774)
  t111 = (v5778 * v5774)
  t112 = (v5789 >> 0x3c)
  t113 = (v5798 >> 0x20)
  t114 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
  t115 = (v5807 ^ v5785)
  t116 = (v5814 * v5774)
  t117 = zext<?>(v5826)
  t118 = zext<?>(v5829)
  t119 = (v5761 * v5830)
  t120 = (v5693 + v5848)
  t121 = (v5906 - v5898)
  t122 = (v5770 ^ v5821)
  t123 = concat(extract<63:8>(v5592), ((v5950 == 1) ? 0x1 : 0x0))
  t124 = (v5964 ^ v5962)
  t125 = (v5966 * v5962)
  t126 = (v5977 >> 0x3c)
  t127 = (v5986 >> 0x20)
  t128 = (v5988 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
  t129 = (v5995 ^ v5973)
  t130 = (v6002 * v5962)
  t131 = (v6009 ^ v5821)
  t132 = concat(0x0, ((v6035 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6039)
  t134 = (v6055 ^ v6053)
  t135 = (v6057 * v6053)
  t136 = (v6068 >> 0x3c)
  t137 = (v6077 >> 0x20)
  t138 = (v6079 >> (zext<64>(extract<7:0>(v6070)) & 0x3f))
  t139 = (v6086 ^ v6064)
  t140 = (v6093 * v6053)
  t141 = zext<?>(v6104)
  t142 = concat(extract<63:8>(v6105), (((v5950 == 1) ? 0x1 : 0x0) & ((v6035 == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v6105), 0x0)
  t144 = (v6100 ^ v5821)
  t145 = concat(0x0, ((v6143 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6147)
  t147 = (v6163 ^ v6161)
  t148 = (v6165 * v6161)
  t149 = (v6176 >> 0x3c)
  t150 = (v6185 >> 0x20)
  t151 = (v6187 >> (zext<64>(extract<7:0>(v6178)) & 0x3f))
  t152 = (v6194 ^ v6172)
  t153 = (v6201 * v6161)
  t154 = (v6208 ^ v5821)
  t155 = (v6212 - v5898)
  t156 = (v6246 + v6238)
  t157 = (v6345 - v6337)
  t158 = (v6754 - v5898)
  t159 = (v6793 + v6785)
  t160 = (v5384 + v5674)
  t161 = (v6803 + v5848)
  t162 = (v6835 + v6827)
  t163 = (v6870 * v6872)
  t164 = (v6880 * v6878)
  t165 = (v6886 * v6872)
  t166 = (v6899 | v6901)
  t167 = (v6912 * v6903)
  t168 = (v6882 - v6914)
  t169 = (v6954 + v6927)
  t170 = (v6893 - v6914)
  t171 = (v6914 + v6874)
  t172 = -(v7064)
  t173 = (v7196 | v7167)
  t174 = (v7157 * v7203)
  t175 = (v7210 + v7155)
  t176 = (v7244 * v7246)
  t177 = (v7246 - v7252)
  t178 = (v6903 * v7254)
  t179 = (v7248 - v7252)
  t180 = (v7266 - v7262)
  t181 = (v7254 - v7262)
  t182 = (v7262 + v7252)
  t183 = (v7341 - v7343)
  t184 = (v7345 * v7203)
  t185 = (v7353 + v7343)
  t186 = concat(extract<63:8>(v7322), ((v6143 == 0) ? 0x1 : 0x0))
  t187 = concat(extract<63:8>(v7322), (((v6143 == 0) ? 0x1 : 0x0) | ((v5950 == 0) ? 0x1 : 0x0)))
  t188 = concat(0x0, ((v6035 == 0) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v6035 == 0) ? 0x1 : 0x0) | 0x1))
  t190 = concat(extract<63:8>(v7322), ((((v6143 == 0) ? 0x1 : 0x0) | ((v5950 == 0) ? 0x1 : 0x0)) | (((v6035 == 0) ? 0x1 : 0x0) | 0x1)))
  t191 = concat(0xebfbfc51cfa6ea, (0x33 & ((((v6143 == 0) ? 0x1 : 0x0) | ((v5950 == 0) ? 0x1 : 0x0)) | (((v6035 == 0) ? 0x1 : 0x0) | 0x1))))
  t192 = zext<?>(v7424)
  t193 = (v7378 * v7438)
  t194 = (v7445 + v4389)
  t195 = zext<?>(v7494)
  t196 = concat(extract<63:8>(v7495), (((v5587 == 1) ? 0x1 : 0x0) & ((v5490 == 1) ? 0x1 : 0x0)))
  t197 = concat(extract<63:8>(v7495), ((((v5587 == 1) ? 0x1 : 0x0) & ((v5490 == 1) ? 0x1 : 0x0)) & v5363))
  t198 = zext<?>(v7512)
  t199 = zext<?>(v7515)
  t200 = zext<?>(v7518)
  t201 = zext<?>(v7526)
  t202 = concat(extract<63:8>(v7527), (((v6143 == 1) ? 0x1 : 0x0) & ((v5950 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v7527), 0x0)
  t204 = zext<?>(v7547)
  t205 = zext<?>(v7573)
  t206 = (v7486 * v7615)
  t207 = (v7626 * v7474)
  t208 = extract<127:64>((zext<?>(v7626) * 0x140403ae3059150a))
  t209 = (v7629 + v7622)
  t210 = (v7628 + v7470)
  t211 = (v7633 + zext<?>(v7643))
  t212 = (v7699 * v7615)
  t213 = (v7713 * v7687)
  t214 = extract<127:64>((zext<?>(v7713) * 0x140403ae3059150a))
  t215 = (v7716 + v7711)
  t216 = (v7715 + v7683)
  t217 = (v7720 + zext<?>(v7730))
  t218 = (v7835 - v7757)
  t219 = (v7898 + v7891)
  t220 = (v7993 * v8003)
  t221 = (v8001 + v8005)
  t222 = (v7981 + v8005)
  t223 = (v8020 - v8005)
  t224 = -(v8036)
  t225 = (v8072 + v8064)
  t226 = (v8141 - v7777)
  t227 = (v8143 * v8151)
  t228 = (v8153 + v7777)
  t229 = (v8176 - v8178)
  t230 = (v7167 | v8003)
  t231 = (v8188 * v8180)
  t232 = (v8178 + v8197)
  t233 = (v8205 - v8197)
  t234 = (v8180 - v8197)
  t235 = (v8280 - v8282)
  t236 = (v8284 * v8151)
  t237 = (v8292 + v8282)
  t238 = (v8315 - v8317)
  t239 = (v8319 * v8151)
  t240 = (v8327 + v8317)
  t241 = (v8403 * v8374)
  t242 = (v8414 + v8343)
  t243 = (v8360 + zext<?>(v8420))
  t244 = (v8434 + v8418)
  t245 = ((v8444 + v8426) + zext<?>(v8438))
  t246 = concat(extract<63:8>(v8436), 0x32)
  t247 = concat(extract<63:8>(v8436), 0x33)
  t248 = (v8487 - v8489)
  t249 = (v8515 + v8489)
  t250 = (v8538 + v3118)
  t251 = (v8558 + v8556)
  t252 = (v8560 * v8195)
  t253 = (v8625 + v5674)
  t254 = (v8666 * v8195)
  t255 = (v8660 - v8674)
  t256 = (v8686 + v8678)
  t257 = (v8708 + v8700)
  t258 = (v8730 + v8722)
  t259 = (v8754 + v8752)
  t260 = (v8768 + v8674)
  t261 = (v8808 + v6849)
  t262 = (v8824 + v8816)
  t263 = zext<?>(v8884)
  t264 = zext<?>(v8889)
  t265 = zext<?>(v8916)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v3027)
  t351 = extract<55:48>(v3027)
  t352 = extract<47:40>(v3027)
  t353 = extract<39:32>(v3027)
  t354 = extract<31:24>(v3027)
  t355 = extract<23:16>(v3027)
  t356 = extract<15:8>(v3027)
  t357 = extract<63:56>(v3131)
  t358 = extract<55:48>(v3131)
  t359 = extract<47:40>(v3131)
  t360 = extract<39:32>(v3131)
  t361 = extract<31:24>(v3131)
  t362 = extract<23:16>(v3131)
  t363 = extract<15:8>(v3131)
  t364 = extract<63:56>(v3157)
  t365 = extract<55:48>(v3157)
  t366 = extract<47:40>(v3157)
  t367 = extract<39:32>(v3157)
  t368 = extract<31:24>(v3157)
  t369 = extract<23:16>(v3157)
  t370 = extract<15:8>(v3157)
  t371 = extract<63:56>(v3170)
  t372 = extract<55:48>(v3170)
  t373 = extract<47:40>(v3170)
  t374 = extract<39:32>(v3170)
  t375 = extract<31:24>(v3170)
  t376 = extract<23:16>(v3170)
  t377 = extract<15:8>(v3170)
  t378 = extract<63:56>(v3237)
  t379 = extract<55:48>(v3237)
  t380 = extract<47:40>(v3237)
  t381 = extract<39:32>(v3237)
  t382 = extract<31:24>(v3237)
  t383 = extract<23:16>(v3237)
  t384 = extract<15:8>(v3237)
  t385 = extract<63:56>(v3263)
  t386 = extract<55:48>(v3263)
  t387 = extract<47:40>(v3263)
  t388 = extract<39:32>(v3263)
  t389 = extract<31:24>(v3263)
  t390 = extract<23:16>(v3263)
  t391 = extract<15:8>(v3263)
  t392 = extract<63:56>(v3276)
  t393 = extract<55:48>(v3276)
  t394 = extract<47:40>(v3276)
  t395 = extract<39:32>(v3276)
  t396 = extract<31:24>(v3276)
  t397 = extract<23:16>(v3276)
  t398 = extract<15:8>(v3276)
  t399 = extract<63:56>(v3289)
  t400 = extract<55:48>(v3289)
  t401 = extract<47:40>(v3289)
  t402 = extract<39:32>(v3289)
  t403 = extract<31:24>(v3289)
  t404 = extract<23:16>(v3289)
  t405 = extract<15:8>(v3289)
  t406 = extract<63:56>(v3302)
  t407 = extract<55:48>(v3302)
  t408 = extract<47:40>(v3302)
  t409 = extract<39:32>(v3302)
  t410 = extract<31:24>(v3302)
  t411 = extract<23:16>(v3302)
  t412 = extract<15:8>(v3302)
  t413 = extract<63:56>(v3341)
  t414 = extract<55:48>(v3341)
  t415 = extract<47:40>(v3341)
  t416 = extract<39:32>(v3341)
  t417 = extract<31:24>(v3341)
  t418 = extract<23:16>(v3341)
  t419 = extract<15:8>(v3341)
  t420 = (v5182 - v5189)
  t421 = (extract<31:0>(v5206) & extract<31:0>(v5129))
  t422 = (v5388 - v5395)
  t423 = extract<31:0>(v5412)
  t424 = ((v5410 == 1) ? 0x1 : 0x0)
  t425 = (v5475 - v5482)
  t426 = ((v5490 == 1) ? 0x1 : 0x0)
  t427 = (v5565 - v5572)
  t428 = extract<31:0>(v5589)
  t429 = ((v5587 == 1) ? 0x1 : 0x0)
  t430 = extract<63:56>(v5654)
  t431 = extract<55:48>(v5654)
  t432 = extract<47:40>(v5654)
  t433 = extract<39:32>(v5654)
  t434 = extract<31:24>(v5654)
  t435 = extract<23:16>(v5654)
  t436 = extract<15:8>(v5654)
  t437 = extract<63:56>(v5674)
  t438 = extract<55:48>(v5674)
  t439 = extract<47:40>(v5674)
  t440 = extract<39:32>(v5674)
  t441 = extract<31:24>(v5674)
  t442 = extract<23:16>(v5674)
  t443 = extract<15:8>(v5674)
  t444 = ((((v5410 == 1) ? 0x1 : 0x0) & ((v5490 == 1) ? 0x1 : 0x0)) & 0x1)
  t445 = zext<?>(v5825)
  t446 = (v5826 & v5591)
  t447 = extract<63:56>(v5830)
  t448 = extract<55:48>(v5830)
  t449 = extract<47:40>(v5830)
  t450 = extract<39:32>(v5830)
  t451 = extract<31:24>(v5829)
  t452 = extract<23:16>(v5829)
  t453 = extract<15:8>(v5829)
  t454 = extract<63:56>(v5848)
  t455 = extract<55:48>(v5848)
  t456 = extract<47:40>(v5848)
  t457 = extract<39:32>(v5848)
  t458 = extract<31:24>(v5848)
  t459 = extract<23:16>(v5848)
  t460 = extract<15:8>(v5848)
  t461 = (v5935 - v5942)
  t462 = ((v5950 == 0) ? 0x1 : 0x0)
  t463 = ((v5950 == 1) ? 0x1 : 0x0)
  t464 = (v6013 - v6020)
  t465 = extract<31:0>(v6037)
  t466 = ((v6035 == 1) ? 0x1 : 0x0)
  t467 = ((v6035 == 0) ? 0x1 : 0x0)
  t468 = extract<31:0>(v5956)
  t469 = (v6121 - v6128)
  t470 = extract<31:0>(v6145)
  t471 = ((v6143 == 1) ? 0x1 : 0x0)
  t472 = ((v6143 == 0) ? 0x1 : 0x0)
  t473 = extract<63:56>(v6849)
  t474 = extract<55:48>(v6849)
  t475 = extract<47:40>(v6849)
  t476 = extract<39:32>(v6849)
  t477 = extract<31:24>(v6849)
  t478 = extract<23:16>(v6849)
  t479 = extract<15:8>(v6849)
  t480 = extract<63:56>(v7041)
  t481 = extract<55:48>(v7041)
  t482 = extract<47:40>(v7041)
  t483 = extract<39:32>(v7041)
  t484 = extract<31:24>(v7041)
  t485 = extract<23:16>(v7041)
  t486 = extract<15:8>(v7041)
  t487 = extract<63:56>(v7134)
  t488 = extract<55:48>(v7134)
  t489 = extract<47:40>(v7134)
  t490 = extract<39:32>(v7134)
  t491 = extract<31:24>(v7134)
  t492 = extract<23:16>(v7134)
  t493 = extract<15:8>(v7134)
  t494 = extract<63:56>(v7203)
  t495 = extract<55:48>(v7203)
  t496 = extract<47:40>(v7203)
  t497 = extract<39:32>(v7203)
  t498 = extract<31:24>(v7203)
  t499 = extract<23:16>(v7203)
  t500 = extract<15:8>(v7203)
  t501 = extract<63:56>(v7225)
  t502 = extract<55:48>(v7225)
  t503 = extract<47:40>(v7225)
  t504 = extract<39:32>(v7225)
  t505 = extract<31:24>(v7225)
  t506 = extract<23:16>(v7225)
  t507 = extract<15:8>(v7225)
  t508 = extract<63:56>(v7322)
  t509 = extract<55:48>(v7322)
  t510 = extract<47:40>(v7322)
  t511 = extract<39:32>(v7322)
  t512 = extract<31:24>(v7322)
  t513 = extract<23:16>(v7322)
  t514 = extract<15:8>(v7322)
  t515 = extract<63:56>(v7357)
  t516 = extract<55:48>(v7357)
  t517 = extract<47:40>(v7357)
  t518 = extract<39:32>(v7357)
  t519 = extract<31:24>(v7357)
  t520 = extract<23:16>(v7357)
  t521 = extract<15:8>(v7357)
  t522 = (0x33 & ((((v6143 == 0) ? 0x1 : 0x0) | ((v5950 == 0) ? 0x1 : 0x0)) | (((v6035 == 0) ? 0x1 : 0x0) | 0x1)))
  t523 = zext<?>(v7423)
  t524 = extract<63:56>(v7425)
  t525 = extract<55:48>(v7425)
  t526 = extract<47:40>(v7425)
  t527 = extract<39:32>(v7425)
  t528 = extract<31:24>(v7424)
  t529 = extract<23:16>(v7424)
  t530 = extract<15:8>(v7424)
  t531 = extract<63:56>(v7449)
  t532 = extract<55:48>(v7449)
  t533 = extract<47:40>(v7449)
  t534 = extract<39:32>(v7449)
  t535 = extract<31:24>(v7449)
  t536 = extract<23:16>(v7449)
  t537 = extract<15:8>(v7449)
  t538 = ((((v5587 == 1) ? 0x1 : 0x0) & ((v5490 == 1) ? 0x1 : 0x0)) & v5363)
  t539 = zext<?>(v7511)
  t540 = (v7515 & v7512)
  t541 = (0x1 | v7518)
  t542 = extract<63:56>(v7649)
  t543 = extract<55:48>(v7649)
  t544 = extract<47:40>(v7649)
  t545 = extract<39:32>(v7649)
  t546 = extract<31:24>(v7649)
  t547 = extract<23:16>(v7649)
  t548 = extract<15:8>(v7649)
  t549 = extract<63:56>(v7641)
  t550 = extract<55:48>(v7641)
  t551 = extract<47:40>(v7641)
  t552 = extract<39:32>(v7641)
  t553 = extract<31:24>(v7641)
  t554 = extract<23:16>(v7641)
  t555 = extract<15:8>(v7641)
  t556 = extract<63:56>(v7736)
  t557 = extract<55:48>(v7736)
  t558 = extract<47:40>(v7736)
  t559 = extract<39:32>(v7736)
  t560 = extract<31:24>(v7736)
  t561 = extract<23:16>(v7736)
  t562 = extract<15:8>(v7736)
  t563 = extract<63:56>(v7728)
  t564 = extract<55:48>(v7728)
  t565 = extract<47:40>(v7728)
  t566 = extract<39:32>(v7728)
  t567 = extract<31:24>(v7728)
  t568 = extract<23:16>(v7728)
  t569 = extract<15:8>(v7728)
  t570 = extract<63:56>(v7942)
  t571 = extract<55:48>(v7942)
  t572 = extract<47:40>(v7942)
  t573 = extract<39:32>(v7942)
  t574 = extract<31:24>(v7942)
  t575 = extract<23:16>(v7942)
  t576 = extract<15:8>(v7942)
  t577 = extract<63:56>(v8122)
  t578 = extract<55:48>(v8122)
  t579 = extract<47:40>(v8122)
  t580 = extract<39:32>(v8122)
  t581 = extract<31:24>(v8122)
  t582 = extract<23:16>(v8122)
  t583 = extract<15:8>(v8122)
  t584 = extract<63:56>(v8157)
  t585 = extract<55:48>(v8157)
  t586 = extract<47:40>(v8157)
  t587 = extract<39:32>(v8157)
  t588 = extract<31:24>(v8157)
  t589 = extract<23:16>(v8157)
  t590 = extract<15:8>(v8157)
  t591 = extract<63:56>(v8261)
  t592 = extract<55:48>(v8261)
  t593 = extract<47:40>(v8261)
  t594 = extract<39:32>(v8261)
  t595 = extract<31:24>(v8261)
  t596 = extract<23:16>(v8261)
  t597 = extract<15:8>(v8261)
  t598 = extract<63:56>(v8296)
  t599 = extract<55:48>(v8296)
  t600 = extract<47:40>(v8296)
  t601 = extract<39:32>(v8296)
  t602 = extract<31:24>(v8296)
  t603 = extract<23:16>(v8296)
  t604 = extract<15:8>(v8296)
  t605 = extract<63:56>(v8339)
  t606 = extract<55:48>(v8339)
  t607 = extract<47:40>(v8339)
  t608 = extract<39:32>(v8339)
  t609 = extract<31:24>(v8339)
  t610 = extract<23:16>(v8339)
  t611 = extract<15:8>(v8339)
  t612 = extract<63:56>(v8446)
  t613 = extract<55:48>(v8446)
  t614 = extract<47:40>(v8446)
  t615 = extract<39:32>(v8446)
  t616 = extract<31:24>(v8446)
  t617 = extract<23:16>(v8446)
  t618 = extract<15:8>(v8446)
  t619 = extract<63:56>(v8436)
  t620 = extract<55:48>(v8436)
  t621 = extract<47:40>(v8436)
  t622 = extract<39:32>(v8436)
  t623 = extract<31:24>(v8436)
  t624 = extract<23:16>(v8436)
  t625 = extract<15:8>(v8436)
  t626 = extract<63:56>(v8519)
  t627 = extract<55:48>(v8519)
  t628 = extract<47:40>(v8519)
  t629 = extract<39:32>(v8519)
  t630 = extract<31:24>(v8519)
  t631 = extract<23:16>(v8519)
  t632 = extract<15:8>(v8519)
  t633 = extract<63:56>(v8572)
  t634 = extract<55:48>(v8572)
  t635 = extract<47:40>(v8572)
  t636 = extract<39:32>(v8572)
  t637 = extract<31:24>(v8572)
  t638 = extract<23:16>(v8572)
  t639 = extract<15:8>(v8572)
  t640 = extract<63:56>(v8633)
  t641 = extract<55:48>(v8633)
  t642 = extract<47:40>(v8633)
  t643 = extract<39:32>(v8633)
  t644 = extract<31:24>(v8633)
  t645 = extract<23:16>(v8633)
  t646 = extract<15:8>(v8633)
  t647 = concat(v7660, v7661, v7662, v7663, v7664, v7665, v7666, v7667, v7671, v7672, v7673, v7674, v7675, v7676, v7677, v7678)
  t648 = concat(v7745, v7746, v7747, v7748, v7749, v7750, v7751, v7752, v7859, v7860, v7861, v7862, v7863, v7864, v7865, v7866)
  t649 = concat(v8455, v8456, v8457, v8458, v8459, v8460, v8461, v8462, v8466, v8467, v8468, v8469, v8470, v8471, v8472, v8473)
  t650 = extract<7:0>(v8894)
  t651 = (0x2 * extract<7:0>(v8894))
  t652 = (0x3 * extract<7:0>(v8894))
  t653 = (0x4 * extract<7:0>(v8894))
  t654 = (0x5 * extract<7:0>(v8894))
  t655 = (0x6 * extract<7:0>(v8894))
  t656 = (0x7 * extract<7:0>(v8894))
  t657 = (0x8 * extract<7:0>(v8894))
  t658 = (0x9 * extract<7:0>(v8894))
  t659 = (0xa * extract<7:0>(v8894))
  t660 = (0xb * extract<7:0>(v8894))
  t661 = (0xc * extract<7:0>(v8894))
  t662 = (0xd * extract<7:0>(v8894))
  t663 = (0xe * extract<7:0>(v8894))
  t664 = (0xf * extract<7:0>(v8894))
  t665 = (0x10 * extract<7:0>(v8894))
  t666 = (0x11 * extract<7:0>(v8894))
  t667 = (0x12 * extract<7:0>(v8894))
  t668 = (0x13 * extract<7:0>(v8894))
  t669 = (0x14 * extract<7:0>(v8894))
  t670 = (0x15 * extract<7:0>(v8894))
  t671 = (0x16 * extract<7:0>(v8894))
  t672 = (0x17 * extract<7:0>(v8894))
  t673 = (0x18 * extract<7:0>(v8894))
  t674 = (0x19 * extract<7:0>(v8894))
  t675 = (0x1a * extract<7:0>(v8894))
  t676 = (0x1b * extract<7:0>(v8894))
  t677 = (0x1c * extract<7:0>(v8894))
  t678 = (0x1d * extract<7:0>(v8894))
  t679 = (0x1e * extract<7:0>(v8894))
  t680 = (0x1f * extract<7:0>(v8894))
  t681 = (0x20 * extract<7:0>(v8894))
  t682 = (0x21 * extract<7:0>(v8894))
  t683 = (0x22 * extract<7:0>(v8894))
  t684 = (0x23 * extract<7:0>(v8894))
  t685 = (0x24 * extract<7:0>(v8894))
  t686 = (0x25 * extract<7:0>(v8894))
  t687 = (0x26 * extract<7:0>(v8894))
  t688 = (0x27 * extract<7:0>(v8894))
  t689 = (0x28 * extract<7:0>(v8894))
  t690 = (0x29 * extract<7:0>(v8894))
  t691 = (0x2a * extract<7:0>(v8894))
  t692 = (0x2b * extract<7:0>(v8894))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14010d7b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142029edf: mov rbp, rsp
    rbp = v2770;

    // 0x142029ee9: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142029f25: mov rbx, rcx
    rbx = v2839;

    // 0x142029f3c: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142029f58: mov r13, r15
    r13 = v2881;

    // 0x142029f6f: mov r15, rsi
    r15 = v2862;

    // 0x142029f75: mov rsi, r10
    rsi = v2898;

    // 0x142029f92: mov rsi, r15
    rsi = v2896;

    // 0x142029fa9: mov rsi, rdx
    rsi = v2918;

    // 0x142029fac: imul rsi, r13
    rsi = v2951;

    // 0x142029fd0: sub rdx, r8
    rdx = v2983;

    // 0x142029fd3: add rcx, r8
    rcx = v2999;

    // 0x142029fd6: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x142029fe6: add rcx, rdx
    rcx = v3019;

    // 0x14202a000: imul rsi, rdi
    rsi = t1;

    // 0x14202a004: sub rsi, rdx
    rsi = t2;

    // 0x14202a011: add rdi, rsi
    rdi = t3;

    // 0x14202a025: add rsi, rdi
    rsi = v3087;

    // 0x14202a02f: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14202a03a: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14202a04f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14202a05b: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14202a088: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14202a0ae: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14202a0bd: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14202a0c9: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14202a0d8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14202a0e7: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14202a0f6: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14202a120: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14202a14a: mov rdx, r10
    rdx = v2898;

    // 0x14202a15d: imul rsi, r13
    rsi = v3388;

    // 0x14202a183: mov rdx, r10
    rdx = v2898;

    // 0x14202a196: imul rsi, r13
    rsi = v3441;

    // 0x14202a19a: mov r12, r13
    r12 = v2883;

    // 0x14202a1bf: mov rdx, r10
    rdx = v2898;

    // 0x14202a1d2: imul rsi, r13
    rsi = v3496;

    // 0x14202a1e6: mov rcx, qword ptr [rdx + rcx]
    rcx = v3099;

    // 0x14202a1fe: mov rdx, r10
    rdx = v2898;

    // 0x14202a211: imul rsi, r13
    rsi = v3560;

    // 0x14202a225: mov rcx, qword ptr [rdx + rcx]
    rcx = v3099;

    // 0x14202a23d: mov rdx, r10
    rdx = v2898;

    // 0x14202a250: imul rsi, r13
    rsi = v3624;

    // 0x14202a264: mov rcx, qword ptr [rdx + rcx]
    rcx = v3099;

    // 0x14202a27c: mov rdx, r10
    rdx = v2898;

    // 0x14202a28f: imul rsi, r13
    rsi = v3688;

    // 0x14202a2a3: mov rcx, qword ptr [rdx + rcx]
    rcx = v3099;

    // 0x14202a2bb: mov rdx, r10
    rdx = v2898;

    // 0x14202a2ce: imul rsi, r13
    rsi = v3752;

    // 0x14202a2fc: add rcx, rdi
    rcx = v3807;

    // 0x14202a309: mov rdi, qword ptr [rdx + rcx]
    rdi = v3099;

    // 0x14202a314: mov rcx, r15
    rcx = v2896;

    // 0x14202a342: mov r13, rbx
    r13 = v2841;

    // 0x14202a356: mov rdx, r10
    rdx = v2898;

    // 0x14202a369: imul rsi, r12
    rsi = v3919;

    // 0x14202a37a: mov rdx, r8
    rdx = v3209;

    // 0x14202a37d: mov rbx, r8
    rbx = v3209;

    // 0x14202a387: mov r11, r15
    r11 = v2896;

    // 0x14202a3ad: add rax, r8
    rax = v4007;

    // 0x14202a3c1: mov rsi, r10
    rsi = v2898;

    // 0x14202a3e4: mov r15, r12
    r15 = v3453;

    // 0x14202a3e7: imul rdi, r12
    rdi = v4059;

    // 0x14202a404: mov rdi, r13
    rdi = v3885;

    // 0x14202a40b: add rax, rdx
    rax = v4124;

    // 0x14202a42c: mov r13, r9
    r13 = v2792;

    // 0x14202a43f: imul rax, r12
    rax = v4187;

    // 0x14202a449: mov r8, rax
    r8 = v4199;

    // 0x14202a459: mov r12, r14
    r12 = v2860;

    // 0x14202a470: sub rax, rdx
    rax = v4242;

    // 0x14202a48a: add r8, rdx
    r8 = v4279;

    // 0x14202a491: mov r9, rdi
    r9 = v4132;

    // 0x14202a494: add r8, rsi
    r8 = v4287;

    // 0x14202a4d2: imul rax, r15
    rax = v4339;

    // 0x14202a515: add r14, rsi
    r14 = v4372;

    // 0x14202a51c: sub rdx, rsi
    rdx = v4437;

    // 0x14202a52c: mov r8, rax
    r8 = v4478;

    // 0x14202a52f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3250;

    // 0x14202a533: mov rcx, rdi
    rcx = v4488;

    // 0x14202a544: mov rax, rcx
    rax = v4492;

    // 0x14202a54a: mov rsi, rax
    rsi = v4503;

    // 0x14202a57e: add rax, rsi
    rax = v4508;

    // 0x14202a595: lea rcx, [rax + rsi]
    rcx = v4603;

    // 0x14202a599: mov rdi, rcx
    rdi = v4605;

    // 0x14202a59c: sub rcx, r8
    rcx = v4605;

    // 0x14202a5a2: mov r8, rax
    r8 = v4570;

    // 0x14202a601: mov rax, rbx
    rax = v3942;

    // 0x14202a625: sub rdx, rcx
    rdx = v4797;

    // 0x14202a639: add rsi, r8
    rsi = v4733;

    // 0x14202a63c: add rsi, rcx
    rsi = v4831;

    // 0x14202a650: mov rax, qword ptr [rbp - 0x80]
    rax = v3302;

    // 0x14202a654: mov rdi, rax
    rdi = v4860;

    // 0x14202a657: xor rdi, rdx
    rdi = t4;

    // 0x14202a65a: imul rdi, rdx
    rdi = t5;

    // 0x14202a65e: mov rcx, rdi
    rcx = v4871;

    // 0x14202a661: shr rcx, 0x3c
    rcx = t6;

    // 0x14202a665: mov rsi, rdi
    rsi = v4871;

    // 0x14202a668: shr rsi, 0x20
    rsi = t7;

    // 0x14202a66c: shr rsi, cl
    rsi = t8;

    // 0x14202a679: mov r9, rax
    r9 = v4860;

    // 0x14202a67c: mov r11, rax
    r11 = v4860;

    // 0x14202a67f: xor r9, r8
    r9 = t9;

    // 0x14202a682: imul r9, r8
    r9 = t10;

    // 0x14202a686: mov rcx, r9
    rcx = v4913;

    // 0x14202a689: shr rcx, 0x3c
    rcx = t11;

    // 0x14202a68d: mov rax, r9
    rax = v4913;

    // 0x14202a690: shr rax, 0x20
    rax = t12;

    // 0x14202a694: shr rax, cl
    rax = t13;

    // 0x14202a697: xor rsi, rdi
    rsi = t14;

    // 0x14202a69a: imul rsi, rdx
    rsi = t15;

    // 0x14202a69e: xor rax, r9
    rax = t16;

    // 0x14202a6a1: imul rax, r8
    rax = t17;

    // 0x14202a6a5: xor rsi, rax
    rsi = t18;

    // 0x14202a6b2: add rdx, rsi
    rdx = t19;

    // 0x14202a6bf: mov rdi, r11
    rdi = v4904;

    // 0x14202a6c2: xor rdi, rsi
    rdi = t20;

    // 0x14202a6c5: imul rdi, rsi
    rdi = t21;

    // 0x14202a6c9: mov rcx, rdi
    rcx = v4992;

    // 0x14202a6cc: shr rcx, 0x3c
    rcx = t22;

    // 0x14202a6d0: mov r8, rdi
    r8 = v4992;

    // 0x14202a6d3: shr r8, 0x20
    r8 = t23;

    // 0x14202a6d7: shr r8, cl
    r8 = t24;

    // 0x14202a6da: xor r8, rdi
    r8 = t25;

    // 0x14202a6dd: imul r8, rsi
    r8 = t26;

    // 0x14202a6e1: xor r8, rax
    r8 = t27;

    // 0x14202a6ee: xor rdi, r8
    rdi = t28;

    // 0x14202a6fb: mov r8, r11
    r8 = v4904;

    // 0x14202a6fe: xor r8, rsi
    r8 = t29;

    // 0x14202a701: imul r8, rsi
    r8 = t30;

    // 0x14202a705: mov rcx, r8
    rcx = v5059;

    // 0x14202a708: shr rcx, 0x3c
    rcx = t31;

    // 0x14202a70c: mov r9, r8
    r9 = v5059;

    // 0x14202a70f: shr r9, 0x20
    r9 = t32;

    // 0x14202a713: shr r9, cl
    r9 = t33;

    // 0x14202a716: xor r9, r8
    r9 = t34;

    // 0x14202a719: imul r9, rsi
    r9 = t35;

    // 0x14202a71d: xor r9, rax
    r9 = t36;

    // 0x14202a72a: xor rcx, r9
    rcx = t37;

    // 0x14202a72f: or rcx, rdi
    rcx = t38;

    // 0x14202a732: sete sil
    rsi = t39;

    // 0x14202a740: mov r8, r11
    r8 = v4904;

    // 0x14202a743: xor r8, rdi
    r8 = t40;

    // 0x14202a746: imul r8, rdi
    r8 = t41;

    // 0x14202a74a: mov rcx, r8
    rcx = v5142;

    // 0x14202a74d: shr rcx, 0x3c
    rcx = t42;

    // 0x14202a751: mov r10, r8
    r10 = v5142;

    // 0x14202a754: shr r10, 0x20
    r10 = t43;

    // 0x14202a758: shr r10, cl
    r10 = t44;

    // 0x14202a75b: xor r10, r8
    r10 = t45;

    // 0x14202a75e: imul r10, rdi
    r10 = t46;

    // 0x14202a762: xor r10, rax
    r10 = t47;

    // 0x14202a775: sete r14b
    r14 = t48;

    // 0x14202a783: mov r8, r11
    r8 = v4904;

    // 0x14202a786: xor r8, rdi
    r8 = t49;

    // 0x14202a789: imul r8, rdi
    r8 = t50;

    // 0x14202a78d: mov rcx, r8
    rcx = v5219;

    // 0x14202a790: shr rcx, 0x3c
    rcx = t51;

    // 0x14202a794: mov rax, r8
    rax = v5219;

    // 0x14202a797: shr rax, 0x20
    rax = t52;

    // 0x14202a79b: shr rax, cl
    rax = t53;

    // 0x14202a79e: and r14d, esi
    r14 = t54;

    // 0x14202a7a1: imul r14, rdx
    r14 = t55;

    // 0x14202a7a5: xor rax, r8
    rax = t56;

    // 0x14202a7a8: imul rax, rdi
    rax = t57;

    // 0x14202a7b6: mov rsi, r11
    rsi = v4904;

    // 0x14202a7b9: xor rsi, rdx
    rsi = t58;

    // 0x14202a7bc: imul rsi, rdx
    rsi = t59;

    // 0x14202a7c0: mov rcx, rsi
    rcx = v5282;

    // 0x14202a7c3: shr rcx, 0x3c
    rcx = t60;

    // 0x14202a7c7: mov rdi, rsi
    rdi = v5282;

    // 0x14202a7ca: shr rdi, 0x20
    rdi = t61;

    // 0x14202a7ce: shr rdi, cl
    rdi = t62;

    // 0x14202a7d1: xor rdi, rsi
    rdi = t63;

    // 0x14202a7d4: imul rdi, rdx
    rdi = t64;

    // 0x14202a7eb: sub rbx, r14
    rbx = t65;

    // 0x14202a7ee: add rbx, 0xc0fdd
    rbx = t66;

    // 0x14202a806: imul rbx, rcx
    rbx = v5345;

    // 0x14202a80a: xor rdi, rax
    rdi = t67;

    // 0x14202a81c: sete dl
    rdx = t68;

    // 0x14202a81f: mov r8d, edx
    r8 = t69;

    // 0x14202a82f: mov rsi, r11
    rsi = v4904;

    // 0x14202a832: xor rsi, rdx
    rsi = t70;

    // 0x14202a835: imul rsi, rdx
    rsi = t71;

    // 0x14202a839: mov rcx, rsi
    rcx = v5435;

    // 0x14202a83c: shr rcx, 0x3c
    rcx = t72;

    // 0x14202a840: mov rdi, rsi
    rdi = v5435;

    // 0x14202a843: shr rdi, 0x20
    rdi = t73;

    // 0x14202a847: shr rdi, cl
    rdi = t74;

    // 0x14202a84a: xor rdi, rsi
    rdi = t75;

    // 0x14202a84d: imul rdi, rdx
    rdi = t76;

    // 0x14202a851: xor rdi, rax
    rdi = t77;

    // 0x14202a861: sete r9b
    r9 = t78;

    // 0x14202a873: mov rsi, r11
    rsi = v4904;

    // 0x14202a876: xor rsi, rdx
    rsi = t79;

    // 0x14202a879: imul rsi, rdx
    rsi = t80;

    // 0x14202a87d: mov rcx, rsi
    rcx = v5509;

    // 0x14202a880: shr rcx, 0x3c
    rcx = t81;

    // 0x14202a884: mov rdi, rsi
    rdi = v5509;

    // 0x14202a887: shr rdi, 0x20
    rdi = t82;

    // 0x14202a88b: shr rdi, cl
    rdi = t83;

    // 0x14202a88e: xor rdi, rsi
    rdi = t84;

    // 0x14202a891: imul rdi, rdx
    rdi = t85;

    // 0x14202a895: mov edx, r8d
    rdx = t69;

    // 0x14202a898: and dl, r9b
    rdx = t86;

    // 0x14202a89b: and dl, r15b
    rdx = t87;

    // 0x14202a89e: xor rdi, rax
    rdi = t88;

    // 0x14202a8b0: sete sil
    rsi = t89;

    // 0x14202a8b4: mov r10d, esi
    r10 = t90;

    // 0x14202a8c4: mov r9, r11
    r9 = v4904;

    // 0x14202a8c7: mov rdi, r11
    rdi = v4904;

    // 0x14202a8ca: xor rdi, rsi
    rdi = t91;

    // 0x14202a8cd: imul rdi, rsi
    rdi = t92;

    // 0x14202a8d1: mov rcx, rdi
    rcx = v5614;

    // 0x14202a8d4: shr rcx, 0x3c
    rcx = t93;

    // 0x14202a8d8: mov r8, rdi
    r8 = v5614;

    // 0x14202a8db: shr r8, 0x20
    r8 = t94;

    // 0x14202a8df: shr r8, cl
    r8 = t95;

    // 0x14202a8e2: xor r8, rdi
    r8 = t96;

    // 0x14202a8e5: imul r8, rsi
    r8 = t97;

    // 0x14202a8e9: xor r8, rax
    r8 = t98;

    // 0x14202a8f3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3118;

    // 0x14202a8fa: add rax, r14
    rax = t99;

    // 0x14202a904: add r14, rbx
    r14 = t100;

    // 0x14202a907: mov rax, r8
    rax = v5654;

    // 0x14202a90a: sub rax, r14
    rax = t101;

    // 0x14202a917: mov r8, r11
    r8 = v4904;

    // 0x14202a91a: xor r8, rdi
    r8 = t102;

    // 0x14202a91d: imul r8, rdi
    r8 = t103;

    // 0x14202a921: mov rcx, r8
    rcx = v5722;

    // 0x14202a924: shr rcx, 0x3c
    rcx = t104;

    // 0x14202a928: mov rsi, r8
    rsi = v5722;

    // 0x14202a92b: shr rsi, 0x20
    rsi = t105;

    // 0x14202a92f: shr rsi, cl
    rsi = t106;

    // 0x14202a93c: add rcx, rax
    rcx = t107;

    // 0x14202a93f: mov r11, rcx
    r11 = v5753;

    // 0x14202a942: xor rsi, r8
    rsi = t108;

    // 0x14202a945: imul rsi, rdi
    rsi = t109;

    // 0x14202a953: mov r8, r9
    r8 = v5603;

    // 0x14202a956: xor r8, rdi
    r8 = t110;

    // 0x14202a959: imul r8, rdi
    r8 = t111;

    // 0x14202a95d: mov rcx, r8
    rcx = v5785;

    // 0x14202a960: shr rcx, 0x3c
    rcx = t112;

    // 0x14202a964: mov rax, r8
    rax = v5785;

    // 0x14202a967: shr rax, 0x20
    rax = t113;

    // 0x14202a96b: shr rax, cl
    rax = t114;

    // 0x14202a96e: xor rax, r8
    rax = t115;

    // 0x14202a971: imul rax, rdi
    rax = t116;

    // 0x14202a975: movzx ecx, dl
    rcx = t117;

    // 0x14202a978: and ecx, r10d
    rcx = t118;

    // 0x14202a97f: imul r11, rcx
    r11 = t119;

    // 0x14202a98a: mov r8, r12
    r8 = v4227;

    // 0x14202a99a: mov r15, r13
    r15 = v4175;

    // 0x14202a9a1: add r14, r11
    r14 = t120;

    // 0x14202a9ae: sub rdx, r14
    rdx = t121;

    // 0x14202a9bf: mov r12, rdx
    r12 = v5929;

    // 0x14202a9c2: xor rsi, rax
    rsi = t122;

    // 0x14202a9d6: sete r10b
    r10 = t123;

    // 0x14202a9e8: mov rsi, r9
    rsi = v5603;

    // 0x14202a9eb: xor rsi, rdx
    rsi = t124;

    // 0x14202a9ee: imul rsi, rdx
    rsi = t125;

    // 0x14202a9f2: mov rcx, rsi
    rcx = v5973;

    // 0x14202a9f5: shr rcx, 0x3c
    rcx = t126;

    // 0x14202a9f9: mov rdi, rsi
    rdi = v5973;

    // 0x14202a9fc: shr rdi, 0x20
    rdi = t127;

    // 0x14202aa00: shr rdi, cl
    rdi = t128;

    // 0x14202aa03: xor rdi, rsi
    rdi = t129;

    // 0x14202aa06: imul rdi, rdx
    rdi = t130;

    // 0x14202aa0a: xor rdi, rax
    rdi = t131;

    // 0x14202aa1c: sete dl
    rdx = t132;

    // 0x14202aa1f: mov r11d, edx
    r11 = t133;

    // 0x14202aa33: mov rsi, r9
    rsi = v5603;

    // 0x14202aa36: xor rsi, rdx
    rsi = t134;

    // 0x14202aa39: imul rsi, rdx
    rsi = t135;

    // 0x14202aa3d: mov rcx, rsi
    rcx = v6064;

    // 0x14202aa40: shr rcx, 0x3c
    rcx = t136;

    // 0x14202aa44: mov rdi, rsi
    rdi = v6064;

    // 0x14202aa47: shr rdi, 0x20
    rdi = t137;

    // 0x14202aa4b: shr rdi, cl
    rdi = t138;

    // 0x14202aa4e: xor rdi, rsi
    rdi = t139;

    // 0x14202aa51: imul rdi, rdx
    rdi = t140;

    // 0x14202aa55: mov edx, r10d
    rdx = t141;

    // 0x14202aa58: and dl, r11b
    rdx = t142;

    // 0x14202aa5b: and dl, r8b
    rdx = t143;

    // 0x14202aa5e: xor rdi, rax
    rdi = t144;

    // 0x14202aa70: sete sil
    rsi = t145;

    // 0x14202aa74: mov r8d, esi
    r8 = t146;

    // 0x14202aa88: mov rdi, r9
    rdi = v5603;

    // 0x14202aa8b: xor rdi, rsi
    rdi = t147;

    // 0x14202aa8e: imul rdi, rsi
    rdi = t148;

    // 0x14202aa92: mov rcx, rdi
    rcx = v6172;

    // 0x14202aa95: shr rcx, 0x3c
    rcx = t149;

    // 0x14202aa99: mov r13, rdi
    r13 = v6172;

    // 0x14202aa9c: shr r13, 0x20
    r13 = t150;

    // 0x14202aaa0: shr r13, cl
    r13 = t151;

    // 0x14202aaa3: xor r13, rdi
    r13 = t152;

    // 0x14202aaa6: imul r13, rsi
    r13 = t153;

    // 0x14202aaaa: xor r13, rax
    r13 = t154;

    // 0x14202aaad: sub r13, r14
    r13 = t155;

    // 0x14202aab7: sub r13, r12
    r13 = v6219;

    // 0x14202aac4: add r11, r13
    r11 = t156;

    // 0x14202aacd: mov rdi, rax
    rdi = v6258;

    // 0x14202aae1: mov r8, qword ptr [rbp - 0x50]
    r8 = v3250;

    // 0x14202aae5: mov rsi, r8
    rsi = v6280;

    // 0x14202aae8: xor rsi, rdx
    rsi = v6278;

    // 0x14202aaef: mov rcx, rsi
    rcx = v6291;

    // 0x14202aaf6: mov rax, rsi
    rax = v6291;

    // 0x14202ab0f: add rcx, r14
    rcx = v5898;

    // 0x14202ab1c: sub r10, rcx
    r10 = t157;

    // 0x14202ab30: mov rdx, r8
    rdx = v6280;

    // 0x14202ab33: mov r9, r8
    r9 = v6280;

    // 0x14202ab36: xor rdx, rdi
    rdx = v6366;

    // 0x14202ab3d: mov rcx, rdx
    rcx = v6379;

    // 0x14202ab44: mov rsi, rdx
    rsi = v6379;

    // 0x14202ab6f: mov rax, r9
    rax = v6370;

    // 0x14202ab72: mov r13, r9
    r13 = v6370;

    // 0x14202ab75: xor rax, r8
    rax = v6435;

    // 0x14202ab7c: mov rcx, rax
    rcx = v6448;

    // 0x14202ab83: mov rdi, rax
    rdi = v6448;

    // 0x14202aba7: mov r9, qword ptr [rbp - 0x28]
    r9 = v4299;

    // 0x14202abc6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4019;

    // 0x14202abca: mov rax, qword ptr [rax + rcx]
    rax = v3829;

    // 0x14202abdc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4138;

    // 0x14202abe0: mov rax, qword ptr [rax + rcx]
    rax = v3829;

    // 0x14202abf5: mov rdi, r13
    rdi = v6439;

    // 0x14202abf8: mov r15, r13
    r15 = v6439;

    // 0x14202abfb: xor rdi, rdx
    rdi = v6575;

    // 0x14202ac02: mov rcx, rdi
    rcx = v6588;

    // 0x14202ac09: mov r8, rdi
    r8 = v6588;

    // 0x14202ac1d: mov r12, qword ptr [rbp - 0x10]
    r12 = v4301;

    // 0x14202ac29: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4449;

    // 0x14202ac2d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4555;

    // 0x14202ac34: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4839;

    // 0x14202ac66: mov r12, rcx
    r12 = v6692;

    // 0x14202ac73: mov r13, r15
    r13 = v6579;

    // 0x14202ac76: mov rdx, r15
    rdx = v6579;

    // 0x14202ac79: xor rdx, rax
    rdx = v6701;

    // 0x14202ac80: mov rcx, rdx
    rcx = v6714;

    // 0x14202ac87: mov rdi, rdx
    rdi = v6714;

    // 0x14202ac9b: sub rdi, r14
    rdi = t158;

    // 0x14202ac9e: sub rdi, qword ptr [rbp - 0xa8]
    rdi = v6761;

    // 0x14202aca5: sub rdi, r11
    rdi = v6769;

    // 0x14202aca8: sub rdi, r10
    rdi = v6777;

    // 0x14202acb5: add rax, rdi
    rax = t159;

    // 0x14202acb8: add rbx, qword ptr [rbp - 0x98]
    rbx = t160;

    // 0x14202acbf: add rbx, qword ptr [rbp - 0xb8]
    rbx = t161;

    // 0x14202acc6: add rbx, qword ptr [rbp - 0xb0]
    rbx = v6811;

    // 0x14202accd: add rbx, r10
    rbx = v6819;

    // 0x14202acda: add rcx, rbx
    rcx = t162;

    // 0x14202ace1: add rcx, rax
    rcx = v6837;

    // 0x14202ace4: mov r11, qword ptr [rbp - 0x108]
    r11 = v2673;

    // 0x14202acf8: mov rax, qword ptr [rbp - 0x110]
    rax = v3027;

    // 0x14202acff: imul rsi, rax
    rsi = t163;

    // 0x14202ad0d: mov rdi, rax
    rdi = v6872;

    // 0x14202ad10: imul rdi, rdx
    rdi = t164;

    // 0x14202ad17: imul rdx, rax
    rdx = t165;

    // 0x14202ad1b: mov r14, qword ptr [rbp - 0x70]
    r14 = v5830;

    // 0x14202ad1f: mov rax, r14
    rax = v6897;

    // 0x14202ad22: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5366;

    // 0x14202ad26: or rax, rbx
    rax = t166;

    // 0x14202ad29: mov r15, qword ptr [rbp - 0x10]
    r15 = v6621;

    // 0x14202ad2d: lea r8, [r15 + rdi]
    r8 = v6882;

    // 0x14202ad31: imul r8, rax
    r8 = t167;

    // 0x14202ad35: mov r10, qword ptr [rbp - 0x88]
    r10 = v6258;

    // 0x14202ad3c: or r10, qword ptr [rbp - 0x90]
    r10 = v5916;

    // 0x14202ad43: sub rdi, r8
    rdi = t168;

    // 0x14202ad46: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4175;

    // 0x14202ad50: mov r9, qword ptr [rbp - 0x20]
    r9 = v6543;

    // 0x14202ad57: add r9, rdi
    r9 = t169;

    // 0x14202ad5a: lea rcx, [rdi + r13]
    rcx = v6927;

    // 0x14202ad62: sub rdx, r8
    rdx = t170;

    // 0x14202ad65: sub rdx, rcx
    rdx = v6975;

    // 0x14202ad68: add r8, rsi
    r8 = t171;

    // 0x14202ad6b: sub r9, rcx
    r9 = v6961;

    // 0x14202ad6e: add r8, rcx
    r8 = v6991;

    // 0x14202ad71: mov r13, qword ptr [rbp - 0x68]
    r13 = v6515;

    // 0x14202ad79: sub rdx, r9
    rdx = v6983;

    // 0x14202ad7c: add r8, r9
    r8 = v7007;

    // 0x14202ad83: add r8, rdx
    r8 = v7029;

    // 0x14202ad86: mov r9, r11
    r9 = v6857;

    // 0x14202ad8d: mov rcx, r10
    rcx = v6920;

    // 0x14202ad90: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3131;

    // 0x14202ada9: add rdx, rdi
    rdx = v7064;

    // 0x14202adac: mov rsi, r15
    rsi = v6910;

    // 0x14202adaf: sub rsi, rdi
    rsi = t172;

    // 0x14202adc0: add rsi, rdi
    rsi = v7086;

    // 0x14202adc3: mov rcx, r13
    rcx = v7015;

    // 0x14202adca: add rdx, rsi
    rdx = v7076;

    // 0x14202adcd: sub rdi, rsi
    rdi = v7096;

    // 0x14202add4: add rdi, rdx
    rdi = v7114;

    // 0x14202addb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3144;

    // 0x14202addf: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3829;

    // 0x14202ade9: mov rsi, r10
    rsi = v6920;

    // 0x14202adec: or rsi, rbx
    rsi = v6901;

    // 0x14202adef: mov r15, rbx
    r15 = v6901;

    // 0x14202adf2: or rcx, r12
    rcx = v6699;

    // 0x14202adf9: mov r8, rcx
    r8 = v7176;

    // 0x14202adfc: or r8, r14
    r8 = v6897;

    // 0x14202adff: or r8, rsi
    r8 = t173;

    // 0x14202ae02: imul rdx, r8
    rdx = t174;

    // 0x14202ae0a: add rdx, rdi
    rdx = t175;

    // 0x14202ae1b: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3157;

    // 0x14202ae22: imul rdx, rdi
    rdx = t176;

    // 0x14202ae26: mov r11, qword ptr [rbp - 0x18]
    r11 = v6560;

    // 0x14202ae2a: sub rdi, r11
    rdi = t177;

    // 0x14202ae2d: imul rax, rdi
    rax = t178;

    // 0x14202ae31: sub rdx, r11
    rdx = t179;

    // 0x14202ae34: sub rdx, rax
    rdx = t180;

    // 0x14202ae37: sub rdi, rax
    rdi = t181;

    // 0x14202ae3a: add rax, r11
    rax = t182;

    // 0x14202ae41: add rax, rdx
    rax = v7290;

    // 0x14202ae44: sub rdi, rdx
    rdi = v7282;

    // 0x14202ae4b: add rdi, rax
    rdi = v7302;

    // 0x14202ae52: mov rax, qword ptr [rbp - 0x138]
    rax = v3170;

    // 0x14202ae59: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3718;

    // 0x14202ae60: sub rax, rdx
    rax = t183;

    // 0x14202ae63: imul rax, r8
    rax = t184;

    // 0x14202ae67: add rax, rdx
    rax = t185;

    // 0x14202ae83: mov dil, byte ptr [rbp - 2]
    rdi = t186;

    // 0x14202ae87: or dil, byte ptr [rbp - 5]
    rdi = t187;

    // 0x14202ae8e: mov bl, byte ptr [rbp - 3]
    rbx = t188;

    // 0x14202ae91: or bl, dl
    rbx = t189;

    // 0x14202ae93: or dil, bl
    rdi = t190;

    // 0x14202ae99: and dl, dil
    rdx = t191;

    // 0x14202ae9c: movzx edx, dl
    rdx = t192;

    // 0x14202aea3: or rcx, rdx
    rcx = v7425;

    // 0x14202aea6: imul rax, rcx
    rax = t193;

    // 0x14202aeaa: add rax, qword ptr [rbp - 0xf0]
    rax = t194;

    // 0x14202aec2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3196;

    // 0x14202aed1: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3183;

    // 0x14202aedb: mov eax, dword ptr [rbp - 0x5c]
    rax = t195;

    // 0x14202aede: and al, byte ptr [rbp - 6]
    rax = t196;

    // 0x14202aee1: and al, byte ptr [rbp - 0xd0]
    rax = t197;

    // 0x14202aee7: movzx eax, al
    rax = t198;

    // 0x14202aeea: mov r11d, dword ptr [rbp - 0x60]
    r11 = t199;

    // 0x14202aeee: and r11d, eax
    r11 = t200;

    // 0x14202aef1: mov eax, dword ptr [rbp - 0x54]
    rax = t201;

    // 0x14202aef4: and al, byte ptr [rbp - 4]
    rax = t202;

    // 0x14202aef7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4227;

    // 0x14202aefe: and al, cl
    rax = t203;

    // 0x14202af03: mov r8d, dword ptr [rbp - 0x58]
    r8 = t204;

    // 0x14202af0a: mov rax, qword ptr [rbp - 0x48]
    rax = v4175;

    // 0x14202af13: or ecx, r11d
    rcx = t205;

    // 0x14202af16: mov r11, qword ptr [rbp - 0x28]
    r11 = v4299;

    // 0x14202af24: or ecx, r11d
    rcx = t205;

    // 0x14202af27: or ecx, r8d
    rcx = t205;

    // 0x14202af2a: imul rdi, rcx
    rdi = t206;

    // 0x14202af2e: mov rax, rcx
    rax = v7615;

    // 0x14202af31: mul rdx
    rax = t207;
    rdx = t208;

    // 0x14202af34: add rdx, rdi
    rdx = t209;

    // 0x14202af37: add rax, rbx
    rax = t210;

    // 0x14202af3a: adc rdx, r13
    rdx = t211;

    // 0x14202af3d: mov rdi, r9
    rdi = v7049;

    // 0x14202af58: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3224;

    // 0x14202af67: mov rax, qword ptr [rbp - 0x158]
    rax = v3211;

    // 0x14202af71: imul rax, rcx
    rax = t212;

    // 0x14202af75: mov rbx, rax
    rbx = v7707;

    // 0x14202af78: mov rax, rcx
    rax = v7615;

    // 0x14202af7b: mul rdx
    rax = t213;
    rdx = t214;

    // 0x14202af7e: add rdx, rbx
    rdx = t215;

    // 0x14202af81: add rax, r9
    rax = t216;

    // 0x14202af84: adc rdx, r11
    rdx = t217;

    // 0x14202af8e: mov rdx, r10
    rdx = v6920;

    // 0x14202af91: mov r15, qword ptr [rbp - 0x160]
    r15 = v3237;

    // 0x14202afaa: add rcx, r15
    rcx = v7757;

    // 0x14202afad: mov r8, qword ptr [rbp - 0x20]
    r8 = v6543;

    // 0x14202afb1: mov r11, r8
    r11 = v7777;

    // 0x14202b002: sub r9, r15
    r9 = t218;

    // 0x14202b009: add r9, rax
    r9 = v7883;

    // 0x14202b00c: add r9, r12
    r9 = t219;

    // 0x14202b00f: mov r14, qword ptr [rbp - 0x68]
    r14 = v6515;

    // 0x14202b017: add rcx, r9
    rcx = v7769;

    // 0x14202b01a: sub rax, r9
    rax = v7879;

    // 0x14202b01d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6699;

    // 0x14202b025: add rax, rcx
    rax = v7920;

    // 0x14202b039: mov rax, qword ptr [rbp - 0xf8]
    rax = v4733;

    // 0x14202b044: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3250;

    // 0x14202b048: sub rax, rdx
    rax = v7963;

    // 0x14202b04b: mov r15, qword ptr [rbp - 0x78]
    r15 = v5366;

    // 0x14202b04f: imul rax, r15
    rax = v7971;

    // 0x14202b053: add rdx, rax
    rdx = v7981;

    // 0x14202b059: mov r9, rdx
    r9 = v7985;

    // 0x14202b05c: mov r11, qword ptr [rbp - 0x70]
    r11 = v5830;

    // 0x14202b060: imul rcx, r11
    rcx = t220;

    // 0x14202b06e: mov r13, qword ptr [rbp - 0x48]
    r13 = v4175;

    // 0x14202b078: add r9, rcx
    r9 = t221;

    // 0x14202b07b: add rax, rcx
    rax = t222;

    // 0x14202b07e: sub rdx, rcx
    rdx = t223;

    // 0x14202b081: neg rax
    rax = t224;

    // 0x14202b088: sub rdx, r10
    rdx = v8044;

    // 0x14202b095: add rcx, rdx
    rcx = t225;

    // 0x14202b098: add r9, r10
    r9 = v8028;

    // 0x14202b09b: sub rax, r10
    rax = v8052;

    // 0x14202b0a2: add r9, rcx
    r9 = v8082;

    // 0x14202b0a5: sub rax, rcx
    rax = v8090;

    // 0x14202b0ac: add rax, r9
    rax = v8102;

    // 0x14202b0b6: mov rax, qword ptr [rbp - 0x180]
    rax = v3263;

    // 0x14202b0bd: sub rax, r8
    rax = t226;

    // 0x14202b0c0: mov r9, qword ptr [rbp - 0x38]
    r9 = v7203;

    // 0x14202b0c4: imul rax, r9
    rax = t227;

    // 0x14202b0c8: add rax, r8
    rax = t228;

    // 0x14202b0d2: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3276;

    // 0x14202b0d9: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3590;

    // 0x14202b0e0: sub rdx, rcx
    rdx = t229;

    // 0x14202b0e3: or rsi, r11
    rsi = t230;

    // 0x14202b0e6: mov r10, r11
    r10 = v8003;

    // 0x14202b0e9: imul rsi, rdx
    rsi = t231;

    // 0x14202b0ed: mov r11, qword ptr [rbp - 0x10]
    r11 = v6621;

    // 0x14202b0f1: mov rax, r11
    rax = v8201;

    // 0x14202b0f7: add rcx, rsi
    rcx = t232;

    // 0x14202b0fa: sub rax, rsi
    rax = t233;

    // 0x14202b0fd: sub rdx, rsi
    rdx = t234;

    // 0x14202b104: add rcx, rax
    rcx = v8213;

    // 0x14202b107: sub rdx, rax
    rdx = v8229;

    // 0x14202b10e: add rdx, rcx
    rdx = v8241;

    // 0x14202b118: mov rax, qword ptr [rbp - 0x190]
    rax = v3289;

    // 0x14202b11f: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3526;

    // 0x14202b126: sub rax, rcx
    rax = t235;

    // 0x14202b129: imul rax, r9
    rax = t236;

    // 0x14202b12d: add rax, rcx
    rax = t237;

    // 0x14202b137: mov rax, qword ptr [rbp - 0x80]
    rax = v3302;

    // 0x14202b13b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3654;

    // 0x14202b142: sub rax, rcx
    rax = t238;

    // 0x14202b145: imul rax, r9
    rax = t239;

    // 0x14202b149: add rax, rcx
    rax = t240;

    // 0x14202b14c: mov r8, rax
    r8 = v8331;

    // 0x14202b15c: mov r9, qword ptr [rbp - 0x198]
    r9 = v3328;

    // 0x14202b170: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3315;

    // 0x14202b191: mov r8, qword ptr [rbp - 0x40]
    r8 = v7425;

    // 0x14202b195: or r8, qword ptr [rbp - 0x28]
    r8 = v8401;

    // 0x14202b19d: imul r8, rdx
    r8 = t241;

    // 0x14202b1a1: add r8, rax
    r8 = t242;

    // 0x14202b1a4: adc rsi, rcx
    rsi = t243;

    // 0x14202b1b1: add rax, r8
    rax = t244;

    // 0x14202b1be: adc rcx, rsi
    rcx = t245;

    // 0x14202b1cf: mov r12, rdi
    r12 = v7657;

    // 0x14202b1d2: mov al, byte ptr [rbp - 1]
    rax = t246;

    // 0x14202b1d5: or al, byte ptr [rbp - 7]
    rax = t247;

    // 0x14202b1d8: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3341;

    // 0x14202b1df: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6560;

    // 0x14202b1e3: sub rcx, rdx
    rcx = t248;

    // 0x14202b1ec: or rax, rbx
    rax = v8501;

    // 0x14202b1ef: imul rax, rcx
    rax = v8491;

    // 0x14202b1f3: add rax, rdx
    rax = t249;

    // 0x14202b1fd: mov rax, qword ptr [rbp - 0xe8]
    rax = v5654;

    // 0x14202b204: add rax, qword ptr [rbp - 0xa0]
    rax = t250;

    // 0x14202b20b: sub rax, r11
    rax = v8540;

    // 0x14202b20e: mov rcx, rax
    rcx = v8548;

    // 0x14202b21b: add rax, rcx
    rax = t251;

    // 0x14202b21e: imul rax, r10
    rax = t252;

    // 0x14202b222: add rax, r11
    rax = v8568;

    // 0x14202b257: mov r9, qword ptr [rbp - 0x128]
    r9 = v3209;

    // 0x14202b261: add rax, qword ptr [rbp - 0x98]
    rax = t253;

    // 0x14202b279: imul rax, r15
    rax = v8652;

    // 0x14202b287: imul r8, r15
    r8 = v8658;

    // 0x14202b298: imul rcx, r10
    rcx = t254;

    // 0x14202b29c: sub r8, rcx
    r8 = t255;

    // 0x14202b2a9: add rdx, r8
    rdx = t256;

    // 0x14202b2b4: sub r8, rdx
    r8 = v8678;

    // 0x14202b2c1: add rsi, r8
    rsi = t257;

    // 0x14202b2cc: sub r8, rsi
    r8 = v8700;

    // 0x14202b2d9: add rdi, r8
    rdi = t258;

    // 0x14202b2e0: sub r8, rdi
    r8 = v8722;

    // 0x14202b2e3: mov r10, r8
    r10 = v8744;

    // 0x14202b2f0: add r8, r10
    r8 = t259;

    // 0x14202b2fa: add rax, rcx
    rax = t260;

    // 0x14202b2fd: add rax, rdx
    rax = v8776;

    // 0x14202b300: add rax, rsi
    rax = v8784;

    // 0x14202b303: add rax, rdi
    rax = v8792;

    // 0x14202b306: add rax, r8
    rax = v8800;

    // 0x14202b309: add rax, qword ptr [r12]
    rax = t261;

    // 0x14202b317: add rcx, rax
    rcx = t262;

    // 0x14202b321: pop rbp
    rbp = v2057;

    // 0x14044e620: mov rsp, r12
    rsp = v8476;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7041;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7134;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7225;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7322;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7357;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = t263;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t264;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7942;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8122;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8157;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8261;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8296;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8339;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t265;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8519;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044e630: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x1404126b8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14010d7c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010d7d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142029ede: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142029efb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xebec57ea59d735f5;

    // 0x142029efe: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x142029f0c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfabeb4b20baa0c4f;

    // 0x142029f1f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xebec57ea59d735f6;

    // 0x142029f35: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfabeb4b20baa0c50;

    // 0x142029f51: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2b2543dbcb350d44;

    // 0x142029fdb: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t350;
    *(uint8_t*)0x7fff001fed26 = t351;
    *(uint8_t*)0x7fff001fed25 = t352;
    *(uint8_t*)0x7fff001fed24 = t353;
    *(uint8_t*)0x7fff001fed23 = t354;
    *(uint8_t*)0x7fff001fed22 = t355;
    *(uint8_t*)0x7fff001fed21 = t356;
    *(uint64_t*)0x7fff001fed20 = v3027;

    // 0x14202a028: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x14202a033: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xe9;
    *(uint8_t*)0x7fff001fed96 = 0xd0;
    *(uint8_t*)0x7fff001fed95 = 0xc2;
    *(uint8_t*)0x7fff001fed94 = 0xbe;
    *(uint8_t*)0x7fff001fed93 = 0xd3;
    *(uint8_t*)0x7fff001fed92 = 0x12;
    *(uint8_t*)0x7fff001fed91 = 0x6f;
    *(uint64_t*)0x7fff001fed90 = v3118;

    // 0x14202a03f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t357;
    *(uint8_t*)0x7fff001fed16 = t358;
    *(uint8_t*)0x7fff001fed15 = t359;
    *(uint8_t*)0x7fff001fed14 = t360;
    *(uint8_t*)0x7fff001fed13 = t361;
    *(uint8_t*)0x7fff001fed12 = t362;
    *(uint8_t*)0x7fff001fed11 = t363;
    *(uint64_t*)0x7fff001fed10 = v3131;

    // 0x14202a04b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3144;

    // 0x14202a054: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t364;
    *(uint8_t*)0x7fff001fed06 = t365;
    *(uint8_t*)0x7fff001fed05 = t366;
    *(uint8_t*)0x7fff001fed04 = t367;
    *(uint8_t*)0x7fff001fed03 = t368;
    *(uint8_t*)0x7fff001fed02 = t369;
    *(uint8_t*)0x7fff001fed01 = t370;
    *(uint64_t*)0x7fff001fed00 = v3157;

    // 0x14202a063: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t371;
    *(uint8_t*)0x7fff001fecfe = t372;
    *(uint8_t*)0x7fff001fecfd = t373;
    *(uint8_t*)0x7fff001fecfc = t374;
    *(uint8_t*)0x7fff001fecfb = t375;
    *(uint8_t*)0x7fff001fecfa = t376;
    *(uint8_t*)0x7fff001fecf9 = t377;
    *(uint64_t*)0x7fff001fecf8 = v3170;

    // 0x14202a072: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3183;

    // 0x14202a081: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3196;

    // 0x14202a098: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3211;

    // 0x14202a0a7: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3224;

    // 0x14202a0b6: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t378;
    *(uint8_t*)0x7fff001fecd6 = t379;
    *(uint8_t*)0x7fff001fecd5 = t380;
    *(uint8_t*)0x7fff001fecd4 = t381;
    *(uint8_t*)0x7fff001fecd3 = t382;
    *(uint8_t*)0x7fff001fecd2 = t383;
    *(uint8_t*)0x7fff001fecd1 = t384;
    *(uint64_t*)0x7fff001fecd0 = v3237;

    // 0x14202a0c5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3250;

    // 0x14202a0d1: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t385;
    *(uint8_t*)0x7fff001fecb6 = t386;
    *(uint8_t*)0x7fff001fecb5 = t387;
    *(uint8_t*)0x7fff001fecb4 = t388;
    *(uint8_t*)0x7fff001fecb3 = t389;
    *(uint8_t*)0x7fff001fecb2 = t390;
    *(uint8_t*)0x7fff001fecb1 = t391;
    *(uint64_t*)0x7fff001fecb0 = v3263;

    // 0x14202a0e0: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t392;
    *(uint8_t*)0x7fff001fecae = t393;
    *(uint8_t*)0x7fff001fecad = t394;
    *(uint8_t*)0x7fff001fecac = t395;
    *(uint8_t*)0x7fff001fecab = t396;
    *(uint8_t*)0x7fff001fecaa = t397;
    *(uint8_t*)0x7fff001feca9 = t398;
    *(uint64_t*)0x7fff001feca8 = v3276;

    // 0x14202a0ef: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t399;
    *(uint8_t*)0x7fff001feca6 = t400;
    *(uint8_t*)0x7fff001feca5 = t401;
    *(uint8_t*)0x7fff001feca4 = t402;
    *(uint8_t*)0x7fff001feca3 = t403;
    *(uint8_t*)0x7fff001feca2 = t404;
    *(uint8_t*)0x7fff001feca1 = t405;
    *(uint64_t*)0x7fff001feca0 = v3289;

    // 0x14202a0fe: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t406;
    *(uint8_t*)0x7fff001fedb6 = t407;
    *(uint8_t*)0x7fff001fedb5 = t408;
    *(uint8_t*)0x7fff001fedb4 = t409;
    *(uint8_t*)0x7fff001fedb3 = t410;
    *(uint8_t*)0x7fff001fedb2 = t411;
    *(uint8_t*)0x7fff001fedb1 = t412;
    *(uint64_t*)0x7fff001fedb0 = v3302;

    // 0x14202a10a: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3315;

    // 0x14202a119: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3328;

    // 0x14202a128: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t413;
    *(uint8_t*)0x7fff001fec8e = t414;
    *(uint8_t*)0x7fff001fec8d = t415;
    *(uint8_t*)0x7fff001fec8c = t416;
    *(uint8_t*)0x7fff001fec8b = t417;
    *(uint8_t*)0x7fff001fec8a = t418;
    *(uint8_t*)0x7fff001fec89 = t419;
    *(uint64_t*)0x7fff001fec88 = v3341;

    // 0x14202a139: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec70 = v3099;

    // 0x14202a1ea: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xeb;
    *(uint8_t*)0x7fff001fecbe = 0xfb;
    *(uint8_t*)0x7fff001fecbd = 0xfc;
    *(uint8_t*)0x7fff001fecbc = 0x51;
    *(uint8_t*)0x7fff001fecbb = 0xcf;
    *(uint8_t*)0x7fff001fecba = 0xa6;
    *(uint8_t*)0x7fff001fecb9 = 0xea;
    *(uint64_t*)0x7fff001fecb8 = v3526;

    // 0x14202a229: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xeb;
    *(uint8_t*)0x7fff001fecce = 0xfb;
    *(uint8_t*)0x7fff001feccd = 0xfc;
    *(uint8_t*)0x7fff001feccc = 0x51;
    *(uint8_t*)0x7fff001feccb = 0xcf;
    *(uint8_t*)0x7fff001fecca = 0xa6;
    *(uint8_t*)0x7fff001fecc9 = 0xea;
    *(uint64_t*)0x7fff001fecc8 = v3590;

    // 0x14202a268: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xeb;
    *(uint8_t*)0x7fff001fecc6 = 0xfb;
    *(uint8_t*)0x7fff001fecc5 = 0xfc;
    *(uint8_t*)0x7fff001fecc4 = 0x51;
    *(uint8_t*)0x7fff001fecc3 = 0xcf;
    *(uint8_t*)0x7fff001fecc2 = 0xa6;
    *(uint8_t*)0x7fff001fecc1 = 0xea;
    *(uint64_t*)0x7fff001fecc0 = v3654;

    // 0x14202a2a7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xeb;
    *(uint8_t*)0x7fff001fed1e = 0xfb;
    *(uint8_t*)0x7fff001fed1d = 0xfc;
    *(uint8_t*)0x7fff001fed1c = 0x51;
    *(uint8_t*)0x7fff001fed1b = 0xcf;
    *(uint8_t*)0x7fff001fed1a = 0xa6;
    *(uint8_t*)0x7fff001fed19 = 0xea;
    *(uint64_t*)0x7fff001fed18 = v3718;

    // 0x14202a30d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xeb;
    *(uint8_t*)0x7fff001fed36 = 0xfb;
    *(uint8_t*)0x7fff001fed35 = 0xfc;
    *(uint8_t*)0x7fff001fed34 = 0x51;
    *(uint8_t*)0x7fff001fed33 = 0xcf;
    *(uint8_t*)0x7fff001fed32 = 0xa6;
    *(uint8_t*)0x7fff001fed31 = 0xea;
    *(uint64_t*)0x7fff001fed30 = v3829;

    // 0x14202a345: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fec77 = 0xeb;
    *(uint8_t*)0x7fff001fec76 = 0xfb;
    *(uint8_t*)0x7fff001fec75 = 0xfc;
    *(uint8_t*)0x7fff001fec74 = 0x51;
    *(uint8_t*)0x7fff001fec73 = 0xcf;
    *(uint8_t*)0x7fff001fec72 = 0xa6;
    *(uint8_t*)0x7fff001fec71 = 0xea;
    *(uint64_t*)0x7fff001fec70 = v3829;

    // 0x14202a380: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3209;

    // 0x14202a3b0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4019;

    // 0x14202a40e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4138;

    // 0x14202a480: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3955;

    // 0x14202a497: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4301;

    // 0x14202a4f1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x3b;
    *(uint8_t*)0x7fff001fed46 = 0x47;
    *(uint8_t*)0x7fff001fed45 = 0x3d;
    *(uint8_t*)0x7fff001fed44 = 0xef;
    *(uint8_t*)0x7fff001fed43 = 0x7b;
    *(uint8_t*)0x7fff001fed42 = 0x6c;
    *(uint8_t*)0x7fff001fed41 = 0x90;
    *(uint64_t*)0x7fff001fed40 = v4389;

    // 0x14202a518: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4449;

    // 0x14202a56f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4299;

    // 0x14202a577: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4555;

    // 0x14202a5c7: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14202a5cf: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14202a607: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x10;
    *(uint8_t*)0x7fff001fed3e = 0x3c;
    *(uint8_t*)0x7fff001fed3d = 0x1a;
    *(uint8_t*)0x7fff001fed3c = 0xe4;
    *(uint8_t*)0x7fff001fed3b = 0x31;
    *(uint8_t*)0x7fff001fed3a = 0x3b;
    *(uint8_t*)0x7fff001fed39 = 0xca;
    *(uint64_t*)0x7fff001fed38 = v4733;

    // 0x14202a63f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x10;
    *(uint8_t*)0x7fff001fed6e = 0x3c;
    *(uint8_t*)0x7fff001fed6d = 0x1a;
    *(uint8_t*)0x7fff001fed6c = 0xe4;
    *(uint8_t*)0x7fff001fed6b = 0x31;
    *(uint8_t*)0x7fff001fed6a = 0x3b;
    *(uint8_t*)0x7fff001fed69 = 0xca;
    *(uint64_t*)0x7fff001fed68 = v4839;

    // 0x14202a772: cmp r10, rax
    *(bytes<0>*)<sym> = t420;

    // 0x14202a79e: and r14d, esi
    *(bytes<0>*)<sym> = t421;

    // 0x14202a7de: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x32;

    // 0x14202a7f8: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4084;

    // 0x14202a802: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5366;

    // 0x14202a819: cmp rdi, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x14202a81f: mov r8d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x14202a822: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = t424;
    *(uint32_t*)0x7fff001fedd0 = t423;

    // 0x14202a85e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x14202a865: mov byte ptr [rbp - 6], r9b
    *(uint8_t*)0x7fff001fee2a = t426;
    *(uint8_t*)0x7fff001fee2a = t426;

    // 0x14202a8ad: cmp rdi, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x14202a8b4: mov r10d, esi
    *(bytes<0>*)<sym> = t428;

    // 0x14202a8b7: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t429;
    *(uint32_t*)0x7fff001fedd4 = t428;

    // 0x14202a8ec: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t430;
    *(uint8_t*)0x7fff001fed4e = t431;
    *(uint8_t*)0x7fff001fed4d = t432;
    *(uint8_t*)0x7fff001fed4c = t433;
    *(uint8_t*)0x7fff001fed4b = t434;
    *(uint8_t*)0x7fff001fed4a = t435;
    *(uint8_t*)0x7fff001fed49 = t436;
    *(uint64_t*)0x7fff001fed48 = v5654;

    // 0x14202a8fd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t437;
    *(uint8_t*)0x7fff001fed9e = t438;
    *(uint8_t*)0x7fff001fed9d = t439;
    *(uint8_t*)0x7fff001fed9c = t440;
    *(uint8_t*)0x7fff001fed9b = t441;
    *(uint8_t*)0x7fff001fed9a = t442;
    *(uint8_t*)0x7fff001fed99 = t443;
    *(uint64_t*)0x7fff001fed98 = v5674;

    // 0x14202a975: movzx ecx, dl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x14202a978: and ecx, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x14202a97b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t447;
    *(uint8_t*)0x7fff001fedc6 = t448;
    *(uint8_t*)0x7fff001fedc5 = t449;
    *(uint8_t*)0x7fff001fedc4 = t450;
    *(uint8_t*)0x7fff001fedc3 = t451;
    *(uint8_t*)0x7fff001fedc2 = t452;
    *(uint8_t*)0x7fff001fedc1 = t453;
    *(uint64_t*)0x7fff001fedc0 = v5830;

    // 0x14202a983: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v5848;

    // 0x14202a98d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4227;

    // 0x14202a99d: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x7d;
    *(uint8_t*)0x7fff001fedee = 0x78;
    *(uint8_t*)0x7fff001feded = 0x1c;
    *(uint8_t*)0x7fff001fedec = 0xdd;
    *(uint8_t*)0x7fff001fedeb = 0xee;
    *(uint8_t*)0x7fff001fedea = 0xf;
    *(uint8_t*)0x7fff001fede9 = 0xa9;
    *(uint64_t*)0x7fff001fede8 = v4175;

    // 0x14202a9b4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5916;

    // 0x14202a9cf: cmp rsi, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x14202a9d2: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t462;
    *(uint8_t*)0x7fff001fee2b = t462;

    // 0x14202a9da: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t463;
    *(uint8_t*)0x7fff001fee2c = t463;

    // 0x14202aa19: cmp rdi, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x14202aa1f: mov r11d, edx
    *(bytes<0>*)<sym> = t465;

    // 0x14202aa22: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t466;
    *(uint32_t*)0x7fff001fedd8 = t465;

    // 0x14202aa25: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t467;
    *(uint8_t*)0x7fff001fee2d = t467;

    // 0x14202aa55: mov edx, r10d
    *(bytes<0>*)<sym> = t468;

    // 0x14202aa6d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x14202aa74: mov r8d, esi
    *(bytes<0>*)<sym> = t470;

    // 0x14202aa77: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t471;
    *(uint32_t*)0x7fff001feddc = t470;

    // 0x14202aa7a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t472;
    *(uint8_t*)0x7fff001fee2e = t472;

    // 0x14202aab0: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5933;

    // 0x14202aad0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6258;

    // 0x14202ab08: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6324;

    // 0x14202abb1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6515;

    // 0x14202abce: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xeb;
    *(uint8_t*)0x7fff001fee16 = 0xfb;
    *(uint8_t*)0x7fff001fee15 = 0xfc;
    *(uint8_t*)0x7fff001fee14 = 0x51;
    *(uint8_t*)0x7fff001fee13 = 0xcf;
    *(uint8_t*)0x7fff001fee12 = 0xa6;
    *(uint8_t*)0x7fff001fee11 = 0xea;
    *(uint64_t*)0x7fff001fee10 = v6543;

    // 0x14202abe4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xeb;
    *(uint8_t*)0x7fff001fee1e = 0xfb;
    *(uint8_t*)0x7fff001fee1d = 0xfc;
    *(uint8_t*)0x7fff001fee1c = 0x51;
    *(uint8_t*)0x7fff001fee1b = 0xcf;
    *(uint8_t*)0x7fff001fee1a = 0xa6;
    *(uint8_t*)0x7fff001fee19 = 0xea;
    *(uint64_t*)0x7fff001fee18 = v6560;

    // 0x14202ac25: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6621;

    // 0x14202ac3b: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x10;
    *(uint8_t*)0x7fff001ff00e = 0x3c;
    *(uint8_t*)0x7fff001ff00d = 0x1a;
    *(uint8_t*)0x7fff001ff00c = 0xe4;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0x3b;
    *(uint8_t*)0x7fff001ff009 = 0xca;
    *(uint64_t*)0x7fff001ff008 = v6638;

    // 0x14202ac56: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1d760c1585ce06c4;

    // 0x14202aceb: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t473;
    *(uint8_t*)0x7fff001fee46 = t474;
    *(uint8_t*)0x7fff001fee45 = t475;
    *(uint8_t*)0x7fff001fee44 = t476;
    *(uint8_t*)0x7fff001fee43 = t477;
    *(uint8_t*)0x7fff001fee42 = t478;
    *(uint8_t*)0x7fff001fee41 = t479;
    *(uint64_t*)0x7fff001fee40 = v6849;

    // 0x14202ad89: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v7041;

    // 0x14202add7: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t487;
    *(uint8_t*)0x7fff001fee76 = t488;
    *(uint8_t*)0x7fff001fee75 = t489;
    *(uint8_t*)0x7fff001fee74 = t490;
    *(uint8_t*)0x7fff001fee73 = t491;
    *(uint8_t*)0x7fff001fee72 = t492;
    *(uint8_t*)0x7fff001fee71 = t493;
    *(uint64_t*)0x7fff001fee70 = v7134;

    // 0x14202adf5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6699;

    // 0x14202ae06: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v7203;

    // 0x14202ae0d: mov qword ptr [r11 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t501;
    *(uint8_t*)0x7fff001fee8e = t502;
    *(uint8_t*)0x7fff001fee8d = t503;
    *(uint8_t*)0x7fff001fee8c = t504;
    *(uint8_t*)0x7fff001fee8b = t505;
    *(uint8_t*)0x7fff001fee8a = t506;
    *(uint8_t*)0x7fff001fee89 = t507;
    *(uint64_t*)0x7fff001fee88 = v7225;

    // 0x14202ae4e: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t508;
    *(uint8_t*)0x7fff001fee96 = t509;
    *(uint8_t*)0x7fff001fee95 = t510;
    *(uint8_t*)0x7fff001fee94 = t511;
    *(uint8_t*)0x7fff001fee93 = t512;
    *(uint8_t*)0x7fff001fee92 = t513;
    *(uint8_t*)0x7fff001fee91 = t514;
    *(uint64_t*)0x7fff001fee90 = v7322;

    // 0x14202ae6a: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t515;
    *(uint8_t*)0x7fff001feece = t516;
    *(uint8_t*)0x7fff001feecd = t517;
    *(uint8_t*)0x7fff001feecc = t518;
    *(uint8_t*)0x7fff001feecb = t519;
    *(uint8_t*)0x7fff001feeca = t520;
    *(uint8_t*)0x7fff001feec9 = t521;
    *(uint64_t*)0x7fff001feec8 = v7357;

    // 0x14202ae9c: movzx edx, dl
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x14202ae9f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t524;
    *(uint8_t*)0x7fff001fedf6 = t525;
    *(uint8_t*)0x7fff001fedf5 = t526;
    *(uint8_t*)0x7fff001fedf4 = t527;
    *(uint8_t*)0x7fff001fedf3 = t528;
    *(uint8_t*)0x7fff001fedf2 = t529;
    *(uint8_t*)0x7fff001fedf1 = t530;
    *(uint64_t*)0x7fff001fedf0 = v7425;

    // 0x14202aeb1: mov qword ptr [r9 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t531;
    *(uint8_t*)0x7fff001feeee = t532;
    *(uint8_t*)0x7fff001feeed = t533;
    *(uint8_t*)0x7fff001feeec = t534;
    *(uint8_t*)0x7fff001feeeb = t535;
    *(uint8_t*)0x7fff001feeea = t536;
    *(uint8_t*)0x7fff001feee9 = t537;
    *(uint64_t*)0x7fff001feee8 = v7449;

    // 0x14202aedb: mov eax, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t428;

    // 0x14202aee7: movzx eax, al
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x14202aeea: mov r11d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t423;

    // 0x14202aeee: and r11d, eax
    *(bytes<0>*)<sym> = t540;

    // 0x14202aef1: mov eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t470;

    // 0x14202af03: mov r8d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t465;

    // 0x14202af13: or ecx, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x14202af20: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7590;

    // 0x14202af40: mov qword ptr [r9 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t542;
    *(uint8_t*)0x7fff001feefe = t543;
    *(uint8_t*)0x7fff001feefd = t544;
    *(uint8_t*)0x7fff001feefc = t545;
    *(uint8_t*)0x7fff001feefb = t546;
    *(uint8_t*)0x7fff001feefa = t547;
    *(uint8_t*)0x7fff001feef9 = t548;
    *(uint64_t*)0x7fff001feef8 = v7649;

    // 0x14202af47: mov qword ptr [r9 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = t549;
    *(uint8_t*)0x7fff001feef6 = t550;
    *(uint8_t*)0x7fff001feef5 = t551;
    *(uint8_t*)0x7fff001feef4 = t552;
    *(uint8_t*)0x7fff001feef3 = t553;
    *(uint8_t*)0x7fff001feef2 = t554;
    *(uint8_t*)0x7fff001feef1 = t555;
    *(uint64_t*)0x7fff001feef0 = v7641;

    // 0x14202af87: mov qword ptr [rdi + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t556;
    *(uint8_t*)0x7fff001fef26 = t557;
    *(uint8_t*)0x7fff001fef25 = t558;
    *(uint8_t*)0x7fff001fef24 = t559;
    *(uint8_t*)0x7fff001fef23 = t560;
    *(uint8_t*)0x7fff001fef22 = t561;
    *(uint8_t*)0x7fff001fef21 = t562;
    *(uint64_t*)0x7fff001fef20 = v7736;

    // 0x14202afd7: cmp r13, r9
    *(bytes<0>*)<sym> = 0xfffffff1cfa6eaf6;

    // 0x14202afe4: cmp r13, r9
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14202afea: mov qword ptr [rdi + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t563;
    *(uint8_t*)0x7fff001fef1e = t564;
    *(uint8_t*)0x7fff001fef1d = t565;
    *(uint8_t*)0x7fff001fef1c = t566;
    *(uint8_t*)0x7fff001fef1b = t567;
    *(uint8_t*)0x7fff001fef1a = t568;
    *(uint8_t*)0x7fff001fef19 = t569;
    *(uint64_t*)0x7fff001fef18 = v7728;

    // 0x14202b028: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t570;
    *(uint8_t*)0x7fff001fef2e = t571;
    *(uint8_t*)0x7fff001fef2d = t572;
    *(uint8_t*)0x7fff001fef2c = t573;
    *(uint8_t*)0x7fff001fef2b = t574;
    *(uint8_t*)0x7fff001fef2a = t575;
    *(uint8_t*)0x7fff001fef29 = t576;
    *(uint64_t*)0x7fff001fef28 = v7942;

    // 0x14202b0af: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t577;
    *(uint8_t*)0x7fff001fef36 = t578;
    *(uint8_t*)0x7fff001fef35 = t579;
    *(uint8_t*)0x7fff001fef34 = t580;
    *(uint8_t*)0x7fff001fef33 = t581;
    *(uint8_t*)0x7fff001fef32 = t582;
    *(uint8_t*)0x7fff001fef31 = t583;
    *(uint64_t*)0x7fff001fef30 = v8122;

    // 0x14202b0cb: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t584;
    *(uint8_t*)0x7fff001fef3e = t585;
    *(uint8_t*)0x7fff001fef3d = t586;
    *(uint8_t*)0x7fff001fef3c = t587;
    *(uint8_t*)0x7fff001fef3b = t588;
    *(uint8_t*)0x7fff001fef3a = t589;
    *(uint8_t*)0x7fff001fef39 = t590;
    *(uint64_t*)0x7fff001fef38 = v8157;

    // 0x14202b111: mov qword ptr [rdi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t591;
    *(uint8_t*)0x7fff001fef66 = t592;
    *(uint8_t*)0x7fff001fef65 = t593;
    *(uint8_t*)0x7fff001fef64 = t594;
    *(uint8_t*)0x7fff001fef63 = t595;
    *(uint8_t*)0x7fff001fef62 = t596;
    *(uint8_t*)0x7fff001fef61 = t597;
    *(uint64_t*)0x7fff001fef60 = v8261;

    // 0x14202b130: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t598;
    *(uint8_t*)0x7fff001fef96 = t599;
    *(uint8_t*)0x7fff001fef95 = t600;
    *(uint8_t*)0x7fff001fef94 = t601;
    *(uint8_t*)0x7fff001fef93 = t602;
    *(uint8_t*)0x7fff001fef92 = t603;
    *(uint8_t*)0x7fff001fef91 = t604;
    *(uint64_t*)0x7fff001fef90 = v8296;

    // 0x14202b18a: mov qword ptr [rdi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t605;
    *(uint8_t*)0x7fff001fef9e = t606;
    *(uint8_t*)0x7fff001fef9d = t607;
    *(uint8_t*)0x7fff001fef9c = t608;
    *(uint8_t*)0x7fff001fef9b = t609;
    *(uint8_t*)0x7fff001fef9a = t610;
    *(uint8_t*)0x7fff001fef99 = t611;
    *(uint64_t*)0x7fff001fef98 = v8339;

    // 0x14202b1c1: mov qword ptr [rdi + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t612;
    *(uint8_t*)0x7fff001fefae = t613;
    *(uint8_t*)0x7fff001fefad = t614;
    *(uint8_t*)0x7fff001fefac = t615;
    *(uint8_t*)0x7fff001fefab = t616;
    *(uint8_t*)0x7fff001fefaa = t617;
    *(uint8_t*)0x7fff001fefa9 = t618;
    *(uint64_t*)0x7fff001fefa8 = v8446;

    // 0x14202b1c8: mov qword ptr [rdi + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t619;
    *(uint8_t*)0x7fff001fefa6 = t620;
    *(uint8_t*)0x7fff001fefa5 = t621;
    *(uint8_t*)0x7fff001fefa4 = t622;
    *(uint8_t*)0x7fff001fefa3 = t623;
    *(uint8_t*)0x7fff001fefa2 = t624;
    *(uint8_t*)0x7fff001fefa1 = t625;
    *(uint64_t*)0x7fff001fefa0 = v8436;

    // 0x14202b1f6: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t626;
    *(uint8_t*)0x7fff001fefb6 = t627;
    *(uint8_t*)0x7fff001fefb5 = t628;
    *(uint8_t*)0x7fff001fefb4 = t629;
    *(uint8_t*)0x7fff001fefb3 = t630;
    *(uint8_t*)0x7fff001fefb2 = t631;
    *(uint8_t*)0x7fff001fefb1 = t632;
    *(uint64_t*)0x7fff001fefb0 = v8519;

    // 0x14202b225: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t633;
    *(uint8_t*)0x7fff001fefde = t634;
    *(uint8_t*)0x7fff001fefdd = t635;
    *(uint8_t*)0x7fff001fefdc = t636;
    *(uint8_t*)0x7fff001fefdb = t637;
    *(uint8_t*)0x7fff001fefda = t638;
    *(uint8_t*)0x7fff001fefd9 = t639;
    *(uint64_t*)0x7fff001fefd8 = v8572;

    // 0x14202b246: mov qword ptr [rdi + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xec;
    *(uint8_t*)0x7fff001fefe6 = 0xb;
    *(uint8_t*)0x7fff001fefe5 = 0xfc;
    *(uint8_t*)0x7fff001fefe4 = 0x58;
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0x6b;
    *(uint8_t*)0x7fff001fefe1 = 0x2e;
    *(uint64_t*)0x7fff001fefe0 = v8602;

    // 0x14202b268: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t640;
    *(uint8_t*)0x7fff001fefee = t641;
    *(uint8_t*)0x7fff001fefed = t642;
    *(uint8_t*)0x7fff001fefec = t643;
    *(uint8_t*)0x7fff001fefeb = t644;
    *(uint8_t*)0x7fff001fefea = t645;
    *(uint8_t*)0x7fff001fefe9 = t646;
    *(uint64_t*)0x7fff001fefe8 = v8633;

    // 0x14044e623: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14044e628;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    *(bytes<0>*)<sym> = t647;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t648;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t649;

    // 0x14044e630: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14044e634;

    // 0x103c1ae4313bca29: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t650;
    *(uint8_t*)0x103c1ae4313bca29 = t650;

    // 0x103c1ae4313bca2b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t651;
    *(uint8_t*)0x103c1ae4313bca29 = t651;

    // 0x103c1ae4313bca2d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t652;
    *(uint8_t*)0x103c1ae4313bca29 = t652;

    // 0x103c1ae4313bca2f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t653;
    *(uint8_t*)0x103c1ae4313bca29 = t653;

    // 0x103c1ae4313bca31: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t654;
    *(uint8_t*)0x103c1ae4313bca29 = t654;

    // 0x103c1ae4313bca33: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t655;
    *(uint8_t*)0x103c1ae4313bca29 = t655;

    // 0x103c1ae4313bca35: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t656;
    *(uint8_t*)0x103c1ae4313bca29 = t656;

    // 0x103c1ae4313bca37: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t657;
    *(uint8_t*)0x103c1ae4313bca29 = t657;

    // 0x103c1ae4313bca39: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t658;
    *(uint8_t*)0x103c1ae4313bca29 = t658;

    // 0x103c1ae4313bca3b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t659;
    *(uint8_t*)0x103c1ae4313bca29 = t659;

    // 0x103c1ae4313bca3d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t660;
    *(uint8_t*)0x103c1ae4313bca29 = t660;

    // 0x103c1ae4313bca3f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t661;
    *(uint8_t*)0x103c1ae4313bca29 = t661;

    // 0x103c1ae4313bca41: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t662;
    *(uint8_t*)0x103c1ae4313bca29 = t662;

    // 0x103c1ae4313bca43: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t663;
    *(uint8_t*)0x103c1ae4313bca29 = t663;

    // 0x103c1ae4313bca45: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t664;
    *(uint8_t*)0x103c1ae4313bca29 = t664;

    // 0x103c1ae4313bca47: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t665;
    *(uint8_t*)0x103c1ae4313bca29 = t665;

    // 0x103c1ae4313bca49: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t666;
    *(uint8_t*)0x103c1ae4313bca29 = t666;

    // 0x103c1ae4313bca4b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t667;
    *(uint8_t*)0x103c1ae4313bca29 = t667;

    // 0x103c1ae4313bca4d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t668;
    *(uint8_t*)0x103c1ae4313bca29 = t668;

    // 0x103c1ae4313bca4f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t669;
    *(uint8_t*)0x103c1ae4313bca29 = t669;

    // 0x103c1ae4313bca51: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t670;
    *(uint8_t*)0x103c1ae4313bca29 = t670;

    // 0x103c1ae4313bca53: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t671;
    *(uint8_t*)0x103c1ae4313bca29 = t671;

    // 0x103c1ae4313bca55: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t672;
    *(uint8_t*)0x103c1ae4313bca29 = t672;

    // 0x103c1ae4313bca57: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t673;
    *(uint8_t*)0x103c1ae4313bca29 = t673;

    // 0x103c1ae4313bca59: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t674;
    *(uint8_t*)0x103c1ae4313bca29 = t674;

    // 0x103c1ae4313bca5b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t675;
    *(uint8_t*)0x103c1ae4313bca29 = t675;

    // 0x103c1ae4313bca5d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t676;
    *(uint8_t*)0x103c1ae4313bca29 = t676;

    // 0x103c1ae4313bca5f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t677;
    *(uint8_t*)0x103c1ae4313bca29 = t677;

    // 0x103c1ae4313bca61: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t678;
    *(uint8_t*)0x103c1ae4313bca29 = t678;

    // 0x103c1ae4313bca63: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t679;
    *(uint8_t*)0x103c1ae4313bca29 = t679;

    // 0x103c1ae4313bca65: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t680;
    *(uint8_t*)0x103c1ae4313bca29 = t680;

    // 0x103c1ae4313bca67: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t681;
    *(uint8_t*)0x103c1ae4313bca29 = t681;

    // 0x103c1ae4313bca69: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t682;
    *(uint8_t*)0x103c1ae4313bca29 = t682;

    // 0x103c1ae4313bca6b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t683;
    *(uint8_t*)0x103c1ae4313bca29 = t683;

    // 0x103c1ae4313bca6d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t684;
    *(uint8_t*)0x103c1ae4313bca29 = t684;

    // 0x103c1ae4313bca6f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t685;
    *(uint8_t*)0x103c1ae4313bca29 = t685;

    // 0x103c1ae4313bca71: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t686;
    *(uint8_t*)0x103c1ae4313bca29 = t686;

    // 0x103c1ae4313bca73: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t687;
    *(uint8_t*)0x103c1ae4313bca29 = t687;

    // 0x103c1ae4313bca75: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t688;
    *(uint8_t*)0x103c1ae4313bca29 = t688;

    // 0x103c1ae4313bca77: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t689;
    *(uint8_t*)0x103c1ae4313bca29 = t689;

    // 0x103c1ae4313bca79: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t690;
    *(uint8_t*)0x103c1ae4313bca29 = t690;

    // 0x103c1ae4313bca7b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t691;
    *(uint8_t*)0x103c1ae4313bca29 = t691;

    // 0x103c1ae4313bca7d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t692;
    *(uint8_t*)0x103c1ae4313bca29 = t692;
```
