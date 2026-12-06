# Devirtualized pseudocode — chain driver_140390d9f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390d9f` |
| seed | `0x5c69a729833247f4` |
| insns_emulated | `3449` |
| expected_insns | `982` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760ecaa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 926 |
| raw mem_writes | 5928 |
| stmts after lifting | 2128 |
| constant-only writes before fold | 1014 |
| constant-only writes after fold  | 1014 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 465 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x14032baf0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760ecac
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2990)
    t2 = zext<?>(v3194)
    t3 = (v3208 >> 0x32)
    t4 = zext<?>(v3259)
    t5 = zext<?>(v3262)
    t6 = zext<?>(v3270)
    t7 = zext<?>(v3273)
    t8 = zext<?>(v3282)
    t9 = (v3292 >> 0x1e)
   t10 = concat(0x0, (((~(v3341) & ~(v3345)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3349)
   t12 = zext<?>(v3368)
   t13 = concat(0x0, ((v3385 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3393)
   t15 = (v3402 << 0x1e)
   t16 = (v3283 | v3404)
   t17 = (v2846 >> 0x3c)
   t18 = concat(0x0, extract<7:0>(v3418))
   t19 = concat(extract<63:8>(v3418), (((~(v3442) & ~(v3446)) == 1) ? 0x1 : 0x0))
   t20 = concat(extract<63:8>(v3350), ((v3455 == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, ((((~(v3341) & ~(v3345)) == 1) ? 0x1 : 0x0) & ((v3455 == 1) ? 0x1 : 0x0)))
   t22 = concat(0x0, (((((~(v3341) & ~(v3345)) == 1) ? 0x1 : 0x0) & ((v3455 == 1) ? 0x1 : 0x0)) | (((~(v3442) & ~(v3446)) == 1) ? 0x1 : 0x0)))
   t23 = concat(extract<63:8>(v3418), ((v3478 == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, (((v3385 == 1) ? 0x1 : 0x0) & ((v3478 == 1) ? 0x1 : 0x0)))
   t25 = concat(0x0, ((((v3385 == 1) ? 0x1 : 0x0) & ((v3478 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3418)))
   t26 = concat(0x0, (((((v3385 == 1) ? 0x1 : 0x0) & ((v3478 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3418)) + (((((~(v3341) & ~(v3345)) == 1) ? 0x1 : 0x0) & ((v3455 == 1) ? 0x1 : 0x0)) | (((~(v3442) & ~(v3446)) == 1) ? 0x1 : 0x0))))
   t27 = zext<?>(v3506)
   t28 = (v3507 << 0x3c)
   t29 = (v3411 & v3516)
   t30 = (v3518 - v3525)
   t31 = (v3527 + v3509)
   t32 = (v4253 ^ v4249)
   t33 = (v4255 * v4249)
   t34 = (v4266 >> 0x3c)
   t35 = (v4275 >> 0x20)
   t36 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
   t37 = (v4293 ^ v4291)
   t38 = (v4297 * v4291)
   t39 = (v4308 >> 0x3c)
   t40 = (v4317 >> 0x20)
   t41 = (v4319 >> (zext<64>(extract<7:0>(v4310)) & 0x3f))
   t42 = (v4284 ^ v4262)
   t43 = (v4333 * v4249)
   t44 = (v4326 ^ v4304)
   t45 = (v4344 * v4291)
   t46 = (v4340 ^ v4351)
   t47 = (v4362 + v4355)
   t48 = (v4374 ^ v4372)
   t49 = (v4376 * v4372)
   t50 = (v4387 >> 0x3c)
   t51 = (v4396 >> 0x20)
   t52 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
   t53 = (v4405 ^ v4383)
   t54 = (v4412 * v4372)
   t55 = (v4419 ^ v4351)
   t56 = (v4430 ^ v4423)
   t57 = (v4441 ^ v4439)
   t58 = (v4443 * v4439)
   t59 = (v4454 >> 0x3c)
   t60 = (v4463 >> 0x20)
   t61 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t62 = (v4472 ^ v4450)
   t63 = (v4479 * v4439)
   t64 = (v4486 ^ v4351)
   t65 = (v4497 ^ v4490)
   t66 = (v4499 | v4432)
   t67 = concat(0x0, ((v4518 == 1) ? 0x1 : 0x0))
   t68 = (v4524 ^ v4522)
   t69 = (v4526 * v4522)
   t70 = (v4537 >> 0x3c)
   t71 = (v4546 >> 0x20)
   t72 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t73 = (v4555 ^ v4533)
   t74 = (v4562 * v4522)
   t75 = (v4569 ^ v4351)
   t76 = concat(0x0, ((v4595 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4599)
   t78 = (v4609 ^ v4607)
   t79 = (v4611 * v4607)
   t80 = (v4622 >> 0x3c)
   t81 = (v4631 >> 0x20)
   t82 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
   t83 = (v4600 * v4364)
   t84 = (v4640 ^ v4618)
   t85 = (v4651 * v4607)
   t86 = (v4664 ^ v4662)
   t87 = (v4666 * v4662)
   t88 = (v4677 >> 0x3c)
   t89 = (v4686 >> 0x20)
   t90 = (v4688 >> (zext<64>(extract<7:0>(v4679)) & 0x3f))
   t91 = (v4695 ^ v4673)
   t92 = (v4702 * v4662)
   t93 = (v4709 ^ v4658)
   t94 = (v4720 ^ v4713)
   t95 = (v4731 ^ v4729)
   t96 = (v4733 * v4729)
   t97 = (v4744 >> 0x3c)
   t98 = (v4753 >> 0x20)
   t99 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
  t100 = (v4762 ^ v4740)
  t101 = (v4769 * v4729)
  t102 = (v4776 ^ v4658)
  t103 = (v4787 ^ v4780)
  t104 = (v4831 - v4647)
  t105 = (v4833 + 0x8bab3)
  t106 = (v4796 | v4722)
  t107 = concat(extract<63:8>(v4722), ((v4858 == 1) ? 0x1 : 0x0))
  t108 = (v4875 ^ v4873)
  t109 = (v4877 * v4873)
  t110 = (v4888 >> 0x3c)
  t111 = (v4897 >> 0x20)
  t112 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
  t113 = (v4906 ^ v4884)
  t114 = (v4913 * v4873)
  t115 = concat(0x0, (0x1 & ((v4858 == 1) ? 0x1 : 0x0)))
  t116 = (v4920 ^ v4658)
  t117 = (v4938 ^ v4931)
  t118 = concat(0x0, ((v4952 == 1) ? 0x1 : 0x0))
  t119 = (v3017 ^ v4969)
  t120 = (v4971 * v4969)
  t121 = (v4982 >> 0x3c)
  t122 = (v4991 >> 0x20)
  t123 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
  t124 = zext<?>(v5008)
  t125 = zext<?>(v5011)
  t126 = (v5000 ^ v4978)
  t127 = (v5030 * v4969)
  t128 = (v5037 ^ v4658)
  t129 = (v5059 + v4647)
  t130 = (v4647 + v4849)
  t131 = (v5088 - v5080)
  t132 = (v5098 * v3019)
  t133 = (v5106 ^ v5104)
  t134 = (v5110 * v5104)
  t135 = (v5121 >> 0x3c)
  t136 = (v5130 >> 0x20)
  t137 = (v5132 >> (zext<64>(extract<7:0>(v5123)) & 0x3f))
  t138 = (v5146 + v5090)
  t139 = (v5139 ^ v5117)
  t140 = (v5156 * v5104)
  t141 = (v5169 ^ v5167)
  t142 = (v5171 * v5167)
  t143 = (v5182 >> 0x3c)
  t144 = (v5191 >> 0x20)
  t145 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
  t146 = (v5200 ^ v5178)
  t147 = (v5207 * v5167)
  t148 = (v5214 ^ v5163)
  t149 = (v5225 ^ v5218)
  t150 = (v5236 ^ v5234)
  t151 = (v5238 * v5234)
  t152 = (v5249 >> 0x3c)
  t153 = (v5258 >> 0x20)
  t154 = (v5260 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
  t155 = (v5267 ^ v5245)
  t156 = (v5274 * v5234)
  t157 = (v5281 ^ v5163)
  t158 = (v5292 ^ v5285)
  t159 = (v5301 * v5012)
  t160 = (v5080 + v5303)
  t161 = (v5337 - v5329)
  t162 = (v5294 | v5227)
  t163 = concat(extract<63:8>(v5227), ((v5369 == 1) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v5227), 0x0)
  t165 = (v5395 ^ v5380)
  t166 = (v5397 * v5380)
  t167 = (v5408 >> 0x3c)
  t168 = (v5417 >> 0x20)
  t169 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
  t170 = (v5426 ^ v5404)
  t171 = (v5433 * v5380)
  t172 = (v5440 ^ v5163)
  t173 = concat(0x0, ((v5466 == 1) ? 0x1 : 0x0))
  t174 = (v5474 ^ v5472)
  t175 = (v5476 * v5472)
  t176 = (v5487 >> 0x3c)
  t177 = (v5496 >> 0x20)
  t178 = (v5498 >> (zext<64>(extract<7:0>(v5489)) & 0x3f))
  t179 = (v5505 ^ v5483)
  t180 = (v5534 * v5472)
  t181 = (v5541 ^ v5163)
  t182 = (v5563 - v5329)
  t183 = (v5623 + v5573)
  t184 = (v5658 - v5650)
  t185 = (v5994 - v5329)
  t186 = (v6033 + v6025)
  t187 = (v4849 + v5061)
  t188 = (v6043 + v5303)
  t189 = (v6075 + v6067)
  t190 = (v6141 - v6143)
  t191 = (v6145 + v6134)
  t192 = (v6161 + v6153)
  t193 = (v6171 | v4813)
  t194 = (v6173 * v6163)
  t195 = (v6180 + v6143)
  t196 = -(v6184)
  t197 = zext<?>(v6310)
  t198 = zext<?>(v6313)
  t199 = zext<?>(v6321)
  t200 = zext<?>(v6332)
  t201 = zext<?>(v6337)
  t202 = zext<?>(v6345)
  t203 = zext<?>(v6354)
  t204 = zext<?>(v6357)
  t205 = zext<?>(v6366)
  t206 = (v6376 >> 0x1e)
  t207 = (v6385 >> 0x1d)
  t208 = zext<?>(v6394)
  t209 = concat(0x0, ((v6411 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6436)
  t212 = zext<?>(v6447)
  t213 = zext<?>(v6452)
  t214 = zext<?>(v6461)
  t215 = (v6462 << 0x1e)
  t216 = (v6367 | v6472)
  t217 = zext<?>(v6486)
  t218 = zext<?>(v6494)
  t219 = (v6502 >> 0x3c)
  t220 = (v6308 >> 0x3b)
  t221 = concat(extract<63:8>(v6511), (extract<7:0>(v6511) & 0x8))
  t222 = concat(0x8ea1b, ((v6527 == 1) ? 0x1 : 0x0))
  t223 = concat(extract<63:8>(v6437), ((v6540 == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, (((v6411 == 1) ? 0x1 : 0x0) & ((v6540 == 1) ? 0x1 : 0x0)))
  t225 = concat(0x0, ((((v6411 == 1) ? 0x1 : 0x0) & ((v6540 == 1) ? 0x1 : 0x0)) | ((v6527 == 1) ? 0x1 : 0x0)))
  t226 = concat(extract<63:8>(v6487), (((~(v6560) & ~(v6564)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v6568)
  t228 = zext<?>(v6577)
  t229 = concat(0x8ea1b, ((v6591 == 1) ? 0x1 : 0x0))
  t230 = concat(0x0, ((((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0) & ((v6591 == 1) ? 0x1 : 0x0)))
  t231 = concat(0x0, (((((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0) & ((v6591 == 1) ? 0x1 : 0x0)) | (((~(v6560) & ~(v6564)) == 1) ? 0x1 : 0x0)))
  t232 = concat(0x0, ((((((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0) & ((v6591 == 1) ? 0x1 : 0x0)) | (((~(v6560) & ~(v6564)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6511) & 0x8)))
  t233 = concat(0x0, (((((v6411 == 1) ? 0x1 : 0x0) & ((v6540 == 1) ? 0x1 : 0x0)) | ((v6527 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6504)))
  t234 = concat(0x0, ((((((v6411 == 1) ? 0x1 : 0x0) & ((v6540 == 1) ? 0x1 : 0x0)) | ((v6527 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6504)) - ((((((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0) & ((v6591 == 1) ? 0x1 : 0x0)) | (((~(v6560) & ~(v6564)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6511) & 0x8))))
  t235 = concat(0x0, (((((((v6411 == 1) ? 0x1 : 0x0) & ((v6540 == 1) ? 0x1 : 0x0)) | ((v6527 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6504)) - ((((((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0) & ((v6591 == 1) ? 0x1 : 0x0)) | (((~(v6560) & ~(v6564)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6511) & 0x8))) + 0xc))
  t236 = zext<?>(v6641)
  t237 = (v6642 << 0x3c)
  t238 = (v6479 & v6651)
  t239 = (v6653 - v6660)
  t240 = (v6662 + v6644)
  t241 = (v6693 - v6660)
  t242 = (v6744 - v6751)
  t243 = (v6761 + v6753)
  t244 = zext<?>(v6789)
  t245 = zext<?>(v6797)
  t246 = zext<?>(v6810)
  t247 = zext<?>(v6815)
  t248 = zext<?>(v6823)
  t249 = (v6838 >> 0x1e)
  t250 = zext<?>(v6847)
  t251 = zext<?>(v6850)
  t252 = zext<?>(v6867)
  t253 = zext<?>(v6870)
  t254 = concat(0x0, (((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v6939)
  t256 = zext<?>(v6955)
  t257 = zext<?>(v6964)
  t258 = (v6956 << 0x1e)
  t259 = (v6787 >> 0x3c)
  t260 = concat(0x0, extract<7:0>(v6993))
  t261 = concat(extract<63:8>(v6851), 0x1)
  t262 = concat(extract<63:8>(v6940), (((~(v7052) & ~(v7056)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v7060)
  t264 = zext<?>(v7069)
  t265 = concat(0x0, ((v7083 == 1) ? 0x1 : 0x0))
  t266 = concat(0x0, ((((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0) & ((v7083 == 1) ? 0x1 : 0x0)))
  t267 = concat(0x0, (((((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0) & ((v7083 == 1) ? 0x1 : 0x0)) | (((~(v7052) & ~(v7056)) == 1) ? 0x1 : 0x0)))
  t268 = concat(0x0, ((((((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0) & ((v7083 == 1) ? 0x1 : 0x0)) | (((~(v7052) & ~(v7056)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6993)))
  t269 = concat(0x0, (extract<7:0>(v6993) - ((((((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0) & ((v7083 == 1) ? 0x1 : 0x0)) | (((~(v7052) & ~(v7056)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6993))))
  t270 = (v6979 & v7133)
  t271 = zext<?>(v7143)
  t272 = (v7144 << 0x3c)
  t273 = (v7135 - v6775)
  t274 = (v7153 + v7146)
  t275 = concat(extract<63:8>(v7146), 0x54)
  t276 = (v7205 | v4853)
  t277 = concat(extract<63:8>(v7242), ((v7212 == 0) ? 0x1 : 0x0))
  t278 = concat(0x0, (0x54 & ((v7212 == 0) ? 0x1 : 0x0)))
  t279 = zext<?>(v7283)
  t280 = (v7299 * v7288)
  t281 = (v7313 - v7307)
  t282 = (v7333 + v7297)
  t283 = -(v7360)
  t284 = (v7397 - v7395)
  t285 = (v7409 * v7399)
  t286 = (v7416 + v7395)
  t287 = (v7428 - v7420)
  t288 = -(v7420)
  t289 = (v7512 + v5041)
  t290 = (v7502 + v5545)
  t291 = (v7520 * v7407)
  t292 = (v7528 - v7536)
  t293 = (v7550 + v7548)
  t294 = (v7536 + v7493)
  t295 = (v7568 + v7560)
  t296 = (v7607 + v5061)
  t297 = (v7650 * v7407)
  t298 = (v7644 - v7658)
  t299 = (v7670 + v7662)
  t300 = (v7692 + v7684)
  t301 = (v7714 + v7706)
  t302 = (v7738 + v7736)
  t303 = (v7752 + v7658)
  t304 = (v7800 + v7792)
  t305 = (v7802 + v7216)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2050)
  t314 = extract<55:48>(v2050)
  t315 = extract<47:40>(v2050)
  t316 = extract<39:32>(v2050)
  t317 = extract<31:24>(v2050)
  t318 = extract<23:16>(v2050)
  t319 = extract<15:8>(v2050)
  t320 = extract<63:56>(v2054)
  t321 = extract<55:48>(v2054)
  t322 = extract<47:40>(v2054)
  t323 = extract<39:32>(v2054)
  t324 = extract<31:24>(v2054)
  t325 = extract<23:16>(v2054)
  t326 = extract<15:8>(v2054)
  t327 = extract<63:56>(v2058)
  t328 = extract<55:48>(v2058)
  t329 = extract<47:40>(v2058)
  t330 = extract<39:32>(v2058)
  t331 = extract<31:24>(v2058)
  t332 = extract<23:16>(v2058)
  t333 = extract<15:8>(v2058)
  t334 = extract<63:56>(v2056)
  t335 = extract<55:48>(v2056)
  t336 = extract<47:40>(v2056)
  t337 = extract<39:32>(v2056)
  t338 = extract<31:24>(v2056)
  t339 = extract<23:16>(v2056)
  t340 = extract<15:8>(v2056)
  t341 = extract<63:56>(v2051)
  t342 = extract<55:48>(v2051)
  t343 = extract<47:40>(v2051)
  t344 = extract<39:32>(v2051)
  t345 = extract<31:24>(v2051)
  t346 = extract<23:16>(v2051)
  t347 = extract<15:8>(v2051)
  t348 = extract<63:56>(v2053)
  t349 = extract<55:48>(v2053)
  t350 = extract<47:40>(v2053)
  t351 = extract<39:32>(v2053)
  t352 = extract<31:24>(v2053)
  t353 = extract<23:16>(v2053)
  t354 = extract<15:8>(v2053)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v2403)
  t370 = extract<55:48>(v2403)
  t371 = extract<47:40>(v2403)
  t372 = extract<39:32>(v2403)
  t373 = extract<31:24>(v2403)
  t374 = extract<23:16>(v2403)
  t375 = extract<15:8>(v2403)
  t376 = extract<63:56>(v2059)
  t377 = extract<55:48>(v2059)
  t378 = extract<47:40>(v2059)
  t379 = extract<39:32>(v2059)
  t380 = extract<31:24>(v2059)
  t381 = extract<23:16>(v2059)
  t382 = extract<15:8>(v2059)
  t383 = extract<63:56>(v2049)
  t384 = extract<55:48>(v2049)
  t385 = extract<47:40>(v2049)
  t386 = extract<39:32>(v2049)
  t387 = extract<31:24>(v2049)
  t388 = extract<23:16>(v2049)
  t389 = extract<15:8>(v2049)
  t390 = extract<63:56>(v2805)
  t391 = extract<55:48>(v2805)
  t392 = extract<47:40>(v2805)
  t393 = extract<39:32>(v2805)
  t394 = extract<31:24>(v2805)
  t395 = extract<23:16>(v2805)
  t396 = extract<15:8>(v2805)
  t397 = extract<63:56>(v2818)
  t398 = extract<55:48>(v2818)
  t399 = extract<47:40>(v2818)
  t400 = extract<39:32>(v2818)
  t401 = extract<31:24>(v2818)
  t402 = extract<23:16>(v2818)
  t403 = extract<15:8>(v2818)
  t404 = extract<63:56>(v2833)
  t405 = extract<55:48>(v2833)
  t406 = extract<47:40>(v2833)
  t407 = extract<39:32>(v2833)
  t408 = extract<31:24>(v2833)
  t409 = extract<23:16>(v2833)
  t410 = extract<15:8>(v2833)
  t411 = extract<63:56>(v2938)
  t412 = extract<55:48>(v2938)
  t413 = extract<47:40>(v2938)
  t414 = extract<39:32>(v2938)
  t415 = extract<31:24>(v2938)
  t416 = extract<23:16>(v2938)
  t417 = extract<15:8>(v2938)
  t418 = extract<63:56>(v2964)
  t419 = extract<55:48>(v2964)
  t420 = extract<47:40>(v2964)
  t421 = extract<39:32>(v2964)
  t422 = extract<31:24>(v2964)
  t423 = extract<23:16>(v2964)
  t424 = extract<15:8>(v2964)
  t425 = extract<63:56>(v2977)
  t426 = extract<55:48>(v2977)
  t427 = extract<47:40>(v2977)
  t428 = extract<39:32>(v2977)
  t429 = extract<31:24>(v2977)
  t430 = extract<23:16>(v2977)
  t431 = extract<15:8>(v2977)
  t432 = extract<31:0>(v2057)
  t433 = extract<63:56>(v2991)
  t434 = extract<55:48>(v2991)
  t435 = extract<47:40>(v2991)
  t436 = extract<39:32>(v2991)
  t437 = extract<63:56>(v3004)
  t438 = extract<55:48>(v3004)
  t439 = extract<47:40>(v3004)
  t440 = extract<39:32>(v3004)
  t441 = extract<31:24>(v3004)
  t442 = extract<23:16>(v3004)
  t443 = extract<15:8>(v3004)
  t444 = extract<63:56>(v3019)
  t445 = extract<55:48>(v3019)
  t446 = extract<47:40>(v3019)
  t447 = extract<39:32>(v3019)
  t448 = extract<31:24>(v3019)
  t449 = extract<23:16>(v3019)
  t450 = extract<15:8>(v3019)
  t451 = extract<31:0>(v3017)
  t452 = extract<31:0>(v2846)
  t453 = (v3259 & 0x3fffffff)
  t454 = (v3270 + 0x8)
  t455 = (v3273 & 0x3fffffff)
  t456 = -(v3262)
  t457 = (extract<31:0>(v3294) + extract<31:0>(v3347))
  t458 = (v3349 & 0x3fffffff)
  t459 = (v3282 - 0x8)
  t460 = (v3349 + extract<31:0>(v3391))
  t461 = -(v3368)
  t462 = (v3393 & 0x3fffffff)
  t463 = (((((v3385 == 1) ? 0x1 : 0x0) & ((v3478 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3418)) + (((((~(v3341) & ~(v3345)) == 1) ? 0x1 : 0x0) & ((v3455 == 1) ? 0x1 : 0x0)) | (((~(v3442) & ~(v3446)) == 1) ? 0x1 : 0x0)))
  t464 = zext<?>(v3505)
  t465 = (v4573 - v4580)
  t466 = (extract<31:0>(v4597) & extract<31:0>(v4520))
  t467 = extract<63:56>(v4853)
  t468 = extract<55:48>(v4853)
  t469 = extract<47:40>(v4853)
  t470 = extract<39:32>(v4853)
  t471 = extract<31:24>(v4853)
  t472 = extract<23:16>(v4853)
  t473 = extract<15:8>(v4853)
  t474 = extract<63:56>(v4947)
  t475 = extract<55:48>(v4947)
  t476 = extract<47:40>(v4947)
  t477 = extract<39:32>(v4947)
  t478 = extract<31:24>(v4947)
  t479 = extract<23:16>(v4947)
  t480 = extract<15:8>(v4947)
  t481 = (0x1 & ((v4858 == 1) ? 0x1 : 0x0))
  t482 = zext<?>(v5007)
  t483 = (extract<31:0>(v4967) & v5008)
  t484 = extract<63:56>(v5012)
  t485 = extract<55:48>(v5012)
  t486 = extract<47:40>(v5012)
  t487 = extract<39:32>(v5012)
  t488 = extract<31:24>(v5011)
  t489 = extract<23:16>(v5011)
  t490 = extract<15:8>(v5011)
  t491 = extract<63:56>(v5041)
  t492 = extract<55:48>(v5041)
  t493 = extract<47:40>(v5041)
  t494 = extract<39:32>(v5041)
  t495 = extract<31:24>(v5041)
  t496 = extract<23:16>(v5041)
  t497 = extract<15:8>(v5041)
  t498 = extract<63:56>(v5061)
  t499 = extract<55:48>(v5061)
  t500 = extract<47:40>(v5061)
  t501 = extract<39:32>(v5061)
  t502 = extract<31:24>(v5061)
  t503 = extract<23:16>(v5061)
  t504 = extract<15:8>(v5061)
  t505 = extract<63:56>(v5303)
  t506 = extract<55:48>(v5303)
  t507 = extract<47:40>(v5303)
  t508 = extract<39:32>(v5303)
  t509 = extract<31:24>(v5303)
  t510 = extract<23:16>(v5303)
  t511 = extract<15:8>(v5303)
  t512 = extract<63:56>(v5108)
  t513 = extract<55:48>(v5108)
  t514 = extract<47:40>(v5108)
  t515 = extract<39:32>(v5108)
  t516 = extract<31:24>(v5108)
  t517 = extract<23:16>(v5108)
  t518 = extract<15:8>(v5108)
  t519 = (v5444 - v5451)
  t520 = extract<63:56>(v5545)
  t521 = extract<55:48>(v5545)
  t522 = extract<47:40>(v5545)
  t523 = extract<39:32>(v5545)
  t524 = extract<31:24>(v5545)
  t525 = extract<23:16>(v5545)
  t526 = extract<15:8>(v5545)
  t527 = extract<63:56>(v6102)
  t528 = extract<55:48>(v6102)
  t529 = extract<47:40>(v6102)
  t530 = extract<39:32>(v6102)
  t531 = extract<31:24>(v6102)
  t532 = extract<23:16>(v6102)
  t533 = extract<15:8>(v6102)
  t534 = extract<63:56>(v6289)
  t535 = extract<55:48>(v6289)
  t536 = extract<47:40>(v6289)
  t537 = extract<39:32>(v6289)
  t538 = extract<31:24>(v6289)
  t539 = extract<23:16>(v6289)
  t540 = extract<15:8>(v6289)
  t541 = extract<31:0>(v6308)
  t542 = (v6310 & 0x168d9d19)
  t543 = (v6313 + v6313)
  t544 = extract<31:0>((v6308 + v6330))
  t545 = (v6332 & 0x3fffffff)
  t546 = -(v6321)
  t547 = extract<31:0>((v6308 + v6346))
  t548 = (v6354 + 0x368d9d19)
  t549 = (v6357 & 0x3fffffff)
  t550 = (extract<31:0>(v6387) & 0x11d43797)
  t551 = (v6337 - 0x368d9d19)
  t552 = (v6366 - v6337)
  t553 = (extract<31:0>(v6378) + extract<31:0>(v6417))
  t554 = extract<31:0>((v6437 + v6445))
  t555 = (v6447 - v6394)
  t556 = (v6452 - extract<31:0>(v6434))
  t557 = (v6447 & 0x3fffffff)
  t558 = (v6461 & 0x3fffffff)
  t559 = (v6486 - 0x8ea1bcb)
  t560 = (v6436 & 0x3fffffff)
  t561 = (v6494 - v6486)
  t562 = (v6394 + extract<31:0>(v6434))
  t563 = -(v6568)
  t564 = (v6577 & 0x3fffffff)
  t565 = (((((((v6411 == 1) ? 0x1 : 0x0) & ((v6540 == 1) ? 0x1 : 0x0)) | ((v6527 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6504)) - ((((((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0) & ((v6591 == 1) ? 0x1 : 0x0)) | (((~(v6560) & ~(v6564)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6511) & 0x8))) + 0xc)
  t566 = zext<?>(v6640)
  t567 = extract<63:56>(v6723)
  t568 = extract<55:48>(v6723)
  t569 = extract<47:40>(v6723)
  t570 = extract<39:32>(v6723)
  t571 = extract<31:24>(v6723)
  t572 = extract<23:16>(v6723)
  t573 = extract<15:8>(v6723)
  t574 = extract<31:0>(v6787)
  t575 = (v6810 & 0x3fffffff)
  t576 = (v6797 & 0x3fffffff)
  t577 = extract<31:0>(v6840)
  t578 = (v6847 & 0x3fffffff)
  t579 = -(v6823)
  t580 = (v6867 & 0x3fffffff)
  t581 = -(extract<31:0>(v6910))
  t582 = (0x3fffffff & v6955)
  t583 = (v6964 - v6939)
  t584 = (v6870 + extract<31:0>(v6910))
  t585 = -(v7060)
  t586 = (v7069 & 0x3fffffff)
  t587 = (extract<7:0>(v6993) - ((((((~(v6904) & ~(v6908)) == 1) ? 0x1 : 0x0) & ((v7083 == 1) ? 0x1 : 0x0)) | (((~(v7052) & ~(v7056)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6993)))
  t588 = zext<?>(v7142)
  t589 = extract<63:56>(v7216)
  t590 = extract<55:48>(v7216)
  t591 = extract<47:40>(v7216)
  t592 = extract<39:32>(v7216)
  t593 = extract<31:24>(v7216)
  t594 = extract<23:16>(v7216)
  t595 = extract<15:8>(v7216)
  t596 = extract<63:56>(v7229)
  t597 = extract<55:48>(v7229)
  t598 = extract<47:40>(v7229)
  t599 = extract<39:32>(v7229)
  t600 = extract<31:24>(v7229)
  t601 = extract<23:16>(v7229)
  t602 = extract<15:8>(v7229)
  t603 = extract<63:56>(v7242)
  t604 = extract<55:48>(v7242)
  t605 = extract<47:40>(v7242)
  t606 = extract<39:32>(v7242)
  t607 = extract<31:24>(v7242)
  t608 = extract<23:16>(v7242)
  t609 = extract<15:8>(v7242)
  t610 = extract<63:56>(v7175)
  t611 = extract<55:48>(v7175)
  t612 = extract<47:40>(v7175)
  t613 = extract<39:32>(v7175)
  t614 = extract<31:24>(v7175)
  t615 = extract<23:16>(v7175)
  t616 = extract<15:8>(v7175)
  t617 = (0x54 & ((v7212 == 0) ? 0x1 : 0x0))
  t618 = zext<?>(v7282)
  t619 = extract<63:56>(v7341)
  t620 = extract<55:48>(v7341)
  t621 = extract<47:40>(v7341)
  t622 = extract<39:32>(v7341)
  t623 = extract<31:24>(v7341)
  t624 = extract<23:16>(v7341)
  t625 = extract<15:8>(v7341)
  t626 = extract<63:56>(v7376)
  t627 = extract<55:48>(v7376)
  t628 = extract<47:40>(v7376)
  t629 = extract<39:32>(v7376)
  t630 = extract<31:24>(v7376)
  t631 = extract<23:16>(v7376)
  t632 = extract<15:8>(v7376)
  t633 = extract<63:56>(v7472)
  t634 = extract<55:48>(v7472)
  t635 = extract<47:40>(v7472)
  t636 = extract<39:32>(v7472)
  t637 = extract<31:24>(v7472)
  t638 = extract<23:16>(v7472)
  t639 = extract<15:8>(v7472)
  t640 = extract<63:56>(v7584)
  t641 = extract<55:48>(v7584)
  t642 = extract<47:40>(v7584)
  t643 = extract<39:32>(v7584)
  t644 = extract<31:24>(v7584)
  t645 = extract<23:16>(v7584)
  t646 = extract<15:8>(v7584)
  t647 = extract<63:56>(v7615)
  t648 = extract<55:48>(v7615)
  t649 = extract<47:40>(v7615)
  t650 = extract<39:32>(v7615)
  t651 = extract<31:24>(v7615)
  t652 = extract<23:16>(v7615)
  t653 = extract<15:8>(v7615)
  t654 = extract<7:0>(v7876)
  t655 = (0x2 * extract<7:0>(v7876))
  t656 = (0x3 * extract<7:0>(v7876))
  t657 = (0x4 * extract<7:0>(v7876))
  t658 = (0x5 * extract<7:0>(v7876))
  t659 = (0x6 * extract<7:0>(v7876))
  t660 = (0x7 * extract<7:0>(v7876))
  t661 = (0x8 * extract<7:0>(v7876))
  t662 = (0x9 * extract<7:0>(v7876))
  t663 = (0xa * extract<7:0>(v7876))
  t664 = (0xb * extract<7:0>(v7876))
  t665 = (0xc * extract<7:0>(v7876))
  t666 = (0xd * extract<7:0>(v7876))
  t667 = (0xe * extract<7:0>(v7876))
  t668 = (0xf * extract<7:0>(v7876))
  t669 = (0x10 * extract<7:0>(v7876))
  t670 = (0x11 * extract<7:0>(v7876))
  t671 = (0x12 * extract<7:0>(v7876))
  t672 = (0x13 * extract<7:0>(v7876))
  t673 = (0x14 * extract<7:0>(v7876))
  t674 = (0x15 * extract<7:0>(v7876))
  t675 = (0x16 * extract<7:0>(v7876))
  t676 = (0x17 * extract<7:0>(v7876))
  t677 = (0x18 * extract<7:0>(v7876))
  t678 = (0x19 * extract<7:0>(v7876))
  t679 = (0x1a * extract<7:0>(v7876))
  t680 = (0x1b * extract<7:0>(v7876))
  t681 = (0x1c * extract<7:0>(v7876))
  t682 = (0x1d * extract<7:0>(v7876))
  t683 = (0x1e * extract<7:0>(v7876))
  t684 = (0x1f * extract<7:0>(v7876))
  t685 = (0x20 * extract<7:0>(v7876))
  t686 = (0x21 * extract<7:0>(v7876))
  t687 = (0x22 * extract<7:0>(v7876))
  t688 = (0x23 * extract<7:0>(v7876))
  t689 = (0x24 * extract<7:0>(v7876))
  t690 = (0x25 * extract<7:0>(v7876))
  t691 = (0x26 * extract<7:0>(v7876))
  t692 = (0x27 * extract<7:0>(v7876))
  t693 = (0x28 * extract<7:0>(v7876))
  t694 = (0x29 * extract<7:0>(v7876))
  t695 = (0x2a * extract<7:0>(v7876))
  t696 = (0x2b * extract<7:0>(v7876))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426f91af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e81729: mov rbp, rsp
    rbp = v2770;

    // 0x140e81733: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e8173e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e81747: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e81755: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140e81761: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e81769: mov r8, r12
    r8 = v2673;

    // 0x140e81773: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140e8178f: mov r9, qword ptr [r8 + 0xa8]
    r9 = v2315;

    // 0x140e817bd: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x140e817cc: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x140e817da: mov r10, qword ptr [r8 + 0xf0]
    r10 = v2406;

    // 0x140e817e5: mov rsi, qword ptr [r8 + 0xf8]
    rsi = v2053;

    // 0x140e817f3: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x140e81801: mov esi, dword ptr [r8 + 0x120]
    rsi = t1;

    // 0x140e8180f: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x140e8181a: mov r13, qword ptr [r8 + 0x158]
    r13 = v2059;

    // 0x140e81821: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2049;

    // 0x140e8183d: mov rdi, rcx
    rdi = v2831;

    // 0x140e8184e: mov r8, rdi
    r8 = v3073;

    // 0x140e81882: add rsi, rcx
    rsi = v3146;

    // 0x140e8189b: mov r8d, r13d
    r8 = t2;

    // 0x140e818a5: mov r10, r13
    r10 = v3017;

    // 0x140e818a8: shr r10, cl
    r10 = t3;

    // 0x140e818b6: add r10, rdi
    r10 = v3228;

    // 0x140e818b9: add r10, rsi
    r10 = v3201;

    // 0x140e818c6: lea r11d, [rdx + r10]
    r11 = t4;

    // 0x140e818ca: and r11d, eax
    r11 = t5;

    // 0x140e818cd: lea ecx, [r10 + rdx]
    rcx = t6;

    // 0x140e818d1: add ecx, 8
    rcx = t7;

    // 0x140e818d4: and ecx, eax
    rcx = t8;

    // 0x140e818dc: mov r8, rdx
    r8 = v2846;

    // 0x140e818df: shr r8, 0x1e
    r8 = t9;

    // 0x140e818e3: mov rdi, r10
    rdi = v3240;

    // 0x140e818e6: mov rax, r10
    rax = v3240;

    // 0x140e818ff: seta sil
    rsi = t10;

    // 0x140e81903: add r8d, esi
    r8 = t11;

    // 0x140e81906: add edi, r8d
    rdi = t11;

    // 0x140e81909: mov r11d, edi
    r11 = t11;

    // 0x140e8190c: and r11d, r14d
    r11 = t12;

    // 0x140e81914: setb bl
    rbx = t13;

    // 0x140e81917: add edi, ebx
    rdi = t14;

    // 0x140e81919: mov r14, rdi
    r14 = v3394;

    // 0x140e8191c: shl r14, 0x1e
    r14 = t15;

    // 0x140e81920: or rcx, r14
    rcx = t16;

    // 0x140e81923: shr rdx, 0x3c
    rdx = t17;

    // 0x140e8192b: add al, dl
    rax = t18;

    // 0x140e81930: seta dl
    rdx = t19;

    // 0x140e8193a: sete r8b
    r8 = t20;

    // 0x140e8193e: and sil, r8b
    rsi = t21;

    // 0x140e81941: or sil, dl
    rsi = t22;

    // 0x140e8194a: sete dl
    rdx = t23;

    // 0x140e8194d: and bl, dl
    rbx = t24;

    // 0x140e8194f: add bl, al
    rbx = t25;

    // 0x140e81951: add bl, sil
    rbx = t26;

    // 0x140e81954: movzx edx, bl
    rdx = t27;

    // 0x140e81957: shl rdx, 0x3c
    rdx = t28;

    // 0x140e81965: and rcx, rax
    rcx = t29;

    // 0x140e8196f: sub rcx, rax
    rcx = t30;

    // 0x140e81972: add rcx, rdx
    rcx = t31;

    // 0x140e81975: mov r11, qword ptr [rbp - 0x38]
    r11 = v2921;

    // 0x140e81979: mov rsi, r11
    rsi = v3543;

    // 0x140e819c5: mov rbx, r15
    rbx = v2880;

    // 0x140e81a0a: mov r15, rax
    r15 = v3525;

    // 0x140e81a2e: imul r10, r8
    r10 = v3675;

    // 0x140e81a81: add r15, rdx
    r15 = v3728;

    // 0x140e81a8b: sub rcx, rdx
    rcx = v3799;

    // 0x140e81a9b: mov r9, rax
    r9 = v3851;

    // 0x140e81a9e: mov r15, qword ptr [rbp - 0x40]
    r15 = v2951;

    // 0x140e81aa2: mov rsi, r15
    rsi = v3861;

    // 0x140e81ab3: mov rax, rsi
    rax = v3865;

    // 0x140e81ab9: mov rcx, rax
    rcx = v3876;

    // 0x140e81af8: add rax, rcx
    rax = v3881;

    // 0x140e81b07: add rcx, rax
    rcx = v3978;

    // 0x140e81b17: add rsi, rsi
    rsi = v3990;

    // 0x140e81b1a: mov rdi, rcx
    rdi = v3980;

    // 0x140e81b1d: sub rcx, rsi
    rcx = v3980;

    // 0x140e81b23: mov r9, rax
    r9 = v3962;

    // 0x140e81b37: mov rsi, rax
    rsi = v3962;

    // 0x140e81b81: mov rax, r11
    rax = v3543;

    // 0x140e81ba5: sub rdx, rcx
    rdx = v4188;

    // 0x140e81bb9: add rsi, r9
    rsi = v4124;

    // 0x140e81bbc: add rsi, rcx
    rsi = v4222;

    // 0x140e81bd0: mov rax, qword ptr [rbp - 0x68]
    rax = v2818;

    // 0x140e81bd4: mov rdi, rax
    rdi = v4251;

    // 0x140e81bd7: xor rdi, rdx
    rdi = t32;

    // 0x140e81bda: imul rdi, rdx
    rdi = t33;

    // 0x140e81bde: mov rcx, rdi
    rcx = v4262;

    // 0x140e81be1: shr rcx, 0x3c
    rcx = t34;

    // 0x140e81be5: mov rsi, rdi
    rsi = v4262;

    // 0x140e81be8: shr rsi, 0x20
    rsi = t35;

    // 0x140e81bec: shr rsi, cl
    rsi = t36;

    // 0x140e81bf9: mov r11, rax
    r11 = v4251;

    // 0x140e81bfc: mov r9, rax
    r9 = v4251;

    // 0x140e81bff: xor r11, r10
    r11 = t37;

    // 0x140e81c02: imul r11, r10
    r11 = t38;

    // 0x140e81c06: mov rcx, r11
    rcx = v4304;

    // 0x140e81c09: shr rcx, 0x3c
    rcx = t39;

    // 0x140e81c0d: mov rax, r11
    rax = v4304;

    // 0x140e81c10: shr rax, 0x20
    rax = t40;

    // 0x140e81c14: shr rax, cl
    rax = t41;

    // 0x140e81c17: xor rsi, rdi
    rsi = t42;

    // 0x140e81c1a: imul rsi, rdx
    rsi = t43;

    // 0x140e81c1e: xor rax, r11
    rax = t44;

    // 0x140e81c21: imul rax, r10
    rax = t45;

    // 0x140e81c25: xor rsi, rax
    rsi = t46;

    // 0x140e81c32: add rdx, rsi
    rdx = t47;

    // 0x140e81c3f: mov rdi, r9
    rdi = v4295;

    // 0x140e81c42: xor rdi, rsi
    rdi = t48;

    // 0x140e81c45: imul rdi, rsi
    rdi = t49;

    // 0x140e81c49: mov rcx, rdi
    rcx = v4383;

    // 0x140e81c4c: shr rcx, 0x3c
    rcx = t50;

    // 0x140e81c50: mov r10, rdi
    r10 = v4383;

    // 0x140e81c53: shr r10, 0x20
    r10 = t51;

    // 0x140e81c57: shr r10, cl
    r10 = t52;

    // 0x140e81c5a: xor r10, rdi
    r10 = t53;

    // 0x140e81c5d: imul r10, rsi
    r10 = t54;

    // 0x140e81c61: xor r10, rax
    r10 = t55;

    // 0x140e81c6e: xor rdi, r10
    rdi = t56;

    // 0x140e81c7b: mov r10, r9
    r10 = v4295;

    // 0x140e81c7e: xor r10, rsi
    r10 = t57;

    // 0x140e81c81: imul r10, rsi
    r10 = t58;

    // 0x140e81c85: mov rcx, r10
    rcx = v4450;

    // 0x140e81c88: shr rcx, 0x3c
    rcx = t59;

    // 0x140e81c8c: mov r11, r10
    r11 = v4450;

    // 0x140e81c8f: shr r11, 0x20
    r11 = t60;

    // 0x140e81c93: shr r11, cl
    r11 = t61;

    // 0x140e81c96: xor r11, r10
    r11 = t62;

    // 0x140e81c99: imul r11, rsi
    r11 = t63;

    // 0x140e81c9d: xor r11, rax
    r11 = t64;

    // 0x140e81caa: xor rcx, r11
    rcx = t65;

    // 0x140e81caf: or rcx, rdi
    rcx = t66;

    // 0x140e81cb2: sete sil
    rsi = t67;

    // 0x140e81cc0: mov r10, r9
    r10 = v4295;

    // 0x140e81cc3: xor r10, rdi
    r10 = t68;

    // 0x140e81cc6: imul r10, rdi
    r10 = t69;

    // 0x140e81cca: mov rcx, r10
    rcx = v4533;

    // 0x140e81ccd: shr rcx, 0x3c
    rcx = t70;

    // 0x140e81cd1: mov r11, r10
    r11 = v4533;

    // 0x140e81cd4: shr r11, 0x20
    r11 = t71;

    // 0x140e81cd8: shr r11, cl
    r11 = t72;

    // 0x140e81cdb: xor r11, r10
    r11 = t73;

    // 0x140e81cde: imul r11, rdi
    r11 = t74;

    // 0x140e81ce2: xor r11, rax
    r11 = t75;

    // 0x140e81cf5: sete r15b
    r15 = t76;

    // 0x140e81cf9: and r15d, esi
    r15 = t77;

    // 0x140e81d06: mov rdi, r13
    rdi = v3017;

    // 0x140e81d09: xor rdi, rsi
    rdi = t78;

    // 0x140e81d0c: imul rdi, rsi
    rdi = t79;

    // 0x140e81d10: mov rcx, rdi
    rcx = v4618;

    // 0x140e81d13: shr rcx, 0x3c
    rcx = t80;

    // 0x140e81d17: mov rax, rdi
    rax = v4618;

    // 0x140e81d1a: shr rax, 0x20
    rax = t81;

    // 0x140e81d1e: shr rax, cl
    rax = t82;

    // 0x140e81d21: imul r15, rdx
    r15 = t83;

    // 0x140e81d25: xor rax, rdi
    rax = t84;

    // 0x140e81d28: imul rax, rsi
    rax = t85;

    // 0x140e81d36: mov rsi, r13
    rsi = v3017;

    // 0x140e81d39: xor rsi, rdx
    rsi = t86;

    // 0x140e81d3c: imul rsi, rdx
    rsi = t87;

    // 0x140e81d40: mov rcx, rsi
    rcx = v4673;

    // 0x140e81d43: shr rcx, 0x3c
    rcx = t88;

    // 0x140e81d47: mov rdi, rsi
    rdi = v4673;

    // 0x140e81d4a: shr rdi, 0x20
    rdi = t89;

    // 0x140e81d4e: shr rdi, cl
    rdi = t90;

    // 0x140e81d51: xor rdi, rsi
    rdi = t91;

    // 0x140e81d54: imul rdi, rdx
    rdi = t92;

    // 0x140e81d58: xor rdi, rax
    rdi = t93;

    // 0x140e81d65: xor rdx, rdi
    rdx = t94;

    // 0x140e81d72: mov rdi, r13
    rdi = v3017;

    // 0x140e81d75: xor rdi, rsi
    rdi = t95;

    // 0x140e81d78: imul rdi, rsi
    rdi = t96;

    // 0x140e81d7c: mov rcx, rdi
    rcx = v4740;

    // 0x140e81d7f: shr rcx, 0x3c
    rcx = t97;

    // 0x140e81d83: mov r10, rdi
    r10 = v4740;

    // 0x140e81d86: shr r10, 0x20
    r10 = t98;

    // 0x140e81d8a: shr r10, cl
    r10 = t99;

    // 0x140e81d8d: xor r10, rdi
    r10 = t100;

    // 0x140e81d90: imul r10, rsi
    r10 = t101;

    // 0x140e81d94: xor r10, rax
    r10 = t102;

    // 0x140e81da1: xor rcx, r10
    rcx = t103;

    // 0x140e81da4: mov r10, rcx
    r10 = v4789;

    // 0x140e81dc4: sub r9, r15
    r9 = t104;

    // 0x140e81dc7: add r9, 0x8bab3
    r9 = t105;

    // 0x140e81dce: imul r9, rsi
    r9 = v4841;

    // 0x140e81dd2: or r10, rdx
    r10 = t106;

    // 0x140e81ddc: sete dl
    rdx = t107;

    // 0x140e81de9: mov r10, r13
    r10 = v3017;

    // 0x140e81dec: xor r10, rsi
    r10 = t108;

    // 0x140e81def: imul r10, rsi
    r10 = t109;

    // 0x140e81df3: mov rcx, r10
    rcx = v4884;

    // 0x140e81df6: shr rcx, 0x3c
    rcx = t110;

    // 0x140e81dfa: mov r11, r10
    r11 = v4884;

    // 0x140e81dfd: shr r11, 0x20
    r11 = t111;

    // 0x140e81e01: shr r11, cl
    r11 = t112;

    // 0x140e81e04: xor r11, r10
    r11 = t113;

    // 0x140e81e07: imul r11, rsi
    r11 = t114;

    // 0x140e81e0b: and r8b, dl
    r8 = t115;

    // 0x140e81e0e: xor r11, rax
    r11 = t116;

    // 0x140e81e1d: xor rdx, r11
    rdx = t117;

    // 0x140e81e27: sete cl
    rcx = t118;

    // 0x140e81e2a: mov rdi, rcx
    rdi = v4965;

    // 0x140e81e37: xor r13, rdx
    r13 = t119;

    // 0x140e81e3a: imul r13, rdx
    r13 = t120;

    // 0x140e81e3e: mov rcx, r13
    rcx = v4978;

    // 0x140e81e41: shr rcx, 0x3c
    rcx = t121;

    // 0x140e81e45: mov rsi, r13
    rsi = v4978;

    // 0x140e81e48: shr rsi, 0x20
    rsi = t122;

    // 0x140e81e4c: shr rsi, cl
    rsi = t123;

    // 0x140e81e4f: movzx ecx, r8b
    rcx = t124;

    // 0x140e81e53: and edi, ecx
    rdi = t125;

    // 0x140e81e59: xor rsi, r13
    rsi = t126;

    // 0x140e81e5c: imul rsi, rdx
    rsi = t127;

    // 0x140e81e60: xor rsi, rax
    rsi = t128;

    // 0x140e81e6a: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x140e81e71: add rax, r15
    rax = t129;

    // 0x140e81e78: add r15, r9
    r15 = t130;

    // 0x140e81e7b: mov rdx, rsi
    rdx = v5041;

    // 0x140e81e7e: sub rdx, r15
    rdx = t131;

    // 0x140e81e8b: imul rax, qword ptr [rbp - 0x88]
    rax = t132;

    // 0x140e81e9d: mov r8, rax
    r8 = v5100;

    // 0x140e81ea0: mov r11, rax
    r11 = v5100;

    // 0x140e81ea3: xor r8, rsi
    r8 = t133;

    // 0x140e81ea6: imul r8, rsi
    r8 = t134;

    // 0x140e81eaa: mov rcx, r8
    rcx = v5117;

    // 0x140e81ead: shr rcx, 0x3c
    rcx = t135;

    // 0x140e81eb1: mov rax, r8
    rax = v5117;

    // 0x140e81eb4: shr rax, 0x20
    rax = t136;

    // 0x140e81eb8: shr rax, cl
    rax = t137;

    // 0x140e81ec5: add rbx, rdx
    rbx = t138;

    // 0x140e81ec8: xor rax, r8
    rax = t139;

    // 0x140e81ecb: imul rax, rsi
    rax = t140;

    // 0x140e81ed9: mov rsi, r11
    rsi = v5108;

    // 0x140e81edc: xor rsi, rdx
    rsi = t141;

    // 0x140e81edf: imul rsi, rdx
    rsi = t142;

    // 0x140e81ee3: mov rcx, rsi
    rcx = v5178;

    // 0x140e81ee6: shr rcx, 0x3c
    rcx = t143;

    // 0x140e81eea: mov r8, rsi
    r8 = v5178;

    // 0x140e81eed: shr r8, 0x20
    r8 = t144;

    // 0x140e81ef1: shr r8, cl
    r8 = t145;

    // 0x140e81ef4: xor r8, rsi
    r8 = t146;

    // 0x140e81ef7: imul r8, rdx
    r8 = t147;

    // 0x140e81efb: xor r8, rax
    r8 = t148;

    // 0x140e81f08: xor rdx, r8
    rdx = t149;

    // 0x140e81f15: mov r8, r11
    r8 = v5108;

    // 0x140e81f18: xor r8, rsi
    r8 = t150;

    // 0x140e81f1b: imul r8, rsi
    r8 = t151;

    // 0x140e81f1f: mov rcx, r8
    rcx = v5245;

    // 0x140e81f22: shr rcx, 0x3c
    rcx = t152;

    // 0x140e81f26: mov r10, r8
    r10 = v5245;

    // 0x140e81f29: shr r10, 0x20
    r10 = t153;

    // 0x140e81f2d: shr r10, cl
    r10 = t154;

    // 0x140e81f30: xor r10, r8
    r10 = t155;

    // 0x140e81f33: imul r10, rsi
    r10 = t156;

    // 0x140e81f37: xor r10, rax
    r10 = t157;

    // 0x140e81f44: xor rcx, r10
    rcx = t158;

    // 0x140e81f47: mov rsi, rbx
    rsi = v5148;

    // 0x140e81f4a: imul rsi, rdi
    rsi = t159;

    // 0x140e81f55: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3753;

    // 0x140e81f5c: add r15, rsi
    r15 = t160;

    // 0x140e81f69: sub r8, r15
    r8 = t161;

    // 0x140e81f77: or rcx, rdx
    rcx = t162;

    // 0x140e81f7a: sete dl
    rdx = t163;

    // 0x140e81f7d: and dl, dil
    rdx = t164;

    // 0x140e81f8a: mov rdi, r11
    rdi = v5108;

    // 0x140e81f94: mov r10, r11
    r10 = v5108;

    // 0x140e81f97: xor r10, rsi
    r10 = t165;

    // 0x140e81f9a: imul r10, rsi
    r10 = t166;

    // 0x140e81f9e: mov rcx, r10
    rcx = v5404;

    // 0x140e81fa1: shr rcx, 0x3c
    rcx = t167;

    // 0x140e81fa5: mov r11, r10
    r11 = v5404;

    // 0x140e81fa8: shr r11, 0x20
    r11 = t168;

    // 0x140e81fac: shr r11, cl
    r11 = t169;

    // 0x140e81faf: xor r11, r10
    r11 = t170;

    // 0x140e81fb2: imul r11, rsi
    r11 = t171;

    // 0x140e81fb6: xor r11, rax
    r11 = t172;

    // 0x140e81fc8: sete sil
    rsi = t173;

    // 0x140e81fcc: mov r11, rsi
    r11 = v5468;

    // 0x140e81fd9: mov r10, rdi
    r10 = v5382;

    // 0x140e81fdc: xor r10, rsi
    r10 = t174;

    // 0x140e81fdf: imul r10, rsi
    r10 = t175;

    // 0x140e81fe3: mov rcx, r10
    rcx = v5483;

    // 0x140e81fe6: shr rcx, 0x3c
    rcx = t176;

    // 0x140e81fea: mov rbx, r10
    rbx = v5483;

    // 0x140e81fed: shr rbx, 0x20
    rbx = t177;

    // 0x140e81ff1: shr rbx, cl
    rbx = t178;

    // 0x140e81ffa: mov rdi, r11
    rdi = v5514;

    // 0x140e82001: xor rbx, r10
    rbx = t179;

    // 0x140e82004: imul rbx, rsi
    rbx = t180;

    // 0x140e82008: xor rbx, rax
    rbx = t181;

    // 0x140e82012: mov rdx, rbx
    rdx = v5545;

    // 0x140e82015: sub rdx, r15
    rdx = t182;

    // 0x140e82018: sub rdx, r8
    rdx = v5565;

    // 0x140e82025: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3698;

    // 0x140e8202c: mov r11, r14
    r11 = v5583;

    // 0x140e8202f: xor r11, r10
    r11 = v5581;

    // 0x140e82036: mov rcx, r11
    rcx = v5594;

    // 0x140e8203d: mov rax, r11
    rax = v5594;

    // 0x140e82051: add r13, rdx
    r13 = t183;

    // 0x140e82060: add rcx, r15
    rcx = v5329;

    // 0x140e8206d: sub rdi, rcx
    rdi = t184;

    // 0x140e82081: mov r11, r14
    r11 = v5583;

    // 0x140e82084: xor r11, r10
    r11 = v5679;

    // 0x140e8208b: mov rcx, r11
    rcx = v5690;

    // 0x140e82092: mov rdx, r11
    rdx = v5690;

    // 0x140e820b0: mov r11, r14
    r11 = v5583;

    // 0x140e820b3: xor r11, r10
    r11 = v5737;

    // 0x140e820ba: mov rcx, r11
    rcx = v5748;

    // 0x140e820c1: mov rbx, r11
    rbx = v5748;

    // 0x140e820f2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3621;

    // 0x140e82115: mov r11, r14
    r11 = v5583;

    // 0x140e82118: xor r11, r10
    r11 = v5850;

    // 0x140e8211f: mov rcx, r11
    rcx = v5861;

    // 0x140e82126: mov rbx, r11
    rbx = v5861;

    // 0x140e8212d: shr rbx, cl
    rbx = v5876;

    // 0x140e8215a: mov r11, r14
    r11 = v5583;

    // 0x140e8215d: xor r11, r10
    r11 = v5934;

    // 0x140e82164: mov rcx, r11
    rcx = v5945;

    // 0x140e8216b: mov rbx, r11
    rbx = v5945;

    // 0x140e82184: sub rbx, r15
    rbx = t185;

    // 0x140e82187: sub rbx, r8
    rbx = v6001;

    // 0x140e8218a: sub rbx, r13
    rbx = v6009;

    // 0x140e8218d: sub rbx, rdi
    rbx = v6017;

    // 0x140e8219a: add rax, rbx
    rax = t186;

    // 0x140e8219d: add r9, qword ptr [rbp - 0x78]
    r9 = t187;

    // 0x140e821a1: add r9, qword ptr [rbp - 0x20]
    r9 = t188;

    // 0x140e821a5: add r9, qword ptr [rbp - 0x18]
    r9 = v6051;

    // 0x140e821a9: add r9, rdi
    r9 = v6059;

    // 0x140e821b6: add rcx, r9
    rcx = t189;

    // 0x140e821bd: mov r11, rsi
    r11 = v5976;

    // 0x140e821c4: add rcx, rax
    rcx = v6077;

    // 0x140e821dc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2921;

    // 0x140e821e0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x140e821e4: sub rcx, rsi
    rcx = t190;

    // 0x140e821e7: add rcx, rax
    rcx = t191;

    // 0x140e821f4: add rdx, rcx
    rdx = t192;

    // 0x140e821f7: mov rax, qword ptr [rbp - 0x60]
    rax = v5012;

    // 0x140e821fb: or rax, qword ptr [rbp - 0x80]
    rax = t193;

    // 0x140e821ff: imul rax, rdx
    rax = t194;

    // 0x140e82203: add rax, rsi
    rax = t195;

    // 0x140e82206: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5514;

    // 0x140e8220a: or rcx, qword ptr [rbp - 0x70]
    rcx = v5347;

    // 0x140e82211: sub rdx, rax
    rdx = t196;

    // 0x140e82218: mov r15, rcx
    r15 = v6194;

    // 0x140e82224: mov rsi, r14
    rsi = v5583;

    // 0x140e8222a: sub rsi, rax
    rsi = t196;

    // 0x140e8222d: add rax, rdx
    rax = v6184;

    // 0x140e82230: sub rsi, rdx
    rsi = v6243;

    // 0x140e82233: or r11, qword ptr [rbp - 0x58]
    r11 = v5824;

    // 0x140e82242: add rsi, rax
    rsi = v6251;

    // 0x140e82249: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2833;

    // 0x140e82250: mov eax, r10d
    rax = t197;

    // 0x140e82253: and eax, 0x168d9d19
    rax = t198;

    // 0x140e82258: add eax, eax
    rax = t199;

    // 0x140e8225f: lea edx, [r10 + rcx]
    rdx = t200;

    // 0x140e82268: and edx, edi
    rdx = t201;

    // 0x140e8226a: neg eax
    rax = t202;

    // 0x140e8226c: lea esi, [r10 + rax]
    rsi = t203;

    // 0x140e82270: add esi, 0x368d9d19
    rsi = t204;

    // 0x140e82276: and esi, edi
    rsi = t205;

    // 0x140e8227d: mov r9, r10
    r9 = v6308;

    // 0x140e82280: shr r9, 0x1e
    r9 = t206;

    // 0x140e82284: mov r12, r10
    r12 = v6308;

    // 0x140e82287: shr r12, 0x1d
    r12 = t207;

    // 0x140e8228b: and r12d, 0x11d43797
    r12 = t208;

    // 0x140e82296: setb dil
    rdi = t209;

    // 0x140e8229f: seta r8b
    r8 = t210;

    // 0x140e822a3: add r9d, edi
    r9 = t211;

    // 0x140e822ab: lea ecx, [r9 + rdx]
    rcx = t212;

    // 0x140e822af: mov eax, ecx
    rax = t212;

    // 0x140e822b1: sub ecx, r12d
    rcx = t213;

    // 0x140e822b4: sub ecx, r8d
    rcx = t214;

    // 0x140e822b7: mov r13d, ecx
    r13 = t214;

    // 0x140e822ba: shl rcx, 0x1e
    rcx = t215;

    // 0x140e822be: or rsi, rcx
    rsi = t216;

    // 0x140e822c1: and eax, ebx
    rax = t217;

    // 0x140e822c3: and r13d, ebx
    r13 = t218;

    // 0x140e822c6: mov rcx, r10
    rcx = v6308;

    // 0x140e822c9: shr rcx, 0x3c
    rcx = t219;

    // 0x140e822cd: shr r10, 0x3b
    r10 = t220;

    // 0x140e822d1: and r10b, 8
    r10 = t221;

    // 0x140e822d7: setb dl
    rdx = t222;

    // 0x140e822e1: sete r9b
    r9 = t223;

    // 0x140e822e5: and dil, r9b
    rdi = t224;

    // 0x140e822e8: or dil, dl
    rdi = t225;

    // 0x140e822ee: seta al
    rax = t226;

    // 0x140e822f1: add r12d, r8d
    r12 = t227;

    // 0x140e822f4: neg r12d
    r12 = t228;

    // 0x140e822fe: sete dl
    rdx = t229;

    // 0x140e82301: and r8b, dl
    r8 = t230;

    // 0x140e82304: or r8b, al
    r8 = t231;

    // 0x140e82307: or r8b, r10b
    r8 = t232;

    // 0x140e8230a: add dil, cl
    rdi = t233;

    // 0x140e8230d: sub dil, r8b
    rdi = t234;

    // 0x140e82310: add dil, 0xc
    rdi = t235;

    // 0x140e82314: movzx eax, dil
    rax = t236;

    // 0x140e82318: shl rax, 0x3c
    rax = t237;

    // 0x140e82326: and rsi, rcx
    rsi = t238;

    // 0x140e82329: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x140e8232d: sub rsi, rdx
    rsi = t239;

    // 0x140e82330: add rsi, rax
    rsi = t240;

    // 0x140e8233b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3004;

    // 0x140e8233f: sub rcx, rdx
    rcx = t241;

    // 0x140e82342: sub rcx, rsi
    rcx = v6695;

    // 0x140e82349: add rcx, rsi
    rcx = v6689;

    // 0x140e8234c: add rcx, rdx
    rcx = v6660;

    // 0x140e82361: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2938;

    // 0x140e82368: sub rax, rcx
    rax = t242;

    // 0x140e82375: add r10, rax
    r10 = t243;

    // 0x140e8237c: add r10, rcx
    r10 = v6751;

    // 0x140e8237f: mov r11, r14
    r11 = v5583;

    // 0x140e82385: mov r14, qword ptr [rbp - 0x120]
    r14 = v2977;

    // 0x140e8238c: or eax, r14d
    rax = t244;

    // 0x140e8238f: lea edi, [r11 + r14]
    rdi = t245;

    // 0x140e82393: mov edx, edi
    rdx = t245;

    // 0x140e82397: mov eax, r14d
    rax = t246;

    // 0x140e8239f: and eax, esi
    rax = t247;

    // 0x140e823a1: and edx, esi
    rdx = t248;

    // 0x140e823a5: mov r8, r14
    r8 = v6787;

    // 0x140e823a8: shr r8, 0x1e
    r8 = t249;

    // 0x140e823ac: mov ebx, r8d
    rbx = t250;

    // 0x140e823af: and ebx, esi
    rbx = t251;

    // 0x140e823b1: mov r9, r11
    r9 = v6783;

    // 0x140e823b8: lea ecx, [r9 + r8]
    rcx = t252;

    // 0x140e823bc: or r8d, r9d
    r8 = t253;

    // 0x140e823cd: seta r13b
    r13 = t254;

    // 0x140e823d1: mov rax, qword ptr [rbp - 0xf0]
    rax = v3822;

    // 0x140e823d8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3947;

    // 0x140e823df: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4230;

    // 0x140e823ea: add ecx, r12d
    rcx = t252;

    // 0x140e823ed: mov eax, ecx
    rax = t252;

    // 0x140e823ef: and eax, esi
    rax = t255;

    // 0x140e823f4: sub ecx, r13d
    rcx = t256;

    // 0x140e823f7: and esi, ecx
    rsi = t257;

    // 0x140e823f9: shl rcx, 0x1e
    rcx = t258;

    // 0x140e823fd: or rdi, rcx
    rdi = v6972;

    // 0x140e82404: shr r14, 0x3c
    r14 = t259;

    // 0x140e8240b: or cl, r14b
    rcx = t260;

    // 0x140e8241d: sete bl
    rbx = t261;

    // 0x140e82428: seta al
    rax = t262;

    // 0x140e8242b: add r8d, r13d
    r8 = t263;

    // 0x140e8242e: neg r8d
    r8 = t264;

    // 0x140e82438: sete dl
    rdx = t265;

    // 0x140e8243b: add r11b, r14b
    r11 = t260;

    // 0x140e8243e: add r11b, r12b
    r11 = t260;

    // 0x140e82441: and r13b, dl
    r13 = t266;

    // 0x140e82444: or r13b, al
    r13 = t267;

    // 0x140e82447: add r13b, cl
    r13 = t268;

    // 0x140e8244a: sub r11b, r13b
    r11 = t269;

    // 0x140e82457: and rdi, rax
    rdi = t270;

    // 0x140e8245a: movzx eax, r11b
    rax = t271;

    // 0x140e8245e: shl rax, 0x3c
    rax = t272;

    // 0x140e82462: sub rdi, r10
    rdi = t273;

    // 0x140e82465: add rdi, rax
    rdi = t274;

    // 0x140e82468: mov r8, qword ptr [rbp - 0x98]
    r8 = v6267;

    // 0x140e82473: add rdi, r10
    rdi = v6775;

    // 0x140e82479: mov al, byte ptr [rbp - 1]
    rax = t275;

    // 0x140e8247c: or al, dl
    rax = t275;

    // 0x140e82486: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4947;

    // 0x140e8248d: or rcx, qword ptr [rbp - 0xc0]
    rcx = t276;

    // 0x140e82494: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x140e8249b: mov r11, qword ptr [rbp - 0x20]
    r11 = v6102;

    // 0x140e824a3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6289;

    // 0x140e824ac: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6723;

    // 0x140e824bd: setne cl
    rcx = t277;

    // 0x140e824c0: or cl, dl
    rcx = t277;

    // 0x140e824c2: and al, cl
    rax = t278;

    // 0x140e824c4: movzx eax, al
    rax = t279;

    // 0x140e824c7: mov r9, qword ptr [rbp - 0x18]
    r9 = v6215;

    // 0x140e824cb: or rax, r9
    rax = v7284;

    // 0x140e824ce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2951;

    // 0x140e824d2: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4124;

    // 0x140e824dc: imul rcx, rax
    rcx = t280;

    // 0x140e824e0: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3240;

    // 0x140e824ea: sub rdx, rcx
    rdx = t281;

    // 0x140e824f1: add rdx, rcx
    rdx = v7307;

    // 0x140e824f4: add rdx, rdi
    rdx = t282;

    // 0x140e824ff: mov rax, qword ptr [rbp - 0x128]
    rax = v2964;

    // 0x140e82506: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3685;

    // 0x140e8250d: sub rcx, rax
    rcx = t283;

    // 0x140e82514: add rcx, rax
    rcx = v7360;

    // 0x140e8251f: mov rax, qword ptr [rbp - 0x130]
    rax = v2991;

    // 0x140e82526: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3019;

    // 0x140e8252d: sub rcx, rax
    rcx = t284;

    // 0x140e82530: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5012;

    // 0x140e82534: or rsi, rdi
    rsi = v7407;

    // 0x140e82537: imul rsi, rcx
    rsi = t285;

    // 0x140e8253b: add rsi, rax
    rsi = t286;

    // 0x140e8253e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5108;

    // 0x140e82545: sub rcx, rsi
    rcx = t287;

    // 0x140e8254c: mov rax, qword ptr [rbp - 0x108]
    rax = v3711;

    // 0x140e82553: sub rax, rsi
    rax = t288;

    // 0x140e82556: add rsi, rcx
    rsi = v7420;

    // 0x140e82559: sub rax, rcx
    rax = v7444;

    // 0x140e82560: add rax, rsi
    rax = v7452;

    // 0x140e82579: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2792;

    // 0x140e82590: add rcx, qword ptr [rbp - 0xc8]
    rcx = t289;

    // 0x140e82597: add rdx, qword ptr [rbp - 0xb0]
    rdx = t290;

    // 0x140e8259e: imul rcx, rdi
    rcx = t291;

    // 0x140e825a2: sub rdx, rcx
    rdx = t292;

    // 0x140e825a5: mov rsi, rdx
    rsi = v7540;

    // 0x140e825b2: add rdx, rsi
    rdx = t293;

    // 0x140e825b5: add rcx, rax
    rcx = t294;

    // 0x140e825c2: add rax, rcx
    rax = t295;

    // 0x140e825c5: mov r10, qword ptr [rbp - 0x10]
    r10 = v5514;

    // 0x140e825cd: add rax, rdx
    rax = v7570;

    // 0x140e825e2: mov r9, qword ptr [rbp - 0x38]
    r9 = v2921;

    // 0x140e825e9: add rax, qword ptr [rbp - 0x78]
    rax = t296;

    // 0x140e825ff: mov r8, qword ptr [rbp - 0x80]
    r8 = v4813;

    // 0x140e82603: imul rax, r8
    rax = v7634;

    // 0x140e82611: imul r8, rcx
    r8 = v7642;

    // 0x140e82622: imul rcx, rdi
    rcx = t297;

    // 0x140e82626: sub r8, rcx
    r8 = t298;

    // 0x140e82633: add rdx, r8
    rdx = t299;

    // 0x140e8263b: sub r8, rdx
    r8 = v7662;

    // 0x140e82648: add rsi, r8
    rsi = t300;

    // 0x140e8264f: sub r8, rsi
    r8 = v7684;

    // 0x140e8265c: add rdi, r8
    rdi = t301;

    // 0x140e82664: sub r8, rdi
    r8 = v7706;

    // 0x140e82667: mov r10, r8
    r10 = v7728;

    // 0x140e82674: add r8, r10
    r8 = t302;

    // 0x140e8267f: add rax, rcx
    rax = t303;

    // 0x140e82682: add rax, rdx
    rax = v7760;

    // 0x140e82685: add rax, rsi
    rax = v7768;

    // 0x140e82688: add rax, rdi
    rax = v7776;

    // 0x140e8268b: add rax, r8
    rax = v7784;

    // 0x140e82698: add rcx, rax
    rcx = t304;

    // 0x140e8269b: add rcx, r11
    rcx = t305;

    // 0x140e826a5: pop rbp
    rbp = v2057;

    // 0x140418fd0: mov rsp, r12
    rsp = v7214;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7229;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7242;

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
    r9 = v7175;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7341;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7376;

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
    rdx = v7472;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140418fe0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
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
    *(uint8_t*)0x7fff001fee77 = t313;
    *(uint8_t*)0x7fff001fee76 = t314;
    *(uint8_t*)0x7fff001fee75 = t315;
    *(uint8_t*)0x7fff001fee74 = t316;
    *(uint8_t*)0x7fff001fee73 = t317;
    *(uint8_t*)0x7fff001fee72 = t318;
    *(uint8_t*)0x7fff001fee71 = t319;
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
    *(uint8_t*)0x7fff001fee97 = t320;
    *(uint8_t*)0x7fff001fee96 = t321;
    *(uint8_t*)0x7fff001fee95 = t322;
    *(uint8_t*)0x7fff001fee94 = t323;
    *(uint8_t*)0x7fff001fee93 = t324;
    *(uint8_t*)0x7fff001fee92 = t325;
    *(uint8_t*)0x7fff001fee91 = t326;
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
    *(uint8_t*)0x7fff001feecf = t327;
    *(uint8_t*)0x7fff001feece = t328;
    *(uint8_t*)0x7fff001feecd = t329;
    *(uint8_t*)0x7fff001feecc = t330;
    *(uint8_t*)0x7fff001feecb = t331;
    *(uint8_t*)0x7fff001feeca = t332;
    *(uint8_t*)0x7fff001feec9 = t333;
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
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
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
    *(uint8_t*)0x7fff001fef2f = t341;
    *(uint8_t*)0x7fff001fef2e = t342;
    *(uint8_t*)0x7fff001fef2d = t343;
    *(uint8_t*)0x7fff001fef2c = t344;
    *(uint8_t*)0x7fff001fef2b = t345;
    *(uint8_t*)0x7fff001fef2a = t346;
    *(uint8_t*)0x7fff001fef29 = t347;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t348;
    *(uint8_t*)0x7fff001fef3e = t349;
    *(uint8_t*)0x7fff001fef3d = t350;
    *(uint8_t*)0x7fff001fef3c = t351;
    *(uint8_t*)0x7fff001fef3b = t352;
    *(uint8_t*)0x7fff001fef3a = t353;
    *(uint8_t*)0x7fff001fef39 = t354;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t355;
    *(uint8_t*)0x7fff001fef46 = t356;
    *(uint8_t*)0x7fff001fef45 = t357;
    *(uint8_t*)0x7fff001fef44 = t358;
    *(uint8_t*)0x7fff001fef43 = t359;
    *(uint8_t*)0x7fff001fef42 = t360;
    *(uint8_t*)0x7fff001fef41 = t361;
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
    *(uint8_t*)0x7fff001fef67 = t362;
    *(uint8_t*)0x7fff001fef66 = t363;
    *(uint8_t*)0x7fff001fef65 = t364;
    *(uint8_t*)0x7fff001fef64 = t365;
    *(uint8_t*)0x7fff001fef63 = t366;
    *(uint8_t*)0x7fff001fef62 = t367;
    *(uint8_t*)0x7fff001fef61 = t368;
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
    *(uint8_t*)0x7fff001fef97 = t369;
    *(uint8_t*)0x7fff001fef96 = t370;
    *(uint8_t*)0x7fff001fef95 = t371;
    *(uint8_t*)0x7fff001fef94 = t372;
    *(uint8_t*)0x7fff001fef93 = t373;
    *(uint8_t*)0x7fff001fef92 = t374;
    *(uint8_t*)0x7fff001fef91 = t375;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t376;
    *(uint8_t*)0x7fff001fef9e = t377;
    *(uint8_t*)0x7fff001fef9d = t378;
    *(uint8_t*)0x7fff001fef9c = t379;
    *(uint8_t*)0x7fff001fef9b = t380;
    *(uint8_t*)0x7fff001fef9a = t381;
    *(uint8_t*)0x7fff001fef99 = t382;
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
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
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

    // 0x140390db6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426f91c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426f91d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e81728: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e81737: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc5;
    *(uint8_t*)0x7fff001feda6 = 0x7f;
    *(uint8_t*)0x7fff001feda5 = 0xd4;
    *(uint8_t*)0x7fff001feda4 = 0x6d;
    *(uint8_t*)0x7fff001feda3 = 0x32;
    *(uint8_t*)0x7fff001feda2 = 0x44;
    *(uint8_t*)0x7fff001feda1 = 0x70;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140e81743: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t390;
    *(uint8_t*)0x7fff001fee06 = t391;
    *(uint8_t*)0x7fff001fee05 = t392;
    *(uint8_t*)0x7fff001fee04 = t393;
    *(uint8_t*)0x7fff001fee03 = t394;
    *(uint8_t*)0x7fff001fee02 = t395;
    *(uint8_t*)0x7fff001fee01 = t396;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140e8174c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x140e8175a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t404;
    *(uint8_t*)0x7fff001fed3e = t405;
    *(uint8_t*)0x7fff001fed3d = t406;
    *(uint8_t*)0x7fff001fed3c = t407;
    *(uint8_t*)0x7fff001fed3b = t408;
    *(uint8_t*)0x7fff001fed3a = t409;
    *(uint8_t*)0x7fff001fed39 = t410;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x140e8176c: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140e81788: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf071ab0bc529241a;

    // 0x140e817c4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v2921;

    // 0x140e817d3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t411;
    *(uint8_t*)0x7fff001fed26 = t412;
    *(uint8_t*)0x7fff001fed25 = t413;
    *(uint8_t*)0x7fff001fed24 = t414;
    *(uint8_t*)0x7fff001fed23 = t415;
    *(uint8_t*)0x7fff001fed22 = t416;
    *(uint8_t*)0x7fff001fed21 = t417;
    *(uint64_t*)0x7fff001fed20 = v2938;

    // 0x140e817e1: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2951;

    // 0x140e817ec: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t418;
    *(uint8_t*)0x7fff001fed0e = t419;
    *(uint8_t*)0x7fff001fed0d = t420;
    *(uint8_t*)0x7fff001fed0c = t421;
    *(uint8_t*)0x7fff001fed0b = t422;
    *(uint8_t*)0x7fff001fed0a = t423;
    *(uint8_t*)0x7fff001fed09 = t424;
    *(uint64_t*)0x7fff001fed08 = v2964;

    // 0x140e817fa: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t425;
    *(uint8_t*)0x7fff001fed16 = t426;
    *(uint8_t*)0x7fff001fed15 = t427;
    *(uint8_t*)0x7fff001fed14 = t428;
    *(uint8_t*)0x7fff001fed13 = t429;
    *(uint8_t*)0x7fff001fed12 = t430;
    *(uint8_t*)0x7fff001fed11 = t431;
    *(uint64_t*)0x7fff001fed10 = v2977;

    // 0x140e81801: mov esi, dword ptr [r8 + 0x120]
    *(bytes<0>*)<sym> = t432;

    // 0x140e81808: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t433;
    *(uint8_t*)0x7fff001fed06 = t434;
    *(uint8_t*)0x7fff001fed05 = t435;
    *(uint8_t*)0x7fff001fed04 = t436;
    *(uint8_t*)0x7fff001fed03 = t366;
    *(uint8_t*)0x7fff001fed02 = t367;
    *(uint8_t*)0x7fff001fed01 = t368;
    *(uint64_t*)0x7fff001fed00 = v2991;

    // 0x140e81816: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t437;
    *(uint8_t*)0x7fff001fedee = t438;
    *(uint8_t*)0x7fff001feded = t439;
    *(uint8_t*)0x7fff001fedec = t440;
    *(uint8_t*)0x7fff001fedeb = t441;
    *(uint8_t*)0x7fff001fedea = t442;
    *(uint8_t*)0x7fff001fede9 = t443;
    *(uint64_t*)0x7fff001fede8 = v3004;

    // 0x140e81828: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t444;
    *(uint8_t*)0x7fff001fedae = t445;
    *(uint8_t*)0x7fff001fedad = t446;
    *(uint8_t*)0x7fff001fedac = t447;
    *(uint8_t*)0x7fff001fedab = t448;
    *(uint8_t*)0x7fff001fedaa = t449;
    *(uint8_t*)0x7fff001feda9 = t450;
    *(uint64_t*)0x7fff001feda8 = v3019;

    // 0x140e8182f: mov byte ptr [rdi + r11], r10b
    *(uint8_t*)0x7fff001fecf8 = 0x0;

    // 0x140e81846: cmp esi, 0x28
    *(bytes<0>*)<sym> = 0x400;

    // 0x140e8185c: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x140e8189b: mov r8d, r13d
    *(bytes<0>*)<sym> = t451;

    // 0x140e818c6: lea r11d, [rdx + r10]
    *(bytes<0>*)<sym> = t452;

    // 0x140e818ca: and r11d, eax
    *(bytes<0>*)<sym> = t453;

    // 0x140e818cd: lea ecx, [r10 + rdx]
    *(bytes<0>*)<sym> = t452;

    // 0x140e818d1: add ecx, 8
    *(bytes<0>*)<sym> = t454;

    // 0x140e818d4: and ecx, eax
    *(bytes<0>*)<sym> = t455;

    // 0x140e818e9: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3240;

    // 0x140e818fc: cmp ebx, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x140e81903: add r8d, esi
    *(bytes<0>*)<sym> = t457;

    // 0x140e8190c: and r11d, r14d
    *(bytes<0>*)<sym> = t458;

    // 0x140e81911: cmp ecx, 8
    *(bytes<0>*)<sym> = t459;

    // 0x140e81917: add edi, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x140e8192d: cmp r10d, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x140e81933: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t458;

    // 0x140e81944: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t462;

    // 0x140e81954: movzx edx, bl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x140e819d2: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x8c56c57716a52a45;

    // 0x140e819d5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e819e6: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x8c56c57716a52a46;

    // 0x140e81a11: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3685;

    // 0x140e81a1c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3698;

    // 0x140e81a27: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3711;

    // 0x140e81a42: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfe8527147923b2e6;

    // 0x140e81a7d: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3753;

    // 0x140e81a84: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3822;

    // 0x140e81ae9: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3621;

    // 0x140e81af1: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3947;

    // 0x140e81b49: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4049;

    // 0x140e81b53: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e81b87: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x95;
    *(uint8_t*)0x7fff001fed4e = 0x37;
    *(uint8_t*)0x7fff001fed4d = 0x66;
    *(uint8_t*)0x7fff001fed4c = 0x91;
    *(uint8_t*)0x7fff001fed4b = 0xa7;
    *(uint8_t*)0x7fff001fed4a = 0x60;
    *(uint8_t*)0x7fff001fed49 = 0xd9;
    *(uint64_t*)0x7fff001fed48 = v4124;

    // 0x140e81bbf: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x95;
    *(uint8_t*)0x7fff001fed66 = 0x37;
    *(uint8_t*)0x7fff001fed65 = 0x66;
    *(uint8_t*)0x7fff001fed64 = 0x91;
    *(uint8_t*)0x7fff001fed63 = 0xa7;
    *(uint8_t*)0x7fff001fed62 = 0x60;
    *(uint8_t*)0x7fff001fed61 = 0xd9;
    *(uint64_t*)0x7fff001fed60 = v4230;

    // 0x140e81cf2: cmp r11, rax
    *(bytes<0>*)<sym> = t465;

    // 0x140e81cf9: and r15d, esi
    *(bytes<0>*)<sym> = t466;

    // 0x140e81dad: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x54;

    // 0x140e81db6: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4813;

    // 0x140e81dd5: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v4853;

    // 0x140e81e20: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t478;
    *(uint8_t*)0x7fff001fed7a = t479;
    *(uint8_t*)0x7fff001fed79 = t480;
    *(uint64_t*)0x7fff001fed78 = v4947;

    // 0x140e81e4f: movzx ecx, r8b
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x140e81e53: and edi, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x140e81e55: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t484;
    *(uint8_t*)0x7fff001fedd6 = t485;
    *(uint8_t*)0x7fff001fedd5 = t486;
    *(uint8_t*)0x7fff001fedd4 = t487;
    *(uint8_t*)0x7fff001fedd3 = t488;
    *(uint8_t*)0x7fff001fedd2 = t489;
    *(uint8_t*)0x7fff001fedd1 = t490;
    *(uint64_t*)0x7fff001fedd0 = v5012;

    // 0x140e81e63: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t491;
    *(uint8_t*)0x7fff001fed6e = t492;
    *(uint8_t*)0x7fff001fed6d = t493;
    *(uint8_t*)0x7fff001fed6c = t494;
    *(uint8_t*)0x7fff001fed6b = t495;
    *(uint8_t*)0x7fff001fed6a = t496;
    *(uint8_t*)0x7fff001fed69 = t497;
    *(uint64_t*)0x7fff001fed68 = v5041;

    // 0x140e81e74: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t498;
    *(uint8_t*)0x7fff001fedbe = t499;
    *(uint8_t*)0x7fff001fedbd = t500;
    *(uint8_t*)0x7fff001fedbc = t501;
    *(uint8_t*)0x7fff001fedbb = t502;
    *(uint8_t*)0x7fff001fedba = t503;
    *(uint8_t*)0x7fff001fedb9 = t504;
    *(uint64_t*)0x7fff001fedb8 = v5061;

    // 0x140e81f4e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v5303;

    // 0x140e81f6f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5347;

    // 0x140e81f8d: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v5108;

    // 0x140e81fc5: cmp r11, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x140e81ffd: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5514;

    // 0x140e8200b: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t520;
    *(uint8_t*)0x7fff001fed86 = t521;
    *(uint8_t*)0x7fff001fed85 = t522;
    *(uint8_t*)0x7fff001fed84 = t523;
    *(uint8_t*)0x7fff001fed83 = t524;
    *(uint8_t*)0x7fff001fed82 = t525;
    *(uint8_t*)0x7fff001fed81 = t526;
    *(uint64_t*)0x7fff001fed80 = v5545;

    // 0x140e8205c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5637;

    // 0x140e820fd: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5824;

    // 0x140e82149: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6928cf8b7a751630;

    // 0x140e821c0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5976;

    // 0x140e821c7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v6102;

    // 0x140e821d5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0xb6;
    *(uint8_t*)0x7fff001fede6 = 0x2e;
    *(uint8_t*)0x7fff001fede5 = 0x25;
    *(uint8_t*)0x7fff001fede4 = 0x5a;
    *(uint8_t*)0x7fff001fede3 = 0xb5;
    *(uint8_t*)0x7fff001fede2 = 0x6c;
    *(uint8_t*)0x7fff001fede1 = 0x2f;
    *(uint64_t*)0x7fff001fede0 = v2861;

    // 0x140e8223b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6267;

    // 0x140e82245: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t534;
    *(uint8_t*)0x7fff001fee06 = t535;
    *(uint8_t*)0x7fff001fee05 = t536;
    *(uint8_t*)0x7fff001fee04 = t537;
    *(uint8_t*)0x7fff001fee03 = t538;
    *(uint8_t*)0x7fff001fee02 = t539;
    *(uint8_t*)0x7fff001fee01 = t540;
    *(uint64_t*)0x7fff001fee00 = v6289;

    // 0x140e82250: mov eax, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x140e82253: and eax, 0x168d9d19
    *(bytes<0>*)<sym> = t542;

    // 0x140e82258: add eax, eax
    *(bytes<0>*)<sym> = t543;

    // 0x140e8225f: lea edx, [r10 + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x140e82268: and edx, edi
    *(bytes<0>*)<sym> = t545;

    // 0x140e8226a: neg eax
    *(bytes<0>*)<sym> = t546;

    // 0x140e8226c: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t547;

    // 0x140e82270: add esi, 0x368d9d19
    *(bytes<0>*)<sym> = t548;

    // 0x140e82276: and esi, edi
    *(bytes<0>*)<sym> = t549;

    // 0x140e8228b: and r12d, 0x11d43797
    *(bytes<0>*)<sym> = t550;

    // 0x140e82294: cmp edx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x140e8229d: cmp esi, edx
    *(bytes<0>*)<sym> = t552;

    // 0x140e822a3: add r9d, edi
    *(bytes<0>*)<sym> = t553;

    // 0x140e822ab: lea ecx, [r9 + rdx]
    *(bytes<0>*)<sym> = t554;

    // 0x140e822b1: sub ecx, r12d
    *(bytes<0>*)<sym> = t555;

    // 0x140e822b4: sub ecx, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x140e822c1: and eax, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x140e822c3: and r13d, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x140e822d5: cmp eax, edx
    *(bytes<0>*)<sym> = t559;

    // 0x140e822da: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t560;

    // 0x140e822eb: cmp r13d, eax
    *(bytes<0>*)<sym> = t561;

    // 0x140e822f1: add r12d, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x140e822f4: neg r12d
    *(bytes<0>*)<sym> = t563;

    // 0x140e822f7: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t564;

    // 0x140e82314: movzx eax, dil
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x140e82333: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6215;

    // 0x140e8234f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t567;
    *(uint8_t*)0x7fff001fedee = t568;
    *(uint8_t*)0x7fff001feded = t569;
    *(uint8_t*)0x7fff001fedec = t570;
    *(uint8_t*)0x7fff001fedeb = t571;
    *(uint8_t*)0x7fff001fedea = t572;
    *(uint8_t*)0x7fff001fede9 = t573;
    *(uint64_t*)0x7fff001fede8 = v6723;

    // 0x140e8238c: or eax, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x140e8238f: lea edi, [r11 + r14]
    *(bytes<0>*)<sym> = t574;

    // 0x140e82397: mov eax, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x140e8239f: and eax, esi
    *(bytes<0>*)<sym> = t575;

    // 0x140e823a1: and edx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x140e823ac: mov ebx, r8d
    *(bytes<0>*)<sym> = t577;

    // 0x140e823af: and ebx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x140e823b8: lea ecx, [r9 + r8]
    *(bytes<0>*)<sym> = t577;

    // 0x140e823bc: or r8d, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x140e823c2: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e823cb: cmp edi, edx
    *(bytes<0>*)<sym> = t579;

    // 0x140e823e6: mov qword ptr [rdx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v6916;

    // 0x140e823ef: and eax, esi
    *(bytes<0>*)<sym> = t580;

    // 0x140e823f4: sub ecx, r13d
    *(bytes<0>*)<sym> = t581;

    // 0x140e823f7: and esi, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x140e8240e: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e82416: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e82426: cmp esi, eax
    *(bytes<0>*)<sym> = t583;

    // 0x140e8242b: add r8d, r13d
    *(bytes<0>*)<sym> = t584;

    // 0x140e8242e: neg r8d
    *(bytes<0>*)<sym> = t585;

    // 0x140e82431: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t586;

    // 0x140e8245a: movzx eax, r11b
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x140e8249f: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t589;
    *(uint8_t*)0x7fff001fee46 = t590;
    *(uint8_t*)0x7fff001fee45 = t591;
    *(uint8_t*)0x7fff001fee44 = t592;
    *(uint8_t*)0x7fff001fee43 = t593;
    *(uint8_t*)0x7fff001fee42 = t594;
    *(uint8_t*)0x7fff001fee41 = t595;
    *(uint64_t*)0x7fff001fee40 = v7216;

    // 0x140e824a7: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t596;
    *(uint8_t*)0x7fff001fee4e = t597;
    *(uint8_t*)0x7fff001fee4d = t598;
    *(uint8_t*)0x7fff001fee4c = t599;
    *(uint8_t*)0x7fff001fee4b = t600;
    *(uint8_t*)0x7fff001fee4a = t601;
    *(uint8_t*)0x7fff001fee49 = t602;
    *(uint64_t*)0x7fff001fee48 = v7229;

    // 0x140e824b0: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t603;
    *(uint8_t*)0x7fff001fee76 = t604;
    *(uint8_t*)0x7fff001fee75 = t605;
    *(uint8_t*)0x7fff001fee74 = t606;
    *(uint8_t*)0x7fff001fee73 = t607;
    *(uint8_t*)0x7fff001fee72 = t608;
    *(uint8_t*)0x7fff001fee71 = t609;
    *(uint64_t*)0x7fff001fee70 = v7242;

    // 0x140e824b5: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t610;
    *(uint8_t*)0x7fff001fef2e = t611;
    *(uint8_t*)0x7fff001fef2d = t612;
    *(uint8_t*)0x7fff001fef2c = t613;
    *(uint8_t*)0x7fff001fef2b = t614;
    *(uint8_t*)0x7fff001fef2a = t615;
    *(uint8_t*)0x7fff001fef29 = t616;
    *(uint64_t*)0x7fff001fef28 = v7175;

    // 0x140e824c4: movzx eax, al
    *(bytes<0>*)<sym> = t617;
    *(bytes<0>*)<sym> = t618;

    // 0x140e824f7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t619;
    *(uint8_t*)0x7fff001fef36 = t620;
    *(uint8_t*)0x7fff001fef35 = t621;
    *(uint8_t*)0x7fff001fef34 = t622;
    *(uint8_t*)0x7fff001fef33 = t623;
    *(uint8_t*)0x7fff001fef32 = t624;
    *(uint8_t*)0x7fff001fef31 = t625;
    *(uint64_t*)0x7fff001fef30 = v7341;

    // 0x140e82517: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t626;
    *(uint8_t*)0x7fff001fef3e = t627;
    *(uint8_t*)0x7fff001fef3d = t628;
    *(uint8_t*)0x7fff001fef3c = t629;
    *(uint8_t*)0x7fff001fef3b = t630;
    *(uint8_t*)0x7fff001fef3a = t631;
    *(uint8_t*)0x7fff001fef39 = t632;
    *(uint64_t*)0x7fff001fef38 = v7376;

    // 0x140e82563: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
    *(uint64_t*)0x7fff001fefb0 = v7472;

    // 0x140e825d0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v7584;

    // 0x140e825ed: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t647;
    *(uint8_t*)0x7fff001fefe6 = t648;
    *(uint8_t*)0x7fff001fefe5 = t649;
    *(uint8_t*)0x7fff001fefe4 = t650;
    *(uint8_t*)0x7fff001fefe3 = t651;
    *(uint8_t*)0x7fff001fefe2 = t652;
    *(uint8_t*)0x7fff001fefe1 = t653;
    *(uint64_t*)0x7fff001fefe0 = v7615;

    // 0x140418fd3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x140418fd8;

    // 0x140418fe0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x140418fe4;

    // 0x95376691a760d9e0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t654;
    *(uint8_t*)0x95376691a760d9e0 = t654;

    // 0x95376691a760d9e2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t655;
    *(uint8_t*)0x95376691a760d9e0 = t655;

    // 0x95376691a760d9e4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t656;
    *(uint8_t*)0x95376691a760d9e0 = t656;

    // 0x95376691a760d9e6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t657;
    *(uint8_t*)0x95376691a760d9e0 = t657;

    // 0x95376691a760d9e8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t658;
    *(uint8_t*)0x95376691a760d9e0 = t658;

    // 0x95376691a760d9ea: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t659;
    *(uint8_t*)0x95376691a760d9e0 = t659;

    // 0x95376691a760d9ec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t660;
    *(uint8_t*)0x95376691a760d9e0 = t660;

    // 0x95376691a760d9ee: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t661;
    *(uint8_t*)0x95376691a760d9e0 = t661;

    // 0x95376691a760d9f0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t662;
    *(uint8_t*)0x95376691a760d9e0 = t662;

    // 0x95376691a760d9f2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t663;
    *(uint8_t*)0x95376691a760d9e0 = t663;

    // 0x95376691a760d9f4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t664;
    *(uint8_t*)0x95376691a760d9e0 = t664;

    // 0x95376691a760d9f6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t665;
    *(uint8_t*)0x95376691a760d9e0 = t665;

    // 0x95376691a760d9f8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t666;
    *(uint8_t*)0x95376691a760d9e0 = t666;

    // 0x95376691a760d9fa: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t667;
    *(uint8_t*)0x95376691a760d9e0 = t667;

    // 0x95376691a760d9fc: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t668;
    *(uint8_t*)0x95376691a760d9e0 = t668;

    // 0x95376691a760d9fe: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t669;
    *(uint8_t*)0x95376691a760d9e0 = t669;

    // 0x95376691a760da00: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t670;
    *(uint8_t*)0x95376691a760d9e0 = t670;

    // 0x95376691a760da02: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t671;
    *(uint8_t*)0x95376691a760d9e0 = t671;

    // 0x95376691a760da04: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t672;
    *(uint8_t*)0x95376691a760d9e0 = t672;

    // 0x95376691a760da06: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t673;
    *(uint8_t*)0x95376691a760d9e0 = t673;

    // 0x95376691a760da08: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t674;
    *(uint8_t*)0x95376691a760d9e0 = t674;

    // 0x95376691a760da0a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t675;
    *(uint8_t*)0x95376691a760d9e0 = t675;

    // 0x95376691a760da0c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t676;
    *(uint8_t*)0x95376691a760d9e0 = t676;

    // 0x95376691a760da0e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t677;
    *(uint8_t*)0x95376691a760d9e0 = t677;

    // 0x95376691a760da10: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t678;
    *(uint8_t*)0x95376691a760d9e0 = t678;

    // 0x95376691a760da12: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t679;
    *(uint8_t*)0x95376691a760d9e0 = t679;

    // 0x95376691a760da14: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t680;
    *(uint8_t*)0x95376691a760d9e0 = t680;

    // 0x95376691a760da16: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t681;
    *(uint8_t*)0x95376691a760d9e0 = t681;

    // 0x95376691a760da18: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t682;
    *(uint8_t*)0x95376691a760d9e0 = t682;

    // 0x95376691a760da1a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t683;
    *(uint8_t*)0x95376691a760d9e0 = t683;

    // 0x95376691a760da1c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t684;
    *(uint8_t*)0x95376691a760d9e0 = t684;

    // 0x95376691a760da1e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t685;
    *(uint8_t*)0x95376691a760d9e0 = t685;

    // 0x95376691a760da20: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t686;
    *(uint8_t*)0x95376691a760d9e0 = t686;

    // 0x95376691a760da22: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t687;
    *(uint8_t*)0x95376691a760d9e0 = t687;

    // 0x95376691a760da24: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t688;
    *(uint8_t*)0x95376691a760d9e0 = t688;

    // 0x95376691a760da26: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t689;
    *(uint8_t*)0x95376691a760d9e0 = t689;

    // 0x95376691a760da28: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t690;
    *(uint8_t*)0x95376691a760d9e0 = t690;

    // 0x95376691a760da2a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t691;
    *(uint8_t*)0x95376691a760d9e0 = t691;

    // 0x95376691a760da2c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t692;
    *(uint8_t*)0x95376691a760d9e0 = t692;

    // 0x95376691a760da2e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t693;
    *(uint8_t*)0x95376691a760d9e0 = t693;

    // 0x95376691a760da30: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t694;
    *(uint8_t*)0x95376691a760d9e0 = t694;

    // 0x95376691a760da32: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t695;
    *(uint8_t*)0x95376691a760d9e0 = t695;

    // 0x95376691a760da34: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t696;
    *(uint8_t*)0x95376691a760d9e0 = t696;
```
