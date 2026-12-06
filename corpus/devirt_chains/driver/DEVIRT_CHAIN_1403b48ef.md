# Devirtualized pseudocode — chain driver_1403b48ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b48ef` |
| seed | `0x24027198b11d2fd2` |
| insns_emulated | `4000` |
| expected_insns | `1077` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25380` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2055 |
| raw mem_writes | 5494 |
| stmts after lifting | 4191 |
| constant-only writes before fold | 2269 |
| constant-only writes after fold  | 2269 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1564 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25382
```

## CSE common sub-expressions

```
    t1 = (v2837 - v2831)
    t2 = (v2988 + v2960)
    t3 = (v2960 + v2057)
    t4 = (v4231 ^ v4227)
    t5 = (v4233 * v4227)
    t6 = (v4244 >> 0x3c)
    t7 = (v4270 >> 0x3c)
    t8 = zext<?>(v4281)
    t9 = (v4274 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t10 = (v4284 ^ v4240)
   t11 = (v4311 * v4227)
   t12 = (v4324 ^ v4322)
   t13 = (v4326 * v4322)
   t14 = (v4337 >> 0x3c)
   t15 = (v4346 >> 0x3c)
   t16 = zext<?>(v4357)
   t17 = (v4350 >> (zext<64>(extract<7:0>(v4339)) & 0x3f))
   t18 = (v4360 ^ v4333)
   t19 = (v4367 * v4322)
   t20 = (v4374 ^ v4318)
   t21 = (v4385 ^ v4378)
   t22 = (v4409 ^ v4407)
   t23 = (v4411 * v4407)
   t24 = (v4422 >> 0x3c)
   t25 = (v4431 >> 0x3c)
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
   t37 = (v4602 >> 0x3c)
   t38 = zext<?>(v4613)
   t39 = (v4606 >> (zext<64>(extract<7:0>(v4595)) & 0x3f))
   t40 = (v4616 ^ v4589)
   t41 = (v4623 * v4578)
   t42 = (v4630 ^ v4318)
   t43 = (v4648 ^ v4641)
   t44 = concat(0x0, ((v4662 == 1) ? 0x1 : 0x0))
   t45 = (v4229 ^ v4681)
   t46 = (v4683 * v4681)
   t47 = (v4694 >> 0x3c)
   t48 = (v4703 >> 0x3c)
   t49 = zext<?>(v4714)
   t50 = (v4707 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
   t51 = (v4717 ^ v4690)
   t52 = (v4742 * v4681)
   t53 = (v4749 ^ v4318)
   t54 = (v4753 - v4760)
   t55 = (v4776 + v4768)
   t56 = (v4804 ^ v4800)
   t57 = (v4806 * v4800)
   t58 = (v4817 >> 0x3c)
   t59 = (v4845 >> 0x6)
   t60 = zext<?>(v4856)
   t61 = (v4849 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t62 = (v4859 ^ v4813)
   t63 = (v4875 ^ v4873)
   t64 = (v4877 * v4873)
   t65 = (v4888 >> 0x3c)
   t66 = (v4897 >> 0x6)
   t67 = zext<?>(v4908)
   t68 = (v4901 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t69 = (v4866 * v4800)
   t70 = (v4911 ^ v4884)
   t71 = (v4922 * v4873)
   t72 = (v4918 ^ v4929)
   t73 = (v4942 ^ v4940)
   t74 = (v4946 * v4940)
   t75 = (v4957 >> 0x3c)
   t76 = (v4966 >> 0x6)
   t77 = zext<?>(v4977)
   t78 = (v4970 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t79 = (v4987 ^ v4933)
   t80 = (v4980 ^ v4953)
   t81 = (v5009 * v4940)
   t82 = (v5016 ^ v4929)
   t83 = (v5027 ^ v5020)
   t84 = (v5100 | v5029)
   t85 = concat(extract<63:8>(v5029), ((v5107 == 1) ? 0x1 : 0x0))
   t86 = concat(extract<63:8>(v5029), 0x0)
   t87 = (v5120 ^ v5118)
   t88 = (v5122 * v5118)
   t89 = (v5133 >> 0x3c)
   t90 = (v5142 >> 0x6)
   t91 = zext<?>(v5153)
   t92 = (v5146 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
   t93 = (v5156 ^ v5129)
   t94 = (v5163 * v5118)
   t95 = (v5170 ^ v4929)
   t96 = (v5181 ^ v5174)
   t97 = concat(0x0, ((v5188 == 1) ? 0x1 : 0x0))
   t98 = (v5229 ^ v5227)
   t99 = (v5231 * v5227)
  t100 = (v5242 >> 0x3c)
  t101 = (v5251 >> 0x6)
  t102 = zext<?>(v5262)
  t103 = (v5255 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
  t104 = (v5265 ^ v5238)
  t105 = (v5272 * v5227)
  t106 = (v5279 ^ v4929)
  t107 = (v5283 - v5060)
  t108 = (v5317 + v5298)
  t109 = (v5331 ^ v5327)
  t110 = (v5333 * v5327)
  t111 = (v5344 >> 0x3c)
  t112 = (v5383 >> 0x3a)
  t113 = zext<?>(v5394)
  t114 = (v5387 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t115 = (v5397 ^ v5340)
  t116 = (v5413 ^ v5411)
  t117 = (v5415 * v5411)
  t118 = (v5426 >> 0x3c)
  t119 = (v5435 >> 0x3a)
  t120 = zext<?>(v5446)
  t121 = (v5439 >> (zext<64>(extract<7:0>(v5428)) & 0x3f))
  t122 = (v5404 * v5327)
  t123 = (v5449 ^ v5422)
  t124 = (v5460 * v5411)
  t125 = (v5456 ^ v5467)
  t126 = (v5480 ^ v5478)
  t127 = (v5482 * v5478)
  t128 = (v5493 >> 0x3c)
  t129 = (v5502 >> 0x3a)
  t130 = zext<?>(v5513)
  t131 = (v5506 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
  t132 = (v5523 ^ v5471)
  t133 = (v5516 ^ v5489)
  t134 = (v5532 * v5478)
  t135 = (v5539 ^ v5467)
  t136 = (v5550 ^ v5543)
  t137 = (v5552 | v5525)
  t138 = concat(0x0, ((v5618 == 1) ? 0x1 : 0x0))
  t139 = (v5624 ^ v5622)
  t140 = (v5626 * v5622)
  t141 = (v5637 >> 0x3c)
  t142 = (v5646 >> 0x3a)
  t143 = zext<?>(v5657)
  t144 = (v5650 >> (zext<64>(extract<7:0>(v5639)) & 0x3f))
  t145 = (v5660 ^ v5633)
  t146 = (v5674 * v5622)
  t147 = (v5681 ^ v5467)
  t148 = concat(0x0, ((v5707 == 1) ? 0x1 : 0x0))
  t149 = (v5715 ^ v5713)
  t150 = (v5717 * v5713)
  t151 = (v5728 >> 0x3c)
  t152 = (v5737 >> 0x3a)
  t153 = zext<?>(v5750)
  t154 = (v5743 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
  t155 = (v5753 ^ v5739)
  t156 = (v5780 * v5713)
  t157 = (v5787 ^ v5467)
  t158 = (v5809 - v5576)
  t159 = (v5843 + v5835)
  t160 = zext<?>(v5904)
  t161 = zext<?>(v5909)
  t162 = zext<?>(v5917)
  t163 = zext<?>(v5926)
  t164 = zext<?>(v5933)
  t165 = (v5951 >> 0x15)
  t166 = zext<?>(v5960)
  t167 = zext<?>(v5970)
  t168 = zext<?>(v5973)
  t169 = zext<?>(v5981)
  t170 = zext<?>(v5989)
  t171 = (v5997 >> 0x16)
  t172 = zext<?>(v6008)
  t173 = zext<?>(v6011)
  t174 = zext<?>(v6028)
  t175 = concat(0x0, (((~(v6046) & ~(v6050)) == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v6063) & ~(v6067)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6071)
  t178 = zext<?>(v6082)
  t179 = zext<?>(v6090)
  t180 = zext<?>(v6099)
  t181 = zext<?>(v6108)
  t182 = (v6100 << 0x16)
  t183 = (v5990 | v6116)
  t184 = (v6139 >> 0x2b)
  t185 = zext<?>(v6148)
  t186 = (v6156 >> 0x2c)
  t187 = concat(0x0, (((~(v6181) & ~(v6185)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6189)
  t189 = concat(0x0, ((v6210 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v6214)
  t191 = zext<?>(v6222)
  t192 = concat(0x0, (((~(v6239) & ~(v6243)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6247)
  t194 = zext<?>(v6256)
  t195 = concat(0x0, ((v6277 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6281)
  t197 = zext<?>(v6289)
  t198 = zext<?>(v6297)
  t199 = zext<?>(v6306)
  t200 = zext<?>(v6315)
  t201 = zext<?>(v6324)
  t202 = (v6333 & v6123)
  t203 = (v6325 << 0x2c)
  t204 = (v6335 | v6342)
  t205 = (v6491 - v6349)
  t206 = (v6349 + v6501)
  t207 = (v6993 - v6505)
  t208 = (v7000 + v6984)
  t209 = (v6493 - v7020)
  t210 = (v7036 * v2818)
  t211 = (v7038 - v6505)
  t212 = (v7105 | v5029)
  t213 = (v7114 - v7098)
  t214 = (v7107 | v4989)
  t215 = concat(extract<63:8>(v7159), ((v7164 == 0) ? 0x1 : 0x0))
  t216 = (v7236 | v4387)
  t217 = concat(extract<63:8>(v7159), (((v7164 == 0) ? 0x1 : 0x0) | 0x1))
  t218 = concat(extract<63:8>(v7159), ((((v7164 == 0) ? 0x1 : 0x0) | 0x1) & 0xcb))
  t219 = zext<?>(v7260)
  t220 = (v7116 * v7263)
  t221 = (v7270 + v7274)
  t222 = (v7301 - v7303)
  t223 = concat(extract<63:8>(v7282), 0x1)
  t224 = concat(extract<63:8>(v7159), 0xca)
  t225 = concat(extract<63:8>(v7159), 0xcb)
  t226 = (v7238 | v4472)
  t227 = concat(0x0, ((v7336 == 0) ? 0x1 : 0x0))
  t228 = concat(0x0, (((v7336 == 0) ? 0x1 : 0x0) | 0x1))
  t229 = concat(0x0, ((((v7336 == 0) ? 0x1 : 0x0) | 0x1) & 0xcb))
  t230 = zext<?>(v7355)
  t231 = (v7358 * v7305)
  t232 = (v7365 + v7303)
  t233 = (v7377 - v7098)
  t234 = (v7379 * v7263)
  t235 = (v7387 + v7274)
  t236 = zext<?>(v7441)
  t237 = zext<?>(v7444)
  t238 = zext<?>(v7452)
  t239 = zext<?>(v7461)
  t240 = zext<?>(v7466)
  t241 = zext<?>(v7474)
  t242 = zext<?>(v7483)
  t243 = zext<?>(v7492)
  t244 = zext<?>(v7501)
  t245 = (v7511 >> 0x1e)
  t246 = (v7520 >> 0x1d)
  t247 = zext<?>(v7529)
  t248 = concat(0x0, ((v7546 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v7571)
  t251 = zext<?>(v7582)
  t252 = zext<?>(v7587)
  t253 = zext<?>(v7595)
  t254 = zext<?>(v7604)
  t255 = zext<?>(v7613)
  t256 = (v7605 << 0x1e)
  t257 = (v7502 | v7621)
  t258 = (v7635 >> 0x3c)
  t259 = (v7439 >> 0x3b)
  t260 = concat(extract<63:8>(v7644), (extract<7:0>(v7644) & 0x5))
  t261 = concat(0x28a2c2, ((v7660 == 1) ? 0x1 : 0x0))
  t262 = concat(extract<63:8>(v7572), ((v7673 == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((v7546 == 1) ? 0x1 : 0x0) & ((v7673 == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, ((((v7546 == 1) ? 0x1 : 0x0) & ((v7673 == 1) ? 0x1 : 0x0)) | ((v7660 == 1) ? 0x1 : 0x0)))
  t265 = concat(extract<63:8>(v7760), (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7775)
  t267 = zext<?>(v7783)
  t268 = concat(extract<63:8>(v7369), ((v7797 == 1) ? 0x1 : 0x0))
  t269 = concat(0x0, ((((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)))
  t270 = concat(0x0, (((((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0)))
  t271 = concat(0x0, ((((((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7644) & 0x5)))
  t272 = concat(0x0, (((((v7546 == 1) ? 0x1 : 0x0) & ((v7673 == 1) ? 0x1 : 0x0)) | ((v7660 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7637)))
  t273 = concat(0x0, ((((((v7546 == 1) ? 0x1 : 0x0) & ((v7673 == 1) ? 0x1 : 0x0)) | ((v7660 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7637)) - ((((((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7644) & 0x5))))
  t274 = (v7628 & v7839)
  t275 = concat(0x0, (((((((v7546 == 1) ? 0x1 : 0x0) & ((v7673 == 1) ? 0x1 : 0x0)) | ((v7660 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7637)) - ((((((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7644) & 0x5))) + 0x2))
  t276 = zext<?>(v7857)
  t277 = (v7858 << 0x3c)
  t278 = (v7869 + v7860)
  t279 = (v7877 - v7885)
  t280 = (v7897 - v7885)
  t281 = (v7970 - v7956)
  t282 = (v7990 + v7988)
  t283 = zext<?>(v9247)
  t284 = (v9237 * v9248)
  t285 = (v9255 + v8557)
  t286 = (v9485 * v9259)
  t287 = (v9513 + v9532)
  t288 = (v9567 * v9259)
  t289 = (v9585 + v9593)
  t290 = concat(extract<63:8>(v9259), 0x60)
  t291 = zext<?>(v9635)
  t292 = zext<?>(v9687)
  t293 = zext<?>(v9754)
  t294 = zext<?>(v9932)
  t295 = zext<?>(v10073)
  t296 = zext<?>(v10129)
  t297 = zext<?>(v10212)
  t298 = zext<?>(v10284)
  t299 = (v10394 * v10446)
  t300 = (v10452 + v10448)
  t301 = (v10460 - v10477)
  t302 = (v10489 + v10481)
  t303 = (v10573 * v10446)
  t304 = (v10581 + v10589)
  t305 = (v10593 - v10539)
  t306 = (v10609 + v10601)
  t307 = zext<?>(v10724)
  t308 = zext<?>(v10823)
  t309 = zext<?>(v10877)
  t310 = zext<?>(v10957)
  t311 = zext<?>(v11029)
  t312 = zext<?>(v11247)
  t313 = zext<?>(v11331)
  t314 = concat(0x0, (0x1 & v9529))
  t315 = zext<?>(v11632)
  t316 = (v11500 * v11633)
  t317 = (v12057 - v12065)
  t318 = (v12075 + v12067)
  t319 = (v12117 + v12065)
  t320 = (v12133 + v12125)
  t321 = (v12168 * v12170)
  t322 = -(v12255)
  t323 = (v12223 + v12267)
  t324 = (v12178 - v12271)
  t325 = (v12172 - v12255)
  t326 = (v12287 - v12267)
  t327 = (v12267 + v12255)
  t328 = (v12295 * v12311)
  t329 = (v12279 - v12313)
  t330 = (v12303 + v12313)
  t331 = -(v12370)
  t332 = (v12360 - v12370)
  t333 = (v12400 + v12404)
  t334 = (v12392 - v12404)
  t335 = (v12416 * v12426)
  t336 = (v12435 + v12408)
  t337 = (v12495 | v12439)
  t338 = (v12502 | v9983)
  t339 = (v12544 * v12527)
  t340 = (v12606 - v12593)
  t341 = (v12622 + v12614)
  t342 = (v12585 - v12593)
  t343 = (v12632 + v12642)
  t344 = (v12634 - v12642)
  t345 = (v12654 * v12439)
  t346 = (v12662 + v12646)
  t347 = concat(extract<63:8>(v12766), (v11631 | 0x70))
  t348 = zext<?>(v12776)
  t349 = zext<?>(v12779)
  t350 = (v13180 * v13171)
  t351 = -(v13324)
  t352 = (v13312 - v13324)
  t353 = (v13366 + v13358)
  t354 = (v13384 - v13350)
  t355 = (v13376 + v13396)
  t356 = (v13386 - v13396)
  t357 = (v13408 * v13169)
  t358 = (v13416 + v13400)
  t359 = -(v13453)
  t360 = (v13443 - v13453)
  t361 = (v13467 + v13491)
  t362 = (v13483 - v13491)
  t363 = (v13503 * v13169)
  t364 = (v13511 + v13495)
  t365 = (v13618 * v13644)
  t366 = (v13636 + v13646)
  t367 = (v13769 * v13644)
  t368 = (v13761 - v13777)
  t369 = (v13781 + v13753)
  t370 = (v13835 + v13777)
  t371 = (v13851 + v13025)
  t372 = (v13869 + v13867)
  t373 = (v14045 * v14043)
  t374 = (v14051 >> 0x20)
  t375 = (v14060 >> 0x3c)
  t376 = (v14053 >> (zext<64>(extract<7:0>(v14062)) & 0x3f))
  t377 = (v14069 ^ v14047)
  t378 = (v14078 * v14043)
  t379 = (v14085 ^ v14039)
  t380 = (v14041 << 0x30)
  t381 = (v14096 | v13935)
  t382 = (v14110 * v14089)
  t383 = -(v14112)
  t384 = (v14128 * v14089)
  t385 = (v14134 ^ v14039)
  t386 = (v14136 ^ v14130)
  t387 = (v14150 * v14089)
  t388 = (v14156 - v14152)
  t389 = extract<63:56>(v2048)
  t390 = extract<55:48>(v2048)
  t391 = extract<47:40>(v2048)
  t392 = extract<39:32>(v2048)
  t393 = extract<31:24>(v2048)
  t394 = extract<23:16>(v2048)
  t395 = extract<15:8>(v2048)
  t396 = extract<63:56>(v2050)
  t397 = extract<55:48>(v2050)
  t398 = extract<47:40>(v2050)
  t399 = extract<39:32>(v2050)
  t400 = extract<31:24>(v2050)
  t401 = extract<23:16>(v2050)
  t402 = extract<15:8>(v2050)
  t403 = extract<63:56>(v2054)
  t404 = extract<55:48>(v2054)
  t405 = extract<47:40>(v2054)
  t406 = extract<39:32>(v2054)
  t407 = extract<31:24>(v2054)
  t408 = extract<23:16>(v2054)
  t409 = extract<15:8>(v2054)
  t410 = extract<63:56>(v2058)
  t411 = extract<55:48>(v2058)
  t412 = extract<47:40>(v2058)
  t413 = extract<39:32>(v2058)
  t414 = extract<31:24>(v2058)
  t415 = extract<23:16>(v2058)
  t416 = extract<15:8>(v2058)
  t417 = extract<63:56>(v2056)
  t418 = extract<55:48>(v2056)
  t419 = extract<47:40>(v2056)
  t420 = extract<39:32>(v2056)
  t421 = extract<31:24>(v2056)
  t422 = extract<23:16>(v2056)
  t423 = extract<15:8>(v2056)
  t424 = extract<63:56>(v2051)
  t425 = extract<55:48>(v2051)
  t426 = extract<47:40>(v2051)
  t427 = extract<39:32>(v2051)
  t428 = extract<31:24>(v2051)
  t429 = extract<23:16>(v2051)
  t430 = extract<15:8>(v2051)
  t431 = extract<63:56>(v2053)
  t432 = extract<55:48>(v2053)
  t433 = extract<47:40>(v2053)
  t434 = extract<39:32>(v2053)
  t435 = extract<31:24>(v2053)
  t436 = extract<23:16>(v2053)
  t437 = extract<15:8>(v2053)
  t438 = extract<63:56>(v2055)
  t439 = extract<55:48>(v2055)
  t440 = extract<47:40>(v2055)
  t441 = extract<39:32>(v2055)
  t442 = extract<31:24>(v2055)
  t443 = extract<23:16>(v2055)
  t444 = extract<15:8>(v2055)
  t445 = extract<63:56>(v2057)
  t446 = extract<55:48>(v2057)
  t447 = extract<47:40>(v2057)
  t448 = extract<39:32>(v2057)
  t449 = extract<31:24>(v2057)
  t450 = extract<23:16>(v2057)
  t451 = extract<15:8>(v2057)
  t452 = extract<63:56>(v2403)
  t453 = extract<55:48>(v2403)
  t454 = extract<47:40>(v2403)
  t455 = extract<39:32>(v2403)
  t456 = extract<31:24>(v2403)
  t457 = extract<23:16>(v2403)
  t458 = extract<15:8>(v2403)
  t459 = extract<63:56>(v2059)
  t460 = extract<55:48>(v2059)
  t461 = extract<47:40>(v2059)
  t462 = extract<39:32>(v2059)
  t463 = extract<31:24>(v2059)
  t464 = extract<23:16>(v2059)
  t465 = extract<15:8>(v2059)
  t466 = extract<63:56>(v2049)
  t467 = extract<55:48>(v2049)
  t468 = extract<47:40>(v2049)
  t469 = extract<39:32>(v2049)
  t470 = extract<31:24>(v2049)
  t471 = extract<23:16>(v2049)
  t472 = extract<15:8>(v2049)
  t473 = extract<63:56>(v2818)
  t474 = extract<55:48>(v2818)
  t475 = extract<47:40>(v2818)
  t476 = extract<39:32>(v2818)
  t477 = extract<31:24>(v2818)
  t478 = extract<23:16>(v2818)
  t479 = extract<15:8>(v2818)
  t480 = extract<63:56>(v2831)
  t481 = extract<55:48>(v2831)
  t482 = extract<47:40>(v2831)
  t483 = extract<39:32>(v2831)
  t484 = extract<31:24>(v2831)
  t485 = extract<23:16>(v2831)
  t486 = extract<15:8>(v2831)
  t487 = extract<63:56>(v2990)
  t488 = extract<55:48>(v2990)
  t489 = extract<47:40>(v2990)
  t490 = extract<39:32>(v2990)
  t491 = extract<31:24>(v2990)
  t492 = extract<23:16>(v2990)
  t493 = extract<15:8>(v2990)
  t494 = extract<63:56>(v3009)
  t495 = extract<55:48>(v3009)
  t496 = extract<47:40>(v3009)
  t497 = extract<39:32>(v3009)
  t498 = extract<31:24>(v3009)
  t499 = extract<23:16>(v3009)
  t500 = extract<15:8>(v3009)
  t501 = extract<63:56>(v3041)
  t502 = extract<55:48>(v3041)
  t503 = extract<47:40>(v3041)
  t504 = extract<39:32>(v3041)
  t505 = extract<31:24>(v3041)
  t506 = extract<23:16>(v3041)
  t507 = extract<15:8>(v3041)
  t508 = extract<63:56>(v3080)
  t509 = extract<55:48>(v3080)
  t510 = extract<47:40>(v3080)
  t511 = extract<39:32>(v3080)
  t512 = extract<31:24>(v3080)
  t513 = extract<23:16>(v3080)
  t514 = extract<15:8>(v3080)
  t515 = extract<63:56>(v3093)
  t516 = extract<55:48>(v3093)
  t517 = extract<47:40>(v3093)
  t518 = extract<39:32>(v3093)
  t519 = extract<31:24>(v3093)
  t520 = extract<23:16>(v3093)
  t521 = extract<15:8>(v3093)
  t522 = extract<63:56>(v3106)
  t523 = extract<55:48>(v3106)
  t524 = extract<47:40>(v3106)
  t525 = extract<39:32>(v3106)
  t526 = extract<31:24>(v3106)
  t527 = extract<23:16>(v3106)
  t528 = extract<15:8>(v3106)
  t529 = extract<63:56>(v3119)
  t530 = extract<55:48>(v3119)
  t531 = extract<47:40>(v3119)
  t532 = extract<39:32>(v3119)
  t533 = extract<31:24>(v3119)
  t534 = extract<23:16>(v3119)
  t535 = extract<15:8>(v3119)
  t536 = extract<31:0>(v4246)
  t537 = extract<31:0>(v4339)
  t538 = extract<63:56>(v4387)
  t539 = extract<55:48>(v4387)
  t540 = extract<47:40>(v4387)
  t541 = extract<39:32>(v4387)
  t542 = extract<31:24>(v4387)
  t543 = extract<23:16>(v4387)
  t544 = extract<15:8>(v4387)
  t545 = extract<31:0>(v4424)
  t546 = extract<63:56>(v4472)
  t547 = extract<55:48>(v4472)
  t548 = extract<47:40>(v4472)
  t549 = extract<39:32>(v4472)
  t550 = extract<31:24>(v4472)
  t551 = extract<23:16>(v4472)
  t552 = extract<15:8>(v4472)
  t553 = extract<31:0>(v4595)
  t554 = extract<63:56>(v4657)
  t555 = extract<55:48>(v4657)
  t556 = extract<47:40>(v4657)
  t557 = extract<39:32>(v4657)
  t558 = extract<31:24>(v4657)
  t559 = extract<23:16>(v4657)
  t560 = extract<15:8>(v4657)
  t561 = extract<31:0>(v4696)
  t562 = extract<31:0>(v4819)
  t563 = extract<31:0>(v4890)
  t564 = extract<31:0>(v4959)
  t565 = extract<63:56>(v4989)
  t566 = extract<55:48>(v4989)
  t567 = extract<47:40>(v4989)
  t568 = extract<39:32>(v4989)
  t569 = extract<31:24>(v4989)
  t570 = extract<23:16>(v4989)
  t571 = extract<15:8>(v4989)
  t572 = extract<63:56>(v5029)
  t573 = extract<55:48>(v5029)
  t574 = extract<47:40>(v5029)
  t575 = extract<39:32>(v5029)
  t576 = extract<31:24>(v5029)
  t577 = extract<23:16>(v5029)
  t578 = extract<15:8>(v5029)
  t579 = extract<31:0>(v5135)
  t580 = extract<63:56>(v5183)
  t581 = extract<55:48>(v5183)
  t582 = extract<47:40>(v5183)
  t583 = extract<39:32>(v5183)
  t584 = extract<31:24>(v5183)
  t585 = extract<23:16>(v5183)
  t586 = extract<15:8>(v5183)
  t587 = extract<31:0>(v5244)
  t588 = extract<31:0>(v5346)
  t589 = extract<31:0>(v5428)
  t590 = extract<31:0>(v5495)
  t591 = extract<31:0>(v5639)
  t592 = (v5685 - v5692)
  t593 = extract<31:0>(v5730)
  t594 = extract<63:56>(v5791)
  t595 = extract<55:48>(v5791)
  t596 = extract<47:40>(v5791)
  t597 = extract<39:32>(v5791)
  t598 = extract<31:24>(v5791)
  t599 = extract<23:16>(v5791)
  t600 = extract<15:8>(v5791)
  t601 = extract<31:0>(v5902)
  t602 = (v5904 & 0x400)
  t603 = (v5909 + v5909)
  t604 = extract<31:0>((v5902 + v5907))
  t605 = (v5926 - v5917)
  t606 = (extract<31:0>(v5953) & 0x3000000)
  t607 = extract<31:0>(v5929)
  t608 = (v5970 & 0x3fffff)
  t609 = (v5926 & 0x3fffff)
  t610 = (v5933 & 0x3fffff)
  t611 = extract<31:0>(v6001)
  t612 = (v6008 & 0x3fffff)
  t613 = (extract<31:0>(v6001) + 0x1800000)
  t614 = (v5973 - v5981)
  t615 = (v5989 - v5981)
  t616 = (v6028 + extract<31:0>(v6052))
  t617 = (v6071 & 0x3fffff)
  t618 = (v6071 - v5960)
  t619 = (v6090 - extract<31:0>(v6069))
  t620 = (0x3fffff & v6099)
  t621 = (extract<31:0>(v6141) & 0xc)
  t622 = (v6011 - v6082)
  t623 = (0x1800000 + extract<31:0>(v6052))
  t624 = (v6189 & 0x3fffff)
  t625 = (extract<31:0>(v6212) & extract<31:0>(v6052))
  t626 = (v6214 | extract<31:0>(v6187))
  t627 = (v6108 - v6082)
  t628 = (v5960 + extract<31:0>(v6069))
  t629 = -(v6247)
  t630 = (v6256 & 0x3fffff)
  t631 = (extract<31:0>(v6279) & extract<31:0>(v6069))
  t632 = (v6281 | extract<31:0>(v6245))
  t633 = (v6289 + v6148)
  t634 = (0x6 + extract<31:0>(v6158))
  t635 = (v6306 + v6222)
  t636 = (v6315 - v6297)
  t637 = ((((v7164 == 0) ? 0x1 : 0x0) | 0x1) & 0xcb)
  t638 = zext<?>(v7259)
  t639 = extract<63:56>(v7282)
  t640 = extract<55:48>(v7282)
  t641 = extract<47:40>(v7282)
  t642 = extract<39:32>(v7282)
  t643 = extract<31:24>(v7282)
  t644 = extract<23:16>(v7282)
  t645 = extract<15:8>(v7282)
  t646 = ((((v7336 == 0) ? 0x1 : 0x0) | 0x1) & 0xcb)
  t647 = zext<?>(v7354)
  t648 = extract<63:56>(v7391)
  t649 = extract<55:48>(v7391)
  t650 = extract<47:40>(v7391)
  t651 = extract<39:32>(v7391)
  t652 = extract<31:24>(v7391)
  t653 = extract<23:16>(v7391)
  t654 = extract<15:8>(v7391)
  t655 = extract<63:56>(v7422)
  t656 = extract<55:48>(v7422)
  t657 = extract<47:40>(v7422)
  t658 = extract<39:32>(v7422)
  t659 = extract<31:24>(v7422)
  t660 = extract<23:16>(v7422)
  t661 = extract<15:8>(v7422)
  t662 = extract<31:0>(v7439)
  t663 = (v7441 & 0x1734e3c5)
  t664 = (v7444 + v7444)
  t665 = extract<31:0>((v7439 + v7437))
  t666 = (v7461 & 0x3fffffff)
  t667 = -(v7452)
  t668 = (v7474 + extract<31:0>(v7439))
  t669 = (v7483 + 0x1734e3c5)
  t670 = (v7492 & 0x3fffffff)
  t671 = (extract<31:0>(v7522) & 0x11458560)
  t672 = (v7466 - 0x1734e3c5)
  t673 = (v7501 - v7466)
  t674 = (extract<31:0>(v7513) + extract<31:0>(v7552))
  t675 = extract<31:0>((v7572 + v7580))
  t676 = (v7582 & 0x3fffffff)
  t677 = (v7582 - v7529)
  t678 = (v7595 - extract<31:0>(v7569))
  t679 = (0x3fffffff & v7604)
  t680 = (v7587 - 0x28a2c2b0)
  t681 = (v7571 & 0x3fffffff)
  t682 = (v7613 - v7587)
  t683 = extract<63:56>(v7088)
  t684 = extract<55:48>(v7088)
  t685 = extract<47:40>(v7088)
  t686 = extract<39:32>(v7088)
  t687 = extract<31:24>(v7088)
  t688 = extract<23:16>(v7088)
  t689 = extract<15:8>(v7088)
  t690 = extract<63:56>(v7725)
  t691 = extract<55:48>(v7725)
  t692 = extract<47:40>(v7725)
  t693 = extract<39:32>(v7725)
  t694 = extract<31:24>(v7725)
  t695 = extract<23:16>(v7725)
  t696 = extract<15:8>(v7725)
  t697 = extract<63:56>(v7369)
  t698 = extract<55:48>(v7369)
  t699 = extract<47:40>(v7369)
  t700 = extract<39:32>(v7369)
  t701 = extract<31:24>(v7369)
  t702 = extract<23:16>(v7369)
  t703 = extract<15:8>(v7369)
  t704 = extract<63:56>(v7760)
  t705 = extract<55:48>(v7760)
  t706 = extract<47:40>(v7760)
  t707 = extract<39:32>(v7760)
  t708 = extract<31:24>(v7760)
  t709 = extract<23:16>(v7760)
  t710 = extract<15:8>(v7760)
  t711 = (v7529 | extract<31:0>(v7569))
  t712 = -(v7775)
  t713 = (v7783 & 0x3fffffff)
  t714 = (((((((v7546 == 1) ? 0x1 : 0x0) & ((v7673 == 1) ? 0x1 : 0x0)) | ((v7660 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7637)) - ((((((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0) & ((v7797 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7644) & 0x5))) + 0x2)
  t715 = zext<?>(v7856)
  t716 = extract<63:56>(v7935)
  t717 = extract<55:48>(v7935)
  t718 = extract<47:40>(v7935)
  t719 = extract<39:32>(v7935)
  t720 = extract<31:24>(v7935)
  t721 = extract<23:16>(v7935)
  t722 = extract<15:8>(v7935)
  t723 = extract<63:56>(v8179)
  t724 = extract<55:48>(v8179)
  t725 = extract<47:40>(v8179)
  t726 = extract<39:32>(v8179)
  t727 = extract<31:24>(v8179)
  t728 = extract<23:16>(v8179)
  t729 = extract<15:8>(v8179)
  t730 = extract<63:56>(v8219)
  t731 = extract<55:48>(v8219)
  t732 = extract<47:40>(v8219)
  t733 = extract<39:32>(v8219)
  t734 = extract<31:24>(v8219)
  t735 = extract<23:16>(v8219)
  t736 = extract<15:8>(v8219)
  t737 = extract<63:56>(v8232)
  t738 = extract<55:48>(v8232)
  t739 = extract<47:40>(v8232)
  t740 = extract<39:32>(v8232)
  t741 = extract<31:24>(v8232)
  t742 = extract<23:16>(v8232)
  t743 = extract<15:8>(v8232)
  t744 = extract<63:56>(v8352)
  t745 = extract<55:48>(v8352)
  t746 = extract<47:40>(v8352)
  t747 = extract<39:32>(v8352)
  t748 = extract<31:24>(v8352)
  t749 = extract<23:16>(v8352)
  t750 = extract<15:8>(v8352)
  t751 = extract<63:56>(v8426)
  t752 = extract<55:48>(v8426)
  t753 = extract<47:40>(v8426)
  t754 = extract<39:32>(v8426)
  t755 = extract<31:24>(v8426)
  t756 = extract<23:16>(v8426)
  t757 = extract<15:8>(v8426)
  t758 = extract<63:56>(v8454)
  t759 = extract<55:48>(v8454)
  t760 = extract<47:40>(v8454)
  t761 = extract<39:32>(v8454)
  t762 = extract<31:24>(v8454)
  t763 = extract<23:16>(v8454)
  t764 = extract<15:8>(v8454)
  t765 = extract<63:56>(v8467)
  t766 = extract<55:48>(v8467)
  t767 = extract<47:40>(v8467)
  t768 = extract<39:32>(v8467)
  t769 = extract<31:24>(v8467)
  t770 = extract<23:16>(v8467)
  t771 = extract<15:8>(v8467)
  t772 = (extract<31:0>(v9245) >> 0x1f)
  t773 = extract<63:56>(v9362)
  t774 = extract<55:48>(v9362)
  t775 = extract<47:40>(v9362)
  t776 = extract<39:32>(v9362)
  t777 = extract<31:24>(v9362)
  t778 = extract<23:16>(v9362)
  t779 = extract<15:8>(v9362)
  t780 = extract<63:56>(v9259)
  t781 = extract<55:48>(v9259)
  t782 = extract<47:40>(v9259)
  t783 = extract<39:32>(v9259)
  t784 = extract<31:24>(v9247)
  t785 = extract<23:16>(v9247)
  t786 = extract<15:8>(v9247)
  t787 = extract<31:0>(v9633)
  t788 = extract<63:56>(v9820)
  t789 = extract<55:48>(v9820)
  t790 = extract<47:40>(v9820)
  t791 = extract<39:32>(v9820)
  t792 = extract<31:24>(v9820)
  t793 = extract<23:16>(v9820)
  t794 = extract<15:8>(v9820)
  t795 = extract<63:56>(v9835)
  t796 = extract<55:48>(v9835)
  t797 = extract<47:40>(v9835)
  t798 = extract<39:32>(v9835)
  t799 = extract<31:24>(v9835)
  t800 = extract<23:16>(v9835)
  t801 = extract<15:8>(v9835)
  t802 = extract<63:56>(v10491)
  t803 = extract<55:48>(v10491)
  t804 = extract<47:40>(v10491)
  t805 = extract<39:32>(v10491)
  t806 = extract<31:24>(v10491)
  t807 = extract<23:16>(v10491)
  t808 = extract<15:8>(v10491)
  t809 = extract<63:56>(v11077)
  t810 = extract<55:48>(v11077)
  t811 = extract<47:40>(v11077)
  t812 = extract<39:32>(v11077)
  t813 = extract<31:24>(v11077)
  t814 = extract<23:16>(v11077)
  t815 = extract<15:8>(v11077)
  t816 = extract<63:56>(v11092)
  t817 = extract<55:48>(v11092)
  t818 = extract<47:40>(v11092)
  t819 = extract<39:32>(v11092)
  t820 = extract<31:24>(v11092)
  t821 = extract<23:16>(v11092)
  t822 = extract<15:8>(v11092)
  t823 = (0x1 & v9529)
  t824 = zext<?>(v11631)
  t825 = extract<63:56>(v11633)
  t826 = extract<55:48>(v11633)
  t827 = extract<47:40>(v11633)
  t828 = extract<39:32>(v11633)
  t829 = extract<31:24>(v11632)
  t830 = extract<23:16>(v11632)
  t831 = extract<15:8>(v11632)
  t832 = extract<63:56>(v11646)
  t833 = extract<55:48>(v11646)
  t834 = extract<47:40>(v11646)
  t835 = extract<39:32>(v11646)
  t836 = extract<31:24>(v11646)
  t837 = extract<23:16>(v11646)
  t838 = extract<15:8>(v11646)
  t839 = extract<63:56>(v12149)
  t840 = extract<55:48>(v12149)
  t841 = extract<47:40>(v12149)
  t842 = extract<39:32>(v12149)
  t843 = extract<31:24>(v12149)
  t844 = extract<23:16>(v12149)
  t845 = extract<15:8>(v12149)
  t846 = extract<63:56>(v12441)
  t847 = extract<55:48>(v12441)
  t848 = extract<47:40>(v12441)
  t849 = extract<39:32>(v12441)
  t850 = extract<31:24>(v12441)
  t851 = extract<23:16>(v12441)
  t852 = extract<15:8>(v12441)
  t853 = extract<63:56>(v12439)
  t854 = extract<55:48>(v12439)
  t855 = extract<47:40>(v12439)
  t856 = extract<39:32>(v12439)
  t857 = extract<63:56>(v12564)
  t858 = extract<55:48>(v12564)
  t859 = extract<47:40>(v12564)
  t860 = extract<39:32>(v12564)
  t861 = extract<31:24>(v12564)
  t862 = extract<23:16>(v12564)
  t863 = extract<15:8>(v12564)
  t864 = extract<63:56>(v12666)
  t865 = extract<55:48>(v12666)
  t866 = extract<47:40>(v12666)
  t867 = extract<39:32>(v12666)
  t868 = extract<31:24>(v12666)
  t869 = extract<23:16>(v12666)
  t870 = extract<15:8>(v12666)
  t871 = (v11631 | 0x70)
  t872 = zext<?>(v12775)
  t873 = (v12776 & 0x1)
  t874 = extract<63:56>(v13025)
  t875 = extract<55:48>(v13025)
  t876 = extract<47:40>(v13025)
  t877 = extract<39:32>(v13025)
  t878 = extract<31:24>(v13025)
  t879 = extract<23:16>(v13025)
  t880 = extract<15:8>(v13025)
  t881 = extract<63:56>(v12348)
  t882 = extract<55:48>(v12348)
  t883 = extract<47:40>(v12348)
  t884 = extract<39:32>(v12348)
  t885 = extract<31:24>(v12348)
  t886 = extract<23:16>(v12348)
  t887 = extract<15:8>(v12348)
  t888 = extract<63:56>(v13049)
  t889 = extract<55:48>(v13049)
  t890 = extract<47:40>(v13049)
  t891 = extract<39:32>(v13049)
  t892 = extract<31:24>(v13049)
  t893 = extract<23:16>(v13049)
  t894 = extract<15:8>(v13049)
  t895 = extract<63:56>(v13062)
  t896 = extract<55:48>(v13062)
  t897 = extract<47:40>(v13062)
  t898 = extract<39:32>(v13062)
  t899 = extract<31:24>(v13062)
  t900 = extract<23:16>(v13062)
  t901 = extract<15:8>(v13062)
  t902 = extract<63:56>(v13075)
  t903 = extract<55:48>(v13075)
  t904 = extract<47:40>(v13075)
  t905 = extract<39:32>(v13075)
  t906 = extract<31:24>(v13075)
  t907 = extract<23:16>(v13075)
  t908 = extract<15:8>(v13075)
  t909 = extract<63:56>(v13192)
  t910 = extract<55:48>(v13192)
  t911 = extract<47:40>(v13192)
  t912 = extract<39:32>(v13192)
  t913 = extract<31:24>(v13192)
  t914 = extract<23:16>(v13192)
  t915 = extract<15:8>(v13192)
  t916 = extract<63:56>(v13420)
  t917 = extract<55:48>(v13420)
  t918 = extract<47:40>(v13420)
  t919 = extract<39:32>(v13420)
  t920 = extract<31:24>(v13420)
  t921 = extract<23:16>(v13420)
  t922 = extract<15:8>(v13420)
  t923 = extract<63:56>(v13515)
  t924 = extract<55:48>(v13515)
  t925 = extract<47:40>(v13515)
  t926 = extract<39:32>(v13515)
  t927 = extract<31:24>(v13515)
  t928 = extract<23:16>(v13515)
  t929 = extract<15:8>(v13515)
  t930 = extract<63:56>(v13650)
  t931 = extract<55:48>(v13650)
  t932 = extract<47:40>(v13650)
  t933 = extract<39:32>(v13650)
  t934 = extract<31:24>(v13650)
  t935 = extract<23:16>(v13650)
  t936 = extract<15:8>(v13650)
  t937 = extract<63:56>(v13917)
  t938 = extract<55:48>(v13917)
  t939 = extract<47:40>(v13917)
  t940 = extract<39:32>(v13917)
  t941 = extract<31:24>(v13917)
  t942 = extract<23:16>(v13917)
  t943 = extract<15:8>(v13917)
  t944 = extract<63:56>(v13925)
  t945 = extract<55:48>(v13925)
  t946 = extract<47:40>(v13925)
  t947 = extract<39:32>(v13925)
  t948 = extract<31:24>(v13925)
  t949 = extract<23:16>(v13925)
  t950 = extract<15:8>(v13925)
  t951 = extract<63:56>(v13957)
  t952 = extract<55:48>(v13957)
  t953 = extract<47:40>(v13957)
  t954 = extract<39:32>(v13957)
  t955 = extract<31:24>(v13957)
  t956 = extract<23:16>(v13957)
  t957 = extract<15:8>(v13957)
  t958 = extract<63:56>(v13955)
  t959 = extract<55:48>(v13955)
  t960 = extract<47:40>(v13955)
  t961 = extract<39:32>(v13955)
  t962 = extract<31:24>(v13955)
  t963 = extract<23:16>(v13955)
  t964 = extract<15:8>(v13955)
  t965 = extract<7:0>(v14103)
  t966 = (0x2 * extract<7:0>(v14103))
  t967 = (0x3 * extract<7:0>(v14103))
  t968 = (0x4 * extract<7:0>(v14103))
  t969 = (0x5 * extract<7:0>(v14103))
  t970 = (0x6 * extract<7:0>(v14103))
  t971 = (0x7 * extract<7:0>(v14103))
  t972 = (0x8 * extract<7:0>(v14103))
  t973 = (0x9 * extract<7:0>(v14103))
  t974 = (0xa * extract<7:0>(v14103))
  t975 = (0xb * extract<7:0>(v14103))
  t976 = (0xc * extract<7:0>(v14103))
  t977 = (0xd * extract<7:0>(v14103))
  t978 = (0xe * extract<7:0>(v14103))
  t979 = (0xf * extract<7:0>(v14103))
  t980 = (0x10 * extract<7:0>(v14103))
  t981 = (0x11 * extract<7:0>(v14103))
  t982 = (0x12 * extract<7:0>(v14103))
  t983 = (0x13 * extract<7:0>(v14103))
  t984 = (0x14 * extract<7:0>(v14103))
  t985 = (0x15 * extract<7:0>(v14103))
  t986 = (0x16 * extract<7:0>(v14103))
  t987 = (0x17 * extract<7:0>(v14103))
  t988 = (0x18 * extract<7:0>(v14103))
  t989 = (0x19 * extract<7:0>(v14103))
  t990 = (0x1a * extract<7:0>(v14103))
  t991 = (0x1b * extract<7:0>(v14103))
  t992 = (0x1c * extract<7:0>(v14103))
  t993 = (0x1d * extract<7:0>(v14103))
  t994 = (0x1e * extract<7:0>(v14103))
  t995 = (0x1f * extract<7:0>(v14103))
  t996 = (0x20 * extract<7:0>(v14103))
  t997 = (0x21 * extract<7:0>(v14103))
  t998 = (0x22 * extract<7:0>(v14103))
  t999 = (0x23 * extract<7:0>(v14103))
  t1000 = (0x24 * extract<7:0>(v14103))
  t1001 = (0x25 * extract<7:0>(v14103))
  t1002 = (0x26 * extract<7:0>(v14103))
  t1003 = (0x27 * extract<7:0>(v14103))
  t1004 = (0x28 * extract<7:0>(v14103))
  t1005 = (0x29 * extract<7:0>(v14103))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425e133f: mov rax, qword ptr [r12]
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

    // 0x141405f0d: mov r10, rdx
    r10 = v2889;

    // 0x141405f24: mov rdx, rsi
    rdx = v2930;

    // 0x141405f4b: add rcx, rdi
    rcx = v2972;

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

    // 0x1414060cc: mov r9, r13
    r9 = v3188;

    // 0x1414060d6: mov r13, qword ptr [rbp - 0x88]
    r13 = v2891;

    // 0x1414060f3: or rdx, rcx
    rdx = v3357;

    // 0x141406104: xor r15, r10
    r15 = v3448;

    // 0x14140610b: mov rdx, r15
    rdx = v3457;

    // 0x141406119: mov r12, r15
    r12 = v3457;

    // 0x14140614d: imul r14, rcx
    r14 = v3424;

    // 0x14140615b: mov rcx, rsi
    rcx = v3565;

    // 0x141406198: sub rdi, rcx
    rdi = v3621;

    // 0x1414061ce: sub rsi, rcx
    rsi = v3565;

    // 0x1414061d1: add rax, rcx
    rax = v3700;

    // 0x1414061d4: sub rsi, rdx
    rsi = v3708;

    // 0x1414061d7: add rax, rdx
    rax = v3716;

    // 0x1414061de: add rax, rsi
    rax = v3732;

    // 0x141406202: mov r13, r9
    r13 = v3400;

    // 0x14140622d: add rax, rsi
    rax = v3811;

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

    // 0x1414062e8: mov rbx, rax
    rbx = v3844;

    // 0x1414062eb: xor rbx, r10
    rbx = v4038;

    // 0x1414062f2: mov rdx, rbx
    rdx = v4049;

    // 0x1414062f9: mov r14, rbx
    r14 = v4049;

    // 0x14140634c: mov r14, rax
    r14 = v3844;

    // 0x14140634f: xor r14, rbx
    r14 = v4144;

    // 0x141406356: mov rdx, r14
    rdx = v4155;

    // 0x14140635d: mov r15, r14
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
    rcx = v4492;

    // 0x14140646e: imul r8, rcx
    r8 = v4120;

    // 0x141406472: mov r11, r13
    r11 = v3781;

    // 0x141406481: mov r13, qword ptr [rbp - 0x10]
    r13 = v2889;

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

    // 0x1414064dc: xor r12, rbx
    r12 = t42;

    // 0x1414064eb: xor rcx, r12
    rcx = t43;

    // 0x1414064f5: sete dl
    rdx = t44;

    // 0x1414064f8: mov r15, rdx
    r15 = v4675;

    // 0x141406509: xor rsi, r9
    rsi = t45;

    // 0x14140650c: imul rsi, r9
    rsi = t46;

    // 0x141406510: mov rdx, rsi
    rdx = v4690;

    // 0x141406513: shr rdx, 0x3c
    rdx = t47;

    // 0x141406517: mov r10, rsi
    r10 = v4690;

    // 0x14140651c: shr r10, cl
    r10 = t48;

    // 0x14140651f: mov ecx, edx
    rcx = t49;

    // 0x141406521: shr r10, cl
    r10 = t50;

    // 0x14140652b: xor r10, rsi
    r10 = t51;

    // 0x14140652e: imul r10, r9
    r10 = t52;

    // 0x141406532: xor r10, rbx
    r10 = t53;

    // 0x141406535: add r14, r8
    r14 = v4512;

    // 0x141406538: sub r10, r14
    r10 = t54;

    // 0x141406545: add rax, r10
    rax = t55;

    // 0x14140654c: add rax, r14
    rax = v4760;

    // 0x14140654f: mov r8, rax
    r8 = v4790;

    // 0x14140655c: mov r14, qword ptr [rbp - 0x60]
    r14 = v3041;

    // 0x141406560: mov r9, r14
    r9 = v4802;

    // 0x141406563: xor r9, r10
    r9 = t56;

    // 0x141406566: imul r9, r10
    r9 = t57;

    // 0x14140656a: mov rdx, r9
    rdx = v4813;

    // 0x14140656d: shr rdx, 0x3c
    rdx = t58;

    // 0x141406571: mov r15, r11
    r15 = v4516;

    // 0x14140657b: mov rdi, r9
    rdi = v4813;

    // 0x141406580: shr rdi, cl
    rdi = t59;

    // 0x141406583: mov ecx, edx
    rcx = t60;

    // 0x141406585: shr rdi, cl
    rdi = t61;

    // 0x141406588: xor rdi, r9
    rdi = t62;

    // 0x141406595: mov rbx, r14
    rbx = v4802;

    // 0x141406598: xor rbx, r11
    rbx = t63;

    // 0x14140659b: imul rbx, r11
    rbx = t64;

    // 0x14140659f: mov rdx, rbx
    rdx = v4884;

    // 0x1414065a2: shr rdx, 0x3c
    rdx = t65;

    // 0x1414065a6: mov r9, rbx
    r9 = v4884;

    // 0x1414065ab: shr r9, cl
    r9 = t66;

    // 0x1414065ae: mov ecx, edx
    rcx = t67;

    // 0x1414065b0: shr r9, cl
    r9 = t68;

    // 0x1414065b3: imul rdi, r10
    rdi = t69;

    // 0x1414065b7: xor r9, rbx
    r9 = t70;

    // 0x1414065ba: imul r9, r11
    r9 = t71;

    // 0x1414065be: xor rdi, r9
    rdi = t72;

    // 0x1414065cb: mov r11, r14
    r11 = v4802;

    // 0x1414065ce: mov r12, r14
    r12 = v4802;

    // 0x1414065d1: xor r11, r10
    r11 = t73;

    // 0x1414065d4: imul r11, r10
    r11 = t74;

    // 0x1414065d8: mov rdx, r11
    rdx = v4953;

    // 0x1414065db: shr rdx, 0x3c
    rdx = t75;

    // 0x1414065df: mov rbx, r11
    rbx = v4953;

    // 0x1414065e4: shr rbx, cl
    rbx = t76;

    // 0x1414065e7: mov ecx, edx
    rcx = t77;

    // 0x1414065e9: shr rbx, cl
    rbx = t78;

    // 0x1414065f6: xor rcx, rdi
    rcx = t79;

    // 0x1414065f9: mov rdx, rcx
    rdx = v4989;

    // 0x141406603: xor rbx, r11
    rbx = t80;

    // 0x141406606: imul rbx, r10
    rbx = t81;

    // 0x14140660a: xor rbx, r9
    rbx = t82;

    // 0x141406617: xor rdi, rbx
    rdi = t83;

    // 0x141406624: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3610;

    // 0x141406635: mov r14, r8
    r14 = v4798;

    // 0x14140664a: mov rbx, r10
    rbx = v5094;

    // 0x14140664d: mov rcx, rdx
    rcx = v4996;

    // 0x141406650: or rcx, rdi
    rcx = t84;

    // 0x141406653: sete dil
    rdi = t85;

    // 0x141406657: and dil, sil
    rdi = t86;

    // 0x141406664: mov r10, r12
    r10 = v4944;

    // 0x141406667: xor r10, r8
    r10 = t87;

    // 0x14140666a: imul r10, r8
    r10 = t88;

    // 0x14140666e: mov rdx, r10
    rdx = v5129;

    // 0x141406671: shr rdx, 0x3c
    rdx = t89;

    // 0x141406675: mov r11, r10
    r11 = v5129;

    // 0x14140667a: shr r11, cl
    r11 = t90;

    // 0x14140667d: mov ecx, edx
    rcx = t91;

    // 0x14140667f: shr r11, cl
    r11 = t92;

    // 0x141406682: xor r11, r10
    r11 = t93;

    // 0x141406685: imul r11, r8
    r11 = t94;

    // 0x141406689: xor r11, r9
    r11 = t95;

    // 0x141406696: xor rcx, r11
    rcx = t96;

    // 0x1414066a5: sete dl
    rdx = t97;

    // 0x1414066ae: mov rsi, rdx
    rsi = v5207;

    // 0x1414066bf: mov r8, r12
    r8 = v4944;

    // 0x1414066c2: xor r8, rdi
    r8 = t98;

    // 0x1414066c5: imul r8, rdi
    r8 = t99;

    // 0x1414066c9: mov rdx, r8
    rdx = v5238;

    // 0x1414066cc: shr rdx, 0x3c
    rdx = t100;

    // 0x1414066d0: mov r10, r8
    r10 = v5238;

    // 0x1414066d5: shr r10, cl
    r10 = t101;

    // 0x1414066d8: mov ecx, edx
    rcx = t102;

    // 0x1414066da: shr r10, cl
    r10 = t103;

    // 0x1414066dd: xor r10, r8
    r10 = t104;

    // 0x1414066e0: imul r10, rdi
    r10 = t105;

    // 0x1414066e4: xor r10, r9
    r10 = t106;

    // 0x1414066e7: sub r10, r14
    r10 = t107;

    // 0x1414066ea: sub r10, rbx
    r10 = v5290;

    // 0x1414066fe: add r14, r10
    r14 = t108;

    // 0x14140670b: mov r12, qword ptr [rbp - 0x28]
    r12 = v2831;

    // 0x14140670f: mov r9, r12
    r9 = v5329;

    // 0x141406712: xor r9, r8
    r9 = t109;

    // 0x141406715: imul r9, r8
    r9 = t110;

    // 0x141406719: mov rdx, r9
    rdx = v5340;

    // 0x14140671c: shr rdx, 0x3c
    rdx = t111;

    // 0x141406720: mov r11, r15
    r11 = v4826;

    // 0x141406731: mov rdi, r9
    rdi = v5340;

    // 0x141406736: shr rdi, cl
    rdi = t112;

    // 0x141406739: mov ecx, edx
    rcx = t113;

    // 0x14140673b: shr rdi, cl
    rdi = t114;

    // 0x14140673e: xor rdi, r9
    rdi = t115;

    // 0x14140674b: mov r10, r12
    r10 = v5329;

    // 0x14140674e: xor r10, r9
    r10 = t116;

    // 0x141406751: imul r10, r9
    r10 = t117;

    // 0x141406755: mov rdx, r10
    rdx = v5422;

    // 0x141406758: shr rdx, 0x3c
    rdx = t118;

    // 0x14140675c: mov r15, r10
    r15 = v5422;

    // 0x141406761: shr r15, cl
    r15 = t119;

    // 0x141406764: mov ecx, edx
    rcx = t120;

    // 0x141406766: shr r15, cl
    r15 = t121;

    // 0x141406769: imul rdi, r8
    rdi = t122;

    // 0x14140676d: xor r15, r10
    r15 = t123;

    // 0x141406770: imul r15, r9
    r15 = t124;

    // 0x141406774: xor rdi, r15
    rdi = t125;

    // 0x141406781: mov r9, r12
    r9 = v5329;

    // 0x141406784: xor r9, r8
    r9 = t126;

    // 0x141406787: imul r9, r8
    r9 = t127;

    // 0x14140678b: mov rdx, r9
    rdx = v5489;

    // 0x14140678e: shr rdx, 0x3c
    rdx = t128;

    // 0x141406792: mov r10, r9
    r10 = v5489;

    // 0x141406797: shr r10, cl
    r10 = t129;

    // 0x14140679a: mov ecx, edx
    rcx = t130;

    // 0x14140679c: shr r10, cl
    r10 = t131;

    // 0x1414067a9: xor rcx, rdi
    rcx = t132;

    // 0x1414067ac: xor r10, r9
    r10 = t133;

    // 0x1414067af: imul r10, r8
    r10 = t134;

    // 0x1414067b3: xor r10, r15
    r10 = t135;

    // 0x1414067c0: xor rdx, r10
    rdx = t136;

    // 0x1414067ca: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3679;

    // 0x1414067d5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4798;

    // 0x1414067d9: add r13, rbx
    r13 = v5576;

    // 0x1414067f5: or rdx, rcx
    rdx = t137;

    // 0x1414067f8: sete dil
    rdi = t138;

    // 0x141406806: mov r10, r12
    r10 = v5329;

    // 0x141406809: xor r10, r9
    r10 = t139;

    // 0x14140680c: imul r10, r9
    r10 = t140;

    // 0x141406810: mov rdx, r10
    rdx = v5633;

    // 0x141406813: shr rdx, 0x3c
    rdx = t141;

    // 0x141406817: mov r11, r10
    r11 = v5633;

    // 0x14140681c: shr r11, cl
    r11 = t142;

    // 0x14140681f: mov ecx, edx
    rcx = t143;

    // 0x141406821: shr r11, cl
    r11 = t144;

    // 0x141406827: xor r11, r10
    r11 = t145;

    // 0x14140682a: imul r11, r9
    r11 = t146;

    // 0x14140682e: xor r11, r15
    r11 = t147;

    // 0x141406840: sete dl
    rdx = t148;

    // 0x141406843: mov rsi, rdx
    rsi = v5709;

    // 0x141406850: mov rcx, r12
    rcx = v5329;

    // 0x141406853: xor rcx, r9
    rcx = t149;

    // 0x141406856: imul rcx, r9
    rcx = t150;

    // 0x14140685a: mov rdx, rcx
    rdx = v5724;

    // 0x14140685d: shr rdx, 0x3c
    rdx = t151;

    // 0x141406861: mov r11, rcx
    r11 = v5724;

    // 0x141406864: mov r10, rcx
    r10 = v5724;

    // 0x141406869: shr r11, cl
    r11 = t152;

    // 0x14140686c: mov ecx, edx
    rcx = t153;

    // 0x14140686e: shr r11, cl
    r11 = t154;

    // 0x14140687b: xor r11, r10
    r11 = t155;

    // 0x14140687e: imul r11, r9
    r11 = t156;

    // 0x141406882: xor r11, r15
    r11 = t157;

    // 0x141406889: mov rax, r11
    rax = v5791;

    // 0x14140688c: sub rax, rbx
    rax = t158;

    // 0x14140688f: sub rax, qword ptr [rbp - 0xa0]
    rax = v5811;

    // 0x141406896: sub rax, r14
    rax = v5819;

    // 0x141406899: sub rax, r8
    rax = v5827;

    // 0x1414068a6: add rcx, rax
    rcx = t159;

    // 0x1414068b0: add r13, r8
    r13 = v5853;

    // 0x1414068c4: add rax, rcx
    rax = v5871;

    // 0x1414068cb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3041;

    // 0x1414068cf: mov ecx, edx
    rcx = t160;

    // 0x1414068d1: mov r14, qword ptr [rbp - 0x58]
    r14 = v3028;

    // 0x1414068d5: and ecx, r14d
    rcx = t161;

    // 0x1414068d8: add ecx, ecx
    rcx = t162;

    // 0x1414068da: lea eax, [rdx + r14]
    rax = t163;

    // 0x1414068de: mov r8, rdx
    r8 = v5902;

    // 0x1414068e1: mov edi, eax
    rdi = t163;

    // 0x1414068e3: sub eax, ecx
    rax = t164;

    // 0x1414068e5: mov rdx, r14
    rdx = v5907;

    // 0x1414068ec: mov rcx, r8
    rcx = v5929;

    // 0x1414068ef: shr rcx, 0x15
    rcx = t165;

    // 0x1414068f3: and ecx, edx
    rcx = t166;

    // 0x1414068fa: mov esi, r8d
    rsi = t167;

    // 0x1414068fd: and esi, edx
    rsi = t168;

    // 0x1414068ff: and edi, edx
    rdi = t169;

    // 0x141406901: and eax, edx
    rax = t170;

    // 0x141406903: mov r11, r8
    r11 = v5929;

    // 0x141406906: mov r15, r8
    r15 = v5929;

    // 0x141406909: shr r11, 0x16
    r11 = t171;

    // 0x14140690d: mov r9d, r11d
    r9 = t172;

    // 0x141406910: and r9d, edx
    r9 = t173;

    // 0x141406913: mov r8, r14
    r8 = v5907;

    // 0x14140691a: add r11d, r8d
    r11 = t174;

    // 0x141406921: seta bl
    rbx = t175;

    // 0x141406928: seta sil
    rsi = t176;

    // 0x14140692c: add r11d, ebx
    r11 = t177;

    // 0x14140692f: mov r10d, r11d
    r10 = t177;

    // 0x141406932: and r10d, edx
    r10 = t178;

    // 0x141406935: sub r11d, ecx
    r11 = t179;

    // 0x141406938: sub r11d, esi
    r11 = t180;

    // 0x14140693b: and edx, r11d
    rdx = t181;

    // 0x14140693e: shl r11, 0x16
    r11 = t182;

    // 0x141406942: or rax, r11
    rax = t183;

    // 0x141406945: mov rdi, r14
    rdi = v5907;

    // 0x14140694c: mov r11, r15
    r11 = v5999;

    // 0x14140694f: shr r11, 0x2b
    r11 = t184;

    // 0x141406953: and r11d, r14d
    r11 = t185;

    // 0x141406956: mov r14, r15
    r14 = v5999;

    // 0x141406959: shr r14, 0x2c
    r14 = t186;

    // 0x141406967: seta r15b
    r15 = t187;

    // 0x14140696b: add r8d, ebx
    r8 = t188;

    // 0x141406978: sete r9b
    r9 = t189;

    // 0x14140697c: and r9d, ebx
    r9 = t190;

    // 0x14140697f: or r9d, r15d
    r9 = t191;

    // 0x141406987: seta bl
    rbx = t192;

    // 0x14140698a: add ecx, esi
    rcx = t193;

    // 0x14140698c: neg ecx
    rcx = t194;

    // 0x141406996: sete dl
    rdx = t195;

    // 0x141406999: and edx, esi
    rdx = t196;

    // 0x14140699b: or edx, ebx
    rdx = t197;

    // 0x14140699d: add edx, r11d
    rdx = t198;

    // 0x1414069a0: add edi, r14d
    rdi = t199;

    // 0x1414069a3: add edi, r9d
    rdi = t200;

    // 0x1414069a6: sub edi, edx
    rdi = t201;

    // 0x1414069b2: and r11, rax
    r11 = t202;

    // 0x1414069b5: shl rdi, 0x2c
    rdi = t203;

    // 0x1414069b9: or r11, rdi
    r11 = t204;

    // 0x1414069bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4724;

    // 0x1414069c0: or rcx, qword ptr [rbp - 0xb0]
    rcx = v4535;

    // 0x1414069cb: mov r12, qword ptr [rbp - 0x20]
    r12 = v4291;

    // 0x1414069cf: or r12, rcx
    r12 = v6358;

    // 0x1414069d2: or r12, qword ptr [rbp - 0x18]
    r12 = v3533;

    // 0x1414069df: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3067;

    // 0x1414069e6: mov r8, r15
    r8 = v6405;

    // 0x1414069ec: mov rsi, r15
    rsi = v6405;

    // 0x1414069fd: mov rax, rdx
    rax = v6432;

    // 0x141406a0b: mov r14, rdi
    r14 = v6445;

    // 0x141406a1d: add r14, rcx
    r14 = v6458;

    // 0x141406a20: mov r9, r14
    r9 = v6473;

    // 0x141406a23: add r14, rax
    r14 = v6438;

    // 0x141406a26: mov r10, qword ptr [rbp - 0x40]
    r10 = v2818;

    // 0x141406a2a: sub r10, r11
    r10 = t205;

    // 0x141406a2d: imul r12, r10
    r12 = v6493;

    // 0x141406a31: add r11, r12
    r11 = t206;

    // 0x141406a34: mov rax, qword ptr [rbp - 0x30]
    rax = v5207;

    // 0x141406a38: or rax, qword ptr [rbp - 0x38]
    rax = v5081;

    // 0x141406aab: mov rsi, rax
    rsi = v6542;

    // 0x141406af6: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3744;

    // 0x141406afd: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3823;

    // 0x141406b68: sub rcx, r11
    rcx = t207;

    // 0x141406b6b: add rcx, rax
    rcx = t208;

    // 0x141406b73: add r12, rcx
    r12 = v6501;

    // 0x141406b76: sub r10, r12
    r10 = t209;

    // 0x141406b83: imul r14, qword ptr [rbp - 0x40]
    r14 = t210;

    // 0x141406b88: sub r14, r11
    r14 = t211;

    // 0x141406b8b: lea rax, [r11 + rcx]
    rax = v6505;

    // 0x141406b8f: sub r14, rcx
    r14 = v7042;

    // 0x141406b92: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5596;

    // 0x141406b9a: add rax, r10
    rax = v7050;

    // 0x141406b9d: sub r14, r10
    r14 = v7052;

    // 0x141406ba0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5762;

    // 0x141406ba8: add r14, rax
    r14 = v7066;

    // 0x141406bbc: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5183;

    // 0x141406bc3: or rdi, qword ptr [rbp - 0xc0]
    rdi = t212;

    // 0x141406bca: mov rax, qword ptr [rbp - 0x70]
    rax = v2990;

    // 0x141406bce: sub rax, r11
    rax = t213;

    // 0x141406bd1: mov r8, rsi
    r8 = v7082;

    // 0x141406bd4: mov r15, rsi
    r15 = v7082;

    // 0x141406bd7: or r8, rcx
    r8 = v7060;

    // 0x141406bda: mov r13, r8
    r13 = v7128;

    // 0x141406beb: or rdi, qword ptr [rbp - 0xc8]
    rdi = t214;

    // 0x141406bf2: setne dil
    rdi = t215;

    // 0x141406c07: mov r12, qword ptr [rbp - 0x38]
    r12 = v5081;

    // 0x141406c0b: or r12, rcx
    r12 = v7060;

    // 0x141406c0e: or r12, qword ptr [rbp - 0x30]
    r12 = v5207;

    // 0x141406c12: mov r8, qword ptr [rbp - 0x118]
    r8 = v3080;

    // 0x141406c19: mov r9, qword ptr [rbp - 0x110]
    r9 = v3145;

    // 0x141406c20: sub r8, r9
    r8 = v7194;

    // 0x141406c23: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6358;

    // 0x141406c27: or rsi, r12
    rsi = v7187;

    // 0x141406c2a: or rsi, r15
    rsi = v7126;

    // 0x141406c2d: mov rcx, r15
    rcx = v7126;

    // 0x141406c34: add rsi, r9
    rsi = v7196;

    // 0x141406c37: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4657;

    // 0x141406c3e: or r15, qword ptr [rbp - 0xd8]
    r15 = t216;

    // 0x141406c45: or dil, r10b
    rdi = t217;

    // 0x141406c48: and dil, bl
    rdi = t218;

    // 0x141406c4b: movzx r8d, dil
    r8 = t219;

    // 0x141406c4f: or r8, r13
    r8 = v7261;

    // 0x141406c52: imul rax, r8
    rax = t220;

    // 0x141406c59: add rax, rdx
    rax = t221;

    // 0x141406c60: mov r9, qword ptr [rbp - 0x130]
    r9 = v3093;

    // 0x141406c67: mov r10, qword ptr [rbp - 0x128]
    r10 = v3132;

    // 0x141406c6e: sub r9, r10
    r9 = t222;

    // 0x141406c71: or r12, rcx
    r12 = v7222;

    // 0x141406c74: mov al, byte ptr [rbp - 3]
    rax = t223;

    // 0x141406c77: mov dil, byte ptr [rbp - 1]
    rdi = t224;

    // 0x141406c7b: or dil, al
    rdi = t225;

    // 0x141406c7e: or r15, qword ptr [rbp - 0xe0]
    r15 = t226;

    // 0x141406c85: setne bl
    rbx = t227;

    // 0x141406c88: or bl, al
    rbx = t228;

    // 0x141406c8a: and bl, dil
    rbx = t229;

    // 0x141406c8d: movzx edi, bl
    rdi = t230;

    // 0x141406c90: or rdi, r12
    rdi = v7356;

    // 0x141406c93: imul rdi, r9
    rdi = t231;

    // 0x141406c97: add rdi, r10
    rdi = t232;

    // 0x141406c9a: mov rax, qword ptr [rbp - 0x78]
    rax = v3009;

    // 0x141406c9e: sub rax, r11
    rax = t233;

    // 0x141406ca1: imul rax, r8
    rax = t234;

    // 0x141406ca5: add rax, rdx
    rax = t235;

    // 0x141406cac: mov r13, qword ptr [rbp - 0x138]
    r13 = v3119;

    // 0x141406cb3: sub r13, qword ptr [rbp - 0x68]
    r13 = v7410;

    // 0x141406cb7: mov rax, qword ptr [rbp - 0x20]
    rax = v6385;

    // 0x141406cbb: imul rax, r13
    rax = v7412;

    // 0x141406cc9: mov rax, qword ptr [rbp - 0x60]
    rax = v3041;

    // 0x141406ccd: mov ecx, eax
    rcx = t236;

    // 0x141406ccf: and ecx, r10d
    rcx = t237;

    // 0x141406cd2: add ecx, ecx
    rcx = t238;

    // 0x141406cd4: lea r11d, [rax + r10]
    r11 = t239;

    // 0x141406cdd: and r11d, edx
    r11 = t240;

    // 0x141406ce0: neg ecx
    rcx = t241;

    // 0x141406ce2: add ecx, eax
    rcx = t242;

    // 0x141406ce4: add ecx, 0x1734e3c5
    rcx = t243;

    // 0x141406cea: and ecx, edx
    rcx = t244;

    // 0x141406cf2: mov r9, rax
    r9 = v7439;

    // 0x141406cf5: shr r9, 0x1e
    r9 = t245;

    // 0x141406cf9: mov r8, rax
    r8 = v7439;

    // 0x141406cfc: shr r8, 0x1d
    r8 = t246;

    // 0x141406d00: and r8d, 0x11458560
    r8 = t247;

    // 0x141406d0c: setb dl
    rdx = t248;

    // 0x141406d14: seta bl
    rbx = t249;

    // 0x141406d17: add r9d, edx
    r9 = t250;

    // 0x141406d20: lea r10d, [r9 + r15]
    r10 = t251;

    // 0x141406d24: mov r11d, r10d
    r11 = t251;

    // 0x141406d27: and r11d, r12d
    r11 = t252;

    // 0x141406d2a: sub r10d, r8d
    r10 = t253;

    // 0x141406d2d: sub r10d, ebx
    r10 = t254;

    // 0x141406d30: and r12d, r10d
    r12 = t255;

    // 0x141406d33: shl r10, 0x1e
    r10 = t256;

    // 0x141406d37: or rcx, r10
    rcx = t257;

    // 0x141406d3a: mov r10, rax
    r10 = v7439;

    // 0x141406d3d: shr r10, 0x3c
    r10 = t258;

    // 0x141406d41: shr rax, 0x3b
    rax = t259;

    // 0x141406d45: and al, 5
    rax = t260;

    // 0x141406d4a: setb r15b
    r15 = t261;

    // 0x141406d55: sete r9b
    r9 = t262;

    // 0x141406d59: and dl, r9b
    rdx = t263;

    // 0x141406d5c: or dl, r15b
    rdx = t264;

    // 0x141406d62: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141406d69: mov r9, qword ptr [rbp - 0x48]
    r9 = v5883;

    // 0x141406d76: mov r11, qword ptr [rbp - 0x70]
    r11 = v7282;

    // 0x141406d8f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7391;

    // 0x141406d9b: seta sil
    rsi = t265;

    // 0x141406d9f: or r8d, ebx
    r8 = t266;

    // 0x141406da2: neg r8d
    r8 = t267;

    // 0x141406dac: sete dil
    rdi = t268;

    // 0x141406db0: and bl, dil
    rbx = t269;

    // 0x141406db3: or bl, sil
    rbx = t270;

    // 0x141406db6: add bl, al
    rbx = t271;

    // 0x141406db8: add dl, r10b
    rdx = t272;

    // 0x141406dbb: sub dl, bl
    rdx = t273;

    // 0x141406dc7: and rcx, rax
    rcx = t274;

    // 0x141406dca: add dl, 2
    rdx = t275;

    // 0x141406dcd: movzx eax, dl
    rax = t276;

    // 0x141406dd0: shl rax, 0x3c
    rax = t277;

    // 0x141406dd4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3160;

    // 0x141406dd8: sub rcx, rdx
    rcx = v7841;

    // 0x141406ddb: add rcx, rax
    rcx = t278;

    // 0x141406dde: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7422;

    // 0x141406de2: lea rax, [rsi + rdx]
    rax = v7885;

    // 0x141406de6: sub rcx, rsi
    rcx = t279;

    // 0x141406de9: mov rdx, r13
    rdx = v7412;

    // 0x141406dec: sub rdx, rsi
    rdx = t280;

    // 0x141406def: mov r8, qword ptr [rbp - 0x18]
    r8 = v6515;

    // 0x141406df7: add rax, rcx
    rax = v7887;

    // 0x141406dfa: sub rdx, rcx
    rdx = v7899;

    // 0x141406dfd: mov r10, qword ptr [rbp - 0x40]
    r10 = v7128;

    // 0x141406e05: add rdx, rax
    rdx = v7913;

    // 0x141406e1a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3945;

    // 0x141406e29: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5791;

    // 0x141406e2d: sub rcx, rdx
    rcx = t281;

    // 0x141406e30: sub rcx, rax
    rcx = v7972;

    // 0x141406e33: mov rsi, rcx
    rsi = v7980;

    // 0x141406e40: add rcx, rsi
    rcx = t282;

    // 0x141406e4f: add rdx, rax
    rdx = v8004;

    // 0x141406e5f: add rax, rcx
    rax = v8022;

    // 0x141406e74: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4494;

    // 0x141406e7b: imul rax, rdx
    rax = v8049;

    // 0x141406e89: imul rcx, rdx
    rcx = v8057;

    // 0x141406e9f: sub rcx, rdx
    rcx = v8059;

    // 0x141406eb3: sub rcx, rdi
    rcx = v8077;

    // 0x141406ece: add rax, rdx
    rax = v8121;

    // 0x141406ed1: add rax, rdi
    rax = v8129;

    // 0x141406ed4: add rax, r8
    rax = v8137;

    // 0x141406eee: pop rbp
    rbp = v2057;

    // 0x1400620a5: mov rbp, rsp
    rbp = v8184;

    // 0x1400620af: mov rax, qword ptr [r12]
    rax = v7701;

    // 0x1400620ba: mov rax, qword ptr [r12 + 8]
    rax = v7088;

    // 0x1400620c6: mov rax, qword ptr [r12 + 0x30]
    rax = v7725;

    // 0x1400620de: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1400620e6: mov r11, qword ptr [r12 + 0x198]
    r11 = v8030;

    // 0x14006212f: mov rcx, rdx
    rcx = v8320;

    // 0x140062132: mov rdi, rdx
    rdi = v8320;

    // 0x140062148: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140062154: imul rdx, r10
    rdx = v8344;

    // 0x14006215e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140062194: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1400621a3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1400621ab: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7228;

    // 0x1400621b7: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7760;

    // 0x1400621c6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7935;

    // 0x1400621f4: mov rcx, rsi
    rcx = v8258;

    // 0x140062201: mov rdi, rsi
    rdi = v8526;

    // 0x140062272: mov rax, rdx
    rax = v8439;

    // 0x140062275: mov rbx, rdx
    rbx = v8439;

    // 0x140062278: xor rbx, r9
    rbx = v8662;

    // 0x14006227f: mov rdx, rbx
    rdx = v8675;

    // 0x140062291: mov r13, rbx
    r13 = v8675;

    // 0x1400622ab: mov rdx, rax
    rdx = v8664;

    // 0x1400622ae: xor rdx, rdi
    rdx = v8732;

    // 0x1400622b5: mov r8, rdx
    r8 = v8743;

    // 0x1400622bc: mov rbx, rdx
    rbx = v8743;

    // 0x1400622e2: mov r8, rax
    r8 = v8664;

    // 0x1400622ec: xor r8, rdi
    r8 = v8798;

    // 0x1400622f3: mov rdx, r8
    rdx = v8820;

    // 0x1400622fa: mov r9, r8
    r9 = v8820;

    // 0x140062333: mov r13, qword ptr [rbp - 0x28]
    r13 = v8557;

    // 0x140062337: imul r13, r10
    r13 = v8904;

    // 0x14006233b: imul r12, r10
    r12 = v8606;

    // 0x140062342: or rdx, rcx
    rdx = v8859;

    // 0x140062353: mov rdx, rax
    rdx = v8664;

    // 0x140062356: xor rdx, rdi
    rdx = v8930;

    // 0x14006235d: mov rax, rdx
    rax = v8941;

    // 0x140062364: mov r8, rdx
    r8 = v8941;

    // 0x1400623a5: imul r15, rax
    r15 = v8654;

    // 0x1400623a9: mov rdx, rax
    rdx = v9046;

    // 0x1400623d7: imul rcx, r10
    rcx = v9097;

    // 0x14006242e: mov r9, rcx
    r9 = v9215;

    // 0x140062431: mov rax, qword ptr [rbp - 0x38]
    rax = v8625;

    // 0x140062446: mov rax, qword ptr [rbp - 0xe0]
    rax = v8454;

    // 0x14006244d: shr eax, 0x1f
    rax = t283;

    // 0x140062450: imul rcx, rax
    rcx = t284;

    // 0x140062454: mov r12, rax
    r12 = v9248;

    // 0x140062457: add rcx, qword ptr [rbp - 0x28]
    rcx = t285;

    // 0x14006245b: mov r15, rcx
    r15 = v9261;

    // 0x140062465: mov r14, rbx
    r14 = v9271;

    // 0x140062468: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8441;

    // 0x14006246c: sub r14, rsi
    r14 = v9273;

    // 0x14006246f: mov rax, rdx
    rax = v9057;

    // 0x140062472: imul rax, r14
    rax = v9277;

    // 0x140062476: mov r13, r8
    r13 = v9002;

    // 0x140062479: mov rcx, r8
    rcx = v9002;

    // 0x14006247c: sub rcx, rsi
    rcx = v9293;

    // 0x140062482: add rax, rsi
    rax = v9287;

    // 0x140062485: imul rcx, r10
    rcx = v9303;

    // 0x140062489: imul r9, r10
    r9 = v9223;

    // 0x1400624a3: imul r15, r10
    r15 = v9269;

    // 0x1400624ab: mov r9, r10
    r9 = v8309;

    // 0x1400624f2: mov rdi, r11
    rdi = v8260;

    // 0x1400624f8: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8385;

    // 0x1400624ff: mov rdx, rbx
    rdx = v9271;

    // 0x140062505: mov rcx, rdx
    rcx = v9463;

    // 0x140062508: mov r8, rdx
    r8 = v9463;

    // 0x14006251b: mov rcx, rsi
    rcx = v9459;

    // 0x140062535: imul rdx, r12
    rdx = t286;

    // 0x140062539: add rsi, rdx
    rsi = t287;

    // 0x14006253c: mov r11, rsi
    r11 = v9536;

    // 0x14006254c: mov rbx, rdi
    rbx = v9450;

    // 0x14006256f: imul rdx, r12
    rdx = t288;

    // 0x140062573: add rcx, rdx
    rcx = t289;

    // 0x140062576: mov r13, rcx
    r13 = v9597;

    // 0x140062583: mov rax, r15
    rax = v9446;

    // 0x140062586: xor rax, rsi
    rax = v9607;

    // 0x14006258d: mov rdx, rax
    rdx = v9618;

    // 0x140062594: mov r10, rax
    r10 = v9618;

    // 0x140062597: mov r12b, byte ptr [rbp - 0x48]
    r12 = t290;

    // 0x14006259b: mov ecx, r12d
    rcx = t291;

    // 0x1400625b3: mov r8, r15
    r8 = v9446;

    // 0x1400625b6: xor r8, rax
    r8 = v9661;

    // 0x1400625bd: mov rdx, r8
    rdx = v9672;

    // 0x1400625c4: mov rdi, r8
    rdi = v9672;

    // 0x1400625c7: mov ecx, r12d
    rcx = t292;

    // 0x1400625ea: mov rsi, r15
    rsi = v9446;

    // 0x1400625ed: xor rsi, rax
    rsi = v9728;

    // 0x1400625f4: mov rdx, rsi
    rdx = v9739;

    // 0x1400625fb: mov r8, rsi
    r8 = v9739;

    // 0x1400625fe: mov ecx, r12d
    rcx = t293;

    // 0x140062634: imul r11, r9
    r11 = v9544;

    // 0x14006263f: imul r13, r9
    r13 = v9605;

    // 0x140062657: mov r9, rbx
    r9 = v9555;

    // 0x140062670: or rax, rcx
    rax = v9775;

    // 0x140062681: mov r8, r15
    r8 = v9446;

    // 0x140062684: xor r8, rax
    r8 = v9906;

    // 0x14006268b: mov rdx, r8
    rdx = v9917;

    // 0x140062692: mov r11, r8
    r11 = v9917;

    // 0x140062695: mov ecx, r12d
    rcx = t294;

    // 0x1400626c5: or rax, qword ptr [rbp - 0x68]
    rax = v9983;

    // 0x1400626ed: mov rsi, r15
    rsi = v9446;

    // 0x1400626f0: xor rsi, rax
    rsi = v10047;

    // 0x1400626f7: mov rdx, rsi
    rdx = v10058;

    // 0x1400626fe: mov r11, rsi
    r11 = v10058;

    // 0x140062701: mov ecx, r12d
    rcx = t295;

    // 0x14006271d: mov rsi, r15
    rsi = v9446;

    // 0x140062720: xor rsi, rax
    rsi = v10103;

    // 0x140062727: mov rdx, rsi
    rdx = v10114;

    // 0x14006272e: mov r8, rsi
    r8 = v10114;

    // 0x140062731: mov ecx, r12d
    rcx = t296;

    // 0x14006275d: mov rsi, r15
    rsi = v9446;

    // 0x140062764: xor rsi, rax
    rsi = v10175;

    // 0x14006276b: mov rdx, rsi
    rdx = v10197;

    // 0x140062772: mov r8, rsi
    r8 = v10197;

    // 0x140062775: mov ecx, r12d
    rcx = t297;

    // 0x1400627a1: mov r8, r15
    r8 = v9446;

    // 0x1400627a4: xor r8, rax
    r8 = v10258;

    // 0x1400627ab: mov rdx, r8
    rdx = v10269;

    // 0x1400627b2: mov r15, r8
    r15 = v10269;

    // 0x1400627b5: mov ecx, r12d
    rcx = t298;

    // 0x1400627f5: mov r15, qword ptr [rbp - 0x38]
    r15 = v8625;

    // 0x1400627f9: mov rax, r15
    rax = v10380;

    // 0x140062819: mov r8, qword ptr [rbp - 0x18]
    r8 = v8441;

    // 0x14006281d: lea r11, [rax + r8]
    r11 = v10404;

    // 0x140062821: mov r14, qword ptr [rbp - 8]
    r14 = v8258;

    // 0x140062828: mov rsi, rax
    rsi = v10418;

    // 0x14006282b: mov rax, r14
    rax = v10416;

    // 0x14006282e: sub rax, r8
    rax = v10428;

    // 0x140062834: mov r8, qword ptr [rbp - 0x30]
    r8 = v9259;

    // 0x140062838: imul rdx, r8
    rdx = t299;

    // 0x14006283f: add rax, rdx
    rax = t300;

    // 0x140062842: or rbx, qword ptr [rbp - 0x58]
    rbx = v10001;

    // 0x140062846: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9871;

    // 0x14006284a: imul rdx, rbx
    rdx = v10475;

    // 0x14006284e: sub rax, rdx
    rax = t301;

    // 0x14006285b: add r14, rax
    r14 = t302;

    // 0x140062869: mov r11, r15
    r11 = v10380;

    // 0x14006286f: imul rdi, rbx
    rdi = v10531;

    // 0x140062897: imul rcx, r8
    rcx = t303;

    // 0x14006289b: add rax, rcx
    rax = t304;

    // 0x14006289e: sub rax, rdi
    rax = t305;

    // 0x1400628ab: add rcx, rax
    rcx = t306;

    // 0x1400628ae: mov r15, rcx
    r15 = v10611;

    // 0x1400628f9: mov r9, rcx
    r9 = v10686;

    // 0x140062906: mov r11, qword ptr [rbp - 0x80]
    r11 = v9446;

    // 0x14006290a: mov rdi, r11
    rdi = v10698;

    // 0x14006290d: xor rdi, rax
    rdi = v10696;

    // 0x140062914: mov rdx, rdi
    rdx = v10709;

    // 0x14006291b: mov r8, rdi
    r8 = v10709;

    // 0x14006291e: mov ecx, r12d
    rcx = t307;

    // 0x140062929: mov r14, qword ptr [rbp - 0x88]
    r14 = v9377;

    // 0x140062930: imul rsi, r14
    rsi = v10668;

    // 0x140062956: mov rax, qword ptr [rbp - 0xc0]
    rax = v8664;

    // 0x14006295d: xor rax, rsi
    rax = v10797;

    // 0x140062964: mov rdx, rax
    rdx = v10808;

    // 0x14006296b: mov rdi, rax
    rdi = v10808;

    // 0x14006296e: mov ecx, r12d
    rcx = t308;

    // 0x140062976: shr rdi, cl
    rdi = v10826;

    // 0x14006297c: mov r9, rdi
    r9 = v10842;

    // 0x140062989: mov r8, r11
    r8 = v10698;

    // 0x14006298c: xor r8, rax
    r8 = v10851;

    // 0x140062993: mov rdx, r8
    rdx = v10862;

    // 0x14006299a: mov rdi, r8
    rdi = v10862;

    // 0x14006299d: mov ecx, r12d
    rcx = t309;

    // 0x1400629b0: mov rbx, r9
    rbx = v10900;

    // 0x1400629cb: mov rsi, r11
    rsi = v10698;

    // 0x1400629ce: xor rsi, rax
    rsi = v10931;

    // 0x1400629d5: mov rdx, rsi
    rdx = v10942;

    // 0x1400629dc: mov r8, rsi
    r8 = v10942;

    // 0x1400629df: mov ecx, r12d
    rcx = t310;

    // 0x140062a0b: mov rsi, r11
    rsi = v10698;

    // 0x140062a0e: xor rsi, rax
    rsi = v11003;

    // 0x140062a15: mov rdx, rsi
    rdx = v11014;

    // 0x140062a1c: mov rdi, rsi
    rdi = v11014;

    // 0x140062a1f: mov ecx, r12d
    rcx = t311;

    // 0x140062a41: mov rdx, qword ptr [rbp - 8]
    rdx = v10491;

    // 0x140062a45: imul rdx, r14
    rdx = v11075;

    // 0x140062a4d: imul r15, r14
    r15 = v10619;

    // 0x140062a58: mov r15, r14
    r15 = v10743;

    // 0x140062a6e: mov r9, qword ptr [rbp - 0x40]
    r9 = v10353;

    // 0x140062a92: add rcx, r9
    rcx = v11129;

    // 0x140062a95: imul rcx, qword ptr [rbp - 0x28]
    rcx = v11137;

    // 0x140062ab4: imul rcx, qword ptr [rbp - 0x68]
    rcx = v11178;

    // 0x140062ab9: mov r13, rcx
    r13 = v11186;

    // 0x140062ad5: mov r14, r11
    r14 = v10698;

    // 0x140062ad8: mov r10, r11
    r10 = v10698;

    // 0x140062adb: xor r10, rax
    r10 = v11219;

    // 0x140062ae2: mov rdx, r10
    rdx = v11232;

    // 0x140062ae9: mov r11, r10
    r11 = v11232;

    // 0x140062aec: mov ecx, r12d
    rcx = t312;

    // 0x140062b13: mov rdi, rcx
    rdi = v11301;

    // 0x140062b20: mov r10, r14
    r10 = v11221;

    // 0x140062b23: xor r10, rax
    r10 = v11305;

    // 0x140062b2a: mov rdx, r10
    rdx = v11316;

    // 0x140062b31: mov r11, r10
    r11 = v11316;

    // 0x140062b34: mov ecx, r12d
    rcx = t313;

    // 0x140062b59: and r8b, byte ptr [rbp - 0x30]
    r8 = t314;

    // 0x140062b74: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9859;

    // 0x140062b84: sub r9, r10
    r9 = v11406;

    // 0x140062b94: imul r11, rax
    r11 = v11468;

    // 0x140062b98: mov rax, r9
    rax = v11458;

    // 0x140062bab: mov rbx, rdx
    rbx = v11492;

    // 0x140062bb8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8441;

    // 0x140062bbc: mov rdx, rdi
    rdx = v11504;

    // 0x140062bbf: xor rdx, r14
    rdx = v11502;

    // 0x140062bc6: mov r12, rdx
    r12 = v11515;

    // 0x140062bd3: mov r15, rdx
    r15 = v11515;

    // 0x140062bf2: mov rdx, rdi
    rdx = v11504;

    // 0x140062bf5: xor rdx, r12
    rdx = v11576;

    // 0x140062bfc: mov r13, rdx
    r13 = v11587;

    // 0x140062c03: mov r14, rdx
    r14 = v11587;

    // 0x140062c18: movzx ecx, r8b
    rcx = t315;

    // 0x140062c20: imul rbx, rcx
    rbx = t316;

    // 0x140062c52: mov r13, qword ptr [rbp - 0x18]
    r13 = v8441;

    // 0x140062c56: mov r15, r13
    r15 = v11698;

    // 0x140062c59: xor r15, r8
    r15 = v11696;

    // 0x140062c60: mov rdx, r15
    rdx = v11709;

    // 0x140062c67: mov r12, r15
    r12 = v11709;

    // 0x140062c7b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9377;

    // 0x140062cad: mov r12, r13
    r12 = v11698;

    // 0x140062cb0: xor r12, r8
    r12 = v11797;

    // 0x140062cb7: mov rdx, r12
    rdx = v11808;

    // 0x140062cbe: mov r13, r12
    r13 = v11808;

    // 0x140062cd2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9323;

    // 0x140062d07: mov rcx, rdx
    rcx = v11841;

    // 0x140062d0a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9362;

    // 0x140062d12: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9820;

    // 0x140062d21: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9835;

    // 0x140062d30: mov rcx, qword ptr [rbp - 8]
    rcx = v11077;

    // 0x140062d34: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10510;

    // 0x140062d52: mov rdi, rcx
    rdi = v11976;

    // 0x140062d5f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8441;

    // 0x140062d63: xor rcx, r15
    rcx = v11985;

    // 0x140062d6a: mov rdx, rcx
    rdx = v11996;

    // 0x140062d71: mov r12, rcx
    r12 = v11996;

    // 0x140062d74: mov r13, rcx
    r13 = v11996;

    // 0x140062d91: mov rax, qword ptr [rbp - 0xf0]
    rax = v11646;

    // 0x140062d98: sub r12, rax
    r12 = t317;

    // 0x140062da5: add rcx, r12
    rcx = t318;

    // 0x140062da8: add rsi, qword ptr [rbp - 0xe8]
    rsi = v8206;

    // 0x140062dbd: add rsi, r10
    rsi = v12101;

    // 0x140062dc3: add rsi, rax
    rsi = t319;

    // 0x140062dd0: add rax, rsi
    rax = t320;

    // 0x140062dd7: mov r12, rdi
    r12 = v11983;

    // 0x140062dda: add rax, rcx
    rax = v12135;

    // 0x140062deb: mov r9, qword ptr [rbp - 0x148]
    r9 = v8219;

    // 0x140062df2: imul rdi, r9
    rdi = t321;

    // 0x140062df6: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8664;

    // 0x140062dfd: sub r9, r11
    r9 = v12170;

    // 0x140062e00: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10001;

    // 0x140062e04: mov r15, qword ptr [rbp - 0x48]
    r15 = v11350;

    // 0x140062e08: or rbx, r15
    rbx = v12186;

    // 0x140062e0b: mov rax, rbx
    rax = v12190;

    // 0x140062e0e: mov r14, qword ptr [rbp - 0x40]
    r14 = v10353;

    // 0x140062e12: or rax, r14
    rax = v12197;

    // 0x140062e15: mov r10, rax
    r10 = v12201;

    // 0x140062e18: mov r13, rax
    r13 = v12201;

    // 0x140062e1f: imul r10, r9
    r10 = v12178;

    // 0x140062e23: mov rax, qword ptr [rbp - 0x60]
    rax = v9859;

    // 0x140062e2f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11911;

    // 0x140062e36: lea rcx, [r11 + r10]
    rcx = v12223;

    // 0x140062e3a: sub rsi, rcx
    rsi = t322;

    // 0x140062e3d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v11440;

    // 0x140062e44: imul rsi, r8
    rsi = v12257;

    // 0x140062e48: add r10, rsi
    r10 = t323;

    // 0x140062e4b: sub r9, r10
    r9 = t324;

    // 0x140062e4e: sub rdi, rcx
    rdi = t325;

    // 0x140062e51: sub rdi, rsi
    rdi = t326;

    // 0x140062e54: add rsi, rcx
    rsi = t327;

    // 0x140062e57: mov r10, qword ptr [rbp - 0x50]
    r10 = v11633;

    // 0x140062e5b: imul rdi, r10
    rdi = t328;

    // 0x140062e5f: sub r9, rdi
    r9 = t329;

    // 0x140062e62: add rsi, rdi
    rsi = t330;

    // 0x140062e6d: add rsi, r9
    rsi = v12325;

    // 0x140062e70: mov rax, qword ptr [rbp - 0x98]
    rax = v8232;

    // 0x140062e77: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9446;

    // 0x140062e7b: sub rax, rdx
    rax = v12356;

    // 0x140062e7e: mov rcx, r13
    rcx = v12210;

    // 0x140062e81: imul rcx, rax
    rcx = v12360;

    // 0x140062e85: mov rdi, qword ptr [rbp - 8]
    rdi = v11943;

    // 0x140062e89: sub rdi, rdx
    rdi = v12374;

    // 0x140062e8c: sub rdi, rcx
    rdi = t331;

    // 0x140062e8f: sub rax, rcx
    rax = t332;

    // 0x140062e92: lea r9, [rcx + rdx]
    r9 = v12370;

    // 0x140062e96: mov r13, rdx
    r13 = v12358;

    // 0x140062e99: imul rdi, r8
    rdi = v12384;

    // 0x140062e9d: add r9, rdi
    r9 = t333;

    // 0x140062ea0: sub rax, rdi
    rax = t334;

    // 0x140062ea3: mov rdx, r12
    rdx = v12147;

    // 0x140062ea6: or rdx, r10
    rdx = v12311;

    // 0x140062ea9: mov r12, r10
    r12 = v12311;

    // 0x140062eac: imul rax, rdx
    rax = t335;

    // 0x140062eb0: mov r10, rdx
    r10 = v12426;

    // 0x140062eb3: add rax, r9
    rax = t336;

    // 0x140062ec7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9859;

    // 0x140062ece: sub rdi, r13
    rdi = v12464;

    // 0x140062ee2: mov rdi, r8
    rdi = v12265;

    // 0x140062ee9: or rdi, r10
    rdi = t337;

    // 0x140062ef0: or rdi, qword ptr [rbp - 0x28]
    rdi = t338;

    // 0x140062ef4: or rdi, r15
    rdi = v12520;

    // 0x140062ef7: mov rax, qword ptr [rbp - 0xa8]
    rax = v8245;

    // 0x140062efe: sub rax, r13
    rax = v12534;

    // 0x140062f01: sub rax, r9
    rax = v12536;

    // 0x140062f04: imul rax, rdi
    rax = t339;

    // 0x140062f08: add r9, r13
    r9 = v12402;

    // 0x140062f0b: add rax, r9
    rax = v12552;

    // 0x140062f15: mov rax, qword ptr [rbp - 0xa0]
    rax = v8352;

    // 0x140062f1c: sub rax, r11
    rax = v12583;

    // 0x140062f1f: imul rbx, rax
    rbx = v12585;

    // 0x140062f30: sub rdi, r11
    rdi = v12599;

    // 0x140062f33: sub rdi, rbx
    rdi = t340;

    // 0x140062f40: add r9, rdi
    r9 = t341;

    // 0x140062f43: lea rdi, [rbx + r11]
    rdi = v12593;

    // 0x140062f47: sub rax, rbx
    rax = t342;

    // 0x140062f4a: imul r9, r8
    r9 = v12624;

    // 0x140062f4e: add rdi, r9
    rdi = t343;

    // 0x140062f51: sub rax, r9
    rax = t344;

    // 0x140062f54: imul rax, r10
    rax = t345;

    // 0x140062f58: add rax, rdi
    rax = t346;

    // 0x140062f62: mov rax, qword ptr [rbp - 0x150]
    rax = v8400;

    // 0x140062f7a: mov rcx, qword ptr [rbp - 0x158]
    rcx = v8413;

    // 0x140062fb9: mov r10d, r12d
    r10 = t315;

    // 0x140062fbc: or r10b, r8b
    r10 = t347;

    // 0x140062fbf: movzx r8d, r10b
    r8 = t348;

    // 0x140062fc3: and r8d, 1
    r8 = t349;

    // 0x140062fc7: or rdi, r8
    rdi = v12780;

    // 0x140062fd2: add rdi, qword ptr [rbp - 0xd0]
    rdi = v9408;

    // 0x140062fe0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v11911;

    // 0x140062fe4: mov r9, rbx
    r9 = v12818;

    // 0x14006300d: or r8, rax
    r8 = v12858;

    // 0x140063034: mov r14, qword ptr [rbp - 0x138]
    r14 = v10621;

    // 0x14006303b: mov r15, qword ptr [rbp - 0x128]
    r15 = v10749;

    // 0x140063042: mov rbx, qword ptr [rbp - 0x108]
    rbx = v11092;

    // 0x140063078: mov r12, qword ptr [rbp - 0x160]
    r12 = v7699;

    // 0x14006307f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v12149;

    // 0x14006308c: mov rax, qword ptr [rbp - 0x98]
    rax = v12441;

    // 0x140063098: mov rax, qword ptr [rbp - 0xa8]
    rax = v12564;

    // 0x1400630a4: mov rax, qword ptr [rbp - 0xa0]
    rax = v12666;

    // 0x1400630dc: or rax, rsi
    rax = v13137;

    // 0x1400630e5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8279;

    // 0x1400630ec: or rdi, rsi
    rdi = v13153;

    // 0x1400630ef: mov r14, qword ptr [rbp - 0x58]
    r14 = v12439;

    // 0x1400630f3: or rdi, r14
    rdi = v13169;

    // 0x1400630f6: mov rsi, qword ptr [rbp - 0x168]
    rsi = v8426;

    // 0x1400630fd: sub rsi, rax
    rsi = v13178;

    // 0x140063100: imul rsi, rdi
    rsi = t350;

    // 0x140063104: add rsi, rax
    rsi = v13188;

    // 0x14006310f: mov r13, qword ptr [rbp - 0x40]
    r13 = v10353;

    // 0x140063113: mov rax, r13
    rax = v13211;

    // 0x140063116: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9446;

    // 0x14006313a: add rsi, rdx
    rsi = v13215;

    // 0x14006314b: add rax, rdi
    rax = v13229;

    // 0x14006314e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9983;

    // 0x140063156: add rsi, rax
    rsi = v13257;

    // 0x140063159: sub rdi, rax
    rdi = v13229;

    // 0x14006316a: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8454;

    // 0x140063171: add r9, rdi
    r9 = v13286;

    // 0x140063174: sub r9, rdx
    r9 = v13288;

    // 0x140063177: add rax, rdi
    rax = v13279;

    // 0x14006317a: sub rax, rdx
    rax = v13304;

    // 0x14006317d: mov r8, r9
    r8 = v13296;

    // 0x140063180: mov r10, qword ptr [rbp - 0x68]
    r10 = v9046;

    // 0x140063184: imul r8, r10
    r8 = v13320;

    // 0x140063188: sub rdi, r8
    rdi = t351;

    // 0x14006318b: mov r11, qword ptr [rbp - 0x48]
    r11 = v11350;

    // 0x140063193: sub rax, r8
    rax = t352;

    // 0x140063196: add r8, rdi
    r8 = v13324;

    // 0x140063199: sub rax, rdi
    rax = v13342;

    // 0x1400631a6: add rdi, rax
    rdi = t353;

    // 0x1400631a9: add rsi, r8
    rsi = v13350;

    // 0x1400631ac: mov rax, r9
    rax = v13296;

    // 0x1400631af: sub rax, r8
    rax = t354;

    // 0x1400631b2: mov r15, qword ptr [rbp - 0xb8]
    r15 = v11440;

    // 0x1400631b9: imul rdi, r15
    rdi = v13368;

    // 0x1400631bd: add rsi, rdi
    rsi = t355;

    // 0x1400631c0: sub rax, rdi
    rax = t356;

    // 0x1400631c3: imul rax, r14
    rax = t357;

    // 0x1400631c7: add rax, rsi
    rax = t358;

    // 0x1400631d2: mov rsi, qword ptr [rbp - 0x170]
    rsi = v8467;

    // 0x1400631d9: mov rax, qword ptr [rbp - 8]
    rax = v11943;

    // 0x1400631dd: sub rsi, rax
    rsi = v13439;

    // 0x1400631e0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12201;

    // 0x1400631e4: imul rdi, rsi
    rdi = v13443;

    // 0x1400631e8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11926;

    // 0x1400631ec: sub rdx, rax
    rdx = v13457;

    // 0x1400631ef: add rax, rdi
    rax = v13453;

    // 0x1400631f2: sub rdx, rdi
    rdx = t359;

    // 0x1400631f5: sub rsi, rdi
    rsi = t360;

    // 0x1400631f8: imul rdx, r15
    rdx = v13475;

    // 0x1400631fc: add rax, rdx
    rax = t361;

    // 0x1400631ff: sub rsi, rdx
    rsi = t362;

    // 0x140063202: imul rsi, r14
    rsi = t363;

    // 0x140063206: add rsi, rax
    rsi = t364;

    // 0x14006321f: mov rsi, rcx
    rsi = v13255;

    // 0x140063222: imul rax, rcx
    rax = v13536;

    // 0x140063226: mov rdx, qword ptr [rbp - 0x130]
    rdx = v10900;

    // 0x14006323d: imul rcx, r10
    rcx = v13562;

    // 0x140063244: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11379;

    // 0x14006325b: mov r8, r11
    r8 = v13336;

    // 0x140063262: add rax, rcx
    rax = v13574;

    // 0x140063286: mov r14, qword ptr [rbp - 0x50]
    r14 = v11633;

    // 0x14006328a: imul rcx, r14
    rcx = t365;

    // 0x14006328e: add rdx, rcx
    rdx = t366;

    // 0x1400632ab: mov r9, r13
    r9 = v13211;

    // 0x1400632ca: add rdx, r9
    rdx = v13693;

    // 0x1400632cd: imul rdx, rsi
    rdx = v13695;

    // 0x1400632e2: imul rsi, r10
    rsi = v13717;

    // 0x1400632fa: sub r9, rdi
    r9 = v13723;

    // 0x14006330b: imul r8, r15
    r8 = v13755;

    // 0x140063315: imul rcx, r14
    rcx = t367;

    // 0x140063319: sub r9, rcx
    r9 = t368;

    // 0x14006331c: add r9, rax
    r9 = t369;

    // 0x140063324: mov rax, r11
    rax = v13683;

    // 0x140063327: add rax, qword ptr [rbp - 0x90]
    rax = v8385;

    // 0x140063334: add rax, rdi
    rax = v13819;

    // 0x14006333a: add rax, rcx
    rax = t370;

    // 0x14006333d: add rax, r9
    rax = v13843;

    // 0x140063340: add rax, rbx
    rax = t371;

    // 0x140063343: mov rcx, rax
    rcx = v13859;

    // 0x140063350: add rax, rcx
    rax = t372;

    // 0x14006335a: pop rbp
    rbp = v8179;

    // 0x14048652a: mov rsp, r12
    rsp = v13023;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12348;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13049;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13062;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13075;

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
    r9 = v13192;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7228;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7369;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13420;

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
    rdx = v13515;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13911;

    // 0x14014ff7b: mov rax, rcx
    rax = v13905;

    // 0x14014ff88: mov r10, rsi
    r10 = v14039;

    // 0x14014ff8b: imul r10, r8
    r10 = t373;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14047;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t374;

    // 0x14014ff96: mov rcx, r10
    rcx = v14047;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t375;

    // 0x14014ff9d: shr rbx, cl
    rbx = t376;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13961;

    // 0x14014ffa3: xor rbx, r10
    rbx = t377;

    // 0x14014ffa6: imul rbx, r8
    rbx = t378;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t379;

    // 0x14014ffad: shl rax, 0x30
    rax = t380;

    // 0x14014ffb1: or rax, r9
    rax = t381;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t382;

    // 0x14014ffc9: neg rcx
    rcx = t383;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t384;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t385;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t386;

    // 0x14014fff8: imul rdx, rbx
    rdx = t387;

    // 0x140150003: sub r9, rdx
    r9 = t388;

    // 0x140150006: mov rdx, rax
    rdx = v14103;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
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
    *(uint8_t*)0x7fff001fee77 = t396;
    *(uint8_t*)0x7fff001fee76 = t397;
    *(uint8_t*)0x7fff001fee75 = t398;
    *(uint8_t*)0x7fff001fee74 = t399;
    *(uint8_t*)0x7fff001fee73 = t400;
    *(uint8_t*)0x7fff001fee72 = t401;
    *(uint8_t*)0x7fff001fee71 = t402;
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
    *(uint8_t*)0x7fff001fee97 = t403;
    *(uint8_t*)0x7fff001fee96 = t404;
    *(uint8_t*)0x7fff001fee95 = t405;
    *(uint8_t*)0x7fff001fee94 = t406;
    *(uint8_t*)0x7fff001fee93 = t407;
    *(uint8_t*)0x7fff001fee92 = t408;
    *(uint8_t*)0x7fff001fee91 = t409;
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
    *(uint8_t*)0x7fff001feecf = t410;
    *(uint8_t*)0x7fff001feece = t411;
    *(uint8_t*)0x7fff001feecd = t412;
    *(uint8_t*)0x7fff001feecc = t413;
    *(uint8_t*)0x7fff001feecb = t414;
    *(uint8_t*)0x7fff001feeca = t415;
    *(uint8_t*)0x7fff001feec9 = t416;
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
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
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
    *(uint8_t*)0x7fff001fef2f = t424;
    *(uint8_t*)0x7fff001fef2e = t425;
    *(uint8_t*)0x7fff001fef2d = t426;
    *(uint8_t*)0x7fff001fef2c = t427;
    *(uint8_t*)0x7fff001fef2b = t428;
    *(uint8_t*)0x7fff001fef2a = t429;
    *(uint8_t*)0x7fff001fef29 = t430;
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
    *(uint8_t*)0x7fff001fef3f = t431;
    *(uint8_t*)0x7fff001fef3e = t432;
    *(uint8_t*)0x7fff001fef3d = t433;
    *(uint8_t*)0x7fff001fef3c = t434;
    *(uint8_t*)0x7fff001fef3b = t435;
    *(uint8_t*)0x7fff001fef3a = t436;
    *(uint8_t*)0x7fff001fef39 = t437;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t438;
    *(uint8_t*)0x7fff001fef46 = t439;
    *(uint8_t*)0x7fff001fef45 = t440;
    *(uint8_t*)0x7fff001fef44 = t441;
    *(uint8_t*)0x7fff001fef43 = t442;
    *(uint8_t*)0x7fff001fef42 = t443;
    *(uint8_t*)0x7fff001fef41 = t444;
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
    *(uint8_t*)0x7fff001fef67 = t445;
    *(uint8_t*)0x7fff001fef66 = t446;
    *(uint8_t*)0x7fff001fef65 = t447;
    *(uint8_t*)0x7fff001fef64 = t448;
    *(uint8_t*)0x7fff001fef63 = t449;
    *(uint8_t*)0x7fff001fef62 = t450;
    *(uint8_t*)0x7fff001fef61 = t451;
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
    *(uint8_t*)0x7fff001fef97 = t452;
    *(uint8_t*)0x7fff001fef96 = t453;
    *(uint8_t*)0x7fff001fef95 = t454;
    *(uint8_t*)0x7fff001fef94 = t455;
    *(uint8_t*)0x7fff001fef93 = t456;
    *(uint8_t*)0x7fff001fef92 = t457;
    *(uint8_t*)0x7fff001fef91 = t458;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t459;
    *(uint8_t*)0x7fff001fef9e = t460;
    *(uint8_t*)0x7fff001fef9d = t461;
    *(uint8_t*)0x7fff001fef9c = t462;
    *(uint8_t*)0x7fff001fef9b = t463;
    *(uint8_t*)0x7fff001fef9a = t464;
    *(uint8_t*)0x7fff001fef99 = t465;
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
    *(uint8_t*)0x7fff001fefb7 = t466;
    *(uint8_t*)0x7fff001fefb6 = t467;
    *(uint8_t*)0x7fff001fefb5 = t468;
    *(uint8_t*)0x7fff001fefb4 = t469;
    *(uint8_t*)0x7fff001fefb3 = t470;
    *(uint8_t*)0x7fff001fefb2 = t471;
    *(uint8_t*)0x7fff001fefb1 = t472;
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

    // 0x1403b4906: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425e1350: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425e135e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1425e1373: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141405e9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t445;
    *(uint8_t*)0x7fff001fee36 = t446;
    *(uint8_t*)0x7fff001fee35 = t447;
    *(uint8_t*)0x7fff001fee34 = t448;
    *(uint8_t*)0x7fff001fee33 = t449;
    *(uint8_t*)0x7fff001fee32 = t450;
    *(uint8_t*)0x7fff001fee31 = t451;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141405ea9: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x141405eb5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t473;
    *(uint8_t*)0x7fff001fedf6 = t474;
    *(uint8_t*)0x7fff001fedf5 = t475;
    *(uint8_t*)0x7fff001fedf4 = t476;
    *(uint8_t*)0x7fff001fedf3 = t477;
    *(uint8_t*)0x7fff001fedf2 = t478;
    *(uint8_t*)0x7fff001fedf1 = t479;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x141405ed3: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t480;
    *(uint8_t*)0x7fff001fee0e = t481;
    *(uint8_t*)0x7fff001fee0d = t482;
    *(uint8_t*)0x7fff001fee0c = t483;
    *(uint8_t*)0x7fff001fee0b = t484;
    *(uint8_t*)0x7fff001fee0a = t485;
    *(uint8_t*)0x7fff001fee09 = t486;
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x141405ee1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe52504645f718aad;

    // 0x141405ef4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe52504645f718aae;

    // 0x141405f02: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2891;

    // 0x141405f10: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x141405f56: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t487;
    *(uint8_t*)0x7fff001fedc6 = t488;
    *(uint8_t*)0x7fff001fedc5 = t489;
    *(uint8_t*)0x7fff001fedc4 = t490;
    *(uint8_t*)0x7fff001fedc3 = t491;
    *(uint8_t*)0x7fff001fedc2 = t492;
    *(uint8_t*)0x7fff001fedc1 = t493;
    *(uint64_t*)0x7fff001fedc0 = v2990;

    // 0x141405f62: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t494;
    *(uint8_t*)0x7fff001fedbe = t495;
    *(uint8_t*)0x7fff001fedbd = t496;
    *(uint8_t*)0x7fff001fedbc = t497;
    *(uint8_t*)0x7fff001fedbb = t498;
    *(uint8_t*)0x7fff001fedba = t499;
    *(uint8_t*)0x7fff001fedb9 = t500;
    *(uint64_t*)0x7fff001fedb8 = v3009;

    // 0x141405f6b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3028;

    // 0x141405f77: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t501;
    *(uint8_t*)0x7fff001fedd6 = t502;
    *(uint8_t*)0x7fff001fedd5 = t503;
    *(uint8_t*)0x7fff001fedd4 = t504;
    *(uint8_t*)0x7fff001fedd3 = t505;
    *(uint8_t*)0x7fff001fedd2 = t506;
    *(uint8_t*)0x7fff001fedd1 = t507;
    *(uint64_t*)0x7fff001fedd0 = v3041;

    // 0x141405f83: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3054;

    // 0x141405f92: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3067;

    // 0x141405fa1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t508;
    *(uint8_t*)0x7fff001fed1e = t509;
    *(uint8_t*)0x7fff001fed1d = t510;
    *(uint8_t*)0x7fff001fed1c = t511;
    *(uint8_t*)0x7fff001fed1b = t512;
    *(uint8_t*)0x7fff001fed1a = t513;
    *(uint8_t*)0x7fff001fed19 = t514;
    *(uint64_t*)0x7fff001fed18 = v3080;

    // 0x141405fb0: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t515;
    *(uint8_t*)0x7fff001fed06 = t516;
    *(uint8_t*)0x7fff001fed05 = t517;
    *(uint8_t*)0x7fff001fed04 = t518;
    *(uint8_t*)0x7fff001fed03 = t519;
    *(uint8_t*)0x7fff001fed02 = t520;
    *(uint8_t*)0x7fff001fed01 = t521;
    *(uint64_t*)0x7fff001fed00 = v3093;

    // 0x141405fbf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t522;
    *(uint8_t*)0x7fff001fedfe = t523;
    *(uint8_t*)0x7fff001fedfd = t524;
    *(uint8_t*)0x7fff001fedfc = t525;
    *(uint8_t*)0x7fff001fedfb = t526;
    *(uint8_t*)0x7fff001fedfa = t527;
    *(uint8_t*)0x7fff001fedf9 = t528;
    *(uint64_t*)0x7fff001fedf8 = v3106;

    // 0x141405fcb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t529;
    *(uint8_t*)0x7fff001fecfe = t530;
    *(uint8_t*)0x7fff001fecfd = t531;
    *(uint8_t*)0x7fff001fecfc = t532;
    *(uint8_t*)0x7fff001fecfb = t533;
    *(uint8_t*)0x7fff001fecfa = t534;
    *(uint8_t*)0x7fff001fecf9 = t535;
    *(uint64_t*)0x7fff001fecf8 = v3119;

    // 0x141405fda: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v3132;

    // 0x141405fe5: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3145;

    // 0x14140607b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3160;

    // 0x141406112: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14140613b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141406149: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3533;

    // 0x14140616d: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xcdb1b1730e17aad3;

    // 0x141406181: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xcdb1b1730e17aad4;

    // 0x1414061ac: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3610;

    // 0x1414061bd: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x7ad726df8eb7bb2a;

    // 0x1414061c4: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3679;

    // 0x1414061e1: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3744;

    // 0x141406230: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3823;

    // 0x14140629d: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3945;

    // 0x141406381: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9e8e3dd15fbd63b9;

    // 0x1414063b8: mov ecx, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1414063c3: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4291;

    // 0x1414063f1: mov ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x141406410: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t538;
    *(uint8_t*)0x7fff001fed5e = t539;
    *(uint8_t*)0x7fff001fed5d = t540;
    *(uint8_t*)0x7fff001fed5c = t541;
    *(uint8_t*)0x7fff001fed5b = t542;
    *(uint8_t*)0x7fff001fed5a = t543;
    *(uint8_t*)0x7fff001fed59 = t544;
    *(uint64_t*)0x7fff001fed58 = v4387;

    // 0x14140643a: mov ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x141406459: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t546;
    *(uint8_t*)0x7fff001fed56 = t547;
    *(uint8_t*)0x7fff001fed55 = t548;
    *(uint8_t*)0x7fff001fed54 = t549;
    *(uint8_t*)0x7fff001fed53 = t550;
    *(uint8_t*)0x7fff001fed52 = t551;
    *(uint8_t*)0x7fff001fed51 = t552;
    *(uint64_t*)0x7fff001fed50 = v4472;

    // 0x141406467: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4494;

    // 0x141406488: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4535;

    // 0x1414064cd: mov ecx, edx
    *(bytes<0>*)<sym> = t553;

    // 0x1414064ee: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t554;
    *(uint8_t*)0x7fff001fed66 = t555;
    *(uint8_t*)0x7fff001fed65 = t556;
    *(uint8_t*)0x7fff001fed64 = t557;
    *(uint8_t*)0x7fff001fed63 = t558;
    *(uint8_t*)0x7fff001fed62 = t559;
    *(uint8_t*)0x7fff001fed61 = t560;
    *(uint64_t*)0x7fff001fed60 = v4657;

    // 0x14140651f: mov ecx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x141406527: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4724;

    // 0x141406583: mov ecx, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1414065ae: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x1414065e7: mov ecx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1414065fc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t565;
    *(uint8_t*)0x7fff001fed6e = t566;
    *(uint8_t*)0x7fff001fed6d = t567;
    *(uint8_t*)0x7fff001fed6c = t568;
    *(uint8_t*)0x7fff001fed6b = t569;
    *(uint8_t*)0x7fff001fed6a = t570;
    *(uint8_t*)0x7fff001fed69 = t571;
    *(uint64_t*)0x7fff001fed68 = v4989;

    // 0x14140661a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t572;
    *(uint8_t*)0x7fff001fed76 = t573;
    *(uint8_t*)0x7fff001fed75 = t574;
    *(uint8_t*)0x7fff001fed74 = t575;
    *(uint8_t*)0x7fff001fed73 = t576;
    *(uint8_t*)0x7fff001fed72 = t577;
    *(uint8_t*)0x7fff001fed71 = t578;
    *(uint64_t*)0x7fff001fed70 = v5029;

    // 0x141406638: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4798;

    // 0x141406642: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5081;

    // 0x14140667d: mov ecx, edx
    *(bytes<0>*)<sym> = t579;

    // 0x141406699: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t580;
    *(uint8_t*)0x7fff001fed7e = t581;
    *(uint8_t*)0x7fff001fed7d = t582;
    *(uint8_t*)0x7fff001fed7c = t583;
    *(uint8_t*)0x7fff001fed7b = t584;
    *(uint8_t*)0x7fff001fed7a = t585;
    *(uint8_t*)0x7fff001fed79 = t586;
    *(uint64_t*)0x7fff001fed78 = v5183;

    // 0x1414066b1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5207;

    // 0x1414066d8: mov ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1414066ed: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v5098;

    // 0x141406723: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v4826;

    // 0x141406739: mov ecx, edx
    *(bytes<0>*)<sym> = t588;

    // 0x141406764: mov ecx, edx
    *(bytes<0>*)<sym> = t589;

    // 0x14140679a: mov ecx, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1414067ed: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5596;

    // 0x14140681f: mov ecx, edx
    *(bytes<0>*)<sym> = t591;

    // 0x14140683d: cmp r11, rcx
    *(bytes<0>*)<sym> = t592;

    // 0x14140686c: mov ecx, edx
    *(bytes<0>*)<sym> = t593;

    // 0x141406877: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5762;

    // 0x141406885: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t594;
    *(uint8_t*)0x7fff001fede6 = t595;
    *(uint8_t*)0x7fff001fede5 = t596;
    *(uint8_t*)0x7fff001fede4 = t597;
    *(uint8_t*)0x7fff001fede3 = t598;
    *(uint8_t*)0x7fff001fede2 = t599;
    *(uint8_t*)0x7fff001fede1 = t600;
    *(uint64_t*)0x7fff001fede0 = v5791;

    // 0x1414068c7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5883;

    // 0x1414068cf: mov ecx, edx
    *(bytes<0>*)<sym> = t601;

    // 0x1414068d5: and ecx, r14d
    *(bytes<0>*)<sym> = t602;

    // 0x1414068d8: add ecx, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1414068da: lea eax, [rdx + r14]
    *(bytes<0>*)<sym> = t604;

    // 0x1414068e3: sub eax, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x1414068f3: and ecx, edx
    *(bytes<0>*)<sym> = t606;

    // 0x1414068fa: mov esi, r8d
    *(bytes<0>*)<sym> = t607;

    // 0x1414068fd: and esi, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1414068ff: and edi, edx
    *(bytes<0>*)<sym> = t609;

    // 0x141406901: and eax, edx
    *(bytes<0>*)<sym> = t610;

    // 0x14140690d: mov r9d, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x141406910: and r9d, edx
    *(bytes<0>*)<sym> = t612;

    // 0x14140691a: add r11d, r8d
    *(bytes<0>*)<sym> = t613;

    // 0x14140691f: cmp esi, edi
    *(bytes<0>*)<sym> = t614;

    // 0x141406926: cmp eax, edi
    *(bytes<0>*)<sym> = t615;

    // 0x14140692c: add r11d, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x141406932: and r10d, edx
    *(bytes<0>*)<sym> = t617;

    // 0x141406935: sub r11d, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x141406938: sub r11d, esi
    *(bytes<0>*)<sym> = t619;

    // 0x14140693b: and edx, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x141406953: and r11d, r14d
    *(bytes<0>*)<sym> = t621;

    // 0x141406964: cmp r9d, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x14140696b: add r8d, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x141406971: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t624;

    // 0x14140697c: and r9d, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x14140697f: or r9d, r15d
    *(bytes<0>*)<sym> = t626;

    // 0x141406984: cmp edx, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x14140698a: add ecx, esi
    *(bytes<0>*)<sym> = t628;

    // 0x14140698c: neg ecx
    *(bytes<0>*)<sym> = t629;

    // 0x141406990: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t630;

    // 0x141406999: and edx, esi
    *(bytes<0>*)<sym> = t631;

    // 0x14140699b: or edx, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x14140699d: add edx, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x1414069a0: add edi, r14d
    *(bytes<0>*)<sym> = t634;

    // 0x1414069a3: add edi, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x1414069a6: sub edi, edx
    *(bytes<0>*)<sym> = t636;

    // 0x1414069c7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6358;

    // 0x1414069d6: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6385;

    // 0x141406a19: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6458;

    // 0x141406a3c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6515;

    // 0x141406a7c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141406ab4: cmp qword ptr [rbp - 0x58], r9
    *(bytes<0>*)<sym> = v6458;

    // 0x141406abc: cmp rax, r9
    *(bytes<0>*)<sym> = v6542;

    // 0x141406ae3: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xe9af42a;

    // 0x141406b04: mov qword ptr [r8 + r9], rbx
    *(uint64_t*)0x7fff001fecf0 = v6824;

    // 0x141406b3a: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141406b46: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x6bf3033;

    // 0x141406bdd: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7128;

    // 0x141406c4b: movzx r8d, dil
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x141406c5c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t639;
    *(uint8_t*)0x7fff001fedc6 = t640;
    *(uint8_t*)0x7fff001fedc5 = t641;
    *(uint8_t*)0x7fff001fedc4 = t642;
    *(uint8_t*)0x7fff001fedc3 = t643;
    *(uint8_t*)0x7fff001fedc2 = t644;
    *(uint8_t*)0x7fff001fedc1 = t645;
    *(uint64_t*)0x7fff001fedc0 = v7282;

    // 0x141406c8d: movzx edi, bl
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x141406ca8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v7391;

    // 0x141406cbf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t655;
    *(uint8_t*)0x7fff001fee16 = t656;
    *(uint8_t*)0x7fff001fee15 = t657;
    *(uint8_t*)0x7fff001fee14 = t658;
    *(uint8_t*)0x7fff001fee13 = t659;
    *(uint8_t*)0x7fff001fee12 = t660;
    *(uint8_t*)0x7fff001fee11 = t661;
    *(uint64_t*)0x7fff001fee10 = v7422;

    // 0x141406ccd: mov ecx, eax
    *(bytes<0>*)<sym> = t662;

    // 0x141406ccf: and ecx, r10d
    *(bytes<0>*)<sym> = t663;

    // 0x141406cd2: add ecx, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x141406cd4: lea r11d, [rax + r10]
    *(bytes<0>*)<sym> = t665;

    // 0x141406cdd: and r11d, edx
    *(bytes<0>*)<sym> = t666;

    // 0x141406ce0: neg ecx
    *(bytes<0>*)<sym> = t667;

    // 0x141406ce2: add ecx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x141406ce4: add ecx, 0x1734e3c5
    *(bytes<0>*)<sym> = t669;

    // 0x141406cea: and ecx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x141406d00: and r8d, 0x11458560
    *(bytes<0>*)<sym> = t671;

    // 0x141406d09: cmp r11d, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x141406d11: cmp ecx, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x141406d17: add r9d, edx
    *(bytes<0>*)<sym> = t674;

    // 0x141406d20: lea r10d, [r9 + r15]
    *(bytes<0>*)<sym> = t675;

    // 0x141406d27: and r11d, r12d
    *(bytes<0>*)<sym> = t676;

    // 0x141406d2a: sub r10d, r8d
    *(bytes<0>*)<sym> = t677;

    // 0x141406d2d: sub r10d, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x141406d30: and r12d, r10d
    *(bytes<0>*)<sym> = t679;

    // 0x141406d47: cmp r11d, r15d
    *(bytes<0>*)<sym> = t680;

    // 0x141406d4e: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t681;

    // 0x141406d5f: cmp r12d, r11d
    *(bytes<0>*)<sym> = t682;

    // 0x141406d6d: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v7701;

    // 0x141406d71: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t683;
    *(uint8_t*)0x7fff001fee4e = t684;
    *(uint8_t*)0x7fff001fee4d = t685;
    *(uint8_t*)0x7fff001fee4c = t686;
    *(uint8_t*)0x7fff001fee4b = t687;
    *(uint8_t*)0x7fff001fee4a = t688;
    *(uint8_t*)0x7fff001fee49 = t689;
    *(uint64_t*)0x7fff001fee48 = v7088;

    // 0x141406d7a: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t690;
    *(uint8_t*)0x7fff001fee76 = t691;
    *(uint8_t*)0x7fff001fee75 = t692;
    *(uint8_t*)0x7fff001fee74 = t693;
    *(uint8_t*)0x7fff001fee73 = t694;
    *(uint8_t*)0x7fff001fee72 = t695;
    *(uint8_t*)0x7fff001fee71 = t696;
    *(uint64_t*)0x7fff001fee70 = v7725;

    // 0x141406d7f: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7228;

    // 0x141406d87: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t697;
    *(uint8_t*)0x7fff001fef46 = t698;
    *(uint8_t*)0x7fff001fef45 = t699;
    *(uint8_t*)0x7fff001fef44 = t700;
    *(uint8_t*)0x7fff001fef43 = t701;
    *(uint8_t*)0x7fff001fef42 = t702;
    *(uint8_t*)0x7fff001fef41 = t703;
    *(uint64_t*)0x7fff001fef40 = v7369;

    // 0x141406d93: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t704;
    *(uint8_t*)0x7fff001fef66 = t705;
    *(uint8_t*)0x7fff001fef65 = t706;
    *(uint8_t*)0x7fff001fef64 = t707;
    *(uint8_t*)0x7fff001fef63 = t708;
    *(uint8_t*)0x7fff001fef62 = t709;
    *(uint8_t*)0x7fff001fef61 = t710;
    *(uint64_t*)0x7fff001fef60 = v7760;

    // 0x141406d9f: or r8d, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x141406da2: neg r8d
    *(bytes<0>*)<sym> = t712;

    // 0x141406da5: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t713;

    // 0x141406dcd: movzx eax, dl
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x141406e08: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t716;
    *(uint8_t*)0x7fff001fefb6 = t717;
    *(uint8_t*)0x7fff001fefb5 = t718;
    *(uint8_t*)0x7fff001fefb4 = t719;
    *(uint8_t*)0x7fff001fefb3 = t720;
    *(uint8_t*)0x7fff001fefb2 = t721;
    *(uint8_t*)0x7fff001fefb1 = t722;
    *(uint64_t*)0x7fff001fefb0 = v7935;

    // 0x141406e62: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8030;

    // 0x1400620a4: push rbp
    *(uint8_t*)0x7fff001fee37 = t723;
    *(uint8_t*)0x7fff001fee36 = t724;
    *(uint8_t*)0x7fff001fee35 = t725;
    *(uint8_t*)0x7fff001fee34 = t726;
    *(uint8_t*)0x7fff001fee33 = t727;
    *(uint8_t*)0x7fff001fee32 = t728;
    *(uint8_t*)0x7fff001fee31 = t729;
    *(uint64_t*)0x7fff001fee30 = v8179;

    // 0x1400620b3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x12;
    *(uint8_t*)0x7fff001fed4e = 0x4;
    *(uint8_t*)0x7fff001fed4d = 0x5d;
    *(uint8_t*)0x7fff001fed4c = 0x34;
    *(uint8_t*)0x7fff001fed4b = 0xa6;
    *(uint8_t*)0x7fff001fed4a = 0x56;
    *(uint8_t*)0x7fff001fed49 = 0xbd;
    *(uint64_t*)0x7fff001fed48 = v8206;

    // 0x1400620bf: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t730;
    *(uint8_t*)0x7fff001fecee = t731;
    *(uint8_t*)0x7fff001feced = t732;
    *(uint8_t*)0x7fff001fecec = t733;
    *(uint8_t*)0x7fff001feceb = t734;
    *(uint8_t*)0x7fff001fecea = t735;
    *(uint8_t*)0x7fff001fece9 = t736;
    *(uint64_t*)0x7fff001fece8 = v8219;

    // 0x1400620cb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t737;
    *(uint8_t*)0x7fff001fed9e = t738;
    *(uint8_t*)0x7fff001fed9d = t739;
    *(uint8_t*)0x7fff001fed9c = t740;
    *(uint8_t*)0x7fff001fed9b = t741;
    *(uint8_t*)0x7fff001fed9a = t742;
    *(uint8_t*)0x7fff001fed99 = t743;
    *(uint64_t*)0x7fff001fed98 = v8232;

    // 0x1400620d7: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8245;

    // 0x1400620fa: cmp r11, rax
    *(bytes<0>*)<sym> = 0x263d69594c7429ad;

    // 0x140062100: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8279;

    // 0x140062114: cmp r11, rax
    *(bytes<0>*)<sym> = 0x263d69594c7429ae;

    // 0x14006214d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t744;
    *(uint8_t*)0x7fff001fed96 = t745;
    *(uint8_t*)0x7fff001fed95 = t746;
    *(uint8_t*)0x7fff001fed94 = t747;
    *(uint8_t*)0x7fff001fed93 = t748;
    *(uint8_t*)0x7fff001fed92 = t749;
    *(uint8_t*)0x7fff001fed91 = t750;
    *(uint64_t*)0x7fff001fed90 = v8352;

    // 0x140062166: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v8385;

    // 0x14006217e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8400;

    // 0x14006218d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8413;

    // 0x14006219c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t751;
    *(uint8_t*)0x7fff001fecce = t752;
    *(uint8_t*)0x7fff001feccd = t753;
    *(uint8_t*)0x7fff001feccc = t754;
    *(uint8_t*)0x7fff001feccb = t755;
    *(uint8_t*)0x7fff001fecca = t756;
    *(uint8_t*)0x7fff001fecc9 = t757;
    *(uint64_t*)0x7fff001fecc8 = v8426;

    // 0x1400621b3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8441;

    // 0x1400621bf: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t758;
    *(uint8_t*)0x7fff001fed56 = t759;
    *(uint8_t*)0x7fff001fed55 = t760;
    *(uint8_t*)0x7fff001fed54 = t761;
    *(uint8_t*)0x7fff001fed53 = t762;
    *(uint8_t*)0x7fff001fed52 = t763;
    *(uint8_t*)0x7fff001fed51 = t764;
    *(uint64_t*)0x7fff001fed50 = v8454;

    // 0x1400621ce: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t765;
    *(uint8_t*)0x7fff001fecc6 = t766;
    *(uint8_t*)0x7fff001fecc5 = t767;
    *(uint8_t*)0x7fff001fecc4 = t768;
    *(uint8_t*)0x7fff001fecc3 = t769;
    *(uint8_t*)0x7fff001fecc2 = t770;
    *(uint8_t*)0x7fff001fecc1 = t771;
    *(uint64_t*)0x7fff001fecc0 = v8467;

    // 0x1400621df: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8439;

    // 0x1400621f0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8495;

    // 0x1400621f7: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v8258;

    // 0x140062204: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8526;

    // 0x140062215: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8557;

    // 0x140062229: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v7699;

    // 0x140062254: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8625;

    // 0x1400622e5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8664;

    // 0x140062322: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v8787;

    // 0x140062385: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140062395: movups xmmword ptr [r12 + r8], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x1400623ac: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9046;

    // 0x14006240c: mov dword ptr [rcx + r14], eax
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint32_t*)0x7fff001ff0b0 = 0x0;

    // 0x14006244d: shr eax, 0x1f
    *(bytes<0>*)<sym> = t772;

    // 0x14006248d: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v9323;

    // 0x1400624a7: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t773;
    *(uint8_t*)0x7fff001fedbe = t774;
    *(uint8_t*)0x7fff001fedbd = t775;
    *(uint8_t*)0x7fff001fedbc = t776;
    *(uint8_t*)0x7fff001fedbb = t777;
    *(uint8_t*)0x7fff001fedba = t778;
    *(uint8_t*)0x7fff001fedb9 = t779;
    *(uint64_t*)0x7fff001fedb8 = v9362;

    // 0x1400624bb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x6d;
    *(uint8_t*)0x7fff001fecf6 = 0x88;
    *(uint8_t*)0x7fff001fecf5 = 0xd4;
    *(uint8_t*)0x7fff001fecf4 = 0x7a;
    *(uint8_t*)0x7fff001fecf3 = 0xf6;
    *(uint8_t*)0x7fff001fecf2 = 0xa9;
    *(uint8_t*)0x7fff001fecf1 = 0x13;
    *(uint64_t*)0x7fff001fecf0 = v9381;

    // 0x1400624d1: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9408;

    // 0x1400624dc: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9427;

    // 0x140062531: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t780;
    *(uint8_t*)0x7fff001fee06 = t781;
    *(uint8_t*)0x7fff001fee05 = t782;
    *(uint8_t*)0x7fff001fee04 = t783;
    *(uint8_t*)0x7fff001fee03 = t784;
    *(uint8_t*)0x7fff001fee02 = t785;
    *(uint8_t*)0x7fff001fee01 = t786;
    *(uint64_t*)0x7fff001fee00 = v9259;

    // 0x14006259b: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x1400625c7: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x1400625fe: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x14006262d: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9377;

    // 0x140062638: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t788;
    *(uint8_t*)0x7fff001fed1e = t789;
    *(uint8_t*)0x7fff001fed1d = t790;
    *(uint8_t*)0x7fff001fed1c = t791;
    *(uint8_t*)0x7fff001fed1b = t792;
    *(uint8_t*)0x7fff001fed1a = t793;
    *(uint8_t*)0x7fff001fed19 = t794;
    *(uint64_t*)0x7fff001fed18 = v9820;

    // 0x140062643: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t795;
    *(uint8_t*)0x7fff001fed16 = t796;
    *(uint8_t*)0x7fff001fed15 = t797;
    *(uint8_t*)0x7fff001fed14 = t798;
    *(uint8_t*)0x7fff001fed13 = t799;
    *(uint8_t*)0x7fff001fed12 = t800;
    *(uint8_t*)0x7fff001fed11 = t801;
    *(uint64_t*)0x7fff001fed10 = v9835;

    // 0x14006266a: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9871;

    // 0x140062695: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x1400626b4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400626c1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9983;

    // 0x1400626c9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10001;

    // 0x1400626dd: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfffe0180;

    // 0x140062701: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x140062731: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x140062760: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9446;

    // 0x140062775: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x1400627b5: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x1400627e4: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10353;

    // 0x14006285e: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t802;
    *(uint8_t*)0x7fff001fee2e = t803;
    *(uint8_t*)0x7fff001fee2d = t804;
    *(uint8_t*)0x7fff001fee2c = t805;
    *(uint8_t*)0x7fff001fee2b = t806;
    *(uint8_t*)0x7fff001fee2a = t807;
    *(uint8_t*)0x7fff001fee29 = t808;
    *(uint64_t*)0x7fff001fee28 = v10491;

    // 0x140062865: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10510;

    // 0x14006287d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xf4;
    *(uint8_t*)0x7fff001fedd6 = 0x15;
    *(uint8_t*)0x7fff001fedd5 = 0xd7;
    *(uint8_t*)0x7fff001fedd4 = 0x53;
    *(uint8_t*)0x7fff001fedd3 = 0xc6;
    *(uint8_t*)0x7fff001fedd2 = 0x4e;
    *(uint8_t*)0x7fff001fedd1 = 0xc7;
    *(uint64_t*)0x7fff001fedd0 = v9859;

    // 0x1400628b4: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xec;
    *(uint64_t*)0x7fff001fecf8 = v10621;

    // 0x14006291e: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x140062937: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v10749;

    // 0x140062948: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x3a;
    *(uint8_t*)0x7fff001fedfe = 0xf7;
    *(uint8_t*)0x7fff001fedfd = 0xb1;
    *(uint8_t*)0x7fff001fedfc = 0xf3;
    *(uint8_t*)0x7fff001fedfb = 0xbb;
    *(uint8_t*)0x7fff001fedfa = 0xb4;
    *(uint8_t*)0x7fff001fedf9 = 0x8d;
    *(uint64_t*)0x7fff001fedf8 = v10779;

    // 0x14006296e: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x14006299d: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x1400629b3: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x12;
    *(uint8_t*)0x7fff001fed06 = 0x73;
    *(uint8_t*)0x7fff001fed05 = 0x75;
    *(uint8_t*)0x7fff001fed04 = 0x7c;
    *(uint8_t*)0x7fff001fed03 = 0xd7;
    *(uint8_t*)0x7fff001fed02 = 0xde;
    *(uint8_t*)0x7fff001fed01 = 0xf3;
    *(uint64_t*)0x7fff001fed00 = v10900;

    // 0x1400629df: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x140062a1f: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x140062a49: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t809;
    *(uint8_t*)0x7fff001fee2e = t810;
    *(uint8_t*)0x7fff001fee2d = t811;
    *(uint8_t*)0x7fff001fee2c = t812;
    *(uint8_t*)0x7fff001fee2b = t813;
    *(uint8_t*)0x7fff001fee2a = t814;
    *(uint8_t*)0x7fff001fee29 = t815;
    *(uint64_t*)0x7fff001fee28 = v11077;

    // 0x140062a51: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t816;
    *(uint8_t*)0x7fff001fed2e = t817;
    *(uint8_t*)0x7fff001fed2d = t818;
    *(uint8_t*)0x7fff001fed2c = t819;
    *(uint8_t*)0x7fff001fed2b = t820;
    *(uint8_t*)0x7fff001fed2a = t821;
    *(uint8_t*)0x7fff001fed29 = t822;
    *(uint64_t*)0x7fff001fed28 = v11092;

    // 0x140062a9a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x12;
    *(uint8_t*)0x7fff001fed36 = 0x47;
    *(uint8_t*)0x7fff001fed35 = 0x6d;
    *(uint8_t*)0x7fff001fed34 = 0x93;
    *(uint8_t*)0x7fff001fed33 = 0xea;
    *(uint8_t*)0x7fff001fed32 = 0xc6;
    *(uint8_t*)0x7fff001fed31 = 0x9b;
    *(uint64_t*)0x7fff001fed30 = v11145;

    // 0x140062abc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x50;
    *(uint8_t*)0x7fff001fed3e = 0x2;
    *(uint8_t*)0x7fff001fed3d = 0x66;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x78;
    *(uint8_t*)0x7fff001fed3a = 0x43;
    *(uint8_t*)0x7fff001fed39 = 0x35;
    *(uint64_t*)0x7fff001fed38 = v11186;

    // 0x140062aec: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x140062b0d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbc6e89b5e8112080;

    // 0x140062b34: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x140062b41: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11350;

    // 0x140062b4f: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xa7;
    *(uint8_t*)0x7fff001fed26 = 0xf1;
    *(uint8_t*)0x7fff001fed25 = 0x71;
    *(uint8_t*)0x7fff001fed24 = 0x92;
    *(uint8_t*)0x7fff001fed23 = 0x79;
    *(uint8_t*)0x7fff001fed22 = 0x33;
    *(uint8_t*)0x7fff001fed21 = 0x5b;
    *(uint64_t*)0x7fff001fed20 = v11379;

    // 0x140062b7d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11440;

    // 0x140062c18: movzx ecx, r8b
    *(bytes<0>*)<sym> = t823;
    *(bytes<0>*)<sym> = t824;

    // 0x140062c1c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t825;
    *(uint8_t*)0x7fff001fede6 = t826;
    *(uint8_t*)0x7fff001fede5 = t827;
    *(uint8_t*)0x7fff001fede4 = t828;
    *(uint8_t*)0x7fff001fede3 = t829;
    *(uint8_t*)0x7fff001fede2 = t830;
    *(uint8_t*)0x7fff001fede1 = t831;
    *(uint64_t*)0x7fff001fede0 = v11633;

    // 0x140062c24: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t832;
    *(uint8_t*)0x7fff001fed46 = t833;
    *(uint8_t*)0x7fff001fed45 = t834;
    *(uint8_t*)0x7fff001fed44 = t835;
    *(uint8_t*)0x7fff001fed43 = t836;
    *(uint8_t*)0x7fff001fed42 = t837;
    *(uint8_t*)0x7fff001fed41 = t838;
    *(uint64_t*)0x7fff001fed40 = v11646;

    // 0x140062c3a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6d837846ec1b2c3f;

    // 0x140062c42: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140062c97: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x71021996a5110ee9;

    // 0x140062c9d: mov dword ptr [rbp - 0xac], ebx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140062cd9: mov word ptr [rcx + rdx], di
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint16_t*)0x7fff001ff0b4 = 0x0;

    // 0x140062cf1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd8523765f61909f9;

    // 0x140062d0e: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x140062d1d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11911;

    // 0x140062d2c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11926;

    // 0x140062d3c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11943;

    // 0x140062d48: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140062ddd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t839;
    *(uint8_t*)0x7fff001fedc6 = t840;
    *(uint8_t*)0x7fff001fedc5 = t841;
    *(uint8_t*)0x7fff001fedc4 = t842;
    *(uint8_t*)0x7fff001fedc3 = t843;
    *(uint8_t*)0x7fff001fedc2 = t844;
    *(uint8_t*)0x7fff001fedc1 = t845;
    *(uint64_t*)0x7fff001fedc0 = v12149;

    // 0x140062e1b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12201;

    // 0x140062e65: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12147;

    // 0x140062eb6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t846;
    *(uint8_t*)0x7fff001fed9e = t847;
    *(uint8_t*)0x7fff001fed9d = t848;
    *(uint8_t*)0x7fff001fed9c = t849;
    *(uint8_t*)0x7fff001fed9b = t850;
    *(uint8_t*)0x7fff001fed9a = t851;
    *(uint8_t*)0x7fff001fed99 = t852;
    *(uint64_t*)0x7fff001fed98 = v12441;

    // 0x140062eec: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t853;
    *(uint8_t*)0x7fff001fedde = t854;
    *(uint8_t*)0x7fff001feddd = t855;
    *(uint8_t*)0x7fff001feddc = t856;
    *(uint8_t*)0x7fff001feddb = t829;
    *(uint8_t*)0x7fff001fedda = t830;
    *(uint8_t*)0x7fff001fedd9 = t831;
    *(uint64_t*)0x7fff001fedd8 = v12439;

    // 0x140062f0e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t857;
    *(uint8_t*)0x7fff001fed8e = t858;
    *(uint8_t*)0x7fff001fed8d = t859;
    *(uint8_t*)0x7fff001fed8c = t860;
    *(uint8_t*)0x7fff001fed8b = t861;
    *(uint8_t*)0x7fff001fed8a = t862;
    *(uint8_t*)0x7fff001fed89 = t863;
    *(uint64_t*)0x7fff001fed88 = v12564;

    // 0x140062f5b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t864;
    *(uint8_t*)0x7fff001fed96 = t865;
    *(uint8_t*)0x7fff001fed95 = t866;
    *(uint8_t*)0x7fff001fed94 = t867;
    *(uint8_t*)0x7fff001fed93 = t868;
    *(uint8_t*)0x7fff001fed92 = t869;
    *(uint8_t*)0x7fff001fed91 = t870;
    *(uint64_t*)0x7fff001fed90 = v12666;

    // 0x140062fbf: movzx r8d, r10b
    *(bytes<0>*)<sym> = t871;
    *(bytes<0>*)<sym> = t872;

    // 0x140062fc3: and r8d, 1
    *(bytes<0>*)<sym> = t873;

    // 0x14006302e: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140063049: mov qword ptr [rbx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12936;

    // 0x14006305d: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x14006306b: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x140063075: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140063083: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t874;
    *(uint8_t*)0x7fff001fee46 = t875;
    *(uint8_t*)0x7fff001fee45 = t876;
    *(uint8_t*)0x7fff001fee44 = t877;
    *(uint8_t*)0x7fff001fee43 = t878;
    *(uint8_t*)0x7fff001fee42 = t879;
    *(uint8_t*)0x7fff001fee41 = t880;
    *(uint64_t*)0x7fff001fee40 = v13025;

    // 0x140063087: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t881;
    *(uint8_t*)0x7fff001fee4e = t882;
    *(uint8_t*)0x7fff001fee4d = t883;
    *(uint8_t*)0x7fff001fee4c = t884;
    *(uint8_t*)0x7fff001fee4b = t885;
    *(uint8_t*)0x7fff001fee4a = t886;
    *(uint8_t*)0x7fff001fee49 = t887;
    *(uint64_t*)0x7fff001fee48 = v12348;

    // 0x140063093: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t888;
    *(uint8_t*)0x7fff001fee76 = t889;
    *(uint8_t*)0x7fff001fee75 = t890;
    *(uint8_t*)0x7fff001fee74 = t891;
    *(uint8_t*)0x7fff001fee73 = t892;
    *(uint8_t*)0x7fff001fee72 = t893;
    *(uint8_t*)0x7fff001fee71 = t894;
    *(uint64_t*)0x7fff001fee70 = v13049;

    // 0x14006309f: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t895;
    *(uint8_t*)0x7fff001fee8e = t896;
    *(uint8_t*)0x7fff001fee8d = t897;
    *(uint8_t*)0x7fff001fee8c = t898;
    *(uint8_t*)0x7fff001fee8b = t899;
    *(uint8_t*)0x7fff001fee8a = t900;
    *(uint8_t*)0x7fff001fee89 = t901;
    *(uint64_t*)0x7fff001fee88 = v13062;

    // 0x1400630ab: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t902;
    *(uint8_t*)0x7fff001fee96 = t903;
    *(uint8_t*)0x7fff001fee95 = t904;
    *(uint8_t*)0x7fff001fee94 = t905;
    *(uint8_t*)0x7fff001fee93 = t906;
    *(uint8_t*)0x7fff001fee92 = t907;
    *(uint8_t*)0x7fff001fee91 = t908;
    *(uint64_t*)0x7fff001fee90 = v13075;

    // 0x1400630b0: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v12810;

    // 0x1400630bc: mov qword ptr [r12 + 0xd8], rdi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v12802;

    // 0x140063107: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t909;
    *(uint8_t*)0x7fff001fef2e = t910;
    *(uint8_t*)0x7fff001fef2d = t911;
    *(uint8_t*)0x7fff001fef2c = t912;
    *(uint8_t*)0x7fff001fef2b = t913;
    *(uint8_t*)0x7fff001fef2a = t914;
    *(uint8_t*)0x7fff001fef29 = t915;
    *(uint64_t*)0x7fff001fef28 = v13192;

    // 0x1400631ca: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t916;
    *(uint8_t*)0x7fff001fef66 = t917;
    *(uint8_t*)0x7fff001fef65 = t918;
    *(uint8_t*)0x7fff001fef64 = t919;
    *(uint8_t*)0x7fff001fef63 = t920;
    *(uint8_t*)0x7fff001fef62 = t921;
    *(uint8_t*)0x7fff001fef61 = t922;
    *(uint64_t*)0x7fff001fef60 = v13420;

    // 0x140063209: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t923;
    *(uint8_t*)0x7fff001fefb6 = t924;
    *(uint8_t*)0x7fff001fefb5 = t925;
    *(uint8_t*)0x7fff001fefb4 = t926;
    *(uint8_t*)0x7fff001fefb3 = t927;
    *(uint8_t*)0x7fff001fefb2 = t928;
    *(uint8_t*)0x7fff001fefb1 = t929;
    *(uint64_t*)0x7fff001fefb0 = v13515;

    // 0x140063291: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t930;
    *(uint8_t*)0x7fff001fefde = t931;
    *(uint8_t*)0x7fff001fefdd = t932;
    *(uint8_t*)0x7fff001fefdc = t933;
    *(uint8_t*)0x7fff001fefdb = t934;
    *(uint8_t*)0x7fff001fefda = t935;
    *(uint8_t*)0x7fff001fefd9 = t936;
    *(uint64_t*)0x7fff001fefd8 = v13650;

    // 0x14048652d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x140486532;

    // 0x14048653a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x14048653e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t937;
    *(uint8_t*)0x7fff001feff6 = t938;
    *(uint8_t*)0x7fff001feff5 = t939;
    *(uint8_t*)0x7fff001feff4 = t940;
    *(uint8_t*)0x7fff001feff3 = t941;
    *(uint8_t*)0x7fff001feff2 = t942;
    *(uint8_t*)0x7fff001feff1 = t943;
    *(uint64_t*)0x7fff001feff0 = v13917;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t944;
    *(uint8_t*)0x7fff001fefee = t945;
    *(uint8_t*)0x7fff001fefed = t946;
    *(uint8_t*)0x7fff001fefec = t947;
    *(uint8_t*)0x7fff001fefeb = t948;
    *(uint8_t*)0x7fff001fefea = t949;
    *(uint8_t*)0x7fff001fefe9 = t950;
    *(uint64_t*)0x7fff001fefe8 = v13925;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t951;
    *(uint8_t*)0x7fff001fefe6 = t952;
    *(uint8_t*)0x7fff001fefe5 = t953;
    *(uint8_t*)0x7fff001fefe4 = t954;
    *(uint8_t*)0x7fff001fefe3 = t955;
    *(uint8_t*)0x7fff001fefe2 = t956;
    *(uint8_t*)0x7fff001fefe1 = t957;
    *(uint64_t*)0x7fff001fefe0 = v13957;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t958;
    *(uint8_t*)0x7fff001fefde = t959;
    *(uint8_t*)0x7fff001fefdd = t960;
    *(uint8_t*)0x7fff001fefdc = t961;
    *(uint8_t*)0x7fff001fefdb = t962;
    *(uint8_t*)0x7fff001fefda = t963;
    *(uint8_t*)0x7fff001fefd9 = t964;
    *(uint64_t*)0x7fff001fefd8 = v13955;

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
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;
```
