# Devirtualized pseudocode — chain driver_140404130

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140404130` |
| seed | `0x1c4b806fcd061b92` |
| insns_emulated | `4000` |
| expected_insns | `1134` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1066 |
| raw mem_writes | 6824 |
| stmts after lifting | 7890 |
| constant-only writes before fold | 6890 |
| constant-only writes after fold  | 6890 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 6277 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15ea
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v3709 - v3707)
    t3 = (v3750 - v3723)
    t4 = (v3742 + v3752)
    t5 = (v3774 - v3723)
    t6 = (v3797 + v3789)
    t7 = (v4040 ^ v4038)
    t8 = (v4042 * v4038)
    t9 = (v4053 >> 0x3c)
   t10 = (v4062 >> 0x20)
   t11 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
   t12 = (v4071 ^ v4049)
   t13 = (v4087 ^ v4085)
   t14 = (v4089 * v4085)
   t15 = (v4100 >> 0x3c)
   t16 = (v4109 >> 0x20)
   t17 = (v4111 >> (zext<64>(extract<7:0>(v4102)) & 0x3f))
   t18 = (v4078 * v4038)
   t19 = (v4118 ^ v4096)
   t20 = (v4129 * v4085)
   t21 = (v4153 ^ v4151)
   t22 = (v4155 * v4151)
   t23 = (v4166 >> 0x3c)
   t24 = (v4175 >> 0x20)
   t25 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t26 = (v4184 ^ v4162)
   t27 = (v4191 * v4151)
   t28 = (v4198 ^ v4125)
   t29 = (v4209 ^ v4202)
   t30 = (v4220 ^ v4218)
   t31 = (v4222 * v4218)
   t32 = (v4233 >> 0x3c)
   t33 = (v4242 >> 0x20)
   t34 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t35 = (v4251 ^ v4229)
   t36 = (v4258 * v4218)
   t37 = (v4265 ^ v4125)
   t38 = (v4276 ^ v4269)
   t39 = (v4435 ^ v4125)
   t40 = (v4455 + v4437)
   t41 = (v4278 | v4211)
   t42 = concat(0x0, ((v4477 == 1) ? 0x1 : 0x0))
   t43 = (v4483 ^ v4481)
   t44 = (v4485 * v4481)
   t45 = (v4496 >> 0x3c)
   t46 = (v4505 >> 0x20)
   t47 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t48 = (v4514 ^ v4492)
   t49 = (v4521 * v4481)
   t50 = (v4528 ^ v4125)
   t51 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4553)
   t53 = (v4576 ^ v4574)
   t54 = (v4578 * v4574)
   t55 = (v4589 >> 0x3c)
   t56 = (v4598 >> 0x20)
   t57 = (v4600 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t58 = (v4607 ^ v4585)
   t59 = (v4623 ^ v4621)
   t60 = (v4625 * v4621)
   t61 = (v4636 >> 0x3c)
   t62 = (v4645 >> 0x20)
   t63 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t64 = (v4614 * v4574)
   t65 = (v4654 ^ v4632)
   t66 = (v4665 * v4621)
   t67 = (v4661 ^ v4672)
   t68 = (v4685 ^ v4683)
   t69 = (v4687 * v4683)
   t70 = (v4698 >> 0x3c)
   t71 = (v4707 >> 0x20)
   t72 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t73 = (v4723 ^ v4676)
   t74 = (v4716 ^ v4694)
   t75 = (v4732 * v4683)
   t76 = (v4739 ^ v4672)
   t77 = (v4750 ^ v4743)
   t78 = (v4752 | v4725)
   t79 = (v4768 ^ v4766)
   t80 = (v4770 * v4766)
   t81 = (v4781 >> 0x3c)
   t82 = (v4790 >> 0x20)
   t83 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t84 = (v4799 ^ v4777)
   t85 = (v4806 * v4766)
   t86 = (v4813 ^ v4672)
   t87 = (v4824 ^ v4817)
   t88 = (v4457 * v4561)
   t89 = (v4883 - v4833)
   t90 = (v4826 | v4759)
   t91 = concat(0x0, ((v4909 == 1) ? 0x1 : 0x0))
   t92 = (v4917 ^ v4915)
   t93 = (v4919 * v4915)
   t94 = (v4930 >> 0x3c)
   t95 = (v4939 >> 0x20)
   t96 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
   t97 = (v4948 ^ v4926)
   t98 = (v4973 * v4915)
   t99 = (v4980 ^ v4672)
  t100 = (v5010 - v5002)
  t101 = (v5020 + v5012)
  t102 = (v5046 ^ v5044)
  t103 = (v5048 * v5044)
  t104 = (v5059 >> 0x3c)
  t105 = (v5068 >> 0x20)
  t106 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t107 = (v5086 ^ v5084)
  t108 = (v5088 * v5084)
  t109 = (v5099 >> 0x3c)
  t110 = (v5108 >> 0x20)
  t111 = (v5110 >> (zext<64>(extract<7:0>(v5101)) & 0x3f))
  t112 = (v5077 ^ v5055)
  t113 = (v5124 * v5044)
  t114 = (v5117 ^ v5095)
  t115 = (v5135 * v5084)
  t116 = (v5142 ^ v5131)
  t117 = (v5153 ^ v5146)
  t118 = (v5164 ^ v5162)
  t119 = (v5166 * v5162)
  t120 = (v5177 >> 0x3c)
  t121 = (v5186 >> 0x20)
  t122 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
  t123 = (v5195 ^ v5173)
  t124 = (v5202 * v5162)
  t125 = (v5209 ^ v5131)
  t126 = (v5220 ^ v5213)
  t127 = (v5231 ^ v5229)
  t128 = (v5244 * v5229)
  t129 = (v5255 >> 0x3c)
  t130 = (v5264 >> 0x20)
  t131 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
  t132 = (v5222 | v5155)
  t133 = (v5273 ^ v5251)
  t134 = (v5287 * v5229)
  t135 = (v5294 ^ v5131)
  t136 = (v5305 ^ v5298)
  t137 = (v5325 - v5042)
  t138 = (v5307 | v5280)
  t139 = concat(0x0, ((v5359 == 1) ? 0x1 : 0x0))
  t140 = (v3625 ^ v5385)
  t141 = (v5387 * v5385)
  t142 = (v5398 >> 0x3c)
  t143 = (v5407 >> 0x20)
  t144 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
  t145 = (v5416 ^ v5394)
  t146 = (v5423 * v5385)
  t147 = (v5430 ^ v5131)
  t148 = (v5441 - v5042)
  t149 = (v5481 + v5462)
  t150 = (v5703 - v5695)
  t151 = (v5840 - v5859)
  t152 = (v5869 + v5861)
  t153 = (v5434 - v5885)
  t154 = (v5912 + v5904)
  t155 = (v6060 - v5042)
  t156 = (v6110 + v6102)
  t157 = (v5695 + v5836)
  t158 = (v6128 + v6140)
  t159 = (v6188 - v6190)
  t160 = (v6200 * v6192)
  t161 = (v6190 + v6202)
  t162 = (v6214 - v6206)
  t163 = (v6180 + v6216)
  t164 = (v6192 - v6244)
  t165 = zext<?>(v6276)
  t166 = zext<?>(v6279)
  t167 = zext<?>(v6287)
  t168 = zext<?>(v6296)
  t169 = zext<?>(v6301)
  t170 = zext<?>(v6309)
  t171 = zext<?>(v6318)
  t172 = zext<?>(v6321)
  t173 = zext<?>(v6330)
  t174 = (v6338 >> 0x15)
  t175 = (v6347 >> 0x14)
  t176 = zext<?>(v6356)
  t177 = concat(0x0, ((v6373 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v6390) & ~(v6394)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6398)
  t180 = zext<?>(v6409)
  t181 = zext<?>(v6414)
  t182 = zext<?>(v6423)
  t183 = (v6424 << 0x15)
  t184 = (v6331 | v6434)
  t185 = zext<?>(v6448)
  t186 = zext<?>(v6456)
  t187 = (v6464 >> 0x2a)
  t188 = (v6274 >> 0x29)
  t189 = zext<?>(v6480)
  t190 = concat(0x0, ((v6500 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6504)
  t192 = zext<?>(v6507)
  t193 = zext<?>(v6510)
  t194 = concat(0x0, ((v6527 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v6535)
  t196 = concat(0x0, (((~(v6552) & ~(v6556)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6567)
  t198 = zext<?>(v6575)
  t199 = concat(0x0, ((v6596 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6600)
  t201 = zext<?>(v6609)
  t202 = zext<?>(v6612)
  t203 = zext<?>(v6620)
  t204 = zext<?>(v6630)
  t205 = zext<?>(v6641)
  t206 = zext<?>(v6650)
  t207 = (v6651 << 0x2a)
  t208 = (v6441 & v6668)
  t209 = (v6670 | v6661)
  t210 = (v6686 >> 0x3f)
  t211 = zext<?>(v6695)
  t212 = (v6684 >> 0x3e)
  t213 = concat(extract<63:8>(v6703), (extract<7:0>(v6703) ^ extract<7:0>(v6695)))
  t214 = concat(0x0, (((v6500 == 1) ? 0x1 : 0x0) & ((v6373 == 1) ? 0x1 : 0x0)))
  t215 = concat(0x0, (((v6527 == 1) ? 0x1 : 0x0) | (((v6500 == 1) ? 0x1 : 0x0) & ((v6373 == 1) ? 0x1 : 0x0))))
  t216 = zext<?>(v6733)
  t217 = zext<?>(v6741)
  t218 = concat(0x1fff, ((v6754 == 1) ? 0x1 : 0x0))
  t219 = concat(0x1fff, (((v6754 == 1) ? 0x1 : 0x0) & (((v6527 == 1) ? 0x1 : 0x0) | (((v6500 == 1) ? 0x1 : 0x0) & ((v6373 == 1) ? 0x1 : 0x0)))))
  t220 = concat(0x1a70, ((v6769 == 1) ? 0x1 : 0x0))
  t221 = concat(0x1a70, (((v6769 == 1) ? 0x1 : 0x0) | (((v6754 == 1) ? 0x1 : 0x0) & (((v6527 == 1) ? 0x1 : 0x0) | (((v6500 == 1) ? 0x1 : 0x0) & ((v6373 == 1) ? 0x1 : 0x0))))))
  t222 = concat(0x1a70, ((((v6769 == 1) ? 0x1 : 0x0) | (((v6754 == 1) ? 0x1 : 0x0) & (((v6527 == 1) ? 0x1 : 0x0) | (((v6500 == 1) ? 0x1 : 0x0) & ((v6373 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6703) ^ extract<7:0>(v6695))))
  t223 = concat(0x1fff, (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, (((v6596 == 1) ? 0x1 : 0x0) & v6564))
  t225 = concat(0x0, ((((~(v6552) & ~(v6556)) == 1) ? 0x1 : 0x0) | (((v6596 == 1) ? 0x1 : 0x0) & v6564)))
  t226 = zext<?>(v6815)
  t227 = zext<?>(v6823)
  t228 = concat(extract<63:8>(v6703), ((v6837 == 1) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v6703), (((v6837 == 1) ? 0x1 : 0x0) & ((((~(v6552) & ~(v6556)) == 1) ? 0x1 : 0x0) | (((v6596 == 1) ? 0x1 : 0x0) & v6564))))
  t230 = concat(extract<63:8>(v6703), ((((v6837 == 1) ? 0x1 : 0x0) & ((((~(v6552) & ~(v6556)) == 1) ? 0x1 : 0x0) | (((v6596 == 1) ? 0x1 : 0x0) & v6564))) | (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0)))
  t231 = concat(extract<63:8>(v6703), (((((v6837 == 1) ? 0x1 : 0x0) & ((((~(v6552) & ~(v6556)) == 1) ? 0x1 : 0x0) | (((v6596 == 1) ? 0x1 : 0x0) & v6564))) | (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0)) ^ ((((v6769 == 1) ? 0x1 : 0x0) | (((v6754 == 1) ? 0x1 : 0x0) & (((v6527 == 1) ? 0x1 : 0x0) | (((v6500 == 1) ? 0x1 : 0x0) & ((v6373 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6703) ^ extract<7:0>(v6695)))))
  t232 = zext<?>(v6863)
  t233 = (v6864 << 0x3f)
  t234 = ((extract<0:0>((v6677 >> 0x3f)) == 0) ? v6677 : (v6677 & (v6677 - 0x8000000000000000)))
  t235 = (v6874 | v6866)
  t236 = (v6883 * v3599)
  t237 = (v6889 * v6876)
  t238 = (v6876 - v6264)
  t239 = (v6891 - v6264)
  t240 = (v6885 - v6264)
  t241 = (v7611 - v7624)
  t242 = (v7620 - v7624)
  t243 = (v7648 * v7624)
  t244 = concat(extract<63:8>(v7557), 0x78)
  t245 = -(v7817)
  t246 = -(v7852)
  t247 = (v7887 * v4554)
  t248 = (v7893 + v7889)
  t249 = concat(extract<63:8>(v7557), 0x79)
  t250 = (v7768 - v7914)
  t251 = (v7947 + v7939)
  t252 = (v7971 + v7963)
  t253 = (v8050 - v7914)
  t254 = (v8070 + v8062)
  t255 = (v8104 + v8096)
  t256 = (v8106 + 0x11bc1)
  t257 = -(v8232)
  t258 = -(v8269)
  t259 = (v8306 * v7914)
  t260 = (v8363 + v5972)
  t261 = (v8375 + v8373)
  t262 = (v8395 + v8393)
  t263 = (v8449 - v8447)
  t264 = (v8439 + v8451)
  t265 = (v8447 + v8373)
  t266 = (v8477 + v8475)
  t267 = (v8563 * v4554)
  t268 = (v8577 + v8569)
  t269 = (v8565 + v8524)
  t270 = (v8639 + v8631)
  t271 = (v8641 + v6150)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v3599)
  t357 = extract<55:48>(v3599)
  t358 = extract<47:40>(v3599)
  t359 = extract<39:32>(v3599)
  t360 = extract<31:24>(v3599)
  t361 = extract<23:16>(v3599)
  t362 = extract<15:8>(v3599)
  t363 = extract<63:56>(v3612)
  t364 = extract<55:48>(v3612)
  t365 = extract<47:40>(v3612)
  t366 = extract<39:32>(v3612)
  t367 = extract<31:24>(v3612)
  t368 = extract<23:16>(v3612)
  t369 = extract<15:8>(v3612)
  t370 = extract<63:56>(v3627)
  t371 = extract<55:48>(v3627)
  t372 = extract<47:40>(v3627)
  t373 = extract<39:32>(v3627)
  t374 = extract<31:24>(v3627)
  t375 = extract<23:16>(v3627)
  t376 = extract<15:8>(v3627)
  t377 = extract<63:56>(v3653)
  t378 = extract<55:48>(v3653)
  t379 = extract<47:40>(v3653)
  t380 = extract<39:32>(v3653)
  t381 = extract<31:24>(v3653)
  t382 = extract<23:16>(v3653)
  t383 = extract<15:8>(v3653)
  t384 = extract<63:56>(v3666)
  t385 = extract<55:48>(v3666)
  t386 = extract<47:40>(v3666)
  t387 = extract<39:32>(v3666)
  t388 = extract<31:24>(v3666)
  t389 = extract<23:16>(v3666)
  t390 = extract<15:8>(v3666)
  t391 = extract<63:56>(v3679)
  t392 = extract<55:48>(v3679)
  t393 = extract<47:40>(v3679)
  t394 = extract<39:32>(v3679)
  t395 = extract<31:24>(v3679)
  t396 = extract<23:16>(v3679)
  t397 = extract<15:8>(v3679)
  t398 = extract<63:56>(v3692)
  t399 = extract<55:48>(v3692)
  t400 = extract<47:40>(v3692)
  t401 = extract<39:32>(v3692)
  t402 = extract<31:24>(v3692)
  t403 = extract<23:16>(v3692)
  t404 = extract<15:8>(v3692)
  t405 = extract<63:56>(v4136)
  t406 = extract<55:48>(v4136)
  t407 = extract<47:40>(v4136)
  t408 = extract<39:32>(v4136)
  t409 = extract<31:24>(v4136)
  t410 = extract<23:16>(v4136)
  t411 = extract<15:8>(v4136)
  t412 = extract<63:56>(v4437)
  t413 = extract<55:48>(v4437)
  t414 = extract<47:40>(v4437)
  t415 = extract<39:32>(v4437)
  t416 = extract<31:24>(v4437)
  t417 = extract<23:16>(v4437)
  t418 = extract<15:8>(v4437)
  t419 = (v4532 - v4539)
  t420 = (extract<31:0>(v4551) & extract<31:0>(v4479))
  t421 = extract<63:56>(v4554)
  t422 = extract<55:48>(v4554)
  t423 = extract<47:40>(v4554)
  t424 = extract<39:32>(v4554)
  t425 = extract<31:24>(v4553)
  t426 = extract<23:16>(v4553)
  t427 = extract<15:8>(v4553)
  t428 = extract<63:56>(v4984)
  t429 = extract<55:48>(v4984)
  t430 = extract<47:40>(v4984)
  t431 = extract<39:32>(v4984)
  t432 = extract<31:24>(v4984)
  t433 = extract<23:16>(v4984)
  t434 = extract<15:8>(v4984)
  t435 = extract<63:56>(v3625)
  t436 = extract<55:48>(v3625)
  t437 = extract<47:40>(v3625)
  t438 = extract<39:32>(v3625)
  t439 = extract<31:24>(v3625)
  t440 = extract<23:16>(v3625)
  t441 = extract<15:8>(v3625)
  t442 = extract<63:56>(v5042)
  t443 = extract<55:48>(v5042)
  t444 = extract<47:40>(v5042)
  t445 = extract<39:32>(v5042)
  t446 = extract<31:24>(v5042)
  t447 = extract<23:16>(v5042)
  t448 = extract<15:8>(v5042)
  t449 = extract<63:56>(v5885)
  t450 = extract<55:48>(v5885)
  t451 = extract<47:40>(v5885)
  t452 = extract<39:32>(v5885)
  t453 = extract<31:24>(v5885)
  t454 = extract<23:16>(v5885)
  t455 = extract<15:8>(v5885)
  t456 = extract<63:56>(v5972)
  t457 = extract<55:48>(v5972)
  t458 = extract<47:40>(v5972)
  t459 = extract<39:32>(v5972)
  t460 = extract<31:24>(v5972)
  t461 = extract<23:16>(v5972)
  t462 = extract<15:8>(v5972)
  t463 = extract<63:56>(v6150)
  t464 = extract<55:48>(v6150)
  t465 = extract<47:40>(v6150)
  t466 = extract<39:32>(v6150)
  t467 = extract<31:24>(v6150)
  t468 = extract<23:16>(v6150)
  t469 = extract<15:8>(v6150)
  t470 = extract<31:0>(v6274)
  t471 = (v6276 & 0x9c4be)
  t472 = (v6279 + v6279)
  t473 = extract<31:0>((v6274 + v6272))
  t474 = (v6296 & 0x1fffff)
  t475 = -(v6287)
  t476 = extract<31:0>((v6274 + v6310))
  t477 = (v6318 + 0x9c4be)
  t478 = (v6321 & 0x1fffff)
  t479 = (extract<31:0>(v6349) & 0x184e58)
  t480 = (v6301 - 0x9c4be)
  t481 = (v6330 - v6301)
  t482 = (extract<31:0>(v6340) + extract<31:0>(v6379))
  t483 = extract<31:0>((v6399 + v6407))
  t484 = (v6409 - v6356)
  t485 = (v6414 - extract<31:0>(v6396))
  t486 = (v6409 & 0x1fffff)
  t487 = (v6423 & 0x1fffff)
  t488 = (extract<31:0>(v6473) & 0x14e190)
  t489 = (v6398 & 0x1fffff)
  t490 = extract<31:0>(v6502)
  t491 = extract<31:0>(v6379)
  t492 = (v6504 & extract<31:0>(v6379))
  t493 = (v6448 - 0xc272c)
  t494 = (v6510 | extract<31:0>(v6533))
  t495 = (v6456 - v6448)
  t496 = extract<31:0>(v6396)
  t497 = (v6356 | extract<31:0>(v6396))
  t498 = -(v6567)
  t499 = (v6575 & 0x1fffff)
  t500 = (v6535 + extract<31:0>(v6466))
  t501 = extract<31:0>(v6598)
  t502 = (v6609 & extract<31:0>(v6396))
  t503 = (v6612 | extract<31:0>(v6558))
  t504 = (0x1a70c8 + v6600)
  t505 = (v6630 - v6480)
  t506 = (v6641 - v6620)
  t507 = (extract<31:0>(v6688) ^ 0x7fcc3379)
  t508 = (v6630 & 0x1fffff)
  t509 = (v6650 & 0x1fffff)
  t510 = (v6600 & 0x1fffff)
  t511 = (v6733 - 0x1a70c8)
  t512 = (v6741 - v6733)
  t513 = (v6620 | v6480)
  t514 = -(v6815)
  t515 = (v6823 & 0x1fffff)
  t516 = (((((v6837 == 1) ? 0x1 : 0x0) & ((((~(v6552) & ~(v6556)) == 1) ? 0x1 : 0x0) | (((v6596 == 1) ? 0x1 : 0x0) & v6564))) | (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0)) ^ ((((v6769 == 1) ? 0x1 : 0x0) | (((v6754 == 1) ? 0x1 : 0x0) & (((v6527 == 1) ? 0x1 : 0x0) | (((v6500 == 1) ? 0x1 : 0x0) & ((v6373 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6703) ^ extract<7:0>(v6695))))
  t517 = zext<?>(v6862)
  t518 = extract<63:56>(v7557)
  t519 = extract<55:48>(v7557)
  t520 = extract<47:40>(v7557)
  t521 = extract<39:32>(v7557)
  t522 = extract<31:24>(v7557)
  t523 = extract<23:16>(v7557)
  t524 = extract<15:8>(v7557)
  t525 = extract<63:56>(v6985)
  t526 = extract<55:48>(v6985)
  t527 = extract<47:40>(v6985)
  t528 = extract<39:32>(v6985)
  t529 = extract<31:24>(v6985)
  t530 = extract<23:16>(v6985)
  t531 = extract<15:8>(v6985)
  t532 = extract<63:56>(v7706)
  t533 = extract<55:48>(v7706)
  t534 = extract<47:40>(v7706)
  t535 = extract<39:32>(v7706)
  t536 = extract<31:24>(v7706)
  t537 = extract<23:16>(v7706)
  t538 = extract<15:8>(v7706)
  t539 = extract<63:56>(v7833)
  t540 = extract<55:48>(v7833)
  t541 = extract<47:40>(v7833)
  t542 = extract<39:32>(v7833)
  t543 = extract<31:24>(v7833)
  t544 = extract<23:16>(v7833)
  t545 = extract<15:8>(v7833)
  t546 = extract<63:56>(v7868)
  t547 = extract<55:48>(v7868)
  t548 = extract<47:40>(v7868)
  t549 = extract<39:32>(v7868)
  t550 = extract<31:24>(v7868)
  t551 = extract<23:16>(v7868)
  t552 = extract<15:8>(v7868)
  t553 = extract<63:56>(v8248)
  t554 = extract<55:48>(v8248)
  t555 = extract<47:40>(v8248)
  t556 = extract<39:32>(v8248)
  t557 = extract<31:24>(v8248)
  t558 = extract<23:16>(v8248)
  t559 = extract<15:8>(v8248)
  t560 = extract<63:56>(v8285)
  t561 = extract<55:48>(v8285)
  t562 = extract<47:40>(v8285)
  t563 = extract<39:32>(v8285)
  t564 = extract<31:24>(v8285)
  t565 = extract<23:16>(v8285)
  t566 = extract<15:8>(v8285)
  t567 = extract<63:56>(v8344)
  t568 = extract<55:48>(v8344)
  t569 = extract<47:40>(v8344)
  t570 = extract<39:32>(v8344)
  t571 = extract<31:24>(v8344)
  t572 = extract<23:16>(v8344)
  t573 = extract<15:8>(v8344)
  t574 = extract<63:56>(v8409)
  t575 = extract<55:48>(v8409)
  t576 = extract<47:40>(v8409)
  t577 = extract<39:32>(v8409)
  t578 = extract<31:24>(v8409)
  t579 = extract<23:16>(v8409)
  t580 = extract<15:8>(v8409)
  t581 = extract<63:56>(v8491)
  t582 = extract<55:48>(v8491)
  t583 = extract<47:40>(v8491)
  t584 = extract<39:32>(v8491)
  t585 = extract<31:24>(v8491)
  t586 = extract<23:16>(v8491)
  t587 = extract<15:8>(v8491)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d12b08: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14127f724: mov rbp, rsp
    rbp = v2770;

    // 0x14127f737: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14127f73f: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14127f7dd: add r10, rax
    r10 = v2869;

    // 0x14127f807: mov rdi, rsi
    rdi = v3007;

    // 0x14127f818: mov rsi, rdx
    rsi = v2805;

    // 0x14127f840: sub rdx, rax
    rdx = v3069;

    // 0x14127f853: add r10, rax
    r10 = v3095;

    // 0x14127f85a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14127f862: mov rsi, rdi
    rsi = v3115;

    // 0x14127f873: mov rax, rsi
    rax = v3119;

    // 0x14127f879: mov r14, rax
    r14 = v3130;

    // 0x14127f87c: add r10, rcx
    r10 = v3103;

    // 0x14127f8b2: mov rcx, rax
    rcx = v3196;

    // 0x14127f8b5: mov rdi, rdx
    rdi = v3197;

    // 0x14127f8bb: add rcx, r14
    rcx = v3135;

    // 0x14127f8e7: mov rdx, rcx
    rdx = v3213;

    // 0x14127f8f8: mov r12, rcx
    r12 = v3213;

    // 0x14127f92e: mov rax, rcx
    rax = v3213;

    // 0x14127f97e: mov rdx, rcx
    rdx = v3564;

    // 0x14127f988: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x14127f98c: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14127f996: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14127f9a1: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14127f9ac: mov r13, qword ptr [rax + 0x50]
    r13 = v2054;

    // 0x14127f9b0: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14127f9be: mov rsi, qword ptr [rax + 0xc0]
    rsi = v2390;

    // 0x14127f9cc: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14127f9d7: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14127f9e5: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14127f9f0: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14127f9fe: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x14127fa02: mov rcx, qword ptr [r9 + rax]
    rcx = t1;

    // 0x14127fa06: mov rax, rdx
    rax = v3571;

    // 0x14127fa09: sub rax, rcx
    rax = t2;

    // 0x14127fa11: add rax, rcx
    rax = v3707;

    // 0x14127fa2e: mov rcx, rsi
    rcx = v3640;

    // 0x14127fa31: sub rcx, rax
    rcx = t3;

    // 0x14127fa34: add rdx, rcx
    rdx = t4;

    // 0x14127fa49: sub rcx, rax
    rcx = t5;

    // 0x14127fa4c: sub rcx, rdx
    rcx = v3781;

    // 0x14127fa59: add rsi, rcx
    rsi = t6;

    // 0x14127fa5c: add rdx, rax
    rdx = v3723;

    // 0x14127fa64: add rdx, rsi
    rdx = v3807;

    // 0x14127fb14: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2805;

    // 0x14127fb3c: mov r10, r9
    r10 = v4028;

    // 0x14127fb49: mov r8, r13
    r8 = v3625;

    // 0x14127fb4c: xor r8, r9
    r8 = t7;

    // 0x14127fb4f: imul r8, r9
    r8 = t8;

    // 0x14127fb53: mov rcx, r8
    rcx = v4049;

    // 0x14127fb56: shr rcx, 0x3c
    rcx = t9;

    // 0x14127fb5a: mov rdi, r8
    rdi = v4049;

    // 0x14127fb5d: shr rdi, 0x20
    rdi = t10;

    // 0x14127fb61: shr rdi, cl
    rdi = t11;

    // 0x14127fb64: xor rdi, r8
    rdi = t12;

    // 0x14127fb71: mov rbx, r13
    rbx = v3625;

    // 0x14127fb74: xor rbx, r8
    rbx = t13;

    // 0x14127fb77: imul rbx, r8
    rbx = t14;

    // 0x14127fb7b: mov rcx, rbx
    rcx = v4096;

    // 0x14127fb7e: shr rcx, 0x3c
    rcx = t15;

    // 0x14127fb82: mov r14, rbx
    r14 = v4096;

    // 0x14127fb85: shr r14, 0x20
    r14 = t16;

    // 0x14127fb89: shr r14, cl
    r14 = t17;

    // 0x14127fb8c: imul rdi, r9
    rdi = t18;

    // 0x14127fb90: xor r14, rbx
    r14 = t19;

    // 0x14127fb93: imul r14, r8
    r14 = t20;

    // 0x14127fba5: mov r9, r13
    r9 = v3625;

    // 0x14127fba8: xor r9, r8
    r9 = t21;

    // 0x14127fbab: imul r9, r8
    r9 = t22;

    // 0x14127fbaf: mov rcx, r9
    rcx = v4162;

    // 0x14127fbb2: shr rcx, 0x3c
    rcx = t23;

    // 0x14127fbb6: mov rbx, r9
    rbx = v4162;

    // 0x14127fbb9: shr rbx, 0x20
    rbx = t24;

    // 0x14127fbbd: shr rbx, cl
    rbx = t25;

    // 0x14127fbc0: xor rbx, r9
    rbx = t26;

    // 0x14127fbc3: imul rbx, r8
    rbx = t27;

    // 0x14127fbc7: xor rbx, rdi
    rbx = t28;

    // 0x14127fbd4: xor r9, rbx
    r9 = t29;

    // 0x14127fbe1: mov rbx, r13
    rbx = v3625;

    // 0x14127fbe4: xor rbx, r8
    rbx = t30;

    // 0x14127fbe7: imul rbx, r8
    rbx = t31;

    // 0x14127fbeb: mov rcx, rbx
    rcx = v4229;

    // 0x14127fbee: shr rcx, 0x3c
    rcx = t32;

    // 0x14127fbf2: mov r14, rbx
    r14 = v4229;

    // 0x14127fbf5: shr r14, 0x20
    r14 = t33;

    // 0x14127fbf9: shr r14, cl
    r14 = t34;

    // 0x14127fbfc: xor r14, rbx
    r14 = t35;

    // 0x14127fbff: imul r14, r8
    r14 = t36;

    // 0x14127fc03: xor r14, rdi
    r14 = t37;

    // 0x14127fc10: xor rcx, r14
    rcx = t38;

    // 0x14127fc13: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3007;

    // 0x14127fc45: mov rax, qword ptr [rbp - 0x28]
    rax = v4009;

    // 0x14127fc80: add rax, rdx
    rax = v4380;

    // 0x14127fc92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4136;

    // 0x14127fc96: xor rdx, rdi
    rdx = t39;

    // 0x14127fca7: add rax, rdx
    rax = t40;

    // 0x14127fcac: or rcx, r9
    rcx = t41;

    // 0x14127fcaf: sete dl
    rdx = t42;

    // 0x14127fcbc: mov r8, r13
    r8 = v3625;

    // 0x14127fcbf: xor r8, rsi
    r8 = t43;

    // 0x14127fcc2: imul r8, rsi
    r8 = t44;

    // 0x14127fcc6: mov rcx, r8
    rcx = v4492;

    // 0x14127fcc9: shr rcx, 0x3c
    rcx = t45;

    // 0x14127fccd: mov r9, r8
    r9 = v4492;

    // 0x14127fcd0: shr r9, 0x20
    r9 = t46;

    // 0x14127fcd4: shr r9, cl
    r9 = t47;

    // 0x14127fcd7: xor r9, r8
    r9 = t48;

    // 0x14127fcda: imul r9, rsi
    r9 = t49;

    // 0x14127fcde: xor r9, rdi
    r9 = t50;

    // 0x14127fcf3: sete cl
    rcx = t51;

    // 0x14127fcf6: and ecx, edx
    rcx = t52;

    // 0x14127fcf8: mov rbx, rcx
    rbx = v4554;

    // 0x14127fd09: mov rdx, r13
    rdx = v3625;

    // 0x14127fd0c: xor rdx, rdi
    rdx = t53;

    // 0x14127fd0f: imul rdx, rdi
    rdx = t54;

    // 0x14127fd13: mov rcx, rdx
    rcx = v4585;

    // 0x14127fd16: shr rcx, 0x3c
    rcx = t55;

    // 0x14127fd1a: mov rsi, rdx
    rsi = v4585;

    // 0x14127fd1d: shr rsi, 0x20
    rsi = t56;

    // 0x14127fd21: shr rsi, cl
    rsi = t57;

    // 0x14127fd24: xor rsi, rdx
    rsi = t58;

    // 0x14127fd31: mov r9, r13
    r9 = v3625;

    // 0x14127fd34: xor r9, r8
    r9 = t59;

    // 0x14127fd37: imul r9, r8
    r9 = t60;

    // 0x14127fd3b: mov rcx, r9
    rcx = v4632;

    // 0x14127fd3e: shr rcx, 0x3c
    rcx = t61;

    // 0x14127fd42: mov rdx, r9
    rdx = v4632;

    // 0x14127fd45: shr rdx, 0x20
    rdx = t62;

    // 0x14127fd49: shr rdx, cl
    rdx = t63;

    // 0x14127fd4c: imul rsi, rdi
    rsi = t64;

    // 0x14127fd50: xor rdx, r9
    rdx = t65;

    // 0x14127fd53: imul rdx, r8
    rdx = t66;

    // 0x14127fd57: xor rsi, rdx
    rsi = t67;

    // 0x14127fd64: mov r8, r13
    r8 = v3625;

    // 0x14127fd67: xor r8, rdi
    r8 = t68;

    // 0x14127fd6a: imul r8, rdi
    r8 = t69;

    // 0x14127fd6e: mov rcx, r8
    rcx = v4694;

    // 0x14127fd71: shr rcx, 0x3c
    rcx = t70;

    // 0x14127fd75: mov r9, r8
    r9 = v4694;

    // 0x14127fd78: shr r9, 0x20
    r9 = t71;

    // 0x14127fd7c: shr r9, cl
    r9 = t72;

    // 0x14127fd89: xor rcx, rsi
    rcx = t73;

    // 0x14127fd8c: xor r9, r8
    r9 = t74;

    // 0x14127fd8f: imul r9, rdi
    r9 = t75;

    // 0x14127fd93: xor r9, rdx
    r9 = t76;

    // 0x14127fda0: xor rdi, r9
    rdi = t77;

    // 0x14127fda3: or rdi, rcx
    rdi = t78;

    // 0x14127fdb0: mov r8, r13
    r8 = v3625;

    // 0x14127fdb3: xor r8, rsi
    r8 = t79;

    // 0x14127fdb6: imul r8, rsi
    r8 = t80;

    // 0x14127fdba: mov rcx, r8
    rcx = v4777;

    // 0x14127fdbd: shr rcx, 0x3c
    rcx = t81;

    // 0x14127fdc1: mov r9, r8
    r9 = v4777;

    // 0x14127fdc4: shr r9, 0x20
    r9 = t82;

    // 0x14127fdc8: shr r9, cl
    r9 = t83;

    // 0x14127fdcb: xor r9, r8
    r9 = t84;

    // 0x14127fdce: imul r9, rsi
    r9 = t85;

    // 0x14127fdd2: xor r9, rdx
    r9 = t86;

    // 0x14127fddf: xor rcx, r9
    rcx = t87;

    // 0x14127fde2: imul rax, rbx
    rax = t88;

    // 0x14127fdf6: mov r10, qword ptr [rbp - 0x20]
    r10 = v2840;

    // 0x14127fe0e: sub rsi, rax
    rsi = t89;

    // 0x14127fe18: or rcx, rdi
    rcx = t90;

    // 0x14127fe1b: sete r8b
    r8 = t91;

    // 0x14127fe1f: mov rbx, r8
    rbx = v4911;

    // 0x14127fe2c: mov r8, r13
    r8 = v3625;

    // 0x14127fe2f: xor r8, rdi
    r8 = t92;

    // 0x14127fe32: imul r8, rdi
    r8 = t93;

    // 0x14127fe36: mov rcx, r8
    rcx = v4926;

    // 0x14127fe39: shr rcx, 0x3c
    rcx = t94;

    // 0x14127fe3d: mov r9, r8
    r9 = v4926;

    // 0x14127fe40: shr r9, 0x20
    r9 = t95;

    // 0x14127fe44: shr r9, cl
    r9 = t96;

    // 0x14127fe4e: xor r9, r8
    r9 = t97;

    // 0x14127fe51: imul r9, rdi
    r9 = t98;

    // 0x14127fe55: xor r9, rdx
    r9 = t99;

    // 0x14127fe5f: add rsi, rax
    rsi = v4833;

    // 0x14127fe62: mov rax, r9
    rax = v4984;

    // 0x14127fe65: sub rax, rsi
    rax = t100;

    // 0x14127fe72: add rcx, rax
    rcx = t101;

    // 0x14127fe79: add rcx, rsi
    rcx = v5002;

    // 0x14127fe7c: mov r9, rcx
    r9 = v5034;

    // 0x14127fe89: mov rsi, r13
    rsi = v3625;

    // 0x14127fe8c: xor rsi, rdx
    rsi = t102;

    // 0x14127fe8f: imul rsi, rdx
    rsi = t103;

    // 0x14127fe93: mov rcx, rsi
    rcx = v5055;

    // 0x14127fe96: shr rcx, 0x3c
    rcx = t104;

    // 0x14127fe9a: mov rax, rsi
    rax = v5055;

    // 0x14127fe9d: shr rax, 0x20
    rax = t105;

    // 0x14127fea1: shr rax, cl
    rax = t106;

    // 0x14127feae: mov r8, r13
    r8 = v3625;

    // 0x14127feb1: xor r8, rdi
    r8 = t107;

    // 0x14127feb4: imul r8, rdi
    r8 = t108;

    // 0x14127feb8: mov rcx, r8
    rcx = v5095;

    // 0x14127febb: shr rcx, 0x3c
    rcx = t109;

    // 0x14127febf: mov rbx, r8
    rbx = v5095;

    // 0x14127fec2: shr rbx, 0x20
    rbx = t110;

    // 0x14127fec6: shr rbx, cl
    rbx = t111;

    // 0x14127fec9: xor rax, rsi
    rax = t112;

    // 0x14127fecc: imul rax, rdx
    rax = t113;

    // 0x14127fed0: xor rbx, r8
    rbx = t114;

    // 0x14127fed3: imul rbx, rdi
    rbx = t115;

    // 0x14127fed7: xor rbx, rax
    rbx = t116;

    // 0x14127fee4: xor rdx, rbx
    rdx = t117;

    // 0x14127fef1: mov rdi, r13
    rdi = v3625;

    // 0x14127fef4: xor rdi, rsi
    rdi = t118;

    // 0x14127fef7: imul rdi, rsi
    rdi = t119;

    // 0x14127fefb: mov rcx, rdi
    rcx = v5173;

    // 0x14127fefe: shr rcx, 0x3c
    rcx = t120;

    // 0x14127ff02: mov r8, rdi
    r8 = v5173;

    // 0x14127ff05: shr r8, 0x20
    r8 = t121;

    // 0x14127ff09: shr r8, cl
    r8 = t122;

    // 0x14127ff0c: xor r8, rdi
    r8 = t123;

    // 0x14127ff0f: imul r8, rsi
    r8 = t124;

    // 0x14127ff13: xor r8, rax
    r8 = t125;

    // 0x14127ff20: xor rsi, r8
    rsi = t126;

    // 0x14127ff2d: mov r8, r13
    r8 = v3625;

    // 0x14127ff37: xor r8, rdi
    r8 = t127;

    // 0x14127ff3a: imul r8, rdi
    r8 = t128;

    // 0x14127ff3e: mov rcx, r8
    rcx = v5251;

    // 0x14127ff41: shr rcx, 0x3c
    rcx = t129;

    // 0x14127ff45: mov rbx, r8
    rbx = v5251;

    // 0x14127ff48: shr rbx, 0x20
    rbx = t130;

    // 0x14127ff4c: shr rbx, cl
    rbx = t131;

    // 0x14127ff4f: or rsi, rdx
    rsi = t132;

    // 0x14127ff52: xor rbx, r8
    rbx = t133;

    // 0x14127ff55: imul rbx, rdi
    rbx = t134;

    // 0x14127ff59: xor rbx, rax
    rbx = t135;

    // 0x14127ff66: xor rcx, rbx
    rcx = t136;

    // 0x14127ff69: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2938;

    // 0x14127ff7c: mov r11, r9
    r11 = v5042;

    // 0x14127ff7f: sub r10, r9
    r10 = t137;

    // 0x14127ff8d: or rcx, rsi
    rcx = t138;

    // 0x14127ff95: sete cl
    rcx = t139;

    // 0x14127ff9a: mov r8, rcx
    r8 = v5365;

    // 0x14127ffab: xor r13, rdx
    r13 = t140;

    // 0x14127ffae: imul r13, rdx
    r13 = t141;

    // 0x14127ffb2: mov rcx, r13
    rcx = v5394;

    // 0x14127ffb5: shr rcx, 0x3c
    rcx = t142;

    // 0x14127ffb9: mov rbx, r13
    rbx = v5394;

    // 0x14127ffbc: shr rbx, 0x20
    rbx = t143;

    // 0x14127ffc0: shr rbx, cl
    rbx = t144;

    // 0x14127ffc3: xor rbx, r13
    rbx = t145;

    // 0x14127ffc6: imul rbx, rdx
    rbx = t146;

    // 0x14127ffca: xor rbx, rax
    rbx = t147;

    // 0x14127ffcd: mov rax, rbx
    rax = v5434;

    // 0x14127ffd0: sub rax, r9
    rax = t148;

    // 0x14127ffda: sub rax, r10
    rax = v5443;

    // 0x14127ffee: add r9, rax
    r9 = t149;

    // 0x14127fffb: mov rax, r14
    rax = v4293;

    // 0x14127fffe: xor r14, rdi
    r14 = v5491;

    // 0x141280005: mov rcx, r14
    rcx = v5502;

    // 0x14128000c: mov rdx, r14
    rdx = v5502;

    // 0x141280020: mov r12, rax
    r12 = v5493;

    // 0x141280023: xor r12, r15
    r12 = v5531;

    // 0x14128002a: mov rcx, r12
    rcx = v5542;

    // 0x141280031: mov rsi, r12
    rsi = v5542;

    // 0x141280063: mov r14, rax
    r14 = v5493;

    // 0x141280066: mov r12, rax
    r12 = v5493;

    // 0x141280069: xor r14, rdx
    r14 = v5609;

    // 0x141280070: mov rcx, r14
    rcx = v5622;

    // 0x141280077: mov r15, r14
    r15 = v5622;

    // 0x14128009c: mov rax, qword ptr [rbp - 0x18]
    rax = v3007;

    // 0x1412800ab: add r8, r11
    r8 = v5327;

    // 0x1412800b8: sub rdx, r8
    rdx = t150;

    // 0x1412800db: mov r14, r12
    r14 = v5613;

    // 0x1412800e5: xor r14, r11
    r14 = v5746;

    // 0x1412800ec: mov rcx, r14
    rcx = v5768;

    // 0x1412800f3: mov r15, r14
    r15 = v5768;

    // 0x14128011b: mov r15, r11
    r15 = v5832;

    // 0x14128011e: mov r13, qword ptr [rbp - 0x88]
    r13 = v3586;

    // 0x141280125: mov rax, r13
    rax = v5836;

    // 0x141280132: mov r11, qword ptr [rbp - 0x30]
    r11 = v4437;

    // 0x141280136: sub rax, r11
    rax = t151;

    // 0x141280143: add rcx, rax
    rcx = t152;

    // 0x141280146: mov r14, qword ptr [rbp - 0x78]
    r14 = v4955;

    // 0x14128014e: add r11, rcx
    r11 = v5859;

    // 0x141280155: sub rbx, r11
    rbx = t153;

    // 0x141280162: add r11, rbx
    r11 = t154;

    // 0x141280165: sub rax, rcx
    rax = v5861;

    // 0x141280168: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4335;

    // 0x141280187: sub rax, r11
    rax = v5922;

    // 0x14128018a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4420;

    // 0x14128018e: add rax, qword ptr [rcx + rbx]
    rax = v5962;

    // 0x1412801a3: xor r12, r10
    r12 = v5991;

    // 0x1412801aa: mov rcx, r12
    rcx = v6000;

    // 0x1412801b1: mov rax, r12
    rax = v6000;

    // 0x1412801d4: sub rax, qword ptr [rbp - 0xb8]
    rax = t155;

    // 0x1412801db: sub rax, qword ptr [rbp - 0xc0]
    rax = v6078;

    // 0x1412801e2: sub rax, r9
    rax = v6086;

    // 0x1412801e5: sub rax, rdx
    rax = v6094;

    // 0x1412801f2: add rcx, rax
    rcx = t156;

    // 0x1412801f5: add r8, r13
    r8 = t157;

    // 0x1412801f8: add r8, rdx
    r8 = v6120;

    // 0x141280209: add r8, rax
    r8 = t158;

    // 0x14128020c: add r8, rcx
    r8 = v6142;

    // 0x14128022e: mov r13, qword ptr [rbp - 0x90]
    r13 = v3599;

    // 0x141280235: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3653;

    // 0x141280239: sub r13, rsi
    r13 = t159;

    // 0x14128023c: mov rax, qword ptr [rbp - 0x60]
    rax = v4554;

    // 0x141280240: imul rax, r13
    rax = t160;

    // 0x141280244: add rsi, rax
    rsi = t161;

    // 0x141280247: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3640;

    // 0x14128024e: sub rdx, rsi
    rdx = t162;

    // 0x141280251: add rcx, rdx
    rcx = t163;

    // 0x14128025c: add rsi, rcx
    rsi = v6206;

    // 0x14128025f: add rcx, rax
    rcx = v6202;

    // 0x141280262: sub r13, rcx
    r13 = t164;

    // 0x141280269: add r13, rsi
    r13 = v6236;

    // 0x141280271: mov r12, qword ptr [rbp - 0x58]
    r12 = v3679;

    // 0x141280275: mov eax, r12d
    rax = t165;

    // 0x141280278: and eax, esi
    rax = t166;

    // 0x14128027a: add eax, eax
    rax = t167;

    // 0x14128027c: lea edi, [r12 + rsi]
    rdi = t168;

    // 0x141280286: and edi, r10d
    rdi = t169;

    // 0x141280289: neg eax
    rax = t170;

    // 0x14128028b: lea r8d, [r12 + rax]
    r8 = t171;

    // 0x14128028f: add r8d, 0x9c4be
    r8 = t172;

    // 0x141280296: and r8d, r10d
    r8 = t173;

    // 0x141280299: mov rcx, r12
    rcx = v6274;

    // 0x14128029c: shr rcx, 0x15
    rcx = t174;

    // 0x1412802a0: mov rax, r12
    rax = v6274;

    // 0x1412802a3: shr rax, 0x14
    rax = t175;

    // 0x1412802a7: and eax, 0x184e58
    rax = t176;

    // 0x1412802b1: setb r9b
    r9 = t177;

    // 0x1412802bb: seta r11b
    r11 = t178;

    // 0x1412802bf: add ecx, r9d
    rcx = t179;

    // 0x1412802c8: lea edi, [rcx + r14]
    rdi = t180;

    // 0x1412802cc: mov esi, edi
    rsi = t180;

    // 0x1412802ce: sub edi, eax
    rdi = t181;

    // 0x1412802d0: sub edi, r11d
    rdi = t182;

    // 0x1412802d3: mov ebx, edi
    rbx = t182;

    // 0x1412802d5: shl rdi, 0x15
    rdi = t183;

    // 0x1412802d9: or r8, rdi
    r8 = t184;

    // 0x1412802dc: and esi, r10d
    rsi = t185;

    // 0x1412802df: and ebx, r10d
    rbx = t186;

    // 0x1412802e2: mov r15, r12
    r15 = v6274;

    // 0x1412802e5: shr r15, 0x2a
    r15 = t187;

    // 0x1412802e9: shr r12, 0x29
    r12 = t188;

    // 0x1412802ed: and r12d, 0x14e190
    r12 = t189;

    // 0x1412802fd: sete r10b
    r10 = t190;

    // 0x141280301: mov edi, r10d
    rdi = t191;

    // 0x141280304: mov edx, r9d
    rdx = t192;

    // 0x141280307: and edi, r9d
    rdi = t193;

    // 0x141280310: setb r9b
    r9 = t194;

    // 0x141280314: or edi, r9d
    rdi = t195;

    // 0x14128031c: seta r14b
    r14 = t196;

    // 0x141280324: or eax, r11d
    rax = t197;

    // 0x141280327: neg eax
    rax = t198;

    // 0x141280330: sete bl
    rbx = t199;

    // 0x141280333: add edi, r15d
    rdi = t200;

    // 0x141280336: mov esi, ebx
    rsi = t201;

    // 0x141280338: and esi, r11d
    rsi = t202;

    // 0x14128033b: or esi, r14d
    rsi = t203;

    // 0x141280343: add eax, edi
    rax = t204;

    // 0x141280345: mov r15d, eax
    r15 = t204;

    // 0x141280348: sub eax, r12d
    rax = t205;

    // 0x14128034b: sub eax, esi
    rax = t206;

    // 0x14128034d: mov r11d, eax
    r11 = t206;

    // 0x141280350: shl rax, 0x2a
    rax = t207;

    // 0x14128035e: and r8, rcx
    r8 = t208;

    // 0x141280361: or r8, rax
    r8 = t209;

    // 0x141280364: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3679;

    // 0x141280368: mov rax, rcx
    rax = v6684;

    // 0x14128036b: shr rax, 0x3f
    rax = t210;

    // 0x14128036f: xor eax, dword ptr [rbp - 0x40]
    rax = t211;

    // 0x141280372: shr rcx, 0x3e
    rcx = t212;

    // 0x141280376: xor cl, al
    rcx = t213;

    // 0x141280378: and r10b, dl
    r10 = t214;

    // 0x14128037b: or r9b, r10b
    r9 = t215;

    // 0x141280383: and r15d, eax
    r15 = t216;

    // 0x141280386: and r11d, eax
    r11 = t217;

    // 0x14128038f: sete al
    rax = t218;

    // 0x141280392: and al, r9b
    rax = t219;

    // 0x14128039d: setb dl
    rdx = t220;

    // 0x1412803a0: or dl, al
    rdx = t221;

    // 0x1412803a2: xor dl, cl
    rdx = t222;

    // 0x1412803a7: seta al
    rax = t223;

    // 0x1412803aa: and bl, byte ptr [rbp - 0x48]
    rbx = t224;

    // 0x1412803ad: or r14b, bl
    r14 = t225;

    // 0x1412803b0: or esi, r12d
    rsi = t226;

    // 0x1412803b3: neg esi
    rsi = t227;

    // 0x1412803bb: sete cl
    rcx = t228;

    // 0x1412803be: and cl, r14b
    rcx = t229;

    // 0x1412803c1: or cl, al
    rcx = t230;

    // 0x1412803c3: xor cl, dl
    rcx = t231;

    // 0x1412803c5: movzx eax, cl
    rax = t232;

    // 0x1412803c8: shl rax, 0x3f
    rax = t233;

    // 0x1412803cc: btr r8, 0x3f
    r8 = t234;

    // 0x1412803d1: or r8, rax
    r8 = t235;

    // 0x1412803de: imul rdi, qword ptr [rbp - 0x90]
    rdi = t236;

    // 0x1412803f0: imul rax, r8
    rax = t237;

    // 0x1412803f4: sub r8, r13
    r8 = t238;

    // 0x1412803fc: sub rax, r13
    rax = t239;

    // 0x1412803ff: sub rdi, r13
    rdi = t240;

    // 0x141280402: lea rcx, [r8 + r13]
    rcx = v6264;

    // 0x141280406: sub rax, r8
    rax = v6907;

    // 0x141280409: sub rdi, r8
    rdi = v6915;

    // 0x141280411: add rcx, rax
    rcx = v6923;

    // 0x141280414: sub rdi, rax
    rdi = v6933;

    // 0x141280417: mov rax, qword ptr [rbp - 0x10]
    rax = v5713;

    // 0x14128041b: or rax, qword ptr [rbp - 0x18]
    rax = v6031;

    // 0x141280427: add rdi, rcx
    rdi = v6945;

    // 0x14128042a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3115;

    // 0x141280431: mov rcx, rsi
    rcx = v6993;

    // 0x141280442: mov rax, rcx
    rax = v6997;

    // 0x141280448: mov r8, rax
    r8 = v7008;

    // 0x14128046f: mov rsi, rdx
    rsi = v7039;

    // 0x141280475: add rax, r8
    rax = v7013;

    // 0x1412804a5: mov r10, rax
    r10 = v7053;

    // 0x1412804b2: mov r14, rax
    r14 = v7053;

    // 0x1412804e9: mov r8, rax
    r8 = v7053;

    // 0x141280501: mov r9, rax
    r9 = v7053;

    // 0x141280561: mov r11, rax
    r11 = v7053;

    // 0x1412805a6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x1412805aa: mov r8, qword ptr [rbp - 0x28]
    r8 = v6150;

    // 0x1412805b5: mov rdi, rdx
    rdi = v7555;

    // 0x1412805c7: btr rcx, 0x3f
    rcx = v7435;

    // 0x1412805cc: or rcx, rax
    rcx = v7609;

    // 0x1412805dd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3612;

    // 0x1412805e4: sub rcx, rsi
    rcx = t241;

    // 0x1412805e7: mov r10, qword ptr [rbp - 0x80]
    r10 = v5337;

    // 0x1412805ef: sub rax, rsi
    rax = t242;

    // 0x1412805fc: imul rdx, rsi
    rdx = t243;

    // 0x141280600: add rsi, rcx
    rsi = v7624;

    // 0x141280603: sub rax, rcx
    rax = v7640;

    // 0x141280606: sub rdx, rcx
    rdx = v7650;

    // 0x141280609: mov r14, qword ptr [rbp - 0x20]
    r14 = v5365;

    // 0x141280611: add rsi, rax
    rsi = v7654;

    // 0x141280614: sub rdx, rax
    rdx = v7670;

    // 0x141280617: mov r9, qword ptr [rbp - 0x10]
    r9 = v6963;

    // 0x14128061f: add rdx, rsi
    rdx = v7684;

    // 0x141280626: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4380;

    // 0x141280634: mov r8b, byte ptr [rbp - 1]
    r8 = t244;

    // 0x141280641: or rcx, r14
    rcx = v7748;

    // 0x141280644: imul rcx, rdx
    rcx = v7727;

    // 0x141280659: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4401;

    // 0x14128066a: add rcx, rdx
    rcx = v7790;

    // 0x141280671: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3625;

    // 0x141280678: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5934;

    // 0x14128067f: sub rdx, rcx
    rdx = t245;

    // 0x141280686: add rdx, rcx
    rdx = v7817;

    // 0x14128068d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3627;

    // 0x141280694: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4316;

    // 0x14128069b: sub rdx, rcx
    rdx = t246;

    // 0x1412806a2: add rdx, rcx
    rdx = v7852;

    // 0x1412806b6: imul rdx, qword ptr [rbp - 0x60]
    rdx = t247;

    // 0x1412806c5: add rcx, rdx
    rcx = t248;

    // 0x1412806d0: or r8b, byte ptr [rbp - 3]
    r8 = t249;

    // 0x1412806d4: mov r13, qword ptr [rbp - 0x138]
    r13 = v3692;

    // 0x1412806db: sub rax, r13
    rax = t250;

    // 0x1412806e6: sub rdx, rcx
    rdx = v7889;

    // 0x1412806f3: add rsi, rdx
    rsi = t251;

    // 0x1412806f6: mov r9, qword ptr [rbp - 0x78]
    r9 = v4955;

    // 0x1412806fe: sub rdx, rsi
    rdx = v7939;

    // 0x14128070b: add rdi, rdx
    rdi = t252;

    // 0x141280720: or r8, r9
    r8 = v7996;

    // 0x14128072d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3115;

    // 0x141280746: mov r9, qword ptr [rbp - 0x140]
    r9 = v3564;

    // 0x141280750: imul rbx, r8
    rbx = v8026;

    // 0x141280761: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2805;

    // 0x14128076c: sub r8, r13
    r8 = t253;

    // 0x14128076f: sub r8, rax
    r8 = v8054;

    // 0x14128077c: add r9, r8
    r9 = t254;

    // 0x14128077f: sub r11, rbx
    r11 = v8014;

    // 0x14128078a: sub rdx, rdi
    rdx = v7963;

    // 0x141280797: add r8, rdx
    r8 = t255;

    // 0x14128079a: add r8, 0x11bc1
    r8 = t256;

    // 0x1412807b7: add r15, r12
    r15 = v8048;

    // 0x1412807c8: add r12, qword ptr [rbp - 0x150]
    r12 = v3037;

    // 0x1412807cf: mov rax, qword ptr [rbp - 0x10]
    rax = v6963;

    // 0x1412807d7: add r12, r15
    r12 = v8136;

    // 0x1412807da: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x1412807e5: sub r10, rbx
    r10 = v8020;

    // 0x1412807e8: add rbx, r11
    rbx = v8088;

    // 0x1412807eb: sub r10, r11
    r10 = v8185;

    // 0x1412807f2: add r10, rbx
    r10 = v8193;

    // 0x1412807fc: mov r10, qword ptr [rbp - 0x148]
    r10 = v3666;

    // 0x141280803: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5613;

    // 0x14128080a: sub r11, r10
    r11 = t257;

    // 0x141280811: add r11, r10
    r11 = v8232;

    // 0x14128081b: mov r10, qword ptr [rbp - 0x130]
    r10 = v4299;

    // 0x141280822: mov r11, qword ptr [rbp - 0x58]
    r11 = v3679;

    // 0x141280826: sub r10, r11
    r10 = t258;

    // 0x14128082d: mov rbx, rax
    rbx = v8158;

    // 0x141280830: add r10, r11
    r10 = v8269;

    // 0x14128083a: mov r12, r14
    r12 = v8172;

    // 0x141280847: imul r10, r13
    r10 = t259;

    // 0x14128084b: mov rax, qword ptr [rbp - 0x38]
    rax = v7924;

    // 0x14128084f: lea r11, [rax + r13]
    r11 = v7914;

    // 0x141280853: sub r10, rax
    r10 = v8308;

    // 0x141280856: add r11, r9
    r11 = v8314;

    // 0x141280859: sub r10, r9
    r10 = v8316;

    // 0x141280860: add r10, r11
    r10 = v8324;

    // 0x141280874: add rax, qword ptr [rbp - 0xe0]
    rax = t260;

    // 0x14128087b: mov r11, qword ptr [rbp - 0x88]
    r11 = v3586;

    // 0x141280882: mov r9, qword ptr [rbp - 0x30]
    r9 = v5885;

    // 0x141280886: add r9, r11
    r9 = t261;

    // 0x141280889: add r9, qword ptr [rbp - 0xe8]
    r9 = v8377;

    // 0x141280890: mov r10, r9
    r10 = v8385;

    // 0x14128089d: add r9, r10
    r9 = t262;

    // 0x1412808a4: add r9, rax
    r9 = v8397;

    // 0x1412808c9: mov rax, qword ptr [rbp - 0x118]
    rax = v4984;

    // 0x1412808d0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5840;

    // 0x1412808d7: sub r10, rax
    r10 = t263;

    // 0x1412808da: add r9, r10
    r9 = t264;

    // 0x1412808dd: add rax, r11
    rax = t265;

    // 0x1412808e0: mov r10, rax
    r10 = v8467;

    // 0x1412808ed: add rax, r10
    rax = t266;

    // 0x1412808f4: add rax, r9
    rax = v8479;

    // 0x141280911: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3640;

    // 0x141280928: add r9, rax
    r9 = v8536;

    // 0x14128093c: imul rax, qword ptr [rbp - 0x60]
    rax = t267;

    // 0x141280941: sub rdx, r8
    rdx = v8096;

    // 0x14128094e: add r9, rdx
    r9 = t268;

    // 0x141280955: add rax, r10
    rax = t269;

    // 0x141280958: add rax, rcx
    rax = v8591;

    // 0x14128095b: add rax, rsi
    rax = v8599;

    // 0x14128095e: add rax, rdi
    rax = v8607;

    // 0x141280961: add rax, r8
    rax = v8615;

    // 0x141280964: add rax, r9
    rax = v8623;

    // 0x141280971: add rcx, rax
    rcx = t270;

    // 0x141280974: add rcx, qword ptr [rbp - 0x28]
    rcx = t271;

    // 0x14128097f: pop rbp
    rbp = v2057;

    // 0x1403e3e68: mov rsp, r12
    rsp = v8304;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6985;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7706;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7798;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7833;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7868;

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
    rax = v8213;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8248;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8285;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8344;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e3e78: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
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
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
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
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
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

    // 0x140404147: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d12b19: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d12b2a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14127f723: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14127f733: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x14127f751: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd820f6a6d0244069;

    // 0x14127f754: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14127f764: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd820f6a6d024406a;

    // 0x14127f776: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x14127f7b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9558bd06a772ded1;

    // 0x14127f7b5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14127f7c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9558bd06a772ded2;

    // 0x14127f7cc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2938;

    // 0x14127f800: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5ce56667a36140f0;

    // 0x14127f80a: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3007;

    // 0x14127f81b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x14127f826: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x7f;
    *(uint8_t*)0x7fff001fece6 = 0x69;
    *(uint8_t*)0x7fff001fece5 = 0xf8;
    *(uint8_t*)0x7fff001fece4 = 0x97;
    *(uint8_t*)0x7fff001fece3 = 0x68;
    *(uint8_t*)0x7fff001fece2 = 0xe7;
    *(uint8_t*)0x7fff001fece1 = 0xa0;
    *(uint64_t*)0x7fff001fece0 = v3037;

    // 0x14127f891: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3115;

    // 0x14127f8f4: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14127f909: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127f90f: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x14127f947: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14127f95d: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x234258;

    // 0x14127f981: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x51;
    *(uint8_t*)0x7fff001fecf6 = 0x5a;
    *(uint8_t*)0x7fff001fecf5 = 0x8;
    *(uint8_t*)0x7fff001fecf4 = 0xd0;
    *(uint8_t*)0x7fff001fecf3 = 0x96;
    *(uint8_t*)0x7fff001fecf2 = 0x27;
    *(uint8_t*)0x7fff001fecf1 = 0xa3;
    *(uint64_t*)0x7fff001fecf0 = v3564;

    // 0x14127f98f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xce;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x52;
    *(uint8_t*)0x7fff001fedac = 0xa7;
    *(uint8_t*)0x7fff001fedab = 0x89;
    *(uint8_t*)0x7fff001fedaa = 0x6b;
    *(uint8_t*)0x7fff001feda9 = 0x5a;
    *(uint64_t*)0x7fff001feda8 = v3586;

    // 0x14127f99a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t356;
    *(uint8_t*)0x7fff001feda6 = t357;
    *(uint8_t*)0x7fff001feda5 = t358;
    *(uint8_t*)0x7fff001feda4 = t359;
    *(uint8_t*)0x7fff001feda3 = t360;
    *(uint8_t*)0x7fff001feda2 = t361;
    *(uint8_t*)0x7fff001feda1 = t362;
    *(uint64_t*)0x7fff001feda0 = v3599;

    // 0x14127f9a5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t363;
    *(uint8_t*)0x7fff001fed16 = t364;
    *(uint8_t*)0x7fff001fed15 = t365;
    *(uint8_t*)0x7fff001fed14 = t366;
    *(uint8_t*)0x7fff001fed13 = t367;
    *(uint8_t*)0x7fff001fed12 = t368;
    *(uint8_t*)0x7fff001fed11 = t369;
    *(uint64_t*)0x7fff001fed10 = v3612;

    // 0x14127f9b7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t370;
    *(uint8_t*)0x7fff001fed0e = t371;
    *(uint8_t*)0x7fff001fed0d = t372;
    *(uint8_t*)0x7fff001fed0c = t373;
    *(uint8_t*)0x7fff001fed0b = t374;
    *(uint8_t*)0x7fff001fed0a = t375;
    *(uint8_t*)0x7fff001fed09 = t376;
    *(uint64_t*)0x7fff001fed08 = v3627;

    // 0x14127f9c5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3640;

    // 0x14127f9d3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t377;
    *(uint8_t*)0x7fff001fedee = t378;
    *(uint8_t*)0x7fff001feded = t379;
    *(uint8_t*)0x7fff001fedec = t380;
    *(uint8_t*)0x7fff001fedeb = t381;
    *(uint8_t*)0x7fff001fedea = t382;
    *(uint8_t*)0x7fff001fede9 = t383;
    *(uint64_t*)0x7fff001fede8 = v3653;

    // 0x14127f9de: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t384;
    *(uint8_t*)0x7fff001fecee = t385;
    *(uint8_t*)0x7fff001feced = t386;
    *(uint8_t*)0x7fff001fecec = t387;
    *(uint8_t*)0x7fff001feceb = t388;
    *(uint8_t*)0x7fff001fecea = t389;
    *(uint8_t*)0x7fff001fece9 = t390;
    *(uint64_t*)0x7fff001fece8 = v3666;

    // 0x14127f9ec: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t391;
    *(uint8_t*)0x7fff001fedde = t392;
    *(uint8_t*)0x7fff001feddd = t393;
    *(uint8_t*)0x7fff001feddc = t394;
    *(uint8_t*)0x7fff001feddb = t395;
    *(uint8_t*)0x7fff001fedda = t396;
    *(uint8_t*)0x7fff001fedd9 = t397;
    *(uint64_t*)0x7fff001fedd8 = v3679;

    // 0x14127f9f7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t398;
    *(uint8_t*)0x7fff001fecfe = t399;
    *(uint8_t*)0x7fff001fecfd = t400;
    *(uint8_t*)0x7fff001fecfc = t401;
    *(uint8_t*)0x7fff001fecfb = t402;
    *(uint8_t*)0x7fff001fecfa = t403;
    *(uint8_t*)0x7fff001fecf9 = t404;
    *(uint64_t*)0x7fff001fecf8 = v3692;

    // 0x14127fa71: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v3819;

    // 0x14127fb35: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4009;

    // 0x14127fb97: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t405;
    *(uint8_t*)0x7fff001fee06 = t406;
    *(uint8_t*)0x7fff001fee05 = t407;
    *(uint8_t*)0x7fff001fee04 = t408;
    *(uint8_t*)0x7fff001fee03 = t409;
    *(uint8_t*)0x7fff001fee02 = t410;
    *(uint8_t*)0x7fff001fee01 = t411;
    *(uint64_t*)0x7fff001fee00 = v4136;

    // 0x14127fc2b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4299;

    // 0x14127fc3a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4316;

    // 0x14127fc4d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4335;

    // 0x14127fc61: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xd3;
    *(uint8_t*)0x7fff001fed2e = 0x21;
    *(uint8_t*)0x7fff001fed2d = 0x2c;
    *(uint8_t*)0x7fff001fed2c = 0x92;
    *(uint8_t*)0x7fff001fed2b = 0xc;
    *(uint8_t*)0x7fff001fed2a = 0x6b;
    *(uint8_t*)0x7fff001fed29 = 0xe3;
    *(uint64_t*)0x7fff001fed28 = v4359;

    // 0x14127fc75: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x88;
    *(uint8_t*)0x7fff001fed3e = 0xa3;
    *(uint8_t*)0x7fff001fed3d = 0xda;
    *(uint8_t*)0x7fff001fed3c = 0x66;
    *(uint8_t*)0x7fff001fed3b = 0xbe;
    *(uint8_t*)0x7fff001fed3a = 0xb3;
    *(uint8_t*)0x7fff001fed39 = 0x52;
    *(uint64_t*)0x7fff001fed38 = v4380;

    // 0x14127fc83: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x88;
    *(uint8_t*)0x7fff001fed36 = 0xa3;
    *(uint8_t*)0x7fff001fed35 = 0xda;
    *(uint8_t*)0x7fff001fed34 = 0x66;
    *(uint8_t*)0x7fff001fed33 = 0xbe;
    *(uint8_t*)0x7fff001fed32 = 0xb3;
    *(uint8_t*)0x7fff001fed31 = 0x52;
    *(uint64_t*)0x7fff001fed30 = v4401;

    // 0x14127fc8e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4420;

    // 0x14127fc99: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t412;
    *(uint8_t*)0x7fff001fee06 = t413;
    *(uint8_t*)0x7fff001fee05 = t414;
    *(uint8_t*)0x7fff001fee04 = t415;
    *(uint8_t*)0x7fff001fee03 = t416;
    *(uint8_t*)0x7fff001fee02 = t417;
    *(uint8_t*)0x7fff001fee01 = t418;
    *(uint64_t*)0x7fff001fee00 = v4437;

    // 0x14127fceb: cmp r9, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x14127fcf6: and ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x14127fcfb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t421;
    *(uint8_t*)0x7fff001fedd6 = t422;
    *(uint8_t*)0x7fff001fedd5 = t423;
    *(uint8_t*)0x7fff001fedd4 = t424;
    *(uint8_t*)0x7fff001fedd3 = t425;
    *(uint8_t*)0x7fff001fedd2 = t426;
    *(uint8_t*)0x7fff001fedd1 = t427;
    *(uint64_t*)0x7fff001fedd0 = v4554;

    // 0x14127fdec: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x78;

    // 0x14127fdf2: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x32;
    *(uint8_t*)0x7fff001fedf6 = 0x48;
    *(uint8_t*)0x7fff001fedf5 = 0xa2;
    *(uint8_t*)0x7fff001fedf4 = 0x44;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xcc;
    *(uint8_t*)0x7fff001fedf1 = 0x33;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x14127fdfd: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4865;

    // 0x14127fe4a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4955;

    // 0x14127fe58: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t428;
    *(uint8_t*)0x7fff001fed1e = t429;
    *(uint8_t*)0x7fff001fed1d = t430;
    *(uint8_t*)0x7fff001fed1c = t431;
    *(uint8_t*)0x7fff001fed1b = t432;
    *(uint8_t*)0x7fff001fed1a = t433;
    *(uint8_t*)0x7fff001fed19 = t434;
    *(uint64_t*)0x7fff001fed18 = v4984;

    // 0x14127ff30: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t435;
    *(uint8_t*)0x7fff001fed66 = t436;
    *(uint8_t*)0x7fff001fed65 = t437;
    *(uint8_t*)0x7fff001fed64 = t438;
    *(uint8_t*)0x7fff001fed63 = t439;
    *(uint8_t*)0x7fff001fed62 = t440;
    *(uint8_t*)0x7fff001fed61 = t441;
    *(uint64_t*)0x7fff001fed60 = v3625;

    // 0x14127ff85: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5337;

    // 0x14127ff9d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5365;

    // 0x14127ffd3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t442;
    *(uint8_t*)0x7fff001fed7e = t443;
    *(uint8_t*)0x7fff001fed7d = t444;
    *(uint8_t*)0x7fff001fed7c = t445;
    *(uint8_t*)0x7fff001fed7b = t446;
    *(uint8_t*)0x7fff001fed7a = t447;
    *(uint8_t*)0x7fff001fed79 = t448;
    *(uint64_t*)0x7fff001fed78 = v5042;

    // 0x14127ffdd: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5350;

    // 0x1412800bf: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5713;

    // 0x1412800de: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5613;

    // 0x141280114: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3e4c3d846ed4600b;

    // 0x14128012b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x31;
    *(uint8_t*)0x7fff001fed46 = 0xb4;
    *(uint8_t*)0x7fff001fed45 = 0xad;
    *(uint8_t*)0x7fff001fed44 = 0x58;
    *(uint8_t*)0x7fff001fed43 = 0x76;
    *(uint8_t*)0x7fff001fed42 = 0x94;
    *(uint8_t*)0x7fff001fed41 = 0xa5;
    *(uint64_t*)0x7fff001fed40 = v5840;

    // 0x141280151: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t449;
    *(uint8_t*)0x7fff001fee06 = t450;
    *(uint8_t*)0x7fff001fee05 = t451;
    *(uint8_t*)0x7fff001fee04 = t452;
    *(uint8_t*)0x7fff001fee03 = t453;
    *(uint8_t*)0x7fff001fee02 = t454;
    *(uint8_t*)0x7fff001fee01 = t455;
    *(uint64_t*)0x7fff001fee00 = v5885;

    // 0x141280174: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5934;

    // 0x141280180: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5947;

    // 0x141280192: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t456;
    *(uint8_t*)0x7fff001fed56 = t457;
    *(uint8_t*)0x7fff001fed55 = t458;
    *(uint8_t*)0x7fff001fed54 = t459;
    *(uint8_t*)0x7fff001fed53 = t460;
    *(uint8_t*)0x7fff001fed52 = t461;
    *(uint8_t*)0x7fff001fed51 = t462;
    *(uint64_t*)0x7fff001fed50 = v5972;

    // 0x1412801c2: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6031;

    // 0x1412801d0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xea;
    *(uint8_t*)0x7fff001fede6 = 0xc5;
    *(uint8_t*)0x7fff001fede5 = 0x87;
    *(uint8_t*)0x7fff001fede4 = 0xb5;
    *(uint8_t*)0x7fff001fede3 = 0x18;
    *(uint8_t*)0x7fff001fede2 = 0x11;
    *(uint8_t*)0x7fff001fede1 = 0xa6;
    *(uint64_t*)0x7fff001fede0 = v6060;

    // 0x14128020f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t463;
    *(uint8_t*)0x7fff001fee0e = t464;
    *(uint8_t*)0x7fff001fee0d = t465;
    *(uint8_t*)0x7fff001fee0c = t466;
    *(uint8_t*)0x7fff001fee0b = t467;
    *(uint8_t*)0x7fff001fee0a = t468;
    *(uint8_t*)0x7fff001fee09 = t469;
    *(uint64_t*)0x7fff001fee08 = v6150;

    // 0x141280275: mov eax, r12d
    *(bytes<0>*)<sym> = t470;

    // 0x141280278: and eax, esi
    *(bytes<0>*)<sym> = t471;

    // 0x14128027a: add eax, eax
    *(bytes<0>*)<sym> = t472;

    // 0x14128027c: lea edi, [r12 + rsi]
    *(bytes<0>*)<sym> = t473;

    // 0x141280286: and edi, r10d
    *(bytes<0>*)<sym> = t474;

    // 0x141280289: neg eax
    *(bytes<0>*)<sym> = t475;

    // 0x14128028b: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t476;

    // 0x14128028f: add r8d, 0x9c4be
    *(bytes<0>*)<sym> = t477;

    // 0x141280296: and r8d, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x1412802a7: and eax, 0x184e58
    *(bytes<0>*)<sym> = t479;

    // 0x1412802af: cmp edi, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1412802b8: cmp r8d, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1412802bf: add ecx, r9d
    *(bytes<0>*)<sym> = t482;

    // 0x1412802c8: lea edi, [rcx + r14]
    *(bytes<0>*)<sym> = t483;

    // 0x1412802ce: sub edi, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1412802d0: sub edi, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x1412802dc: and esi, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x1412802df: and ebx, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x1412802ed: and r12d, 0x14e190
    *(bytes<0>*)<sym> = t488;

    // 0x1412802f7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t489;

    // 0x141280301: mov edi, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x141280304: mov edx, r9d
    *(bytes<0>*)<sym> = t491;

    // 0x141280307: and edi, r9d
    *(bytes<0>*)<sym> = t492;

    // 0x14128030d: cmp esi, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x141280314: or edi, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x14128031a: cmp ebx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x141280320: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t496;

    // 0x141280324: or eax, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x141280327: neg eax
    *(bytes<0>*)<sym> = t498;

    // 0x14128032b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t499;

    // 0x141280333: add edi, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x141280336: mov esi, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x141280338: and esi, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x14128033b: or esi, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x141280343: add eax, edi
    *(bytes<0>*)<sym> = t504;

    // 0x141280348: sub eax, r12d
    *(bytes<0>*)<sym> = t505;

    // 0x14128034b: sub eax, esi
    *(bytes<0>*)<sym> = t506;

    // 0x14128036f: xor eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t507;

    // 0x141280383: and r15d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x141280386: and r11d, eax
    *(bytes<0>*)<sym> = t509;

    // 0x141280389: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t510;

    // 0x14128039a: cmp r15d, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1412803a4: cmp r11d, r15d
    *(bytes<0>*)<sym> = t512;

    // 0x1412803b0: or esi, r12d
    *(bytes<0>*)<sym> = t513;

    // 0x1412803b3: neg esi
    *(bytes<0>*)<sym> = t514;

    // 0x1412803b5: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t515;

    // 0x1412803c5: movzx eax, cl
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x14128041f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6963;

    // 0x1412804c2: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412804c8: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfe44c;

    // 0x14128051a: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128052d: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141280537: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x5af97;

    // 0x141280581: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xffe3a7af;

    // 0x141280596: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412805a3: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412805ae: mov qword ptr [rdx], r8
    *(uint8_t*)0x7fff001fee47 = t518;
    *(uint8_t*)0x7fff001fee46 = t519;
    *(uint8_t*)0x7fff001fee45 = t520;
    *(uint8_t*)0x7fff001fee44 = t521;
    *(uint8_t*)0x7fff001fee43 = t522;
    *(uint8_t*)0x7fff001fee42 = t523;
    *(uint8_t*)0x7fff001fee41 = t524;
    *(uint64_t*)0x7fff001fee40 = v7557;

    // 0x1412805b1: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v6985;

    // 0x141280622: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v7706;

    // 0x14128066d: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7798;

    // 0x141280689: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t539;
    *(uint8_t*)0x7fff001fee96 = t540;
    *(uint8_t*)0x7fff001fee95 = t541;
    *(uint8_t*)0x7fff001fee94 = t542;
    *(uint8_t*)0x7fff001fee93 = t543;
    *(uint8_t*)0x7fff001fee92 = t544;
    *(uint8_t*)0x7fff001fee91 = t545;
    *(uint64_t*)0x7fff001fee90 = v7833;

    // 0x1412806a5: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t546;
    *(uint8_t*)0x7fff001feece = t547;
    *(uint8_t*)0x7fff001feecd = t548;
    *(uint8_t*)0x7fff001feecc = t549;
    *(uint8_t*)0x7fff001feecb = t550;
    *(uint8_t*)0x7fff001feeca = t551;
    *(uint8_t*)0x7fff001feec9 = t552;
    *(uint64_t*)0x7fff001feec8 = v7868;

    // 0x1412806e2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7924;

    // 0x1412807de: mov qword ptr [r14 + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8164;

    // 0x1412807f5: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8213;

    // 0x141280814: mov qword ptr [r14 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t553;
    *(uint8_t*)0x7fff001fef96 = t554;
    *(uint8_t*)0x7fff001fef95 = t555;
    *(uint8_t*)0x7fff001fef94 = t556;
    *(uint8_t*)0x7fff001fef93 = t557;
    *(uint8_t*)0x7fff001fef92 = t558;
    *(uint8_t*)0x7fff001fef91 = t559;
    *(uint64_t*)0x7fff001fef90 = v8248;

    // 0x141280833: mov qword ptr [r14 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t560;
    *(uint8_t*)0x7fff001fef9e = t561;
    *(uint8_t*)0x7fff001fef9d = t562;
    *(uint8_t*)0x7fff001fef9c = t563;
    *(uint8_t*)0x7fff001fef9b = t564;
    *(uint8_t*)0x7fff001fef9a = t565;
    *(uint8_t*)0x7fff001fef99 = t566;
    *(uint64_t*)0x7fff001fef98 = v8285;

    // 0x141280863: mov qword ptr [r14 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t567;
    *(uint8_t*)0x7fff001fefb6 = t568;
    *(uint8_t*)0x7fff001fefb5 = t569;
    *(uint8_t*)0x7fff001fefb4 = t570;
    *(uint8_t*)0x7fff001fefb3 = t571;
    *(uint8_t*)0x7fff001fefb2 = t572;
    *(uint8_t*)0x7fff001fefb1 = t573;
    *(uint64_t*)0x7fff001fefb0 = v8344;

    // 0x1412808a7: mov qword ptr [r14 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint8_t*)0x7fff001fefdb = t578;
    *(uint8_t*)0x7fff001fefda = t579;
    *(uint8_t*)0x7fff001fefd9 = t580;
    *(uint64_t*)0x7fff001fefd8 = v8409;

    // 0x1412808f7: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v8491;

    // 0x14128092b: mov qword ptr [r14 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0x67;
    *(uint64_t*)0x7fff001fefe8 = v8544;

    // 0x1403e3e6b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403e3e70;

    // 0x1403e3e78: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403e3e7c;

    // 0x15e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
