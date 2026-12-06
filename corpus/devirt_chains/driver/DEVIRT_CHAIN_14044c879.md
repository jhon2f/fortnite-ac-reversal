# Devirtualized pseudocode — chain driver_14044c879

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044c879` |
| seed | `0xa5482668245638ed` |
| insns_emulated | `4000` |
| expected_insns | `958` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3921e7ef7c9a6116` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 923 |
| raw mem_writes | 6961 |
| stmts after lifting | 7884 |
| constant-only writes before fold | 7031 |
| constant-only writes after fold  | 7031 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 6491 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x3921e7ef7c9a49ce
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3921e7ef7c9a6118
```

## CSE common sub-expressions

```
    t1 = (v2798 * v2792)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = concat(extract<63:8>(v2403), 0x1)
    t4 = (v2900 * v2792)
    t5 = (v2902 - v2817)
    t6 = (v2906 + v2914)
    t7 = (v2916 - v2794)
    t8 = (v2926 + v2918)
    t9 = (v2963 + v2906)
   t10 = (v2970 - v2938)
   t11 = (v2986 + v2978)
   t12 = (v2817 + v2794)
   t13 = (v2996 + v2800)
   t14 = (v3021 + v2938)
   t15 = (v3298 + v3279)
   t16 = (v4200 ^ v4198)
   t17 = (v4202 * v4198)
   t18 = (v4213 >> 0x3c)
   t19 = (v4222 >> 0x20)
   t20 = (v4224 >> (zext<64>(extract<7:0>(v4215)) & 0x3f))
   t21 = (v4231 ^ v4209)
   t22 = (v4256 * v4198)
   t23 = (v4269 ^ v4267)
   t24 = (v4271 * v4267)
   t25 = (v4282 >> 0x3c)
   t26 = (v4291 >> 0x20)
   t27 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
   t28 = (v4300 ^ v4278)
   t29 = (v4307 * v4267)
   t30 = (v4263 ^ v4314)
   t31 = (v4325 ^ v4318)
   t32 = (v4349 ^ v4347)
   t33 = (v4351 * v4347)
   t34 = (v4362 >> 0x3c)
   t35 = (v4371 >> 0x20)
   t36 = (v4373 >> (zext<64>(extract<7:0>(v4364)) & 0x3f))
   t37 = (v4380 ^ v4358)
   t38 = (v4387 * v4347)
   t39 = (v4394 ^ v4314)
   t40 = (v4405 ^ v4398)
   t41 = (v4480 | v4407)
   t42 = concat(0x0, ((v4487 == 1) ? 0x1 : 0x0))
   t43 = (v4493 ^ v4491)
   t44 = (v4495 * v4491)
   t45 = (v4506 >> 0x3c)
   t46 = (v4515 >> 0x20)
   t47 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t48 = (v4524 ^ v4502)
   t49 = (v4531 * v4491)
   t50 = concat(0x0, (0x1 & ((v4487 == 1) ? 0x1 : 0x0)))
   t51 = (v4538 ^ v4314)
   t52 = (v4556 ^ v4549)
   t53 = concat(0x0, ((v4570 == 1) ? 0x1 : 0x0))
   t54 = (v4589 ^ v4587)
   t55 = (v4591 * v4587)
   t56 = (v4602 >> 0x3c)
   t57 = (v4611 >> 0x20)
   t58 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t59 = zext<?>(v4628)
   t60 = zext<?>(v4631)
   t61 = (v4620 ^ v4598)
   t62 = (v4650 * v4587)
   t63 = (v4657 ^ v4314)
   t64 = (v4687 - v4679)
   t65 = (v4697 + v4689)
   t66 = (v4699 * v4632)
   t67 = (v4707 + v4679)
   t68 = (v4993 - v4753)
   t69 = (v5118 - v4753)
   t70 = (v5120 - v5016)
   t71 = (v5147 + v5128)
   t72 = (v5159 ^ v5157)
   t73 = (v5161 * v5157)
   t74 = (v5172 >> 0x3c)
   t75 = (v5181 >> 0x20)
   t76 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t77 = (v5199 ^ v5197)
   t78 = (v5201 * v5197)
   t79 = (v5212 >> 0x3c)
   t80 = (v5221 >> 0x20)
   t81 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
   t82 = (v5190 ^ v5168)
   t83 = (v5237 * v5157)
   t84 = (v5230 ^ v5208)
   t85 = (v5248 * v5197)
   t86 = (v5244 ^ v5255)
   t87 = (v5266 ^ v5259)
   t88 = (v5277 ^ v5275)
   t89 = (v5279 * v5275)
   t90 = (v5290 >> 0x3c)
   t91 = (v5299 >> 0x20)
   t92 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
   t93 = (v5308 ^ v5286)
   t94 = (v5315 * v5275)
   t95 = (v5322 ^ v5255)
   t96 = (v5333 ^ v5326)
   t97 = (v5335 | v5268)
   t98 = (v4185 ^ v5349)
   t99 = (v5351 * v5349)
  t100 = (v5362 >> 0x3c)
  t101 = (v5371 >> 0x20)
  t102 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
  t103 = (v5380 ^ v5358)
  t104 = (v5387 * v5349)
  t105 = (v5394 ^ v5255)
  t106 = (v5405 ^ v5398)
  t107 = (v5016 + v4753)
  t108 = (v5450 - v5442)
  t109 = (v5407 | v5342)
  t110 = (v5574 * v5591)
  t111 = (v5597 >> 0x21)
  t112 = zext<?>(v5606)
  t113 = (v5626 & v5617)
  t114 = (0xffffffffffffffff + v5593)
  t115 = concat(0x0, (((~(v5648) & ~(v5652)) == 1) ? 0x1 : 0x0))
  t116 = (v5654 & v5637)
  t117 = zext<?>(v5684)
  t118 = zext<?>(v5687)
  t119 = (v5720 + v5591)
  t120 = (v5722 + v5713)
  t121 = zext<?>(v5738)
  t122 = zext<?>(v5746)
  t123 = zext<?>(v5754)
  t124 = (v5730 >> 0x3f)
  t125 = zext<?>(v5778)
  t126 = concat(0x0, extract<7:0>(v5754))
  t127 = concat(0x0, (extract<7:0>(v5754) & extract<7:0>(v5771)))
  t128 = concat(0x0, ((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754)))
  t129 = (v5685 << 0x21)
  t130 = (v5809 | v5630)
  t131 = (v5825 ^ v5823)
  t132 = (v5827 * v5823)
  t133 = (v5838 >> 0x3c)
  t134 = (v5847 >> 0x20)
  t135 = (v5849 >> (zext<64>(extract<7:0>(v5840)) & 0x3f))
  t136 = (v5856 ^ v5834)
  t137 = (v5872 ^ v5870)
  t138 = (v5874 * v5870)
  t139 = (v5885 >> 0x3c)
  t140 = (v5894 >> 0x20)
  t141 = (v5896 >> (zext<64>(extract<7:0>(v5887)) & 0x3f))
  t142 = (v5863 * v5823)
  t143 = (v5903 ^ v5881)
  t144 = (v5914 * v5870)
  t145 = (v5921 ^ v5910)
  t146 = (v5934 ^ v5932)
  t147 = (v5936 * v5932)
  t148 = (v5947 >> 0x3c)
  t149 = (v5956 >> 0x20)
  t150 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
  t151 = (v5972 ^ v5925)
  t152 = (v5965 ^ v5943)
  t153 = (v5981 * v5932)
  t154 = (v5988 ^ v5910)
  t155 = (v5999 ^ v5992)
  t156 = (v6001 | v5974)
  t157 = (v5816 ^ v6015)
  t158 = (v6017 * v6015)
  t159 = (v6028 >> 0x3c)
  t160 = (v6037 >> 0x20)
  t161 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
  t162 = (v6046 ^ v6024)
  t163 = (v6053 * v6015)
  t164 = (v6060 ^ v5910)
  t165 = (v6071 ^ v6064)
  t166 = (v6073 | v6008)
  t167 = concat(0x0, ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754))))
  t168 = concat(extract<63:8>(v6008), ((v6085 == 0) ? 0x1 : 0x0))
  t169 = concat(extract<63:8>(v6008), (((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754)))))
  t170 = concat(0x0, (((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754)))))
  t171 = concat(0x0, ((((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754)))) & extract<7:0>(v5771)))
  t172 = concat(0x0, (((((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754)))) & extract<7:0>(v5771)) ^ (((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754))))))
  t173 = concat(0x0, ((((((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754)))) & extract<7:0>(v5771)) ^ (((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754))))) | ((v5482 == 1) ? 0x1 : 0x0)))
  t174 = zext<?>(v6127)
  t175 = (v4753 + v5486)
  t176 = (v6137 + v5016)
  t177 = -(v6161)
  t178 = (v6185 + v6177)
  t179 = (v6187 + 0xb156a)
  t180 = (v6347 - v6341)
  t181 = (v6315 + v5512)
  t182 = (v6389 * v6391)
  t183 = (v6373 - v6393)
  t184 = (v6397 - v6341)
  t185 = (v6421 - v6393)
  t186 = (v6413 + v6393)
  t187 = (v6423 - v6465)
  t188 = (v6431 + v6465)
  t189 = (v6485 + v6477)
  t190 = concat(extract<63:8>(v5512), 0x9a)
  t191 = (v6549 - v6363)
  t192 = (v6568 | v6391)
  t193 = (v6551 * v6584)
  t194 = (v6602 + v6547)
  t195 = (v6614 | v4407)
  t196 = (v6625 * v6627)
  t197 = (v6616 | v4327)
  t198 = (0xfffffffffff4ea96 + (v6640 + v6207))
  t199 = concat(extract<63:8>(v6633), ((v6638 == 0) ? 0x1 : 0x0))
  t200 = concat(extract<63:8>(v6633), (((v6638 == 0) ? 0x1 : 0x0) & 0x9a))
  t201 = zext<?>(v6707)
  t202 = (v6708 | v6710)
  t203 = (v6712 * v6627)
  t204 = (v6723 * v6719)
  t205 = (v6725 + v6629)
  t206 = (v6719 * v6623)
  t207 = (v6741 * v6627)
  t208 = (v6747 + v6743)
  t209 = (v6757 * v6627)
  t210 = (v6749 + v6737)
  t211 = (v6759 + v6737)
  t212 = (v6799 + v6791)
  t213 = (v6929 - v6927)
  t214 = (v6939 + v6931)
  t215 = (v6941 * v6836)
  t216 = (v7000 * v6836)
  t217 = (v6836 | v6973)
  t218 = (v7019 * v7021)
  t219 = (v7012 * v7021)
  t220 = (v7031 * v7027)
  t221 = (v7033 + v7023)
  t222 = (v7045 * v7027)
  t223 = (v7051 * v7021)
  t224 = (v7053 + v7047)
  t225 = (v7037 + v7065)
  t226 = (v7047 - v7065)
  t227 = (v7085 * v7021)
  t228 = (v7091 * v7021)
  t229 = (v7087 + v7077)
  t230 = (v7093 + v7077)
  t231 = (v7190 * v6584)
  t232 = (v6927 + v6959)
  t233 = (v7225 - v7223)
  t234 = (v7235 + v7227)
  t235 = (v7259 - v7251)
  t236 = (v7281 - v7273)
  t237 = (v7293 + v6959)
  t238 = (v7327 + v7325)
  t239 = (v7362 - v7008)
  t240 = (v7372 + v7364)
  t241 = (v7364 - v7382)
  t242 = (v7394 + v7386)
  t243 = (v7416 + v7408)
  t244 = (v7436 + v7430)
  t245 = (v7464 + v7008)
  t246 = (v7472 + v7382)
  t247 = (v7512 + v7504)
  t248 = (v7514 + v6642)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2054)
  t264 = extract<55:48>(v2054)
  t265 = extract<47:40>(v2054)
  t266 = extract<39:32>(v2054)
  t267 = extract<31:24>(v2054)
  t268 = extract<23:16>(v2054)
  t269 = extract<15:8>(v2054)
  t270 = extract<63:56>(v2058)
  t271 = extract<55:48>(v2058)
  t272 = extract<47:40>(v2058)
  t273 = extract<39:32>(v2058)
  t274 = extract<31:24>(v2058)
  t275 = extract<23:16>(v2058)
  t276 = extract<15:8>(v2058)
  t277 = extract<63:56>(v2056)
  t278 = extract<55:48>(v2056)
  t279 = extract<47:40>(v2056)
  t280 = extract<39:32>(v2056)
  t281 = extract<31:24>(v2056)
  t282 = extract<23:16>(v2056)
  t283 = extract<15:8>(v2056)
  t284 = extract<63:56>(v2051)
  t285 = extract<55:48>(v2051)
  t286 = extract<47:40>(v2051)
  t287 = extract<39:32>(v2051)
  t288 = extract<31:24>(v2051)
  t289 = extract<23:16>(v2051)
  t290 = extract<15:8>(v2051)
  t291 = extract<63:56>(v2053)
  t292 = extract<55:48>(v2053)
  t293 = extract<47:40>(v2053)
  t294 = extract<39:32>(v2053)
  t295 = extract<31:24>(v2053)
  t296 = extract<23:16>(v2053)
  t297 = extract<15:8>(v2053)
  t298 = extract<63:56>(v2055)
  t299 = extract<55:48>(v2055)
  t300 = extract<47:40>(v2055)
  t301 = extract<39:32>(v2055)
  t302 = extract<31:24>(v2055)
  t303 = extract<23:16>(v2055)
  t304 = extract<15:8>(v2055)
  t305 = extract<63:56>(v2057)
  t306 = extract<55:48>(v2057)
  t307 = extract<47:40>(v2057)
  t308 = extract<39:32>(v2057)
  t309 = extract<31:24>(v2057)
  t310 = extract<23:16>(v2057)
  t311 = extract<15:8>(v2057)
  t312 = extract<63:56>(v2403)
  t313 = extract<55:48>(v2403)
  t314 = extract<47:40>(v2403)
  t315 = extract<39:32>(v2403)
  t316 = extract<31:24>(v2403)
  t317 = extract<23:16>(v2403)
  t318 = extract<15:8>(v2403)
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2792)
  t334 = extract<55:48>(v2792)
  t335 = extract<47:40>(v2792)
  t336 = extract<39:32>(v2792)
  t337 = extract<31:24>(v2792)
  t338 = extract<23:16>(v2792)
  t339 = extract<15:8>(v2792)
  t340 = extract<63:56>(v3037)
  t341 = extract<55:48>(v3037)
  t342 = extract<47:40>(v3037)
  t343 = extract<39:32>(v3037)
  t344 = extract<31:24>(v3037)
  t345 = extract<23:16>(v3037)
  t346 = extract<15:8>(v3037)
  t347 = extract<63:56>(v3300)
  t348 = extract<55:48>(v3300)
  t349 = extract<47:40>(v3300)
  t350 = extract<39:32>(v3300)
  t351 = extract<31:24>(v3300)
  t352 = extract<23:16>(v3300)
  t353 = extract<15:8>(v3300)
  t354 = extract<63:56>(v4327)
  t355 = extract<55:48>(v4327)
  t356 = extract<47:40>(v4327)
  t357 = extract<39:32>(v4327)
  t358 = extract<31:24>(v4327)
  t359 = extract<23:16>(v4327)
  t360 = extract<15:8>(v4327)
  t361 = extract<63:56>(v4407)
  t362 = extract<55:48>(v4407)
  t363 = extract<47:40>(v4407)
  t364 = extract<39:32>(v4407)
  t365 = extract<31:24>(v4407)
  t366 = extract<23:16>(v4407)
  t367 = extract<15:8>(v4407)
  t368 = extract<63:56>(v4565)
  t369 = extract<55:48>(v4565)
  t370 = extract<47:40>(v4565)
  t371 = extract<39:32>(v4565)
  t372 = extract<31:24>(v4565)
  t373 = extract<23:16>(v4565)
  t374 = extract<15:8>(v4565)
  t375 = (0x1 & ((v4487 == 1) ? 0x1 : 0x0))
  t376 = zext<?>(v4627)
  t377 = (extract<31:0>(v4585) & v4628)
  t378 = extract<63:56>(v4632)
  t379 = extract<55:48>(v4632)
  t380 = extract<47:40>(v4632)
  t381 = extract<39:32>(v4632)
  t382 = extract<31:24>(v4631)
  t383 = extract<23:16>(v4631)
  t384 = extract<15:8>(v4631)
  t385 = extract<63:56>(v4661)
  t386 = extract<55:48>(v4661)
  t387 = extract<47:40>(v4661)
  t388 = extract<39:32>(v4661)
  t389 = extract<31:24>(v4661)
  t390 = extract<23:16>(v4661)
  t391 = extract<15:8>(v4661)
  t392 = extract<63:56>(v5016)
  t393 = extract<55:48>(v5016)
  t394 = extract<47:40>(v5016)
  t395 = extract<39:32>(v5016)
  t396 = extract<31:24>(v5016)
  t397 = extract<23:16>(v5016)
  t398 = extract<15:8>(v5016)
  t399 = extract<63:56>(v5499)
  t400 = extract<55:48>(v5499)
  t401 = extract<47:40>(v5499)
  t402 = extract<39:32>(v5499)
  t403 = extract<31:24>(v5499)
  t404 = extract<23:16>(v5499)
  t405 = extract<15:8>(v5499)
  t406 = extract<63:56>(v5514)
  t407 = extract<55:48>(v5514)
  t408 = extract<47:40>(v5514)
  t409 = extract<39:32>(v5514)
  t410 = extract<31:24>(v5514)
  t411 = extract<23:16>(v5514)
  t412 = extract<15:8>(v5514)
  t413 = extract<63:56>(v5527)
  t414 = extract<55:48>(v5527)
  t415 = extract<47:40>(v5527)
  t416 = extract<39:32>(v5527)
  t417 = extract<31:24>(v5527)
  t418 = extract<23:16>(v5527)
  t419 = extract<15:8>(v5527)
  t420 = ((v5482 == 1) ? 0x1 : 0x0)
  t421 = extract<31:0>(v5599)
  t422 = -(v5630)
  t423 = (v5669 - v5630)
  t424 = extract<31:0>((v5607 + v5667))
  t425 = ((v5606 + extract<31:0>(v5667)) + zext<?>(v5678))
  t426 = (v5687 - 0x1)
  t427 = (v5738 >> 0x1e)
  t428 = (v5746 & 0x1)
  t429 = extract<31:0>(v5771)
  t430 = ((((((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754)))) & extract<7:0>(v5771)) ^ (((v6085 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5754) & extract<7:0>(v5771)) ^ extract<7:0>(v5754))))) | ((v5482 == 1) ? 0x1 : 0x0))
  t431 = zext<?>(v6126)
  t432 = extract<63:56>(v6642)
  t433 = extract<55:48>(v6642)
  t434 = extract<47:40>(v6642)
  t435 = extract<39:32>(v6642)
  t436 = extract<31:24>(v6642)
  t437 = extract<23:16>(v6642)
  t438 = extract<15:8>(v6642)
  t439 = extract<63:56>(v6510)
  t440 = extract<55:48>(v6510)
  t441 = extract<47:40>(v6510)
  t442 = extract<39:32>(v6510)
  t443 = extract<31:24>(v6510)
  t444 = extract<23:16>(v6510)
  t445 = extract<15:8>(v6510)
  t446 = extract<63:56>(v6606)
  t447 = extract<55:48>(v6606)
  t448 = extract<47:40>(v6606)
  t449 = extract<39:32>(v6606)
  t450 = extract<31:24>(v6606)
  t451 = extract<23:16>(v6606)
  t452 = extract<15:8>(v6606)
  t453 = (((v6638 == 0) ? 0x1 : 0x0) & 0x9a)
  t454 = zext<?>(v6706)
  t455 = extract<63:56>(v6813)
  t456 = extract<55:48>(v6813)
  t457 = extract<47:40>(v6813)
  t458 = extract<39:32>(v6813)
  t459 = extract<31:24>(v6813)
  t460 = extract<23:16>(v6813)
  t461 = extract<15:8>(v6813)
  t462 = extract<63:56>(v7141)
  t463 = extract<55:48>(v7141)
  t464 = extract<47:40>(v7141)
  t465 = extract<39:32>(v7141)
  t466 = extract<31:24>(v7141)
  t467 = extract<23:16>(v7141)
  t468 = extract<15:8>(v7141)
  t469 = extract<63:56>(v7202)
  t470 = extract<55:48>(v7202)
  t471 = extract<47:40>(v7202)
  t472 = extract<39:32>(v7202)
  t473 = extract<31:24>(v7202)
  t474 = extract<23:16>(v7202)
  t475 = extract<15:8>(v7202)
  t476 = extract<63:56>(v7343)
  t477 = extract<55:48>(v7343)
  t478 = extract<47:40>(v7343)
  t479 = extract<39:32>(v7343)
  t480 = extract<31:24>(v7343)
  t481 = extract<23:16>(v7343)
  t482 = extract<15:8>(v7343)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14137eeb6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d95c8b: mov rbp, rsp
    rbp = v2770;

    // 0x141d95c95: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141d95c9d: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141d95ca5: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141d95cb7: imul rdx, rsi
    rdx = t1;

    // 0x141d95cf3: mov r14, r8
    r14 = v2860;

    // 0x141d95d03: setb bl
    rbx = t2;

    // 0x141d95d09: or bl, dil
    rbx = t3;

    // 0x141d95d0c: mov r11, rdi
    r11 = v2841;

    // 0x141d95d1d: imul rdi, rsi
    rdi = t4;

    // 0x141d95d21: sub rdi, r10
    rdi = t5;

    // 0x141d95d2b: lea r8, [rdi + rax]
    r8 = t6;

    // 0x141d95d2f: sub r8, rcx
    r8 = t7;

    // 0x141d95d3c: add rsi, r8
    rsi = t8;

    // 0x141d95d43: imul rsi, r8
    rsi = v2928;

    // 0x141d95d68: add r8, rdi
    r8 = t9;

    // 0x141d95d6b: sub r8, rsi
    r8 = t10;

    // 0x141d95d78: add rdi, r8
    rdi = t11;

    // 0x141d95d7b: add r10, rcx
    r10 = t12;

    // 0x141d95d7e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141d95d8e: add r10, rdx
    r10 = t13;

    // 0x141d95d91: add r10, rsi
    r10 = t14;

    // 0x141d95d94: add r10, rdi
    r10 = v3029;

    // 0x141d95dc9: imul r8, r14
    r8 = v3084;

    // 0x141d95ded: imul rdx, r11
    rdx = v3134;

    // 0x141d95e14: mov rdi, rax
    rdi = v3182;

    // 0x141d95e25: add r8, rsi
    r8 = v3214;

    // 0x141d95e6a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141d95e6f: add rcx, rax
    rcx = t15;

    // 0x141d95e79: imul r9, r14
    r9 = v3269;

    // 0x141d95e7d: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141d95e89: mov rax, r8
    rax = v3323;

    // 0x141d95e9d: mov rcx, rax
    rcx = v3347;

    // 0x141d95ea0: mov rdi, rdx
    rdi = v3348;

    // 0x141d95ead: mov rax, r8
    rax = v3323;

    // 0x141d95ec0: add rax, rcx
    rax = v3352;

    // 0x141d95ed0: mov r8, r12
    r8 = v2673;

    // 0x141d95ef6: mov rcx, rax
    rcx = v3374;

    // 0x141d95f01: mov r11, rax
    r11 = v3374;

    // 0x141d95f38: mov r15, rax
    r15 = v3374;

    // 0x141d95f9d: mov r15, r8
    r15 = v3401;

    // 0x141d95fa0: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x141d95fb4: mov rax, rcx
    rax = v3731;

    // 0x141d95fd4: mov r14, qword ptr [rbp - 0x20]
    r14 = v2841;

    // 0x141d95fd8: imul rcx, r14
    rcx = v3792;

    // 0x141d95fe9: mov r8, qword ptr [rbp - 0x70]
    r8 = v3323;

    // 0x141d95fed: mov rsi, r8
    rsi = v3826;

    // 0x141d95ff0: xor rsi, rdx
    rsi = v3824;

    // 0x141d95ff7: mov rcx, rsi
    rcx = v3837;

    // 0x141d95ffe: mov r10, rsi
    r10 = v3837;

    // 0x141d96012: mov r9, r8
    r9 = v3826;

    // 0x141d96015: xor r9, rdi
    r9 = v3866;

    // 0x141d9601c: mov rcx, r9
    rcx = v3877;

    // 0x141d96023: mov rax, r9
    rax = v3877;

    // 0x141d96045: mov rdi, r8
    rdi = v3826;

    // 0x141d96048: xor rdi, rsi
    rdi = v3928;

    // 0x141d9604f: mov rcx, rdi
    rcx = v3939;

    // 0x141d96056: mov rdx, rdi
    rdx = v3939;

    // 0x141d96074: mov rdi, r8
    rdi = v3826;

    // 0x141d96077: xor rdi, rsi
    rdi = v3986;

    // 0x141d9607e: mov rcx, rdi
    rcx = v3997;

    // 0x141d96085: mov r9, rdi
    r9 = v3997;

    // 0x141d960dd: mov r9, r8
    r9 = v3826;

    // 0x141d960e0: xor r9, rdi
    r9 = v4106;

    // 0x141d960e7: mov rcx, r9
    rcx = v4117;

    // 0x141d960ee: mov r10, r9
    r10 = v4117;

    // 0x141d96114: mov r8, rcx
    r8 = v4181;

    // 0x141d96117: mov rax, qword ptr [r15 + 0x158]
    rax = v2059;

    // 0x141d9612c: mov r10, rax
    r10 = v4185;

    // 0x141d9612f: xor r10, r9
    r10 = t16;

    // 0x141d96132: imul r10, r9
    r10 = t17;

    // 0x141d96136: mov rcx, r10
    rcx = v4209;

    // 0x141d96139: shr rcx, 0x3c
    rcx = t18;

    // 0x141d9613d: mov rdi, r10
    rdi = v4209;

    // 0x141d96140: shr rdi, 0x20
    rdi = t19;

    // 0x141d96144: shr rdi, cl
    rdi = t20;

    // 0x141d9614e: xor rdi, r10
    rdi = t21;

    // 0x141d96151: imul rdi, r9
    rdi = t22;

    // 0x141d9615f: mov r10, rax
    r10 = v4185;

    // 0x141d96162: xor r10, r9
    r10 = t23;

    // 0x141d96165: imul r10, r9
    r10 = t24;

    // 0x141d96169: mov rcx, r10
    rcx = v4278;

    // 0x141d9616c: shr rcx, 0x3c
    rcx = t25;

    // 0x141d96170: mov rsi, r10
    rsi = v4278;

    // 0x141d96173: shr rsi, 0x20
    rsi = t26;

    // 0x141d96177: shr rsi, cl
    rsi = t27;

    // 0x141d9617a: xor rsi, r10
    rsi = t28;

    // 0x141d9617d: imul rsi, r9
    rsi = t29;

    // 0x141d96181: xor rdi, rsi
    rdi = t30;

    // 0x141d9618e: xor rcx, rdi
    rcx = t31;

    // 0x141d96191: mov r11, rcx
    r11 = v4327;

    // 0x141d961a5: mov r9, rax
    r9 = v4185;

    // 0x141d961a8: xor r9, rdi
    r9 = t32;

    // 0x141d961ab: imul r9, rdi
    r9 = t33;

    // 0x141d961af: mov rcx, r9
    rcx = v4358;

    // 0x141d961b2: shr rcx, 0x3c
    rcx = t34;

    // 0x141d961b6: mov r10, r9
    r10 = v4358;

    // 0x141d961b9: shr r10, 0x20
    r10 = t35;

    // 0x141d961bd: shr r10, cl
    r10 = t36;

    // 0x141d961c0: xor r10, r9
    r10 = t37;

    // 0x141d961c3: imul r10, rdi
    r10 = t38;

    // 0x141d961c7: xor r10, rsi
    r10 = t39;

    // 0x141d961d4: xor r9, r10
    r9 = t40;

    // 0x141d961ee: mov r8, r13
    r8 = v2796;

    // 0x141d961f1: mov r13, qword ptr [rbp - 0x10]
    r13 = v2862;

    // 0x141d96206: sub rdi, rdx
    rdi = v4466;

    // 0x141d96209: imul rdi, rcx
    rdi = v4468;

    // 0x141d9620d: mov rcx, r11
    rcx = v4334;

    // 0x141d96210: or rcx, r9
    rcx = t41;

    // 0x141d96213: sete bl
    rbx = t42;

    // 0x141d96220: mov r10, rax
    r10 = v4185;

    // 0x141d96223: xor r10, r9
    r10 = t43;

    // 0x141d96226: imul r10, r9
    r10 = t44;

    // 0x141d9622a: mov rcx, r10
    rcx = v4502;

    // 0x141d9622d: shr rcx, 0x3c
    rcx = t45;

    // 0x141d96231: mov r11, r10
    r11 = v4502;

    // 0x141d96234: shr r11, 0x20
    r11 = t46;

    // 0x141d96238: shr r11, cl
    r11 = t47;

    // 0x141d9623b: xor r11, r10
    r11 = t48;

    // 0x141d9623e: imul r11, r9
    r11 = t49;

    // 0x141d96242: and r13b, bl
    r13 = t50;

    // 0x141d96245: xor r11, rsi
    r11 = t51;

    // 0x141d96254: xor r9, r11
    r9 = t52;

    // 0x141d9625e: sete cl
    rcx = t53;

    // 0x141d96261: mov r11, rcx
    r11 = v4583;

    // 0x141d9626e: mov r10, rax
    r10 = v4185;

    // 0x141d96271: xor r10, r9
    r10 = t54;

    // 0x141d96274: imul r10, r9
    r10 = t55;

    // 0x141d96278: mov rcx, r10
    rcx = v4598;

    // 0x141d9627b: shr rcx, 0x3c
    rcx = t56;

    // 0x141d9627f: mov rbx, r10
    rbx = v4598;

    // 0x141d96282: shr rbx, 0x20
    rbx = t57;

    // 0x141d96286: shr rbx, cl
    rbx = t58;

    // 0x141d96289: movzx ecx, r13b
    rcx = t59;

    // 0x141d9628d: and r11d, ecx
    r11 = t60;

    // 0x141d96297: xor rbx, r10
    rbx = t61;

    // 0x141d9629a: imul rbx, r9
    rbx = t62;

    // 0x141d9629e: xor rbx, rsi
    rbx = t63;

    // 0x141d962a8: add rdi, rdx
    rdi = v4476;

    // 0x141d962ab: mov rcx, rbx
    rcx = v4661;

    // 0x141d962ae: sub rcx, rdi
    rcx = t64;

    // 0x141d962bb: add r13, rcx
    r13 = t65;

    // 0x141d962be: imul r13, r11
    r13 = t66;

    // 0x141d962d0: mov r10, rdx
    r10 = v4711;

    // 0x141d962da: mov rcx, r10
    rcx = v4724;

    // 0x141d962e1: mov r9, r10
    r9 = v4724;

    // 0x141d962eb: add r13, rdi
    r13 = t67;

    // 0x141d962ff: mov r10, rdx
    r10 = v4711;

    // 0x141d96309: mov rcx, r10
    rcx = v4783;

    // 0x141d96310: mov rsi, r10
    rsi = v4783;

    // 0x141d9633b: mov r11, rdx
    r11 = v4711;

    // 0x141d96345: mov rcx, r11
    rcx = v4850;

    // 0x141d9634c: mov r9, r11
    r9 = v4850;

    // 0x141d9636a: mov r11, rdx
    r11 = v4711;

    // 0x141d96374: mov rcx, r11
    rcx = v4908;

    // 0x141d9637b: mov rbx, r11
    rbx = v4908;

    // 0x141d96382: shr rbx, cl
    rbx = v4923;

    // 0x141d963ac: mov r10, r14
    r10 = v3810;

    // 0x141d963b2: mov r15, r8
    r15 = v4444;

    // 0x141d963c2: sub r8, r13
    r8 = t68;

    // 0x141d963cd: imul r8, r9
    r8 = v4995;

    // 0x141d963df: mov rbx, rcx
    rbx = v5031;

    // 0x141d963f7: mov rcx, rdx
    rcx = v5060;

    // 0x141d963fe: mov r9, rdx
    r9 = v5060;

    // 0x141d96419: mov rcx, r9
    rcx = v5100;

    // 0x141d9641c: sub rcx, r13
    rcx = t69;

    // 0x141d9641f: sub rcx, r8
    rcx = t70;

    // 0x141d96430: add r14, rcx
    r14 = t71;

    // 0x141d9643d: mov r9, rax
    r9 = v4185;

    // 0x141d96440: xor r9, rdi
    r9 = t72;

    // 0x141d96443: imul r9, rdi
    r9 = t73;

    // 0x141d96447: mov rcx, r9
    rcx = v5168;

    // 0x141d9644a: shr rcx, 0x3c
    rcx = t74;

    // 0x141d9644e: mov rsi, r9
    rsi = v5168;

    // 0x141d96451: shr rsi, 0x20
    rsi = t75;

    // 0x141d96455: shr rsi, cl
    rsi = t76;

    // 0x141d96462: mov r11, rax
    r11 = v4185;

    // 0x141d96465: xor r11, r10
    r11 = t77;

    // 0x141d96468: imul r11, r10
    r11 = t78;

    // 0x141d9646c: mov rcx, r11
    rcx = v5208;

    // 0x141d9646f: shr rcx, 0x3c
    rcx = t79;

    // 0x141d96473: mov rdx, r11
    rdx = v5208;

    // 0x141d96476: shr rdx, 0x20
    rdx = t80;

    // 0x141d9647a: shr rdx, cl
    rdx = t81;

    // 0x141d9647d: xor rsi, r9
    rsi = t82;

    // 0x141d96480: imul rsi, rdi
    rsi = t83;

    // 0x141d96484: xor rdx, r11
    rdx = t84;

    // 0x141d96487: imul rdx, r10
    rdx = t85;

    // 0x141d9648b: xor rsi, rdx
    rsi = t86;

    // 0x141d96498: xor rdi, rsi
    rdi = t87;

    // 0x141d964a5: mov r9, rax
    r9 = v4185;

    // 0x141d964a8: xor r9, rsi
    r9 = t88;

    // 0x141d964ab: imul r9, rsi
    r9 = t89;

    // 0x141d964af: mov rcx, r9
    rcx = v5286;

    // 0x141d964b2: shr rcx, 0x3c
    rcx = t90;

    // 0x141d964b6: mov r10, r9
    r10 = v5286;

    // 0x141d964b9: shr r10, 0x20
    r10 = t91;

    // 0x141d964bd: shr r10, cl
    r10 = t92;

    // 0x141d964c0: xor r10, r9
    r10 = t93;

    // 0x141d964c3: imul r10, rsi
    r10 = t94;

    // 0x141d964c7: xor r10, rdx
    r10 = t95;

    // 0x141d964d4: xor r9, r10
    r9 = t96;

    // 0x141d964d7: or r9, rdi
    r9 = t97;

    // 0x141d964e4: xor rax, rsi
    rax = t98;

    // 0x141d964e7: imul rax, rsi
    rax = t99;

    // 0x141d964eb: mov rcx, rax
    rcx = v5358;

    // 0x141d964ee: shr rcx, 0x3c
    rcx = t100;

    // 0x141d964f2: mov rdi, rax
    rdi = v5358;

    // 0x141d964f5: shr rdi, 0x20
    rdi = t101;

    // 0x141d964f9: shr rdi, cl
    rdi = t102;

    // 0x141d964fc: xor rdi, rax
    rdi = t103;

    // 0x141d964ff: imul rdi, rsi
    rdi = t104;

    // 0x141d96503: xor rdi, rdx
    rdi = t105;

    // 0x141d96510: xor rax, rdi
    rax = t106;

    // 0x141d9651b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2959;

    // 0x141d9651f: mov rdx, r15
    rdx = v4984;

    // 0x141d96524: lea r11, [r8 + r13]
    r11 = t107;

    // 0x141d96528: add r11, r14
    r11 = v5440;

    // 0x141d96535: sub r14, r11
    r14 = t108;

    // 0x141d96543: or rax, r9
    rax = t109;

    // 0x141d96546: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3749;

    // 0x141d9654a: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x141d96551: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x141d9655c: mov r15, qword ptr [rcx + 0x50]
    r15 = v2054;

    // 0x141d96560: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x141d9656e: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x141d96586: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3037;

    // 0x141d9659f: mov r10, rdx
    r10 = v5431;

    // 0x141d965b6: mov rax, r8
    rax = v5544;

    // 0x141d965bd: mov r9, qword ptr [rbp - 0x68]
    r9 = v2792;

    // 0x141d965c1: imul rdx, r9
    rdx = t110;

    // 0x141d965c5: mov rcx, rdx
    rcx = v5593;

    // 0x141d965c8: shr rcx, 0x21
    rcx = t111;

    // 0x141d965cc: add ecx, eax
    rcx = t112;

    // 0x141d965ce: mov rsi, r8
    rsi = v5544;

    // 0x141d965de: lea rax, [rdx + r8]
    rax = v5593;

    // 0x141d965e2: mov rbx, r8
    rbx = v5544;

    // 0x141d965e5: and rax, rdi
    rax = t113;

    // 0x141d965e8: mov r8, rdi
    r8 = v5617;

    // 0x141d965f0: lea rdx, [rdx + rbx - 1]
    rdx = t114;

    // 0x141d965f9: seta dil
    rdi = t115;

    // 0x141d965fd: and rdx, r8
    rdx = t116;

    // 0x141d96603: lea r8d, [rcx + rdi]
    r8 = t117;

    // 0x141d96607: adc ecx, edi
    rcx = t118;

    // 0x141d96613: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3222;

    // 0x141d96632: add rdi, r9
    rdi = t119;

    // 0x141d96635: add rdi, rdx
    rdi = t120;

    // 0x141d96638: dec ecx
    rcx = t121;

    // 0x141d9663a: shr ecx, 0x1e
    rcx = t122;

    // 0x141d9663d: and ecx, 1
    rcx = t123;

    // 0x141d96640: mov r12, rbx
    r12 = v5628;

    // 0x141d96647: shr rdi, 0x3f
    rdi = t124;

    // 0x141d9664b: xor edi, r12d
    rdi = t125;

    // 0x141d96651: xor bl, cl
    rbx = t126;

    // 0x141d96653: and bl, dil
    rbx = t127;

    // 0x141d96656: xor bl, cl
    rbx = t128;

    // 0x141d96658: shl r8, 0x21
    r8 = t129;

    // 0x141d9665c: or r8, rax
    r8 = t130;

    // 0x141d96669: mov rax, r8
    rax = v5816;

    // 0x141d9666c: xor rax, r10
    rax = t131;

    // 0x141d9666f: imul rax, r10
    rax = t132;

    // 0x141d96673: mov rcx, rax
    rcx = v5834;

    // 0x141d96676: shr rcx, 0x3c
    rcx = t133;

    // 0x141d9667a: mov rdx, rax
    rdx = v5834;

    // 0x141d9667d: shr rdx, 0x20
    rdx = t134;

    // 0x141d96681: shr rdx, cl
    rdx = t135;

    // 0x141d96684: xor rdx, rax
    rdx = t136;

    // 0x141d96691: mov rsi, r8
    rsi = v5816;

    // 0x141d96694: xor rsi, r9
    rsi = t137;

    // 0x141d96697: imul rsi, r9
    rsi = t138;

    // 0x141d9669b: mov rcx, rsi
    rcx = v5881;

    // 0x141d9669e: shr rcx, 0x3c
    rcx = t139;

    // 0x141d966a2: mov rax, rsi
    rax = v5881;

    // 0x141d966a5: shr rax, 0x20
    rax = t140;

    // 0x141d966a9: shr rax, cl
    rax = t141;

    // 0x141d966ac: imul rdx, r10
    rdx = t142;

    // 0x141d966b0: xor rax, rsi
    rax = t143;

    // 0x141d966b3: imul rax, r9
    rax = t144;

    // 0x141d966b7: xor rax, rdx
    rax = t145;

    // 0x141d966c4: mov r9, r8
    r9 = v5816;

    // 0x141d966c7: xor r9, rsi
    r9 = t146;

    // 0x141d966ca: imul r9, rsi
    r9 = t147;

    // 0x141d966ce: mov rcx, r9
    rcx = v5943;

    // 0x141d966d1: shr rcx, 0x3c
    rcx = t148;

    // 0x141d966d5: mov r10, r9
    r10 = v5943;

    // 0x141d966d8: shr r10, 0x20
    r10 = t149;

    // 0x141d966dc: shr r10, cl
    r10 = t150;

    // 0x141d966e9: xor rcx, rax
    rcx = t151;

    // 0x141d966ec: xor r10, r9
    r10 = t152;

    // 0x141d966ef: imul r10, rsi
    r10 = t153;

    // 0x141d966f3: xor r10, rdx
    r10 = t154;

    // 0x141d96700: xor rax, r10
    rax = t155;

    // 0x141d96703: or rax, rcx
    rax = t156;

    // 0x141d96710: xor r8, rsi
    r8 = t157;

    // 0x141d96713: imul r8, rsi
    r8 = t158;

    // 0x141d96717: mov rcx, r8
    rcx = v6024;

    // 0x141d9671a: shr rcx, 0x3c
    rcx = t159;

    // 0x141d9671e: mov r9, r8
    r9 = v6024;

    // 0x141d96721: shr r9, 0x20
    r9 = t160;

    // 0x141d96725: shr r9, cl
    r9 = t161;

    // 0x141d96728: xor r9, r8
    r9 = t162;

    // 0x141d9672b: imul r9, rsi
    r9 = t163;

    // 0x141d9672f: xor r9, rdx
    r9 = t164;

    // 0x141d9673c: xor rcx, r9
    rcx = t165;

    // 0x141d9673f: or rcx, rax
    rcx = t166;

    // 0x141d96742: not bl
    rbx = t167;

    // 0x141d96744: setne al
    rax = t168;

    // 0x141d96747: and al, bl
    rax = t169;

    // 0x141d96749: xor r12b, al
    r12 = t170;

    // 0x141d9674c: and r12b, dil
    r12 = t171;

    // 0x141d9674f: xor r12b, al
    r12 = t172;

    // 0x141d96752: or r12b, byte ptr [rbp - 1]
    r12 = t173;

    // 0x141d96756: movzx ecx, r12b
    rcx = t174;

    // 0x141d9675d: add r13, qword ptr [rbp - 0x20]
    r13 = t175;

    // 0x141d96761: add r13, qword ptr [rbp - 0x78]
    r13 = t176;

    // 0x141d96765: add r13, qword ptr [rbp - 0x80]
    r13 = v6145;

    // 0x141d96769: add r11, r14
    r11 = v5442;

    // 0x141d9676c: add r13, r14
    r13 = v6153;

    // 0x141d9676f: neg r11
    r11 = t177;

    // 0x141d9677c: add rax, r11
    rax = t178;

    // 0x141d9677f: add rax, 0xb156a
    rax = t179;

    // 0x141d96789: add r13, rax
    r13 = v6169;

    // 0x141d9678c: mov rax, qword ptr [rbp - 0x30]
    rax = v4238;

    // 0x141d96790: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3300;

    // 0x141d9679e: mov rsi, rdx
    rsi = v6223;

    // 0x141d967a8: add rsi, rdx
    rsi = v6234;

    // 0x141d967d4: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3279;

    // 0x141d967db: add rdx, r9
    rdx = v6315;

    // 0x141d967de: sub rdx, rax
    rdx = v6317;

    // 0x141d967e1: add rdx, rdi
    rdx = v6325;

    // 0x141d967e4: imul rdx, qword ptr [rbp - 0x60]
    rdx = v6333;

    // 0x141d967e9: mov rdi, r10
    rdi = v6217;

    // 0x141d967ec: sub rdi, rax
    rdi = v6345;

    // 0x141d967ef: sub rdi, rdx
    rdi = t180;

    // 0x141d967f2: mov r8, r15
    r8 = v5512;

    // 0x141d967f5: add r9, r15
    r9 = t181;

    // 0x141d967f8: sub r9, rax
    r9 = v6365;

    // 0x141d967fb: add rax, qword ptr [rbp - 0x40]
    rax = v3182;

    // 0x141d967ff: mov rsi, rdi
    rsi = v6355;

    // 0x141d96802: mov r10, qword ptr [rbp - 0x98]
    r10 = v4632;

    // 0x141d96809: imul rsi, r10
    rsi = t182;

    // 0x141d9680d: sub r9, rsi
    r9 = t183;

    // 0x141d96810: sub r9, rdx
    r9 = t184;

    // 0x141d96816: mov rdx, rdi
    rdx = v6355;

    // 0x141d96819: sub rdx, rsi
    rdx = t185;

    // 0x141d9681c: add rax, rsi
    rax = t186;

    // 0x141d9681f: mov r14, qword ptr [rbp - 0x50]
    r14 = v5031;

    // 0x141d96823: mov rdi, r14
    rdi = v6439;

    // 0x141d96826: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5003;

    // 0x141d9682a: or rdi, rbx
    rdi = v6443;

    // 0x141d96831: mov rsi, r9
    rsi = v6405;

    // 0x141d96834: imul rsi, rdi
    rsi = v6463;

    // 0x141d96838: sub rdx, rsi
    rdx = t187;

    // 0x141d9683b: add rax, rsi
    rax = t188;

    // 0x141d96848: add r11, rax
    r11 = t189;

    // 0x141d9684b: mov rdi, rcx
    rdi = v6130;

    // 0x141d9684e: mov r9, qword ptr [rbp - 0x10]
    r9 = v5460;

    // 0x141d96852: or rdi, r9
    rdi = v6497;

    // 0x141d96859: add r11, rdx
    r11 = v6487;

    // 0x141d96860: mov r15b, byte ptr [rbp - 2]
    r15 = t190;

    // 0x141d96864: or r15b, r12b
    r15 = t190;

    // 0x141d96871: mov r9, r8
    r9 = v6363;

    // 0x141d96874: mov rax, qword ptr [rbp - 0x88]
    rax = v5499;

    // 0x141d9687b: sub rax, r8
    rax = t191;

    // 0x141d96884: or rdx, r14
    rdx = v6561;

    // 0x141d96887: or rdx, r10
    rdx = t192;

    // 0x141d9688a: mov r8, r10
    r8 = v6391;

    // 0x141d9688d: or rdx, rcx
    rdx = v6575;

    // 0x141d96894: imul rax, rdx
    rax = t193;

    // 0x141d96898: add rax, r9
    rax = t194;

    // 0x141d9689b: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4565;

    // 0x141d968a2: or r9, qword ptr [rbp - 0xb8]
    r9 = t195;

    // 0x141d968b7: mov r14, qword ptr [rbp - 0x68]
    r14 = v2792;

    // 0x141d968bb: imul rbx, r14
    rbx = t196;

    // 0x141d968bf: or r9, qword ptr [rbp - 0xc0]
    r9 = t197;

    // 0x141d968d0: lea rsi, [rsi + r13 - 0xb156a]
    rsi = t198;

    // 0x141d968dc: mov r13, qword ptr [rbp - 0x48]
    r13 = v3749;

    // 0x141d968ec: setne r9b
    r9 = t199;

    // 0x141d968f0: or r9b, r12b
    r9 = t199;

    // 0x141d968f3: and r9b, r15b
    r9 = t200;

    // 0x141d968f6: movzx r11d, r9b
    r11 = t201;

    // 0x141d968fa: mov r15, qword ptr [rbp - 0x40]
    r15 = v6445;

    // 0x141d968fe: or r11, r15
    r11 = t202;

    // 0x141d96901: imul r11, r14
    r11 = t203;

    // 0x141d9690f: imul r9, r11
    r9 = t204;

    // 0x141d96913: add r9, rbx
    r9 = t205;

    // 0x141d96916: imul r11, r10
    r11 = t206;

    // 0x141d96924: imul r10, r14
    r10 = t207;

    // 0x141d96932: add rbx, r10
    rbx = t208;

    // 0x141d9693f: imul r10, r14
    r10 = t209;

    // 0x141d96943: add rbx, r11
    rbx = t210;

    // 0x141d96946: add r10, r11
    r10 = t211;

    // 0x141d9694e: add r9, rbx
    r9 = v6729;

    // 0x141d96951: sub r10, rbx
    r10 = v6771;

    // 0x141d9695e: add r11, r10
    r11 = t212;

    // 0x141d96965: add r11, r9
    r11 = v6783;

    // 0x141d96968: mov rax, r13
    rax = v6655;

    // 0x141d96972: mov r9, r8
    r9 = v6582;

    // 0x141d96975: mov r13, r8
    r13 = v6582;

    // 0x141d96978: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3323;

    // 0x141d9699c: add r10, rbx
    r10 = v6838;

    // 0x141d9699f: mov r9, r11
    r9 = v6852;

    // 0x141d969a2: sub r9, rbx
    r9 = v6864;

    // 0x141d969a5: add r9, qword ptr [rbp - 0xf0]
    r9 = v3731;

    // 0x141d969ac: imul r9, r15
    r9 = v6874;

    // 0x141d969b0: mov r8, r15
    r8 = v6710;

    // 0x141d969b3: add r10, r9
    r10 = v6882;

    // 0x141d969bd: add r11, r10
    r11 = v6888;

    // 0x141d969c7: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4062;

    // 0x141d969ce: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4661;

    // 0x141d969d5: sub rsi, r14
    rsi = t213;

    // 0x141d969e2: add r9, rsi
    r9 = t214;

    // 0x141d969e5: mov rax, qword ptr [rbp - 0x30]
    rax = v4238;

    // 0x141d969e9: mov rsi, rax
    rsi = v6949;

    // 0x141d969fa: imul r9, r13
    r9 = t215;

    // 0x141d96a08: add r11, rax
    r11 = v6963;

    // 0x141d96a0b: mov r10, qword ptr [rbp - 0x60]
    r10 = v4448;

    // 0x141d96a0f: imul r11, r10
    r11 = v6965;

    // 0x141d96a27: imul r15, r13
    r15 = t216;

    // 0x141d96a2b: or r13, r10
    r13 = t217;

    // 0x141d96a38: mov rax, qword ptr [rbp - 0xa0]
    rax = v5514;

    // 0x141d96a3f: imul r10, rax
    r10 = t218;

    // 0x141d96a43: imul r13, rax
    r13 = t219;

    // 0x141d96a51: imul rbx, r13
    rbx = t220;

    // 0x141d96a55: add rbx, r10
    rbx = t221;

    // 0x141d96a62: imul r10, r13
    r10 = t222;

    // 0x141d96a70: imul rcx, rax
    rcx = t223;

    // 0x141d96a74: add rcx, r10
    rcx = t224;

    // 0x141d96a77: imul rcx, r8
    rcx = v7057;

    // 0x141d96a7b: add rbx, rcx
    rbx = t225;

    // 0x141d96a7e: sub r10, rcx
    r10 = t226;

    // 0x141d96a8b: imul rcx, rax
    rcx = t227;

    // 0x141d96a99: imul rdi, rax
    rdi = t228;

    // 0x141d96a9d: add rcx, r10
    rcx = t229;

    // 0x141d96aa0: add rdi, r10
    rdi = t230;

    // 0x141d96aa3: mov r12, qword ptr [rbp - 0x10]
    r12 = v5460;

    // 0x141d96aab: add rbx, rcx
    rbx = v7069;

    // 0x141d96aae: sub rdi, rcx
    rdi = v7105;

    // 0x141d96ab1: mov r8, qword ptr [rbp - 0x38]
    r8 = v6130;

    // 0x141d96ab9: add rdi, rbx
    rdi = v7119;

    // 0x141d96abc: mov r13, qword ptr [rbp - 0x48]
    r13 = v3749;

    // 0x141d96ac7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5431;

    // 0x141d96ad4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5628;

    // 0x141d96adb: mov rax, qword ptr [rbp - 0xa8]
    rax = v5527;

    // 0x141d96ae2: sub rax, rdi
    rax = v7188;

    // 0x141d96ae5: imul rax, rdx
    rax = t231;

    // 0x141d96ae9: add rax, rdi
    rax = v7198;

    // 0x141d96af3: mov rbx, r14
    rbx = v6927;

    // 0x141d96af6: lea rcx, [r14 + r9]
    rcx = t232;

    // 0x141d96afa: mov rax, qword ptr [rbp - 0xc8]
    rax = v5100;

    // 0x141d96b01: sub rax, rcx
    rax = t233;

    // 0x141d96b0e: add rdx, rax
    rdx = t234;

    // 0x141d96b11: mov r14, qword ptr [rbp - 0x50]
    r14 = v5031;

    // 0x141d96b19: add rcx, rdx
    rcx = v7223;

    // 0x141d96b26: sub rdi, rcx
    rdi = t235;

    // 0x141d96b2d: add rcx, rdi
    rcx = v7251;

    // 0x141d96b3a: sub r10, rcx
    r10 = t236;

    // 0x141d96b3d: mov rcx, rbx
    rcx = v7221;

    // 0x141d96b44: add rcx, r9
    rcx = t237;

    // 0x141d96b47: add rcx, rdx
    rcx = v7301;

    // 0x141d96b4a: add rcx, rdi
    rcx = v7309;

    // 0x141d96b4d: mov rdx, rcx
    rdx = v7317;

    // 0x141d96b5a: add rcx, rdx
    rcx = t238;

    // 0x141d96b5d: mov rax, r8
    rax = v7135;

    // 0x141d96b64: add rcx, r10
    rcx = v7329;

    // 0x141d96b6e: mov r9, qword ptr [rbp - 0x30]
    r9 = v6979;

    // 0x141d96b72: sub r9, r15
    r9 = t239;

    // 0x141d96b7f: add rcx, r9
    rcx = t240;

    // 0x141d96b82: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7374;

    // 0x141d96b87: sub r9, rcx
    r9 = t241;

    // 0x141d96b94: add rdx, r9
    rdx = t242;

    // 0x141d96b9b: sub r9, rdx
    r9 = v7386;

    // 0x141d96ba8: add rdi, r9
    rdi = t243;

    // 0x141d96bbd: sub r9, rdi
    r9 = v7408;

    // 0x141d96bc0: add r9, r8
    r9 = t244;

    // 0x141d96bc7: add rsi, qword ptr [rbp - 0xf8]
    rsi = v3751;

    // 0x141d96bd1: add rsi, r15
    rsi = t245;

    // 0x141d96bd4: add rsi, rcx
    rsi = t246;

    // 0x141d96bd7: add rsi, rdx
    rsi = v7480;

    // 0x141d96bda: add rsi, rdi
    rsi = v7488;

    // 0x141d96bdd: add rsi, r9
    rsi = v7496;

    // 0x141d96bea: add rax, rsi
    rax = t247;

    // 0x141d96bed: add rax, qword ptr [rbp - 0x28]
    rax = t248;

    // 0x141d96bf1: mov r12, r13
    r12 = v7149;

    // 0x141d96bfb: pop rbp
    rbp = v2057;

    // 0x140412f51: mov rsp, r12
    rsp = v7530;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6510;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6606;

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
    rsi = v6813;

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
    rax = v6908;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7141;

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
    rdx = v7202;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140412f61: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee77 = t256;
    *(uint8_t*)0x7fff001fee76 = t257;
    *(uint8_t*)0x7fff001fee75 = t258;
    *(uint8_t*)0x7fff001fee74 = t259;
    *(uint8_t*)0x7fff001fee73 = t260;
    *(uint8_t*)0x7fff001fee72 = t261;
    *(uint8_t*)0x7fff001fee71 = t262;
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
    *(uint8_t*)0x7fff001fee97 = t263;
    *(uint8_t*)0x7fff001fee96 = t264;
    *(uint8_t*)0x7fff001fee95 = t265;
    *(uint8_t*)0x7fff001fee94 = t266;
    *(uint8_t*)0x7fff001fee93 = t267;
    *(uint8_t*)0x7fff001fee92 = t268;
    *(uint8_t*)0x7fff001fee91 = t269;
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
    *(uint8_t*)0x7fff001feecf = t270;
    *(uint8_t*)0x7fff001feece = t271;
    *(uint8_t*)0x7fff001feecd = t272;
    *(uint8_t*)0x7fff001feecc = t273;
    *(uint8_t*)0x7fff001feecb = t274;
    *(uint8_t*)0x7fff001feeca = t275;
    *(uint8_t*)0x7fff001feec9 = t276;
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
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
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
    *(uint8_t*)0x7fff001fef2f = t284;
    *(uint8_t*)0x7fff001fef2e = t285;
    *(uint8_t*)0x7fff001fef2d = t286;
    *(uint8_t*)0x7fff001fef2c = t287;
    *(uint8_t*)0x7fff001fef2b = t288;
    *(uint8_t*)0x7fff001fef2a = t289;
    *(uint8_t*)0x7fff001fef29 = t290;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t291;
    *(uint8_t*)0x7fff001fef3e = t292;
    *(uint8_t*)0x7fff001fef3d = t293;
    *(uint8_t*)0x7fff001fef3c = t294;
    *(uint8_t*)0x7fff001fef3b = t295;
    *(uint8_t*)0x7fff001fef3a = t296;
    *(uint8_t*)0x7fff001fef39 = t297;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t298;
    *(uint8_t*)0x7fff001fef46 = t299;
    *(uint8_t*)0x7fff001fef45 = t300;
    *(uint8_t*)0x7fff001fef44 = t301;
    *(uint8_t*)0x7fff001fef43 = t302;
    *(uint8_t*)0x7fff001fef42 = t303;
    *(uint8_t*)0x7fff001fef41 = t304;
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
    *(uint8_t*)0x7fff001fef67 = t305;
    *(uint8_t*)0x7fff001fef66 = t306;
    *(uint8_t*)0x7fff001fef65 = t307;
    *(uint8_t*)0x7fff001fef64 = t308;
    *(uint8_t*)0x7fff001fef63 = t309;
    *(uint8_t*)0x7fff001fef62 = t310;
    *(uint8_t*)0x7fff001fef61 = t311;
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
    *(uint8_t*)0x7fff001fef97 = t312;
    *(uint8_t*)0x7fff001fef96 = t313;
    *(uint8_t*)0x7fff001fef95 = t314;
    *(uint8_t*)0x7fff001fef94 = t315;
    *(uint8_t*)0x7fff001fef93 = t316;
    *(uint8_t*)0x7fff001fef92 = t317;
    *(uint8_t*)0x7fff001fef91 = t318;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t319;
    *(uint8_t*)0x7fff001fef9e = t320;
    *(uint8_t*)0x7fff001fef9d = t321;
    *(uint8_t*)0x7fff001fef9c = t322;
    *(uint8_t*)0x7fff001fef9b = t323;
    *(uint8_t*)0x7fff001fef9a = t324;
    *(uint8_t*)0x7fff001fef99 = t325;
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
    *(uint8_t*)0x7fff001fefb7 = t326;
    *(uint8_t*)0x7fff001fefb6 = t327;
    *(uint8_t*)0x7fff001fefb5 = t328;
    *(uint8_t*)0x7fff001fefb4 = t329;
    *(uint8_t*)0x7fff001fefb3 = t330;
    *(uint8_t*)0x7fff001fefb2 = t331;
    *(uint8_t*)0x7fff001fefb1 = t332;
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

    // 0x14044c890: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14137eec7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14137eed8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d95c8a: push rbp
    *(uint8_t*)0x7fff001fee37 = t305;
    *(uint8_t*)0x7fff001fee36 = t306;
    *(uint8_t*)0x7fff001fee35 = t307;
    *(uint8_t*)0x7fff001fee34 = t308;
    *(uint8_t*)0x7fff001fee33 = t309;
    *(uint8_t*)0x7fff001fee32 = t310;
    *(uint8_t*)0x7fff001fee31 = t311;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d95cbb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141d95cd8: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1586354a1f1f978e;

    // 0x141d95cec: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5611e403f0b0ce46;

    // 0x141d95d00: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5611e403f0b0ce45;

    // 0x141d95d06: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141d95d0f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2841;

    // 0x141d95d54: cmp r13, r8
    *(bytes<0>*)<sym> = 0xe29355127c92f69c;

    // 0x141d95d8a: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2959;

    // 0x141d95d97: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t340;
    *(uint8_t*)0x7fff001fee1e = t341;
    *(uint8_t*)0x7fff001fee1d = t342;
    *(uint8_t*)0x7fff001fee1c = t343;
    *(uint8_t*)0x7fff001fee1b = t344;
    *(uint8_t*)0x7fff001fee1a = t345;
    *(uint8_t*)0x7fff001fee19 = t346;
    *(uint64_t*)0x7fff001fee18 = v3037;

    // 0x141d95dc5: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2862;

    // 0x141d95e17: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3182;

    // 0x141d95e28: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3222;

    // 0x141d95e63: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xf4;
    *(uint8_t*)0x7fff001fed4e = 0x94;
    *(uint8_t*)0x7fff001fed4d = 0x56;
    *(uint8_t*)0x7fff001fed4c = 0xa9;
    *(uint8_t*)0x7fff001fed4b = 0x59;
    *(uint8_t*)0x7fff001fed4a = 0x2a;
    *(uint8_t*)0x7fff001fed49 = 0xa;
    *(uint64_t*)0x7fff001fed48 = v3279;

    // 0x141d95e72: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t347;
    *(uint8_t*)0x7fff001fed5e = t348;
    *(uint8_t*)0x7fff001fed5d = t349;
    *(uint8_t*)0x7fff001fed5c = t350;
    *(uint8_t*)0x7fff001fed5b = t351;
    *(uint8_t*)0x7fff001fed5a = t352;
    *(uint8_t*)0x7fff001fed59 = t353;
    *(uint64_t*)0x7fff001fed58 = v3300;

    // 0x141d95e85: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3323;

    // 0x141d95f12: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d95f19: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x9a49ce;

    // 0x141d95f52: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d95f60: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d95f71: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xf3f7be;

    // 0x141d95f96: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x39;
    *(uint8_t*)0x7fff001fed46 = 0x21;
    *(uint8_t*)0x7fff001fed45 = 0xe7;
    *(uint8_t*)0x7fff001fed44 = 0xef;
    *(uint8_t*)0x7fff001fed43 = 0x7c;
    *(uint8_t*)0x7fff001fed42 = 0x9a;
    *(uint8_t*)0x7fff001fed41 = 0x49;
    *(uint64_t*)0x7fff001fed40 = v3731;

    // 0x141d95fa7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3751;

    // 0x141d960b6: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xa6;
    *(uint8_t*)0x7fff001fed56 = 0xea;
    *(uint8_t*)0x7fff001fed55 = 0x8f;
    *(uint8_t*)0x7fff001fed54 = 0x72;
    *(uint8_t*)0x7fff001fed53 = 0x60;
    *(uint8_t*)0x7fff001fed52 = 0x5d;
    *(uint8_t*)0x7fff001fed51 = 0xef;
    *(uint64_t*)0x7fff001fed50 = v4062;

    // 0x141d9610e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x99b7b424e55df457;

    // 0x141d9611e: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v3749;

    // 0x141d9614a: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4238;

    // 0x141d96194: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t354;
    *(uint8_t*)0x7fff001fed76 = t355;
    *(uint8_t*)0x7fff001fed75 = t356;
    *(uint8_t*)0x7fff001fed74 = t357;
    *(uint8_t*)0x7fff001fed73 = t358;
    *(uint8_t*)0x7fff001fed72 = t359;
    *(uint8_t*)0x7fff001fed71 = t360;
    *(uint64_t*)0x7fff001fed70 = v4327;

    // 0x141d961d7: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t361;
    *(uint8_t*)0x7fff001fed7e = t362;
    *(uint8_t*)0x7fff001fed7d = t363;
    *(uint8_t*)0x7fff001fed7c = t364;
    *(uint8_t*)0x7fff001fed7b = t365;
    *(uint8_t*)0x7fff001fed7a = t366;
    *(uint8_t*)0x7fff001fed79 = t367;
    *(uint64_t*)0x7fff001fed78 = v4407;

    // 0x141d961e8: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x9a;

    // 0x141d961f8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4448;

    // 0x141d96257: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t368;
    *(uint8_t*)0x7fff001fed86 = t369;
    *(uint8_t*)0x7fff001fed85 = t370;
    *(uint8_t*)0x7fff001fed84 = t371;
    *(uint8_t*)0x7fff001fed83 = t372;
    *(uint8_t*)0x7fff001fed82 = t373;
    *(uint8_t*)0x7fff001fed81 = t374;
    *(uint64_t*)0x7fff001fed80 = v4565;

    // 0x141d96289: movzx ecx, r13b
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x141d9628d: and r11d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x141d96290: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t378;
    *(uint8_t*)0x7fff001fed9e = t379;
    *(uint8_t*)0x7fff001fed9d = t380;
    *(uint8_t*)0x7fff001fed9c = t381;
    *(uint8_t*)0x7fff001fed9b = t382;
    *(uint8_t*)0x7fff001fed9a = t383;
    *(uint8_t*)0x7fff001fed99 = t384;
    *(uint64_t*)0x7fff001fed98 = v4632;

    // 0x141d962a1: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t385;
    *(uint8_t*)0x7fff001fed66 = t386;
    *(uint8_t*)0x7fff001fed65 = t387;
    *(uint8_t*)0x7fff001fed64 = t388;
    *(uint8_t*)0x7fff001fed63 = t389;
    *(uint8_t*)0x7fff001fed62 = t390;
    *(uint8_t*)0x7fff001fed61 = t391;
    *(uint64_t*)0x7fff001fed60 = v4661;

    // 0x141d963c9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5003;

    // 0x141d963e2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5031;

    // 0x141d96412: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xd3;
    *(uint8_t*)0x7fff001fed6e = 0xd2;
    *(uint8_t*)0x7fff001fed6d = 0xa7;
    *(uint8_t*)0x7fff001fed6c = 0xb2;
    *(uint8_t*)0x7fff001fed6b = 0x30;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0xe9;
    *(uint64_t*)0x7fff001fed68 = v5100;

    // 0x141d96422: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t392;
    *(uint8_t*)0x7fff001fedbe = t393;
    *(uint8_t*)0x7fff001fedbd = t394;
    *(uint8_t*)0x7fff001fedbc = t395;
    *(uint8_t*)0x7fff001fedbb = t396;
    *(uint8_t*)0x7fff001fedba = t397;
    *(uint8_t*)0x7fff001fedb9 = t398;
    *(uint64_t*)0x7fff001fedb8 = v5016;

    // 0x141d96517: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5414;

    // 0x141d9653b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5460;

    // 0x141d9654d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x81;
    *(uint8_t*)0x7fff001fee16 = 0xee;
    *(uint8_t*)0x7fff001fee15 = 0x85;
    *(uint8_t*)0x7fff001fee14 = 0x8d;
    *(uint8_t*)0x7fff001fee13 = 0xfe;
    *(uint8_t*)0x7fff001fee12 = 0x7;
    *(uint8_t*)0x7fff001fee11 = 0xa1;
    *(uint64_t*)0x7fff001fee10 = v5486;

    // 0x141d96555: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t399;
    *(uint8_t*)0x7fff001fedae = t400;
    *(uint8_t*)0x7fff001fedad = t401;
    *(uint8_t*)0x7fff001fedac = t402;
    *(uint8_t*)0x7fff001fedab = t403;
    *(uint8_t*)0x7fff001fedaa = t404;
    *(uint8_t*)0x7fff001feda9 = t405;
    *(uint64_t*)0x7fff001feda8 = v5499;

    // 0x141d96567: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t406;
    *(uint8_t*)0x7fff001fed96 = t407;
    *(uint8_t*)0x7fff001fed95 = t408;
    *(uint8_t*)0x7fff001fed94 = t409;
    *(uint8_t*)0x7fff001fed93 = t410;
    *(uint8_t*)0x7fff001fed92 = t411;
    *(uint8_t*)0x7fff001fed91 = t412;
    *(uint64_t*)0x7fff001fed90 = v5514;

    // 0x141d96575: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t413;
    *(uint8_t*)0x7fff001fed8e = t414;
    *(uint8_t*)0x7fff001fed8d = t415;
    *(uint8_t*)0x7fff001fed8c = t416;
    *(uint8_t*)0x7fff001fed8b = t417;
    *(uint8_t*)0x7fff001fed8a = t418;
    *(uint8_t*)0x7fff001fed89 = t419;
    *(uint64_t*)0x7fff001fed88 = v5527;

    // 0x141d9658e: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t420;
    *(uint8_t*)0x7fff001fee2f = t420;

    // 0x141d965a2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xc4;
    *(uint8_t*)0x7fff001feda6 = 0x98;
    *(uint8_t*)0x7fff001feda5 = 0x8f;
    *(uint8_t*)0x7fff001feda4 = 0x11;
    *(uint8_t*)0x7fff001feda3 = 0xb8;
    *(uint8_t*)0x7fff001feda2 = 0x11;
    *(uint8_t*)0x7fff001feda1 = 0x97;
    *(uint64_t*)0x7fff001feda0 = v5431;

    // 0x141d965cc: add ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x141d965ed: cmp rsi, rax
    *(bytes<0>*)<sym> = t422;

    // 0x141d965f5: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5628;

    // 0x141d96600: cmp rdx, rax
    *(bytes<0>*)<sym> = t423;

    // 0x141d96603: lea r8d, [rcx + rdi]
    *(bytes<0>*)<sym> = t424;

    // 0x141d96607: adc ecx, edi
    *(bytes<0>*)<sym> = t425;

    // 0x141d96617: mov qword ptr [rdx + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x39;
    *(uint8_t*)0x7fff001ff00e = 0x21;
    *(uint8_t*)0x7fff001ff00d = 0xe7;
    *(uint8_t*)0x7fff001ff00c = 0xef;
    *(uint8_t*)0x7fff001ff00b = 0x7c;
    *(uint8_t*)0x7fff001ff00a = 0x9a;
    *(uint8_t*)0x7fff001ff009 = 0x49;
    *(uint64_t*)0x7fff001ff008 = v3816;

    // 0x141d96638: dec ecx
    *(bytes<0>*)<sym> = t426;

    // 0x141d9663a: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t427;

    // 0x141d9663d: and ecx, 1
    *(bytes<0>*)<sym> = t428;

    // 0x141d9664b: xor edi, r12d
    *(bytes<0>*)<sym> = t429;

    // 0x141d96756: movzx ecx, r12b
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x141d967b5: cmp rdx, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d967bd: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6258;

    // 0x141d9682d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6445;

    // 0x141d96890: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6130;

    // 0x141d968d8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t432;
    *(uint8_t*)0x7fff001fee0e = t433;
    *(uint8_t*)0x7fff001fee0d = t434;
    *(uint8_t*)0x7fff001fee0c = t435;
    *(uint8_t*)0x7fff001fee0b = t436;
    *(uint8_t*)0x7fff001fee0a = t437;
    *(uint8_t*)0x7fff001fee09 = t438;
    *(uint64_t*)0x7fff001fee08 = v6642;

    // 0x141d968e0: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t432;
    *(uint8_t*)0x7fff001fee46 = t433;
    *(uint8_t*)0x7fff001fee45 = t434;
    *(uint8_t*)0x7fff001fee44 = t435;
    *(uint8_t*)0x7fff001fee43 = t436;
    *(uint8_t*)0x7fff001fee42 = t437;
    *(uint8_t*)0x7fff001fee41 = t438;
    *(uint64_t*)0x7fff001fee40 = v6642;

    // 0x141d968e4: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
    *(uint64_t*)0x7fff001fee48 = v6510;

    // 0x141d968e8: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t446;
    *(uint8_t*)0x7fff001fee76 = t447;
    *(uint8_t*)0x7fff001fee75 = t448;
    *(uint8_t*)0x7fff001fee74 = t449;
    *(uint8_t*)0x7fff001fee73 = t450;
    *(uint8_t*)0x7fff001fee72 = t451;
    *(uint8_t*)0x7fff001fee71 = t452;
    *(uint64_t*)0x7fff001fee70 = v6606;

    // 0x141d968f6: movzx r11d, r9b
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x141d9696b: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t455;
    *(uint8_t*)0x7fff001feece = t456;
    *(uint8_t*)0x7fff001feecd = t457;
    *(uint8_t*)0x7fff001feecc = t458;
    *(uint8_t*)0x7fff001feecb = t459;
    *(uint8_t*)0x7fff001feeca = t460;
    *(uint8_t*)0x7fff001feec9 = t461;
    *(uint64_t*)0x7fff001feec8 = v6813;

    // 0x141d969c0: mov qword ptr [rax + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x39;
    *(uint8_t*)0x7fff001fef36 = 0x21;
    *(uint8_t*)0x7fff001fef35 = 0xe7;
    *(uint8_t*)0x7fff001fef34 = 0xef;
    *(uint8_t*)0x7fff001fef33 = 0x7c;
    *(uint8_t*)0x7fff001fef32 = 0x9a;
    *(uint8_t*)0x7fff001fef31 = 0x49;
    *(uint64_t*)0x7fff001fef30 = v6908;

    // 0x141d96a16: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x81;
    *(uint8_t*)0x7fff001fee06 = 0xb5;
    *(uint8_t*)0x7fff001fee05 = 0x75;
    *(uint8_t*)0x7fff001fee04 = 0x54;
    *(uint8_t*)0x7fff001fee03 = 0xb5;
    *(uint8_t*)0x7fff001fee02 = 0xd7;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6979;

    // 0x141d96ac0: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t462;
    *(uint8_t*)0x7fff001fef3e = t463;
    *(uint8_t*)0x7fff001fef3d = t464;
    *(uint8_t*)0x7fff001fef3c = t465;
    *(uint8_t*)0x7fff001fef3b = t466;
    *(uint8_t*)0x7fff001fef3a = t467;
    *(uint8_t*)0x7fff001fef39 = t468;
    *(uint64_t*)0x7fff001fef38 = v7141;

    // 0x141d96aec: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v7202;

    // 0x141d96b67: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t476;
    *(uint8_t*)0x7fff001fefde = t477;
    *(uint8_t*)0x7fff001fefdd = t478;
    *(uint8_t*)0x7fff001fefdc = t479;
    *(uint8_t*)0x7fff001fefdb = t480;
    *(uint8_t*)0x7fff001fefda = t481;
    *(uint8_t*)0x7fff001fefd9 = t482;
    *(uint64_t*)0x7fff001fefd8 = v7343;

    // 0x140412f54: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = 0x140412f59;

    // 0x140412f61: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x2f;
    *(uint64_t*)0x7fff001feff8 = 0x140412f65;

    // 0x3921e7ef7c9a6116: add byte ptr [rax], al
    *(uint8_t*)0x3921e7ef7c9a49ce = 0xc6;
```
