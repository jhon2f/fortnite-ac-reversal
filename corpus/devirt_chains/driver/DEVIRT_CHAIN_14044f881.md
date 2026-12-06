# Devirtualized pseudocode — chain driver_14044f881

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044f881` |
| seed | `0x75d8f920365e343e` |
| insns_emulated | `3636` |
| expected_insns | `931` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 917 |
| raw mem_writes | 6337 |
| stmts after lifting | 2126 |
| constant-only writes before fold | 1067 |
| constant-only writes after fold  | 1067 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 536 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a70
```

## CSE common sub-expressions

```
    t1 = (v3020 + v3063)
    t2 = (v3022 + v3063)
    t3 = (v3024 + v3063)
    t4 = (v3026 + v3063)
    t5 = (v4515 ^ v4511)
    t6 = (v4517 * v4511)
    t7 = (v4528 >> 0x3c)
    t8 = (v4537 >> 0x20)
    t9 = (v4539 >> (zext<64>(extract<7:0>(v4530)) & 0x3f))
   t10 = (v4546 ^ v4524)
   t11 = (v4559 * v4511)
   t12 = (v4572 ^ v4570)
   t13 = (v4574 * v4570)
   t14 = (v4585 >> 0x3c)
   t15 = (v4594 >> 0x20)
   t16 = (v4596 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
   t17 = (v4603 ^ v4581)
   t18 = (v4610 * v4570)
   t19 = (v4566 ^ v4617)
   t20 = (v4630 ^ v4628)
   t21 = (v4632 * v4628)
   t22 = (v4643 >> 0x3c)
   t23 = (v4652 >> 0x20)
   t24 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t25 = (v4668 + v4621)
   t26 = (v4661 ^ v4639)
   t27 = (v4678 * v4628)
   t28 = (v4685 ^ v4617)
   t29 = (v4698 ^ v4696)
   t30 = (v4700 * v4696)
   t31 = (v4711 >> 0x3c)
   t32 = (v4720 >> 0x20)
   t33 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t34 = (v4736 ^ v4689)
   t35 = (v4729 ^ v4707)
   t36 = (v4745 * v4696)
   t37 = (v4752 ^ v4617)
   t38 = (v4763 ^ v4756)
   t39 = (v4765 | v4738)
   t40 = concat(0x0, ((v4801 == 1) ? 0x1 : 0x0))
   t41 = (v4807 ^ v4805)
   t42 = (v4809 * v4805)
   t43 = (v4820 >> 0x3c)
   t44 = (v4816 >> 0x20)
   t45 = (v4831 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t46 = (v4838 ^ v4822)
   t47 = (v4849 * v4805)
   t48 = (v4856 ^ v4617)
   t49 = concat(0x0, ((v4882 == 1) ? 0x1 : 0x0))
   t50 = (v4892 ^ v4888)
   t51 = (v4894 * v4888)
   t52 = (v4905 >> 0x3c)
   t53 = (v4914 >> 0x20)
   t54 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t55 = zext<?>(v4930)
   t56 = (v4923 ^ v4901)
   t57 = (v4951 * v4888)
   t58 = (v4964 ^ v4962)
   t59 = (v4966 * v4962)
   t60 = (v4977 >> 0x3c)
   t61 = (v4986 >> 0x20)
   t62 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t63 = (v4995 ^ v4973)
   t64 = (v5002 * v4962)
   t65 = (v4958 ^ v5009)
   t66 = (v5020 ^ v5013)
   t67 = (v5031 ^ v5029)
   t68 = (v5033 * v5029)
   t69 = (v5044 >> 0x3c)
   t70 = (v5053 >> 0x20)
   t71 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
   t72 = (v5062 ^ v5040)
   t73 = (v5069 * v5029)
   t74 = (v5076 ^ v5009)
   t75 = (v5089 ^ v5087)
   t76 = (v5091 * v5087)
   t77 = (v5102 >> 0x3c)
   t78 = (v5111 >> 0x20)
   t79 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t80 = (v5127 ^ v5080)
   t81 = (v5129 | v5022)
   t82 = (v5120 ^ v5098)
   t83 = (v5143 * v5087)
   t84 = (v5150 ^ v5009)
   t85 = (v5161 ^ v5154)
   t86 = (v4670 * v4938)
   t87 = (v5207 - v5170)
   t88 = (v5163 | v5136)
   t89 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5232)
   t91 = (v5255 ^ v5253)
   t92 = (v5257 * v5253)
   t93 = (v5268 >> 0x3c)
   t94 = (v5277 >> 0x20)
   t95 = (v5279 >> (zext<64>(extract<7:0>(v5270)) & 0x3f))
   t96 = (v5286 ^ v5264)
   t97 = (v5293 * v5253)
   t98 = (v5300 ^ v5009)
   t99 = (v5217 + v5170)
  t100 = (v5330 - v5322)
  t101 = (v5340 + v5332)
  t102 = (v5342 * v5240)
  t103 = (v5356 ^ v5354)
  t104 = (v5358 * v5354)
  t105 = (v5369 >> 0x3c)
  t106 = (v5378 >> 0x20)
  t107 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
  t108 = (v5350 + v5322)
  t109 = (v5387 ^ v5365)
  t110 = (v5402 * v5354)
  t111 = (v5415 ^ v5413)
  t112 = (v5417 * v5413)
  t113 = (v5428 >> 0x3c)
  t114 = (v5437 >> 0x20)
  t115 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
  t116 = (v5446 ^ v5424)
  t117 = (v5453 * v5413)
  t118 = (v5409 ^ v5460)
  t119 = (v5471 ^ v5464)
  t120 = (v5482 ^ v5480)
  t121 = (v5484 * v5480)
  t122 = (v5495 >> 0x3c)
  t123 = (v5504 >> 0x20)
  t124 = (v5506 >> (zext<64>(extract<7:0>(v5497)) & 0x3f))
  t125 = (v5513 ^ v5491)
  t126 = (v5520 * v5480)
  t127 = (v5527 ^ v5460)
  t128 = (v5540 ^ v5538)
  t129 = (v5542 * v5538)
  t130 = (v5553 >> 0x3c)
  t131 = (v5562 >> 0x20)
  t132 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
  t133 = (v5578 ^ v5531)
  t134 = (v5580 | v5473)
  t135 = (v5571 ^ v5549)
  t136 = (v5594 * v5538)
  t137 = (v5601 ^ v5460)
  t138 = (v5612 ^ v5605)
  t139 = (v5632 - v5394)
  t140 = (v5614 | v5587)
  t141 = concat(0x0, ((v5671 == 1) ? 0x1 : 0x0))
  t142 = (v5679 ^ v5677)
  t143 = (v5681 * v5677)
  t144 = (v5692 >> 0x3c)
  t145 = (v5701 >> 0x20)
  t146 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
  t147 = zext<?>(v5717)
  t148 = (v5710 ^ v5688)
  t149 = (v5738 * v5677)
  t150 = (v5745 ^ v5460)
  t151 = (v5767 - v5394)
  t152 = (v5769 - v5655)
  t153 = (v5827 + v5777)
  t154 = (v5829 * v5725)
  t155 = (v5655 + v5982)
  t156 = (v5997 + v5394)
  t157 = (v6007 - v5999)
  t158 = (v6189 - v5394)
  t159 = (v6196 - v5655)
  t160 = (v6204 - v5982)
  t161 = (v6212 - v6030)
  t162 = (v6228 + v6220)
  t163 = (v5999 + v2792)
  t164 = (v6238 + v6030)
  t165 = (v6254 + v6246)
  t166 = (v6307 - v4890)
  t167 = (v6317 | v5642)
  t168 = zext<?>(v6330)
  t169 = (v6319 | v5718)
  t170 = (v6331 | v6338)
  t171 = (v6345 * v6309)
  t172 = -(v4890)
  t173 = (v6400 - v6363)
  t174 = (v6363 + v4890)
  t175 = (v6424 + v6416)
  t176 = (v6470 | v6328)
  t177 = (v6472 | v6338)
  t178 = (v6486 * v6479)
  t179 = (v6492 - v6488)
  t180 = (v6488 + v6451)
  t181 = (v6506 + v6502)
  t182 = (v6543 + v4890)
  t183 = zext<?>(v6570)
  t184 = zext<?>(v6578)
  t185 = (v6591 * v6479)
  t186 = zext<?>(v6608)
  t187 = zext<?>(v6613)
  t188 = zext<?>(v6621)
  t189 = (v6647 >> 0x1d)
  t190 = zext<?>(v6656)
  t191 = zext<?>(v6659)
  t192 = zext<?>(v6667)
  t193 = zext<?>(v6670)
  t194 = concat(0x0, (((~(v6704) & ~(v6708)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v6722)
  t196 = zext<?>(v6738)
  t197 = zext<?>(v6747)
  t198 = (v6739 << 0x1d)
  t199 = (v6568 >> 0x3a)
  t200 = concat(0x0, extract<7:0>(v6776))
  t201 = concat(extract<63:8>(v6755), 0x0)
  t202 = concat(extract<63:8>(v6880), (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6895)
  t204 = zext<?>(v6904)
  t205 = concat(extract<63:8>(v6905), ((v6918 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, ((((~(v6704) & ~(v6708)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)))
  t207 = concat(0x0, (((((~(v6704) & ~(v6708)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)) | (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, ((((((~(v6704) & ~(v6708)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)) | (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6776)))
  t209 = concat(0x0, (extract<7:0>(v6776) - ((((((~(v6704) & ~(v6708)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)) | (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6776))))
  t210 = (v6762 & v6968)
  t211 = (v6979 - v6977)
  t212 = (v6981 + v6970)
  t213 = zext<?>(v6998)
  t214 = (v6999 << 0x3a)
  t215 = (v6989 + v7001)
  t216 = (v7022 + v7024)
  t217 = (v7026 + v7018)
  t218 = (v7065 * v7067)
  t219 = (v7073 - v7069)
  t220 = (v7085 + v7069)
  t221 = (v7057 - v7089)
  t222 = (v7097 * v6338)
  t223 = -(v7089)
  t224 = (v7089 + v7055)
  t225 = (v7111 - v7055)
  t226 = (v7119 + v7105)
  t227 = (v7121 - v7105)
  t228 = (v7145 + v7129)
  t229 = (v6479 * v3139)
  t230 = (v7172 - v7168)
  t231 = (v7168 + v7024)
  t232 = (v7186 + v7182)
  t233 = (v7213 - v7215)
  t234 = (v7231 - v7215)
  t235 = (v7233 - v7227)
  t236 = (v7251 + v7249)
  t237 = (v7215 + v2792)
  t238 = (v7261 + v7227)
  t239 = (v7277 + v7269)
  t240 = (v7253 * v7287)
  t241 = (v7279 + v7289)
  t242 = (v7312 * v7067)
  t243 = (v7318 * v7067)
  t244 = (v7324 + v7320)
  t245 = (v7320 - v7334)
  t246 = (v7346 + v7338)
  t247 = (v7348 * v5233)
  t248 = (v7338 - v7356)
  t249 = (v7368 + v7360)
  t250 = (v7360 - v7378)
  t251 = (v7390 + v7382)
  t252 = (v7392 * v7287)
  t253 = (v7382 - v7400)
  t254 = (v7412 + v7404)
  t255 = (v7404 - v7422)
  t256 = (v7434 + v7426)
  t257 = (v7314 + v2981)
  t258 = (v7448 + v7334)
  t259 = (v7456 + v7356)
  t260 = (v7464 + v7378)
  t261 = (v7472 + v7400)
  t262 = (v7480 + v7422)
  t263 = (v7504 + v7496)
  t264 = (v7506 + v6843)
  t265 = (v7690 * v7688)
  t266 = (v7696 >> 0x20)
  t267 = (v7705 >> 0x3c)
  t268 = (v7698 >> (zext<64>(extract<7:0>(v7707)) & 0x3f))
  t269 = (v7714 ^ v7692)
  t270 = (v7723 * v7688)
  t271 = (v7730 ^ v7684)
  t272 = (v7686 << 0x30)
  t273 = (v7741 | v7580)
  t274 = (v7755 * v7734)
  t275 = -(v7757)
  t276 = (v7773 * v7734)
  t277 = (v7779 ^ v7684)
  t278 = (v7781 ^ v7775)
  t279 = (v7795 * v7734)
  t280 = (v7801 - v7797)
  t281 = extract<63:56>(v2048)
  t282 = extract<55:48>(v2048)
  t283 = extract<47:40>(v2048)
  t284 = extract<39:32>(v2048)
  t285 = extract<31:24>(v2048)
  t286 = extract<23:16>(v2048)
  t287 = extract<15:8>(v2048)
  t288 = extract<63:56>(v2050)
  t289 = extract<55:48>(v2050)
  t290 = extract<47:40>(v2050)
  t291 = extract<39:32>(v2050)
  t292 = extract<31:24>(v2050)
  t293 = extract<23:16>(v2050)
  t294 = extract<15:8>(v2050)
  t295 = extract<63:56>(v2054)
  t296 = extract<55:48>(v2054)
  t297 = extract<47:40>(v2054)
  t298 = extract<39:32>(v2054)
  t299 = extract<31:24>(v2054)
  t300 = extract<23:16>(v2054)
  t301 = extract<15:8>(v2054)
  t302 = extract<63:56>(v2058)
  t303 = extract<55:48>(v2058)
  t304 = extract<47:40>(v2058)
  t305 = extract<39:32>(v2058)
  t306 = extract<31:24>(v2058)
  t307 = extract<23:16>(v2058)
  t308 = extract<15:8>(v2058)
  t309 = extract<63:56>(v2056)
  t310 = extract<55:48>(v2056)
  t311 = extract<47:40>(v2056)
  t312 = extract<39:32>(v2056)
  t313 = extract<31:24>(v2056)
  t314 = extract<23:16>(v2056)
  t315 = extract<15:8>(v2056)
  t316 = extract<63:56>(v2051)
  t317 = extract<55:48>(v2051)
  t318 = extract<47:40>(v2051)
  t319 = extract<39:32>(v2051)
  t320 = extract<31:24>(v2051)
  t321 = extract<23:16>(v2051)
  t322 = extract<15:8>(v2051)
  t323 = extract<63:56>(v2053)
  t324 = extract<55:48>(v2053)
  t325 = extract<47:40>(v2053)
  t326 = extract<39:32>(v2053)
  t327 = extract<31:24>(v2053)
  t328 = extract<23:16>(v2053)
  t329 = extract<15:8>(v2053)
  t330 = extract<63:56>(v2055)
  t331 = extract<55:48>(v2055)
  t332 = extract<47:40>(v2055)
  t333 = extract<39:32>(v2055)
  t334 = extract<31:24>(v2055)
  t335 = extract<23:16>(v2055)
  t336 = extract<15:8>(v2055)
  t337 = extract<63:56>(v2057)
  t338 = extract<55:48>(v2057)
  t339 = extract<47:40>(v2057)
  t340 = extract<39:32>(v2057)
  t341 = extract<31:24>(v2057)
  t342 = extract<23:16>(v2057)
  t343 = extract<15:8>(v2057)
  t344 = extract<63:56>(v2403)
  t345 = extract<55:48>(v2403)
  t346 = extract<47:40>(v2403)
  t347 = extract<39:32>(v2403)
  t348 = extract<31:24>(v2403)
  t349 = extract<23:16>(v2403)
  t350 = extract<15:8>(v2403)
  t351 = extract<63:56>(v2059)
  t352 = extract<55:48>(v2059)
  t353 = extract<47:40>(v2059)
  t354 = extract<39:32>(v2059)
  t355 = extract<31:24>(v2059)
  t356 = extract<23:16>(v2059)
  t357 = extract<15:8>(v2059)
  t358 = extract<63:56>(v2049)
  t359 = extract<55:48>(v2049)
  t360 = extract<47:40>(v2049)
  t361 = extract<39:32>(v2049)
  t362 = extract<31:24>(v2049)
  t363 = extract<23:16>(v2049)
  t364 = extract<15:8>(v2049)
  t365 = extract<63:56>(v2805)
  t366 = extract<55:48>(v2805)
  t367 = extract<47:40>(v2805)
  t368 = extract<39:32>(v2805)
  t369 = extract<31:24>(v2805)
  t370 = extract<23:16>(v2805)
  t371 = extract<15:8>(v2805)
  t372 = extract<63:56>(v2924)
  t373 = extract<55:48>(v2924)
  t374 = extract<47:40>(v2924)
  t375 = extract<39:32>(v2924)
  t376 = extract<31:24>(v2924)
  t377 = extract<23:16>(v2924)
  t378 = extract<15:8>(v2924)
  t379 = extract<63:56>(v2968)
  t380 = extract<55:48>(v2968)
  t381 = extract<47:40>(v2968)
  t382 = extract<39:32>(v2968)
  t383 = extract<31:24>(v2968)
  t384 = extract<23:16>(v2968)
  t385 = extract<15:8>(v2968)
  t386 = extract<63:56>(v3007)
  t387 = extract<55:48>(v3007)
  t388 = extract<47:40>(v3007)
  t389 = extract<39:32>(v3007)
  t390 = extract<31:24>(v3007)
  t391 = extract<23:16>(v3007)
  t392 = extract<15:8>(v3007)
  t393 = extract<63:56>(v3082)
  t394 = extract<55:48>(v3082)
  t395 = extract<47:40>(v3082)
  t396 = extract<39:32>(v3082)
  t397 = extract<31:24>(v3082)
  t398 = extract<23:16>(v3082)
  t399 = extract<15:8>(v3082)
  t400 = extract<63:56>(v3101)
  t401 = extract<55:48>(v3101)
  t402 = extract<47:40>(v3101)
  t403 = extract<39:32>(v3101)
  t404 = extract<31:24>(v3101)
  t405 = extract<23:16>(v3101)
  t406 = extract<15:8>(v3101)
  t407 = extract<63:56>(v3120)
  t408 = extract<55:48>(v3120)
  t409 = extract<47:40>(v3120)
  t410 = extract<39:32>(v3120)
  t411 = extract<31:24>(v3120)
  t412 = extract<23:16>(v3120)
  t413 = extract<15:8>(v3120)
  t414 = extract<63:56>(v3139)
  t415 = extract<55:48>(v3139)
  t416 = extract<47:40>(v3139)
  t417 = extract<39:32>(v3139)
  t418 = extract<31:24>(v3139)
  t419 = extract<23:16>(v3139)
  t420 = extract<15:8>(v3139)
  t421 = (v4860 - v4867)
  t422 = (extract<31:0>(v4886) & extract<31:0>(v4803))
  t423 = extract<63:56>(v4931)
  t424 = extract<55:48>(v4931)
  t425 = extract<47:40>(v4931)
  t426 = extract<39:32>(v4931)
  t427 = extract<31:24>(v4930)
  t428 = extract<23:16>(v4930)
  t429 = extract<15:8>(v4930)
  t430 = (extract<31:0>(v5230) & 0x1)
  t431 = extract<63:56>(v5233)
  t432 = extract<55:48>(v5233)
  t433 = extract<47:40>(v5233)
  t434 = extract<39:32>(v5233)
  t435 = extract<31:24>(v5232)
  t436 = extract<23:16>(v5232)
  t437 = extract<15:8>(v5232)
  t438 = extract<63:56>(v5304)
  t439 = extract<55:48>(v5304)
  t440 = extract<47:40>(v5304)
  t441 = extract<39:32>(v5304)
  t442 = extract<31:24>(v5304)
  t443 = extract<23:16>(v5304)
  t444 = extract<15:8>(v5304)
  t445 = (extract<31:0>(v5675) & 0x1)
  t446 = extract<63:56>(v5718)
  t447 = extract<55:48>(v5718)
  t448 = extract<47:40>(v5718)
  t449 = extract<39:32>(v5718)
  t450 = extract<31:24>(v5717)
  t451 = extract<23:16>(v5717)
  t452 = extract<15:8>(v5717)
  t453 = extract<63:56>(v5749)
  t454 = extract<55:48>(v5749)
  t455 = extract<47:40>(v5749)
  t456 = extract<39:32>(v5749)
  t457 = extract<31:24>(v5749)
  t458 = extract<23:16>(v5749)
  t459 = extract<15:8>(v5749)
  t460 = extract<63:56>(v6279)
  t461 = extract<55:48>(v6279)
  t462 = extract<47:40>(v6279)
  t463 = extract<39:32>(v6279)
  t464 = extract<31:24>(v6279)
  t465 = extract<23:16>(v6279)
  t466 = extract<15:8>(v6279)
  t467 = (0x1a & v4930)
  t468 = extract<63:56>(v6338)
  t469 = extract<55:48>(v6338)
  t470 = extract<47:40>(v6338)
  t471 = extract<39:32>(v6338)
  t472 = extract<31:24>(v6338)
  t473 = extract<23:16>(v6338)
  t474 = extract<15:8>(v6338)
  t475 = extract<63:56>(v6514)
  t476 = extract<55:48>(v6514)
  t477 = extract<47:40>(v6514)
  t478 = extract<39:32>(v6514)
  t479 = extract<31:24>(v6514)
  t480 = extract<23:16>(v6514)
  t481 = extract<15:8>(v6514)
  t482 = extract<63:56>(v6547)
  t483 = extract<55:48>(v6547)
  t484 = extract<47:40>(v6547)
  t485 = extract<39:32>(v6547)
  t486 = extract<31:24>(v6547)
  t487 = extract<23:16>(v6547)
  t488 = extract<15:8>(v6547)
  t489 = extract<31:0>(v6568)
  t490 = extract<63:56>(v6593)
  t491 = extract<55:48>(v6593)
  t492 = extract<47:40>(v6593)
  t493 = extract<39:32>(v6593)
  t494 = extract<31:24>(v6593)
  t495 = extract<23:16>(v6593)
  t496 = extract<15:8>(v6593)
  t497 = (v6608 & 0x1fffffff)
  t498 = (v6578 & 0x1fffffff)
  t499 = extract<31:0>(v6649)
  t500 = (v6656 & 0x1fffffff)
  t501 = -(v6621)
  t502 = (v6667 & 0x1fffffff)
  t503 = -(extract<31:0>(v6710))
  t504 = (0x1fffffff & v6738)
  t505 = (v6747 - v6722)
  t506 = extract<63:56>(v6843)
  t507 = extract<55:48>(v6843)
  t508 = extract<47:40>(v6843)
  t509 = extract<39:32>(v6843)
  t510 = extract<31:24>(v6843)
  t511 = extract<23:16>(v6843)
  t512 = extract<15:8>(v6843)
  t513 = extract<63:56>(v6441)
  t514 = extract<55:48>(v6441)
  t515 = extract<47:40>(v6441)
  t516 = extract<39:32>(v6441)
  t517 = extract<31:24>(v6441)
  t518 = extract<23:16>(v6441)
  t519 = extract<15:8>(v6441)
  t520 = extract<63:56>(v6867)
  t521 = extract<55:48>(v6867)
  t522 = extract<47:40>(v6867)
  t523 = extract<39:32>(v6867)
  t524 = extract<31:24>(v6867)
  t525 = extract<23:16>(v6867)
  t526 = extract<15:8>(v6867)
  t527 = extract<63:56>(v6880)
  t528 = extract<55:48>(v6880)
  t529 = extract<47:40>(v6880)
  t530 = extract<39:32>(v6880)
  t531 = extract<31:24>(v6880)
  t532 = extract<23:16>(v6880)
  t533 = extract<15:8>(v6880)
  t534 = (v6670 + extract<31:0>(v6710))
  t535 = -(v6895)
  t536 = (v6904 & 0x1fffffff)
  t537 = (extract<7:0>(v6776) - ((((((~(v6704) & ~(v6708)) == 1) ? 0x1 : 0x0) & ((v6918 == 1) ? 0x1 : 0x0)) | (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6776)))
  t538 = zext<?>(v6997)
  t539 = extract<63:56>(v7034)
  t540 = extract<55:48>(v7034)
  t541 = extract<47:40>(v7034)
  t542 = extract<39:32>(v7034)
  t543 = extract<31:24>(v7034)
  t544 = extract<23:16>(v7034)
  t545 = extract<15:8>(v7034)
  t546 = extract<63:56>(v7149)
  t547 = extract<55:48>(v7149)
  t548 = extract<47:40>(v7149)
  t549 = extract<39:32>(v7149)
  t550 = extract<31:24>(v7149)
  t551 = extract<23:16>(v7149)
  t552 = extract<15:8>(v7149)
  t553 = extract<63:56>(v7194)
  t554 = extract<55:48>(v7194)
  t555 = extract<47:40>(v7194)
  t556 = extract<39:32>(v7194)
  t557 = extract<31:24>(v7194)
  t558 = extract<23:16>(v7194)
  t559 = extract<15:8>(v7194)
  t560 = extract<63:56>(v7293)
  t561 = extract<55:48>(v7293)
  t562 = extract<47:40>(v7293)
  t563 = extract<39:32>(v7293)
  t564 = extract<31:24>(v7293)
  t565 = extract<23:16>(v7293)
  t566 = extract<15:8>(v7293)
  t567 = extract<63:56>(v7562)
  t568 = extract<55:48>(v7562)
  t569 = extract<47:40>(v7562)
  t570 = extract<39:32>(v7562)
  t571 = extract<31:24>(v7562)
  t572 = extract<23:16>(v7562)
  t573 = extract<15:8>(v7562)
  t574 = extract<63:56>(v7570)
  t575 = extract<55:48>(v7570)
  t576 = extract<47:40>(v7570)
  t577 = extract<39:32>(v7570)
  t578 = extract<31:24>(v7570)
  t579 = extract<23:16>(v7570)
  t580 = extract<15:8>(v7570)
  t581 = extract<63:56>(v7602)
  t582 = extract<55:48>(v7602)
  t583 = extract<47:40>(v7602)
  t584 = extract<39:32>(v7602)
  t585 = extract<31:24>(v7602)
  t586 = extract<23:16>(v7602)
  t587 = extract<15:8>(v7602)
  t588 = extract<63:56>(v7600)
  t589 = extract<55:48>(v7600)
  t590 = extract<47:40>(v7600)
  t591 = extract<39:32>(v7600)
  t592 = extract<31:24>(v7600)
  t593 = extract<23:16>(v7600)
  t594 = extract<15:8>(v7600)
  t595 = extract<7:0>(v7748)
  t596 = (0x2 * extract<7:0>(v7748))
  t597 = (0x3 * extract<7:0>(v7748))
  t598 = (0x4 * extract<7:0>(v7748))
  t599 = (0x5 * extract<7:0>(v7748))
  t600 = (0x6 * extract<7:0>(v7748))
  t601 = (0x7 * extract<7:0>(v7748))
  t602 = (0x8 * extract<7:0>(v7748))
  t603 = (0x9 * extract<7:0>(v7748))
  t604 = (0xa * extract<7:0>(v7748))
  t605 = (0xb * extract<7:0>(v7748))
  t606 = (0xc * extract<7:0>(v7748))
  t607 = (0xd * extract<7:0>(v7748))
  t608 = (0xe * extract<7:0>(v7748))
  t609 = (0xf * extract<7:0>(v7748))
  t610 = (0x10 * extract<7:0>(v7748))
  t611 = (0x11 * extract<7:0>(v7748))
  t612 = (0x12 * extract<7:0>(v7748))
  t613 = (0x13 * extract<7:0>(v7748))
  t614 = (0x14 * extract<7:0>(v7748))
  t615 = (0x15 * extract<7:0>(v7748))
  t616 = (0x16 * extract<7:0>(v7748))
  t617 = (0x17 * extract<7:0>(v7748))
  t618 = (0x18 * extract<7:0>(v7748))
  t619 = (0x19 * extract<7:0>(v7748))
  t620 = (0x1a * extract<7:0>(v7748))
  t621 = (0x1b * extract<7:0>(v7748))
  t622 = (0x1c * extract<7:0>(v7748))
  t623 = (0x1d * extract<7:0>(v7748))
  t624 = (0x1e * extract<7:0>(v7748))
  t625 = (0x1f * extract<7:0>(v7748))
  t626 = (0x20 * extract<7:0>(v7748))
  t627 = (0x21 * extract<7:0>(v7748))
  t628 = (0x22 * extract<7:0>(v7748))
  t629 = (0x23 * extract<7:0>(v7748))
  t630 = (0x24 * extract<7:0>(v7748))
  t631 = (0x25 * extract<7:0>(v7748))
  t632 = (0x26 * extract<7:0>(v7748))
  t633 = (0x27 * extract<7:0>(v7748))
  t634 = (0x28 * extract<7:0>(v7748))
  t635 = (0x29 * extract<7:0>(v7748))
  t636 = (0x2a * extract<7:0>(v7748))
  t637 = (0x2b * extract<7:0>(v7748))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c4996e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f1b85f: mov rbp, rsp
    rbp = v2770;

    // 0x141f1b869: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f1b874: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f1b886: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141f1b88e: mov r8, r12
    r8 = v2673;

    // 0x141f1b891: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141f1b8ca: mov r9, rdi
    r9 = v2877;

    // 0x141f1b8d8: mov rdx, r15
    rdx = v2892;

    // 0x141f1b8de: mov rsi, rdx
    rsi = v2896;

    // 0x141f1b8f1: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2054;

    // 0x141f1b8fc: imul rdi, r9
    rdi = v2916;

    // 0x141f1b90d: mov rsi, qword ptr [r8 + 0x88]
    rsi = v2058;

    // 0x141f1b91b: mov r9, qword ptr [r8 + 0xc0]
    r9 = v2390;

    // 0x141f1b929: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v2406;

    // 0x141f1b934: mov rbx, qword ptr [r8 + 0x158]
    rbx = v2059;

    // 0x141f1b93f: mov r11, qword ptr [r8 + 0x30]
    r11 = v2050;

    // 0x141f1b943: mov r13, qword ptr [r8 + 0x150]
    r13 = v2403;

    // 0x141f1b94a: mov r10, qword ptr [r8 + 0xe8]
    r10 = v2051;

    // 0x141f1b951: mov rdi, qword ptr [r8 + 0x170]
    rdi = v2049;

    // 0x141f1b98e: add r11, rcx
    r11 = t1;

    // 0x141f1b995: add r13, rcx
    r13 = t2;

    // 0x141f1b99f: add r10, rcx
    r10 = t3;

    // 0x141f1b9a6: add rdi, rcx
    rdi = t4;

    // 0x141f1b9d1: mov rsi, rax
    rsi = v2831;

    // 0x141f1b9e7: imul rcx, r14
    rcx = v3206;

    // 0x141f1ba00: mov rsi, rdi
    rsi = v3218;

    // 0x141f1ba03: mov r8, rdi
    r8 = v3218;

    // 0x141f1ba21: or rbx, rsi
    rbx = v3233;

    // 0x141f1ba27: mov rsi, r8
    rsi = v3242;

    // 0x141f1ba4c: add rbx, rcx
    rbx = v3353;

    // 0x141f1ba5c: mov rsi, r9
    rsi = v2981;

    // 0x141f1ba8f: mov r8, rsi
    r8 = v3425;

    // 0x141f1babc: imul rbx, r14
    rbx = v3361;

    // 0x141f1bac0: imul rdi, r14
    rdi = v3398;

    // 0x141f1bac8: imul r8, r14
    r8 = v3433;

    // 0x141f1bad4: imul r10, qword ptr [rbp - 0x10]
    r10 = v3463;

    // 0x141f1bb18: imul rcx, rdi
    rcx = v3593;

    // 0x141f1bb42: imul rsi, r14
    rsi = v3632;

    // 0x141f1bb49: mov r15, qword ptr [rbp - 0x80]
    r15 = v2994;

    // 0x141f1bb4d: mov rdi, r15
    rdi = v3668;

    // 0x141f1bb5e: mov rax, rdi
    rax = v3672;

    // 0x141f1bb64: mov r11, rax
    r11 = v3683;

    // 0x141f1bb79: mov rax, r15
    rax = v3668;

    // 0x141f1bb97: add rax, r11
    rax = v3688;

    // 0x141f1bba6: mov r9, rax
    r9 = v3745;

    // 0x141f1bbac: add r9, r9
    r9 = v3765;

    // 0x141f1bbaf: lea rcx, [rax + rsi]
    rcx = v3761;

    // 0x141f1bbb3: mov rdi, rcx
    rdi = v3780;

    // 0x141f1bbb6: sub rcx, r9
    rcx = v3780;

    // 0x141f1bbbc: mov r12, rax
    r12 = v3745;

    // 0x141f1bc06: mov r11, r15
    r11 = v3668;

    // 0x141f1bc09: mov rsi, r15
    rsi = v3668;

    // 0x141f1bc0f: mov rcx, r15
    rcx = v3668;

    // 0x141f1bc20: mov rax, rdi
    rax = v3944;

    // 0x141f1bc2e: mov r15, r9
    r15 = v3957;

    // 0x141f1bc3c: add r15, r14
    r15 = v3970;

    // 0x141f1bc3f: mov r8, r15
    r8 = v3974;

    // 0x141f1bc42: add r15, rax
    r15 = v3950;

    // 0x141f1bc62: add rax, rax
    rax = v4010;

    // 0x141f1bc6f: add r15, r13
    r15 = v4025;

    // 0x141f1bc72: mov r13, r15
    r13 = v4027;

    // 0x141f1bc75: sub r15, rax
    r15 = v4027;

    // 0x141f1bcae: mov rcx, rdx
    rcx = v4001;

    // 0x141f1bd0c: mov r14, qword ptr [rbp - 0x10]
    r14 = v2877;

    // 0x141f1bd10: imul r15, r14
    r15 = v4273;

    // 0x141f1bd1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2835;

    // 0x141f1bd42: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3175;

    // 0x141f1bd46: imul rdx, rdi
    rdx = v4335;

    // 0x141f1bd5c: mov rax, qword ptr [rbp - 0x50]
    rax = v3475;

    // 0x141f1bd6b: mov rax, qword ptr [rbp - 0x20]
    rax = v3490;

    // 0x141f1bd73: mov rbx, rcx
    rbx = v4365;

    // 0x141f1bd84: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2818;

    // 0x141f1bd88: mov rax, rdx
    rax = v4414;

    // 0x141f1bd9f: add rsi, qword ptr [rbp - 0x88]
    rsi = v3063;

    // 0x141f1bdbb: mov r10, rdx
    r10 = v4485;

    // 0x141f1bdd2: mov r15, qword ptr [rbp - 0x38]
    r15 = v3007;

    // 0x141f1bdd6: mov rdx, r15
    rdx = v4513;

    // 0x141f1bdd9: xor rdx, rax
    rdx = t5;

    // 0x141f1bddc: imul rdx, rax
    rdx = t6;

    // 0x141f1bde0: mov rcx, rdx
    rcx = v4524;

    // 0x141f1bde3: shr rcx, 0x3c
    rcx = t7;

    // 0x141f1bde7: mov rsi, rdx
    rsi = v4524;

    // 0x141f1bdea: shr rsi, 0x20
    rsi = t8;

    // 0x141f1bdee: shr rsi, cl
    rsi = t9;

    // 0x141f1bdf5: imul rbx, rcx
    rbx = v4503;

    // 0x141f1bdf9: xor rsi, rdx
    rsi = t10;

    // 0x141f1bdfc: imul rsi, rax
    rsi = t11;

    // 0x141f1be0a: mov rdi, r15
    rdi = v4513;

    // 0x141f1be0d: xor rdi, rax
    rdi = t12;

    // 0x141f1be10: imul rdi, rax
    rdi = t13;

    // 0x141f1be14: mov rcx, rdi
    rcx = v4581;

    // 0x141f1be17: shr rcx, 0x3c
    rcx = t14;

    // 0x141f1be1b: mov rdx, rdi
    rdx = v4581;

    // 0x141f1be1e: shr rdx, 0x20
    rdx = t15;

    // 0x141f1be22: shr rdx, cl
    rdx = t16;

    // 0x141f1be25: xor rdx, rdi
    rdx = t17;

    // 0x141f1be28: imul rdx, rax
    rdx = t18;

    // 0x141f1be2c: xor rsi, rdx
    rsi = t19;

    // 0x141f1be39: mov r9, r15
    r9 = v4513;

    // 0x141f1be3c: xor r9, r8
    r9 = t20;

    // 0x141f1be3f: imul r9, r8
    r9 = t21;

    // 0x141f1be43: mov rcx, r9
    rcx = v4639;

    // 0x141f1be46: shr rcx, 0x3c
    rcx = t22;

    // 0x141f1be4a: mov rdi, r9
    rdi = v4639;

    // 0x141f1be4d: shr rdi, 0x20
    rdi = t23;

    // 0x141f1be51: shr rdi, cl
    rdi = t24;

    // 0x141f1be5e: add rax, rsi
    rax = t25;

    // 0x141f1be61: xor rdi, r9
    rdi = t26;

    // 0x141f1be64: imul rdi, r8
    rdi = t27;

    // 0x141f1be68: xor rdi, rdx
    rdi = t28;

    // 0x141f1be75: mov r8, r15
    r8 = v4513;

    // 0x141f1be78: xor r8, rsi
    r8 = t29;

    // 0x141f1be7b: imul r8, rsi
    r8 = t30;

    // 0x141f1be7f: mov rcx, r8
    rcx = v4707;

    // 0x141f1be82: shr rcx, 0x3c
    rcx = t31;

    // 0x141f1be86: mov r9, r8
    r9 = v4707;

    // 0x141f1be89: shr r9, 0x20
    r9 = t32;

    // 0x141f1be8d: shr r9, cl
    r9 = t33;

    // 0x141f1be9a: xor rcx, rdi
    rcx = t34;

    // 0x141f1be9d: xor r9, r8
    r9 = t35;

    // 0x141f1bea0: imul r9, rsi
    r9 = t36;

    // 0x141f1bea4: xor r9, rdx
    r9 = t37;

    // 0x141f1beb1: xor rdi, r9
    rdi = t38;

    // 0x141f1bec1: or rdi, rcx
    rdi = t39;

    // 0x141f1bec4: sete sil
    rsi = t40;

    // 0x141f1bed2: mov r9, r15
    r9 = v4513;

    // 0x141f1bed5: xor r9, rdi
    r9 = t41;

    // 0x141f1bed8: imul r9, rdi
    r9 = t42;

    // 0x141f1bedc: mov rcx, r9
    rcx = v4816;

    // 0x141f1bedf: mov r15, r9
    r15 = v4816;

    // 0x141f1bee2: shr rcx, 0x3c
    rcx = t43;

    // 0x141f1bee6: shr r9, 0x20
    r9 = t44;

    // 0x141f1beea: shr r9, cl
    r9 = t45;

    // 0x141f1bef1: xor r9, r15
    r9 = t46;

    // 0x141f1bef4: imul r9, rdi
    r9 = t47;

    // 0x141f1bef8: xor r9, rdx
    r9 = t48;

    // 0x141f1bf0a: sete dl
    rdx = t49;

    // 0x141f1bf0d: mov r9, rdx
    r9 = v4884;

    // 0x141f1bf1a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2968;

    // 0x141f1bf21: mov r8, r12
    r8 = v4890;

    // 0x141f1bf24: xor r8, rdx
    r8 = t50;

    // 0x141f1bf27: imul r8, rdx
    r8 = t51;

    // 0x141f1bf2b: mov rcx, r8
    rcx = v4901;

    // 0x141f1bf2e: shr rcx, 0x3c
    rcx = t52;

    // 0x141f1bf32: mov rdi, r8
    rdi = v4901;

    // 0x141f1bf35: shr rdi, 0x20
    rdi = t53;

    // 0x141f1bf39: shr rdi, cl
    rdi = t54;

    // 0x141f1bf3c: and r9d, esi
    r9 = t55;

    // 0x141f1bf3f: mov rbx, r9
    rbx = v4931;

    // 0x141f1bf46: xor rdi, r8
    rdi = t56;

    // 0x141f1bf49: imul rdi, rdx
    rdi = t57;

    // 0x141f1bf57: mov r8, r12
    r8 = v4890;

    // 0x141f1bf5a: xor r8, rsi
    r8 = t58;

    // 0x141f1bf5d: imul r8, rsi
    r8 = t59;

    // 0x141f1bf61: mov rcx, r8
    rcx = v4973;

    // 0x141f1bf64: shr rcx, 0x3c
    rcx = t60;

    // 0x141f1bf68: mov rdx, r8
    rdx = v4973;

    // 0x141f1bf6b: shr rdx, 0x20
    rdx = t61;

    // 0x141f1bf6f: shr rdx, cl
    rdx = t62;

    // 0x141f1bf72: xor rdx, r8
    rdx = t63;

    // 0x141f1bf75: imul rdx, rsi
    rdx = t64;

    // 0x141f1bf79: xor rdi, rdx
    rdi = t65;

    // 0x141f1bf86: xor rsi, rdi
    rsi = t66;

    // 0x141f1bf93: mov r9, r12
    r9 = v4890;

    // 0x141f1bf96: xor r9, r8
    r9 = t67;

    // 0x141f1bf99: imul r9, r8
    r9 = t68;

    // 0x141f1bf9d: mov rcx, r9
    rcx = v5040;

    // 0x141f1bfa0: shr rcx, 0x3c
    rcx = t69;

    // 0x141f1bfa4: mov rdi, r9
    rdi = v5040;

    // 0x141f1bfa7: shr rdi, 0x20
    rdi = t70;

    // 0x141f1bfab: shr rdi, cl
    rdi = t71;

    // 0x141f1bfae: xor rdi, r9
    rdi = t72;

    // 0x141f1bfb1: imul rdi, r8
    rdi = t73;

    // 0x141f1bfb5: xor rdi, rdx
    rdi = t74;

    // 0x141f1bfc2: mov r9, r12
    r9 = v4890;

    // 0x141f1bfc5: xor r9, r8
    r9 = t75;

    // 0x141f1bfc8: imul r9, r8
    r9 = t76;

    // 0x141f1bfcc: mov rcx, r9
    rcx = v5098;

    // 0x141f1bfcf: shr rcx, 0x3c
    rcx = t77;

    // 0x141f1bfd3: mov r10, r9
    r10 = v5098;

    // 0x141f1bfd6: shr r10, 0x20
    r10 = t78;

    // 0x141f1bfda: shr r10, cl
    r10 = t79;

    // 0x141f1bfe7: xor rcx, rdi
    rcx = t80;

    // 0x141f1bfea: or rcx, rsi
    rcx = t81;

    // 0x141f1bfed: xor r10, r9
    r10 = t82;

    // 0x141f1bff0: imul r10, r8
    r10 = t83;

    // 0x141f1bff4: xor r10, rdx
    r10 = t84;

    // 0x141f1c001: xor rdi, r10
    rdi = t85;

    // 0x141f1c004: imul rax, rbx
    rax = t86;

    // 0x141f1c025: sub rsi, rax
    rsi = t87;

    // 0x141f1c028: imul rsi, r9
    rsi = v5209;

    // 0x141f1c02c: or rdi, rcx
    rdi = t88;

    // 0x141f1c034: sete cl
    rcx = t89;

    // 0x141f1c037: and ecx, r14d
    rcx = t90;

    // 0x141f1c03a: mov r9, rcx
    r9 = v5233;

    // 0x141f1c04b: mov r8, r12
    r8 = v4890;

    // 0x141f1c04e: xor r8, rdi
    r8 = t91;

    // 0x141f1c051: imul r8, rdi
    r8 = t92;

    // 0x141f1c055: mov rcx, r8
    rcx = v5264;

    // 0x141f1c058: shr rcx, 0x3c
    rcx = t93;

    // 0x141f1c05c: mov r10, r8
    r10 = v5264;

    // 0x141f1c05f: shr r10, 0x20
    r10 = t94;

    // 0x141f1c063: shr r10, cl
    r10 = t95;

    // 0x141f1c066: xor r10, r8
    r10 = t96;

    // 0x141f1c069: imul r10, rdi
    r10 = t97;

    // 0x141f1c06d: xor r10, rdx
    r10 = t98;

    // 0x141f1c077: add rsi, rax
    rsi = t99;

    // 0x141f1c07a: mov rax, r10
    rax = v5304;

    // 0x141f1c07d: sub rax, rsi
    rax = t100;

    // 0x141f1c08a: add r11, rax
    r11 = t101;

    // 0x141f1c08d: imul r11, r9
    r11 = t102;

    // 0x141f1c09b: mov rdx, r12
    rdx = v4890;

    // 0x141f1c09e: xor rdx, rax
    rdx = t103;

    // 0x141f1c0a1: imul rdx, rax
    rdx = t104;

    // 0x141f1c0a5: mov rcx, rdx
    rcx = v5365;

    // 0x141f1c0a8: shr rcx, 0x3c
    rcx = t105;

    // 0x141f1c0ac: mov rdi, rdx
    rdi = v5365;

    // 0x141f1c0af: shr rdi, 0x20
    rdi = t106;

    // 0x141f1c0b3: shr rdi, cl
    rdi = t107;

    // 0x141f1c0b6: add r11, rsi
    r11 = t108;

    // 0x141f1c0b9: xor rdi, rdx
    rdi = t109;

    // 0x141f1c0bc: imul rdi, rax
    rdi = t110;

    // 0x141f1c0ca: mov rsi, r12
    rsi = v4890;

    // 0x141f1c0cd: xor rsi, rdx
    rsi = t111;

    // 0x141f1c0d0: imul rsi, rdx
    rsi = t112;

    // 0x141f1c0d4: mov rcx, rsi
    rcx = v5424;

    // 0x141f1c0d7: shr rcx, 0x3c
    rcx = t113;

    // 0x141f1c0db: mov rax, rsi
    rax = v5424;

    // 0x141f1c0de: shr rax, 0x20
    rax = t114;

    // 0x141f1c0e2: shr rax, cl
    rax = t115;

    // 0x141f1c0e5: xor rax, rsi
    rax = t116;

    // 0x141f1c0e8: imul rax, rdx
    rax = t117;

    // 0x141f1c0ec: xor rdi, rax
    rdi = t118;

    // 0x141f1c0f9: xor rdx, rdi
    rdx = t119;

    // 0x141f1c106: mov r9, r12
    r9 = v4890;

    // 0x141f1c109: xor r9, rdi
    r9 = t120;

    // 0x141f1c10c: imul r9, rdi
    r9 = t121;

    // 0x141f1c110: mov rcx, r9
    rcx = v5491;

    // 0x141f1c113: shr rcx, 0x3c
    rcx = t122;

    // 0x141f1c117: mov rsi, r9
    rsi = v5491;

    // 0x141f1c11a: shr rsi, 0x20
    rsi = t123;

    // 0x141f1c11e: shr rsi, cl
    rsi = t124;

    // 0x141f1c121: xor rsi, r9
    rsi = t125;

    // 0x141f1c124: imul rsi, rdi
    rsi = t126;

    // 0x141f1c128: xor rsi, rax
    rsi = t127;

    // 0x141f1c135: mov r9, r12
    r9 = v4890;

    // 0x141f1c138: xor r9, rdi
    r9 = t128;

    // 0x141f1c13b: imul r9, rdi
    r9 = t129;

    // 0x141f1c13f: mov rcx, r9
    rcx = v5549;

    // 0x141f1c142: shr rcx, 0x3c
    rcx = t130;

    // 0x141f1c146: mov r10, r9
    r10 = v5549;

    // 0x141f1c149: shr r10, 0x20
    r10 = t131;

    // 0x141f1c14d: shr r10, cl
    r10 = t132;

    // 0x141f1c15a: xor rcx, rsi
    rcx = t133;

    // 0x141f1c15d: or rcx, rdx
    rcx = t134;

    // 0x141f1c160: xor r10, r9
    r10 = t135;

    // 0x141f1c163: imul r10, rdi
    r10 = t136;

    // 0x141f1c167: xor r10, rax
    r10 = t137;

    // 0x141f1c174: xor rdx, r10
    rdx = t138;

    // 0x141f1c177: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3562;

    // 0x141f1c18a: sub rbx, r11
    rbx = t139;

    // 0x141f1c195: imul rbx, rsi
    rbx = v5634;

    // 0x141f1c19b: or rdx, rcx
    rdx = t140;

    // 0x141f1c19e: sete sil
    rsi = t141;

    // 0x141f1c1a2: mov r8, rsi
    r8 = v5673;

    // 0x141f1c1af: mov rsi, r12
    rsi = v4890;

    // 0x141f1c1b2: xor rsi, rdx
    rsi = t142;

    // 0x141f1c1b5: imul rsi, rdx
    rsi = t143;

    // 0x141f1c1b9: mov rcx, rsi
    rcx = v5688;

    // 0x141f1c1bc: shr rcx, 0x3c
    rcx = t144;

    // 0x141f1c1c0: mov r9, rsi
    r9 = v5688;

    // 0x141f1c1c3: shr r9, 0x20
    r9 = t145;

    // 0x141f1c1c7: shr r9, cl
    r9 = t146;

    // 0x141f1c1ca: and r8d, edi
    r8 = t147;

    // 0x141f1c1cd: mov r10, r8
    r10 = v5718;

    // 0x141f1c1d4: xor r9, rsi
    r9 = t148;

    // 0x141f1c1d7: imul r9, rdx
    r9 = t149;

    // 0x141f1c1db: xor r9, rax
    r9 = t150;

    // 0x141f1c1e5: mov rdx, r9
    rdx = v5749;

    // 0x141f1c1e8: sub rdx, r11
    rdx = t151;

    // 0x141f1c1eb: sub rdx, rbx
    rdx = t152;

    // 0x141f1c1f8: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4382;

    // 0x141f1c1ff: mov r9, r14
    r9 = v5787;

    // 0x141f1c202: xor r9, rsi
    r9 = v5785;

    // 0x141f1c209: mov rcx, r9
    rcx = v5798;

    // 0x141f1c210: mov rdi, r9
    rdi = v5798;

    // 0x141f1c224: add r8, rdx
    r8 = t153;

    // 0x141f1c238: mov rsi, r14
    rsi = v5787;

    // 0x141f1c23b: xor rsi, rdx
    rsi = v5848;

    // 0x141f1c242: mov rcx, rsi
    rcx = v5859;

    // 0x141f1c249: mov r15, rsi
    r15 = v5859;

    // 0x141f1c274: mov rsi, r14
    rsi = v5787;

    // 0x141f1c277: xor rsi, rdx
    rsi = v5915;

    // 0x141f1c27e: mov rcx, rsi
    rcx = v5926;

    // 0x141f1c285: mov r15, rsi
    r15 = v5926;

    // 0x141f1c2a6: imul r8, r10
    r8 = t154;

    // 0x141f1c2ad: mov r10, qword ptr [rbp - 0x40]
    r10 = v3175;

    // 0x141f1c2b4: lea rdx, [rbx + r8]
    rdx = t155;

    // 0x141f1c2b8: add rdx, r11
    rdx = t156;

    // 0x141f1c2c5: sub rsi, rdx
    rsi = t157;

    // 0x141f1c2d0: imul rsi, rax
    rsi = v6009;

    // 0x141f1c2e5: mov rax, r14
    rax = v5787;

    // 0x141f1c2e8: xor rax, r9
    rax = v6043;

    // 0x141f1c2ef: mov rcx, rax
    rcx = v6054;

    // 0x141f1c2f6: mov r13, rax
    r13 = v6054;

    // 0x141f1c31f: mov r10, rcx
    r10 = v6125;

    // 0x141f1c32c: mov r9, r14
    r9 = v5787;

    // 0x141f1c32f: xor r9, rax
    r9 = v6129;

    // 0x141f1c336: mov rcx, r9
    rcx = v6140;

    // 0x141f1c33d: mov r13, r9
    r13 = v6140;

    // 0x141f1c358: sub r13, r11
    r13 = t158;

    // 0x141f1c35b: sub r13, rbx
    r13 = t159;

    // 0x141f1c35e: sub r13, r8
    r13 = t160;

    // 0x141f1c361: sub r13, rsi
    r13 = t161;

    // 0x141f1c36e: add rax, r13
    rax = t162;

    // 0x141f1c371: add rdx, qword ptr [rbp - 0x98]
    rdx = t163;

    // 0x141f1c378: add rdx, rsi
    rdx = t164;

    // 0x141f1c385: add rcx, rdx
    rcx = t165;

    // 0x141f1c390: add rcx, rax
    rcx = v6256;

    // 0x141f1c3a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x141f1c3a4: sub rcx, r12
    rcx = t166;

    // 0x141f1c3a7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5233;

    // 0x141f1c3ab: or rsi, qword ptr [rbp - 0x38]
    rsi = t167;

    // 0x141f1c3b2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4931;

    // 0x141f1c3b6: and eax, edx
    rax = t168;

    // 0x141f1c3b8: or rsi, qword ptr [rbp - 0x20]
    rsi = t169;

    // 0x141f1c3bc: or rax, rsi
    rax = t170;

    // 0x141f1c3c3: imul rax, rcx
    rax = t171;

    // 0x141f1c3c7: or r10, qword ptr [rbp - 0x30]
    r10 = v6017;

    // 0x141f1c3cb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2835;

    // 0x141f1c3d5: mov rdi, r14
    rdi = v5787;

    // 0x141f1c3db: sub rdi, r12
    rdi = t172;

    // 0x141f1c3de: sub rdi, rax
    rdi = t173;

    // 0x141f1c3e1: add rax, r12
    rax = t174;

    // 0x141f1c3e4: imul rdi, r10
    rdi = v6408;

    // 0x141f1c3e8: mov r8, r10
    r8 = v6367;

    // 0x141f1c3ef: add rdi, rax
    rdi = t175;

    // 0x141f1c407: mov r10, qword ptr [rbp - 0x48]
    r10 = v5189;

    // 0x141f1c40b: or r10, rdx
    r10 = t176;

    // 0x141f1c40e: or r10, rsi
    r10 = t177;

    // 0x141f1c411: mov rax, qword ptr [rbp - 0x70]
    rax = v3082;

    // 0x141f1c415: imul rax, r10
    rax = t178;

    // 0x141f1c419: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3101;

    // 0x141f1c420: sub rdx, rax
    rdx = t179;

    // 0x141f1c423: imul rdx, r8
    rdx = v6494;

    // 0x141f1c427: add rax, r9
    rax = t180;

    // 0x141f1c42a: add rax, rdx
    rax = t181;

    // 0x141f1c431: mov rax, qword ptr [rbp - 0x68]
    rax = v4367;

    // 0x141f1c435: sub rax, r12
    rax = t172;

    // 0x141f1c438: imul rax, r8
    rax = v6535;

    // 0x141f1c43c: add rax, r12
    rax = t182;

    // 0x141f1c446: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2924;

    // 0x141f1c44d: or eax, r9d
    rax = t183;

    // 0x141f1c450: lea ecx, [r14 + r9]
    rcx = t184;

    // 0x141f1c454: mov edx, ecx
    rdx = t184;

    // 0x141f1c458: mov rax, qword ptr [rbp - 0x78]
    rax = v3120;

    // 0x141f1c45c: imul rax, r10
    rax = t185;

    // 0x141f1c464: mov ebx, r9d
    rbx = t186;

    // 0x141f1c46c: and ebx, eax
    rbx = t187;

    // 0x141f1c46e: and edx, eax
    rdx = t188;

    // 0x141f1c478: mov r15, r14
    r15 = v5787;

    // 0x141f1c47f: mov rax, r9
    rax = v6568;

    // 0x141f1c482: shr rax, 0x1d
    rax = t189;

    // 0x141f1c486: mov r13d, eax
    r13 = t190;

    // 0x141f1c489: and r13d, r8d
    r13 = t191;

    // 0x141f1c48c: lea r11d, [r15 + rax]
    r11 = t192;

    // 0x141f1c490: or eax, r15d
    rax = t193;

    // 0x141f1c4a0: seta r12b
    r12 = t194;

    // 0x141f1c4a4: add r11d, esi
    r11 = t192;

    // 0x141f1c4a7: mov edx, r11d
    rdx = t192;

    // 0x141f1c4aa: and edx, r8d
    rdx = t195;

    // 0x141f1c4b0: sub r11d, r12d
    r11 = t196;

    // 0x141f1c4b3: and r8d, r11d
    r8 = t197;

    // 0x141f1c4b6: shl r11, 0x1d
    r11 = t198;

    // 0x141f1c4ba: or rcx, r11
    rcx = v6755;

    // 0x141f1c4c1: shr r9, 0x3a
    r9 = t199;

    // 0x141f1c4c8: or bl, r9b
    rbx = t200;

    // 0x141f1c4ce: seta r11b
    r11 = t201;

    // 0x141f1c4e9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2833;

    // 0x141f1c4f0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6279;

    // 0x141f1c4fe: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6514;

    // 0x141f1c506: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6547;

    // 0x141f1c511: seta dl
    rdx = t202;

    // 0x141f1c514: add eax, r12d
    rax = t203;

    // 0x141f1c517: neg eax
    rax = t204;

    // 0x141f1c51e: sete al
    rax = t205;

    // 0x141f1c521: add r14b, r9b
    r14 = t200;

    // 0x141f1c524: add r14b, sil
    r14 = t200;

    // 0x141f1c527: and r12b, al
    r12 = t206;

    // 0x141f1c52a: or r12b, dl
    r12 = t207;

    // 0x141f1c52d: add r12b, bl
    r12 = t208;

    // 0x141f1c530: sub r14b, r12b
    r14 = t209;

    // 0x141f1c53d: and rcx, rax
    rcx = t210;

    // 0x141f1c540: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6593;

    // 0x141f1c544: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3063;

    // 0x141f1c54b: sub rsi, rdx
    rsi = t211;

    // 0x141f1c54e: add rsi, rcx
    rsi = t212;

    // 0x141f1c551: movzx eax, r14b
    rax = t213;

    // 0x141f1c555: shl rax, 0x3a
    rax = t214;

    // 0x141f1c559: add rsi, rax
    rsi = t215;

    // 0x141f1c55c: mov r14, qword ptr [rbp - 0x58]
    r14 = v6367;

    // 0x141f1c560: imul rsi, r14
    rsi = v7008;

    // 0x141f1c564: mov rax, rdx
    rax = v6977;

    // 0x141f1c567: mov r9, qword ptr [rbp - 0x18]
    r9 = v6451;

    // 0x141f1c56b: add rax, r9
    rax = t216;

    // 0x141f1c56e: add rax, rsi
    rax = t217;

    // 0x141f1c578: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2994;

    // 0x141f1c57c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3908;

    // 0x141f1c586: mov rax, rcx
    rax = v7057;

    // 0x141f1c589: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4931;

    // 0x141f1c58d: imul rax, rbx
    rax = t218;

    // 0x141f1c591: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4273;

    // 0x141f1c598: sub rsi, rax
    rsi = t219;

    // 0x141f1c59b: mov r8, qword ptr [rbp - 0x48]
    r8 = v5189;

    // 0x141f1c59f: imul rsi, r8
    rsi = v7075;

    // 0x141f1c5a3: add rsi, rax
    rsi = t220;

    // 0x141f1c5a6: sub rcx, rsi
    rcx = t221;

    // 0x141f1c5a9: imul rcx, qword ptr [rbp - 0x60]
    rcx = t222;

    // 0x141f1c5ae: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3218;

    // 0x141f1c5b5: sub rdx, rsi
    rdx = t223;

    // 0x141f1c5b8: lea rax, [rsi + rdi]
    rax = t224;

    // 0x141f1c5bc: sub rdx, rdi
    rdx = t225;

    // 0x141f1c5bf: add rax, rcx
    rax = t226;

    // 0x141f1c5c2: sub rdx, rcx
    rdx = t227;

    // 0x141f1c5c5: imul rdx, r14
    rdx = v7137;

    // 0x141f1c5c9: add rdx, rax
    rdx = t228;

    // 0x141f1c5d3: imul r10, qword ptr [rbp - 0x100]
    r10 = t229;

    // 0x141f1c5db: mov rax, qword ptr [rbp - 0x50]
    rax = v4436;

    // 0x141f1c5df: sub rax, r10
    rax = t230;

    // 0x141f1c5e2: imul rax, r14
    rax = v7174;

    // 0x141f1c5e6: add r10, r9
    r10 = t231;

    // 0x141f1c5e9: add r10, rax
    r10 = t232;

    // 0x141f1c5fd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5304;

    // 0x141f1c604: sub rax, rdx
    rax = t233;

    // 0x141f1c607: mov r9, qword ptr [rbp - 0x38]
    r9 = v5642;

    // 0x141f1c60b: imul rax, r9
    rax = v7217;

    // 0x141f1c60f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5749;

    // 0x141f1c616: sub rcx, rdx
    rcx = t234;

    // 0x141f1c619: sub rcx, rax
    rcx = t235;

    // 0x141f1c61c: mov rsi, rcx
    rsi = v7241;

    // 0x141f1c629: add rcx, rsi
    rcx = t236;

    // 0x141f1c62c: add rdx, qword ptr [rbp - 0x98]
    rdx = t237;

    // 0x141f1c633: add rdx, rax
    rdx = t238;

    // 0x141f1c640: add rax, rdx
    rax = t239;

    // 0x141f1c643: mov r10, qword ptr [rbp - 0x20]
    r10 = v5718;

    // 0x141f1c647: imul rcx, r10
    rcx = t240;

    // 0x141f1c64b: add rax, rcx
    rax = t241;

    // 0x141f1c65f: imul rax, rbx
    rax = t242;

    // 0x141f1c66d: imul rdx, rbx
    rdx = t243;

    // 0x141f1c67b: add rcx, rdx
    rcx = t244;

    // 0x141f1c67e: imul rcx, r8
    rcx = v7326;

    // 0x141f1c682: sub rdx, rcx
    rdx = t245;

    // 0x141f1c68f: add rsi, rdx
    rsi = t246;

    // 0x141f1c692: imul rsi, qword ptr [rbp - 0x10]
    rsi = t247;

    // 0x141f1c697: sub rdx, rsi
    rdx = t248;

    // 0x141f1c6a4: add rdi, rdx
    rdi = t249;

    // 0x141f1c6a7: imul rdi, r9
    rdi = v7370;

    // 0x141f1c6ab: sub rdx, rdi
    rdx = t250;

    // 0x141f1c6b8: add r8, rdx
    r8 = t251;

    // 0x141f1c6bb: imul r8, r10
    r8 = t252;

    // 0x141f1c6bf: sub rdx, r8
    rdx = t253;

    // 0x141f1c6cc: add r9, rdx
    r9 = t254;

    // 0x141f1c6cf: imul r9, qword ptr [rbp - 0x30]
    r9 = v7414;

    // 0x141f1c6d4: sub rdx, r9
    rdx = t255;

    // 0x141f1c6e1: add r10, rdx
    r10 = t256;

    // 0x141f1c6e9: add rax, qword ptr [rbp - 0x90]
    rax = t257;

    // 0x141f1c6f0: add rax, rcx
    rax = t258;

    // 0x141f1c6f3: add rax, rsi
    rax = t259;

    // 0x141f1c6f6: add rax, rdi
    rax = t260;

    // 0x141f1c6f9: add rax, r8
    rax = t261;

    // 0x141f1c6fc: add rax, r9
    rax = t262;

    // 0x141f1c6ff: add rax, r10
    rax = v7488;

    // 0x141f1c70c: add rcx, rax
    rcx = t263;

    // 0x141f1c70f: add rcx, r15
    rcx = t264;

    // 0x141f1c712: mov r12, r11
    r12 = v6841;

    // 0x141f1c71c: pop rbp
    rbp = v2057;

    // 0x14042a466: mov rsp, r12
    rsp = v7522;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6441;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6867;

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
    rsi = v6880;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7034;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7149;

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
    rdx = v7194;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7556;

    // 0x14014ff7b: mov rax, rcx
    rax = v7550;

    // 0x14014ff88: mov r10, rsi
    r10 = v7684;

    // 0x14014ff8b: imul r10, r8
    r10 = t265;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7692;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t266;

    // 0x14014ff96: mov rcx, r10
    rcx = v7692;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t267;

    // 0x14014ff9d: shr rbx, cl
    rbx = t268;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7606;

    // 0x14014ffa3: xor rbx, r10
    rbx = t269;

    // 0x14014ffa6: imul rbx, r8
    rbx = t270;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t271;

    // 0x14014ffad: shl rax, 0x30
    rax = t272;

    // 0x14014ffb1: or rax, r9
    rax = t273;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t274;

    // 0x14014ffc9: neg rcx
    rcx = t275;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t276;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t277;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t278;

    // 0x14014fff8: imul rdx, rbx
    rdx = t279;

    // 0x140150003: sub r9, rdx
    r9 = t280;

    // 0x140150006: mov rdx, rax
    rdx = v7748;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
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
    *(uint8_t*)0x7fff001fee77 = t288;
    *(uint8_t*)0x7fff001fee76 = t289;
    *(uint8_t*)0x7fff001fee75 = t290;
    *(uint8_t*)0x7fff001fee74 = t291;
    *(uint8_t*)0x7fff001fee73 = t292;
    *(uint8_t*)0x7fff001fee72 = t293;
    *(uint8_t*)0x7fff001fee71 = t294;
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
    *(uint8_t*)0x7fff001fee97 = t295;
    *(uint8_t*)0x7fff001fee96 = t296;
    *(uint8_t*)0x7fff001fee95 = t297;
    *(uint8_t*)0x7fff001fee94 = t298;
    *(uint8_t*)0x7fff001fee93 = t299;
    *(uint8_t*)0x7fff001fee92 = t300;
    *(uint8_t*)0x7fff001fee91 = t301;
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
    *(uint8_t*)0x7fff001feecf = t302;
    *(uint8_t*)0x7fff001feece = t303;
    *(uint8_t*)0x7fff001feecd = t304;
    *(uint8_t*)0x7fff001feecc = t305;
    *(uint8_t*)0x7fff001feecb = t306;
    *(uint8_t*)0x7fff001feeca = t307;
    *(uint8_t*)0x7fff001feec9 = t308;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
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
    *(uint8_t*)0x7fff001fef2f = t316;
    *(uint8_t*)0x7fff001fef2e = t317;
    *(uint8_t*)0x7fff001fef2d = t318;
    *(uint8_t*)0x7fff001fef2c = t319;
    *(uint8_t*)0x7fff001fef2b = t320;
    *(uint8_t*)0x7fff001fef2a = t321;
    *(uint8_t*)0x7fff001fef29 = t322;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t323;
    *(uint8_t*)0x7fff001fef3e = t324;
    *(uint8_t*)0x7fff001fef3d = t325;
    *(uint8_t*)0x7fff001fef3c = t326;
    *(uint8_t*)0x7fff001fef3b = t327;
    *(uint8_t*)0x7fff001fef3a = t328;
    *(uint8_t*)0x7fff001fef39 = t329;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t330;
    *(uint8_t*)0x7fff001fef46 = t331;
    *(uint8_t*)0x7fff001fef45 = t332;
    *(uint8_t*)0x7fff001fef44 = t333;
    *(uint8_t*)0x7fff001fef43 = t334;
    *(uint8_t*)0x7fff001fef42 = t335;
    *(uint8_t*)0x7fff001fef41 = t336;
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
    *(uint8_t*)0x7fff001fef67 = t337;
    *(uint8_t*)0x7fff001fef66 = t338;
    *(uint8_t*)0x7fff001fef65 = t339;
    *(uint8_t*)0x7fff001fef64 = t340;
    *(uint8_t*)0x7fff001fef63 = t341;
    *(uint8_t*)0x7fff001fef62 = t342;
    *(uint8_t*)0x7fff001fef61 = t343;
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
    *(uint8_t*)0x7fff001fef97 = t344;
    *(uint8_t*)0x7fff001fef96 = t345;
    *(uint8_t*)0x7fff001fef95 = t346;
    *(uint8_t*)0x7fff001fef94 = t347;
    *(uint8_t*)0x7fff001fef93 = t348;
    *(uint8_t*)0x7fff001fef92 = t349;
    *(uint8_t*)0x7fff001fef91 = t350;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t351;
    *(uint8_t*)0x7fff001fef9e = t352;
    *(uint8_t*)0x7fff001fef9d = t353;
    *(uint8_t*)0x7fff001fef9c = t354;
    *(uint8_t*)0x7fff001fef9b = t355;
    *(uint8_t*)0x7fff001fef9a = t356;
    *(uint8_t*)0x7fff001fef99 = t357;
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
    *(uint8_t*)0x7fff001fefb7 = t358;
    *(uint8_t*)0x7fff001fefb6 = t359;
    *(uint8_t*)0x7fff001fefb5 = t360;
    *(uint8_t*)0x7fff001fefb4 = t361;
    *(uint8_t*)0x7fff001fefb3 = t362;
    *(uint8_t*)0x7fff001fefb2 = t363;
    *(uint8_t*)0x7fff001fefb1 = t364;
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

    // 0x14044f898: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c4997f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c49990: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f1b85e: push rbp
    *(uint8_t*)0x7fff001fee37 = t337;
    *(uint8_t*)0x7fff001fee36 = t338;
    *(uint8_t*)0x7fff001fee35 = t339;
    *(uint8_t*)0x7fff001fee34 = t340;
    *(uint8_t*)0x7fff001fee33 = t341;
    *(uint8_t*)0x7fff001fee32 = t342;
    *(uint8_t*)0x7fff001fee31 = t343;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f1b86d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xeb;
    *(uint8_t*)0x7fff001fed9e = 0x4d;
    *(uint8_t*)0x7fff001fed9d = 0xb7;
    *(uint8_t*)0x7fff001fed9c = 0xef;
    *(uint8_t*)0x7fff001fed9b = 0xe4;
    *(uint8_t*)0x7fff001fed9a = 0xb5;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141f1b879: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t365;
    *(uint8_t*)0x7fff001fedd6 = t366;
    *(uint8_t*)0x7fff001fedd5 = t367;
    *(uint8_t*)0x7fff001fedd4 = t368;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141f1b882: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141f1b8b0: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x953cc089106bf36b;

    // 0x141f1b8c3: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x953cc089106bf36c;

    // 0x141f1b8cd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141f1b8f5: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t372;
    *(uint8_t*)0x7fff001fed4e = t373;
    *(uint8_t*)0x7fff001fed4d = t374;
    *(uint8_t*)0x7fff001fed4c = t375;
    *(uint8_t*)0x7fff001fed4b = t376;
    *(uint8_t*)0x7fff001fed4a = t377;
    *(uint8_t*)0x7fff001fed49 = t378;
    *(uint64_t*)0x7fff001fed48 = v2924;

    // 0x141f1b906: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x141f1b914: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t379;
    *(uint8_t*)0x7fff001fed76 = t380;
    *(uint8_t*)0x7fff001fed75 = t381;
    *(uint8_t*)0x7fff001fed74 = t382;
    *(uint8_t*)0x7fff001fed73 = t383;
    *(uint8_t*)0x7fff001fed72 = t384;
    *(uint8_t*)0x7fff001fed71 = t385;
    *(uint64_t*)0x7fff001fed70 = v2968;

    // 0x141f1b922: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2981;

    // 0x141f1b930: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2994;

    // 0x141f1b93b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t386;
    *(uint8_t*)0x7fff001fedfe = t387;
    *(uint8_t*)0x7fff001fedfd = t388;
    *(uint8_t*)0x7fff001fedfc = t389;
    *(uint8_t*)0x7fff001fedfb = t390;
    *(uint8_t*)0x7fff001fedfa = t391;
    *(uint8_t*)0x7fff001fedf9 = t392;
    *(uint64_t*)0x7fff001fedf8 = v3007;

    // 0x141f1b962: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001fed2f = t386;
    *(uint8_t*)0x7fff001fed2e = t387;
    *(uint8_t*)0x7fff001fed2d = t388;
    *(uint8_t*)0x7fff001fed2c = t389;
    *(uint8_t*)0x7fff001fed2b = t390;
    *(uint8_t*)0x7fff001fed2a = t391;
    *(uint8_t*)0x7fff001fed29 = t392;
    *(uint64_t*)0x7fff001fed28 = v3007;

    // 0x141f1b973: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xab;
    *(uint8_t*)0x7fff001fed5e = 0xf1;
    *(uint8_t*)0x7fff001fed5d = 0x7c;
    *(uint8_t*)0x7fff001fed5c = 0xb0;
    *(uint8_t*)0x7fff001fed5b = 0x34;
    *(uint8_t*)0x7fff001fed5a = 0xdb;
    *(uint8_t*)0x7fff001fed59 = 0x9c;
    *(uint64_t*)0x7fff001fed58 = v3043;

    // 0x141f1b987: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x9a;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0xda;
    *(uint8_t*)0x7fff001fedac = 0xd1;
    *(uint8_t*)0x7fff001fedab = 0x6;
    *(uint8_t*)0x7fff001fedaa = 0x9b;
    *(uint8_t*)0x7fff001feda9 = 0xd4;
    *(uint64_t*)0x7fff001feda8 = v3063;

    // 0x141f1b991: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t393;
    *(uint8_t*)0x7fff001fedc6 = t394;
    *(uint8_t*)0x7fff001fedc5 = t395;
    *(uint8_t*)0x7fff001fedc4 = t396;
    *(uint8_t*)0x7fff001fedc3 = t397;
    *(uint8_t*)0x7fff001fedc2 = t398;
    *(uint8_t*)0x7fff001fedc1 = t399;
    *(uint64_t*)0x7fff001fedc0 = v3082;

    // 0x141f1b998: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t400;
    *(uint8_t*)0x7fff001fed56 = t401;
    *(uint8_t*)0x7fff001fed55 = t402;
    *(uint8_t*)0x7fff001fed54 = t403;
    *(uint8_t*)0x7fff001fed53 = t404;
    *(uint8_t*)0x7fff001fed52 = t405;
    *(uint8_t*)0x7fff001fed51 = t406;
    *(uint64_t*)0x7fff001fed50 = v3101;

    // 0x141f1b9a2: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v3120;

    // 0x141f1b9a9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t414;
    *(uint8_t*)0x7fff001fed36 = t415;
    *(uint8_t*)0x7fff001fed35 = t416;
    *(uint8_t*)0x7fff001fed34 = t417;
    *(uint8_t*)0x7fff001fed33 = t418;
    *(uint8_t*)0x7fff001fed32 = t419;
    *(uint8_t*)0x7fff001fed31 = t420;
    *(uint64_t*)0x7fff001fed30 = v3139;

    // 0x141f1b9bd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1b2555d710c9adc4;

    // 0x141f1ba06: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3218;

    // 0x141f1ba16: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x78;

    // 0x141f1ba2e: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bac4: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3475;

    // 0x141f1bacc: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3490;

    // 0x141f1bad0: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x141f1bae3: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x6f9b03b23900a739;

    // 0x141f1baf6: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x6f9b03b23900a73a;

    // 0x141f1baf9: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x141f1bb01: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3562;

    // 0x141f1bbe1: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bbe9: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bcb7: cmp r14, r8
    *(bytes<0>*)<sym> = v3970;

    // 0x141f1bcbe: cmp rdx, r8
    *(bytes<0>*)<sym> = v4001;

    // 0x141f1bce1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bce9: cmp r13, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bcf8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x13;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x55;
    *(uint8_t*)0x7fff001fed6c = 0x1e;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0xd2;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v3908;

    // 0x141f1bd05: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x1f;
    *(uint8_t*)0x7fff001fed66 = 0x63;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0xd9;
    *(uint8_t*)0x7fff001fed63 = 0x69;
    *(uint8_t*)0x7fff001fed62 = 0x82;
    *(uint8_t*)0x7fff001fed61 = 0xa6;
    *(uint64_t*)0x7fff001fed60 = v4273;

    // 0x141f1bd58: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4367;

    // 0x141f1bd64: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4382;

    // 0x141f1bd80: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4357;

    // 0x141f1bda6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x9a;
    *(uint8_t*)0x7fff001fede6 = 0x7d;
    *(uint8_t*)0x7fff001fede5 = 0xda;
    *(uint8_t*)0x7fff001fede4 = 0xd1;
    *(uint8_t*)0x7fff001fede3 = 0x6;
    *(uint8_t*)0x7fff001fede2 = 0x9b;
    *(uint8_t*)0x7fff001fede1 = 0xd4;
    *(uint64_t*)0x7fff001fede0 = v4436;

    // 0x141f1bdae: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x58;

    // 0x141f1bf07: cmp r9, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x141f1bf3c: and r9d, esi
    *(bytes<0>*)<sym> = t422;

    // 0x141f1bf42: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t423;
    *(uint8_t*)0x7fff001fee0e = t424;
    *(uint8_t*)0x7fff001fee0d = t425;
    *(uint8_t*)0x7fff001fee0c = t426;
    *(uint8_t*)0x7fff001fee0b = t427;
    *(uint8_t*)0x7fff001fee0a = t428;
    *(uint8_t*)0x7fff001fee09 = t429;
    *(uint64_t*)0x7fff001fee08 = v4931;

    // 0x141f1c00e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1a;

    // 0x141f1c017: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5189;

    // 0x141f1c037: and ecx, r14d
    *(bytes<0>*)<sym> = t430;

    // 0x141f1c03d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
    *(uint64_t*)0x7fff001fee20 = v5233;

    // 0x141f1c070: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t438;
    *(uint8_t*)0x7fff001fed7e = t439;
    *(uint8_t*)0x7fff001fed7d = t440;
    *(uint8_t*)0x7fff001fed7c = t441;
    *(uint8_t*)0x7fff001fed7b = t442;
    *(uint8_t*)0x7fff001fed7a = t443;
    *(uint8_t*)0x7fff001fed79 = t444;
    *(uint64_t*)0x7fff001fed78 = v5304;

    // 0x141f1c191: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5642;

    // 0x141f1c1ca: and r8d, edi
    *(bytes<0>*)<sym> = t445;

    // 0x141f1c1d0: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t446;
    *(uint8_t*)0x7fff001fee16 = t447;
    *(uint8_t*)0x7fff001fee15 = t448;
    *(uint8_t*)0x7fff001fee14 = t449;
    *(uint8_t*)0x7fff001fee13 = t450;
    *(uint8_t*)0x7fff001fee12 = t451;
    *(uint8_t*)0x7fff001fee11 = t452;
    *(uint64_t*)0x7fff001fee10 = v5718;

    // 0x141f1c1de: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t453;
    *(uint8_t*)0x7fff001fed86 = t454;
    *(uint8_t*)0x7fff001fed85 = t455;
    *(uint8_t*)0x7fff001fed84 = t456;
    *(uint8_t*)0x7fff001fed83 = t457;
    *(uint8_t*)0x7fff001fed82 = t458;
    *(uint8_t*)0x7fff001fed81 = t459;
    *(uint64_t*)0x7fff001fed80 = v5749;

    // 0x141f1c2cc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6017;

    // 0x141f1c319: cmp r13, rax
    *(bytes<0>*)<sym> = 0x357949abf685cdfd;

    // 0x141f1c388: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6171;

    // 0x141f1c393: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t460;
    *(uint8_t*)0x7fff001fed96 = t461;
    *(uint8_t*)0x7fff001fed95 = t462;
    *(uint8_t*)0x7fff001fed94 = t463;
    *(uint8_t*)0x7fff001fed93 = t464;
    *(uint8_t*)0x7fff001fed92 = t465;
    *(uint8_t*)0x7fff001fed91 = t466;
    *(uint64_t*)0x7fff001fed90 = v6279;

    // 0x141f1c3b6: and eax, edx
    *(bytes<0>*)<sym> = t467;

    // 0x141f1c3bf: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t468;
    *(uint8_t*)0x7fff001fedd6 = t469;
    *(uint8_t*)0x7fff001fedd5 = t470;
    *(uint8_t*)0x7fff001fedd4 = t471;
    *(uint8_t*)0x7fff001fedd3 = t472;
    *(uint8_t*)0x7fff001fedd2 = t473;
    *(uint8_t*)0x7fff001fedd1 = t474;
    *(uint64_t*)0x7fff001fedd0 = v6338;

    // 0x141f1c3eb: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6367;

    // 0x141f1c403: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x65;
    *(uint8_t*)0x7fff001fee1e = 0x82;
    *(uint8_t*)0x7fff001fee1d = 0x25;
    *(uint8_t*)0x7fff001fee1c = 0x2e;
    *(uint8_t*)0x7fff001fee1b = 0xf9;
    *(uint8_t*)0x7fff001fee1a = 0x64;
    *(uint8_t*)0x7fff001fee19 = 0x2b;
    *(uint64_t*)0x7fff001fee18 = v6451;

    // 0x141f1c42d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v6514;

    // 0x141f1c43f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t482;
    *(uint8_t*)0x7fff001fedce = t483;
    *(uint8_t*)0x7fff001fedcd = t484;
    *(uint8_t*)0x7fff001fedcc = t485;
    *(uint8_t*)0x7fff001fedcb = t486;
    *(uint8_t*)0x7fff001fedca = t487;
    *(uint8_t*)0x7fff001fedc9 = t488;
    *(uint64_t*)0x7fff001fedc8 = v6547;

    // 0x141f1c44d: or eax, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x141f1c450: lea ecx, [r14 + r9]
    *(bytes<0>*)<sym> = t489;

    // 0x141f1c460: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t490;
    *(uint8_t*)0x7fff001fedbe = t491;
    *(uint8_t*)0x7fff001fedbd = t492;
    *(uint8_t*)0x7fff001fedbc = t493;
    *(uint8_t*)0x7fff001fedbb = t494;
    *(uint8_t*)0x7fff001fedba = t495;
    *(uint8_t*)0x7fff001fedb9 = t496;
    *(uint64_t*)0x7fff001fedb8 = v6593;

    // 0x141f1c464: mov ebx, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x141f1c46c: and ebx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x141f1c46e: and edx, eax
    *(bytes<0>*)<sym> = t498;

    // 0x141f1c486: mov r13d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x141f1c489: and r13d, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x141f1c48c: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t499;

    // 0x141f1c490: or eax, r15d
    *(bytes<0>*)<sym> = t499;

    // 0x141f1c495: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1c49e: cmp ecx, edx
    *(bytes<0>*)<sym> = t501;

    // 0x141f1c4aa: and edx, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x141f1c4b0: sub r11d, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x141f1c4b3: and r8d, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x141f1c4cb: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1c4d5: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1c4e6: cmp r8d, edx
    *(bytes<0>*)<sym> = t505;

    // 0x141f1c4f7: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v6843;

    // 0x141f1c4fa: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v6441;

    // 0x141f1c502: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t520;
    *(uint8_t*)0x7fff001fee76 = t521;
    *(uint8_t*)0x7fff001fee75 = t522;
    *(uint8_t*)0x7fff001fee74 = t523;
    *(uint8_t*)0x7fff001fee73 = t524;
    *(uint8_t*)0x7fff001fee72 = t525;
    *(uint8_t*)0x7fff001fee71 = t526;
    *(uint64_t*)0x7fff001fee70 = v6867;

    // 0x141f1c50a: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t527;
    *(uint8_t*)0x7fff001feece = t528;
    *(uint8_t*)0x7fff001feecd = t529;
    *(uint8_t*)0x7fff001feecc = t530;
    *(uint8_t*)0x7fff001feecb = t531;
    *(uint8_t*)0x7fff001feeca = t532;
    *(uint8_t*)0x7fff001feec9 = t533;
    *(uint64_t*)0x7fff001feec8 = v6880;

    // 0x141f1c514: add eax, r12d
    *(bytes<0>*)<sym> = t534;

    // 0x141f1c517: neg eax
    *(bytes<0>*)<sym> = t535;

    // 0x141f1c519: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t536;

    // 0x141f1c551: movzx eax, r14b
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x141f1c571: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v7034;

    // 0x141f1c5cc: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t546;
    *(uint8_t*)0x7fff001fef36 = t547;
    *(uint8_t*)0x7fff001fef35 = t548;
    *(uint8_t*)0x7fff001fef34 = t549;
    *(uint8_t*)0x7fff001fef33 = t550;
    *(uint8_t*)0x7fff001fef32 = t551;
    *(uint8_t*)0x7fff001fef31 = t552;
    *(uint64_t*)0x7fff001fef30 = v7149;

    // 0x141f1c5ec: mov qword ptr [r11 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7194;

    // 0x141f1c64e: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v7293;

    // 0x14042a469: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x14042a46e;

    // 0x14042a476: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x14042a47a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v7562;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v7570;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v7602;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t588;
    *(uint8_t*)0x7fff001fefde = t589;
    *(uint8_t*)0x7fff001fefdd = t590;
    *(uint8_t*)0x7fff001fefdc = t591;
    *(uint8_t*)0x7fff001fefdb = t592;
    *(uint8_t*)0x7fff001fefda = t593;
    *(uint8_t*)0x7fff001fefd9 = t594;
    *(uint64_t*)0x7fff001fefd8 = v7600;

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
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;
```
