# Devirtualized pseudocode — chain driver_1403a001b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a001b` |
| seed | `0x1de14c78b5d378bf` |
| insns_emulated | `3393` |
| expected_insns | `943` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 889 |
| raw mem_writes | 6032 |
| stmts after lifting | 2229 |
| constant-only writes before fold | 1215 |
| constant-only writes after fold  | 1215 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 618 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff038
   rcx = 0x0
   rdx = 0x7fff001ff03c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12aa
```

## CSE common sub-expressions

```
    t1 = (v2893 - v4089)
    t2 = (v4231 ^ v4227)
    t3 = (v4233 * v4227)
    t4 = (v4244 >> 0x3c)
    t5 = (v4253 >> 0x20)
    t6 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
    t7 = (v4262 ^ v4240)
    t8 = (v4278 ^ v4276)
    t9 = (v4280 * v4276)
   t10 = (v4291 >> 0x3c)
   t11 = (v4300 >> 0x20)
   t12 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t13 = (v4269 * v4227)
   t14 = (v4309 ^ v4287)
   t15 = (v4320 * v4276)
   t16 = (v4316 ^ v4327)
   t17 = (v4340 ^ v4338)
   t18 = (v4342 * v4338)
   t19 = (v4353 >> 0x3c)
   t20 = (v4362 >> 0x20)
   t21 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t22 = (v4378 + v4331)
   t23 = (v4371 ^ v4349)
   t24 = (v4388 * v4338)
   t25 = (v4395 ^ v4327)
   t26 = (v4406 ^ v4399)
   t27 = (v4417 ^ v4415)
   t28 = (v4419 * v4415)
   t29 = (v4430 >> 0x3c)
   t30 = (v4439 >> 0x20)
   t31 = (v4441 >> (zext<64>(extract<7:0>(v4432)) & 0x3f))
   t32 = (v4448 ^ v4426)
   t33 = (v4455 * v4415)
   t34 = (v4462 ^ v4327)
   t35 = (v4473 ^ v4466)
   t36 = (v4475 | v4408)
   t37 = concat(0x0, ((v4494 == 1) ? 0x1 : 0x0))
   t38 = (v4500 ^ v4498)
   t39 = (v4502 * v4498)
   t40 = (v4513 >> 0x3c)
   t41 = (v4522 >> 0x20)
   t42 = (v4524 >> (zext<64>(extract<7:0>(v4515)) & 0x3f))
   t43 = (v4531 ^ v4509)
   t44 = (v4538 * v4498)
   t45 = (v4545 ^ v4327)
   t46 = concat(0x0, ((v4571 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4575)
   t48 = (v4576 * v4380)
   t49 = (v4591 ^ v4587)
   t50 = (v4593 * v4587)
   t51 = (v4604 >> 0x3c)
   t52 = (v4613 >> 0x20)
   t53 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t54 = (v4631 ^ v4629)
   t55 = (v4635 * v4629)
   t56 = (v4646 >> 0x3c)
   t57 = (v4655 >> 0x20)
   t58 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t59 = (v4622 ^ v4600)
   t60 = (v4671 * v4587)
   t61 = (v4664 ^ v4642)
   t62 = (v4682 * v4629)
   t63 = (v4726 - v4583)
   t64 = (v4728 + 0x9d69)
   t65 = (v4678 ^ v4689)
   t66 = (v4755 ^ v4748)
   t67 = concat(0x0, ((v4769 == 0) ? 0x1 : 0x0))
   t68 = (v4786 ^ v4784)
   t69 = (v4788 * v4784)
   t70 = (v4799 >> 0x3c)
   t71 = (v4808 >> 0x20)
   t72 = (v4810 >> (zext<64>(extract<7:0>(v4801)) & 0x3f))
   t73 = (v4817 ^ v4795)
   t74 = (v4824 * v4784)
   t75 = (v4831 ^ v4689)
   t76 = (v4842 ^ v4835)
   t77 = concat(0x0, ((v4856 == 0) ? 0x1 : 0x0))
   t78 = (v4873 ^ v4871)
   t79 = (v4875 * v4871)
   t80 = (v4886 >> 0x3c)
   t81 = (v4895 >> 0x20)
   t82 = (v4897 >> (zext<64>(extract<7:0>(v4888)) & 0x3f))
   t83 = (v4904 ^ v4882)
   t84 = (v4911 * v4871)
   t85 = (v4918 ^ v4689)
   t86 = (v4929 ^ v4922)
   t87 = concat(0x0, ((v4943 == 0) ? 0x1 : 0x0))
   t88 = (v4851 | v4764)
   t89 = (v4958 | v4938)
   t90 = concat(0x0, ((v4970 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4976)
   t92 = (v4999 ^ v4997)
   t93 = (v5001 * v4997)
   t94 = (v5012 >> 0x3c)
   t95 = (v5021 >> 0x20)
   t96 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
   t97 = (v5030 ^ v5008)
   t98 = (v5037 * v4997)
   t99 = (v5044 ^ v4689)
  t100 = (v5066 + v4583)
  t101 = (v4583 + v4744)
  t102 = (v5095 - v5087)
  t103 = (v5107 ^ v5105)
  t104 = (v5109 * v5105)
  t105 = (v5120 >> 0x3c)
  t106 = (v5129 >> 0x20)
  t107 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
  t108 = (v5156 + v5097)
  t109 = (v5138 ^ v5116)
  t110 = (v5166 * v5105)
  t111 = (v5179 ^ v5177)
  t112 = (v5181 * v5177)
  t113 = (v5192 >> 0x3c)
  t114 = (v5201 >> 0x20)
  t115 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t116 = (v5210 ^ v5188)
  t117 = (v5217 * v5177)
  t118 = (v5224 ^ v5173)
  t119 = (v5235 ^ v5228)
  t120 = (v5246 ^ v5244)
  t121 = (v5248 * v5244)
  t122 = (v5259 >> 0x3c)
  t123 = (v5268 >> 0x20)
  t124 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
  t125 = (v5277 ^ v5255)
  t126 = (v5284 * v5244)
  t127 = (v5291 ^ v5173)
  t128 = (v5304 ^ v5302)
  t129 = (v5308 * v5302)
  t130 = (v5319 >> 0x3c)
  t131 = (v5328 >> 0x20)
  t132 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
  t133 = (v5344 ^ v5295)
  t134 = (v5346 | v5237)
  t135 = (v5337 ^ v5315)
  t136 = (v5360 * v5302)
  t137 = (v5367 ^ v5173)
  t138 = (v5378 ^ v5371)
  t139 = (v5158 * v4984)
  t140 = (v5087 + v5387)
  t141 = (v5421 - v5413)
  t142 = (v5380 | v5353)
  t143 = concat(0x0, ((v5460 == 1) ? 0x1 : 0x0))
  t144 = (v5486 ^ v5484)
  t145 = (v5488 * v5484)
  t146 = (v5499 >> 0x3c)
  t147 = (v5508 >> 0x20)
  t148 = (v5510 >> (zext<64>(extract<7:0>(v5501)) & 0x3f))
  t149 = (v5517 ^ v5495)
  t150 = (v5524 * v5484)
  t151 = (v5531 ^ v5173)
  t152 = (v5535 - v5413)
  t153 = (v5558 + v5550)
  t154 = (v5593 - v5585)
  t155 = (v5607 ^ v5603)
  t156 = (v5609 * v5603)
  t157 = (v5620 >> 0x3c)
  t158 = (v5629 >> 0x20)
  t159 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
  t160 = (v5638 ^ v5616)
  t161 = (v5654 ^ v5652)
  t162 = (v5658 * v5652)
  t163 = (v5669 >> 0x3c)
  t164 = (v5678 >> 0x20)
  t165 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
  t166 = (v5645 * v5603)
  t167 = (v5687 ^ v5665)
  t168 = (v5698 * v5652)
  t169 = (v5705 ^ v5694)
  t170 = concat(0x0, ((v5759 == 1) ? 0x1 : 0x0))
  t171 = (v5776 ^ v5774)
  t172 = (v5778 * v5774)
  t173 = (v5789 >> 0x3c)
  t174 = (v5798 >> 0x20)
  t175 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
  t176 = (v5807 ^ v5785)
  t177 = (v5814 * v5774)
  t178 = (v5821 ^ v5694)
  t179 = concat(extract<63:8>(v5737), ((v5840 == 1) ? 0x1 : 0x0))
  t180 = (v5850 ^ v5848)
  t181 = (v5852 * v5848)
  t182 = (v5863 >> 0x3c)
  t183 = (v5872 >> 0x20)
  t184 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
  t185 = (v5881 ^ v5859)
  t186 = (v5888 * v5848)
  t187 = zext<?>(v5899)
  t188 = concat(extract<63:8>(v5900), (((v5759 == 1) ? 0x1 : 0x0) & ((v5840 == 1) ? 0x1 : 0x0)))
  t189 = concat(extract<63:8>(v5900), 0x0)
  t190 = (v5895 ^ v5694)
  t191 = concat(0x0, ((v5938 == 1) ? 0x1 : 0x0))
  t192 = (v5951 ^ v5949)
  t193 = (v5953 * v5949)
  t194 = (v5964 >> 0x3c)
  t195 = (v5973 >> 0x20)
  t196 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
  t197 = (v5982 ^ v5960)
  t198 = (v6006 * v5949)
  t199 = (v6013 ^ v5694)
  t200 = (v6035 - v5413)
  t201 = (v6069 + v6061)
  t202 = (v4744 + v5068)
  t203 = (v6079 + v5387)
  t204 = (v6111 + v6103)
  t205 = (v6166 | v6168)
  t206 = (v6179 | v6170)
  t207 = concat(0x0, (((v4769 == 0) ? 0x1 : 0x0) | ((v4943 == 0) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((v4856 == 0) ? 0x1 : 0x0) | (((v4769 == 0) ? 0x1 : 0x0) | ((v4943 == 0) ? 0x1 : 0x0))))
  t209 = (v6246 - v6248)
  t210 = (v6250 + v6237)
  t211 = (v6266 + v6258)
  t212 = (v6282 - v6248)
  t213 = (v6286 - v6276)
  t214 = (v6302 + v6294)
  t215 = (v6304 * v4977)
  t216 = (v6312 + v6276)
  t217 = concat(0x0, ((((v4856 == 0) ? 0x1 : 0x0) | (((v4769 == 0) ? 0x1 : 0x0) | ((v4943 == 0) ? 0x1 : 0x0))) & 0x94))
  t218 = (v6331 - v6333)
  t219 = zext<?>(v6344)
  t220 = (v6248 + v6316)
  t221 = -(v6316)
  t222 = (v6405 * v6335)
  t223 = (v6412 + v6333)
  t224 = (v6424 - v6416)
  t225 = (v6442 - v6416)
  t226 = (v6473 + v6465)
  t227 = (v6544 - v6542)
  t228 = (v6558 - v6542)
  t229 = (v6698 - v6691)
  t230 = (v6708 + v6700)
  t231 = (v6398 * v6710)
  t232 = (v6724 + v6718)
  t233 = (v6785 * v4977)
  t234 = (v6763 + v6793)
  t235 = -(v6797)
  t236 = (v6817 - v6793)
  t237 = (v6841 + v6833)
  t238 = (v6773 + v6793)
  t239 = (v6861 - v6793)
  t240 = (v6971 * v6962)
  t241 = (v6977 + v6973)
  t242 = (v6979 * v2975)
  t243 = zext<?>(v7026)
  t244 = concat(extract<63:8>(v7027), (((v5938 == 1) ? 0x1 : 0x0) & ((v5840 == 1) ? 0x1 : 0x0)))
  t245 = concat(extract<63:8>(v7027), 0x0)
  t246 = (v7135 - v7137)
  t247 = (v7139 + v7122)
  t248 = (v7155 + v7147)
  t249 = (v7137 + v7167)
  t250 = (v7131 - v7171)
  t251 = (v7187 + v7179)
  t252 = (v7189 * v7197)
  t253 = (v7205 - v7171)
  t254 = (v7171 + v7199)
  t255 = (v7167 + v7199)
  t256 = (v7212 - v7199)
  t257 = -(v7228)
  t258 = (v7274 + v7266)
  t259 = (v7328 + v5048)
  t260 = (v7336 * v7197)
  t261 = (v7318 - v7344)
  t262 = (v7358 + v7350)
  t263 = (v7350 + v6017)
  t264 = (v7390 + v7388)
  t265 = (v7344 + v7309)
  t266 = (v7416 + v7408)
  t267 = (v7453 + v5068)
  t268 = (v7494 * v7348)
  t269 = (v7488 - v7496)
  t270 = (v7508 + v7500)
  t271 = (v7492 + v7522)
  t272 = (v7550 + v7542)
  t273 = (v7564 + v7496)
  t274 = (v7604 + v7596)
  t275 = (v7606 + v6136)
  t276 = extract<63:56>(v2048)
  t277 = extract<55:48>(v2048)
  t278 = extract<47:40>(v2048)
  t279 = extract<39:32>(v2048)
  t280 = extract<31:24>(v2048)
  t281 = extract<23:16>(v2048)
  t282 = extract<15:8>(v2048)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2054)
  t291 = extract<55:48>(v2054)
  t292 = extract<47:40>(v2054)
  t293 = extract<39:32>(v2054)
  t294 = extract<31:24>(v2054)
  t295 = extract<23:16>(v2054)
  t296 = extract<15:8>(v2054)
  t297 = extract<63:56>(v2058)
  t298 = extract<55:48>(v2058)
  t299 = extract<47:40>(v2058)
  t300 = extract<39:32>(v2058)
  t301 = extract<31:24>(v2058)
  t302 = extract<23:16>(v2058)
  t303 = extract<15:8>(v2058)
  t304 = extract<63:56>(v2056)
  t305 = extract<55:48>(v2056)
  t306 = extract<47:40>(v2056)
  t307 = extract<39:32>(v2056)
  t308 = extract<31:24>(v2056)
  t309 = extract<23:16>(v2056)
  t310 = extract<15:8>(v2056)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2053)
  t319 = extract<55:48>(v2053)
  t320 = extract<47:40>(v2053)
  t321 = extract<39:32>(v2053)
  t322 = extract<31:24>(v2053)
  t323 = extract<23:16>(v2053)
  t324 = extract<15:8>(v2053)
  t325 = extract<63:56>(v2055)
  t326 = extract<55:48>(v2055)
  t327 = extract<47:40>(v2055)
  t328 = extract<39:32>(v2055)
  t329 = extract<31:24>(v2055)
  t330 = extract<23:16>(v2055)
  t331 = extract<15:8>(v2055)
  t332 = extract<63:56>(v2057)
  t333 = extract<55:48>(v2057)
  t334 = extract<47:40>(v2057)
  t335 = extract<39:32>(v2057)
  t336 = extract<31:24>(v2057)
  t337 = extract<23:16>(v2057)
  t338 = extract<15:8>(v2057)
  t339 = extract<63:56>(v2403)
  t340 = extract<55:48>(v2403)
  t341 = extract<47:40>(v2403)
  t342 = extract<39:32>(v2403)
  t343 = extract<31:24>(v2403)
  t344 = extract<23:16>(v2403)
  t345 = extract<15:8>(v2403)
  t346 = extract<63:56>(v2059)
  t347 = extract<55:48>(v2059)
  t348 = extract<47:40>(v2059)
  t349 = extract<39:32>(v2059)
  t350 = extract<31:24>(v2059)
  t351 = extract<23:16>(v2059)
  t352 = extract<15:8>(v2059)
  t353 = extract<63:56>(v2049)
  t354 = extract<55:48>(v2049)
  t355 = extract<47:40>(v2049)
  t356 = extract<39:32>(v2049)
  t357 = extract<31:24>(v2049)
  t358 = extract<23:16>(v2049)
  t359 = extract<15:8>(v2049)
  t360 = extract<63:56>(v2818)
  t361 = extract<55:48>(v2818)
  t362 = extract<47:40>(v2818)
  t363 = extract<39:32>(v2818)
  t364 = extract<31:24>(v2818)
  t365 = extract<23:16>(v2818)
  t366 = extract<15:8>(v2818)
  t367 = extract<63:56>(v2831)
  t368 = extract<55:48>(v2831)
  t369 = extract<47:40>(v2831)
  t370 = extract<39:32>(v2831)
  t371 = extract<31:24>(v2831)
  t372 = extract<23:16>(v2831)
  t373 = extract<15:8>(v2831)
  t374 = extract<63:56>(v2844)
  t375 = extract<55:48>(v2844)
  t376 = extract<47:40>(v2844)
  t377 = extract<39:32>(v2844)
  t378 = extract<31:24>(v2844)
  t379 = extract<23:16>(v2844)
  t380 = extract<15:8>(v2844)
  t381 = extract<63:56>(v2932)
  t382 = extract<55:48>(v2932)
  t383 = extract<47:40>(v2932)
  t384 = extract<39:32>(v2932)
  t385 = extract<31:24>(v2932)
  t386 = extract<23:16>(v2932)
  t387 = extract<15:8>(v2932)
  t388 = extract<63:56>(v2962)
  t389 = extract<55:48>(v2962)
  t390 = extract<47:40>(v2962)
  t391 = extract<39:32>(v2962)
  t392 = extract<31:24>(v2962)
  t393 = extract<23:16>(v2962)
  t394 = extract<15:8>(v2962)
  t395 = extract<63:56>(v2975)
  t396 = extract<55:48>(v2975)
  t397 = extract<47:40>(v2975)
  t398 = extract<39:32>(v2975)
  t399 = extract<31:24>(v2975)
  t400 = extract<23:16>(v2975)
  t401 = extract<15:8>(v2975)
  t402 = extract<63:56>(v3014)
  t403 = extract<55:48>(v3014)
  t404 = extract<47:40>(v3014)
  t405 = extract<39:32>(v3014)
  t406 = extract<31:24>(v3014)
  t407 = extract<23:16>(v3014)
  t408 = extract<15:8>(v3014)
  t409 = (v4549 - v4556)
  t410 = (extract<31:0>(v4573) & extract<31:0>(v4496))
  t411 = (extract<31:0>(v4974) & 0x1)
  t412 = extract<63:56>(v4977)
  t413 = extract<55:48>(v4977)
  t414 = extract<47:40>(v4977)
  t415 = extract<39:32>(v4977)
  t416 = extract<31:24>(v4976)
  t417 = extract<23:16>(v4976)
  t418 = extract<15:8>(v4976)
  t419 = extract<63:56>(v5048)
  t420 = extract<55:48>(v5048)
  t421 = extract<47:40>(v5048)
  t422 = extract<39:32>(v5048)
  t423 = extract<31:24>(v5048)
  t424 = extract<23:16>(v5048)
  t425 = extract<15:8>(v5048)
  t426 = extract<63:56>(v5068)
  t427 = extract<55:48>(v5068)
  t428 = extract<47:40>(v5068)
  t429 = extract<39:32>(v5068)
  t430 = extract<31:24>(v5068)
  t431 = extract<23:16>(v5068)
  t432 = extract<15:8>(v5068)
  t433 = extract<63:56>(v5387)
  t434 = extract<55:48>(v5387)
  t435 = extract<47:40>(v5387)
  t436 = extract<39:32>(v5387)
  t437 = extract<31:24>(v5387)
  t438 = extract<23:16>(v5387)
  t439 = extract<15:8>(v5387)
  t440 = (v5737 - v5744)
  t441 = (v5825 - v5832)
  t442 = ((v5840 == 1) ? 0x1 : 0x0)
  t443 = extract<31:0>(v5761)
  t444 = (v5916 - v5923)
  t445 = ((v5938 == 1) ? 0x1 : 0x0)
  t446 = extract<31:0>(v5940)
  t447 = extract<63:56>(v6017)
  t448 = extract<55:48>(v6017)
  t449 = extract<47:40>(v6017)
  t450 = extract<39:32>(v6017)
  t451 = extract<31:24>(v6017)
  t452 = extract<23:16>(v6017)
  t453 = extract<15:8>(v6017)
  t454 = extract<63:56>(v6136)
  t455 = extract<55:48>(v6136)
  t456 = extract<47:40>(v6136)
  t457 = extract<39:32>(v6136)
  t458 = extract<31:24>(v6136)
  t459 = extract<23:16>(v6136)
  t460 = extract<15:8>(v6136)
  t461 = ((((v4856 == 0) ? 0x1 : 0x0) | (((v4769 == 0) ? 0x1 : 0x0) | ((v4943 == 0) ? 0x1 : 0x0))) & 0x94)
  t462 = zext<?>(v6343)
  t463 = extract<63:56>(v6499)
  t464 = extract<55:48>(v6499)
  t465 = extract<47:40>(v6499)
  t466 = extract<39:32>(v6499)
  t467 = extract<31:24>(v6499)
  t468 = extract<23:16>(v6499)
  t469 = extract<15:8>(v6499)
  t470 = extract<63:56>(v6489)
  t471 = extract<55:48>(v6489)
  t472 = extract<47:40>(v6489)
  t473 = extract<39:32>(v6489)
  t474 = extract<31:24>(v6489)
  t475 = extract<23:16>(v6489)
  t476 = extract<15:8>(v6489)
  t477 = extract<63:56>(v6523)
  t478 = extract<55:48>(v6523)
  t479 = extract<47:40>(v6523)
  t480 = extract<39:32>(v6523)
  t481 = extract<31:24>(v6523)
  t482 = extract<23:16>(v6523)
  t483 = extract<15:8>(v6523)
  t484 = extract<63:56>(v6588)
  t485 = extract<55:48>(v6588)
  t486 = extract<47:40>(v6588)
  t487 = extract<39:32>(v6588)
  t488 = extract<31:24>(v6588)
  t489 = extract<23:16>(v6588)
  t490 = extract<15:8>(v6588)
  t491 = extract<63:56>(v6732)
  t492 = extract<55:48>(v6732)
  t493 = extract<47:40>(v6732)
  t494 = extract<39:32>(v6732)
  t495 = extract<31:24>(v6732)
  t496 = extract<23:16>(v6732)
  t497 = extract<15:8>(v6732)
  t498 = extract<63:56>(v6927)
  t499 = extract<55:48>(v6927)
  t500 = extract<47:40>(v6927)
  t501 = extract<39:32>(v6927)
  t502 = extract<31:24>(v6927)
  t503 = extract<23:16>(v6927)
  t504 = extract<15:8>(v6927)
  t505 = extract<63:56>(v6987)
  t506 = extract<55:48>(v6987)
  t507 = extract<47:40>(v6987)
  t508 = extract<39:32>(v6987)
  t509 = extract<31:24>(v6987)
  t510 = extract<23:16>(v6987)
  t511 = extract<15:8>(v6987)
  t512 = extract<63:56>(v7288)
  t513 = extract<55:48>(v7288)
  t514 = extract<47:40>(v7288)
  t515 = extract<39:32>(v7288)
  t516 = extract<31:24>(v7288)
  t517 = extract<23:16>(v7288)
  t518 = extract<15:8>(v7288)
  t519 = extract<63:56>(v7430)
  t520 = extract<55:48>(v7430)
  t521 = extract<47:40>(v7430)
  t522 = extract<39:32>(v7430)
  t523 = extract<31:24>(v7430)
  t524 = extract<23:16>(v7430)
  t525 = extract<15:8>(v7430)
  t526 = extract<63:56>(v7461)
  t527 = extract<55:48>(v7461)
  t528 = extract<47:40>(v7461)
  t529 = extract<39:32>(v7461)
  t530 = extract<31:24>(v7461)
  t531 = extract<23:16>(v7461)
  t532 = extract<15:8>(v7461)
  t533 = extract<7:0>(v7682)
  t534 = (0x2 * extract<7:0>(v7682))
  t535 = (0x3 * extract<7:0>(v7682))
  t536 = (0x4 * extract<7:0>(v7682))
  t537 = (0x5 * extract<7:0>(v7682))
  t538 = (0x6 * extract<7:0>(v7682))
  t539 = (0x7 * extract<7:0>(v7682))
  t540 = (0x8 * extract<7:0>(v7682))
  t541 = (0x9 * extract<7:0>(v7682))
  t542 = (0xa * extract<7:0>(v7682))
  t543 = (0xb * extract<7:0>(v7682))
  t544 = (0xc * extract<7:0>(v7682))
  t545 = (0xd * extract<7:0>(v7682))
  t546 = (0xe * extract<7:0>(v7682))
  t547 = (0xf * extract<7:0>(v7682))
  t548 = (0x10 * extract<7:0>(v7682))
  t549 = (0x11 * extract<7:0>(v7682))
  t550 = (0x12 * extract<7:0>(v7682))
  t551 = (0x13 * extract<7:0>(v7682))
  t552 = (0x14 * extract<7:0>(v7682))
  t553 = (0x15 * extract<7:0>(v7682))
  t554 = (0x16 * extract<7:0>(v7682))
  t555 = (0x17 * extract<7:0>(v7682))
  t556 = (0x18 * extract<7:0>(v7682))
  t557 = (0x19 * extract<7:0>(v7682))
  t558 = (0x1a * extract<7:0>(v7682))
  t559 = (0x1b * extract<7:0>(v7682))
  t560 = (0x1c * extract<7:0>(v7682))
  t561 = (0x1d * extract<7:0>(v7682))
  t562 = (0x1e * extract<7:0>(v7682))
  t563 = (0x1f * extract<7:0>(v7682))
  t564 = (0x20 * extract<7:0>(v7682))
  t565 = (0x21 * extract<7:0>(v7682))
  t566 = (0x22 * extract<7:0>(v7682))
  t567 = (0x23 * extract<7:0>(v7682))
  t568 = (0x24 * extract<7:0>(v7682))
  t569 = (0x25 * extract<7:0>(v7682))
  t570 = (0x26 * extract<7:0>(v7682))
  t571 = (0x27 * extract<7:0>(v7682))
  t572 = (0x28 * extract<7:0>(v7682))
  t573 = (0x29 * extract<7:0>(v7682))
  t574 = (0x2a * extract<7:0>(v7682))
  t575 = (0x2b * extract<7:0>(v7682))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14299054f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b754d6: mov rbp, rsp
    rbp = v2783;

    // 0x141b754e0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b754eb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b754f4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b75500: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141b7550c: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141b75514: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141b75523: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141b75546: mov rcx, r15
    rcx = v2857;

    // 0x141b75569: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141b7557c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141b7558b: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141b7559a: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x141b755c4: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141b755d0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141b75664: mov rsi, rdx
    rsi = v3154;

    // 0x141b7567f: mov rdi, r8
    rdi = v2859;

    // 0x141b756b2: mov r11, r9
    r11 = v2891;

    // 0x141b757e1: mov rdx, r13
    rdx = v3636;

    // 0x141b7584a: mov r10, rsi
    r10 = v3769;

    // 0x141b75876: mov r9, rdi
    r9 = v3820;

    // 0x141b75880: mov rsi, rax
    rsi = v2893;

    // 0x141b75886: mov rdi, rsi
    rdi = v3837;

    // 0x141b758b6: sub r9, r8
    r9 = v3889;

    // 0x141b758c9: add rcx, r8
    rcx = v3915;

    // 0x141b758d0: add rcx, r10
    rcx = v3923;

    // 0x141b758e0: mov r9, qword ptr [rbp - 0x88]
    r9 = v2859;

    // 0x141b75929: add r10, r9
    r10 = v4018;

    // 0x141b75957: mov r8, qword ptr [rbp - 0x78]
    r8 = v2975;

    // 0x141b7595b: sub rax, r8
    rax = t1;

    // 0x141b75973: mov rbx, r14
    rbx = v2872;

    // 0x141b75979: sub rsi, rcx
    rsi = v4118;

    // 0x141b7598c: add r9, rcx
    r9 = v4144;

    // 0x141b75997: add r9, rdi
    r9 = v4152;

    // 0x141b759a2: sub r13, rax
    r13 = v3636;

    // 0x141b759a9: add r13, rax
    r13 = v4194;

    // 0x141b759ba: mov r15, qword ptr [rbp - 0x28]
    r15 = v3014;

    // 0x141b759be: mov rax, r15
    rax = v4229;

    // 0x141b759c1: xor rax, rsi
    rax = t2;

    // 0x141b759c4: imul rax, rsi
    rax = t3;

    // 0x141b759c8: mov rcx, rax
    rcx = v4240;

    // 0x141b759cb: shr rcx, 0x3c
    rcx = t4;

    // 0x141b759cf: mov rdi, rax
    rdi = v4240;

    // 0x141b759d2: shr rdi, 0x20
    rdi = t5;

    // 0x141b759d6: shr rdi, cl
    rdi = t6;

    // 0x141b759d9: xor rdi, rax
    rdi = t7;

    // 0x141b759e6: mov r9, r15
    r9 = v4229;

    // 0x141b759e9: xor r9, r8
    r9 = t8;

    // 0x141b759ec: imul r9, r8
    r9 = t9;

    // 0x141b759f0: mov rcx, r9
    rcx = v4287;

    // 0x141b759f3: shr rcx, 0x3c
    rcx = t10;

    // 0x141b759f7: mov rax, r9
    rax = v4287;

    // 0x141b759fa: shr rax, 0x20
    rax = t11;

    // 0x141b759fe: shr rax, cl
    rax = t12;

    // 0x141b75a01: imul rdi, rsi
    rdi = t13;

    // 0x141b75a05: xor rax, r9
    rax = t14;

    // 0x141b75a08: imul rax, r8
    rax = t15;

    // 0x141b75a0c: xor rdi, rax
    rdi = t16;

    // 0x141b75a19: mov r9, r15
    r9 = v4229;

    // 0x141b75a1c: xor r9, r8
    r9 = t17;

    // 0x141b75a1f: imul r9, r8
    r9 = t18;

    // 0x141b75a23: mov rcx, r9
    rcx = v4349;

    // 0x141b75a26: shr rcx, 0x3c
    rcx = t19;

    // 0x141b75a2a: mov r10, r9
    r10 = v4349;

    // 0x141b75a2d: shr r10, 0x20
    r10 = t20;

    // 0x141b75a31: shr r10, cl
    r10 = t21;

    // 0x141b75a3e: add rsi, rdi
    rsi = t22;

    // 0x141b75a41: xor r10, r9
    r10 = t23;

    // 0x141b75a44: imul r10, r8
    r10 = t24;

    // 0x141b75a48: xor r10, rax
    r10 = t25;

    // 0x141b75a55: xor r8, r10
    r8 = t26;

    // 0x141b75a62: mov r9, r15
    r9 = v4229;

    // 0x141b75a65: xor r9, rdi
    r9 = t27;

    // 0x141b75a68: imul r9, rdi
    r9 = t28;

    // 0x141b75a6c: mov rcx, r9
    rcx = v4426;

    // 0x141b75a6f: shr rcx, 0x3c
    rcx = t29;

    // 0x141b75a73: mov r10, r9
    r10 = v4426;

    // 0x141b75a76: shr r10, 0x20
    r10 = t30;

    // 0x141b75a7a: shr r10, cl
    r10 = t31;

    // 0x141b75a7d: xor r10, r9
    r10 = t32;

    // 0x141b75a80: imul r10, rdi
    r10 = t33;

    // 0x141b75a84: xor r10, rax
    r10 = t34;

    // 0x141b75a91: xor rcx, r10
    rcx = t35;

    // 0x141b75a96: or rcx, r8
    rcx = t36;

    // 0x141b75a99: sete dil
    rdi = t37;

    // 0x141b75aa7: mov r9, r15
    r9 = v4229;

    // 0x141b75aaa: xor r9, r8
    r9 = t38;

    // 0x141b75aad: imul r9, r8
    r9 = t39;

    // 0x141b75ab1: mov rcx, r9
    rcx = v4509;

    // 0x141b75ab4: shr rcx, 0x3c
    rcx = t40;

    // 0x141b75ab8: mov r10, r9
    r10 = v4509;

    // 0x141b75abb: shr r10, 0x20
    r10 = t41;

    // 0x141b75abf: shr r10, cl
    r10 = t42;

    // 0x141b75ac2: xor r10, r9
    r10 = t43;

    // 0x141b75ac5: imul r10, r8
    r10 = t44;

    // 0x141b75ac9: xor r10, rax
    r10 = t45;

    // 0x141b75adc: sete r14b
    r14 = t46;

    // 0x141b75ae0: and r14d, edi
    r14 = t47;

    // 0x141b75ae3: imul r14, rsi
    r14 = t48;

    // 0x141b75af1: mov rax, qword ptr [rbp - 0x58]
    rax = v2844;

    // 0x141b75af5: mov rdi, rax
    rdi = v4589;

    // 0x141b75af8: xor rdi, rsi
    rdi = t49;

    // 0x141b75afb: imul rdi, rsi
    rdi = t50;

    // 0x141b75aff: mov rcx, rdi
    rcx = v4600;

    // 0x141b75b02: shr rcx, 0x3c
    rcx = t51;

    // 0x141b75b06: mov r8, rdi
    r8 = v4600;

    // 0x141b75b09: shr r8, 0x20
    r8 = t52;

    // 0x141b75b0d: shr r8, cl
    r8 = t53;

    // 0x141b75b1a: mov r11, rax
    r11 = v4589;

    // 0x141b75b1d: mov r13, rax
    r13 = v4589;

    // 0x141b75b20: xor r11, r10
    r11 = t54;

    // 0x141b75b23: imul r11, r10
    r11 = t55;

    // 0x141b75b27: mov rcx, r11
    rcx = v4642;

    // 0x141b75b2a: shr rcx, 0x3c
    rcx = t56;

    // 0x141b75b2e: mov rax, r11
    rax = v4642;

    // 0x141b75b31: shr rax, 0x20
    rax = t57;

    // 0x141b75b35: shr rax, cl
    rax = t58;

    // 0x141b75b38: xor r8, rdi
    r8 = t59;

    // 0x141b75b3b: imul r8, rsi
    r8 = t60;

    // 0x141b75b3f: xor rax, r11
    rax = t61;

    // 0x141b75b42: imul rax, r10
    rax = t62;

    // 0x141b75b48: mov r15, rbx
    r15 = v4116;

    // 0x141b75b5f: sub r9, r14
    r9 = t63;

    // 0x141b75b62: add r9, 0x9d69
    r9 = t64;

    // 0x141b75b69: imul r9, rcx
    r9 = v4736;

    // 0x141b75b6d: xor r8, rax
    r8 = t65;

    // 0x141b75b7c: xor rsi, r8
    rsi = t66;

    // 0x141b75b7f: setne cl
    rcx = t67;

    // 0x141b75b93: mov r10, r13
    r10 = v4633;

    // 0x141b75b96: xor r10, r8
    r10 = t68;

    // 0x141b75b99: imul r10, r8
    r10 = t69;

    // 0x141b75b9d: mov rcx, r10
    rcx = v4795;

    // 0x141b75ba0: shr rcx, 0x3c
    rcx = t70;

    // 0x141b75ba4: mov r11, r10
    r11 = v4795;

    // 0x141b75ba7: shr r11, 0x20
    r11 = t71;

    // 0x141b75bab: shr r11, cl
    r11 = t72;

    // 0x141b75bae: xor r11, r10
    r11 = t73;

    // 0x141b75bb1: imul r11, r8
    r11 = t74;

    // 0x141b75bb5: xor r11, rax
    r11 = t75;

    // 0x141b75bc4: xor r8, r11
    r8 = t76;

    // 0x141b75bc7: setne cl
    rcx = t77;

    // 0x141b75bdb: mov r11, r13
    r11 = v4633;

    // 0x141b75bde: xor r11, r10
    r11 = t78;

    // 0x141b75be1: imul r11, r10
    r11 = t79;

    // 0x141b75be5: mov rcx, r11
    rcx = v4882;

    // 0x141b75be8: shr rcx, 0x3c
    rcx = t80;

    // 0x141b75bec: mov rbx, r11
    rbx = v4882;

    // 0x141b75bef: shr rbx, 0x20
    rbx = t81;

    // 0x141b75bf3: shr rbx, cl
    rbx = t82;

    // 0x141b75bf6: xor rbx, r11
    rbx = t83;

    // 0x141b75bf9: imul rbx, r10
    rbx = t84;

    // 0x141b75bfd: xor rbx, rax
    rbx = t85;

    // 0x141b75c0c: xor rcx, rbx
    rcx = t86;

    // 0x141b75c0f: setne dil
    rdi = t87;

    // 0x141b75c1a: or r8, rsi
    r8 = t88;

    // 0x141b75c1d: or r8, rcx
    r8 = t89;

    // 0x141b75c25: sete cl
    rcx = t90;

    // 0x141b75c28: and ecx, edx
    rcx = t91;

    // 0x141b75c2a: mov r11, rcx
    r11 = v4977;

    // 0x141b75c3b: mov rsi, r13
    rsi = v4633;

    // 0x141b75c3e: xor rsi, rdx
    rsi = t92;

    // 0x141b75c41: imul rsi, rdx
    rsi = t93;

    // 0x141b75c45: mov rcx, rsi
    rcx = v5008;

    // 0x141b75c48: shr rcx, 0x3c
    rcx = t94;

    // 0x141b75c4c: mov r8, rsi
    r8 = v5008;

    // 0x141b75c4f: shr r8, 0x20
    r8 = t95;

    // 0x141b75c53: shr r8, cl
    r8 = t96;

    // 0x141b75c56: xor r8, rsi
    r8 = t97;

    // 0x141b75c59: imul r8, rdx
    r8 = t98;

    // 0x141b75c5d: xor r8, rax
    r8 = t99;

    // 0x141b75c67: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x141b75c6e: add rax, r14
    rax = t100;

    // 0x141b75c75: add r14, r9
    r14 = t101;

    // 0x141b75c78: mov rdx, r8
    rdx = v5048;

    // 0x141b75c7b: sub rdx, r14
    rdx = t102;

    // 0x141b75c88: mov r8, r13
    r8 = v4633;

    // 0x141b75c8b: xor r8, rsi
    r8 = t103;

    // 0x141b75c8e: imul r8, rsi
    r8 = t104;

    // 0x141b75c92: mov rcx, r8
    rcx = v5116;

    // 0x141b75c95: shr rcx, 0x3c
    rcx = t105;

    // 0x141b75c99: mov rax, r8
    rax = v5116;

    // 0x141b75c9c: shr rax, 0x20
    rax = t106;

    // 0x141b75ca0: shr rax, cl
    rax = t107;

    // 0x141b75cb4: add r12, rdx
    r12 = t108;

    // 0x141b75cb7: xor rax, r8
    rax = t109;

    // 0x141b75cba: imul rax, rsi
    rax = t110;

    // 0x141b75cc8: mov rsi, r13
    rsi = v4633;

    // 0x141b75ccb: xor rsi, rdx
    rsi = t111;

    // 0x141b75cce: imul rsi, rdx
    rsi = t112;

    // 0x141b75cd2: mov rcx, rsi
    rcx = v5188;

    // 0x141b75cd5: shr rcx, 0x3c
    rcx = t113;

    // 0x141b75cd9: mov r8, rsi
    r8 = v5188;

    // 0x141b75cdc: shr r8, 0x20
    r8 = t114;

    // 0x141b75ce0: shr r8, cl
    r8 = t115;

    // 0x141b75ce3: xor r8, rsi
    r8 = t116;

    // 0x141b75ce6: imul r8, rdx
    r8 = t117;

    // 0x141b75cea: xor r8, rax
    r8 = t118;

    // 0x141b75cf7: xor rdx, r8
    rdx = t119;

    // 0x141b75d04: mov r10, r13
    r10 = v4633;

    // 0x141b75d07: xor r10, r8
    r10 = t120;

    // 0x141b75d0a: imul r10, r8
    r10 = t121;

    // 0x141b75d0e: mov rcx, r10
    rcx = v5255;

    // 0x141b75d11: shr rcx, 0x3c
    rcx = t122;

    // 0x141b75d15: mov rsi, r10
    rsi = v5255;

    // 0x141b75d18: shr rsi, 0x20
    rsi = t123;

    // 0x141b75d1c: shr rsi, cl
    rsi = t124;

    // 0x141b75d1f: xor rsi, r10
    rsi = t125;

    // 0x141b75d22: imul rsi, r8
    rsi = t126;

    // 0x141b75d26: xor rsi, rax
    rsi = t127;

    // 0x141b75d33: mov r10, r13
    r10 = v4633;

    // 0x141b75d36: mov rdi, r13
    rdi = v4633;

    // 0x141b75d39: xor r10, r8
    r10 = t128;

    // 0x141b75d3c: imul r10, r8
    r10 = t129;

    // 0x141b75d40: mov rcx, r10
    rcx = v5315;

    // 0x141b75d43: shr rcx, 0x3c
    rcx = t130;

    // 0x141b75d47: mov rbx, r10
    rbx = v5315;

    // 0x141b75d4a: shr rbx, 0x20
    rbx = t131;

    // 0x141b75d4e: shr rbx, cl
    rbx = t132;

    // 0x141b75d5b: xor rcx, rsi
    rcx = t133;

    // 0x141b75d5e: or rcx, rdx
    rcx = t134;

    // 0x141b75d61: xor rbx, r10
    rbx = t135;

    // 0x141b75d64: imul rbx, r8
    rbx = t136;

    // 0x141b75d68: xor rbx, rax
    rbx = t137;

    // 0x141b75d75: xor rdx, rbx
    rdx = t138;

    // 0x141b75d78: imul r12, r11
    r12 = t139;

    // 0x141b75d86: mov r13, qword ptr [rbp - 0x10]
    r13 = v3769;

    // 0x141b75d8d: add r14, r12
    r14 = t140;

    // 0x141b75d9a: sub r8, r14
    r8 = t141;

    // 0x141b75dad: or rdx, rcx
    rdx = t142;

    // 0x141b75db0: sete sil
    rsi = t143;

    // 0x141b75db7: mov r11, r13
    r11 = v5464;

    // 0x141b75dc8: mov rsi, rdi
    rsi = v5306;

    // 0x141b75dcb: xor rsi, rdx
    rsi = t144;

    // 0x141b75dce: imul rsi, rdx
    rsi = t145;

    // 0x141b75dd2: mov rcx, rsi
    rcx = v5495;

    // 0x141b75dd5: shr rcx, 0x3c
    rcx = t146;

    // 0x141b75dd9: mov r10, rsi
    r10 = v5495;

    // 0x141b75ddc: shr r10, 0x20
    r10 = t147;

    // 0x141b75de0: shr r10, cl
    r10 = t148;

    // 0x141b75de3: xor r10, rsi
    r10 = t149;

    // 0x141b75de6: imul r10, rdx
    r10 = t150;

    // 0x141b75dea: xor r10, rax
    r10 = t151;

    // 0x141b75ded: sub r10, r14
    r10 = t152;

    // 0x141b75df0: sub r10, r8
    r10 = v5542;

    // 0x141b75dfd: add r13, r10
    r13 = t153;

    // 0x141b75e0f: add rax, r14
    rax = v5413;

    // 0x141b75e1c: sub rdi, rax
    rdi = t154;

    // 0x141b75e29: mov r15, qword ptr [rbp - 0x28]
    r15 = v3014;

    // 0x141b75e2d: mov r10, r15
    r10 = v5605;

    // 0x141b75e30: xor r10, r11
    r10 = t155;

    // 0x141b75e33: imul r10, r11
    r10 = t156;

    // 0x141b75e37: mov rcx, r10
    rcx = v5616;

    // 0x141b75e3a: shr rcx, 0x3c
    rcx = t157;

    // 0x141b75e3e: mov rdx, r10
    rdx = v5616;

    // 0x141b75e41: shr rdx, 0x20
    rdx = t158;

    // 0x141b75e45: shr rdx, cl
    rdx = t159;

    // 0x141b75e48: xor rdx, r10
    rdx = t160;

    // 0x141b75e55: mov rax, r15
    rax = v5605;

    // 0x141b75e58: mov r12, r15
    r12 = v5605;

    // 0x141b75e5b: xor rax, r10
    rax = t161;

    // 0x141b75e5e: imul rax, r10
    rax = t162;

    // 0x141b75e62: mov rcx, rax
    rcx = v5665;

    // 0x141b75e65: shr rcx, 0x3c
    rcx = t163;

    // 0x141b75e69: mov rbx, rax
    rbx = v5665;

    // 0x141b75e6c: shr rbx, 0x20
    rbx = t164;

    // 0x141b75e70: shr rbx, cl
    rbx = t165;

    // 0x141b75e73: imul rdx, r11
    rdx = t166;

    // 0x141b75e77: xor rbx, rax
    rbx = t167;

    // 0x141b75e7a: imul rbx, r10
    rbx = t168;

    // 0x141b75e7e: mov rax, qword ptr [rbp - 0x50]
    rax = v4116;

    // 0x141b75e82: mov r15, qword ptr [rbp - 0x60]
    r15 = v3270;

    // 0x141b75e94: xor rbx, rdx
    rbx = t169;

    // 0x141b75ea6: sete sil
    rsi = t170;

    // 0x141b75ebb: mov r10, r12
    r10 = v5656;

    // 0x141b75ebe: xor r10, rax
    r10 = t171;

    // 0x141b75ec1: imul r10, rax
    r10 = t172;

    // 0x141b75ec5: mov rcx, r10
    rcx = v5785;

    // 0x141b75ec8: shr rcx, 0x3c
    rcx = t173;

    // 0x141b75ecc: mov r11, r10
    r11 = v5785;

    // 0x141b75ecf: shr r11, 0x20
    r11 = t174;

    // 0x141b75ed3: shr r11, cl
    r11 = t175;

    // 0x141b75ed6: xor r11, r10
    r11 = t176;

    // 0x141b75ed9: imul r11, rax
    r11 = t177;

    // 0x141b75edd: xor r11, rdx
    r11 = t178;

    // 0x141b75eed: sete bl
    rbx = t179;

    // 0x141b75efd: mov r10, r12
    r10 = v5656;

    // 0x141b75f00: xor r10, rax
    r10 = t180;

    // 0x141b75f03: imul r10, rax
    r10 = t181;

    // 0x141b75f07: mov rcx, r10
    rcx = v5859;

    // 0x141b75f0a: shr rcx, 0x3c
    rcx = t182;

    // 0x141b75f0e: mov r11, r10
    r11 = v5859;

    // 0x141b75f11: shr r11, 0x20
    r11 = t183;

    // 0x141b75f15: shr r11, cl
    r11 = t184;

    // 0x141b75f18: xor r11, r10
    r11 = t185;

    // 0x141b75f1b: imul r11, rax
    r11 = t186;

    // 0x141b75f1f: mov eax, esi
    rax = t187;

    // 0x141b75f21: and al, bl
    rax = t188;

    // 0x141b75f23: and al, r15b
    rax = t189;

    // 0x141b75f26: xor r11, rdx
    r11 = t190;

    // 0x141b75f38: sete sil
    rsi = t191;

    // 0x141b75f49: mov r10, r12
    r10 = v5656;

    // 0x141b75f4c: xor r10, r11
    r10 = t192;

    // 0x141b75f4f: imul r10, r11
    r10 = t193;

    // 0x141b75f53: mov rcx, r10
    rcx = v5960;

    // 0x141b75f56: shr rcx, 0x3c
    rcx = t194;

    // 0x141b75f5a: mov r15, r10
    r15 = v5960;

    // 0x141b75f5d: shr r15, 0x20
    r15 = t195;

    // 0x141b75f61: shr r15, cl
    r15 = t196;

    // 0x141b75f6e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4175;

    // 0x141b75f72: mov r12, qword ptr [rbp - 0x20]
    r12 = v4208;

    // 0x141b75f7a: xor r15, r10
    r15 = t197;

    // 0x141b75f7d: imul r15, r11
    r15 = t198;

    // 0x141b75f81: xor r15, rdx
    r15 = t199;

    // 0x141b75f88: mov rcx, r15
    rcx = v6017;

    // 0x141b75f8b: sub rcx, r14
    rcx = t200;

    // 0x141b75f8e: sub rcx, r8
    rcx = v6037;

    // 0x141b75f91: sub rcx, r13
    rcx = v6045;

    // 0x141b75f94: sub rcx, rdi
    rcx = v6053;

    // 0x141b75fa1: add rdx, rcx
    rdx = t201;

    // 0x141b75fa4: add r9, qword ptr [rbp - 0x70]
    r9 = t202;

    // 0x141b75fa8: add r9, qword ptr [rbp - 0xa0]
    r9 = t203;

    // 0x141b75faf: add r9, qword ptr [rbp - 0x98]
    r9 = v6087;

    // 0x141b75fb6: add r9, rdi
    r9 = v6095;

    // 0x141b75fc3: add rcx, r9
    rcx = t204;

    // 0x141b75fcf: mov rbx, rax
    rbx = v6123;

    // 0x141b75fd2: add rcx, rdx
    rcx = v6113;

    // 0x141b75fd9: mov r15, qword ptr [rbp - 0x10]
    r15 = v5464;

    // 0x141b75fdd: or r15, qword ptr [rbp - 0xa8]
    r15 = v5431;

    // 0x141b75fe4: mov rax, qword ptr [rbp - 0xc8]
    rax = v4771;

    // 0x141b75feb: mov rdx, rax
    rdx = v6164;

    // 0x141b75fee: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4945;

    // 0x141b75ff5: or rdx, rsi
    rdx = t205;

    // 0x141b75ff8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4858;

    // 0x141b75fff: mov r8, rcx
    r8 = v6177;

    // 0x141b76002: or r8, rdx
    r8 = t206;

    // 0x141b76005: or al, sil
    rax = t207;

    // 0x141b76008: mov rsi, rax
    rsi = v6188;

    // 0x141b7600b: mov r14, qword ptr [rbp - 0x50]
    r14 = v4116;

    // 0x141b76014: mov rax, qword ptr [rbp - 0xe0]
    rax = v3820;

    // 0x141b7601d: or r8, rax
    r8 = v6181;

    // 0x141b76020: or cl, al
    rcx = t77;

    // 0x141b76022: or cl, sil
    rcx = t208;

    // 0x141b76025: mov r10, rcx
    r10 = v6226;

    // 0x141b76035: mov r11, qword ptr [rbp - 0x68]
    r11 = v2857;

    // 0x141b76039: mov rdi, r11
    rdi = v6244;

    // 0x141b7603c: mov rax, qword ptr [rbp - 0x100]
    rax = v2831;

    // 0x141b76043: sub rdi, rax
    rdi = t209;

    // 0x141b76046: add rdi, rsi
    rdi = t210;

    // 0x141b76053: add rsi, rdi
    rsi = t211;

    // 0x141b76056: imul rsi, qword ptr [rbp - 0x38]
    rsi = v6268;

    // 0x141b76069: sub r9, rax
    r9 = t212;

    // 0x141b7606c: sub r9, rsi
    r9 = t213;

    // 0x141b76079: add rdi, r9
    rdi = t214;

    // 0x141b7607c: imul rdi, qword ptr [rbp - 0x30]
    rdi = t215;

    // 0x141b76081: add rdi, rsi
    rdi = t216;

    // 0x141b76084: and r10b, dl
    r10 = t217;

    // 0x141b76087: mov r11, qword ptr [rbp - 0x80]
    r11 = v2818;

    // 0x141b7608b: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2962;

    // 0x141b76092: sub r11, r9
    r11 = t218;

    // 0x141b76095: movzx r12d, r10b
    r12 = t219;

    // 0x141b76099: add rax, rdi
    rax = t220;

    // 0x141b7609c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5720;

    // 0x141b760a0: mov r13, rdx
    r13 = v6355;

    // 0x141b760a3: or r13, rbx
    r13 = v6134;

    // 0x141b760a6: mov rsi, r15
    rsi = v6157;

    // 0x141b760a9: or rsi, r13
    rsi = v6359;

    // 0x141b760b0: neg rdi
    rdi = t221;

    // 0x141b760b7: or rsi, r12
    rsi = v6345;

    // 0x141b760ba: or r12, r15
    r12 = v6345;

    // 0x141b760bd: imul r12, r11
    r12 = t222;

    // 0x141b760c1: add r12, r9
    r12 = t223;

    // 0x141b760ce: sub r9, r12
    r9 = t224;

    // 0x141b760d1: mov r11, rdx
    r11 = v6355;

    // 0x141b760e5: sub r10, r12
    r10 = t225;

    // 0x141b760e8: add r12, r9
    r12 = v6416;

    // 0x141b760eb: sub r10, r9
    r10 = v6449;

    // 0x141b760f8: add r9, r10
    r9 = t226;

    // 0x141b760fb: mov rcx, rbx
    rcx = v6134;

    // 0x141b76102: add r9, r12
    r9 = v6457;

    // 0x141b76105: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2673;

    // 0x141b7610c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6136;

    // 0x141b76117: add rdi, rax
    rdi = v6347;

    // 0x141b7611e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2844;

    // 0x141b76122: mov rax, qword ptr [rbp - 0x108]
    rax = v3027;

    // 0x141b76129: sub rax, rdi
    rax = t227;

    // 0x141b76130: mov r9, qword ptr [rbp - 0x80]
    r9 = v2818;

    // 0x141b76134: sub r9, rdi
    r9 = t228;

    // 0x141b76137: add rdi, rax
    rdi = v6542;

    // 0x141b7613a: sub r9, rax
    r9 = v6560;

    // 0x141b76141: add r9, rdi
    r9 = v6568;

    // 0x141b76155: mov r12, qword ptr [rbp - 0x68]
    r12 = v2857;

    // 0x141b7617b: sub rdi, r9
    rdi = v6631;

    // 0x141b7618b: add r9, r12
    r9 = v6609;

    // 0x141b76192: mov rdx, rcx
    rdx = v6483;

    // 0x141b76195: add r10, r9
    r10 = v6656;

    // 0x141b761ac: mov rax, qword ptr [rbp - 0x120]
    rax = v2932;

    // 0x141b761b3: sub rax, rdi
    rax = t229;

    // 0x141b761c0: add r9, rax
    r9 = t230;

    // 0x141b761c3: imul rsi, r9
    rsi = t231;

    // 0x141b761d4: add r9, rsi
    r9 = t232;

    // 0x141b761de: mov r13, qword ptr [rbp - 0x128]
    r13 = v2949;

    // 0x141b761e5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4018;

    // 0x141b761ec: sub rcx, r13
    rcx = v6753;

    // 0x141b761ef: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6755;

    // 0x141b76202: lea rsi, [rcx + r13]
    rsi = v6763;

    // 0x141b76216: imul rdi, qword ptr [rbp - 0x30]
    rdi = t233;

    // 0x141b7621b: lea r9, [rcx + rdi]
    r9 = t234;

    // 0x141b7621f: neg r9
    r9 = t235;

    // 0x141b76237: sub r10, rdi
    r10 = t236;

    // 0x141b7623a: sub r10, r9
    r10 = v6825;

    // 0x141b76247: add r11, r10
    r11 = t237;

    // 0x141b7624a: mov rax, qword ptr [rbp - 0xe8]
    rax = v3636;

    // 0x141b76251: sub rax, r13
    rax = v6851;

    // 0x141b76257: add rsi, rdi
    rsi = t238;

    // 0x141b7625a: sub rax, rdi
    rax = t239;

    // 0x141b7625d: add rsi, r9
    rsi = v6869;

    // 0x141b76260: sub rax, r9
    rax = v6877;

    // 0x141b76263: mov r13, qword ptr [rbp - 0x48]
    r13 = v5720;

    // 0x141b7626b: add rsi, r11
    rsi = v6885;

    // 0x141b7626e: sub rax, r11
    rax = v6893;

    // 0x141b76275: add rax, rsi
    rax = v6907;

    // 0x141b7627f: or r8, r13
    r8 = v6212;

    // 0x141b76282: mov r11, r15
    r11 = v6157;

    // 0x141b76285: or r8, r15
    r8 = v6946;

    // 0x141b76288: or r8, rdx
    r8 = v6955;

    // 0x141b7628b: mov r15, rdx
    r15 = v6668;

    // 0x141b76298: imul rsi, r8
    rsi = t240;

    // 0x141b762a6: add rdi, rsi
    rdi = t241;

    // 0x141b762a9: imul rdi, qword ptr [rbp - 0x78]
    rdi = t242;

    // 0x141b762b5: mov r8, qword ptr [rbp - 0x130]
    r8 = v3001;

    // 0x141b762bc: mov r10, qword ptr [rbp - 0x110]
    r10 = v3291;

    // 0x141b762c3: sub r10, r8
    r10 = v7004;

    // 0x141b762c6: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2988;

    // 0x141b762cd: mov r9, qword ptr [rbp - 0x118]
    r9 = v3312;

    // 0x141b762d4: sbb r9, rdi
    r9 = v7016;

    // 0x141b762d7: mov ecx, dword ptr [rbp - 0x3c]
    rcx = t243;

    // 0x141b762da: and cl, byte ptr [rbp - 1]
    rcx = t244;

    // 0x141b762dd: mov rax, qword ptr [rbp - 0x60]
    rax = v3270;

    // 0x141b762e1: and cl, al
    rcx = t245;

    // 0x141b762e6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5761;

    // 0x141b762fa: mov rsi, r10
    rsi = v7006;

    // 0x141b76301: add rsi, r8
    rsi = v7002;

    // 0x141b76330: mov r8, r12
    r8 = v6609;

    // 0x141b76333: mov r9, qword ptr [rbp - 0x28]
    r9 = v3014;

    // 0x141b76337: sub r8, r9
    r8 = t246;

    // 0x141b7633a: add r8, rsi
    r8 = t247;

    // 0x141b76347: add rsi, r8
    rsi = t248;

    // 0x141b7634a: mov rax, qword ptr [rbp - 0x38]
    rax = v4708;

    // 0x141b7634e: imul rsi, rax
    rsi = v7157;

    // 0x141b76352: add r9, rsi
    r9 = t249;

    // 0x141b76355: sub rdi, r9
    rdi = t250;

    // 0x141b76362: add r8, rdi
    r8 = t251;

    // 0x141b76365: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4977;

    // 0x141b76369: imul r8, rcx
    r8 = t252;

    // 0x141b7637a: sub rdi, r9
    rdi = t253;

    // 0x141b7637d: add r9, r8
    r9 = t254;

    // 0x141b76380: add rsi, r8
    rsi = t255;

    // 0x141b76383: sub rdi, r8
    rdi = t256;

    // 0x141b76386: neg rsi
    rsi = t257;

    // 0x141b7638d: mov r12, r11
    r12 = v6953;

    // 0x141b76390: add r9, rsi
    r9 = v7220;

    // 0x141b76393: sub rdi, rsi
    rdi = v7236;

    // 0x141b763a0: add rsi, rdi
    rsi = t258;

    // 0x141b763a8: add rsi, r9
    rsi = v7258;

    // 0x141b763bf: mov r8, qword ptr [rbp - 0x90]
    r8 = v2805;

    // 0x141b763d6: add rsi, qword ptr [rbp - 0xd8]
    rsi = t259;

    // 0x141b763dd: imul rsi, rcx
    rsi = t260;

    // 0x141b763e1: mov r11, rcx
    r11 = v7197;

    // 0x141b763e4: sub r8, rsi
    r8 = t261;

    // 0x141b763f1: add rdi, r8
    rdi = t262;

    // 0x141b763f4: add r8, qword ptr [rbp - 0x20]
    r8 = t263;

    // 0x141b763fc: sub r8, rdi
    r8 = v7368;

    // 0x141b763ff: mov r9, r8
    r9 = v7380;

    // 0x141b7640c: add r8, r9
    r8 = t264;

    // 0x141b7640f: add rsi, rdx
    rsi = t265;

    // 0x141b76412: add rsi, rdi
    rsi = v7400;

    // 0x141b7641f: add rdx, rsi
    rdx = t266;

    // 0x141b76426: add rdx, r8
    rdx = v7418;

    // 0x141b7643a: mov r10, qword ptr [rbp - 0x88]
    r10 = v2859;

    // 0x141b76444: add rdx, qword ptr [rbp - 0x70]
    rdx = t267;

    // 0x141b76459: imul rdx, rax
    rdx = v7480;

    // 0x141b76467: imul rax, rcx
    rax = v7486;

    // 0x141b76479: imul rdi, r11
    rdi = t268;

    // 0x141b7647d: sub rax, rdi
    rax = t269;

    // 0x141b7648a: add r8, rax
    r8 = t270;

    // 0x141b76491: sub rax, r8
    rax = v7500;

    // 0x141b76494: add rsi, rax
    rsi = t271;

    // 0x141b7649b: sub rax, rsi
    rax = v7522;

    // 0x141b764a8: add r9, rax
    r9 = t272;

    // 0x141b764b2: add rdx, rdi
    rdx = t273;

    // 0x141b764b5: add rdx, r8
    rdx = v7572;

    // 0x141b764b8: add rdx, rsi
    rdx = v7580;

    // 0x141b764bb: add rdx, r9
    rdx = v7588;

    // 0x141b764c8: add rax, rdx
    rax = t274;

    // 0x141b764cb: add rax, qword ptr [rbp - 0x18]
    rax = t275;

    // 0x141b764cf: mov r12, rbx
    r12 = v6497;

    // 0x141b764d9: pop rbp
    rbp = v2057;

    // 0x140397286: mov rsp, r12
    rsp = v7622;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6489;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6523;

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
    rsi = v6588;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6732;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6927;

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
    rdi = v6987;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7288;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140397296: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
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
    *(uint8_t*)0x7fff001fee77 = t283;
    *(uint8_t*)0x7fff001fee76 = t284;
    *(uint8_t*)0x7fff001fee75 = t285;
    *(uint8_t*)0x7fff001fee74 = t286;
    *(uint8_t*)0x7fff001fee73 = t287;
    *(uint8_t*)0x7fff001fee72 = t288;
    *(uint8_t*)0x7fff001fee71 = t289;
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
    *(uint8_t*)0x7fff001fee97 = t290;
    *(uint8_t*)0x7fff001fee96 = t291;
    *(uint8_t*)0x7fff001fee95 = t292;
    *(uint8_t*)0x7fff001fee94 = t293;
    *(uint8_t*)0x7fff001fee93 = t294;
    *(uint8_t*)0x7fff001fee92 = t295;
    *(uint8_t*)0x7fff001fee91 = t296;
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
    *(uint8_t*)0x7fff001feecf = t297;
    *(uint8_t*)0x7fff001feece = t298;
    *(uint8_t*)0x7fff001feecd = t299;
    *(uint8_t*)0x7fff001feecc = t300;
    *(uint8_t*)0x7fff001feecb = t301;
    *(uint8_t*)0x7fff001feeca = t302;
    *(uint8_t*)0x7fff001feec9 = t303;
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
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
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
    *(uint8_t*)0x7fff001fef2f = t311;
    *(uint8_t*)0x7fff001fef2e = t312;
    *(uint8_t*)0x7fff001fef2d = t313;
    *(uint8_t*)0x7fff001fef2c = t314;
    *(uint8_t*)0x7fff001fef2b = t315;
    *(uint8_t*)0x7fff001fef2a = t316;
    *(uint8_t*)0x7fff001fef29 = t317;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t318;
    *(uint8_t*)0x7fff001fef3e = t319;
    *(uint8_t*)0x7fff001fef3d = t320;
    *(uint8_t*)0x7fff001fef3c = t321;
    *(uint8_t*)0x7fff001fef3b = t322;
    *(uint8_t*)0x7fff001fef3a = t323;
    *(uint8_t*)0x7fff001fef39 = t324;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t325;
    *(uint8_t*)0x7fff001fef46 = t326;
    *(uint8_t*)0x7fff001fef45 = t327;
    *(uint8_t*)0x7fff001fef44 = t328;
    *(uint8_t*)0x7fff001fef43 = t329;
    *(uint8_t*)0x7fff001fef42 = t330;
    *(uint8_t*)0x7fff001fef41 = t331;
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
    *(uint8_t*)0x7fff001fef67 = t332;
    *(uint8_t*)0x7fff001fef66 = t333;
    *(uint8_t*)0x7fff001fef65 = t334;
    *(uint8_t*)0x7fff001fef64 = t335;
    *(uint8_t*)0x7fff001fef63 = t336;
    *(uint8_t*)0x7fff001fef62 = t337;
    *(uint8_t*)0x7fff001fef61 = t338;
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
    *(uint8_t*)0x7fff001fef97 = t339;
    *(uint8_t*)0x7fff001fef96 = t340;
    *(uint8_t*)0x7fff001fef95 = t341;
    *(uint8_t*)0x7fff001fef94 = t342;
    *(uint8_t*)0x7fff001fef93 = t343;
    *(uint8_t*)0x7fff001fef92 = t344;
    *(uint8_t*)0x7fff001fef91 = t345;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t346;
    *(uint8_t*)0x7fff001fef9e = t347;
    *(uint8_t*)0x7fff001fef9d = t348;
    *(uint8_t*)0x7fff001fef9c = t349;
    *(uint8_t*)0x7fff001fef9b = t350;
    *(uint8_t*)0x7fff001fef9a = t351;
    *(uint8_t*)0x7fff001fef99 = t352;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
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

    // 0x1403a0032: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142990560: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14299056e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142990583: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141b754d5: push rbp
    *(uint8_t*)0x7fff001fee37 = t332;
    *(uint8_t*)0x7fff001fee36 = t333;
    *(uint8_t*)0x7fff001fee35 = t334;
    *(uint8_t*)0x7fff001fee34 = t335;
    *(uint8_t*)0x7fff001fee33 = t336;
    *(uint8_t*)0x7fff001fee32 = t337;
    *(uint8_t*)0x7fff001fee31 = t338;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b754e4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x3c;
    *(uint8_t*)0x7fff001feda6 = 0x49;
    *(uint8_t*)0x7fff001feda5 = 0x25;
    *(uint8_t*)0x7fff001feda4 = 0x4e;
    *(uint8_t*)0x7fff001feda3 = 0xda;
    *(uint8_t*)0x7fff001feda2 = 0x2d;
    *(uint8_t*)0x7fff001feda1 = 0xc6;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141b754f0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t360;
    *(uint8_t*)0x7fff001fedb6 = t361;
    *(uint8_t*)0x7fff001fedb5 = t362;
    *(uint8_t*)0x7fff001fedb4 = t363;
    *(uint8_t*)0x7fff001fedb3 = t364;
    *(uint8_t*)0x7fff001fedb2 = t365;
    *(uint8_t*)0x7fff001fedb1 = t366;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x141b754f9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t367;
    *(uint8_t*)0x7fff001fed36 = t368;
    *(uint8_t*)0x7fff001fed35 = t369;
    *(uint8_t*)0x7fff001fed34 = t370;
    *(uint8_t*)0x7fff001fed33 = t371;
    *(uint8_t*)0x7fff001fed32 = t372;
    *(uint8_t*)0x7fff001fed31 = t373;
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x141b75508: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t374;
    *(uint8_t*)0x7fff001fedde = t375;
    *(uint8_t*)0x7fff001feddd = t376;
    *(uint8_t*)0x7fff001feddc = t377;
    *(uint8_t*)0x7fff001feddb = t378;
    *(uint8_t*)0x7fff001fedda = t379;
    *(uint8_t*)0x7fff001fedd9 = t380;
    *(uint64_t*)0x7fff001fedd8 = v2844;

    // 0x141b7551c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2859;

    // 0x141b75538: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8d698c5a5d9fa726;

    // 0x141b75571: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t381;
    *(uint8_t*)0x7fff001fed16 = t382;
    *(uint8_t*)0x7fff001fed15 = t383;
    *(uint8_t*)0x7fff001fed14 = t384;
    *(uint8_t*)0x7fff001fed13 = t385;
    *(uint8_t*)0x7fff001fed12 = t386;
    *(uint8_t*)0x7fff001fed11 = t387;
    *(uint64_t*)0x7fff001fed10 = v2932;

    // 0x141b75584: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2949;

    // 0x141b75593: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v2962;

    // 0x141b755a2: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t395;
    *(uint8_t*)0x7fff001fedbe = t396;
    *(uint8_t*)0x7fff001fedbd = t397;
    *(uint8_t*)0x7fff001fedbc = t398;
    *(uint8_t*)0x7fff001fedbb = t399;
    *(uint8_t*)0x7fff001fedba = t400;
    *(uint8_t*)0x7fff001fedb9 = t401;
    *(uint64_t*)0x7fff001fedb8 = v2975;

    // 0x141b755ae: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2988;

    // 0x141b755bd: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3001;

    // 0x141b755cc: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t402;
    *(uint8_t*)0x7fff001fee0e = t403;
    *(uint8_t*)0x7fff001fee0d = t404;
    *(uint8_t*)0x7fff001fee0c = t405;
    *(uint8_t*)0x7fff001fee0b = t406;
    *(uint8_t*)0x7fff001fee0a = t407;
    *(uint8_t*)0x7fff001fee09 = t408;
    *(uint64_t*)0x7fff001fee08 = v3014;

    // 0x141b755d8: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x93;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0x26;
    *(uint8_t*)0x7fff001fed2c = 0x32;
    *(uint8_t*)0x7fff001fed2b = 0x54;
    *(uint8_t*)0x7fff001fed2a = 0x44;
    *(uint8_t*)0x7fff001fed29 = 0x44;
    *(uint64_t*)0x7fff001fed28 = v3027;

    // 0x141b755df: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fece7 = t374;
    *(uint8_t*)0x7fff001fece6 = t375;
    *(uint8_t*)0x7fff001fece5 = t376;
    *(uint8_t*)0x7fff001fece4 = t377;
    *(uint8_t*)0x7fff001fece3 = t378;
    *(uint8_t*)0x7fff001fece2 = t379;
    *(uint8_t*)0x7fff001fece1 = t380;
    *(uint64_t*)0x7fff001fece0 = v2844;

    // 0x141b75604: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001fece7 = t395;
    *(uint8_t*)0x7fff001fece6 = t396;
    *(uint8_t*)0x7fff001fece5 = t397;
    *(uint8_t*)0x7fff001fece4 = t398;
    *(uint8_t*)0x7fff001fece3 = t399;
    *(uint8_t*)0x7fff001fece2 = t400;
    *(uint8_t*)0x7fff001fece1 = t401;
    *(uint64_t*)0x7fff001fece0 = v2975;

    // 0x141b75629: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fece7 = t388;
    *(uint8_t*)0x7fff001fece6 = t389;
    *(uint8_t*)0x7fff001fece5 = t390;
    *(uint8_t*)0x7fff001fece4 = t391;
    *(uint8_t*)0x7fff001fece3 = t392;
    *(uint8_t*)0x7fff001fece2 = t393;
    *(uint8_t*)0x7fff001fece1 = t394;
    *(uint64_t*)0x7fff001fece0 = v2962;

    // 0x141b7566e: mov qword ptr [rsi + rax], rdi
    *(uint64_t*)0x7fff001fece0 = v3173;

    // 0x141b756d7: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x7d;
    *(uint8_t*)0x7fff001fed26 = 0xf;
    *(uint8_t*)0x7fff001fed25 = 0x34;
    *(uint8_t*)0x7fff001fed24 = 0x56;
    *(uint8_t*)0x7fff001fed23 = 0x3d;
    *(uint8_t*)0x7fff001fed22 = 0xfc;
    *(uint8_t*)0x7fff001fed21 = 0x79;
    *(uint64_t*)0x7fff001fed20 = v3291;

    // 0x141b756e7: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3312;

    // 0x141b756ee: mov qword ptr [rsi + rax], rdx
    *(uint64_t*)0x7fff001fece0 = v3154;

    // 0x141b757e4: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x81;
    *(uint8_t*)0x7fff001fed4e = 0xf;
    *(uint8_t*)0x7fff001fed4d = 0x44;
    *(uint8_t*)0x7fff001fed4c = 0x64;
    *(uint8_t*)0x7fff001fed4b = 0xc2;
    *(uint8_t*)0x7fff001fed4a = 0x23;
    *(uint8_t*)0x7fff001fed49 = 0xf9;
    *(uint64_t*)0x7fff001fed48 = v3636;

    // 0x141b757f2: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x7d;
    *(uint8_t*)0x7fff001fece6 = 0xf;
    *(uint8_t*)0x7fff001fece5 = 0x34;
    *(uint8_t*)0x7fff001fece4 = 0x56;
    *(uint128_t*)0x7fff001fece0 = 0x7d0f34563dfc791c;

    // 0x141b75827: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fece3 = 0x42;
    *(uint8_t*)0x7fff001fece2 = 0x3;
    *(uint8_t*)0x7fff001fece1 = 0xb8;
    *(uint32_t*)0x7fff001fece0 = 0x4203b864;

    // 0x141b75843: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xee6a463a2cb48ce8;

    // 0x141b7584d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3769;

    // 0x141b7585d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x487b938b94bbcd5e;

    // 0x141b7586f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x487b938b94bbcd5d;

    // 0x141b75879: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3820;

    // 0x141b75917: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2857;

    // 0x141b7591e: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v4018;

    // 0x141b75936: mov qword ptr [r8 + rcx], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4041;

    // 0x141b7598f: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3270;

    // 0x141b7599a: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4175;

    // 0x141b759ac: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4208;

    // 0x141b75ad9: cmp r10, rax
    *(bytes<0>*)<sym> = t409;

    // 0x141b75ae0: and r14d, edi
    *(bytes<0>*)<sym> = t410;

    // 0x141b75b4b: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x7a;
    *(uint8_t*)0x7fff001fede6 = 0x76;
    *(uint8_t*)0x7fff001fede5 = 0x28;
    *(uint8_t*)0x7fff001fede4 = 0x9b;
    *(uint8_t*)0x7fff001fede3 = 0xfd;
    *(uint8_t*)0x7fff001fede2 = 0x87;
    *(uint8_t*)0x7fff001fede1 = 0xa8;
    *(uint64_t*)0x7fff001fede0 = v4116;

    // 0x141b75b51: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4708;

    // 0x141b75b82: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4771;

    // 0x141b75bca: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4858;

    // 0x141b75c13: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4945;

    // 0x141b75c28: and ecx, edx
    *(bytes<0>*)<sym> = t411;

    // 0x141b75c2d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t412;
    *(uint8_t*)0x7fff001fee06 = t413;
    *(uint8_t*)0x7fff001fee05 = t414;
    *(uint8_t*)0x7fff001fee04 = t415;
    *(uint8_t*)0x7fff001fee03 = t416;
    *(uint8_t*)0x7fff001fee02 = t417;
    *(uint8_t*)0x7fff001fee01 = t418;
    *(uint64_t*)0x7fff001fee00 = v4977;

    // 0x141b75c60: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t419;
    *(uint8_t*)0x7fff001fed5e = t420;
    *(uint8_t*)0x7fff001fed5d = t421;
    *(uint8_t*)0x7fff001fed5c = t422;
    *(uint8_t*)0x7fff001fed5b = t423;
    *(uint8_t*)0x7fff001fed5a = t424;
    *(uint8_t*)0x7fff001fed59 = t425;
    *(uint64_t*)0x7fff001fed58 = v5048;

    // 0x141b75c71: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t426;
    *(uint8_t*)0x7fff001fedc6 = t427;
    *(uint8_t*)0x7fff001fedc5 = t428;
    *(uint8_t*)0x7fff001fedc4 = t429;
    *(uint8_t*)0x7fff001fedc3 = t430;
    *(uint8_t*)0x7fff001fedc2 = t431;
    *(uint8_t*)0x7fff001fedc1 = t432;
    *(uint64_t*)0x7fff001fedc0 = v5068;

    // 0x141b75ca3: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141b75d7c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t433;
    *(uint8_t*)0x7fff001fed96 = t434;
    *(uint8_t*)0x7fff001fed95 = t435;
    *(uint8_t*)0x7fff001fed94 = t436;
    *(uint8_t*)0x7fff001fed93 = t437;
    *(uint8_t*)0x7fff001fed92 = t438;
    *(uint8_t*)0x7fff001fed91 = t439;
    *(uint64_t*)0x7fff001fed90 = v5387;

    // 0x141b75da0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5431;

    // 0x141b75dba: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5464;

    // 0x141b75e08: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5572;

    // 0x141b75e8c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5720;

    // 0x141b75ea3: cmp rbx, rax
    *(bytes<0>*)<sym> = t440;

    // 0x141b75eaa: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5761;

    // 0x141b75eea: cmp r11, rax
    *(bytes<0>*)<sym> = t441;

    // 0x141b75ef0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t442;
    *(uint8_t*)0x7fff001fee2f = t442;

    // 0x141b75f1f: mov eax, esi
    *(bytes<0>*)<sym> = t443;

    // 0x141b75f35: cmp r11, rcx
    *(bytes<0>*)<sym> = t444;

    // 0x141b75f3c: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t445;
    *(uint32_t*)0x7fff001fedf4 = t446;

    // 0x141b75f76: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5993;

    // 0x141b75f84: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v6017;

    // 0x141b75fd5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t454;
    *(uint8_t*)0x7fff001fee1e = t455;
    *(uint8_t*)0x7fff001fee1d = t456;
    *(uint8_t*)0x7fff001fee1c = t457;
    *(uint8_t*)0x7fff001fee1b = t458;
    *(uint8_t*)0x7fff001fee1a = t459;
    *(uint8_t*)0x7fff001fee19 = t460;
    *(uint64_t*)0x7fff001fee18 = v6136;

    // 0x141b76095: movzx r12d, r10b
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x141b760ac: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6359;

    // 0x141b76110: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t463;
    *(uint8_t*)0x7fff001fee46 = t464;
    *(uint8_t*)0x7fff001fee45 = t465;
    *(uint8_t*)0x7fff001fee44 = t466;
    *(uint8_t*)0x7fff001fee43 = t467;
    *(uint8_t*)0x7fff001fee42 = t468;
    *(uint8_t*)0x7fff001fee41 = t469;
    *(uint64_t*)0x7fff001fee40 = v6499;

    // 0x141b76113: mov qword ptr [rbx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v6489;

    // 0x141b7611a: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t477;
    *(uint8_t*)0x7fff001fee76 = t478;
    *(uint8_t*)0x7fff001fee75 = t479;
    *(uint8_t*)0x7fff001fee74 = t480;
    *(uint8_t*)0x7fff001fee73 = t481;
    *(uint8_t*)0x7fff001fee72 = t482;
    *(uint8_t*)0x7fff001fee71 = t483;
    *(uint64_t*)0x7fff001fee70 = v6523;

    // 0x141b76144: mov qword ptr [rbx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t484;
    *(uint8_t*)0x7fff001feece = t485;
    *(uint8_t*)0x7fff001feecd = t486;
    *(uint8_t*)0x7fff001feecc = t487;
    *(uint8_t*)0x7fff001feecb = t488;
    *(uint8_t*)0x7fff001feeca = t489;
    *(uint8_t*)0x7fff001feec9 = t490;
    *(uint64_t*)0x7fff001feec8 = v6588;

    // 0x141b76198: mov qword ptr [rbx + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6670;

    // 0x141b761d7: mov qword ptr [rbx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t491;
    *(uint8_t*)0x7fff001fef2e = t492;
    *(uint8_t*)0x7fff001fef2d = t493;
    *(uint8_t*)0x7fff001fef2c = t494;
    *(uint8_t*)0x7fff001fef2b = t495;
    *(uint8_t*)0x7fff001fef2a = t496;
    *(uint8_t*)0x7fff001fef29 = t497;
    *(uint64_t*)0x7fff001fef28 = v6732;

    // 0x141b76278: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t498;
    *(uint8_t*)0x7fff001fef36 = t499;
    *(uint8_t*)0x7fff001fef35 = t500;
    *(uint8_t*)0x7fff001fef34 = t501;
    *(uint8_t*)0x7fff001fef33 = t502;
    *(uint8_t*)0x7fff001fef32 = t503;
    *(uint8_t*)0x7fff001fef31 = t504;
    *(uint64_t*)0x7fff001fef30 = v6927;

    // 0x141b762ae: mov qword ptr [rbx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t505;
    *(uint8_t*)0x7fff001fef9e = t506;
    *(uint8_t*)0x7fff001fef9d = t507;
    *(uint8_t*)0x7fff001fef9c = t508;
    *(uint8_t*)0x7fff001fef9b = t509;
    *(uint8_t*)0x7fff001fef9a = t510;
    *(uint8_t*)0x7fff001fef99 = t511;
    *(uint64_t*)0x7fff001fef98 = v6987;

    // 0x141b762d7: mov ecx, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t446;

    // 0x141b76307: mov qword ptr [rbx + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7090;

    // 0x141b7630e: mov qword ptr [rbx + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7082;

    // 0x141b763ab: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v7288;

    // 0x141b76429: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v7430;

    // 0x141b76448: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t526;
    *(uint8_t*)0x7fff001fefe6 = t527;
    *(uint8_t*)0x7fff001fefe5 = t528;
    *(uint8_t*)0x7fff001fefe4 = t529;
    *(uint8_t*)0x7fff001fefe3 = t530;
    *(uint8_t*)0x7fff001fefe2 = t531;
    *(uint8_t*)0x7fff001fefe1 = t532;
    *(uint64_t*)0x7fff001fefe0 = v7461;

    // 0x140397289: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x14039728e;

    // 0x140397296: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x14039729a;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t533;
    *(uint8_t*)0x7fff001ff038 = t533;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t534;
    *(uint8_t*)0x7fff001ff038 = t534;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t535;
    *(uint8_t*)0x7fff001ff038 = t535;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t536;
    *(uint8_t*)0x7fff001ff038 = t536;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t537;
    *(uint8_t*)0x7fff001ff038 = t537;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t538;
    *(uint8_t*)0x7fff001ff038 = t538;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t539;
    *(uint8_t*)0x7fff001ff038 = t539;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t540;
    *(uint8_t*)0x7fff001ff038 = t540;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t541;
    *(uint8_t*)0x7fff001ff038 = t541;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t542;
    *(uint8_t*)0x7fff001ff038 = t542;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t543;
    *(uint8_t*)0x7fff001ff038 = t543;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t544;
    *(uint8_t*)0x7fff001ff038 = t544;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t545;
    *(uint8_t*)0x7fff001ff038 = t545;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t546;
    *(uint8_t*)0x7fff001ff038 = t546;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t547;
    *(uint8_t*)0x7fff001ff038 = t547;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t548;
    *(uint8_t*)0x7fff001ff038 = t548;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t549;
    *(uint8_t*)0x7fff001ff038 = t549;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t550;
    *(uint8_t*)0x7fff001ff038 = t550;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t551;
    *(uint8_t*)0x7fff001ff038 = t551;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t552;
    *(uint8_t*)0x7fff001ff038 = t552;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t553;
    *(uint8_t*)0x7fff001ff038 = t553;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t554;
    *(uint8_t*)0x7fff001ff038 = t554;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t555;
    *(uint8_t*)0x7fff001ff038 = t555;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t556;
    *(uint8_t*)0x7fff001ff038 = t556;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t557;
    *(uint8_t*)0x7fff001ff038 = t557;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t558;
    *(uint8_t*)0x7fff001ff038 = t558;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t559;
    *(uint8_t*)0x7fff001ff038 = t559;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t560;
    *(uint8_t*)0x7fff001ff038 = t560;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t561;
    *(uint8_t*)0x7fff001ff038 = t561;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t562;
    *(uint8_t*)0x7fff001ff038 = t562;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t563;
    *(uint8_t*)0x7fff001ff038 = t563;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t564;
    *(uint8_t*)0x7fff001ff038 = t564;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t565;
    *(uint8_t*)0x7fff001ff038 = t565;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t566;
    *(uint8_t*)0x7fff001ff038 = t566;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t567;
    *(uint8_t*)0x7fff001ff038 = t567;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t568;
    *(uint8_t*)0x7fff001ff038 = t568;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t569;
    *(uint8_t*)0x7fff001ff038 = t569;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t570;
    *(uint8_t*)0x7fff001ff038 = t570;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t571;
    *(uint8_t*)0x7fff001ff038 = t571;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t572;
    *(uint8_t*)0x7fff001ff038 = t572;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t573;
    *(uint8_t*)0x7fff001ff038 = t573;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t574;
    *(uint8_t*)0x7fff001ff038 = t574;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff038 = t575;
    *(uint8_t*)0x7fff001ff038 = t575;
```
