# Devirtualized pseudocode — chain bdll_1803d0fb5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d0fb5` |
| seed | `0x17c9baec63065476` |
| insns_emulated | `3448` |
| expected_insns | `742` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd0ff6c72d9b575c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 758 |
| raw mem_writes | 6175 |
| stmts after lifting | 1807 |
| constant-only writes before fold | 937 |
| constant-only writes after fold  | 937 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 465 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xb2f4871f4df2134c
   rcx = 0x0
   rdx = 0x7fff001feeb0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fede8
   rip = 0xd0ff6c72d9b575c6
```

## CSE common sub-expressions

```
    t1 = (v3813 ^ v3811)
    t2 = (v3817 * v3811)
    t3 = (v3828 >> 0x3c)
    t4 = (v3854 >> 0x6)
    t5 = zext<?>(v3865)
    t6 = (v3858 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
    t7 = (v3868 ^ v3824)
    t8 = (v3883 * v3811)
    t9 = (v3896 ^ v3894)
   t10 = (v3898 * v3894)
   t11 = (v3909 >> 0x3c)
   t12 = (v3918 >> 0x6)
   t13 = zext<?>(v3929)
   t14 = (v3922 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t15 = (v3932 ^ v3905)
   t16 = (v3939 * v3894)
   t17 = (v3946 ^ v3890)
   t18 = (v3957 ^ v3950)
   t19 = (v3968 ^ v3966)
   t20 = (v3970 * v3966)
   t21 = (v3981 >> 0x3c)
   t22 = (v3990 >> 0x6)
   t23 = zext<?>(v4001)
   t24 = (v3994 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t25 = (v4004 ^ v3977)
   t26 = (v4011 * v3966)
   t27 = (v4018 ^ v3890)
   t28 = (v4029 ^ v4022)
   t29 = (v4031 | v3959)
   t30 = concat(extract<63:8>(v4022), ((v4103 == 1) ? 0x1 : 0x0))
   t31 = (v4109 ^ v4107)
   t32 = (v4124 * v4107)
   t33 = (v4135 >> 0x3c)
   t34 = (v4144 >> 0x6)
   t35 = zext<?>(v4155)
   t36 = (v4148 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t37 = (v4158 ^ v4131)
   t38 = (v4165 * v4107)
   t39 = concat(0x0, (0x1 & ((v4103 == 1) ? 0x1 : 0x0)))
   t40 = (v4172 ^ v3890)
   t41 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4205)
   t43 = zext<?>(v4208)
   t44 = (v4231 ^ v4229)
   t45 = (v4233 * v4229)
   t46 = (v4244 >> 0x3c)
   t47 = (v4253 >> 0x6)
   t48 = zext<?>(v4264)
   t49 = (v4257 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t50 = (v4267 ^ v4240)
   t51 = (v4274 * v4229)
   t52 = (v4281 ^ v3890)
   t53 = (v4285 - v3875)
   t54 = (v4292 - v4085)
   t55 = (v4308 + v4300)
   t56 = (v4310 * v4216)
   t57 = (v4353 ^ v4351)
   t58 = (v4355 * v4351)
   t59 = (v4366 >> 0x3c)
   t60 = (v4403 >> 0x20)
   t61 = zext<?>(v4414)
   t62 = (v4407 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t63 = (v4426 ^ v4424)
   t64 = (v4428 * v4424)
   t65 = (v4439 >> 0x3c)
   t66 = (v4448 >> 0x20)
   t67 = zext<?>(v4459)
   t68 = (v4452 >> (zext<64>(extract<7:0>(v4441)) & 0x3f))
   t69 = (v4417 ^ v4362)
   t70 = (v4469 * v4351)
   t71 = (v4462 ^ v4435)
   t72 = (v4480 * v4424)
   t73 = (v4476 ^ v4487)
   t74 = (v4500 ^ v4498)
   t75 = (v4513 * v4498)
   t76 = (v4524 >> 0x3c)
   t77 = (v4533 >> 0x20)
   t78 = zext<?>(v4548)
   t79 = (v4541 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t80 = (v4558 ^ v4491)
   t81 = (v4551 ^ v4520)
   t82 = (v4567 * v4498)
   t83 = (v4574 ^ v4487)
   t84 = (v4585 ^ v4578)
   t85 = (v4605 + v4318)
   t86 = (v4607 + v3875)
   t87 = (v4617 - v4609)
   t88 = (v4587 | v4560)
   t89 = concat(extract<63:8>(v4578), ((v4649 == 1) ? 0x1 : 0x0))
   t90 = (v4349 ^ v4653)
   t91 = (v4655 * v4653)
   t92 = (v4666 >> 0x3c)
   t93 = (v4675 >> 0x20)
   t94 = zext<?>(v4686)
   t95 = (v4679 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t96 = (v4689 ^ v4662)
   t97 = (v4696 * v4653)
   t98 = concat(extract<63:8>(v4578), (((v4649 == 1) ? 0x1 : 0x0) & 0x1))
   t99 = (v4703 ^ v4487)
  t100 = concat(0x0, ((v4729 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4828)
  t102 = zext<?>(v4831)
  t103 = (v4852 ^ v4850)
  t104 = (v4854 * v4850)
  t105 = (v4865 >> 0x3c)
  t106 = concat(extract<63:8>(v4829), 0x20)
  t107 = (v4874 >> 0x20)
  t108 = zext<?>(v4885)
  t109 = (v4878 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
  t110 = (v4888 ^ v4861)
  t111 = (v4895 * v4850)
  t112 = (v4902 ^ v4487)
  t113 = (v4906 - v3875)
  t114 = (v4913 - v4081)
  t115 = (v4921 - v4318)
  t116 = (v4929 - v4640)
  t117 = (v4945 + v4937)
  t118 = (v4609 + v4733)
  t119 = (v4955 + v4640)
  t120 = (v4971 + v4963)
  t121 = (v4947 * v4832)
  t122 = (v4973 + v4981)
  t123 = (v4804 + v4985)
  t124 = zext<?>(v5054)
  t125 = zext<?>(v5057)
  t126 = (v5065 >> 0x19)
  t127 = concat(0x0, ((v5086 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5090)
  t129 = (v5099 << 0x19)
  t130 = (v5058 | v5101)
  t131 = (v5052 >> 0x32)
  t132 = concat(0x0, ((v5134 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5138)
  t134 = zext<?>(v5146)
  t135 = (v5155 & v5108)
  t136 = (v5147 << 0x32)
  t137 = (v5157 | v5164)
  t138 = (v4746 - v5171)
  t139 = (v4763 - v5194)
  t140 = (v5178 - v5216)
  t141 = -(v5194)
  t142 = (v5236 - v5212)
  t143 = (v5212 + v5194)
  t144 = (v5262 | v4209)
  t145 = (v5276 * v5269)
  t146 = (v5244 - v5278)
  t147 = (v5224 - v5278)
  t148 = (v5252 + v5278)
  t149 = (v5290 - v5308)
  t150 = (v5298 + v5308)
  t151 = (v5312 * v5328)
  t152 = (v5320 + v5330)
  t153 = (v5355 - v5402)
  t154 = (v5429 ^ v5437)
  t155 = (v5446 - v5398)
  t156 = (v5470 * v5269)
  t157 = (v5454 - v5472)
  t158 = (v5410 - v5472)
  t159 = (v5462 + v5472)
  t160 = (v5484 - v5500)
  t161 = (v5492 + v5500)
  t162 = (v5504 * v5328)
  t163 = (v5512 + v5520)
  t164 = (v5606 - v5437)
  t165 = -(v5666)
  t166 = (v5608 - v5690)
  t167 = (v5706 - v5666)
  t168 = (v5666 + v5686)
  t169 = (v5708 - v5686)
  t170 = (v5269 * v5698)
  t171 = (v5716 + v5732)
  t172 = (v5724 - v5732)
  t173 = (v5698 - v5732)
  t174 = (v5736 + v5760)
  t175 = (v5752 - v5760)
  t176 = (v5772 * v5328)
  t177 = (v5780 + v5764)
  t178 = (v5917 * v5925)
  t179 = (v5909 - v5927)
  t180 = (v5939 + v5931)
  t181 = (v5980 | v5784)
  t182 = (v5994 | v5987)
  t183 = (v5816 ^ v6008)
  t184 = (v6017 - v6010)
  t185 = (v6001 * v6019)
  t186 = (v6027 + v6010)
  t187 = (v6061 | v5784)
  t188 = (v6068 | v5925)
  t189 = (v6082 * v6075)
  t190 = (v6088 + v6084)
  t191 = (v6090 * v6008)
  t192 = (v5931 - v5949)
  t193 = (v6178 + v6170)
  t194 = (v6180 * v5784)
  t195 = (v6208 + v5927)
  t196 = (v6216 + v5949)
  t197 = (v6224 + v6188)
  t198 = (v6240 + v6232)
  t199 = (v6242 + v4993)
  t200 = (v6476 * v6474)
  t201 = (v6482 >> 0x20)
  t202 = (v6491 >> 0x3c)
  t203 = (v6484 >> (zext<64>(extract<7:0>(v6493)) & 0x3f))
  t204 = (v6500 ^ v6478)
  t205 = (v6507 * v6474)
  t206 = (v6514 ^ v6472)
  t207 = (v6525 * v6518)
  t208 = (v6531 ^ v6472)
  t209 = (v6533 ^ v6527)
  t210 = (v6547 * v6518)
  t211 = (v6553 ^ v6549)
  t212 = (v6562 * v6518)
  t213 = (v6568 - v6564)
  t214 = extract<63:56>(v2059)
  t215 = extract<55:48>(v2059)
  t216 = extract<47:40>(v2059)
  t217 = extract<39:32>(v2059)
  t218 = extract<31:24>(v2059)
  t219 = extract<23:16>(v2059)
  t220 = extract<15:8>(v2059)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2247)
  t271 = extract<55:48>(v2247)
  t272 = extract<47:40>(v2247)
  t273 = extract<39:32>(v2247)
  t274 = extract<31:24>(v2247)
  t275 = extract<23:16>(v2247)
  t276 = extract<15:8>(v2247)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2053)
  t285 = extract<55:48>(v2053)
  t286 = extract<47:40>(v2053)
  t287 = extract<39:32>(v2053)
  t288 = extract<31:24>(v2053)
  t289 = extract<23:16>(v2053)
  t290 = extract<15:8>(v2053)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<31:0>(v3830)
  t299 = extract<31:0>(v3911)
  t300 = extract<31:0>(v3983)
  t301 = extract<63:56>(v3815)
  t302 = extract<55:48>(v3815)
  t303 = extract<47:40>(v3815)
  t304 = extract<39:32>(v3815)
  t305 = extract<31:24>(v3815)
  t306 = extract<23:16>(v3815)
  t307 = extract<15:8>(v3815)
  t308 = extract<31:0>(v4137)
  t309 = (v4183 - v4190)
  t310 = (0x1 & ((v4103 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v4204)
  t312 = (extract<31:0>(v4202) & v4205)
  t313 = extract<63:56>(v4209)
  t314 = extract<55:48>(v4209)
  t315 = extract<47:40>(v4209)
  t316 = extract<39:32>(v4209)
  t317 = extract<31:24>(v4208)
  t318 = extract<23:16>(v4208)
  t319 = extract<15:8>(v4208)
  t320 = extract<31:0>(v4246)
  t321 = extract<63:56>(v4318)
  t322 = extract<55:48>(v4318)
  t323 = extract<47:40>(v4318)
  t324 = extract<39:32>(v4318)
  t325 = extract<31:24>(v4318)
  t326 = extract<23:16>(v4318)
  t327 = extract<15:8>(v4318)
  t328 = extract<31:0>(v4368)
  t329 = extract<31:0>(v4441)
  t330 = extract<63:56>(v4349)
  t331 = extract<55:48>(v4349)
  t332 = extract<47:40>(v4349)
  t333 = extract<39:32>(v4349)
  t334 = extract<31:24>(v4349)
  t335 = extract<23:16>(v4349)
  t336 = extract<15:8>(v4349)
  t337 = extract<31:0>(v4526)
  t338 = extract<31:0>(v4668)
  t339 = (v4714 - v4721)
  t340 = extract<63:56>(v4750)
  t341 = extract<55:48>(v4750)
  t342 = extract<47:40>(v4750)
  t343 = extract<39:32>(v4750)
  t344 = extract<31:24>(v4750)
  t345 = extract<23:16>(v4750)
  t346 = extract<15:8>(v4750)
  t347 = extract<63:56>(v4765)
  t348 = extract<55:48>(v4765)
  t349 = extract<47:40>(v4765)
  t350 = extract<39:32>(v4765)
  t351 = extract<31:24>(v4765)
  t352 = extract<23:16>(v4765)
  t353 = extract<15:8>(v4765)
  t354 = extract<63:56>(v4778)
  t355 = extract<55:48>(v4778)
  t356 = extract<47:40>(v4778)
  t357 = extract<39:32>(v4778)
  t358 = extract<31:24>(v4778)
  t359 = extract<23:16>(v4778)
  t360 = extract<15:8>(v4778)
  t361 = extract<63:56>(v4791)
  t362 = extract<55:48>(v4791)
  t363 = extract<47:40>(v4791)
  t364 = extract<39:32>(v4791)
  t365 = extract<31:24>(v4791)
  t366 = extract<23:16>(v4791)
  t367 = extract<15:8>(v4791)
  t368 = (((v4649 == 1) ? 0x1 : 0x0) & 0x1)
  t369 = zext<?>(v4827)
  t370 = (extract<31:0>(v4825) & v4828)
  t371 = extract<63:56>(v4832)
  t372 = extract<55:48>(v4832)
  t373 = extract<47:40>(v4832)
  t374 = extract<39:32>(v4832)
  t375 = extract<31:24>(v4831)
  t376 = extract<23:16>(v4831)
  t377 = extract<15:8>(v4831)
  t378 = extract<31:0>(v4867)
  t379 = extract<63:56>(v4993)
  t380 = extract<55:48>(v4993)
  t381 = extract<47:40>(v4993)
  t382 = extract<39:32>(v4993)
  t383 = extract<31:24>(v4993)
  t384 = extract<23:16>(v4993)
  t385 = extract<15:8>(v4993)
  t386 = extract<63:56>(v4985)
  t387 = extract<55:48>(v4985)
  t388 = extract<47:40>(v4985)
  t389 = extract<39:32>(v4985)
  t390 = extract<31:24>(v4985)
  t391 = extract<23:16>(v4985)
  t392 = extract<15:8>(v4985)
  t393 = extract<31:0>((0x1 + v5052))
  t394 = (v5054 & 0x1ffffff)
  t395 = (extract<31:0>(v5067) + extract<31:0>(v5088))
  t396 = (v5090 & 0x1ffffff)
  t397 = (extract<31:0>(v5136) & extract<31:0>(v5088))
  t398 = (v5138 + extract<31:0>(v5115))
  t399 = extract<63:56>(v5334)
  t400 = extract<55:48>(v5334)
  t401 = extract<47:40>(v5334)
  t402 = extract<39:32>(v5334)
  t403 = extract<31:24>(v5334)
  t404 = extract<23:16>(v5334)
  t405 = extract<15:8>(v5334)
  t406 = extract<63:56>(v5524)
  t407 = extract<55:48>(v5524)
  t408 = extract<47:40>(v5524)
  t409 = extract<39:32>(v5524)
  t410 = extract<31:24>(v5524)
  t411 = extract<23:16>(v5524)
  t412 = extract<15:8>(v5524)
  t413 = extract<63:56>(v5786)
  t414 = extract<55:48>(v5786)
  t415 = extract<47:40>(v5786)
  t416 = extract<39:32>(v5786)
  t417 = extract<31:24>(v5786)
  t418 = extract<23:16>(v5786)
  t419 = extract<15:8>(v5786)
  t420 = extract<63:56>(v6031)
  t421 = extract<55:48>(v6031)
  t422 = extract<47:40>(v6031)
  t423 = extract<39:32>(v6031)
  t424 = extract<31:24>(v6031)
  t425 = extract<23:16>(v6031)
  t426 = extract<15:8>(v6031)
  t427 = extract<63:56>(v6098)
  t428 = extract<55:48>(v6098)
  t429 = extract<47:40>(v6098)
  t430 = extract<39:32>(v6098)
  t431 = extract<31:24>(v6098)
  t432 = extract<23:16>(v6098)
  t433 = extract<15:8>(v6098)
  t434 = extract<63:56>(v6308)
  t435 = extract<55:48>(v6308)
  t436 = extract<47:40>(v6308)
  t437 = extract<39:32>(v6308)
  t438 = extract<31:24>(v6308)
  t439 = extract<23:16>(v6308)
  t440 = extract<15:8>(v6308)
  t441 = extract<63:56>(v6312)
  t442 = extract<55:48>(v6312)
  t443 = extract<47:40>(v6312)
  t444 = extract<39:32>(v6312)
  t445 = extract<31:24>(v6312)
  t446 = extract<23:16>(v6312)
  t447 = extract<15:8>(v6312)
  t448 = extract<63:56>(v6332)
  t449 = extract<55:48>(v6332)
  t450 = extract<47:40>(v6332)
  t451 = extract<39:32>(v6332)
  t452 = extract<31:24>(v6332)
  t453 = extract<23:16>(v6332)
  t454 = extract<15:8>(v6332)
  t455 = extract<63:56>(v6328)
  t456 = extract<55:48>(v6328)
  t457 = extract<47:40>(v6328)
  t458 = extract<39:32>(v6328)
  t459 = extract<31:24>(v6328)
  t460 = extract<23:16>(v6328)
  t461 = extract<15:8>(v6328)
  t462 = extract<63:56>(v6286)
  t463 = extract<55:48>(v6286)
  t464 = extract<47:40>(v6286)
  t465 = extract<39:32>(v6286)
  t466 = extract<31:24>(v6286)
  t467 = extract<23:16>(v6286)
  t468 = extract<15:8>(v6286)
  t469 = extract<63:56>(v6342)
  t470 = extract<55:48>(v6342)
  t471 = extract<47:40>(v6342)
  t472 = extract<39:32>(v6342)
  t473 = extract<31:24>(v6342)
  t474 = extract<23:16>(v6342)
  t475 = extract<15:8>(v6342)
  t476 = extract<63:56>(v6320)
  t477 = extract<55:48>(v6320)
  t478 = extract<47:40>(v6320)
  t479 = extract<39:32>(v6320)
  t480 = extract<31:24>(v6320)
  t481 = extract<23:16>(v6320)
  t482 = extract<15:8>(v6320)
  t483 = extract<7:0>(v6564)
  t484 = (0x2 * extract<7:0>(v6564))
  t485 = (0x3 * extract<7:0>(v6564))
  t486 = (0x4 * extract<7:0>(v6564))
  t487 = (0x5 * extract<7:0>(v6564))
  t488 = (0x6 * extract<7:0>(v6564))
  t489 = (0x7 * extract<7:0>(v6564))
  t490 = (0x8 * extract<7:0>(v6564))
  t491 = (0x9 * extract<7:0>(v6564))
  t492 = (0xa * extract<7:0>(v6564))
  t493 = (0xb * extract<7:0>(v6564))
  t494 = (0xc * extract<7:0>(v6564))
  t495 = (0xd * extract<7:0>(v6564))
  t496 = (0xe * extract<7:0>(v6564))
  t497 = (0xf * extract<7:0>(v6564))
  t498 = (0x10 * extract<7:0>(v6564))
  t499 = (0x11 * extract<7:0>(v6564))
  t500 = (0x12 * extract<7:0>(v6564))
  t501 = (0x13 * extract<7:0>(v6564))
  t502 = (0x14 * extract<7:0>(v6564))
  t503 = (0x15 * extract<7:0>(v6564))
  t504 = (0x16 * extract<7:0>(v6564))
  t505 = (0x17 * extract<7:0>(v6564))
  t506 = (0x18 * extract<7:0>(v6564))
  t507 = (0x19 * extract<7:0>(v6564))
  t508 = (0x1a * extract<7:0>(v6564))
  t509 = (0x1b * extract<7:0>(v6564))
  t510 = (0x1c * extract<7:0>(v6564))
  t511 = (0x1d * extract<7:0>(v6564))
  t512 = (0x1e * extract<7:0>(v6564))
  t513 = (0x1f * extract<7:0>(v6564))
  t514 = (0x20 * extract<7:0>(v6564))
  t515 = (0x21 * extract<7:0>(v6564))
  t516 = (0x22 * extract<7:0>(v6564))
  t517 = (0x23 * extract<7:0>(v6564))
  t518 = (0x24 * extract<7:0>(v6564))
  t519 = (0x25 * extract<7:0>(v6564))
  t520 = (0x26 * extract<7:0>(v6564))
  t521 = (0x27 * extract<7:0>(v6564))
  t522 = (0x28 * extract<7:0>(v6564))
  t523 = (0x29 * extract<7:0>(v6564))
  t524 = (0x2a * extract<7:0>(v6564))
  t525 = (0x2b * extract<7:0>(v6564))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1802110fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dda21c: mov rbp, rsp
    rbp = v2770;

    // 0x180dda226: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180dda22e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180dda236: mov r8, r12
    r8 = v2673;

    // 0x180dda26a: mov r12, rdx
    r12 = v2794;

    // 0x180dda28f: imul rdx, rsi
    rdx = v2873;

    // 0x180dda2a4: mov r10, rdi
    r10 = v2792;

    // 0x180dda2a7: mov r13, rdi
    r13 = v2792;

    // 0x180dda2aa: xor r10, r8
    r10 = v2904;

    // 0x180dda2b1: mov rdx, r10
    rdx = v2917;

    // 0x180dda2bf: mov r9, r10
    r9 = v2917;

    // 0x180dda2d9: mov rbx, rdi
    rbx = v2792;

    // 0x180dda2dc: xor rbx, r10
    rbx = v2974;

    // 0x180dda2e3: mov rdx, rbx
    rdx = v2985;

    // 0x180dda2ea: mov r11, rbx
    r11 = v2985;

    // 0x180dda319: mov r14, rdi
    r14 = v2792;

    // 0x180dda31c: xor r14, rbx
    r14 = v3042;

    // 0x180dda323: mov rdx, r14
    rdx = v3053;

    // 0x180dda32a: mov r10, r14
    r10 = v3053;

    // 0x180dda34e: mov rbx, rdi
    rbx = v2792;

    // 0x180dda351: xor rbx, r11
    rbx = v3112;

    // 0x180dda358: mov rdx, rbx
    rdx = v3123;

    // 0x180dda35f: mov r14, rbx
    r14 = v3123;

    // 0x180dda3a2: mov r11, rdi
    r11 = v2792;

    // 0x180dda3a5: xor r11, r10
    r11 = v3208;

    // 0x180dda3ac: mov rdx, r11
    rdx = v3219;

    // 0x180dda3b3: mov r14, r11
    r14 = v3219;

    // 0x180dda3e1: mov rdi, rax
    rdi = v3284;

    // 0x180dda3f5: mov r10, r13
    r10 = v2908;

    // 0x180dda3f8: xor r10, r11
    r10 = v3304;

    // 0x180dda3ff: mov rdx, r10
    rdx = v3315;

    // 0x180dda40d: mov r9, r10
    r9 = v3315;

    // 0x180dda417: shr r9, cl
    r9 = v3349;

    // 0x180dda427: mov r14, r13
    r14 = v2908;

    // 0x180dda42a: xor r14, rbx
    r14 = v3372;

    // 0x180dda431: mov rdx, r14
    rdx = v3383;

    // 0x180dda438: mov r10, r14
    r10 = v3383;

    // 0x180dda45d: mov rbx, r13
    rbx = v2908;

    // 0x180dda460: xor rbx, r11
    rbx = v3438;

    // 0x180dda467: mov rdx, rbx
    rdx = v3449;

    // 0x180dda46e: mov r14, rbx
    r14 = v3449;

    // 0x180dda4b9: sub r9, r8
    r9 = v3544;

    // 0x180dda4bc: imul r9, rdi
    r9 = v3546;

    // 0x180dda4d7: mov r11, r13
    r11 = v2908;

    // 0x180dda4da: xor r11, rsi
    r11 = v3574;

    // 0x180dda4e1: mov rdx, r11
    rdx = v3596;

    // 0x180dda4e8: mov r14, r11
    r14 = v3596;

    // 0x180dda519: mov rbx, rdx
    rbx = v3663;

    // 0x180dda52a: mov r11, r13
    r11 = v2908;

    // 0x180dda52d: xor r11, rsi
    r11 = v3683;

    // 0x180dda534: mov rdx, r11
    rdx = v3694;

    // 0x180dda53b: mov rdi, r11
    rdi = v3694;

    // 0x180dda559: add r9, r8
    r9 = v3554;

    // 0x180dda55c: mov rax, rdi
    rax = v3738;

    // 0x180dda582: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x180dda586: mov rax, qword ptr [rax + 0x120]
    rax = v2058;

    // 0x180dda59b: mov r11, rax
    r11 = v3807;

    // 0x180dda59e: mov rdi, rax
    rdi = v3807;

    // 0x180dda5a1: xor r11, r10
    r11 = t1;

    // 0x180dda5a4: imul r11, r10
    r11 = t2;

    // 0x180dda5a8: mov rdx, r11
    rdx = v3824;

    // 0x180dda5ab: shr rdx, 0x3c
    rdx = t3;

    // 0x180dda5b6: mov r8, r11
    r8 = v3824;

    // 0x180dda5bb: shr r8, cl
    r8 = t4;

    // 0x180dda5be: mov ecx, edx
    rcx = t5;

    // 0x180dda5c0: shr r8, cl
    r8 = t6;

    // 0x180dda5c3: add r14, r9
    r14 = v3756;

    // 0x180dda5c6: xor r8, r11
    r8 = t7;

    // 0x180dda5c9: imul r8, r10
    r8 = t8;

    // 0x180dda5d7: mov r10, rdi
    r10 = v3815;

    // 0x180dda5da: xor r10, r9
    r10 = t9;

    // 0x180dda5dd: imul r10, r9
    r10 = t10;

    // 0x180dda5e1: mov rdx, r10
    rdx = v3905;

    // 0x180dda5e4: shr rdx, 0x3c
    rdx = t11;

    // 0x180dda5e8: mov r11, r10
    r11 = v3905;

    // 0x180dda5ed: shr r11, cl
    r11 = t12;

    // 0x180dda5f0: mov ecx, edx
    rcx = t13;

    // 0x180dda5f2: shr r11, cl
    r11 = t14;

    // 0x180dda5f5: xor r11, r10
    r11 = t15;

    // 0x180dda5f8: imul r11, r9
    r11 = t16;

    // 0x180dda5fc: xor r11, r8
    r11 = t17;

    // 0x180dda609: xor r9, r11
    r9 = t18;

    // 0x180dda616: mov r11, rdi
    r11 = v3815;

    // 0x180dda619: xor r11, r10
    r11 = t19;

    // 0x180dda61c: imul r11, r10
    r11 = t20;

    // 0x180dda620: mov rdx, r11
    rdx = v3977;

    // 0x180dda623: shr rdx, 0x3c
    rdx = t21;

    // 0x180dda627: mov rbx, r11
    rbx = v3977;

    // 0x180dda62c: shr rbx, cl
    rbx = t22;

    // 0x180dda62f: mov ecx, edx
    rcx = t23;

    // 0x180dda631: shr rbx, cl
    rbx = t24;

    // 0x180dda634: xor rbx, r11
    rbx = t25;

    // 0x180dda637: imul rbx, r10
    rbx = t26;

    // 0x180dda63b: xor rbx, r8
    rbx = t27;

    // 0x180dda648: xor rcx, rbx
    rcx = t28;

    // 0x180dda668: imul r10, rdx
    r10 = v4062;

    // 0x180dda66c: mov r13, r10
    r13 = v4081;

    // 0x180dda673: or rcx, r9
    rcx = t29;

    // 0x180dda676: sete bl
    rbx = t30;

    // 0x180dda683: mov r10, rdi
    r10 = v3815;

    // 0x180dda686: mov r15, rdi
    r15 = v3815;

    // 0x180dda690: xor r10, r9
    r10 = t31;

    // 0x180dda693: imul r10, r9
    r10 = t32;

    // 0x180dda697: mov rdx, r10
    rdx = v4131;

    // 0x180dda69a: shr rdx, 0x3c
    rdx = t33;

    // 0x180dda69e: mov r11, r10
    r11 = v4131;

    // 0x180dda6a3: shr r11, cl
    r11 = t34;

    // 0x180dda6a6: mov ecx, edx
    rcx = t35;

    // 0x180dda6a8: shr r11, cl
    r11 = t36;

    // 0x180dda6ab: xor r11, r10
    r11 = t37;

    // 0x180dda6ae: imul r11, r9
    r11 = t38;

    // 0x180dda6b2: and sil, bl
    rsi = t39;

    // 0x180dda6b5: xor r11, r8
    r11 = t40;

    // 0x180dda6ca: sete dl
    rdx = t41;

    // 0x180dda6cd: movzx ecx, sil
    rcx = t42;

    // 0x180dda6d1: and edx, ecx
    rdx = t43;

    // 0x180dda6d3: mov rdi, rdx
    rdi = v4209;

    // 0x180dda6e4: mov r9, r15
    r9 = v4111;

    // 0x180dda6e7: xor r9, rsi
    r9 = t44;

    // 0x180dda6ea: imul r9, rsi
    r9 = t45;

    // 0x180dda6ee: mov rdx, r9
    rdx = v4240;

    // 0x180dda6f1: shr rdx, 0x3c
    rdx = t46;

    // 0x180dda6f5: mov r10, r9
    r10 = v4240;

    // 0x180dda6fa: shr r10, cl
    r10 = t47;

    // 0x180dda6fd: mov ecx, edx
    rcx = t48;

    // 0x180dda6ff: shr r10, cl
    r10 = t49;

    // 0x180dda702: xor r10, r9
    r10 = t50;

    // 0x180dda705: imul r10, rsi
    r10 = t51;

    // 0x180dda709: xor r10, r8
    r10 = t52;

    // 0x180dda70c: sub r10, r14
    r10 = t53;

    // 0x180dda70f: sub r10, r13
    r10 = t54;

    // 0x180dda71c: add r13, r10
    r13 = t55;

    // 0x180dda71f: imul r13, rdi
    r13 = t56;

    // 0x180dda738: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2673;

    // 0x180dda73c: mov r11, qword ptr [rbx + 8]
    r11 = v2059;

    // 0x180dda74a: mov r9, r11
    r9 = v4349;

    // 0x180dda74d: xor r9, r8
    r9 = t57;

    // 0x180dda750: imul r9, r8
    r9 = t58;

    // 0x180dda754: mov rdx, r9
    rdx = v4362;

    // 0x180dda757: shr rdx, 0x3c
    rdx = t59;

    // 0x180dda76a: mov rsi, r9
    rsi = v4362;

    // 0x180dda76f: shr rsi, cl
    rsi = t60;

    // 0x180dda772: mov ecx, edx
    rcx = t61;

    // 0x180dda774: shr rsi, cl
    rsi = t62;

    // 0x180dda781: mov r15, r11
    r15 = v4349;

    // 0x180dda784: xor r15, r10
    r15 = t63;

    // 0x180dda787: imul r15, r10
    r15 = t64;

    // 0x180dda78b: mov rdx, r15
    rdx = v4435;

    // 0x180dda78e: shr rdx, 0x3c
    rdx = t65;

    // 0x180dda792: mov r14, r15
    r14 = v4435;

    // 0x180dda797: shr r14, cl
    r14 = t66;

    // 0x180dda79a: mov ecx, edx
    rcx = t67;

    // 0x180dda79c: shr r14, cl
    r14 = t68;

    // 0x180dda79f: xor rsi, r9
    rsi = t69;

    // 0x180dda7a2: imul rsi, r8
    rsi = t70;

    // 0x180dda7a6: xor r14, r15
    r14 = t71;

    // 0x180dda7a9: imul r14, r10
    r14 = t72;

    // 0x180dda7ad: xor rsi, r14
    rsi = t73;

    // 0x180dda7ba: mov r9, r11
    r9 = v4349;

    // 0x180dda7c1: xor r9, r8
    r9 = t74;

    // 0x180dda7c4: imul r9, r8
    r9 = t75;

    // 0x180dda7c8: mov rdx, r9
    rdx = v4520;

    // 0x180dda7cb: shr rdx, 0x3c
    rdx = t76;

    // 0x180dda7cf: mov r10, r9
    r10 = v4520;

    // 0x180dda7d8: shr r10, cl
    r10 = t77;

    // 0x180dda7db: mov ecx, edx
    rcx = t78;

    // 0x180dda7dd: shr r10, cl
    r10 = t79;

    // 0x180dda7ea: xor rcx, rsi
    rcx = t80;

    // 0x180dda7ed: xor r10, r9
    r10 = t81;

    // 0x180dda7f0: imul r10, r8
    r10 = t82;

    // 0x180dda7f4: xor r10, r14
    r10 = t83;

    // 0x180dda801: xor rdx, r10
    rdx = t84;

    // 0x180dda80d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4081;

    // 0x180dda811: lea r12, [r8 + r13]
    r12 = t85;

    // 0x180dda815: add r12, qword ptr [rbp - 0x18]
    r12 = t86;

    // 0x180dda823: sub r15, r12
    r15 = t87;

    // 0x180dda831: imul r15, rsi
    r15 = v4619;

    // 0x180dda835: or rdx, rcx
    rdx = t88;

    // 0x180dda838: sete r10b
    r10 = t89;

    // 0x180dda846: xor r11, rsi
    r11 = t90;

    // 0x180dda849: imul r11, rsi
    r11 = t91;

    // 0x180dda84d: mov rdx, r11
    rdx = v4662;

    // 0x180dda850: shr rdx, 0x3c
    rdx = t92;

    // 0x180dda854: mov r9, r11
    r9 = v4662;

    // 0x180dda859: shr r9, cl
    r9 = t93;

    // 0x180dda85c: mov ecx, edx
    rcx = t94;

    // 0x180dda85e: shr r9, cl
    r9 = t95;

    // 0x180dda861: xor r9, r11
    r9 = t96;

    // 0x180dda864: imul r9, rsi
    r9 = t97;

    // 0x180dda868: and r10b, al
    r10 = t98;

    // 0x180dda86b: xor r9, r14
    r9 = t99;

    // 0x180dda87b: mov r8, rbx
    r8 = v4347;

    // 0x180dda87e: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x180dda885: mov r13, qword ptr [rbx + 0x38]
    r13 = v2050;

    // 0x180dda889: mov r9, qword ptr [rbx + 0x78]
    r9 = v2048;

    // 0x180dda88d: mov rcx, qword ptr [rbx + 0x80]
    rcx = v2049;

    // 0x180dda89b: mov rbx, qword ptr [rbx + 0xb8]
    rbx = v2054;

    // 0x180dda8a2: mov rcx, qword ptr [r8 + 0xc8]
    rcx = v2051;

    // 0x180dda8b0: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2247;

    // 0x180dda8be: mov rcx, qword ptr [r8 + 0x138]
    rcx = v2053;

    // 0x180dda8c9: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2234;

    // 0x180dda8d7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2885;

    // 0x180dda8db: mov r11, qword ptr [rbp - 0x60]
    r11 = v2908;

    // 0x180dda8e8: sete dil
    rdi = t100;

    // 0x180dda8ec: movzx ecx, r10b
    rcx = t101;

    // 0x180dda8f0: and edi, ecx
    rdi = t102;

    // 0x180dda900: mov rax, qword ptr [rbp - 0x70]
    rax = v4349;

    // 0x180dda904: xor rax, r10
    rax = t103;

    // 0x180dda907: imul rax, r10
    rax = t104;

    // 0x180dda90b: mov rdx, rax
    rdx = v4861;

    // 0x180dda90e: shr rdx, 0x3c
    rdx = t105;

    // 0x180dda912: mov r11, rax
    r11 = v4861;

    // 0x180dda915: mov cl, byte ptr [rbp - 1]
    rcx = t106;

    // 0x180dda918: shr r11, cl
    r11 = t107;

    // 0x180dda91b: mov ecx, edx
    rcx = t108;

    // 0x180dda91d: shr r11, cl
    r11 = t109;

    // 0x180dda920: xor r11, rax
    r11 = t110;

    // 0x180dda923: imul r11, r10
    r11 = t111;

    // 0x180dda927: xor r11, r14
    r11 = t112;

    // 0x180dda92a: sub r11, qword ptr [rbp - 0x18]
    r11 = t113;

    // 0x180dda92e: sub r11, qword ptr [rbp - 0x10]
    r11 = t114;

    // 0x180dda932: sub r11, qword ptr [rbp - 0x80]
    r11 = t115;

    // 0x180dda936: sub r11, r15
    r11 = t116;

    // 0x180dda943: add rax, r11
    rax = t117;

    // 0x180dda946: add r12, qword ptr [rbp - 0x20]
    r12 = t118;

    // 0x180dda94a: add r12, r15
    r12 = t119;

    // 0x180dda957: add rcx, r12
    rcx = t120;

    // 0x180dda95a: imul rax, rdi
    rax = t121;

    // 0x180dda95e: add rcx, rax
    rcx = t122;

    // 0x180dda961: add rsi, rcx
    rsi = t123;

    // 0x180dda972: mov r14, qword ptr [rbp - 0x48]
    r14 = v2849;

    // 0x180dda988: mov rax, qword ptr [rbp - 0x98]
    rax = v3815;

    // 0x180dda98f: lea r10d, [rax + 1]
    r10 = t124;

    // 0x180dda993: and r10d, 0x1ffffff
    r10 = t125;

    // 0x180dda99a: mov rdx, rax
    rdx = v5052;

    // 0x180dda99d: shr rdx, 0x19
    rdx = t126;

    // 0x180dda9a6: sete dil
    rdi = t127;

    // 0x180dda9aa: add edx, edi
    rdx = t128;

    // 0x180dda9ac: mov r11, rdx
    r11 = v5091;

    // 0x180dda9af: shl r11, 0x19
    r11 = t129;

    // 0x180dda9b3: or r10, r11
    r10 = t130;

    // 0x180dda9b6: shr rax, 0x32
    rax = t131;

    // 0x180dda9c3: sete r11b
    r11 = t132;

    // 0x180dda9c7: and r11d, edi
    r11 = t133;

    // 0x180dda9ca: add r11d, eax
    r11 = t134;

    // 0x180dda9d7: and rdx, r10
    rdx = t135;

    // 0x180dda9da: shl r11, 0x32
    r11 = t136;

    // 0x180dda9de: or rdx, r11
    rdx = t137;

    // 0x180dda9e1: sub r13, rdx
    r13 = t138;

    // 0x180dda9e4: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3284;

    // 0x180dda9eb: mov rdi, r12
    rdi = v5186;

    // 0x180dda9f2: add rdx, rdi
    rdx = v5171;

    // 0x180dda9f5: sub rbx, rdx
    rbx = t139;

    // 0x180dda9f8: mov rax, qword ptr [rbp - 0x28]
    rax = v3511;

    // 0x180dda9fc: imul rbx, rax
    rbx = v5202;

    // 0x180ddaa00: add rdi, rbx
    rdi = v5212;

    // 0x180ddaa03: sub r13, rdi
    r13 = t140;

    // 0x180ddaa06: mov r15, qword ptr [rbp - 0x60]
    r15 = v2908;

    // 0x180ddaa0a: mov rdi, r15
    rdi = v5232;

    // 0x180ddaa0d: sub rdi, rdx
    rdi = t141;

    // 0x180ddaa10: sub rdi, rbx
    rdi = t142;

    // 0x180ddaa13: add rbx, rdx
    rbx = t143;

    // 0x180ddaa16: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3663;

    // 0x180ddaa1a: or rdx, qword ptr [rbp - 0x40]
    rdx = v4047;

    // 0x180ddaa1e: or rdx, qword ptr [rbp - 0x68]
    rdx = t144;

    // 0x180ddaa22: mov r10, r13
    r10 = v5224;

    // 0x180ddaa25: imul r10, rdx
    r10 = t145;

    // 0x180ddaa29: sub rdi, r10
    rdi = t146;

    // 0x180ddaa2c: sub r13, r10
    r13 = t147;

    // 0x180ddaa2f: add rbx, r10
    rbx = t148;

    // 0x180ddaa32: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4627;

    // 0x180ddaa39: imul rdi, rcx
    rdi = v5282;

    // 0x180ddaa3d: sub r13, rdi
    r13 = t149;

    // 0x180ddaa40: add rbx, rdi
    rbx = t150;

    // 0x180ddaa43: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4832;

    // 0x180ddaa47: imul r13, rsi
    r13 = t151;

    // 0x180ddaa4b: add rbx, r13
    rbx = t152;

    // 0x180ddaa4e: mov r13, qword ptr [rbp - 0x30]
    r13 = v2673;

    // 0x180ddaa56: sub r9, r15
    r9 = v4748;

    // 0x180ddaa59: mov rdi, r12
    rdi = v5186;

    // 0x180ddaa71: sub rbx, r11
    rbx = v5371;

    // 0x180ddaa81: imul r10, rax
    r10 = v5390;

    // 0x180ddaa85: add rdi, r10
    rdi = v5398;

    // 0x180ddaa88: sub r9, rdi
    r9 = t153;

    // 0x180ddaaa5: mov rax, qword ptr [rbp - 0x50]
    rax = v4791;

    // 0x180ddaaa9: xor rbx, rax
    rbx = t154;

    // 0x180ddaaac: sub rbx, r11
    rbx = v5439;

    // 0x180ddaaaf: sub rbx, r10
    rbx = t155;

    // 0x180ddaab2: add r10, r11
    r10 = v5398;

    // 0x180ddaab5: mov rdi, r9
    rdi = v5410;

    // 0x180ddaab8: imul rdi, rdx
    rdi = t156;

    // 0x180ddaabc: sub rbx, rdi
    rbx = t157;

    // 0x180ddaabf: sub r9, rdi
    r9 = t158;

    // 0x180ddaac2: add r10, rdi
    r10 = t159;

    // 0x180ddaac5: imul rbx, rcx
    rbx = v5476;

    // 0x180ddaac9: sub r9, rbx
    r9 = t160;

    // 0x180ddaacc: add r10, rbx
    r10 = t161;

    // 0x180ddaacf: imul r9, rsi
    r9 = t162;

    // 0x180ddaad3: add r10, r9
    r10 = t163;

    // 0x180ddaadb: mov rbx, r15
    rbx = v5232;

    // 0x180ddaae4: mov r11, r15
    r11 = v5232;

    // 0x180ddaaff: mov r15, rbx
    r15 = v5570;

    // 0x180ddab09: mov r11, r15
    r11 = v5577;

    // 0x180ddab16: mov rbx, r11
    rbx = v5597;

    // 0x180ddab19: mov r8, qword ptr [rbp - 0x88]
    r8 = v4750;

    // 0x180ddab20: sub r8, rax
    r8 = t164;

    // 0x180ddab23: mov r11, r12
    r11 = v5186;

    // 0x180ddab3f: lea r9, [r11 + rax]
    r9 = v5437;

    // 0x180ddab43: sub rdi, r9
    rdi = t165;

    // 0x180ddab46: add rdi, rbx
    rdi = v5668;

    // 0x180ddab49: mov r10, qword ptr [rbp - 0x28]
    r10 = v3511;

    // 0x180ddab4d: imul rdi, r10
    rdi = v5676;

    // 0x180ddab51: add r11, rdi
    r11 = v5686;

    // 0x180ddab54: sub r8, r11
    r8 = t166;

    // 0x180ddab57: mov rax, qword ptr [rbp - 0xa0]
    rax = v4778;

    // 0x180ddab5e: sub rax, r9
    rax = t167;

    // 0x180ddab61: add r9, rdi
    r9 = t168;

    // 0x180ddab64: sub rax, rdi
    rax = t169;

    // 0x180ddab67: imul rdx, r8
    rdx = t170;

    // 0x180ddab6b: add r9, rdx
    r9 = t171;

    // 0x180ddab6e: sub rax, rdx
    rax = t172;

    // 0x180ddab71: sub r8, rdx
    r8 = t173;

    // 0x180ddab74: imul rax, rcx
    rax = v5744;

    // 0x180ddab78: add r9, rax
    r9 = t174;

    // 0x180ddab7b: sub r8, rax
    r8 = t175;

    // 0x180ddab7e: imul r8, rsi
    r8 = t176;

    // 0x180ddab82: mov rdi, rsi
    rdi = v5328;

    // 0x180ddab85: add r8, r9
    r8 = t177;

    // 0x180ddabc2: add rsi, r8
    rsi = v5830;

    // 0x180ddabc5: imul rsi, r10
    rsi = v5832;

    // 0x180ddabeb: mov r15, qword ptr [rbp - 0x58]
    r15 = v3663;

    // 0x180ddabf3: sub r8, r12
    r8 = v5861;

    // 0x180ddac03: mov rax, qword ptr [rbp - 0x40]
    rax = v4047;

    // 0x180ddac07: imul r11, rax
    r11 = v5895;

    // 0x180ddac11: mov r13, qword ptr [rbp - 0x68]
    r13 = v4209;

    // 0x180ddac15: imul r9, r13
    r9 = t178;

    // 0x180ddac19: sub r8, r9
    r8 = t179;

    // 0x180ddac26: add rbx, r8
    rbx = t180;

    // 0x180ddac29: imul rbx, rcx
    rbx = v5941;

    // 0x180ddac43: or rcx, rdi
    rcx = t181;

    // 0x180ddac46: or r15, r13
    r15 = v5925;

    // 0x180ddac49: or r15, rcx
    r15 = t182;

    // 0x180ddac4c: mov r10, qword ptr [rbp - 0x50]
    r10 = v4791;

    // 0x180ddac50: xor rdx, r10
    rdx = t183;

    // 0x180ddac53: mov rax, qword ptr [rbp - 0xa8]
    rax = v4765;

    // 0x180ddac5a: sub rax, rdx
    rax = t184;

    // 0x180ddac5d: imul r15, rax
    r15 = t185;

    // 0x180ddac61: add r15, rdx
    r15 = t186;

    // 0x180ddac64: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x180ddac7a: or rax, rdi
    rax = t187;

    // 0x180ddac7d: or rax, r13
    rax = t188;

    // 0x180ddac8a: imul rcx, rax
    rcx = t189;

    // 0x180ddac98: add rax, rcx
    rax = t190;

    // 0x180ddac9b: imul rax, r10
    rax = t191;

    // 0x180ddac9f: mov r14, rdx
    r14 = v6039;

    // 0x180ddacb3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3738;

    // 0x180ddacbd: imul rax, qword ptr [rbp - 0x40]
    rax = v6119;

    // 0x180ddacc6: mov rdx, rcx
    rdx = v6131;

    // 0x180ddace0: sub r8, rbx
    r8 = t192;

    // 0x180ddaced: add rax, r8
    rax = t193;

    // 0x180ddacf0: imul rax, rdi
    rax = t194;

    // 0x180ddacf4: add rsi, qword ptr [rbp - 0x28]
    rsi = v5840;

    // 0x180ddacf8: add rsi, r12
    rsi = v6192;

    // 0x180ddacfe: add rsi, r9
    rsi = t195;

    // 0x180ddad01: add rsi, rbx
    rsi = t196;

    // 0x180ddad04: add rsi, rax
    rsi = t197;

    // 0x180ddad11: add rax, rsi
    rax = t198;

    // 0x180ddad14: add rax, qword ptr [rbp - 0x18]
    rax = t199;

    // 0x180ddad18: mov r12, r14
    r12 = v6102;

    // 0x180ddad22: pop rbp
    rbp = v2057;

    // 0x1803fe821: mov rsp, r12
    rsp = v6258;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5334;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5524;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5786;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6031;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6098;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fd39: mov rbx, r8
    rbx = v6292;

    // 0x18000fd3c: mov rdi, rdx
    rdi = v6302;

    // 0x18000fd3f: mov rsi, rcx
    rsi = v6300;

    // 0x18000fd4c: mov rdx, rcx
    rdx = v6300;

    // 0x18000fd4f: imul rdx, rax
    rdx = t200;

    // 0x18000fd53: mov r14, rdx
    r14 = v6478;

    // 0x18000fd56: shr r14, 0x20
    r14 = t201;

    // 0x18000fd5a: mov rcx, rdx
    rcx = v6478;

    // 0x18000fd5d: shr rcx, 0x3c
    rcx = t202;

    // 0x18000fd61: shr r14, cl
    r14 = t203;

    // 0x18000fd64: xor r14, rdx
    r14 = t204;

    // 0x18000fd67: imul r14, rax
    r14 = t205;

    // 0x18000fd6b: xor r14, rsi
    r14 = t206;

    // 0x18000fd78: imul rax, r14
    rax = t207;

    // 0x18000fd86: xor r9, rsi
    r9 = t208;

    // 0x18000fd89: xor r9, rax
    r9 = t209;

    // 0x18000fd96: imul rax, r14
    rax = t210;

    // 0x18000fda4: xor r8, rax
    r8 = t211;

    // 0x18000fdb1: imul rax, r14
    rax = t212;

    // 0x18000fdbc: sub r10, rax
    r10 = t213;

    // 0x18000fdbf: lea rdx, [rsp + 0xc0]
    rdx = 0x7fff001feeb0;

    // 0x18000fdc7: mov rcx, rbx
    rcx = v6468;

    // 0x18000fdca: call r10
    rsp = 0x7fff001fede8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee7f = t221;
    *(uint8_t*)0x7fff001fee7e = t222;
    *(uint8_t*)0x7fff001fee7d = t223;
    *(uint8_t*)0x7fff001fee7c = t224;
    *(uint8_t*)0x7fff001fee7b = t225;
    *(uint8_t*)0x7fff001fee7a = t226;
    *(uint8_t*)0x7fff001fee79 = t227;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001feebf = t235;
    *(uint8_t*)0x7fff001feebe = t236;
    *(uint8_t*)0x7fff001feebd = t237;
    *(uint8_t*)0x7fff001feebc = t238;
    *(uint8_t*)0x7fff001feebb = t239;
    *(uint8_t*)0x7fff001feeba = t240;
    *(uint8_t*)0x7fff001feeb9 = t241;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t242;
    *(uint8_t*)0x7fff001feec6 = t243;
    *(uint8_t*)0x7fff001feec5 = t244;
    *(uint8_t*)0x7fff001feec4 = t245;
    *(uint8_t*)0x7fff001feec3 = t246;
    *(uint8_t*)0x7fff001feec2 = t247;
    *(uint8_t*)0x7fff001feec1 = t248;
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
    *(uint8_t*)0x7fff001feee7 = t249;
    *(uint8_t*)0x7fff001feee6 = t250;
    *(uint8_t*)0x7fff001feee5 = t251;
    *(uint8_t*)0x7fff001feee4 = t252;
    *(uint8_t*)0x7fff001feee3 = t253;
    *(uint8_t*)0x7fff001feee2 = t254;
    *(uint8_t*)0x7fff001feee1 = t255;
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
    *(uint8_t*)0x7fff001feeff = t256;
    *(uint8_t*)0x7fff001feefe = t257;
    *(uint8_t*)0x7fff001feefd = t258;
    *(uint8_t*)0x7fff001feefc = t259;
    *(uint8_t*)0x7fff001feefb = t260;
    *(uint8_t*)0x7fff001feefa = t261;
    *(uint8_t*)0x7fff001feef9 = t262;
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
    *(uint8_t*)0x7fff001fef0f = t263;
    *(uint8_t*)0x7fff001fef0e = t264;
    *(uint8_t*)0x7fff001fef0d = t265;
    *(uint8_t*)0x7fff001fef0c = t266;
    *(uint8_t*)0x7fff001fef0b = t267;
    *(uint8_t*)0x7fff001fef0a = t268;
    *(uint8_t*)0x7fff001fef09 = t269;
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
    *(uint8_t*)0x7fff001fef37 = t270;
    *(uint8_t*)0x7fff001fef36 = t271;
    *(uint8_t*)0x7fff001fef35 = t272;
    *(uint8_t*)0x7fff001fef34 = t273;
    *(uint8_t*)0x7fff001fef33 = t274;
    *(uint8_t*)0x7fff001fef32 = t275;
    *(uint8_t*)0x7fff001fef31 = t276;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t277;
    *(uint8_t*)0x7fff001fef66 = t278;
    *(uint8_t*)0x7fff001fef65 = t279;
    *(uint8_t*)0x7fff001fef64 = t280;
    *(uint8_t*)0x7fff001fef63 = t281;
    *(uint8_t*)0x7fff001fef62 = t282;
    *(uint8_t*)0x7fff001fef61 = t283;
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
    *(uint8_t*)0x7fff001fef7f = t284;
    *(uint8_t*)0x7fff001fef7e = t285;
    *(uint8_t*)0x7fff001fef7d = t286;
    *(uint8_t*)0x7fff001fef7c = t287;
    *(uint8_t*)0x7fff001fef7b = t288;
    *(uint8_t*)0x7fff001fef7a = t289;
    *(uint8_t*)0x7fff001fef79 = t290;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t291;
    *(uint8_t*)0x7fff001fefbe = t292;
    *(uint8_t*)0x7fff001fefbd = t293;
    *(uint8_t*)0x7fff001fefbc = t294;
    *(uint8_t*)0x7fff001fefbb = t295;
    *(uint8_t*)0x7fff001fefba = t296;
    *(uint8_t*)0x7fff001fefb9 = t297;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d0fcc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021110d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021111e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180dda21b: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dda239: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x180dda254: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9d847b7d7549968b;

    // 0x180dda257: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180dda267: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9d847b7d7549968c;

    // 0x180dda296: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x9c;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x16;
    *(uint8_t*)0x7fff001fedfc = 0x9a;
    *(uint8_t*)0x7fff001fedfb = 0x7c;
    *(uint8_t*)0x7fff001fedfa = 0xf8;
    *(uint8_t*)0x7fff001fedf9 = 0x93;
    *(uint64_t*)0x7fff001fedf8 = v2885;

    // 0x180dda3d4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x996de559f1e222c6;

    // 0x180dda3e4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3284;

    // 0x180dda497: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3511;

    // 0x180dda4d3: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2908;

    // 0x180dda509: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4d65a09d79d4887f;

    // 0x180dda51c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3663;

    // 0x180dda552: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x4a;
    *(uint8_t*)0x7fff001fed7e = 0x3;
    *(uint8_t*)0x7fff001fed7d = 0x91;
    *(uint8_t*)0x7fff001fed7c = 0x50;
    *(uint8_t*)0x7fff001fed7b = 0x78;
    *(uint8_t*)0x7fff001fed7a = 0x8a;
    *(uint8_t*)0x7fff001fed79 = 0x7b;
    *(uint64_t*)0x7fff001fed78 = v3738;

    // 0x180dda57f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6beae4c295be5e00;

    // 0x180dda5be: mov ecx, edx
    *(bytes<0>*)<sym> = t298;

    // 0x180dda5f0: mov ecx, edx
    *(bytes<0>*)<sym> = t299;

    // 0x180dda62f: mov ecx, edx
    *(bytes<0>*)<sym> = t300;

    // 0x180dda653: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4047;

    // 0x180dda664: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3875;

    // 0x180dda66f: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x3c;
    *(uint8_t*)0x7fff001fee26 = 0xd8;
    *(uint8_t*)0x7fff001fee25 = 0xbe;
    *(uint8_t*)0x7fff001fee24 = 0x6d;
    *(uint8_t*)0x7fff001fee23 = 0x6e;
    *(uint8_t*)0x7fff001fee22 = 0xaa;
    *(uint8_t*)0x7fff001fee21 = 0x95;
    *(uint64_t*)0x7fff001fee20 = v4081;

    // 0x180dda689: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t301;
    *(uint8_t*)0x7fff001fed9e = t302;
    *(uint8_t*)0x7fff001fed9d = t303;
    *(uint8_t*)0x7fff001fed9c = t304;
    *(uint8_t*)0x7fff001fed9b = t305;
    *(uint8_t*)0x7fff001fed9a = t306;
    *(uint8_t*)0x7fff001fed99 = t307;
    *(uint64_t*)0x7fff001fed98 = v3815;

    // 0x180dda6a6: mov ecx, edx
    *(bytes<0>*)<sym> = t308;

    // 0x180dda6c2: cmp r11, rcx
    *(bytes<0>*)<sym> = t309;

    // 0x180dda6cd: movzx ecx, sil
    *(bytes<0>*)<sym> = t310;
    *(bytes<0>*)<sym> = t311;

    // 0x180dda6d1: and edx, ecx
    *(bytes<0>*)<sym> = t312;

    // 0x180dda6d6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t313;
    *(uint8_t*)0x7fff001fedce = t314;
    *(uint8_t*)0x7fff001fedcd = t315;
    *(uint8_t*)0x7fff001fedcc = t316;
    *(uint8_t*)0x7fff001fedcb = t317;
    *(uint8_t*)0x7fff001fedca = t318;
    *(uint8_t*)0x7fff001fedc9 = t319;
    *(uint64_t*)0x7fff001fedc8 = v4209;

    // 0x180dda6fd: mov ecx, edx
    *(bytes<0>*)<sym> = t320;

    // 0x180dda723: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t321;
    *(uint8_t*)0x7fff001fedb6 = t322;
    *(uint8_t*)0x7fff001fedb5 = t323;
    *(uint8_t*)0x7fff001fedb4 = t324;
    *(uint8_t*)0x7fff001fedb3 = t325;
    *(uint8_t*)0x7fff001fedb2 = t326;
    *(uint8_t*)0x7fff001fedb1 = t327;
    *(uint64_t*)0x7fff001fedb0 = v4318;

    // 0x180dda731: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4829ea37dd05c9b0;

    // 0x180dda75e: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2849;

    // 0x180dda772: mov ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x180dda79a: mov ecx, edx
    *(bytes<0>*)<sym> = t329;

    // 0x180dda7bd: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t330;
    *(uint8_t*)0x7fff001fedc6 = t331;
    *(uint8_t*)0x7fff001fedc5 = t332;
    *(uint8_t*)0x7fff001fedc4 = t333;
    *(uint8_t*)0x7fff001fedc3 = t334;
    *(uint8_t*)0x7fff001fedc2 = t335;
    *(uint8_t*)0x7fff001fedc1 = t336;
    *(uint64_t*)0x7fff001fedc0 = v4349;

    // 0x180dda7d4: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x180dda7db: mov ecx, edx
    *(bytes<0>*)<sym> = t337;

    // 0x180dda82a: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4627;

    // 0x180dda85c: mov ecx, edx
    *(bytes<0>*)<sym> = t338;

    // 0x180dda878: cmp r9, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x180dda881: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x47;
    *(uint8_t*)0x7fff001fee16 = 0xb3;
    *(uint8_t*)0x7fff001fee15 = 0x26;
    *(uint8_t*)0x7fff001fee14 = 0xc8;
    *(uint8_t*)0x7fff001fee13 = 0x18;
    *(uint8_t*)0x7fff001fee12 = 0x43;
    *(uint8_t*)0x7fff001fee11 = 0xb8;
    *(uint64_t*)0x7fff001fee10 = v4733;

    // 0x180dda894: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t340;
    *(uint8_t*)0x7fff001fedae = t341;
    *(uint8_t*)0x7fff001fedad = t342;
    *(uint8_t*)0x7fff001fedac = t343;
    *(uint8_t*)0x7fff001fedab = t344;
    *(uint8_t*)0x7fff001fedaa = t345;
    *(uint8_t*)0x7fff001feda9 = t346;
    *(uint64_t*)0x7fff001feda8 = v4750;

    // 0x180dda8a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t347;
    *(uint8_t*)0x7fff001fed8e = t348;
    *(uint8_t*)0x7fff001fed8d = t349;
    *(uint8_t*)0x7fff001fed8c = t350;
    *(uint8_t*)0x7fff001fed8b = t351;
    *(uint8_t*)0x7fff001fed8a = t352;
    *(uint8_t*)0x7fff001fed89 = t353;
    *(uint64_t*)0x7fff001fed88 = v4765;

    // 0x180dda8b7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t354;
    *(uint8_t*)0x7fff001fed96 = t355;
    *(uint8_t*)0x7fff001fed95 = t356;
    *(uint8_t*)0x7fff001fed94 = t357;
    *(uint8_t*)0x7fff001fed93 = t358;
    *(uint8_t*)0x7fff001fed92 = t359;
    *(uint8_t*)0x7fff001fed91 = t360;
    *(uint64_t*)0x7fff001fed90 = v4778;

    // 0x180dda8c5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t361;
    *(uint8_t*)0x7fff001fede6 = t362;
    *(uint8_t*)0x7fff001fede5 = t363;
    *(uint8_t*)0x7fff001fede4 = t364;
    *(uint8_t*)0x7fff001fede3 = t365;
    *(uint8_t*)0x7fff001fede2 = t366;
    *(uint8_t*)0x7fff001fede1 = t367;
    *(uint64_t*)0x7fff001fede0 = v4791;

    // 0x180dda8df: mov qword ptr [rcx + rdx], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4810;

    // 0x180dda8ec: movzx ecx, r10b
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x180dda8f0: and edi, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x180dda8f2: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t371;
    *(uint8_t*)0x7fff001fedbe = t372;
    *(uint8_t*)0x7fff001fedbd = t373;
    *(uint8_t*)0x7fff001fedbc = t374;
    *(uint8_t*)0x7fff001fedbb = t375;
    *(uint8_t*)0x7fff001fedba = t376;
    *(uint8_t*)0x7fff001fedb9 = t377;
    *(uint64_t*)0x7fff001fedb8 = v4832;

    // 0x180dda91b: mov ecx, edx
    *(bytes<0>*)<sym> = t378;

    // 0x180dda964: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t379;
    *(uint8_t*)0x7fff001fee1e = t380;
    *(uint8_t*)0x7fff001fee1d = t381;
    *(uint8_t*)0x7fff001fee1c = t382;
    *(uint8_t*)0x7fff001fee1b = t383;
    *(uint8_t*)0x7fff001fee1a = t384;
    *(uint8_t*)0x7fff001fee19 = t385;
    *(uint64_t*)0x7fff001fee18 = v4993;

    // 0x180dda976: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6beae4c295be5dff;

    // 0x180dda979: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v4985;

    // 0x180dda98f: lea r10d, [rax + 1]
    *(bytes<0>*)<sym> = t393;

    // 0x180dda993: and r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t394;

    // 0x180dda9a3: test r10d, r10d
    *(bytes<0>*)<sym> = v5057;

    // 0x180dda9aa: add edx, edi
    *(bytes<0>*)<sym> = t395;

    // 0x180dda9bd: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t396;

    // 0x180dda9c7: and r11d, edi
    *(bytes<0>*)<sym> = t397;

    // 0x180dda9ca: add r11d, eax
    *(bytes<0>*)<sym> = t398;

    // 0x180ddaa52: mov qword ptr [r13 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t399;
    *(uint8_t*)0x7fff001fee7e = t400;
    *(uint8_t*)0x7fff001fee7d = t401;
    *(uint8_t*)0x7fff001fee7c = t402;
    *(uint8_t*)0x7fff001fee7b = t403;
    *(uint8_t*)0x7fff001fee7a = t404;
    *(uint8_t*)0x7fff001fee79 = t405;
    *(uint64_t*)0x7fff001fee78 = v5334;

    // 0x180ddab31: cmp rdi, r9
    *(bytes<0>*)<sym> = v5630;

    // 0x180ddab37: mov qword ptr [r13 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t406;
    *(uint8_t*)0x7fff001feebe = t407;
    *(uint8_t*)0x7fff001feebd = t408;
    *(uint8_t*)0x7fff001feebc = t409;
    *(uint8_t*)0x7fff001feebb = t410;
    *(uint8_t*)0x7fff001feeba = t411;
    *(uint8_t*)0x7fff001feeb9 = t412;
    *(uint64_t*)0x7fff001feeb8 = v5524;

    // 0x180ddab88: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t413;
    *(uint8_t*)0x7fff001feec6 = t414;
    *(uint8_t*)0x7fff001feec5 = t415;
    *(uint8_t*)0x7fff001feec4 = t416;
    *(uint8_t*)0x7fff001feec3 = t417;
    *(uint8_t*)0x7fff001feec2 = t418;
    *(uint8_t*)0x7fff001feec1 = t419;
    *(uint64_t*)0x7fff001feec0 = v5786;

    // 0x180ddabd7: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5846;

    // 0x180ddac68: mov qword ptr [rdx + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t420;
    *(uint8_t*)0x7fff001fef0e = t421;
    *(uint8_t*)0x7fff001fef0d = t422;
    *(uint8_t*)0x7fff001fef0c = t423;
    *(uint8_t*)0x7fff001fef0b = t424;
    *(uint8_t*)0x7fff001fef0a = t425;
    *(uint8_t*)0x7fff001fef09 = t426;
    *(uint64_t*)0x7fff001fef08 = v6031;

    // 0x180ddaca2: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t427;
    *(uint8_t*)0x7fff001fef7e = t428;
    *(uint8_t*)0x7fff001fef7d = t429;
    *(uint8_t*)0x7fff001fef7c = t430;
    *(uint8_t*)0x7fff001fef7b = t431;
    *(uint8_t*)0x7fff001fef7a = t432;
    *(uint8_t*)0x7fff001fef79 = t433;
    *(uint64_t*)0x7fff001fef78 = v6098;

    // 0x180ddacd9: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6151;

    // 0x1803fe824: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x1803fe829;

    // 0x1803fe831: call 0x18000fd26
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x1803fe836;

    // 0x18000fd26: push r15
    *(uint8_t*)0x7fff001feff7 = t434;
    *(uint8_t*)0x7fff001feff6 = t435;
    *(uint8_t*)0x7fff001feff5 = t436;
    *(uint8_t*)0x7fff001feff4 = t437;
    *(uint8_t*)0x7fff001feff3 = t438;
    *(uint8_t*)0x7fff001feff2 = t439;
    *(uint8_t*)0x7fff001feff1 = t440;
    *(uint64_t*)0x7fff001feff0 = v6308;

    // 0x18000fd28: push r14
    *(uint8_t*)0x7fff001fefef = t441;
    *(uint8_t*)0x7fff001fefee = t442;
    *(uint8_t*)0x7fff001fefed = t443;
    *(uint8_t*)0x7fff001fefec = t444;
    *(uint8_t*)0x7fff001fefeb = t445;
    *(uint8_t*)0x7fff001fefea = t446;
    *(uint8_t*)0x7fff001fefe9 = t447;
    *(uint64_t*)0x7fff001fefe8 = v6312;

    // 0x18000fd2a: push r13
    *(uint8_t*)0x7fff001fefe7 = t448;
    *(uint8_t*)0x7fff001fefe6 = t449;
    *(uint8_t*)0x7fff001fefe5 = t450;
    *(uint8_t*)0x7fff001fefe4 = t451;
    *(uint8_t*)0x7fff001fefe3 = t452;
    *(uint8_t*)0x7fff001fefe2 = t453;
    *(uint8_t*)0x7fff001fefe1 = t454;
    *(uint64_t*)0x7fff001fefe0 = v6332;

    // 0x18000fd2c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6322;

    // 0x18000fd2e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t455;
    *(uint8_t*)0x7fff001fefd6 = t456;
    *(uint8_t*)0x7fff001fefd5 = t457;
    *(uint8_t*)0x7fff001fefd4 = t458;
    *(uint8_t*)0x7fff001fefd3 = t459;
    *(uint8_t*)0x7fff001fefd2 = t460;
    *(uint8_t*)0x7fff001fefd1 = t461;
    *(uint64_t*)0x7fff001fefd0 = v6328;

    // 0x18000fd2f: push rdi
    *(uint8_t*)0x7fff001fefcf = t462;
    *(uint8_t*)0x7fff001fefce = t463;
    *(uint8_t*)0x7fff001fefcd = t464;
    *(uint8_t*)0x7fff001fefcc = t465;
    *(uint8_t*)0x7fff001fefcb = t466;
    *(uint8_t*)0x7fff001fefca = t467;
    *(uint8_t*)0x7fff001fefc9 = t468;
    *(uint64_t*)0x7fff001fefc8 = v6286;

    // 0x18000fd30: push rbp
    *(uint8_t*)0x7fff001fefc7 = t469;
    *(uint8_t*)0x7fff001fefc6 = t470;
    *(uint8_t*)0x7fff001fefc5 = t471;
    *(uint8_t*)0x7fff001fefc4 = t472;
    *(uint8_t*)0x7fff001fefc3 = t473;
    *(uint8_t*)0x7fff001fefc2 = t474;
    *(uint8_t*)0x7fff001fefc1 = t475;
    *(uint64_t*)0x7fff001fefc0 = v6342;

    // 0x18000fd31: push rbx
    *(uint8_t*)0x7fff001fefbf = t476;
    *(uint8_t*)0x7fff001fefbe = t477;
    *(uint8_t*)0x7fff001fefbd = t478;
    *(uint8_t*)0x7fff001fefbc = t479;
    *(uint8_t*)0x7fff001fefbb = t480;
    *(uint8_t*)0x7fff001fefba = t481;
    *(uint8_t*)0x7fff001fefb9 = t482;
    *(uint64_t*)0x7fff001fefb8 = v6320;

    // 0x18000fdca: call r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x80;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0xfd;
    *(uint64_t*)0x7fff001fede8 = 0x18000fdcd;

    // 0xd0ff6c72d9b5616a: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t483;
    *(uint8_t*)0xb2f4871f4df2134c = t483;

    // 0xd0ff6c72d9b5616c: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t484;
    *(uint8_t*)0xb2f4871f4df2134c = t484;

    // 0xd0ff6c72d9b5616e: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t485;
    *(uint8_t*)0xb2f4871f4df2134c = t485;

    // 0xd0ff6c72d9b56170: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t486;
    *(uint8_t*)0xb2f4871f4df2134c = t486;

    // 0xd0ff6c72d9b56172: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t487;
    *(uint8_t*)0xb2f4871f4df2134c = t487;

    // 0xd0ff6c72d9b56174: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t488;
    *(uint8_t*)0xb2f4871f4df2134c = t488;

    // 0xd0ff6c72d9b56176: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t489;
    *(uint8_t*)0xb2f4871f4df2134c = t489;

    // 0xd0ff6c72d9b56178: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t490;
    *(uint8_t*)0xb2f4871f4df2134c = t490;

    // 0xd0ff6c72d9b5617a: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t491;
    *(uint8_t*)0xb2f4871f4df2134c = t491;

    // 0xd0ff6c72d9b5617c: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t492;
    *(uint8_t*)0xb2f4871f4df2134c = t492;

    // 0xd0ff6c72d9b5617e: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t493;
    *(uint8_t*)0xb2f4871f4df2134c = t493;

    // 0xd0ff6c72d9b56180: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t494;
    *(uint8_t*)0xb2f4871f4df2134c = t494;

    // 0xd0ff6c72d9b56182: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t495;
    *(uint8_t*)0xb2f4871f4df2134c = t495;

    // 0xd0ff6c72d9b56184: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t496;
    *(uint8_t*)0xb2f4871f4df2134c = t496;

    // 0xd0ff6c72d9b56186: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t497;
    *(uint8_t*)0xb2f4871f4df2134c = t497;

    // 0xd0ff6c72d9b56188: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t498;
    *(uint8_t*)0xb2f4871f4df2134c = t498;

    // 0xd0ff6c72d9b5618a: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t499;
    *(uint8_t*)0xb2f4871f4df2134c = t499;

    // 0xd0ff6c72d9b5618c: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t500;
    *(uint8_t*)0xb2f4871f4df2134c = t500;

    // 0xd0ff6c72d9b5618e: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t501;
    *(uint8_t*)0xb2f4871f4df2134c = t501;

    // 0xd0ff6c72d9b56190: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t502;
    *(uint8_t*)0xb2f4871f4df2134c = t502;

    // 0xd0ff6c72d9b56192: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t503;
    *(uint8_t*)0xb2f4871f4df2134c = t503;

    // 0xd0ff6c72d9b56194: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t504;
    *(uint8_t*)0xb2f4871f4df2134c = t504;

    // 0xd0ff6c72d9b56196: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t505;
    *(uint8_t*)0xb2f4871f4df2134c = t505;

    // 0xd0ff6c72d9b56198: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t506;
    *(uint8_t*)0xb2f4871f4df2134c = t506;

    // 0xd0ff6c72d9b5619a: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t507;
    *(uint8_t*)0xb2f4871f4df2134c = t507;

    // 0xd0ff6c72d9b5619c: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t508;
    *(uint8_t*)0xb2f4871f4df2134c = t508;

    // 0xd0ff6c72d9b5619e: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t509;
    *(uint8_t*)0xb2f4871f4df2134c = t509;

    // 0xd0ff6c72d9b561a0: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t510;
    *(uint8_t*)0xb2f4871f4df2134c = t510;

    // 0xd0ff6c72d9b561a2: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t511;
    *(uint8_t*)0xb2f4871f4df2134c = t511;

    // 0xd0ff6c72d9b561a4: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t512;
    *(uint8_t*)0xb2f4871f4df2134c = t512;

    // 0xd0ff6c72d9b561a6: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t513;
    *(uint8_t*)0xb2f4871f4df2134c = t513;

    // 0xd0ff6c72d9b561a8: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t514;
    *(uint8_t*)0xb2f4871f4df2134c = t514;

    // 0xd0ff6c72d9b561aa: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t515;
    *(uint8_t*)0xb2f4871f4df2134c = t515;

    // 0xd0ff6c72d9b561ac: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t516;
    *(uint8_t*)0xb2f4871f4df2134c = t516;

    // 0xd0ff6c72d9b561ae: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t517;
    *(uint8_t*)0xb2f4871f4df2134c = t517;

    // 0xd0ff6c72d9b561b0: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t518;
    *(uint8_t*)0xb2f4871f4df2134c = t518;

    // 0xd0ff6c72d9b561b2: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t519;
    *(uint8_t*)0xb2f4871f4df2134c = t519;

    // 0xd0ff6c72d9b561b4: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t520;
    *(uint8_t*)0xb2f4871f4df2134c = t520;

    // 0xd0ff6c72d9b561b6: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t521;
    *(uint8_t*)0xb2f4871f4df2134c = t521;

    // 0xd0ff6c72d9b561b8: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t522;
    *(uint8_t*)0xb2f4871f4df2134c = t522;

    // 0xd0ff6c72d9b561ba: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t523;
    *(uint8_t*)0xb2f4871f4df2134c = t523;

    // 0xd0ff6c72d9b561bc: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t524;
    *(uint8_t*)0xb2f4871f4df2134c = t524;

    // 0xd0ff6c72d9b561be: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t525;
    *(uint8_t*)0xb2f4871f4df2134c = t525;
```
