# Devirtualized pseudocode — chain driver_1404551b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404551b0` |
| seed | `0xba3b94406940d92` |
| insns_emulated | `3333` |
| expected_insns | `1077` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1e357c8d9dd39264` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1042 |
| raw mem_writes | 5598 |
| stmts after lifting | 2398 |
| constant-only writes before fold | 1114 |
| constant-only writes after fold  | 1114 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 563 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1e357c8d9dd3817e
   rcx = 0xaed2d4f3e130697
   rdx = 0x2a28b0ac1734e3c5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x1e357c8d9dd39266
```

## CSE common sub-expressions

```
    t1 = (v2837 - v2831)
    t2 = (v2988 + v2960)
    t3 = (v2960 + v2057)
    t4 = (v4231 ^ v4227)
    t5 = (v4233 * v4227)
    t6 = (v4244 >> 0x3c)
    t7 = (v4270 >> 0x1e)
    t8 = zext<?>(v4281)
    t9 = (v4274 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t10 = (v4284 ^ v4240)
   t11 = (v4311 * v4227)
   t12 = (v4324 ^ v4322)
   t13 = (v4326 * v4322)
   t14 = (v4337 >> 0x3c)
   t15 = (v4346 >> 0x1e)
   t16 = zext<?>(v4357)
   t17 = (v4350 >> (zext<64>(extract<7:0>(v4339)) & 0x3f))
   t18 = (v4360 ^ v4333)
   t19 = (v4367 * v4322)
   t20 = (v4374 ^ v4318)
   t21 = (v4385 ^ v4378)
   t22 = (v4409 ^ v4407)
   t23 = (v4411 * v4407)
   t24 = (v4422 >> 0x3c)
   t25 = (v4431 >> 0x1e)
   t26 = zext<?>(v4442)
   t27 = (v4435 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t28 = (v4445 ^ v4418)
   t29 = (v4452 * v4407)
   t30 = (v4459 ^ v4318)
   t31 = (v4470 ^ v4463)
   t32 = (v4567 | v4479)
   t33 = concat(0x29196958cd7575, ((v4574 == 1) ? 0x1 : 0x0))
   t34 = (v4580 ^ v4578)
   t35 = (v4582 * v4578)
   t36 = (v4593 >> 0x3c)
   t37 = (v4602 >> 0x1e)
   t38 = zext<?>(v4613)
   t39 = (v4606 >> (zext<64>(extract<7:0>(v4595)) & 0x3f))
   t40 = (v4616 ^ v4589)
   t41 = (v4623 * v4578)
   t42 = concat(0x0, (0x1 & ((v4574 == 1) ? 0x1 : 0x0)))
   t43 = (v4630 ^ v4318)
   t44 = (v4648 ^ v4641)
   t45 = concat(0x0, ((v4662 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4680)
   t47 = (v4229 ^ v4683)
   t48 = (v4685 * v4683)
   t49 = (v4696 >> 0x3c)
   t50 = (v4705 >> 0x1e)
   t51 = zext<?>(v4716)
   t52 = (v4709 >> (zext<64>(extract<7:0>(v4698)) & 0x3f))
   t53 = zext<?>(v4726)
   t54 = (v4719 ^ v4692)
   t55 = (v4745 * v4683)
   t56 = (v4752 ^ v4318)
   t57 = (v4756 - v4763)
   t58 = (v4779 + v4771)
   t59 = (v4781 * v4727)
   t60 = (v4789 + v4763)
   t61 = (v4807 ^ v4803)
   t62 = (v4809 * v4803)
   t63 = (v4820 >> 0x3c)
   t64 = (v4848 >> 0x20)
   t65 = zext<?>(v4859)
   t66 = (v4852 >> (zext<64>(extract<7:0>(v4822)) & 0x3f))
   t67 = (v4862 ^ v4816)
   t68 = (v4878 ^ v4876)
   t69 = (v4880 * v4876)
   t70 = (v4891 >> 0x3c)
   t71 = (v4900 >> 0x20)
   t72 = zext<?>(v4911)
   t73 = (v4904 >> (zext<64>(extract<7:0>(v4893)) & 0x3f))
   t74 = (v4869 * v4803)
   t75 = (v4914 ^ v4887)
   t76 = (v4925 * v4876)
   t77 = (v4921 ^ v4932)
   t78 = (v4945 ^ v4943)
   t79 = (v4949 * v4943)
   t80 = (v4960 >> 0x3c)
   t81 = (v4969 >> 0x20)
   t82 = zext<?>(v4980)
   t83 = (v4973 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t84 = (v4990 ^ v4936)
   t85 = (v4983 ^ v4956)
   t86 = (v5012 * v4943)
   t87 = (v5019 ^ v4932)
   t88 = (v5030 ^ v5023)
   t89 = (v5061 - v4801)
   t90 = (v5103 | v5032)
   t91 = concat(extract<63:8>(v5032), ((v5110 == 1) ? 0x1 : 0x0))
   t92 = concat(extract<63:8>(v5032), (((v5110 == 1) ? 0x1 : 0x0) & 0x1))
   t93 = (v5123 ^ v5121)
   t94 = (v5125 * v5121)
   t95 = (v5136 >> 0x3c)
   t96 = (v5145 >> 0x20)
   t97 = zext<?>(v5156)
   t98 = (v5149 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t99 = (v5159 ^ v5132)
  t100 = (v5166 * v5121)
  t101 = (v5173 ^ v4932)
  t102 = (v5184 ^ v5177)
  t103 = concat(0x0, ((v5191 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5209)
  t105 = zext<?>(v5212)
  t106 = (v5235 ^ v5233)
  t107 = (v5237 * v5233)
  t108 = (v5248 >> 0x3c)
  t109 = (v5257 >> 0x20)
  t110 = zext<?>(v5268)
  t111 = (v5261 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
  t112 = (v5271 ^ v5244)
  t113 = (v5278 * v5233)
  t114 = (v5285 ^ v4932)
  t115 = (v5289 - v5063)
  t116 = (v5296 - v5101)
  t117 = (v5323 + v5304)
  t118 = (v5337 ^ v5333)
  t119 = (v5339 * v5333)
  t120 = (v5350 >> 0x3c)
  t121 = (v5389 >> 0x3c)
  t122 = zext<?>(v5400)
  t123 = (v5393 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
  t124 = (v5403 ^ v5346)
  t125 = (v5419 ^ v5417)
  t126 = (v5421 * v5417)
  t127 = (v5432 >> 0x3c)
  t128 = (v5441 >> 0x3c)
  t129 = zext<?>(v5452)
  t130 = (v5445 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
  t131 = (v5410 * v5333)
  t132 = (v5455 ^ v5428)
  t133 = (v5466 * v5417)
  t134 = (v5462 ^ v5473)
  t135 = (v5486 ^ v5484)
  t136 = (v5488 * v5484)
  t137 = (v5499 >> 0x3c)
  t138 = (v5508 >> 0x3c)
  t139 = zext<?>(v5519)
  t140 = (v5512 >> (zext<64>(extract<7:0>(v5501)) & 0x3f))
  t141 = (v5529 ^ v5477)
  t142 = (v5522 ^ v5495)
  t143 = (v5538 * v5484)
  t144 = (v5545 ^ v5473)
  t145 = (v5556 ^ v5549)
  t146 = (v5325 * v5220)
  t147 = (v5101 + v5565)
  t148 = (v5580 + v5582)
  t149 = (v5592 - v5584)
  t150 = (v5558 | v5531)
  t151 = concat(0x0, ((v5624 == 1) ? 0x1 : 0x0))
  t152 = (v5630 ^ v5628)
  t153 = (v5632 * v5628)
  t154 = (v5643 >> 0x3c)
  t155 = (v5652 >> 0x3c)
  t156 = zext<?>(v5663)
  t157 = (v5656 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
  t158 = (v5666 ^ v5639)
  t159 = (v5680 * v5628)
  t160 = (v5687 ^ v5473)
  t161 = concat(0x0, ((v5713 == 1) ? 0x1 : 0x0))
  t162 = (v5721 ^ v5719)
  t163 = (v5723 * v5719)
  t164 = (v5734 >> 0x3c)
  t165 = (v5743 >> 0x3c)
  t166 = zext<?>(v5756)
  t167 = (v5749 >> (zext<64>(extract<7:0>(v5736)) & 0x3f))
  t168 = (v5759 ^ v5745)
  t169 = (v5786 * v5719)
  t170 = (v5793 ^ v5473)
  t171 = (v5815 - v5582)
  t172 = (v5817 - v5101)
  t173 = (v5825 - v5565)
  t174 = (v5849 + v5841)
  t175 = (v5584 + v2805)
  t176 = (v5875 + v5867)
  t177 = zext<?>(v5910)
  t178 = zext<?>(v5915)
  t179 = zext<?>(v5923)
  t180 = zext<?>(v5932)
  t181 = zext<?>(v5939)
  t182 = (v5957 >> 0x15)
  t183 = zext<?>(v5966)
  t184 = zext<?>(v5976)
  t185 = zext<?>(v5979)
  t186 = zext<?>(v5987)
  t187 = zext<?>(v5995)
  t188 = (v6003 >> 0x16)
  t189 = zext<?>(v6014)
  t190 = zext<?>(v6017)
  t191 = zext<?>(v6034)
  t192 = concat(0x0, (((~(v6052) & ~(v6056)) == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((~(v6069) & ~(v6073)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6077)
  t195 = zext<?>(v6088)
  t196 = zext<?>(v6096)
  t197 = zext<?>(v6105)
  t198 = zext<?>(v6114)
  t199 = (v6106 << 0x16)
  t200 = (v5996 | v6122)
  t201 = (v6145 >> 0x2b)
  t202 = zext<?>(v6154)
  t203 = (v6162 >> 0x2c)
  t204 = concat(0x0, (((~(v6187) & ~(v6191)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6195)
  t206 = concat(0x0, ((v6216 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v6220)
  t208 = zext<?>(v6228)
  t209 = concat(0x0, (((~(v6245) & ~(v6249)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v6253)
  t211 = zext<?>(v6262)
  t212 = concat(0x0, ((v6283 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v6287)
  t214 = zext<?>(v6295)
  t215 = zext<?>(v6303)
  t216 = zext<?>(v6312)
  t217 = zext<?>(v6321)
  t218 = zext<?>(v6330)
  t219 = (v6339 & v6129)
  t220 = (v6331 << 0x2c)
  t221 = (v6341 | v6348)
  t222 = (v6362 | v4535)
  t223 = (v6497 - v6355)
  t224 = (v6391 * v6499)
  t225 = (v6355 + v6507)
  t226 = (v6519 | v5084)
  t227 = (v6999 - v6511)
  t228 = (v7006 + v6990)
  t229 = (v7014 * v6521)
  t230 = (v6507 + v7022)
  t231 = (v6499 - v7026)
  t232 = (v7042 * v2818)
  t233 = (v7044 - v6511)
  t234 = (v6511 + v7022)
  t235 = (v7048 - v7022)
  t236 = (v7111 | v5032)
  t237 = (v7120 - v7104)
  t238 = (v7113 | v4992)
  t239 = concat(extract<63:8>(v7165), ((v7170 == 0) ? 0x1 : 0x0))
  t240 = (v7186 | v5213)
  t241 = (v7212 | v7193)
  t242 = (v7221 * v7204)
  t243 = (v7242 | v4387)
  t244 = concat(extract<63:8>(v7165), (((v7170 == 0) ? 0x1 : 0x0) & 0x34))
  t245 = zext<?>(v7266)
  t246 = (v7122 * v7269)
  t247 = (v7276 + v7280)
  t248 = (v7307 - v7309)
  t249 = concat(extract<63:8>(v7288), 0x0)
  t250 = concat(extract<63:8>(v7165), 0x34)
  t251 = (v7244 | v4472)
  t252 = concat(0x0, ((v7342 == 0) ? 0x1 : 0x0))
  t253 = concat(0x0, (((v7342 == 0) ? 0x1 : 0x0) & 0x34))
  t254 = zext<?>(v7361)
  t255 = (v7362 | v7319)
  t256 = (v7364 * v7311)
  t257 = (v7371 + v7309)
  t258 = (v7383 - v7104)
  t259 = (v7385 * v7269)
  t260 = (v7393 + v7280)
  t261 = (v7426 * v7418)
  t262 = zext<?>(v7447)
  t263 = zext<?>(v7450)
  t264 = zext<?>(v7458)
  t265 = zext<?>(v7467)
  t266 = zext<?>(v7472)
  t267 = zext<?>(v7480)
  t268 = zext<?>(v7489)
  t269 = zext<?>(v7498)
  t270 = zext<?>(v7507)
  t271 = (v7517 >> 0x1e)
  t272 = (v7526 >> 0x1d)
  t273 = zext<?>(v7535)
  t274 = concat(0x0, ((v7552 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, (((~(v7569) & ~(v7573)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v7577)
  t277 = zext<?>(v7588)
  t278 = zext<?>(v7593)
  t279 = zext<?>(v7601)
  t280 = zext<?>(v7610)
  t281 = zext<?>(v7619)
  t282 = (v7611 << 0x1e)
  t283 = (v7508 | v7627)
  t284 = (v7641 >> 0x3c)
  t285 = (v7445 >> 0x3b)
  t286 = concat(extract<63:8>(v7650), (extract<7:0>(v7650) & 0x5))
  t287 = concat(0x28a2c2, ((v7666 == 1) ? 0x1 : 0x0))
  t288 = concat(extract<63:8>(v7578), ((v7679 == 1) ? 0x1 : 0x0))
  t289 = concat(0x0, (((v7552 == 1) ? 0x1 : 0x0) & ((v7679 == 1) ? 0x1 : 0x0)))
  t290 = concat(0x0, ((((v7552 == 1) ? 0x1 : 0x0) & ((v7679 == 1) ? 0x1 : 0x0)) | ((v7666 == 1) ? 0x1 : 0x0)))
  t291 = concat(extract<63:8>(v7766), (((~(v7699) & ~(v7703)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v7781)
  t293 = zext<?>(v7789)
  t294 = concat(extract<63:8>(v7375), ((v7803 == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, ((((~(v7569) & ~(v7573)) == 1) ? 0x1 : 0x0) & ((v7803 == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, (((((~(v7569) & ~(v7573)) == 1) ? 0x1 : 0x0) & ((v7803 == 1) ? 0x1 : 0x0)) | (((~(v7699) & ~(v7703)) == 1) ? 0x1 : 0x0)))
  t297 = concat(0x0, ((((((~(v7569) & ~(v7573)) == 1) ? 0x1 : 0x0) & ((v7803 == 1) ? 0x1 : 0x0)) | (((~(v7699) & ~(v7703)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7650) & 0x5)))
  t298 = concat(0x0, (((((v7552 == 1) ? 0x1 : 0x0) & ((v7679 == 1) ? 0x1 : 0x0)) | ((v7666 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7643)))
  t299 = concat(0x0, ((((((v7552 == 1) ? 0x1 : 0x0) & ((v7679 == 1) ? 0x1 : 0x0)) | ((v7666 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7643)) - ((((((~(v7569) & ~(v7573)) == 1) ? 0x1 : 0x0) & ((v7803 == 1) ? 0x1 : 0x0)) | (((~(v7699) & ~(v7703)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7650) & 0x5))))
  t300 = (v7634 & v7845)
  t301 = concat(0x0, (((((((v7552 == 1) ? 0x1 : 0x0) & ((v7679 == 1) ? 0x1 : 0x0)) | ((v7666 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7643)) - ((((((~(v7569) & ~(v7573)) == 1) ? 0x1 : 0x0) & ((v7803 == 1) ? 0x1 : 0x0)) | (((~(v7699) & ~(v7703)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7650) & 0x5))) + 0x2))
  t302 = zext<?>(v7863)
  t303 = (v7864 << 0x3c)
  t304 = (v7875 + v7866)
  t305 = (v7883 - v7891)
  t306 = (v7903 - v7891)
  t307 = (v7895 * v7913)
  t308 = (v7893 + v7915)
  t309 = (v7905 - v7915)
  t310 = (v7976 - v7962)
  t311 = (v7996 + v7994)
  t312 = (v8071 * v6364)
  t313 = -(v8079)
  t314 = (v8091 + v8083)
  t315 = (v8093 * v7913)
  t316 = (v8083 - v8101)
  t317 = (v8113 + v8105)
  t318 = (v8127 + v8079)
  t319 = (v8135 + v8101)
  t320 = (v8159 + v8151)
  t321 = (v8161 + v7707)
  t322 = (v8345 * v8343)
  t323 = (v8351 >> 0x20)
  t324 = (v8360 >> 0x3c)
  t325 = (v8353 >> (zext<64>(extract<7:0>(v8362)) & 0x3f))
  t326 = (v8369 ^ v8347)
  t327 = (v8376 * v8343)
  t328 = (v8383 ^ v8259)
  t329 = (v8407 * v8387)
  t330 = (v8413 ^ v8259)
  t331 = (v8415 ^ v8409)
  t332 = (v8387 * v8341)
  t333 = (v8433 - v8429)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<63:56>(v2818)
  t419 = extract<55:48>(v2818)
  t420 = extract<47:40>(v2818)
  t421 = extract<39:32>(v2818)
  t422 = extract<31:24>(v2818)
  t423 = extract<23:16>(v2818)
  t424 = extract<15:8>(v2818)
  t425 = extract<63:56>(v2831)
  t426 = extract<55:48>(v2831)
  t427 = extract<47:40>(v2831)
  t428 = extract<39:32>(v2831)
  t429 = extract<31:24>(v2831)
  t430 = extract<23:16>(v2831)
  t431 = extract<15:8>(v2831)
  t432 = extract<63:56>(v2990)
  t433 = extract<55:48>(v2990)
  t434 = extract<47:40>(v2990)
  t435 = extract<39:32>(v2990)
  t436 = extract<31:24>(v2990)
  t437 = extract<23:16>(v2990)
  t438 = extract<15:8>(v2990)
  t439 = extract<63:56>(v3009)
  t440 = extract<55:48>(v3009)
  t441 = extract<47:40>(v3009)
  t442 = extract<39:32>(v3009)
  t443 = extract<31:24>(v3009)
  t444 = extract<23:16>(v3009)
  t445 = extract<15:8>(v3009)
  t446 = extract<63:56>(v3041)
  t447 = extract<55:48>(v3041)
  t448 = extract<47:40>(v3041)
  t449 = extract<39:32>(v3041)
  t450 = extract<31:24>(v3041)
  t451 = extract<23:16>(v3041)
  t452 = extract<15:8>(v3041)
  t453 = extract<63:56>(v3080)
  t454 = extract<55:48>(v3080)
  t455 = extract<47:40>(v3080)
  t456 = extract<39:32>(v3080)
  t457 = extract<31:24>(v3080)
  t458 = extract<23:16>(v3080)
  t459 = extract<15:8>(v3080)
  t460 = extract<63:56>(v3093)
  t461 = extract<55:48>(v3093)
  t462 = extract<47:40>(v3093)
  t463 = extract<39:32>(v3093)
  t464 = extract<31:24>(v3093)
  t465 = extract<23:16>(v3093)
  t466 = extract<15:8>(v3093)
  t467 = extract<63:56>(v3106)
  t468 = extract<55:48>(v3106)
  t469 = extract<47:40>(v3106)
  t470 = extract<39:32>(v3106)
  t471 = extract<31:24>(v3106)
  t472 = extract<23:16>(v3106)
  t473 = extract<15:8>(v3106)
  t474 = extract<63:56>(v3119)
  t475 = extract<55:48>(v3119)
  t476 = extract<47:40>(v3119)
  t477 = extract<39:32>(v3119)
  t478 = extract<31:24>(v3119)
  t479 = extract<23:16>(v3119)
  t480 = extract<15:8>(v3119)
  t481 = extract<31:0>(v4246)
  t482 = extract<31:0>(v4339)
  t483 = extract<63:56>(v4387)
  t484 = extract<55:48>(v4387)
  t485 = extract<47:40>(v4387)
  t486 = extract<39:32>(v4387)
  t487 = extract<31:24>(v4387)
  t488 = extract<23:16>(v4387)
  t489 = extract<15:8>(v4387)
  t490 = extract<31:0>(v4424)
  t491 = extract<63:56>(v4472)
  t492 = extract<55:48>(v4472)
  t493 = extract<47:40>(v4472)
  t494 = extract<39:32>(v4472)
  t495 = extract<31:24>(v4472)
  t496 = extract<23:16>(v4472)
  t497 = extract<15:8>(v4472)
  t498 = extract<31:0>(v4595)
  t499 = extract<63:56>(v4657)
  t500 = extract<55:48>(v4657)
  t501 = extract<47:40>(v4657)
  t502 = extract<39:32>(v4657)
  t503 = extract<31:24>(v4657)
  t504 = extract<23:16>(v4657)
  t505 = extract<15:8>(v4657)
  t506 = (0x1 & ((v4574 == 1) ? 0x1 : 0x0))
  t507 = zext<?>(v4679)
  t508 = extract<31:0>(v4698)
  t509 = (extract<31:0>(v4677) & v4680)
  t510 = extract<63:56>(v4727)
  t511 = extract<55:48>(v4727)
  t512 = extract<47:40>(v4727)
  t513 = extract<39:32>(v4727)
  t514 = extract<31:24>(v4726)
  t515 = extract<23:16>(v4726)
  t516 = extract<15:8>(v4726)
  t517 = extract<31:0>(v4822)
  t518 = extract<31:0>(v4893)
  t519 = extract<31:0>(v4962)
  t520 = extract<63:56>(v4992)
  t521 = extract<55:48>(v4992)
  t522 = extract<47:40>(v4992)
  t523 = extract<39:32>(v4992)
  t524 = extract<31:24>(v4992)
  t525 = extract<23:16>(v4992)
  t526 = extract<15:8>(v4992)
  t527 = extract<63:56>(v5032)
  t528 = extract<55:48>(v5032)
  t529 = extract<47:40>(v5032)
  t530 = extract<39:32>(v5032)
  t531 = extract<31:24>(v5032)
  t532 = extract<23:16>(v5032)
  t533 = extract<15:8>(v5032)
  t534 = extract<63:56>(v4801)
  t535 = extract<55:48>(v4801)
  t536 = extract<47:40>(v4801)
  t537 = extract<39:32>(v4801)
  t538 = extract<31:24>(v4801)
  t539 = extract<23:16>(v4801)
  t540 = extract<15:8>(v4801)
  t541 = extract<31:0>(v5138)
  t542 = extract<63:56>(v5186)
  t543 = extract<55:48>(v5186)
  t544 = extract<47:40>(v5186)
  t545 = extract<39:32>(v5186)
  t546 = extract<31:24>(v5186)
  t547 = extract<23:16>(v5186)
  t548 = extract<15:8>(v5186)
  t549 = (((v5110 == 1) ? 0x1 : 0x0) & 0x1)
  t550 = zext<?>(v5208)
  t551 = (extract<31:0>(v5206) & v5209)
  t552 = extract<63:56>(v5213)
  t553 = extract<55:48>(v5213)
  t554 = extract<47:40>(v5213)
  t555 = extract<39:32>(v5213)
  t556 = extract<31:24>(v5212)
  t557 = extract<23:16>(v5212)
  t558 = extract<15:8>(v5212)
  t559 = extract<31:0>(v5250)
  t560 = extract<63:56>(v5101)
  t561 = extract<55:48>(v5101)
  t562 = extract<47:40>(v5101)
  t563 = extract<39:32>(v5101)
  t564 = extract<31:24>(v5101)
  t565 = extract<23:16>(v5101)
  t566 = extract<15:8>(v5101)
  t567 = extract<31:0>(v5352)
  t568 = extract<31:0>(v5434)
  t569 = extract<31:0>(v5501)
  t570 = extract<31:0>(v5645)
  t571 = (v5691 - v5698)
  t572 = extract<31:0>(v5736)
  t573 = extract<63:56>(v5797)
  t574 = extract<55:48>(v5797)
  t575 = extract<47:40>(v5797)
  t576 = extract<39:32>(v5797)
  t577 = extract<31:24>(v5797)
  t578 = extract<23:16>(v5797)
  t579 = extract<15:8>(v5797)
  t580 = extract<63:56>(v5889)
  t581 = extract<55:48>(v5889)
  t582 = extract<47:40>(v5889)
  t583 = extract<39:32>(v5889)
  t584 = extract<31:24>(v5889)
  t585 = extract<23:16>(v5889)
  t586 = extract<15:8>(v5889)
  t587 = extract<31:0>(v5908)
  t588 = (v5910 & 0x400)
  t589 = (v5915 + v5915)
  t590 = extract<31:0>((v5908 + v5913))
  t591 = (v5932 - v5923)
  t592 = (extract<31:0>(v5959) & 0x3000000)
  t593 = extract<31:0>(v5935)
  t594 = (v5976 & 0x3fffff)
  t595 = (v5932 & 0x3fffff)
  t596 = (v5939 & 0x3fffff)
  t597 = extract<31:0>(v6007)
  t598 = (v6014 & 0x3fffff)
  t599 = (extract<31:0>(v6007) + 0x1800000)
  t600 = (v5979 - v5987)
  t601 = (v5995 - v5987)
  t602 = (v6034 + extract<31:0>(v6058))
  t603 = (v6077 & 0x3fffff)
  t604 = (v6077 - v5966)
  t605 = (v6096 - extract<31:0>(v6075))
  t606 = (0x3fffff & v6105)
  t607 = (extract<31:0>(v6147) & 0xc)
  t608 = (v6017 - v6088)
  t609 = (0x1800000 + extract<31:0>(v6058))
  t610 = (v6195 & 0x3fffff)
  t611 = (extract<31:0>(v6218) & extract<31:0>(v6058))
  t612 = (v6220 | extract<31:0>(v6193))
  t613 = (v6114 - v6088)
  t614 = (v5966 + extract<31:0>(v6075))
  t615 = -(v6253)
  t616 = (v6262 & 0x3fffff)
  t617 = (extract<31:0>(v6285) & extract<31:0>(v6075))
  t618 = (v6287 | extract<31:0>(v6251))
  t619 = (v6295 + v6154)
  t620 = (0x6 + extract<31:0>(v6164))
  t621 = (v6312 + v6228)
  t622 = (v6321 - v6303)
  t623 = extract<63:56>(v6364)
  t624 = extract<55:48>(v6364)
  t625 = extract<47:40>(v6364)
  t626 = extract<39:32>(v6364)
  t627 = extract<31:24>(v6364)
  t628 = extract<23:16>(v6364)
  t629 = extract<15:8>(v6364)
  t630 = extract<63:56>(v6391)
  t631 = extract<55:48>(v6391)
  t632 = extract<47:40>(v6391)
  t633 = extract<39:32>(v6391)
  t634 = extract<31:24>(v6391)
  t635 = extract<23:16>(v6391)
  t636 = extract<15:8>(v6391)
  t637 = extract<63:56>(v6521)
  t638 = extract<55:48>(v6521)
  t639 = extract<47:40>(v6521)
  t640 = extract<39:32>(v6521)
  t641 = extract<31:24>(v6521)
  t642 = extract<23:16>(v6521)
  t643 = extract<15:8>(v6521)
  t644 = (((v7170 == 0) ? 0x1 : 0x0) & 0x34)
  t645 = zext<?>(v7265)
  t646 = extract<63:56>(v7288)
  t647 = extract<55:48>(v7288)
  t648 = extract<47:40>(v7288)
  t649 = extract<39:32>(v7288)
  t650 = extract<31:24>(v7288)
  t651 = extract<23:16>(v7288)
  t652 = extract<15:8>(v7288)
  t653 = (((v7342 == 0) ? 0x1 : 0x0) & 0x34)
  t654 = zext<?>(v7360)
  t655 = extract<63:56>(v7397)
  t656 = extract<55:48>(v7397)
  t657 = extract<47:40>(v7397)
  t658 = extract<39:32>(v7397)
  t659 = extract<31:24>(v7397)
  t660 = extract<23:16>(v7397)
  t661 = extract<15:8>(v7397)
  t662 = extract<63:56>(v7428)
  t663 = extract<55:48>(v7428)
  t664 = extract<47:40>(v7428)
  t665 = extract<39:32>(v7428)
  t666 = extract<31:24>(v7428)
  t667 = extract<23:16>(v7428)
  t668 = extract<15:8>(v7428)
  t669 = extract<31:0>(v7445)
  t670 = (v7447 & 0x1734e3c5)
  t671 = (v7450 + v7450)
  t672 = extract<31:0>((v7445 + v7443))
  t673 = (v7467 & 0x3fffffff)
  t674 = -(v7458)
  t675 = (v7480 + extract<31:0>(v7445))
  t676 = (v7489 + 0x1734e3c5)
  t677 = (v7498 & 0x3fffffff)
  t678 = (extract<31:0>(v7528) & 0x11458560)
  t679 = (v7472 - 0x1734e3c5)
  t680 = (v7507 - v7472)
  t681 = (extract<31:0>(v7519) + extract<31:0>(v7558))
  t682 = extract<31:0>((v7578 + v7586))
  t683 = (v7588 & 0x3fffffff)
  t684 = (v7588 - v7535)
  t685 = (v7601 - extract<31:0>(v7575))
  t686 = (0x3fffffff & v7610)
  t687 = (v7593 - 0x28a2c2b0)
  t688 = (v7577 & 0x3fffffff)
  t689 = (v7619 - v7593)
  t690 = extract<63:56>(v7707)
  t691 = extract<55:48>(v7707)
  t692 = extract<47:40>(v7707)
  t693 = extract<39:32>(v7707)
  t694 = extract<31:24>(v7707)
  t695 = extract<23:16>(v7707)
  t696 = extract<15:8>(v7707)
  t697 = extract<63:56>(v7094)
  t698 = extract<55:48>(v7094)
  t699 = extract<47:40>(v7094)
  t700 = extract<39:32>(v7094)
  t701 = extract<31:24>(v7094)
  t702 = extract<23:16>(v7094)
  t703 = extract<15:8>(v7094)
  t704 = extract<63:56>(v7731)
  t705 = extract<55:48>(v7731)
  t706 = extract<47:40>(v7731)
  t707 = extract<39:32>(v7731)
  t708 = extract<31:24>(v7731)
  t709 = extract<23:16>(v7731)
  t710 = extract<15:8>(v7731)
  t711 = extract<63:56>(v7234)
  t712 = extract<55:48>(v7234)
  t713 = extract<47:40>(v7234)
  t714 = extract<39:32>(v7234)
  t715 = extract<31:24>(v7234)
  t716 = extract<23:16>(v7234)
  t717 = extract<15:8>(v7234)
  t718 = extract<63:56>(v7375)
  t719 = extract<55:48>(v7375)
  t720 = extract<47:40>(v7375)
  t721 = extract<39:32>(v7375)
  t722 = extract<31:24>(v7375)
  t723 = extract<23:16>(v7375)
  t724 = extract<15:8>(v7375)
  t725 = extract<63:56>(v7766)
  t726 = extract<55:48>(v7766)
  t727 = extract<47:40>(v7766)
  t728 = extract<39:32>(v7766)
  t729 = extract<31:24>(v7766)
  t730 = extract<23:16>(v7766)
  t731 = extract<15:8>(v7766)
  t732 = (v7535 | extract<31:0>(v7575))
  t733 = -(v7781)
  t734 = (v7789 & 0x3fffffff)
  t735 = (((((((v7552 == 1) ? 0x1 : 0x0) & ((v7679 == 1) ? 0x1 : 0x0)) | ((v7666 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7643)) - ((((((~(v7569) & ~(v7573)) == 1) ? 0x1 : 0x0) & ((v7803 == 1) ? 0x1 : 0x0)) | (((~(v7699) & ~(v7703)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7650) & 0x5))) + 0x2)
  t736 = zext<?>(v7862)
  t737 = extract<63:56>(v7941)
  t738 = extract<55:48>(v7941)
  t739 = extract<47:40>(v7941)
  t740 = extract<39:32>(v7941)
  t741 = extract<31:24>(v7941)
  t742 = extract<23:16>(v7941)
  t743 = extract<15:8>(v7941)
  t744 = extract<63:56>(v8215)
  t745 = extract<55:48>(v8215)
  t746 = extract<47:40>(v8215)
  t747 = extract<39:32>(v8215)
  t748 = extract<31:24>(v8215)
  t749 = extract<23:16>(v8215)
  t750 = extract<15:8>(v8215)
  t751 = extract<63:56>(v8223)
  t752 = extract<55:48>(v8223)
  t753 = extract<47:40>(v8223)
  t754 = extract<39:32>(v8223)
  t755 = extract<31:24>(v8223)
  t756 = extract<23:16>(v8223)
  t757 = extract<15:8>(v8223)
  t758 = extract<63:56>(v8255)
  t759 = extract<55:48>(v8255)
  t760 = extract<47:40>(v8255)
  t761 = extract<39:32>(v8255)
  t762 = extract<31:24>(v8255)
  t763 = extract<23:16>(v8255)
  t764 = extract<15:8>(v8255)
  t765 = extract<63:56>(v8253)
  t766 = extract<55:48>(v8253)
  t767 = extract<47:40>(v8253)
  t768 = extract<39:32>(v8253)
  t769 = extract<31:24>(v8253)
  t770 = extract<23:16>(v8253)
  t771 = extract<15:8>(v8253)
  t772 = extract<63:56>(v8339)
  t773 = extract<55:48>(v8339)
  t774 = extract<47:40>(v8339)
  t775 = extract<39:32>(v8339)
  t776 = extract<31:24>(v8339)
  t777 = extract<23:16>(v8339)
  t778 = extract<15:8>(v8339)
  t779 = extract<7:0>(v8435)
  t780 = (0x2 * extract<7:0>(v8435))
  t781 = (0x3 * extract<7:0>(v8435))
  t782 = (0x4 * extract<7:0>(v8435))
  t783 = (0x5 * extract<7:0>(v8435))
  t784 = (0x6 * extract<7:0>(v8435))
  t785 = (0x7 * extract<7:0>(v8435))
  t786 = (0x8 * extract<7:0>(v8435))
  t787 = (0x9 * extract<7:0>(v8435))
  t788 = (0xa * extract<7:0>(v8435))
  t789 = (0xb * extract<7:0>(v8435))
  t790 = (0xc * extract<7:0>(v8435))
  t791 = (0xd * extract<7:0>(v8435))
  t792 = (0xe * extract<7:0>(v8435))
  t793 = (0xf * extract<7:0>(v8435))
  t794 = (0x10 * extract<7:0>(v8435))
  t795 = (0x11 * extract<7:0>(v8435))
  t796 = (0x12 * extract<7:0>(v8435))
  t797 = (0x13 * extract<7:0>(v8435))
  t798 = (0x14 * extract<7:0>(v8435))
  t799 = (0x15 * extract<7:0>(v8435))
  t800 = (0x16 * extract<7:0>(v8435))
  t801 = (0x17 * extract<7:0>(v8435))
  t802 = (0x18 * extract<7:0>(v8435))
  t803 = (0x19 * extract<7:0>(v8435))
  t804 = (0x1a * extract<7:0>(v8435))
  t805 = (0x1b * extract<7:0>(v8435))
  t806 = (0x1c * extract<7:0>(v8435))
  t807 = (0x1d * extract<7:0>(v8435))
  t808 = (0x1e * extract<7:0>(v8435))
  t809 = (0x1f * extract<7:0>(v8435))
  t810 = (0x20 * extract<7:0>(v8435))
  t811 = (0x21 * extract<7:0>(v8435))
  t812 = (0x22 * extract<7:0>(v8435))
  t813 = (0x23 * extract<7:0>(v8435))
  t814 = (0x24 * extract<7:0>(v8435))
  t815 = (0x25 * extract<7:0>(v8435))
  t816 = (0x26 * extract<7:0>(v8435))
  t817 = (0x27 * extract<7:0>(v8435))
  t818 = (0x28 * extract<7:0>(v8435))
  t819 = (0x29 * extract<7:0>(v8435))
  t820 = (0x2a * extract<7:0>(v8435))
  t821 = (0x2b * extract<7:0>(v8435))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412c0c6c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141405e9b: mov rbp, rsp
    rbp = v2783;

    // 0x141405ea5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141405eb0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141405eb9: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141405ebe: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x141405ecd: mov rax, rsi
    rax = v2835;

    // 0x141405ed0: sub rax, r9
    rax = t1;

    // 0x141405efa: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141405f09: imul rax, rdx
    rax = v2839;

    // 0x141405f0d: mov r10, rdx
    r10 = v2889;

    // 0x141405f24: mov rdx, rsi
    rdx = v2930;

    // 0x141405f44: imul rdi, r10
    rdi = v2950;

    // 0x141405f4e: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141405f53: add rdi, rdx
    rdi = t2;

    // 0x141405f5a: add rdx, qword ptr [r12 + 0x120]
    rdx = t3;

    // 0x141405f6f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141405f7b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141405f8a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141405f99: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141405fa8: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141405fb7: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141405fc3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141405fd2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141406004: mov r10, rax
    r10 = v3160;

    // 0x141406007: xor r10, r8
    r10 = v3162;

    // 0x14140600e: mov rdx, r10
    rdx = v3173;

    // 0x141406018: mov r13, rbx
    r13 = v2833;

    // 0x141406023: mov rdi, r10
    rdi = v3173;

    // 0x14140603b: mov r15, rax
    r15 = v3160;

    // 0x14140603e: xor r15, r14
    r15 = v3225;

    // 0x141406045: mov rdx, r15
    rdx = v3236;

    // 0x14140604c: mov rbx, r15
    rbx = v3236;

    // 0x14140605a: xor rdi, r10
    rdi = v3173;

    // 0x141406061: xor rbx, r15
    rbx = v3236;

    // 0x141406075: mov r10, rax
    r10 = v3160;

    // 0x141406078: mov r15, rax
    r15 = v3160;

    // 0x14140607f: xor r10, r8
    r10 = v3298;

    // 0x141406086: mov rdx, r10
    rdx = v3322;

    // 0x14140608d: mov r14, r10
    r14 = v3322;

    // 0x1414060a8: xor r14, r10
    r14 = v3322;

    // 0x1414060cc: mov r9, r13
    r9 = v3188;

    // 0x1414060d6: mov r13, qword ptr [rbp - 0x88]
    r13 = v2891;

    // 0x141406104: xor r15, r10
    r15 = v3448;

    // 0x14140610b: mov rdx, r15
    rdx = v3457;

    // 0x141406119: mov r12, r15
    r12 = v3457;

    // 0x141406127: xor r12, r15
    r12 = v3457;

    // 0x141406151: lea rdx, [rax + r14]
    rdx = v3393;

    // 0x14140615b: mov rcx, rsi
    rcx = v3565;

    // 0x14140615e: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3573;

    // 0x1414061a8: imul rdx, r8
    rdx = v3639;

    // 0x1414061cb: add rax, r14
    rax = v3692;

    // 0x1414061de: add rax, rsi
    rax = v3732;

    // 0x141406202: mov r13, r9
    r13 = v3400;

    // 0x141406229: imul rsi, r8
    rsi = v3793;

    // 0x141406241: mov rax, qword ptr [rbp - 0x68]
    rax = v3160;

    // 0x141406245: mov rdi, rax
    rdi = v3844;

    // 0x141406248: xor rdi, rsi
    rdi = v3842;

    // 0x14140624f: mov rdx, rdi
    rdx = v3855;

    // 0x141406256: mov r9, rdi
    r9 = v3855;

    // 0x141406264: xor r9, rdi
    r9 = v3855;

    // 0x14140626b: mov rdi, r9
    rdi = v3895;

    // 0x141406278: mov r14, rax
    r14 = v3844;

    // 0x14140627b: xor r14, r10
    r14 = v3901;

    // 0x141406282: mov rdx, r14
    rdx = v3912;

    // 0x141406289: mov rsi, r14
    rsi = v3912;

    // 0x14140629a: mov r12, rdi
    r12 = v3945;

    // 0x1414062ae: mov r15, rax
    r15 = v3844;

    // 0x1414062b1: xor r15, rbx
    r15 = v3965;

    // 0x1414062b8: mov rdx, r15
    rdx = v3976;

    // 0x1414062bf: mov rdi, r15
    rdi = v3976;

    // 0x1414062d4: xor rdi, r15
    rdi = v3976;

    // 0x1414062e8: mov rbx, rax
    rbx = v3844;

    // 0x1414062eb: xor rbx, r10
    rbx = v4038;

    // 0x1414062f2: mov rdx, rbx
    rdx = v4049;

    // 0x1414062f9: mov r14, rbx
    r14 = v4049;

    // 0x141406314: xor r14, rbx
    r14 = v4049;

    // 0x14140634c: mov r14, rax
    r14 = v3844;

    // 0x14140634f: xor r14, rbx
    r14 = v4144;

    // 0x141406356: mov rdx, r14
    rdx = v4155;

    // 0x14140635d: mov r15, r14
    r15 = v4155;

    // 0x14140636b: xor r15, r14
    r15 = v4155;

    // 0x141406387: mov r9, rcx
    r9 = v4223;

    // 0x141406394: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3106;

    // 0x141406398: mov r14, rsi
    r14 = v4229;

    // 0x14140639b: xor r14, rdi
    r14 = t4;

    // 0x14140639e: imul r14, rdi
    r14 = t5;

    // 0x1414063a2: mov rdx, r14
    rdx = v4240;

    // 0x1414063a5: shr rdx, 0x3c
    rdx = t6;

    // 0x1414063b0: mov rbx, r14
    rbx = v4240;

    // 0x1414063b5: shr rbx, cl
    rbx = t7;

    // 0x1414063b8: mov ecx, edx
    rcx = t8;

    // 0x1414063ba: shr rbx, cl
    rbx = t9;

    // 0x1414063c0: mov r11, r9
    r11 = v4291;

    // 0x1414063c7: xor rbx, r14
    rbx = t10;

    // 0x1414063ca: imul rbx, rdi
    rbx = t11;

    // 0x1414063d8: mov r10, rsi
    r10 = v4229;

    // 0x1414063db: xor r10, rdi
    r10 = t12;

    // 0x1414063de: imul r10, rdi
    r10 = t13;

    // 0x1414063e2: mov rdx, r10
    rdx = v4333;

    // 0x1414063e5: shr rdx, 0x3c
    rdx = t14;

    // 0x1414063e9: mov r14, r10
    r14 = v4333;

    // 0x1414063ee: shr r14, cl
    r14 = t15;

    // 0x1414063f1: mov ecx, edx
    rcx = t16;

    // 0x1414063f3: shr r14, cl
    r14 = t17;

    // 0x1414063f6: xor r14, r10
    r14 = t18;

    // 0x1414063f9: imul r14, rdi
    r14 = t19;

    // 0x1414063fd: xor r14, rbx
    r14 = t20;

    // 0x14140640a: xor rcx, r14
    rcx = t21;

    // 0x14140640d: mov r9, rcx
    r9 = v4387;

    // 0x141406421: mov r10, rsi
    r10 = v4229;

    // 0x141406424: xor r10, rdi
    r10 = t22;

    // 0x141406427: imul r10, rdi
    r10 = t23;

    // 0x14140642b: mov rdx, r10
    rdx = v4418;

    // 0x14140642e: shr rdx, 0x3c
    rdx = t24;

    // 0x141406432: mov r14, r10
    r14 = v4418;

    // 0x141406437: shr r14, cl
    r14 = t25;

    // 0x14140643a: mov ecx, edx
    rcx = t26;

    // 0x14140643c: shr r14, cl
    r14 = t27;

    // 0x14140643f: xor r14, r10
    r14 = t28;

    // 0x141406442: imul r14, rdi
    r14 = t29;

    // 0x141406446: xor r14, rbx
    r14 = t30;

    // 0x141406453: xor rcx, r14
    rcx = t31;

    // 0x141406456: mov rdx, rcx
    rdx = v4472;

    // 0x141406460: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3533;

    // 0x141406464: or rcx, r11
    rcx = v4298;

    // 0x141406472: mov r11, r13
    r11 = v3781;

    // 0x141406481: mov r13, qword ptr [rbp - 0x10]
    r13 = v2889;

    // 0x141406499: sub r14, r8
    r14 = v4553;

    // 0x14140649c: imul r14, rcx
    r14 = v4555;

    // 0x1414064a0: mov rcx, r9
    rcx = v4394;

    // 0x1414064a3: or rcx, rdx
    rcx = t32;

    // 0x1414064a6: sete dil
    rdi = t33;

    // 0x1414064b4: mov r15, rsi
    r15 = v4229;

    // 0x1414064b7: xor r15, r10
    r15 = t34;

    // 0x1414064ba: imul r15, r10
    r15 = t35;

    // 0x1414064be: mov rdx, r15
    rdx = v4589;

    // 0x1414064c1: shr rdx, 0x3c
    rdx = t36;

    // 0x1414064c5: mov r12, r15
    r12 = v4589;

    // 0x1414064ca: shr r12, cl
    r12 = t37;

    // 0x1414064cd: mov ecx, edx
    rcx = t38;

    // 0x1414064cf: shr r12, cl
    r12 = t39;

    // 0x1414064d2: xor r12, r15
    r12 = t40;

    // 0x1414064d5: imul r12, r10
    r12 = t41;

    // 0x1414064d9: and r13b, dil
    r13 = t42;

    // 0x1414064dc: xor r12, rbx
    r12 = t43;

    // 0x1414064eb: xor rcx, r12
    rcx = t44;

    // 0x1414064f5: sete dl
    rdx = t45;

    // 0x1414064f8: mov r15, rdx
    r15 = v4675;

    // 0x1414064fb: movzx edi, r13b
    rdi = t46;

    // 0x141406509: xor rsi, r9
    rsi = t47;

    // 0x14140650c: imul rsi, r9
    rsi = t48;

    // 0x141406510: mov rdx, rsi
    rdx = v4692;

    // 0x141406513: shr rdx, 0x3c
    rdx = t49;

    // 0x141406517: mov r10, rsi
    r10 = v4692;

    // 0x14140651c: shr r10, cl
    r10 = t50;

    // 0x14140651f: mov ecx, edx
    rcx = t51;

    // 0x141406521: shr r10, cl
    r10 = t52;

    // 0x141406524: and r15d, edi
    r15 = t53;

    // 0x14140652b: xor r10, rsi
    r10 = t54;

    // 0x14140652e: imul r10, r9
    r10 = t55;

    // 0x141406532: xor r10, rbx
    r10 = t56;

    // 0x141406535: add r14, r8
    r14 = v4563;

    // 0x141406538: sub r10, r14
    r10 = t57;

    // 0x141406545: add rax, r10
    rax = t58;

    // 0x141406548: imul rax, r15
    rax = t59;

    // 0x14140654c: add rax, r14
    rax = t60;

    // 0x14140654f: mov r8, rax
    r8 = v4793;

    // 0x14140655c: mov r14, qword ptr [rbp - 0x60]
    r14 = v3041;

    // 0x141406560: mov r9, r14
    r9 = v4805;

    // 0x141406563: xor r9, r10
    r9 = t61;

    // 0x141406566: imul r9, r10
    r9 = t62;

    // 0x14140656a: mov rdx, r9
    rdx = v4816;

    // 0x14140656d: shr rdx, 0x3c
    rdx = t63;

    // 0x141406571: mov r15, r11
    r15 = v4516;

    // 0x14140657b: mov rdi, r9
    rdi = v4816;

    // 0x141406580: shr rdi, cl
    rdi = t64;

    // 0x141406583: mov ecx, edx
    rcx = t65;

    // 0x141406585: shr rdi, cl
    rdi = t66;

    // 0x141406588: xor rdi, r9
    rdi = t67;

    // 0x141406595: mov rbx, r14
    rbx = v4805;

    // 0x141406598: xor rbx, r11
    rbx = t68;

    // 0x14140659b: imul rbx, r11
    rbx = t69;

    // 0x14140659f: mov rdx, rbx
    rdx = v4887;

    // 0x1414065a2: shr rdx, 0x3c
    rdx = t70;

    // 0x1414065a6: mov r9, rbx
    r9 = v4887;

    // 0x1414065ab: shr r9, cl
    r9 = t71;

    // 0x1414065ae: mov ecx, edx
    rcx = t72;

    // 0x1414065b0: shr r9, cl
    r9 = t73;

    // 0x1414065b3: imul rdi, r10
    rdi = t74;

    // 0x1414065b7: xor r9, rbx
    r9 = t75;

    // 0x1414065ba: imul r9, r11
    r9 = t76;

    // 0x1414065be: xor rdi, r9
    rdi = t77;

    // 0x1414065cb: mov r11, r14
    r11 = v4805;

    // 0x1414065ce: mov r12, r14
    r12 = v4805;

    // 0x1414065d1: xor r11, r10
    r11 = t78;

    // 0x1414065d4: imul r11, r10
    r11 = t79;

    // 0x1414065d8: mov rdx, r11
    rdx = v4956;

    // 0x1414065db: shr rdx, 0x3c
    rdx = t80;

    // 0x1414065df: mov rbx, r11
    rbx = v4956;

    // 0x1414065e4: shr rbx, cl
    rbx = t81;

    // 0x1414065e7: mov ecx, edx
    rcx = t82;

    // 0x1414065e9: shr rbx, cl
    rbx = t83;

    // 0x1414065f6: xor rcx, rdi
    rcx = t84;

    // 0x1414065f9: mov rdx, rcx
    rdx = v4992;

    // 0x141406603: xor rbx, r11
    rbx = t85;

    // 0x141406606: imul rbx, r10
    rbx = t86;

    // 0x14140660a: xor rbx, r9
    rbx = t87;

    // 0x141406617: xor rdi, rbx
    rdi = t88;

    // 0x141406624: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3610;

    // 0x141406635: mov r14, r8
    r14 = v4801;

    // 0x14140663c: sub r10, r8
    r10 = t89;

    // 0x141406646: imul r10, rcx
    r10 = v5076;

    // 0x14140664a: mov rbx, r10
    rbx = v5097;

    // 0x14140664d: mov rcx, rdx
    rcx = v4999;

    // 0x141406650: or rcx, rdi
    rcx = t90;

    // 0x141406653: sete dil
    rdi = t91;

    // 0x141406657: and dil, sil
    rdi = t92;

    // 0x141406664: mov r10, r12
    r10 = v4947;

    // 0x141406667: xor r10, r8
    r10 = t93;

    // 0x14140666a: imul r10, r8
    r10 = t94;

    // 0x14140666e: mov rdx, r10
    rdx = v5132;

    // 0x141406671: shr rdx, 0x3c
    rdx = t95;

    // 0x141406675: mov r11, r10
    r11 = v5132;

    // 0x14140667a: shr r11, cl
    r11 = t96;

    // 0x14140667d: mov ecx, edx
    rcx = t97;

    // 0x14140667f: shr r11, cl
    r11 = t98;

    // 0x141406682: xor r11, r10
    r11 = t99;

    // 0x141406685: imul r11, r8
    r11 = t100;

    // 0x141406689: xor r11, r9
    r11 = t101;

    // 0x141406696: xor rcx, r11
    rcx = t102;

    // 0x1414066a5: sete dl
    rdx = t103;

    // 0x1414066a8: movzx ecx, dil
    rcx = t104;

    // 0x1414066ac: and edx, ecx
    rdx = t105;

    // 0x1414066ae: mov rsi, rdx
    rsi = v5213;

    // 0x1414066bf: mov r8, r12
    r8 = v4947;

    // 0x1414066c2: xor r8, rdi
    r8 = t106;

    // 0x1414066c5: imul r8, rdi
    r8 = t107;

    // 0x1414066c9: mov rdx, r8
    rdx = v5244;

    // 0x1414066cc: shr rdx, 0x3c
    rdx = t108;

    // 0x1414066d0: mov r10, r8
    r10 = v5244;

    // 0x1414066d5: shr r10, cl
    r10 = t109;

    // 0x1414066d8: mov ecx, edx
    rcx = t110;

    // 0x1414066da: shr r10, cl
    r10 = t111;

    // 0x1414066dd: xor r10, r8
    r10 = t112;

    // 0x1414066e0: imul r10, rdi
    r10 = t113;

    // 0x1414066e4: xor r10, r9
    r10 = t114;

    // 0x1414066e7: sub r10, r14
    r10 = t115;

    // 0x1414066ea: sub r10, rbx
    r10 = t116;

    // 0x1414066fe: add r14, r10
    r14 = t117;

    // 0x14140670b: mov r12, qword ptr [rbp - 0x28]
    r12 = v2831;

    // 0x14140670f: mov r9, r12
    r9 = v5335;

    // 0x141406712: xor r9, r8
    r9 = t118;

    // 0x141406715: imul r9, r8
    r9 = t119;

    // 0x141406719: mov rdx, r9
    rdx = v5346;

    // 0x14140671c: shr rdx, 0x3c
    rdx = t120;

    // 0x141406720: mov r11, r15
    r11 = v4829;

    // 0x141406731: mov rdi, r9
    rdi = v5346;

    // 0x141406736: shr rdi, cl
    rdi = t121;

    // 0x141406739: mov ecx, edx
    rcx = t122;

    // 0x14140673b: shr rdi, cl
    rdi = t123;

    // 0x14140673e: xor rdi, r9
    rdi = t124;

    // 0x14140674b: mov r10, r12
    r10 = v5335;

    // 0x14140674e: xor r10, r9
    r10 = t125;

    // 0x141406751: imul r10, r9
    r10 = t126;

    // 0x141406755: mov rdx, r10
    rdx = v5428;

    // 0x141406758: shr rdx, 0x3c
    rdx = t127;

    // 0x14140675c: mov r15, r10
    r15 = v5428;

    // 0x141406761: shr r15, cl
    r15 = t128;

    // 0x141406764: mov ecx, edx
    rcx = t129;

    // 0x141406766: shr r15, cl
    r15 = t130;

    // 0x141406769: imul rdi, r8
    rdi = t131;

    // 0x14140676d: xor r15, r10
    r15 = t132;

    // 0x141406770: imul r15, r9
    r15 = t133;

    // 0x141406774: xor rdi, r15
    rdi = t134;

    // 0x141406781: mov r9, r12
    r9 = v5335;

    // 0x141406784: xor r9, r8
    r9 = t135;

    // 0x141406787: imul r9, r8
    r9 = t136;

    // 0x14140678b: mov rdx, r9
    rdx = v5495;

    // 0x14140678e: shr rdx, 0x3c
    rdx = t137;

    // 0x141406792: mov r10, r9
    r10 = v5495;

    // 0x141406797: shr r10, cl
    r10 = t138;

    // 0x14140679a: mov ecx, edx
    rcx = t139;

    // 0x14140679c: shr r10, cl
    r10 = t140;

    // 0x1414067a9: xor rcx, rdi
    rcx = t141;

    // 0x1414067ac: xor r10, r9
    r10 = t142;

    // 0x1414067af: imul r10, r8
    r10 = t143;

    // 0x1414067b3: xor r10, r15
    r10 = t144;

    // 0x1414067c0: xor rdx, r10
    rdx = t145;

    // 0x1414067c3: imul r14, rsi
    r14 = t146;

    // 0x1414067ca: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3679;

    // 0x1414067d1: lea r13, [rbx + r14]
    r13 = t147;

    // 0x1414067d5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4801;

    // 0x1414067d9: add r13, rbx
    r13 = t148;

    // 0x1414067e6: sub r8, r13
    r8 = t149;

    // 0x1414067f5: or rdx, rcx
    rdx = t150;

    // 0x1414067f8: sete dil
    rdi = t151;

    // 0x141406806: mov r10, r12
    r10 = v5335;

    // 0x141406809: xor r10, r9
    r10 = t152;

    // 0x14140680c: imul r10, r9
    r10 = t153;

    // 0x141406810: mov rdx, r10
    rdx = v5639;

    // 0x141406813: shr rdx, 0x3c
    rdx = t154;

    // 0x141406817: mov r11, r10
    r11 = v5639;

    // 0x14140681c: shr r11, cl
    r11 = t155;

    // 0x14140681f: mov ecx, edx
    rcx = t156;

    // 0x141406821: shr r11, cl
    r11 = t157;

    // 0x141406827: xor r11, r10
    r11 = t158;

    // 0x14140682a: imul r11, r9
    r11 = t159;

    // 0x14140682e: xor r11, r15
    r11 = t160;

    // 0x141406840: sete dl
    rdx = t161;

    // 0x141406843: mov rsi, rdx
    rsi = v5715;

    // 0x141406850: mov rcx, r12
    rcx = v5335;

    // 0x141406853: xor rcx, r9
    rcx = t162;

    // 0x141406856: imul rcx, r9
    rcx = t163;

    // 0x14140685a: mov rdx, rcx
    rdx = v5730;

    // 0x14140685d: shr rdx, 0x3c
    rdx = t164;

    // 0x141406861: mov r11, rcx
    r11 = v5730;

    // 0x141406864: mov r10, rcx
    r10 = v5730;

    // 0x141406869: shr r11, cl
    r11 = t165;

    // 0x14140686c: mov ecx, edx
    rcx = t166;

    // 0x14140686e: shr r11, cl
    r11 = t167;

    // 0x14140687b: xor r11, r10
    r11 = t168;

    // 0x14140687e: imul r11, r9
    r11 = t169;

    // 0x141406882: xor r11, r15
    r11 = t170;

    // 0x141406889: mov rax, r11
    rax = v5797;

    // 0x14140688c: sub rax, rbx
    rax = t171;

    // 0x14140688f: sub rax, qword ptr [rbp - 0xa0]
    rax = t172;

    // 0x141406896: sub rax, r14
    rax = t173;

    // 0x141406899: sub rax, r8
    rax = v5833;

    // 0x1414068a6: add rcx, rax
    rcx = t174;

    // 0x1414068a9: add r13, qword ptr [rbp - 0x98]
    r13 = t175;

    // 0x1414068b0: add r13, r8
    r13 = v5859;

    // 0x1414068bd: add rax, r13
    rax = t176;

    // 0x1414068c4: add rax, rcx
    rax = v5877;

    // 0x1414068cb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3041;

    // 0x1414068cf: mov ecx, edx
    rcx = t177;

    // 0x1414068d1: mov r14, qword ptr [rbp - 0x58]
    r14 = v3028;

    // 0x1414068d5: and ecx, r14d
    rcx = t178;

    // 0x1414068d8: add ecx, ecx
    rcx = t179;

    // 0x1414068da: lea eax, [rdx + r14]
    rax = t180;

    // 0x1414068de: mov r8, rdx
    r8 = v5908;

    // 0x1414068e1: mov edi, eax
    rdi = t180;

    // 0x1414068e3: sub eax, ecx
    rax = t181;

    // 0x1414068e5: mov rdx, r14
    rdx = v5913;

    // 0x1414068ec: mov rcx, r8
    rcx = v5935;

    // 0x1414068ef: shr rcx, 0x15
    rcx = t182;

    // 0x1414068f3: and ecx, edx
    rcx = t183;

    // 0x1414068fa: mov esi, r8d
    rsi = t184;

    // 0x1414068fd: and esi, edx
    rsi = t185;

    // 0x1414068ff: and edi, edx
    rdi = t186;

    // 0x141406901: and eax, edx
    rax = t187;

    // 0x141406903: mov r11, r8
    r11 = v5935;

    // 0x141406906: mov r15, r8
    r15 = v5935;

    // 0x141406909: shr r11, 0x16
    r11 = t188;

    // 0x14140690d: mov r9d, r11d
    r9 = t189;

    // 0x141406910: and r9d, edx
    r9 = t190;

    // 0x141406913: mov r8, r14
    r8 = v5913;

    // 0x14140691a: add r11d, r8d
    r11 = t191;

    // 0x141406921: seta bl
    rbx = t192;

    // 0x141406928: seta sil
    rsi = t193;

    // 0x14140692c: add r11d, ebx
    r11 = t194;

    // 0x14140692f: mov r10d, r11d
    r10 = t194;

    // 0x141406932: and r10d, edx
    r10 = t195;

    // 0x141406935: sub r11d, ecx
    r11 = t196;

    // 0x141406938: sub r11d, esi
    r11 = t197;

    // 0x14140693b: and edx, r11d
    rdx = t198;

    // 0x14140693e: shl r11, 0x16
    r11 = t199;

    // 0x141406942: or rax, r11
    rax = t200;

    // 0x141406945: mov rdi, r14
    rdi = v5913;

    // 0x14140694c: mov r11, r15
    r11 = v6005;

    // 0x14140694f: shr r11, 0x2b
    r11 = t201;

    // 0x141406953: and r11d, r14d
    r11 = t202;

    // 0x141406956: mov r14, r15
    r14 = v6005;

    // 0x141406959: shr r14, 0x2c
    r14 = t203;

    // 0x141406967: seta r15b
    r15 = t204;

    // 0x14140696b: add r8d, ebx
    r8 = t205;

    // 0x141406978: sete r9b
    r9 = t206;

    // 0x14140697c: and r9d, ebx
    r9 = t207;

    // 0x14140697f: or r9d, r15d
    r9 = t208;

    // 0x141406987: seta bl
    rbx = t209;

    // 0x14140698a: add ecx, esi
    rcx = t210;

    // 0x14140698c: neg ecx
    rcx = t211;

    // 0x141406996: sete dl
    rdx = t212;

    // 0x141406999: and edx, esi
    rdx = t213;

    // 0x14140699b: or edx, ebx
    rdx = t214;

    // 0x14140699d: add edx, r11d
    rdx = t215;

    // 0x1414069a0: add edi, r14d
    rdi = t216;

    // 0x1414069a3: add edi, r9d
    rdi = t217;

    // 0x1414069a6: sub edi, edx
    rdi = t218;

    // 0x1414069b2: and r11, rax
    r11 = t219;

    // 0x1414069b5: shl rdi, 0x2c
    rdi = t220;

    // 0x1414069b9: or r11, rdi
    r11 = t221;

    // 0x1414069bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4727;

    // 0x1414069c0: or rcx, qword ptr [rbp - 0xb0]
    rcx = t222;

    // 0x1414069cb: mov r12, qword ptr [rbp - 0x20]
    r12 = v4291;

    // 0x1414069cf: or r12, rcx
    r12 = v6364;

    // 0x1414069d2: or r12, qword ptr [rbp - 0x18]
    r12 = v6384;

    // 0x1414069df: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3067;

    // 0x1414069e6: mov r8, r15
    r8 = v6411;

    // 0x1414069ec: mov rsi, r15
    rsi = v6411;

    // 0x1414069fd: mov rax, rdx
    rax = v6438;

    // 0x141406a0b: mov r14, rdi
    r14 = v6451;

    // 0x141406a1d: add r14, rcx
    r14 = v6464;

    // 0x141406a20: mov r9, r14
    r9 = v6479;

    // 0x141406a23: add r14, rax
    r14 = v6444;

    // 0x141406a26: mov r10, qword ptr [rbp - 0x40]
    r10 = v2818;

    // 0x141406a2a: sub r10, r11
    r10 = t223;

    // 0x141406a2d: imul r12, r10
    r12 = t224;

    // 0x141406a31: add r11, r12
    r11 = t225;

    // 0x141406a34: mov rax, qword ptr [rbp - 0x30]
    rax = v5213;

    // 0x141406a38: or rax, qword ptr [rbp - 0x38]
    rax = t226;

    // 0x141406aab: mov rsi, rax
    rsi = v6548;

    // 0x141406af6: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3744;

    // 0x141406afd: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3823;

    // 0x141406b68: sub rcx, r11
    rcx = t227;

    // 0x141406b6b: add rcx, rax
    rcx = t228;

    // 0x141406b6e: imul rcx, qword ptr [rbp - 0x18]
    rcx = t229;

    // 0x141406b73: add r12, rcx
    r12 = t230;

    // 0x141406b76: sub r10, r12
    r10 = t231;

    // 0x141406b83: imul r14, qword ptr [rbp - 0x40]
    r14 = t232;

    // 0x141406b88: sub r14, r11
    r14 = t233;

    // 0x141406b8b: lea rax, [r11 + rcx]
    rax = t234;

    // 0x141406b8f: sub r14, rcx
    r14 = t235;

    // 0x141406b92: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5602;

    // 0x141406b9a: add rax, r10
    rax = v7056;

    // 0x141406b9d: sub r14, r10
    r14 = v7058;

    // 0x141406ba0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5768;

    // 0x141406ba8: add r14, rax
    r14 = v7072;

    // 0x141406bbc: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5186;

    // 0x141406bc3: or rdi, qword ptr [rbp - 0xc0]
    rdi = t236;

    // 0x141406bca: mov rax, qword ptr [rbp - 0x70]
    rax = v2990;

    // 0x141406bce: sub rax, r11
    rax = t237;

    // 0x141406bd1: mov r8, rsi
    r8 = v7088;

    // 0x141406bd4: mov r15, rsi
    r15 = v7088;

    // 0x141406bd7: or r8, rcx
    r8 = v7066;

    // 0x141406bda: mov r13, r8
    r13 = v7134;

    // 0x141406beb: or rdi, qword ptr [rbp - 0xc8]
    rdi = t238;

    // 0x141406bf2: setne dil
    rdi = t239;

    // 0x141406c07: mov r12, qword ptr [rbp - 0x38]
    r12 = v5084;

    // 0x141406c0b: or r12, rcx
    r12 = v7184;

    // 0x141406c0e: or r12, qword ptr [rbp - 0x30]
    r12 = t240;

    // 0x141406c12: mov r8, qword ptr [rbp - 0x118]
    r8 = v3080;

    // 0x141406c19: mov r9, qword ptr [rbp - 0x110]
    r9 = v3145;

    // 0x141406c20: sub r8, r9
    r8 = v7200;

    // 0x141406c23: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6364;

    // 0x141406c27: or rsi, r12
    rsi = t241;

    // 0x141406c2a: or rsi, r15
    rsi = v7214;

    // 0x141406c2d: mov rcx, r15
    rcx = v7132;

    // 0x141406c30: imul rsi, r8
    rsi = t242;

    // 0x141406c34: add rsi, r9
    rsi = v7230;

    // 0x141406c37: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4657;

    // 0x141406c3e: or r15, qword ptr [rbp - 0xd8]
    r15 = t243;

    // 0x141406c45: or dil, r10b
    rdi = t239;

    // 0x141406c48: and dil, bl
    rdi = t244;

    // 0x141406c4b: movzx r8d, dil
    r8 = t245;

    // 0x141406c4f: or r8, r13
    r8 = v7267;

    // 0x141406c52: imul rax, r8
    rax = t246;

    // 0x141406c59: add rax, rdx
    rax = t247;

    // 0x141406c60: mov r9, qword ptr [rbp - 0x130]
    r9 = v3093;

    // 0x141406c67: mov r10, qword ptr [rbp - 0x128]
    r10 = v3132;

    // 0x141406c6e: sub r9, r10
    r9 = t248;

    // 0x141406c71: or r12, rcx
    r12 = v7193;

    // 0x141406c74: mov al, byte ptr [rbp - 3]
    rax = t249;

    // 0x141406c77: mov dil, byte ptr [rbp - 1]
    rdi = t250;

    // 0x141406c7b: or dil, al
    rdi = t250;

    // 0x141406c7e: or r15, qword ptr [rbp - 0xe0]
    r15 = t251;

    // 0x141406c85: setne bl
    rbx = t252;

    // 0x141406c88: or bl, al
    rbx = t252;

    // 0x141406c8a: and bl, dil
    rbx = t253;

    // 0x141406c8d: movzx edi, bl
    rdi = t254;

    // 0x141406c90: or rdi, r12
    rdi = t255;

    // 0x141406c93: imul rdi, r9
    rdi = t256;

    // 0x141406c97: add rdi, r10
    rdi = t257;

    // 0x141406c9a: mov rax, qword ptr [rbp - 0x78]
    rax = v3009;

    // 0x141406c9e: sub rax, r11
    rax = t258;

    // 0x141406ca1: imul rax, r8
    rax = t259;

    // 0x141406ca5: add rax, rdx
    rax = t260;

    // 0x141406cac: mov r13, qword ptr [rbp - 0x138]
    r13 = v3119;

    // 0x141406cb3: sub r13, qword ptr [rbp - 0x68]
    r13 = v7416;

    // 0x141406cb7: mov rax, qword ptr [rbp - 0x20]
    rax = v6391;

    // 0x141406cbb: imul rax, r13
    rax = t261;

    // 0x141406cc9: mov rax, qword ptr [rbp - 0x60]
    rax = v3041;

    // 0x141406ccd: mov ecx, eax
    rcx = t262;

    // 0x141406ccf: and ecx, r10d
    rcx = t263;

    // 0x141406cd2: add ecx, ecx
    rcx = t264;

    // 0x141406cd4: lea r11d, [rax + r10]
    r11 = t265;

    // 0x141406cdd: and r11d, edx
    r11 = t266;

    // 0x141406ce0: neg ecx
    rcx = t267;

    // 0x141406ce2: add ecx, eax
    rcx = t268;

    // 0x141406ce4: add ecx, 0x1734e3c5
    rcx = t269;

    // 0x141406cea: and ecx, edx
    rcx = t270;

    // 0x141406cf2: mov r9, rax
    r9 = v7445;

    // 0x141406cf5: shr r9, 0x1e
    r9 = t271;

    // 0x141406cf9: mov r8, rax
    r8 = v7445;

    // 0x141406cfc: shr r8, 0x1d
    r8 = t272;

    // 0x141406d00: and r8d, 0x11458560
    r8 = t273;

    // 0x141406d0c: setb dl
    rdx = t274;

    // 0x141406d14: seta bl
    rbx = t275;

    // 0x141406d17: add r9d, edx
    r9 = t276;

    // 0x141406d20: lea r10d, [r9 + r15]
    r10 = t277;

    // 0x141406d24: mov r11d, r10d
    r11 = t277;

    // 0x141406d27: and r11d, r12d
    r11 = t278;

    // 0x141406d2a: sub r10d, r8d
    r10 = t279;

    // 0x141406d2d: sub r10d, ebx
    r10 = t280;

    // 0x141406d30: and r12d, r10d
    r12 = t281;

    // 0x141406d33: shl r10, 0x1e
    r10 = t282;

    // 0x141406d37: or rcx, r10
    rcx = t283;

    // 0x141406d3a: mov r10, rax
    r10 = v7445;

    // 0x141406d3d: shr r10, 0x3c
    r10 = t284;

    // 0x141406d41: shr rax, 0x3b
    rax = t285;

    // 0x141406d45: and al, 5
    rax = t286;

    // 0x141406d4a: setb r15b
    r15 = t287;

    // 0x141406d55: sete r9b
    r9 = t288;

    // 0x141406d59: and dl, r9b
    rdx = t289;

    // 0x141406d5c: or dl, r15b
    rdx = t290;

    // 0x141406d62: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141406d69: mov r9, qword ptr [rbp - 0x48]
    r9 = v5889;

    // 0x141406d76: mov r11, qword ptr [rbp - 0x70]
    r11 = v7288;

    // 0x141406d8f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7397;

    // 0x141406d9b: seta sil
    rsi = t291;

    // 0x141406d9f: or r8d, ebx
    r8 = t292;

    // 0x141406da2: neg r8d
    r8 = t293;

    // 0x141406dac: sete dil
    rdi = t294;

    // 0x141406db0: and bl, dil
    rbx = t295;

    // 0x141406db3: or bl, sil
    rbx = t296;

    // 0x141406db6: add bl, al
    rbx = t297;

    // 0x141406db8: add dl, r10b
    rdx = t298;

    // 0x141406dbb: sub dl, bl
    rdx = t299;

    // 0x141406dc7: and rcx, rax
    rcx = t300;

    // 0x141406dca: add dl, 2
    rdx = t301;

    // 0x141406dcd: movzx eax, dl
    rax = t302;

    // 0x141406dd0: shl rax, 0x3c
    rax = t303;

    // 0x141406dd4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3160;

    // 0x141406dd8: sub rcx, rdx
    rcx = v7847;

    // 0x141406ddb: add rcx, rax
    rcx = t304;

    // 0x141406dde: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7428;

    // 0x141406de2: lea rax, [rsi + rdx]
    rax = v7891;

    // 0x141406de6: sub rcx, rsi
    rcx = t305;

    // 0x141406de9: mov rdx, r13
    rdx = v7418;

    // 0x141406dec: sub rdx, rsi
    rdx = t306;

    // 0x141406def: mov r8, qword ptr [rbp - 0x18]
    r8 = v6521;

    // 0x141406df3: imul rcx, r8
    rcx = t307;

    // 0x141406df7: add rax, rcx
    rax = t308;

    // 0x141406dfa: sub rdx, rcx
    rdx = t309;

    // 0x141406dfd: mov r10, qword ptr [rbp - 0x40]
    r10 = v7134;

    // 0x141406e05: add rdx, rax
    rdx = v7919;

    // 0x141406e1a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3945;

    // 0x141406e29: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5797;

    // 0x141406e2d: sub rcx, rdx
    rcx = t310;

    // 0x141406e30: sub rcx, rax
    rcx = v7978;

    // 0x141406e33: mov rsi, rcx
    rsi = v7986;

    // 0x141406e40: add rcx, rsi
    rcx = t311;

    // 0x141406e4f: add rdx, rax
    rdx = v8010;

    // 0x141406e5f: add rax, rcx
    rax = v8028;

    // 0x141406e74: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4494;

    // 0x141406e97: add rdx, rcx
    rdx = v8069;

    // 0x141406e9a: imul rdx, qword ptr [rbp - 0x10]
    rdx = t312;

    // 0x141406e9f: sub rcx, rdx
    rcx = t313;

    // 0x141406eac: add rdi, rcx
    rdi = t314;

    // 0x141406eaf: imul rdi, r8
    rdi = t315;

    // 0x141406eb3: sub rcx, rdi
    rcx = t316;

    // 0x141406ec0: add r8, rcx
    r8 = t317;

    // 0x141406ec7: add rax, qword ptr [rbp - 0x90]
    rax = v3054;

    // 0x141406ece: add rax, rdx
    rax = t318;

    // 0x141406ed1: add rax, rdi
    rax = t319;

    // 0x141406ed4: add rax, r8
    rax = v8143;

    // 0x141406ee1: add rcx, rax
    rcx = t320;

    // 0x141406ee4: add rcx, r9
    rcx = t321;

    // 0x141406eee: pop rbp
    rbp = v2057;

    // 0x14043a2a6: mov rsp, r12
    rsp = v7705;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7094;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7731;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7234;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7375;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7766;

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
    rdx = v7941;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008ec85: mov rsi, r8
    rsi = v8209;

    // 0x14008ec88: mov rax, rcx
    rax = v8203;

    // 0x14008ec8b: movabs r8, 0xb28ddc4173785ab
    r8 = 0xb28ddc4173785ab;

    // 0x14008ec95: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008ec9f: mov r10, rdx
    r10 = v8259;

    // 0x14008eca2: imul r10, r9
    r10 = t322;

    // 0x14008eca6: mov rbx, r10
    rbx = v8347;

    // 0x14008eca9: shr rbx, 0x20
    rbx = t323;

    // 0x14008ecad: mov rcx, r10
    rcx = v8347;

    // 0x14008ecb0: shr rcx, 0x3c
    rcx = t324;

    // 0x14008ecb4: shr rbx, cl
    rbx = t325;

    // 0x14008ecb7: xor rbx, r10
    rbx = t326;

    // 0x14008ecba: imul rbx, r9
    rbx = t327;

    // 0x14008ecbe: xor rbx, rdx
    rbx = t328;

    // 0x14008ecc4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008ecd7: imul rax, rbx
    rax = t329;

    // 0x14008ece5: xor rdi, rdx
    rdi = t330;

    // 0x14008ece8: xor rdi, rax
    rdi = t331;

    // 0x14008eceb: imul rbx, r8
    rbx = t332;

    // 0x14008ecf6: sub rax, rbx
    rax = t333;

    // 0x14008ecf9: mov rcx, rdi
    rcx = v8422;

    // 0x14008ecfc: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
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
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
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
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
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
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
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
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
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
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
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
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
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
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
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

    // 0x1404551c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412c0c7d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412c0c8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412c0ca0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141405e9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141405ea9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x3b;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0x8d;
    *(uint8_t*)0x7fff001fed9c = 0x5e;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0x2;
    *(uint8_t*)0x7fff001fed99 = 0x13;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x141405eb5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t418;
    *(uint8_t*)0x7fff001fedf6 = t419;
    *(uint8_t*)0x7fff001fedf5 = t420;
    *(uint8_t*)0x7fff001fedf4 = t421;
    *(uint8_t*)0x7fff001fedf3 = t422;
    *(uint8_t*)0x7fff001fedf2 = t423;
    *(uint8_t*)0x7fff001fedf1 = t424;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x141405ed3: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t425;
    *(uint8_t*)0x7fff001fee0e = t426;
    *(uint8_t*)0x7fff001fee0d = t427;
    *(uint8_t*)0x7fff001fee0c = t428;
    *(uint8_t*)0x7fff001fee0b = t429;
    *(uint8_t*)0x7fff001fee0a = t430;
    *(uint8_t*)0x7fff001fee09 = t431;
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x141405ee1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5158aac753f7bf17;

    // 0x141405ee4: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141405ef4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5158aac753f7bf18;

    // 0x141405f02: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2891;

    // 0x141405f10: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x141405f56: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v2990;

    // 0x141405f62: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t439;
    *(uint8_t*)0x7fff001fedbe = t440;
    *(uint8_t*)0x7fff001fedbd = t441;
    *(uint8_t*)0x7fff001fedbc = t442;
    *(uint8_t*)0x7fff001fedbb = t443;
    *(uint8_t*)0x7fff001fedba = t444;
    *(uint8_t*)0x7fff001fedb9 = t445;
    *(uint64_t*)0x7fff001fedb8 = v3009;

    // 0x141405f6b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3028;

    // 0x141405f77: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t446;
    *(uint8_t*)0x7fff001fedd6 = t447;
    *(uint8_t*)0x7fff001fedd5 = t448;
    *(uint8_t*)0x7fff001fedd4 = t449;
    *(uint8_t*)0x7fff001fedd3 = t450;
    *(uint8_t*)0x7fff001fedd2 = t451;
    *(uint8_t*)0x7fff001fedd1 = t452;
    *(uint64_t*)0x7fff001fedd0 = v3041;

    // 0x141405f83: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3054;

    // 0x141405f92: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3067;

    // 0x141405fa1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t453;
    *(uint8_t*)0x7fff001fed1e = t454;
    *(uint8_t*)0x7fff001fed1d = t455;
    *(uint8_t*)0x7fff001fed1c = t456;
    *(uint8_t*)0x7fff001fed1b = t457;
    *(uint8_t*)0x7fff001fed1a = t458;
    *(uint8_t*)0x7fff001fed19 = t459;
    *(uint64_t*)0x7fff001fed18 = v3080;

    // 0x141405fb0: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t460;
    *(uint8_t*)0x7fff001fed06 = t461;
    *(uint8_t*)0x7fff001fed05 = t462;
    *(uint8_t*)0x7fff001fed04 = t463;
    *(uint8_t*)0x7fff001fed03 = t464;
    *(uint8_t*)0x7fff001fed02 = t465;
    *(uint8_t*)0x7fff001fed01 = t466;
    *(uint64_t*)0x7fff001fed00 = v3093;

    // 0x141405fbf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t467;
    *(uint8_t*)0x7fff001fedfe = t468;
    *(uint8_t*)0x7fff001fedfd = t469;
    *(uint8_t*)0x7fff001fedfc = t470;
    *(uint8_t*)0x7fff001fedfb = t471;
    *(uint8_t*)0x7fff001fedfa = t472;
    *(uint8_t*)0x7fff001fedf9 = t473;
    *(uint64_t*)0x7fff001fedf8 = v3106;

    // 0x141405fcb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t474;
    *(uint8_t*)0x7fff001fecfe = t475;
    *(uint8_t*)0x7fff001fecfd = t476;
    *(uint8_t*)0x7fff001fecfc = t477;
    *(uint8_t*)0x7fff001fecfb = t478;
    *(uint8_t*)0x7fff001fecfa = t479;
    *(uint8_t*)0x7fff001fecf9 = t480;
    *(uint64_t*)0x7fff001fecf8 = v3119;

    // 0x141405fda: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x6f;
    *(uint8_t*)0x7fff001fed0e = 0xe8;
    *(uint8_t*)0x7fff001fed0d = 0x8f;
    *(uint8_t*)0x7fff001fed0c = 0xcb;
    *(uint8_t*)0x7fff001fed0b = 0x2;
    *(uint8_t*)0x7fff001fed0a = 0xe8;
    *(uint8_t*)0x7fff001fed09 = 0xc6;
    *(uint64_t*)0x7fff001fed08 = v3132;

    // 0x141405fe5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3145;

    // 0x14140607b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3160;

    // 0x141406112: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14140613b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe076b6a21b54af5f;

    // 0x141406149: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3533;

    // 0x14140616d: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x39e557d6029ddf3d;

    // 0x141406170: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141406181: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x39e557d6029ddf3e;

    // 0x1414061ac: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3610;

    // 0x1414061bd: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xe70acd42833def94;

    // 0x1414061c4: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3679;

    // 0x1414061e1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xeb;
    *(uint8_t*)0x7fff001fed46 = 0xf7;
    *(uint8_t*)0x7fff001fed45 = 0x16;
    *(uint8_t*)0x7fff001fed44 = 0x59;
    *(uint8_t*)0x7fff001fed43 = 0xad;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0xd8;
    *(uint64_t*)0x7fff001fed40 = v3744;

    // 0x141406230: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x8;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v3823;

    // 0x14140629d: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xb6;
    *(uint8_t*)0x7fff001fed2e = 0xf6;
    *(uint8_t*)0x7fff001fed2d = 0x1b;
    *(uint8_t*)0x7fff001fed2c = 0x3a;
    *(uint8_t*)0x7fff001fed2b = 0xe0;
    *(uint8_t*)0x7fff001fed2a = 0x3c;
    *(uint8_t*)0x7fff001fed29 = 0xef;
    *(uint64_t*)0x7fff001fed28 = v3945;

    // 0x141406381: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3b87d51c643504f1;

    // 0x1414063b8: mov ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x1414063c3: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4291;

    // 0x1414063f1: mov ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x141406410: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t483;
    *(uint8_t*)0x7fff001fed5e = t484;
    *(uint8_t*)0x7fff001fed5d = t485;
    *(uint8_t*)0x7fff001fed5c = t486;
    *(uint8_t*)0x7fff001fed5b = t487;
    *(uint8_t*)0x7fff001fed5a = t488;
    *(uint8_t*)0x7fff001fed59 = t489;
    *(uint64_t*)0x7fff001fed58 = v4387;

    // 0x14140643a: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x141406459: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t491;
    *(uint8_t*)0x7fff001fed56 = t492;
    *(uint8_t*)0x7fff001fed55 = t493;
    *(uint8_t*)0x7fff001fed54 = t494;
    *(uint8_t*)0x7fff001fed53 = t495;
    *(uint8_t*)0x7fff001fed52 = t496;
    *(uint8_t*)0x7fff001fed51 = t497;
    *(uint64_t*)0x7fff001fed50 = v4472;

    // 0x141406467: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4494;

    // 0x14140647b: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x34;

    // 0x141406488: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4535;

    // 0x1414064cd: mov ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x1414064ee: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t499;
    *(uint8_t*)0x7fff001fed66 = t500;
    *(uint8_t*)0x7fff001fed65 = t501;
    *(uint8_t*)0x7fff001fed64 = t502;
    *(uint8_t*)0x7fff001fed63 = t503;
    *(uint8_t*)0x7fff001fed62 = t504;
    *(uint8_t*)0x7fff001fed61 = t505;
    *(uint64_t*)0x7fff001fed60 = v4657;

    // 0x1414064fb: movzx edi, r13b
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x14140651f: mov ecx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x141406524: and r15d, edi
    *(bytes<0>*)<sym> = t509;

    // 0x141406527: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t510;
    *(uint8_t*)0x7fff001fee26 = t511;
    *(uint8_t*)0x7fff001fee25 = t512;
    *(uint8_t*)0x7fff001fee24 = t513;
    *(uint8_t*)0x7fff001fee23 = t514;
    *(uint8_t*)0x7fff001fee22 = t515;
    *(uint8_t*)0x7fff001fee21 = t516;
    *(uint64_t*)0x7fff001fee20 = v4727;

    // 0x141406583: mov ecx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1414065ae: mov ecx, edx
    *(bytes<0>*)<sym> = t518;

    // 0x1414065e7: mov ecx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x1414065fc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t520;
    *(uint8_t*)0x7fff001fed6e = t521;
    *(uint8_t*)0x7fff001fed6d = t522;
    *(uint8_t*)0x7fff001fed6c = t523;
    *(uint8_t*)0x7fff001fed6b = t524;
    *(uint8_t*)0x7fff001fed6a = t525;
    *(uint8_t*)0x7fff001fed69 = t526;
    *(uint64_t*)0x7fff001fed68 = v4992;

    // 0x14140661a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t527;
    *(uint8_t*)0x7fff001fed76 = t528;
    *(uint8_t*)0x7fff001fed75 = t529;
    *(uint8_t*)0x7fff001fed74 = t530;
    *(uint8_t*)0x7fff001fed73 = t531;
    *(uint8_t*)0x7fff001fed72 = t532;
    *(uint8_t*)0x7fff001fed71 = t533;
    *(uint64_t*)0x7fff001fed70 = v5032;

    // 0x141406638: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t534;
    *(uint8_t*)0x7fff001fedee = t535;
    *(uint8_t*)0x7fff001feded = t536;
    *(uint8_t*)0x7fff001fedec = t537;
    *(uint8_t*)0x7fff001fedeb = t538;
    *(uint8_t*)0x7fff001fedea = t539;
    *(uint8_t*)0x7fff001fede9 = t540;
    *(uint64_t*)0x7fff001fede8 = v4801;

    // 0x141406642: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5084;

    // 0x14140667d: mov ecx, edx
    *(bytes<0>*)<sym> = t541;

    // 0x141406699: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t542;
    *(uint8_t*)0x7fff001fed7e = t543;
    *(uint8_t*)0x7fff001fed7d = t544;
    *(uint8_t*)0x7fff001fed7c = t545;
    *(uint8_t*)0x7fff001fed7b = t546;
    *(uint8_t*)0x7fff001fed7a = t547;
    *(uint8_t*)0x7fff001fed79 = t548;
    *(uint64_t*)0x7fff001fed78 = v5186;

    // 0x1414066a8: movzx ecx, dil
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x1414066ac: and edx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x1414066b1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t552;
    *(uint8_t*)0x7fff001fee06 = t553;
    *(uint8_t*)0x7fff001fee05 = t554;
    *(uint8_t*)0x7fff001fee04 = t555;
    *(uint8_t*)0x7fff001fee03 = t556;
    *(uint8_t*)0x7fff001fee02 = t557;
    *(uint8_t*)0x7fff001fee01 = t558;
    *(uint64_t*)0x7fff001fee00 = v5213;

    // 0x1414066d8: mov ecx, edx
    *(bytes<0>*)<sym> = t559;

    // 0x1414066ed: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t560;
    *(uint8_t*)0x7fff001fed96 = t561;
    *(uint8_t*)0x7fff001fed95 = t562;
    *(uint8_t*)0x7fff001fed94 = t563;
    *(uint8_t*)0x7fff001fed93 = t564;
    *(uint8_t*)0x7fff001fed92 = t565;
    *(uint8_t*)0x7fff001fed91 = t566;
    *(uint64_t*)0x7fff001fed90 = v5101;

    // 0x141406723: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x80;
    *(uint8_t*)0x7fff001fed8e = 0xd;
    *(uint8_t*)0x7fff001fed8d = 0x22;
    *(uint8_t*)0x7fff001fed8c = 0xab;
    *(uint8_t*)0x7fff001fed8b = 0xcd;
    *(uint8_t*)0x7fff001fed8a = 0x9e;
    *(uint8_t*)0x7fff001fed89 = 0x95;
    *(uint64_t*)0x7fff001fed88 = v4829;

    // 0x141406739: mov ecx, edx
    *(bytes<0>*)<sym> = t567;

    // 0x141406764: mov ecx, edx
    *(bytes<0>*)<sym> = t568;

    // 0x14140679a: mov ecx, edx
    *(bytes<0>*)<sym> = t569;

    // 0x1414067ed: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5602;

    // 0x14140681f: mov ecx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x14140683d: cmp r11, rcx
    *(bytes<0>*)<sym> = t571;

    // 0x14140686c: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x141406877: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5768;

    // 0x141406885: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t573;
    *(uint8_t*)0x7fff001fede6 = t574;
    *(uint8_t*)0x7fff001fede5 = t575;
    *(uint8_t*)0x7fff001fede4 = t576;
    *(uint8_t*)0x7fff001fede3 = t577;
    *(uint8_t*)0x7fff001fede2 = t578;
    *(uint8_t*)0x7fff001fede1 = t579;
    *(uint64_t*)0x7fff001fede0 = v5797;

    // 0x1414068c7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t580;
    *(uint8_t*)0x7fff001fedee = t581;
    *(uint8_t*)0x7fff001feded = t582;
    *(uint8_t*)0x7fff001fedec = t583;
    *(uint8_t*)0x7fff001fedeb = t584;
    *(uint8_t*)0x7fff001fedea = t585;
    *(uint8_t*)0x7fff001fede9 = t586;
    *(uint64_t*)0x7fff001fede8 = v5889;

    // 0x1414068cf: mov ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1414068d5: and ecx, r14d
    *(bytes<0>*)<sym> = t588;

    // 0x1414068d8: add ecx, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x1414068da: lea eax, [rdx + r14]
    *(bytes<0>*)<sym> = t590;

    // 0x1414068e3: sub eax, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1414068f3: and ecx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x1414068fa: mov esi, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x1414068fd: and esi, edx
    *(bytes<0>*)<sym> = t594;

    // 0x1414068ff: and edi, edx
    *(bytes<0>*)<sym> = t595;

    // 0x141406901: and eax, edx
    *(bytes<0>*)<sym> = t596;

    // 0x14140690d: mov r9d, r11d
    *(bytes<0>*)<sym> = t597;

    // 0x141406910: and r9d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x14140691a: add r11d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x14140691f: cmp esi, edi
    *(bytes<0>*)<sym> = t600;

    // 0x141406926: cmp eax, edi
    *(bytes<0>*)<sym> = t601;

    // 0x14140692c: add r11d, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x141406932: and r10d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x141406935: sub r11d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x141406938: sub r11d, esi
    *(bytes<0>*)<sym> = t605;

    // 0x14140693b: and edx, r11d
    *(bytes<0>*)<sym> = t606;

    // 0x141406953: and r11d, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x141406964: cmp r9d, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x14140696b: add r8d, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x141406971: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t610;

    // 0x14140697c: and r9d, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x14140697f: or r9d, r15d
    *(bytes<0>*)<sym> = t612;

    // 0x141406984: cmp edx, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x14140698a: add ecx, esi
    *(bytes<0>*)<sym> = t614;

    // 0x14140698c: neg ecx
    *(bytes<0>*)<sym> = t615;

    // 0x141406990: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t616;

    // 0x141406999: and edx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x14140699b: or edx, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x14140699d: add edx, r11d
    *(bytes<0>*)<sym> = t619;

    // 0x1414069a0: add edi, r14d
    *(bytes<0>*)<sym> = t620;

    // 0x1414069a3: add edi, r9d
    *(bytes<0>*)<sym> = t621;

    // 0x1414069a6: sub edi, edx
    *(bytes<0>*)<sym> = t622;

    // 0x1414069c7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t623;
    *(uint8_t*)0x7fff001fee26 = t624;
    *(uint8_t*)0x7fff001fee25 = t625;
    *(uint8_t*)0x7fff001fee24 = t626;
    *(uint8_t*)0x7fff001fee23 = t627;
    *(uint8_t*)0x7fff001fee22 = t628;
    *(uint8_t*)0x7fff001fee21 = t629;
    *(uint64_t*)0x7fff001fee20 = v6364;

    // 0x1414069d6: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t630;
    *(uint8_t*)0x7fff001fee16 = t631;
    *(uint8_t*)0x7fff001fee15 = t632;
    *(uint8_t*)0x7fff001fee14 = t633;
    *(uint8_t*)0x7fff001fee13 = t634;
    *(uint8_t*)0x7fff001fee12 = t635;
    *(uint8_t*)0x7fff001fee11 = t636;
    *(uint64_t*)0x7fff001fee10 = v6391;

    // 0x141406a19: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6464;

    // 0x141406a3c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t637;
    *(uint8_t*)0x7fff001fee1e = t638;
    *(uint8_t*)0x7fff001fee1d = t639;
    *(uint8_t*)0x7fff001fee1c = t640;
    *(uint8_t*)0x7fff001fee1b = t641;
    *(uint8_t*)0x7fff001fee1a = t642;
    *(uint8_t*)0x7fff001fee19 = t643;
    *(uint64_t*)0x7fff001fee18 = v6521;

    // 0x141406a7c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141406ab4: cmp qword ptr [rbp - 0x58], r9
    *(bytes<0>*)<sym> = v6464;

    // 0x141406abc: cmp rax, r9
    *(bytes<0>*)<sym> = v6548;

    // 0x141406ae3: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xe9af42a;

    // 0x141406b04: mov qword ptr [r8 + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xec;
    *(uint64_t*)0x7fff001ff008 = v6830;

    // 0x141406b3a: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141406b46: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x6bf3033;

    // 0x141406bdd: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7134;

    // 0x141406c4b: movzx r8d, dil
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x141406c5c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t646;
    *(uint8_t*)0x7fff001fedc6 = t647;
    *(uint8_t*)0x7fff001fedc5 = t648;
    *(uint8_t*)0x7fff001fedc4 = t649;
    *(uint8_t*)0x7fff001fedc3 = t650;
    *(uint8_t*)0x7fff001fedc2 = t651;
    *(uint8_t*)0x7fff001fedc1 = t652;
    *(uint64_t*)0x7fff001fedc0 = v7288;

    // 0x141406c8d: movzx edi, bl
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x141406ca8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t655;
    *(uint8_t*)0x7fff001fedbe = t656;
    *(uint8_t*)0x7fff001fedbd = t657;
    *(uint8_t*)0x7fff001fedbc = t658;
    *(uint8_t*)0x7fff001fedbb = t659;
    *(uint8_t*)0x7fff001fedba = t660;
    *(uint8_t*)0x7fff001fedb9 = t661;
    *(uint64_t*)0x7fff001fedb8 = v7397;

    // 0x141406cbf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t662;
    *(uint8_t*)0x7fff001fee16 = t663;
    *(uint8_t*)0x7fff001fee15 = t664;
    *(uint8_t*)0x7fff001fee14 = t665;
    *(uint8_t*)0x7fff001fee13 = t666;
    *(uint8_t*)0x7fff001fee12 = t667;
    *(uint8_t*)0x7fff001fee11 = t668;
    *(uint64_t*)0x7fff001fee10 = v7428;

    // 0x141406ccd: mov ecx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x141406ccf: and ecx, r10d
    *(bytes<0>*)<sym> = t670;

    // 0x141406cd2: add ecx, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x141406cd4: lea r11d, [rax + r10]
    *(bytes<0>*)<sym> = t672;

    // 0x141406cdd: and r11d, edx
    *(bytes<0>*)<sym> = t673;

    // 0x141406ce0: neg ecx
    *(bytes<0>*)<sym> = t674;

    // 0x141406ce2: add ecx, eax
    *(bytes<0>*)<sym> = t675;

    // 0x141406ce4: add ecx, 0x1734e3c5
    *(bytes<0>*)<sym> = t676;

    // 0x141406cea: and ecx, edx
    *(bytes<0>*)<sym> = t677;

    // 0x141406d00: and r8d, 0x11458560
    *(bytes<0>*)<sym> = t678;

    // 0x141406d09: cmp r11d, r10d
    *(bytes<0>*)<sym> = t679;

    // 0x141406d11: cmp ecx, r11d
    *(bytes<0>*)<sym> = t680;

    // 0x141406d17: add r9d, edx
    *(bytes<0>*)<sym> = t681;

    // 0x141406d20: lea r10d, [r9 + r15]
    *(bytes<0>*)<sym> = t682;

    // 0x141406d27: and r11d, r12d
    *(bytes<0>*)<sym> = t683;

    // 0x141406d2a: sub r10d, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x141406d2d: sub r10d, ebx
    *(bytes<0>*)<sym> = t685;

    // 0x141406d30: and r12d, r10d
    *(bytes<0>*)<sym> = t686;

    // 0x141406d47: cmp r11d, r15d
    *(bytes<0>*)<sym> = t687;

    // 0x141406d4e: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t688;

    // 0x141406d5f: cmp r12d, r11d
    *(bytes<0>*)<sym> = t689;

    // 0x141406d6d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t690;
    *(uint8_t*)0x7fff001fee46 = t691;
    *(uint8_t*)0x7fff001fee45 = t692;
    *(uint8_t*)0x7fff001fee44 = t693;
    *(uint8_t*)0x7fff001fee43 = t694;
    *(uint8_t*)0x7fff001fee42 = t695;
    *(uint8_t*)0x7fff001fee41 = t696;
    *(uint64_t*)0x7fff001fee40 = v7707;

    // 0x141406d71: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t697;
    *(uint8_t*)0x7fff001fee4e = t698;
    *(uint8_t*)0x7fff001fee4d = t699;
    *(uint8_t*)0x7fff001fee4c = t700;
    *(uint8_t*)0x7fff001fee4b = t701;
    *(uint8_t*)0x7fff001fee4a = t702;
    *(uint8_t*)0x7fff001fee49 = t703;
    *(uint64_t*)0x7fff001fee48 = v7094;

    // 0x141406d7a: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t704;
    *(uint8_t*)0x7fff001fee76 = t705;
    *(uint8_t*)0x7fff001fee75 = t706;
    *(uint8_t*)0x7fff001fee74 = t707;
    *(uint8_t*)0x7fff001fee73 = t708;
    *(uint8_t*)0x7fff001fee72 = t709;
    *(uint8_t*)0x7fff001fee71 = t710;
    *(uint64_t*)0x7fff001fee70 = v7731;

    // 0x141406d7f: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t711;
    *(uint8_t*)0x7fff001fef3e = t712;
    *(uint8_t*)0x7fff001fef3d = t713;
    *(uint8_t*)0x7fff001fef3c = t714;
    *(uint8_t*)0x7fff001fef3b = t715;
    *(uint8_t*)0x7fff001fef3a = t716;
    *(uint8_t*)0x7fff001fef39 = t717;
    *(uint64_t*)0x7fff001fef38 = v7234;

    // 0x141406d87: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t718;
    *(uint8_t*)0x7fff001fef46 = t719;
    *(uint8_t*)0x7fff001fef45 = t720;
    *(uint8_t*)0x7fff001fef44 = t721;
    *(uint8_t*)0x7fff001fef43 = t722;
    *(uint8_t*)0x7fff001fef42 = t723;
    *(uint8_t*)0x7fff001fef41 = t724;
    *(uint64_t*)0x7fff001fef40 = v7375;

    // 0x141406d93: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t725;
    *(uint8_t*)0x7fff001fef66 = t726;
    *(uint8_t*)0x7fff001fef65 = t727;
    *(uint8_t*)0x7fff001fef64 = t728;
    *(uint8_t*)0x7fff001fef63 = t729;
    *(uint8_t*)0x7fff001fef62 = t730;
    *(uint8_t*)0x7fff001fef61 = t731;
    *(uint64_t*)0x7fff001fef60 = v7766;

    // 0x141406d9f: or r8d, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x141406da2: neg r8d
    *(bytes<0>*)<sym> = t733;

    // 0x141406da5: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t734;

    // 0x141406dcd: movzx eax, dl
    *(bytes<0>*)<sym> = t735;
    *(bytes<0>*)<sym> = t736;

    // 0x141406e08: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t737;
    *(uint8_t*)0x7fff001fefb6 = t738;
    *(uint8_t*)0x7fff001fefb5 = t739;
    *(uint8_t*)0x7fff001fefb4 = t740;
    *(uint8_t*)0x7fff001fefb3 = t741;
    *(uint8_t*)0x7fff001fefb2 = t742;
    *(uint8_t*)0x7fff001fefb1 = t743;
    *(uint64_t*)0x7fff001fefb0 = v7941;

    // 0x141406e62: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8036;

    // 0x14043a2a9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x14043a2ae;

    // 0x14043a2b6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x14043a2ba;

    // 0x14008ec7c: push r14
    *(uint8_t*)0x7fff001feff7 = t744;
    *(uint8_t*)0x7fff001feff6 = t745;
    *(uint8_t*)0x7fff001feff5 = t746;
    *(uint8_t*)0x7fff001feff4 = t747;
    *(uint8_t*)0x7fff001feff3 = t748;
    *(uint8_t*)0x7fff001feff2 = t749;
    *(uint8_t*)0x7fff001feff1 = t750;
    *(uint64_t*)0x7fff001feff0 = v8215;

    // 0x14008ec7e: push rsi
    *(uint8_t*)0x7fff001fefef = t751;
    *(uint8_t*)0x7fff001fefee = t752;
    *(uint8_t*)0x7fff001fefed = t753;
    *(uint8_t*)0x7fff001fefec = t754;
    *(uint8_t*)0x7fff001fefeb = t755;
    *(uint8_t*)0x7fff001fefea = t756;
    *(uint8_t*)0x7fff001fefe9 = t757;
    *(uint64_t*)0x7fff001fefe8 = v8223;

    // 0x14008ec7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t758;
    *(uint8_t*)0x7fff001fefe6 = t759;
    *(uint8_t*)0x7fff001fefe5 = t760;
    *(uint8_t*)0x7fff001fefe4 = t761;
    *(uint8_t*)0x7fff001fefe3 = t762;
    *(uint8_t*)0x7fff001fefe2 = t763;
    *(uint8_t*)0x7fff001fefe1 = t764;
    *(uint64_t*)0x7fff001fefe0 = v8255;

    // 0x14008ec80: push rbx
    *(uint8_t*)0x7fff001fefdf = t765;
    *(uint8_t*)0x7fff001fefde = t766;
    *(uint8_t*)0x7fff001fefdd = t767;
    *(uint8_t*)0x7fff001fefdc = t768;
    *(uint8_t*)0x7fff001fefdb = t769;
    *(uint8_t*)0x7fff001fefda = t770;
    *(uint8_t*)0x7fff001fefd9 = t771;
    *(uint64_t*)0x7fff001fefd8 = v8253;

    // 0x14008ecc1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff097 = t772;
    *(uint8_t*)0x7fff001ff096 = t773;
    *(uint8_t*)0x7fff001ff095 = t774;
    *(uint8_t*)0x7fff001ff094 = t775;
    *(uint8_t*)0x7fff001ff093 = t776;
    *(uint8_t*)0x7fff001ff092 = t777;
    *(uint8_t*)0x7fff001ff091 = t778;
    *(uint64_t*)0x7fff001ff090 = v8339;

    // 0x14008ecfc: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xec;
    *(uint64_t*)0x7fff001fefa8 = 0x14008ecfe;

    // 0x1e357c8d9dd3817e: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t779;
    *(uint8_t*)0x1e357c8d9dd3817e = t779;

    // 0x1e357c8d9dd38180: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t780;
    *(uint8_t*)0x1e357c8d9dd3817e = t780;

    // 0x1e357c8d9dd38182: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t781;
    *(uint8_t*)0x1e357c8d9dd3817e = t781;

    // 0x1e357c8d9dd38184: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t782;
    *(uint8_t*)0x1e357c8d9dd3817e = t782;

    // 0x1e357c8d9dd38186: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t783;
    *(uint8_t*)0x1e357c8d9dd3817e = t783;

    // 0x1e357c8d9dd38188: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t784;
    *(uint8_t*)0x1e357c8d9dd3817e = t784;

    // 0x1e357c8d9dd3818a: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t785;
    *(uint8_t*)0x1e357c8d9dd3817e = t785;

    // 0x1e357c8d9dd3818c: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t786;
    *(uint8_t*)0x1e357c8d9dd3817e = t786;

    // 0x1e357c8d9dd3818e: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t787;
    *(uint8_t*)0x1e357c8d9dd3817e = t787;

    // 0x1e357c8d9dd38190: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t788;
    *(uint8_t*)0x1e357c8d9dd3817e = t788;

    // 0x1e357c8d9dd38192: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t789;
    *(uint8_t*)0x1e357c8d9dd3817e = t789;

    // 0x1e357c8d9dd38194: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t790;
    *(uint8_t*)0x1e357c8d9dd3817e = t790;

    // 0x1e357c8d9dd38196: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t791;
    *(uint8_t*)0x1e357c8d9dd3817e = t791;

    // 0x1e357c8d9dd38198: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t792;
    *(uint8_t*)0x1e357c8d9dd3817e = t792;

    // 0x1e357c8d9dd3819a: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t793;
    *(uint8_t*)0x1e357c8d9dd3817e = t793;

    // 0x1e357c8d9dd3819c: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t794;
    *(uint8_t*)0x1e357c8d9dd3817e = t794;

    // 0x1e357c8d9dd3819e: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t795;
    *(uint8_t*)0x1e357c8d9dd3817e = t795;

    // 0x1e357c8d9dd381a0: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t796;
    *(uint8_t*)0x1e357c8d9dd3817e = t796;

    // 0x1e357c8d9dd381a2: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t797;
    *(uint8_t*)0x1e357c8d9dd3817e = t797;

    // 0x1e357c8d9dd381a4: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t798;
    *(uint8_t*)0x1e357c8d9dd3817e = t798;

    // 0x1e357c8d9dd381a6: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t799;
    *(uint8_t*)0x1e357c8d9dd3817e = t799;

    // 0x1e357c8d9dd381a8: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t800;
    *(uint8_t*)0x1e357c8d9dd3817e = t800;

    // 0x1e357c8d9dd381aa: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t801;
    *(uint8_t*)0x1e357c8d9dd3817e = t801;

    // 0x1e357c8d9dd381ac: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t802;
    *(uint8_t*)0x1e357c8d9dd3817e = t802;

    // 0x1e357c8d9dd381ae: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t803;
    *(uint8_t*)0x1e357c8d9dd3817e = t803;

    // 0x1e357c8d9dd381b0: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t804;
    *(uint8_t*)0x1e357c8d9dd3817e = t804;

    // 0x1e357c8d9dd381b2: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t805;
    *(uint8_t*)0x1e357c8d9dd3817e = t805;

    // 0x1e357c8d9dd381b4: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t806;
    *(uint8_t*)0x1e357c8d9dd3817e = t806;

    // 0x1e357c8d9dd381b6: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t807;
    *(uint8_t*)0x1e357c8d9dd3817e = t807;

    // 0x1e357c8d9dd381b8: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t808;
    *(uint8_t*)0x1e357c8d9dd3817e = t808;

    // 0x1e357c8d9dd381ba: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t809;
    *(uint8_t*)0x1e357c8d9dd3817e = t809;

    // 0x1e357c8d9dd381bc: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t810;
    *(uint8_t*)0x1e357c8d9dd3817e = t810;

    // 0x1e357c8d9dd381be: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t811;
    *(uint8_t*)0x1e357c8d9dd3817e = t811;

    // 0x1e357c8d9dd381c0: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t812;
    *(uint8_t*)0x1e357c8d9dd3817e = t812;

    // 0x1e357c8d9dd381c2: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t813;
    *(uint8_t*)0x1e357c8d9dd3817e = t813;

    // 0x1e357c8d9dd381c4: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t814;
    *(uint8_t*)0x1e357c8d9dd3817e = t814;

    // 0x1e357c8d9dd381c6: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t815;
    *(uint8_t*)0x1e357c8d9dd3817e = t815;

    // 0x1e357c8d9dd381c8: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t816;
    *(uint8_t*)0x1e357c8d9dd3817e = t816;

    // 0x1e357c8d9dd381ca: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t817;
    *(uint8_t*)0x1e357c8d9dd3817e = t817;

    // 0x1e357c8d9dd381cc: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t818;
    *(uint8_t*)0x1e357c8d9dd3817e = t818;

    // 0x1e357c8d9dd381ce: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t819;
    *(uint8_t*)0x1e357c8d9dd3817e = t819;

    // 0x1e357c8d9dd381d0: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t820;
    *(uint8_t*)0x1e357c8d9dd3817e = t820;

    // 0x1e357c8d9dd381d2: add byte ptr [rax], al
    *(uint8_t*)0x1e357c8d9dd3817e = t821;
    *(uint8_t*)0x1e357c8d9dd3817e = t821;
```
