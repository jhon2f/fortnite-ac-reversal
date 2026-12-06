# Devirtualized pseudocode — chain driver_14041fc85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041fc85` |
| seed | `0x6554114a893663f5` |
| insns_emulated | `3796` |
| expected_insns | `1144` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x60000000183c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1050 |
| raw mem_writes | 6553 |
| stmts after lifting | 2505 |
| constant-only writes before fold | 1366 |
| constant-only writes after fold  | 1366 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 714 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x60000000183e
```

## CSE common sub-expressions

```
    t1 = (v3254 & v3252)
    t2 = (v3237 >> 0x15)
    t3 = (v3310 & v3252)
    t4 = (v3651 >> 0x2a)
    t5 = zext<?>(v3660)
    t6 = zext<?>(v3696)
    t7 = zext<?>(v3699)
    t8 = zext<?>(v3715)
    t9 = (v4238 ^ v4236)
   t10 = (v4242 * v4236)
   t11 = (v4253 >> 0x3c)
   t12 = (v4281 >> 0x30)
   t13 = zext<?>(v4292)
   t14 = (v4285 >> (zext<64>(extract<7:0>(v4255)) & 0x3f))
   t15 = (v4295 ^ v4249)
   t16 = (v4325 * v4236)
   t17 = (v4338 ^ v4336)
   t18 = (v4342 * v4336)
   t19 = (v4353 >> 0x3c)
   t20 = (v4362 >> 0x30)
   t21 = zext<?>(v4373)
   t22 = (v4366 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t23 = (v4376 ^ v4349)
   t24 = (v4383 * v4336)
   t25 = (v4398 ^ v4396)
   t26 = (v4400 * v4396)
   t27 = (v4411 >> 0x3c)
   t28 = (v4420 >> 0x30)
   t29 = zext<?>(v4431)
   t30 = (v4424 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t31 = (v4434 ^ v4407)
   t32 = (v4441 * v4396)
   t33 = (v4394 ^ v4332)
   t34 = (v4470 + v4452)
   t35 = (v4448 ^ v4332)
   t36 = concat(0x0, ((v4495 == 1) ? 0x1 : 0x0))
   t37 = (v4505 ^ v4503)
   t38 = (v4520 * v4503)
   t39 = (v4531 >> 0x3c)
   t40 = (v4540 >> 0x30)
   t41 = zext<?>(v4551)
   t42 = (v4544 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t43 = (v4554 ^ v4527)
   t44 = (v4561 * v4503)
   t45 = (v4568 ^ v4332)
   t46 = concat(0x0, ((v4594 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4598)
   t48 = (v4610 ^ v4608)
   t49 = (v4612 * v4608)
   t50 = (v4623 >> 0x3c)
   t51 = (v4632 >> 0x30)
   t52 = zext<?>(v4643)
   t53 = (v4636 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
   t54 = (v4646 ^ v4619)
   t55 = (v4653 * v4608)
   t56 = (v4660 ^ v4332)
   t57 = concat(extract<63:8>(v4671), (((v4594 == 1) ? 0x1 : 0x0) & ((v4495 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((v4688 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4842)
   t60 = zext<?>(v4845)
   t61 = (v4846 * v4472)
   t62 = (v5027 - v4853)
   t63 = (v5029 + 0xb3a44)
   t64 = (v5045 + v4853)
   t65 = (v5424 - v5416)
   t66 = (v5434 + v5426)
   t67 = (v5448 ^ v5444)
   t68 = (v5450 * v5444)
   t69 = (v5461 >> 0x3c)
   t70 = (v5487 >> 0x20)
   t71 = zext<?>(v5498)
   t72 = (v5491 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
   t73 = (v5501 ^ v5457)
   t74 = (v5520 * v5444)
   t75 = (v5533 ^ v5531)
   t76 = (v5537 * v5531)
   t77 = (v5548 >> 0x3c)
   t78 = (v5557 >> 0x20)
   t79 = zext<?>(v5568)
   t80 = (v5561 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t81 = (v5571 ^ v5544)
   t82 = (v5578 * v5531)
   t83 = (v5600 - v5512)
   t84 = (v5527 ^ v5585)
   t85 = concat(0x0, ((v5651 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5655)
   t87 = (v5669 ^ v5665)
   t88 = (v5671 * v5665)
   t89 = (v5682 >> 0x3c)
   t90 = (v5691 >> 0x20)
   t91 = zext<?>(v5702)
   t92 = (v5695 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
   t93 = (v5705 ^ v5678)
   t94 = (v5712 * v5665)
   t95 = zext<?>(v5723)
   t96 = (v5719 ^ v5585)
   t97 = concat(0x0, ((v5753 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5757)
   t99 = (v5769 ^ v5767)
  t100 = (v5773 * v5767)
  t101 = (v5784 >> 0x3c)
  t102 = (v5793 >> 0x20)
  t103 = zext<?>(v5804)
  t104 = (v5797 >> (zext<64>(extract<7:0>(v5786)) & 0x3f))
  t105 = (v5807 ^ v5780)
  t106 = (v5848 * v5767)
  t107 = (v5855 ^ v5585)
  t108 = concat(0x0, ((v5874 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5889)
  t110 = zext<?>(v5897)
  t111 = (v5918 ^ v5916)
  t112 = (v5920 * v5916)
  t113 = (v5931 >> 0x3c)
  t114 = (v5940 >> 0x20)
  t115 = zext<?>(v5951)
  t116 = (v5944 >> (zext<64>(extract<7:0>(v5933)) & 0x3f))
  t117 = (v5954 ^ v5927)
  t118 = (v5961 * v5916)
  t119 = (v5968 ^ v5585)
  t120 = (v5990 - v5512)
  t121 = (v5992 - v5627)
  t122 = (v6021 + v6013)
  t123 = (v6023 * v5898)
  t124 = (v6000 + v6152)
  t125 = (v6167 + v5512)
  t126 = (v6177 - v6169)
  t127 = (v6508 - v5512)
  t128 = (v6510 - v5627)
  t129 = (v6518 - v6152)
  t130 = (v6542 + v6534)
  t131 = (v6169 + v4690)
  t132 = (v6568 + v6560)
  t133 = (v6691 | v6693)
  t134 = (v6714 * v6695)
  t135 = (v6730 - v6722)
  t136 = (v6788 - v6790)
  t137 = (v6802 | v6689)
  t138 = (v6792 * v6834)
  t139 = (v6841 + v6790)
  t140 = (v6868 * v6834)
  t141 = (v6962 * v6702)
  t142 = (v6973 * v6969)
  t143 = (v6979 * v6969)
  t144 = (v6975 + v6702)
  t145 = (v6995 - v6702)
  t146 = (v7010 + v7002)
  t147 = (v7012 + v6981)
  t148 = zext<?>(v7046)
  t149 = zext<?>(v7054)
  t150 = zext<?>(v7080)
  t151 = (v7115 >> 0x1e)
  t152 = zext<?>(v7126)
  t153 = zext<?>(v7129)
  t154 = concat(0x0, (((~(v7146) & ~(v7150)) == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((~(v7163) & ~(v7167)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7171)
  t157 = zext<?>(v7182)
  t158 = zext<?>(v7190)
  t159 = zext<?>(v7199)
  t160 = zext<?>(v7208)
  t161 = (v7200 << 0x1e)
  t162 = (v7230 >> 0x3c)
  t163 = concat(0x0, extract<7:0>(v7232))
  t164 = concat(extract<63:8>(v7117), (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7265)
  t166 = concat(extract<63:8>(v7266), ((v7279 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, ((((~(v7146) & ~(v7150)) == 1) ? 0x1 : 0x0) & ((v7279 == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, (((((~(v7146) & ~(v7150)) == 1) ? 0x1 : 0x0) & ((v7279 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0)))
  t169 = concat(extract<63:8>(v7183), (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7372)
  t171 = zext<?>(v7381)
  t172 = concat(extract<63:8>(v7032), ((v7395 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (extract<7:0>(v7232) + (((((~(v7146) & ~(v7150)) == 1) ? 0x1 : 0x0) & ((v7279 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0))))
  t174 = concat(0x0, ((((~(v7163) & ~(v7167)) == 1) ? 0x1 : 0x0) & ((v7395 == 1) ? 0x1 : 0x0)))
  t175 = concat(0x0, (((((~(v7163) & ~(v7167)) == 1) ? 0x1 : 0x0) & ((v7395 == 1) ? 0x1 : 0x0)) | (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, ((((((~(v7163) & ~(v7167)) == 1) ? 0x1 : 0x0) & ((v7395 == 1) ? 0x1 : 0x0)) | (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7232)))
  t177 = concat(0x0, ((extract<7:0>(v7232) + (((((~(v7146) & ~(v7150)) == 1) ? 0x1 : 0x0) & ((v7279 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0))) - ((((((~(v7163) & ~(v7167)) == 1) ? 0x1 : 0x0) & ((v7395 == 1) ? 0x1 : 0x0)) | (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7232))))
  t178 = (v7445 & v7223)
  t179 = zext<?>(v7455)
  t180 = (v7456 << 0x3c)
  t181 = (v7447 | v7458)
  t182 = (v7472 - v7465)
  t183 = (v7474 * v6834)
  t184 = (v7482 + v7465)
  t185 = (v7622 * v7624)
  t186 = (v7614 - v7626)
  t187 = (v7649 + v7641)
  t188 = (v7695 * v7676)
  t189 = (v7703 + v7687)
  t190 = (v7676 | v7608)
  t191 = (v7740 * v7733)
  t192 = (v7746 + v7742)
  t193 = (v7748 * v4755)
  t194 = (v7771 - v7465)
  t195 = (v7773 * v6834)
  t196 = (v7781 + v7465)
  t197 = (v7808 * v6834)
  t198 = (v7843 + v4452)
  t199 = zext<?>(v7859)
  t200 = concat(extract<63:8>(v7860), (((v4688 == 1) ? 0x1 : 0x0) & ((v4495 == 1) ? 0x1 : 0x0)))
  t201 = zext<?>(v7870)
  t202 = zext<?>(v7873)
  t203 = zext<?>(v7876)
  t204 = zext<?>(v7943)
  t205 = zext<?>(v7946)
  t206 = zext<?>(v7954)
  t207 = zext<?>(v7957)
  t208 = zext<?>(v7965)
  t209 = (v7982 + v5972)
  t210 = zext<?>(v8071)
  t211 = zext<?>(v8074)
  t212 = zext<?>(v8083)
  t213 = zext<?>(v8088)
  t214 = zext<?>(v8099)
  t215 = zext<?>(v8112)
  t216 = zext<?>(v8115)
  t217 = zext<?>(v8131)
  t218 = zext<?>(v8166)
  t219 = zext<?>(v8171)
  t220 = zext<?>(v8180)
  t221 = zext<?>(v8189)
  t222 = (v7851 >> 0x20)
  t223 = zext<?>(v8233)
  t224 = zext<?>(v8242)
  t225 = zext<?>(v8247)
  t226 = zext<?>(v8263)
  t227 = (v7990 >> 0x20)
  t228 = zext<?>(v8283)
  t229 = zext<?>(v8300)
  t230 = zext<?>(v8327)
  t231 = zext<?>(v8352)
  t232 = zext<?>(v8361)
  t233 = (v8470 + v7626)
  t234 = (v8494 + v8486)
  t235 = (v8496 + v6623)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2403)
  t300 = extract<55:48>(v2403)
  t301 = extract<47:40>(v2403)
  t302 = extract<39:32>(v2403)
  t303 = extract<31:24>(v2403)
  t304 = extract<23:16>(v2403)
  t305 = extract<15:8>(v2403)
  t306 = extract<63:56>(v2059)
  t307 = extract<55:48>(v2059)
  t308 = extract<47:40>(v2059)
  t309 = extract<39:32>(v2059)
  t310 = extract<31:24>(v2059)
  t311 = extract<23:16>(v2059)
  t312 = extract<15:8>(v2059)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v3237)
  t321 = extract<55:48>(v3237)
  t322 = extract<47:40>(v3237)
  t323 = extract<39:32>(v3237)
  t324 = extract<31:24>(v3237)
  t325 = extract<23:16>(v3237)
  t326 = extract<15:8>(v3237)
  t327 = (0x1fffff & extract<31:0>(v3653))
  t328 = extract<31:0>(v3653)
  t329 = (v3696 >> 0x15)
  t330 = extract<31:0>(v3317)
  t331 = extract<31:0>(v4255)
  t332 = extract<31:0>(v4355)
  t333 = extract<31:0>(v4413)
  t334 = extract<63:56>(v4452)
  t335 = extract<55:48>(v4452)
  t336 = extract<47:40>(v4452)
  t337 = extract<39:32>(v4452)
  t338 = extract<31:24>(v4452)
  t339 = extract<23:16>(v4452)
  t340 = extract<15:8>(v4452)
  t341 = (v4480 - v4487)
  t342 = ((v4495 == 1) ? 0x1 : 0x0)
  t343 = extract<63:56>(v4340)
  t344 = extract<55:48>(v4340)
  t345 = extract<47:40>(v4340)
  t346 = extract<39:32>(v4340)
  t347 = extract<31:24>(v4340)
  t348 = extract<23:16>(v4340)
  t349 = extract<15:8>(v4340)
  t350 = extract<31:0>(v4533)
  t351 = (v4572 - v4579)
  t352 = extract<31:0>(v4596)
  t353 = extract<31:0>(v4625)
  t354 = (v4664 - v4680)
  t355 = extract<63:56>(v4703)
  t356 = extract<55:48>(v4703)
  t357 = extract<47:40>(v4703)
  t358 = extract<39:32>(v4703)
  t359 = extract<31:24>(v4703)
  t360 = extract<23:16>(v4703)
  t361 = extract<15:8>(v4703)
  t362 = extract<63:56>(v4716)
  t363 = extract<55:48>(v4716)
  t364 = extract<47:40>(v4716)
  t365 = extract<39:32>(v4716)
  t366 = extract<31:24>(v4716)
  t367 = extract<23:16>(v4716)
  t368 = extract<15:8>(v4716)
  t369 = extract<63:56>(v4729)
  t370 = extract<55:48>(v4729)
  t371 = extract<47:40>(v4729)
  t372 = extract<39:32>(v4729)
  t373 = extract<31:24>(v4729)
  t374 = extract<23:16>(v4729)
  t375 = extract<15:8>(v4729)
  t376 = extract<63:56>(v4742)
  t377 = extract<55:48>(v4742)
  t378 = extract<47:40>(v4742)
  t379 = extract<39:32>(v4742)
  t380 = extract<31:24>(v4742)
  t381 = extract<23:16>(v4742)
  t382 = extract<15:8>(v4742)
  t383 = extract<63:56>(v4755)
  t384 = extract<55:48>(v4755)
  t385 = extract<47:40>(v4755)
  t386 = extract<39:32>(v4755)
  t387 = extract<31:24>(v4755)
  t388 = extract<23:16>(v4755)
  t389 = extract<15:8>(v4755)
  t390 = extract<63:56>(v4768)
  t391 = extract<55:48>(v4768)
  t392 = extract<47:40>(v4768)
  t393 = extract<39:32>(v4768)
  t394 = extract<31:24>(v4768)
  t395 = extract<23:16>(v4768)
  t396 = extract<15:8>(v4768)
  t397 = extract<63:56>(v4781)
  t398 = extract<55:48>(v4781)
  t399 = extract<47:40>(v4781)
  t400 = extract<39:32>(v4781)
  t401 = extract<31:24>(v4781)
  t402 = extract<23:16>(v4781)
  t403 = extract<15:8>(v4781)
  t404 = extract<63:56>(v4794)
  t405 = extract<55:48>(v4794)
  t406 = extract<47:40>(v4794)
  t407 = extract<39:32>(v4794)
  t408 = extract<31:24>(v4794)
  t409 = extract<23:16>(v4794)
  t410 = extract<15:8>(v4794)
  t411 = ((v4688 == 1) ? 0x1 : 0x0)
  t412 = extract<31:0>(v4832)
  t413 = (((v4594 == 1) ? 0x1 : 0x0) & ((v4495 == 1) ? 0x1 : 0x0))
  t414 = zext<?>(v4841)
  t415 = (v4842 & extract<31:0>(v4832))
  t416 = extract<31:0>(v5463)
  t417 = extract<31:0>(v5550)
  t418 = (v5629 - v5636)
  t419 = extract<31:0>(v5653)
  t420 = extract<31:0>(v5684)
  t421 = (v5655 & 0x1)
  t422 = (v5731 - v5738)
  t423 = extract<31:0>(v5755)
  t424 = ((v5753 == 1) ? 0x1 : 0x0)
  t425 = extract<31:0>(v5786)
  t426 = (v5859 - v5866)
  t427 = ((v5874 == 1) ? 0x1 : 0x0)
  t428 = extract<31:0>(v5878)
  t429 = (v5757 & extract<31:0>(v5878))
  t430 = (v5889 & v5723)
  t431 = extract<63:56>(v5898)
  t432 = extract<55:48>(v5898)
  t433 = extract<47:40>(v5898)
  t434 = extract<39:32>(v5898)
  t435 = extract<31:24>(v5897)
  t436 = extract<23:16>(v5897)
  t437 = extract<15:8>(v5897)
  t438 = extract<31:0>(v5933)
  t439 = extract<63:56>(v5972)
  t440 = extract<55:48>(v5972)
  t441 = extract<47:40>(v5972)
  t442 = extract<39:32>(v5972)
  t443 = extract<31:24>(v5972)
  t444 = extract<23:16>(v5972)
  t445 = extract<15:8>(v5972)
  t446 = extract<63:56>(v5627)
  t447 = extract<55:48>(v5627)
  t448 = extract<47:40>(v5627)
  t449 = extract<39:32>(v5627)
  t450 = extract<31:24>(v5627)
  t451 = extract<23:16>(v5627)
  t452 = extract<15:8>(v5627)
  t453 = extract<63:56>(v6623)
  t454 = extract<55:48>(v6623)
  t455 = extract<47:40>(v6623)
  t456 = extract<39:32>(v6623)
  t457 = extract<31:24>(v6623)
  t458 = extract<23:16>(v6623)
  t459 = extract<15:8>(v6623)
  t460 = extract<63:56>(v6769)
  t461 = extract<55:48>(v6769)
  t462 = extract<47:40>(v6769)
  t463 = extract<39:32>(v6769)
  t464 = extract<31:24>(v6769)
  t465 = extract<23:16>(v6769)
  t466 = extract<15:8>(v6769)
  t467 = extract<63:56>(v6845)
  t468 = extract<55:48>(v6845)
  t469 = extract<47:40>(v6845)
  t470 = extract<39:32>(v6845)
  t471 = extract<31:24>(v6845)
  t472 = extract<23:16>(v6845)
  t473 = extract<15:8>(v6845)
  t474 = extract<63:56>(v6880)
  t475 = extract<55:48>(v6880)
  t476 = extract<47:40>(v6880)
  t477 = extract<39:32>(v6880)
  t478 = extract<31:24>(v6880)
  t479 = extract<23:16>(v6880)
  t480 = extract<15:8>(v6880)
  t481 = extract<31:0>(v7044)
  t482 = (v7054 & 0x3fffffff)
  t483 = extract<31:0>(v7119)
  t484 = -(v7080)
  t485 = (v7126 + extract<31:0>(v7152))
  t486 = (v7171 & 0x3fffffff)
  t487 = (v7171 - v7129)
  t488 = (v7190 - extract<31:0>(v7169))
  t489 = (0x3fffffff & v7199)
  t490 = -(v7182)
  t491 = (extract<31:0>(v7119) + extract<31:0>(v7152))
  t492 = (v7265 & 0x3fffffff)
  t493 = (v7208 - v7182)
  t494 = extract<63:56>(v7307)
  t495 = extract<55:48>(v7307)
  t496 = extract<47:40>(v7307)
  t497 = extract<39:32>(v7307)
  t498 = extract<31:24>(v7307)
  t499 = extract<23:16>(v7307)
  t500 = extract<15:8>(v7307)
  t501 = extract<63:56>(v7320)
  t502 = extract<55:48>(v7320)
  t503 = extract<47:40>(v7320)
  t504 = extract<39:32>(v7320)
  t505 = extract<31:24>(v7320)
  t506 = extract<23:16>(v7320)
  t507 = extract<15:8>(v7320)
  t508 = extract<63:56>(v7333)
  t509 = extract<55:48>(v7333)
  t510 = extract<47:40>(v7333)
  t511 = extract<39:32>(v7333)
  t512 = extract<31:24>(v7333)
  t513 = extract<23:16>(v7333)
  t514 = extract<15:8>(v7333)
  t515 = extract<63:56>(v7346)
  t516 = extract<55:48>(v7346)
  t517 = extract<47:40>(v7346)
  t518 = extract<39:32>(v7346)
  t519 = extract<31:24>(v7346)
  t520 = extract<23:16>(v7346)
  t521 = extract<15:8>(v7346)
  t522 = extract<63:56>(v7032)
  t523 = extract<55:48>(v7032)
  t524 = extract<47:40>(v7032)
  t525 = extract<39:32>(v7032)
  t526 = extract<31:24>(v7032)
  t527 = extract<23:16>(v7032)
  t528 = extract<15:8>(v7032)
  t529 = (v7129 + extract<31:0>(v7169))
  t530 = -(v7372)
  t531 = (v7381 & 0x3fffffff)
  t532 = ((extract<7:0>(v7232) + (((((~(v7146) & ~(v7150)) == 1) ? 0x1 : 0x0) & ((v7279 == 1) ? 0x1 : 0x0)) | (((~(v7257) & ~(v7261)) == 1) ? 0x1 : 0x0))) - ((((((~(v7163) & ~(v7167)) == 1) ? 0x1 : 0x0) & ((v7395 == 1) ? 0x1 : 0x0)) | (((~(v7299) & ~(v7303)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7232)))
  t533 = zext<?>(v7454)
  t534 = extract<63:56>(v7486)
  t535 = extract<55:48>(v7486)
  t536 = extract<47:40>(v7486)
  t537 = extract<39:32>(v7486)
  t538 = extract<31:24>(v7486)
  t539 = extract<23:16>(v7486)
  t540 = extract<15:8>(v7486)
  t541 = extract<63:56>(v7626)
  t542 = extract<55:48>(v7626)
  t543 = extract<47:40>(v7626)
  t544 = extract<39:32>(v7626)
  t545 = extract<31:24>(v7626)
  t546 = extract<23:16>(v7626)
  t547 = extract<15:8>(v7626)
  t548 = extract<63:56>(v7707)
  t549 = extract<55:48>(v7707)
  t550 = extract<47:40>(v7707)
  t551 = extract<39:32>(v7707)
  t552 = extract<31:24>(v7707)
  t553 = extract<23:16>(v7707)
  t554 = extract<15:8>(v7707)
  t555 = extract<63:56>(v7756)
  t556 = extract<55:48>(v7756)
  t557 = extract<47:40>(v7756)
  t558 = extract<39:32>(v7756)
  t559 = extract<31:24>(v7756)
  t560 = extract<23:16>(v7756)
  t561 = extract<15:8>(v7756)
  t562 = extract<63:56>(v7785)
  t563 = extract<55:48>(v7785)
  t564 = extract<47:40>(v7785)
  t565 = extract<39:32>(v7785)
  t566 = extract<31:24>(v7785)
  t567 = extract<23:16>(v7785)
  t568 = extract<15:8>(v7785)
  t569 = extract<63:56>(v7820)
  t570 = extract<55:48>(v7820)
  t571 = extract<47:40>(v7820)
  t572 = extract<39:32>(v7820)
  t573 = extract<31:24>(v7820)
  t574 = extract<23:16>(v7820)
  t575 = extract<15:8>(v7820)
  t576 = (((v4688 == 1) ? 0x1 : 0x0) & ((v4495 == 1) ? 0x1 : 0x0))
  t577 = zext<?>(v7869)
  t578 = (v7873 & v7870)
  t579 = extract<31:24>(v7876)
  t580 = extract<23:16>(v7876)
  t581 = extract<15:8>(v7876)
  t582 = (v7943 & 0x1)
  t583 = (v7954 & extract<31:0>(v5755))
  t584 = (v7957 & v7946)
  t585 = extract<31:24>(v7965)
  t586 = extract<23:16>(v7965)
  t587 = extract<15:8>(v7965)
  t588 = extract<31:0>(v7851)
  t589 = (v8071 - 0x48741c93)
  t590 = (v8074 * v7876)
  t591 = (v8083 + 0x48741c93)
  t592 = (0x247f2221 - v8088)
  t593 = extract<31:0>(v7990)
  t594 = (v8112 - v8088)
  t595 = (0x92660390 - v8088)
  t596 = (v8115 * v7965)
  t597 = (v8088 + v8166)
  t598 = (v8131 - v8166)
  t599 = (v8180 + 0x1d76122c)
  t600 = extract<31:24>(v8171)
  t601 = extract<23:16>(v8171)
  t602 = extract<15:8>(v8171)
  t603 = extract<7:0>(v8171)
  t604 = (extract<31:0>(v8226) - 0x3a875f53)
  t605 = (v8233 * v7876)
  t606 = (v8242 + 0x3a875f53)
  t607 = (0xca1838f6 - v8247)
  t608 = (extract<31:0>(v8276) - v8247)
  t609 = (v8283 * v7965)
  t610 = (0x700e217c - v8247)
  t611 = (v8247 + v8300)
  t612 = (v8327 - v8300)
  t613 = extract<31:24>(v8352)
  t614 = extract<23:16>(v8352)
  t615 = extract<15:8>(v8352)
  t616 = (vip_ctx_200 + extract<7:0>(v8570))
  t617 = ((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t618 = (((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t619 = ((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t620 = (((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t621 = ((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t622 = (((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t623 = ((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t624 = (((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t625 = ((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t626 = (((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t627 = ((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t628 = (((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t629 = ((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t630 = (((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t631 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t632 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t633 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t634 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t635 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t636 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t637 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t638 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t639 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t640 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t641 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t642 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t643 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t644 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t645 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t646 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t647 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t648 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t649 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t650 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t651 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t652 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t653 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t654 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t655 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t656 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
  t657 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570)) + extract<7:0>(v8570))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415f64f9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142654da8: mov rbp, rsp
    rbp = v2777;

    // 0x142654db2: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142654dba: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142654dc2: mov r10, qword ptr [r12 + 0x19c]
    r10 = v2738;

    // 0x142654de1: mov rdx, rcx
    rdx = v2822;

    // 0x142654e2d: mov r11, r9
    r11 = v2894;

    // 0x142654e52: mov rdx, r9
    rdx = v2926;

    // 0x142654e55: or rdx, r8
    rdx = v2875;

    // 0x142654e58: mov r9, r8
    r9 = v2875;

    // 0x142654e62: imul rbx, rdx
    rbx = v2836;

    // 0x142654e7d: mov r8, rdi
    r8 = v2801;

    // 0x142654e8a: mov rsi, rcx
    rsi = v3014;

    // 0x142654e9d: imul rdi, rdx
    rdi = v3034;

    // 0x142654ec8: imul rsi, rdx
    rsi = v3092;

    // 0x142654ef3: imul rdx, r11
    rdx = v3150;

    // 0x142654f1b: imul rsi, r9
    rsi = v3200;

    // 0x142654f31: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x142654f48: mov r13, r10
    r13 = v3237;

    // 0x142654f4f: and r13, rax
    r13 = t1;

    // 0x142654f52: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142654f5e: mov r15, r9
    r15 = v3274;

    // 0x142654f6b: shr r10, 0x15
    r10 = t2;

    // 0x142654f6f: and r10, rax
    r10 = t3;

    // 0x142654f72: mov rax, r13
    rax = v3267;

    // 0x142654f79: mov rcx, rax
    rcx = v3326;

    // 0x142654f80: mov r14, r13
    r14 = v3267;

    // 0x142654f87: mov rdx, r14
    rdx = v3345;

    // 0x142654f8e: mov r8, r10
    r8 = v3317;

    // 0x142654f95: mov rax, r8
    rax = v3360;

    // 0x142654f9c: add rax, rcx
    rax = v3330;

    // 0x142654f9f: mov rcx, rax
    rcx = v3373;

    // 0x142654fa2: add rax, rdx
    rax = v3351;

    // 0x142655012: mov r12, r11
    r12 = v3418;

    // 0x142655030: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3274;

    // 0x142655034: mov rax, rdx
    rax = v3623;

    // 0x142655048: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3237;

    // 0x14265504c: mov rbx, rsi
    rbx = v3649;

    // 0x14265504f: shr rbx, 0x2a
    rbx = t4;

    // 0x142655053: and ecx, ebx
    rcx = t5;

    // 0x142655065: mov ecx, ebx
    rcx = t6;

    // 0x142655067: shr ecx, 0x15
    rcx = t7;

    // 0x142655071: mov esi, r10d
    rsi = t8;

    // 0x14265507c: mov r10, rdi
    r10 = v3411;

    // 0x14265508d: mov r9, qword ptr [rbp - 0x20]
    r9 = v3393;

    // 0x1426550c9: mov rax, r11
    rax = v3418;

    // 0x1426550e7: mov r14, qword ptr [rbp - 0x38]
    r14 = v3529;

    // 0x1426550ee: mov rsi, r11
    rsi = v3418;

    // 0x142655179: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3495;

    // 0x142655184: mov rax, rcx
    rax = v4172;

    // 0x1426551a4: mov r11, rax
    r11 = v4222;

    // 0x1426551a7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1426551ae: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1426551bd: mov r9, rax
    r9 = v4234;

    // 0x1426551c0: mov r10, rax
    r10 = v4234;

    // 0x1426551c3: xor r9, r8
    r9 = t9;

    // 0x1426551c6: imul r9, r8
    r9 = t10;

    // 0x1426551ca: mov rdx, r9
    rdx = v4249;

    // 0x1426551cd: shr rdx, 0x3c
    rdx = t11;

    // 0x1426551d1: mov r15, qword ptr [rbp - 0x78]
    r15 = v2803;

    // 0x1426551dc: mov rsi, r9
    rsi = v4249;

    // 0x1426551e1: shr rsi, cl
    rsi = t12;

    // 0x1426551e4: mov ecx, edx
    rcx = t13;

    // 0x1426551e6: shr rsi, cl
    rsi = t14;

    // 0x1426551e9: imul rdi, qword ptr [rbp - 0x90]
    rdi = v4212;

    // 0x1426551f8: xor rsi, r9
    rsi = t15;

    // 0x1426551fb: imul rsi, r8
    rsi = t16;

    // 0x142655209: mov r8, r10
    r8 = v4240;

    // 0x14265520c: mov r11, r10
    r11 = v4240;

    // 0x14265520f: xor r8, rdi
    r8 = t17;

    // 0x142655212: imul r8, rdi
    r8 = t18;

    // 0x142655216: mov rdx, r8
    rdx = v4349;

    // 0x142655219: shr rdx, 0x3c
    rdx = t19;

    // 0x14265521d: mov r9, r8
    r9 = v4349;

    // 0x142655222: shr r9, cl
    r9 = t20;

    // 0x142655225: mov ecx, edx
    rcx = t21;

    // 0x142655227: shr r9, cl
    r9 = t22;

    // 0x14265522a: xor r9, r8
    r9 = t23;

    // 0x14265522d: imul r9, rdi
    r9 = t24;

    // 0x142655231: mov r10, r9
    r10 = v4390;

    // 0x14265523e: mov r8, r11
    r8 = v4340;

    // 0x142655241: xor r8, rdi
    r8 = t25;

    // 0x142655244: imul r8, rdi
    r8 = t26;

    // 0x142655248: mov rdx, r8
    rdx = v4407;

    // 0x14265524b: shr rdx, 0x3c
    rdx = t27;

    // 0x14265524f: mov r9, r8
    r9 = v4407;

    // 0x142655254: shr r9, cl
    r9 = t28;

    // 0x142655257: mov ecx, edx
    rcx = t29;

    // 0x142655259: shr r9, cl
    r9 = t30;

    // 0x14265525c: xor r9, r8
    r9 = t31;

    // 0x14265525f: imul r9, rdi
    r9 = t32;

    // 0x142655263: xor r10, rsi
    r10 = t33;

    // 0x142655277: add rdi, r10
    rdi = t34;

    // 0x14265527a: xor r9, rsi
    r9 = t35;

    // 0x14265528a: sete bl
    rbx = t36;

    // 0x14265529a: mov r9, r11
    r9 = v4340;

    // 0x14265529d: mov r14, r11
    r14 = v4340;

    // 0x1426552a4: xor r9, r8
    r9 = t37;

    // 0x1426552a7: imul r9, r8
    r9 = t38;

    // 0x1426552ab: mov rdx, r9
    rdx = v4527;

    // 0x1426552ae: shr rdx, 0x3c
    rdx = t39;

    // 0x1426552b2: mov r10, r9
    r10 = v4527;

    // 0x1426552b7: shr r10, cl
    r10 = t40;

    // 0x1426552ba: mov ecx, edx
    rcx = t41;

    // 0x1426552bc: shr r10, cl
    r10 = t42;

    // 0x1426552bf: xor r10, r9
    r10 = t43;

    // 0x1426552c2: imul r10, r8
    r10 = t44;

    // 0x1426552c6: xor r10, rsi
    r10 = t45;

    // 0x1426552d8: sete dl
    rdx = t46;

    // 0x1426552db: mov r11d, edx
    r11 = t47;

    // 0x1426552eb: mov r9, r14
    r9 = v4507;

    // 0x1426552ee: xor r9, r8
    r9 = t48;

    // 0x1426552f1: imul r9, r8
    r9 = t49;

    // 0x1426552f5: mov rdx, r9
    rdx = v4619;

    // 0x1426552f8: shr rdx, 0x3c
    rdx = t50;

    // 0x1426552fc: mov r10, r9
    r10 = v4619;

    // 0x142655301: shr r10, cl
    r10 = t51;

    // 0x142655304: mov ecx, edx
    rcx = t52;

    // 0x142655306: shr r10, cl
    r10 = t53;

    // 0x142655309: xor r10, r9
    r10 = t54;

    // 0x14265530c: imul r10, r8
    r10 = t55;

    // 0x142655310: xor r10, rsi
    r10 = t56;

    // 0x142655313: mov eax, r11d
    rax = t47;

    // 0x142655316: and al, bl
    rax = t57;

    // 0x142655325: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14265532d: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142655336: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14265533f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14265534e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14265535d: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14265536c: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14265537b: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142655387: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1426553a0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2965;

    // 0x1426553b9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3054;

    // 0x1426553c6: sete cl
    rcx = t58;

    // 0x1426553cf: movzx esi, al
    rsi = t59;

    // 0x1426553d2: and esi, ecx
    rsi = t60;

    // 0x1426553d4: imul rsi, rdi
    rsi = t61;

    // 0x1426553e2: mov r8, rdx
    r8 = v4828;

    // 0x1426553e5: mov r11, rdx
    r11 = v4828;

    // 0x1426553e8: xor r8, rdi
    r8 = v4857;

    // 0x1426553ef: mov rdx, r8
    rdx = v4870;

    // 0x1426553fd: mov r9, r8
    r9 = v4870;

    // 0x142655417: mov rbx, r11
    rbx = v4861;

    // 0x14265541a: mov r13, r11
    r13 = v4861;

    // 0x14265541d: xor rbx, r10
    rbx = v4927;

    // 0x142655424: mov rdx, rbx
    rdx = v4940;

    // 0x14265542b: mov r8, rbx
    r8 = v4940;

    // 0x142655443: mov rcx, r15
    rcx = v4262;

    // 0x142655450: mov r12, r15
    r12 = v4262;

    // 0x142655453: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2894;

    // 0x14265546e: sub rdi, rsi
    rdi = t62;

    // 0x142655471: add rdi, 0xb3a44
    rdi = t63;

    // 0x142655478: imul rdi, rdx
    rdi = v5037;

    // 0x1426554a8: mov r10, r13
    r10 = v4931;

    // 0x1426554ab: xor r10, r9
    r10 = v5094;

    // 0x1426554b2: mov rdx, r10
    rdx = v5105;

    // 0x1426554b9: mov rbx, r10
    rbx = v5105;

    // 0x142655502: mov rbx, r13
    rbx = v4931;

    // 0x14265550c: xor rbx, r10
    rbx = v5203;

    // 0x142655513: mov rdx, rbx
    rdx = v5225;

    // 0x14265551a: mov r15, rbx
    r15 = v5225;

    // 0x14265555d: mov rbx, r13
    rbx = v4931;

    // 0x142655560: xor rbx, r10
    rbx = v5314;

    // 0x142655567: mov rdx, rbx
    rdx = v5325;

    // 0x14265556e: mov r13, rbx
    r13 = v5325;

    // 0x142655584: mov r11, rax
    r11 = v5367;

    // 0x14265559f: add rdi, rsi
    rdi = t64;

    // 0x1426555a2: mov rax, r13
    rax = v5398;

    // 0x1426555a5: sub rax, rdi
    rax = t65;

    // 0x1426555b2: add r14, rax
    r14 = t66;

    // 0x1426555bf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4729;

    // 0x1426555c6: mov r10, rsi
    r10 = v5446;

    // 0x1426555c9: xor r10, r9
    r10 = t67;

    // 0x1426555cc: imul r10, r9
    r10 = t68;

    // 0x1426555d0: mov rdx, r10
    rdx = v5457;

    // 0x1426555d3: shr rdx, 0x3c
    rdx = t69;

    // 0x1426555de: mov r8, r10
    r8 = v5457;

    // 0x1426555e3: shr r8, cl
    r8 = t70;

    // 0x1426555e6: mov ecx, edx
    rcx = t71;

    // 0x1426555e8: shr r8, cl
    r8 = t72;

    // 0x1426555ef: add r14, rdi
    r14 = v5416;

    // 0x1426555f2: xor r8, r10
    r8 = t73;

    // 0x1426555f5: imul r8, r9
    r8 = t74;

    // 0x142655603: mov r10, rsi
    r10 = v5446;

    // 0x142655606: mov r15, rsi
    r15 = v5446;

    // 0x142655609: xor r10, r9
    r10 = t75;

    // 0x14265560c: imul r10, r9
    r10 = t76;

    // 0x142655610: mov rdx, r10
    rdx = v5544;

    // 0x142655613: shr rdx, 0x3c
    rdx = t77;

    // 0x142655617: mov rdi, r10
    rdi = v5544;

    // 0x14265561c: shr rdi, cl
    rdi = t78;

    // 0x14265561f: mov ecx, edx
    rcx = t79;

    // 0x142655621: shr rdi, cl
    rdi = t80;

    // 0x142655624: xor rdi, r10
    rdi = t81;

    // 0x142655627: imul rdi, r9
    rdi = t82;

    // 0x14265562b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2875;

    // 0x142655641: sub rdx, r14
    rdx = t83;

    // 0x14265564e: imul rdx, rcx
    rdx = v5602;

    // 0x142655652: mov r13, rdx
    r13 = v5623;

    // 0x142655655: xor r8, rdi
    r8 = t84;

    // 0x142655667: sete dl
    rdx = t85;

    // 0x14265566a: mov ebx, edx
    rbx = t86;

    // 0x142655679: mov r10, r15
    r10 = v5535;

    // 0x14265567c: mov r9, r15
    r9 = v5535;

    // 0x14265567f: xor r9, r8
    r9 = t87;

    // 0x142655682: imul r9, r8
    r9 = t88;

    // 0x142655686: mov rdx, r9
    rdx = v5678;

    // 0x142655689: shr rdx, 0x3c
    rdx = t89;

    // 0x14265568d: mov r15, r9
    r15 = v5678;

    // 0x142655692: shr r15, cl
    r15 = t90;

    // 0x142655695: mov ecx, edx
    rcx = t91;

    // 0x142655697: shr r15, cl
    r15 = t92;

    // 0x14265569a: xor r15, r9
    r15 = t93;

    // 0x14265569d: imul r15, r8
    r15 = t94;

    // 0x1426556a1: and ebx, esi
    rbx = t95;

    // 0x1426556a3: xor r15, rdi
    r15 = t96;

    // 0x1426556b5: sete dl
    rdx = t97;

    // 0x1426556b8: mov esi, edx
    rsi = t98;

    // 0x1426556ca: mov r9, r10
    r9 = v5667;

    // 0x1426556cd: mov r11, r10
    r11 = v5667;

    // 0x1426556d0: xor r9, r8
    r9 = t99;

    // 0x1426556d3: imul r9, r8
    r9 = t100;

    // 0x1426556d7: mov rdx, r9
    rdx = v5780;

    // 0x1426556da: shr rdx, 0x3c
    rdx = t101;

    // 0x1426556de: mov r15, r9
    r15 = v5780;

    // 0x1426556e3: shr r15, cl
    r15 = t102;

    // 0x1426556e6: mov ecx, edx
    rcx = t103;

    // 0x1426556e8: shr r15, cl
    r15 = t104;

    // 0x1426556f5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3112;

    // 0x142655704: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3451;

    // 0x142655708: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3478;

    // 0x14265570c: mov r10, qword ptr [rbp - 0x20]
    r10 = v4306;

    // 0x142655714: xor r15, r9
    r15 = t105;

    // 0x142655717: imul r15, r8
    r15 = t106;

    // 0x14265571b: xor r15, rdi
    r15 = t107;

    // 0x142655730: sete cl
    rcx = t108;

    // 0x142655739: mov edx, esi
    rdx = t98;

    // 0x14265573b: and edx, ecx
    rdx = t109;

    // 0x14265573d: and edx, ebx
    rdx = t110;

    // 0x14265574d: mov r9, r11
    r9 = v5771;

    // 0x142655750: xor r9, r8
    r9 = t111;

    // 0x142655753: imul r9, r8
    r9 = t112;

    // 0x142655757: mov rdx, r9
    rdx = v5927;

    // 0x14265575a: shr rdx, 0x3c
    rdx = t113;

    // 0x14265575e: mov rsi, r9
    rsi = v5927;

    // 0x142655763: shr rsi, cl
    rsi = t114;

    // 0x142655766: mov ecx, edx
    rcx = t115;

    // 0x142655768: shr rsi, cl
    rsi = t116;

    // 0x14265576b: xor rsi, r9
    rsi = t117;

    // 0x14265576e: imul rsi, r8
    rsi = t118;

    // 0x142655772: xor rsi, rdi
    rsi = t119;

    // 0x14265577c: mov rax, rsi
    rax = v5972;

    // 0x14265577f: sub rax, r14
    rax = t120;

    // 0x142655782: mov rdi, r13
    rdi = v5627;

    // 0x14265578c: sub rax, r13
    rax = t121;

    // 0x142655799: add r10, rax
    r10 = t122;

    // 0x1426557a6: mov r11, qword ptr [rbp - 0x50]
    r11 = v3274;

    // 0x1426557aa: mov r9, r11
    r9 = v6033;

    // 0x1426557ad: xor r9, r8
    r9 = v6031;

    // 0x1426557b4: mov rdx, r9
    rdx = v6044;

    // 0x1426557c0: mov r13, r9
    r13 = v6044;

    // 0x1426557da: mov rbx, r11
    rbx = v6033;

    // 0x1426557dd: xor rbx, r9
    rbx = v6093;

    // 0x1426557e4: mov rdx, rbx
    rdx = v6104;

    // 0x1426557eb: mov r15, rbx
    r15 = v6104;

    // 0x142655803: imul r10, qword ptr [rbp - 0x30]
    r10 = t123;

    // 0x142655808: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3239;

    // 0x142655814: lea r9, [rdi + r10]
    r9 = t124;

    // 0x142655818: add r9, r14
    r9 = t125;

    // 0x142655825: sub r12, r9
    r12 = t126;

    // 0x142655858: mov rbx, r11
    rbx = v6033;

    // 0x14265585b: xor rbx, rdi
    rbx = v6237;

    // 0x142655862: mov rdx, rbx
    rdx = v6248;

    // 0x142655869: mov r15, rbx
    r15 = v6248;

    // 0x1426558aa: mov rdx, r11
    rdx = v6033;

    // 0x1426558ad: xor rdx, rsi
    rdx = v6336;

    // 0x1426558b4: mov rbx, rdx
    rbx = v6347;

    // 0x1426558bb: mov r15, rdx
    r15 = v6347;

    // 0x1426558f2: mov r8, rcx
    r8 = v6421;

    // 0x1426558ff: xor r11, rsi
    r11 = v6430;

    // 0x142655906: mov rdx, r11
    rdx = v6439;

    // 0x14265590d: mov r15, r11
    r15 = v6439;

    // 0x14265592e: mov rax, r15
    rax = v6490;

    // 0x142655931: sub rax, r14
    rax = t127;

    // 0x142655934: sub rax, qword ptr [rbp - 0xf0]
    rax = t128;

    // 0x14265593b: sub rax, r10
    rax = t129;

    // 0x14265593e: sub rax, r12
    rax = v6526;

    // 0x14265594b: add rdx, rax
    rdx = t130;

    // 0x14265594e: add r9, qword ptr [rbp - 0x70]
    r9 = t131;

    // 0x142655952: add r9, r12
    r9 = v6552;

    // 0x14265595f: add rax, r9
    rax = t132;

    // 0x142655966: mov r14, r8
    r14 = v6472;

    // 0x142655970: mov r12, qword ptr [rbp - 0x78]
    r12 = v2803;

    // 0x14265597d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4931;

    // 0x142655987: add rax, rdx
    rax = v6570;

    // 0x14265598e: mov r15, qword ptr [rbp - 0x38]
    r15 = v4703;

    // 0x142655992: sub r15, rsi
    r15 = v6642;

    // 0x14265599e: mov r8, qword ptr [rbp - 0x170]
    r8 = v2926;

    // 0x1426559a5: or rdx, r8
    rdx = v6663;

    // 0x1426559a8: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5367;

    // 0x1426559af: mov rcx, r9
    rcx = v6672;

    // 0x1426559b2: or rcx, rdx
    rcx = v6665;

    // 0x1426559b5: mov r13, rdx
    r13 = v6665;

    // 0x1426559bc: mov r11, qword ptr [rbp - 0x30]
    r11 = v5898;

    // 0x1426559c0: mov rdx, r11
    rdx = v6689;

    // 0x1426559c3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5610;

    // 0x1426559ca: or rdx, r10
    rdx = t133;

    // 0x1426559cd: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4729;

    // 0x1426559d4: mov rdi, rbx
    rdi = v6702;

    // 0x1426559d7: sub rdi, rsi
    rdi = v6704;

    // 0x1426559da: sub rdi, rcx
    rdi = v6706;

    // 0x1426559dd: imul rdi, rdx
    rdi = t134;

    // 0x1426559e5: mov rsi, r15
    rsi = v6644;

    // 0x1426559e8: sub rsi, rcx
    rsi = v6728;

    // 0x1426559eb: add rdx, rdi
    rdx = v6722;

    // 0x1426559ee: sub rsi, rdi
    rsi = t135;

    // 0x1426559f1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6187;

    // 0x1426559f5: or rcx, r14
    rcx = v6582;

    // 0x1426559fc: mov rdi, rcx
    rdi = v6756;

    // 0x1426559ff: add rsi, rdx
    rsi = v6738;

    // 0x142655a06: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4716;

    // 0x142655a0a: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4768;

    // 0x142655a11: sub rcx, rdx
    rcx = t136;

    // 0x142655a14: mov r15, r13
    r15 = v6683;

    // 0x142655a17: or r15, r10
    r15 = v6693;

    // 0x142655a1a: or r15, r11
    r15 = t137;

    // 0x142655a1d: or r15, rdi
    r15 = v6809;

    // 0x142655a24: or r15, r9
    r15 = v6816;

    // 0x142655a27: imul rcx, r15
    rcx = t138;

    // 0x142655a2b: add rcx, rdx
    rcx = t139;

    // 0x142655a32: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4340;

    // 0x142655a36: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4811;

    // 0x142655a3d: sub rcx, rdx
    rcx = v6864;

    // 0x142655a40: imul rcx, r15
    rcx = t140;

    // 0x142655a44: add rcx, rdx
    rcx = v6876;

    // 0x142655a4b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5285;

    // 0x142655a66: mov rdx, r8
    rdx = v6663;

    // 0x142655a7b: or eax, r11d
    rax = t110;

    // 0x142655a7e: imul rax, rbx
    rax = t141;

    // 0x142655a8c: imul rdx, rax
    rdx = t142;

    // 0x142655a9a: imul rsi, rax
    rsi = t143;

    // 0x142655a9e: add rdx, rbx
    rdx = t144;

    // 0x142655aae: sub rax, rbx
    rax = t145;

    // 0x142655abb: add rcx, rax
    rcx = t146;

    // 0x142655abe: add rcx, rsi
    rcx = t147;

    // 0x142655ac5: add rcx, rdx
    rcx = v6985;

    // 0x142655ac8: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4931;

    // 0x142655ad1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4781;

    // 0x142655ad5: or eax, esi
    rax = t148;

    // 0x142655ad7: lea edx, [rdi + rsi]
    rdx = t149;

    // 0x142655ada: mov r8, rsi
    r8 = v7044;

    // 0x142655add: mov ebx, edx
    rbx = t149;

    // 0x142655aec: and ebx, r12d
    rbx = t150;

    // 0x142655af2: mov rsi, rdi
    rsi = v7040;

    // 0x142655af5: mov r14, rdi
    r14 = v7040;

    // 0x142655b02: mov r10, r8
    r10 = v7057;

    // 0x142655b05: mov r11, r8
    r11 = v7057;

    // 0x142655b08: shr r10, 0x1e
    r10 = t151;

    // 0x142655b0c: lea r9d, [rsi + r10]
    r9 = t152;

    // 0x142655b10: or esi, r10d
    rsi = t153;

    // 0x142655b17: seta dil
    rdi = t154;

    // 0x142655b20: seta r8b
    r8 = t155;

    // 0x142655b24: add r9d, edi
    r9 = t156;

    // 0x142655b27: mov eax, r9d
    rax = t156;

    // 0x142655b2a: and eax, r12d
    rax = t157;

    // 0x142655b2d: sub r9d, esi
    r9 = t158;

    // 0x142655b30: sub r9d, r8d
    r9 = t159;

    // 0x142655b33: and r12d, r9d
    r12 = t160;

    // 0x142655b36: shl r9, 0x1e
    r9 = t161;

    // 0x142655b3a: or rdx, r9
    rdx = v7216;

    // 0x142655b3d: mov r9, r11
    r9 = v7117;

    // 0x142655b40: shr r9, 0x3c
    r9 = t162;

    // 0x142655b4b: or bl, r9b
    rbx = t163;

    // 0x142655b51: seta r11b
    r11 = t164;

    // 0x142655b55: add r10d, edi
    r10 = t165;

    // 0x142655b5f: sete r10b
    r10 = t166;

    // 0x142655b63: and dil, r10b
    rdi = t167;

    // 0x142655b66: or dil, r11b
    rdi = t168;

    // 0x142655b6c: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x142655b73: mov r10, qword ptr [rbp - 0x20]
    r10 = v6623;

    // 0x142655b7b: mov r10, qword ptr [rbp - 0x38]
    r10 = v6769;

    // 0x142655b84: mov r10, qword ptr [rbp - 0x40]
    r10 = v6845;

    // 0x142655b8d: mov r10, qword ptr [rbp - 0x10]
    r10 = v6880;

    // 0x142655b9e: seta al
    rax = t169;

    // 0x142655ba1: add esi, r8d
    rsi = t170;

    // 0x142655ba4: neg esi
    rsi = t171;

    // 0x142655bac: sete cl
    rcx = t172;

    // 0x142655baf: add r14b, r9b
    r14 = t163;

    // 0x142655bb2: add r14b, dil
    r14 = t173;

    // 0x142655bb5: and r8b, cl
    r8 = t174;

    // 0x142655bb8: or r8b, al
    r8 = t175;

    // 0x142655bbb: add r8b, bl
    r8 = t176;

    // 0x142655bbe: sub r14b, r8b
    r14 = t177;

    // 0x142655bcb: and rsi, rdx
    rsi = t178;

    // 0x142655bce: movzx eax, r14b
    rax = t179;

    // 0x142655bd2: shl rax, 0x3c
    rax = t180;

    // 0x142655bd6: or rsi, rax
    rsi = t181;

    // 0x142655bd9: mov rax, qword ptr [rbp - 0x148]
    rax = v4742;

    // 0x142655be0: sub rax, rsi
    rax = t182;

    // 0x142655be3: imul rax, r15
    rax = t183;

    // 0x142655be7: add rax, rsi
    rax = t184;

    // 0x142655bf2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5367;

    // 0x142655bf9: mov rax, r9
    rax = v7505;

    // 0x142655bfc: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5009;

    // 0x142655c03: or rax, rdx
    rax = v7509;

    // 0x142655c06: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3274;

    // 0x142655c2a: add rdi, rcx
    rdi = v7518;

    // 0x142655c2d: mov r14, r11
    r14 = v7532;

    // 0x142655c30: sub r14, rcx
    r14 = v7544;

    // 0x142655c33: add r14, qword ptr [rbp - 0x158]
    r14 = v4172;

    // 0x142655c44: mov rax, rdx
    rax = v7509;

    // 0x142655c47: imul r8, rdx
    r8 = v7562;

    // 0x142655c55: imul rax, rcx
    rax = v7570;

    // 0x142655c6a: sub rax, r13
    rax = v7572;

    // 0x142655c7a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5610;

    // 0x142655c81: imul rcx, r9
    rcx = v7600;

    // 0x142655c88: mov rdx, rax
    rdx = v7614;

    // 0x142655c8b: mov r10, qword ptr [rbp - 0x30]
    r10 = v5898;

    // 0x142655c8f: imul rdx, r10
    rdx = t185;

    // 0x142655c97: sub rax, rdx
    rax = t186;

    // 0x142655ca4: add rbx, rax
    rbx = t187;

    // 0x142655ca7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6767;

    // 0x142655cb3: or rdx, r10
    rdx = v7624;

    // 0x142655cb6: imul r14, r9
    r14 = v7554;

    // 0x142655cba: add rdi, r14
    rdi = v7683;

    // 0x142655cc0: imul r11, rdx
    r11 = t188;

    // 0x142655cc4: add r11, rdi
    r11 = t189;

    // 0x142655ccf: or rdx, r9
    rdx = t190;

    // 0x142655cd2: or rdx, qword ptr [rbp - 0x80]
    rdx = v7726;

    // 0x142655ce0: imul rdi, rdx
    rdi = t191;

    // 0x142655cee: add rdx, rdi
    rdx = t192;

    // 0x142655cf1: imul rdx, qword ptr [rbp - 0x160]
    rdx = t193;

    // 0x142655d01: mov rax, qword ptr [rbp - 0x68]
    rax = v4781;

    // 0x142655d05: sub rax, rsi
    rax = t194;

    // 0x142655d08: imul rax, r15
    rax = t195;

    // 0x142655d0c: add rax, rsi
    rax = t196;

    // 0x142655d17: mov rax, qword ptr [rbp - 0x168]
    rax = v4794;

    // 0x142655d1e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5818;

    // 0x142655d25: sub rax, rdx
    rax = v7804;

    // 0x142655d28: imul rax, r15
    rax = t197;

    // 0x142655d2c: add rax, rdx
    rax = v7816;

    // 0x142655d41: mov rax, qword ptr [rbp - 0x70]
    rax = v4690;

    // 0x142655d48: add rdx, qword ptr [rbp - 0x178]
    rdx = t198;

    // 0x142655d4f: mov esi, dword ptr [rbp - 0xac]
    rsi = t199;

    // 0x142655d55: and sil, byte ptr [rbp - 2]
    rsi = t200;

    // 0x142655d59: movzx esi, sil
    rsi = t201;

    // 0x142655d5d: mov r14d, dword ptr [rbp - 0x18]
    r14 = t202;

    // 0x142655d61: and r14d, esi
    r14 = t203;

    // 0x142655d99: mov ebx, dword ptr [rbp - 0x9c]
    rbx = t204;

    // 0x142655d9f: and ebx, dword ptr [rbp - 0x90]
    rbx = t205;

    // 0x142655da5: mov edi, dword ptr [rbp - 0x58]
    rdi = t206;

    // 0x142655da8: and edi, dword ptr [rbp - 0xa0]
    rdi = t207;

    // 0x142655dae: and edi, ebx
    rdi = t208;

    // 0x142655dc0: add rdi, qword ptr [rbp - 0x138]
    rdi = t209;

    // 0x142655dc7: mov r10, qword ptr [rbp - 0x78]
    r10 = v2803;

    // 0x142655dce: mov r9, qword ptr [rbp - 0x88]
    r9 = v3239;

    // 0x142655e14: mov r11d, edx
    r11 = t210;

    // 0x142655e17: sub r11d, r10d
    r11 = t211;

    // 0x142655e1a: imul r11d, r14d
    r11 = t212;

    // 0x142655e1e: add r11d, r10d
    r11 = t213;

    // 0x142655e24: sub r14d, r11d
    r14 = t214;

    // 0x142655e2b: mov r15d, edi
    r15 = t215;

    // 0x142655e2e: sub r15d, r11d
    r15 = t216;

    // 0x142655e37: sub ebx, r11d
    rbx = t217;

    // 0x142655e3a: add r11d, r14d
    r11 = t213;

    // 0x142655e3d: sub r15d, r14d
    r15 = t216;

    // 0x142655e40: sub ebx, r14d
    rbx = t217;

    // 0x142655e43: mov r14d, dword ptr [rbp - 0x58]
    r14 = t208;

    // 0x142655e47: imul r15d, r14d
    r15 = t218;

    // 0x142655e4b: add r11d, r15d
    r11 = t219;

    // 0x142655e4e: sub ebx, r15d
    rbx = t220;

    // 0x142655e51: add ebx, 0x1d76122c
    rbx = t221;

    // 0x142655e5f: add ebx, r11d
    rbx = t219;

    // 0x142655e6e: shr rdx, 0x20
    rdx = t222;

    // 0x142655e72: sub edx, r10d
    rdx = t223;

    // 0x142655e75: imul edx, dword ptr [rbp - 0x18]
    rdx = t224;

    // 0x142655e79: add edx, r10d
    rdx = t225;

    // 0x142655e80: sub esi, edx
    rsi = t226;

    // 0x142655e86: shr rdi, 0x20
    rdi = t227;

    // 0x142655e8a: sub edi, edx
    rdi = t228;

    // 0x142655e8c: sub edi, esi
    rdi = t228;

    // 0x142655e8e: imul edi, r14d
    rdi = t229;

    // 0x142655e9c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2801;

    // 0x142655eac: sub ebx, edx
    rbx = t230;

    // 0x142655eae: add edx, esi
    rdx = t225;

    // 0x142655eb0: sub ebx, esi
    rbx = t230;

    // 0x142655eb2: add edx, edi
    rdx = t231;

    // 0x142655eb4: sub ebx, edi
    rbx = t232;

    // 0x142655eba: add ebx, edx
    rbx = t231;

    // 0x142655ef9: add rsi, rdx
    rsi = v8427;

    // 0x142655f07: add r8, r13
    r8 = v8454;

    // 0x142655f0d: add r8, qword ptr [rbp - 0x50]
    r8 = t233;

    // 0x142655f11: add r8, qword ptr [rbp - 0x10]
    r8 = v8478;

    // 0x142655f1f: add rax, r8
    rax = t234;

    // 0x142655f22: add rax, qword ptr [rbp - 0x20]
    rax = t235;

    // 0x142655f2d: pop rbp
    rbp = v2057;

    // 0x140463f15: mov rsp, r12
    rsp = v7305;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7320;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7333;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7346;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7032;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7486;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7707;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7756;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7785;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7820;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140463f25: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee77 = t243;
    *(uint8_t*)0x7fff001fee76 = t244;
    *(uint8_t*)0x7fff001fee75 = t245;
    *(uint8_t*)0x7fff001fee74 = t246;
    *(uint8_t*)0x7fff001fee73 = t247;
    *(uint8_t*)0x7fff001fee72 = t248;
    *(uint8_t*)0x7fff001fee71 = t249;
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
    *(uint8_t*)0x7fff001fee97 = t250;
    *(uint8_t*)0x7fff001fee96 = t251;
    *(uint8_t*)0x7fff001fee95 = t252;
    *(uint8_t*)0x7fff001fee94 = t253;
    *(uint8_t*)0x7fff001fee93 = t254;
    *(uint8_t*)0x7fff001fee92 = t255;
    *(uint8_t*)0x7fff001fee91 = t256;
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
    *(uint8_t*)0x7fff001feecf = t257;
    *(uint8_t*)0x7fff001feece = t258;
    *(uint8_t*)0x7fff001feecd = t259;
    *(uint8_t*)0x7fff001feecc = t260;
    *(uint8_t*)0x7fff001feecb = t261;
    *(uint8_t*)0x7fff001feeca = t262;
    *(uint8_t*)0x7fff001feec9 = t263;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001fef2f = t271;
    *(uint8_t*)0x7fff001fef2e = t272;
    *(uint8_t*)0x7fff001fef2d = t273;
    *(uint8_t*)0x7fff001fef2c = t274;
    *(uint8_t*)0x7fff001fef2b = t275;
    *(uint8_t*)0x7fff001fef2a = t276;
    *(uint8_t*)0x7fff001fef29 = t277;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t278;
    *(uint8_t*)0x7fff001fef3e = t279;
    *(uint8_t*)0x7fff001fef3d = t280;
    *(uint8_t*)0x7fff001fef3c = t281;
    *(uint8_t*)0x7fff001fef3b = t282;
    *(uint8_t*)0x7fff001fef3a = t283;
    *(uint8_t*)0x7fff001fef39 = t284;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t285;
    *(uint8_t*)0x7fff001fef46 = t286;
    *(uint8_t*)0x7fff001fef45 = t287;
    *(uint8_t*)0x7fff001fef44 = t288;
    *(uint8_t*)0x7fff001fef43 = t289;
    *(uint8_t*)0x7fff001fef42 = t290;
    *(uint8_t*)0x7fff001fef41 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef97 = t299;
    *(uint8_t*)0x7fff001fef96 = t300;
    *(uint8_t*)0x7fff001fef95 = t301;
    *(uint8_t*)0x7fff001fef94 = t302;
    *(uint8_t*)0x7fff001fef93 = t303;
    *(uint8_t*)0x7fff001fef92 = t304;
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t306;
    *(uint8_t*)0x7fff001fef9e = t307;
    *(uint8_t*)0x7fff001fef9d = t308;
    *(uint8_t*)0x7fff001fef9c = t309;
    *(uint8_t*)0x7fff001fef9b = t310;
    *(uint8_t*)0x7fff001fef9a = t311;
    *(uint8_t*)0x7fff001fef99 = t312;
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
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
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

    // 0x14041fc9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415f650a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415f6527: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2738;

    // 0x142654da7: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142654dfe: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x682025ac07d4964b;

    // 0x142654e12: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x682025ac07d4964c;

    // 0x142654e26: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x887fb7635a0991b4;

    // 0x142654e30: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2894;

    // 0x142654e44: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x887fb7635a0991b3;

    // 0x142654e4b: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2926;

    // 0x142654e5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2875;

    // 0x142654e69: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xb9;
    *(uint8_t*)0x7fff001fedd6 = 0xbc;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0xed;
    *(uint64_t*)0x7fff001fedd0 = v2965;

    // 0x142654e80: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2801;

    // 0x142654ea7: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xcb;
    *(uint8_t*)0x7fff001fedde = 0x9;
    *(uint8_t*)0x7fff001feddd = 0x68;
    *(uint8_t*)0x7fff001feddc = 0xda;
    *(uint64_t*)0x7fff001fedd8 = v3054;

    // 0x142654ed2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xd5;
    *(uint8_t*)0x7fff001fedee = 0x98;
    *(uint8_t*)0x7fff001feded = 0xe8;
    *(uint8_t*)0x7fff001fedec = 0x4d;
    *(uint64_t*)0x7fff001fede8 = v3112;

    // 0x142654f04: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0xca;
    *(uint8_t*)0x7fff001fedbe = 0x20;
    *(uint8_t*)0x7fff001fedbd = 0x1b;
    *(uint8_t*)0x7fff001fedbc = 0xaa;
    *(uint8_t*)0x7fff001fedbb = 0xc5;
    *(uint8_t*)0x7fff001fedba = 0xbb;
    *(uint8_t*)0x7fff001fedb9 = 0x43;
    *(uint64_t*)0x7fff001fedb8 = v2803;

    // 0x142654f2e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xec9f089b31ea83f2;

    // 0x142654f3c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3239;

    // 0x142654f4b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t320;
    *(uint8_t*)0x7fff001fee1e = t321;
    *(uint8_t*)0x7fff001fee1d = t322;
    *(uint8_t*)0x7fff001fee1c = t323;
    *(uint8_t*)0x7fff001fee1b = t324;
    *(uint8_t*)0x7fff001fee1a = t325;
    *(uint8_t*)0x7fff001fee19 = t326;
    *(uint64_t*)0x7fff001fee18 = v3237;

    // 0x142654f5a: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3274;

    // 0x142654f7c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3326;

    // 0x142654fb2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3393;

    // 0x142654fd7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3451;

    // 0x142654fe6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3478;

    // 0x142654ff8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3495;

    // 0x142655007: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3529;

    // 0x14265500b: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x14265501b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x142655020: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142655028: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265502d: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142655053: and ecx, ebx
    *(bytes<0>*)<sym> = t327;

    // 0x142655061: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3681;

    // 0x142655065: mov ecx, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x142655067: shr ecx, 0x15
    *(bytes<0>*)<sym> = t329;

    // 0x142655071: mov esi, r10d
    *(bytes<0>*)<sym> = t330;

    // 0x142655091: cmp qword ptr [rbp - 0x68], r9
    *(bytes<0>*)<sym> = v3326;

    // 0x1426550ae: cmp rdi, r9
    *(bytes<0>*)<sym> = v3411;

    // 0x14265511b: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142655133: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265513f: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142655147: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142655172: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v4172;

    // 0x1426551e4: mov ecx, edx
    *(bytes<0>*)<sym> = t331;

    // 0x1426551f4: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4306;

    // 0x142655225: mov ecx, edx
    *(bytes<0>*)<sym> = t332;

    // 0x142655257: mov ecx, edx
    *(bytes<0>*)<sym> = t333;

    // 0x142655266: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t334;
    *(uint8_t*)0x7fff001fecbe = t335;
    *(uint8_t*)0x7fff001fecbd = t336;
    *(uint8_t*)0x7fff001fecbc = t337;
    *(uint8_t*)0x7fff001fecbb = t338;
    *(uint8_t*)0x7fff001fecba = t339;
    *(uint8_t*)0x7fff001fecb9 = t340;
    *(uint64_t*)0x7fff001fecb8 = v4452;

    // 0x142655287: cmp r9, rcx
    *(bytes<0>*)<sym> = t341;

    // 0x14265528d: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t342;
    *(uint8_t*)0x7fff001fee2e = t342;

    // 0x1426552a0: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v4340;

    // 0x1426552ba: mov ecx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1426552d5: cmp r10, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x1426552db: mov r11d, edx
    *(bytes<0>*)<sym> = t352;

    // 0x1426552de: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = t352;

    // 0x142655304: mov ecx, edx
    *(bytes<0>*)<sym> = t353;

    // 0x142655322: cmp r10, rcx
    *(bytes<0>*)<sym> = t354;

    // 0x142655329: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xc1;
    *(uint8_t*)0x7fff001fedc6 = 0x36;
    *(uint8_t*)0x7fff001fedc5 = 0x86;
    *(uint8_t*)0x7fff001fedc4 = 0x53;
    *(uint8_t*)0x7fff001fedc3 = 0x8;
    *(uint8_t*)0x7fff001fedc2 = 0x79;
    *(uint8_t*)0x7fff001fedc1 = 0x50;
    *(uint64_t*)0x7fff001fedc0 = v4690;

    // 0x142655332: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t355;
    *(uint8_t*)0x7fff001fedfe = t356;
    *(uint8_t*)0x7fff001fedfd = t357;
    *(uint8_t*)0x7fff001fedfc = t358;
    *(uint8_t*)0x7fff001fedfb = t359;
    *(uint8_t*)0x7fff001fedfa = t360;
    *(uint8_t*)0x7fff001fedf9 = t361;
    *(uint64_t*)0x7fff001fedf8 = v4703;

    // 0x14265533b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t362;
    *(uint8_t*)0x7fff001fedf6 = t363;
    *(uint8_t*)0x7fff001fedf5 = t364;
    *(uint8_t*)0x7fff001fedf4 = t365;
    *(uint8_t*)0x7fff001fedf3 = t366;
    *(uint8_t*)0x7fff001fedf2 = t367;
    *(uint8_t*)0x7fff001fedf1 = t368;
    *(uint64_t*)0x7fff001fedf0 = v4716;

    // 0x142655347: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t369;
    *(uint8_t*)0x7fff001fed7e = t370;
    *(uint8_t*)0x7fff001fed7d = t371;
    *(uint8_t*)0x7fff001fed7c = t372;
    *(uint8_t*)0x7fff001fed7b = t373;
    *(uint8_t*)0x7fff001fed7a = t374;
    *(uint8_t*)0x7fff001fed79 = t375;
    *(uint64_t*)0x7fff001fed78 = v4729;

    // 0x142655356: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t376;
    *(uint8_t*)0x7fff001fecee = t377;
    *(uint8_t*)0x7fff001feced = t378;
    *(uint8_t*)0x7fff001fecec = t379;
    *(uint8_t*)0x7fff001feceb = t380;
    *(uint8_t*)0x7fff001fecea = t381;
    *(uint8_t*)0x7fff001fece9 = t382;
    *(uint64_t*)0x7fff001fece8 = v4742;

    // 0x142655365: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t383;
    *(uint8_t*)0x7fff001fecd6 = t384;
    *(uint8_t*)0x7fff001fecd5 = t385;
    *(uint8_t*)0x7fff001fecd4 = t386;
    *(uint8_t*)0x7fff001fecd3 = t387;
    *(uint8_t*)0x7fff001fecd2 = t388;
    *(uint8_t*)0x7fff001fecd1 = t389;
    *(uint64_t*)0x7fff001fecd0 = v4755;

    // 0x142655374: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t390;
    *(uint8_t*)0x7fff001fed1e = t391;
    *(uint8_t*)0x7fff001fed1d = t392;
    *(uint8_t*)0x7fff001fed1c = t393;
    *(uint8_t*)0x7fff001fed1b = t394;
    *(uint8_t*)0x7fff001fed1a = t395;
    *(uint8_t*)0x7fff001fed19 = t396;
    *(uint64_t*)0x7fff001fed18 = v4768;

    // 0x142655383: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v4781;

    // 0x14265538f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t404;
    *(uint8_t*)0x7fff001fecce = t405;
    *(uint8_t*)0x7fff001feccd = t406;
    *(uint8_t*)0x7fff001feccc = t407;
    *(uint8_t*)0x7fff001feccb = t408;
    *(uint8_t*)0x7fff001fecca = t409;
    *(uint8_t*)0x7fff001fecc9 = t410;
    *(uint64_t*)0x7fff001fecc8 = v4794;

    // 0x1426553a8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4811;

    // 0x1426553c9: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t411;
    *(uint32_t*)0x7fff001fed84 = t412;

    // 0x1426553cf: movzx esi, al
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x1426553d2: and esi, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x14265544b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x62;

    // 0x14265545d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5009;

    // 0x14265548e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x4;
    *(uint8_t*)0x7fff001fed2e = 0xe7;
    *(uint8_t*)0x7fff001fed2d = 0x6;
    *(uint8_t*)0x7fff001fed2c = 0x2d;
    *(uint8_t*)0x7fff001fed2b = 0xb9;
    *(uint8_t*)0x7fff001fed2a = 0xf9;
    *(uint8_t*)0x7fff001fed29 = 0x9;
    *(uint64_t*)0x7fff001fed28 = v5065;

    // 0x1426554e5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xef;
    *(uint8_t*)0x7fff001fed36 = 0xe2;
    *(uint8_t*)0x7fff001fed35 = 0x95;
    *(uint8_t*)0x7fff001fed34 = 0x33;
    *(uint8_t*)0x7fff001fed33 = 0xf7;
    *(uint8_t*)0x7fff001fed32 = 0x96;
    *(uint8_t*)0x7fff001fed31 = 0xf6;
    *(uint64_t*)0x7fff001fed30 = v5174;

    // 0x1426554f2: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142655505: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4931;

    // 0x142655540: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x2d;
    *(uint8_t*)0x7fff001fed3e = 0x81;
    *(uint8_t*)0x7fff001fed3d = 0x2e;
    *(uint8_t*)0x7fff001fed3c = 0x88;
    *(uint8_t*)0x7fff001fed3b = 0x16;
    *(uint8_t*)0x7fff001fed3a = 0x28;
    *(uint8_t*)0x7fff001fed39 = 0x6e;
    *(uint64_t*)0x7fff001fed38 = v5285;

    // 0x14265554d: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x142655587: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5367;

    // 0x142655598: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x45;
    *(uint8_t*)0x7fff001fece6 = 0x72;
    *(uint8_t*)0x7fff001fece5 = 0x27;
    *(uint8_t*)0x7fff001fece4 = 0xea;
    *(uint8_t*)0x7fff001fece3 = 0xf8;
    *(uint8_t*)0x7fff001fece2 = 0xbe;
    *(uint8_t*)0x7fff001fece1 = 0x91;
    *(uint64_t*)0x7fff001fece0 = v5398;

    // 0x1426555e6: mov ecx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x14265561f: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x142655647: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5610;

    // 0x142655664: cmp r8, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x14265566a: mov ebx, edx
    *(bytes<0>*)<sym> = t419;

    // 0x14265566c: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = t419;

    // 0x142655695: mov ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x1426556a1: and ebx, esi
    *(bytes<0>*)<sym> = t421;

    // 0x1426556b2: cmp r15, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x1426556b8: mov esi, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1426556ba: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t424;
    *(uint32_t*)0x7fff001fed90 = t423;

    // 0x1426556e6: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x1426556fd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5818;

    // 0x142655710: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v5835;

    // 0x142655728: cmp r15, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x142655733: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t427;
    *(uint32_t*)0x7fff001fed94 = t428;

    // 0x14265573b: and edx, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x14265573d: and edx, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x14265573f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t431;
    *(uint8_t*)0x7fff001fee06 = t432;
    *(uint8_t*)0x7fff001fee05 = t433;
    *(uint8_t*)0x7fff001fee04 = t434;
    *(uint8_t*)0x7fff001fee03 = t435;
    *(uint8_t*)0x7fff001fee02 = t436;
    *(uint8_t*)0x7fff001fee01 = t437;
    *(uint64_t*)0x7fff001fee00 = v5898;

    // 0x142655766: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x142655775: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t439;
    *(uint8_t*)0x7fff001fecfe = t440;
    *(uint8_t*)0x7fff001fecfd = t441;
    *(uint8_t*)0x7fff001fecfc = t442;
    *(uint8_t*)0x7fff001fecfb = t443;
    *(uint8_t*)0x7fff001fecfa = t444;
    *(uint8_t*)0x7fff001fecf9 = t445;
    *(uint64_t*)0x7fff001fecf8 = v5972;

    // 0x142655785: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t446;
    *(uint8_t*)0x7fff001fed46 = t447;
    *(uint8_t*)0x7fff001fed45 = t448;
    *(uint8_t*)0x7fff001fed44 = t449;
    *(uint8_t*)0x7fff001fed43 = t450;
    *(uint8_t*)0x7fff001fed42 = t451;
    *(uint8_t*)0x7fff001fed41 = t452;
    *(uint64_t*)0x7fff001fed40 = v5627;

    // 0x14265582b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6187;

    // 0x142655843: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5fee67d816330e44;

    // 0x142655891: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x787b4e62dc73c0fb;

    // 0x14265589a: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1426558dc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd39858eab5517925;

    // 0x1426558e7: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142655927: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0xb;
    *(uint8_t*)0x7fff001fed0e = 0x68;
    *(uint8_t*)0x7fff001fed0d = 0x1b;
    *(uint8_t*)0x7fff001fed0c = 0x3c;
    *(uint8_t*)0x7fff001fed0b = 0xc1;
    *(uint8_t*)0x7fff001fed0a = 0xe5;
    *(uint8_t*)0x7fff001fed09 = 0x2e;
    *(uint64_t*)0x7fff001fed08 = v6490;

    // 0x142655969: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6472;

    // 0x14265598a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t453;
    *(uint8_t*)0x7fff001fee16 = t454;
    *(uint8_t*)0x7fff001fee15 = t455;
    *(uint8_t*)0x7fff001fee14 = t456;
    *(uint8_t*)0x7fff001fee13 = t457;
    *(uint8_t*)0x7fff001fee12 = t458;
    *(uint8_t*)0x7fff001fee11 = t459;
    *(uint64_t*)0x7fff001fee10 = v6623;

    // 0x142655a02: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t460;
    *(uint8_t*)0x7fff001fedfe = t461;
    *(uint8_t*)0x7fff001fedfd = t462;
    *(uint8_t*)0x7fff001fedfc = t463;
    *(uint8_t*)0x7fff001fedfb = t464;
    *(uint8_t*)0x7fff001fedfa = t465;
    *(uint8_t*)0x7fff001fedf9 = t466;
    *(uint64_t*)0x7fff001fedf8 = v6769;

    // 0x142655a20: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6767;

    // 0x142655a2e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t467;
    *(uint8_t*)0x7fff001fedf6 = t468;
    *(uint8_t*)0x7fff001fedf5 = t469;
    *(uint8_t*)0x7fff001fedf4 = t470;
    *(uint8_t*)0x7fff001fedf3 = t471;
    *(uint8_t*)0x7fff001fedf2 = t472;
    *(uint8_t*)0x7fff001fedf1 = t473;
    *(uint64_t*)0x7fff001fedf0 = v6845;

    // 0x142655a47: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
    *(uint64_t*)0x7fff001fee20 = v6880;

    // 0x142655a71: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6935;

    // 0x142655ad5: or eax, esi
    *(bytes<0>*)<sym> = t481;

    // 0x142655ad7: lea edx, [rdi + rsi]
    *(bytes<0>*)<sym> = t481;

    // 0x142655aec: and ebx, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x142655b0c: lea r9d, [rsi + r10]
    *(bytes<0>*)<sym> = t483;

    // 0x142655b10: or esi, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x142655b15: cmp eax, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x142655b1e: cmp edx, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x142655b24: add r9d, edi
    *(bytes<0>*)<sym> = t485;

    // 0x142655b2a: and eax, r12d
    *(bytes<0>*)<sym> = t486;

    // 0x142655b2d: sub r9d, esi
    *(bytes<0>*)<sym> = t487;

    // 0x142655b30: sub r9d, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x142655b33: and r12d, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x142655b4e: cmp r13d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x142655b55: add r10d, edi
    *(bytes<0>*)<sym> = t491;

    // 0x142655b58: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t492;

    // 0x142655b69: cmp r12d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x142655b77: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t494;
    *(uint8_t*)0x7fff001fee46 = t495;
    *(uint8_t*)0x7fff001fee45 = t496;
    *(uint8_t*)0x7fff001fee44 = t497;
    *(uint8_t*)0x7fff001fee43 = t498;
    *(uint8_t*)0x7fff001fee42 = t499;
    *(uint8_t*)0x7fff001fee41 = t500;
    *(uint64_t*)0x7fff001fee40 = v7307;

    // 0x142655b7f: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v7320;

    // 0x142655b88: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
    *(uint64_t*)0x7fff001fee70 = v7333;

    // 0x142655b91: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
    *(uint64_t*)0x7fff001fee90 = v7346;

    // 0x142655b96: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
    *(uint64_t*)0x7fff001feec8 = v7032;

    // 0x142655ba1: add esi, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x142655ba4: neg esi
    *(bytes<0>*)<sym> = t530;

    // 0x142655ba6: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t531;

    // 0x142655bce: movzx eax, r14b
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x142655bea: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t534;
    *(uint8_t*)0x7fff001fef2e = t535;
    *(uint8_t*)0x7fff001fef2d = t536;
    *(uint8_t*)0x7fff001fef2c = t537;
    *(uint8_t*)0x7fff001fef2b = t538;
    *(uint8_t*)0x7fff001fef2a = t539;
    *(uint8_t*)0x7fff001fef29 = t540;
    *(uint64_t*)0x7fff001fef28 = v7486;

    // 0x142655c93: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t541;
    *(uint8_t*)0x7fff001fede6 = t542;
    *(uint8_t*)0x7fff001fede5 = t543;
    *(uint8_t*)0x7fff001fede4 = t544;
    *(uint8_t*)0x7fff001fede3 = t545;
    *(uint8_t*)0x7fff001fede2 = t546;
    *(uint8_t*)0x7fff001fede1 = t547;
    *(uint64_t*)0x7fff001fede0 = v7626;

    // 0x142655caf: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7661;

    // 0x142655cc7: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t548;
    *(uint8_t*)0x7fff001fef36 = t549;
    *(uint8_t*)0x7fff001fef35 = t550;
    *(uint8_t*)0x7fff001fef34 = t551;
    *(uint8_t*)0x7fff001fef33 = t552;
    *(uint8_t*)0x7fff001fef32 = t553;
    *(uint8_t*)0x7fff001fef31 = t554;
    *(uint64_t*)0x7fff001fef30 = v7707;

    // 0x142655cf9: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t555;
    *(uint8_t*)0x7fff001fef66 = t556;
    *(uint8_t*)0x7fff001fef65 = t557;
    *(uint8_t*)0x7fff001fef64 = t558;
    *(uint8_t*)0x7fff001fef63 = t559;
    *(uint8_t*)0x7fff001fef62 = t560;
    *(uint8_t*)0x7fff001fef61 = t561;
    *(uint64_t*)0x7fff001fef60 = v7756;

    // 0x142655d0f: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t562;
    *(uint8_t*)0x7fff001fef9e = t563;
    *(uint8_t*)0x7fff001fef9d = t564;
    *(uint8_t*)0x7fff001fef9c = t565;
    *(uint8_t*)0x7fff001fef9b = t566;
    *(uint8_t*)0x7fff001fef9a = t567;
    *(uint8_t*)0x7fff001fef99 = t568;
    *(uint64_t*)0x7fff001fef98 = v7785;

    // 0x142655d2f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v7820;

    // 0x142655d4f: mov esi, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t412;

    // 0x142655d59: movzx esi, sil
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x142655d5d: mov r14d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t352;

    // 0x142655d61: and r14d, esi
    *(bytes<0>*)<sym> = t578;

    // 0x142655d64: mov dword ptr [rbp - 0x18], r14d
    *(uint8_t*)0x7fff001fee1b = t579;
    *(uint8_t*)0x7fff001fee1a = t580;
    *(uint8_t*)0x7fff001fee19 = t581;
    *(uint32_t*)0x7fff001fee18 = v7876;

    // 0x142655d82: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142655d99: mov ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t428;

    // 0x142655d9f: and ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t582;

    // 0x142655da5: mov edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t419;

    // 0x142655da8: and edi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t583;

    // 0x142655dae: and edi, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x142655db0: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = t585;
    *(uint8_t*)0x7fff001fedda = t586;
    *(uint8_t*)0x7fff001fedd9 = t587;
    *(uint32_t*)0x7fff001fedd8 = v7965;

    // 0x142655df3: mov dword ptr [rbp - 0x48], r9d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142655e14: mov r11d, edx
    *(bytes<0>*)<sym> = t588;

    // 0x142655e17: sub r11d, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x142655e1a: imul r11d, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x142655e1e: add r11d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x142655e24: sub r14d, r11d
    *(bytes<0>*)<sym> = t592;

    // 0x142655e2b: mov r15d, edi
    *(bytes<0>*)<sym> = t593;

    // 0x142655e2e: sub r15d, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x142655e37: sub ebx, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x142655e47: imul r15d, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x142655e4b: add r11d, r15d
    *(bytes<0>*)<sym> = t597;

    // 0x142655e4e: sub ebx, r15d
    *(bytes<0>*)<sym> = t598;

    // 0x142655e51: add ebx, 0x1d76122c
    *(bytes<0>*)<sym> = t599;

    // 0x142655e62: mov dword ptr [r12 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint8_t*)0x7fff001fefd9 = t602;
    *(uint8_t*)0x7fff001fefd8 = t603;
    *(uint32_t*)0x7fff001fefd8 = v8171;

    // 0x142655e72: sub edx, r10d
    *(bytes<0>*)<sym> = t604;

    // 0x142655e75: imul edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t605;

    // 0x142655e79: add edx, r10d
    *(bytes<0>*)<sym> = t606;

    // 0x142655e80: sub esi, edx
    *(bytes<0>*)<sym> = t607;

    // 0x142655e8a: sub edi, edx
    *(bytes<0>*)<sym> = t608;

    // 0x142655e8e: imul edi, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x142655eac: sub ebx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x142655eb2: add edx, edi
    *(bytes<0>*)<sym> = t611;

    // 0x142655eb4: sub ebx, edi
    *(bytes<0>*)<sym> = t612;

    // 0x142655ebc: mov dword ptr [r12 + 0x19c], ebx
    *(uint8_t*)0x7fff001fefdf = t613;
    *(uint8_t*)0x7fff001fefde = t614;
    *(uint8_t*)0x7fff001fefdd = t615;
    *(uint32_t*)0x7fff001fefdc = v8352;

    // 0x142655ec8: mov dword ptr [r12 + 0x1a0], r10d
    *(uint8_t*)0x7fff001fefe3 = 0x1c;
    *(uint8_t*)0x7fff001fefe2 = 0xe1;
    *(uint8_t*)0x7fff001fefe1 = 0x83;
    *(uint8_t*)0x7fff001fefe0 = 0xbd;
    *(uint32_t*)0x7fff001fefe0 = 0x1ce183bd;

    // 0x142655efc: mov qword ptr [r12 + 0x1a4], rsi
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x49;
    *(uint8_t*)0x7fff001fefe5 = 0x61;
    *(uint64_t*)0x7fff001fefe4 = v8435;

    // 0x140463f18: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x140463f1d;

    // 0x140463f25: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x140463f29;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t616;
    *(uint8_t*)0x600000000400 = t616;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t617;
    *(uint8_t*)0x600000000400 = t617;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t618;
    *(uint8_t*)0x600000000400 = t618;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t619;
    *(uint8_t*)0x600000000400 = t619;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t620;
    *(uint8_t*)0x600000000400 = t620;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t621;
    *(uint8_t*)0x600000000400 = t621;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t622;
    *(uint8_t*)0x600000000400 = t622;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t623;
    *(uint8_t*)0x600000000400 = t623;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t624;
    *(uint8_t*)0x600000000400 = t624;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t625;
    *(uint8_t*)0x600000000400 = t625;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t626;
    *(uint8_t*)0x600000000400 = t626;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t627;
    *(uint8_t*)0x600000000400 = t627;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t628;
    *(uint8_t*)0x600000000400 = t628;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t629;
    *(uint8_t*)0x600000000400 = t629;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t630;
    *(uint8_t*)0x600000000400 = t630;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t631;
    *(uint8_t*)0x600000000400 = t631;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t632;
    *(uint8_t*)0x600000000400 = t632;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t633;
    *(uint8_t*)0x600000000400 = t633;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t634;
    *(uint8_t*)0x600000000400 = t634;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t635;
    *(uint8_t*)0x600000000400 = t635;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t636;
    *(uint8_t*)0x600000000400 = t636;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t637;
    *(uint8_t*)0x600000000400 = t637;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t638;
    *(uint8_t*)0x600000000400 = t638;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t639;
    *(uint8_t*)0x600000000400 = t639;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t640;
    *(uint8_t*)0x600000000400 = t640;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t641;
    *(uint8_t*)0x600000000400 = t641;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t642;
    *(uint8_t*)0x600000000400 = t642;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t643;
    *(uint8_t*)0x600000000400 = t643;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t644;
    *(uint8_t*)0x600000000400 = t644;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t645;
    *(uint8_t*)0x600000000400 = t645;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t646;
    *(uint8_t*)0x600000000400 = t646;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t647;
    *(uint8_t*)0x600000000400 = t647;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t648;
    *(uint8_t*)0x600000000400 = t648;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t649;
    *(uint8_t*)0x600000000400 = t649;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t650;
    *(uint8_t*)0x600000000400 = t650;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t651;
    *(uint8_t*)0x600000000400 = t651;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t652;
    *(uint8_t*)0x600000000400 = t652;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t653;
    *(uint8_t*)0x600000000400 = t653;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t654;
    *(uint8_t*)0x600000000400 = t654;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t655;
    *(uint8_t*)0x600000000400 = t655;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t656;
    *(uint8_t*)0x600000000400 = t656;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t657;
    *(uint8_t*)0x600000000400 = t657;
```
