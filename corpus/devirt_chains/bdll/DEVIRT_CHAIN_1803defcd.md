# Devirtualized pseudocode — chain bdll_1803defcd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803defcd` |
| seed | `0xf5507a032f352f18` |
| insns_emulated | `3698` |
| expected_insns | `995` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfb912bdfbdf6c613` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 994 |
| raw mem_writes | 6429 |
| stmts after lifting | 2347 |
| constant-only writes before fold | 953 |
| constant-only writes after fold  | 953 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 484 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x438f6d69d76ffb5c
   rcx = 0xef13d79eec681745
   rdx = 0x10
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0xfb912bdfbdf6c615
```

## CSE common sub-expressions

```
    t1 = (v2980 + v2796)
    t2 = (v2987 - v2971)
    t3 = (v3003 + v2995)
    t4 = (v3015 + v3036)
    t5 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t6 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041)
    t7 = (v3840 - v2794)
    t8 = (v3842 + v3699)
    t9 = (v3850 - v3813)
   t10 = (v3864 - v3860)
   t11 = (v3880 + v3872)
   t12 = -(v3916)
   t13 = (v3906 + v3916)
   t14 = (v3976 - v3974)
   t15 = (v3978 - v3967)
   t16 = (v3994 + v3986)
   t17 = concat(extract<63:8>(v3916), 0x0)
   t18 = concat(extract<63:8>(v3916), 0x1)
   t19 = (v3967 + v3974)
   t20 = (v4021 + v4017)
   t21 = zext<?>(v4050)
   t22 = zext<?>(v4068)
   t23 = zext<?>(v4076)
   t24 = zext<?>(v4079)
   t25 = zext<?>(v4089)
   t26 = concat(0x0, (((~(v4099) & ~(v4103)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4109)
   t28 = zext<?>(v4118)
   t29 = zext<?>(v4126)
   t30 = (v4164 + v3974)
   t31 = (v4164 + v3124)
   t32 = (v4174 - v4200)
   t33 = (v4182 - v4200)
   t34 = (v4190 + v4200)
   t35 = (v4212 - v4228)
   t36 = (v4220 + v4228)
   t37 = (v4629 ^ v4625)
   t38 = (v4631 * v4625)
   t39 = (v4642 >> 0x3c)
   t40 = (v4651 >> 0x20)
   t41 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t42 = (v4660 ^ v4638)
   t43 = (v4678 * v4625)
   t44 = (v4691 ^ v4689)
   t45 = (v4693 * v4689)
   t46 = (v4704 >> 0x3c)
   t47 = (v4713 >> 0x20)
   t48 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t49 = (v4722 ^ v4700)
   t50 = (v4729 * v4689)
   t51 = (v4685 ^ v4736)
   t52 = (v4749 ^ v4747)
   t53 = (v4751 * v4747)
   t54 = (v4762 >> 0x3c)
   t55 = (v4771 >> 0x20)
   t56 = (v4773 >> (zext<64>(extract<7:0>(v4764)) & 0x3f))
   t57 = (v4787 ^ v4740)
   t58 = (v4780 ^ v4758)
   t59 = (v4796 * v4747)
   t60 = (v4803 ^ v4736)
   t61 = (v4814 ^ v4807)
   t62 = (v4816 | v4789)
   t63 = (v4832 ^ v4830)
   t64 = (v4834 * v4830)
   t65 = (v4845 >> 0x3c)
   t66 = (v4854 >> 0x20)
   t67 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
   t68 = (v4863 ^ v4841)
   t69 = (v4870 * v4830)
   t70 = (v4877 ^ v4736)
   t71 = (v4888 ^ v4881)
   t72 = (v4890 | v4823)
   t73 = concat(0x0, ((v4959 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4965)
   t75 = (v4988 ^ v4986)
   t76 = (v4990 * v4986)
   t77 = (v5001 >> 0x3c)
   t78 = (v5010 >> 0x20)
   t79 = (v5012 >> (zext<64>(extract<7:0>(v5003)) & 0x3f))
   t80 = (v5019 ^ v4997)
   t81 = (v5026 * v4986)
   t82 = (v5033 ^ v4736)
   t83 = (v5063 - v5055)
   t84 = (v5073 + v5065)
   t85 = (v5075 * v4973)
   t86 = (v5091 ^ v5089)
   t87 = (v5093 * v5089)
   t88 = (v5104 >> 0x3c)
   t89 = (v5113 >> 0x20)
   t90 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
   t91 = (v5087 + v5055)
   t92 = (v5122 ^ v5100)
   t93 = (v5137 * v5089)
   t94 = (v5150 ^ v5148)
   t95 = (v5152 * v5148)
   t96 = (v5163 >> 0x3c)
   t97 = (v5172 >> 0x20)
   t98 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t99 = (v5181 ^ v5159)
  t100 = (v5188 * v5148)
  t101 = (v5195 ^ v5144)
  t102 = (v5206 ^ v5199)
  t103 = (v5217 ^ v5215)
  t104 = (v5219 * v5215)
  t105 = (v5230 >> 0x3c)
  t106 = (v5239 >> 0x20)
  t107 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
  t108 = (v5248 ^ v5226)
  t109 = (v5255 * v5215)
  t110 = (v5262 ^ v5144)
  t111 = (v5275 ^ v5273)
  t112 = (v5279 * v5273)
  t113 = (v5290 >> 0x3c)
  t114 = (v5299 >> 0x20)
  t115 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
  t116 = (v5315 ^ v5266)
  t117 = (v5317 | v5208)
  t118 = (v5308 ^ v5286)
  t119 = (v5331 * v5273)
  t120 = (v5338 ^ v5144)
  t121 = (v5349 ^ v5342)
  t122 = (v5382 - v5129)
  t123 = (v5351 | v5324)
  t124 = concat(0x0, ((v5423 == 1) ? 0x1 : 0x0))
  t125 = (v5429 ^ v5427)
  t126 = (v5431 * v5427)
  t127 = (v5442 >> 0x3c)
  t128 = (v5451 >> 0x20)
  t129 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
  t130 = zext<?>(v5467)
  t131 = (v5460 ^ v5438)
  t132 = (v5488 * v5427)
  t133 = (v5495 ^ v5144)
  t134 = (v5517 - v5384)
  t135 = (v5519 - v5407)
  t136 = (v5552 ^ v5548)
  t137 = (v5554 * v5548)
  t138 = (v5565 >> 0x3c)
  t139 = (v5574 >> 0x20)
  t140 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
  t141 = (v5590 + v5540)
  t142 = (v5583 ^ v5561)
  t143 = (v5600 * v5548)
  t144 = (v5613 ^ v5611)
  t145 = (v5615 * v5611)
  t146 = (v5626 >> 0x3c)
  t147 = (v5635 >> 0x20)
  t148 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
  t149 = (v5644 ^ v5622)
  t150 = (v5651 * v5611)
  t151 = (v5607 ^ v5658)
  t152 = (v5669 ^ v5662)
  t153 = (v5680 ^ v5678)
  t154 = (v5682 * v5678)
  t155 = (v5693 >> 0x3c)
  t156 = (v5702 >> 0x20)
  t157 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t158 = (v5711 ^ v5689)
  t159 = (v5718 * v5678)
  t160 = (v5725 ^ v5658)
  t161 = (v5736 ^ v5729)
  t162 = (v5592 * v5475)
  t163 = (v5407 + v5745)
  t164 = (v5760 + v5527)
  t165 = (v5770 - v5762)
  t166 = (v5738 | v5671)
  t167 = concat(extract<63:8>(v5671), ((v5802 == 1) ? 0x1 : 0x0))
  t168 = (v5808 ^ v5806)
  t169 = (v5810 * v5806)
  t170 = (v5821 >> 0x3c)
  t171 = (v5830 >> 0x20)
  t172 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t173 = concat(extract<63:8>(v5671), 0x0)
  t174 = (v5839 ^ v5817)
  t175 = (v5866 * v5806)
  t176 = (v5873 ^ v5658)
  t177 = concat(0x0, ((v5892 == 1) ? 0x1 : 0x0))
  t178 = (v5550 ^ v5915)
  t179 = (v5917 * v5915)
  t180 = (v5928 >> 0x3c)
  t181 = (v5937 >> 0x20)
  t182 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
  t183 = (v5946 ^ v5924)
  t184 = (v5953 * v5915)
  t185 = (v5960 ^ v5658)
  t186 = (v5982 - v5384)
  t187 = (v5984 - v5407)
  t188 = (v5992 - v5745)
  t189 = (v6016 + v6008)
  t190 = (v5762 + v3023)
  t191 = (v6042 + v6034)
  t192 = (v6088 - v6086)
  t193 = (v6102 - v6086)
  t194 = (v6086 + v6098)
  t195 = (v6104 - v6098)
  t196 = (v6134 | v6148)
  t197 = (v6150 | v6141)
  t198 = (v6120 * v6157)
  t199 = (v6175 + v6112)
  t200 = zext<?>(v6232)
  t201 = (v6235 - v6233)
  t202 = (v6261 * v6237)
  t203 = (v6211 ^ v3165)
  t204 = (v6267 - v6233)
  t205 = (v6233 + v6263)
  t206 = (v6274 - v6263)
  t207 = (v6237 - v6263)
  t208 = (v6282 + v6306)
  t209 = (v6318 - v6306)
  t210 = (v6320 * v6328)
  t211 = (v6335 + v6310)
  t212 = (v6371 - v6369)
  t213 = (v6381 * v6373)
  t214 = (v6387 - v6369)
  t215 = (v6389 - v6383)
  t216 = (v6405 - v6383)
  t217 = (v6383 + v6369)
  t218 = (v6415 + v6423)
  t219 = (v6407 - v6423)
  t220 = (v6435 * v6328)
  t221 = (v6443 + v6427)
  t222 = (v6486 - v6468)
  t223 = (v6488 + v6496)
  t224 = (v6254 * v6498)
  t225 = (v6514 & v6510)
  t226 = (v6529 & v6510)
  t227 = (v6594 & v6510)
  t228 = -(v6605)
  t229 = (v6607 & v6510)
  t230 = (v6586 - v6603)
  t231 = (v6632 & v6510)
  t232 = (v6622 + 0x10)
  t233 = (v6641 & v6510)
  t234 = (v6656 >> 0x28)
  t235 = (v6674 >> 0x28)
  t236 = concat(0x0, (((~(v6723) & ~(v6727)) == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((~(v6740) & ~(v6744)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v6756)
  t239 = zext<?>(v6759)
  t240 = zext<?>(v6768)
  t241 = zext<?>(v6847)
  t242 = zext<?>(v6864)
  t243 = zext<?>(v6881)
  t244 = zext<?>(v6890)
  t245 = (v6899 + v6506)
  t246 = (v6649 - v6901)
  t247 = (v6909 + v6917)
  t248 = (v6891 << 0x28)
  t249 = (v6919 + v6927)
  t250 = (v6498 - v6506)
  t251 = (v6942 - v6952)
  t252 = (v6952 + v6901)
  t253 = (v6972 + v6964)
  t254 = (v6956 * v6982)
  t255 = (v6974 + v6984)
  t256 = (v7023 | v7021)
  t257 = (v7013 * v7025)
  t258 = (v7055 - v7057)
  t259 = (v7059 * v7025)
  t260 = (v7067 + v7057)
  t261 = (v7090 - v7092)
  t262 = (v7094 * v7025)
  t263 = (v7102 + v7092)
  t264 = (v7125 - v7127)
  t265 = (v7129 * v7025)
  t266 = (v7137 + v7127)
  t267 = (v7162 - v7164)
  t268 = (v7166 * v7025)
  t269 = (v7174 + v7164)
  t270 = zext<?>(v7197)
  t271 = -(v7198)
  t272 = (v7212 + v7198)
  t273 = (v7224 & v7232)
  t274 = -(v7216)
  t275 = (v7253 * v7243)
  t276 = zext<?>(v7269)
  t277 = (v7270 << 0x28)
  t278 = (v7216 + v7255)
  t279 = (v7234 - v7285)
  t280 = (v7293 + v7278)
  t281 = (v7243 - v7255)
  t282 = (v7309 - v7317)
  t283 = (v7321 * v6982)
  t284 = (v7317 + v7285)
  t285 = (v7333 + v7329)
  t286 = (v7360 - v7362)
  t287 = (v7364 * v7025)
  t288 = (v7372 + v7362)
  t289 = (v7395 + v5037)
  t290 = (v7397 + v7409)
  t291 = (v7409 + v5499)
  t292 = (v7417 * v7251)
  t293 = (v7425 - v7433)
  t294 = (v7445 + v7437)
  t295 = (v7486 + v5964)
  t296 = (v7526 + v7518)
  t297 = (v7558 - v7433)
  t298 = (v7447 * v7576)
  t299 = (v7566 + v7578)
  t300 = (v7568 - v7578)
  t301 = (v7598 + v7590)
  t302 = (v7703 * v7251)
  t303 = (v7697 - v7705)
  t304 = (v7717 + v7709)
  t305 = (v7709 - v7727)
  t306 = (v7701 + v7731)
  t307 = (v7739 * v7576)
  t308 = (v7731 - v7747)
  t309 = (v7761 + v7759)
  t310 = (v7775 + v7705)
  t311 = (v7783 + v7727)
  t312 = (v7791 + v7747)
  t313 = (v7815 + v7807)
  t314 = (v7817 + v6067)
  t315 = (v8047 * v8045)
  t316 = (v8053 >> 0x20)
  t317 = (v8062 >> 0x3c)
  t318 = (v8055 >> (zext<64>(extract<7:0>(v8064)) & 0x3f))
  t319 = (v8071 ^ v8049)
  t320 = (v8078 * v8045)
  t321 = (v8085 ^ v7865)
  t322 = (v8100 - v8096)
  t323 = (v8110 - v8102)
  t324 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t325 = (v8122 - v8096)
  t326 = zext<?>(v8143)
  t327 = concat(extract<63:8>(v8144), (extract<7:0>(v8143) ^ 0x8d))
  t328 = (v8155 >> (zext<64>((extract<7:0>(v8143) ^ 0x8d)) & 0x3f))
  t329 = (v8164 * v8089)
  t330 = (v8170 ^ v8166)
  t331 = (v8179 ^ v8157)
  t332 = (v8157 + v8124)
  t333 = (((v8198 | v8202) == 1) ? v8041 : v8188)
  t334 = (((~(v8208) & ~(v8212)) == 1) ? v8172 : v8204)
  t335 = (v8216 * v8089)
  t336 = (v8222 ^ v7865)
  t337 = (v8224 ^ v8218)
  t338 = (v8238 * v8089)
  t339 = (v8244 - v8240)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2054)
  t383 = extract<55:48>(v2054)
  t384 = extract<47:40>(v2054)
  t385 = extract<39:32>(v2054)
  t386 = extract<31:24>(v2054)
  t387 = extract<23:16>(v2054)
  t388 = extract<15:8>(v2054)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2247)
  t397 = extract<55:48>(v2247)
  t398 = extract<47:40>(v2247)
  t399 = extract<39:32>(v2247)
  t400 = extract<31:24>(v2247)
  t401 = extract<23:16>(v2247)
  t402 = extract<15:8>(v2247)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2053)
  t411 = extract<55:48>(v2053)
  t412 = extract<47:40>(v2053)
  t413 = extract<39:32>(v2053)
  t414 = extract<31:24>(v2053)
  t415 = extract<23:16>(v2053)
  t416 = extract<15:8>(v2053)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v2796)
  t425 = extract<55:48>(v2796)
  t426 = extract<47:40>(v2796)
  t427 = extract<39:32>(v2796)
  t428 = extract<31:24>(v2796)
  t429 = extract<23:16>(v2796)
  t430 = extract<15:8>(v2796)
  t431 = extract<63:56>(v3048)
  t432 = extract<55:48>(v3048)
  t433 = extract<47:40>(v3048)
  t434 = extract<39:32>(v3048)
  t435 = extract<31:24>(v3048)
  t436 = extract<23:16>(v3048)
  t437 = extract<15:8>(v3048)
  t438 = extract<63:56>(v3061)
  t439 = extract<55:48>(v3061)
  t440 = extract<47:40>(v3061)
  t441 = extract<39:32>(v3061)
  t442 = extract<31:24>(v3061)
  t443 = extract<23:16>(v3061)
  t444 = extract<15:8>(v3061)
  t445 = extract<63:56>(v3098)
  t446 = extract<55:48>(v3098)
  t447 = extract<47:40>(v3098)
  t448 = extract<39:32>(v3098)
  t449 = extract<31:24>(v3098)
  t450 = extract<23:16>(v3098)
  t451 = extract<15:8>(v3098)
  t452 = extract<63:56>(v3111)
  t453 = extract<55:48>(v3111)
  t454 = extract<47:40>(v3111)
  t455 = extract<39:32>(v3111)
  t456 = extract<31:24>(v3111)
  t457 = extract<23:16>(v3111)
  t458 = extract<15:8>(v3111)
  t459 = extract<63:56>(v3126)
  t460 = extract<55:48>(v3126)
  t461 = extract<47:40>(v3126)
  t462 = extract<39:32>(v3126)
  t463 = extract<31:24>(v3126)
  t464 = extract<23:16>(v3126)
  t465 = extract<15:8>(v3126)
  t466 = extract<63:56>(v3139)
  t467 = extract<55:48>(v3139)
  t468 = extract<47:40>(v3139)
  t469 = extract<39:32>(v3139)
  t470 = extract<31:24>(v3139)
  t471 = extract<23:16>(v3139)
  t472 = extract<15:8>(v3139)
  t473 = extract<63:56>(v3165)
  t474 = extract<55:48>(v3165)
  t475 = extract<47:40>(v3165)
  t476 = extract<39:32>(v3165)
  t477 = extract<31:24>(v3165)
  t478 = extract<23:16>(v3165)
  t479 = extract<15:8>(v3165)
  t480 = extract<63:56>(v3178)
  t481 = extract<55:48>(v3178)
  t482 = extract<47:40>(v3178)
  t483 = extract<39:32>(v3178)
  t484 = extract<31:24>(v3178)
  t485 = extract<23:16>(v3178)
  t486 = extract<15:8>(v3178)
  t487 = extract<63:56>(v3204)
  t488 = extract<55:48>(v3204)
  t489 = extract<47:40>(v3204)
  t490 = extract<39:32>(v3204)
  t491 = extract<31:24>(v3204)
  t492 = extract<23:16>(v3204)
  t493 = extract<15:8>(v3204)
  t494 = extract<63:56>(v3040)
  t495 = extract<55:48>(v3040)
  t496 = extract<47:40>(v3040)
  t497 = extract<39:32>(v3040)
  t498 = extract<31:24>(v3040)
  t499 = extract<23:16>(v3040)
  t500 = extract<15:8>(v3040)
  t501 = extract<63:56>(v3283)
  t502 = extract<55:48>(v3283)
  t503 = extract<47:40>(v3283)
  t504 = extract<39:32>(v3283)
  t505 = extract<31:24>(v3283)
  t506 = extract<23:16>(v3283)
  t507 = extract<15:8>(v3283)
  t508 = extract<63:56>(v3347)
  t509 = extract<55:48>(v3347)
  t510 = extract<47:40>(v3347)
  t511 = extract<39:32>(v3347)
  t512 = extract<31:24>(v3347)
  t513 = extract<23:16>(v3347)
  t514 = extract<15:8>(v3347)
  t515 = extract<63:56>(v3411)
  t516 = extract<55:48>(v3411)
  t517 = extract<47:40>(v3411)
  t518 = extract<39:32>(v3411)
  t519 = extract<31:24>(v3411)
  t520 = extract<23:16>(v3411)
  t521 = extract<15:8>(v3411)
  t522 = extract<63:56>(v3475)
  t523 = extract<55:48>(v3475)
  t524 = extract<47:40>(v3475)
  t525 = extract<39:32>(v3475)
  t526 = extract<31:24>(v3475)
  t527 = extract<23:16>(v3475)
  t528 = extract<15:8>(v3475)
  t529 = extract<63:56>(v4029)
  t530 = extract<55:48>(v4029)
  t531 = extract<47:40>(v4029)
  t532 = extract<39:32>(v4029)
  t533 = extract<31:24>(v4029)
  t534 = extract<23:16>(v4029)
  t535 = extract<15:8>(v4029)
  t536 = extract<31:0>(v3040)
  t537 = extract<63:56>(v4051)
  t538 = extract<55:48>(v4051)
  t539 = extract<47:40>(v4051)
  t540 = extract<39:32>(v4051)
  t541 = (v4050 & 0x3ffffff)
  t542 = extract<31:0>((0x1 + v4051))
  t543 = (v4076 & 0x3ffffff)
  t544 = (v4050 >> 0x1a)
  t545 = (v4068 - v4079)
  t546 = (extract<31:0>(v4107) + v4089)
  t547 = (v4109 << 0x1a)
  t548 = (v4118 | v4079)
  t549 = extract<31:24>(v4126)
  t550 = extract<23:16>(v4126)
  t551 = extract<15:8>(v4126)
  t552 = extract<63:56>(v4256)
  t553 = extract<55:48>(v4256)
  t554 = extract<47:40>(v4256)
  t555 = extract<39:32>(v4256)
  t556 = extract<31:24>(v4256)
  t557 = extract<23:16>(v4256)
  t558 = extract<15:8>(v4256)
  t559 = (extract<31:0>(v4963) & 0x1)
  t560 = extract<63:56>(v4966)
  t561 = extract<55:48>(v4966)
  t562 = extract<47:40>(v4966)
  t563 = extract<39:32>(v4966)
  t564 = extract<31:24>(v4965)
  t565 = extract<23:16>(v4965)
  t566 = extract<15:8>(v4965)
  t567 = extract<63:56>(v5037)
  t568 = extract<55:48>(v5037)
  t569 = extract<47:40>(v5037)
  t570 = extract<39:32>(v5037)
  t571 = extract<31:24>(v5037)
  t572 = extract<23:16>(v5037)
  t573 = extract<15:8>(v5037)
  t574 = (extract<31:0>(v5425) & 0x1)
  t575 = extract<63:56>(v5468)
  t576 = extract<55:48>(v5468)
  t577 = extract<47:40>(v5468)
  t578 = extract<39:32>(v5468)
  t579 = extract<31:24>(v5467)
  t580 = extract<23:16>(v5467)
  t581 = extract<15:8>(v5467)
  t582 = extract<63:56>(v5499)
  t583 = extract<55:48>(v5499)
  t584 = extract<47:40>(v5499)
  t585 = extract<39:32>(v5499)
  t586 = extract<31:24>(v5499)
  t587 = extract<23:16>(v5499)
  t588 = extract<15:8>(v5499)
  t589 = extract<63:56>(v5384)
  t590 = extract<55:48>(v5384)
  t591 = extract<47:40>(v5384)
  t592 = extract<39:32>(v5384)
  t593 = extract<31:24>(v5384)
  t594 = extract<23:16>(v5384)
  t595 = extract<15:8>(v5384)
  t596 = (v5877 - v5884)
  t597 = extract<63:56>(v5964)
  t598 = extract<55:48>(v5964)
  t599 = extract<47:40>(v5964)
  t600 = extract<39:32>(v5964)
  t601 = extract<31:24>(v5964)
  t602 = extract<23:16>(v5964)
  t603 = extract<15:8>(v5964)
  t604 = extract<63:56>(v6067)
  t605 = extract<55:48>(v6067)
  t606 = extract<47:40>(v6067)
  t607 = extract<39:32>(v6067)
  t608 = extract<31:24>(v6067)
  t609 = extract<23:16>(v6067)
  t610 = extract<15:8>(v6067)
  t611 = extract<63:56>(v6157)
  t612 = extract<55:48>(v6157)
  t613 = extract<47:40>(v6157)
  t614 = extract<39:32>(v6157)
  t615 = extract<31:24>(v6157)
  t616 = extract<23:16>(v6157)
  t617 = extract<15:8>(v6157)
  t618 = extract<63:56>(v6179)
  t619 = extract<55:48>(v6179)
  t620 = extract<47:40>(v6179)
  t621 = extract<39:32>(v6179)
  t622 = extract<31:24>(v6179)
  t623 = extract<23:16>(v6179)
  t624 = extract<15:8>(v6179)
  t625 = extract<31:0>(v3204)
  t626 = extract<63:56>(v6328)
  t627 = extract<55:48>(v6328)
  t628 = extract<47:40>(v6328)
  t629 = extract<39:32>(v6328)
  t630 = extract<63:56>(v6350)
  t631 = extract<55:48>(v6350)
  t632 = extract<47:40>(v6350)
  t633 = extract<39:32>(v6350)
  t634 = extract<31:24>(v6350)
  t635 = extract<23:16>(v6350)
  t636 = extract<15:8>(v6350)
  t637 = extract<63:56>(v6447)
  t638 = extract<55:48>(v6447)
  t639 = extract<47:40>(v6447)
  t640 = extract<39:32>(v6447)
  t641 = extract<31:24>(v6447)
  t642 = extract<23:16>(v6447)
  t643 = extract<15:8>(v6447)
  t644 = extract<63:56>(v6676)
  t645 = extract<55:48>(v6676)
  t646 = extract<47:40>(v6676)
  t647 = extract<39:32>(v6676)
  t648 = extract<31:24>(v6676)
  t649 = extract<23:16>(v6676)
  t650 = extract<15:8>(v6676)
  t651 = (v6516 - v6531)
  t652 = (v6596 - v6634)
  t653 = (v6615 - 0x1)
  t654 = extract<31:0>(v6676)
  t655 = (v6756 - (0xffffffff + zext<?>(v6750)))
  t656 = extract<31:0>(v6658)
  t657 = (v6596 - v6531)
  t658 = extract<63:56>(v6795)
  t659 = extract<55:48>(v6795)
  t660 = extract<47:40>(v6795)
  t661 = extract<39:32>(v6795)
  t662 = extract<31:24>(v6795)
  t663 = extract<23:16>(v6795)
  t664 = extract<15:8>(v6795)
  t665 = extract<63:56>(v6808)
  t666 = extract<55:48>(v6808)
  t667 = extract<47:40>(v6808)
  t668 = extract<39:32>(v6808)
  t669 = extract<31:24>(v6808)
  t670 = extract<23:16>(v6808)
  t671 = extract<15:8>(v6808)
  t672 = extract<63:56>(v6821)
  t673 = extract<55:48>(v6821)
  t674 = extract<47:40>(v6821)
  t675 = extract<39:32>(v6821)
  t676 = extract<31:24>(v6821)
  t677 = extract<23:16>(v6821)
  t678 = extract<15:8>(v6821)
  t679 = extract<63:56>(v6834)
  t680 = extract<55:48>(v6834)
  t681 = extract<47:40>(v6834)
  t682 = extract<39:32>(v6834)
  t683 = extract<31:24>(v6834)
  t684 = extract<23:16>(v6834)
  t685 = extract<15:8>(v6834)
  t686 = ((v6768 + extract<31:0>(v6729)) + zext<?>(v6787))
  t687 = (v6649 - v6634)
  t688 = ((v6847 + extract<31:0>(v6746)) + zext<?>(v6858))
  t689 = ((v6864 + 0xffffffff) + 0x1)
  t690 = (v6881 - v6759)
  t691 = extract<63:56>(v6988)
  t692 = extract<55:48>(v6988)
  t693 = extract<47:40>(v6988)
  t694 = extract<39:32>(v6988)
  t695 = extract<31:24>(v6988)
  t696 = extract<23:16>(v6988)
  t697 = extract<15:8>(v6988)
  t698 = extract<63:56>(v7036)
  t699 = extract<55:48>(v7036)
  t700 = extract<47:40>(v7036)
  t701 = extract<39:32>(v7036)
  t702 = extract<31:24>(v7036)
  t703 = extract<23:16>(v7036)
  t704 = extract<15:8>(v7036)
  t705 = extract<63:56>(v7071)
  t706 = extract<55:48>(v7071)
  t707 = extract<47:40>(v7071)
  t708 = extract<39:32>(v7071)
  t709 = extract<31:24>(v7071)
  t710 = extract<23:16>(v7071)
  t711 = extract<15:8>(v7071)
  t712 = extract<63:56>(v7106)
  t713 = extract<55:48>(v7106)
  t714 = extract<47:40>(v7106)
  t715 = extract<39:32>(v7106)
  t716 = extract<31:24>(v7106)
  t717 = extract<23:16>(v7106)
  t718 = extract<15:8>(v7106)
  t719 = extract<63:56>(v7141)
  t720 = extract<55:48>(v7141)
  t721 = extract<47:40>(v7141)
  t722 = extract<39:32>(v7141)
  t723 = extract<31:24>(v7141)
  t724 = extract<23:16>(v7141)
  t725 = extract<15:8>(v7141)
  t726 = extract<63:56>(v7178)
  t727 = extract<55:48>(v7178)
  t728 = extract<47:40>(v7178)
  t729 = extract<39:32>(v7178)
  t730 = extract<31:24>(v7178)
  t731 = extract<23:16>(v7178)
  t732 = extract<15:8>(v7178)
  t733 = extract<31:0>(v7160)
  t734 = (extract<31:0>(v6676) + zext<?>(v7261))
  t735 = extract<63:56>(v7341)
  t736 = extract<55:48>(v7341)
  t737 = extract<47:40>(v7341)
  t738 = extract<39:32>(v7341)
  t739 = extract<31:24>(v7341)
  t740 = extract<23:16>(v7341)
  t741 = extract<15:8>(v7341)
  t742 = extract<63:56>(v7376)
  t743 = extract<55:48>(v7376)
  t744 = extract<47:40>(v7376)
  t745 = extract<39:32>(v7376)
  t746 = extract<31:24>(v7376)
  t747 = extract<23:16>(v7376)
  t748 = extract<15:8>(v7376)
  t749 = extract<63:56>(v7612)
  t750 = extract<55:48>(v7612)
  t751 = extract<47:40>(v7612)
  t752 = extract<39:32>(v7612)
  t753 = extract<31:24>(v7612)
  t754 = extract<23:16>(v7612)
  t755 = extract<15:8>(v7612)
  t756 = extract<63:56>(v7881)
  t757 = extract<55:48>(v7881)
  t758 = extract<47:40>(v7881)
  t759 = extract<39:32>(v7881)
  t760 = extract<31:24>(v7881)
  t761 = extract<23:16>(v7881)
  t762 = extract<15:8>(v7881)
  t763 = extract<63:56>(v7885)
  t764 = extract<55:48>(v7885)
  t765 = extract<47:40>(v7885)
  t766 = extract<39:32>(v7885)
  t767 = extract<31:24>(v7885)
  t768 = extract<23:16>(v7885)
  t769 = extract<15:8>(v7885)
  t770 = extract<63:56>(v7905)
  t771 = extract<55:48>(v7905)
  t772 = extract<47:40>(v7905)
  t773 = extract<39:32>(v7905)
  t774 = extract<31:24>(v7905)
  t775 = extract<23:16>(v7905)
  t776 = extract<15:8>(v7905)
  t777 = extract<63:56>(v7895)
  t778 = extract<55:48>(v7895)
  t779 = extract<47:40>(v7895)
  t780 = extract<39:32>(v7895)
  t781 = extract<31:24>(v7895)
  t782 = extract<23:16>(v7895)
  t783 = extract<15:8>(v7895)
  t784 = extract<63:56>(v7901)
  t785 = extract<55:48>(v7901)
  t786 = extract<47:40>(v7901)
  t787 = extract<39:32>(v7901)
  t788 = extract<31:24>(v7901)
  t789 = extract<23:16>(v7901)
  t790 = extract<15:8>(v7901)
  t791 = extract<63:56>(v7859)
  t792 = extract<55:48>(v7859)
  t793 = extract<47:40>(v7859)
  t794 = extract<39:32>(v7859)
  t795 = extract<31:24>(v7859)
  t796 = extract<23:16>(v7859)
  t797 = extract<15:8>(v7859)
  t798 = extract<63:56>(v7915)
  t799 = extract<55:48>(v7915)
  t800 = extract<47:40>(v7915)
  t801 = extract<39:32>(v7915)
  t802 = extract<31:24>(v7915)
  t803 = extract<23:16>(v7915)
  t804 = extract<15:8>(v7915)
  t805 = extract<63:56>(v7893)
  t806 = extract<55:48>(v7893)
  t807 = extract<47:40>(v7893)
  t808 = extract<39:32>(v7893)
  t809 = extract<31:24>(v7893)
  t810 = extract<23:16>(v7893)
  t811 = extract<15:8>(v7893)
  t812 = (v8041 - v8124)
  t813 = (extract<31:0>(v8089) * 0x72)
  t814 = (v8188 - v8041)
  t815 = (v8124 - v8181)
  t816 = extract<7:0>(v8240)
  t817 = (0x2 * extract<7:0>(v8240))
  t818 = (0x3 * extract<7:0>(v8240))
  t819 = (0x4 * extract<7:0>(v8240))
  t820 = (0x5 * extract<7:0>(v8240))
  t821 = (0x6 * extract<7:0>(v8240))
  t822 = (0x7 * extract<7:0>(v8240))
  t823 = (0x8 * extract<7:0>(v8240))
  t824 = (0x9 * extract<7:0>(v8240))
  t825 = (0xa * extract<7:0>(v8240))
  t826 = (0xb * extract<7:0>(v8240))
  t827 = (0xc * extract<7:0>(v8240))
  t828 = (0xd * extract<7:0>(v8240))
  t829 = (0xe * extract<7:0>(v8240))
  t830 = (0xf * extract<7:0>(v8240))
  t831 = (0x10 * extract<7:0>(v8240))
  t832 = (0x11 * extract<7:0>(v8240))
  t833 = (0x12 * extract<7:0>(v8240))
  t834 = (0x13 * extract<7:0>(v8240))
  t835 = (0x14 * extract<7:0>(v8240))
  t836 = (0x15 * extract<7:0>(v8240))
  t837 = (0x16 * extract<7:0>(v8240))
  t838 = (0x17 * extract<7:0>(v8240))
  t839 = (0x18 * extract<7:0>(v8240))
  t840 = (0x19 * extract<7:0>(v8240))
  t841 = (0x1a * extract<7:0>(v8240))
  t842 = (0x1b * extract<7:0>(v8240))
  t843 = (0x1c * extract<7:0>(v8240))
  t844 = (0x1d * extract<7:0>(v8240))
  t845 = (0x1e * extract<7:0>(v8240))
  t846 = (0x1f * extract<7:0>(v8240))
  t847 = (0x20 * extract<7:0>(v8240))
  t848 = (0x21 * extract<7:0>(v8240))
  t849 = (0x22 * extract<7:0>(v8240))
  t850 = (0x23 * extract<7:0>(v8240))
  t851 = (0x24 * extract<7:0>(v8240))
  t852 = (0x25 * extract<7:0>(v8240))
  t853 = (0x26 * extract<7:0>(v8240))
  t854 = (0x27 * extract<7:0>(v8240))
  t855 = (0x28 * extract<7:0>(v8240))
  t856 = (0x29 * extract<7:0>(v8240))
  t857 = (0x2a * extract<7:0>(v8240))
  t858 = (0x2b * extract<7:0>(v8240))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fb0a4a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806521f7: mov rbp, rsp
    rbp = v2770;

    // 0x180652201: mov rbx, r12
    rbx = v2673;

    // 0x180652204: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18065220c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180652218: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18065226f: imul rdx, r14
    rdx = v2872;

    // 0x180652291: mov r9, r13
    r9 = v2905;

    // 0x1806522a7: imul r10, r15
    r10 = v2933;

    // 0x1806522ce: add r9, rsi
    r9 = t1;

    // 0x1806522d1: sub r9, rdx
    r9 = t2;

    // 0x1806522de: add r10, r9
    r10 = t3;

    // 0x1806522ee: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1806522f9: imul r10, r14
    r10 = v3005;

    // 0x1806522fd: add r9, r10
    r9 = t4;

    // 0x180652300: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180652309: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180652319: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180652325: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18065232e: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18065233a: mov r12, qword ptr [r12 + 0xa0]
    r12 = v2055;

    // 0x180652342: mov rax, qword ptr [rbx + 0xb8]
    rax = v2054;

    // 0x180652350: mov rax, qword ptr [rbx + 0xc8]
    rax = v2051;

    // 0x180652369: mov r10, qword ptr [rbx + 0x120]
    r10 = v2058;

    // 0x180652377: mov r10, qword ptr [rbx + 0x138]
    r10 = v2053;

    // 0x180652385: mov rax, qword ptr [rbx + 0x170]
    rax = v2411;

    // 0x180652393: mov r10, qword ptr [rbx + 0x178]
    r10 = v2057;

    // 0x1806523bc: mov r9, r13
    r9 = v2905;

    // 0x1806523cf: mov rcx, r14
    rcx = v2851;

    // 0x1806523d2: imul r10, r14
    r10 = v3251;

    // 0x1806523e6: mov r8, qword ptr [r9 + r8]
    r8 = v3040;

    // 0x1806523fe: mov r9, r13
    r9 = v2905;

    // 0x180652411: imul r10, r14
    r10 = v3317;

    // 0x180652425: mov r8, qword ptr [r9 + r8]
    r8 = v3040;

    // 0x18065243d: mov r9, r13
    r9 = v2905;

    // 0x180652450: imul r10, r14
    r10 = v3381;

    // 0x180652464: mov rax, qword ptr [r9 + r8]
    rax = v3040;

    // 0x180652479: mov r9, r13
    r9 = v2905;

    // 0x18065248c: imul r10, r14
    r10 = v3445;

    // 0x1806524a0: mov r8, qword ptr [r9 + r8]
    r8 = v3040;

    // 0x1806524b8: mov r10, r13
    r10 = v2905;

    // 0x1806524cb: mov rbx, r10
    rbx = v3509;

    // 0x1806524ce: imul rbx, r14
    rbx = v3517;

    // 0x1806524d2: mov r8, rdx
    r8 = v3152;

    // 0x1806524d8: mov r14, r8
    r14 = v3525;

    // 0x1806524e4: imul r14, r15
    r14 = v3551;

    // 0x18065250e: add r9, r10
    r9 = v3614;

    // 0x18065251b: mov rax, qword ptr [r10 + r9]
    rax = t5;

    // 0x180652530: mov rdx, r11
    rdx = v2809;

    // 0x180652536: mov r9, r13
    r9 = v2905;

    // 0x180652549: mov rbx, r11
    rbx = v3672;

    // 0x18065254c: imul rbx, rcx
    rbx = v3680;

    // 0x180652580: imul r14, r15
    r14 = v3732;

    // 0x18065258e: add r10, r11
    r10 = v3776;

    // 0x18065259b: mov rax, qword ptr [r8 + r10]
    rax = t6;

    // 0x1806525b3: mov r11, r13
    r11 = v2905;

    // 0x1806525c6: mov r11, r12
    r11 = v3124;

    // 0x1806525c9: sub r11, rdi
    r11 = t7;

    // 0x1806525cc: add r11, r9
    r11 = t8;

    // 0x1806525cf: mov r9, r10
    r9 = v3832;

    // 0x1806525d2: imul r9, rcx
    r9 = v3858;

    // 0x1806525d6: sub r11, r8
    r11 = t9;

    // 0x1806525d9: sub r11, r9
    r11 = t10;

    // 0x1806525e6: add rbx, r11
    rbx = t11;

    // 0x1806525f2: mov r11, r15
    r11 = v2901;

    // 0x1806525f5: imul rbx, r15
    rbx = v3882;

    // 0x1806525f9: sub r10, rbx
    r10 = t12;

    // 0x1806525fc: add r8, rbx
    r8 = t13;

    // 0x180652603: mov r14, rsi
    r14 = v3580;

    // 0x180652606: add r8, r10
    r8 = v3928;

    // 0x18065262b: mov r15, qword ptr [rbp - 0x60]
    r15 = v2796;

    // 0x180652636: sub rcx, r15
    rcx = t14;

    // 0x180652639: sub rcx, rax
    rcx = t15;

    // 0x180652646: add r8, rcx
    r8 = t16;

    // 0x180652649: mov bl, byte ptr [rbp - 0x20]
    rbx = t17;

    // 0x18065264c: or bl, r11b
    rbx = t18;

    // 0x18065264f: mov rcx, r11
    rcx = v3914;

    // 0x180652655: imul rsi, r8
    rsi = v3996;

    // 0x180652659: add rax, r15
    rax = t19;

    // 0x18065265c: add rax, rsi
    rax = t20;

    // 0x18065266d: mov eax, dword ptr [rsi + rax]
    rax = t21;

    // 0x180652679: mov r8d, eax
    r8 = t21;

    // 0x18065267c: and r8d, esi
    r8 = t22;

    // 0x18065267f: lea r9d, [rax + 1]
    r9 = t23;

    // 0x180652683: and r9d, esi
    r9 = t24;

    // 0x180652686: mov esi, eax
    rsi = t21;

    // 0x180652688: shr esi, 0x1a
    rsi = t25;

    // 0x180652693: seta al
    rax = t26;

    // 0x180652696: add eax, esi
    rax = t27;

    // 0x180652698: shl eax, 0x1a
    rax = t28;

    // 0x18065269b: or eax, r9d
    rax = t29;

    // 0x1806526ae: mov r11, rdx
    r11 = v3651;

    // 0x1806526be: mov r9, r8
    r9 = v4154;

    // 0x1806526c4: lea r10, [r9 + r15]
    r10 = t30;

    // 0x1806526c8: add r9, r12
    r9 = t31;

    // 0x1806526d1: mov r12, qword ptr [rbp - 0x18]
    r12 = v3259;

    // 0x1806526d5: imul r10, r12
    r10 = v4172;

    // 0x1806526d9: sub r9, r10
    r9 = t32;

    // 0x1806526dc: sub r8, r10
    r8 = t33;

    // 0x1806526df: add rax, r10
    rax = t34;

    // 0x1806526e2: imul r9, rcx
    r9 = v4204;

    // 0x1806526e6: mov r15, rcx
    r15 = v4013;

    // 0x1806526e9: sub r8, r9
    r8 = t35;

    // 0x1806526ec: add rax, r9
    rax = t36;

    // 0x1806526f3: mov rbx, r14
    rbx = v3940;

    // 0x1806526f6: add rax, r8
    rax = v4242;

    // 0x180652707: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3191;

    // 0x18065270e: mov r9, rdx
    r9 = v4277;

    // 0x180652711: xor r9, rax
    r9 = v4275;

    // 0x180652718: mov rcx, r9
    rcx = v4288;

    // 0x18065271f: mov r8, r9
    r8 = v4288;

    // 0x180652733: mov r14, rdx
    r14 = v4277;

    // 0x180652736: mov rdi, rdx
    rdi = v4277;

    // 0x180652739: xor r14, r10
    r14 = v4317;

    // 0x180652740: mov rcx, r14
    rcx = v4330;

    // 0x180652747: mov rdx, r14
    rdx = v4330;

    // 0x180652779: mov r9, rdi
    r9 = v4321;

    // 0x18065277c: xor r9, r8
    r9 = v4398;

    // 0x180652783: mov rcx, r9
    rcx = v4409;

    // 0x18065278a: mov r10, r9
    r10 = v4409;

    // 0x1806527b5: mov r10, rdi
    r10 = v4321;

    // 0x1806527b8: xor r10, r8
    r10 = v4465;

    // 0x1806527bf: mov rcx, r10
    rcx = v4476;

    // 0x1806527c6: mov r14, r10
    r14 = v4476;

    // 0x1806527fb: mov r10, rdi
    r10 = v4321;

    // 0x1806527fe: xor r10, r9
    r10 = v4548;

    // 0x180652805: mov rcx, r10
    rcx = v4559;

    // 0x18065280c: mov r14, r10
    r14 = v4559;

    // 0x18065283d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3126;

    // 0x180652844: mov r10, r14
    r10 = v4627;

    // 0x180652847: xor r10, r9
    r10 = t37;

    // 0x18065284a: imul r10, r9
    r10 = t38;

    // 0x18065284e: mov rcx, r10
    rcx = v4638;

    // 0x180652851: shr rcx, 0x3c
    rcx = t39;

    // 0x180652855: mov rdx, r10
    rdx = v4638;

    // 0x180652858: shr rdx, 0x20
    rdx = t40;

    // 0x18065285c: shr rdx, cl
    rdx = t41;

    // 0x180652866: xor rdx, r10
    rdx = t42;

    // 0x180652869: imul rdx, r9
    rdx = t43;

    // 0x180652877: mov r9, r14
    r9 = v4627;

    // 0x18065287a: xor r9, r8
    r9 = t44;

    // 0x18065287d: imul r9, r8
    r9 = t45;

    // 0x180652881: mov rcx, r9
    rcx = v4700;

    // 0x180652884: shr rcx, 0x3c
    rcx = t46;

    // 0x180652888: mov rax, r9
    rax = v4700;

    // 0x18065288b: shr rax, 0x20
    rax = t47;

    // 0x18065288f: shr rax, cl
    rax = t48;

    // 0x180652892: xor rax, r9
    rax = t49;

    // 0x180652895: imul rax, r8
    rax = t50;

    // 0x180652899: xor rdx, rax
    rdx = t51;

    // 0x1806528a6: mov r9, r14
    r9 = v4627;

    // 0x1806528a9: xor r9, r8
    r9 = t52;

    // 0x1806528ac: imul r9, r8
    r9 = t53;

    // 0x1806528b0: mov rcx, r9
    rcx = v4758;

    // 0x1806528b3: shr rcx, 0x3c
    rcx = t54;

    // 0x1806528b7: mov r10, r9
    r10 = v4758;

    // 0x1806528ba: shr r10, 0x20
    r10 = t55;

    // 0x1806528be: shr r10, cl
    r10 = t56;

    // 0x1806528cb: xor rcx, rdx
    rcx = t57;

    // 0x1806528ce: xor r10, r9
    r10 = t58;

    // 0x1806528d1: imul r10, r8
    r10 = t59;

    // 0x1806528d5: xor r10, rax
    r10 = t60;

    // 0x1806528e2: xor rdx, r10
    rdx = t61;

    // 0x1806528e5: or rdx, rcx
    rdx = t62;

    // 0x1806528f2: mov r9, r14
    r9 = v4627;

    // 0x1806528f5: xor r9, r8
    r9 = t63;

    // 0x1806528f8: imul r9, r8
    r9 = t64;

    // 0x1806528fc: mov rcx, r9
    rcx = v4841;

    // 0x1806528ff: shr rcx, 0x3c
    rcx = t65;

    // 0x180652903: mov r10, r9
    r10 = v4841;

    // 0x180652906: shr r10, 0x20
    r10 = t66;

    // 0x18065290a: shr r10, cl
    r10 = t67;

    // 0x18065290d: xor r10, r9
    r10 = t68;

    // 0x180652910: imul r10, r8
    r10 = t69;

    // 0x180652914: xor r10, rax
    r10 = t70;

    // 0x180652921: xor rcx, r10
    rcx = t71;

    // 0x180652927: mov r10, r12
    r10 = v4198;

    // 0x18065293b: mov r9, rdi
    r9 = v4674;

    // 0x180652945: sub r8, rdi
    r8 = v4919;

    // 0x18065294f: imul r8, rsi
    r8 = v4942;

    // 0x180652953: or rcx, rdx
    rcx = t72;

    // 0x18065295b: sete cl
    rcx = t73;

    // 0x18065295e: and ecx, r10d
    rcx = t74;

    // 0x180652961: mov rsi, rcx
    rsi = v4966;

    // 0x180652975: mov rdi, r14
    rdi = v4627;

    // 0x180652978: xor rdi, rdx
    rdi = t75;

    // 0x18065297b: imul rdi, rdx
    rdi = t76;

    // 0x18065297f: mov rcx, rdi
    rcx = v4997;

    // 0x180652982: shr rcx, 0x3c
    rcx = t77;

    // 0x180652986: mov r10, rdi
    r10 = v4997;

    // 0x180652989: shr r10, 0x20
    r10 = t78;

    // 0x18065298d: shr r10, cl
    r10 = t79;

    // 0x180652990: xor r10, rdi
    r10 = t80;

    // 0x180652993: imul r10, rdx
    r10 = t81;

    // 0x180652997: xor r10, rax
    r10 = t82;

    // 0x1806529a1: add r8, r9
    r8 = v4950;

    // 0x1806529a4: mov rax, r10
    rax = v5037;

    // 0x1806529a7: sub rax, r8
    rax = t83;

    // 0x1806529b4: add rcx, rax
    rcx = t84;

    // 0x1806529b7: imul rcx, rsi
    rcx = t85;

    // 0x1806529bb: mov rdx, rcx
    rdx = v5083;

    // 0x1806529c8: mov r9, r14
    r9 = v4627;

    // 0x1806529cb: xor r9, rax
    r9 = t86;

    // 0x1806529ce: imul r9, rax
    r9 = t87;

    // 0x1806529d2: mov rcx, r9
    rcx = v5100;

    // 0x1806529d5: shr rcx, 0x3c
    rcx = t88;

    // 0x1806529d9: mov rdi, r9
    rdi = v5100;

    // 0x1806529dc: shr rdi, 0x20
    rdi = t89;

    // 0x1806529e0: shr rdi, cl
    rdi = t90;

    // 0x1806529e3: add rdx, r8
    rdx = t91;

    // 0x1806529e6: xor rdi, r9
    rdi = t92;

    // 0x1806529e9: imul rdi, rax
    rdi = t93;

    // 0x1806529f7: mov r8, r14
    r8 = v4627;

    // 0x1806529fa: xor r8, rax
    r8 = t94;

    // 0x1806529fd: imul r8, rax
    r8 = t95;

    // 0x180652a01: mov rcx, r8
    rcx = v5159;

    // 0x180652a04: shr rcx, 0x3c
    rcx = t96;

    // 0x180652a08: mov r9, r8
    r9 = v5159;

    // 0x180652a0b: shr r9, 0x20
    r9 = t97;

    // 0x180652a0f: shr r9, cl
    r9 = t98;

    // 0x180652a12: xor r9, r8
    r9 = t99;

    // 0x180652a15: imul r9, rax
    r9 = t100;

    // 0x180652a19: xor r9, rdi
    r9 = t101;

    // 0x180652a26: xor rax, r9
    rax = t102;

    // 0x180652a33: mov r10, r14
    r10 = v4627;

    // 0x180652a36: xor r10, r9
    r10 = t103;

    // 0x180652a39: imul r10, r9
    r10 = t104;

    // 0x180652a3d: mov rcx, r10
    rcx = v5226;

    // 0x180652a40: shr rcx, 0x3c
    rcx = t105;

    // 0x180652a44: mov r8, r10
    r8 = v5226;

    // 0x180652a47: shr r8, 0x20
    r8 = t106;

    // 0x180652a4b: shr r8, cl
    r8 = t107;

    // 0x180652a4e: xor r8, r10
    r8 = t108;

    // 0x180652a51: imul r8, r9
    r8 = t109;

    // 0x180652a55: xor r8, rdi
    r8 = t110;

    // 0x180652a62: mov r10, r14
    r10 = v4627;

    // 0x180652a65: mov rsi, r14
    rsi = v4627;

    // 0x180652a68: xor r10, r9
    r10 = t111;

    // 0x180652a6b: imul r10, r9
    r10 = t112;

    // 0x180652a6f: mov rcx, r10
    rcx = v5286;

    // 0x180652a72: shr rcx, 0x3c
    rcx = t113;

    // 0x180652a76: mov r14, r10
    r14 = v5286;

    // 0x180652a79: shr r14, 0x20
    r14 = t114;

    // 0x180652a7d: shr r14, cl
    r14 = t115;

    // 0x180652a8a: xor rcx, r8
    rcx = t116;

    // 0x180652a8d: or rcx, rax
    rcx = t117;

    // 0x180652a90: xor r14, r10
    r14 = t118;

    // 0x180652a93: imul r14, r9
    r14 = t119;

    // 0x180652a97: xor r14, rdi
    r14 = t120;

    // 0x180652aa4: xor r8, r14
    r8 = t121;

    // 0x180652aa7: mov r12, r11
    r12 = v4150;

    // 0x180652ab4: mov rax, r15
    rax = v4232;

    // 0x180652ac4: mov r10, rdx
    r10 = v5129;

    // 0x180652ac7: sub r11, rdx
    r11 = t122;

    // 0x180652ad2: imul r11, rdx
    r11 = v5386;

    // 0x180652ad8: or r8, rcx
    r8 = t123;

    // 0x180652adb: sete dl
    rdx = t124;

    // 0x180652ae8: mov r9, rsi
    r9 = v5277;

    // 0x180652aeb: xor r9, r8
    r9 = t125;

    // 0x180652aee: imul r9, r8
    r9 = t126;

    // 0x180652af2: mov rcx, r9
    rcx = v5438;

    // 0x180652af5: shr rcx, 0x3c
    rcx = t127;

    // 0x180652af9: mov rsi, r9
    rsi = v5438;

    // 0x180652afc: shr rsi, 0x20
    rsi = t128;

    // 0x180652b00: shr rsi, cl
    rsi = t129;

    // 0x180652b03: and edx, eax
    rdx = t130;

    // 0x180652b05: mov rax, rdx
    rax = v5468;

    // 0x180652b0c: xor rsi, r9
    rsi = t131;

    // 0x180652b0f: imul rsi, r8
    rsi = t132;

    // 0x180652b13: xor rsi, rdi
    rsi = t133;

    // 0x180652b1d: mov r8, rsi
    r8 = v5499;

    // 0x180652b20: sub r8, r10
    r8 = t134;

    // 0x180652b23: mov rsi, r10
    rsi = v5384;

    // 0x180652b2a: sub r8, r11
    r8 = t135;

    // 0x180652b37: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3139;

    // 0x180652b3b: mov r14, rdx
    r14 = v5550;

    // 0x180652b3e: xor r14, r9
    r14 = t136;

    // 0x180652b41: imul r14, r9
    r14 = t137;

    // 0x180652b45: mov rcx, r14
    rcx = v5561;

    // 0x180652b48: shr rcx, 0x3c
    rcx = t138;

    // 0x180652b4c: mov r10, r14
    r10 = v5561;

    // 0x180652b4f: shr r10, 0x20
    r10 = t139;

    // 0x180652b53: shr r10, cl
    r10 = t140;

    // 0x180652b60: add rdi, r8
    rdi = t141;

    // 0x180652b63: xor r10, r14
    r10 = t142;

    // 0x180652b66: imul r10, r9
    r10 = t143;

    // 0x180652b74: mov r14, rdx
    r14 = v5550;

    // 0x180652b77: xor r14, r8
    r14 = t144;

    // 0x180652b7a: imul r14, r8
    r14 = t145;

    // 0x180652b7e: mov rcx, r14
    rcx = v5622;

    // 0x180652b81: shr rcx, 0x3c
    rcx = t146;

    // 0x180652b85: mov r9, r14
    r9 = v5622;

    // 0x180652b88: shr r9, 0x20
    r9 = t147;

    // 0x180652b8c: shr r9, cl
    r9 = t148;

    // 0x180652b8f: xor r9, r14
    r9 = t149;

    // 0x180652b92: imul r9, r8
    r9 = t150;

    // 0x180652b96: xor r10, r9
    r10 = t151;

    // 0x180652ba3: xor r8, r10
    r8 = t152;

    // 0x180652bb0: mov r14, rdx
    r14 = v5550;

    // 0x180652bb3: xor r14, r10
    r14 = t153;

    // 0x180652bb6: imul r14, r10
    r14 = t154;

    // 0x180652bba: mov rcx, r14
    rcx = v5689;

    // 0x180652bbd: shr rcx, 0x3c
    rcx = t155;

    // 0x180652bc1: mov r15, r14
    r15 = v5689;

    // 0x180652bc4: shr r15, 0x20
    r15 = t156;

    // 0x180652bc8: shr r15, cl
    r15 = t157;

    // 0x180652bcb: xor r15, r14
    r15 = t158;

    // 0x180652bce: imul r15, r10
    r15 = t159;

    // 0x180652bd2: xor r15, r9
    r15 = t160;

    // 0x180652bdf: xor rcx, r15
    rcx = t161;

    // 0x180652be2: imul rdi, rax
    rdi = t162;

    // 0x180652be9: mov rax, rbx
    rax = v4254;

    // 0x180652bef: lea r15, [r11 + rdi]
    r15 = t163;

    // 0x180652bf3: add r15, rsi
    r15 = t164;

    // 0x180652c00: sub r13, r15
    r13 = t165;

    // 0x180652c12: or rcx, r8
    rcx = t166;

    // 0x180652c15: sete r8b
    r8 = t167;

    // 0x180652c23: mov r14, rdx
    r14 = v5550;

    // 0x180652c26: xor r14, r10
    r14 = t168;

    // 0x180652c29: imul r14, r10
    r14 = t169;

    // 0x180652c2d: mov rcx, r14
    rcx = v5817;

    // 0x180652c30: shr rcx, 0x3c
    rcx = t170;

    // 0x180652c34: mov r12, r14
    r12 = v5817;

    // 0x180652c37: shr r12, 0x20
    r12 = t171;

    // 0x180652c3b: shr r12, cl
    r12 = t172;

    // 0x180652c3e: mov rcx, qword ptr [rbp - 8]
    rcx = v4029;

    // 0x180652c4c: mov ebx, dword ptr [rbp - 0x38]
    rbx = t29;

    // 0x180652c52: and r8b, al
    r8 = t173;

    // 0x180652c55: xor r12, r14
    r12 = t174;

    // 0x180652c58: imul r12, r10
    r12 = t175;

    // 0x180652c5c: xor r12, r9
    r12 = t176;

    // 0x180652c76: mov rax, qword ptr [rbp - 0x30]
    rax = v4256;

    // 0x180652c83: sete al
    rax = t177;

    // 0x180652c8c: mov rbx, rax
    rbx = v5906;

    // 0x180652c99: xor rdx, rsi
    rdx = t178;

    // 0x180652c9c: imul rdx, rsi
    rdx = t179;

    // 0x180652ca0: mov rcx, rdx
    rcx = v5924;

    // 0x180652ca3: shr rcx, 0x3c
    rcx = t180;

    // 0x180652ca7: mov rax, rdx
    rax = v5924;

    // 0x180652caa: shr rax, 0x20
    rax = t181;

    // 0x180652cae: shr rax, cl
    rax = t182;

    // 0x180652cb1: xor rax, rdx
    rax = t183;

    // 0x180652cb4: imul rax, rsi
    rax = t184;

    // 0x180652cb8: xor rax, r9
    rax = t185;

    // 0x180652cbf: mov rcx, rax
    rcx = v5964;

    // 0x180652cc2: sub rcx, qword ptr [rbp - 0x28]
    rcx = t186;

    // 0x180652cc6: sub rcx, r11
    rcx = t187;

    // 0x180652cc9: sub rcx, rdi
    rcx = t188;

    // 0x180652ccc: sub rcx, r13
    rcx = v6000;

    // 0x180652cd9: add rax, rcx
    rax = t189;

    // 0x180652cdc: add r15, qword ptr [rbp - 0xe0]
    r15 = t190;

    // 0x180652ce3: add r15, r13
    r15 = v6026;

    // 0x180652cf0: add rcx, r15
    rcx = t191;

    // 0x180652cfb: add rcx, rax
    rcx = v6044;

    // 0x180652d02: mov rax, qword ptr [rbp - 0x48]
    rax = v3411;

    // 0x180652d06: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4051;

    // 0x180652d0a: sub rdx, rax
    rdx = t192;

    // 0x180652d0d: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6090;

    // 0x180652d12: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3048;

    // 0x180652d16: sub rcx, rax
    rcx = t193;

    // 0x180652d19: add rax, rdx
    rax = t194;

    // 0x180652d1c: sub rcx, rdx
    rcx = t195;

    // 0x180652d1f: mov r8, qword ptr [rbp - 0x90]
    r8 = v5780;

    // 0x180652d26: mov rdx, r8
    rdx = v6128;

    // 0x180652d29: mov r11, qword ptr [rbp - 0x80]
    r11 = v5394;

    // 0x180652d2d: or rdx, r11
    rdx = v6132;

    // 0x180652d30: or rbx, qword ptr [rbp - 0x18]
    rbx = v5468;

    // 0x180652d34: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4966;

    // 0x180652d3b: or rdx, rdi
    rdx = t196;

    // 0x180652d3e: or rdx, rbx
    rdx = t197;

    // 0x180652d45: imul rcx, rdx
    rcx = t198;

    // 0x180652d49: add rcx, rax
    rcx = t199;

    // 0x180652d5a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4150;

    // 0x180652d73: mov r9, rdx
    r9 = v6200;

    // 0x180652d7b: mov edx, dword ptr [rbp - 0xd8]
    rdx = t200;

    // 0x180652d81: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3061;

    // 0x180652d85: sub rsi, rdx
    rsi = t201;

    // 0x180652d90: or r13, rdi
    r13 = v6148;

    // 0x180652d93: mov rcx, r13
    rcx = v6254;

    // 0x180652d96: imul rcx, rsi
    rcx = t202;

    // 0x180652d9a: xor rax, qword ptr [rbp - 0xd0]
    rax = t203;

    // 0x180652da1: sub rax, rdx
    rax = t204;

    // 0x180652da4: add rdx, rcx
    rdx = t205;

    // 0x180652da7: sub rax, rcx
    rax = t206;

    // 0x180652daa: sub rsi, rcx
    rsi = t207;

    // 0x180652dad: imul rax, r11
    rax = v6290;

    // 0x180652db1: add rdx, rax
    rdx = t208;

    // 0x180652db4: mov rcx, rsi
    rcx = v6298;

    // 0x180652db7: sub rcx, rax
    rcx = t209;

    // 0x180652dba: or rbx, r8
    rbx = v6141;

    // 0x180652dbd: imul rcx, rbx
    rcx = t210;

    // 0x180652dc5: add rcx, rdx
    rcx = t211;

    // 0x180652dcc: mov r8, qword ptr [rbp - 0x60]
    r8 = v2796;

    // 0x180652dd0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3098;

    // 0x180652dd4: sub rsi, r8
    rsi = t212;

    // 0x180652dd7: mov rax, r13
    rax = v6254;

    // 0x180652dda: imul rax, rsi
    rax = t213;

    // 0x180652dde: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3152;

    // 0x180652de5: sub rcx, r8
    rcx = t214;

    // 0x180652de8: sub rcx, rax
    rcx = t215;

    // 0x180652deb: mov rdx, rsi
    rdx = v6373;

    // 0x180652dee: sub rdx, rax
    rdx = t216;

    // 0x180652df1: add rax, r8
    rax = t217;

    // 0x180652df4: imul rcx, r11
    rcx = v6397;

    // 0x180652df8: add rax, rcx
    rax = t218;

    // 0x180652dfb: sub rdx, rcx
    rdx = t219;

    // 0x180652dfe: imul rdx, rbx
    rdx = t220;

    // 0x180652e02: add rdx, rax
    rdx = t221;

    // 0x180652e1d: mov r12, qword ptr [rbp - 0x50]
    r12 = v3111;

    // 0x180652e21: sub r12, rax
    r12 = t222;

    // 0x180652e2e: add r12, rax
    r12 = t223;

    // 0x180652e31: imul r13, r12
    r13 = t224;

    // 0x180652e3f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3798;

    // 0x180652e46: mov r14, rcx
    r14 = v6512;

    // 0x180652e49: and r14, rdi
    r14 = t225;

    // 0x180652e4c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3952;

    // 0x180652e53: lea rax, [rsi + rcx]
    rax = v6512;

    // 0x180652e57: mov r8, rcx
    r8 = v6512;

    // 0x180652e5a: mov r15, rax
    r15 = v6525;

    // 0x180652e5d: and r15, rdi
    r15 = t226;

    // 0x180652e64: mov rdx, r10
    rdx = v5898;

    // 0x180652e6e: mov rbx, r10
    rbx = v5898;

    // 0x180652e77: sub rax, r10
    rax = v6525;

    // 0x180652e7a: mov r9, rax
    r9 = v6586;

    // 0x180652e7d: and r9, rdi
    r9 = t227;

    // 0x180652e80: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3636;

    // 0x180652e87: mov rdx, rcx
    rdx = v6603;

    // 0x180652e8a: neg rdx
    rdx = t228;

    // 0x180652e8d: and rdx, rdi
    rdx = t229;

    // 0x180652e90: sub rax, rcx
    rax = t230;

    // 0x180652e93: mov r11, rcx
    r11 = v6603;

    // 0x180652e96: mov r10, rax
    r10 = v6622;

    // 0x180652e99: and r10, rdi
    r10 = t231;

    // 0x180652e9c: add rax, 0x10
    rax = t232;

    // 0x180652ea0: and rax, rdi
    rax = t233;

    // 0x180652ea3: mov rdi, r8
    rdi = v6527;

    // 0x180652ea6: shr rdi, 0x28
    rdi = t234;

    // 0x180652eaa: mov rcx, rsi
    rcx = v6523;

    // 0x180652eb1: mov r8, r11
    r8 = v6630;

    // 0x180652eb4: shr r8, 0x28
    r8 = t235;

    // 0x180652ebc: mov r11, qword ptr [rbp - 8]
    r11 = v5898;

    // 0x180652ecd: seta sil
    rsi = t236;

    // 0x180652ed7: seta r14b
    r14 = t237;

    // 0x180652edf: mov edx, r8d
    rdx = t238;

    // 0x180652ee2: sbb edx, -1
    rdx = t239;

    // 0x180652ee5: add ecx, edi
    rcx = t240;

    // 0x180652ee7: add edx, r11d
    rdx = t239;

    // 0x180652eed: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2673;

    // 0x180652ef4: mov r8, qword ptr [rbp - 0x10]
    r8 = v6067;

    // 0x180652efb: mov r8, qword ptr [rbp - 0x68]
    r8 = v6179;

    // 0x180652f03: mov r8, qword ptr [rbp - 0x70]
    r8 = v6350;

    // 0x180652f0b: mov r8, qword ptr [rbp - 0x78]
    r8 = v6447;

    // 0x180652f13: adc ecx, esi
    rcx = t241;

    // 0x180652f18: adc ecx, r14d
    rcx = t242;

    // 0x180652f1f: adc ecx, -1
    rcx = t243;

    // 0x180652f22: sub ecx, edx
    rcx = t244;

    // 0x180652f24: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6468;

    // 0x180652f2b: add rdx, r13
    rdx = t245;

    // 0x180652f2e: sub rax, rdx
    rax = t246;

    // 0x180652f3b: add rax, rsi
    rax = t247;

    // 0x180652f3e: shl rcx, 0x28
    rcx = t248;

    // 0x180652f42: add rax, rcx
    rax = t249;

    // 0x180652f45: sub r12, r13
    r12 = t250;

    // 0x180652f48: mov r13, qword ptr [rbp - 0x80]
    r13 = v5394;

    // 0x180652f4c: imul rax, r13
    rax = v6934;

    // 0x180652f50: sub r12, rax
    r12 = t251;

    // 0x180652f53: add rax, rdx
    rax = t252;

    // 0x180652f60: add rcx, rax
    rcx = t253;

    // 0x180652f63: mov r10, qword ptr [rbp - 0x40]
    r10 = v6328;

    // 0x180652f67: imul r12, r10
    r12 = t254;

    // 0x180652f6b: add rcx, r12
    rcx = t255;

    // 0x180652f6e: mov r12, rdi
    r12 = v6793;

    // 0x180652f78: mov rax, qword ptr [rbp - 0xa0]
    rax = v3126;

    // 0x180652f7f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3952;

    // 0x180652f86: sub rax, rcx
    rax = v7009;

    // 0x180652f89: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4901;

    // 0x180652f8d: mov r9, qword ptr [rbp - 0x48]
    r9 = v6157;

    // 0x180652f91: or r9, rdx
    r9 = t256;

    // 0x180652f94: imul rax, r9
    rax = t257;

    // 0x180652f98: add rax, rcx
    rax = v7032;

    // 0x180652fa2: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x180652fa6: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3283;

    // 0x180652fad: sub rax, rcx
    rax = t258;

    // 0x180652fb0: imul rax, r9
    rax = t259;

    // 0x180652fb4: add rax, rcx
    rax = t260;

    // 0x180652fbe: mov rax, qword ptr [rbp - 0xc8]
    rax = v3152;

    // 0x180652fc5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3636;

    // 0x180652fcc: sub rax, rsi
    rax = t261;

    // 0x180652fcf: imul rax, r9
    rax = t262;

    // 0x180652fd3: add rax, rsi
    rax = t263;

    // 0x180652fdd: mov rax, qword ptr [rbp - 0xd0]
    rax = v3165;

    // 0x180652fe4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3475;

    // 0x180652feb: sub rax, rcx
    rax = t264;

    // 0x180652fee: imul rax, r9
    rax = t265;

    // 0x180652ff2: add rax, rcx
    rax = t266;

    // 0x180652ffc: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3178;

    // 0x180653003: mov rax, rcx
    rax = v7160;

    // 0x180653006: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3798;

    // 0x18065300d: sub rax, r11
    rax = t267;

    // 0x180653010: imul rax, r9
    rax = t268;

    // 0x180653014: add rax, r11
    rax = t269;

    // 0x18065301e: mov ecx, ecx
    rcx = t270;

    // 0x180653020: mov r15, qword ptr [rbp - 8]
    r15 = v5898;

    // 0x180653024: mov rax, r15
    rax = v7200;

    // 0x180653027: sub rax, rcx
    rax = t271;

    // 0x18065302a: imul rax, rdx
    rax = v7204;

    // 0x18065302e: add rax, rcx
    rax = t272;

    // 0x180653031: add rsi, r15
    rsi = v7092;

    // 0x18065303e: and rsi, rcx
    rsi = t273;

    // 0x180653041: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3191;

    // 0x180653048: sub rdx, rax
    rdx = t274;

    // 0x18065304b: mov r14, qword ptr [rbp - 0x98]
    r14 = v4966;

    // 0x180653052: mov rcx, r14
    rcx = v7251;

    // 0x180653055: imul rcx, rdx
    rcx = t275;

    // 0x18065305d: mov r11, qword ptr [rbp - 0x28]
    r11 = v6696;

    // 0x180653061: adc r11d, dword ptr [rbp - 0x50]
    r11 = t276;

    // 0x180653065: shl r11, 0x28
    r11 = t277;

    // 0x180653069: add rax, rcx
    rax = t278;

    // 0x18065306c: sub rsi, rax
    rsi = t279;

    // 0x18065306f: add rsi, r11
    rsi = t280;

    // 0x180653072: sub rdx, rcx
    rdx = t281;

    // 0x180653075: imul rsi, r13
    rsi = v7301;

    // 0x180653079: sub rdx, rsi
    rdx = t282;

    // 0x18065307c: imul rdx, r10
    rdx = t283;

    // 0x180653080: add rsi, rax
    rsi = t284;

    // 0x180653083: add rsi, rdx
    rsi = t285;

    // 0x18065308d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3204;

    // 0x180653094: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3347;

    // 0x18065309b: sub rax, rcx
    rax = t286;

    // 0x18065309e: imul rax, r9
    rax = t287;

    // 0x1806530a2: add rax, rcx
    rax = t288;

    // 0x1806530b6: add rax, qword ptr [rbp - 0xf8]
    rax = t289;

    // 0x1806530bd: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3023;

    // 0x1806530c4: mov rdx, rsi
    rdx = v7405;

    // 0x1806530c7: sub rdx, r15
    rdx = v7407;

    // 0x1806530ca: add rax, rdx
    rax = t290;

    // 0x1806530cd: add rdx, qword ptr [rbp - 0xf0]
    rdx = t291;

    // 0x1806530d4: imul rax, r14
    rax = t292;

    // 0x1806530d8: sub rdx, rax
    rdx = t293;

    // 0x1806530e5: add rcx, rdx
    rcx = t294;

    // 0x1806530f2: mov r11, qword ptr [rbp - 0x88]
    r11 = v4150;

    // 0x1806530fc: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3085;

    // 0x180653123: add rsi, qword ptr [rbp - 0x38]
    rsi = t295;

    // 0x180653127: mov r10, qword ptr [rbp - 0x90]
    r10 = v5780;

    // 0x180653132: sub rsi, r8
    rsi = v7504;

    // 0x18065313f: add r9, rsi
    r9 = t296;

    // 0x180653142: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5913;

    // 0x18065314a: or rsi, r10
    rsi = v7512;

    // 0x18065315a: sub r10, r15
    r10 = v7551;

    // 0x18065315d: lea r11, [rax + r15]
    r11 = v7433;

    // 0x180653161: sub r10, rax
    r10 = t297;

    // 0x180653164: mov r15, qword ptr [rbp - 0x18]
    r15 = v5468;

    // 0x180653168: imul rcx, r15
    rcx = t298;

    // 0x18065316c: add r11, rcx
    r11 = t299;

    // 0x18065316f: sub r10, rcx
    r10 = t300;

    // 0x18065317c: add rax, r10
    rax = t301;

    // 0x180653183: add rax, r11
    rax = v7582;

    // 0x18065318e: add r8, rdx
    r8 = v7459;

    // 0x18065319e: add rax, r9
    rax = v7641;

    // 0x1806531a9: add rdi, qword ptr [rbp - 0x100]
    rdi = v7478;

    // 0x1806531c2: mov r8, qword ptr [rbp - 0x58]
    r8 = v4901;

    // 0x1806531c6: imul rax, r8
    rax = v7687;

    // 0x1806531d4: imul r8, rcx
    r8 = v7695;

    // 0x1806531e6: imul rdx, r14
    rdx = t302;

    // 0x1806531ea: sub r8, rdx
    r8 = t303;

    // 0x1806531f7: add rdi, r8
    rdi = t304;

    // 0x1806531fa: imul rdi, r13
    rdi = v7719;

    // 0x1806531fe: sub r8, rdi
    r8 = t305;

    // 0x180653201: add rcx, r8
    rcx = t306;

    // 0x180653204: imul rcx, r15
    rcx = t307;

    // 0x180653208: sub r8, rcx
    r8 = t308;

    // 0x18065320b: mov r9, r8
    r9 = v7751;

    // 0x180653218: add r8, r9
    r8 = t309;

    // 0x180653222: add rax, rdx
    rax = t310;

    // 0x180653225: add rax, rdi
    rax = t311;

    // 0x180653228: add rax, rcx
    rax = t312;

    // 0x18065322b: add rax, r8
    rax = v7799;

    // 0x180653238: add rcx, rax
    rcx = t313;

    // 0x18065323b: add rcx, qword ptr [rbp - 0x10]
    rcx = t314;

    // 0x180653246: pop rbp
    rbp = v2057;

    // 0x18039f56c: mov rsp, r12
    rsp = v6996;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6808;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6821;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6834;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6988;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7036;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7071;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7106;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7141;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7178;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7341;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7376;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800153b8: mov rdi, rdx
    rdi = v7875;

    // 0x1800153bb: mov rsi, rcx
    rsi = v7873;

    // 0x1800153c8: mov rdx, r8
    rdx = v7865;

    // 0x1800153cb: imul rdx, rax
    rdx = t315;

    // 0x1800153cf: mov rbp, rdx
    rbp = v8049;

    // 0x1800153d2: shr rbp, 0x20
    rbp = t316;

    // 0x1800153d6: mov rcx, rdx
    rcx = v8049;

    // 0x1800153d9: shr rcx, 0x3c
    rcx = t317;

    // 0x1800153dd: shr rbp, cl
    rbp = t318;

    // 0x1800153e0: xor rbp, rdx
    rbp = t319;

    // 0x1800153e3: imul rbp, rax
    rbp = t320;

    // 0x1800153e7: xor rbp, r8
    rbp = t321;

    // 0x1800153ea: mov rdx, qword ptr [rsi]
    rdx = t5;

    // 0x1800153ed: mov rcx, qword ptr [rsi + 8]
    rcx = t6;

    // 0x1800153f1: mov r12, rcx
    r12 = v8098;

    // 0x1800153f4: sub r12, rdx
    r12 = t322;

    // 0x1800153f7: mov r15, rdi
    r15 = v8041;

    // 0x1800153fa: sub r15, r12
    r15 = t323;

    // 0x180015411: mov rax, qword ptr [rsi + 0x10]
    rax = t324;

    // 0x180015415: sub rax, rdx
    rax = t325;

    // 0x180015421: mov rbx, r8
    rbx = v7865;

    // 0x180015424: imul ecx, ebp, 0x72
    rcx = t326;

    // 0x180015427: xor cl, 0x8d
    rcx = t327;

    // 0x18001542a: mov r14, rax
    r14 = v8124;

    // 0x18001542d: shr r14, cl
    r14 = t328;

    // 0x18001543a: imul rcx, rbp
    rcx = t329;

    // 0x180015448: xor rdx, rcx
    rdx = t330;

    // 0x18001544b: mov rcx, rdx
    rcx = v8172;

    // 0x18001544e: xor rcx, r14
    rcx = t331;

    // 0x180015451: add r14, rax
    r14 = t332;

    // 0x180015457: cmovbe r14, rdi
    r14 = t333;

    // 0x18001545e: cmova r14, rdx
    r14 = t334;

    // 0x18001546c: imul rax, rbp
    rax = t335;

    // 0x18001547a: xor rcx, r8
    rcx = t336;

    // 0x18001547d: xor rcx, rax
    rcx = t337;

    // 0x18001548a: imul rax, rbp
    rax = t338;

    // 0x180015495: sub r8, rax
    r8 = t339;

    // 0x180015498: mov rdx, r14
    rdx = v8214;

    // 0x18001549b: call r8
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t347;
    *(uint8_t*)0x7fff001fee7e = t348;
    *(uint8_t*)0x7fff001fee7d = t349;
    *(uint8_t*)0x7fff001fee7c = t350;
    *(uint8_t*)0x7fff001fee7b = t351;
    *(uint8_t*)0x7fff001fee7a = t352;
    *(uint8_t*)0x7fff001fee79 = t353;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t361;
    *(uint8_t*)0x7fff001feebe = t362;
    *(uint8_t*)0x7fff001feebd = t363;
    *(uint8_t*)0x7fff001feebc = t364;
    *(uint8_t*)0x7fff001feebb = t365;
    *(uint8_t*)0x7fff001feeba = t366;
    *(uint8_t*)0x7fff001feeb9 = t367;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t368;
    *(uint8_t*)0x7fff001feec6 = t369;
    *(uint8_t*)0x7fff001feec5 = t370;
    *(uint8_t*)0x7fff001feec4 = t371;
    *(uint8_t*)0x7fff001feec3 = t372;
    *(uint8_t*)0x7fff001feec2 = t373;
    *(uint8_t*)0x7fff001feec1 = t374;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t375;
    *(uint8_t*)0x7fff001feee6 = t376;
    *(uint8_t*)0x7fff001feee5 = t377;
    *(uint8_t*)0x7fff001feee4 = t378;
    *(uint8_t*)0x7fff001feee3 = t379;
    *(uint8_t*)0x7fff001feee2 = t380;
    *(uint8_t*)0x7fff001feee1 = t381;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t382;
    *(uint8_t*)0x7fff001feefe = t383;
    *(uint8_t*)0x7fff001feefd = t384;
    *(uint8_t*)0x7fff001feefc = t385;
    *(uint8_t*)0x7fff001feefb = t386;
    *(uint8_t*)0x7fff001feefa = t387;
    *(uint8_t*)0x7fff001feef9 = t388;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t389;
    *(uint8_t*)0x7fff001fef0e = t390;
    *(uint8_t*)0x7fff001fef0d = t391;
    *(uint8_t*)0x7fff001fef0c = t392;
    *(uint8_t*)0x7fff001fef0b = t393;
    *(uint8_t*)0x7fff001fef0a = t394;
    *(uint8_t*)0x7fff001fef09 = t395;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t396;
    *(uint8_t*)0x7fff001fef36 = t397;
    *(uint8_t*)0x7fff001fef35 = t398;
    *(uint8_t*)0x7fff001fef34 = t399;
    *(uint8_t*)0x7fff001fef33 = t400;
    *(uint8_t*)0x7fff001fef32 = t401;
    *(uint8_t*)0x7fff001fef31 = t402;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t410;
    *(uint8_t*)0x7fff001fef7e = t411;
    *(uint8_t*)0x7fff001fef7d = t412;
    *(uint8_t*)0x7fff001fef7c = t413;
    *(uint8_t*)0x7fff001fef7b = t414;
    *(uint8_t*)0x7fff001fef7a = t415;
    *(uint8_t*)0x7fff001fef79 = t416;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803defe4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fb0a5b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fb0a6c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806521f6: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180652214: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t424;
    *(uint8_t*)0x7fff001fedd6 = t425;
    *(uint8_t*)0x7fff001fedd5 = t426;
    *(uint8_t*)0x7fff001fedd4 = t427;
    *(uint8_t*)0x7fff001fedd3 = t428;
    *(uint8_t*)0x7fff001fedd2 = t429;
    *(uint8_t*)0x7fff001fedd1 = t430;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x180652237: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x309fb133ed276473;

    // 0x18065224b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x309fb133ed276474;

    // 0x180652280: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1145f14212970e06;

    // 0x1806522f2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xd3;
    *(uint8_t*)0x7fff001fed56 = 0x53;
    *(uint8_t*)0x7fff001fed55 = 0x47;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x31;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0x1e;
    *(uint64_t*)0x7fff001fed50 = v3023;

    // 0x180652305: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t431;
    *(uint8_t*)0x7fff001fedce = t432;
    *(uint8_t*)0x7fff001fedcd = t433;
    *(uint8_t*)0x7fff001fedcc = t434;
    *(uint8_t*)0x7fff001fedcb = t435;
    *(uint8_t*)0x7fff001fedca = t436;
    *(uint8_t*)0x7fff001fedc9 = t437;
    *(uint64_t*)0x7fff001fedc8 = v3048;

    // 0x18065230e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t438;
    *(uint8_t*)0x7fff001fedc6 = t439;
    *(uint8_t*)0x7fff001fedc5 = t440;
    *(uint8_t*)0x7fff001fedc4 = t441;
    *(uint8_t*)0x7fff001fedc3 = t442;
    *(uint8_t*)0x7fff001fedc2 = t443;
    *(uint8_t*)0x7fff001fedc1 = t444;
    *(uint64_t*)0x7fff001fedc0 = v3061;

    // 0x180652312: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x18065231e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3085;

    // 0x18065232a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t445;
    *(uint8_t*)0x7fff001fedbe = t446;
    *(uint8_t*)0x7fff001fedbd = t447;
    *(uint8_t*)0x7fff001fedbc = t448;
    *(uint8_t*)0x7fff001fedbb = t449;
    *(uint8_t*)0x7fff001fedba = t450;
    *(uint8_t*)0x7fff001fedb9 = t451;
    *(uint64_t*)0x7fff001fedb8 = v3098;

    // 0x180652336: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t452;
    *(uint8_t*)0x7fff001fede6 = t453;
    *(uint8_t*)0x7fff001fede5 = t454;
    *(uint8_t*)0x7fff001fede4 = t455;
    *(uint8_t*)0x7fff001fede3 = t456;
    *(uint8_t*)0x7fff001fede2 = t457;
    *(uint8_t*)0x7fff001fede1 = t458;
    *(uint64_t*)0x7fff001fede0 = v3111;

    // 0x180652349: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t459;
    *(uint8_t*)0x7fff001fed96 = t460;
    *(uint8_t*)0x7fff001fed95 = t461;
    *(uint8_t*)0x7fff001fed94 = t462;
    *(uint8_t*)0x7fff001fed93 = t463;
    *(uint8_t*)0x7fff001fed92 = t464;
    *(uint8_t*)0x7fff001fed91 = t465;
    *(uint64_t*)0x7fff001fed90 = v3126;

    // 0x180652357: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v3139;

    // 0x180652362: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3152;

    // 0x180652370: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t473;
    *(uint8_t*)0x7fff001fed66 = t474;
    *(uint8_t*)0x7fff001fed65 = t475;
    *(uint8_t*)0x7fff001fed64 = t476;
    *(uint8_t*)0x7fff001fed63 = t477;
    *(uint8_t*)0x7fff001fed62 = t478;
    *(uint8_t*)0x7fff001fed61 = t479;
    *(uint64_t*)0x7fff001fed60 = v3165;

    // 0x18065237e: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t480;
    *(uint8_t*)0x7fff001fed16 = t481;
    *(uint8_t*)0x7fff001fed15 = t482;
    *(uint8_t*)0x7fff001fed14 = t483;
    *(uint8_t*)0x7fff001fed13 = t484;
    *(uint8_t*)0x7fff001fed12 = t485;
    *(uint8_t*)0x7fff001fed11 = t486;
    *(uint64_t*)0x7fff001fed10 = v3178;

    // 0x18065238c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3191;

    // 0x18065239a: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t487;
    *(uint8_t*)0x7fff001fed5e = t488;
    *(uint8_t*)0x7fff001fed5d = t489;
    *(uint8_t*)0x7fff001fed5c = t490;
    *(uint8_t*)0x7fff001fed5b = t491;
    *(uint8_t*)0x7fff001fed5a = t492;
    *(uint8_t*)0x7fff001fed59 = t493;
    *(uint64_t*)0x7fff001fed58 = v3204;

    // 0x1806523ab: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fecff = t494;
    *(uint8_t*)0x7fff001fecfe = t495;
    *(uint8_t*)0x7fff001fecfd = t496;
    *(uint8_t*)0x7fff001fecfc = t497;
    *(uint8_t*)0x7fff001fecfb = t498;
    *(uint8_t*)0x7fff001fecfa = t499;
    *(uint8_t*)0x7fff001fecf9 = t500;
    *(uint64_t*)0x7fff001fecf8 = v3040;

    // 0x1806523ea: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t501;
    *(uint8_t*)0x7fff001fed1e = t502;
    *(uint8_t*)0x7fff001fed1d = t503;
    *(uint8_t*)0x7fff001fed1c = t504;
    *(uint8_t*)0x7fff001fed1b = t505;
    *(uint8_t*)0x7fff001fed1a = t506;
    *(uint8_t*)0x7fff001fed19 = t507;
    *(uint64_t*)0x7fff001fed18 = v3283;

    // 0x180652429: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t508;
    *(uint8_t*)0x7fff001fed0e = t509;
    *(uint8_t*)0x7fff001fed0d = t510;
    *(uint8_t*)0x7fff001fed0c = t511;
    *(uint8_t*)0x7fff001fed0b = t512;
    *(uint8_t*)0x7fff001fed0a = t513;
    *(uint8_t*)0x7fff001fed09 = t514;
    *(uint64_t*)0x7fff001fed08 = v3347;

    // 0x180652468: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t515;
    *(uint8_t*)0x7fff001fedee = t516;
    *(uint8_t*)0x7fff001feded = t517;
    *(uint8_t*)0x7fff001fedec = t518;
    *(uint8_t*)0x7fff001fedeb = t519;
    *(uint8_t*)0x7fff001fedea = t520;
    *(uint8_t*)0x7fff001fede9 = t521;
    *(uint64_t*)0x7fff001fede8 = v3411;

    // 0x1806524a4: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t522;
    *(uint8_t*)0x7fff001fed26 = t523;
    *(uint8_t*)0x7fff001fed25 = t524;
    *(uint8_t*)0x7fff001fed24 = t525;
    *(uint8_t*)0x7fff001fed23 = t526;
    *(uint8_t*)0x7fff001fed22 = t527;
    *(uint8_t*)0x7fff001fed21 = t528;
    *(uint64_t*)0x7fff001fed20 = v3475;

    // 0x1806524f4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeeac51b3f783a266;

    // 0x18065251f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = v1039;
    *(uint8_t*)0x7fff001fed76 = v1037;
    *(uint8_t*)0x7fff001fed75 = v1035;
    *(uint8_t*)0x7fff001fed74 = v1033;
    *(uint8_t*)0x7fff001fed73 = v1031;
    *(uint8_t*)0x7fff001fed72 = v1029;
    *(uint8_t*)0x7fff001fed71 = v1027;
    *(uint64_t*)0x7fff001fed70 = v3636;

    // 0x180652550: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3259;

    // 0x18065259f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = v1055;
    *(uint8_t*)0x7fff001fed7e = v1053;
    *(uint8_t*)0x7fff001fed7d = v1051;
    *(uint8_t*)0x7fff001fed7c = v1049;
    *(uint8_t*)0x7fff001fed7b = v1047;
    *(uint8_t*)0x7fff001fed7a = v1045;
    *(uint8_t*)0x7fff001fed79 = v1043;
    *(uint64_t*)0x7fff001fed78 = v3798;

    // 0x180652617: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3952;

    // 0x18065265f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t529;
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2d = t531;
    *(uint8_t*)0x7fff001fee2c = t532;
    *(uint8_t*)0x7fff001fee2b = t533;
    *(uint8_t*)0x7fff001fee2a = t534;
    *(uint8_t*)0x7fff001fee29 = t535;
    *(uint64_t*)0x7fff001fee28 = v4029;

    // 0x18065266d: mov eax, dword ptr [rsi + rax]
    *(bytes<0>*)<sym> = t536;

    // 0x180652670: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t537;
    *(uint8_t*)0x7fff001fedf6 = t538;
    *(uint8_t*)0x7fff001fedf5 = t539;
    *(uint8_t*)0x7fff001fedf4 = t540;
    *(uint8_t*)0x7fff001fedf3 = t498;
    *(uint8_t*)0x7fff001fedf2 = t499;
    *(uint8_t*)0x7fff001fedf1 = t500;
    *(uint64_t*)0x7fff001fedf0 = v4051;

    // 0x18065267c: and r8d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x18065267f: lea r9d, [rax + 1]
    *(bytes<0>*)<sym> = t542;

    // 0x180652683: and r9d, esi
    *(bytes<0>*)<sym> = t543;

    // 0x180652688: shr esi, 0x1a
    *(bytes<0>*)<sym> = t544;

    // 0x18065268b: cmp r8d, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x180652696: add eax, esi
    *(bytes<0>*)<sym> = t546;

    // 0x180652698: shl eax, 0x1a
    *(bytes<0>*)<sym> = t547;

    // 0x18065269b: or eax, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x18065269e: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t549;
    *(uint8_t*)0x7fff001fedfa = t550;
    *(uint8_t*)0x7fff001fedf9 = t551;
    *(uint32_t*)0x7fff001fedf8 = v4126;

    // 0x1806526f9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t552;
    *(uint8_t*)0x7fff001fee06 = t553;
    *(uint8_t*)0x7fff001fee05 = t554;
    *(uint8_t*)0x7fff001fee04 = t555;
    *(uint8_t*)0x7fff001fee03 = t556;
    *(uint8_t*)0x7fff001fee02 = t557;
    *(uint8_t*)0x7fff001fee01 = t558;
    *(uint64_t*)0x7fff001fee00 = v4256;

    // 0x18065282c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd59fcd6ef09d3ef;

    // 0x18065292d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4901;

    // 0x18065293e: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4674;

    // 0x18065295e: and ecx, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x180652964: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t560;
    *(uint8_t*)0x7fff001fed9e = t561;
    *(uint8_t*)0x7fff001fed9d = t562;
    *(uint8_t*)0x7fff001fed9c = t563;
    *(uint8_t*)0x7fff001fed9b = t564;
    *(uint8_t*)0x7fff001fed9a = t565;
    *(uint8_t*)0x7fff001fed99 = t566;
    *(uint64_t*)0x7fff001fed98 = v4966;

    // 0x18065299a: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t567;
    *(uint8_t*)0x7fff001fed3e = t568;
    *(uint8_t*)0x7fff001fed3d = t569;
    *(uint8_t*)0x7fff001fed3c = t570;
    *(uint8_t*)0x7fff001fed3b = t571;
    *(uint8_t*)0x7fff001fed3a = t572;
    *(uint8_t*)0x7fff001fed39 = t573;
    *(uint64_t*)0x7fff001fed38 = v5037;

    // 0x180652aaa: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xca;
    *(uint8_t*)0x7fff001fedae = 0x1e;
    *(uint8_t*)0x7fff001fedad = 0xc1;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0xa2;
    *(uint8_t*)0x7fff001fedaa = 0xc3;
    *(uint8_t*)0x7fff001feda9 = 0x8d;
    *(uint64_t*)0x7fff001feda8 = v4150;

    // 0x180652ace: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5394;

    // 0x180652b03: and edx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x180652b08: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t575;
    *(uint8_t*)0x7fff001fee1e = t576;
    *(uint8_t*)0x7fff001fee1d = t577;
    *(uint8_t*)0x7fff001fee1c = t578;
    *(uint8_t*)0x7fff001fee1b = t579;
    *(uint8_t*)0x7fff001fee1a = t580;
    *(uint8_t*)0x7fff001fee19 = t581;
    *(uint64_t*)0x7fff001fee18 = v5468;

    // 0x180652b16: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t582;
    *(uint8_t*)0x7fff001fed46 = t583;
    *(uint8_t*)0x7fff001fed45 = t584;
    *(uint8_t*)0x7fff001fed44 = t585;
    *(uint8_t*)0x7fff001fed43 = t586;
    *(uint8_t*)0x7fff001fed42 = t587;
    *(uint8_t*)0x7fff001fed41 = t588;
    *(uint64_t*)0x7fff001fed40 = v5499;

    // 0x180652b26: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t589;
    *(uint8_t*)0x7fff001fee0e = t590;
    *(uint8_t*)0x7fff001fee0d = t591;
    *(uint8_t*)0x7fff001fee0c = t592;
    *(uint8_t*)0x7fff001fee0b = t593;
    *(uint8_t*)0x7fff001fee0a = t594;
    *(uint8_t*)0x7fff001fee09 = t595;
    *(uint64_t*)0x7fff001fee08 = v5384;

    // 0x180652c07: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5780;

    // 0x180652c4f: mov dword ptr [rsi + rcx], ebx
    *(uint8_t*)0x7fff001fecfb = t549;
    *(uint8_t*)0x7fff001fecfa = t550;
    *(uint8_t*)0x7fff001fecf9 = t551;
    *(uint32_t*)0x7fff001fecf8 = v4126;

    // 0x180652c69: cmp r12, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x180652cbb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t597;
    *(uint8_t*)0x7fff001fedfe = t598;
    *(uint8_t*)0x7fff001fedfd = t599;
    *(uint8_t*)0x7fff001fedfc = t600;
    *(uint8_t*)0x7fff001fedfb = t601;
    *(uint8_t*)0x7fff001fedfa = t602;
    *(uint8_t*)0x7fff001fedf9 = t603;
    *(uint64_t*)0x7fff001fedf8 = v5964;

    // 0x180652cf3: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5913;

    // 0x180652cfe: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t604;
    *(uint8_t*)0x7fff001fee26 = t605;
    *(uint8_t*)0x7fff001fee25 = t606;
    *(uint8_t*)0x7fff001fee24 = t607;
    *(uint8_t*)0x7fff001fee23 = t608;
    *(uint8_t*)0x7fff001fee22 = t609;
    *(uint8_t*)0x7fff001fee21 = t610;
    *(uint64_t*)0x7fff001fee20 = v6067;

    // 0x180652d41: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t611;
    *(uint8_t*)0x7fff001fedee = t612;
    *(uint8_t*)0x7fff001feded = t613;
    *(uint8_t*)0x7fff001fedec = t614;
    *(uint8_t*)0x7fff001fedeb = t615;
    *(uint8_t*)0x7fff001fedea = t616;
    *(uint8_t*)0x7fff001fede9 = t617;
    *(uint64_t*)0x7fff001fede8 = v6157;

    // 0x180652d4c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t618;
    *(uint8_t*)0x7fff001fedce = t619;
    *(uint8_t*)0x7fff001fedcd = t620;
    *(uint8_t*)0x7fff001fedcc = t621;
    *(uint8_t*)0x7fff001fedcb = t622;
    *(uint8_t*)0x7fff001fedca = t623;
    *(uint8_t*)0x7fff001fedc9 = t624;
    *(uint64_t*)0x7fff001fedc8 = v6179;

    // 0x180652d7b: mov edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t625;

    // 0x180652dc1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t626;
    *(uint8_t*)0x7fff001fedf6 = t627;
    *(uint8_t*)0x7fff001fedf5 = t628;
    *(uint8_t*)0x7fff001fedf4 = t629;
    *(uint8_t*)0x7fff001fedf3 = t579;
    *(uint8_t*)0x7fff001fedf2 = t580;
    *(uint8_t*)0x7fff001fedf1 = t581;
    *(uint64_t*)0x7fff001fedf0 = v6328;

    // 0x180652dc8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t630;
    *(uint8_t*)0x7fff001fedc6 = t631;
    *(uint8_t*)0x7fff001fedc5 = t632;
    *(uint8_t*)0x7fff001fedc4 = t633;
    *(uint8_t*)0x7fff001fedc3 = t634;
    *(uint8_t*)0x7fff001fedc2 = t635;
    *(uint8_t*)0x7fff001fedc1 = t636;
    *(uint64_t*)0x7fff001fedc0 = v6350;

    // 0x180652e05: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t637;
    *(uint8_t*)0x7fff001fedbe = t638;
    *(uint8_t*)0x7fff001fedbd = t639;
    *(uint8_t*)0x7fff001fedbc = t640;
    *(uint8_t*)0x7fff001fedbb = t641;
    *(uint8_t*)0x7fff001fedba = t642;
    *(uint8_t*)0x7fff001fedb9 = t643;
    *(uint64_t*)0x7fff001fedb8 = v6447;

    // 0x180652e16: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xb2;
    *(uint8_t*)0x7fff001fed4e = 0xbe;
    *(uint8_t*)0x7fff001fed4d = 0x21;
    *(uint8_t*)0x7fff001fed4c = 0x8f;
    *(uint8_t*)0x7fff001fed4b = 0x1f;
    *(uint8_t*)0x7fff001fed4a = 0xe4;
    *(uint8_t*)0x7fff001fed49 = 0x51;
    *(uint64_t*)0x7fff001fed48 = v6468;

    // 0x180652e60: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5898;

    // 0x180652e6a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6551;

    // 0x180652eb8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t644;
    *(uint8_t*)0x7fff001fede6 = t645;
    *(uint8_t*)0x7fff001fede5 = t646;
    *(uint8_t*)0x7fff001fede4 = t647;
    *(uint8_t*)0x7fff001fede3 = t648;
    *(uint8_t*)0x7fff001fede2 = t649;
    *(uint8_t*)0x7fff001fede1 = t650;
    *(uint64_t*)0x7fff001fede0 = v6676;

    // 0x180652ec4: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6696;

    // 0x180652eca: cmp r14, r15
    *(bytes<0>*)<sym> = t651;

    // 0x180652ed4: cmp r9, r10
    *(bytes<0>*)<sym> = t652;

    // 0x180652edb: cmp rdx, 1
    *(bytes<0>*)<sym> = t653;

    // 0x180652edf: mov edx, r8d
    *(bytes<0>*)<sym> = t654;

    // 0x180652ee2: sbb edx, -1
    *(bytes<0>*)<sym> = t655;

    // 0x180652ee5: add ecx, edi
    *(bytes<0>*)<sym> = t656;

    // 0x180652eea: cmp r9, r15
    *(bytes<0>*)<sym> = t657;

    // 0x180652ef8: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v6795;

    // 0x180652eff: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v6808;

    // 0x180652f07: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t672;
    *(uint8_t*)0x7fff001fee7e = t673;
    *(uint8_t*)0x7fff001fee7d = t674;
    *(uint8_t*)0x7fff001fee7c = t675;
    *(uint8_t*)0x7fff001fee7b = t676;
    *(uint8_t*)0x7fff001fee7a = t677;
    *(uint8_t*)0x7fff001fee79 = t678;
    *(uint64_t*)0x7fff001fee78 = v6821;

    // 0x180652f0f: mov qword ptr [rdi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t679;
    *(uint8_t*)0x7fff001feebe = t680;
    *(uint8_t*)0x7fff001feebd = t681;
    *(uint8_t*)0x7fff001feebc = t682;
    *(uint8_t*)0x7fff001feebb = t683;
    *(uint8_t*)0x7fff001feeba = t684;
    *(uint8_t*)0x7fff001feeb9 = t685;
    *(uint64_t*)0x7fff001feeb8 = v6834;

    // 0x180652f13: adc ecx, esi
    *(bytes<0>*)<sym> = t686;

    // 0x180652f15: cmp rax, r10
    *(bytes<0>*)<sym> = t687;

    // 0x180652f18: adc ecx, r14d
    *(bytes<0>*)<sym> = t688;

    // 0x180652f1b: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180652f1f: adc ecx, -1
    *(bytes<0>*)<sym> = t689;

    // 0x180652f22: sub ecx, edx
    *(bytes<0>*)<sym> = t690;

    // 0x180652f71: mov qword ptr [rdi + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t691;
    *(uint8_t*)0x7fff001feec6 = t692;
    *(uint8_t*)0x7fff001feec5 = t693;
    *(uint8_t*)0x7fff001feec4 = t694;
    *(uint8_t*)0x7fff001feec3 = t695;
    *(uint8_t*)0x7fff001feec2 = t696;
    *(uint8_t*)0x7fff001feec1 = t697;
    *(uint64_t*)0x7fff001feec0 = v6988;

    // 0x180652f9b: mov qword ptr [rdi + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t698;
    *(uint8_t*)0x7fff001feefe = t699;
    *(uint8_t*)0x7fff001feefd = t700;
    *(uint8_t*)0x7fff001feefc = t701;
    *(uint8_t*)0x7fff001feefb = t702;
    *(uint8_t*)0x7fff001feefa = t703;
    *(uint8_t*)0x7fff001feef9 = t704;
    *(uint64_t*)0x7fff001feef8 = v7036;

    // 0x180652fb7: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v7071;

    // 0x180652fd6: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t712;
    *(uint8_t*)0x7fff001fef3e = t713;
    *(uint8_t*)0x7fff001fef3d = t714;
    *(uint8_t*)0x7fff001fef3c = t715;
    *(uint8_t*)0x7fff001fef3b = t716;
    *(uint8_t*)0x7fff001fef3a = t717;
    *(uint8_t*)0x7fff001fef39 = t718;
    *(uint64_t*)0x7fff001fef38 = v7106;

    // 0x180652ff5: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t719;
    *(uint8_t*)0x7fff001fef66 = t720;
    *(uint8_t*)0x7fff001fef65 = t721;
    *(uint8_t*)0x7fff001fef64 = t722;
    *(uint8_t*)0x7fff001fef63 = t723;
    *(uint8_t*)0x7fff001fef62 = t724;
    *(uint8_t*)0x7fff001fef61 = t725;
    *(uint64_t*)0x7fff001fef60 = v7141;

    // 0x180653017: mov qword ptr [rdi + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t726;
    *(uint8_t*)0x7fff001fef7e = t727;
    *(uint8_t*)0x7fff001fef7d = t728;
    *(uint8_t*)0x7fff001fef7c = t729;
    *(uint8_t*)0x7fff001fef7b = t730;
    *(uint8_t*)0x7fff001fef7a = t731;
    *(uint8_t*)0x7fff001fef79 = t732;
    *(uint64_t*)0x7fff001fef78 = v7178;

    // 0x18065301e: mov ecx, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x180653059: cmp rsi, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v7234;

    // 0x180653061: adc r11d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t734;

    // 0x180653086: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t735;
    *(uint8_t*)0x7fff001fefb6 = t736;
    *(uint8_t*)0x7fff001fefb5 = t737;
    *(uint8_t*)0x7fff001fefb4 = t738;
    *(uint8_t*)0x7fff001fefb3 = t739;
    *(uint8_t*)0x7fff001fefb2 = t740;
    *(uint8_t*)0x7fff001fefb1 = t741;
    *(uint64_t*)0x7fff001fefb0 = v7341;

    // 0x1806530a5: mov qword ptr [rdi + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t742;
    *(uint8_t*)0x7fff001fefbe = t743;
    *(uint8_t*)0x7fff001fefbd = t744;
    *(uint8_t*)0x7fff001fefbc = t745;
    *(uint8_t*)0x7fff001fefbb = t746;
    *(uint8_t*)0x7fff001fefba = t747;
    *(uint8_t*)0x7fff001fefb9 = t748;
    *(uint64_t*)0x7fff001fefb8 = v7376;

    // 0x180653186: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t749;
    *(uint8_t*)0x7fff001fefde = t750;
    *(uint8_t*)0x7fff001fefdd = t751;
    *(uint8_t*)0x7fff001fefdc = t752;
    *(uint8_t*)0x7fff001fefdb = t753;
    *(uint8_t*)0x7fff001fefda = t754;
    *(uint8_t*)0x7fff001fefd9 = t755;
    *(uint64_t*)0x7fff001fefd8 = v7612;

    // 0x1806531a1: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7649;

    // 0x1806531b0: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v7668;

    // 0x18039f56f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x18039f574;

    // 0x18039f57c: call 0x1800153a8
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x18039f581;

    // 0x1800153a8: push r15
    *(uint8_t*)0x7fff001feff7 = t756;
    *(uint8_t*)0x7fff001feff6 = t757;
    *(uint8_t*)0x7fff001feff5 = t758;
    *(uint8_t*)0x7fff001feff4 = t759;
    *(uint8_t*)0x7fff001feff3 = t760;
    *(uint8_t*)0x7fff001feff2 = t761;
    *(uint8_t*)0x7fff001feff1 = t762;
    *(uint64_t*)0x7fff001feff0 = v7881;

    // 0x1800153aa: push r14
    *(uint8_t*)0x7fff001fefef = t763;
    *(uint8_t*)0x7fff001fefee = t764;
    *(uint8_t*)0x7fff001fefed = t765;
    *(uint8_t*)0x7fff001fefec = t766;
    *(uint8_t*)0x7fff001fefeb = t767;
    *(uint8_t*)0x7fff001fefea = t768;
    *(uint8_t*)0x7fff001fefe9 = t769;
    *(uint64_t*)0x7fff001fefe8 = v7885;

    // 0x1800153ac: push r13
    *(uint8_t*)0x7fff001fefe7 = t770;
    *(uint8_t*)0x7fff001fefe6 = t771;
    *(uint8_t*)0x7fff001fefe5 = t772;
    *(uint8_t*)0x7fff001fefe4 = t773;
    *(uint8_t*)0x7fff001fefe3 = t774;
    *(uint8_t*)0x7fff001fefe2 = t775;
    *(uint8_t*)0x7fff001fefe1 = t776;
    *(uint64_t*)0x7fff001fefe0 = v7905;

    // 0x1800153ae: push r12
    *(uint8_t*)0x7fff001fefdf = t777;
    *(uint8_t*)0x7fff001fefde = t778;
    *(uint8_t*)0x7fff001fefdd = t779;
    *(uint8_t*)0x7fff001fefdc = t780;
    *(uint8_t*)0x7fff001fefdb = t781;
    *(uint8_t*)0x7fff001fefda = t782;
    *(uint8_t*)0x7fff001fefd9 = t783;
    *(uint64_t*)0x7fff001fefd8 = v7895;

    // 0x1800153b0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t784;
    *(uint8_t*)0x7fff001fefd6 = t785;
    *(uint8_t*)0x7fff001fefd5 = t786;
    *(uint8_t*)0x7fff001fefd4 = t787;
    *(uint8_t*)0x7fff001fefd3 = t788;
    *(uint8_t*)0x7fff001fefd2 = t789;
    *(uint8_t*)0x7fff001fefd1 = t790;
    *(uint64_t*)0x7fff001fefd0 = v7901;

    // 0x1800153b1: push rdi
    *(uint8_t*)0x7fff001fefcf = t791;
    *(uint8_t*)0x7fff001fefce = t792;
    *(uint8_t*)0x7fff001fefcd = t793;
    *(uint8_t*)0x7fff001fefcc = t794;
    *(uint8_t*)0x7fff001fefcb = t795;
    *(uint8_t*)0x7fff001fefca = t796;
    *(uint8_t*)0x7fff001fefc9 = t797;
    *(uint64_t*)0x7fff001fefc8 = v7859;

    // 0x1800153b2: push rbp
    *(uint8_t*)0x7fff001fefc7 = t798;
    *(uint8_t*)0x7fff001fefc6 = t799;
    *(uint8_t*)0x7fff001fefc5 = t800;
    *(uint8_t*)0x7fff001fefc4 = t801;
    *(uint8_t*)0x7fff001fefc3 = t802;
    *(uint8_t*)0x7fff001fefc2 = t803;
    *(uint8_t*)0x7fff001fefc1 = t804;
    *(uint64_t*)0x7fff001fefc0 = v7915;

    // 0x1800153b3: push rbx
    *(uint8_t*)0x7fff001fefbf = t805;
    *(uint8_t*)0x7fff001fefbe = t806;
    *(uint8_t*)0x7fff001fefbd = t807;
    *(uint8_t*)0x7fff001fefbc = t808;
    *(uint8_t*)0x7fff001fefbb = t809;
    *(uint8_t*)0x7fff001fefba = t810;
    *(uint8_t*)0x7fff001fefb9 = t811;
    *(uint64_t*)0x7fff001fefb8 = v7893;

    // 0x180015418: cmp rdi, rax
    *(bytes<0>*)<sym> = t812;

    // 0x180015424: imul ecx, ebp, 0x72
    *(bytes<0>*)<sym> = t813;

    // 0x180015454: cmp r14, rdi
    *(bytes<0>*)<sym> = t814;

    // 0x18001545b: cmp rax, rcx
    *(bytes<0>*)<sym> = t815;

    // 0x18001549b: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x1;
    *(uint8_t*)0x7fff001fef79 = 0x54;
    *(uint64_t*)0x7fff001fef78 = 0x18001549e;

    // 0xfb912bdfbdf6b1eb: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t816;
    *(uint8_t*)0x438f6d69d76ffb5c = t816;

    // 0xfb912bdfbdf6b1ed: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t817;
    *(uint8_t*)0x438f6d69d76ffb5c = t817;

    // 0xfb912bdfbdf6b1ef: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t818;
    *(uint8_t*)0x438f6d69d76ffb5c = t818;

    // 0xfb912bdfbdf6b1f1: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t819;
    *(uint8_t*)0x438f6d69d76ffb5c = t819;

    // 0xfb912bdfbdf6b1f3: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t820;
    *(uint8_t*)0x438f6d69d76ffb5c = t820;

    // 0xfb912bdfbdf6b1f5: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t821;
    *(uint8_t*)0x438f6d69d76ffb5c = t821;

    // 0xfb912bdfbdf6b1f7: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t822;
    *(uint8_t*)0x438f6d69d76ffb5c = t822;

    // 0xfb912bdfbdf6b1f9: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t823;
    *(uint8_t*)0x438f6d69d76ffb5c = t823;

    // 0xfb912bdfbdf6b1fb: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t824;
    *(uint8_t*)0x438f6d69d76ffb5c = t824;

    // 0xfb912bdfbdf6b1fd: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t825;
    *(uint8_t*)0x438f6d69d76ffb5c = t825;

    // 0xfb912bdfbdf6b1ff: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t826;
    *(uint8_t*)0x438f6d69d76ffb5c = t826;

    // 0xfb912bdfbdf6b201: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t827;
    *(uint8_t*)0x438f6d69d76ffb5c = t827;

    // 0xfb912bdfbdf6b203: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t828;
    *(uint8_t*)0x438f6d69d76ffb5c = t828;

    // 0xfb912bdfbdf6b205: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t829;
    *(uint8_t*)0x438f6d69d76ffb5c = t829;

    // 0xfb912bdfbdf6b207: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t830;
    *(uint8_t*)0x438f6d69d76ffb5c = t830;

    // 0xfb912bdfbdf6b209: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t831;
    *(uint8_t*)0x438f6d69d76ffb5c = t831;

    // 0xfb912bdfbdf6b20b: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t832;
    *(uint8_t*)0x438f6d69d76ffb5c = t832;

    // 0xfb912bdfbdf6b20d: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t833;
    *(uint8_t*)0x438f6d69d76ffb5c = t833;

    // 0xfb912bdfbdf6b20f: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t834;
    *(uint8_t*)0x438f6d69d76ffb5c = t834;

    // 0xfb912bdfbdf6b211: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t835;
    *(uint8_t*)0x438f6d69d76ffb5c = t835;

    // 0xfb912bdfbdf6b213: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t836;
    *(uint8_t*)0x438f6d69d76ffb5c = t836;

    // 0xfb912bdfbdf6b215: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t837;
    *(uint8_t*)0x438f6d69d76ffb5c = t837;

    // 0xfb912bdfbdf6b217: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t838;
    *(uint8_t*)0x438f6d69d76ffb5c = t838;

    // 0xfb912bdfbdf6b219: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t839;
    *(uint8_t*)0x438f6d69d76ffb5c = t839;

    // 0xfb912bdfbdf6b21b: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t840;
    *(uint8_t*)0x438f6d69d76ffb5c = t840;

    // 0xfb912bdfbdf6b21d: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t841;
    *(uint8_t*)0x438f6d69d76ffb5c = t841;

    // 0xfb912bdfbdf6b21f: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t842;
    *(uint8_t*)0x438f6d69d76ffb5c = t842;

    // 0xfb912bdfbdf6b221: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t843;
    *(uint8_t*)0x438f6d69d76ffb5c = t843;

    // 0xfb912bdfbdf6b223: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t844;
    *(uint8_t*)0x438f6d69d76ffb5c = t844;

    // 0xfb912bdfbdf6b225: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t845;
    *(uint8_t*)0x438f6d69d76ffb5c = t845;

    // 0xfb912bdfbdf6b227: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t846;
    *(uint8_t*)0x438f6d69d76ffb5c = t846;

    // 0xfb912bdfbdf6b229: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t847;
    *(uint8_t*)0x438f6d69d76ffb5c = t847;

    // 0xfb912bdfbdf6b22b: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t848;
    *(uint8_t*)0x438f6d69d76ffb5c = t848;

    // 0xfb912bdfbdf6b22d: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t849;
    *(uint8_t*)0x438f6d69d76ffb5c = t849;

    // 0xfb912bdfbdf6b22f: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t850;
    *(uint8_t*)0x438f6d69d76ffb5c = t850;

    // 0xfb912bdfbdf6b231: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t851;
    *(uint8_t*)0x438f6d69d76ffb5c = t851;

    // 0xfb912bdfbdf6b233: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t852;
    *(uint8_t*)0x438f6d69d76ffb5c = t852;

    // 0xfb912bdfbdf6b235: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t853;
    *(uint8_t*)0x438f6d69d76ffb5c = t853;

    // 0xfb912bdfbdf6b237: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t854;
    *(uint8_t*)0x438f6d69d76ffb5c = t854;

    // 0xfb912bdfbdf6b239: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t855;
    *(uint8_t*)0x438f6d69d76ffb5c = t855;

    // 0xfb912bdfbdf6b23b: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t856;
    *(uint8_t*)0x438f6d69d76ffb5c = t856;

    // 0xfb912bdfbdf6b23d: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t857;
    *(uint8_t*)0x438f6d69d76ffb5c = t857;

    // 0xfb912bdfbdf6b23f: add byte ptr [rax], al
    *(uint8_t*)0x438f6d69d76ffb5c = t858;
    *(uint8_t*)0x438f6d69d76ffb5c = t858;
```
