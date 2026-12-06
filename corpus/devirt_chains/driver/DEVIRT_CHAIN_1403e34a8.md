# Devirtualized pseudocode — chain driver_1403e34a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e34a8` |
| seed | `0x134aa60bad209c8c` |
| insns_emulated | `3712` |
| expected_insns | `1134` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfcd37b42069d7fa1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1096 |
| raw mem_writes | 6242 |
| stmts after lifting | 2452 |
| constant-only writes before fold | 1220 |
| constant-only writes after fold  | 1220 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 669 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0xfcd37b42069d6c37
   rcx = 0x5ac4c3b9d6d7536
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff048
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xfcd37b42069d7fa3
```

## CSE common sub-expressions

```
    t1 = (v4040 ^ v4038)
    t2 = (v4042 * v4038)
    t3 = (v4053 >> 0x3c)
    t4 = (v4062 >> 0x20)
    t5 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
    t6 = (v4071 ^ v4049)
    t7 = (v4087 ^ v4085)
    t8 = (v4089 * v4085)
    t9 = (v4100 >> 0x3c)
   t10 = (v4109 >> 0x20)
   t11 = (v4111 >> (zext<64>(extract<7:0>(v4102)) & 0x3f))
   t12 = (v4078 * v4038)
   t13 = (v4118 ^ v4096)
   t14 = (v4129 * v4085)
   t15 = (v4153 ^ v4151)
   t16 = (v4155 * v4151)
   t17 = (v4166 >> 0x3c)
   t18 = (v4175 >> 0x20)
   t19 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t20 = (v4184 ^ v4162)
   t21 = (v4191 * v4151)
   t22 = (v4198 ^ v4125)
   t23 = (v4209 ^ v4202)
   t24 = (v4220 ^ v4218)
   t25 = (v4222 * v4218)
   t26 = (v4233 >> 0x3c)
   t27 = (v4242 >> 0x20)
   t28 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t29 = (v4251 ^ v4229)
   t30 = (v4258 * v4218)
   t31 = (v4265 ^ v4125)
   t32 = (v4276 ^ v4269)
   t33 = (v4435 ^ v4125)
   t34 = (v4455 + v4437)
   t35 = (v4278 | v4211)
   t36 = concat(0x0, ((v4477 == 1) ? 0x1 : 0x0))
   t37 = (v4483 ^ v4481)
   t38 = (v4485 * v4481)
   t39 = (v4496 >> 0x3c)
   t40 = (v4505 >> 0x20)
   t41 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t42 = (v4514 ^ v4492)
   t43 = (v4521 * v4481)
   t44 = (v4528 ^ v4125)
   t45 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4553)
   t47 = (v4576 ^ v4574)
   t48 = (v4578 * v4574)
   t49 = (v4589 >> 0x3c)
   t50 = (v4598 >> 0x20)
   t51 = (v4600 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t52 = (v4607 ^ v4585)
   t53 = (v4623 ^ v4621)
   t54 = (v4625 * v4621)
   t55 = (v4636 >> 0x3c)
   t56 = (v4645 >> 0x20)
   t57 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t58 = (v4614 * v4574)
   t59 = (v4654 ^ v4632)
   t60 = (v4665 * v4621)
   t61 = (v4661 ^ v4672)
   t62 = (v4685 ^ v4683)
   t63 = (v4687 * v4683)
   t64 = (v4698 >> 0x3c)
   t65 = (v4707 >> 0x20)
   t66 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t67 = (v4723 ^ v4676)
   t68 = (v4716 ^ v4694)
   t69 = (v4732 * v4683)
   t70 = (v4739 ^ v4672)
   t71 = (v4750 ^ v4743)
   t72 = (v4752 | v4725)
   t73 = (v4768 ^ v4766)
   t74 = (v4770 * v4766)
   t75 = (v4781 >> 0x3c)
   t76 = (v4790 >> 0x20)
   t77 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t78 = (v4799 ^ v4777)
   t79 = (v4806 * v4766)
   t80 = (v4813 ^ v4672)
   t81 = (v4824 ^ v4817)
   t82 = (v4457 * v4561)
   t83 = (v4883 - v4833)
   t84 = (v4826 | v4759)
   t85 = concat(0x0, ((v4909 == 1) ? 0x1 : 0x0))
   t86 = (v4917 ^ v4915)
   t87 = (v4919 * v4915)
   t88 = (v4930 >> 0x3c)
   t89 = (v4939 >> 0x20)
   t90 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
   t91 = zext<?>(v4955)
   t92 = (v4948 ^ v4926)
   t93 = (v4974 * v4915)
   t94 = (v4981 ^ v4672)
   t95 = (v4893 + v4833)
   t96 = (v5011 - v5003)
   t97 = (v5021 + v5013)
   t98 = (v5023 * v4956)
   t99 = (v5031 + v5003)
  t100 = (v5047 ^ v5045)
  t101 = (v5049 * v5045)
  t102 = (v5060 >> 0x3c)
  t103 = (v5069 >> 0x20)
  t104 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
  t105 = (v5087 ^ v5085)
  t106 = (v5089 * v5085)
  t107 = (v5100 >> 0x3c)
  t108 = (v5109 >> 0x20)
  t109 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
  t110 = (v5078 ^ v5056)
  t111 = (v5125 * v5045)
  t112 = (v5118 ^ v5096)
  t113 = (v5136 * v5085)
  t114 = (v5143 ^ v5132)
  t115 = (v5154 ^ v5147)
  t116 = (v5165 ^ v5163)
  t117 = (v5167 * v5163)
  t118 = (v5178 >> 0x3c)
  t119 = (v5187 >> 0x20)
  t120 = (v5189 >> (zext<64>(extract<7:0>(v5180)) & 0x3f))
  t121 = (v5196 ^ v5174)
  t122 = (v5203 * v5163)
  t123 = (v5210 ^ v5132)
  t124 = (v5221 ^ v5214)
  t125 = (v5232 ^ v5230)
  t126 = (v5245 * v5230)
  t127 = (v5256 >> 0x3c)
  t128 = (v5265 >> 0x20)
  t129 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t130 = (v5223 | v5156)
  t131 = (v5274 ^ v5252)
  t132 = (v5288 * v5230)
  t133 = (v5295 ^ v5132)
  t134 = (v5306 ^ v5299)
  t135 = (v5326 - v5043)
  t136 = (v5308 | v5281)
  t137 = concat(0x0, ((v5360 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5366)
  t139 = (v3625 ^ v5387)
  t140 = (v5389 * v5387)
  t141 = (v5400 >> 0x3c)
  t142 = (v5409 >> 0x20)
  t143 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
  t144 = (v5418 ^ v5396)
  t145 = (v5425 * v5387)
  t146 = (v5432 ^ v5132)
  t147 = (v5443 - v5043)
  t148 = (v5445 - v5351)
  t149 = (v5483 + v5464)
  t150 = (v5485 * v5374)
  t151 = (v5351 + v5680)
  t152 = (v5695 + v5328)
  t153 = (v5705 - v5697)
  t154 = (v5842 - v5861)
  t155 = (v5871 + v5863)
  t156 = (v5873 * v5881)
  t157 = (v5861 + v5883)
  t158 = (v5436 - v5887)
  t159 = (v5914 + v5906)
  t160 = (v5863 - v5883)
  t161 = (v5916 * v5367)
  t162 = (v5924 - v5949)
  t163 = (v6062 - v5043)
  t164 = (v6080 - v5351)
  t165 = (v6088 - v5680)
  t166 = (v6112 + v6104)
  t167 = (v5697 + v5838)
  t168 = (v6130 + v6142)
  t169 = (v6190 - v6192)
  t170 = (v6202 * v6194)
  t171 = (v6192 + v6204)
  t172 = (v6216 - v6208)
  t173 = (v6182 + v6218)
  t174 = (v6208 + v6234)
  t175 = (v6234 + v6204)
  t176 = (v6194 - v6246)
  t177 = (v6254 * v5881)
  t178 = (v6262 + v6238)
  t179 = zext<?>(v6278)
  t180 = zext<?>(v6281)
  t181 = zext<?>(v6289)
  t182 = zext<?>(v6298)
  t183 = zext<?>(v6303)
  t184 = zext<?>(v6311)
  t185 = zext<?>(v6320)
  t186 = zext<?>(v6323)
  t187 = zext<?>(v6332)
  t188 = (v6340 >> 0x15)
  t189 = (v6349 >> 0x14)
  t190 = zext<?>(v6358)
  t191 = concat(0x0, ((v6375 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((~(v6392) & ~(v6396)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6400)
  t194 = zext<?>(v6411)
  t195 = zext<?>(v6416)
  t196 = zext<?>(v6425)
  t197 = (v6426 << 0x15)
  t198 = (v6333 | v6436)
  t199 = zext<?>(v6450)
  t200 = zext<?>(v6458)
  t201 = (v6466 >> 0x2a)
  t202 = (v6276 >> 0x29)
  t203 = zext<?>(v6482)
  t204 = concat(0x0, ((v6502 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6506)
  t206 = zext<?>(v6509)
  t207 = zext<?>(v6512)
  t208 = concat(0x0, ((v6529 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6537)
  t210 = concat(0x0, (((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6569)
  t212 = zext<?>(v6577)
  t213 = concat(0x0, ((v6598 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6602)
  t215 = zext<?>(v6611)
  t216 = zext<?>(v6614)
  t217 = zext<?>(v6622)
  t218 = zext<?>(v6632)
  t219 = zext<?>(v6643)
  t220 = zext<?>(v6652)
  t221 = (v6653 << 0x2a)
  t222 = (v6443 & v6670)
  t223 = (v6672 | v6663)
  t224 = (v6688 >> 0x3f)
  t225 = zext<?>(v6697)
  t226 = (v6686 >> 0x3e)
  t227 = concat(extract<63:8>(v6705), (extract<7:0>(v6705) ^ extract<7:0>(v6697)))
  t228 = concat(0x0, (((v6502 == 1) ? 0x1 : 0x0) & ((v6375 == 1) ? 0x1 : 0x0)))
  t229 = concat(0x0, (((v6529 == 1) ? 0x1 : 0x0) | (((v6502 == 1) ? 0x1 : 0x0) & ((v6375 == 1) ? 0x1 : 0x0))))
  t230 = zext<?>(v6735)
  t231 = zext<?>(v6743)
  t232 = concat(0x1fff, ((v6756 == 1) ? 0x1 : 0x0))
  t233 = concat(0x1fff, (((v6756 == 1) ? 0x1 : 0x0) & (((v6529 == 1) ? 0x1 : 0x0) | (((v6502 == 1) ? 0x1 : 0x0) & ((v6375 == 1) ? 0x1 : 0x0)))))
  t234 = concat(0x1a70, ((v6771 == 1) ? 0x1 : 0x0))
  t235 = concat(0x1a70, (((v6771 == 1) ? 0x1 : 0x0) | (((v6756 == 1) ? 0x1 : 0x0) & (((v6529 == 1) ? 0x1 : 0x0) | (((v6502 == 1) ? 0x1 : 0x0) & ((v6375 == 1) ? 0x1 : 0x0))))))
  t236 = concat(0x1a70, ((((v6771 == 1) ? 0x1 : 0x0) | (((v6756 == 1) ? 0x1 : 0x0) & (((v6529 == 1) ? 0x1 : 0x0) | (((v6502 == 1) ? 0x1 : 0x0) & ((v6375 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6705) ^ extract<7:0>(v6697))))
  t237 = concat(0x1fff, (((~(v6795) & ~(v6799)) == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, (((v6598 == 1) ? 0x1 : 0x0) & v6566))
  t239 = concat(0x0, ((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) | (((v6598 == 1) ? 0x1 : 0x0) & v6566)))
  t240 = zext<?>(v6817)
  t241 = zext<?>(v6825)
  t242 = concat(extract<63:8>(v6705), ((v6839 == 1) ? 0x1 : 0x0))
  t243 = concat(extract<63:8>(v6705), (((v6839 == 1) ? 0x1 : 0x0) & ((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) | (((v6598 == 1) ? 0x1 : 0x0) & v6566))))
  t244 = concat(extract<63:8>(v6705), ((((v6839 == 1) ? 0x1 : 0x0) & ((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) | (((v6598 == 1) ? 0x1 : 0x0) & v6566))) | (((~(v6795) & ~(v6799)) == 1) ? 0x1 : 0x0)))
  t245 = concat(extract<63:8>(v6705), (((((v6839 == 1) ? 0x1 : 0x0) & ((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) | (((v6598 == 1) ? 0x1 : 0x0) & v6566))) | (((~(v6795) & ~(v6799)) == 1) ? 0x1 : 0x0)) ^ ((((v6771 == 1) ? 0x1 : 0x0) | (((v6756 == 1) ? 0x1 : 0x0) & (((v6529 == 1) ? 0x1 : 0x0) | (((v6502 == 1) ? 0x1 : 0x0) & ((v6375 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6705) ^ extract<7:0>(v6697)))))
  t246 = zext<?>(v6865)
  t247 = (v6866 << 0x3f)
  t248 = ((extract<0:0>((v6679 >> 0x3f)) == 0) ? v6679 : (v6679 & (v6679 - 0x8000000000000000)))
  t249 = (v6876 | v6868)
  t250 = (v6885 * v3599)
  t251 = (v6891 * v6878)
  t252 = (v6878 - v6266)
  t253 = (v6893 - v6266)
  t254 = (v6887 - v6266)
  t255 = (v6905 + v6266)
  t256 = (v6909 - v6905)
  t257 = (v6917 - v6905)
  t258 = (v6927 * v5367)
  t259 = (v6925 + v6943)
  t260 = (v6935 - v6943)
  t261 = (v7613 - v7626)
  t262 = (v7622 - v7626)
  t263 = (v7650 * v7626)
  t264 = (v7626 + v7638)
  t265 = (v7642 - v7638)
  t266 = (v7652 - v7638)
  t267 = (v7664 * v7680)
  t268 = (v7656 + v7682)
  t269 = (v7672 - v7682)
  t270 = concat(extract<63:8>(v7682), 0x0)
  t271 = concat(extract<63:8>(v7559), 0x9e)
  t272 = concat(extract<63:8>(v7682), 0x9e)
  t273 = (v7757 * v7729)
  t274 = (v7778 - v7764)
  t275 = (v7764 + v7770)
  t276 = -(v7819)
  t277 = -(v7854)
  t278 = (v7889 * v4554)
  t279 = (v7895 + v7891)
  t280 = (v7770 - v7916)
  t281 = (v7891 - v7905)
  t282 = (v7949 + v7941)
  t283 = (v7951 * v7959)
  t284 = (v7941 - v7961)
  t285 = (v7973 + v7965)
  t286 = (v7998 | v7959)
  t287 = (v8028 * v8005)
  t288 = (v8036 + v8026)
  t289 = (v8052 - v7916)
  t290 = (v8056 - v7926)
  t291 = (v8072 + v8064)
  t292 = -(v8040)
  t293 = (v8082 * v7680)
  t294 = (v8074 * v7680)
  t295 = (v7965 - v7983)
  t296 = (v8106 + v8098)
  t297 = (v8108 + 0x11bc1)
  t298 = (v8116 * v7680)
  t299 = (v7680 * v8050)
  t300 = (v8132 * v8128)
  t301 = (v8134 + v8050)
  t302 = (v8146 * v8128)
  t303 = (v8148 + v3037)
  t304 = (v8040 + v8090)
  t305 = (v8187 - v8090)
  t306 = -(v8234)
  t307 = -(v8271)
  t308 = (v8308 * v7916)
  t309 = (v8314 + v7916)
  t310 = (v8310 - v8314)
  t311 = (v8316 + v8094)
  t312 = (v8318 - v8094)
  t313 = (v8365 + v5974)
  t314 = (v8377 + v8375)
  t315 = (v8379 + v5949)
  t316 = (v8397 + v8395)
  t317 = (v8451 - v8449)
  t318 = (v8441 + v8453)
  t319 = (v8449 + v8375)
  t320 = (v8479 + v8477)
  t321 = (v8565 * v4554)
  t322 = (v8098 - v8124)
  t323 = (v8579 + v8571)
  t324 = (v8567 + v8526)
  t325 = (v8593 + v7905)
  t326 = (v8601 + v7961)
  t327 = (v8609 + v7983)
  t328 = (v8617 + v8124)
  t329 = (v8641 + v8633)
  t330 = (v8643 + v6152)
  t331 = (v8827 * v8825)
  t332 = (v8833 >> 0x20)
  t333 = (v8842 >> 0x3c)
  t334 = (v8835 >> (zext<64>(extract<7:0>(v8844)) & 0x3f))
  t335 = (v8851 ^ v8829)
  t336 = (v8858 * v8825)
  t337 = (v8865 ^ v8821)
  t338 = (v8889 * v8869)
  t339 = (v8895 ^ v8821)
  t340 = (v8897 ^ v8891)
  t341 = (v8869 * v8823)
  t342 = (v8915 - v8911)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v3599)
  t428 = extract<55:48>(v3599)
  t429 = extract<47:40>(v3599)
  t430 = extract<39:32>(v3599)
  t431 = extract<31:24>(v3599)
  t432 = extract<23:16>(v3599)
  t433 = extract<15:8>(v3599)
  t434 = extract<63:56>(v3612)
  t435 = extract<55:48>(v3612)
  t436 = extract<47:40>(v3612)
  t437 = extract<39:32>(v3612)
  t438 = extract<31:24>(v3612)
  t439 = extract<23:16>(v3612)
  t440 = extract<15:8>(v3612)
  t441 = extract<63:56>(v3627)
  t442 = extract<55:48>(v3627)
  t443 = extract<47:40>(v3627)
  t444 = extract<39:32>(v3627)
  t445 = extract<31:24>(v3627)
  t446 = extract<23:16>(v3627)
  t447 = extract<15:8>(v3627)
  t448 = extract<63:56>(v3653)
  t449 = extract<55:48>(v3653)
  t450 = extract<47:40>(v3653)
  t451 = extract<39:32>(v3653)
  t452 = extract<31:24>(v3653)
  t453 = extract<23:16>(v3653)
  t454 = extract<15:8>(v3653)
  t455 = extract<63:56>(v3666)
  t456 = extract<55:48>(v3666)
  t457 = extract<47:40>(v3666)
  t458 = extract<39:32>(v3666)
  t459 = extract<31:24>(v3666)
  t460 = extract<23:16>(v3666)
  t461 = extract<15:8>(v3666)
  t462 = extract<63:56>(v3679)
  t463 = extract<55:48>(v3679)
  t464 = extract<47:40>(v3679)
  t465 = extract<39:32>(v3679)
  t466 = extract<31:24>(v3679)
  t467 = extract<23:16>(v3679)
  t468 = extract<15:8>(v3679)
  t469 = extract<63:56>(v3692)
  t470 = extract<55:48>(v3692)
  t471 = extract<47:40>(v3692)
  t472 = extract<39:32>(v3692)
  t473 = extract<31:24>(v3692)
  t474 = extract<23:16>(v3692)
  t475 = extract<15:8>(v3692)
  t476 = extract<63:56>(v4136)
  t477 = extract<55:48>(v4136)
  t478 = extract<47:40>(v4136)
  t479 = extract<39:32>(v4136)
  t480 = extract<31:24>(v4136)
  t481 = extract<23:16>(v4136)
  t482 = extract<15:8>(v4136)
  t483 = extract<63:56>(v4437)
  t484 = extract<55:48>(v4437)
  t485 = extract<47:40>(v4437)
  t486 = extract<39:32>(v4437)
  t487 = extract<31:24>(v4437)
  t488 = extract<23:16>(v4437)
  t489 = extract<15:8>(v4437)
  t490 = (v4532 - v4539)
  t491 = (extract<31:0>(v4551) & extract<31:0>(v4479))
  t492 = extract<63:56>(v4554)
  t493 = extract<55:48>(v4554)
  t494 = extract<47:40>(v4554)
  t495 = extract<39:32>(v4554)
  t496 = extract<31:24>(v4553)
  t497 = extract<23:16>(v4553)
  t498 = extract<15:8>(v4553)
  t499 = (extract<31:0>(v4913) & 0x1)
  t500 = extract<63:56>(v4956)
  t501 = extract<55:48>(v4956)
  t502 = extract<47:40>(v4956)
  t503 = extract<39:32>(v4956)
  t504 = extract<31:24>(v4955)
  t505 = extract<23:16>(v4955)
  t506 = extract<15:8>(v4955)
  t507 = extract<63:56>(v4985)
  t508 = extract<55:48>(v4985)
  t509 = extract<47:40>(v4985)
  t510 = extract<39:32>(v4985)
  t511 = extract<31:24>(v4985)
  t512 = extract<23:16>(v4985)
  t513 = extract<15:8>(v4985)
  t514 = extract<63:56>(v3625)
  t515 = extract<55:48>(v3625)
  t516 = extract<47:40>(v3625)
  t517 = extract<39:32>(v3625)
  t518 = extract<31:24>(v3625)
  t519 = extract<23:16>(v3625)
  t520 = extract<15:8>(v3625)
  t521 = (extract<31:0>(v5364) & 0x1)
  t522 = extract<63:56>(v5367)
  t523 = extract<55:48>(v5367)
  t524 = extract<47:40>(v5367)
  t525 = extract<39:32>(v5367)
  t526 = extract<31:24>(v5366)
  t527 = extract<23:16>(v5366)
  t528 = extract<15:8>(v5366)
  t529 = extract<63:56>(v5043)
  t530 = extract<55:48>(v5043)
  t531 = extract<47:40>(v5043)
  t532 = extract<39:32>(v5043)
  t533 = extract<31:24>(v5043)
  t534 = extract<23:16>(v5043)
  t535 = extract<15:8>(v5043)
  t536 = extract<63:56>(v5351)
  t537 = extract<55:48>(v5351)
  t538 = extract<47:40>(v5351)
  t539 = extract<39:32>(v5351)
  t540 = extract<31:24>(v5351)
  t541 = extract<23:16>(v5351)
  t542 = extract<15:8>(v5351)
  t543 = extract<63:56>(v5887)
  t544 = extract<55:48>(v5887)
  t545 = extract<47:40>(v5887)
  t546 = extract<39:32>(v5887)
  t547 = extract<31:24>(v5887)
  t548 = extract<23:16>(v5887)
  t549 = extract<15:8>(v5887)
  t550 = extract<63:56>(v5949)
  t551 = extract<55:48>(v5949)
  t552 = extract<47:40>(v5949)
  t553 = extract<39:32>(v5949)
  t554 = extract<31:24>(v5949)
  t555 = extract<23:16>(v5949)
  t556 = extract<15:8>(v5949)
  t557 = extract<63:56>(v5974)
  t558 = extract<55:48>(v5974)
  t559 = extract<47:40>(v5974)
  t560 = extract<39:32>(v5974)
  t561 = extract<31:24>(v5974)
  t562 = extract<23:16>(v5974)
  t563 = extract<15:8>(v5974)
  t564 = extract<63:56>(v6152)
  t565 = extract<55:48>(v6152)
  t566 = extract<47:40>(v6152)
  t567 = extract<39:32>(v6152)
  t568 = extract<31:24>(v6152)
  t569 = extract<23:16>(v6152)
  t570 = extract<15:8>(v6152)
  t571 = extract<31:0>(v6276)
  t572 = (v6278 & 0x9c4be)
  t573 = (v6281 + v6281)
  t574 = extract<31:0>((v6276 + v6274))
  t575 = (v6298 & 0x1fffff)
  t576 = -(v6289)
  t577 = extract<31:0>((v6276 + v6312))
  t578 = (v6320 + 0x9c4be)
  t579 = (v6323 & 0x1fffff)
  t580 = (extract<31:0>(v6351) & 0x184e58)
  t581 = (v6303 - 0x9c4be)
  t582 = (v6332 - v6303)
  t583 = (extract<31:0>(v6342) + extract<31:0>(v6381))
  t584 = extract<31:0>((v6401 + v6409))
  t585 = (v6411 - v6358)
  t586 = (v6416 - extract<31:0>(v6398))
  t587 = (v6411 & 0x1fffff)
  t588 = (v6425 & 0x1fffff)
  t589 = (extract<31:0>(v6475) & 0x14e190)
  t590 = (v6400 & 0x1fffff)
  t591 = extract<31:0>(v6504)
  t592 = extract<31:0>(v6381)
  t593 = (v6506 & extract<31:0>(v6381))
  t594 = (v6450 - 0xc272c)
  t595 = (v6512 | extract<31:0>(v6535))
  t596 = (v6458 - v6450)
  t597 = extract<31:0>(v6398)
  t598 = (v6358 | extract<31:0>(v6398))
  t599 = -(v6569)
  t600 = (v6577 & 0x1fffff)
  t601 = (v6537 + extract<31:0>(v6468))
  t602 = extract<31:0>(v6600)
  t603 = (v6611 & extract<31:0>(v6398))
  t604 = (v6614 | extract<31:0>(v6560))
  t605 = (0x1a70c8 + v6602)
  t606 = (v6632 - v6482)
  t607 = (v6643 - v6622)
  t608 = (extract<31:0>(v6690) ^ 0xb898f79f)
  t609 = (v6632 & 0x1fffff)
  t610 = (v6652 & 0x1fffff)
  t611 = (v6602 & 0x1fffff)
  t612 = (v6735 - 0x1a70c8)
  t613 = (v6743 - v6735)
  t614 = (v6622 | v6482)
  t615 = -(v6817)
  t616 = (v6825 & 0x1fffff)
  t617 = (((((v6839 == 1) ? 0x1 : 0x0) & ((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) | (((v6598 == 1) ? 0x1 : 0x0) & v6566))) | (((~(v6795) & ~(v6799)) == 1) ? 0x1 : 0x0)) ^ ((((v6771 == 1) ? 0x1 : 0x0) | (((v6756 == 1) ? 0x1 : 0x0) & (((v6529 == 1) ? 0x1 : 0x0) | (((v6502 == 1) ? 0x1 : 0x0) & ((v6375 == 1) ? 0x1 : 0x0))))) ^ (extract<7:0>(v6705) ^ extract<7:0>(v6697))))
  t618 = zext<?>(v6864)
  t619 = extract<63:56>(v7559)
  t620 = extract<55:48>(v7559)
  t621 = extract<47:40>(v7559)
  t622 = extract<39:32>(v7559)
  t623 = extract<31:24>(v7559)
  t624 = extract<23:16>(v7559)
  t625 = extract<15:8>(v7559)
  t626 = extract<63:56>(v6987)
  t627 = extract<55:48>(v6987)
  t628 = extract<47:40>(v6987)
  t629 = extract<39:32>(v6987)
  t630 = extract<31:24>(v6987)
  t631 = extract<23:16>(v6987)
  t632 = extract<15:8>(v6987)
  t633 = extract<63:56>(v7708)
  t634 = extract<55:48>(v7708)
  t635 = extract<47:40>(v7708)
  t636 = extract<39:32>(v7708)
  t637 = extract<31:24>(v7708)
  t638 = extract<23:16>(v7708)
  t639 = extract<15:8>(v7708)
  t640 = extract<63:56>(v7800)
  t641 = extract<55:48>(v7800)
  t642 = extract<47:40>(v7800)
  t643 = extract<39:32>(v7800)
  t644 = extract<31:24>(v7800)
  t645 = extract<23:16>(v7800)
  t646 = extract<15:8>(v7800)
  t647 = extract<63:56>(v7835)
  t648 = extract<55:48>(v7835)
  t649 = extract<47:40>(v7835)
  t650 = extract<39:32>(v7835)
  t651 = extract<31:24>(v7835)
  t652 = extract<23:16>(v7835)
  t653 = extract<15:8>(v7835)
  t654 = extract<63:56>(v7870)
  t655 = extract<55:48>(v7870)
  t656 = extract<47:40>(v7870)
  t657 = extract<39:32>(v7870)
  t658 = extract<31:24>(v7870)
  t659 = extract<23:16>(v7870)
  t660 = extract<15:8>(v7870)
  t661 = extract<63:56>(v7926)
  t662 = extract<55:48>(v7926)
  t663 = extract<47:40>(v7926)
  t664 = extract<39:32>(v7926)
  t665 = extract<31:24>(v7926)
  t666 = extract<23:16>(v7926)
  t667 = extract<15:8>(v7926)
  t668 = extract<63:56>(v8166)
  t669 = extract<55:48>(v8166)
  t670 = extract<47:40>(v8166)
  t671 = extract<39:32>(v8166)
  t672 = extract<31:24>(v8166)
  t673 = extract<23:16>(v8166)
  t674 = extract<15:8>(v8166)
  t675 = extract<63:56>(v8215)
  t676 = extract<55:48>(v8215)
  t677 = extract<47:40>(v8215)
  t678 = extract<39:32>(v8215)
  t679 = extract<31:24>(v8215)
  t680 = extract<23:16>(v8215)
  t681 = extract<15:8>(v8215)
  t682 = extract<63:56>(v8250)
  t683 = extract<55:48>(v8250)
  t684 = extract<47:40>(v8250)
  t685 = extract<39:32>(v8250)
  t686 = extract<31:24>(v8250)
  t687 = extract<23:16>(v8250)
  t688 = extract<15:8>(v8250)
  t689 = extract<63:56>(v8287)
  t690 = extract<55:48>(v8287)
  t691 = extract<47:40>(v8287)
  t692 = extract<39:32>(v8287)
  t693 = extract<31:24>(v8287)
  t694 = extract<23:16>(v8287)
  t695 = extract<15:8>(v8287)
  t696 = extract<63:56>(v8346)
  t697 = extract<55:48>(v8346)
  t698 = extract<47:40>(v8346)
  t699 = extract<39:32>(v8346)
  t700 = extract<31:24>(v8346)
  t701 = extract<23:16>(v8346)
  t702 = extract<15:8>(v8346)
  t703 = extract<63:56>(v8411)
  t704 = extract<55:48>(v8411)
  t705 = extract<47:40>(v8411)
  t706 = extract<39:32>(v8411)
  t707 = extract<31:24>(v8411)
  t708 = extract<23:16>(v8411)
  t709 = extract<15:8>(v8411)
  t710 = extract<63:56>(v8493)
  t711 = extract<55:48>(v8493)
  t712 = extract<47:40>(v8493)
  t713 = extract<39:32>(v8493)
  t714 = extract<31:24>(v8493)
  t715 = extract<23:16>(v8493)
  t716 = extract<15:8>(v8493)
  t717 = extract<63:56>(v8697)
  t718 = extract<55:48>(v8697)
  t719 = extract<47:40>(v8697)
  t720 = extract<39:32>(v8697)
  t721 = extract<31:24>(v8697)
  t722 = extract<23:16>(v8697)
  t723 = extract<15:8>(v8697)
  t724 = extract<63:56>(v8705)
  t725 = extract<55:48>(v8705)
  t726 = extract<47:40>(v8705)
  t727 = extract<39:32>(v8705)
  t728 = extract<31:24>(v8705)
  t729 = extract<23:16>(v8705)
  t730 = extract<15:8>(v8705)
  t731 = extract<63:56>(v8737)
  t732 = extract<55:48>(v8737)
  t733 = extract<47:40>(v8737)
  t734 = extract<39:32>(v8737)
  t735 = extract<31:24>(v8737)
  t736 = extract<23:16>(v8737)
  t737 = extract<15:8>(v8737)
  t738 = extract<63:56>(v8735)
  t739 = extract<55:48>(v8735)
  t740 = extract<47:40>(v8735)
  t741 = extract<39:32>(v8735)
  t742 = extract<31:24>(v8735)
  t743 = extract<23:16>(v8735)
  t744 = extract<15:8>(v8735)
  t745 = extract<63:56>(v8691)
  t746 = extract<55:48>(v8691)
  t747 = extract<47:40>(v8691)
  t748 = extract<39:32>(v8691)
  t749 = extract<31:24>(v8691)
  t750 = extract<23:16>(v8691)
  t751 = extract<15:8>(v8691)
  t752 = extract<7:0>(v8917)
  t753 = (0x2 * extract<7:0>(v8917))
  t754 = (0x3 * extract<7:0>(v8917))
  t755 = (0x4 * extract<7:0>(v8917))
  t756 = (0x5 * extract<7:0>(v8917))
  t757 = (0x6 * extract<7:0>(v8917))
  t758 = (0x7 * extract<7:0>(v8917))
  t759 = (0x8 * extract<7:0>(v8917))
  t760 = (0x9 * extract<7:0>(v8917))
  t761 = (0xa * extract<7:0>(v8917))
  t762 = (0xb * extract<7:0>(v8917))
  t763 = (0xc * extract<7:0>(v8917))
  t764 = (0xd * extract<7:0>(v8917))
  t765 = (0xe * extract<7:0>(v8917))
  t766 = (0xf * extract<7:0>(v8917))
  t767 = (0x10 * extract<7:0>(v8917))
  t768 = (0x11 * extract<7:0>(v8917))
  t769 = (0x12 * extract<7:0>(v8917))
  t770 = (0x13 * extract<7:0>(v8917))
  t771 = (0x14 * extract<7:0>(v8917))
  t772 = (0x15 * extract<7:0>(v8917))
  t773 = (0x16 * extract<7:0>(v8917))
  t774 = (0x17 * extract<7:0>(v8917))
  t775 = (0x18 * extract<7:0>(v8917))
  t776 = (0x19 * extract<7:0>(v8917))
  t777 = (0x1a * extract<7:0>(v8917))
  t778 = (0x1b * extract<7:0>(v8917))
  t779 = (0x1c * extract<7:0>(v8917))
  t780 = (0x1d * extract<7:0>(v8917))
  t781 = (0x1e * extract<7:0>(v8917))
  t782 = (0x1f * extract<7:0>(v8917))
  t783 = (0x20 * extract<7:0>(v8917))
  t784 = (0x21 * extract<7:0>(v8917))
  t785 = (0x22 * extract<7:0>(v8917))
  t786 = (0x23 * extract<7:0>(v8917))
  t787 = (0x24 * extract<7:0>(v8917))
  t788 = (0x25 * extract<7:0>(v8917))
  t789 = (0x26 * extract<7:0>(v8917))
  t790 = (0x27 * extract<7:0>(v8917))
  t791 = (0x28 * extract<7:0>(v8917))
  t792 = (0x29 * extract<7:0>(v8917))
  t793 = (0x2a * extract<7:0>(v8917))
  t794 = (0x2b * extract<7:0>(v8917))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410e3d06: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14127f724: mov rbp, rsp
    rbp = v2770;

    // 0x14127f737: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14127f73f: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14127f772: imul r9, rsi
    r9 = v2844;

    // 0x14127f7a4: imul r10, rsi
    r10 = v2895;

    // 0x14127f7f0: imul rax, rsi
    rax = v2978;

    // 0x14127f807: mov rdi, rsi
    rdi = v3007;

    // 0x14127f818: mov rsi, rdx
    rsi = v2805;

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

    // 0x14127fa06: mov rax, rdx
    rax = v3571;

    // 0x14127fa09: sub rax, rcx
    rax = v3709;

    // 0x14127fa0c: imul rax, qword ptr [rbp - 0x20]
    rax = v3711;

    // 0x14127fa11: add rax, rcx
    rax = v3719;

    // 0x14127fa2e: mov rcx, rsi
    rcx = v3640;

    // 0x14127fa37: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3760;

    // 0x14127fa64: add rdx, rsi
    rdx = v3807;

    // 0x14127fb14: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2805;

    // 0x14127fb3c: mov r10, r9
    r10 = v4028;

    // 0x14127fb49: mov r8, r13
    r8 = v3625;

    // 0x14127fb4c: xor r8, r9
    r8 = t1;

    // 0x14127fb4f: imul r8, r9
    r8 = t2;

    // 0x14127fb53: mov rcx, r8
    rcx = v4049;

    // 0x14127fb56: shr rcx, 0x3c
    rcx = t3;

    // 0x14127fb5a: mov rdi, r8
    rdi = v4049;

    // 0x14127fb5d: shr rdi, 0x20
    rdi = t4;

    // 0x14127fb61: shr rdi, cl
    rdi = t5;

    // 0x14127fb64: xor rdi, r8
    rdi = t6;

    // 0x14127fb71: mov rbx, r13
    rbx = v3625;

    // 0x14127fb74: xor rbx, r8
    rbx = t7;

    // 0x14127fb77: imul rbx, r8
    rbx = t8;

    // 0x14127fb7b: mov rcx, rbx
    rcx = v4096;

    // 0x14127fb7e: shr rcx, 0x3c
    rcx = t9;

    // 0x14127fb82: mov r14, rbx
    r14 = v4096;

    // 0x14127fb85: shr r14, 0x20
    r14 = t10;

    // 0x14127fb89: shr r14, cl
    r14 = t11;

    // 0x14127fb8c: imul rdi, r9
    rdi = t12;

    // 0x14127fb90: xor r14, rbx
    r14 = t13;

    // 0x14127fb93: imul r14, r8
    r14 = t14;

    // 0x14127fba5: mov r9, r13
    r9 = v3625;

    // 0x14127fba8: xor r9, r8
    r9 = t15;

    // 0x14127fbab: imul r9, r8
    r9 = t16;

    // 0x14127fbaf: mov rcx, r9
    rcx = v4162;

    // 0x14127fbb2: shr rcx, 0x3c
    rcx = t17;

    // 0x14127fbb6: mov rbx, r9
    rbx = v4162;

    // 0x14127fbb9: shr rbx, 0x20
    rbx = t18;

    // 0x14127fbbd: shr rbx, cl
    rbx = t19;

    // 0x14127fbc0: xor rbx, r9
    rbx = t20;

    // 0x14127fbc3: imul rbx, r8
    rbx = t21;

    // 0x14127fbc7: xor rbx, rdi
    rbx = t22;

    // 0x14127fbd4: xor r9, rbx
    r9 = t23;

    // 0x14127fbe1: mov rbx, r13
    rbx = v3625;

    // 0x14127fbe4: xor rbx, r8
    rbx = t24;

    // 0x14127fbe7: imul rbx, r8
    rbx = t25;

    // 0x14127fbeb: mov rcx, rbx
    rcx = v4229;

    // 0x14127fbee: shr rcx, 0x3c
    rcx = t26;

    // 0x14127fbf2: mov r14, rbx
    r14 = v4229;

    // 0x14127fbf5: shr r14, 0x20
    r14 = t27;

    // 0x14127fbf9: shr r14, cl
    r14 = t28;

    // 0x14127fbfc: xor r14, rbx
    r14 = t29;

    // 0x14127fbff: imul r14, r8
    r14 = t30;

    // 0x14127fc03: xor r14, rdi
    r14 = t31;

    // 0x14127fc10: xor rcx, r14
    rcx = t32;

    // 0x14127fc13: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3007;

    // 0x14127fc45: mov rax, qword ptr [rbp - 0x28]
    rax = v4009;

    // 0x14127fc80: add rax, rdx
    rax = v4380;

    // 0x14127fc92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4136;

    // 0x14127fc96: xor rdx, rdi
    rdx = t33;

    // 0x14127fca7: add rax, rdx
    rax = t34;

    // 0x14127fcac: or rcx, r9
    rcx = t35;

    // 0x14127fcaf: sete dl
    rdx = t36;

    // 0x14127fcbc: mov r8, r13
    r8 = v3625;

    // 0x14127fcbf: xor r8, rsi
    r8 = t37;

    // 0x14127fcc2: imul r8, rsi
    r8 = t38;

    // 0x14127fcc6: mov rcx, r8
    rcx = v4492;

    // 0x14127fcc9: shr rcx, 0x3c
    rcx = t39;

    // 0x14127fccd: mov r9, r8
    r9 = v4492;

    // 0x14127fcd0: shr r9, 0x20
    r9 = t40;

    // 0x14127fcd4: shr r9, cl
    r9 = t41;

    // 0x14127fcd7: xor r9, r8
    r9 = t42;

    // 0x14127fcda: imul r9, rsi
    r9 = t43;

    // 0x14127fcde: xor r9, rdi
    r9 = t44;

    // 0x14127fcf3: sete cl
    rcx = t45;

    // 0x14127fcf6: and ecx, edx
    rcx = t46;

    // 0x14127fcf8: mov rbx, rcx
    rbx = v4554;

    // 0x14127fd09: mov rdx, r13
    rdx = v3625;

    // 0x14127fd0c: xor rdx, rdi
    rdx = t47;

    // 0x14127fd0f: imul rdx, rdi
    rdx = t48;

    // 0x14127fd13: mov rcx, rdx
    rcx = v4585;

    // 0x14127fd16: shr rcx, 0x3c
    rcx = t49;

    // 0x14127fd1a: mov rsi, rdx
    rsi = v4585;

    // 0x14127fd1d: shr rsi, 0x20
    rsi = t50;

    // 0x14127fd21: shr rsi, cl
    rsi = t51;

    // 0x14127fd24: xor rsi, rdx
    rsi = t52;

    // 0x14127fd31: mov r9, r13
    r9 = v3625;

    // 0x14127fd34: xor r9, r8
    r9 = t53;

    // 0x14127fd37: imul r9, r8
    r9 = t54;

    // 0x14127fd3b: mov rcx, r9
    rcx = v4632;

    // 0x14127fd3e: shr rcx, 0x3c
    rcx = t55;

    // 0x14127fd42: mov rdx, r9
    rdx = v4632;

    // 0x14127fd45: shr rdx, 0x20
    rdx = t56;

    // 0x14127fd49: shr rdx, cl
    rdx = t57;

    // 0x14127fd4c: imul rsi, rdi
    rsi = t58;

    // 0x14127fd50: xor rdx, r9
    rdx = t59;

    // 0x14127fd53: imul rdx, r8
    rdx = t60;

    // 0x14127fd57: xor rsi, rdx
    rsi = t61;

    // 0x14127fd64: mov r8, r13
    r8 = v3625;

    // 0x14127fd67: xor r8, rdi
    r8 = t62;

    // 0x14127fd6a: imul r8, rdi
    r8 = t63;

    // 0x14127fd6e: mov rcx, r8
    rcx = v4694;

    // 0x14127fd71: shr rcx, 0x3c
    rcx = t64;

    // 0x14127fd75: mov r9, r8
    r9 = v4694;

    // 0x14127fd78: shr r9, 0x20
    r9 = t65;

    // 0x14127fd7c: shr r9, cl
    r9 = t66;

    // 0x14127fd89: xor rcx, rsi
    rcx = t67;

    // 0x14127fd8c: xor r9, r8
    r9 = t68;

    // 0x14127fd8f: imul r9, rdi
    r9 = t69;

    // 0x14127fd93: xor r9, rdx
    r9 = t70;

    // 0x14127fda0: xor rdi, r9
    rdi = t71;

    // 0x14127fda3: or rdi, rcx
    rdi = t72;

    // 0x14127fdb0: mov r8, r13
    r8 = v3625;

    // 0x14127fdb3: xor r8, rsi
    r8 = t73;

    // 0x14127fdb6: imul r8, rsi
    r8 = t74;

    // 0x14127fdba: mov rcx, r8
    rcx = v4777;

    // 0x14127fdbd: shr rcx, 0x3c
    rcx = t75;

    // 0x14127fdc1: mov r9, r8
    r9 = v4777;

    // 0x14127fdc4: shr r9, 0x20
    r9 = t76;

    // 0x14127fdc8: shr r9, cl
    r9 = t77;

    // 0x14127fdcb: xor r9, r8
    r9 = t78;

    // 0x14127fdce: imul r9, rsi
    r9 = t79;

    // 0x14127fdd2: xor r9, rdx
    r9 = t80;

    // 0x14127fddf: xor rcx, r9
    rcx = t81;

    // 0x14127fde2: imul rax, rbx
    rax = t82;

    // 0x14127fdf6: mov r10, qword ptr [rbp - 0x20]
    r10 = v2840;

    // 0x14127fe0e: sub rsi, rax
    rsi = t83;

    // 0x14127fe11: imul rsi, r8
    rsi = v4885;

    // 0x14127fe18: or rcx, rdi
    rcx = t84;

    // 0x14127fe1b: sete r8b
    r8 = t85;

    // 0x14127fe1f: mov rbx, r8
    rbx = v4911;

    // 0x14127fe2c: mov r8, r13
    r8 = v3625;

    // 0x14127fe2f: xor r8, rdi
    r8 = t86;

    // 0x14127fe32: imul r8, rdi
    r8 = t87;

    // 0x14127fe36: mov rcx, r8
    rcx = v4926;

    // 0x14127fe39: shr rcx, 0x3c
    rcx = t88;

    // 0x14127fe3d: mov r9, r8
    r9 = v4926;

    // 0x14127fe40: shr r9, 0x20
    r9 = t89;

    // 0x14127fe44: shr r9, cl
    r9 = t90;

    // 0x14127fe47: and ebx, r10d
    rbx = t91;

    // 0x14127fe4e: xor r9, r8
    r9 = t92;

    // 0x14127fe51: imul r9, rdi
    r9 = t93;

    // 0x14127fe55: xor r9, rdx
    r9 = t94;

    // 0x14127fe5f: add rsi, rax
    rsi = t95;

    // 0x14127fe62: mov rax, r9
    rax = v4985;

    // 0x14127fe65: sub rax, rsi
    rax = t96;

    // 0x14127fe72: add rcx, rax
    rcx = t97;

    // 0x14127fe75: imul rcx, rbx
    rcx = t98;

    // 0x14127fe79: add rcx, rsi
    rcx = t99;

    // 0x14127fe7c: mov r9, rcx
    r9 = v5035;

    // 0x14127fe89: mov rsi, r13
    rsi = v3625;

    // 0x14127fe8c: xor rsi, rdx
    rsi = t100;

    // 0x14127fe8f: imul rsi, rdx
    rsi = t101;

    // 0x14127fe93: mov rcx, rsi
    rcx = v5056;

    // 0x14127fe96: shr rcx, 0x3c
    rcx = t102;

    // 0x14127fe9a: mov rax, rsi
    rax = v5056;

    // 0x14127fe9d: shr rax, 0x20
    rax = t103;

    // 0x14127fea1: shr rax, cl
    rax = t104;

    // 0x14127feae: mov r8, r13
    r8 = v3625;

    // 0x14127feb1: xor r8, rdi
    r8 = t105;

    // 0x14127feb4: imul r8, rdi
    r8 = t106;

    // 0x14127feb8: mov rcx, r8
    rcx = v5096;

    // 0x14127febb: shr rcx, 0x3c
    rcx = t107;

    // 0x14127febf: mov rbx, r8
    rbx = v5096;

    // 0x14127fec2: shr rbx, 0x20
    rbx = t108;

    // 0x14127fec6: shr rbx, cl
    rbx = t109;

    // 0x14127fec9: xor rax, rsi
    rax = t110;

    // 0x14127fecc: imul rax, rdx
    rax = t111;

    // 0x14127fed0: xor rbx, r8
    rbx = t112;

    // 0x14127fed3: imul rbx, rdi
    rbx = t113;

    // 0x14127fed7: xor rbx, rax
    rbx = t114;

    // 0x14127fee4: xor rdx, rbx
    rdx = t115;

    // 0x14127fef1: mov rdi, r13
    rdi = v3625;

    // 0x14127fef4: xor rdi, rsi
    rdi = t116;

    // 0x14127fef7: imul rdi, rsi
    rdi = t117;

    // 0x14127fefb: mov rcx, rdi
    rcx = v5174;

    // 0x14127fefe: shr rcx, 0x3c
    rcx = t118;

    // 0x14127ff02: mov r8, rdi
    r8 = v5174;

    // 0x14127ff05: shr r8, 0x20
    r8 = t119;

    // 0x14127ff09: shr r8, cl
    r8 = t120;

    // 0x14127ff0c: xor r8, rdi
    r8 = t121;

    // 0x14127ff0f: imul r8, rsi
    r8 = t122;

    // 0x14127ff13: xor r8, rax
    r8 = t123;

    // 0x14127ff20: xor rsi, r8
    rsi = t124;

    // 0x14127ff2d: mov r8, r13
    r8 = v3625;

    // 0x14127ff37: xor r8, rdi
    r8 = t125;

    // 0x14127ff3a: imul r8, rdi
    r8 = t126;

    // 0x14127ff3e: mov rcx, r8
    rcx = v5252;

    // 0x14127ff41: shr rcx, 0x3c
    rcx = t127;

    // 0x14127ff45: mov rbx, r8
    rbx = v5252;

    // 0x14127ff48: shr rbx, 0x20
    rbx = t128;

    // 0x14127ff4c: shr rbx, cl
    rbx = t129;

    // 0x14127ff4f: or rsi, rdx
    rsi = t130;

    // 0x14127ff52: xor rbx, r8
    rbx = t131;

    // 0x14127ff55: imul rbx, rdi
    rbx = t132;

    // 0x14127ff59: xor rbx, rax
    rbx = t133;

    // 0x14127ff66: xor rcx, rbx
    rcx = t134;

    // 0x14127ff69: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2938;

    // 0x14127ff7c: mov r11, r9
    r11 = v5043;

    // 0x14127ff7f: sub r10, r9
    r10 = t135;

    // 0x14127ff89: imul r10, rdx
    r10 = v5330;

    // 0x14127ff8d: or rcx, rsi
    rcx = t136;

    // 0x14127ff95: sete cl
    rcx = t137;

    // 0x14127ff98: and ecx, edi
    rcx = t138;

    // 0x14127ff9a: mov r8, rcx
    r8 = v5367;

    // 0x14127ffab: xor r13, rdx
    r13 = t139;

    // 0x14127ffae: imul r13, rdx
    r13 = t140;

    // 0x14127ffb2: mov rcx, r13
    rcx = v5396;

    // 0x14127ffb5: shr rcx, 0x3c
    rcx = t141;

    // 0x14127ffb9: mov rbx, r13
    rbx = v5396;

    // 0x14127ffbc: shr rbx, 0x20
    rbx = t142;

    // 0x14127ffc0: shr rbx, cl
    rbx = t143;

    // 0x14127ffc3: xor rbx, r13
    rbx = t144;

    // 0x14127ffc6: imul rbx, rdx
    rbx = t145;

    // 0x14127ffca: xor rbx, rax
    rbx = t146;

    // 0x14127ffcd: mov rax, rbx
    rax = v5436;

    // 0x14127ffd0: sub rax, r9
    rax = t147;

    // 0x14127ffda: sub rax, r10
    rax = t148;

    // 0x14127ffee: add r9, rax
    r9 = t149;

    // 0x14127fffb: mov rax, r14
    rax = v4293;

    // 0x14127fffe: xor r14, rdi
    r14 = v5493;

    // 0x141280005: mov rcx, r14
    rcx = v5504;

    // 0x14128000c: mov rdx, r14
    rdx = v5504;

    // 0x141280020: mov r12, rax
    r12 = v5495;

    // 0x141280023: xor r12, r15
    r12 = v5533;

    // 0x14128002a: mov rcx, r12
    rcx = v5544;

    // 0x141280031: mov rsi, r12
    rsi = v5544;

    // 0x141280063: mov r14, rax
    r14 = v5495;

    // 0x141280066: mov r12, rax
    r12 = v5495;

    // 0x141280069: xor r14, rdx
    r14 = v5611;

    // 0x141280070: mov rcx, r14
    rcx = v5624;

    // 0x141280077: mov r15, r14
    r15 = v5624;

    // 0x141280098: imul r9, r8
    r9 = t150;

    // 0x14128009c: mov rax, qword ptr [rbp - 0x18]
    rax = v3007;

    // 0x1412800a7: lea r8, [r10 + r9]
    r8 = t151;

    // 0x1412800ab: add r8, r11
    r8 = t152;

    // 0x1412800b8: sub rdx, r8
    rdx = t153;

    // 0x1412800db: mov r14, r12
    r14 = v5615;

    // 0x1412800e5: xor r14, r11
    r14 = v5748;

    // 0x1412800ec: mov rcx, r14
    rcx = v5770;

    // 0x1412800f3: mov r15, r14
    r15 = v5770;

    // 0x14128011b: mov r15, r11
    r15 = v5834;

    // 0x14128011e: mov r13, qword ptr [rbp - 0x88]
    r13 = v3586;

    // 0x141280125: mov rax, r13
    rax = v5838;

    // 0x141280132: mov r11, qword ptr [rbp - 0x30]
    r11 = v4437;

    // 0x141280136: sub rax, r11
    rax = t154;

    // 0x141280143: add rcx, rax
    rcx = t155;

    // 0x141280146: mov r14, qword ptr [rbp - 0x78]
    r14 = v4956;

    // 0x14128014a: imul rcx, r14
    rcx = t156;

    // 0x14128014e: add r11, rcx
    r11 = t157;

    // 0x141280155: sub rbx, r11
    rbx = t158;

    // 0x141280162: add r11, rbx
    r11 = t159;

    // 0x141280165: sub rax, rcx
    rax = t160;

    // 0x141280168: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4335;

    // 0x14128017b: imul r11, qword ptr [rbp - 0x20]
    r11 = t161;

    // 0x141280187: sub rax, r11
    rax = t162;

    // 0x14128018a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4420;

    // 0x14128018e: add rax, qword ptr [rcx + rbx]
    rax = v5964;

    // 0x1412801a3: xor r12, r10
    r12 = v5993;

    // 0x1412801aa: mov rcx, r12
    rcx = v6002;

    // 0x1412801b1: mov rax, r12
    rax = v6002;

    // 0x1412801d4: sub rax, qword ptr [rbp - 0xb8]
    rax = t163;

    // 0x1412801db: sub rax, qword ptr [rbp - 0xc0]
    rax = t164;

    // 0x1412801e2: sub rax, r9
    rax = t165;

    // 0x1412801e5: sub rax, rdx
    rax = v6096;

    // 0x1412801f2: add rcx, rax
    rcx = t166;

    // 0x1412801f5: add r8, r13
    r8 = t167;

    // 0x1412801f8: add r8, rdx
    r8 = v6122;

    // 0x141280209: add r8, rax
    r8 = t168;

    // 0x14128020c: add r8, rcx
    r8 = v6144;

    // 0x14128022e: mov r13, qword ptr [rbp - 0x90]
    r13 = v3599;

    // 0x141280235: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3653;

    // 0x141280239: sub r13, rsi
    r13 = t169;

    // 0x14128023c: mov rax, qword ptr [rbp - 0x60]
    rax = v4554;

    // 0x141280240: imul rax, r13
    rax = t170;

    // 0x141280244: add rsi, rax
    rsi = t171;

    // 0x141280247: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3640;

    // 0x14128024e: sub rdx, rsi
    rdx = t172;

    // 0x141280251: add rcx, rdx
    rcx = t173;

    // 0x141280254: imul rcx, qword ptr [rbp - 0x98]
    rcx = v6226;

    // 0x14128025c: add rsi, rcx
    rsi = t174;

    // 0x14128025f: add rcx, rax
    rcx = t175;

    // 0x141280262: sub r13, rcx
    r13 = t176;

    // 0x141280265: imul r13, r14
    r13 = t177;

    // 0x141280269: add r13, rsi
    r13 = t178;

    // 0x141280271: mov r12, qword ptr [rbp - 0x58]
    r12 = v3679;

    // 0x141280275: mov eax, r12d
    rax = t179;

    // 0x141280278: and eax, esi
    rax = t180;

    // 0x14128027a: add eax, eax
    rax = t181;

    // 0x14128027c: lea edi, [r12 + rsi]
    rdi = t182;

    // 0x141280286: and edi, r10d
    rdi = t183;

    // 0x141280289: neg eax
    rax = t184;

    // 0x14128028b: lea r8d, [r12 + rax]
    r8 = t185;

    // 0x14128028f: add r8d, 0x9c4be
    r8 = t186;

    // 0x141280296: and r8d, r10d
    r8 = t187;

    // 0x141280299: mov rcx, r12
    rcx = v6276;

    // 0x14128029c: shr rcx, 0x15
    rcx = t188;

    // 0x1412802a0: mov rax, r12
    rax = v6276;

    // 0x1412802a3: shr rax, 0x14
    rax = t189;

    // 0x1412802a7: and eax, 0x184e58
    rax = t190;

    // 0x1412802b1: setb r9b
    r9 = t191;

    // 0x1412802bb: seta r11b
    r11 = t192;

    // 0x1412802bf: add ecx, r9d
    rcx = t193;

    // 0x1412802c8: lea edi, [rcx + r14]
    rdi = t194;

    // 0x1412802cc: mov esi, edi
    rsi = t194;

    // 0x1412802ce: sub edi, eax
    rdi = t195;

    // 0x1412802d0: sub edi, r11d
    rdi = t196;

    // 0x1412802d3: mov ebx, edi
    rbx = t196;

    // 0x1412802d5: shl rdi, 0x15
    rdi = t197;

    // 0x1412802d9: or r8, rdi
    r8 = t198;

    // 0x1412802dc: and esi, r10d
    rsi = t199;

    // 0x1412802df: and ebx, r10d
    rbx = t200;

    // 0x1412802e2: mov r15, r12
    r15 = v6276;

    // 0x1412802e5: shr r15, 0x2a
    r15 = t201;

    // 0x1412802e9: shr r12, 0x29
    r12 = t202;

    // 0x1412802ed: and r12d, 0x14e190
    r12 = t203;

    // 0x1412802fd: sete r10b
    r10 = t204;

    // 0x141280301: mov edi, r10d
    rdi = t205;

    // 0x141280304: mov edx, r9d
    rdx = t206;

    // 0x141280307: and edi, r9d
    rdi = t207;

    // 0x141280310: setb r9b
    r9 = t208;

    // 0x141280314: or edi, r9d
    rdi = t209;

    // 0x14128031c: seta r14b
    r14 = t210;

    // 0x141280324: or eax, r11d
    rax = t211;

    // 0x141280327: neg eax
    rax = t212;

    // 0x141280330: sete bl
    rbx = t213;

    // 0x141280333: add edi, r15d
    rdi = t214;

    // 0x141280336: mov esi, ebx
    rsi = t215;

    // 0x141280338: and esi, r11d
    rsi = t216;

    // 0x14128033b: or esi, r14d
    rsi = t217;

    // 0x141280343: add eax, edi
    rax = t218;

    // 0x141280345: mov r15d, eax
    r15 = t218;

    // 0x141280348: sub eax, r12d
    rax = t219;

    // 0x14128034b: sub eax, esi
    rax = t220;

    // 0x14128034d: mov r11d, eax
    r11 = t220;

    // 0x141280350: shl rax, 0x2a
    rax = t221;

    // 0x14128035e: and r8, rcx
    r8 = t222;

    // 0x141280361: or r8, rax
    r8 = t223;

    // 0x141280364: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3679;

    // 0x141280368: mov rax, rcx
    rax = v6686;

    // 0x14128036b: shr rax, 0x3f
    rax = t224;

    // 0x14128036f: xor eax, dword ptr [rbp - 0x40]
    rax = t225;

    // 0x141280372: shr rcx, 0x3e
    rcx = t226;

    // 0x141280376: xor cl, al
    rcx = t227;

    // 0x141280378: and r10b, dl
    r10 = t228;

    // 0x14128037b: or r9b, r10b
    r9 = t229;

    // 0x141280383: and r15d, eax
    r15 = t230;

    // 0x141280386: and r11d, eax
    r11 = t231;

    // 0x14128038f: sete al
    rax = t232;

    // 0x141280392: and al, r9b
    rax = t233;

    // 0x14128039d: setb dl
    rdx = t234;

    // 0x1412803a0: or dl, al
    rdx = t235;

    // 0x1412803a2: xor dl, cl
    rdx = t236;

    // 0x1412803a7: seta al
    rax = t237;

    // 0x1412803aa: and bl, byte ptr [rbp - 0x48]
    rbx = t238;

    // 0x1412803ad: or r14b, bl
    r14 = t239;

    // 0x1412803b0: or esi, r12d
    rsi = t240;

    // 0x1412803b3: neg esi
    rsi = t241;

    // 0x1412803bb: sete cl
    rcx = t242;

    // 0x1412803be: and cl, r14b
    rcx = t243;

    // 0x1412803c1: or cl, al
    rcx = t244;

    // 0x1412803c3: xor cl, dl
    rcx = t245;

    // 0x1412803c5: movzx eax, cl
    rax = t246;

    // 0x1412803c8: shl rax, 0x3f
    rax = t247;

    // 0x1412803cc: btr r8, 0x3f
    r8 = t248;

    // 0x1412803d1: or r8, rax
    r8 = t249;

    // 0x1412803de: imul rdi, qword ptr [rbp - 0x90]
    rdi = t250;

    // 0x1412803f0: imul rax, r8
    rax = t251;

    // 0x1412803f4: sub r8, r13
    r8 = t252;

    // 0x1412803f7: imul r8, qword ptr [rbp - 0x80]
    r8 = v6897;

    // 0x1412803fc: sub rax, r13
    rax = t253;

    // 0x1412803ff: sub rdi, r13
    rdi = t254;

    // 0x141280402: lea rcx, [r8 + r13]
    rcx = t255;

    // 0x141280406: sub rax, r8
    rax = t256;

    // 0x141280409: sub rdi, r8
    rdi = t257;

    // 0x14128040c: imul rax, qword ptr [rbp - 0x20]
    rax = t258;

    // 0x141280411: add rcx, rax
    rcx = t259;

    // 0x141280414: sub rdi, rax
    rdi = t260;

    // 0x141280417: mov rax, qword ptr [rbp - 0x10]
    rax = v5715;

    // 0x14128041b: or rax, qword ptr [rbp - 0x18]
    rax = v6033;

    // 0x141280427: add rdi, rcx
    rdi = v6947;

    // 0x14128042a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3115;

    // 0x141280431: mov rcx, rsi
    rcx = v6995;

    // 0x141280442: mov rax, rcx
    rax = v6999;

    // 0x141280448: mov r8, rax
    r8 = v7010;

    // 0x14128046f: mov rsi, rdx
    rsi = v7041;

    // 0x141280475: add rax, r8
    rax = v7015;

    // 0x1412804a5: mov r10, rax
    r10 = v7055;

    // 0x1412804b2: mov r14, rax
    r14 = v7055;

    // 0x1412804e9: mov r8, rax
    r8 = v7055;

    // 0x141280501: mov r9, rax
    r9 = v7055;

    // 0x141280561: mov r11, rax
    r11 = v7055;

    // 0x1412805a6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x1412805aa: mov r8, qword ptr [rbp - 0x28]
    r8 = v6152;

    // 0x1412805b5: mov rdi, rdx
    rdi = v7557;

    // 0x1412805c7: btr rcx, 0x3f
    rcx = v7437;

    // 0x1412805cc: or rcx, rax
    rcx = v7611;

    // 0x1412805dd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3612;

    // 0x1412805e4: sub rcx, rsi
    rcx = t261;

    // 0x1412805e7: mov r10, qword ptr [rbp - 0x80]
    r10 = v5338;

    // 0x1412805eb: imul rcx, r10
    rcx = v7628;

    // 0x1412805ef: sub rax, rsi
    rax = t262;

    // 0x1412805fc: imul rdx, rsi
    rdx = t263;

    // 0x141280600: add rsi, rcx
    rsi = t264;

    // 0x141280603: sub rax, rcx
    rax = t265;

    // 0x141280606: sub rdx, rcx
    rdx = t266;

    // 0x141280609: mov r14, qword ptr [rbp - 0x20]
    r14 = v5367;

    // 0x14128060d: imul rax, r14
    rax = t267;

    // 0x141280611: add rsi, rax
    rsi = t268;

    // 0x141280614: sub rdx, rax
    rdx = t269;

    // 0x141280617: mov r9, qword ptr [rbp - 0x10]
    r9 = v6965;

    // 0x14128061f: add rdx, rsi
    rdx = v7686;

    // 0x141280626: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4380;

    // 0x141280631: mov al, byte ptr [rbp - 2]
    rax = t270;

    // 0x141280634: mov r8b, byte ptr [rbp - 1]
    r8 = t271;

    // 0x141280638: or al, r8b
    rax = t272;

    // 0x141280641: or rcx, r14
    rcx = v7680;

    // 0x141280644: imul rcx, rdx
    rcx = t273;

    // 0x141280659: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4401;

    // 0x141280660: sub rdx, rcx
    rdx = t274;

    // 0x141280667: add rcx, rax
    rcx = t275;

    // 0x14128066a: add rcx, rdx
    rcx = v7792;

    // 0x141280671: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3625;

    // 0x141280678: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5936;

    // 0x14128067f: sub rdx, rcx
    rdx = t276;

    // 0x141280686: add rdx, rcx
    rdx = v7819;

    // 0x14128068d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3627;

    // 0x141280694: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4316;

    // 0x14128069b: sub rdx, rcx
    rdx = t277;

    // 0x1412806a2: add rdx, rcx
    rdx = v7854;

    // 0x1412806b6: imul rdx, qword ptr [rbp - 0x60]
    rdx = t278;

    // 0x1412806c5: add rcx, rdx
    rcx = t279;

    // 0x1412806c8: imul rcx, qword ptr [rbp - 0x98]
    rcx = v7897;

    // 0x1412806d0: or r8b, byte ptr [rbp - 3]
    r8 = t271;

    // 0x1412806d4: mov r13, qword ptr [rbp - 0x138]
    r13 = v3692;

    // 0x1412806db: sub rax, r13
    rax = t280;

    // 0x1412806de: imul rax, r10
    rax = v7918;

    // 0x1412806e6: sub rdx, rcx
    rdx = t281;

    // 0x1412806f3: add rsi, rdx
    rsi = t282;

    // 0x1412806f6: mov r9, qword ptr [rbp - 0x78]
    r9 = v4956;

    // 0x1412806fa: imul rsi, r9
    rsi = t283;

    // 0x1412806fe: sub rdx, rsi
    rdx = t284;

    // 0x14128070b: add rdi, rdx
    rdi = t285;

    // 0x14128070e: imul rdi, r10
    rdi = v7975;

    // 0x141280720: or r8, r9
    r8 = t286;

    // 0x14128072d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3115;

    // 0x141280746: mov r9, qword ptr [rbp - 0x140]
    r9 = v3564;

    // 0x141280750: imul rbx, r8
    rbx = t287;

    // 0x141280754: add rbx, r9
    rbx = t288;

    // 0x141280761: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2805;

    // 0x14128076c: sub r8, r13
    r8 = t289;

    // 0x14128076f: sub r8, rax
    r8 = t290;

    // 0x14128077c: add r9, r8
    r9 = t291;

    // 0x14128077f: sub r11, rbx
    r11 = t292;

    // 0x141280782: imul r11, r14
    r11 = t293;

    // 0x141280786: imul r9, r14
    r9 = t294;

    // 0x14128078a: sub rdx, rdi
    rdx = t295;

    // 0x141280797: add r8, rdx
    r8 = t296;

    // 0x14128079a: add r8, 0x11bc1
    r8 = t297;

    // 0x1412807a1: imul r8, r14
    r8 = t298;

    // 0x1412807a5: imul r14, r12
    r14 = t299;

    // 0x1412807b3: imul r15, r14
    r15 = t300;

    // 0x1412807b7: add r15, r12
    r15 = t301;

    // 0x1412807c4: imul r12, r14
    r12 = t302;

    // 0x1412807c8: add r12, qword ptr [rbp - 0x150]
    r12 = t303;

    // 0x1412807cf: mov rax, qword ptr [rbp - 0x10]
    rax = v6965;

    // 0x1412807d7: add r12, r15
    r12 = v8138;

    // 0x1412807da: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x1412807e5: sub r10, rbx
    r10 = t292;

    // 0x1412807e8: add rbx, r11
    rbx = t304;

    // 0x1412807eb: sub r10, r11
    r10 = t305;

    // 0x1412807f2: add r10, rbx
    r10 = v8195;

    // 0x1412807fc: mov r10, qword ptr [rbp - 0x148]
    r10 = v3666;

    // 0x141280803: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5615;

    // 0x14128080a: sub r11, r10
    r11 = t306;

    // 0x141280811: add r11, r10
    r11 = v8234;

    // 0x14128081b: mov r10, qword ptr [rbp - 0x130]
    r10 = v4299;

    // 0x141280822: mov r11, qword ptr [rbp - 0x58]
    r11 = v3679;

    // 0x141280826: sub r10, r11
    r10 = t307;

    // 0x14128082d: mov rbx, rax
    rbx = v8160;

    // 0x141280830: add r10, r11
    r10 = v8271;

    // 0x14128083a: mov r12, r14
    r12 = v8174;

    // 0x141280847: imul r10, r13
    r10 = t308;

    // 0x14128084b: mov rax, qword ptr [rbp - 0x38]
    rax = v7926;

    // 0x14128084f: lea r11, [rax + r13]
    r11 = t309;

    // 0x141280853: sub r10, rax
    r10 = t310;

    // 0x141280856: add r11, r9
    r11 = t311;

    // 0x141280859: sub r10, r9
    r10 = t312;

    // 0x141280860: add r10, r11
    r10 = v8326;

    // 0x141280874: add rax, qword ptr [rbp - 0xe0]
    rax = t313;

    // 0x14128087b: mov r11, qword ptr [rbp - 0x88]
    r11 = v3586;

    // 0x141280882: mov r9, qword ptr [rbp - 0x30]
    r9 = v5887;

    // 0x141280886: add r9, r11
    r9 = t314;

    // 0x141280889: add r9, qword ptr [rbp - 0xe8]
    r9 = t315;

    // 0x141280890: mov r10, r9
    r10 = v8387;

    // 0x14128089d: add r9, r10
    r9 = t316;

    // 0x1412808a4: add r9, rax
    r9 = v8399;

    // 0x1412808c9: mov rax, qword ptr [rbp - 0x118]
    rax = v4985;

    // 0x1412808d0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5842;

    // 0x1412808d7: sub r10, rax
    r10 = t317;

    // 0x1412808da: add r9, r10
    r9 = t318;

    // 0x1412808dd: add rax, r11
    rax = t319;

    // 0x1412808e0: mov r10, rax
    r10 = v8469;

    // 0x1412808ed: add rax, r10
    rax = t320;

    // 0x1412808f4: add rax, r9
    rax = v8481;

    // 0x141280911: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3640;

    // 0x141280928: add r9, rax
    r9 = v8538;

    // 0x14128093c: imul rax, qword ptr [rbp - 0x60]
    rax = t321;

    // 0x141280941: sub rdx, r8
    rdx = t322;

    // 0x14128094e: add r9, rdx
    r9 = t323;

    // 0x141280955: add rax, r10
    rax = t324;

    // 0x141280958: add rax, rcx
    rax = t325;

    // 0x14128095b: add rax, rsi
    rax = t326;

    // 0x14128095e: add rax, rdi
    rax = t327;

    // 0x141280961: add rax, r8
    rax = t328;

    // 0x141280964: add rax, r9
    rax = v8625;

    // 0x141280971: add rcx, rax
    rcx = t329;

    // 0x141280974: add rcx, qword ptr [rbp - 0x28]
    rcx = t330;

    // 0x14128097f: pop rbp
    rbp = v2057;

    // 0x14040411c: mov rsp, r12
    rsp = v8306;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6987;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7708;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7800;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7835;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7870;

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
    rax = v8215;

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
    rbx = v8250;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8287;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8346;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8741;

    // 0x14001603c: mov rax, rcx
    rax = v8685;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8685;

    // 0x140016056: imul r10, r9
    r10 = t331;

    // 0x14001605a: mov rbx, r10
    rbx = v8829;

    // 0x14001605d: shr rbx, 0x20
    rbx = t332;

    // 0x140016061: mov rcx, r10
    rcx = v8829;

    // 0x140016064: shr rcx, 0x3c
    rcx = t333;

    // 0x140016068: shr rbx, cl
    rbx = t334;

    // 0x14001606b: xor rbx, r10
    rbx = t335;

    // 0x14001606e: imul rbx, r9
    rbx = t336;

    // 0x140016072: xor rbx, rax
    rbx = t337;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t338;

    // 0x140016099: xor rdi, rax
    rdi = t339;

    // 0x14001609c: xor rdi, rcx
    rdi = t340;

    // 0x14001609f: imul rbx, rdx
    rbx = t341;

    // 0x1400160aa: sub rax, rbx
    rax = t342;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8904;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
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
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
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

    // 0x1403e34bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410e3d17: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410e3d28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14127f723: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14127f733: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x14127f751: cmp r11, rax
    *(bytes<0>*)<sym> = 0x60855c9208f1048f;

    // 0x14127f754: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14127f764: cmp r11, rax
    *(bytes<0>*)<sym> = 0x60855c9208f10490;

    // 0x14127f776: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x14127f7b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1dbd22f1e03fa2f7;

    // 0x14127f7b5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14127f7c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1dbd22f1e03fa2f8;

    // 0x14127f7cc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2938;

    // 0x14127f800: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe549cc52dc2e0516;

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
    *(uint8_t*)0x7fff001feda7 = t427;
    *(uint8_t*)0x7fff001feda6 = t428;
    *(uint8_t*)0x7fff001feda5 = t429;
    *(uint8_t*)0x7fff001feda4 = t430;
    *(uint8_t*)0x7fff001feda3 = t431;
    *(uint8_t*)0x7fff001feda2 = t432;
    *(uint8_t*)0x7fff001feda1 = t433;
    *(uint64_t*)0x7fff001feda0 = v3599;

    // 0x14127f9a5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t434;
    *(uint8_t*)0x7fff001fed16 = t435;
    *(uint8_t*)0x7fff001fed15 = t436;
    *(uint8_t*)0x7fff001fed14 = t437;
    *(uint8_t*)0x7fff001fed13 = t438;
    *(uint8_t*)0x7fff001fed12 = t439;
    *(uint8_t*)0x7fff001fed11 = t440;
    *(uint64_t*)0x7fff001fed10 = v3612;

    // 0x14127f9b7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t441;
    *(uint8_t*)0x7fff001fed0e = t442;
    *(uint8_t*)0x7fff001fed0d = t443;
    *(uint8_t*)0x7fff001fed0c = t444;
    *(uint8_t*)0x7fff001fed0b = t445;
    *(uint8_t*)0x7fff001fed0a = t446;
    *(uint8_t*)0x7fff001fed09 = t447;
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
    *(uint8_t*)0x7fff001fedef = t448;
    *(uint8_t*)0x7fff001fedee = t449;
    *(uint8_t*)0x7fff001feded = t450;
    *(uint8_t*)0x7fff001fedec = t451;
    *(uint8_t*)0x7fff001fedeb = t452;
    *(uint8_t*)0x7fff001fedea = t453;
    *(uint8_t*)0x7fff001fede9 = t454;
    *(uint64_t*)0x7fff001fede8 = v3653;

    // 0x14127f9de: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t455;
    *(uint8_t*)0x7fff001fecee = t456;
    *(uint8_t*)0x7fff001feced = t457;
    *(uint8_t*)0x7fff001fecec = t458;
    *(uint8_t*)0x7fff001feceb = t459;
    *(uint8_t*)0x7fff001fecea = t460;
    *(uint8_t*)0x7fff001fece9 = t461;
    *(uint64_t*)0x7fff001fece8 = v3666;

    // 0x14127f9ec: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t462;
    *(uint8_t*)0x7fff001fedde = t463;
    *(uint8_t*)0x7fff001feddd = t464;
    *(uint8_t*)0x7fff001feddc = t465;
    *(uint8_t*)0x7fff001feddb = t466;
    *(uint8_t*)0x7fff001fedda = t467;
    *(uint8_t*)0x7fff001fedd9 = t468;
    *(uint64_t*)0x7fff001fedd8 = v3679;

    // 0x14127f9f7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t469;
    *(uint8_t*)0x7fff001fecfe = t470;
    *(uint8_t*)0x7fff001fecfd = t471;
    *(uint8_t*)0x7fff001fecfc = t472;
    *(uint8_t*)0x7fff001fecfb = t473;
    *(uint8_t*)0x7fff001fecfa = t474;
    *(uint8_t*)0x7fff001fecf9 = t475;
    *(uint64_t*)0x7fff001fecf8 = v3692;

    // 0x14127fa71: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3819;

    // 0x14127fb35: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4009;

    // 0x14127fb97: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t476;
    *(uint8_t*)0x7fff001fee06 = t477;
    *(uint8_t*)0x7fff001fee05 = t478;
    *(uint8_t*)0x7fff001fee04 = t479;
    *(uint8_t*)0x7fff001fee03 = t480;
    *(uint8_t*)0x7fff001fee02 = t481;
    *(uint8_t*)0x7fff001fee01 = t482;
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
    *(uint8_t*)0x7fff001fed2f = 0x5b;
    *(uint8_t*)0x7fff001fed2e = 0xc5;
    *(uint8_t*)0x7fff001fed2d = 0x86;
    *(uint8_t*)0x7fff001fed2c = 0xf7;
    *(uint8_t*)0x7fff001fed2b = 0xcb;
    *(uint8_t*)0x7fff001fed2a = 0x3f;
    *(uint8_t*)0x7fff001fed29 = 0x27;
    *(uint64_t*)0x7fff001fed28 = v4359;

    // 0x14127fc75: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0x80;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xe0;
    *(uint8_t*)0x7fff001fed39 = 0xf;
    *(uint64_t*)0x7fff001fed38 = v4380;

    // 0x14127fc83: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0x80;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xe0;
    *(uint8_t*)0x7fff001fed31 = 0xf;
    *(uint64_t*)0x7fff001fed30 = v4401;

    // 0x14127fc8e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4420;

    // 0x14127fc99: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t483;
    *(uint8_t*)0x7fff001fee06 = t484;
    *(uint8_t*)0x7fff001fee05 = t485;
    *(uint8_t*)0x7fff001fee04 = t486;
    *(uint8_t*)0x7fff001fee03 = t487;
    *(uint8_t*)0x7fff001fee02 = t488;
    *(uint8_t*)0x7fff001fee01 = t489;
    *(uint64_t*)0x7fff001fee00 = v4437;

    // 0x14127fceb: cmp r9, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x14127fcf6: and ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14127fcfb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t492;
    *(uint8_t*)0x7fff001fedd6 = t493;
    *(uint8_t*)0x7fff001fedd5 = t494;
    *(uint8_t*)0x7fff001fedd4 = t495;
    *(uint8_t*)0x7fff001fedd3 = t496;
    *(uint8_t*)0x7fff001fedd2 = t497;
    *(uint8_t*)0x7fff001fedd1 = t498;
    *(uint64_t*)0x7fff001fedd0 = v4554;

    // 0x14127fdec: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x9e;

    // 0x14127fdf2: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xba;
    *(uint8_t*)0x7fff001fedf6 = 0xad;
    *(uint8_t*)0x7fff001fedf5 = 0x8;
    *(uint8_t*)0x7fff001fedf4 = 0x2f;
    *(uint8_t*)0x7fff001fedf3 = 0xb8;
    *(uint8_t*)0x7fff001fedf2 = 0x98;
    *(uint8_t*)0x7fff001fedf1 = 0xf7;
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

    // 0x14127fe47: and ebx, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x14127fe4a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t500;
    *(uint8_t*)0x7fff001fedbe = t501;
    *(uint8_t*)0x7fff001fedbd = t502;
    *(uint8_t*)0x7fff001fedbc = t503;
    *(uint8_t*)0x7fff001fedbb = t504;
    *(uint8_t*)0x7fff001fedba = t505;
    *(uint8_t*)0x7fff001fedb9 = t506;
    *(uint64_t*)0x7fff001fedb8 = v4956;

    // 0x14127fe58: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t507;
    *(uint8_t*)0x7fff001fed1e = t508;
    *(uint8_t*)0x7fff001fed1d = t509;
    *(uint8_t*)0x7fff001fed1c = t510;
    *(uint8_t*)0x7fff001fed1b = t511;
    *(uint8_t*)0x7fff001fed1a = t512;
    *(uint8_t*)0x7fff001fed19 = t513;
    *(uint64_t*)0x7fff001fed18 = v4985;

    // 0x14127ff30: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t514;
    *(uint8_t*)0x7fff001fed66 = t515;
    *(uint8_t*)0x7fff001fed65 = t516;
    *(uint8_t*)0x7fff001fed64 = t517;
    *(uint8_t*)0x7fff001fed63 = t518;
    *(uint8_t*)0x7fff001fed62 = t519;
    *(uint8_t*)0x7fff001fed61 = t520;
    *(uint64_t*)0x7fff001fed60 = v3625;

    // 0x14127ff85: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5338;

    // 0x14127ff98: and ecx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x14127ff9d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t522;
    *(uint8_t*)0x7fff001fee16 = t523;
    *(uint8_t*)0x7fff001fee15 = t524;
    *(uint8_t*)0x7fff001fee14 = t525;
    *(uint8_t*)0x7fff001fee13 = t526;
    *(uint8_t*)0x7fff001fee12 = t527;
    *(uint8_t*)0x7fff001fee11 = t528;
    *(uint64_t*)0x7fff001fee10 = v5367;

    // 0x14127ffd3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t529;
    *(uint8_t*)0x7fff001fed7e = t530;
    *(uint8_t*)0x7fff001fed7d = t531;
    *(uint8_t*)0x7fff001fed7c = t532;
    *(uint8_t*)0x7fff001fed7b = t533;
    *(uint8_t*)0x7fff001fed7a = t534;
    *(uint8_t*)0x7fff001fed79 = t535;
    *(uint64_t*)0x7fff001fed78 = v5043;

    // 0x14127ffdd: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t536;
    *(uint8_t*)0x7fff001fed76 = t537;
    *(uint8_t*)0x7fff001fed75 = t538;
    *(uint8_t*)0x7fff001fed74 = t539;
    *(uint8_t*)0x7fff001fed73 = t540;
    *(uint8_t*)0x7fff001fed72 = t541;
    *(uint8_t*)0x7fff001fed71 = t542;
    *(uint64_t*)0x7fff001fed70 = v5351;

    // 0x1412800bf: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5715;

    // 0x1412800de: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5615;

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
    *(uint64_t*)0x7fff001fed40 = v5842;

    // 0x141280151: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t543;
    *(uint8_t*)0x7fff001fee06 = t544;
    *(uint8_t*)0x7fff001fee05 = t545;
    *(uint8_t*)0x7fff001fee04 = t546;
    *(uint8_t*)0x7fff001fee03 = t547;
    *(uint8_t*)0x7fff001fee02 = t548;
    *(uint8_t*)0x7fff001fee01 = t549;
    *(uint64_t*)0x7fff001fee00 = v5887;

    // 0x141280174: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5936;

    // 0x141280180: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t550;
    *(uint8_t*)0x7fff001fed4e = t551;
    *(uint8_t*)0x7fff001fed4d = t552;
    *(uint8_t*)0x7fff001fed4c = t553;
    *(uint8_t*)0x7fff001fed4b = t554;
    *(uint8_t*)0x7fff001fed4a = t555;
    *(uint8_t*)0x7fff001fed49 = t556;
    *(uint64_t*)0x7fff001fed48 = v5949;

    // 0x141280192: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t557;
    *(uint8_t*)0x7fff001fed56 = t558;
    *(uint8_t*)0x7fff001fed55 = t559;
    *(uint8_t*)0x7fff001fed54 = t560;
    *(uint8_t*)0x7fff001fed53 = t561;
    *(uint8_t*)0x7fff001fed52 = t562;
    *(uint8_t*)0x7fff001fed51 = t563;
    *(uint64_t*)0x7fff001fed50 = v5974;

    // 0x1412801c2: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6033;

    // 0x1412801d0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xea;
    *(uint8_t*)0x7fff001fede6 = 0xc5;
    *(uint8_t*)0x7fff001fede5 = 0x87;
    *(uint8_t*)0x7fff001fede4 = 0xb5;
    *(uint8_t*)0x7fff001fede3 = 0x18;
    *(uint8_t*)0x7fff001fede2 = 0x11;
    *(uint8_t*)0x7fff001fede1 = 0xa6;
    *(uint64_t*)0x7fff001fede0 = v6062;

    // 0x14128020f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t564;
    *(uint8_t*)0x7fff001fee0e = t565;
    *(uint8_t*)0x7fff001fee0d = t566;
    *(uint8_t*)0x7fff001fee0c = t567;
    *(uint8_t*)0x7fff001fee0b = t568;
    *(uint8_t*)0x7fff001fee0a = t569;
    *(uint8_t*)0x7fff001fee09 = t570;
    *(uint64_t*)0x7fff001fee08 = v6152;

    // 0x141280275: mov eax, r12d
    *(bytes<0>*)<sym> = t571;

    // 0x141280278: and eax, esi
    *(bytes<0>*)<sym> = t572;

    // 0x14128027a: add eax, eax
    *(bytes<0>*)<sym> = t573;

    // 0x14128027c: lea edi, [r12 + rsi]
    *(bytes<0>*)<sym> = t574;

    // 0x141280286: and edi, r10d
    *(bytes<0>*)<sym> = t575;

    // 0x141280289: neg eax
    *(bytes<0>*)<sym> = t576;

    // 0x14128028b: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t577;

    // 0x14128028f: add r8d, 0x9c4be
    *(bytes<0>*)<sym> = t578;

    // 0x141280296: and r8d, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x1412802a7: and eax, 0x184e58
    *(bytes<0>*)<sym> = t580;

    // 0x1412802af: cmp edi, esi
    *(bytes<0>*)<sym> = t581;

    // 0x1412802b8: cmp r8d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x1412802bf: add ecx, r9d
    *(bytes<0>*)<sym> = t583;

    // 0x1412802c8: lea edi, [rcx + r14]
    *(bytes<0>*)<sym> = t584;

    // 0x1412802ce: sub edi, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1412802d0: sub edi, r11d
    *(bytes<0>*)<sym> = t586;

    // 0x1412802dc: and esi, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x1412802df: and ebx, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x1412802ed: and r12d, 0x14e190
    *(bytes<0>*)<sym> = t589;

    // 0x1412802f7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t590;

    // 0x141280301: mov edi, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x141280304: mov edx, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x141280307: and edi, r9d
    *(bytes<0>*)<sym> = t593;

    // 0x14128030d: cmp esi, r14d
    *(bytes<0>*)<sym> = t594;

    // 0x141280314: or edi, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x14128031a: cmp ebx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x141280320: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t597;

    // 0x141280324: or eax, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x141280327: neg eax
    *(bytes<0>*)<sym> = t599;

    // 0x14128032b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t600;

    // 0x141280333: add edi, r15d
    *(bytes<0>*)<sym> = t601;

    // 0x141280336: mov esi, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x141280338: and esi, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x14128033b: or esi, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x141280343: add eax, edi
    *(bytes<0>*)<sym> = t605;

    // 0x141280348: sub eax, r12d
    *(bytes<0>*)<sym> = t606;

    // 0x14128034b: sub eax, esi
    *(bytes<0>*)<sym> = t607;

    // 0x14128036f: xor eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t608;

    // 0x141280383: and r15d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x141280386: and r11d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x141280389: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t611;

    // 0x14128039a: cmp r15d, edx
    *(bytes<0>*)<sym> = t612;

    // 0x1412803a4: cmp r11d, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x1412803b0: or esi, r12d
    *(bytes<0>*)<sym> = t614;

    // 0x1412803b3: neg esi
    *(bytes<0>*)<sym> = t615;

    // 0x1412803b5: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t616;

    // 0x1412803c5: movzx eax, cl
    *(bytes<0>*)<sym> = t617;
    *(bytes<0>*)<sym> = t618;

    // 0x14128041f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6965;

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
    *(uint8_t*)0x7fff001fee47 = t619;
    *(uint8_t*)0x7fff001fee46 = t620;
    *(uint8_t*)0x7fff001fee45 = t621;
    *(uint8_t*)0x7fff001fee44 = t622;
    *(uint8_t*)0x7fff001fee43 = t623;
    *(uint8_t*)0x7fff001fee42 = t624;
    *(uint8_t*)0x7fff001fee41 = t625;
    *(uint64_t*)0x7fff001fee40 = v7559;

    // 0x1412805b1: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t626;
    *(uint8_t*)0x7fff001fee4e = t627;
    *(uint8_t*)0x7fff001fee4d = t628;
    *(uint8_t*)0x7fff001fee4c = t629;
    *(uint8_t*)0x7fff001fee4b = t630;
    *(uint8_t*)0x7fff001fee4a = t631;
    *(uint8_t*)0x7fff001fee49 = t632;
    *(uint64_t*)0x7fff001fee48 = v6987;

    // 0x141280622: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t633;
    *(uint8_t*)0x7fff001fee76 = t634;
    *(uint8_t*)0x7fff001fee75 = t635;
    *(uint8_t*)0x7fff001fee74 = t636;
    *(uint8_t*)0x7fff001fee73 = t637;
    *(uint8_t*)0x7fff001fee72 = t638;
    *(uint8_t*)0x7fff001fee71 = t639;
    *(uint64_t*)0x7fff001fee70 = v7708;

    // 0x14128066d: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t640;
    *(uint8_t*)0x7fff001fee8e = t641;
    *(uint8_t*)0x7fff001fee8d = t642;
    *(uint8_t*)0x7fff001fee8c = t643;
    *(uint8_t*)0x7fff001fee8b = t644;
    *(uint8_t*)0x7fff001fee8a = t645;
    *(uint8_t*)0x7fff001fee89 = t646;
    *(uint64_t*)0x7fff001fee88 = v7800;

    // 0x141280689: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t647;
    *(uint8_t*)0x7fff001fee96 = t648;
    *(uint8_t*)0x7fff001fee95 = t649;
    *(uint8_t*)0x7fff001fee94 = t650;
    *(uint8_t*)0x7fff001fee93 = t651;
    *(uint8_t*)0x7fff001fee92 = t652;
    *(uint8_t*)0x7fff001fee91 = t653;
    *(uint64_t*)0x7fff001fee90 = v7835;

    // 0x1412806a5: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t654;
    *(uint8_t*)0x7fff001feece = t655;
    *(uint8_t*)0x7fff001feecd = t656;
    *(uint8_t*)0x7fff001feecc = t657;
    *(uint8_t*)0x7fff001feecb = t658;
    *(uint8_t*)0x7fff001feeca = t659;
    *(uint8_t*)0x7fff001feec9 = t660;
    *(uint64_t*)0x7fff001feec8 = v7870;

    // 0x1412806e2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t661;
    *(uint8_t*)0x7fff001fedfe = t662;
    *(uint8_t*)0x7fff001fedfd = t663;
    *(uint8_t*)0x7fff001fedfc = t664;
    *(uint8_t*)0x7fff001fedfb = t665;
    *(uint8_t*)0x7fff001fedfa = t666;
    *(uint8_t*)0x7fff001fedf9 = t667;
    *(uint64_t*)0x7fff001fedf8 = v7926;

    // 0x1412807de: mov qword ptr [r14 + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = t668;
    *(uint8_t*)0x7fff001feeee = t669;
    *(uint8_t*)0x7fff001feeed = t670;
    *(uint8_t*)0x7fff001feeec = t671;
    *(uint8_t*)0x7fff001feeeb = t672;
    *(uint8_t*)0x7fff001feeea = t673;
    *(uint8_t*)0x7fff001feee9 = t674;
    *(uint64_t*)0x7fff001feee8 = v8166;

    // 0x1412807f5: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t675;
    *(uint8_t*)0x7fff001fef36 = t676;
    *(uint8_t*)0x7fff001fef35 = t677;
    *(uint8_t*)0x7fff001fef34 = t678;
    *(uint8_t*)0x7fff001fef33 = t679;
    *(uint8_t*)0x7fff001fef32 = t680;
    *(uint8_t*)0x7fff001fef31 = t681;
    *(uint64_t*)0x7fff001fef30 = v8215;

    // 0x141280814: mov qword ptr [r14 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t682;
    *(uint8_t*)0x7fff001fef96 = t683;
    *(uint8_t*)0x7fff001fef95 = t684;
    *(uint8_t*)0x7fff001fef94 = t685;
    *(uint8_t*)0x7fff001fef93 = t686;
    *(uint8_t*)0x7fff001fef92 = t687;
    *(uint8_t*)0x7fff001fef91 = t688;
    *(uint64_t*)0x7fff001fef90 = v8250;

    // 0x141280833: mov qword ptr [r14 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t689;
    *(uint8_t*)0x7fff001fef9e = t690;
    *(uint8_t*)0x7fff001fef9d = t691;
    *(uint8_t*)0x7fff001fef9c = t692;
    *(uint8_t*)0x7fff001fef9b = t693;
    *(uint8_t*)0x7fff001fef9a = t694;
    *(uint8_t*)0x7fff001fef99 = t695;
    *(uint64_t*)0x7fff001fef98 = v8287;

    // 0x141280863: mov qword ptr [r14 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t696;
    *(uint8_t*)0x7fff001fefb6 = t697;
    *(uint8_t*)0x7fff001fefb5 = t698;
    *(uint8_t*)0x7fff001fefb4 = t699;
    *(uint8_t*)0x7fff001fefb3 = t700;
    *(uint8_t*)0x7fff001fefb2 = t701;
    *(uint8_t*)0x7fff001fefb1 = t702;
    *(uint64_t*)0x7fff001fefb0 = v8346;

    // 0x1412808a7: mov qword ptr [r14 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t703;
    *(uint8_t*)0x7fff001fefde = t704;
    *(uint8_t*)0x7fff001fefdd = t705;
    *(uint8_t*)0x7fff001fefdc = t706;
    *(uint8_t*)0x7fff001fefdb = t707;
    *(uint8_t*)0x7fff001fefda = t708;
    *(uint8_t*)0x7fff001fefd9 = t709;
    *(uint64_t*)0x7fff001fefd8 = v8411;

    // 0x1412808f7: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t710;
    *(uint8_t*)0x7fff001fefe6 = t711;
    *(uint8_t*)0x7fff001fefe5 = t712;
    *(uint8_t*)0x7fff001fefe4 = t713;
    *(uint8_t*)0x7fff001fefe3 = t714;
    *(uint8_t*)0x7fff001fefe2 = t715;
    *(uint8_t*)0x7fff001fefe1 = t716;
    *(uint64_t*)0x7fff001fefe0 = v8493;

    // 0x14128092b: mov qword ptr [r14 + 0x1a8], r9
    *(uint64_t*)0x7fff001fefe8 = v8546;

    // 0x14040411f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x140404124;

    // 0x14040412c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x140404130;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t717;
    *(uint8_t*)0x7fff001feff6 = t718;
    *(uint8_t*)0x7fff001feff5 = t719;
    *(uint8_t*)0x7fff001feff4 = t720;
    *(uint8_t*)0x7fff001feff3 = t721;
    *(uint8_t*)0x7fff001feff2 = t722;
    *(uint8_t*)0x7fff001feff1 = t723;
    *(uint64_t*)0x7fff001feff0 = v8697;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t724;
    *(uint8_t*)0x7fff001fefee = t725;
    *(uint8_t*)0x7fff001fefed = t726;
    *(uint8_t*)0x7fff001fefec = t727;
    *(uint8_t*)0x7fff001fefeb = t728;
    *(uint8_t*)0x7fff001fefea = t729;
    *(uint8_t*)0x7fff001fefe9 = t730;
    *(uint64_t*)0x7fff001fefe8 = v8705;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v8737;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v8735;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff04f = t745;
    *(uint8_t*)0x7fff001ff04e = t746;
    *(uint8_t*)0x7fff001ff04d = t747;
    *(uint8_t*)0x7fff001ff04c = t748;
    *(uint8_t*)0x7fff001ff04b = t749;
    *(uint8_t*)0x7fff001ff04a = t750;
    *(uint8_t*)0x7fff001ff049 = t751;
    *(uint64_t*)0x7fff001ff048 = v8691;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xfcd37b42069d6c37: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t752;
    *(uint8_t*)0xfcd37b42069d6c37 = t752;

    // 0xfcd37b42069d6c39: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t753;
    *(uint8_t*)0xfcd37b42069d6c37 = t753;

    // 0xfcd37b42069d6c3b: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t754;
    *(uint8_t*)0xfcd37b42069d6c37 = t754;

    // 0xfcd37b42069d6c3d: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t755;
    *(uint8_t*)0xfcd37b42069d6c37 = t755;

    // 0xfcd37b42069d6c3f: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t756;
    *(uint8_t*)0xfcd37b42069d6c37 = t756;

    // 0xfcd37b42069d6c41: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t757;
    *(uint8_t*)0xfcd37b42069d6c37 = t757;

    // 0xfcd37b42069d6c43: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t758;
    *(uint8_t*)0xfcd37b42069d6c37 = t758;

    // 0xfcd37b42069d6c45: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t759;
    *(uint8_t*)0xfcd37b42069d6c37 = t759;

    // 0xfcd37b42069d6c47: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t760;
    *(uint8_t*)0xfcd37b42069d6c37 = t760;

    // 0xfcd37b42069d6c49: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t761;
    *(uint8_t*)0xfcd37b42069d6c37 = t761;

    // 0xfcd37b42069d6c4b: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t762;
    *(uint8_t*)0xfcd37b42069d6c37 = t762;

    // 0xfcd37b42069d6c4d: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t763;
    *(uint8_t*)0xfcd37b42069d6c37 = t763;

    // 0xfcd37b42069d6c4f: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t764;
    *(uint8_t*)0xfcd37b42069d6c37 = t764;

    // 0xfcd37b42069d6c51: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t765;
    *(uint8_t*)0xfcd37b42069d6c37 = t765;

    // 0xfcd37b42069d6c53: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t766;
    *(uint8_t*)0xfcd37b42069d6c37 = t766;

    // 0xfcd37b42069d6c55: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t767;
    *(uint8_t*)0xfcd37b42069d6c37 = t767;

    // 0xfcd37b42069d6c57: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t768;
    *(uint8_t*)0xfcd37b42069d6c37 = t768;

    // 0xfcd37b42069d6c59: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t769;
    *(uint8_t*)0xfcd37b42069d6c37 = t769;

    // 0xfcd37b42069d6c5b: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t770;
    *(uint8_t*)0xfcd37b42069d6c37 = t770;

    // 0xfcd37b42069d6c5d: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t771;
    *(uint8_t*)0xfcd37b42069d6c37 = t771;

    // 0xfcd37b42069d6c5f: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t772;
    *(uint8_t*)0xfcd37b42069d6c37 = t772;

    // 0xfcd37b42069d6c61: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t773;
    *(uint8_t*)0xfcd37b42069d6c37 = t773;

    // 0xfcd37b42069d6c63: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t774;
    *(uint8_t*)0xfcd37b42069d6c37 = t774;

    // 0xfcd37b42069d6c65: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t775;
    *(uint8_t*)0xfcd37b42069d6c37 = t775;

    // 0xfcd37b42069d6c67: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t776;
    *(uint8_t*)0xfcd37b42069d6c37 = t776;

    // 0xfcd37b42069d6c69: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t777;
    *(uint8_t*)0xfcd37b42069d6c37 = t777;

    // 0xfcd37b42069d6c6b: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t778;
    *(uint8_t*)0xfcd37b42069d6c37 = t778;

    // 0xfcd37b42069d6c6d: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t779;
    *(uint8_t*)0xfcd37b42069d6c37 = t779;

    // 0xfcd37b42069d6c6f: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t780;
    *(uint8_t*)0xfcd37b42069d6c37 = t780;

    // 0xfcd37b42069d6c71: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t781;
    *(uint8_t*)0xfcd37b42069d6c37 = t781;

    // 0xfcd37b42069d6c73: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t782;
    *(uint8_t*)0xfcd37b42069d6c37 = t782;

    // 0xfcd37b42069d6c75: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t783;
    *(uint8_t*)0xfcd37b42069d6c37 = t783;

    // 0xfcd37b42069d6c77: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t784;
    *(uint8_t*)0xfcd37b42069d6c37 = t784;

    // 0xfcd37b42069d6c79: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t785;
    *(uint8_t*)0xfcd37b42069d6c37 = t785;

    // 0xfcd37b42069d6c7b: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t786;
    *(uint8_t*)0xfcd37b42069d6c37 = t786;

    // 0xfcd37b42069d6c7d: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t787;
    *(uint8_t*)0xfcd37b42069d6c37 = t787;

    // 0xfcd37b42069d6c7f: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t788;
    *(uint8_t*)0xfcd37b42069d6c37 = t788;

    // 0xfcd37b42069d6c81: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t789;
    *(uint8_t*)0xfcd37b42069d6c37 = t789;

    // 0xfcd37b42069d6c83: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t790;
    *(uint8_t*)0xfcd37b42069d6c37 = t790;

    // 0xfcd37b42069d6c85: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t791;
    *(uint8_t*)0xfcd37b42069d6c37 = t791;

    // 0xfcd37b42069d6c87: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t792;
    *(uint8_t*)0xfcd37b42069d6c37 = t792;

    // 0xfcd37b42069d6c89: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t793;
    *(uint8_t*)0xfcd37b42069d6c37 = t793;

    // 0xfcd37b42069d6c8b: add byte ptr [rax], al
    *(uint8_t*)0xfcd37b42069d6c37 = t794;
    *(uint8_t*)0xfcd37b42069d6c37 = t794;
```
