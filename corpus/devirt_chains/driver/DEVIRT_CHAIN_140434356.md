# Devirtualized pseudocode — chain driver_140434356

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434356` |
| seed | `0x3033c94f00e22d42` |
| insns_emulated | `3515` |
| expected_insns | `953` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ce1b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 6152 |
| stmts after lifting | 2120 |
| constant-only writes before fold | 1089 |
| constant-only writes after fold  | 1089 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 491 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ce1d
```

## CSE common sub-expressions

```
    t1 = (v2824 & v2822)
    t2 = (v2833 * v2809)
    t3 = (v2835 + v2805)
    t4 = (v2850 & v2822)
    t5 = (v2859 + 0x1e8)
    t6 = (v2861 & v2822)
    t7 = (v2876 >> 0x28)
    t8 = (v2835 >> 0x28)
    t9 = zext<?>(v2892)
   t10 = concat(0x0, (((~(v2910) & ~(v2914)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v2928)
   t12 = (v2929 << 0x28)
   t13 = (v2937 | v2869)
   t14 = (v3061 - v2944)
   t15 = (v3081 * v3094)
   t16 = (v3096 + v2049)
   t17 = (v4587 ^ v3523)
   t18 = (v4589 * v3523)
   t19 = (v4600 >> 0x3c)
   t20 = (v4609 >> 0x20)
   t21 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
   t22 = (v4627 ^ v4625)
   t23 = (v4631 * v4625)
   t24 = (v4642 >> 0x3c)
   t25 = (v4651 >> 0x20)
   t26 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t27 = (v4618 ^ v4596)
   t28 = (v4667 * v3523)
   t29 = (v4660 ^ v4638)
   t30 = (v4678 * v4625)
   t31 = (v4674 ^ v4685)
   t32 = (v4696 ^ v4689)
   t33 = (v4722 ^ v4718)
   t34 = (v4724 * v4718)
   t35 = (v4735 >> 0x3c)
   t36 = (v4744 >> 0x20)
   t37 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t38 = (v4753 ^ v4731)
   t39 = (v4760 * v4718)
   t40 = (v4767 ^ v4685)
   t41 = (v4814 ^ v4807)
   t42 = concat(0x0, ((v4828 == 1) ? 0x1 : 0x0))
   t43 = (v4841 ^ v4839)
   t44 = (v4845 * v4839)
   t45 = (v4856 >> 0x3c)
   t46 = (v4865 >> 0x20)
   t47 = (v4867 >> (zext<64>(extract<7:0>(v4858)) & 0x3f))
   t48 = (v4874 ^ v4852)
   t49 = (v4881 * v4839)
   t50 = (v4888 ^ v4685)
   t51 = (v4899 ^ v4892)
   t52 = (v4823 | v4705)
   t53 = (v4919 | v4901)
   t54 = concat(0x0, ((v4931 == 0) ? 0x1 : 0x0))
   t55 = zext<?>(v4937)
   t56 = (v5071 ^ v5069)
   t57 = (v5073 * v5069)
   t58 = (v5084 >> 0x3c)
   t59 = (v5093 >> 0x20)
   t60 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
   t61 = (v5102 ^ v5080)
   t62 = (v5121 * v5069)
   t63 = (v5134 ^ v5132)
   t64 = (v5136 * v5132)
   t65 = (v5147 >> 0x3c)
   t66 = (v5156 >> 0x20)
   t67 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
   t68 = (v5165 ^ v5143)
   t69 = (v5172 * v5132)
   t70 = (v5179 ^ v5128)
   t71 = (v5244 ^ v5242)
   t72 = (v5246 * v5242)
   t73 = (v5257 >> 0x3c)
   t74 = (v5266 >> 0x20)
   t75 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
   t76 = (v5275 ^ v5253)
   t77 = (v5282 * v5242)
   t78 = (v5289 ^ v5128)
   t79 = concat(0xaba1da8e5d46d1, ((v5308 == 1) ? 0x1 : 0x0))
   t80 = (v5318 ^ v5316)
   t81 = (v5320 * v5316)
   t82 = (v5331 >> 0x3c)
   t83 = (v5340 >> 0x20)
   t84 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
   t85 = (v5349 ^ v5327)
   t86 = (v5356 * v5316)
   t87 = (v5363 ^ v5128)
   t88 = concat(extract<63:8>(v5143), ((v5382 == 1) ? 0x1 : 0x0))
   t89 = (v2805 ^ v5390)
   t90 = (v5392 * v5390)
   t91 = (v5403 >> 0x3c)
   t92 = (v5412 >> 0x20)
   t93 = (v5414 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
   t94 = (v5421 ^ v5399)
   t95 = (v5428 * v5390)
   t96 = (v5435 ^ v5128)
   t97 = (v5457 - v5113)
   t98 = (v5459 - v5217)
   t99 = (v5477 ^ v5475)
  t100 = (v5479 * v5475)
  t101 = (v5490 >> 0x3c)
  t102 = (v5499 >> 0x20)
  t103 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t104 = (v5515 + v5467)
  t105 = (v5508 ^ v5486)
  t106 = (v5525 * v5475)
  t107 = (v5538 ^ v5536)
  t108 = (v5540 * v5536)
  t109 = (v5551 >> 0x3c)
  t110 = (v5560 >> 0x20)
  t111 = (v5562 >> (zext<64>(extract<7:0>(v5553)) & 0x3f))
  t112 = (v5569 ^ v5547)
  t113 = (v5576 * v5536)
  t114 = concat(0xaba1da8e5d46d1, (((v5308 == 1) ? 0x1 : 0x0) & ((v5236 == 1) ? 0x1 : 0x0)))
  t115 = concat(0xaba1da8e5d46d1, ((((v5308 == 1) ? 0x1 : 0x0) & ((v5236 == 1) ? 0x1 : 0x0)) & ((v5382 == 1) ? 0x1 : 0x0)))
  t116 = zext<?>(v5602)
  t117 = zext<?>(v5612)
  t118 = (v5517 * v5613)
  t119 = (v5217 + v5631)
  t120 = (v5646 + v5113)
  t121 = (v5656 - v5648)
  t122 = (v5532 ^ v5583)
  t123 = concat(0xaba1da8e5d46d1, ((v5698 == 1) ? 0x1 : 0x0))
  t124 = (v5708 ^ v5706)
  t125 = (v5710 * v5706)
  t126 = (v5721 >> 0x3c)
  t127 = (v5730 >> 0x20)
  t128 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
  t129 = (v5739 ^ v5717)
  t130 = (v5746 * v5706)
  t131 = (v5753 ^ v5583)
  t132 = concat(0x0, ((v5772 == 1) ? 0x1 : 0x0))
  t133 = (v5782 ^ v5780)
  t134 = (v5784 * v5780)
  t135 = (v5795 >> 0x3c)
  t136 = (v5804 >> 0x20)
  t137 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
  t138 = (v5813 ^ v5791)
  t139 = (v5820 * v5780)
  t140 = (v5827 ^ v5583)
  t141 = concat(extract<63:8>(v5791), ((v5846 == 1) ? 0x1 : 0x0))
  t142 = (v5856 ^ v5854)
  t143 = (v5858 * v5854)
  t144 = (v5869 >> 0x3c)
  t145 = (v5878 >> 0x20)
  t146 = (v5880 >> (zext<64>(extract<7:0>(v5871)) & 0x3f))
  t147 = (v5887 ^ v5865)
  t148 = (v5894 * v5854)
  t149 = (v5901 ^ v5583)
  t150 = (v5905 - v5113)
  t151 = (v5923 - v5217)
  t152 = (v5931 - v5631)
  t153 = (v5955 + v5947)
  t154 = (v5648 + v5965)
  t155 = (v5983 + v5975)
  t156 = concat(0x0, (((v5772 == 1) ? 0x1 : 0x0) & ((v5698 == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, ((((v5772 == 1) ? 0x1 : 0x0) & ((v5698 == 1) ? 0x1 : 0x0)) & ((v5846 == 1) ? 0x1 : 0x0)))
  t158 = zext<?>(v6008)
  t159 = (v6054 + v6052)
  t160 = (v6054 | v6052)
  t161 = (v6056 - v6065)
  t162 = (v6067 & v6077)
  t163 = (v6052 >> 0x28)
  t164 = zext<?>(v6097)
  t165 = zext<?>(v6113)
  t166 = (v6069 & v6077)
  t167 = zext<?>(v6137)
  t168 = (v6138 << 0x28)
  t169 = (v6163 | v6122)
  t170 = (v6183 - v6170)
  t171 = (v6226 | v6228)
  t172 = (v6237 - v6170)
  t173 = (v6247 * v6230)
  t174 = (v6259 + v6255)
  t175 = (v6277 - v6255)
  t176 = (v6355 - v6362)
  t177 = (v6351 - v6362)
  t178 = (v6376 - v6372)
  t179 = (v6362 + v6396)
  t180 = (v6432 | v6228)
  t181 = -(v6396)
  t182 = (v6443 * v6434)
  t183 = (v6451 + v6404)
  t184 = (v6470 | v4698)
  t185 = concat(0x0, ((v6477 == 1) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v6518), (v5601 & v2980))
  t187 = concat(0x9a267966c2f5, (0xda * zext<?>((v5601 & v2980))))
  t188 = zext<?>(v6541)
  t189 = concat(extract<63:8>(v6555), 0x0)
  t190 = zext<?>(v6571)
  t191 = concat(extract<63:8>(v6572), 0x0)
  t192 = concat(0x445b94, (0x26 - extract<7:0>((0xda * zext<?>((v5601 & v2980))))))
  t193 = zext<?>(v6646)
  t194 = zext<?>(v6649)
  t195 = zext<?>(v6666)
  t196 = zext<?>(v6683)
  t197 = (v6707 * v6700)
  t198 = (v6713 + v6709)
  t199 = (v6715 * v3164)
  t200 = (v6740 | v6430)
  t201 = (v6820 - v6822)
  t202 = (v6892 * v6412)
  t203 = (v6900 + v6884)
  t204 = (v6923 - v6822)
  t205 = (v6925 - v6832)
  t206 = (v6933 * v6434)
  t207 = (v6941 + v6832)
  t208 = (v6945 + v6822)
  t209 = (v6972 * v6974)
  t210 = (v6982 * v6974)
  t211 = (v6989 * v6700)
  t212 = (v6993 + v6976)
  t213 = (v6770 * v3100)
  t214 = (v7016 + v6976)
  t215 = zext<?>(v7041)
  t216 = concat(0x0, extract<7:0>((v7039 + v6491)))
  t217 = concat(extract<63:8>(v7039), ((v5308 == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v7039), (((v5308 == 1) ? 0x1 : 0x0) & ((v5382 == 1) ? 0x1 : 0x0)))
  t219 = concat(extract<63:8>(v7039), ((((v5308 == 1) ? 0x1 : 0x0) & ((v5382 == 1) ? 0x1 : 0x0)) & ((v5236 == 1) ? 0x1 : 0x0)))
  t220 = zext<?>(v7071)
  t221 = zext<?>(v7074)
  t222 = (v7086 + v5439)
  t223 = (v7109 - v7102)
  t224 = (v7111 * v7075)
  t225 = concat(extract<63:8>(v7075), ((v5772 == 1) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v7075), (((v5772 == 1) ? 0x1 : 0x0) & ((v5846 == 1) ? 0x1 : 0x0)))
  t227 = concat(extract<63:8>(v7075), ((((v5772 == 1) ? 0x1 : 0x0) & ((v5846 == 1) ? 0x1 : 0x0)) & ((v5698 == 1) ? 0x1 : 0x0)))
  t228 = zext<?>(v7140)
  t229 = (v7119 + v7102)
  t230 = (v7157 - v7119)
  t231 = (v7197 + v5905)
  t232 = zext<?>(v7222)
  t233 = (v7205 >> 0x8)
  t234 = (v7225 - v7215)
  t235 = (v7269 >> 0x30)
  t236 = (v7257 >> 0x20)
  t237 = (v7094 >> 0x38)
  t238 = concat(0x4040ef, (0xfe - extract<7:0>(v7301)))
  t239 = zext<?>(v7316)
  t240 = concat(extract<63:16>(v7317), 0x0)
  t241 = concat(extract<63:8>(v7223), (extract<7:0>(v7205) - extract<7:0>(v7301)))
  t242 = zext<?>(v7331)
  t243 = zext<?>(v7342)
  t244 = concat(extract<63:16>(v7343), 0x0)
  t245 = concat(extract<63:8>(v7345), extract<7:0>((v7319 + v7301)))
  t246 = (v7441 * v5613)
  t247 = (v7431 - v7449)
  t248 = (v7463 + v7461)
  t249 = (v7493 + v7449)
  t250 = (v7517 + v7509)
  t251 = (v7519 + v6033)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2809)
  t337 = extract<55:48>(v2809)
  t338 = extract<47:40>(v2809)
  t339 = extract<39:32>(v2809)
  t340 = extract<31:24>(v2809)
  t341 = extract<23:16>(v2809)
  t342 = extract<15:8>(v2809)
  t343 = extract<63:56>(v2835)
  t344 = extract<55:48>(v2835)
  t345 = extract<47:40>(v2835)
  t346 = extract<39:32>(v2835)
  t347 = extract<31:24>(v2835)
  t348 = extract<23:16>(v2835)
  t349 = extract<15:8>(v2835)
  t350 = (extract<31:0>(v2885) + extract<31:0>(v2878))
  t351 = (v2826 - v2852)
  t352 = (v2869 - v2852)
  t353 = ((extract<31:0>(v2916) + v2892) + zext<?>(v2922))
  t354 = extract<63:56>(v3081)
  t355 = extract<55:48>(v3081)
  t356 = extract<47:40>(v3081)
  t357 = extract<39:32>(v3081)
  t358 = extract<31:24>(v3081)
  t359 = extract<23:16>(v3081)
  t360 = extract<15:8>(v3081)
  t361 = extract<63:56>(v3100)
  t362 = extract<55:48>(v3100)
  t363 = extract<47:40>(v3100)
  t364 = extract<39:32>(v3100)
  t365 = extract<31:24>(v3100)
  t366 = extract<23:16>(v3100)
  t367 = extract<15:8>(v3100)
  t368 = extract<63:56>(v3136)
  t369 = extract<55:48>(v3136)
  t370 = extract<47:40>(v3136)
  t371 = extract<39:32>(v3136)
  t372 = extract<31:24>(v3136)
  t373 = extract<23:16>(v3136)
  t374 = extract<15:8>(v3136)
  t375 = extract<63:56>(v3149)
  t376 = extract<55:48>(v3149)
  t377 = extract<47:40>(v3149)
  t378 = extract<39:32>(v3149)
  t379 = extract<31:24>(v3149)
  t380 = extract<23:16>(v3149)
  t381 = extract<15:8>(v3149)
  t382 = extract<63:56>(v3164)
  t383 = extract<55:48>(v3164)
  t384 = extract<47:40>(v3164)
  t385 = extract<39:32>(v3164)
  t386 = extract<31:24>(v3164)
  t387 = extract<23:16>(v3164)
  t388 = extract<15:8>(v3164)
  t389 = extract<63:56>(v3203)
  t390 = extract<55:48>(v3203)
  t391 = extract<47:40>(v3203)
  t392 = extract<39:32>(v3203)
  t393 = extract<31:24>(v3203)
  t394 = extract<23:16>(v3203)
  t395 = extract<15:8>(v3203)
  t396 = extract<63:56>(v4698)
  t397 = extract<55:48>(v4698)
  t398 = extract<47:40>(v4698)
  t399 = extract<39:32>(v4698)
  t400 = extract<31:24>(v4698)
  t401 = extract<23:16>(v4698)
  t402 = extract<15:8>(v4698)
  t403 = ((v4828 == 1) ? 0x1 : 0x0)
  t404 = extract<31:0>(v4830)
  t405 = extract<63:56>(v4901)
  t406 = extract<55:48>(v4901)
  t407 = extract<47:40>(v4901)
  t408 = extract<39:32>(v4901)
  t409 = extract<31:24>(v4901)
  t410 = extract<23:16>(v4901)
  t411 = extract<15:8>(v4901)
  t412 = (extract<31:0>(v4935) & 0x1)
  t413 = (v5221 - v5228)
  t414 = ((v5236 == 1) ? 0x1 : 0x0)
  t415 = (v5293 - v5300)
  t416 = ((v5308 == 1) ? 0x1 : 0x0)
  t417 = (v5367 - v5374)
  t418 = ((v5382 == 1) ? 0x1 : 0x0)
  t419 = extract<63:56>(v5439)
  t420 = extract<55:48>(v5439)
  t421 = extract<47:40>(v5439)
  t422 = extract<39:32>(v5439)
  t423 = extract<31:24>(v5439)
  t424 = extract<23:16>(v5439)
  t425 = extract<15:8>(v5439)
  t426 = ((((v5308 == 1) ? 0x1 : 0x0) & ((v5236 == 1) ? 0x1 : 0x0)) & ((v5382 == 1) ? 0x1 : 0x0))
  t427 = zext<?>(v5601)
  t428 = extract<31:24>(v5602)
  t429 = extract<23:16>(v5602)
  t430 = extract<15:8>(v5602)
  t431 = (v5602 & 0x1)
  t432 = extract<63:56>(v5613)
  t433 = extract<55:48>(v5613)
  t434 = extract<47:40>(v5613)
  t435 = extract<39:32>(v5613)
  t436 = extract<31:24>(v5612)
  t437 = extract<23:16>(v5612)
  t438 = extract<15:8>(v5612)
  t439 = (v5683 - v5690)
  t440 = ((v5698 == 1) ? 0x1 : 0x0)
  t441 = (v5757 - v5764)
  t442 = ((v5772 == 1) ? 0x1 : 0x0)
  t443 = (v5831 - v5838)
  t444 = ((v5846 == 1) ? 0x1 : 0x0)
  t445 = extract<63:56>(v5905)
  t446 = extract<55:48>(v5905)
  t447 = extract<47:40>(v5905)
  t448 = extract<39:32>(v5905)
  t449 = extract<31:24>(v5905)
  t450 = extract<23:16>(v5905)
  t451 = extract<15:8>(v5905)
  t452 = ((((v5772 == 1) ? 0x1 : 0x0) & ((v5698 == 1) ? 0x1 : 0x0)) & ((v5846 == 1) ? 0x1 : 0x0))
  t453 = zext<?>(v6007)
  t454 = extract<31:24>(v6008)
  t455 = extract<23:16>(v6008)
  t456 = extract<15:8>(v6008)
  t457 = extract<63:56>(v6033)
  t458 = extract<55:48>(v6033)
  t459 = extract<47:40>(v6033)
  t460 = extract<39:32>(v6033)
  t461 = extract<31:24>(v6033)
  t462 = extract<23:16>(v6033)
  t463 = extract<15:8>(v6033)
  t464 = (0x60 | extract<31:0>(v6086))
  t465 = (v6079 - v3304)
  t466 = ((0x60 + extract<31:0>(v6086)) + zext<?>(v6107))
  t467 = (v6079 - v6122)
  t468 = (v6113 - (v6097 + zext<?>(v6131)))
  t469 = extract<63:56>(v6311)
  t470 = extract<55:48>(v6311)
  t471 = extract<47:40>(v6311)
  t472 = extract<39:32>(v6311)
  t473 = extract<31:24>(v6311)
  t474 = extract<23:16>(v6311)
  t475 = extract<15:8>(v6311)
  t476 = extract<63:56>(v6412)
  t477 = extract<55:48>(v6412)
  t478 = extract<47:40>(v6412)
  t479 = extract<39:32>(v6412)
  t480 = extract<31:0>(v6537)
  t481 = extract<63:56>(v6542)
  t482 = extract<55:48>(v6542)
  t483 = extract<47:40>(v6542)
  t484 = extract<39:32>(v6542)
  t485 = extract<15:8>((0xda * zext<?>((v5601 & v2980))))
  t486 = extract<31:0>(v6557)
  t487 = extract<63:56>(v6609)
  t488 = extract<55:48>(v6609)
  t489 = extract<47:40>(v6609)
  t490 = extract<39:32>(v6609)
  t491 = extract<31:24>(v6609)
  t492 = extract<23:16>(v6609)
  t493 = extract<15:8>(v6609)
  t494 = extract<63:56>(v6622)
  t495 = extract<55:48>(v6622)
  t496 = extract<47:40>(v6622)
  t497 = extract<39:32>(v6622)
  t498 = extract<31:24>(v6622)
  t499 = extract<23:16>(v6622)
  t500 = extract<15:8>(v6622)
  t501 = extract<63:56>(v6455)
  t502 = extract<55:48>(v6455)
  t503 = extract<47:40>(v6455)
  t504 = extract<39:32>(v6455)
  t505 = extract<31:24>(v6455)
  t506 = extract<23:16>(v6455)
  t507 = extract<15:8>(v6455)
  t508 = (v6646 & extract<31:0>(v6479))
  t509 = (0x1 | v6649)
  t510 = (0x1 | v6666)
  t511 = extract<63:56>(v6723)
  t512 = extract<55:48>(v6723)
  t513 = extract<47:40>(v6723)
  t514 = extract<39:32>(v6723)
  t515 = extract<31:24>(v6723)
  t516 = extract<23:16>(v6723)
  t517 = extract<15:8>(v6723)
  t518 = extract<63:56>(v6904)
  t519 = extract<55:48>(v6904)
  t520 = extract<47:40>(v6904)
  t521 = extract<39:32>(v6904)
  t522 = extract<31:24>(v6904)
  t523 = extract<23:16>(v6904)
  t524 = extract<15:8>(v6904)
  t525 = extract<63:56>(v6953)
  t526 = extract<55:48>(v6953)
  t527 = extract<47:40>(v6953)
  t528 = extract<39:32>(v6953)
  t529 = extract<31:24>(v6953)
  t530 = extract<23:16>(v6953)
  t531 = extract<15:8>(v6953)
  t532 = extract<63:56>(v6997)
  t533 = extract<55:48>(v6997)
  t534 = extract<47:40>(v6997)
  t535 = extract<39:32>(v6997)
  t536 = extract<31:24>(v6997)
  t537 = extract<23:16>(v6997)
  t538 = extract<15:8>(v6997)
  t539 = extract<63:56>(v7020)
  t540 = extract<55:48>(v7020)
  t541 = extract<47:40>(v7020)
  t542 = extract<39:32>(v7020)
  t543 = extract<31:24>(v7020)
  t544 = extract<23:16>(v7020)
  t545 = extract<15:8>(v7020)
  t546 = extract<31:0>((v7039 + v6491))
  t547 = ((((v5308 == 1) ? 0x1 : 0x0) & ((v5382 == 1) ? 0x1 : 0x0)) & ((v5236 == 1) ? 0x1 : 0x0))
  t548 = zext<?>(v7070)
  t549 = (v7071 & 0x1)
  t550 = ((((v5772 == 1) ? 0x1 : 0x0) & ((v5846 == 1) ? 0x1 : 0x0)) & ((v5698 == 1) ? 0x1 : 0x0))
  t551 = zext<?>(v7139)
  t552 = extract<31:0>(v7205)
  t553 = extract<7:0>(v7271)
  t554 = extract<31:24>(v7257)
  t555 = extract<23:16>(v7257)
  t556 = extract<15:8>(v7257)
  t557 = extract<7:0>(v7257)
  t558 = extract<31:0>(v7257)
  t559 = extract<15:8>(v7289)
  t560 = extract<7:0>(v7289)
  t561 = extract<15:0>(v7289)
  t562 = extract<31:0>(v7308)
  t563 = extract<31:0>((v7319 + v7301))
  t564 = extract<31:0>(v7334)
  t565 = extract<7:0>(v7595)
  t566 = (0x2 * extract<7:0>(v7595))
  t567 = (0x3 * extract<7:0>(v7595))
  t568 = (0x4 * extract<7:0>(v7595))
  t569 = (0x5 * extract<7:0>(v7595))
  t570 = (0x6 * extract<7:0>(v7595))
  t571 = (0x7 * extract<7:0>(v7595))
  t572 = (0x8 * extract<7:0>(v7595))
  t573 = (0x9 * extract<7:0>(v7595))
  t574 = (0xa * extract<7:0>(v7595))
  t575 = (0xb * extract<7:0>(v7595))
  t576 = (0xc * extract<7:0>(v7595))
  t577 = (0xd * extract<7:0>(v7595))
  t578 = (0xe * extract<7:0>(v7595))
  t579 = (0xf * extract<7:0>(v7595))
  t580 = (0x10 * extract<7:0>(v7595))
  t581 = (0x11 * extract<7:0>(v7595))
  t582 = (0x12 * extract<7:0>(v7595))
  t583 = (0x13 * extract<7:0>(v7595))
  t584 = (0x14 * extract<7:0>(v7595))
  t585 = (0x15 * extract<7:0>(v7595))
  t586 = (0x16 * extract<7:0>(v7595))
  t587 = (0x17 * extract<7:0>(v7595))
  t588 = (0x18 * extract<7:0>(v7595))
  t589 = (0x19 * extract<7:0>(v7595))
  t590 = (0x1a * extract<7:0>(v7595))
  t591 = (0x1b * extract<7:0>(v7595))
  t592 = (0x1c * extract<7:0>(v7595))
  t593 = (0x1d * extract<7:0>(v7595))
  t594 = (0x1e * extract<7:0>(v7595))
  t595 = (0x1f * extract<7:0>(v7595))
  t596 = (0x20 * extract<7:0>(v7595))
  t597 = (0x21 * extract<7:0>(v7595))
  t598 = (0x22 * extract<7:0>(v7595))
  t599 = (0x23 * extract<7:0>(v7595))
  t600 = (0x24 * extract<7:0>(v7595))
  t601 = (0x25 * extract<7:0>(v7595))
  t602 = (0x26 * extract<7:0>(v7595))
  t603 = (0x27 * extract<7:0>(v7595))
  t604 = (0x28 * extract<7:0>(v7595))
  t605 = (0x29 * extract<7:0>(v7595))
  t606 = (0x2a * extract<7:0>(v7595))
  t607 = (0x2b * extract<7:0>(v7595))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d8a56a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416559e9: mov rbp, rsp
    rbp = v2783;

    // 0x1416559f3: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1416559fb: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141655a03: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141655a1c: mov rax, r15
    rax = v2805;

    // 0x141655a1f: and rax, r10
    rax = t1;

    // 0x141655a2c: imul r8, rdx
    r8 = t2;

    // 0x141655a37: lea rsi, [r8 + r15]
    rsi = t3;

    // 0x141655a3b: and rsi, r10
    rsi = t4;

    // 0x141655a3e: lea rdi, [r8 + r15]
    rdi = t3;

    // 0x141655a42: add rdi, 0x1e8
    rdi = t5;

    // 0x141655a49: and rdi, r10
    rdi = t6;

    // 0x141655a4c: mov rdx, r15
    rdx = v2805;

    // 0x141655a4f: shr rdx, 0x28
    rdx = t7;

    // 0x141655a53: shr r8, 0x28
    r8 = t8;

    // 0x141655a57: add r8d, edx
    r8 = t9;

    // 0x141655a5f: seta dl
    rdx = t10;

    // 0x141655a62: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141655a6d: adc edx, r8d
    rdx = t11;

    // 0x141655a70: shl rdx, 0x28
    rdx = t12;

    // 0x141655a74: or rdx, rdi
    rdx = t13;

    // 0x141655a8a: mov rdi, rsi
    rdi = v2968;

    // 0x141655ac6: or rsi, rdi
    rsi = v2970;

    // 0x141655ad0: mov r14, rcx
    r14 = v2807;

    // 0x141655ad6: sub r8, rdx
    r8 = t14;

    // 0x141655ad9: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141655af2: imul rax, rdi
    rax = t15;

    // 0x141655af6: add rax, qword ptr [r12 + 0x170]
    rax = t16;

    // 0x141655b05: imul r8, rsi
    r8 = v3073;

    // 0x141655b09: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141655b14: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141655b1d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141655b2b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141655b37: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141655b46: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141655b55: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141655b61: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141655b9e: mov rcx, rdi
    rcx = v3162;

    // 0x141655ba4: lea rsi, [rax + rdi]
    rsi = v3162;

    // 0x141655bde: mov r8, rax
    r8 = v3370;

    // 0x141655be1: mov rsi, rax
    rsi = v3370;

    // 0x141655beb: mov rcx, r8
    rcx = v3390;

    // 0x141655bf2: mov r13, r8
    r13 = v3390;

    // 0x141655c06: mov rbx, rax
    rbx = v3370;

    // 0x141655c10: mov rcx, rbx
    rcx = v3430;

    // 0x141655c17: mov r11, rbx
    r11 = v3430;

    // 0x141655c5a: mov rdi, rsi
    rdi = v3381;

    // 0x141655c64: mov rcx, rdi
    rcx = v3545;

    // 0x141655c6b: mov r10, rdi
    r10 = v3545;

    // 0x141655cab: mov rcx, rsi
    rcx = v3636;

    // 0x141655cb2: mov r11, rsi
    r11 = v3636;

    // 0x141655d03: add rcx, rax
    rcx = v3757;

    // 0x141655d10: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2918;

    // 0x141655d1a: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3765;

    // 0x141655d2f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2968;

    // 0x141655d33: imul r11, rdi
    r11 = v3806;

    // 0x141655d49: mov r14, rdx
    r14 = v3775;

    // 0x141655d4f: mov r10, rcx
    r10 = v3847;

    // 0x141655d56: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3190;

    // 0x141655d5d: mov rsi, r9
    rsi = v3862;

    // 0x141655d6e: mov rax, rsi
    rax = v3866;

    // 0x141655d74: mov rcx, rax
    rcx = v3877;

    // 0x141655dc5: add rax, rcx
    rax = v3882;

    // 0x141655dd7: add r9, r9
    r9 = v3988;

    // 0x141655de4: add rcx, rax
    rcx = v4003;

    // 0x141655de7: mov r10, rcx
    r10 = v4005;

    // 0x141655dea: sub rcx, r9
    rcx = v4005;

    // 0x141655dfa: mov r11, rax
    r11 = v3970;

    // 0x141655e0e: mov r9, rax
    r9 = v3970;

    // 0x141655e4c: mov rax, r11
    rax = v4145;

    // 0x141655e6c: imul rcx, rdi
    rcx = v4183;

    // 0x141655e84: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3216;

    // 0x141655e8b: mov r10, rdx
    r10 = v4226;

    // 0x141655e95: mov rcx, r10
    rcx = v4237;

    // 0x141655e9c: mov rsi, r10
    rsi = v4237;

    // 0x141655eb0: mov rax, rdx
    rax = v4226;

    // 0x141655eb3: mov rbx, rdx
    rbx = v4226;

    // 0x141655ebd: mov rcx, rax
    rcx = v4279;

    // 0x141655ec4: mov rdx, rax
    rdx = v4279;

    // 0x141655ef6: mov rsi, rbx
    rsi = v4270;

    // 0x141655f00: mov rcx, rsi
    rcx = v4358;

    // 0x141655f07: mov rdi, rsi
    rdi = v4358;

    // 0x141655f32: mov rdi, rbx
    rdi = v4270;

    // 0x141655f3c: mov rcx, rdi
    rcx = v4425;

    // 0x141655f43: mov r10, rdi
    r10 = v4425;

    // 0x141655f77: mov rdi, rbx
    rdi = v4270;

    // 0x141655f81: mov rcx, rdi
    rcx = v4508;

    // 0x141655f88: mov r10, rdi
    r10 = v4508;

    // 0x141655f8f: shr r10, cl
    r10 = v4523;

    // 0x141655fb4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3149;

    // 0x141655fb8: mov r10, rsi
    r10 = v4585;

    // 0x141655fbb: xor r10, r8
    r10 = t17;

    // 0x141655fbe: imul r10, r8
    r10 = t18;

    // 0x141655fc2: mov rcx, r10
    rcx = v4596;

    // 0x141655fc5: shr rcx, 0x3c
    rcx = t19;

    // 0x141655fc9: mov rdx, r10
    rdx = v4596;

    // 0x141655fcc: shr rdx, 0x20
    rdx = t20;

    // 0x141655fd0: shr rdx, cl
    rdx = t21;

    // 0x141655fdd: mov r9, rsi
    r9 = v4585;

    // 0x141655fe0: mov r11, rsi
    r11 = v4585;

    // 0x141655fe3: xor r9, rdi
    r9 = t22;

    // 0x141655fe6: imul r9, rdi
    r9 = t23;

    // 0x141655fea: mov rcx, r9
    rcx = v4638;

    // 0x141655fed: shr rcx, 0x3c
    rcx = t24;

    // 0x141655ff1: mov rsi, r9
    rsi = v4638;

    // 0x141655ff4: shr rsi, 0x20
    rsi = t25;

    // 0x141655ff8: shr rsi, cl
    rsi = t26;

    // 0x141655ffb: xor rdx, r10
    rdx = t27;

    // 0x141655ffe: imul rdx, r8
    rdx = t28;

    // 0x141656002: xor rsi, r9
    rsi = t29;

    // 0x141656005: imul rsi, rdi
    rsi = t30;

    // 0x141656009: xor rdx, rsi
    rdx = t31;

    // 0x141656016: xor rcx, rdx
    rcx = t32;

    // 0x141656019: mov rbx, rcx
    rbx = v4698;

    // 0x14165602d: mov r10, r11
    r10 = v4629;

    // 0x141656030: mov rdi, r11
    rdi = v4629;

    // 0x141656033: xor rdi, rdx
    rdi = t33;

    // 0x141656036: imul rdi, rdx
    rdi = t34;

    // 0x14165603a: mov rcx, rdi
    rcx = v4731;

    // 0x14165603d: shr rcx, 0x3c
    rcx = t35;

    // 0x141656041: mov r9, rdi
    r9 = v4731;

    // 0x141656044: shr r9, 0x20
    r9 = t36;

    // 0x141656048: shr r9, cl
    r9 = t37;

    // 0x14165604b: xor r9, rdi
    r9 = t38;

    // 0x14165604e: imul r9, rdx
    r9 = t39;

    // 0x141656055: mov r11, qword ptr [rbp - 0x18]
    r11 = v3000;

    // 0x14165606a: sub rdx, rax
    rdx = v4793;

    // 0x14165606d: imul rdx, rcx
    rdx = v4795;

    // 0x141656071: xor r9, rsi
    r9 = t40;

    // 0x141656080: xor r8, r9
    r8 = t41;

    // 0x141656083: sete cl
    rcx = t42;

    // 0x141656093: mov r9, r10
    r9 = v4720;

    // 0x141656096: mov r12, r10
    r12 = v4720;

    // 0x141656099: xor r9, rdi
    r9 = t43;

    // 0x14165609c: imul r9, rdi
    r9 = t44;

    // 0x1416560a0: mov rcx, r9
    rcx = v4852;

    // 0x1416560a3: shr rcx, 0x3c
    rcx = t45;

    // 0x1416560a7: mov r10, r9
    r10 = v4852;

    // 0x1416560aa: shr r10, 0x20
    r10 = t46;

    // 0x1416560ae: shr r10, cl
    r10 = t47;

    // 0x1416560b1: xor r10, r9
    r10 = t48;

    // 0x1416560b4: imul r10, rdi
    r10 = t49;

    // 0x1416560b8: xor r10, rsi
    r10 = t50;

    // 0x1416560c5: xor rcx, r10
    rcx = t51;

    // 0x1416560cf: or r8, rbx
    r8 = t52;

    // 0x1416560d2: or r8, rcx
    r8 = t53;

    // 0x1416560da: setne cl
    rcx = t54;

    // 0x1416560dd: and ecx, r11d
    rcx = t55;

    // 0x1416560e6: mov r9, rcx
    r9 = v4952;

    // 0x1416560fa: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3381;

    // 0x141656105: mov rcx, rdi
    rcx = v4983;

    // 0x14165610c: mov r8, rdi
    r8 = v4983;

    // 0x141656127: add rdx, rax
    rdx = v4803;

    // 0x14165612a: mov rax, r8
    rax = v5023;

    // 0x141656147: mov r8, r15
    r8 = v2805;

    // 0x14165614a: xor r8, rax
    r8 = t56;

    // 0x14165614d: imul r8, rax
    r8 = t57;

    // 0x141656151: mov rcx, r8
    rcx = v5080;

    // 0x141656154: shr rcx, 0x3c
    rcx = t58;

    // 0x141656158: mov rdi, r8
    rdi = v5080;

    // 0x14165615b: shr rdi, 0x20
    rdi = t59;

    // 0x14165615f: shr rdi, cl
    rdi = t60;

    // 0x141656166: add r10, rdx
    r10 = v5041;

    // 0x141656169: xor rdi, r8
    rdi = t61;

    // 0x14165616c: imul rdi, rax
    rdi = t62;

    // 0x14165617a: mov rdx, r15
    rdx = v2805;

    // 0x14165617d: xor rdx, rax
    rdx = t63;

    // 0x141656180: imul rdx, rax
    rdx = t64;

    // 0x141656184: mov rcx, rdx
    rcx = v5143;

    // 0x141656187: shr rcx, 0x3c
    rcx = t65;

    // 0x14165618b: mov r8, rdx
    r8 = v5143;

    // 0x14165618e: shr r8, 0x20
    r8 = t66;

    // 0x141656192: shr r8, cl
    r8 = t67;

    // 0x141656195: xor r8, rdx
    r8 = t68;

    // 0x141656198: imul r8, rax
    r8 = t69;

    // 0x14165619f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2968;

    // 0x1416561bc: imul r11, rax
    r11 = v5196;

    // 0x1416561c0: xor r8, rdi
    r8 = t70;

    // 0x1416561de: mov r8, r15
    r8 = v2805;

    // 0x1416561e1: xor r8, rax
    r8 = t71;

    // 0x1416561e4: imul r8, rax
    r8 = t72;

    // 0x1416561e8: mov rcx, r8
    rcx = v5253;

    // 0x1416561eb: shr rcx, 0x3c
    rcx = t73;

    // 0x1416561ef: mov r9, r8
    r9 = v5253;

    // 0x1416561f2: shr r9, 0x20
    r9 = t74;

    // 0x1416561f6: shr r9, cl
    r9 = t75;

    // 0x1416561f9: xor r9, r8
    r9 = t76;

    // 0x1416561fc: imul r9, rax
    r9 = t77;

    // 0x141656200: xor r9, rdi
    r9 = t78;

    // 0x141656210: sete r14b
    r14 = t79;

    // 0x141656222: mov r8, r15
    r8 = v2805;

    // 0x141656225: xor r8, rax
    r8 = t80;

    // 0x141656228: imul r8, rax
    r8 = t81;

    // 0x14165622c: mov rcx, r8
    rcx = v5327;

    // 0x14165622f: shr rcx, 0x3c
    rcx = t82;

    // 0x141656233: mov r9, r8
    r9 = v5327;

    // 0x141656236: shr r9, 0x20
    r9 = t83;

    // 0x14165623a: shr r9, cl
    r9 = t84;

    // 0x14165623d: xor r9, r8
    r9 = t85;

    // 0x141656240: imul r9, rax
    r9 = t86;

    // 0x141656244: xor r9, rdi
    r9 = t87;

    // 0x141656254: sete dl
    rdx = t88;

    // 0x141656264: xor r15, rax
    r15 = t89;

    // 0x141656267: imul r15, rax
    r15 = t90;

    // 0x14165626b: mov rcx, r15
    rcx = v5399;

    // 0x14165626e: shr rcx, 0x3c
    rcx = t91;

    // 0x141656272: mov r8, r15
    r8 = v5399;

    // 0x141656275: shr r8, 0x20
    r8 = t92;

    // 0x141656279: shr r8, cl
    r8 = t93;

    // 0x14165627c: xor r8, r15
    r8 = t94;

    // 0x14165627f: imul r8, rax
    r8 = t95;

    // 0x141656283: xor r8, rdi
    r8 = t96;

    // 0x14165628d: mov rax, r8
    rax = v5439;

    // 0x141656290: sub rax, r10
    rax = t97;

    // 0x141656293: sub rax, r11
    rax = t98;

    // 0x1416562a0: mov r15, r12
    r15 = v4843;

    // 0x1416562a3: xor r15, r9
    r15 = t99;

    // 0x1416562a6: imul r15, r9
    r15 = t100;

    // 0x1416562aa: mov rcx, r15
    rcx = v5486;

    // 0x1416562ad: shr rcx, 0x3c
    rcx = t101;

    // 0x1416562b1: mov r8, r15
    r8 = v5486;

    // 0x1416562b4: shr r8, 0x20
    r8 = t102;

    // 0x1416562b8: shr r8, cl
    r8 = t103;

    // 0x1416562c5: add rdi, rax
    rdi = t104;

    // 0x1416562c8: xor r8, r15
    r8 = t105;

    // 0x1416562cb: imul r8, r9
    r8 = t106;

    // 0x1416562d9: mov r9, r12
    r9 = v4843;

    // 0x1416562dc: xor r9, rax
    r9 = t107;

    // 0x1416562df: imul r9, rax
    r9 = t108;

    // 0x1416562e3: mov rcx, r9
    rcx = v5547;

    // 0x1416562e6: shr rcx, 0x3c
    rcx = t109;

    // 0x1416562ea: mov r13, r9
    r13 = v5547;

    // 0x1416562ed: shr r13, 0x20
    r13 = t110;

    // 0x1416562f1: shr r13, cl
    r13 = t111;

    // 0x1416562f4: xor r13, r9
    r13 = t112;

    // 0x1416562f7: imul r13, rax
    r13 = t113;

    // 0x1416562fb: and r14b, byte ptr [rbp - 0xc]
    r14 = t114;

    // 0x1416562ff: and r14b, dl
    r14 = t115;

    // 0x141656302: movzx eax, r14b
    rax = t116;

    // 0x141656309: and eax, ebx
    rax = t117;

    // 0x141656312: imul rdi, rax
    rdi = t118;

    // 0x141656316: mov rax, qword ptr [rbp - 0x20]
    rax = v2918;

    // 0x14165631f: lea r15, [r11 + rdi]
    r15 = t119;

    // 0x141656323: add r15, r10
    r15 = t120;

    // 0x141656330: sub rdx, r15
    rdx = t121;

    // 0x14165633e: xor r8, r13
    r8 = t122;

    // 0x14165634e: sete r14b
    r14 = t123;

    // 0x141656360: mov rax, r12
    rax = v4843;

    // 0x141656363: xor rax, r8
    rax = t124;

    // 0x141656366: imul rax, r8
    rax = t125;

    // 0x14165636a: mov rcx, rax
    rcx = v5717;

    // 0x14165636d: shr rcx, 0x3c
    rcx = t126;

    // 0x141656371: mov r9, rax
    r9 = v5717;

    // 0x141656374: shr r9, 0x20
    r9 = t127;

    // 0x141656378: shr r9, cl
    r9 = t128;

    // 0x14165637b: xor r9, rax
    r9 = t129;

    // 0x14165637e: imul r9, r8
    r9 = t130;

    // 0x141656382: xor r9, r13
    r9 = t131;

    // 0x141656392: sete bl
    rbx = t132;

    // 0x1416563a2: mov r8, r12
    r8 = v4843;

    // 0x1416563a5: xor r8, rax
    r8 = t133;

    // 0x1416563a8: imul r8, rax
    r8 = t134;

    // 0x1416563ac: mov rcx, r8
    rcx = v5791;

    // 0x1416563af: shr rcx, 0x3c
    rcx = t135;

    // 0x1416563b3: mov r9, r8
    r9 = v5791;

    // 0x1416563b6: shr r9, 0x20
    r9 = t136;

    // 0x1416563ba: shr r9, cl
    r9 = t137;

    // 0x1416563bd: xor r9, r8
    r9 = t138;

    // 0x1416563c0: imul r9, rax
    r9 = t139;

    // 0x1416563c4: xor r9, r13
    r9 = t140;

    // 0x1416563d4: sete r8b
    r8 = t141;

    // 0x1416563e6: mov rax, r12
    rax = v4843;

    // 0x1416563e9: xor rax, rsi
    rax = t142;

    // 0x1416563ec: imul rax, rsi
    rax = t143;

    // 0x1416563f0: mov rcx, rax
    rcx = v5865;

    // 0x1416563f3: shr rcx, 0x3c
    rcx = t144;

    // 0x1416563f7: mov r9, rax
    r9 = v5865;

    // 0x1416563fa: shr r9, 0x20
    r9 = t145;

    // 0x1416563fe: shr r9, cl
    r9 = t146;

    // 0x141656401: xor r9, rax
    r9 = t147;

    // 0x141656404: imul r9, rsi
    r9 = t148;

    // 0x141656408: xor r9, r13
    r9 = t149;

    // 0x141656412: sub r9, r10
    r9 = t150;

    // 0x141656415: sub r9, r11
    r9 = t151;

    // 0x141656418: sub r9, rdi
    r9 = t152;

    // 0x14165641b: sub r9, rdx
    r9 = v5939;

    // 0x141656428: add rcx, r9
    rcx = t153;

    // 0x14165642b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3123;

    // 0x141656432: add r15, rdi
    r15 = t154;

    // 0x141656435: add r15, rdx
    r15 = v5967;

    // 0x141656442: add rdx, r15
    rdx = t155;

    // 0x141656445: and bl, r14b
    rbx = t156;

    // 0x141656448: and bl, r8b
    rbx = t157;

    // 0x14165644b: movzx eax, bl
    rax = t158;

    // 0x141656451: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3847;

    // 0x14165645b: mov r15, rax
    r15 = v6020;

    // 0x14165645e: add rdx, rcx
    rdx = v5985;

    // 0x141656465: mov r8, qword ptr [rbp - 0x30]
    r8 = v3203;

    // 0x141656469: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3291;

    // 0x141656470: lea rax, [rcx + r8]
    rax = t159;

    // 0x141656474: or rcx, r8
    rcx = t160;

    // 0x141656477: mov rdx, rcx
    rdx = v6058;

    // 0x14165647a: mov rcx, rax
    rcx = v6056;

    // 0x14165647d: sub rax, rdx
    rax = t161;

    // 0x14165648a: and rcx, r10
    rcx = t162;

    // 0x14165648d: shr r8, 0x28
    r8 = t163;

    // 0x141656491: mov r9, qword ptr [rbp - 0x120]
    r9 = v3344;

    // 0x14165649b: or edx, r8d
    rdx = t164;

    // 0x1416564a5: adc r9d, r8d
    r9 = t165;

    // 0x1416564a8: and rax, r10
    rax = t166;

    // 0x1416564ae: sbb r9d, edx
    r9 = t167;

    // 0x1416564b1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3903;

    // 0x1416564b8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3930;

    // 0x1416564bf: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4205;

    // 0x1416564ca: shl r9, 0x28
    r9 = t168;

    // 0x1416564ce: or r9, rax
    r9 = t169;

    // 0x1416564d1: mov r8, qword ptr [rbp - 0x20]
    r8 = v2918;

    // 0x1416564da: mov r10, qword ptr [rbp - 0x28]
    r10 = v3136;

    // 0x1416564de: sub r10, r9
    r10 = t170;

    // 0x1416564e9: or r12, qword ptr [rbp - 0xb0]
    r12 = v3041;

    // 0x1416564f0: mov r11, qword ptr [rbp - 0x98]
    r11 = v4952;

    // 0x1416564f7: mov rax, r11
    rax = v6209;

    // 0x1416564fa: or rax, r12
    rax = v6202;

    // 0x141656501: mov r13, qword ptr [rbp - 0x88]
    r13 = v5613;

    // 0x141656508: mov rcx, r13
    rcx = v6224;

    // 0x14165650b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5204;

    // 0x141656512: or rcx, rsi
    rcx = t171;

    // 0x141656515: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3081;

    // 0x14165651c: sub rdx, r9
    rdx = t172;

    // 0x14165651f: sub rdx, rax
    rdx = v6239;

    // 0x141656522: imul rdx, rcx
    rdx = t173;

    // 0x141656526: lea rcx, [rax + r9]
    rcx = v6170;

    // 0x14165652a: sub r10, rax
    r10 = v6185;

    // 0x14165652d: add rcx, rdx
    rcx = t174;

    // 0x141656530: mov rax, r10
    rax = v6261;

    // 0x141656533: sub rax, rdx
    rax = t175;

    // 0x141656536: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5666;

    // 0x14165653a: or r15, rdx
    r15 = v6287;

    // 0x141656545: add rax, rcx
    rax = v6269;

    // 0x14165655f: mov rax, qword ptr [rbp - 0x48]
    rax = v3381;

    // 0x14165656a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3149;

    // 0x14165656e: sub rax, rcx
    rax = t176;

    // 0x141656571: imul rax, qword ptr [rbp - 0x60]
    rax = v6364;

    // 0x141656576: sub r9, rcx
    r9 = t177;

    // 0x141656579: sub r9, rax
    r9 = t178;

    // 0x141656580: add r9, rax
    r9 = v6372;

    // 0x141656583: add rcx, r9
    rcx = t179;

    // 0x141656586: or r15, r13
    r15 = v6224;

    // 0x14165658d: mov r10, r13
    r10 = v6224;

    // 0x141656590: mov r13, r15
    r13 = v6412;

    // 0x141656593: or r13, rsi
    r13 = t180;

    // 0x141656596: mov r15, rsi
    r15 = v6228;

    // 0x141656599: neg r9
    r9 = t181;

    // 0x14165659c: imul r9, r13
    r9 = t182;

    // 0x1416565a0: add r9, rcx
    r9 = t183;

    // 0x1416565a5: mov rax, qword ptr [rbp - 0xd8]
    rax = v4901;

    // 0x1416565ac: or rax, qword ptr [rbp - 0xe0]
    rax = t184;

    // 0x1416565b3: sete cl
    rcx = t185;

    // 0x1416565e4: mov edi, dword ptr [rbp - 0x64]
    rdi = t116;

    // 0x1416565e7: and dil, byte ptr [rbp - 0x50]
    rdi = t186;

    // 0x1416565f0: mul dil
    rax = t187;

    // 0x1416565f3: mov esi, eax
    rsi = t188;

    // 0x1416565f9: mov eax, dword ptr [rbp - 0x18]
    rax = t158;

    // 0x1416565fc: and al, bl
    rax = t189;

    // 0x141656601: mov ebx, eax
    rbx = t190;

    // 0x141656603: or bl, dl
    rbx = t191;

    // 0x14165660b: sub al, sil
    rax = t192;

    // 0x141656613: mov r8, qword ptr [rbp - 0x130]
    r8 = v2673;

    // 0x14165661a: mov rax, qword ptr [rbp - 0x40]
    rax = v6033;

    // 0x141656621: mov rax, qword ptr [rbp - 0x28]
    rax = v6311;

    // 0x14165662d: mov edi, dword ptr [rbp - 0x68]
    rdi = t193;

    // 0x141656630: and edi, ecx
    rdi = t194;

    // 0x141656632: or edi, dword ptr [rbp - 0xb0]
    rdi = t194;

    // 0x14165663b: or eax, edi
    rax = t195;

    // 0x141656643: or ecx, eax
    rcx = t196;

    // 0x14165664b: or r9, r13
    r9 = v6434;

    // 0x141656658: imul rcx, r9
    rcx = t197;

    // 0x141656666: add rdi, rcx
    rdi = t198;

    // 0x141656669: imul rdi, qword ptr [rbp - 0x138]
    rdi = t199;

    // 0x141656675: mov rsi, r15
    rsi = v6441;

    // 0x141656678: or r12, r15
    r12 = v6441;

    // 0x14165667b: or r12, r10
    r12 = t200;

    // 0x14165667e: or r12, qword ptr [rbp - 0x30]
    r12 = v6747;

    // 0x141656682: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4952;

    // 0x141656689: or r12, rcx
    r12 = v6754;

    // 0x14165668c: mov rdi, r12
    rdi = v6763;

    // 0x14165669f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4775;

    // 0x1416566a3: imul rax, rdx
    rax = v6774;

    // 0x1416566bc: or rcx, rdx
    rcx = v6782;

    // 0x1416566bf: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2835;

    // 0x1416566c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v3216;

    // 0x1416566cd: sub rdx, rax
    rdx = t201;

    // 0x1416566d0: imul rdx, rcx
    rdx = v6824;

    // 0x1416566d4: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3190;

    // 0x1416566ed: add r10, rbx
    r10 = v6836;

    // 0x1416566f0: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4145;

    // 0x1416566f7: sub r12, rbx
    r12 = v6856;

    // 0x141656708: add r12, rbx
    r12 = v6858;

    // 0x14165670b: imul r12, rsi
    r12 = v6872;

    // 0x14165670f: add r10, r12
    r10 = v6880;

    // 0x141656715: imul rbx, qword ptr [rbp - 0x48]
    rbx = t202;

    // 0x14165671a: add rbx, r10
    rbx = t203;

    // 0x141656724: mov r10, qword ptr [rbp - 0x150]
    r10 = v2809;

    // 0x14165672b: sub r10, rax
    r10 = t204;

    // 0x14165672e: sub r10, rdx
    r10 = t205;

    // 0x141656731: imul r10, r13
    r10 = t206;

    // 0x141656735: add r10, rdx
    r10 = t207;

    // 0x141656738: add r10, rax
    r10 = t208;

    // 0x14165674c: mov rax, qword ptr [rbp - 0xc0]
    rax = v3081;

    // 0x141656753: imul rcx, rax
    rcx = t209;

    // 0x141656764: imul rdx, rax
    rdx = t210;

    // 0x141656768: imul rdx, r9
    rdx = t211;

    // 0x14165676c: add rdx, rcx
    rdx = t212;

    // 0x141656776: imul rdi, qword ptr [rbp - 0x140]
    rdi = t213;

    // 0x14165677e: add rdi, rcx
    rdi = t214;

    // 0x141656788: mov rax, qword ptr [rbp - 0x20]
    rax = v6542;

    // 0x14165678c: lea ecx, [rax + r11]
    rcx = t215;

    // 0x141656794: add sil, cl
    rsi = t216;

    // 0x141656797: mov al, byte ptr [rbp - 5]
    rax = t217;

    // 0x14165679a: and al, byte ptr [rbp - 4]
    rax = t218;

    // 0x14165679d: and al, byte ptr [rbp - 0xc]
    rax = t219;

    // 0x1416567a0: movzx ecx, al
    rcx = t220;

    // 0x1416567a3: and ecx, dword ptr [rbp - 0x50]
    rcx = t221;

    // 0x1416567b0: mov rax, qword ptr [rbp - 0xa0]
    rax = v3123;

    // 0x1416567ba: add r9, qword ptr [rbp - 0x100]
    r9 = t222;

    // 0x1416567c5: mov rdx, r9
    rdx = v7094;

    // 0x1416567c8: sub rdx, r11
    rdx = t223;

    // 0x1416567cb: imul rdx, rcx
    rdx = t224;

    // 0x1416567cf: mov cl, byte ptr [rbp - 2]
    rcx = t225;

    // 0x1416567d2: and cl, byte ptr [rbp - 1]
    rcx = t226;

    // 0x1416567d5: and cl, byte ptr [rbp - 3]
    rcx = t227;

    // 0x1416567d8: movzx ebx, cl
    rbx = t228;

    // 0x1416567e5: lea rdi, [rdx + r11]
    rdi = t229;

    // 0x1416567e9: sub r14, rdx
    r14 = t230;

    // 0x1416567ec: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3177;

    // 0x141656810: add r10, qword ptr [rbp - 0xe8]
    r10 = t231;

    // 0x14165681e: mov edx, r10d
    rdx = t232;

    // 0x141656821: shr r10, 8
    r10 = t233;

    // 0x141656825: sub r10, r11
    r10 = t234;

    // 0x14165682c: mov r13, qword ptr [rbp - 0x80]
    r13 = v5666;

    // 0x141656830: or rbx, r13
    rbx = v7244;

    // 0x141656837: add r14, rdi
    r14 = v7165;

    // 0x141656841: mov rax, r14
    rax = v7257;

    // 0x141656844: shr rax, 0x30
    rax = t235;

    // 0x141656856: shr r14, 0x20
    r14 = t236;

    // 0x141656862: shr r9, 0x38
    r9 = t237;

    // 0x141656866: sub cl, r9b
    rcx = t238;

    // 0x141656869: mov eax, ecx
    rax = t239;

    // 0x14165686b: mul r13b
    rax = t240;

    // 0x14165686e: sub dl, r9b
    rdx = t241;

    // 0x141656871: lea ecx, [rax + r9]
    rcx = t242;

    // 0x141656875: sub dl, al
    rdx = t241;

    // 0x141656877: mov eax, edx
    rax = t243;

    // 0x141656879: mul byte ptr [rbp - 0x18]
    rax = t244;

    // 0x14165687c: add al, cl
    rax = t245;

    // 0x141656885: add r10, r11
    r10 = v7215;

    // 0x141656888: mov rax, r10
    rax = v7361;

    // 0x1416568b3: imul rax, qword ptr [rbp - 0x60]
    rax = v7401;

    // 0x1416568b8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6784;

    // 0x1416568bc: sub rsi, r15
    rsi = v7407;

    // 0x1416568cc: imul rcx, qword ptr [rbp - 0x90]
    rcx = v7419;

    // 0x1416568e4: imul rdx, qword ptr [rbp - 0x88]
    rdx = t246;

    // 0x1416568ec: sub rsi, rdx
    rsi = t247;

    // 0x1416568ef: mov r9, rsi
    r9 = v7453;

    // 0x1416568fc: add rsi, r9
    rsi = t248;

    // 0x141656907: add rax, r15
    rax = v7477;

    // 0x14165690d: add rax, rdx
    rax = t249;

    // 0x141656910: add rax, rsi
    rax = v7501;

    // 0x14165691d: add rcx, rax
    rcx = t250;

    // 0x141656920: add rcx, qword ptr [rbp - 0x40]
    rcx = t251;

    // 0x141656924: mov r12, r8
    r12 = v6607;

    // 0x14165692e: pop rbp
    rbp = v2057;

    // 0x14043d9b3: mov rsp, r12
    rsp = v7535;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6622;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6455;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6723;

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
    rax = v6904;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6953;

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
    rbx = v6997;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7020;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043d9c3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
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
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x14043436d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d8a57b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d8a589: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141d8a59e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1416559e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141655a0b: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t336;
    *(uint8_t*)0x7fff001fece6 = t337;
    *(uint8_t*)0x7fff001fece5 = t338;
    *(uint8_t*)0x7fff001fece4 = t339;
    *(uint8_t*)0x7fff001fece3 = t340;
    *(uint8_t*)0x7fff001fece2 = t341;
    *(uint8_t*)0x7fff001fece1 = t342;
    *(uint64_t*)0x7fff001fece0 = v2809;

    // 0x141655a30: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t343;
    *(uint8_t*)0x7fff001fecee = t344;
    *(uint8_t*)0x7fff001feced = t345;
    *(uint8_t*)0x7fff001fecec = t346;
    *(uint8_t*)0x7fff001feceb = t347;
    *(uint8_t*)0x7fff001fecea = t348;
    *(uint8_t*)0x7fff001fece9 = t349;
    *(uint64_t*)0x7fff001fece8 = v2835;

    // 0x141655a57: add r8d, edx
    *(bytes<0>*)<sym> = t350;

    // 0x141655a5c: cmp rax, rsi
    *(bytes<0>*)<sym> = t351;

    // 0x141655a6a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t352;

    // 0x141655a6d: adc edx, r8d
    *(bytes<0>*)<sym> = t353;

    // 0x141655a83: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf5828d7cf7216cc;

    // 0x141655a8d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2968;

    // 0x141655a9d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x81c28d0842c15e50;

    // 0x141655aa4: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3000;

    // 0x141655ab4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x81c28d0842c15e4f;

    // 0x141655ab7: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2918;

    // 0x141655abf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3041;

    // 0x141655ae1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t354;
    *(uint8_t*)0x7fff001fed76 = t355;
    *(uint8_t*)0x7fff001fed75 = t356;
    *(uint8_t*)0x7fff001fed74 = t357;
    *(uint8_t*)0x7fff001fed73 = t358;
    *(uint8_t*)0x7fff001fed72 = t359;
    *(uint8_t*)0x7fff001fed71 = t360;
    *(uint64_t*)0x7fff001fed70 = v3081;

    // 0x141655afe: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t361;
    *(uint8_t*)0x7fff001fecf6 = t362;
    *(uint8_t*)0x7fff001fecf5 = t363;
    *(uint8_t*)0x7fff001fecf4 = t364;
    *(uint8_t*)0x7fff001fecf3 = t365;
    *(uint8_t*)0x7fff001fecf2 = t366;
    *(uint8_t*)0x7fff001fecf1 = t367;
    *(uint64_t*)0x7fff001fecf0 = v3100;

    // 0x141655b0d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xd4;
    *(uint8_t*)0x7fff001fed96 = 0x3c;
    *(uint8_t*)0x7fff001fed95 = 0x36;
    *(uint8_t*)0x7fff001fed94 = 0x38;
    *(uint8_t*)0x7fff001fed93 = 0x1b;
    *(uint8_t*)0x7fff001fed92 = 0x27;
    *(uint8_t*)0x7fff001fed91 = 0x9a;
    *(uint64_t*)0x7fff001fed90 = v3123;

    // 0x141655b19: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t368;
    *(uint8_t*)0x7fff001fee0e = t369;
    *(uint8_t*)0x7fff001fee0d = t370;
    *(uint8_t*)0x7fff001fee0c = t371;
    *(uint8_t*)0x7fff001fee0b = t372;
    *(uint8_t*)0x7fff001fee0a = t373;
    *(uint8_t*)0x7fff001fee09 = t374;
    *(uint64_t*)0x7fff001fee08 = v3136;

    // 0x141655b22: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t375;
    *(uint8_t*)0x7fff001fedfe = t376;
    *(uint8_t*)0x7fff001fedfd = t377;
    *(uint8_t*)0x7fff001fedfc = t378;
    *(uint8_t*)0x7fff001fedfb = t379;
    *(uint8_t*)0x7fff001fedfa = t380;
    *(uint8_t*)0x7fff001fedf9 = t381;
    *(uint64_t*)0x7fff001fedf8 = v3149;

    // 0x141655b30: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t382;
    *(uint8_t*)0x7fff001fecfe = t383;
    *(uint8_t*)0x7fff001fecfd = t384;
    *(uint8_t*)0x7fff001fecfc = t385;
    *(uint8_t*)0x7fff001fecfb = t386;
    *(uint8_t*)0x7fff001fecfa = t387;
    *(uint8_t*)0x7fff001fecf9 = t388;
    *(uint64_t*)0x7fff001fecf8 = v3164;

    // 0x141655b3f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3177;

    // 0x141655b4e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3190;

    // 0x141655b5d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t389;
    *(uint8_t*)0x7fff001fee06 = t390;
    *(uint8_t*)0x7fff001fee05 = t391;
    *(uint8_t*)0x7fff001fee04 = t392;
    *(uint8_t*)0x7fff001fee03 = t393;
    *(uint8_t*)0x7fff001fee02 = t394;
    *(uint8_t*)0x7fff001fee01 = t395;
    *(uint64_t*)0x7fff001fee00 = v3203;

    // 0x141655b69: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x8;
    *(uint8_t*)0x7fff001fed8e = 0x8d;
    *(uint8_t*)0x7fff001fed8d = 0x9d;
    *(uint8_t*)0x7fff001fed8c = 0x1b;
    *(uint8_t*)0x7fff001fed8b = 0xf6;
    *(uint8_t*)0x7fff001fed8a = 0x6d;
    *(uint8_t*)0x7fff001fed89 = 0x9d;
    *(uint64_t*)0x7fff001fed88 = v3216;

    // 0x141655ba8: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3291;

    // 0x141655bb2: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3304;

    // 0x141655bc1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141655bc6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3344;

    // 0x141655c40: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa31af9a4ca687894;

    // 0x141655c46: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x141655c56: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3381;

    // 0x141655c8d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x872d31cc40ac7ef1;

    // 0x141655c93: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x141655cbe: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x141655cd7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5cad4a8c1786f004;

    // 0x141655cdd: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x141655ce8: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141655d46: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xea3306d3f68c8790;

    // 0x141655d52: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3847;

    // 0x141655d89: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3903;

    // 0x141655d97: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3930;

    // 0x141655df3: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141655e20: cmp r10, r9
    *(bytes<0>*)<sym> = v4070;

    // 0x141655e2a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141655e3e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xb4;
    *(uint8_t*)0x7fff001fed46 = 0x73;
    *(uint8_t*)0x7fff001fed45 = 0xee;
    *(uint8_t*)0x7fff001fed44 = 0x7a;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0xc8;
    *(uint8_t*)0x7fff001fed41 = 0xba;
    *(uint64_t*)0x7fff001fed40 = v4145;

    // 0x141655e73: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xb4;
    *(uint8_t*)0x7fff001fed3e = 0x73;
    *(uint8_t*)0x7fff001fed3d = 0xee;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0xc8;
    *(uint8_t*)0x7fff001fed39 = 0xba;
    *(uint64_t*)0x7fff001fed38 = v4205;

    // 0x141655fa8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7183651b70fea041;

    // 0x14165601c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t396;
    *(uint8_t*)0x7fff001fed56 = t397;
    *(uint8_t*)0x7fff001fed55 = t398;
    *(uint8_t*)0x7fff001fed54 = t399;
    *(uint8_t*)0x7fff001fed53 = t400;
    *(uint8_t*)0x7fff001fed52 = t401;
    *(uint8_t*)0x7fff001fed51 = t402;
    *(uint64_t*)0x7fff001fed50 = v4698;

    // 0x14165605c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4775;

    // 0x141656086: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t403;
    *(uint32_t*)0x7fff001fedc8 = t404;

    // 0x1416560c8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t405;
    *(uint8_t*)0x7fff001fed5e = t406;
    *(uint8_t*)0x7fff001fed5d = t407;
    *(uint8_t*)0x7fff001fed5c = t408;
    *(uint8_t*)0x7fff001fed5b = t409;
    *(uint8_t*)0x7fff001fed5a = t410;
    *(uint8_t*)0x7fff001fed59 = t411;
    *(uint64_t*)0x7fff001fed58 = v4901;

    // 0x1416560dd: and ecx, r11d
    *(bytes<0>*)<sym> = t412;

    // 0x1416560e9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4952;

    // 0x141656120: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x7e;
    *(uint8_t*)0x7fff001fed66 = 0x69;
    *(uint8_t*)0x7fff001fed65 = 0xea;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0xd7;
    *(uint8_t*)0x7fff001fed61 = 0x5a;
    *(uint64_t*)0x7fff001fed60 = v5023;

    // 0x1416561b5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5204;

    // 0x1416561cd: cmp r8, rax
    *(bytes<0>*)<sym> = t413;

    // 0x1416561d0: sete byte ptr [rbp - 0xc]
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee24 = t414;

    // 0x14165620d: cmp r9, rax
    *(bytes<0>*)<sym> = t415;

    // 0x141656214: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t416;
    *(uint8_t*)0x7fff001fee2b = t416;

    // 0x141656251: cmp r9, rax
    *(bytes<0>*)<sym> = t417;

    // 0x141656257: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = t418;
    *(uint8_t*)0x7fff001fee2c = t418;

    // 0x141656286: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t419;
    *(uint8_t*)0x7fff001fed36 = t420;
    *(uint8_t*)0x7fff001fed35 = t421;
    *(uint8_t*)0x7fff001fed34 = t422;
    *(uint8_t*)0x7fff001fed33 = t423;
    *(uint8_t*)0x7fff001fed32 = t424;
    *(uint8_t*)0x7fff001fed31 = t425;
    *(uint64_t*)0x7fff001fed30 = v5439;

    // 0x141656302: movzx eax, r14b
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x141656306: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = t428;
    *(uint8_t*)0x7fff001fedce = t429;
    *(uint8_t*)0x7fff001fedcd = t430;
    *(uint8_t*)0x7fff001fedcc = v5601;
    *(uint32_t*)0x7fff001fedcc = v5602;

    // 0x141656309: and eax, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x14165630b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t432;
    *(uint8_t*)0x7fff001fedae = t433;
    *(uint8_t*)0x7fff001fedad = t434;
    *(uint8_t*)0x7fff001fedac = t435;
    *(uint8_t*)0x7fff001fedab = t436;
    *(uint8_t*)0x7fff001fedaa = t437;
    *(uint8_t*)0x7fff001feda9 = t438;
    *(uint64_t*)0x7fff001feda8 = v5613;

    // 0x141656336: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5666;

    // 0x14165634b: cmp r8, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x141656352: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t440;
    *(uint8_t*)0x7fff001fee2d = t440;

    // 0x14165638f: cmp r9, rax
    *(bytes<0>*)<sym> = t441;

    // 0x141656395: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t442;
    *(uint8_t*)0x7fff001fee2e = t442;

    // 0x1416563d1: cmp r9, rax
    *(bytes<0>*)<sym> = t443;

    // 0x1416563d8: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t444;
    *(uint8_t*)0x7fff001fee2f = t444;

    // 0x14165640b: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t445;
    *(uint8_t*)0x7fff001fed4e = t446;
    *(uint8_t*)0x7fff001fed4d = t447;
    *(uint8_t*)0x7fff001fed4c = t448;
    *(uint8_t*)0x7fff001fed4b = t449;
    *(uint8_t*)0x7fff001fed4a = t450;
    *(uint8_t*)0x7fff001fed49 = t451;
    *(uint64_t*)0x7fff001fed48 = v5905;

    // 0x14165644b: movzx eax, bl
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x14165644e: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint32_t*)0x7fff001fee18 = v6008;

    // 0x141656461: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t457;
    *(uint8_t*)0x7fff001fedf6 = t458;
    *(uint8_t*)0x7fff001fedf5 = t459;
    *(uint8_t*)0x7fff001fedf4 = t460;
    *(uint8_t*)0x7fff001fedf3 = t461;
    *(uint8_t*)0x7fff001fedf2 = t462;
    *(uint8_t*)0x7fff001fedf1 = t463;
    *(uint64_t*)0x7fff001fedf0 = v6033;

    // 0x14165649b: or edx, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x14165649e: cmp rcx, qword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t465;

    // 0x1416564a5: adc r9d, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x1416564ab: cmp rcx, rax
    *(bytes<0>*)<sym> = t467;

    // 0x1416564ae: sbb r9d, edx
    *(bytes<0>*)<sym> = t468;

    // 0x1416564c6: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6150;

    // 0x141656541: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6289;

    // 0x141656548: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t469;
    *(uint8_t*)0x7fff001fee0e = t470;
    *(uint8_t*)0x7fff001fee0d = t471;
    *(uint8_t*)0x7fff001fee0c = t472;
    *(uint8_t*)0x7fff001fee0b = t473;
    *(uint8_t*)0x7fff001fee0a = t474;
    *(uint8_t*)0x7fff001fee09 = t475;
    *(uint64_t*)0x7fff001fee08 = v6311;

    // 0x141656589: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t476;
    *(uint8_t*)0x7fff001fedee = t477;
    *(uint8_t*)0x7fff001feded = t478;
    *(uint8_t*)0x7fff001fedec = t479;
    *(uint8_t*)0x7fff001fedeb = t436;
    *(uint8_t*)0x7fff001fedea = t437;
    *(uint8_t*)0x7fff001fede9 = t438;
    *(uint64_t*)0x7fff001fede8 = v6412;

    // 0x1416565f3: mov esi, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1416565f5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t481;
    *(uint8_t*)0x7fff001fee16 = t482;
    *(uint8_t*)0x7fff001fee15 = t483;
    *(uint8_t*)0x7fff001fee14 = t484;
    *(uint8_t*)0x7fff001fee13 = 0xc2;
    *(uint8_t*)0x7fff001fee12 = 0xf5;
    *(uint8_t*)0x7fff001fee11 = t485;
    *(uint64_t*)0x7fff001fee10 = v6542;

    // 0x1416565fe: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint32_t*)0x7fff001fee18 = t486;

    // 0x141656601: mov ebx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x14165661e: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v6609;

    // 0x141656625: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v6622;

    // 0x141656629: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
    *(uint64_t*)0x7fff001fee70 = v6455;

    // 0x14165662d: mov edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t404;

    // 0x141656630: and edi, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x14165663b: or eax, edi
    *(bytes<0>*)<sym> = t509;

    // 0x141656643: or ecx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x141656671: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t511;
    *(uint8_t*)0x7fff001fee96 = t512;
    *(uint8_t*)0x7fff001fee95 = t513;
    *(uint8_t*)0x7fff001fee94 = t514;
    *(uint8_t*)0x7fff001fee93 = t515;
    *(uint8_t*)0x7fff001fee92 = t516;
    *(uint8_t*)0x7fff001fee91 = t517;
    *(uint64_t*)0x7fff001fee90 = v6723;

    // 0x1416566a7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x77;
    *(uint8_t*)0x7fff001fee0e = 0x83;
    *(uint8_t*)0x7fff001fee0d = 0x3b;
    *(uint8_t*)0x7fff001fee0c = 0x9e;
    *(uint8_t*)0x7fff001fee0b = 0x86;
    *(uint8_t*)0x7fff001fee0a = 0x22;
    *(uint8_t*)0x7fff001fee09 = 0xe4;
    *(uint64_t*)0x7fff001fee08 = v6784;

    // 0x14165671d: mov qword ptr [r8 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v6904;

    // 0x14165673b: mov qword ptr [r8 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t525;
    *(uint8_t*)0x7fff001fef46 = t526;
    *(uint8_t*)0x7fff001fef45 = t527;
    *(uint8_t*)0x7fff001fef44 = t528;
    *(uint8_t*)0x7fff001fef43 = t529;
    *(uint8_t*)0x7fff001fef42 = t530;
    *(uint8_t*)0x7fff001fef41 = t531;
    *(uint64_t*)0x7fff001fef40 = v6953;

    // 0x14165676f: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t532;
    *(uint8_t*)0x7fff001fef96 = t533;
    *(uint8_t*)0x7fff001fef95 = t534;
    *(uint8_t*)0x7fff001fef94 = t535;
    *(uint8_t*)0x7fff001fef93 = t536;
    *(uint8_t*)0x7fff001fef92 = t537;
    *(uint8_t*)0x7fff001fef91 = t538;
    *(uint64_t*)0x7fff001fef90 = v6997;

    // 0x141656781: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v7020;

    // 0x14165678c: lea ecx, [rax + r11]
    *(bytes<0>*)<sym> = t546;

    // 0x1416567a0: movzx ecx, al
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x1416567a3: and ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t549;

    // 0x1416567d8: movzx ebx, cl
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x14165681e: mov edx, r10d
    *(bytes<0>*)<sym> = t552;

    // 0x141656848: mov byte ptr [r8 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefdf = t553;

    // 0x14165684f: mov dword ptr [r8 + 0x199], r14d
    *(uint8_t*)0x7fff001fefdc = t554;
    *(uint8_t*)0x7fff001fefdb = t555;
    *(uint8_t*)0x7fff001fefda = t556;
    *(uint8_t*)0x7fff001fefd9 = t557;
    *(uint32_t*)0x7fff001fefd9 = t558;

    // 0x14165685a: mov word ptr [r8 + 0x19d], r14w
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint16_t*)0x7fff001fefdd = t561;

    // 0x141656869: mov eax, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x141656871: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t563;

    // 0x141656877: mov eax, edx
    *(bytes<0>*)<sym> = t564;

    // 0x14165688f: mov byte ptr [r8 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0x0;

    // 0x141656896: mov dword ptr [r8 + 0x1a1], r10d
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0xef;
    *(uint32_t*)0x7fff001fefe1 = 0x14040ef;

    // 0x1416568a1: mov word ptr [r8 + 0x1a5], r10w
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint16_t*)0x7fff001fefe5 = 0x0;

    // 0x14043d9b6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x14043d9bb;

    // 0x14043d9c3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x14043d9c7;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t581;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t581;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t582;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t582;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t583;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t583;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t602;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t602;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t603;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t603;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t604;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t604;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t605;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t605;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t606;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t606;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t607;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t607;
```
