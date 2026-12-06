# Devirtualized pseudocode — chain driver_14047b0ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047b0ea` |
| seed | `0xddfcad0825a39ec1` |
| insns_emulated | `3040` |
| expected_insns | `2060` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2515 |
| raw mem_writes | 4633 |
| stmts after lifting | 7147 |
| constant-only writes before fold | 4837 |
| constant-only writes after fold  | 4837 |
| byte-stores coalesced | 508 |
| stmts killed by DCE | 3816 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x7fff001fef04
   r13 = 0x2000000
   rsp = 0x7fff001fedb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v3192)
    t3 = concat(extract<63:8>(v3193), 0x1)
    t4 = (v3251 + v3232)
    t5 = (v3283 - v3281)
    t6 = (v3295 + v3285)
    t7 = (v3536 - v3281)
    t8 = (v3295 + v3538)
    t9 = (v3274 + v3281)
   t10 = (v3570 + v3578)
   t11 = (v3616 + v3285)
   t12 = (v3616 + v3538)
   t13 = (v3607 + v3281)
   t14 = (v3654 + v3662)
   t15 = (v3700 + v3285)
   t16 = (v3700 + v3538)
   t17 = (v3691 + v3281)
   t18 = (v3749 + v3757)
   t19 = (v3806 + v3285)
   t20 = (v3806 + v3538)
   t21 = (v3786 + v3281)
   t22 = (v3866 + v3885)
   t23 = (v4005 * v3400)
   t24 = zext<?>(v4013)
   t25 = zext<?>(v4016)
   t26 = zext<?>(v4033)
   t27 = zext<?>(v4036)
   t28 = zext<?>(v4044)
   t29 = zext<?>(v4047)
   t30 = zext<?>(v4056)
   t31 = (v4073 >> 0x15)
   t32 = zext<?>(v4095)
   t33 = zext<?>(v4098)
   t34 = zext<?>(v4140)
   t35 = zext<?>(v4143)
   t36 = zext<?>(v4161)
   t37 = (v4162 << 0x15)
   t38 = (v4057 | v4172)
   t39 = zext<?>(v4186)
   t40 = (v4075 >> 0x2a)
   t41 = zext<?>(v4210)
   t42 = zext<?>(v4213)
   t43 = zext<?>(v4288)
   t44 = zext<?>(v4295)
   t45 = zext<?>(v4311)
   t46 = (v4312 << 0x2a)
   t47 = (v4179 & v4329)
   t48 = (v4331 | v4322)
   t49 = zext<?>(v4345)
   t50 = (v4362 >> 0x3f)
   t51 = zext<?>(v4382)
   t52 = concat(extract<63:8>(v4364), (((~(v4392) & ~(v4396)) == 1) ? 0x1 : 0x0))
   t53 = concat(extract<63:8>(v4364), ((((~(v4392) & ~(v4396)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4364)))
   t54 = concat(extract<63:8>(v4346), 0x0)
   t55 = concat(0x0, ((((~(v4392) & ~(v4396)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4364)))
   t56 = zext<?>(v4470)
   t57 = (v4471 << 0x3f)
   t58 = ((extract<0:0>((v4338 >> 0x3f)) == 0) ? v4338 : (v4338 & (v4338 - 0x8000000000000000)))
   t59 = (v4481 - v4483)
   t60 = (v4485 + v4473)
   t61 = zext<?>(v4542)
   t62 = zext<?>(v4547)
   t63 = zext<?>(v4555)
   t64 = zext<?>(v4558)
   t65 = zext<?>(v4567)
   t66 = concat(0x0, (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4605)
   t68 = zext<?>(v4614)
   t69 = zext<?>(v4625)
   t70 = concat(0x0, ((v4642 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4650)
   t72 = (v4659 << 0x15)
   t73 = (v4568 | v4661)
   t74 = concat(0x0, (((~(v4706) & ~(v4710)) == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((v4726 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4730)
   t77 = zext<?>(v4733)
   t78 = zext<?>(v4741)
   t79 = zext<?>(v4757)
   t80 = zext<?>(v4768)
   t81 = concat(0x0, ((v4788 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4792)
   t83 = zext<?>(v4800)
   t84 = zext<?>(v4809)
   t85 = (v4801 << 0x2a)
   t86 = (v4668 & v4824)
   t87 = (v4826 | v4817)
   t88 = zext<?>(v4849)
   t89 = concat(extract<63:8>(v4360), (((~(v4859) & ~(v4863)) == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((v4726 == 1) ? 0x1 : 0x0) & (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, ((((~(v4706) & ~(v4710)) == 1) ? 0x1 : 0x0) | (((v4726 == 1) ? 0x1 : 0x0) & (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))))
   t92 = concat(0x0, ((v4886 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (((v4886 == 1) ? 0x1 : 0x0) & ((((~(v4706) & ~(v4710)) == 1) ? 0x1 : 0x0) | (((v4726 == 1) ? 0x1 : 0x0) & (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0)))))
   t94 = concat(0x0, ((((v4886 == 1) ? 0x1 : 0x0) & ((((~(v4706) & ~(v4710)) == 1) ? 0x1 : 0x0) | (((v4726 == 1) ? 0x1 : 0x0) & (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0)))) | (((~(v4859) & ~(v4863)) == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, (((((v4886 == 1) ? 0x1 : 0x0) & ((((~(v4706) & ~(v4710)) == 1) ? 0x1 : 0x0) | (((v4726 == 1) ? 0x1 : 0x0) & (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0)))) | (((~(v4859) & ~(v4863)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4364)))
   t96 = concat(extract<63:8>(v4749), ((v4916 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (((v4642 == 1) ? 0x1 : 0x0) & ((v4916 == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, ((((v4642 == 1) ? 0x1 : 0x0) & ((v4916 == 1) ? 0x1 : 0x0)) ^ (((((v4886 == 1) ? 0x1 : 0x0) & ((((~(v4706) & ~(v4710)) == 1) ? 0x1 : 0x0) | (((v4726 == 1) ? 0x1 : 0x0) & (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0)))) | (((~(v4859) & ~(v4863)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4364))))
   t99 = zext<?>(v4935)
  t100 = (v4936 << 0x3f)
  t101 = ((extract<0:0>((v4833 >> 0x3f)) == 0) ? v4833 : (v4833 & (v4833 - 0x8000000000000000)))
  t102 = (v4946 - v4948)
  t103 = (v4950 + v4938)
  t104 = (v5320 - v5313)
  t105 = (v5330 + v5322)
  t106 = (v5340 - v4948)
  t107 = (v5344 + v5313)
  t108 = (v5360 + v5352)
  t109 = (v5390 ^ v5386)
  t110 = (v5392 * v5386)
  t111 = (v5403 >> 0x3c)
  t112 = (v5412 >> 0x20)
  t113 = (v5414 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
  t114 = (v5421 ^ v5399)
  t115 = (v5439 ^ v5437)
  t116 = (v5441 * v5437)
  t117 = (v5452 >> 0x3c)
  t118 = (v5461 >> 0x20)
  t119 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
  t120 = (v5435 * v5386)
  t121 = (v5470 ^ v5448)
  t122 = (v5481 * v5437)
  t123 = (v5488 ^ v5477)
  t124 = (v5501 ^ v5499)
  t125 = (v5503 * v5499)
  t126 = (v5514 >> 0x3c)
  t127 = (v5523 >> 0x20)
  t128 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
  t129 = (v5539 ^ v5492)
  t130 = (v5532 ^ v5510)
  t131 = (v5548 * v5499)
  t132 = (v5555 ^ v5477)
  t133 = (v5577 ^ v5559)
  t134 = (v5650 - v5638)
  t135 = (v5579 | v5541)
  t136 = concat(0x0, ((v5674 == 1) ? 0x1 : 0x0))
  t137 = (v5680 ^ v5678)
  t138 = (v5682 * v5678)
  t139 = (v5693 >> 0x3c)
  t140 = (v5702 >> 0x20)
  t141 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t142 = (v5711 ^ v5689)
  t143 = (v5718 * v5678)
  t144 = (v5725 ^ v5477)
  t145 = concat(0x0, ((v5744 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5750)
  t147 = (v5652 * v5751)
  t148 = (v5769 + v5642)
  t149 = (v6486 >> 0x2)
  t150 = zext<?>(v6512)
  t151 = zext<?>(v6585)
  t152 = zext<?>(v6593)
  t153 = zext<?>(v6603)
  t154 = zext<?>(v6613)
  t155 = zext<?>(v6621)
  t156 = zext<?>(v6630)
  t157 = zext<?>(v6633)
  t158 = zext<?>(v6641)
  t159 = zext<?>(v6659)
  t160 = zext<?>(v6698)
  t161 = concat(extract<63:16>(v6660), extract<15:0>(v6659))
  t162 = zext<?>(v6709)
  t163 = zext<?>(v6720)
  t164 = zext<?>(v6728)
  t165 = zext<?>(v6731)
  t166 = zext<?>(v6741)
  t167 = concat(extract<63:16>(v6732), (extract<15:0>(v6731) + zext<?>(v6762)))
  t168 = concat(extract<63:16>(v6710), (extract<15:0>(v6659) + zext<?>(v6778)))
  t169 = zext<?>(v6792)
  t170 = zext<?>(v6891)
  t171 = (v8804 ^ v8802)
  t172 = (v8806 * v8802)
  t173 = (v8817 >> 0x3c)
  t174 = (v8826 >> 0x20)
  t175 = (v8828 >> (zext<64>(extract<7:0>(v8819)) & 0x3f))
  t176 = (v8835 ^ v8813)
  t177 = (v8862 * v8802)
  t178 = (v8869 ^ v5477)
  t179 = (v8972 + v8964)
  t180 = zext<?>(v9120)
  t181 = (v9307 ^ v9303)
  t182 = (v9309 * v9303)
  t183 = (v9320 >> 0x3c)
  t184 = (v9329 >> 0x20)
  t185 = (v9331 >> (zext<64>(extract<7:0>(v9322)) & 0x3f))
  t186 = (v9338 ^ v9316)
  t187 = (v9354 ^ v9352)
  t188 = (v9356 * v9352)
  t189 = (v9367 >> 0x3c)
  t190 = (v9376 >> 0x20)
  t191 = (v9378 >> (zext<64>(extract<7:0>(v9369)) & 0x3f))
  t192 = (v9345 * v9303)
  t193 = (v9385 ^ v9363)
  t194 = (v9396 * v9352)
  t195 = (v9392 ^ v9403)
  t196 = (v9416 ^ v9414)
  t197 = (v9418 * v9414)
  t198 = (v9429 >> 0x3c)
  t199 = (v9438 >> 0x20)
  t200 = (v9440 >> (zext<64>(extract<7:0>(v9431)) & 0x3f))
  t201 = (v9454 ^ v9407)
  t202 = (v9447 ^ v9425)
  t203 = (v9463 * v9414)
  t204 = (v9470 ^ v9403)
  t205 = (v9481 ^ v9474)
  t206 = (v9483 | v9456)
  t207 = (v9305 ^ v9497)
  t208 = (v9499 * v9497)
  t209 = (v9510 >> 0x3c)
  t210 = (v9519 >> 0x20)
  t211 = (v9521 >> (zext<64>(extract<7:0>(v9512)) & 0x3f))
  t212 = (v9528 ^ v9506)
  t213 = (v9535 * v9497)
  t214 = (v9542 ^ v9403)
  t215 = (v9553 ^ v9546)
  t216 = (v9555 | v9490)
  t217 = concat(0x0, ((v9574 == 0) ? 0x1 : 0x0))
  t218 = (v9736 + v9674)
  t219 = (v9768 + v9760)
  t220 = (v9847 - v9840)
  t221 = (v9849 + v9893)
  t222 = (v9909 + v9901)
  t223 = (v9923 - v9840)
  t224 = (v9941 + v9893)
  t225 = zext<?>(v10325)
  t226 = zext<?>(v10348)
  t227 = zext<?>(v10356)
  t228 = zext<?>(v10369)
  t229 = zext<?>(v10382)
  t230 = zext<?>(v10392)
  t231 = zext<?>(v10401)
  t232 = zext<?>(v10412)
  t233 = zext<?>(v10616)
  t234 = zext<?>(v10631)
  t235 = zext<?>(v10646)
  t236 = zext<?>(v10665)
  t237 = zext<?>(v10680)
  t238 = zext<?>(v10695)
  t239 = zext<?>(v10896)
  t240 = concat(0x0, (((~(v11416) & ~(v11420)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v11742)
  t242 = zext<?>(v11765)
  t243 = zext<?>(v11854)
  t244 = zext<?>(v11857)
  t245 = zext<?>(v11894)
  t246 = zext<?>(v11913)
  t247 = zext<?>(v12002)
  t248 = zext<?>(v12051)
  t249 = zext<?>(v12059)
  t250 = zext<?>(v12071)
  t251 = concat(0x0, (((~(v12092) & ~(v12096)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v12113)
  t253 = zext<?>(v12124)
  t254 = zext<?>(v12140)
  t255 = zext<?>(v12143)
  t256 = zext<?>(v12152)
  t257 = zext<?>(v12161)
  t258 = (v12162 << 0x16)
  t259 = (v12177 | v12170)
  t260 = (v12186 & v12179)
  t261 = (v12195 & v12197)
  t262 = (v12188 | v12199)
  t263 = (v12213 * v12206)
  t264 = (v12219 * v12206)
  t265 = (v12197 + v12221)
  t266 = (v12215 + v12277)
  t267 = (v12233 - v12277)
  t268 = zext<?>(v12362)
  t269 = zext<?>(v12367)
  t270 = zext<?>(v12375)
  t271 = zext<?>(v12378)
  t272 = (v12386 >> 0x15)
  t273 = zext<?>(v12397)
  t274 = zext<?>(v12400)
  t275 = zext<?>(v12418)
  t276 = (v12419 << 0x15)
  t277 = (v12379 | v12446)
  t278 = zext<?>(v12460)
  t279 = (v12468 >> 0x2a)
  t280 = zext<?>(v12477)
  t281 = zext<?>(v12480)
  t282 = zext<?>(v12496)
  t283 = (v12453 & v12505)
  t284 = zext<?>(v12514)
  t285 = (v12497 << 0x2a)
  t286 = (v12507 | v12522)
  t287 = (v12536 >> 0x3f)
  t288 = concat(extract<63:8>(v12301), (((~(v12547) & ~(v12551)) == 1) ? 0x1 : 0x0))
  t289 = concat(extract<63:8>(v12301), ((((~(v12547) & ~(v12551)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v12538)))
  t290 = zext<?>(v12628)
  t291 = (v12629 << 0x3f)
  t292 = ((extract<0:0>((v12529 >> 0x3f)) == 0) ? v12529 : (v12529 & (v12529 - 0x8000000000000000)))
  t293 = (v12639 | v12631)
  t294 = (v12648 * v12641)
  t295 = (v12650 - v12654)
  t296 = (v12668 * v12654)
  t297 = (v12792 ^ v12788)
  t298 = (v12794 * v12788)
  t299 = (v12805 >> 0x3c)
  t300 = (v12814 >> 0x20)
  t301 = (v12816 >> (zext<64>(extract<7:0>(v12807)) & 0x3f))
  t302 = zext<?>(v12836)
  t303 = zext<?>(v12844)
  t304 = (v12790 ^ v12849)
  t305 = (v12851 * v12849)
  t306 = (v12862 >> 0x3c)
  t307 = (v12871 >> 0x20)
  t308 = (v12873 >> (zext<64>(extract<7:0>(v12864)) & 0x3f))
  t309 = zext<?>(v12887)
  t310 = zext<?>(v12895)
  t311 = zext<?>(v12900)
  t312 = concat(extract<63:8>(v12901), (extract<7:0>(v12900) ^ 0xb3))
  t313 = concat(extract<63:8>(v12901), ((extract<7:0>(v12900) ^ 0xb3) + 0x99))
  t314 = zext<?>(v12923)
  t315 = (v13088 * v13090)
  t316 = (v13121 * v13123)
  t317 = (v13133 * v13129)
  t318 = (v13135 + v13125)
  t319 = (v13129 * v13119)
  t320 = (v13151 * v13123)
  t321 = (v13157 * v13123)
  t322 = (v13153 + v13147)
  t323 = (v13159 + v13147)
  t324 = (v12753 - v13255)
  t325 = (v13265 + v13257)
  t326 = (v13279 * v13255)
  t327 = (v13326 + v12971)
  t328 = (v13397 + v13389)
  t329 = (v13482 + v13411)
  t330 = (v13492 + v13484)
  t331 = (v13494 + v9674)
  t332 = zext<?>(v14613)
  t333 = zext<?>(v14690)
  t334 = zext<?>(v14843)
  t335 = zext<?>(v15072)
  t336 = zext<?>(v15111)
  t337 = zext<?>(v15188)
  t338 = zext<?>(v15303)
  t339 = zext<?>(v15342)
  t340 = zext<?>(v15381)
  t341 = zext<?>(v16681)
  t342 = zext<?>(v17062)
  t343 = zext<?>(v17101)
  t344 = zext<?>(v17178)
  t345 = zext<?>(v17293)
  t346 = zext<?>(v17332)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2050)
  t355 = extract<55:48>(v2050)
  t356 = extract<47:40>(v2050)
  t357 = extract<39:32>(v2050)
  t358 = extract<31:24>(v2050)
  t359 = extract<23:16>(v2050)
  t360 = extract<15:8>(v2050)
  t361 = extract<63:56>(v2054)
  t362 = extract<55:48>(v2054)
  t363 = extract<47:40>(v2054)
  t364 = extract<39:32>(v2054)
  t365 = extract<31:24>(v2054)
  t366 = extract<23:16>(v2054)
  t367 = extract<15:8>(v2054)
  t368 = extract<63:56>(v2058)
  t369 = extract<55:48>(v2058)
  t370 = extract<47:40>(v2058)
  t371 = extract<39:32>(v2058)
  t372 = extract<31:24>(v2058)
  t373 = extract<23:16>(v2058)
  t374 = extract<15:8>(v2058)
  t375 = extract<63:56>(v2056)
  t376 = extract<55:48>(v2056)
  t377 = extract<47:40>(v2056)
  t378 = extract<39:32>(v2056)
  t379 = extract<31:24>(v2056)
  t380 = extract<23:16>(v2056)
  t381 = extract<15:8>(v2056)
  t382 = extract<63:56>(v2051)
  t383 = extract<55:48>(v2051)
  t384 = extract<47:40>(v2051)
  t385 = extract<39:32>(v2051)
  t386 = extract<31:24>(v2051)
  t387 = extract<23:16>(v2051)
  t388 = extract<15:8>(v2051)
  t389 = extract<63:56>(v2053)
  t390 = extract<55:48>(v2053)
  t391 = extract<47:40>(v2053)
  t392 = extract<39:32>(v2053)
  t393 = extract<31:24>(v2053)
  t394 = extract<23:16>(v2053)
  t395 = extract<15:8>(v2053)
  t396 = extract<63:56>(v2055)
  t397 = extract<55:48>(v2055)
  t398 = extract<47:40>(v2055)
  t399 = extract<39:32>(v2055)
  t400 = extract<31:24>(v2055)
  t401 = extract<23:16>(v2055)
  t402 = extract<15:8>(v2055)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = extract<63:56>(v2403)
  t411 = extract<55:48>(v2403)
  t412 = extract<47:40>(v2403)
  t413 = extract<39:32>(v2403)
  t414 = extract<31:24>(v2403)
  t415 = extract<23:16>(v2403)
  t416 = extract<15:8>(v2403)
  t417 = extract<63:56>(v2059)
  t418 = extract<55:48>(v2059)
  t419 = extract<47:40>(v2059)
  t420 = extract<39:32>(v2059)
  t421 = extract<31:24>(v2059)
  t422 = extract<23:16>(v2059)
  t423 = extract<15:8>(v2059)
  t424 = extract<63:56>(v2049)
  t425 = extract<55:48>(v2049)
  t426 = extract<47:40>(v2049)
  t427 = extract<39:32>(v2049)
  t428 = extract<31:24>(v2049)
  t429 = extract<23:16>(v2049)
  t430 = extract<15:8>(v2049)
  t431 = extract<31:0>(v2890)
  t432 = extract<63:56>(v3253)
  t433 = extract<55:48>(v3253)
  t434 = extract<47:40>(v3253)
  t435 = extract<39:32>(v3253)
  t436 = extract<31:24>(v3253)
  t437 = extract<23:16>(v3253)
  t438 = extract<15:8>(v3253)
  t439 = extract<63:56>(v3400)
  t440 = extract<55:48>(v3400)
  t441 = extract<47:40>(v3400)
  t442 = extract<39:32>(v3400)
  t443 = extract<31:24>(v3400)
  t444 = extract<23:16>(v3400)
  t445 = extract<15:8>(v3400)
  t446 = extract<63:56>(v3413)
  t447 = extract<55:48>(v3413)
  t448 = extract<47:40>(v3413)
  t449 = extract<39:32>(v3413)
  t450 = extract<31:24>(v3413)
  t451 = extract<23:16>(v3413)
  t452 = extract<15:8>(v3413)
  t453 = extract<63:56>(v3439)
  t454 = extract<55:48>(v3439)
  t455 = extract<47:40>(v3439)
  t456 = extract<39:32>(v3439)
  t457 = extract<31:24>(v3439)
  t458 = extract<23:16>(v3439)
  t459 = extract<15:8>(v3439)
  t460 = extract<63:56>(v3465)
  t461 = extract<55:48>(v3465)
  t462 = extract<47:40>(v3465)
  t463 = extract<39:32>(v3465)
  t464 = extract<31:24>(v3465)
  t465 = extract<23:16>(v3465)
  t466 = extract<15:8>(v3465)
  t467 = extract<63:56>(v3478)
  t468 = extract<55:48>(v3478)
  t469 = extract<47:40>(v3478)
  t470 = extract<39:32>(v3478)
  t471 = extract<31:24>(v3478)
  t472 = extract<23:16>(v3478)
  t473 = extract<15:8>(v3478)
  t474 = extract<63:56>(v3491)
  t475 = extract<55:48>(v3491)
  t476 = extract<47:40>(v3491)
  t477 = extract<39:32>(v3491)
  t478 = extract<31:24>(v3491)
  t479 = extract<23:16>(v3491)
  t480 = extract<15:8>(v3491)
  t481 = extract<63:56>(v3281)
  t482 = extract<55:48>(v3281)
  t483 = extract<47:40>(v3281)
  t484 = extract<39:32>(v3281)
  t485 = extract<31:24>(v3281)
  t486 = extract<23:16>(v3281)
  t487 = extract<15:8>(v3281)
  t488 = extract<63:56>(v3285)
  t489 = extract<55:48>(v3285)
  t490 = extract<47:40>(v3285)
  t491 = extract<39:32>(v3285)
  t492 = extract<31:24>(v3285)
  t493 = extract<23:16>(v3285)
  t494 = extract<15:8>(v3285)
  t495 = extract<31:0>(v4007)
  t496 = (v4013 & 0x1fffff)
  t497 = extract<31:24>(v4016)
  t498 = extract<23:16>(v4016)
  t499 = extract<15:8>(v4016)
  t500 = (v4033 & 0x1fffff)
  t501 = (v4044 + 0x28)
  t502 = (v4047 & 0x1fffff)
  t503 = extract<63:56>(v4007)
  t504 = extract<55:48>(v4007)
  t505 = extract<47:40>(v4007)
  t506 = extract<39:32>(v4007)
  t507 = extract<31:24>(v4007)
  t508 = extract<23:16>(v4007)
  t509 = extract<15:8>(v4007)
  t510 = extract<31:0>(v4088)
  t511 = (v4095 & 0x1fffff)
  t512 = extract<31:24>(v4098)
  t513 = extract<23:16>(v4098)
  t514 = extract<15:8>(v4098)
  t515 = (v4140 & 0x1fffff)
  t516 = (v4056 - v4036)
  t517 = (extract<31:0>(v4088) + zext<?>(v4153))
  t518 = (v4161 & 0x1fffff)
  t519 = extract<31:0>(v4203)
  t520 = (v4210 & 0x1fffff)
  t521 = extract<31:24>(v4213)
  t522 = extract<23:16>(v4213)
  t523 = extract<15:8>(v4213)
  t524 = (v4288 & 0x1fffff)
  t525 = (v4186 - v4143)
  t526 = (v4288 + zext<?>(v4305))
  t527 = (v4311 & 0x1fffff)
  t528 = extract<63:56>(v4364)
  t529 = extract<55:48>(v4364)
  t530 = extract<47:40>(v4364)
  t531 = extract<39:32>(v4364)
  t532 = extract<31:24>(v4364)
  t533 = extract<23:16>(v4364)
  t534 = extract<15:8>(v4364)
  t535 = extract<31:0>(v4364)
  t536 = (v4295 - v4345)
  t537 = ((((~(v4392) & ~(v4396)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4364))
  t538 = zext<?>(v4469)
  t539 = extract<31:0>(v4360)
  t540 = (v4542 & 0x1fffff)
  t541 = (v4555 + 0x28)
  t542 = (v4558 & 0x1fffff)
  t543 = (v4016 - v4547)
  t544 = extract<31:0>(v4603)
  t545 = (extract<31:0>(v4088) + v4605)
  t546 = (v4614 & 0x1fffff)
  t547 = (v4567 - 0x28)
  t548 = (v4614 + extract<31:0>(v4648))
  t549 = (v4098 - v4625)
  t550 = (v4605 & 0x1fffff)
  t551 = extract<31:0>(v4728)
  t552 = (v4730 & extract<31:0>(v4603))
  t553 = (v4733 | extract<31:0>(v4712))
  t554 = (extract<31:0>(v4203) + v4741)
  t555 = (v4757 & 0x1fffff)
  t556 = (v4650 & 0x1fffff)
  t557 = (extract<31:0>(v4790) & extract<31:0>(v4648))
  t558 = (v4792 + v4757)
  t559 = (v4650 | v4800)
  t560 = (v4213 - v4768)
  t561 = (v4741 & 0x1fffff)
  t562 = (v4809 & 0x1fffff)
  t563 = ((((v4642 == 1) ? 0x1 : 0x0) & ((v4916 == 1) ? 0x1 : 0x0)) ^ (((((v4886 == 1) ? 0x1 : 0x0) & ((((~(v4706) & ~(v4710)) == 1) ? 0x1 : 0x0) | (((v4726 == 1) ? 0x1 : 0x0) & (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0)))) | (((~(v4859) & ~(v4863)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4364)))
  t564 = zext<?>(v4934)
  t565 = extract<63:56>(v5477)
  t566 = extract<55:48>(v5477)
  t567 = extract<47:40>(v5477)
  t568 = extract<39:32>(v5477)
  t569 = extract<31:24>(v5477)
  t570 = extract<23:16>(v5477)
  t571 = extract<15:8>(v5477)
  t572 = (v5729 - v5736)
  t573 = (extract<31:0>(v5748) & extract<31:0>(v5676))
  t574 = extract<63:56>(v5751)
  t575 = extract<55:48>(v5751)
  t576 = extract<47:40>(v5751)
  t577 = extract<39:32>(v5751)
  t578 = extract<31:24>(v5750)
  t579 = extract<23:16>(v5750)
  t580 = extract<15:8>(v5750)
  t581 = (extract<31:0>(v6488) * 0x1a57e0f)
  t582 = extract<63:56>(v6530)
  t583 = extract<55:48>(v6530)
  t584 = extract<47:40>(v6530)
  t585 = extract<39:32>(v6530)
  t586 = extract<31:24>(v6512)
  t587 = extract<23:16>(v6512)
  t588 = extract<15:8>(v6512)
  t589 = (v6512 & 0x7ffff)
  t590 = (v6512 & 0x35004)
  t591 = (v6613 + v6613)
  t592 = extract<31:0>((0x75004 + v6542))
  t593 = (v6630 & 0x7ffff)
  t594 = -(v6621)
  t595 = (v6512 >> 0x13)
  t596 = extract<31:0>((0x75004 + (v6542 + v6642)))
  t597 = extract<31:0>(v6701)
  t598 = (v6603 >> 0x12)
  t599 = extract<31:0>((v6721 + (v6710 * 0x2)))
  t600 = (v6728 & 0x795)
  t601 = (v6698 & 0x7ffff)
  t602 = extract<63:56>(v6742)
  t603 = extract<55:48>(v6742)
  t604 = extract<47:40>(v6742)
  t605 = extract<39:32>(v6742)
  t606 = extract<31:24>(v6741)
  t607 = extract<23:16>(v6741)
  t608 = extract<15:8>(v6741)
  t609 = (v6633 - v6741)
  t610 = (v6633 - v6603)
  t611 = (extract<31:0>(v6784) - extract<31:0>(v6768))
  t612 = (v6792 << 0x13)
  t613 = extract<63:56>(v6892)
  t614 = extract<55:48>(v6892)
  t615 = extract<47:40>(v6892)
  t616 = extract<39:32>(v6892)
  t617 = extract<31:24>(v6891)
  t618 = extract<23:16>(v6891)
  t619 = extract<15:8>(v6891)
  t620 = extract<63:56>(v8873)
  t621 = extract<55:48>(v8873)
  t622 = extract<47:40>(v8873)
  t623 = extract<39:32>(v8873)
  t624 = extract<31:24>(v8873)
  t625 = extract<23:16>(v8873)
  t626 = extract<15:8>(v8873)
  t627 = extract<31:0>((0x1e500000 + (v9118 + v9116)))
  t628 = extract<31:24>((0x1e500000 + (v9118 + v9116)))
  t629 = extract<23:16>((0x1e500000 + (v9118 + v9116)))
  t630 = extract<15:8>((0x1e500000 + (v9118 + v9116)))
  t631 = extract<63:56>(v9713)
  t632 = extract<55:48>(v9713)
  t633 = extract<47:40>(v9713)
  t634 = extract<39:32>(v9713)
  t635 = extract<31:24>(v9713)
  t636 = extract<23:16>(v9713)
  t637 = extract<15:8>(v9713)
  t638 = extract<31:0>((v10298 + v10323))
  t639 = (v6512 & 0xf0852d2f)
  t640 = (v10348 + v10348)
  t641 = (v10325 - v10356)
  t642 = (v10369 & 0x13a220)
  t643 = (v10369 + 0x13a220)
  t644 = (v10382 + v10382)
  t645 = (v10392 - v10401)
  t646 = (v10325 & 0x3fffff)
  t647 = extract<31:24>(v10616)
  t648 = extract<23:16>(v10616)
  t649 = extract<15:8>(v10616)
  t650 = (v6512 & 0x3fffff)
  t651 = extract<31:24>(v10631)
  t652 = extract<23:16>(v10631)
  t653 = extract<15:8>(v10631)
  t654 = extract<7:0>(v10631)
  t655 = extract<63:56>(v10647)
  t656 = extract<55:48>(v10647)
  t657 = extract<47:40>(v10647)
  t658 = extract<39:32>(v10647)
  t659 = extract<31:24>(v10646)
  t660 = extract<23:16>(v10646)
  t661 = extract<15:8>(v10646)
  t662 = (v10369 & 0x3fffff)
  t663 = extract<31:24>(v10665)
  t664 = extract<23:16>(v10665)
  t665 = extract<15:8>(v10665)
  t666 = extract<7:0>(v10665)
  t667 = (v10392 & 0x3fffff)
  t668 = extract<31:24>(v10680)
  t669 = extract<23:16>(v10680)
  t670 = extract<15:8>(v10680)
  t671 = extract<7:0>(v10680)
  t672 = (v10412 & 0x3fffff)
  t673 = extract<63:56>(v10696)
  t674 = extract<55:48>(v10696)
  t675 = extract<47:40>(v10696)
  t676 = extract<39:32>(v10696)
  t677 = extract<31:24>(v10695)
  t678 = extract<23:16>(v10695)
  t679 = extract<15:8>(v10695)
  t680 = (v6512 >> 0x16)
  t681 = -(v10631)
  t682 = extract<31:0>(v11422)
  t683 = (v6512 >> 0x15)
  t684 = (0x3c2 + v10896)
  t685 = (v11765 + v11854)
  t686 = (v10616 - v10646)
  t687 = (v11857 + zext<?>(v11888))
  t688 = (v10616 - v10665)
  t689 = (v11894 - zext<?>(v11905))
  t690 = (v10896 + v11854)
  t691 = (v10646 >> 0x15)
  t692 = extract<31:0>((v12052 + (v12043 * 0x2)))
  t693 = (v12059 & 0x784)
  t694 = (v10695 - v10680)
  t695 = (v11913 - v12071)
  t696 = (v12113 & 0x1ef)
  t697 = (v10680 - v10665)
  t698 = extract<31:0>((v12098 + (v12125 * 0x2)))
  t699 = (v12113 + zext<?>(v12134))
  t700 = (v12143 - v12140)
  t701 = (v12152 + 0x1ef)
  t702 = extract<31:0>(v12360)
  t703 = (v12362 & 0x1fffff)
  t704 = extract<31:0>((0x18 + v12360))
  t705 = (v12375 & 0x1fffff)
  t706 = extract<31:0>(v12390)
  t707 = (v12397 & 0x1fffff)
  t708 = (v12378 - v12367)
  t709 = (extract<31:0>(v12390) + zext<?>(v12412))
  t710 = (v12418 & 0x1fffff)
  t711 = extract<31:0>(v12470)
  t712 = (v12477 & 0x1fffff)
  t713 = (v12460 - v12400)
  t714 = (extract<31:0>(v12470) + zext<?>(v12490))
  t715 = (0x1fffff & v12496)
  t716 = (v12480 - v12514)
  t717 = extract<63:56>(v12301)
  t718 = extract<55:48>(v12301)
  t719 = extract<47:40>(v12301)
  t720 = extract<39:32>(v12301)
  t721 = extract<31:24>(v12301)
  t722 = extract<23:16>(v12301)
  t723 = extract<15:8>(v12301)
  t724 = ((((~(v12547) & ~(v12551)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v12538))
  t725 = zext<?>(v12627)
  t726 = extract<63:56>(v12694)
  t727 = extract<55:48>(v12694)
  t728 = extract<47:40>(v12694)
  t729 = extract<39:32>(v12694)
  t730 = extract<31:24>(v12694)
  t731 = extract<23:16>(v12694)
  t732 = extract<15:8>(v12694)
  t733 = (extract<31:0>(v12801) ^ extract<31:0>(v12823))
  t734 = (0xae76a325 * v12836)
  t735 = (extract<31:0>(v12858) ^ extract<31:0>(v12880))
  t736 = (0xdb4e72cb * v12887)
  t737 = (v12895 ^ v12844)
  t738 = extract<31:0>(v12915)
  t739 = extract<63:56>(v13100)
  t740 = extract<55:48>(v13100)
  t741 = extract<47:40>(v13100)
  t742 = extract<39:32>(v13100)
  t743 = extract<31:24>(v13100)
  t744 = extract<23:16>(v13100)
  t745 = extract<15:8>(v13100)
  t746 = extract<63:56>(v13203)
  t747 = extract<55:48>(v13203)
  t748 = extract<47:40>(v13203)
  t749 = extract<39:32>(v13203)
  t750 = extract<31:24>(v13203)
  t751 = extract<23:16>(v13203)
  t752 = extract<15:8>(v13203)
  t753 = extract<63:56>(v13240)
  t754 = extract<55:48>(v13240)
  t755 = extract<47:40>(v13240)
  t756 = extract<39:32>(v13240)
  t757 = extract<31:24>(v13240)
  t758 = extract<23:16>(v13240)
  t759 = extract<15:8>(v13240)
  t760 = extract<63:56>(v13305)
  t761 = extract<55:48>(v13305)
  t762 = extract<47:40>(v13305)
  t763 = extract<39:32>(v13305)
  t764 = extract<31:24>(v13305)
  t765 = extract<23:16>(v13305)
  t766 = extract<15:8>(v13305)
  t767 = extract<63:56>(v13330)
  t768 = extract<55:48>(v13330)
  t769 = extract<47:40>(v13330)
  t770 = extract<39:32>(v13330)
  t771 = extract<31:24>(v13330)
  t772 = extract<23:16>(v13330)
  t773 = extract<15:8>(v13330)
  t774 = extract<63:56>(v13502)
  t775 = extract<55:48>(v13502)
  t776 = extract<47:40>(v13502)
  t777 = extract<39:32>(v13502)
  t778 = extract<31:24>(v13502)
  t779 = extract<23:16>(v13502)
  t780 = extract<15:8>(v13502)
  t781 = extract<63:56>(v13763)
  t782 = extract<55:48>(v13763)
  t783 = extract<47:40>(v13763)
  t784 = extract<39:32>(v13763)
  t785 = extract<31:24>(v13763)
  t786 = extract<23:16>(v13763)
  t787 = extract<15:8>(v13763)
  t788 = extract<63:56>(v13769)
  t789 = extract<55:48>(v13769)
  t790 = extract<47:40>(v13769)
  t791 = extract<39:32>(v13769)
  t792 = extract<31:24>(v13769)
  t793 = extract<23:16>(v13769)
  t794 = extract<15:8>(v13769)
  t795 = extract<63:56>(v13777)
  t796 = extract<55:48>(v13777)
  t797 = extract<47:40>(v13777)
  t798 = extract<39:32>(v13777)
  t799 = extract<31:24>(v13777)
  t800 = extract<23:16>(v13777)
  t801 = extract<15:8>(v13777)
  t802 = extract<63:56>(v13807)
  t803 = extract<55:48>(v13807)
  t804 = extract<47:40>(v13807)
  t805 = extract<39:32>(v13807)
  t806 = extract<31:24>(v13807)
  t807 = extract<23:16>(v13807)
  t808 = extract<15:8>(v13807)
  t809 = extract<63:56>(v13787)
  t810 = extract<55:48>(v13787)
  t811 = extract<47:40>(v13787)
  t812 = extract<39:32>(v13787)
  t813 = extract<31:24>(v13787)
  t814 = extract<23:16>(v13787)
  t815 = extract<15:8>(v13787)
  t816 = extract<63:56>(v13791)
  t817 = extract<55:48>(v13791)
  t818 = extract<47:40>(v13791)
  t819 = extract<39:32>(v13791)
  t820 = extract<31:24>(v13791)
  t821 = extract<23:16>(v13791)
  t822 = extract<15:8>(v13791)
  t823 = extract<63:56>(v13793)
  t824 = extract<55:48>(v13793)
  t825 = extract<47:40>(v13793)
  t826 = extract<39:32>(v13793)
  t827 = extract<31:24>(v13793)
  t828 = extract<23:16>(v13793)
  t829 = extract<15:8>(v13793)
  t830 = extract<63:56>(v13799)
  t831 = extract<55:48>(v13799)
  t832 = extract<47:40>(v13799)
  t833 = extract<39:32>(v13799)
  t834 = extract<31:24>(v13799)
  t835 = extract<23:16>(v13799)
  t836 = extract<15:8>(v13799)
  t837 = extract<63:56>(v14179)
  t838 = extract<55:48>(v14179)
  t839 = extract<47:40>(v14179)
  t840 = extract<39:32>(v14179)
  t841 = extract<31:24>(v14179)
  t842 = extract<23:16>(v14179)
  t843 = extract<15:8>(v14179)
  t844 = extract<63:56>(v13809)
  t845 = extract<55:48>(v13809)
  t846 = extract<47:40>(v13809)
  t847 = extract<39:32>(v13809)
  t848 = extract<31:24>(v13809)
  t849 = extract<23:16>(v13809)
  t850 = extract<15:8>(v13809)
  t851 = extract<63:56>(v13813)
  t852 = extract<55:48>(v13813)
  t853 = extract<47:40>(v13813)
  t854 = extract<39:32>(v13813)
  t855 = extract<31:24>(v13813)
  t856 = extract<23:16>(v13813)
  t857 = extract<15:8>(v13813)
  t858 = concat(v13900, v13901, v13902, v13903, v13904, v13905, v13906, v13907, v13881, v13882, v13883, v13884, v13885, v13886, v13887, v13888)
  t859 = concat(v13941, v13942, v13943, v13944, v13945, v13946, v13947, v13948, v13930, v13931, v13932, v13933, v13934, v13935, v13936, v13937)
  t860 = concat(v14047, v14048, v14049, v14050, v14051, v14052, v14053, v14054, v14009, v14010, v14011, v14012, v14013, v14014, v14015, v14016)
  t861 = concat(v14237, v14238, v14239, v14240, v14241, v14242, v14243, v14244, v14226, v14227, v14228, v14229, v14230, v14231, v14232, v14233)
  t862 = concat(v14259, v14260, v14261, v14262, v14263, v14264, v14265, v14266, v14248, v14249, v14250, v14251, v14252, v14253, v14254, v14255)
  t863 = concat(v14300, v14301, v14302, v14303, v14304, v14305, v14306, v14307, v14281, v14282, v14283, v14284, v14285, v14286, v14287, v14288)
  t864 = concat(v14360, v14361, v14362, v14363, v14364, v14365, v14366, v14367, v14341, v14342, v14343, v14344, v14345, v14346, v14347, v14348)
  t865 = concat(v14390, v14391, v14392, v14393, v14394, v14395, v14396, v14397, v14371, v14372, v14373, v14374, v14375, v14376, v14377, v14378)
  t866 = concat(v14401, v14402, v14403, v14404, v14405, v14406, v14407, v14408, v14382, v14383, v14384, v14385, v14386, v14387, v14388, v14389)
  t867 = extract<63:56>(v15529)
  t868 = extract<55:48>(v15529)
  t869 = extract<47:40>(v15529)
  t870 = extract<39:32>(v15529)
  t871 = extract<31:24>(v15529)
  t872 = extract<23:16>(v15529)
  t873 = extract<15:8>(v15529)
  t874 = extract<63:56>(v15519)
  t875 = extract<55:48>(v15519)
  t876 = extract<47:40>(v15519)
  t877 = extract<39:32>(v15519)
  t878 = extract<31:24>(v15519)
  t879 = extract<23:16>(v15519)
  t880 = extract<15:8>(v15519)
  t881 = extract<63:56>(v15527)
  t882 = extract<55:48>(v15527)
  t883 = extract<47:40>(v15527)
  t884 = extract<39:32>(v15527)
  t885 = extract<31:24>(v15527)
  t886 = extract<23:16>(v15527)
  t887 = extract<15:8>(v15527)
  t888 = extract<63:56>(v15521)
  t889 = extract<55:48>(v15521)
  t890 = extract<47:40>(v15521)
  t891 = extract<39:32>(v15521)
  t892 = extract<31:24>(v15521)
  t893 = extract<23:16>(v15521)
  t894 = extract<15:8>(v15521)
  t895 = extract<63:56>(v15535)
  t896 = extract<55:48>(v15535)
  t897 = extract<47:40>(v15535)
  t898 = extract<39:32>(v15535)
  t899 = extract<31:24>(v15535)
  t900 = extract<23:16>(v15535)
  t901 = extract<15:8>(v15535)
  t902 = extract<63:56>(v15531)
  t903 = extract<55:48>(v15531)
  t904 = extract<47:40>(v15531)
  t905 = extract<39:32>(v15531)
  t906 = extract<31:24>(v15531)
  t907 = extract<23:16>(v15531)
  t908 = extract<15:8>(v15531)
  t909 = extract<63:56>(v15533)
  t910 = extract<55:48>(v15533)
  t911 = extract<47:40>(v15533)
  t912 = extract<39:32>(v15533)
  t913 = extract<31:24>(v15533)
  t914 = extract<23:16>(v15533)
  t915 = extract<15:8>(v15533)
  t916 = extract<63:56>(v15761)
  t917 = extract<55:48>(v15761)
  t918 = extract<47:40>(v15761)
  t919 = extract<39:32>(v15761)
  t920 = extract<31:24>(v15761)
  t921 = extract<23:16>(v15761)
  t922 = extract<15:8>(v15761)
  t923 = extract<63:56>(v15799)
  t924 = extract<55:48>(v15799)
  t925 = extract<47:40>(v15799)
  t926 = extract<39:32>(v15799)
  t927 = extract<31:24>(v15799)
  t928 = extract<23:16>(v15799)
  t929 = extract<15:8>(v15799)
  t930 = extract<63:56>(v15779)
  t931 = extract<55:48>(v15779)
  t932 = extract<47:40>(v15779)
  t933 = extract<39:32>(v15779)
  t934 = extract<31:24>(v15779)
  t935 = extract<23:16>(v15779)
  t936 = extract<15:8>(v15779)
  t937 = extract<63:56>(v15783)
  t938 = extract<55:48>(v15783)
  t939 = extract<47:40>(v15783)
  t940 = extract<39:32>(v15783)
  t941 = extract<31:24>(v15783)
  t942 = extract<23:16>(v15783)
  t943 = extract<15:8>(v15783)
  t944 = extract<63:56>(v15785)
  t945 = extract<55:48>(v15785)
  t946 = extract<47:40>(v15785)
  t947 = extract<39:32>(v15785)
  t948 = extract<31:24>(v15785)
  t949 = extract<23:16>(v15785)
  t950 = extract<15:8>(v15785)
  t951 = extract<63:56>(v15791)
  t952 = extract<55:48>(v15791)
  t953 = extract<47:40>(v15791)
  t954 = extract<39:32>(v15791)
  t955 = extract<31:24>(v15791)
  t956 = extract<23:16>(v15791)
  t957 = extract<15:8>(v15791)
  t958 = extract<63:56>(v16171)
  t959 = extract<55:48>(v16171)
  t960 = extract<47:40>(v16171)
  t961 = extract<39:32>(v16171)
  t962 = extract<31:24>(v16171)
  t963 = extract<23:16>(v16171)
  t964 = extract<15:8>(v16171)
  t965 = extract<63:56>(v15801)
  t966 = extract<55:48>(v15801)
  t967 = extract<47:40>(v15801)
  t968 = extract<39:32>(v15801)
  t969 = extract<31:24>(v15801)
  t970 = extract<23:16>(v15801)
  t971 = extract<15:8>(v15801)
  t972 = concat(v15933, v15934, v15935, v15936, v15937, v15938, v15939, v15940, v15922, v15923, v15924, v15925, v15926, v15927, v15928, v15929)
  t973 = concat(v16229, v16230, v16231, v16232, v16233, v16234, v16235, v16236, v16218, v16219, v16220, v16221, v16222, v16223, v16224, v16225)
  t974 = concat(v16251, v16252, v16253, v16254, v16255, v16256, v16257, v16258, v16240, v16241, v16242, v16243, v16244, v16245, v16246, v16247)
  t975 = concat(v16292, v16293, v16294, v16295, v16296, v16297, v16298, v16299, v16273, v16274, v16275, v16276, v16277, v16278, v16279, v16280)
  t976 = concat(v16352, v16353, v16354, v16355, v16356, v16357, v16358, v16359, v16333, v16334, v16335, v16336, v16337, v16338, v16339, v16340)
  t977 = concat(v16382, v16383, v16384, v16385, v16386, v16387, v16388, v16389, v16363, v16364, v16365, v16366, v16367, v16368, v16369, v16370)
  t978 = extract<63:56>(v17522)
  t979 = extract<55:48>(v17522)
  t980 = extract<47:40>(v17522)
  t981 = extract<39:32>(v17522)
  t982 = extract<31:24>(v17522)
  t983 = extract<23:16>(v17522)
  t984 = extract<15:8>(v17522)
  t985 = extract<63:56>(v17520)
  t986 = extract<55:48>(v17520)
  t987 = extract<47:40>(v17520)
  t988 = extract<39:32>(v17520)
  t989 = extract<31:24>(v17520)
  t990 = extract<23:16>(v17520)
  t991 = extract<15:8>(v17520)
  t992 = extract<63:56>(v17510)
  t993 = extract<55:48>(v17510)
  t994 = extract<47:40>(v17510)
  t995 = extract<39:32>(v17510)
  t996 = extract<31:24>(v17510)
  t997 = extract<23:16>(v17510)
  t998 = extract<15:8>(v17510)
  t999 = extract<63:56>(v17518)
  t1000 = extract<55:48>(v17518)
  t1001 = extract<47:40>(v17518)
  t1002 = extract<39:32>(v17518)
  t1003 = extract<31:24>(v17518)
  t1004 = extract<23:16>(v17518)
  t1005 = extract<15:8>(v17518)
  t1006 = extract<63:56>(v17526)
  t1007 = extract<55:48>(v17526)
  t1008 = extract<47:40>(v17526)
  t1009 = extract<39:32>(v17526)
  t1010 = extract<31:24>(v17526)
  t1011 = extract<23:16>(v17526)
  t1012 = extract<15:8>(v17526)
  t1013 = extract<63:56>(v17524)
  t1014 = extract<55:48>(v17524)
  t1015 = extract<47:40>(v17524)
  t1016 = extract<39:32>(v17524)
  t1017 = extract<31:24>(v17524)
  t1018 = extract<23:16>(v17524)
  t1019 = extract<15:8>(v17524)
  t1020 = extract<63:56>(v17933)
  t1021 = extract<55:48>(v17933)
  t1022 = extract<47:40>(v17933)
  t1023 = extract<39:32>(v17933)
  t1024 = extract<31:24>(v17933)
  t1025 = extract<23:16>(v17933)
  t1026 = extract<15:8>(v17933)
  t1027 = extract<63:56>(v19030)
  t1028 = extract<55:48>(v19030)
  t1029 = extract<47:40>(v19030)
  t1030 = extract<39:32>(v19030)
  t1031 = extract<31:24>(v19030)
  t1032 = extract<23:16>(v19030)
  t1033 = extract<15:8>(v19030)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14119af91: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b64083: mov rbp, rsp
    rbp = v2770;

    // 0x140b6408d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140b64095: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140b640bd: mov r15, rsi
    r15 = v2822;

    // 0x140b640de: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140b640fa: setb bl
    rbx = t1;

    // 0x140b64112: mov rdx, rax
    rdx = v2909;

    // 0x140b64145: mov rdi, rcx
    rdi = v2977;

    // 0x140b64148: mov r9, rcx
    r9 = v2977;

    // 0x140b6414b: xor rdi, rsi
    rdi = v2979;

    // 0x140b64152: mov rcx, rdi
    rcx = v2992;

    // 0x140b64159: mov rdx, rdi
    rdx = v2992;

    // 0x140b64160: shr rdx, cl
    rdx = v3007;

    // 0x140b64170: mov r8, r9
    r8 = v2983;

    // 0x140b64173: mov r10, r9
    r10 = v2983;

    // 0x140b64176: xor r8, rdi
    r8 = v3028;

    // 0x140b6417d: mov rcx, r8
    rcx = v3041;

    // 0x140b64184: mov r9, r8
    r9 = v3041;

    // 0x140b641a6: mov rdi, r10
    rdi = v3032;

    // 0x140b641ad: xor rdi, rsi
    rdi = v3092;

    // 0x140b641b4: mov rcx, rdi
    rcx = v3114;

    // 0x140b641bb: mov r8, rdi
    r8 = v3114;

    // 0x140b641dc: mov r14, r9
    r14 = v3081;

    // 0x140b641f3: mov edx, ebx
    rdx = t2;

    // 0x140b641f5: or dl, r15b
    rdx = t3;

    // 0x140b641fb: imul rax, rdx
    rax = v2940;

    // 0x140b641ff: mov rbx, rdx
    rbx = v3202;

    // 0x140b6422a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140b64232: add rdx, rsi
    rdx = t4;

    // 0x140b64249: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140b64258: sub r15, r11
    r15 = t5;

    // 0x140b6427a: mov r9, r10
    r9 = v3032;

    // 0x140b6427d: xor r9, r8
    r9 = v3319;

    // 0x140b64284: mov rcx, r9
    rcx = v3330;

    // 0x140b6428b: mov r10, r9
    r10 = v3330;

    // 0x140b642ac: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140b642b7: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140b642c0: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140b642d8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140b642e7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140b642f6: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140b64305: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140b64314: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140b64323: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2958;

    // 0x140b64327: mov r9, qword ptr [rbp - 0x118]
    r9 = v2867;

    // 0x140b6433c: lea rcx, [rdi + r15]
    rcx = t6;

    // 0x140b64344: mov r9, rax
    r9 = v3519;

    // 0x140b6434e: mov rax, r14
    rax = v3534;

    // 0x140b64351: sub rax, r11
    rax = t7;

    // 0x140b64354: add rdi, rax
    rdi = t8;

    // 0x140b64357: sub rdi, rcx
    rdi = v3546;

    // 0x140b6435a: add rsi, r11
    rsi = t9;

    // 0x140b6435d: add rsi, rcx
    rsi = v3562;

    // 0x140b64360: imul rdi, rbx
    rdi = v3554;

    // 0x140b64364: add rsi, rdi
    rsi = t10;

    // 0x140b64395: lea rsi, [rdx + r15]
    rsi = t11;

    // 0x140b6439d: add rdx, rax
    rdx = t12;

    // 0x140b643a0: sub rdx, rsi
    rdx = v3630;

    // 0x140b643a3: add rcx, r11
    rcx = t13;

    // 0x140b643a6: add rcx, rsi
    rcx = v3646;

    // 0x140b643a9: imul rdx, rbx
    rdx = v3638;

    // 0x140b643ad: add rcx, rdx
    rcx = t14;

    // 0x140b643db: lea rsi, [rdx + r15]
    rsi = t15;

    // 0x140b643e3: add rdx, rax
    rdx = t16;

    // 0x140b643e6: sub rdx, rsi
    rdx = v3714;

    // 0x140b643e9: add rcx, r11
    rcx = t17;

    // 0x140b643f3: add rcx, rsi
    rcx = v3730;

    // 0x140b643f6: imul rdx, rbx
    rdx = v3722;

    // 0x140b643fa: add rcx, rdx
    rcx = t18;

    // 0x140b6442f: lea rsi, [rdx + r15]
    rsi = t19;

    // 0x140b64442: add rdx, rax
    rdx = t20;

    // 0x140b64445: sub rdx, rsi
    rdx = v3842;

    // 0x140b64448: add rcx, r11
    rcx = t21;

    // 0x140b6444b: add rcx, rsi
    rcx = v3858;

    // 0x140b64452: imul rdx, rbx
    rdx = v3850;

    // 0x140b64456: add rcx, rdx
    rcx = t22;

    // 0x140b6446a: mov rcx, r9
    rcx = v3532;

    // 0x140b64471: sub rax, rcx
    rax = v3538;

    // 0x140b64474: add rcx, r11
    rcx = v3281;

    // 0x140b64477: imul rax, rbx
    rax = v3918;

    // 0x140b64485: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x140b644c3: imul rcx, r8
    rcx = t23;

    // 0x140b644cc: mov eax, ecx
    rax = t24;

    // 0x140b644ce: and eax, edx
    rax = t25;

    // 0x140b644d0: mov ebx, eax
    rbx = t25;

    // 0x140b644d5: lea eax, [r11 + rcx]
    rax = t26;

    // 0x140b644d9: and eax, edx
    rax = t27;

    // 0x140b644db: lea edi, [r11 + rcx]
    rdi = t28;

    // 0x140b644df: add edi, 0x28
    rdi = t29;

    // 0x140b644e2: and edi, edx
    rdi = t30;

    // 0x140b644e4: mov r10, r11
    r10 = v4003;

    // 0x140b644eb: mov rsi, rcx
    rsi = v4007;

    // 0x140b644ee: mov r8, rcx
    r8 = v4007;

    // 0x140b644f8: shr rsi, 0x15
    rsi = t31;

    // 0x140b644fc: mov ecx, esi
    rcx = t32;

    // 0x140b644fe: and ecx, edx
    rcx = t33;

    // 0x140b64515: lea edx, [r10 + rsi]
    rdx = t34;

    // 0x140b64519: and edx, r13d
    rdx = t35;

    // 0x140b64521: adc eax, esi
    rax = t36;

    // 0x140b64523: mov ebx, eax
    rbx = t36;

    // 0x140b64525: shl rax, 0x15
    rax = t37;

    // 0x140b64529: or rdi, rax
    rdi = t38;

    // 0x140b6452c: and ebx, r13d
    rbx = t39;

    // 0x140b6452f: mov r15, r11
    r15 = v4003;

    // 0x140b64536: shr r8, 0x2a
    r8 = t40;

    // 0x140b6453a: mov eax, r8d
    rax = t41;

    // 0x140b6453d: and eax, r13d
    rax = t42;

    // 0x140b6456a: lea eax, [r15 + r8]
    rax = t43;

    // 0x140b6456e: lea r10d, [rcx + rax]
    r10 = t43;

    // 0x140b64578: and r10d, r9d
    r10 = t44;

    // 0x140b6457d: adc eax, ecx
    rax = t45;

    // 0x140b6457f: mov ebx, eax
    rbx = t45;

    // 0x140b64581: shl rax, 0x2a
    rax = t46;

    // 0x140b6458f: and rdi, rdx
    rdi = t47;

    // 0x140b64592: or rdi, rax
    rdi = t48;

    // 0x140b64595: and ebx, r9d
    rbx = t49;

    // 0x140b6459c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4007;

    // 0x140b645a3: mov rax, rdx
    rax = v4360;

    // 0x140b645a6: shr rax, 0x3f
    rax = t50;

    // 0x140b645b1: xor r11d, eax
    r11 = t51;

    // 0x140b645b7: seta al
    rax = t52;

    // 0x140b645ba: xor al, r11b
    rax = t53;

    // 0x140b645c1: seta bl
    rbx = t54;

    // 0x140b645db: xor cl, al
    rcx = t55;

    // 0x140b645dd: movzx eax, cl
    rax = t56;

    // 0x140b645e0: shl rax, 0x3f
    rax = t57;

    // 0x140b645e4: btr rdi, 0x3f
    rdi = t58;

    // 0x140b645f0: sub rdi, r9
    rdi = t59;

    // 0x140b645f3: add rdi, rax
    rdi = t60;

    // 0x140b64618: mov rax, qword ptr [rbp - 0x10]
    rax = v2822;

    // 0x140b6462c: lea eax, [rdi + rdx]
    rax = t61;

    // 0x140b64634: and eax, ebx
    rax = t62;

    // 0x140b64636: lea r15d, [rdi + rdx]
    r15 = t63;

    // 0x140b6463a: add r15d, 0x28
    r15 = t64;

    // 0x140b6463e: and r15d, ebx
    r15 = t65;

    // 0x140b64647: mov rcx, rdi
    rcx = v4540;

    // 0x140b6464a: mov r10, rdi
    r10 = v4540;

    // 0x140b64657: seta r11b
    r11 = t66;

    // 0x140b6465b: add ecx, r11d
    rcx = t67;

    // 0x140b6465e: add esi, ecx
    rsi = t68;

    // 0x140b64660: mov eax, esi
    rax = t68;

    // 0x140b64662: and eax, r13d
    rax = t69;

    // 0x140b6466c: setb r9b
    r9 = t70;

    // 0x140b64670: add esi, r9d
    rsi = t71;

    // 0x140b64673: mov rdi, rsi
    rdi = v4651;

    // 0x140b64676: shl rdi, 0x15
    rdi = t72;

    // 0x140b6467a: or r15, rdi
    r15 = t73;

    // 0x140b6467d: mov rdi, r10
    rdi = v4579;

    // 0x140b64680: mov rbx, r10
    rbx = v4579;

    // 0x140b64694: seta r14b
    r14 = t74;

    // 0x140b646a0: sete al
    rax = t75;

    // 0x140b646a3: mov ecx, eax
    rcx = t76;

    // 0x140b646a5: and ecx, r11d
    rcx = t77;

    // 0x140b646a8: or ecx, r14d
    rcx = t78;

    // 0x140b646ab: add ecx, edi
    rcx = t78;

    // 0x140b646ad: add r8d, ecx
    r8 = t79;

    // 0x140b646b0: mov edi, r8d
    rdi = t79;

    // 0x140b646b3: and edi, r13d
    rdi = t80;

    // 0x140b646bf: sete r10b
    r10 = t81;

    // 0x140b646c3: and r10d, r9d
    r10 = t82;

    // 0x140b646c6: add r10d, r8d
    r10 = t83;

    // 0x140b646c9: or esi, r10d
    rsi = t84;

    // 0x140b646cc: shl r10, 0x2a
    r10 = t85;

    // 0x140b646da: and r15, r8
    r15 = t86;

    // 0x140b646dd: or r15, r10
    r15 = t87;

    // 0x140b646e0: mov r8, rbx
    r8 = v4677;

    // 0x140b646e7: xor r8d, dword ptr [rbp - 0xa8]
    r8 = t88;

    // 0x140b646f1: seta dl
    rdx = t89;

    // 0x140b646f4: and al, r11b
    rax = t90;

    // 0x140b646f7: or r14b, al
    r14 = t91;

    // 0x140b64700: sete al
    rax = t92;

    // 0x140b64703: and al, r14b
    rax = t93;

    // 0x140b64706: or al, dl
    rax = t94;

    // 0x140b64708: xor al, r8b
    rax = t95;

    // 0x140b64711: sete cl
    rcx = t96;

    // 0x140b64714: and r9b, cl
    r9 = t97;

    // 0x140b64717: xor r9b, al
    r9 = t98;

    // 0x140b6471a: movzx eax, r9b
    rax = t99;

    // 0x140b6471e: shl rax, 0x3f
    rax = t100;

    // 0x140b64722: btr r15, 0x3f
    r15 = t101;

    // 0x140b6472e: sub r15, r11
    r15 = t102;

    // 0x140b64731: add r15, rax
    r15 = t103;

    // 0x140b64750: mov rdi, rax
    rdi = v4968;

    // 0x140b64790: mov rbx, rdi
    rbx = v4983;

    // 0x140b6481c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3285;

    // 0x140b64820: sub rdx, rax
    rdx = t104;

    // 0x140b6482d: add rcx, rdx
    rcx = t105;

    // 0x140b64830: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3281;

    // 0x140b64837: mov r14, r11
    r14 = v4948;

    // 0x140b6483a: sub rdx, r11
    rdx = t106;

    // 0x140b6483d: add rdx, rax
    rdx = t107;

    // 0x140b6484a: add rax, rdx
    rax = t108;

    // 0x140b6484d: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3532;

    // 0x140b64858: add rax, rcx
    rax = v5362;

    // 0x140b6485b: mov r13, rax
    r13 = v5376;

    // 0x140b64868: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4007;

    // 0x140b6486f: mov rdx, r12
    rdx = v5388;

    // 0x140b64872: xor rdx, rax
    rdx = t109;

    // 0x140b64875: imul rdx, rax
    rdx = t110;

    // 0x140b64879: mov rcx, rdx
    rcx = v5399;

    // 0x140b6487c: shr rcx, 0x3c
    rcx = t111;

    // 0x140b64880: mov rdi, rdx
    rdi = v5399;

    // 0x140b64883: shr rdi, 0x20
    rdi = t112;

    // 0x140b64887: shr rdi, cl
    rdi = t113;

    // 0x140b6488a: xor rdi, rdx
    rdi = t114;

    // 0x140b6488d: mov r10, rdi
    r10 = v5428;

    // 0x140b6489a: mov r9, r12
    r9 = v5388;

    // 0x140b6489d: xor r9, rdi
    r9 = t115;

    // 0x140b648a0: imul r9, rdi
    r9 = t116;

    // 0x140b648a4: mov rcx, r9
    rcx = v5448;

    // 0x140b648a7: shr rcx, 0x3c
    rcx = t117;

    // 0x140b648ab: mov rdx, r9
    rdx = v5448;

    // 0x140b648ae: shr rdx, 0x20
    rdx = t118;

    // 0x140b648b2: shr rdx, cl
    rdx = t119;

    // 0x140b648b5: imul r10, rax
    r10 = t120;

    // 0x140b648b9: xor rdx, r9
    rdx = t121;

    // 0x140b648bc: imul rdx, rdi
    rdx = t122;

    // 0x140b648c0: xor rdx, r10
    rdx = t123;

    // 0x140b648cd: mov rdi, r12
    rdi = v5388;

    // 0x140b648d0: xor rdi, rax
    rdi = t124;

    // 0x140b648d3: imul rdi, rax
    rdi = t125;

    // 0x140b648d7: mov rcx, rdi
    rcx = v5510;

    // 0x140b648da: shr rcx, 0x3c
    rcx = t126;

    // 0x140b648de: mov r9, rdi
    r9 = v5510;

    // 0x140b648e1: shr r9, 0x20
    r9 = t127;

    // 0x140b648e5: shr r9, cl
    r9 = t128;

    // 0x140b648f2: xor rcx, rdx
    rcx = t129;

    // 0x140b648f5: xor r9, rdi
    r9 = t130;

    // 0x140b648f8: imul r9, rax
    r9 = t131;

    // 0x140b648fc: xor r9, r10
    r9 = t132;

    // 0x140b64910: xor rdi, r9
    rdi = t133;

    // 0x140b64936: mov rax, rdx
    rax = v5638;

    // 0x140b6493c: mov r14, qword ptr [rbp - 0x120]
    r14 = v3491;

    // 0x140b64943: sub r14, rdx
    r14 = t134;

    // 0x140b64946: mov rbx, rdx
    rbx = v5638;

    // 0x140b6494b: or rdi, rcx
    rdi = t135;

    // 0x140b6494e: sete dl
    rdx = t136;

    // 0x140b6495b: mov rdi, r12
    rdi = v5388;

    // 0x140b6495e: xor rdi, rsi
    rdi = t137;

    // 0x140b64961: imul rdi, rsi
    rdi = t138;

    // 0x140b64965: mov rcx, rdi
    rcx = v5689;

    // 0x140b64968: shr rcx, 0x3c
    rcx = t139;

    // 0x140b6496c: mov r9, rdi
    r9 = v5689;

    // 0x140b6496f: shr r9, 0x20
    r9 = t140;

    // 0x140b64973: shr r9, cl
    r9 = t141;

    // 0x140b64976: xor r9, rdi
    r9 = t142;

    // 0x140b64979: imul r9, rsi
    r9 = t143;

    // 0x140b6497d: xor r9, r10
    r9 = t144;

    // 0x140b64992: sete cl
    rcx = t145;

    // 0x140b64995: and ecx, edx
    rcx = t146;

    // 0x140b6499b: imul r14, rcx
    r14 = t147;

    // 0x140b6499f: add r14, rax
    r14 = t148;

    // 0x140b649ac: mov r8, qword ptr [rbp - 0x68]
    r8 = v2794;

    // 0x140b649b3: mov r10, qword ptr [rbp - 0x18]
    r10 = v2792;

    // 0x140b649b7: mov r12, rbx
    r12 = v5660;

    // 0x140b649ce: mov rdx, r11
    rdx = v5370;

    // 0x140b649d5: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2909;

    // 0x140b649dc: sub rax, rcx
    rax = v5824;

    // 0x140b649e2: add r9, rcx
    r9 = v5840;

    // 0x140b649e5: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3208;

    // 0x140b649e9: imul rax, rsi
    rax = v5832;

    // 0x140b64a01: mov rcx, r8
    rcx = v5783;

    // 0x140b64a28: mov r11, rcx
    r11 = v5883;

    // 0x140b64a40: mov r8, rdx
    r8 = v5816;

    // 0x140b64a46: sub rax, rcx
    rax = v5942;

    // 0x140b64a4c: add r9, rcx
    r9 = v5958;

    // 0x140b64a4f: imul rax, rsi
    rax = v5950;

    // 0x140b64a83: mov r13, r8
    r13 = v5940;

    // 0x140b64a89: sub rax, rcx
    rax = v6035;

    // 0x140b64a8f: mov r8, r10
    r8 = v5792;

    // 0x140b64a92: add rdx, rcx
    rdx = v6051;

    // 0x140b64a95: imul rax, rsi
    rax = v6043;

    // 0x140b64aa3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3771;

    // 0x140b64aac: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3676;

    // 0x140b64ab6: mov rsi, rcx
    rsi = v6096;

    // 0x140b64ad3: mov rdi, rdx
    rdi = v6160;

    // 0x140b64ad6: sub r14, qword ptr [rbp - 0x28]
    r14 = v5773;

    // 0x140b64b7f: mov r14, r13
    r14 = v6033;

    // 0x140b64b89: sub rax, rcx
    rax = v6429;

    // 0x140b64b8f: add rdx, rcx
    rdx = v6445;

    // 0x140b64b92: mov r12, qword ptr [rbp - 0x78]
    r12 = v3208;

    // 0x140b64b96: imul rax, r12
    rax = v6437;

    // 0x140b64ba4: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3478;

    // 0x140b64bab: shr rdx, 2
    rdx = t149;

    // 0x140b64bc0: imul edx, r13d
    rdx = t150;

    // 0x140b64bc4: mov r11, qword ptr [rbp - 0x50]
    r11 = v3899;

    // 0x140b64bce: lea ecx, [r11 + rdx]
    rcx = t150;

    // 0x140b64bd2: mov rsi, rdx
    rsi = v6513;

    // 0x140b64bd5: mov edx, ecx
    rdx = t150;

    // 0x140b64bd7: sub ecx, r10d
    rcx = t150;

    // 0x140b64bda: sub ecx, r10d
    rcx = t150;

    // 0x140b64be7: mov ebx, esi
    rbx = t150;

    // 0x140b64be9: mov r8, rsi
    r8 = v6530;

    // 0x140b64bf8: and ebx, eax
    rbx = t151;

    // 0x140b64bfa: and edx, eax
    rdx = t152;

    // 0x140b64bfc: mov r9d, ecx
    r9 = t150;

    // 0x140b64bff: and r9d, eax
    r9 = t153;

    // 0x140b64c02: mov edi, ecx
    rdi = t150;

    // 0x140b64c04: and edi, 0x35004
    rdi = t154;

    // 0x140b64c0a: add edi, edi
    rdi = t155;

    // 0x140b64c0c: lea esi, [rcx + 0x75004]
    rsi = t156;

    // 0x140b64c12: and esi, eax
    rsi = t157;

    // 0x140b64c14: neg edi
    rdi = t158;

    // 0x140b64c1c: shr r8d, 0x13
    r8 = t159;

    // 0x140b64c2e: lea ecx, [rcx + rdi + 0x75004]
    rcx = t160;

    // 0x140b64c35: adc r8w, ax
    r8 = t161;

    // 0x140b64c39: sub r8d, r10d
    r8 = t162;

    // 0x140b64c3c: mov eax, r9d
    rax = t153;

    // 0x140b64c3f: shr eax, 0x12
    rax = t163;

    // 0x140b64c42: lea eax, [rax + r8*2]
    rax = t164;

    // 0x140b64c46: and eax, 0x795
    rax = t165;

    // 0x140b64c50: and ecx, edx
    rcx = t166;

    // 0x140b64c5b: adc ax, 0
    rax = t167;

    // 0x140b64c62: adc r8w, 0
    r8 = t168;

    // 0x140b64c67: sub r8d, eax
    r8 = t169;

    // 0x140b64c85: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5796;

    // 0x140b64c90: mov r14, qword ptr [rbp - 0x80]
    r14 = v2909;

    // 0x140b64c97: sub rax, rcx
    rax = v6836;

    // 0x140b64c9e: add rdx, rcx
    rdx = v6852;

    // 0x140b64ca1: imul rax, r12
    rax = v6844;

    // 0x140b64caf: shl r8d, 0x13
    r8 = t170;

    // 0x140b64cba: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3938;

    // 0x140b64ccc: mov rax, qword ptr [rbp - 0xb0]
    rax = v3592;

    // 0x140b64ceb: mov r10, rcx
    r10 = v6910;

    // 0x140b64cf0: mov r9, rax
    r9 = v6923;

    // 0x140b64cf9: mov rax, rdx
    rax = v6953;

    // 0x140b64d6d: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5022;

    // 0x140b64d78: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5623;

    // 0x140b64d7c: lea rdx, [rsi + rdx]
    rdx = v7179;

    // 0x140b64d80: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6178;

    // 0x140b64d95: mov r8, r9
    r8 = v7205;

    // 0x140b64da2: mov r12, qword ptr [rbp - 0x68]
    r12 = v2794;

    // 0x140b64db6: mov r10, qword ptr [rbp - 0x20]
    r10 = v5796;

    // 0x140b64dbe: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3532;

    // 0x140b64dcc: sub rax, rcx
    rax = v7246;

    // 0x140b64dcf: imul rax, qword ptr [rbp - 0x78]
    rax = v7254;

    // 0x140b64dd8: add rdx, rcx
    rdx = v7266;

    // 0x140b64de5: mov rax, qword ptr [rbp - 0x60]
    rax = v2958;

    // 0x140b64df1: mov rdx, rsi
    rdx = v7193;

    // 0x140b64dfb: mov r9, rax
    r9 = v7310;

    // 0x140b64e16: mov rbx, rdx
    rbx = v7314;

    // 0x140b64e95: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5862;

    // 0x140b64e9c: mov r8, qword ptr [rbp - 0x150]
    r8 = v5894;

    // 0x140b64eb1: mov r14, r9
    r14 = v7600;

    // 0x140b64ede: mov rsi, r12
    rsi = v7217;

    // 0x140b64ef5: add rdx, rcx
    rdx = v7658;

    // 0x140b64ef8: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2854;

    // 0x140b64f03: mov rax, qword ptr [rbp - 0x80]
    rax = v2909;

    // 0x140b64f0a: sub rax, rdx
    rax = v7686;

    // 0x140b64f0d: mov rcx, rax
    rcx = v7694;

    // 0x140b64f21: add rdi, rdx
    rdi = v7714;

    // 0x140b64f24: mov r12, qword ptr [rbp - 0x10]
    r12 = v2822;

    // 0x140b64f2c: add rdi, rax
    rdi = v7722;

    // 0x140b64f40: mov r15, rsi
    r15 = v7646;

    // 0x140b64f77: mov r11, rcx
    r11 = v7803;

    // 0x140b64f84: mov r8, qword ptr [rbp - 0x118]
    r8 = v2867;

    // 0x140b64f8b: mov rdi, r8
    rdi = v7815;

    // 0x140b64f8e: xor rdi, rsi
    rdi = v7813;

    // 0x140b64f95: mov rcx, rdi
    rcx = v7826;

    // 0x140b64f9c: mov rax, rdi
    rax = v7826;

    // 0x140b64faa: add r11, rdx
    r11 = v7811;

    // 0x140b64fc5: mov rsi, r8
    rsi = v7815;

    // 0x140b64fc8: mov rbx, r8
    rbx = v7815;

    // 0x140b64fcb: xor rsi, rdx
    rsi = v7889;

    // 0x140b64fd2: mov rcx, rsi
    rcx = v7902;

    // 0x140b64fd9: mov rdi, rsi
    rdi = v7902;

    // 0x140b64ff7: mov r11, rbx
    r11 = v7893;

    // 0x140b64ffa: xor r11, r8
    r11 = v7949;

    // 0x140b65001: mov rcx, r11
    rcx = v7960;

    // 0x140b65008: mov rsi, r11
    rsi = v7960;

    // 0x140b65033: mov r8, rbx
    r8 = v7893;

    // 0x140b65036: xor r8, rdi
    r8 = v8017;

    // 0x140b6503d: mov rcx, r8
    rcx = v8028;

    // 0x140b65044: mov r11, r8
    r11 = v8028;

    // 0x140b65090: mov r8, rbx
    r8 = v7893;

    // 0x140b65093: xor r8, rdi
    r8 = v8127;

    // 0x140b6509a: mov rcx, r8
    rcx = v8138;

    // 0x140b650a1: mov r11, r8
    r11 = v8138;

    // 0x140b650b5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5978;

    // 0x140b650e7: mov rsi, rax
    rsi = v8212;

    // 0x140b650fb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3032;

    // 0x140b650ff: xor rdi, rax
    rdi = v8232;

    // 0x140b65106: mov rcx, rdi
    rcx = v8243;

    // 0x140b6510d: mov r8, rdi
    r8 = v8243;

    // 0x140b65147: sub rax, rdx
    rax = v8325;

    // 0x140b6514e: add rax, rdx
    rax = v8301;

    // 0x140b65151: mov rsi, r8
    rsi = v8283;

    // 0x140b65154: sub rsi, rax
    rsi = v8347;

    // 0x140b65161: mov r9, qword ptr [rbp - 0x30]
    r9 = v3676;

    // 0x140b65165: mov r11, r9
    r11 = v8359;

    // 0x140b65168: xor r11, rdi
    r11 = v8357;

    // 0x140b6516f: mov rcx, r11
    rcx = v8370;

    // 0x140b65176: mov r8, r11
    r8 = v8370;

    // 0x140b6519e: mov r11, r9
    r11 = v8359;

    // 0x140b651a1: xor r11, rsi
    r11 = v8420;

    // 0x140b651a8: mov rcx, r11
    rcx = v8431;

    // 0x140b651af: mov rdi, r11
    rdi = v8431;

    // 0x140b651cd: mov r11, r9
    r11 = v8359;

    // 0x140b651d0: xor r11, rsi
    r11 = v8478;

    // 0x140b651d7: mov rcx, r11
    rcx = v8489;

    // 0x140b651de: mov rbx, r11
    rbx = v8489;

    // 0x140b6520c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3532;

    // 0x140b65224: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6344;

    // 0x140b6522b: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6550;

    // 0x140b65246: mov r11, r9
    r11 = v8359;

    // 0x140b65249: xor r11, r8
    r11 = v8593;

    // 0x140b65250: mov rcx, r11
    rcx = v8604;

    // 0x140b65257: mov r14, r11
    r14 = v8604;

    // 0x140b6526b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6073;

    // 0x140b6527c: mov rsi, r13
    rsi = v7678;

    // 0x140b652a3: mov r14, r8
    r14 = v8687;

    // 0x140b652b7: xor r9, rsi
    r9 = v8707;

    // 0x140b652be: mov rcx, r9
    rcx = v8716;

    // 0x140b652c5: mov r11, r9
    r11 = v8716;

    // 0x140b652d9: add r10, rax
    r10 = v8339;

    // 0x140b652dc: sub r11, r10
    r11 = v8756;

    // 0x140b652df: mov r9, r10
    r9 = v8763;

    // 0x140b652f2: mov r11, r12
    r11 = v7730;

    // 0x140b65302: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4007;

    // 0x140b65309: xor rdi, rsi
    rdi = t171;

    // 0x140b6530c: imul rdi, rsi
    rdi = t172;

    // 0x140b65310: mov rcx, rdi
    rcx = v8813;

    // 0x140b65313: shr rcx, 0x3c
    rcx = t173;

    // 0x140b65317: mov r8, rdi
    r8 = v8813;

    // 0x140b6531a: shr r8, 0x20
    r8 = t174;

    // 0x140b6531e: shr r8, cl
    r8 = t175;

    // 0x140b65321: mov rax, qword ptr [rbp - 0x58]
    rax = v5751;

    // 0x140b6532c: xor r8, rdi
    r8 = t176;

    // 0x140b6532f: imul r8, rsi
    r8 = t177;

    // 0x140b65333: xor r8, qword ptr [rbp - 0x100]
    r8 = t178;

    // 0x140b6535b: sub rsi, rcx
    rsi = v8919;

    // 0x140b65369: mov rcx, r8
    rcx = v8873;

    // 0x140b6536c: sub rcx, r10
    rcx = v8946;

    // 0x140b6536f: sub rcx, rdx
    rcx = v8948;

    // 0x140b65372: sub rcx, rsi
    rcx = v8956;

    // 0x140b6537f: add rdi, rcx
    rdi = t179;

    // 0x140b6538c: mov r12, qword ptr [rbp - 0x28]
    r12 = v7314;

    // 0x140b65390: mov rbx, r12
    rbx = v8984;

    // 0x140b65393: xor rbx, r11
    rbx = v8982;

    // 0x140b6539a: mov rcx, rbx
    rcx = v8995;

    // 0x140b653a1: mov r8, rbx
    r8 = v8995;

    // 0x140b653b5: mov r15, r12
    r15 = v8984;

    // 0x140b653b8: mov rdx, r12
    rdx = v8984;

    // 0x140b653bb: xor r15, r14
    r15 = v9024;

    // 0x140b653c2: mov rcx, r15
    rcx = v9037;

    // 0x140b653c9: mov r12, r15
    r12 = v9037;

    // 0x140b653f7: mov rax, qword ptr [rbp - 0x98]
    rax = v6742;

    // 0x140b653fe: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6892;

    // 0x140b65405: lea r11d, [rcx + rax + 0x1e500000]
    r11 = t180;

    // 0x140b6541a: mov r15, rdx
    r15 = v9028;

    // 0x140b6541d: xor r15, r14
    r15 = v9125;

    // 0x140b65424: mov rcx, r15
    rcx = v9136;

    // 0x140b6542b: mov r12, r15
    r12 = v9136;

    // 0x140b6543f: mov rax, qword ptr [rbp - 0xf8]
    rax = v6467;

    // 0x140b65472: mov r15, rdx
    r15 = v9028;

    // 0x140b65475: mov r10, rdx
    r10 = v9028;

    // 0x140b65478: xor r15, r14
    r15 = v9213;

    // 0x140b6547f: mov rcx, r15
    rcx = v9226;

    // 0x140b65486: mov r12, r15
    r12 = v9226;

    // 0x140b654bd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3491;

    // 0x140b654c4: mov r14, rdx
    r14 = v9305;

    // 0x140b654c7: xor r14, r12
    r14 = t181;

    // 0x140b654ca: imul r14, r12
    r14 = t182;

    // 0x140b654ce: mov rcx, r14
    rcx = v9316;

    // 0x140b654d1: shr rcx, 0x3c
    rcx = t183;

    // 0x140b654d5: mov r15, r14
    r15 = v9316;

    // 0x140b654d8: shr r15, 0x20
    r15 = t184;

    // 0x140b654dc: shr r15, cl
    r15 = t185;

    // 0x140b654df: xor r15, r14
    r15 = t186;

    // 0x140b654ec: mov r14, rdx
    r14 = v9305;

    // 0x140b654ef: xor r14, r13
    r14 = t187;

    // 0x140b654f2: imul r14, r13
    r14 = t188;

    // 0x140b654f6: mov rcx, r14
    rcx = v9363;

    // 0x140b654f9: shr rcx, 0x3c
    rcx = t189;

    // 0x140b654fd: mov rax, r14
    rax = v9363;

    // 0x140b65500: shr rax, 0x20
    rax = t190;

    // 0x140b65504: shr rax, cl
    rax = t191;

    // 0x140b65507: imul r15, r12
    r15 = t192;

    // 0x140b6550b: xor rax, r14
    rax = t193;

    // 0x140b6550e: imul rax, r13
    rax = t194;

    // 0x140b65512: xor r15, rax
    r15 = t195;

    // 0x140b6551f: mov r12, rdx
    r12 = v9305;

    // 0x140b65522: xor r12, r14
    r12 = t196;

    // 0x140b65525: imul r12, r14
    r12 = t197;

    // 0x140b65529: mov rcx, r12
    rcx = v9425;

    // 0x140b6552c: shr rcx, 0x3c
    rcx = t198;

    // 0x140b65530: mov r13, r12
    r13 = v9425;

    // 0x140b65533: shr r13, 0x20
    r13 = t199;

    // 0x140b65537: shr r13, cl
    r13 = t200;

    // 0x140b65544: xor rcx, r15
    rcx = t201;

    // 0x140b65547: xor r13, r12
    r13 = t202;

    // 0x140b6554a: imul r13, r14
    r13 = t203;

    // 0x140b6554e: xor r13, rax
    r13 = t204;

    // 0x140b6555b: xor r15, r13
    r15 = t205;

    // 0x140b6555e: or r15, rcx
    r15 = t206;

    // 0x140b6556b: xor rdx, r14
    rdx = t207;

    // 0x140b6556e: imul rdx, r14
    rdx = t208;

    // 0x140b65572: mov rcx, rdx
    rcx = v9506;

    // 0x140b65575: shr rcx, 0x3c
    rcx = t209;

    // 0x140b65579: mov r13, rdx
    r13 = v9506;

    // 0x140b6557c: shr r13, 0x20
    r13 = t210;

    // 0x140b65580: shr r13, cl
    r13 = t211;

    // 0x140b65583: xor r13, rdx
    r13 = t212;

    // 0x140b65586: imul r13, r14
    r13 = t213;

    // 0x140b6558a: xor r13, rax
    r13 = t214;

    // 0x140b65597: xor rax, r13
    rax = t215;

    // 0x140b6559c: or rax, r15
    rax = t216;

    // 0x140b6559f: mov rax, qword ptr [rbp - 0xe8]
    rax = v7136;

    // 0x140b655a6: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7358;

    // 0x140b655ba: setne cl
    rcx = t217;

    // 0x140b655bd: mov r15, qword ptr [rbp - 0x58]
    r15 = v8844;

    // 0x140b655c6: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9290;

    // 0x140b655da: mov r12, r10
    r12 = v9217;

    // 0x140b655dd: xor r10, rax
    r10 = v9616;

    // 0x140b655e4: mov rcx, r10
    rcx = v9627;

    // 0x140b655eb: mov r11, r10
    r11 = v9627;

    // 0x140b65609: mov r8, qword ptr [rbp - 0x68]
    r8 = v2794;

    // 0x140b65619: mov rax, qword ptr [rbp - 0x100]
    rax = v8873;

    // 0x140b6562a: sub rax, r9
    rax = v9713;

    // 0x140b6562d: sub rax, qword ptr [rbp - 0x18]
    rax = v9728;

    // 0x140b65631: add rax, r11
    rax = t218;

    // 0x140b65634: sub rax, rsi
    rax = v9744;

    // 0x140b65637: sub rax, rdi
    rax = v9752;

    // 0x140b65644: add rcx, rax
    rcx = t219;

    // 0x140b65647: mov rax, qword ptr [rbp - 0x78]
    rax = v8895;

    // 0x140b6564b: add rax, qword ptr [rbp - 0x198]
    rax = v3387;

    // 0x140b65652: add rax, rsi
    rax = v9780;

    // 0x140b65655: add rax, rdi
    rax = v9788;

    // 0x140b65663: add rax, rcx
    rax = v9796;

    // 0x140b65677: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3400;

    // 0x140b6567b: sub rdi, rax
    rdi = t220;

    // 0x140b6567e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8687;

    // 0x140b65685: or rdx, qword ptr [rbp - 0xc0]
    rdx = v8556;

    // 0x140b65690: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8307;

    // 0x140b65697: or rcx, qword ptr [rbp - 0xa8]
    rcx = v8212;

    // 0x140b6569e: or rcx, rdx
    rcx = v9859;

    // 0x140b656ab: lea rsi, [rdi + rdx]
    rsi = t221;

    // 0x140b656b3: sub rdi, rcx
    rdi = v9849;

    // 0x140b656c0: add rsi, rdi
    rsi = t222;

    // 0x140b656c8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4007;

    // 0x140b656cf: sub rdi, rax
    rdi = t223;

    // 0x140b656d2: sub rdi, rcx
    rdi = v9925;

    // 0x140b656d5: sub rdi, rsi
    rdi = v9933;

    // 0x140b656d8: add rdi, rdx
    rdi = t224;

    // 0x140b656db: add rcx, rax
    rcx = v9840;

    // 0x140b656de: add rcx, rsi
    rcx = v9957;

    // 0x140b656ee: mov rax, r14
    rax = v9656;

    // 0x140b656f1: or rax, r15
    rax = v9591;

    // 0x140b656ff: add rdx, rdi
    rdx = v9975;

    // 0x140b65709: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6925;

    // 0x140b65713: mov rax, qword ptr [rbp - 0x50]
    rax = v3899;

    // 0x140b65719: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6984;

    // 0x140b65725: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3771;

    // 0x140b65747: mov r9, rdx
    r9 = v10102;

    // 0x140b6574d: mov r8, qword ptr [rbp - 0x30]
    r8 = v3676;

    // 0x140b6575a: mov r10, r12
    r10 = v9618;

    // 0x140b65761: mov r11, r8
    r11 = v10114;

    // 0x140b65770: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6530;

    // 0x140b65777: lea eax, [rcx + r8]
    rax = t150;

    // 0x140b6577d: sub eax, edi
    rax = t150;

    // 0x140b65791: sub eax, esi
    rax = t150;

    // 0x140b657a6: sub eax, edx
    rax = t150;

    // 0x140b657b0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7310;

    // 0x140b657b4: lea esi, [rax + rdx]
    rsi = t225;

    // 0x140b657b7: sub esi, ecx
    rsi = t225;

    // 0x140b657b9: mov r11d, eax
    r11 = t150;

    // 0x140b657bc: sub eax, ecx
    rax = t150;

    // 0x140b657be: mov r9d, eax
    r9 = t150;

    // 0x140b657c1: and eax, edx
    rax = t226;

    // 0x140b657c3: add eax, eax
    rax = t227;

    // 0x140b657c5: mov rdx, rsi
    rdx = v10328;

    // 0x140b657c8: mov ebx, edx
    rbx = t225;

    // 0x140b657ca: sub edx, eax
    rdx = t228;

    // 0x140b657d1: mov ecx, edx
    rcx = t228;

    // 0x140b657d3: and ecx, eax
    rcx = t229;

    // 0x140b657d5: mov esi, edx
    rsi = t228;

    // 0x140b657d7: add edx, eax
    rdx = t230;

    // 0x140b657d9: add ecx, ecx
    rcx = t231;

    // 0x140b657db: mov edi, edx
    rdi = t230;

    // 0x140b657dd: sub edx, ecx
    rdx = t232;

    // 0x140b657e4: mov r8, qword ptr [rbp - 0x88]
    r8 = v3771;

    // 0x140b657f6: mov rax, qword ptr [rbp - 0xc8]
    rax = v3938;

    // 0x140b65822: mov r13, qword ptr [rbp - 0x20]
    r13 = v10082;

    // 0x140b65848: mov r12, qword ptr [rbp - 0x10]
    r12 = v10255;

    // 0x140b65863: and ebx, ecx
    rbx = t233;

    // 0x140b6586b: and r11d, ecx
    r11 = t234;

    // 0x140b65875: and r9d, ecx
    r9 = t235;

    // 0x140b6587f: and esi, ecx
    rsi = t236;

    // 0x140b65884: and edi, ecx
    rdi = t237;

    // 0x140b6588c: and edx, ecx
    rdx = t238;

    // 0x140b65898: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3592;

    // 0x140b658a6: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3899;

    // 0x140b658b0: mov rax, qword ptr [rbp - 0x30]
    rax = v3676;

    // 0x140b658b9: mov rdx, rax
    rdx = v10764;

    // 0x140b658c3: mov rax, qword ptr [rbp - 0x28]
    rax = v7314;

    // 0x140b658ed: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6953;

    // 0x140b65904: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6530;

    // 0x140b6590b: shr r8d, 0x16
    r8 = t239;

    // 0x140b65911: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v10466;

    // 0x140b6591e: add r8d, edx
    r8 = t239;

    // 0x140b65921: add r8d, esi
    r8 = t239;

    // 0x140b65924: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7310;

    // 0x140b65931: mov r9, r14
    r9 = v10911;

    // 0x140b65954: mov r12, qword ptr [rbp - 0xe0]
    r12 = v6872;

    // 0x140b65977: mov r9, qword ptr [rbp - 0x50]
    r9 = v3899;

    // 0x140b65984: mov r9, qword ptr [rbp - 0x20]
    r9 = v10502;

    // 0x140b65992: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v10536;

    // 0x140b659db: mov rax, qword ptr [rbp - 0x88]
    rax = v3771;

    // 0x140b659e9: mov r9, qword ptr [rbp - 0x10]
    r9 = v10568;

    // 0x140b65a0b: mov rax, qword ptr [rbp - 0x1d8]
    rax = v7515;

    // 0x140b65a12: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v8093;

    // 0x140b65a62: mov rax, qword ptr [rbp - 0x30]
    rax = v3676;

    // 0x140b65a70: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v10598;

    // 0x140b65a77: mov r14d, dword ptr [rbp - 0x17c]
    r14 = t234;

    // 0x140b65a81: seta al
    rax = t240;

    // 0x140b65a9b: mov rax, qword ptr [rbp - 0x10]
    rax = v10568;

    // 0x140b65ad9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7314;

    // 0x140b65b46: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6530;

    // 0x140b65b4d: shr edx, 0x15
    rdx = t241;

    // 0x140b65b55: add esi, r8d
    rsi = t242;

    // 0x140b65b58: add esi, eax
    rsi = t242;

    // 0x140b65b5a: sub esi, ecx
    rsi = t242;

    // 0x140b65b5c: sub esi, r9d
    rsi = t242;

    // 0x140b65b63: add esi, r9d
    rsi = t242;

    // 0x140b65b69: sub esi, ecx
    rsi = t242;

    // 0x140b65b6b: sub esi, r15d
    rsi = t242;

    // 0x140b65b6e: add esi, ebx
    rsi = t242;

    // 0x140b65b73: sub esi, r12d
    rsi = t242;

    // 0x140b65b7a: sub esi, r13d
    rsi = t242;

    // 0x140b65b7d: mov r12d, dword ptr [rbp - 0xa0]
    r12 = t243;

    // 0x140b65b84: add esi, r12d
    rsi = t244;

    // 0x140b65b87: sub esi, r10d
    rsi = t244;

    // 0x140b65b8a: sub esi, r14d
    rsi = t244;

    // 0x140b65b8d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10647;

    // 0x140b65b94: mov ebx, dword ptr [rbp - 0x130]
    rbx = t233;

    // 0x140b65b9c: adc esi, 0
    rsi = t245;

    // 0x140b65ba5: sbb esi, eax
    rsi = t246;

    // 0x140b65ba7: sub r8d, dword ptr [rbp - 0xc8]
    r8 = t239;

    // 0x140b65bae: add r8d, dword ptr [rbp - 0xb0]
    r8 = t239;

    // 0x140b65bb5: sub r8d, dword ptr [rbp - 0x98]
    r8 = t239;

    // 0x140b65bbc: sub r8d, dword ptr [rbp - 0xe0]
    r8 = t239;

    // 0x140b65bc3: add r8d, r9d
    r8 = t239;

    // 0x140b65bc6: sub r8d, ecx
    r8 = t239;

    // 0x140b65bc9: sub r8d, r15d
    r8 = t239;

    // 0x140b65bcc: add r8d, r11d
    r8 = t239;

    // 0x140b65bcf: sub r8d, dword ptr [rbp - 0x88]
    r8 = t239;

    // 0x140b65bd6: sub r8d, r13d
    r8 = t239;

    // 0x140b65bd9: add r8d, r12d
    r8 = t247;

    // 0x140b65bdc: sub r8d, dword ptr [rbp - 0x30]
    r8 = t247;

    // 0x140b65be0: sub r8d, r14d
    r8 = t247;

    // 0x140b65be3: sub r8d, eax
    r8 = t247;

    // 0x140b65be6: sub esi, edi
    rsi = t246;

    // 0x140b65be8: sub r8d, edi
    r8 = t247;

    // 0x140b65beb: shr edx, 0x15
    rdx = t248;

    // 0x140b65bee: lea eax, [rdx + r8*2]
    rax = t249;

    // 0x140b65bf2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7310;

    // 0x140b65bf9: and eax, ecx
    rax = t250;

    // 0x140b65bfd: mov ebx, dword ptr [rbp - 0x8c]
    rbx = t237;

    // 0x140b65c03: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v10696;

    // 0x140b65c0d: seta cl
    rcx = t251;

    // 0x140b65c1a: mov rdi, qword ptr [rbp - 0x160]
    rdi = v7282;

    // 0x140b65c29: sub esi, eax
    rsi = t252;

    // 0x140b65c2b: mov eax, esi
    rax = t252;

    // 0x140b65c2d: and eax, 0x1ef
    rax = t253;

    // 0x140b65c35: lea eax, [rcx + rax*2]
    rax = t254;

    // 0x140b65c38: adc esi, 0
    rsi = t255;

    // 0x140b65c3b: sub esi, eax
    rsi = t256;

    // 0x140b65c3d: add esi, 0x1ef
    rsi = t257;

    // 0x140b65c43: shl rsi, 0x16
    rsi = t258;

    // 0x140b65c47: mov rcx, r8
    rcx = v12088;

    // 0x140b65c4a: or rcx, rsi
    rcx = t259;

    // 0x140b65c57: and rax, rcx
    rax = t260;

    // 0x140b65c64: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3413;

    // 0x140b65c6b: and rcx, rsi
    rcx = t261;

    // 0x140b65c6e: or rax, rcx
    rax = t262;

    // 0x140b65c7b: imul rdx, rax
    rdx = t263;

    // 0x140b65c89: imul rcx, rax
    rcx = t264;

    // 0x140b65c8d: add rsi, rcx
    rsi = t265;

    // 0x140b65c90: add rcx, qword ptr [rbp - 0x1e0]
    rcx = v12221;

    // 0x140b65c97: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140b65ca6: mov r10, qword ptr [rbp - 0x80]
    r10 = v8929;

    // 0x140b65caa: or r10, rax
    r10 = v12254;

    // 0x140b65cad: or r10, qword ptr [rbp - 0x18]
    r10 = v12263;

    // 0x140b65cb1: imul rsi, r10
    rsi = v12225;

    // 0x140b65cb5: add rdx, rsi
    rdx = t266;

    // 0x140b65cb8: sub rcx, rsi
    rcx = t267;

    // 0x140b65cc3: add rcx, rdx
    rcx = v12281;

    // 0x140b65cc6: mov rsi, r10
    rsi = v12270;

    // 0x140b65cc9: mov r13, qword ptr [rbp - 0x58]
    r13 = v8844;

    // 0x140b65ccd: or rsi, r13
    rsi = v12309;

    // 0x140b65cd0: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9656;

    // 0x140b65cd7: or rsi, rbx
    rsi = v12313;

    // 0x140b65ce8: imul rdx, rsi
    rdx = v12340;

    // 0x140b65cf9: imul rdi, qword ptr [rbp - 0x200]
    rdi = v3426;

    // 0x140b65d01: mov r15, qword ptr [rbp - 0x120]
    r15 = v3491;

    // 0x140b65d08: mov edx, r15d
    rdx = t268;

    // 0x140b65d11: and edx, r11d
    rdx = t269;

    // 0x140b65d14: lea esi, [r15 + 0x18]
    rsi = t270;

    // 0x140b65d18: and esi, r11d
    rsi = t271;

    // 0x140b65d1b: mov r8, r15
    r8 = v12360;

    // 0x140b65d1e: mov r12, r15
    r12 = v12360;

    // 0x140b65d21: shr r8, 0x15
    r8 = t272;

    // 0x140b65d25: mov r9d, r8d
    r9 = t273;

    // 0x140b65d28: and r9d, r11d
    r9 = t274;

    // 0x140b65d33: adc r8d, 0
    r8 = t275;

    // 0x140b65d41: mov r11, qword ptr [rbp - 0x158]
    r11 = v7736;

    // 0x140b65d48: mov r15, qword ptr [rbp - 0x150]
    r15 = v7859;

    // 0x140b65d53: mov edx, r8d
    rdx = t275;

    // 0x140b65d56: shl r8, 0x15
    r8 = t276;

    // 0x140b65d5a: or rsi, r8
    rsi = t277;

    // 0x140b65d5d: and edx, r14d
    rdx = t278;

    // 0x140b65d60: mov r8, r12
    r8 = v12388;

    // 0x140b65d63: shr r8, 0x2a
    r8 = t279;

    // 0x140b65d67: mov r11d, r8d
    r11 = t280;

    // 0x140b65d6a: and r11d, r14d
    r11 = t281;

    // 0x140b65d70: adc r8d, 0
    r8 = t282;

    // 0x140b65d7e: and rsi, rdx
    rsi = t283;

    // 0x140b65d81: and r14d, r8d
    r14 = t284;

    // 0x140b65d84: shl r8, 0x2a
    r8 = t285;

    // 0x140b65d88: or rsi, r8
    rsi = t286;

    // 0x140b65d8b: mov r9, r12
    r9 = v12388;

    // 0x140b65d8e: shr r9, 0x3f
    r9 = t287;

    // 0x140b65d9f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9819;

    // 0x140b65daf: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v2673;

    // 0x140b65dba: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10007;

    // 0x140b65dd0: seta cl
    rcx = t288;

    // 0x140b65dd3: xor cl, r9b
    rcx = t289;

    // 0x140b65dd6: movzx ecx, cl
    rcx = t290;

    // 0x140b65dd9: shl rcx, 0x3f
    rcx = t291;

    // 0x140b65ddd: btr rsi, 0x3f
    rsi = t292;

    // 0x140b65de2: or rsi, rcx
    rsi = t293;

    // 0x140b65def: imul rcx, rsi
    rcx = t294;

    // 0x140b65df3: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3439;

    // 0x140b65dfa: sub rcx, rdi
    rcx = t295;

    // 0x140b65e0b: imul rsi, rdi
    rsi = t296;

    // 0x140b65e0f: add rdi, rcx
    rdi = v12654;

    // 0x140b65e12: sub rsi, rcx
    rsi = v12670;

    // 0x140b65e19: add rsi, rdi
    rsi = v12674;

    // 0x140b65e24: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9859;

    // 0x140b65e28: or rcx, rax
    rcx = v12254;

    // 0x140b65e2b: mov r13, qword ptr [rbp - 0x210]
    r13 = v3232;

    // 0x140b65e32: mov rax, qword ptr [rbp - 0x118]
    rax = v2867;

    // 0x140b65e39: add rax, r13
    rax = v12722;

    // 0x140b65e3c: imul rcx, rax
    rcx = v12726;

    // 0x140b65e4e: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140b65e5d: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v4983;

    // 0x140b65e72: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4007;

    // 0x140b65e79: mov r11, rdx
    r11 = v12790;

    // 0x140b65e7c: xor r11, r9
    r11 = t297;

    // 0x140b65e7f: imul r11, r9
    r11 = t298;

    // 0x140b65e83: mov rcx, r11
    rcx = v12801;

    // 0x140b65e86: shr rcx, 0x3c
    rcx = t299;

    // 0x140b65e8a: mov r14, r11
    r14 = v12801;

    // 0x140b65e8d: shr r14, 0x20
    r14 = t300;

    // 0x140b65e91: shr r14, cl
    r14 = t301;

    // 0x140b65ea2: xor r11d, r14d
    r11 = t302;

    // 0x140b65ea5: imul r9d, r11d
    r9 = t303;

    // 0x140b65eb3: xor rdx, rax
    rdx = t304;

    // 0x140b65eb6: imul rdx, rax
    rdx = t305;

    // 0x140b65eba: mov rcx, rdx
    rcx = v12858;

    // 0x140b65ebd: shr rcx, 0x3c
    rcx = t306;

    // 0x140b65ec1: mov r11, rdx
    r11 = v12858;

    // 0x140b65ec4: shr r11, 0x20
    r11 = t307;

    // 0x140b65ec8: shr r11, cl
    r11 = t308;

    // 0x140b65ecb: xor edx, r11d
    rdx = t309;

    // 0x140b65ece: imul eax, edx
    rax = t310;

    // 0x140b65ed1: xor eax, r9d
    rax = t311;

    // 0x140b65ed4: xor al, 0xb3
    rax = t312;

    // 0x140b65ed6: add al, 0x99
    rax = t313;

    // 0x140b65ed8: mov ecx, eax
    rcx = t314;

    // 0x140b65ef8: add rdi, r13
    rdi = v12722;

    // 0x140b65efb: add rcx, r13
    rcx = v12722;

    // 0x140b65efe: add r9, r13
    r9 = v12722;

    // 0x140b65f12: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12734;

    // 0x140b65f19: mov r14, qword ptr [rbp - 0x80]
    r14 = v8929;

    // 0x140b65f24: sub rcx, rdi
    rcx = v12995;

    // 0x140b65f2a: sub r9, rdi
    r9 = v13011;

    // 0x140b65f30: add rsi, rdi
    rsi = v12991;

    // 0x140b65f33: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8844;

    // 0x140b65f3b: sub r9, rcx
    r9 = v13019;

    // 0x140b65f3e: add rsi, rcx
    rsi = v13045;

    // 0x140b65f45: add rsi, r9
    rsi = v13065;

    // 0x140b65f5a: mov rdi, qword ptr [rbp - 0x218]
    rdi = v3465;

    // 0x140b65f61: imul rcx, rdi
    rcx = t315;

    // 0x140b65f6d: add rcx, rdi
    rcx = v13090;

    // 0x140b65f86: mov r11, qword ptr [rbp - 0x190]
    r11 = v3478;

    // 0x140b65f8d: imul rdi, r11
    rdi = t316;

    // 0x140b65f91: imul r10, r11
    r10 = v13123;

    // 0x140b65f9f: imul r9, r10
    r9 = t317;

    // 0x140b65fa3: add r9, rdi
    r9 = t318;

    // 0x140b65fa6: imul r10, rcx
    r10 = t319;

    // 0x140b65fb4: imul rcx, r11
    rcx = t320;

    // 0x140b65fc2: imul rdi, r11
    rdi = t321;

    // 0x140b65fc6: add rcx, r10
    rcx = t322;

    // 0x140b65fc9: add rdi, r10
    rdi = t323;

    // 0x140b65fd0: add r9, rcx
    r9 = v13139;

    // 0x140b65fd3: sub rdi, rcx
    rdi = v13171;

    // 0x140b65fda: add rdi, r9
    rdi = v13183;

    // 0x140b65fef: mov r9, qword ptr [rbp - 0x30]
    r9 = v12322;

    // 0x140b65ff3: imul rcx, r9
    rcx = v13222;

    // 0x140b66004: imul rdi, qword ptr [rbp - 0x120]
    rdi = v3491;

    // 0x140b66014: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3281;

    // 0x140b6601b: sub r8, rdi
    r8 = t324;

    // 0x140b66028: add rcx, r8
    rcx = t325;

    // 0x140b66039: imul rsi, rdi
    rsi = t326;

    // 0x140b6603d: add rdi, rcx
    rdi = v13255;

    // 0x140b66040: sub rsi, rcx
    rsi = v13281;

    // 0x140b66047: add rsi, rdi
    rsi = v13285;

    // 0x140b66052: mov rcx, r9
    rcx = v13224;

    // 0x140b66055: imul rcx, qword ptr [rbp - 0x228]
    rcx = v3253;

    // 0x140b6605d: add rcx, rax
    rcx = t327;

    // 0x140b66079: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8556;

    // 0x140b6608e: sub rcx, rax
    rcx = v13365;

    // 0x140b66095: add rcx, rax
    rcx = v13361;

    // 0x140b66098: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8873;

    // 0x140b6609f: sub rsi, rcx
    rsi = v13387;

    // 0x140b660ac: add rax, rsi
    rax = t328;

    // 0x140b660b3: mov r9, qword ptr [rbp - 0x198]
    r9 = v3387;

    // 0x140b660ba: lea rsi, [rax + r9]
    rsi = v13411;

    // 0x140b660be: add rsi, rcx
    rsi = v13413;

    // 0x140b660ce: add rcx, r9
    rcx = v13411;

    // 0x140b660d1: add rcx, rax
    rcx = v13433;

    // 0x140b660e5: add rax, rdi
    rax = v13451;

    // 0x140b660f0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9713;

    // 0x140b660f7: add rcx, r9
    rcx = t329;

    // 0x140b66104: add rax, rcx
    rax = t330;

    // 0x140b66107: add rax, qword ptr [rbp - 0x148]
    rax = t331;

    // 0x140b66120: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8212;

    // 0x140b66143: add rcx, rsi
    rcx = v13535;

    // 0x140b6614e: sub rsi, rcx
    rsi = v13531;

    // 0x140b6615b: add rdi, rsi
    rdi = v13557;

    // 0x140b66162: sub rsi, rdi
    rsi = v13549;

    // 0x140b6616f: add r9, rsi
    r9 = v13579;

    // 0x140b6617a: sub rsi, r9
    rsi = v13571;

    // 0x140b6617d: add r15, rsi
    r15 = v12553;

    // 0x140b66184: sub rsi, r15
    rsi = v13593;

    // 0x140b66191: add r10, rsi
    r10 = v13621;

    // 0x140b66198: sub rsi, r10
    rsi = v13613;

    // 0x140b661a5: add r11, rsi
    r11 = v13643;

    // 0x140b661ac: add rax, qword ptr [rbp - 0x1a0]
    rax = v3452;

    // 0x140b661b3: add rax, rcx
    rax = v13657;

    // 0x140b661b6: add rax, rdi
    rax = v13665;

    // 0x140b661b9: add rax, r9
    rax = v13673;

    // 0x140b661bc: add rax, r15
    rax = v13681;

    // 0x140b661bf: add rax, r10
    rax = v13689;

    // 0x140b661c2: add rax, r11
    rax = v13697;

    // 0x140b661dd: pop rbp
    rbp = v2057;

    // 0x140443dc8: mov rsp, r12
    rsp = v12570;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12583;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12301;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12356;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12694;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13069;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13100;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13203;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13240;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13305;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13330;

    // 0x14038d2f8: pop rax
    rax = v13789;

    // 0x14038d313: pop rax
    rax = v14057;

    // 0x14038d3d5: pop rbx
    rbx = v13807;

    // 0x14038d3d6: pop rax
    rax = v14104;

    // 0x1419bff55: mov rax, qword ptr [r12 + 0xb8]
    rax = v14166;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v14482;

    // 0x14038efcd: mov rsp, r12
    rsp = v14449;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t332;
    zmm0 = t333;
    zmm0 = t334;
    zmm0 = t335;
    zmm0 = t336;
    zmm0 = t337;
    zmm0 = t338;
    zmm0 = t339;
    zmm0 = t340;

    // 0x14038f004: mov r12, rsp
    r12 = v14522;

    // 0x14236339f: mov rsi, qword ptr [r12 + 0x48]
    rsi = v13769;

    // 0x1423633a4: mov rdi, qword ptr [r12 + 0x80]
    rdi = v13777;

    // 0x1423633bc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v13791;

    // 0x1423633c4: mov r10, qword ptr [r12 + 0xf8]
    r10 = v13793;

    // 0x1423633cc: mov r11, qword ptr [r12 + 0x118]
    r11 = v13799;

    // 0x1423633d4: mov rbx, qword ptr [r12 + 0x148]
    rbx = v14179;

    // 0x1423633dc: mov r14, qword ptr [r12 + 0x150]
    r14 = v13809;

    // 0x14046bb72: mov rsp, r12
    rsp = v15496;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v13769;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v15515;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v13787;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v15625;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v13791;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13793;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13799;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v14179;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v13809;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v15708;

    // 0x14038d2f8: pop rax
    rax = v15781;

    // 0x14038d313: pop rax
    rax = v16049;

    // 0x14038d3d5: pop rbx
    rbx = v15799;

    // 0x14038d3d6: pop rax
    rax = v16096;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v16158;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v16474;

    // 0x14038efcd: mov rsp, r12
    rsp = v16441;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t341;
    zmm0 = t342;
    zmm0 = t343;
    zmm0 = t344;
    zmm0 = t345;
    zmm0 = t346;

    // 0x14038f004: mov r12, rsp
    r12 = v16514;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v15761;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v15783;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v15785;

    // 0x141d0f88a: mov r14, qword ptr [r12 + 0x118]
    r14 = v15791;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v16171;

    // 0x141d0f89a: mov r13, qword ptr [r12 + 0x150]
    r13 = v15801;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v17711;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v17787;

    // 0x14045d391: mov rsp, r12
    rsp = v17485;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v17821;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v17667;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v17682;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v15779;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v17748;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v17766;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v17787;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v15801;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v17819;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v17937;

    // 0x1401b0888: mov rdi, rcx
    rdi = v17881;

    // 0x1401b0895: mov rdx, rcx
    rdx = v17881;

    // 0x1401b089c: mov rbx, rdx
    rbx = v18011;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v18011;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v18088;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v18111;

    // 0x1400ccdc3: mov rax, rcx
    rax = v18073;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v18073;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v18208;

    // 0x1400ccdde: mov rcx, r9
    rcx = v18208;

    // 0x1400ccde5: mov r10, rdx
    r10 = v18214;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = v18198;

    // 0x1400cce41: mov rcx, rbx
    rcx = v18312;

    // 0x1400ccc09: mov rax, rcx
    rax = v18329;

    // 0x1400ccc5c: mov rbx, rcx
    rbx = v18329;

    // 0x1400ccc63: mov rsi, rbx
    rsi = v18447;

    // 0x1400ccc6a: mov rcx, rbx
    rcx = v18447;

    // 0x1400cccb5: or rdx, rax
    rdx = v18519;

    // 0x1400cccb8: mov rbx, rsp
    rbx = v18415;

    // 0x1400ccccb: xor r15, rdx
    r15 = v18550;

    // 0x1400cccd5: mov rdx, r15
    rdx = v18552;

    // 0x1400ccce3: mov r14, rdx
    r14 = v18572;

    // 0x1400cccf3: mov rax, rdx
    rax = v18572;

    // 0x1400ccd01: xor r14, rdx
    r14 = v18622;

    // 0x1400ccd08: xor r15, rbx
    r15 = v18535;

    // 0x1400ccd0b: xor r15, r14
    r15 = v18640;

    // 0x1400ccd0e: mov rdx, r15
    rdx = v18647;

    // 0x1400ccd15: mov rdi, rdx
    rdi = v18656;

    // 0x1400ccd1e: mov rax, rdx
    rax = v18656;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    rax = v18722;

    // 0x1400ccd6a: mov rdx, rax
    rdx = v18760;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    rdx = v18702;

    // 0x1400ccd76: mov r11, rsp
    r11 = v18415;

    // 0x1400ccd7c: mov rsi, r11
    rsi = v18799;

    // 0x1400ccd83: mov rax, rsi
    rax = v18808;

    // 0x1400ccd8c: mov rdx, rsi
    rdx = v18808;

    // 0x1400ccda8: pop rbx
    rbx = v18312;

    // 0x1400ccda9: pop rdi
    rdi = v18239;

    // 0x1400ccdaa: pop rsi
    rsi = v18200;

    // 0x1400ccdab: pop r12
    r12 = v17891;

    // 0x1400ccdad: pop r14
    r14 = v17893;

    // 0x1400ccdaf: pop r15
    r15 = v18275;

    // 0x1400cce46: mov rcx, rax
    rcx = v18854;

    // 0x1400cce49: mov r8, rax
    r8 = v18854;

    // 0x1400cce83: mov rax, rcx
    rax = v18889;

    // 0x1400cce89: add rsi, rdx
    rsi = v18909;

    // 0x1400cce8c: mov rax, rsi
    rax = v18913;

    // 0x1400cce93: pop rbx
    rbx = v18051;

    // 0x1400cce94: pop rdi
    rdi = v18005;

    // 0x1400cce95: pop rsi
    rsi = v18003;

    // 0x1400cce96: pop r14
    r14 = v17893;

    // 0x1400cce98: pop r15
    r15 = v17917;

    // 0x1401b096e: mov rdx, rsi
    rdx = v18937;

    // 0x1401b0975: pop rbx
    rbx = v17931;

    // 0x1401b0976: pop rdi
    rdi = v17933;

    // 0x1401b0977: pop rsi
    rsi = v17901;

    // 0x1401b0987: mov rsi, rdx
    rsi = v19017;

    // 0x1401b0996: mov r15, r9
    r15 = v18983;

    // 0x1401b099d: mov rdx, r15
    rdx = v19125;

    // 0x1401b09a4: mov rcx, r15
    rcx = v19125;

    // 0x1401b09be: xor r15, r9
    r15 = 0xaf996ac7ff9717d3;

    // 0x1401b09ef: mov ebp, r8d
    rbp = 0x200;

    // 0x1401b0a0d: lea r14, [rsi + rdi]
    r14 = 0x1010;

    // 0x1401b0a90: mov r8, r9
    r8 = v19292;

    // 0x1401b0a93: mov r9, rax
    r9 = v19301;

    // 0x14014ff78: mov rsi, r8
    rsi = v19331;

    // 0x14014ff7b: mov rax, rcx
    rax = v19308;

    // 0x14014ff88: mov r10, rsi
    r10 = v19403;

    // 0x14014ff8f: mov rbx, r10
    rbx = v19411;

    // 0x14014ff96: mov rcx, r10
    rcx = v19411;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v19275;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v19333;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v19467;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fedb0;

    // 0x140097d91: mov r9, rdx
    r9 = v19530;

    // 0x140097d94: mov rax, rcx
    rax = v19507;

    // 0x140097da1: mov r10, rcx
    r10 = v19507;

    // 0x140097da8: mov rsi, r10
    rsi = v19588;

    // 0x140097daf: mov rcx, r10
    rcx = v19588;

    // 0x140097db6: shr rsi, cl
    rsi = v19594;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v19643;

    // 0x140097e1c: mov rax, r10
    rax = v19680;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t347;
    *(uint8_t*)0x7fff001fee4e = t348;
    *(uint8_t*)0x7fff001fee4d = t349;
    *(uint8_t*)0x7fff001fee4c = t350;
    *(uint8_t*)0x7fff001fee4b = t351;
    *(uint8_t*)0x7fff001fee4a = t352;
    *(uint8_t*)0x7fff001fee49 = t353;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t354;
    *(uint8_t*)0x7fff001fee76 = t355;
    *(uint8_t*)0x7fff001fee75 = t356;
    *(uint8_t*)0x7fff001fee74 = t357;
    *(uint8_t*)0x7fff001fee73 = t358;
    *(uint8_t*)0x7fff001fee72 = t359;
    *(uint8_t*)0x7fff001fee71 = t360;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t361;
    *(uint8_t*)0x7fff001fee96 = t362;
    *(uint8_t*)0x7fff001fee95 = t363;
    *(uint8_t*)0x7fff001fee94 = t364;
    *(uint8_t*)0x7fff001fee93 = t365;
    *(uint8_t*)0x7fff001fee92 = t366;
    *(uint8_t*)0x7fff001fee91 = t367;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t368;
    *(uint8_t*)0x7fff001feece = t369;
    *(uint8_t*)0x7fff001feecd = t370;
    *(uint8_t*)0x7fff001feecc = t371;
    *(uint8_t*)0x7fff001feecb = t372;
    *(uint8_t*)0x7fff001feeca = t373;
    *(uint8_t*)0x7fff001feec9 = t374;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t382;
    *(uint8_t*)0x7fff001fef2e = t383;
    *(uint8_t*)0x7fff001fef2d = t384;
    *(uint8_t*)0x7fff001fef2c = t385;
    *(uint8_t*)0x7fff001fef2b = t386;
    *(uint8_t*)0x7fff001fef2a = t387;
    *(uint8_t*)0x7fff001fef29 = t388;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t389;
    *(uint8_t*)0x7fff001fef3e = t390;
    *(uint8_t*)0x7fff001fef3d = t391;
    *(uint8_t*)0x7fff001fef3c = t392;
    *(uint8_t*)0x7fff001fef3b = t393;
    *(uint8_t*)0x7fff001fef3a = t394;
    *(uint8_t*)0x7fff001fef39 = t395;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t396;
    *(uint8_t*)0x7fff001fef46 = t397;
    *(uint8_t*)0x7fff001fef45 = t398;
    *(uint8_t*)0x7fff001fef44 = t399;
    *(uint8_t*)0x7fff001fef43 = t400;
    *(uint8_t*)0x7fff001fef42 = t401;
    *(uint8_t*)0x7fff001fef41 = t402;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t410;
    *(uint8_t*)0x7fff001fef96 = t411;
    *(uint8_t*)0x7fff001fef95 = t412;
    *(uint8_t*)0x7fff001fef94 = t413;
    *(uint8_t*)0x7fff001fef93 = t414;
    *(uint8_t*)0x7fff001fef92 = t415;
    *(uint8_t*)0x7fff001fef91 = t416;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t417;
    *(uint8_t*)0x7fff001fef9e = t418;
    *(uint8_t*)0x7fff001fef9d = t419;
    *(uint8_t*)0x7fff001fef9c = t420;
    *(uint8_t*)0x7fff001fef9b = t421;
    *(uint8_t*)0x7fff001fef9a = t422;
    *(uint8_t*)0x7fff001fef99 = t423;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047b101: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14119afa2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14119afb3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b64082: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b640b6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb320cd0b6d806c5a;

    // 0x140b640c0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2822;

    // 0x140b640d0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef256c7f4fa88a8a;

    // 0x140b640d7: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2854;

    // 0x140b640e6: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v2867;

    // 0x140b640f7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef256c7f4fa88a89;

    // 0x140b64107: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x140b6410e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2909;

    // 0x140b64135: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2958;

    // 0x140b641a9: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3032;

    // 0x140b641df: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v3081;

    // 0x140b641f3: mov edx, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x140b6420f: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x41;
    *(uint8_t*)0x7fff001fec16 = 0x3a;
    *(uint8_t*)0x7fff001fec15 = 0x21;
    *(uint8_t*)0x7fff001fec14 = 0x10;
    *(uint8_t*)0x7fff001fec13 = 0xeb;
    *(uint8_t*)0x7fff001fec12 = 0xb7;
    *(uint8_t*)0x7fff001fec11 = 0x25;
    *(uint64_t*)0x7fff001fec10 = v3212;

    // 0x140b64223: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x63;
    *(uint8_t*)0x7fff001fec26 = 0x3;
    *(uint8_t*)0x7fff001fec25 = 0x8d;
    *(uint8_t*)0x7fff001fec24 = 0x5c;
    *(uint8_t*)0x7fff001fec23 = 0xad;
    *(uint8_t*)0x7fff001fec22 = 0xc6;
    *(uint8_t*)0x7fff001fec21 = 0x8;
    *(uint64_t*)0x7fff001fec20 = v3232;

    // 0x140b64235: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t432;
    *(uint8_t*)0x7fff001fec0e = t433;
    *(uint8_t*)0x7fff001fec0d = t434;
    *(uint8_t*)0x7fff001fec0c = t435;
    *(uint8_t*)0x7fff001fec0b = t436;
    *(uint8_t*)0x7fff001fec0a = t437;
    *(uint8_t*)0x7fff001fec09 = t438;
    *(uint64_t*)0x7fff001fec08 = v3253;

    // 0x140b642a9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xda15e64794a2c832;

    // 0x140b642b0: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x71;
    *(uint8_t*)0x7fff001fec9e = 0x41;
    *(uint8_t*)0x7fff001fec9d = 0xba;
    *(uint8_t*)0x7fff001fec9c = 0x6;
    *(uint8_t*)0x7fff001fec9b = 0xfd;
    *(uint8_t*)0x7fff001fec9a = 0x3d;
    *(uint8_t*)0x7fff001fec99 = 0x12;
    *(uint64_t*)0x7fff001fec98 = v3387;

    // 0x140b642bc: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t439;
    *(uint8_t*)0x7fff001fedf6 = t440;
    *(uint8_t*)0x7fff001fedf5 = t441;
    *(uint8_t*)0x7fff001fedf4 = t442;
    *(uint8_t*)0x7fff001fedf3 = t443;
    *(uint8_t*)0x7fff001fedf2 = t444;
    *(uint8_t*)0x7fff001fedf1 = t445;
    *(uint64_t*)0x7fff001fedf0 = v3400;

    // 0x140b642c5: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t446;
    *(uint8_t*)0x7fff001fec3e = t447;
    *(uint8_t*)0x7fff001fec3d = t448;
    *(uint8_t*)0x7fff001fec3c = t449;
    *(uint8_t*)0x7fff001fec3b = t450;
    *(uint8_t*)0x7fff001fec3a = t451;
    *(uint8_t*)0x7fff001fec39 = t452;
    *(uint64_t*)0x7fff001fec38 = v3413;

    // 0x140b642d1: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x60;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x4;
    *(uint64_t*)0x7fff001fec30 = v3426;

    // 0x140b642e0: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t453;
    *(uint8_t*)0x7fff001fec2e = t454;
    *(uint8_t*)0x7fff001fec2d = t455;
    *(uint8_t*)0x7fff001fec2c = t456;
    *(uint8_t*)0x7fff001fec2b = t457;
    *(uint8_t*)0x7fff001fec2a = t458;
    *(uint8_t*)0x7fff001fec29 = t459;
    *(uint64_t*)0x7fff001fec28 = v3439;

    // 0x140b642ef: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v3452;

    // 0x140b642fe: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t460;
    *(uint8_t*)0x7fff001fec1e = t461;
    *(uint8_t*)0x7fff001fec1d = t462;
    *(uint8_t*)0x7fff001fec1c = t463;
    *(uint8_t*)0x7fff001fec1b = t464;
    *(uint8_t*)0x7fff001fec1a = t465;
    *(uint8_t*)0x7fff001fec19 = t466;
    *(uint64_t*)0x7fff001fec18 = v3465;

    // 0x140b6430d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t467;
    *(uint8_t*)0x7fff001feca6 = t468;
    *(uint8_t*)0x7fff001feca5 = t469;
    *(uint8_t*)0x7fff001feca4 = t470;
    *(uint8_t*)0x7fff001feca3 = t471;
    *(uint8_t*)0x7fff001feca2 = t472;
    *(uint8_t*)0x7fff001feca1 = t473;
    *(uint64_t*)0x7fff001feca0 = v3478;

    // 0x140b6431c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t474;
    *(uint8_t*)0x7fff001fed16 = t475;
    *(uint8_t*)0x7fff001fed15 = t476;
    *(uint8_t*)0x7fff001fed14 = t477;
    *(uint8_t*)0x7fff001fed13 = t478;
    *(uint8_t*)0x7fff001fed12 = t479;
    *(uint8_t*)0x7fff001fed11 = t480;
    *(uint64_t*)0x7fff001fed10 = v3491;

    // 0x140b64374: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3592;

    // 0x140b643bd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3676;

    // 0x140b643ec: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t481;
    *(uint8_t*)0x7fff001fecae = t482;
    *(uint8_t*)0x7fff001fecad = t483;
    *(uint8_t*)0x7fff001fecac = t484;
    *(uint8_t*)0x7fff001fecab = t485;
    *(uint8_t*)0x7fff001fecaa = t486;
    *(uint8_t*)0x7fff001feca9 = t487;
    *(uint64_t*)0x7fff001feca8 = v3281;

    // 0x140b6440a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3771;

    // 0x140b6441e: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140b64433: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t488;
    *(uint8_t*)0x7fff001fedee = t489;
    *(uint8_t*)0x7fff001feded = t490;
    *(uint8_t*)0x7fff001fedec = t491;
    *(uint8_t*)0x7fff001fedeb = t492;
    *(uint8_t*)0x7fff001fedea = t493;
    *(uint8_t*)0x7fff001fede9 = t494;
    *(uint64_t*)0x7fff001fede8 = v3285;

    // 0x140b64437: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v3532;

    // 0x140b6444e: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3208;

    // 0x140b64466: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3899;

    // 0x140b6447e: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3938;

    // 0x140b6448c: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3953;

    // 0x140b644cc: mov eax, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x140b644ce: and eax, edx
    *(bytes<0>*)<sym> = t496;

    // 0x140b644d2: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t497;
    *(uint8_t*)0x7fff001fee0a = t498;
    *(uint8_t*)0x7fff001fee09 = t499;
    *(uint32_t*)0x7fff001fee08 = v4016;

    // 0x140b644d5: lea eax, [r11 + rcx]
    *(bytes<0>*)<sym> = t495;

    // 0x140b644d9: and eax, edx
    *(bytes<0>*)<sym> = t500;

    // 0x140b644db: lea edi, [r11 + rcx]
    *(bytes<0>*)<sym> = t495;

    // 0x140b644df: add edi, 0x28
    *(bytes<0>*)<sym> = t501;

    // 0x140b644e2: and edi, edx
    *(bytes<0>*)<sym> = t502;

    // 0x140b644f1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t503;
    *(uint8_t*)0x7fff001fed5e = t504;
    *(uint8_t*)0x7fff001fed5d = t505;
    *(uint8_t*)0x7fff001fed5c = t506;
    *(uint8_t*)0x7fff001fed5b = t507;
    *(uint8_t*)0x7fff001fed5a = t508;
    *(uint8_t*)0x7fff001fed59 = t509;
    *(uint64_t*)0x7fff001fed58 = v4007;

    // 0x140b644fc: mov ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x140b644fe: and ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x140b64500: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = t512;
    *(uint8_t*)0x7fff001fee12 = t513;
    *(uint8_t*)0x7fff001fee11 = t514;
    *(uint32_t*)0x7fff001fee10 = v4098;

    // 0x140b6450c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64515: lea edx, [r10 + rsi]
    *(bytes<0>*)<sym> = t510;

    // 0x140b64519: and edx, r13d
    *(bytes<0>*)<sym> = t515;

    // 0x140b6451c: cmp edi, eax
    *(bytes<0>*)<sym> = t516;

    // 0x140b64521: adc eax, esi
    *(bytes<0>*)<sym> = t517;

    // 0x140b6452c: and ebx, r13d
    *(bytes<0>*)<sym> = t518;

    // 0x140b6453a: mov eax, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x140b6453d: and eax, r13d
    *(bytes<0>*)<sym> = t520;

    // 0x140b64540: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint32_t*)0x7fff001fedd8 = v4213;

    // 0x140b64543: mov qword ptr [rbp - 0x1f0], r12
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v2673;

    // 0x140b6454d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64556: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b6456a: lea eax, [r15 + r8]
    *(bytes<0>*)<sym> = t519;

    // 0x140b64578: and r10d, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x140b6457b: cmp ebx, edx
    *(bytes<0>*)<sym> = t525;

    // 0x140b6457d: adc eax, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x140b64595: and ebx, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x140b645aa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t528;
    *(uint8_t*)0x7fff001fed8e = t529;
    *(uint8_t*)0x7fff001fed8d = t530;
    *(uint8_t*)0x7fff001fed8c = t531;
    *(uint8_t*)0x7fff001fed8b = t532;
    *(uint8_t*)0x7fff001fed8a = t533;
    *(uint8_t*)0x7fff001fed89 = t534;
    *(uint64_t*)0x7fff001fed88 = v4364;

    // 0x140b645b1: xor r11d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x140b645b4: cmp r10d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x140b645bd: cmp dword ptr [rbp - 0x58], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b645cd: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b645dd: movzx eax, cl
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x140b6462c: lea eax, [rdi + rdx]
    *(bytes<0>*)<sym> = t539;

    // 0x140b64634: and eax, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x140b64636: lea r15d, [rdi + rdx]
    *(bytes<0>*)<sym> = t539;

    // 0x140b6463a: add r15d, 0x28
    *(bytes<0>*)<sym> = t541;

    // 0x140b6463e: and r15d, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x140b64654: cmp dword ptr [rbp - 0x28], eax
    *(bytes<0>*)<sym> = t543;

    // 0x140b6465b: add ecx, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x140b6465e: add esi, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x140b64662: and eax, r13d
    *(bytes<0>*)<sym> = t546;

    // 0x140b64668: cmp r15d, 0x28
    *(bytes<0>*)<sym> = t547;

    // 0x140b64670: add esi, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x140b64683: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4579;

    // 0x140b64691: cmp dword ptr [rbp - 0x20], eax
    *(bytes<0>*)<sym> = t549;

    // 0x140b6469a: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t550;

    // 0x140b646a3: mov ecx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x140b646a5: and ecx, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x140b646a8: or ecx, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x140b646ad: add r8d, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x140b646b3: and edi, r13d
    *(bytes<0>*)<sym> = t555;

    // 0x140b646b9: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t556;

    // 0x140b646c3: and r10d, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x140b646c6: add r10d, r8d
    *(bytes<0>*)<sym> = t558;

    // 0x140b646c9: or esi, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x140b646e7: xor r8d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t535;

    // 0x140b646ee: cmp dword ptr [rbp - 0x58], edi
    *(bytes<0>*)<sym> = t560;

    // 0x140b646fa: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t561;

    // 0x140b6470b: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t562;

    // 0x140b6471a: movzx eax, r9b
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x140b64771: mov qword ptr [rbp - 0x168], r15
    *(uint64_t*)0x7fff001fecc8 = v5022;

    // 0x140b64793: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4983;

    // 0x140b647a0: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b647a9: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b647d8: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b647e1: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b647ee: cmp r14b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b647fa: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b648ff: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t565;
    *(uint8_t*)0x7fff001fed36 = t566;
    *(uint8_t*)0x7fff001fed35 = t567;
    *(uint8_t*)0x7fff001fed34 = t568;
    *(uint8_t*)0x7fff001fed33 = t569;
    *(uint8_t*)0x7fff001fed32 = t570;
    *(uint8_t*)0x7fff001fed31 = t571;
    *(uint64_t*)0x7fff001fed30 = v5477;

    // 0x140b6492b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5623;

    // 0x140b6498a: cmp r9, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x140b64995: and ecx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x140b64997: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t574;
    *(uint8_t*)0x7fff001fedde = t575;
    *(uint8_t*)0x7fff001feddd = t576;
    *(uint8_t*)0x7fff001feddc = t577;
    *(uint8_t*)0x7fff001feddb = t578;
    *(uint8_t*)0x7fff001fedda = t579;
    *(uint8_t*)0x7fff001fedd9 = t580;
    *(uint64_t*)0x7fff001fedd8 = v5751;

    // 0x140b649f0: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v5862;

    // 0x140b64a14: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v5894;

    // 0x140b64a56: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5978;

    // 0x140b64a7b: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5796;

    // 0x140b64a9c: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6073;

    // 0x140b64adf: mov qword ptr [rbp - 0x160], r14
    *(uint64_t*)0x7fff001fecd0 = v6178;

    // 0x140b64b24: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64b39: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64b4c: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v6344;

    // 0x140b64b53: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64b59: cmp esi, eax
    *(bytes<0>*)<sym> = 0x48b04;

    // 0x140b64b9d: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v6467;

    // 0x140b64bc0: imul edx, r13d
    *(bytes<0>*)<sym> = t581;

    // 0x140b64be0: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v6550;

    // 0x140b64bec: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t582;
    *(uint8_t*)0x7fff001fed66 = t583;
    *(uint8_t*)0x7fff001fed65 = t584;
    *(uint8_t*)0x7fff001fed64 = t585;
    *(uint8_t*)0x7fff001fed63 = t586;
    *(uint8_t*)0x7fff001fed62 = t587;
    *(uint8_t*)0x7fff001fed61 = t588;
    *(uint64_t*)0x7fff001fed60 = v6530;

    // 0x140b64bf8: and ebx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140b64bfa: and edx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140b64bff: and r9d, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140b64c04: and edi, 0x35004
    *(bytes<0>*)<sym> = t590;

    // 0x140b64c0a: add edi, edi
    *(bytes<0>*)<sym> = t591;

    // 0x140b64c0c: lea esi, [rcx + 0x75004]
    *(bytes<0>*)<sym> = t592;

    // 0x140b64c12: and esi, eax
    *(bytes<0>*)<sym> = t593;

    // 0x140b64c14: neg edi
    *(bytes<0>*)<sym> = t594;

    // 0x140b64c1c: shr r8d, 0x13
    *(bytes<0>*)<sym> = t595;

    // 0x140b64c24: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64c2c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64c2e: lea ecx, [rcx + rdi + 0x75004]
    *(bytes<0>*)<sym> = t596;

    // 0x140b64c39: sub r8d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x140b64c3f: shr eax, 0x12
    *(bytes<0>*)<sym> = t598;

    // 0x140b64c42: lea eax, [rax + r8*2]
    *(bytes<0>*)<sym> = t599;

    // 0x140b64c46: and eax, 0x795
    *(bytes<0>*)<sym> = t600;

    // 0x140b64c50: and ecx, edx
    *(bytes<0>*)<sym> = t601;

    // 0x140b64c52: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t602;
    *(uint8_t*)0x7fff001fed9e = t603;
    *(uint8_t*)0x7fff001fed9d = t604;
    *(uint8_t*)0x7fff001fed9c = t605;
    *(uint8_t*)0x7fff001fed9b = t606;
    *(uint8_t*)0x7fff001fed9a = t607;
    *(uint8_t*)0x7fff001fed99 = t608;
    *(uint64_t*)0x7fff001fed98 = v6742;

    // 0x140b64c59: cmp esi, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x140b64c5f: cmp esi, r9d
    *(bytes<0>*)<sym> = t610;

    // 0x140b64c67: sub r8d, eax
    *(bytes<0>*)<sym> = t611;

    // 0x140b64ca8: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v6872;

    // 0x140b64caf: shl r8d, 0x13
    *(bytes<0>*)<sym> = t612;

    // 0x140b64cb3: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t613;
    *(uint8_t*)0x7fff001fecee = t614;
    *(uint8_t*)0x7fff001feced = t615;
    *(uint8_t*)0x7fff001fecec = t616;
    *(uint8_t*)0x7fff001feceb = t617;
    *(uint8_t*)0x7fff001fecea = t618;
    *(uint8_t*)0x7fff001fece9 = t619;
    *(uint64_t*)0x7fff001fece8 = v6892;

    // 0x140b64cd7: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v6925;

    // 0x140b64cfc: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6953;

    // 0x140b64d18: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v6984;

    // 0x140b64d31: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64d37: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64d56: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v7136;

    // 0x140b64d5f: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64d64: cmp edx, edi
    *(bytes<0>*)<sym> = 0xa5dd;

    // 0x140b64dde: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v7282;

    // 0x140b64dfe: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7310;

    // 0x140b64e0c: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v7358;

    // 0x140b64e19: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7314;

    // 0x140b64e54: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b64e5a: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x52d2f;

    // 0x140b64e6f: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x3;
    *(uint8_t*)0x7fff001fec59 = 0x8d;
    *(uint64_t*)0x7fff001fec58 = v7515;

    // 0x140b64e85: cmp edx, esi
    *(bytes<0>*)<sym> = 0x4016;

    // 0x140b64ea3: mov qword ptr [rsi + rdi], r8
    *(uint64_t*)0x7fff001fed08 = v7571;

    // 0x140b64ea7: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffea05b;

    // 0x140b64f2f: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v7736;

    // 0x140b64fad: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v7859;

    // 0x140b65076: mov qword ptr [rbp - 0x1d0], r14
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x8f;
    *(uint8_t*)0x7fff001fec62 = 0x80;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8093;

    // 0x140b650da: cmp r11, rax
    *(bytes<0>*)<sym> = 0x74c68506d3b08f44;

    // 0x140b650ea: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8212;

    // 0x140b65125: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v8283;

    // 0x140b65136: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v8307;

    // 0x140b65216: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v8556;

    // 0x140b6528f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5ffe95072360900a;

    // 0x140b652a6: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v8687;

    // 0x140b65328: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8844;

    // 0x140b6533a: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t620;
    *(uint8_t*)0x7fff001fed36 = t621;
    *(uint8_t*)0x7fff001fed35 = t622;
    *(uint8_t*)0x7fff001fed34 = t623;
    *(uint8_t*)0x7fff001fed33 = t624;
    *(uint8_t*)0x7fff001fed32 = t625;
    *(uint8_t*)0x7fff001fed31 = t626;
    *(uint64_t*)0x7fff001fed30 = v8873;

    // 0x140b65349: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8895;

    // 0x140b6534d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8891;

    // 0x140b65361: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8929;

    // 0x140b653f4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b65405: lea r11d, [rcx + rax + 0x1e500000]
    *(bytes<0>*)<sym> = t627;

    // 0x140b65446: mov dword ptr [rcx + rax], r11d
    *(uint8_t*)0x7fff001fed0b = t628;
    *(uint8_t*)0x7fff001fed0a = t629;
    *(uint8_t*)0x7fff001fed09 = t630;
    *(uint32_t*)0x7fff001fed08 = v9120;

    // 0x140b65461: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b654a6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b654ac: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v9290;

    // 0x140b65602: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v9674;

    // 0x140b65623: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t631;
    *(uint8_t*)0x7fff001fecf6 = t632;
    *(uint8_t*)0x7fff001fecf5 = t633;
    *(uint8_t*)0x7fff001fecf4 = t634;
    *(uint8_t*)0x7fff001fecf3 = t635;
    *(uint8_t*)0x7fff001fecf2 = t636;
    *(uint8_t*)0x7fff001fecf1 = t637;
    *(uint64_t*)0x7fff001fecf0 = v9713;

    // 0x140b65658: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v9656;

    // 0x140b65666: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9819;

    // 0x140b6568c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9859;

    // 0x140b656f4: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v9985;

    // 0x140b65702: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v10007;

    // 0x140b6573f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10082;

    // 0x140b65795: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10255;

    // 0x140b657b4: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t638;

    // 0x140b657c1: and eax, edx
    *(bytes<0>*)<sym> = t639;

    // 0x140b657c3: add eax, eax
    *(bytes<0>*)<sym> = t640;

    // 0x140b657ca: sub edx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x140b657d3: and ecx, eax
    *(bytes<0>*)<sym> = t642;

    // 0x140b657d7: add edx, eax
    *(bytes<0>*)<sym> = t643;

    // 0x140b657d9: add ecx, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x140b657dd: sub edx, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x140b657f0: mov dword ptr [rbp - 0x170], eax
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x140b65806: mov dword ptr [rbp - 0x16c], r13d
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x140b65810: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10466;

    // 0x140b65829: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v10502;

    // 0x140b6583b: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10536;

    // 0x140b6584f: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v10568;

    // 0x140b65853: and dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140b6585c: mov qword ptr [rbp - 0x1c0], r14
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v10598;

    // 0x140b65863: and ebx, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x140b65865: mov dword ptr [rbp - 0x130], ebx
    *(uint8_t*)0x7fff001fed03 = t647;
    *(uint8_t*)0x7fff001fed02 = t648;
    *(uint8_t*)0x7fff001fed01 = t649;
    *(uint32_t*)0x7fff001fed00 = v10616;

    // 0x140b6586b: and r11d, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x140b6586e: mov dword ptr [rbp - 0x17c], r11d
    *(uint8_t*)0x7fff001fecb7 = t651;
    *(uint8_t*)0x7fff001fecb6 = t652;
    *(uint8_t*)0x7fff001fecb5 = t653;
    *(uint8_t*)0x7fff001fecb4 = t654;
    *(uint32_t*)0x7fff001fecb4 = v10631;

    // 0x140b65875: and r9d, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x140b65878: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t655;
    *(uint8_t*)0x7fff001fed46 = t656;
    *(uint8_t*)0x7fff001fed45 = t657;
    *(uint8_t*)0x7fff001fed44 = t658;
    *(uint8_t*)0x7fff001fed43 = t659;
    *(uint8_t*)0x7fff001fed42 = t660;
    *(uint8_t*)0x7fff001fed41 = t661;
    *(uint64_t*)0x7fff001fed40 = v10647;

    // 0x140b6587f: and esi, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x140b65881: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedff = t663;
    *(uint8_t*)0x7fff001fedfe = t664;
    *(uint8_t*)0x7fff001fedfd = t665;
    *(uint8_t*)0x7fff001fedfc = t666;
    *(uint32_t*)0x7fff001fedfc = v10665;

    // 0x140b65884: and edi, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x140b65886: mov dword ptr [rbp - 0x8c], edi
    *(uint8_t*)0x7fff001feda7 = t668;
    *(uint8_t*)0x7fff001feda6 = t669;
    *(uint8_t*)0x7fff001feda5 = t670;
    *(uint8_t*)0x7fff001feda4 = t671;
    *(uint32_t*)0x7fff001feda4 = v10680;

    // 0x140b6588c: and edx, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x140b6588e: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t673;
    *(uint8_t*)0x7fff001fec6e = t674;
    *(uint8_t*)0x7fff001fec6d = t675;
    *(uint8_t*)0x7fff001fec6c = t676;
    *(uint8_t*)0x7fff001fec6b = t677;
    *(uint8_t*)0x7fff001fec6a = t678;
    *(uint8_t*)0x7fff001fec69 = t679;
    *(uint64_t*)0x7fff001fec68 = v10696;

    // 0x140b658bc: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v10764;

    // 0x140b658db: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b658e3: mov dword ptr [rbp - 0x174], eax
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x140b658f4: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10851;

    // 0x140b658fe: mov dword ptr [rbp - 0x178], esi
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140b6590b: shr r8d, 0x16
    *(bytes<0>*)<sym> = t680;

    // 0x140b65918: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b6592e: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b6593a: cmp dword ptr [rbp - 0x170], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b65944: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140b65988: cmp r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b659a0: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b659a7: mov dword ptr [rbp - 0x40], r11d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140b659ae: cmp r10d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b659b6: mov dword ptr [rbp - 0x50], r11d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140b659d0: mov dword ptr [rbp - 0xe0], r14d
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140b659f4: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b659fa: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140b659ff: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b65a05: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140b65a21: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0xc56b8d74;

    // 0x140b65a3b: mov dword ptr [rbp - 0xc8], r11d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140b65a4f: mov dword ptr [rbp - 0x98], r15d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140b65a6b: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140b65a7e: cmp r13d, r14d
    *(bytes<0>*)<sym> = t681;

    // 0x140b65a84: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = t682;

    // 0x140b65a8c: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b65a92: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140b65ae2: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140b65ae7: cmp dword ptr [rbp - 0xf0], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b65af1: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140b65b4d: shr edx, 0x15
    *(bytes<0>*)<sym> = t683;

    // 0x140b65b55: add esi, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x140b65b7d: mov r12d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t682;

    // 0x140b65b84: add esi, r12d
    *(bytes<0>*)<sym> = t685;

    // 0x140b65b9a: cmp ebx, edx
    *(bytes<0>*)<sym> = t686;

    // 0x140b65b9c: adc esi, 0
    *(bytes<0>*)<sym> = t687;

    // 0x140b65b9f: cmp ebx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t688;

    // 0x140b65ba5: sbb esi, eax
    *(bytes<0>*)<sym> = t689;

    // 0x140b65bd9: add r8d, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x140b65beb: shr edx, 0x15
    *(bytes<0>*)<sym> = t691;

    // 0x140b65bee: lea eax, [rdx + r8*2]
    *(bytes<0>*)<sym> = t692;

    // 0x140b65bf9: and eax, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x140b65c0a: cmp r8d, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x140b65c25: mov dword ptr [rdx + rdi], r9d
    *(uint32_t*)0x7fff001fed08 = 0xc56b8d74;

    // 0x140b65c29: sub esi, eax
    *(bytes<0>*)<sym> = t695;

    // 0x140b65c2d: and eax, 0x1ef
    *(bytes<0>*)<sym> = t696;

    // 0x140b65c32: cmp ebx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t697;

    // 0x140b65c35: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t698;

    // 0x140b65c38: adc esi, 0
    *(bytes<0>*)<sym> = t699;

    // 0x140b65c3b: sub esi, eax
    *(bytes<0>*)<sym> = t700;

    // 0x140b65c3d: add esi, 0x1ef
    *(bytes<0>*)<sym> = t701;

    // 0x140b65cda: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12322;

    // 0x140b65d08: mov edx, r15d
    *(bytes<0>*)<sym> = t702;

    // 0x140b65d11: and edx, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x140b65d14: lea esi, [r15 + 0x18]
    *(bytes<0>*)<sym> = t704;

    // 0x140b65d18: and esi, r11d
    *(bytes<0>*)<sym> = t705;

    // 0x140b65d25: mov r9d, r8d
    *(bytes<0>*)<sym> = t706;

    // 0x140b65d28: and r9d, r11d
    *(bytes<0>*)<sym> = t707;

    // 0x140b65d31: cmp esi, edx
    *(bytes<0>*)<sym> = t708;

    // 0x140b65d33: adc r8d, 0
    *(bytes<0>*)<sym> = t709;

    // 0x140b65d4f: mov qword ptr [rdx + r11], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0x17;
    *(uint64_t*)0x7fff001ff008 = v12431;

    // 0x140b65d5d: and edx, r14d
    *(bytes<0>*)<sym> = t710;

    // 0x140b65d67: mov r11d, r8d
    *(bytes<0>*)<sym> = t711;

    // 0x140b65d6a: and r11d, r14d
    *(bytes<0>*)<sym> = t712;

    // 0x140b65d6d: cmp edx, r9d
    *(bytes<0>*)<sym> = t713;

    // 0x140b65d70: adc r8d, 0
    *(bytes<0>*)<sym> = t714;

    // 0x140b65d81: and r14d, r8d
    *(bytes<0>*)<sym> = t715;

    // 0x140b65d92: cmp r11d, r14d
    *(bytes<0>*)<sym> = t716;

    // 0x140b65dab: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v12557;

    // 0x140b65db6: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v12557;

    // 0x140b65dc1: mov qword ptr [r12 + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v12583;

    // 0x140b65dc6: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t717;
    *(uint8_t*)0x7fff001fee76 = t718;
    *(uint8_t*)0x7fff001fee75 = t719;
    *(uint8_t*)0x7fff001fee74 = t720;
    *(uint8_t*)0x7fff001fee73 = t721;
    *(uint8_t*)0x7fff001fee72 = t722;
    *(uint8_t*)0x7fff001fee71 = t723;
    *(uint64_t*)0x7fff001fee70 = v12301;

    // 0x140b65dcb: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v12356;

    // 0x140b65dd6: movzx ecx, cl
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x140b65e1c: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t726;
    *(uint8_t*)0x7fff001feece = t727;
    *(uint8_t*)0x7fff001feecd = t728;
    *(uint8_t*)0x7fff001feecc = t729;
    *(uint8_t*)0x7fff001feecb = t730;
    *(uint8_t*)0x7fff001feeca = t731;
    *(uint8_t*)0x7fff001feec9 = t732;
    *(uint64_t*)0x7fff001feec8 = v12694;

    // 0x140b65e40: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12734;

    // 0x140b65ea2: xor r11d, r14d
    *(bytes<0>*)<sym> = t733;

    // 0x140b65ea5: imul r9d, r11d
    *(bytes<0>*)<sym> = t734;

    // 0x140b65ecb: xor edx, r11d
    *(bytes<0>*)<sym> = t735;

    // 0x140b65ece: imul eax, edx
    *(bytes<0>*)<sym> = t736;

    // 0x140b65ed1: xor eax, r9d
    *(bytes<0>*)<sym> = t737;

    // 0x140b65ed8: mov ecx, eax
    *(bytes<0>*)<sym> = t738;

    // 0x140b65f48: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v13069;

    // 0x140b65f70: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t739;
    *(uint8_t*)0x7fff001fef3e = t740;
    *(uint8_t*)0x7fff001fef3d = t741;
    *(uint8_t*)0x7fff001fef3c = t742;
    *(uint8_t*)0x7fff001fef3b = t743;
    *(uint8_t*)0x7fff001fef3a = t744;
    *(uint8_t*)0x7fff001fef39 = t745;
    *(uint64_t*)0x7fff001fef38 = v13100;

    // 0x140b65fdd: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t746;
    *(uint8_t*)0x7fff001fef46 = t747;
    *(uint8_t*)0x7fff001fef45 = t748;
    *(uint8_t*)0x7fff001fef44 = t749;
    *(uint8_t*)0x7fff001fef43 = t750;
    *(uint8_t*)0x7fff001fef42 = t751;
    *(uint8_t*)0x7fff001fef41 = t752;
    *(uint64_t*)0x7fff001fef40 = v13203;

    // 0x140b6600c: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t753;
    *(uint8_t*)0x7fff001fef96 = t754;
    *(uint8_t*)0x7fff001fef95 = t755;
    *(uint8_t*)0x7fff001fef94 = t756;
    *(uint8_t*)0x7fff001fef93 = t757;
    *(uint8_t*)0x7fff001fef92 = t758;
    *(uint8_t*)0x7fff001fef91 = t759;
    *(uint64_t*)0x7fff001fef90 = v13240;

    // 0x140b6604a: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t760;
    *(uint8_t*)0x7fff001fef9e = t761;
    *(uint8_t*)0x7fff001fef9d = t762;
    *(uint8_t*)0x7fff001fef9c = t763;
    *(uint8_t*)0x7fff001fef9b = t764;
    *(uint8_t*)0x7fff001fef9a = t765;
    *(uint8_t*)0x7fff001fef99 = t766;
    *(uint64_t*)0x7fff001fef98 = v13305;

    // 0x140b66060: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t767;
    *(uint8_t*)0x7fff001fefb6 = t768;
    *(uint8_t*)0x7fff001fefb5 = t769;
    *(uint8_t*)0x7fff001fefb4 = t770;
    *(uint8_t*)0x7fff001fefb3 = t771;
    *(uint8_t*)0x7fff001fefb2 = t772;
    *(uint8_t*)0x7fff001fefb1 = t773;
    *(uint64_t*)0x7fff001fefb0 = v13330;

    // 0x140b660e8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13463;

    // 0x140b6610e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t774;
    *(uint8_t*)0x7fff001fefe6 = t775;
    *(uint8_t*)0x7fff001fefe5 = t776;
    *(uint8_t*)0x7fff001fefe4 = t777;
    *(uint8_t*)0x7fff001fefe3 = t778;
    *(uint8_t*)0x7fff001fefe2 = t779;
    *(uint8_t*)0x7fff001fefe1 = t780;
    *(uint64_t*)0x7fff001fefe0 = v13502;

    // 0x140443dd8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x140443ddc;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v13757;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t781;
    *(uint8_t*)0x7fff001fee66 = t782;
    *(uint8_t*)0x7fff001fee65 = t783;
    *(uint8_t*)0x7fff001fee64 = t784;
    *(uint8_t*)0x7fff001fee63 = t785;
    *(uint8_t*)0x7fff001fee62 = t786;
    *(uint8_t*)0x7fff001fee61 = t787;
    *(uint64_t*)0x7fff001fee60 = v13763;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v13767;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t788;
    *(uint8_t*)0x7fff001fee86 = t789;
    *(uint8_t*)0x7fff001fee85 = t790;
    *(uint8_t*)0x7fff001fee84 = t791;
    *(uint8_t*)0x7fff001fee83 = t792;
    *(uint8_t*)0x7fff001fee82 = t793;
    *(uint8_t*)0x7fff001fee81 = t794;
    *(uint64_t*)0x7fff001fee80 = v13769;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t795;
    *(uint8_t*)0x7fff001feebe = t796;
    *(uint8_t*)0x7fff001feebd = t797;
    *(uint8_t*)0x7fff001feebc = t798;
    *(uint8_t*)0x7fff001feebb = t799;
    *(uint8_t*)0x7fff001feeba = t800;
    *(uint8_t*)0x7fff001feeb9 = t801;
    *(uint64_t*)0x7fff001feeb8 = v13777;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v13789;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v14043;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v14057;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v14091;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v14104;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t802;
    *(uint8_t*)0x7fff001fee1e = t803;
    *(uint8_t*)0x7fff001fee1d = t804;
    *(uint8_t*)0x7fff001fee1c = t805;
    *(uint8_t*)0x7fff001fee1b = t806;
    *(uint8_t*)0x7fff001fee1a = t807;
    *(uint8_t*)0x7fff001fee19 = t808;
    *(uint64_t*)0x7fff001fee18 = v13807;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v14166;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t809;
    *(uint8_t*)0x7fff001fef1e = t810;
    *(uint8_t*)0x7fff001fef1d = t811;
    *(uint8_t*)0x7fff001fef1c = t812;
    *(uint8_t*)0x7fff001fef1b = t813;
    *(uint8_t*)0x7fff001fef1a = t814;
    *(uint8_t*)0x7fff001fef19 = t815;
    *(uint64_t*)0x7fff001fef18 = v13787;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v14182;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t816;
    *(uint8_t*)0x7fff001fef2e = t817;
    *(uint8_t*)0x7fff001fef2d = t818;
    *(uint8_t*)0x7fff001fef2c = t819;
    *(uint8_t*)0x7fff001fef2b = t820;
    *(uint8_t*)0x7fff001fef2a = t821;
    *(uint8_t*)0x7fff001fef29 = t822;
    *(uint64_t*)0x7fff001fef28 = v13791;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t823;
    *(uint8_t*)0x7fff001fef36 = t824;
    *(uint8_t*)0x7fff001fef35 = t825;
    *(uint8_t*)0x7fff001fef34 = t826;
    *(uint8_t*)0x7fff001fef33 = t827;
    *(uint8_t*)0x7fff001fef32 = t828;
    *(uint8_t*)0x7fff001fef31 = t829;
    *(uint64_t*)0x7fff001fef30 = v13793;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v13795;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t830;
    *(uint8_t*)0x7fff001fef56 = t831;
    *(uint8_t*)0x7fff001fef55 = t832;
    *(uint8_t*)0x7fff001fef54 = t833;
    *(uint8_t*)0x7fff001fef53 = t834;
    *(uint8_t*)0x7fff001fef52 = t835;
    *(uint8_t*)0x7fff001fef51 = t836;
    *(uint64_t*)0x7fff001fef50 = v13799;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v13801;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t837;
    *(uint8_t*)0x7fff001fef86 = t838;
    *(uint8_t*)0x7fff001fef85 = t839;
    *(uint8_t*)0x7fff001fef84 = t840;
    *(uint8_t*)0x7fff001fef83 = t841;
    *(uint8_t*)0x7fff001fef82 = t842;
    *(uint8_t*)0x7fff001fef81 = t843;
    *(uint64_t*)0x7fff001fef80 = v14179;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t844;
    *(uint8_t*)0x7fff001fef8e = t845;
    *(uint8_t*)0x7fff001fef8d = t846;
    *(uint8_t*)0x7fff001fef8c = t847;
    *(uint8_t*)0x7fff001fef8b = t848;
    *(uint8_t*)0x7fff001fef8a = t849;
    *(uint8_t*)0x7fff001fef89 = t850;
    *(uint64_t*)0x7fff001fef88 = v13809;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t851;
    *(uint8_t*)0x7fff001fefa6 = t852;
    *(uint8_t*)0x7fff001fefa5 = t853;
    *(uint8_t*)0x7fff001fefa4 = t854;
    *(uint8_t*)0x7fff001fefa3 = t855;
    *(uint8_t*)0x7fff001fefa2 = t856;
    *(uint8_t*)0x7fff001fefa1 = t857;
    *(uint64_t*)0x7fff001fefa0 = v13813;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1419bff70: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v14482;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v14504;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t858;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v13900;
    *(uint8_t*)0x7fff001fedbe = v13901;
    *(uint8_t*)0x7fff001fedbd = v13902;
    *(uint8_t*)0x7fff001fedbc = v13903;
    *(uint8_t*)0x7fff001fedbb = v13904;
    *(uint8_t*)0x7fff001fedba = v13905;
    *(uint8_t*)0x7fff001fedb9 = v13906;
    *(uint8_t*)0x7fff001fedb7 = v13881;
    *(uint8_t*)0x7fff001fedb6 = v13882;
    *(uint8_t*)0x7fff001fedb5 = v13883;
    *(uint8_t*)0x7fff001fedb4 = v13884;
    *(uint8_t*)0x7fff001fedb3 = v13885;
    *(uint8_t*)0x7fff001fedb2 = v13886;
    *(uint8_t*)0x7fff001fedb1 = v13887;
    *(uint128_t*)0x7fff001fedb0 = v14613;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t859;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v13941;
    *(uint8_t*)0x7fff001fedde = v13942;
    *(uint8_t*)0x7fff001feddd = v13943;
    *(uint8_t*)0x7fff001feddc = v13944;
    *(uint8_t*)0x7fff001feddb = v13945;
    *(uint8_t*)0x7fff001fedda = v13946;
    *(uint8_t*)0x7fff001fedd9 = v13947;
    *(uint8_t*)0x7fff001fedd7 = v13930;
    *(uint8_t*)0x7fff001fedd6 = v13931;
    *(uint8_t*)0x7fff001fedd5 = v13932;
    *(uint8_t*)0x7fff001fedd4 = v13933;
    *(uint8_t*)0x7fff001fedd3 = v13934;
    *(uint8_t*)0x7fff001fedd2 = v13935;
    *(uint8_t*)0x7fff001fedd1 = v13936;
    *(uint128_t*)0x7fff001fedd0 = v14690;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t860;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v14047;
    *(uint8_t*)0x7fff001fee1e = v14048;
    *(uint8_t*)0x7fff001fee1d = v14049;
    *(uint8_t*)0x7fff001fee1c = v14050;
    *(uint8_t*)0x7fff001fee1b = v14051;
    *(uint8_t*)0x7fff001fee1a = v14052;
    *(uint8_t*)0x7fff001fee19 = v14053;
    *(uint8_t*)0x7fff001fee17 = v14009;
    *(uint8_t*)0x7fff001fee16 = v14010;
    *(uint8_t*)0x7fff001fee15 = v14011;
    *(uint8_t*)0x7fff001fee14 = v14012;
    *(uint8_t*)0x7fff001fee13 = v14013;
    *(uint8_t*)0x7fff001fee12 = v14014;
    *(uint8_t*)0x7fff001fee11 = v14015;
    *(uint128_t*)0x7fff001fee10 = v14843;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t861;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v14237;
    *(uint8_t*)0x7fff001fee7e = v14238;
    *(uint8_t*)0x7fff001fee7d = v14239;
    *(uint8_t*)0x7fff001fee7c = v14240;
    *(uint8_t*)0x7fff001fee7b = v14241;
    *(uint8_t*)0x7fff001fee7a = v14242;
    *(uint8_t*)0x7fff001fee79 = v14243;
    *(uint8_t*)0x7fff001fee77 = v14226;
    *(uint8_t*)0x7fff001fee76 = v14227;
    *(uint8_t*)0x7fff001fee75 = v14228;
    *(uint8_t*)0x7fff001fee74 = v14229;
    *(uint8_t*)0x7fff001fee73 = v14230;
    *(uint8_t*)0x7fff001fee72 = v14231;
    *(uint8_t*)0x7fff001fee71 = v14232;
    *(uint128_t*)0x7fff001fee70 = v15072;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t862;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v14259;
    *(uint8_t*)0x7fff001fee8e = v14260;
    *(uint8_t*)0x7fff001fee8d = v14261;
    *(uint8_t*)0x7fff001fee8c = v14262;
    *(uint8_t*)0x7fff001fee8b = v14263;
    *(uint8_t*)0x7fff001fee8a = v14264;
    *(uint8_t*)0x7fff001fee89 = v14265;
    *(uint8_t*)0x7fff001fee87 = v14248;
    *(uint8_t*)0x7fff001fee86 = v14249;
    *(uint8_t*)0x7fff001fee85 = v14250;
    *(uint8_t*)0x7fff001fee84 = v14251;
    *(uint8_t*)0x7fff001fee83 = v14252;
    *(uint8_t*)0x7fff001fee82 = v14253;
    *(uint8_t*)0x7fff001fee81 = v14254;
    *(uint128_t*)0x7fff001fee80 = v15111;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t863;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v14300;
    *(uint8_t*)0x7fff001feeae = v14301;
    *(uint8_t*)0x7fff001feead = v14302;
    *(uint8_t*)0x7fff001feeac = v14303;
    *(uint8_t*)0x7fff001feeab = v14304;
    *(uint8_t*)0x7fff001feeaa = v14305;
    *(uint8_t*)0x7fff001feea9 = v14306;
    *(uint8_t*)0x7fff001feea7 = v14281;
    *(uint8_t*)0x7fff001feea6 = v14282;
    *(uint8_t*)0x7fff001feea5 = v14283;
    *(uint8_t*)0x7fff001feea4 = v14284;
    *(uint8_t*)0x7fff001feea3 = v14285;
    *(uint8_t*)0x7fff001feea2 = v14286;
    *(uint8_t*)0x7fff001feea1 = v14287;
    *(uint128_t*)0x7fff001feea0 = v15188;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t864;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v14360;
    *(uint8_t*)0x7fff001feede = v14361;
    *(uint8_t*)0x7fff001feedd = v14362;
    *(uint8_t*)0x7fff001feedc = v14363;
    *(uint8_t*)0x7fff001feedb = v14364;
    *(uint8_t*)0x7fff001feeda = v14365;
    *(uint8_t*)0x7fff001feed9 = v14366;
    *(uint8_t*)0x7fff001feed7 = v14341;
    *(uint8_t*)0x7fff001feed6 = v14342;
    *(uint8_t*)0x7fff001feed5 = v14343;
    *(uint8_t*)0x7fff001feed4 = v14344;
    *(uint8_t*)0x7fff001feed3 = v14345;
    *(uint8_t*)0x7fff001feed2 = v14346;
    *(uint8_t*)0x7fff001feed1 = v14347;
    *(uint128_t*)0x7fff001feed0 = v15303;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t865;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v14390;
    *(uint8_t*)0x7fff001feeee = v14391;
    *(uint8_t*)0x7fff001feeed = v14392;
    *(uint8_t*)0x7fff001feeec = v14393;
    *(uint8_t*)0x7fff001feeeb = v14394;
    *(uint8_t*)0x7fff001feeea = v14395;
    *(uint8_t*)0x7fff001feee9 = v14396;
    *(uint8_t*)0x7fff001feee7 = v14371;
    *(uint8_t*)0x7fff001feee6 = v14372;
    *(uint8_t*)0x7fff001feee5 = v14373;
    *(uint8_t*)0x7fff001feee4 = v14374;
    *(uint8_t*)0x7fff001feee3 = v14375;
    *(uint8_t*)0x7fff001feee2 = v14376;
    *(uint8_t*)0x7fff001feee1 = v14377;
    *(uint128_t*)0x7fff001feee0 = v15342;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t866;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v14401;
    *(uint8_t*)0x7fff001feefe = v14402;
    *(uint8_t*)0x7fff001feefd = v14403;
    *(uint8_t*)0x7fff001feefc = v14404;
    *(uint8_t*)0x7fff001feefb = v14405;
    *(uint8_t*)0x7fff001feefa = v14406;
    *(uint8_t*)0x7fff001feef9 = v14407;
    *(uint8_t*)0x7fff001feef7 = v14382;
    *(uint8_t*)0x7fff001feef6 = v14383;
    *(uint8_t*)0x7fff001feef5 = v14384;
    *(uint8_t*)0x7fff001feef4 = v14385;
    *(uint8_t*)0x7fff001feef3 = v14386;
    *(uint8_t*)0x7fff001feef2 = v14387;
    *(uint8_t*)0x7fff001feef1 = v14388;
    *(uint128_t*)0x7fff001feef0 = v15381;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423633e4: mov qword ptr [r8 - 8], r10
    *(uint8_t*)0x7fff001feff7 = t867;
    *(uint8_t*)0x7fff001feff6 = t868;
    *(uint8_t*)0x7fff001feff5 = t869;
    *(uint8_t*)0x7fff001feff4 = t870;
    *(uint8_t*)0x7fff001feff3 = t871;
    *(uint8_t*)0x7fff001feff2 = t872;
    *(uint8_t*)0x7fff001feff1 = t873;
    *(uint64_t*)0x7fff001feff0 = v15529;

    // 0x1423633e8: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t874;
    *(uint8_t*)0x7fff001fefee = t875;
    *(uint8_t*)0x7fff001fefed = t876;
    *(uint8_t*)0x7fff001fefec = t877;
    *(uint8_t*)0x7fff001fefeb = t878;
    *(uint8_t*)0x7fff001fefea = t879;
    *(uint8_t*)0x7fff001fefe9 = t880;
    *(uint64_t*)0x7fff001fefe8 = v15519;

    // 0x1423633ec: mov qword ptr [r8 - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t881;
    *(uint8_t*)0x7fff001fefe6 = t882;
    *(uint8_t*)0x7fff001fefe5 = t883;
    *(uint8_t*)0x7fff001fefe4 = t884;
    *(uint8_t*)0x7fff001fefe3 = t885;
    *(uint8_t*)0x7fff001fefe2 = t886;
    *(uint8_t*)0x7fff001fefe1 = t887;
    *(uint64_t*)0x7fff001fefe0 = v15527;

    // 0x1423633f0: mov qword ptr [r8 - 0x20], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15517;

    // 0x1423633f4: mov qword ptr [r8 - 0x28], rdi
    *(uint8_t*)0x7fff001fefd7 = t888;
    *(uint8_t*)0x7fff001fefd6 = t889;
    *(uint8_t*)0x7fff001fefd5 = t890;
    *(uint8_t*)0x7fff001fefd4 = t891;
    *(uint8_t*)0x7fff001fefd3 = t892;
    *(uint8_t*)0x7fff001fefd2 = t893;
    *(uint8_t*)0x7fff001fefd1 = t894;
    *(uint64_t*)0x7fff001fefd0 = v15521;

    // 0x1423633f8: mov qword ptr [r8 - 0x30], r14
    *(uint8_t*)0x7fff001fefcf = t895;
    *(uint8_t*)0x7fff001fefce = t896;
    *(uint8_t*)0x7fff001fefcd = t897;
    *(uint8_t*)0x7fff001fefcc = t898;
    *(uint8_t*)0x7fff001fefcb = t899;
    *(uint8_t*)0x7fff001fefca = t900;
    *(uint8_t*)0x7fff001fefc9 = t901;
    *(uint64_t*)0x7fff001fefc8 = v15535;

    // 0x1423633fc: mov qword ptr [r8 - 0x38], r11
    *(uint8_t*)0x7fff001fefc7 = t902;
    *(uint8_t*)0x7fff001fefc6 = t903;
    *(uint8_t*)0x7fff001fefc5 = t904;
    *(uint8_t*)0x7fff001fefc4 = t905;
    *(uint8_t*)0x7fff001fefc3 = t906;
    *(uint8_t*)0x7fff001fefc2 = t907;
    *(uint8_t*)0x7fff001fefc1 = t908;
    *(uint64_t*)0x7fff001fefc0 = v15531;

    // 0x142363400: mov qword ptr [r8 - 0x40], rbx
    *(uint8_t*)0x7fff001fefbf = t909;
    *(uint8_t*)0x7fff001fefbe = t910;
    *(uint8_t*)0x7fff001fefbd = t911;
    *(uint8_t*)0x7fff001fefbc = t912;
    *(uint8_t*)0x7fff001fefbb = t913;
    *(uint8_t*)0x7fff001fefba = t914;
    *(uint8_t*)0x7fff001fefb9 = t915;
    *(uint64_t*)0x7fff001fefb8 = v15533;

    // 0x142363408: mov qword ptr [r8 - 0x48], 0xeac891d
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0x89;
    *(uint64_t*)0x7fff001fefb0 = 0xeac891d;

    // 0x142363410: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v15625;

    // 0x14236341e: mov qword ptr [r8 - 0xa0], rsi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0xf7;
    *(uint64_t*)0x7fff001fef58 = v15649;

    // 0x142363425: mov qword ptr [r12], 0
    *(uint64_t*)0x7fff001fed90 = 0x0;

    // 0x142363436: mov qword ptr [r12 + 0x80], rcx
    *(uint64_t*)0x7fff001fee10 = v15515;

    // 0x14236343e: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee78 = v15625;

    // 0x142363453: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001feef8 = v15708;

    // 0x14046bb82: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x46;
    *(uint8_t*)0x7fff001fef49 = 0xbb;
    *(uint64_t*)0x7fff001fef48 = 0x14046bb86;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed80 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed88 = v15749;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fedb0 = v15755;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fedc8 = v15759;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fedd7 = t916;
    *(uint8_t*)0x7fff001fedd6 = t917;
    *(uint8_t*)0x7fff001fedd5 = t918;
    *(uint8_t*)0x7fff001fedd4 = t919;
    *(uint8_t*)0x7fff001fedd3 = t920;
    *(uint8_t*)0x7fff001fedd2 = t921;
    *(uint8_t*)0x7fff001fedd1 = t922;
    *(uint64_t*)0x7fff001fedd0 = v15761;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fee08 = v15769;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed78 = v15781;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee10 = v16035;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed78 = v16049;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee28 = v16083;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed78 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed70 = v16096;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed6f = t923;
    *(uint8_t*)0x7fff001fed6e = t924;
    *(uint8_t*)0x7fff001fed6d = t925;
    *(uint8_t*)0x7fff001fed6c = t926;
    *(uint8_t*)0x7fff001fed6b = t927;
    *(uint8_t*)0x7fff001fed6a = t928;
    *(uint8_t*)0x7fff001fed69 = t929;
    *(uint64_t*)0x7fff001fed68 = v15799;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee40 = v16158;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee6f = t930;
    *(uint8_t*)0x7fff001fee6e = t931;
    *(uint8_t*)0x7fff001fee6d = t932;
    *(uint8_t*)0x7fff001fee6c = t933;
    *(uint8_t*)0x7fff001fee6b = t934;
    *(uint8_t*)0x7fff001fee6a = t935;
    *(uint8_t*)0x7fff001fee69 = t936;
    *(uint64_t*)0x7fff001fee68 = v15779;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee70 = v16174;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee7f = t937;
    *(uint8_t*)0x7fff001fee7e = t938;
    *(uint8_t*)0x7fff001fee7d = t939;
    *(uint8_t*)0x7fff001fee7c = t940;
    *(uint8_t*)0x7fff001fee7b = t941;
    *(uint8_t*)0x7fff001fee7a = t942;
    *(uint8_t*)0x7fff001fee79 = t943;
    *(uint64_t*)0x7fff001fee78 = v15783;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee87 = t944;
    *(uint8_t*)0x7fff001fee86 = t945;
    *(uint8_t*)0x7fff001fee85 = t946;
    *(uint8_t*)0x7fff001fee84 = t947;
    *(uint8_t*)0x7fff001fee83 = t948;
    *(uint8_t*)0x7fff001fee82 = t949;
    *(uint8_t*)0x7fff001fee81 = t950;
    *(uint64_t*)0x7fff001fee80 = v15785;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee88 = v15787;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feea7 = t951;
    *(uint8_t*)0x7fff001feea6 = t952;
    *(uint8_t*)0x7fff001feea5 = t953;
    *(uint8_t*)0x7fff001feea4 = t954;
    *(uint8_t*)0x7fff001feea3 = t955;
    *(uint8_t*)0x7fff001feea2 = t956;
    *(uint8_t*)0x7fff001feea1 = t957;
    *(uint64_t*)0x7fff001feea0 = v15791;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v15793;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feed7 = t958;
    *(uint8_t*)0x7fff001feed6 = t959;
    *(uint8_t*)0x7fff001feed5 = t960;
    *(uint8_t*)0x7fff001feed4 = t961;
    *(uint8_t*)0x7fff001feed3 = t962;
    *(uint8_t*)0x7fff001feed2 = t963;
    *(uint8_t*)0x7fff001feed1 = t964;
    *(uint64_t*)0x7fff001feed0 = v16171;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feedf = t965;
    *(uint8_t*)0x7fff001feede = t966;
    *(uint8_t*)0x7fff001feedd = t967;
    *(uint8_t*)0x7fff001feedc = t968;
    *(uint8_t*)0x7fff001feedb = t969;
    *(uint8_t*)0x7fff001feeda = t970;
    *(uint8_t*)0x7fff001feed9 = t971;
    *(uint64_t*)0x7fff001feed8 = v15801;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feef7 = 0x67;
    *(uint8_t*)0x7fff001feef6 = 0x9e;
    *(uint8_t*)0x7fff001feef5 = 0x9d;
    *(uint8_t*)0x7fff001feef4 = 0x4d;
    *(uint8_t*)0x7fff001feef3 = 0x94;
    *(uint8_t*)0x7fff001feef2 = 0x59;
    *(uint8_t*)0x7fff001feef1 = 0x66;
    *(uint64_t*)0x7fff001feef0 = v15805;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef20 = v16474;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v16496;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x420000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t972;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v15933;
    *(uint8_t*)0x7fff001fed0e = v15934;
    *(uint8_t*)0x7fff001fed0d = v15935;
    *(uint8_t*)0x7fff001fed0c = v15936;
    *(uint8_t*)0x7fff001fed0b = v15937;
    *(uint8_t*)0x7fff001fed0a = v15938;
    *(uint8_t*)0x7fff001fed09 = v15939;
    *(uint8_t*)0x7fff001fed07 = v15922;
    *(uint8_t*)0x7fff001fed06 = v15923;
    *(uint8_t*)0x7fff001fed05 = v15924;
    *(uint8_t*)0x7fff001fed04 = v15925;
    *(uint8_t*)0x7fff001fed03 = v15926;
    *(uint8_t*)0x7fff001fed02 = v15927;
    *(uint8_t*)0x7fff001fed01 = v15928;
    *(uint128_t*)0x7fff001fed00 = v16681;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x16807e12903106c95d;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x7fff001fef48;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t973;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v16229;
    *(uint8_t*)0x7fff001fedae = v16230;
    *(uint8_t*)0x7fff001fedad = v16231;
    *(uint8_t*)0x7fff001fedac = v16232;
    *(uint8_t*)0x7fff001fedab = v16233;
    *(uint8_t*)0x7fff001fedaa = v16234;
    *(uint8_t*)0x7fff001feda9 = v16235;
    *(uint8_t*)0x7fff001feda7 = v16218;
    *(uint8_t*)0x7fff001feda6 = v16219;
    *(uint8_t*)0x7fff001feda5 = v16220;
    *(uint8_t*)0x7fff001feda4 = v16221;
    *(uint8_t*)0x7fff001feda3 = v16222;
    *(uint8_t*)0x7fff001feda2 = v16223;
    *(uint8_t*)0x7fff001feda1 = v16224;
    *(uint128_t*)0x7fff001feda0 = v17062;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t974;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v16251;
    *(uint8_t*)0x7fff001fedbe = v16252;
    *(uint8_t*)0x7fff001fedbd = v16253;
    *(uint8_t*)0x7fff001fedbc = v16254;
    *(uint8_t*)0x7fff001fedbb = v16255;
    *(uint8_t*)0x7fff001fedba = v16256;
    *(uint8_t*)0x7fff001fedb9 = v16257;
    *(uint8_t*)0x7fff001fedb7 = v16240;
    *(uint8_t*)0x7fff001fedb6 = v16241;
    *(uint8_t*)0x7fff001fedb5 = v16242;
    *(uint8_t*)0x7fff001fedb4 = v16243;
    *(uint8_t*)0x7fff001fedb3 = v16244;
    *(uint8_t*)0x7fff001fedb2 = v16245;
    *(uint8_t*)0x7fff001fedb1 = v16246;
    *(uint128_t*)0x7fff001fedb0 = v17101;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t975;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v16292;
    *(uint8_t*)0x7fff001fedde = v16293;
    *(uint8_t*)0x7fff001feddd = v16294;
    *(uint8_t*)0x7fff001feddc = v16295;
    *(uint8_t*)0x7fff001feddb = v16296;
    *(uint8_t*)0x7fff001fedda = v16297;
    *(uint8_t*)0x7fff001fedd9 = v16298;
    *(uint8_t*)0x7fff001fedd7 = v16273;
    *(uint8_t*)0x7fff001fedd6 = v16274;
    *(uint8_t*)0x7fff001fedd5 = v16275;
    *(uint8_t*)0x7fff001fedd4 = v16276;
    *(uint8_t*)0x7fff001fedd3 = v16277;
    *(uint8_t*)0x7fff001fedd2 = v16278;
    *(uint8_t*)0x7fff001fedd1 = v16279;
    *(uint128_t*)0x7fff001fedd0 = v17178;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t976;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v16352;
    *(uint8_t*)0x7fff001fee0e = v16353;
    *(uint8_t*)0x7fff001fee0d = v16354;
    *(uint8_t*)0x7fff001fee0c = v16355;
    *(uint8_t*)0x7fff001fee0b = v16356;
    *(uint8_t*)0x7fff001fee0a = v16357;
    *(uint8_t*)0x7fff001fee09 = v16358;
    *(uint8_t*)0x7fff001fee07 = v16333;
    *(uint8_t*)0x7fff001fee06 = v16334;
    *(uint8_t*)0x7fff001fee05 = v16335;
    *(uint8_t*)0x7fff001fee04 = v16336;
    *(uint8_t*)0x7fff001fee03 = v16337;
    *(uint8_t*)0x7fff001fee02 = v16338;
    *(uint8_t*)0x7fff001fee01 = v16339;
    *(uint128_t*)0x7fff001fee00 = v17293;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t977;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v16382;
    *(uint8_t*)0x7fff001fee1e = v16383;
    *(uint8_t*)0x7fff001fee1d = v16384;
    *(uint8_t*)0x7fff001fee1c = v16385;
    *(uint8_t*)0x7fff001fee1b = v16386;
    *(uint8_t*)0x7fff001fee1a = v16387;
    *(uint8_t*)0x7fff001fee19 = v16388;
    *(uint8_t*)0x7fff001fee17 = v16363;
    *(uint8_t*)0x7fff001fee16 = v16364;
    *(uint8_t*)0x7fff001fee15 = v16365;
    *(uint8_t*)0x7fff001fee14 = v16366;
    *(uint8_t*)0x7fff001fee13 = v16367;
    *(uint8_t*)0x7fff001fee12 = v16368;
    *(uint8_t*)0x7fff001fee11 = v16369;
    *(uint128_t*)0x7fff001fee10 = v17332;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x679e9d4d945966b40000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef47 = t978;
    *(uint8_t*)0x7fff001fef46 = t979;
    *(uint8_t*)0x7fff001fef45 = t980;
    *(uint8_t*)0x7fff001fef44 = t981;
    *(uint8_t*)0x7fff001fef43 = t982;
    *(uint8_t*)0x7fff001fef42 = t983;
    *(uint8_t*)0x7fff001fef41 = t984;
    *(uint64_t*)0x7fff001fef40 = v17522;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001fef3f = t985;
    *(uint8_t*)0x7fff001fef3e = t986;
    *(uint8_t*)0x7fff001fef3d = t987;
    *(uint8_t*)0x7fff001fef3c = t988;
    *(uint8_t*)0x7fff001fef3b = t989;
    *(uint8_t*)0x7fff001fef3a = t990;
    *(uint8_t*)0x7fff001fef39 = t991;
    *(uint64_t*)0x7fff001fef38 = v17520;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001fef37 = t992;
    *(uint8_t*)0x7fff001fef36 = t993;
    *(uint8_t*)0x7fff001fef35 = t994;
    *(uint8_t*)0x7fff001fef34 = t995;
    *(uint8_t*)0x7fff001fef33 = t996;
    *(uint8_t*)0x7fff001fef32 = t997;
    *(uint8_t*)0x7fff001fef31 = t998;
    *(uint64_t*)0x7fff001fef30 = v17510;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001fef2f = t999;
    *(uint8_t*)0x7fff001fef2e = t1000;
    *(uint8_t*)0x7fff001fef2d = t1001;
    *(uint8_t*)0x7fff001fef2c = t1002;
    *(uint8_t*)0x7fff001fef2b = t1003;
    *(uint8_t*)0x7fff001fef2a = t1004;
    *(uint8_t*)0x7fff001fef29 = t1005;
    *(uint64_t*)0x7fff001fef28 = v17518;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x60;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x4;
    *(uint64_t*)0x7fff001fef20 = v17508;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001fef1f = 0x80;
    *(uint8_t*)0x7fff001fef1e = 0x7e;
    *(uint8_t*)0x7fff001fef1d = 0x12;
    *(uint8_t*)0x7fff001fef1c = 0x90;
    *(uint8_t*)0x7fff001fef1b = 0x31;
    *(uint8_t*)0x7fff001fef1a = 0x6;
    *(uint8_t*)0x7fff001fef19 = 0xc9;
    *(uint64_t*)0x7fff001fef18 = v17512;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001fef17 = t1006;
    *(uint8_t*)0x7fff001fef16 = t1007;
    *(uint8_t*)0x7fff001fef15 = t1008;
    *(uint8_t*)0x7fff001fef14 = t1009;
    *(uint8_t*)0x7fff001fef13 = t1010;
    *(uint8_t*)0x7fff001fef12 = t1011;
    *(uint8_t*)0x7fff001fef11 = t1012;
    *(uint64_t*)0x7fff001fef10 = v17526;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001fef0f = t1013;
    *(uint8_t*)0x7fff001fef0e = t1014;
    *(uint8_t*)0x7fff001fef0d = t1015;
    *(uint8_t*)0x7fff001fef0c = t1016;
    *(uint8_t*)0x7fff001fef0b = t1017;
    *(uint8_t*)0x7fff001fef0a = t1018;
    *(uint8_t*)0x7fff001fef09 = t1019;
    *(uint64_t*)0x7fff001fef08 = v17524;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v17504;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint32_t*)0x7fff001feee8 = 0x42;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0xe;
    *(uint8_t*)0x7fff001feeda = 0xac;
    *(uint8_t*)0x7fff001feed9 = 0xde;
    *(uint64_t*)0x7fff001feed8 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v17636;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x10;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint32_t*)0x7fff001feefc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xef;
    *(uint64_t*)0x7fff001fed00 = v17667;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fed0f = 0x6a;
    *(uint8_t*)0x7fff001fed0e = 0x64;
    *(uint8_t*)0x7fff001fed0d = 0x12;
    *(uint8_t*)0x7fff001fed0c = 0x73;
    *(uint8_t*)0x7fff001fed0b = 0xef;
    *(uint8_t*)0x7fff001fed0a = 0xee;
    *(uint8_t*)0x7fff001fed09 = 0xf4;
    *(uint64_t*)0x7fff001fed08 = v17682;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v17711;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x10;
    *(uint64_t*)0x7fff001feda8 = 0x1000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fedb8 = v17748;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint64_t*)0x7fff001fedd8 = v17766;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint64_t*)0x7fff001fee08 = v17787;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x1b;
    *(uint8_t*)0x7fff001fee89 = 0x8;
    *(uint64_t*)0x7fff001fee88 = v17823;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x6b;
    *(uint8_t*)0x7fff001fecc6 = 0xa8;
    *(uint8_t*)0x7fff001fecc5 = 0xf2;
    *(uint8_t*)0x7fff001fecc4 = 0xe7;
    *(uint8_t*)0x7fff001fecc3 = 0xec;
    *(uint8_t*)0x7fff001fecc2 = 0x78;
    *(uint8_t*)0x7fff001fecc1 = 0x5c;
    *(uint64_t*)0x7fff001fecc0 = v17821;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fee28 = v17819;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x45;
    *(uint8_t*)0x7fff001fecb9 = 0xd3;
    *(uint64_t*)0x7fff001fecb8 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x45;
    *(uint8_t*)0x7fff001fee79 = 0xd3;
    *(uint64_t*)0x7fff001fee78 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint64_t*)0x7fff001fee70 = v17901;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee6f = t1020;
    *(uint8_t*)0x7fff001fee6e = t1021;
    *(uint8_t*)0x7fff001fee6d = t1022;
    *(uint8_t*)0x7fff001fee6c = t1023;
    *(uint8_t*)0x7fff001fee6b = t1024;
    *(uint8_t*)0x7fff001fee6a = t1025;
    *(uint8_t*)0x7fff001fee69 = t1026;
    *(uint64_t*)0x7fff001fee68 = v17933;

    // 0x1401b0880: push rbx
    *(uint64_t*)0x7fff001fee60 = v17931;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x1b;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1401b090d;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001fee37 = 0x88;
    *(uint8_t*)0x7fff001fee36 = 0xef;
    *(uint8_t*)0x7fff001fee35 = 0x18;
    *(uint8_t*)0x7fff001fee34 = 0xc7;
    *(uint8_t*)0x7fff001fee33 = 0x1d;
    *(uint8_t*)0x7fff001fee32 = 0xde;
    *(uint8_t*)0x7fff001fee31 = 0x2c;
    *(uint64_t*)0x7fff001fee30 = v17917;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fee2f = 0x6a;
    *(uint8_t*)0x7fff001fee2e = 0x64;
    *(uint8_t*)0x7fff001fee2d = 0x12;
    *(uint8_t*)0x7fff001fee2c = 0x73;
    *(uint8_t*)0x7fff001fee2b = 0xef;
    *(uint8_t*)0x7fff001fee2a = 0xee;
    *(uint8_t*)0x7fff001fee29 = 0xf4;
    *(uint64_t*)0x7fff001fee28 = v17893;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x10;
    *(uint64_t*)0x7fff001fee20 = v18003;

    // 0x1400ccdb7: push rdi
    *(uint64_t*)0x7fff001fee18 = v18005;

    // 0x1400ccdb8: push rbx
    *(uint64_t*)0x7fff001fee10 = v18051;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0xc;
    *(uint8_t*)0x7fff001fede9 = 0xce;
    *(uint64_t*)0x7fff001fede8 = 0x1400cce46;

    // 0x1400ccbff: push r15
    *(uint8_t*)0x7fff001fede7 = 0x7d;
    *(uint8_t*)0x7fff001fede6 = 0xb7;
    *(uint8_t*)0x7fff001fede5 = 0x38;
    *(uint8_t*)0x7fff001fede4 = 0xf4;
    *(uint8_t*)0x7fff001fede3 = 0xca;
    *(uint8_t*)0x7fff001fede2 = 0x46;
    *(uint8_t*)0x7fff001fede1 = 0x99;
    *(uint64_t*)0x7fff001fede0 = v18275;

    // 0x1400ccc01: push r14
    *(uint8_t*)0x7fff001feddf = 0x6a;
    *(uint8_t*)0x7fff001fedde = 0x64;
    *(uint8_t*)0x7fff001feddd = 0x12;
    *(uint8_t*)0x7fff001feddc = 0x73;
    *(uint8_t*)0x7fff001feddb = 0xef;
    *(uint8_t*)0x7fff001fedda = 0xee;
    *(uint8_t*)0x7fff001fedd9 = 0xf4;
    *(uint64_t*)0x7fff001fedd8 = v17893;

    // 0x1400ccc03: push r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xef;
    *(uint64_t*)0x7fff001fedd0 = v17891;

    // 0x1400ccc05: push rsi
    *(uint64_t*)0x7fff001fedc8 = v18200;

    // 0x1400ccc06: push rdi
    *(uint64_t*)0x7fff001fedc0 = v18239;

    // 0x1400ccc07: push rbx
    *(uint64_t*)0x7fff001fedb8 = v18312;

    // 0x1400ccc08: push rax
    *(uint64_t*)0x7fff001fedb0 = v18321;

    // 0x1400ccc90: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cccbb: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fedb0 = v18528;

    // 0x1400ccd36: mov qword ptr [rbx], rdi
    *(uint64_t*)0x7fff001fedb0 = v18702;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    *(bytes<0>*)<sym> = v18722;
    *(bytes<0>*)<sym> = v18702;
    *(bytes<0>*)<sym> = v18722;
    *(bytes<0>*)<sym> = v18722;
    *(bytes<0>*)<sym> = v18722;
    *(uint64_t*)0x14032bd98 = v18702;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    *(uint8_t*)0x14032bd9f = 0xf0;
    *(uint8_t*)0x14032bd9e = 0x80;
    *(uint8_t*)0x14032bd9d = 0x95;
    *(uint8_t*)0x14032bd9c = 0x8a;
    *(uint8_t*)0x14032bd9b = 0x1e;
    *(uint8_t*)0x14032bd9a = 0xce;
    *(uint8_t*)0x14032bd99 = 0x76;
    *(uint64_t*)0x14032bd98 = 0xf080958a1ece7672;

    // 0x1400cce50: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x9c4a5d9998589bdc;

    // 0x1401b097b: push r15
    *(uint8_t*)0x7fff001fee77 = 0x88;
    *(uint8_t*)0x7fff001fee76 = 0xef;
    *(uint8_t*)0x7fff001fee75 = 0x18;
    *(uint8_t*)0x7fff001fee74 = 0xc7;
    *(uint8_t*)0x7fff001fee73 = 0x1d;
    *(uint8_t*)0x7fff001fee72 = 0xde;
    *(uint8_t*)0x7fff001fee71 = 0x2c;
    *(uint64_t*)0x7fff001fee70 = v18943;

    // 0x1401b097d: push r14
    *(uint8_t*)0x7fff001fee6f = 0x6a;
    *(uint8_t*)0x7fff001fee6e = 0x64;
    *(uint8_t*)0x7fff001fee6d = 0x12;
    *(uint8_t*)0x7fff001fee6c = 0x73;
    *(uint8_t*)0x7fff001fee6b = 0xef;
    *(uint8_t*)0x7fff001fee6a = 0xee;
    *(uint8_t*)0x7fff001fee69 = 0xf4;
    *(uint64_t*)0x7fff001fee68 = v18940;

    // 0x1401b097f: push rsi
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v19033;

    // 0x1401b0980: push rdi
    *(uint8_t*)0x7fff001fee5f = t1027;
    *(uint8_t*)0x7fff001fee5e = t1028;
    *(uint8_t*)0x7fff001fee5d = t1029;
    *(uint8_t*)0x7fff001fee5c = t1030;
    *(uint8_t*)0x7fff001fee5b = t1031;
    *(uint8_t*)0x7fff001fee5a = t1032;
    *(uint8_t*)0x7fff001fee59 = t1033;
    *(uint64_t*)0x7fff001fee58 = v19030;

    // 0x1401b0981: push rbp
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xef;
    *(uint64_t*)0x7fff001fee50 = v17923;

    // 0x1401b0982: push rbx
    *(uint8_t*)0x7fff001fee4f = 0x6b;
    *(uint8_t*)0x7fff001fee4e = 0xa8;
    *(uint8_t*)0x7fff001fee4d = 0xf2;
    *(uint8_t*)0x7fff001fee4c = 0xe7;
    *(uint8_t*)0x7fff001fee4b = 0xec;
    *(uint8_t*)0x7fff001fee4a = 0x78;
    *(uint8_t*)0x7fff001fee49 = 0x5c;
    *(uint64_t*)0x7fff001fee48 = v19027;

    // 0x1401b09ae: test rsi, rsi
    *(bytes<0>*)<sym> = v19117;

    // 0x1401b09dc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1010;

    // 0x1401b09e2: test ebx, ebx
    *(bytes<0>*)<sym> = 0x4246744e;

    // 0x1401b0a96: call r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x1b;
    *(uint8_t*)0x7fff001fee19 = 0xa;
    *(uint64_t*)0x7fff001fee18 = 0x1401b0a99;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x10;
    *(uint64_t*)0x7fff001fee10 = v19239;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x10;
    *(uint64_t*)0x7fff001fee08 = v19117;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19232;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x42;
    *(uint8_t*)0x7fff001fedfa = 0x46;
    *(uint8_t*)0x7fff001fedf9 = 0x74;
    *(uint64_t*)0x7fff001fedf8 = v19119;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x15;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fedc7 = 0x6e;
    *(uint8_t*)0x7fff001fedc6 = 0xe;
    *(uint8_t*)0x7fff001fedc5 = 0xf6;
    *(uint8_t*)0x7fff001fedc4 = 0x51;
    *(uint8_t*)0x7fff001fedc3 = 0x5c;
    *(uint8_t*)0x7fff001fedc2 = 0x70;
    *(uint8_t*)0x7fff001fedc1 = 0x10;
    *(uint64_t*)0x7fff001fedc0 = v19403;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19440;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fedb7 = 0x16;
    *(uint8_t*)0x7fff001fedb6 = 0xe1;
    *(uint8_t*)0x7fff001fedb5 = 0x72;
    *(uint8_t*)0x7fff001fedb4 = 0x3a;
    *(uint8_t*)0x7fff001fedb3 = 0xc;
    *(uint8_t*)0x7fff001fedb2 = 0x47;
    *(uint8_t*)0x7fff001fedb1 = 0x6b;
    *(uint64_t*)0x7fff001fedb0 = v19453;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
