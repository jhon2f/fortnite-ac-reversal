# Devirtualized pseudocode — chain driver_140418494

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140418494` |
| seed | `0x42d5aadf67d38101` |
| insns_emulated | `3758` |
| expected_insns | `1067` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a52` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1040 |
| raw mem_writes | 6431 |
| stmts after lifting | 2371 |
| constant-only writes before fold | 1228 |
| constant-only writes after fold  | 1228 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 662 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a54
```

## CSE common sub-expressions

```
    t1 = (v3097 + v2055)
    t2 = (v3909 ^ v3907)
    t3 = (v3911 * v3907)
    t4 = (v3922 >> 0x3c)
    t5 = (v3931 >> 0x20)
    t6 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
    t7 = (v3949 ^ v3947)
    t8 = (v3951 * v3947)
    t9 = (v3962 >> 0x3c)
   t10 = (v3971 >> 0x20)
   t11 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t12 = (v3940 ^ v3918)
   t13 = (v3987 * v3907)
   t14 = (v3980 ^ v3958)
   t15 = (v3998 * v3947)
   t16 = (v4013 ^ v4009)
   t17 = (v4015 * v4009)
   t18 = (v4026 >> 0x3c)
   t19 = (v4035 >> 0x20)
   t20 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t21 = (v4044 ^ v4022)
   t22 = (v4051 * v4009)
   t23 = (v4058 ^ v4005)
   t24 = (v4071 ^ v4069)
   t25 = (v4086 * v4069)
   t26 = (v4097 >> 0x3c)
   t27 = (v4106 >> 0x20)
   t28 = (v4108 >> (zext<64>(extract<7:0>(v4099)) & 0x3f))
   t29 = (v4122 ^ v4062)
   t30 = (v4115 ^ v4093)
   t31 = (v4131 * v4069)
   t32 = (v4138 ^ v4005)
   t33 = (v4149 ^ v4142)
   t34 = (v3994 ^ v4005)
   t35 = (v4176 + v4158)
   t36 = (v4151 | v4124)
   t37 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t38 = (v4204 ^ v4202)
   t39 = (v4206 * v4202)
   t40 = (v4217 >> 0x3c)
   t41 = (v4226 >> 0x20)
   t42 = (v4228 >> (zext<64>(extract<7:0>(v4219)) & 0x3f))
   t43 = (v4235 ^ v4213)
   t44 = (v4242 * v4202)
   t45 = (v4249 ^ v4005)
   t46 = concat(0x0, ((v4268 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4274)
   t48 = (v4178 * v4275)
   t49 = (v4310 - v4293)
   t50 = (v4581 - v4588)
   t51 = (v4604 + v4596)
   t52 = (v4667 - v4625)
   t53 = (v4705 - v4703)
   t54 = (v5302 - v5294)
   t55 = (v5316 ^ v5312)
   t56 = (v5318 * v5312)
   t57 = (v5329 >> 0x3c)
   t58 = (v5338 >> 0x20)
   t59 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t60 = (v5354 + v5304)
   t61 = (v5347 ^ v5325)
   t62 = (v5364 * v5312)
   t63 = (v5377 ^ v5375)
   t64 = (v5379 * v5375)
   t65 = (v5390 >> 0x3c)
   t66 = (v5399 >> 0x20)
   t67 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t68 = (v5408 ^ v5386)
   t69 = (v5415 * v5375)
   t70 = (v5422 ^ v5371)
   t71 = (v5435 ^ v5433)
   t72 = (v5437 * v5433)
   t73 = (v5448 >> 0x3c)
   t74 = (v5457 >> 0x20)
   t75 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
   t76 = (v5473 ^ v5426)
   t77 = (v5466 ^ v5444)
   t78 = (v5482 * v5433)
   t79 = (v5489 ^ v5371)
   t80 = (v5500 ^ v5493)
   t81 = (v5502 | v5475)
   t82 = (v5518 ^ v5516)
   t83 = (v5520 * v5516)
   t84 = (v5531 >> 0x3c)
   t85 = (v5540 >> 0x20)
   t86 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
   t87 = (v5549 ^ v5527)
   t88 = (v5556 * v5516)
   t89 = (v5563 ^ v5371)
   t90 = (v5574 ^ v5567)
   t91 = (v5576 | v5509)
   t92 = concat(0x0, ((v5599 == 1) ? 0x1 : 0x0))
   t93 = (v5605 ^ v5603)
   t94 = (v5607 * v5603)
   t95 = (v5618 >> 0x3c)
   t96 = (v5627 >> 0x20)
   t97 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
   t98 = (v5636 ^ v5614)
   t99 = (v5650 * v5603)
  t100 = (v5657 ^ v5371)
  t101 = (v5661 - v4625)
  t102 = (v5702 + v5694)
  t103 = (v4625 + v4344)
  t104 = (v5744 + v5736)
  t105 = (v5805 * v5807)
  t106 = (v5813 * v4275)
  t107 = (v5835 & v5833)
  t108 = (v5837 + v5837)
  t109 = (v5314 + v5833)
  t110 = (v5852 - v5844)
  t111 = (v5856 & v5866)
  t112 = (v5858 & v5866)
  t113 = (v5807 - v5825)
  t114 = (v5854 >> 0x2a)
  t115 = (v5896 >> 0x29)
  t116 = zext<?>(v5912)
  t117 = concat(0x0, (((~(v5929) & ~(v5933)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5937)
  t119 = zext<?>(v5953)
  t120 = zext<?>(v5962)
  t121 = zext<?>(v5971)
  t122 = (v5972 << 0x2a)
  t123 = (v5980 | v5875)
  t124 = (v6000 - v5825)
  t125 = (v5996 - v5825)
  t126 = (v6076 + v6068)
  t127 = (v6118 - v5825)
  t128 = (v6191 + v6183)
  t129 = (v6235 - v6237)
  t130 = (v6239 * v6301)
  t131 = (v6319 + v6237)
  t132 = (v6392 * v6346)
  t133 = zext<?>(v6413)
  t134 = zext<?>(v6416)
  t135 = zext<?>(v6424)
  t136 = zext<?>(v6435)
  t137 = zext<?>(v6440)
  t138 = zext<?>(v6448)
  t139 = zext<?>(v6457)
  t140 = zext<?>(v6460)
  t141 = zext<?>(v6469)
  t142 = (v6479 >> 0x1e)
  t143 = (v6488 >> 0x1d)
  t144 = zext<?>(v6497)
  t145 = concat(0x0, ((v6514 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6539)
  t148 = zext<?>(v6550)
  t149 = zext<?>(v6555)
  t150 = zext<?>(v6564)
  t151 = (v6565 << 0x1e)
  t152 = (v6470 | v6575)
  t153 = zext<?>(v6589)
  t154 = zext<?>(v6597)
  t155 = (v6605 >> 0x3c)
  t156 = (v6614 >> 0x3b)
  t157 = concat(extract<63:8>(v6616), (extract<7:0>(v6616) & 0x9))
  t158 = concat(extract<63:8>(v6540), ((v6635 == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, (((v6514 == 1) ? 0x1 : 0x0) & ((v6635 == 1) ? 0x1 : 0x0)))
  t160 = concat(0x338bc7, ((v6648 == 1) ? 0x1 : 0x0))
  t161 = concat(0x338bc7, (((v6648 == 1) ? 0x1 : 0x0) | (((v6514 == 1) ? 0x1 : 0x0) & ((v6635 == 1) ? 0x1 : 0x0))))
  t162 = zext<?>(v6663)
  t163 = zext<?>(v6672)
  t164 = concat(0x0, ((v6686 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, ((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6686 == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, (((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, ((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) | ((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6686 == 1) ? 0x1 : 0x0))))
  t168 = concat(0x0, (((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) | ((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6686 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6616) & 0x9)))
  t169 = concat(0x338bc7, ((((v6648 == 1) ? 0x1 : 0x0) | (((v6514 == 1) ? 0x1 : 0x0) & ((v6635 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6607)))
  t170 = concat(0x338bc7, (((((v6648 == 1) ? 0x1 : 0x0) | (((v6514 == 1) ? 0x1 : 0x0) & ((v6635 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6607)) - (((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) | ((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6686 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6616) & 0x9))))
  t171 = concat(0x338bc7, ((((((v6648 == 1) ? 0x1 : 0x0) | (((v6514 == 1) ? 0x1 : 0x0) & ((v6635 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6607)) - (((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) | ((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6686 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6616) & 0x9))) + 0x4))
  t172 = zext<?>(v6747)
  t173 = (v6748 << 0x3c)
  t174 = (v6582 & v6757)
  t175 = (v6759 | v6750)
  t176 = (v6773 - v6399)
  t177 = (v6783 * v6766)
  t178 = (v6785 - v6403)
  t179 = (v6766 - v6403)
  t180 = (v6863 * v5987)
  t181 = (v6869 * v5987)
  t182 = (v6871 + v6411)
  t183 = (v6942 + v6865)
  t184 = zext<?>(v6960)
  t185 = zext<?>(v6968)
  t186 = zext<?>(v6983)
  t187 = zext<?>(v6988)
  t188 = zext<?>(v6996)
  t189 = (v7011 >> 0x1e)
  t190 = zext<?>(v7022)
  t191 = zext<?>(v7025)
  t192 = zext<?>(v7046)
  t193 = zext<?>(v7049)
  t194 = concat(0x0, (((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7101)
  t196 = zext<?>(v7117)
  t197 = zext<?>(v7126)
  t198 = (v7118 << 0x1e)
  t199 = (v7148 >> 0x3c)
  t200 = concat(0x0, extract<7:0>(v7150))
  t201 = concat(extract<63:8>(v7280), (((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7317)
  t203 = zext<?>(v7326)
  t204 = concat(extract<63:8>(v7102), ((v7340 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0) & ((v7340 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, (((((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0) & ((v7340 == 1) ? 0x1 : 0x0)) | (((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0)))
  t207 = concat(0x0, ((((((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0) & ((v7340 == 1) ? 0x1 : 0x0)) | (((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7150)))
  t208 = concat(0x0, (extract<7:0>(v7150) - ((((((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0) & ((v7340 == 1) ? 0x1 : 0x0)) | (((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7150))))
  t209 = (v7141 & v7392)
  t210 = zext<?>(v7402)
  t211 = (v7403 << 0x3c)
  t212 = (v7394 | v7405)
  t213 = (v7419 - v7412)
  t214 = (v7421 * v7429)
  t215 = (v7431 + v7412)
  t216 = (v7474 * v7482)
  t217 = (v7462 + v7484)
  t218 = (v7496 - v7488)
  t219 = (v7516 - v7488)
  t220 = (v7541 + v7533)
  t221 = -(v7531)
  t222 = (v7571 + v7472)
  t223 = (v7589 - v7531)
  t224 = (v7636 + v7628)
  t225 = (v7484 + v3078)
  t226 = (v7429 * v3105)
  t227 = (v7765 + v2910)
  t228 = (v7788 + v4435)
  t229 = (v7802 + v7798)
  t230 = (v7823 * v7825)
  t231 = (v7833 * v7482)
  t232 = (v7845 - v7841)
  t233 = -(v7869)
  t234 = (v7974 - v7976)
  t235 = (v7998 * v7482)
  t236 = (v8000 + v8004)
  t237 = (v8004 - v7990)
  t238 = (v8022 + v8014)
  t239 = (v8044 - v8036)
  t240 = (v8058 - v8036)
  t241 = (v8076 + v8068)
  t242 = (v8036 + v4344)
  t243 = (v8102 + v8094)
  t244 = (v8135 * v7482)
  t245 = (v8141 + v8137)
  t246 = (v8163 + v8155)
  t247 = (v8185 + v8177)
  t248 = (v8207 + v8199)
  t249 = (v8229 + v8221)
  t250 = (v8251 + v8243)
  t251 = (v8305 + v5758)
  t252 = (v8321 + v8313)
  t253 = (v8499 * v8497)
  t254 = (v8505 >> 0x20)
  t255 = (v8514 >> 0x3c)
  t256 = (v8507 >> (zext<64>(extract<7:0>(v8516)) & 0x3f))
  t257 = (v8523 ^ v8501)
  t258 = (v8532 * v8497)
  t259 = (v8539 ^ v8493)
  t260 = (v8495 << 0x30)
  t261 = (v8550 | v8389)
  t262 = (v8564 * v8543)
  t263 = -(v8566)
  t264 = (v8582 * v8543)
  t265 = (v8588 ^ v8493)
  t266 = (v8590 ^ v8584)
  t267 = (v8604 * v8543)
  t268 = (v8610 - v8606)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v3105)
  t354 = extract<55:48>(v3105)
  t355 = extract<47:40>(v3105)
  t356 = extract<39:32>(v3105)
  t357 = extract<31:24>(v3105)
  t358 = extract<23:16>(v3105)
  t359 = extract<15:8>(v3105)
  t360 = extract<63:56>(v4011)
  t361 = extract<55:48>(v4011)
  t362 = extract<47:40>(v4011)
  t363 = extract<39:32>(v4011)
  t364 = extract<31:24>(v4011)
  t365 = extract<23:16>(v4011)
  t366 = extract<15:8>(v4011)
  t367 = extract<63:56>(v4158)
  t368 = extract<55:48>(v4158)
  t369 = extract<47:40>(v4158)
  t370 = extract<39:32>(v4158)
  t371 = extract<31:24>(v4158)
  t372 = extract<23:16>(v4158)
  t373 = extract<15:8>(v4158)
  t374 = (v4253 - v4260)
  t375 = (extract<31:0>(v4272) & extract<31:0>(v4200))
  t376 = extract<63:56>(v4275)
  t377 = extract<55:48>(v4275)
  t378 = extract<47:40>(v4275)
  t379 = extract<39:32>(v4275)
  t380 = extract<31:24>(v4274)
  t381 = extract<23:16>(v4274)
  t382 = extract<15:8>(v4274)
  t383 = extract<63:56>(v4357)
  t384 = extract<55:48>(v4357)
  t385 = extract<47:40>(v4357)
  t386 = extract<39:32>(v4357)
  t387 = extract<31:24>(v4357)
  t388 = extract<23:16>(v4357)
  t389 = extract<15:8>(v4357)
  t390 = extract<63:56>(v4370)
  t391 = extract<55:48>(v4370)
  t392 = extract<47:40>(v4370)
  t393 = extract<39:32>(v4370)
  t394 = extract<31:24>(v4370)
  t395 = extract<23:16>(v4370)
  t396 = extract<15:8>(v4370)
  t397 = extract<63:56>(v4396)
  t398 = extract<55:48>(v4396)
  t399 = extract<47:40>(v4396)
  t400 = extract<39:32>(v4396)
  t401 = extract<31:24>(v4396)
  t402 = extract<23:16>(v4396)
  t403 = extract<15:8>(v4396)
  t404 = extract<63:56>(v4409)
  t405 = extract<55:48>(v4409)
  t406 = extract<47:40>(v4409)
  t407 = extract<39:32>(v4409)
  t408 = extract<31:24>(v4409)
  t409 = extract<23:16>(v4409)
  t410 = extract<15:8>(v4409)
  t411 = extract<63:56>(v4435)
  t412 = extract<55:48>(v4435)
  t413 = extract<47:40>(v4435)
  t414 = extract<39:32>(v4435)
  t415 = extract<31:24>(v4435)
  t416 = extract<23:16>(v4435)
  t417 = extract<15:8>(v4435)
  t418 = extract<63:56>(v4448)
  t419 = extract<55:48>(v4448)
  t420 = extract<47:40>(v4448)
  t421 = extract<39:32>(v4448)
  t422 = extract<31:24>(v4448)
  t423 = extract<23:16>(v4448)
  t424 = extract<15:8>(v4448)
  t425 = extract<63:56>(v5758)
  t426 = extract<55:48>(v5758)
  t427 = extract<47:40>(v5758)
  t428 = extract<39:32>(v5758)
  t429 = extract<31:24>(v5758)
  t430 = extract<23:16>(v5758)
  t431 = extract<15:8>(v5758)
  t432 = (extract<31:0>(v5905) & 0x267178)
  t433 = (v5875 - v5868)
  t434 = (extract<31:0>(v5935) | v5912)
  t435 = (v5868 - v5833)
  t436 = (extract<31:0>(v5898) + zext<?>(v5947))
  t437 = (v5953 - v5937)
  t438 = (v5962 + 0x1338bc)
  t439 = extract<63:56>(v6216)
  t440 = extract<55:48>(v6216)
  t441 = extract<47:40>(v6216)
  t442 = extract<39:32>(v6216)
  t443 = extract<31:24>(v6216)
  t444 = extract<23:16>(v6216)
  t445 = extract<15:8>(v6216)
  t446 = extract<63:56>(v6301)
  t447 = extract<55:48>(v6301)
  t448 = extract<47:40>(v6301)
  t449 = extract<39:32>(v6301)
  t450 = extract<63:56>(v6323)
  t451 = extract<55:48>(v6323)
  t452 = extract<47:40>(v6323)
  t453 = extract<39:32>(v6323)
  t454 = extract<31:24>(v6323)
  t455 = extract<23:16>(v6323)
  t456 = extract<15:8>(v6323)
  t457 = extract<31:0>(v6411)
  t458 = (v6413 & 0xf995a2e)
  t459 = (v6416 + v6416)
  t460 = extract<31:0>((v6411 + v6433))
  t461 = (v6435 & 0x3fffffff)
  t462 = -(v6424)
  t463 = extract<31:0>((v6411 + v6449))
  t464 = (v6457 + 0x2f995a2e)
  t465 = (v6460 & 0x3fffffff)
  t466 = (extract<31:0>(v6490) & 0x27178fa3)
  t467 = (v6440 - 0x2f995a2e)
  t468 = (v6469 - v6440)
  t469 = (extract<31:0>(v6481) + extract<31:0>(v6520))
  t470 = extract<31:0>((v6540 + v6548))
  t471 = (v6550 - v6497)
  t472 = (v6555 - extract<31:0>(v6537))
  t473 = (v6550 & 0x3fffffff)
  t474 = (v6564 & 0x3fffffff)
  t475 = (v6539 & 0x3fffffff)
  t476 = (v6589 - 0x338bc7d1)
  t477 = (v6497 + extract<31:0>(v6537))
  t478 = -(v6663)
  t479 = (v6672 & 0x3fffffff)
  t480 = (v6597 - v6589)
  t481 = ((((((v6648 == 1) ? 0x1 : 0x0) | (((v6514 == 1) ? 0x1 : 0x0) & ((v6635 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6607)) - (((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) | ((((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0) & ((v6686 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6616) & 0x9))) + 0x4)
  t482 = zext<?>(v6746)
  t483 = extract<31:0>(v6958)
  t484 = (v6983 & 0x3fffffff)
  t485 = (v6968 & 0x3fffffff)
  t486 = extract<31:0>(v7015)
  t487 = (v7022 & 0x3fffffff)
  t488 = -(v6996)
  t489 = (v7046 & 0x3fffffff)
  t490 = -(extract<31:0>(v7089))
  t491 = (0x3fffffff & v7117)
  t492 = (v7126 - v7101)
  t493 = extract<63:56>(v7254)
  t494 = extract<55:48>(v7254)
  t495 = extract<47:40>(v7254)
  t496 = extract<39:32>(v7254)
  t497 = extract<31:24>(v7254)
  t498 = extract<23:16>(v7254)
  t499 = extract<15:8>(v7254)
  t500 = extract<63:56>(v7267)
  t501 = extract<55:48>(v7267)
  t502 = extract<47:40>(v7267)
  t503 = extract<39:32>(v7267)
  t504 = extract<31:24>(v7267)
  t505 = extract<23:16>(v7267)
  t506 = extract<15:8>(v7267)
  t507 = extract<63:56>(v7280)
  t508 = extract<55:48>(v7280)
  t509 = extract<47:40>(v7280)
  t510 = extract<39:32>(v7280)
  t511 = extract<31:24>(v7280)
  t512 = extract<23:16>(v7280)
  t513 = extract<15:8>(v7280)
  t514 = extract<63:56>(v6855)
  t515 = extract<55:48>(v6855)
  t516 = extract<47:40>(v6855)
  t517 = extract<39:32>(v6855)
  t518 = extract<31:24>(v6855)
  t519 = extract<23:16>(v6855)
  t520 = extract<15:8>(v6855)
  t521 = extract<63:56>(v6946)
  t522 = extract<55:48>(v6946)
  t523 = extract<47:40>(v6946)
  t524 = extract<39:32>(v6946)
  t525 = extract<31:24>(v6946)
  t526 = extract<23:16>(v6946)
  t527 = extract<15:8>(v6946)
  t528 = (v7049 + extract<31:0>(v7089))
  t529 = -(v7317)
  t530 = (v7326 & 0x3fffffff)
  t531 = (extract<7:0>(v7150) - ((((((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0) & ((v7340 == 1) ? 0x1 : 0x0)) | (((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7150)))
  t532 = zext<?>(v7401)
  t533 = extract<63:56>(v7435)
  t534 = extract<55:48>(v7435)
  t535 = extract<47:40>(v7435)
  t536 = extract<39:32>(v7435)
  t537 = extract<31:24>(v7435)
  t538 = extract<23:16>(v7435)
  t539 = extract<15:8>(v7435)
  t540 = extract<63:56>(v7746)
  t541 = extract<55:48>(v7746)
  t542 = extract<47:40>(v7746)
  t543 = extract<39:32>(v7746)
  t544 = extract<31:24>(v7746)
  t545 = extract<23:16>(v7746)
  t546 = extract<15:8>(v7746)
  t547 = extract<63:56>(v7769)
  t548 = extract<55:48>(v7769)
  t549 = extract<47:40>(v7769)
  t550 = extract<39:32>(v7769)
  t551 = extract<31:24>(v7769)
  t552 = extract<23:16>(v7769)
  t553 = extract<15:8>(v7769)
  t554 = extract<63:56>(v7804)
  t555 = extract<55:48>(v7804)
  t556 = extract<47:40>(v7804)
  t557 = extract<39:32>(v7804)
  t558 = extract<31:24>(v7804)
  t559 = extract<23:16>(v7804)
  t560 = extract<15:8>(v7804)
  t561 = extract<63:56>(v7955)
  t562 = extract<55:48>(v7955)
  t563 = extract<47:40>(v7955)
  t564 = extract<39:32>(v7955)
  t565 = extract<31:24>(v7955)
  t566 = extract<23:16>(v7955)
  t567 = extract<15:8>(v7955)
  t568 = extract<63:56>(v8116)
  t569 = extract<55:48>(v8116)
  t570 = extract<47:40>(v8116)
  t571 = extract<31:24>(v8116)
  t572 = extract<23:16>(v8116)
  t573 = extract<15:8>(v8116)
  t574 = extract<63:56>(v8371)
  t575 = extract<55:48>(v8371)
  t576 = extract<47:40>(v8371)
  t577 = extract<39:32>(v8371)
  t578 = extract<31:24>(v8371)
  t579 = extract<23:16>(v8371)
  t580 = extract<15:8>(v8371)
  t581 = extract<63:56>(v8379)
  t582 = extract<55:48>(v8379)
  t583 = extract<47:40>(v8379)
  t584 = extract<39:32>(v8379)
  t585 = extract<31:24>(v8379)
  t586 = extract<23:16>(v8379)
  t587 = extract<15:8>(v8379)
  t588 = extract<63:56>(v8411)
  t589 = extract<55:48>(v8411)
  t590 = extract<47:40>(v8411)
  t591 = extract<31:24>(v8411)
  t592 = extract<23:16>(v8411)
  t593 = extract<15:8>(v8411)
  t594 = extract<63:56>(v8409)
  t595 = extract<55:48>(v8409)
  t596 = extract<47:40>(v8409)
  t597 = extract<31:24>(v8409)
  t598 = extract<23:16>(v8409)
  t599 = extract<15:8>(v8409)
  t600 = extract<7:0>(v8557)
  t601 = (0x2 * extract<7:0>(v8557))
  t602 = (0x3 * extract<7:0>(v8557))
  t603 = (0x4 * extract<7:0>(v8557))
  t604 = (0x5 * extract<7:0>(v8557))
  t605 = (0x6 * extract<7:0>(v8557))
  t606 = (0x7 * extract<7:0>(v8557))
  t607 = (0x8 * extract<7:0>(v8557))
  t608 = (0x9 * extract<7:0>(v8557))
  t609 = (0xa * extract<7:0>(v8557))
  t610 = (0xb * extract<7:0>(v8557))
  t611 = (0xc * extract<7:0>(v8557))
  t612 = (0xd * extract<7:0>(v8557))
  t613 = (0xe * extract<7:0>(v8557))
  t614 = (0xf * extract<7:0>(v8557))
  t615 = (0x10 * extract<7:0>(v8557))
  t616 = (0x11 * extract<7:0>(v8557))
  t617 = (0x12 * extract<7:0>(v8557))
  t618 = (0x13 * extract<7:0>(v8557))
  t619 = (0x14 * extract<7:0>(v8557))
  t620 = (0x15 * extract<7:0>(v8557))
  t621 = (0x16 * extract<7:0>(v8557))
  t622 = (0x17 * extract<7:0>(v8557))
  t623 = (0x18 * extract<7:0>(v8557))
  t624 = (0x19 * extract<7:0>(v8557))
  t625 = (0x1a * extract<7:0>(v8557))
  t626 = (0x1b * extract<7:0>(v8557))
  t627 = (0x1c * extract<7:0>(v8557))
  t628 = (0x1d * extract<7:0>(v8557))
  t629 = (0x1e * extract<7:0>(v8557))
  t630 = (0x1f * extract<7:0>(v8557))
  t631 = (0x20 * extract<7:0>(v8557))
  t632 = (0x21 * extract<7:0>(v8557))
  t633 = (0x22 * extract<7:0>(v8557))
  t634 = (0x23 * extract<7:0>(v8557))
  t635 = (0x24 * extract<7:0>(v8557))
  t636 = (0x25 * extract<7:0>(v8557))
  t637 = (0x26 * extract<7:0>(v8557))
  t638 = (0x27 * extract<7:0>(v8557))
  t639 = (0x28 * extract<7:0>(v8557))
  t640 = (0x29 * extract<7:0>(v8557))
  t641 = (0x2a * extract<7:0>(v8557))
  t642 = (0x2b * extract<7:0>(v8557))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14112e2f1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416a14f7: mov rbp, rsp
    rbp = v2790;

    // 0x1416a1501: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1416a1509: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1416a1511: mov rbx, qword ptr [r12 + 0x1a4]
    rbx = v2751;

    // 0x1416a1553: mov r10, rdi
    r10 = v2874;

    // 0x1416a155d: mov rdx, rax
    rdx = v2878;

    // 0x1416a1594: mov rdi, rsi
    rdi = v2814;

    // 0x1416a159a: mov rcx, rax
    rcx = v2940;

    // 0x1416a15b4: add r11, rsi
    r11 = v2972;

    // 0x1416a15bb: mov r11, r12
    r11 = v2673;

    // 0x1416a1616: add r8, qword ptr [r11 + 0x100]
    r8 = t1;

    // 0x1416a1642: mov r8, rsi
    r8 = v3156;

    // 0x1416a166e: sub rax, rcx
    rax = v3229;

    // 0x1416a1681: add r12, rcx
    r12 = v3255;

    // 0x1416a1688: add r12, rsi
    r12 = v3263;

    // 0x1416a16ee: mov r8, r10
    r8 = v3351;

    // 0x1416a16f8: mov rcx, r8
    rcx = v3398;

    // 0x1416a16ff: mov r9, r8
    r9 = v3398;

    // 0x1416a1716: mov r13, r10
    r13 = v3351;

    // 0x1416a1720: mov rcx, r13
    rcx = v3445;

    // 0x1416a1727: mov r8, r13
    r8 = v3445;

    // 0x1416a176c: mov r14, r10
    r14 = v3351;

    // 0x1416a1776: mov rcx, r14
    rcx = v3560;

    // 0x1416a177d: mov r13, r14
    r13 = v3560;

    // 0x1416a17b3: mov rdi, r10
    rdi = v3351;

    // 0x1416a17bd: mov rcx, rdi
    rcx = v3647;

    // 0x1416a17c4: mov r15, rdi
    r15 = v3647;

    // 0x1416a17f1: imul rcx, qword ptr [rbp - 0x38]
    rcx = v3323;

    // 0x1416a17f6: mov rdi, rax
    rdi = v3344;

    // 0x1416a180c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2876;

    // 0x1416a1817: sub rdx, rax
    rdx = v3759;

    // 0x1416a182b: add rdi, rax
    rdi = v3785;

    // 0x1416a1833: add rdi, rcx
    rdi = v3793;

    // 0x1416a1847: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2816;

    // 0x1416a1883: add rcx, rdx
    rcx = v3872;

    // 0x1416a188d: mov r13, qword ptr [rbp - 0x98]
    r13 = v2999;

    // 0x1416a1894: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1416a18a5: mov rsi, rax
    rsi = v3905;

    // 0x1416a18a8: xor rsi, r9
    rsi = t2;

    // 0x1416a18ab: imul rsi, r9
    rsi = t3;

    // 0x1416a18af: mov rcx, rsi
    rcx = v3918;

    // 0x1416a18b2: shr rcx, 0x3c
    rcx = t4;

    // 0x1416a18b6: mov r15, rsi
    r15 = v3918;

    // 0x1416a18b9: shr r15, 0x20
    r15 = t5;

    // 0x1416a18bd: shr r15, cl
    r15 = t6;

    // 0x1416a18ca: mov r11, rax
    r11 = v3905;

    // 0x1416a18cd: xor r11, rdi
    r11 = t7;

    // 0x1416a18d0: imul r11, rdi
    r11 = t8;

    // 0x1416a18d4: mov rcx, r11
    rcx = v3958;

    // 0x1416a18d7: shr rcx, 0x3c
    rcx = t9;

    // 0x1416a18db: mov rdx, r11
    rdx = v3958;

    // 0x1416a18de: shr rdx, 0x20
    rdx = t10;

    // 0x1416a18e2: shr rdx, cl
    rdx = t11;

    // 0x1416a18e5: xor r15, rsi
    r15 = t12;

    // 0x1416a18e8: imul r15, r9
    r15 = t13;

    // 0x1416a18ec: xor rdx, r11
    rdx = t14;

    // 0x1416a18ef: imul rdx, rdi
    rdx = t15;

    // 0x1416a18fd: mov r11, rax
    r11 = v3905;

    // 0x1416a1900: mov rdi, rax
    rdi = v3905;

    // 0x1416a1903: xor rdi, rsi
    rdi = t16;

    // 0x1416a1906: imul rdi, rsi
    rdi = t17;

    // 0x1416a190a: mov rcx, rdi
    rcx = v4022;

    // 0x1416a190d: shr rcx, 0x3c
    rcx = t18;

    // 0x1416a1911: mov rax, rdi
    rax = v4022;

    // 0x1416a1914: shr rax, 0x20
    rax = t19;

    // 0x1416a1918: shr rax, cl
    rax = t20;

    // 0x1416a191b: xor rax, rdi
    rax = t21;

    // 0x1416a191e: imul rax, rsi
    rax = t22;

    // 0x1416a1922: xor rax, rdx
    rax = t23;

    // 0x1416a192f: mov rdi, r11
    rdi = v4011;

    // 0x1416a1932: mov r9, r11
    r9 = v4011;

    // 0x1416a1939: xor rdi, rsi
    rdi = t24;

    // 0x1416a193c: imul rdi, rsi
    rdi = t25;

    // 0x1416a1940: mov rcx, rdi
    rcx = v4093;

    // 0x1416a1943: shr rcx, 0x3c
    rcx = t26;

    // 0x1416a1947: mov r11, rdi
    r11 = v4093;

    // 0x1416a194a: shr r11, 0x20
    r11 = t27;

    // 0x1416a194e: shr r11, cl
    r11 = t28;

    // 0x1416a195b: xor rcx, rax
    rcx = t29;

    // 0x1416a195e: xor r11, rdi
    r11 = t30;

    // 0x1416a1961: imul r11, rsi
    r11 = t31;

    // 0x1416a1965: xor r11, rdx
    r11 = t32;

    // 0x1416a1972: xor rdi, r11
    rdi = t33;

    // 0x1416a1975: xor r15, rdx
    r15 = t34;

    // 0x1416a1989: add rsi, r15
    rsi = t35;

    // 0x1416a198e: or rdi, rcx
    rdi = t36;

    // 0x1416a1991: sete al
    rax = t37;

    // 0x1416a199e: mov r11, r9
    r11 = v4073;

    // 0x1416a19a1: xor r11, rdi
    r11 = t38;

    // 0x1416a19a4: imul r11, rdi
    r11 = t39;

    // 0x1416a19a8: mov rcx, r11
    rcx = v4213;

    // 0x1416a19ab: shr rcx, 0x3c
    rcx = t40;

    // 0x1416a19af: mov r15, r11
    r15 = v4213;

    // 0x1416a19b2: shr r15, 0x20
    r15 = t41;

    // 0x1416a19b6: shr r15, cl
    r15 = t42;

    // 0x1416a19b9: xor r15, r11
    r15 = t43;

    // 0x1416a19bc: imul r15, rdi
    r15 = t44;

    // 0x1416a19c0: xor r15, rdx
    r15 = t45;

    // 0x1416a19d5: sete cl
    rcx = t46;

    // 0x1416a19d8: and ecx, eax
    rcx = t47;

    // 0x1416a19de: imul rsi, rcx
    rsi = t48;

    // 0x1416a19e2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2876;

    // 0x1416a19e8: mov r15, qword ptr [rbp - 0x48]
    r15 = v2816;

    // 0x1416a19f9: sub rax, rsi
    rax = t49;

    // 0x1416a1a0b: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x1416a1a16: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x1416a1a1e: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x1416a1a2e: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x1416a1a39: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x1416a1a47: mov rdx, qword ptr [r13 + 0xf0]
    rdx = v2406;

    // 0x1416a1a55: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x1416a1a63: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x1416a1a71: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2910;

    // 0x1416a1a78: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3078;

    // 0x1416a1a7f: mov r9, qword ptr [rbp - 0x30]
    r9 = v3041;

    // 0x1416a1a91: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2980;

    // 0x1416a1ab1: mov r14, rdi
    r14 = v4297;

    // 0x1416a1ab7: mov r9, qword ptr [rbp - 0x20]
    r9 = v3534;

    // 0x1416a1ad3: mov rcx, r10
    rcx = v4541;

    // 0x1416a1ada: mov rdi, r10
    rdi = v4541;

    // 0x1416a1aee: add rax, rsi
    rax = v4293;

    // 0x1416a1af1: sub rdi, rax
    rdi = t50;

    // 0x1416a1afe: add rsi, rdi
    rsi = t51;

    // 0x1416a1b08: add rsi, rax
    rsi = v4588;

    // 0x1416a1b15: mov r13, r15
    r13 = v4301;

    // 0x1416a1b39: sub rdx, rsi
    rdx = t52;

    // 0x1416a1b47: mov r13, qword ptr [rbp - 0x28]
    r13 = v3156;

    // 0x1416a1b4e: lea rdi, [rsi + rdx]
    rdi = v4625;

    // 0x1416a1b5c: sub r12, rdi
    r12 = t53;

    // 0x1416a1b7a: mov rdx, r11
    rdx = v4497;

    // 0x1416a1b8f: mov r14, rax
    r14 = v4732;

    // 0x1416a1bfa: mov rbx, r10
    rbx = v4931;

    // 0x1416a1c04: mov rcx, rbx
    rcx = v4949;

    // 0x1416a1c0b: mov r11, rbx
    r11 = v4949;

    // 0x1416a1c12: shr r11, cl
    r11 = v4964;

    // 0x1416a1c26: mov r14, r10
    r14 = v4931;

    // 0x1416a1c30: mov rcx, r14
    rcx = v5000;

    // 0x1416a1c37: mov rax, r14
    rax = v5000;

    // 0x1416a1c55: mov r14, r10
    r14 = v4931;

    // 0x1416a1c5f: mov rcx, r14
    rcx = v5058;

    // 0x1416a1c66: mov r15, r14
    r15 = v5058;

    // 0x1416a1ca4: mov r14, r10
    r14 = v4931;

    // 0x1416a1cae: mov rcx, r14
    rcx = v5143;

    // 0x1416a1cb5: mov r15, r14
    r15 = v5143;

    // 0x1416a1cbc: shr r15, cl
    r15 = v5158;

    // 0x1416a1ce0: mov r15, r11
    r15 = v5214;

    // 0x1416a1cf4: mov rcx, r10
    rcx = v5227;

    // 0x1416a1cfb: mov rdx, r10
    rdx = v5227;

    // 0x1416a1d1c: add rdi, r12
    rdi = v4703;

    // 0x1416a1d1f: mov rax, rdx
    rax = v5276;

    // 0x1416a1d22: sub rax, rdi
    rax = t54;

    // 0x1416a1d2f: mov r8, qword ptr [rbp - 0x50]
    r8 = v4011;

    // 0x1416a1d33: mov rbx, r8
    rbx = v5314;

    // 0x1416a1d36: xor rbx, r11
    rbx = t55;

    // 0x1416a1d39: imul rbx, r11
    rbx = t56;

    // 0x1416a1d3d: mov rcx, rbx
    rcx = v5325;

    // 0x1416a1d40: shr rcx, 0x3c
    rcx = t57;

    // 0x1416a1d44: mov r10, rbx
    r10 = v5325;

    // 0x1416a1d47: shr r10, 0x20
    r10 = t58;

    // 0x1416a1d4b: shr r10, cl
    r10 = t59;

    // 0x1416a1d58: add rdi, rax
    rdi = t60;

    // 0x1416a1d5b: xor r10, rbx
    r10 = t61;

    // 0x1416a1d5e: imul r10, r11
    r10 = t62;

    // 0x1416a1d6c: mov rbx, r8
    rbx = v5314;

    // 0x1416a1d6f: xor rbx, r11
    rbx = t63;

    // 0x1416a1d72: imul rbx, r11
    rbx = t64;

    // 0x1416a1d76: mov rcx, rbx
    rcx = v5386;

    // 0x1416a1d79: shr rcx, 0x3c
    rcx = t65;

    // 0x1416a1d7d: mov rax, rbx
    rax = v5386;

    // 0x1416a1d80: shr rax, 0x20
    rax = t66;

    // 0x1416a1d84: shr rax, cl
    rax = t67;

    // 0x1416a1d87: xor rax, rbx
    rax = t68;

    // 0x1416a1d8a: imul rax, r11
    rax = t69;

    // 0x1416a1d8e: xor rax, r10
    rax = t70;

    // 0x1416a1d9b: mov rbx, r8
    rbx = v5314;

    // 0x1416a1d9e: xor rbx, r11
    rbx = t71;

    // 0x1416a1da1: imul rbx, r11
    rbx = t72;

    // 0x1416a1da5: mov rcx, rbx
    rcx = v5444;

    // 0x1416a1da8: shr rcx, 0x3c
    rcx = t73;

    // 0x1416a1dac: mov r14, rbx
    r14 = v5444;

    // 0x1416a1daf: shr r14, 0x20
    r14 = t74;

    // 0x1416a1db3: shr r14, cl
    r14 = t75;

    // 0x1416a1dc0: xor rcx, rax
    rcx = t76;

    // 0x1416a1dc3: xor r14, rbx
    r14 = t77;

    // 0x1416a1dc6: imul r14, r11
    r14 = t78;

    // 0x1416a1dca: xor r14, r10
    r14 = t79;

    // 0x1416a1dd7: xor rax, r14
    rax = t80;

    // 0x1416a1dda: or rax, rcx
    rax = t81;

    // 0x1416a1de7: mov rbx, r8
    rbx = v5314;

    // 0x1416a1dea: xor rbx, r11
    rbx = t82;

    // 0x1416a1ded: imul rbx, r11
    rbx = t83;

    // 0x1416a1df1: mov rcx, rbx
    rcx = v5527;

    // 0x1416a1df4: shr rcx, 0x3c
    rcx = t84;

    // 0x1416a1df8: mov r14, rbx
    r14 = v5527;

    // 0x1416a1dfb: shr r14, 0x20
    r14 = t85;

    // 0x1416a1dff: shr r14, cl
    r14 = t86;

    // 0x1416a1e02: xor r14, rbx
    r14 = t87;

    // 0x1416a1e05: imul r14, r11
    r14 = t88;

    // 0x1416a1e09: xor r14, r10
    r14 = t89;

    // 0x1416a1e16: xor rcx, r14
    rcx = t90;

    // 0x1416a1e20: or rcx, rax
    rcx = t91;

    // 0x1416a1e23: sete r14b
    r14 = t92;

    // 0x1416a1e31: mov r11, r8
    r11 = v5314;

    // 0x1416a1e34: xor r11, rax
    r11 = t93;

    // 0x1416a1e37: imul r11, rax
    r11 = t94;

    // 0x1416a1e3b: mov rcx, r11
    rcx = v5614;

    // 0x1416a1e3e: shr rcx, 0x3c
    rcx = t95;

    // 0x1416a1e42: mov rbx, r11
    rbx = v5614;

    // 0x1416a1e45: shr rbx, 0x20
    rbx = t96;

    // 0x1416a1e49: shr rbx, cl
    rbx = t97;

    // 0x1416a1e4f: xor rbx, r11
    rbx = t98;

    // 0x1416a1e52: imul rbx, rax
    rbx = t99;

    // 0x1416a1e56: xor rbx, r10
    rbx = t100;

    // 0x1416a1e59: sub rbx, rsi
    rbx = t101;

    // 0x1416a1e5c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4677;

    // 0x1416a1e60: sub rbx, rcx
    rbx = v5668;

    // 0x1416a1e63: sub rbx, r12
    rbx = v5678;

    // 0x1416a1e66: sub rbx, rdi
    rbx = v5686;

    // 0x1416a1e73: add rax, rbx
    rax = t102;

    // 0x1416a1e76: add rsi, qword ptr [rbp - 0xa8]
    rsi = t103;

    // 0x1416a1e7d: add rsi, rcx
    rsi = v5712;

    // 0x1416a1e80: add rsi, r12
    rsi = v5720;

    // 0x1416a1e83: add rsi, rdi
    rsi = v5728;

    // 0x1416a1e90: add rcx, rsi
    rcx = t104;

    // 0x1416a1e97: add rcx, rax
    rcx = v5746;

    // 0x1416a1e9e: mov rax, qword ptr [rbp - 0x48]
    rax = v2816;

    // 0x1416a1eaa: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4482;

    // 0x1416a1ebb: mov r11, qword ptr [rbp - 0x60]
    r11 = v4357;

    // 0x1416a1ebf: imul rax, r11
    rax = t105;

    // 0x1416a1ec3: sub rax, rdx
    rax = v5809;

    // 0x1416a1ec6: imul rax, qword ptr [rbp - 0x78]
    rax = t106;

    // 0x1416a1ecb: add rax, rdx
    rax = v5821;

    // 0x1416a1ed8: mov rcx, r8
    rcx = v5314;

    // 0x1416a1edb: and rcx, rsi
    rcx = t107;

    // 0x1416a1ede: add rcx, rcx
    rcx = t108;

    // 0x1416a1ee1: lea rdx, [r8 + rsi]
    rdx = t109;

    // 0x1416a1ee5: mov rdi, r8
    rdi = v5314;

    // 0x1416a1ee8: mov r8, rdx
    r8 = v5852;

    // 0x1416a1eeb: sub rdx, rcx
    rdx = t110;

    // 0x1416a1ef8: and r8, rcx
    r8 = t111;

    // 0x1416a1efb: and rdx, rcx
    rdx = t112;

    // 0x1416a1efe: sub r11, rax
    r11 = t113;

    // 0x1416a1f01: mov rcx, r11
    rcx = v5882;

    // 0x1416a1f09: mov r10, rdi
    r10 = v5854;

    // 0x1416a1f0c: shr rdi, 0x2a
    rdi = t114;

    // 0x1416a1f10: shr r10, 0x29
    r10 = t115;

    // 0x1416a1f14: and r10d, 0x267178
    r10 = t116;

    // 0x1416a1f20: seta bl
    rbx = t117;

    // 0x1416a1f23: or ebx, r10d
    rbx = t118;

    // 0x1416a1f29: adc edi, 0
    rdi = t119;

    // 0x1416a1f2c: sub edi, ebx
    rdi = t120;

    // 0x1416a1f2e: add edi, 0x1338bc
    rdi = t121;

    // 0x1416a1f34: shl rdi, 0x2a
    rdi = t122;

    // 0x1416a1f38: or rdi, rdx
    rdi = t123;

    // 0x1416a1f4a: mov rsi, rdi
    rsi = v5987;

    // 0x1416a1f4d: sub rsi, rax
    rsi = t124;

    // 0x1416a1f50: sub rsi, rcx
    rsi = v6002;

    // 0x1416a1f53: mov r9, qword ptr [rbp - 0x20]
    r9 = v4514;

    // 0x1416a1f5f: sub r11, rdx
    r11 = v5882;

    // 0x1416a1f62: mov r8, r11
    r8 = v6026;

    // 0x1416a1f65: mov rbx, r11
    rbx = v6026;

    // 0x1416a1f68: mov r12, qword ptr [rbp - 0x30]
    r12 = v4654;

    // 0x1416a1f70: sub r10, rax
    r10 = t125;

    // 0x1416a1f73: sub r10, rcx
    r10 = v6044;

    // 0x1416a1f76: sub r10, rsi
    r10 = v6052;

    // 0x1416a1f79: sub r10, r8
    r10 = v6060;

    // 0x1416a1f86: add r11, r10
    r11 = t126;

    // 0x1416a1f89: add rdx, rax
    rdx = v5825;

    // 0x1416a1f8c: mov r13, qword ptr [rbp - 0x10]
    r13 = v4715;

    // 0x1416a1f98: add rdx, r10
    rdx = v6086;

    // 0x1416a1f9b: sub rbx, r10
    rbx = v6036;

    // 0x1416a1f9e: mov r10, qword ptr [rbp - 0x68]
    r10 = v3180;

    // 0x1416a1fa2: sub r10, rax
    r10 = t127;

    // 0x1416a1fa5: sub r10, rcx
    r10 = v6120;

    // 0x1416a1fa8: sub r10, rsi
    r10 = v6128;

    // 0x1416a1fab: sub r10, r8
    r10 = v6136;

    // 0x1416a1fae: sub r10, r11
    r10 = v6144;

    // 0x1416a1fb9: add rdx, rbx
    rdx = v6102;

    // 0x1416a1fbc: sub r10, rbx
    r10 = v6152;

    // 0x1416a1fc9: add rax, r10
    rax = t128;

    // 0x1416a1fd7: add rax, rdx
    rax = v6175;

    // 0x1416a1fde: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4370;

    // 0x1416a1fe2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4396;

    // 0x1416a1fe9: sub rdx, rsi
    rdx = t129;

    // 0x1416a1fec: or r14, r13
    r14 = v6094;

    // 0x1416a1ff3: mov r11, qword ptr [rbp - 0x78]
    r11 = v4275;

    // 0x1416a1ff7: mov r8, r11
    r8 = v6265;

    // 0x1416a1ffa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4320;

    // 0x1416a1ffe: or r8, rcx
    r8 = v6267;

    // 0x1416a2001: or r8, r12
    r8 = v6271;

    // 0x1416a2004: or r8, r14
    r8 = v6278;

    // 0x1416a2007: mov rax, r9
    rax = v6018;

    // 0x1416a200a: or r8, r9
    r8 = v6285;

    // 0x1416a200d: or r8, r15
    r8 = v6294;

    // 0x1416a2014: imul rdx, r8
    rdx = t130;

    // 0x1416a2018: add rdx, rsi
    rdx = t131;

    // 0x1416a2026: mov rdx, qword ptr [rbp - 8]
    rdx = v4383;

    // 0x1416a202a: sub rdx, r9
    rdx = v6344;

    // 0x1416a2031: or r12, rcx
    r12 = v6269;

    // 0x1416a2034: or r12, rax
    r12 = v6292;

    // 0x1416a203b: mov r10, r12
    r10 = v6372;

    // 0x1416a203e: or r10, r11
    r10 = v6265;

    // 0x1416a2041: imul r10, rdx
    r10 = t132;

    // 0x1416a2045: add r9, r10
    r9 = v6399;

    // 0x1416a2048: mov r15, qword ptr [rbp - 0x50]
    r15 = v4011;

    // 0x1416a204c: mov eax, r15d
    rax = t133;

    // 0x1416a204f: and eax, 0xf995a2e
    rax = t134;

    // 0x1416a2054: add eax, eax
    rax = t135;

    // 0x1416a205b: lea edx, [r15 + rcx]
    rdx = t136;

    // 0x1416a2064: and edx, esi
    rdx = t137;

    // 0x1416a2066: neg eax
    rax = t138;

    // 0x1416a2068: lea r8d, [r15 + rax]
    r8 = t139;

    // 0x1416a206c: add r8d, 0x2f995a2e
    r8 = t140;

    // 0x1416a2073: and r8d, esi
    r8 = t141;

    // 0x1416a207c: mov r11, r15
    r11 = v6411;

    // 0x1416a207f: shr r11, 0x1e
    r11 = t142;

    // 0x1416a2083: mov rsi, r15
    rsi = v6411;

    // 0x1416a2086: shr rsi, 0x1d
    rsi = t143;

    // 0x1416a208a: and esi, 0x27178fa3
    rsi = t144;

    // 0x1416a2094: setb al
    rax = t145;

    // 0x1416a209d: seta r12b
    r12 = t146;

    // 0x1416a20a1: add r11d, eax
    r11 = t147;

    // 0x1416a20a9: lea r14d, [r11 + rbx]
    r14 = t148;

    // 0x1416a20ad: mov ecx, r14d
    rcx = t148;

    // 0x1416a20b0: sub r14d, esi
    r14 = t149;

    // 0x1416a20b3: sub r14d, r12d
    r14 = t150;

    // 0x1416a20b6: mov edx, r14d
    rdx = t150;

    // 0x1416a20b9: shl r14, 0x1e
    r14 = t151;

    // 0x1416a20bd: or r8, r14
    r8 = t152;

    // 0x1416a20c0: and ecx, r13d
    rcx = t153;

    // 0x1416a20c3: and edx, r13d
    rdx = t154;

    // 0x1416a20c6: mov r14, r15
    r14 = v6411;

    // 0x1416a20c9: shr r14, 0x3c
    r14 = t155;

    // 0x1416a20cd: mov r13, r15
    r13 = v6411;

    // 0x1416a20d0: shr r13, 0x3b
    r13 = t156;

    // 0x1416a20d4: and r13b, 9
    r13 = t157;

    // 0x1416a20df: sete r11b
    r11 = t158;

    // 0x1416a20e3: and al, r11b
    rax = t159;

    // 0x1416a20e8: setb bl
    rbx = t160;

    // 0x1416a20eb: or bl, al
    rbx = t161;

    // 0x1416a20ed: add esi, r12d
    rsi = t162;

    // 0x1416a20f0: neg esi
    rsi = t163;

    // 0x1416a20f8: sete al
    rax = t164;

    // 0x1416a20fb: and r12b, al
    r12 = t165;

    // 0x1416a2100: seta al
    rax = t166;

    // 0x1416a2103: or al, r12b
    rax = t167;

    // 0x1416a2106: add al, r13b
    rax = t168;

    // 0x1416a2109: add bl, r14b
    rbx = t169;

    // 0x1416a210c: sub bl, al
    rbx = t170;

    // 0x1416a210e: add bl, 4
    rbx = t171;

    // 0x1416a2111: movzx eax, bl
    rax = t172;

    // 0x1416a2114: shl rax, 0x3c
    rax = t173;

    // 0x1416a2122: and r8, rcx
    r8 = t174;

    // 0x1416a2125: or r8, rax
    r8 = t175;

    // 0x1416a2128: mov rdx, qword ptr [rbp - 8]
    rdx = v6346;

    // 0x1416a212c: sub rdx, r10
    rdx = t176;

    // 0x1416a2139: imul rax, r8
    rax = t177;

    // 0x1416a213d: sub rax, r9
    rax = t178;

    // 0x1416a2145: sub r8, r9
    r8 = t179;

    // 0x1416a2148: lea rcx, [r9 + rax]
    rcx = v6403;

    // 0x1416a214c: sub rdx, rax
    rdx = v6775;

    // 0x1416a214f: sub r8, rax
    r8 = v6801;

    // 0x1416a2152: mov rax, rdx
    rax = v6811;

    // 0x1416a2155: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5258;

    // 0x1416a215d: add rcx, rax
    rcx = v6809;

    // 0x1416a2160: sub r8, rax
    r8 = v6819;

    // 0x1416a216b: add r8, rcx
    r8 = v6835;

    // 0x1416a2178: imul rax, rdi
    rax = t180;

    // 0x1416a2186: imul r9, rdi
    r9 = t181;

    // 0x1416a218a: add r9, r15
    r9 = t182;

    // 0x1416a218d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2816;

    // 0x1416a2199: or rcx, qword ptr [rbp - 0x108]
    rcx = v2844;

    // 0x1416a21a0: or rcx, qword ptr [rbp - 0x30]
    rcx = v6896;

    // 0x1416a21a4: or rcx, qword ptr [rbp - 0x20]
    rcx = v6903;

    // 0x1416a21a8: or rcx, qword ptr [rbp - 0x58]
    rcx = v6910;

    // 0x1416a21ac: or rcx, rdx
    rcx = v6917;

    // 0x1416a21b3: imul r9, rcx
    r9 = v6875;

    // 0x1416a21b7: add r9, rax
    r9 = t183;

    // 0x1416a21ba: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4482;

    // 0x1416a21c0: mov r11, qword ptr [rbp - 0x90]
    r11 = v4435;

    // 0x1416a21c7: or eax, r11d
    rax = t184;

    // 0x1416a21ca: lea edi, [rcx + r11]
    rdi = t185;

    // 0x1416a21ce: mov r14, rcx
    r14 = v6954;

    // 0x1416a21d1: mov ecx, edi
    rcx = t185;

    // 0x1416a21d5: mov edx, r11d
    rdx = t186;

    // 0x1416a21dd: and edx, eax
    rdx = t187;

    // 0x1416a21df: and ecx, eax
    rcx = t188;

    // 0x1416a21e3: mov r10, r11
    r10 = v6958;

    // 0x1416a21e6: mov r15, r11
    r15 = v6958;

    // 0x1416a21e9: shr r10, 0x1e
    r10 = t189;

    // 0x1416a21ed: mov esi, r10d
    rsi = t190;

    // 0x1416a21f0: and esi, eax
    rsi = t191;

    // 0x1416a21f7: mov rax, r14
    rax = v6971;

    // 0x1416a21fa: mov r13, r14
    r13 = v6971;

    // 0x1416a2201: lea r12d, [rax + r10]
    r12 = t192;

    // 0x1416a2205: or r10d, eax
    r10 = t193;

    // 0x1416a2216: seta r14b
    r14 = t194;

    // 0x1416a221a: add r12d, r11d
    r12 = t192;

    // 0x1416a221d: mov edx, r12d
    rdx = t192;

    // 0x1416a2220: and edx, ebx
    rdx = t195;

    // 0x1416a2225: sub r12d, r14d
    r12 = t196;

    // 0x1416a2228: and ebx, r12d
    rbx = t197;

    // 0x1416a222b: shl r12, 0x1e
    r12 = t198;

    // 0x1416a222f: or rdi, r12
    rdi = v7134;

    // 0x1416a2232: mov rcx, r15
    rcx = v7013;

    // 0x1416a2235: shr rcx, 0x3c
    rcx = t199;

    // 0x1416a2244: or r12b, cl
    r12 = t200;

    // 0x1416a2257: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3805;

    // 0x1416a225e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3884;

    // 0x1416a227e: mov r15, qword ptr [rbp - 0x98]
    r15 = v2999;

    // 0x1416a2285: mov rax, qword ptr [rbp - 0x28]
    rax = v5758;

    // 0x1416a228c: mov rax, qword ptr [rbp - 0x60]
    rax = v6216;

    // 0x1416a2294: mov rax, qword ptr [rbp - 0x38]
    rax = v6323;

    // 0x1416a22a7: seta al
    rax = t201;

    // 0x1416a22aa: add r10d, r14d
    r10 = t202;

    // 0x1416a22ad: neg r10d
    r10 = t203;

    // 0x1416a22b7: sete dl
    rdx = t204;

    // 0x1416a22ba: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7157;

    // 0x1416a22be: add sil, cl
    rsi = t200;

    // 0x1416a22c1: add sil, r11b
    rsi = t200;

    // 0x1416a22c4: and r14b, dl
    r14 = t205;

    // 0x1416a22c7: or r14b, al
    r14 = t206;

    // 0x1416a22ca: add r14b, r12b
    r14 = t207;

    // 0x1416a22cd: sub sil, r14b
    rsi = t208;

    // 0x1416a22da: and rdi, rax
    rdi = t209;

    // 0x1416a22dd: movzx eax, sil
    rax = t210;

    // 0x1416a22e1: shl rax, 0x3c
    rax = t211;

    // 0x1416a22e5: or rdi, rax
    rdi = t212;

    // 0x1416a22e8: mov rax, qword ptr [rbp - 0xe0]
    rax = v4409;

    // 0x1416a22ef: sub rax, rdi
    rax = t213;

    // 0x1416a22f2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6301;

    // 0x1416a22f6: imul rax, rbx
    rax = t214;

    // 0x1416a22fa: add rax, rdi
    rax = t215;

    // 0x1416a230e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4422;

    // 0x1416a2319: mov r8, qword ptr [rbp - 0x110]
    r8 = v3058;

    // 0x1416a2330: mov r14, qword ptr [rbp - 0x78]
    r14 = v4275;

    // 0x1416a2334: imul rax, r14
    rax = t216;

    // 0x1416a2338: add r8, rax
    r8 = t217;

    // 0x1416a2345: sub rdi, r8
    rdi = t218;

    // 0x1416a2348: mov r12, qword ptr [rbp - 0x70]
    r12 = v4320;

    // 0x1416a235a: mov r11, qword ptr [rbp - 0x48]
    r11 = v2816;

    // 0x1416a2361: sub rdx, r8
    rdx = t219;

    // 0x1416a2364: mov r10, r8
    r10 = v7488;

    // 0x1416a2367: sub rdx, rdi
    rdx = v7523;

    // 0x1416a2374: add r8, rdx
    r8 = t220;

    // 0x1416a237c: sub rsi, r10
    rsi = t221;

    // 0x1416a237f: sub rsi, rdi
    rsi = v7555;

    // 0x1416a2382: sub rsi, r8
    rsi = v7563;

    // 0x1416a2385: add rsi, rcx
    rsi = t222;

    // 0x1416a2395: sub r9, r10
    r9 = t223;

    // 0x1416a2398: mov rdx, rsi
    rdx = v7579;

    // 0x1416a239b: mov r13, qword ptr [rbp - 0x30]
    r13 = v4654;

    // 0x1416a23a3: sub r9, rdi
    r9 = v7596;

    // 0x1416a23a6: sub r9, r8
    r9 = v7612;

    // 0x1416a23a9: sub r9, rdx
    r9 = v7620;

    // 0x1416a23b6: add rcx, r9
    rcx = t224;

    // 0x1416a23b9: add rax, qword ptr [rbp - 0xb0]
    rax = t225;

    // 0x1416a23c0: add rax, rdi
    rax = v7646;

    // 0x1416a23c3: add rax, r8
    rax = v7654;

    // 0x1416a23c6: sub rsi, rdx
    rsi = v7579;

    // 0x1416a23c9: add rax, rdx
    rax = v7662;

    // 0x1416a23cc: mov rdx, rcx
    rdx = v7638;

    // 0x1416a23cf: mov r9, qword ptr [rbp - 0x10]
    r9 = v4715;

    // 0x1416a23d7: sub rsi, rdx
    rsi = v7670;

    // 0x1416a23da: sub rcx, rdx
    rcx = v7638;

    // 0x1416a23dd: add rax, rdx
    rax = v7678;

    // 0x1416a23e0: mov r10, qword ptr [rbp - 0x80]
    r10 = v5258;

    // 0x1416a23e8: sub rcx, rsi
    rcx = v7702;

    // 0x1416a23eb: add rax, rsi
    rax = v7710;

    // 0x1416a23ee: mov r11, qword ptr [rbp - 0x88]
    r11 = v5643;

    // 0x1416a23f9: add rax, rcx
    rax = v7732;

    // 0x1416a2403: imul rbx, qword ptr [rbp - 0x118]
    rbx = t226;

    // 0x1416a240b: add rbx, qword ptr [rbp - 0xb8]
    rbx = t227;

    // 0x1416a2423: add rax, qword ptr [rbp - 0x90]
    rax = t228;

    // 0x1416a242a: imul rax, qword ptr [rbp - 8]
    rax = v7790;

    // 0x1416a2439: add rcx, rax
    rcx = t229;

    // 0x1416a244d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4448;

    // 0x1416a2454: imul rax, rcx
    rax = t230;

    // 0x1416a2458: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4497;

    // 0x1416a245f: sub rax, rsi
    rax = v7827;

    // 0x1416a2462: imul rax, r14
    rax = t231;

    // 0x1416a2466: sub rcx, rsi
    rcx = v7825;

    // 0x1416a2469: sub rcx, rax
    rcx = t232;

    // 0x1416a246c: mov r8, qword ptr [rbp - 0x40]
    r8 = v6372;

    // 0x1416a2474: mov rdx, rcx
    rdx = v7853;

    // 0x1416a2477: add rax, r8
    rax = v7841;

    // 0x1416a247a: sub rdx, r8
    rdx = v7867;

    // 0x1416a247d: add rsi, rax
    rsi = v7869;

    // 0x1416a2480: neg rax
    rax = t233;

    // 0x1416a2483: mov rcx, rax
    rcx = v7893;

    // 0x1416a248a: add rsi, rcx
    rsi = v7885;

    // 0x1416a248d: sub rdx, rcx
    rdx = v7877;

    // 0x1416a2490: sub rax, rcx
    rax = v7893;

    // 0x1416a2497: add rsi, rdx
    rsi = v7907;

    // 0x1416a249a: sub rax, rdx
    rax = v7923;

    // 0x1416a24a1: add rax, rsi
    rax = v7935;

    // 0x1416a24b5: mov rax, qword ptr [rbp - 0x100]
    rax = v4158;

    // 0x1416a24bc: sub rcx, rax
    rcx = t234;

    // 0x1416a24c3: add rcx, rax
    rcx = v7976;

    // 0x1416a24d0: imul rax, r14
    rax = t235;

    // 0x1416a24d4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2938;

    // 0x1416a24db: add rax, rdx
    rax = t236;

    // 0x1416a24de: sub rdx, rcx
    rdx = t237;

    // 0x1416a24eb: add rsi, rdx
    rsi = t238;

    // 0x1416a24f2: add rsi, rcx
    rsi = v7990;

    // 0x1416a24ff: sub rcx, rsi
    rcx = t239;

    // 0x1416a2506: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5276;

    // 0x1416a250d: sub rdi, rsi
    rdi = t240;

    // 0x1416a2510: sub rdi, rcx
    rdi = v8060;

    // 0x1416a251d: add rdx, rdi
    rdx = t241;

    // 0x1416a2520: add rsi, qword ptr [rbp - 0xa8]
    rsi = t242;

    // 0x1416a2527: add rsi, rcx
    rsi = v8086;

    // 0x1416a2534: add rcx, rsi
    rcx = t243;

    // 0x1416a253b: add rcx, rdx
    rcx = v8104;

    // 0x1416a254f: imul rcx, r14
    rcx = t244;

    // 0x1416a255d: add rdx, rcx
    rdx = t245;

    // 0x1416a2564: sub rcx, rdx
    rcx = v8137;

    // 0x1416a2571: add rsi, rcx
    rsi = t246;

    // 0x1416a2579: sub rcx, rsi
    rcx = v8155;

    // 0x1416a2586: add rdi, rcx
    rdi = t247;

    // 0x1416a258d: sub rcx, rdi
    rcx = v8177;

    // 0x1416a259a: add r8, rcx
    r8 = t248;

    // 0x1416a25a1: sub rcx, r8
    rcx = v8199;

    // 0x1416a25ae: add r9, rcx
    r9 = t249;

    // 0x1416a25b5: sub rcx, r9
    rcx = v8221;

    // 0x1416a25c2: add r10, rcx
    r10 = t250;

    // 0x1416a25c9: add rax, rdx
    rax = v8006;

    // 0x1416a25cc: add rax, rsi
    rax = v8265;

    // 0x1416a25cf: add rax, rdi
    rax = v8273;

    // 0x1416a25d2: add rax, r8
    rax = v8281;

    // 0x1416a25d5: add rax, r9
    rax = v8289;

    // 0x1416a25d8: add rax, r10
    rax = v8297;

    // 0x1416a25db: add rax, qword ptr [rbp - 0x28]
    rax = t251;

    // 0x1416a25e9: add rcx, rax
    rcx = t252;

    // 0x1416a25ec: mov r12, r15
    r12 = v7252;

    // 0x1416a25f6: pop rbp
    rbp = v2057;

    // 0x14047ee1c: mov rsp, r12
    rsp = v8331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7267;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7280;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6855;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6946;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7435;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7746;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7769;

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
    rbx = v7804;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7955;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8365;

    // 0x14014ff7b: mov rax, rcx
    rax = v8359;

    // 0x14014ff88: mov r10, rsi
    r10 = v8493;

    // 0x14014ff8b: imul r10, r8
    r10 = t253;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8501;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t254;

    // 0x14014ff96: mov rcx, r10
    rcx = v8501;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t255;

    // 0x14014ff9d: shr rbx, cl
    rbx = t256;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8415;

    // 0x14014ffa3: xor rbx, r10
    rbx = t257;

    // 0x14014ffa6: imul rbx, r8
    rbx = t258;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t259;

    // 0x14014ffad: shl rax, 0x30
    rax = t260;

    // 0x14014ffb1: or rax, r9
    rax = t261;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t262;

    // 0x14014ffc9: neg rcx
    rcx = t263;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t264;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t265;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t266;

    // 0x14014fff8: imul rdx, rbx
    rdx = t267;

    // 0x140150003: sub r9, rdx
    r9 = t268;

    // 0x140150006: mov rdx, rax
    rdx = v8557;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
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
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x1404184ab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14112e302: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14112e306: mov dword ptr [r12 + 0x198], 0x9ad4eb9
    *(uint32_t*)0x7fff001fefd8 = 0x9ad4eb9;

    // 0x14112e31c: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x14112e331: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2751;

    // 0x1416a14f6: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416a1532: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x99fb0653d143536f;

    // 0x1416a1539: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2844;

    // 0x1416a154c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x99fb0653d1435370;

    // 0x1416a1580: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2910;

    // 0x1416a15b7: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2980;

    // 0x1416a15df: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x1416a15e7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3041;

    // 0x1416a15f8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x57;
    *(uint8_t*)0x7fff001fed26 = 0x67;
    *(uint8_t*)0x7fff001fed25 = 0xc7;
    *(uint8_t*)0x7fff001fed24 = 0x19;
    *(uint8_t*)0x7fff001fed23 = 0x2c;
    *(uint8_t*)0x7fff001fed22 = 0x1d;
    *(uint8_t*)0x7fff001fed21 = 0xdf;
    *(uint64_t*)0x7fff001fed20 = v3058;

    // 0x1416a160c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x4;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3078;

    // 0x1416a161d: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2999;

    // 0x1416a1624: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t353;
    *(uint8_t*)0x7fff001fed1e = t354;
    *(uint8_t*)0x7fff001fed1d = t355;
    *(uint8_t*)0x7fff001fed1c = t356;
    *(uint8_t*)0x7fff001fed1b = t357;
    *(uint8_t*)0x7fff001fed1a = t358;
    *(uint8_t*)0x7fff001fed19 = t359;
    *(uint64_t*)0x7fff001fed18 = v3105;

    // 0x1416a163b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x366e244f8d607168;

    // 0x1416a1645: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3156;

    // 0x1416a1659: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3180;

    // 0x1416a165d: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2812;

    // 0x1416a1661: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2938;

    // 0x1416a1695: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x15;
    *(uint8_t*)0x7fff001fedee = 0x6;
    *(uint8_t*)0x7fff001feded = 0x93;
    *(uint8_t*)0x7fff001fedec = 0xa1;
    *(uint8_t*)0x7fff001fedeb = 0xe9;
    *(uint8_t*)0x7fff001fedea = 0x3a;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v2816;

    // 0x1416a16b6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3323;

    // 0x1416a16dd: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xd4eb8;

    // 0x1416a1753: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa61cf5a5d6bbfc6b;

    // 0x1416a175a: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3534;

    // 0x1416a17a1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3616;

    // 0x1416a1836: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xd4;
    *(uint8_t*)0x7fff001fed3e = 0x2c;
    *(uint8_t*)0x7fff001fed3d = 0xb0;
    *(uint8_t*)0x7fff001fed3c = 0xd0;
    *(uint8_t*)0x7fff001fed3b = 0x2c;
    *(uint8_t*)0x7fff001fed3a = 0xe;
    *(uint8_t*)0x7fff001fed39 = 0x54;
    *(uint64_t*)0x7fff001fed38 = v3805;

    // 0x1416a1886: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v3884;

    // 0x1416a1935: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t360;
    *(uint8_t*)0x7fff001fede6 = t361;
    *(uint8_t*)0x7fff001fede5 = t362;
    *(uint8_t*)0x7fff001fede4 = t363;
    *(uint8_t*)0x7fff001fede3 = t364;
    *(uint8_t*)0x7fff001fede2 = t365;
    *(uint8_t*)0x7fff001fede1 = t366;
    *(uint64_t*)0x7fff001fede0 = v4011;

    // 0x1416a1978: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t367;
    *(uint8_t*)0x7fff001fed36 = t368;
    *(uint8_t*)0x7fff001fed35 = t369;
    *(uint8_t*)0x7fff001fed34 = t370;
    *(uint8_t*)0x7fff001fed33 = t371;
    *(uint8_t*)0x7fff001fed32 = t372;
    *(uint8_t*)0x7fff001fed31 = t373;
    *(uint64_t*)0x7fff001fed30 = v4158;

    // 0x1416a19cd: cmp r15, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x1416a19d8: and ecx, eax
    *(bytes<0>*)<sym> = t375;

    // 0x1416a19da: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t376;
    *(uint8_t*)0x7fff001fedbe = t377;
    *(uint8_t*)0x7fff001fedbd = t378;
    *(uint8_t*)0x7fff001fedbc = t379;
    *(uint8_t*)0x7fff001fedbb = t380;
    *(uint8_t*)0x7fff001fedba = t381;
    *(uint8_t*)0x7fff001fedb9 = t382;
    *(uint64_t*)0x7fff001fedb8 = v4275;

    // 0x1416a19ff: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4320;

    // 0x1416a1a0f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x3c;
    *(uint8_t*)0x7fff001fed8e = 0xe7;
    *(uint8_t*)0x7fff001fed8d = 0x30;
    *(uint8_t*)0x7fff001fed8c = 0xe5;
    *(uint8_t*)0x7fff001fed8b = 0xf6;
    *(uint8_t*)0x7fff001fed8a = 0xa9;
    *(uint8_t*)0x7fff001fed89 = 0x4c;
    *(uint64_t*)0x7fff001fed88 = v4344;

    // 0x1416a1a1a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t383;
    *(uint8_t*)0x7fff001fedd6 = t384;
    *(uint8_t*)0x7fff001fedd5 = t385;
    *(uint8_t*)0x7fff001fedd4 = t386;
    *(uint8_t*)0x7fff001fedd3 = t387;
    *(uint8_t*)0x7fff001fedd2 = t388;
    *(uint8_t*)0x7fff001fedd1 = t389;
    *(uint64_t*)0x7fff001fedd0 = v4357;

    // 0x1416a1a22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t390;
    *(uint8_t*)0x7fff001fedfe = t391;
    *(uint8_t*)0x7fff001fedfd = t392;
    *(uint8_t*)0x7fff001fedfc = t393;
    *(uint8_t*)0x7fff001fedfb = t394;
    *(uint8_t*)0x7fff001fedfa = t395;
    *(uint8_t*)0x7fff001fedf9 = t396;
    *(uint64_t*)0x7fff001fedf8 = v4370;

    // 0x1416a1a2a: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4383;

    // 0x1416a1a32: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t397;
    *(uint8_t*)0x7fff001fed6e = t398;
    *(uint8_t*)0x7fff001fed6d = t399;
    *(uint8_t*)0x7fff001fed6c = t400;
    *(uint8_t*)0x7fff001fed6b = t401;
    *(uint8_t*)0x7fff001fed6a = t402;
    *(uint8_t*)0x7fff001fed69 = t403;
    *(uint64_t*)0x7fff001fed68 = v4396;

    // 0x1416a1a40: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t404;
    *(uint8_t*)0x7fff001fed56 = t405;
    *(uint8_t*)0x7fff001fed55 = t406;
    *(uint8_t*)0x7fff001fed54 = t407;
    *(uint8_t*)0x7fff001fed53 = t408;
    *(uint8_t*)0x7fff001fed52 = t409;
    *(uint8_t*)0x7fff001fed51 = t410;
    *(uint64_t*)0x7fff001fed50 = v4409;

    // 0x1416a1a4e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4422;

    // 0x1416a1a5c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t411;
    *(uint8_t*)0x7fff001feda6 = t412;
    *(uint8_t*)0x7fff001feda5 = t413;
    *(uint8_t*)0x7fff001feda4 = t414;
    *(uint8_t*)0x7fff001feda3 = t415;
    *(uint8_t*)0x7fff001feda2 = t416;
    *(uint8_t*)0x7fff001feda1 = t417;
    *(uint64_t*)0x7fff001feda0 = v4435;

    // 0x1416a1a6a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t418;
    *(uint8_t*)0x7fff001fed46 = t419;
    *(uint8_t*)0x7fff001fed45 = t420;
    *(uint8_t*)0x7fff001fed44 = t421;
    *(uint8_t*)0x7fff001fed43 = t422;
    *(uint8_t*)0x7fff001fed42 = t423;
    *(uint8_t*)0x7fff001fed41 = t424;
    *(uint64_t*)0x7fff001fed40 = v4448;

    // 0x1416a1a83: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x4;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v4463;

    // 0x1416a1a99: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4482;

    // 0x1416a1abe: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4514;

    // 0x1416a1b2b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4654;

    // 0x1416a1b40: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4677;

    // 0x1416a1b62: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4715;

    // 0x1416a1b84: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4497;

    // 0x1416a1b9e: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a1bc1: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a1bc7: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a1cd9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc227021df9c5f65b;

    // 0x1416a1d15: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x96;
    *(uint8_t*)0x7fff001fed66 = 0x63;
    *(uint8_t*)0x7fff001fed65 = 0x94;
    *(uint8_t*)0x7fff001fed64 = 0x72;
    *(uint8_t*)0x7fff001fed63 = 0x2d;
    *(uint8_t*)0x7fff001fed62 = 0xf2;
    *(uint8_t*)0x7fff001fed61 = 0xcc;
    *(uint64_t*)0x7fff001fed60 = v5276;

    // 0x1416a1e9a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t425;
    *(uint8_t*)0x7fff001fee0e = t426;
    *(uint8_t*)0x7fff001fee0d = t427;
    *(uint8_t*)0x7fff001fee0c = t428;
    *(uint8_t*)0x7fff001fee0b = t429;
    *(uint8_t*)0x7fff001fee0a = t430;
    *(uint8_t*)0x7fff001fee09 = t431;
    *(uint64_t*)0x7fff001fee08 = v5758;

    // 0x1416a1f14: and r10d, 0x267178
    *(bytes<0>*)<sym> = t432;

    // 0x1416a1f1d: cmp rdx, r8
    *(bytes<0>*)<sym> = t433;

    // 0x1416a1f23: or ebx, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x1416a1f26: cmp r8, rsi
    *(bytes<0>*)<sym> = t435;

    // 0x1416a1f29: adc edi, 0
    *(bytes<0>*)<sym> = t436;

    // 0x1416a1f2c: sub edi, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x1416a1f2e: add edi, 0x1338bc
    *(bytes<0>*)<sym> = t438;

    // 0x1416a1fb1: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5258;

    // 0x1416a1fcc: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5643;

    // 0x1416a1fda: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t439;
    *(uint8_t*)0x7fff001fedd6 = t440;
    *(uint8_t*)0x7fff001fedd5 = t441;
    *(uint8_t*)0x7fff001fedd4 = t442;
    *(uint8_t*)0x7fff001fedd3 = t443;
    *(uint8_t*)0x7fff001fedd2 = t444;
    *(uint8_t*)0x7fff001fedd1 = t445;
    *(uint64_t*)0x7fff001fedd0 = v6216;

    // 0x1416a1fef: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6247;

    // 0x1416a2010: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t446;
    *(uint8_t*)0x7fff001fedce = t447;
    *(uint8_t*)0x7fff001fedcd = t448;
    *(uint8_t*)0x7fff001fedcc = t449;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v6301;

    // 0x1416a201b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t450;
    *(uint8_t*)0x7fff001fedfe = t451;
    *(uint8_t*)0x7fff001fedfd = t452;
    *(uint8_t*)0x7fff001fedfc = t453;
    *(uint8_t*)0x7fff001fedfb = t454;
    *(uint8_t*)0x7fff001fedfa = t455;
    *(uint8_t*)0x7fff001fedf9 = t456;
    *(uint64_t*)0x7fff001fedf8 = v6323;

    // 0x1416a202d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6346;

    // 0x1416a2037: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6372;

    // 0x1416a204c: mov eax, r15d
    *(bytes<0>*)<sym> = t457;

    // 0x1416a204f: and eax, 0xf995a2e
    *(bytes<0>*)<sym> = t458;

    // 0x1416a2054: add eax, eax
    *(bytes<0>*)<sym> = t459;

    // 0x1416a205b: lea edx, [r15 + rcx]
    *(bytes<0>*)<sym> = t460;

    // 0x1416a2064: and edx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x1416a2066: neg eax
    *(bytes<0>*)<sym> = t462;

    // 0x1416a2068: lea r8d, [r15 + rax]
    *(bytes<0>*)<sym> = t463;

    // 0x1416a206c: add r8d, 0x2f995a2e
    *(bytes<0>*)<sym> = t464;

    // 0x1416a2073: and r8d, esi
    *(bytes<0>*)<sym> = t465;

    // 0x1416a208a: and esi, 0x27178fa3
    *(bytes<0>*)<sym> = t466;

    // 0x1416a2092: cmp edx, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x1416a209a: cmp r8d, edx
    *(bytes<0>*)<sym> = t468;

    // 0x1416a20a1: add r11d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x1416a20a9: lea r14d, [r11 + rbx]
    *(bytes<0>*)<sym> = t470;

    // 0x1416a20b0: sub r14d, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1416a20b3: sub r14d, r12d
    *(bytes<0>*)<sym> = t472;

    // 0x1416a20c0: and ecx, r13d
    *(bytes<0>*)<sym> = t473;

    // 0x1416a20c3: and edx, r13d
    *(bytes<0>*)<sym> = t474;

    // 0x1416a20d8: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t475;

    // 0x1416a20e6: cmp ecx, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x1416a20ed: add esi, r12d
    *(bytes<0>*)<sym> = t477;

    // 0x1416a20f0: neg esi
    *(bytes<0>*)<sym> = t478;

    // 0x1416a20f2: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t479;

    // 0x1416a20fe: cmp edx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x1416a2111: movzx eax, bl
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x1416a21af: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6924;

    // 0x1416a21c7: or eax, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x1416a21ca: lea edi, [rcx + r11]
    *(bytes<0>*)<sym> = t483;

    // 0x1416a21d5: mov edx, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x1416a21dd: and edx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1416a21df: and ecx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1416a21ed: mov esi, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x1416a21f0: and esi, eax
    *(bytes<0>*)<sym> = t487;

    // 0x1416a2201: lea r12d, [rax + r10]
    *(bytes<0>*)<sym> = t486;

    // 0x1416a2205: or r10d, eax
    *(bytes<0>*)<sym> = t486;

    // 0x1416a220b: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a2214: cmp edi, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x1416a2220: and edx, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x1416a2225: sub r12d, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x1416a2228: and ebx, r12d
    *(bytes<0>*)<sym> = t491;

    // 0x1416a223d: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7157;

    // 0x1416a2247: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a2265: mov qword ptr [r13 + r15], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7200;

    // 0x1416a226d: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a227c: cmp ebx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1416a2289: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t493;
    *(uint8_t*)0x7fff001fee46 = t494;
    *(uint8_t*)0x7fff001fee45 = t495;
    *(uint8_t*)0x7fff001fee44 = t496;
    *(uint8_t*)0x7fff001fee43 = t497;
    *(uint8_t*)0x7fff001fee42 = t498;
    *(uint8_t*)0x7fff001fee41 = t499;
    *(uint64_t*)0x7fff001fee40 = v7254;

    // 0x1416a2290: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v7267;

    // 0x1416a2298: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t507;
    *(uint8_t*)0x7fff001fee76 = t508;
    *(uint8_t*)0x7fff001fee75 = t509;
    *(uint8_t*)0x7fff001fee74 = t510;
    *(uint8_t*)0x7fff001fee73 = t511;
    *(uint8_t*)0x7fff001fee72 = t512;
    *(uint8_t*)0x7fff001fee71 = t513;
    *(uint64_t*)0x7fff001fee70 = v7280;

    // 0x1416a229c: mov qword ptr [r15 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t514;
    *(uint8_t*)0x7fff001fee8e = t515;
    *(uint8_t*)0x7fff001fee8d = t516;
    *(uint8_t*)0x7fff001fee8c = t517;
    *(uint8_t*)0x7fff001fee8b = t518;
    *(uint8_t*)0x7fff001fee8a = t519;
    *(uint8_t*)0x7fff001fee89 = t520;
    *(uint64_t*)0x7fff001fee88 = v6855;

    // 0x1416a22a0: mov qword ptr [r15 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t521;
    *(uint8_t*)0x7fff001feece = t522;
    *(uint8_t*)0x7fff001feecd = t523;
    *(uint8_t*)0x7fff001feecc = t524;
    *(uint8_t*)0x7fff001feecb = t525;
    *(uint8_t*)0x7fff001feeca = t526;
    *(uint8_t*)0x7fff001feec9 = t527;
    *(uint64_t*)0x7fff001feec8 = v6946;

    // 0x1416a22aa: add r10d, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x1416a22ad: neg r10d
    *(bytes<0>*)<sym> = t529;

    // 0x1416a22b0: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t530;

    // 0x1416a22dd: movzx eax, sil
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x1416a22fd: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v7435;

    // 0x1416a23fc: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t540;
    *(uint8_t*)0x7fff001fef36 = t541;
    *(uint8_t*)0x7fff001fef35 = t542;
    *(uint8_t*)0x7fff001fef34 = t543;
    *(uint8_t*)0x7fff001fef33 = t544;
    *(uint8_t*)0x7fff001fef32 = t545;
    *(uint8_t*)0x7fff001fef31 = t546;
    *(uint64_t*)0x7fff001fef30 = v7746;

    // 0x1416a2412: mov qword ptr [r15 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t547;
    *(uint8_t*)0x7fff001fef46 = t548;
    *(uint8_t*)0x7fff001fef45 = t549;
    *(uint8_t*)0x7fff001fef44 = t550;
    *(uint8_t*)0x7fff001fef43 = t551;
    *(uint8_t*)0x7fff001fef42 = t552;
    *(uint8_t*)0x7fff001fef41 = t553;
    *(uint64_t*)0x7fff001fef40 = v7769;

    // 0x1416a243c: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t554;
    *(uint8_t*)0x7fff001fef96 = t555;
    *(uint8_t*)0x7fff001fef95 = t556;
    *(uint8_t*)0x7fff001fef94 = t557;
    *(uint8_t*)0x7fff001fef93 = t558;
    *(uint8_t*)0x7fff001fef92 = t559;
    *(uint8_t*)0x7fff001fef91 = t560;
    *(uint64_t*)0x7fff001fef90 = v7804;

    // 0x1416a24a4: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t561;
    *(uint8_t*)0x7fff001fefb6 = t562;
    *(uint8_t*)0x7fff001fefb5 = t563;
    *(uint8_t*)0x7fff001fefb4 = t564;
    *(uint8_t*)0x7fff001fefb3 = t565;
    *(uint8_t*)0x7fff001fefb2 = t566;
    *(uint8_t*)0x7fff001fefb1 = t567;
    *(uint64_t*)0x7fff001fefb0 = v7955;

    // 0x1416a253e: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t568;
    *(uint8_t*)0x7fff001fefde = t569;
    *(uint8_t*)0x7fff001fefdd = t570;
    *(uint8_t*)0x7fff001fefdb = t571;
    *(uint8_t*)0x7fff001fefda = t572;
    *(uint8_t*)0x7fff001fefd9 = t573;
    *(uint64_t*)0x7fff001fefd8 = v8116;

    // 0x14047ee1f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x14047ee24;

    // 0x14047ee2c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x14047ee30;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t574;
    *(uint8_t*)0x7fff001feff6 = t575;
    *(uint8_t*)0x7fff001feff5 = t576;
    *(uint8_t*)0x7fff001feff4 = t577;
    *(uint8_t*)0x7fff001feff3 = t578;
    *(uint8_t*)0x7fff001feff2 = t579;
    *(uint8_t*)0x7fff001feff1 = t580;
    *(uint64_t*)0x7fff001feff0 = v8371;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t581;
    *(uint8_t*)0x7fff001fefee = t582;
    *(uint8_t*)0x7fff001fefed = t583;
    *(uint8_t*)0x7fff001fefec = t584;
    *(uint8_t*)0x7fff001fefeb = t585;
    *(uint8_t*)0x7fff001fefea = t586;
    *(uint8_t*)0x7fff001fefe9 = t587;
    *(uint64_t*)0x7fff001fefe8 = v8379;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t588;
    *(uint8_t*)0x7fff001fefe6 = t589;
    *(uint8_t*)0x7fff001fefe5 = t590;
    *(uint8_t*)0x7fff001fefe3 = t591;
    *(uint8_t*)0x7fff001fefe2 = t592;
    *(uint8_t*)0x7fff001fefe1 = t593;
    *(uint64_t*)0x7fff001fefe0 = v8411;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t594;
    *(uint8_t*)0x7fff001fefde = t595;
    *(uint8_t*)0x7fff001fefdd = t596;
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint64_t*)0x7fff001fefd8 = v8409;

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
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;
```
