# Devirtualized pseudocode — chain driver_14049f0af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049f0af` |
| seed | `0xf0c52ce425ed83ec` |
| insns_emulated | `1389` |
| expected_insns | `1173` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1246 |
| raw mem_writes | 1568 |
| stmts after lifting | 2814 |
| constant-only writes before fold | 1410 |
| constant-only writes after fold  | 1410 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 845 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2820 & v2818)
    t2 = (v2805 + v2792)
    t3 = (v2829 & v2818)
    t4 = (v2849 + 0x20)
    t5 = (v2792 >> 0x28)
    t6 = (v2805 >> 0x28)
    t7 = zext<?>(v2873)
    t8 = concat(0x0, (((~(v2891) & ~(v2895)) == 1) ? 0x1 : 0x0))
    t9 = (v2851 & v2818)
   t10 = zext<?>(v2927)
   t11 = (v2928 << 0x28)
   t12 = (v3019 | v2910)
   t13 = (v3114 - v3033)
   t14 = zext<?>(v3628)
   t15 = (v3629 << 0x28)
   t16 = (v3631 + v2831)
   t17 = (v3657 - v3026)
   t18 = (v3659 - v3391)
   t19 = (v3690 - v3638)
   t20 = (v3715 - v3638)
   t21 = (v3717 - v3700)
   t22 = (v3748 + v3750)
   t23 = (v3752 + 0x10)
   t24 = (v3754 & v3762)
   t25 = zext<?>(v3779)
   t26 = (v3780 << 0x28)
   t27 = (v3788 | v3764)
   t28 = (v3884 - v3795)
   t29 = (v3965 - v3886)
   t30 = (v3967 - v3911)
   t31 = (v4280 ^ v4278)
   t32 = (v4282 * v4278)
   t33 = (v4293 >> 0x3c)
   t34 = (v4319 >> 0xa)
   t35 = zext<?>(v4330)
   t36 = (v4323 >> (zext<64>(extract<7:0>(v4295)) & 0x3f))
   t37 = (v4333 ^ v4289)
   t38 = (v4350 * v4278)
   t39 = (v4365 ^ v4363)
   t40 = (v4367 * v4363)
   t41 = (v4378 >> 0x3c)
   t42 = (v4387 >> 0xa)
   t43 = zext<?>(v4398)
   t44 = (v4391 >> (zext<64>(extract<7:0>(v4380)) & 0x3f))
   t45 = (v4401 ^ v4374)
   t46 = (v4408 * v4363)
   t47 = (v4421 ^ v4419)
   t48 = (v4423 * v4419)
   t49 = (v4434 >> 0x3c)
   t50 = (v4443 >> 0xa)
   t51 = zext<?>(v4454)
   t52 = (v4447 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t53 = (v4457 ^ v4430)
   t54 = (v4464 * v4419)
   t55 = (v4471 ^ v4415)
   t56 = (v4482 ^ v4475)
   t57 = (v4493 ^ v4491)
   t58 = (v4495 * v4491)
   t59 = (v4506 >> 0x3c)
   t60 = (v4515 >> 0xa)
   t61 = zext<?>(v4526)
   t62 = (v4519 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t63 = (v4529 ^ v4502)
   t64 = (v4536 * v4491)
   t65 = (v4543 ^ v4415)
   t66 = (v4554 ^ v4547)
   t67 = (v4361 ^ v4415)
   t68 = (v4677 + v4659)
   t69 = (v4556 | v4484)
   t70 = concat(0x0, ((v4699 == 1) ? 0x1 : 0x0))
   t71 = (v4276 ^ v4703)
   t72 = (v4705 * v4703)
   t73 = (v4716 >> 0x3c)
   t74 = (v4725 >> 0xa)
   t75 = zext<?>(v4736)
   t76 = (v4729 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
   t77 = (v4739 ^ v4712)
   t78 = (v4746 * v4703)
   t79 = (v4753 ^ v4415)
   t80 = concat(0x0, ((v4779 == 1) ? 0x1 : 0x0))
   t81 = (v4789 ^ v4785)
   t82 = (v4791 * v4785)
   t83 = (v4802 >> 0x3c)
   t84 = (v4811 >> 0x20)
   t85 = zext<?>(v4824)
   t86 = (v4817 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t87 = zext<?>(v4834)
   t88 = (v4857 ^ v4855)
   t89 = (v4861 * v4855)
   t90 = (v4872 >> 0x3c)
   t91 = (v4881 >> 0x20)
   t92 = zext<?>(v4892)
   t93 = (v4885 >> (zext<64>(extract<7:0>(v4874)) & 0x3f))
   t94 = (v4827 ^ v4798)
   t95 = (v4902 * v4785)
   t96 = (v4895 ^ v4868)
   t97 = (v4913 * v4855)
   t98 = (v4909 ^ v4920)
   t99 = (v4933 ^ v4931)
  t100 = (v4935 * v4931)
  t101 = (v4946 >> 0x3c)
  t102 = (v4955 >> 0x20)
  t103 = zext<?>(v4966)
  t104 = (v4959 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
  t105 = (v4976 ^ v4924)
  t106 = (v4969 ^ v4942)
  t107 = (v4985 * v4931)
  t108 = (v4992 ^ v4920)
  t109 = (v5003 ^ v4996)
  t110 = (v5005 | v4978)
  t111 = (v5021 ^ v5019)
  t112 = (v5023 * v5019)
  t113 = (v5034 >> 0x3c)
  t114 = (v5043 >> 0x20)
  t115 = zext<?>(v5054)
  t116 = (v5047 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
  t117 = (v5057 ^ v5030)
  t118 = (v5064 * v5019)
  t119 = (v5071 ^ v4920)
  t120 = (v5082 ^ v5075)
  t121 = (v4679 * v4842)
  t122 = (v5124 - v5111)
  t123 = (v5084 | v5012)
  t124 = (v5167 + v5165)
  t125 = concat(0x0, ((v5163 == 0) ? 0x1 : 0x0))
  t126 = zext<?>(v5322)
  t127 = (v5147 + v5111)
  t128 = (v5404 - v5411)
  t129 = (v5427 + v5419)
  t130 = zext<?>(v5437)
  t131 = (v5458 ^ v5456)
  t132 = (v5460 * v5456)
  t133 = (v5471 >> 0x3c)
  t134 = (v5499 >> 0x20)
  t135 = zext<?>(v5510)
  t136 = (v5503 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t137 = (v5429 * v5438)
  t138 = (v5520 + v5411)
  t139 = (v5513 ^ v5467)
  t140 = (v5532 * v5456)
  t141 = (v5545 ^ v5543)
  t142 = (v5547 * v5543)
  t143 = (v5558 >> 0x3c)
  t144 = (v5567 >> 0x20)
  t145 = zext<?>(v5578)
  t146 = (v5571 >> (zext<64>(extract<7:0>(v5560)) & 0x3f))
  t147 = (v5581 ^ v5554)
  t148 = (v5588 * v5543)
  t149 = (v5623 - v5524)
  t150 = (v5539 ^ v5595)
  t151 = concat(extract<63:8>(v5524), ((v5680 == 1) ? 0x1 : 0x0))
  t152 = (v5690 ^ v5688)
  t153 = (v5692 * v5688)
  t154 = (v5703 >> 0x3c)
  t155 = (v5712 >> 0x20)
  t156 = zext<?>(v5723)
  t157 = (v5716 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
  t158 = (v5733 + v5735)
  t159 = (v5726 ^ v5699)
  t160 = (v5749 * v5688)
  t161 = (v5756 ^ v5595)
  t162 = concat(0x0, ((v5782 == 1) ? 0x1 : 0x0))
  t163 = (v5801 ^ v5799)
  t164 = (v5803 * v5799)
  t165 = (v5814 >> 0x3c)
  t166 = (v5823 >> 0x20)
  t167 = zext<?>(v5834)
  t168 = (v5827 >> (zext<64>(extract<7:0>(v5816)) & 0x3f))
  t169 = (v5837 ^ v5810)
  t170 = (v5844 * v5799)
  t171 = zext<?>(v5855)
  t172 = concat(extract<63:8>(v5856), (((v5680 == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0)))
  t173 = concat(extract<63:8>(v5856), ((((v5680 == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0)) & 0x1))
  t174 = (v5851 ^ v5595)
  t175 = concat(0x0, ((v5894 == 1) ? 0x1 : 0x0))
  t176 = (v5238 ^ v5905)
  t177 = (v5907 * v5905)
  t178 = (v5918 >> 0x3c)
  t179 = (v5927 >> 0x20)
  t180 = zext<?>(v5938)
  t181 = (v5931 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t182 = (v5948 + v5950)
  t183 = (v5941 ^ v5914)
  t184 = (v5964 * v5905)
  t185 = (v5971 ^ v5595)
  t186 = (v5975 - v5633)
  t187 = (v5982 - v5663)
  t188 = (v6011 * v5199)
  t189 = (v6019 ^ v6017)
  t190 = (v6023 * v6017)
  t191 = (v6034 >> 0x3c)
  t192 = (v6060 >> 0xc)
  t193 = zext<?>(v6071)
  t194 = (v6064 >> (zext<64>(extract<7:0>(v6036)) & 0x3f))
  t195 = (v6081 + v6003)
  t196 = (v6093 ^ v6091)
  t197 = (v6095 * v6091)
  t198 = (v6106 >> 0x3c)
  t199 = (v6115 >> 0xc)
  t200 = zext<?>(v6126)
  t201 = (v6119 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
  t202 = (v6074 ^ v6030)
  t203 = (v6136 * v6017)
  t204 = (v6129 ^ v6102)
  t205 = (v6147 * v6091)
  t206 = zext<?>(v6159)
  t207 = zext<?>(v6162)
  t208 = (v6083 * v6163)
  t209 = (v5990 + v6181)
  t210 = (v6196 + v5524)
  t211 = (v6206 - v6198)
  t212 = (v6154 ^ v6143)
  t213 = concat(0x0, ((v6255 == 1) ? 0x1 : 0x0))
  t214 = (v6274 ^ v6272)
  t215 = (v6278 * v6272)
  t216 = (v6289 >> 0x3c)
  t217 = (v6298 >> 0xc)
  t218 = zext<?>(v6309)
  t219 = (v6302 >> (zext<64>(extract<7:0>(v6291)) & 0x3f))
  t220 = (v6312 ^ v6285)
  t221 = (v6319 * v6272)
  t222 = (v6326 ^ v6143)
  t223 = concat(extract<63:8>(v6021), ((v6345 == 1) ? 0x1 : 0x0))
  t224 = (v6355 ^ v6353)
  t225 = (v6368 * v6353)
  t226 = (v6379 >> 0x3c)
  t227 = (v6388 >> 0xc)
  t228 = zext<?>(v6399)
  t229 = (v6392 >> (zext<64>(extract<7:0>(v6381)) & 0x3f))
  t230 = (v6402 ^ v6375)
  t231 = (v6432 * v6353)
  t232 = zext<?>(v6443)
  t233 = concat(extract<63:8>(v6444), (((v6255 == 1) ? 0x1 : 0x0) & ((v6345 == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v6444), 0x0)
  t235 = (v6439 ^ v6143)
  t236 = concat(0x0, ((v6482 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v6486)
  t238 = (v6498 ^ v6496)
  t239 = (v6500 * v6496)
  t240 = (v6511 >> 0x3c)
  t241 = (v6520 >> 0xc)
  t242 = zext<?>(v6531)
  t243 = (v6524 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t244 = (v6534 ^ v6507)
  t245 = (v6581 * v6496)
  t246 = (v6588 ^ v6143)
  t247 = (v6610 - v5524)
  t248 = (v6612 - v5663)
  t249 = (v6620 - v6181)
  t250 = (v6644 + v6636)
  t251 = (v6198 + v5173)
  t252 = (v6670 + v6662)
  t253 = (v6716 - v6723)
  t254 = (v6733 + v6725)
  t255 = (v6799 | v5134)
  t256 = (v6735 * v6801)
  t257 = (v6924 - v6723)
  t258 = (v7023 + v7014)
  t259 = (v7031 - v6819)
  t260 = (v7047 + v6819)
  t261 = (v7021 + v7051)
  t262 = (v7089 * v7091)
  t263 = -(v7051)
  t264 = (v7110 * v7103)
  t265 = (v7118 + v7059)
  t266 = (v7169 + v7177)
  t267 = (v7179 - v7158)
  t268 = (v7209 * v7181)
  t269 = (v7220 * v7177)
  t270 = (v7222 + v7169)
  t271 = (v7236 - v7158)
  t272 = (v7244 - v7216)
  t273 = (v7264 + v7169)
  t274 = (v7266 - v7158)
  t275 = (v7274 - v7216)
  t276 = (v7216 + v7298)
  t277 = (v7432 | v5646)
  t278 = (v7434 | v5438)
  t279 = (v7169 + v2805)
  t280 = (v7667 - v7158)
  t281 = (v7699 * v7675)
  t282 = (v7706 + v7298)
  t283 = zext<?>(v7753)
  t284 = concat(extract<63:8>(v7754), (((v6482 == 1) ? 0x1 : 0x0) & ((v6345 == 1) ? 0x1 : 0x0)))
  t285 = concat(extract<63:8>(v7754), 0x0)
  t286 = zext<?>(v7822)
  t287 = concat(extract<63:8>(v7823), (((v5894 == 1) ? 0x1 : 0x0) & ((v5680 == 1) ? 0x1 : 0x0)))
  t288 = concat(extract<63:8>(v7823), ((((v5894 == 1) ? 0x1 : 0x0) & ((v5680 == 1) ? 0x1 : 0x0)) & 0x1))
  t289 = zext<?>(v7840)
  t290 = zext<?>(v7845)
  t291 = (v7846 | v7815)
  t292 = zext<?>(v7898)
  t293 = (v7899 | v7853)
  t294 = (v7988 - v7990)
  t295 = (v7992 * v8000)
  t296 = (v7990 + v8002)
  t297 = (v8008 - v8015)
  t298 = (v8031 + v8023)
  t299 = (v8002 + v8052)
  t300 = -(v8056)
  t301 = (v8072 * v7430)
  t302 = (v8043 - v8015)
  t303 = (v8080 - v8052)
  t304 = (v8088 - v8076)
  t305 = (v8104 + v8096)
  t306 = (v8052 + v8015)
  t307 = (v8074 - v8076)
  t308 = (v8114 + v8076)
  t309 = (v8266 + v4659)
  t310 = (v8268 * v8276)
  t311 = (v8282 - v8278)
  t312 = (v8296 - v8278)
  t313 = (v8316 + v8314)
  t314 = (v8278 + v5173)
  t315 = (v8342 + v8334)
  t316 = (v8375 * v8276)
  t317 = (v8381 * v8276)
  t318 = (v8387 + v8383)
  t319 = (v8389 * v8000)
  t320 = (v8383 - v8397)
  t321 = (v8409 + v8401)
  t322 = (v8401 - v8419)
  t323 = (v8431 + v8423)
  t324 = (v8433 * v7430)
  t325 = (v8423 - v8441)
  t326 = (v8453 + v8445)
  t327 = (v8475 + v8467)
  t328 = (v8377 + v4205)
  t329 = (v8489 + v8397)
  t330 = (v8497 + v8419)
  t331 = (v8505 + v8441)
  t332 = (v8537 + v8529)
  t333 = (v8539 + v6693)
  t334 = (v8725 * v8723)
  t335 = (v8731 >> 0x20)
  t336 = (v8740 >> 0x3c)
  t337 = (v8733 >> (zext<64>(extract<7:0>(v8742)) & 0x3f))
  t338 = (v8749 ^ v8727)
  t339 = (v8756 * v8723)
  t340 = (v8763 ^ v8639)
  t341 = (v8787 * v8767)
  t342 = (v8793 ^ v8639)
  t343 = (v8795 ^ v8789)
  t344 = (v8767 * v8721)
  t345 = (v8813 - v8809)
  t346 = (v8945 * v8943)
  t347 = (v8951 >> 0x20)
  t348 = (v8960 >> 0x3c)
  t349 = (v8953 >> (zext<64>(extract<7:0>(v8962)) & 0x3f))
  t350 = (v8969 ^ v8947)
  t351 = (v8978 * v8943)
  t352 = (v8985 ^ v8941)
  t353 = (v8976 * v8989)
  t354 = -(v8996)
  t355 = zext<?>(v9012)
  t356 = zext<?>(v9019)
  t357 = (v9036 * v8989)
  t358 = -(v9038)
  t359 = (v9054 * v8989)
  t360 = -(v9056)
  t361 = (v9072 * v8989)
  t362 = (v9078 ^ v8941)
  t363 = (v9080 ^ v9074)
  t364 = (v9110 * v8989)
  t365 = (v9116 - v9112)
  t366 = (v9200 * v9198)
  t367 = (v9206 >> 0x20)
  t368 = (v9215 >> 0x3c)
  t369 = (v9208 >> (zext<64>(extract<7:0>(v9217)) & 0x3f))
  t370 = (v9224 ^ v9202)
  t371 = (v9233 * v9198)
  t372 = (v9240 ^ v9194)
  t373 = (v9265 * v9244)
  t374 = -(v9267)
  t375 = (v9283 * v9244)
  t376 = (v9289 ^ v9194)
  t377 = (v9291 ^ v9285)
  t378 = (v9305 * v9244)
  t379 = (v9311 - v9307)
  t380 = (v9377 * v9375)
  t381 = (v9383 >> 0x20)
  t382 = (v9392 >> 0x3c)
  t383 = (v9385 >> (zext<64>(extract<7:0>(v9394)) & 0x3f))
  t384 = (v9401 ^ v9379)
  t385 = (v9408 * v9375)
  t386 = (v9415 ^ v9373)
  t387 = (v9426 * v9419)
  t388 = (v9432 ^ v9428)
  t389 = (v9441 * v9419)
  t390 = (v9447 ^ v9443)
  t391 = (v9456 * v9419)
  t392 = (v9462 ^ v9458)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2055)
  t443 = extract<55:48>(v2055)
  t444 = extract<47:40>(v2055)
  t445 = extract<39:32>(v2055)
  t446 = extract<31:24>(v2055)
  t447 = extract<23:16>(v2055)
  t448 = extract<15:8>(v2055)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2403)
  t457 = extract<55:48>(v2403)
  t458 = extract<47:40>(v2403)
  t459 = extract<39:32>(v2403)
  t460 = extract<31:24>(v2403)
  t461 = extract<23:16>(v2403)
  t462 = extract<15:8>(v2403)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v2792)
  t478 = extract<55:48>(v2792)
  t479 = extract<47:40>(v2792)
  t480 = extract<39:32>(v2792)
  t481 = extract<31:24>(v2792)
  t482 = extract<23:16>(v2792)
  t483 = extract<15:8>(v2792)
  t484 = extract<63:56>(v2805)
  t485 = extract<55:48>(v2805)
  t486 = extract<47:40>(v2805)
  t487 = extract<39:32>(v2805)
  t488 = extract<31:24>(v2805)
  t489 = extract<23:16>(v2805)
  t490 = extract<15:8>(v2805)
  t491 = extract<63:56>(v2831)
  t492 = extract<55:48>(v2831)
  t493 = extract<47:40>(v2831)
  t494 = extract<39:32>(v2831)
  t495 = extract<31:24>(v2831)
  t496 = extract<23:16>(v2831)
  t497 = extract<15:8>(v2831)
  t498 = (extract<31:0>(v2866) + extract<31:0>(v2859))
  t499 = (v2822 - v2831)
  t500 = (v2910 - 0x20)
  t501 = ((v2873 + extract<31:0>(v2897)) + zext<?>(v2919))
  t502 = extract<63:56>(v3026)
  t503 = extract<55:48>(v3026)
  t504 = extract<47:40>(v3026)
  t505 = extract<39:32>(v3026)
  t506 = extract<31:24>(v3026)
  t507 = extract<23:16>(v3026)
  t508 = extract<15:8>(v3026)
  t509 = extract<63:56>(v3391)
  t510 = extract<55:48>(v3391)
  t511 = extract<47:40>(v3391)
  t512 = extract<39:32>(v3391)
  t513 = extract<31:24>(v3391)
  t514 = extract<23:16>(v3391)
  t515 = extract<15:8>(v3391)
  t516 = extract<31:0>((v2874 + v3626))
  t517 = extract<63:56>(v3638)
  t518 = extract<55:48>(v3638)
  t519 = extract<47:40>(v3638)
  t520 = extract<39:32>(v3638)
  t521 = extract<31:24>(v3638)
  t522 = extract<23:16>(v3638)
  t523 = extract<15:8>(v3638)
  t524 = extract<63:56>(v3675)
  t525 = extract<55:48>(v3675)
  t526 = extract<47:40>(v3675)
  t527 = extract<39:32>(v3675)
  t528 = extract<31:24>(v3675)
  t529 = extract<23:16>(v3675)
  t530 = extract<15:8>(v3675)
  t531 = extract<63:56>(v3700)
  t532 = extract<55:48>(v3700)
  t533 = extract<47:40>(v3700)
  t534 = extract<39:32>(v3700)
  t535 = extract<31:24>(v3700)
  t536 = extract<23:16>(v3700)
  t537 = extract<15:8>(v3700)
  t538 = extract<63:56>(v3733)
  t539 = extract<55:48>(v3733)
  t540 = extract<47:40>(v3733)
  t541 = extract<39:32>(v3733)
  t542 = extract<31:24>(v3733)
  t543 = extract<23:16>(v3733)
  t544 = extract<15:8>(v3733)
  t545 = (v3764 - 0x10)
  t546 = ((v2873 + extract<31:0>(v3626)) + zext<?>(v3773))
  t547 = extract<63:56>(v3795)
  t548 = extract<55:48>(v3795)
  t549 = extract<47:40>(v3795)
  t550 = extract<39:32>(v3795)
  t551 = extract<31:24>(v3795)
  t552 = extract<23:16>(v3795)
  t553 = extract<15:8>(v3795)
  t554 = extract<63:56>(v3907)
  t555 = extract<55:48>(v3907)
  t556 = extract<47:40>(v3907)
  t557 = extract<39:32>(v3907)
  t558 = extract<31:24>(v3907)
  t559 = extract<23:16>(v3907)
  t560 = extract<15:8>(v3907)
  t561 = extract<63:56>(v3983)
  t562 = extract<55:48>(v3983)
  t563 = extract<47:40>(v3983)
  t564 = extract<39:32>(v3983)
  t565 = extract<31:24>(v3983)
  t566 = extract<23:16>(v3983)
  t567 = extract<15:8>(v3983)
  t568 = extract<31:0>(v4295)
  t569 = extract<31:0>(v4380)
  t570 = extract<31:0>(v4436)
  t571 = extract<31:0>(v4508)
  t572 = extract<63:56>(v4659)
  t573 = extract<55:48>(v4659)
  t574 = extract<47:40>(v4659)
  t575 = extract<39:32>(v4659)
  t576 = extract<31:24>(v4659)
  t577 = extract<23:16>(v4659)
  t578 = extract<15:8>(v4659)
  t579 = extract<31:0>(v4718)
  t580 = (v4757 - v4764)
  t581 = extract<31:0>(v4804)
  t582 = (extract<31:0>(v4783) & extract<31:0>(v4701))
  t583 = extract<63:56>(v4835)
  t584 = extract<55:48>(v4835)
  t585 = extract<47:40>(v4835)
  t586 = extract<39:32>(v4835)
  t587 = extract<31:24>(v4834)
  t588 = extract<23:16>(v4834)
  t589 = extract<15:8>(v4834)
  t590 = extract<31:0>(v4874)
  t591 = extract<31:0>(v4948)
  t592 = extract<31:0>(v5036)
  t593 = extract<63:56>(v5186)
  t594 = extract<55:48>(v5186)
  t595 = extract<47:40>(v5186)
  t596 = extract<39:32>(v5186)
  t597 = extract<31:24>(v5186)
  t598 = extract<23:16>(v5186)
  t599 = extract<15:8>(v5186)
  t600 = extract<63:56>(v5199)
  t601 = extract<55:48>(v5199)
  t602 = extract<47:40>(v5199)
  t603 = extract<39:32>(v5199)
  t604 = extract<31:24>(v5199)
  t605 = extract<23:16>(v5199)
  t606 = extract<15:8>(v5199)
  t607 = extract<63:56>(v5266)
  t608 = extract<55:48>(v5266)
  t609 = extract<47:40>(v5266)
  t610 = extract<39:32>(v5266)
  t611 = extract<31:24>(v5266)
  t612 = extract<23:16>(v5266)
  t613 = extract<15:8>(v5266)
  t614 = extract<31:0>(v5320)
  t615 = (0x1 & v5322)
  t616 = extract<63:56>(v5438)
  t617 = extract<55:48>(v5438)
  t618 = extract<47:40>(v5438)
  t619 = extract<39:32>(v5438)
  t620 = extract<31:24>(v5437)
  t621 = extract<23:16>(v5437)
  t622 = extract<15:8>(v5437)
  t623 = extract<31:0>(v5473)
  t624 = extract<31:0>(v5560)
  t625 = extract<63:56>(v5524)
  t626 = extract<55:48>(v5524)
  t627 = extract<47:40>(v5524)
  t628 = extract<39:32>(v5524)
  t629 = extract<31:24>(v5524)
  t630 = extract<23:16>(v5524)
  t631 = extract<15:8>(v5524)
  t632 = (v5665 - v5672)
  t633 = ((v5680 == 1) ? 0x1 : 0x0)
  t634 = extract<31:0>(v5705)
  t635 = (v5760 - v5767)
  t636 = extract<31:0>(v5816)
  t637 = extract<31:0>(v5682)
  t638 = (v5872 - v5879)
  t639 = extract<31:0>(v5896)
  t640 = extract<31:0>(v5920)
  t641 = extract<63:56>(v5663)
  t642 = extract<55:48>(v5663)
  t643 = extract<47:40>(v5663)
  t644 = extract<39:32>(v5663)
  t645 = extract<31:24>(v5663)
  t646 = extract<23:16>(v5663)
  t647 = extract<15:8>(v5663)
  t648 = extract<31:0>(v6036)
  t649 = extract<31:0>(v6108)
  t650 = ((((v5680 == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0)) & 0x1)
  t651 = zext<?>(v6158)
  t652 = (v6159 & extract<31:0>(v5896))
  t653 = extract<63:56>(v6163)
  t654 = extract<55:48>(v6163)
  t655 = extract<47:40>(v6163)
  t656 = extract<39:32>(v6163)
  t657 = extract<31:24>(v6162)
  t658 = extract<23:16>(v6162)
  t659 = extract<15:8>(v6162)
  t660 = (v6233 - v6240)
  t661 = extract<31:0>(v6291)
  t662 = (v6330 - v6337)
  t663 = extract<63:56>(v6276)
  t664 = extract<55:48>(v6276)
  t665 = extract<47:40>(v6276)
  t666 = extract<39:32>(v6276)
  t667 = extract<31:24>(v6276)
  t668 = extract<23:16>(v6276)
  t669 = extract<15:8>(v6276)
  t670 = extract<31:0>(v6381)
  t671 = extract<31:0>(v6259)
  t672 = (v6460 - v6467)
  t673 = extract<31:0>(v6484)
  t674 = extract<31:0>(v6513)
  t675 = extract<63:56>(v6592)
  t676 = extract<55:48>(v6592)
  t677 = extract<47:40>(v6592)
  t678 = extract<39:32>(v6592)
  t679 = extract<31:24>(v6592)
  t680 = extract<23:16>(v6592)
  t681 = extract<15:8>(v6592)
  t682 = extract<63:56>(v6693)
  t683 = extract<55:48>(v6693)
  t684 = extract<47:40>(v6693)
  t685 = extract<39:32>(v6693)
  t686 = extract<31:24>(v6693)
  t687 = extract<23:16>(v6693)
  t688 = extract<15:8>(v6693)
  t689 = extract<63:56>(v6801)
  t690 = extract<55:48>(v6801)
  t691 = extract<47:40>(v6801)
  t692 = extract<39:32>(v6801)
  t693 = extract<31:24>(v6801)
  t694 = extract<23:16>(v6801)
  t695 = extract<15:8>(v6801)
  t696 = extract<63:56>(v7132)
  t697 = extract<55:48>(v7132)
  t698 = extract<47:40>(v7132)
  t699 = extract<39:32>(v7132)
  t700 = extract<31:24>(v7132)
  t701 = extract<23:16>(v7132)
  t702 = extract<15:8>(v7132)
  t703 = extract<63:56>(v7122)
  t704 = extract<55:48>(v7122)
  t705 = extract<47:40>(v7122)
  t706 = extract<39:32>(v7122)
  t707 = extract<31:24>(v7122)
  t708 = extract<23:16>(v7122)
  t709 = extract<15:8>(v7122)
  t710 = extract<63:56>(v7326)
  t711 = extract<55:48>(v7326)
  t712 = extract<47:40>(v7326)
  t713 = extract<39:32>(v7326)
  t714 = extract<31:24>(v7326)
  t715 = extract<23:16>(v7326)
  t716 = extract<15:8>(v7326)
  t717 = extract<63:56>(v7345)
  t718 = extract<55:48>(v7345)
  t719 = extract<47:40>(v7345)
  t720 = extract<39:32>(v7345)
  t721 = extract<31:24>(v7345)
  t722 = extract<23:16>(v7345)
  t723 = extract<15:8>(v7345)
  t724 = ((((v5894 == 1) ? 0x1 : 0x0) & ((v5680 == 1) ? 0x1 : 0x0)) & 0x1)
  t725 = zext<?>(v7839)
  t726 = (extract<31:0>(v7843) & v7840)
  t727 = (0x1 & extract<31:0>(v5320))
  t728 = extract<63:56>(v7710)
  t729 = extract<55:48>(v7710)
  t730 = extract<47:40>(v7710)
  t731 = extract<39:32>(v7710)
  t732 = extract<31:24>(v7710)
  t733 = extract<23:16>(v7710)
  t734 = extract<15:8>(v7710)
  t735 = extract<63:56>(v8162)
  t736 = extract<55:48>(v8162)
  t737 = extract<47:40>(v8162)
  t738 = extract<39:32>(v8162)
  t739 = extract<31:24>(v8162)
  t740 = extract<23:16>(v8162)
  t741 = extract<15:8>(v8162)
  t742 = extract<63:56>(v8356)
  t743 = extract<55:48>(v8356)
  t744 = extract<47:40>(v8356)
  t745 = extract<39:32>(v8356)
  t746 = extract<31:24>(v8356)
  t747 = extract<23:16>(v8356)
  t748 = extract<15:8>(v8356)
  t749 = extract<63:56>(v8595)
  t750 = extract<55:48>(v8595)
  t751 = extract<47:40>(v8595)
  t752 = extract<39:32>(v8595)
  t753 = extract<31:24>(v8595)
  t754 = extract<23:16>(v8595)
  t755 = extract<15:8>(v8595)
  t756 = extract<63:56>(v8603)
  t757 = extract<55:48>(v8603)
  t758 = extract<47:40>(v8603)
  t759 = extract<39:32>(v8603)
  t760 = extract<31:24>(v8603)
  t761 = extract<23:16>(v8603)
  t762 = extract<15:8>(v8603)
  t763 = extract<63:56>(v8635)
  t764 = extract<55:48>(v8635)
  t765 = extract<47:40>(v8635)
  t766 = extract<39:32>(v8635)
  t767 = extract<31:24>(v8635)
  t768 = extract<23:16>(v8635)
  t769 = extract<15:8>(v8635)
  t770 = extract<63:56>(v8633)
  t771 = extract<55:48>(v8633)
  t772 = extract<47:40>(v8633)
  t773 = extract<39:32>(v8633)
  t774 = extract<31:24>(v8633)
  t775 = extract<23:16>(v8633)
  t776 = extract<15:8>(v8633)
  t777 = extract<63:56>(v8719)
  t778 = extract<55:48>(v8719)
  t779 = extract<47:40>(v8719)
  t780 = extract<39:32>(v8719)
  t781 = extract<31:24>(v8719)
  t782 = extract<23:16>(v8719)
  t783 = extract<15:8>(v8719)
  t784 = extract<63:56>(v8619)
  t785 = extract<55:48>(v8619)
  t786 = extract<47:40>(v8619)
  t787 = extract<39:32>(v8619)
  t788 = extract<31:24>(v8619)
  t789 = extract<23:16>(v8619)
  t790 = extract<15:8>(v8619)
  t791 = extract<63:56>(v8617)
  t792 = extract<55:48>(v8617)
  t793 = extract<47:40>(v8617)
  t794 = extract<39:32>(v8617)
  t795 = extract<31:24>(v8617)
  t796 = extract<23:16>(v8617)
  t797 = extract<15:8>(v8617)
  t798 = extract<63:56>(v8717)
  t799 = extract<55:48>(v8717)
  t800 = extract<47:40>(v8717)
  t801 = extract<39:32>(v8717)
  t802 = extract<31:24>(v8717)
  t803 = extract<23:16>(v8717)
  t804 = extract<15:8>(v8717)
  t805 = extract<63:56>(v8802)
  t806 = extract<55:48>(v8802)
  t807 = extract<47:40>(v8802)
  t808 = extract<39:32>(v8802)
  t809 = extract<31:24>(v8802)
  t810 = extract<23:16>(v8802)
  t811 = extract<15:8>(v8802)
  t812 = extract<63:56>(v8625)
  t813 = extract<55:48>(v8625)
  t814 = extract<47:40>(v8625)
  t815 = extract<39:32>(v8625)
  t816 = extract<31:24>(v8625)
  t817 = extract<23:16>(v8625)
  t818 = extract<15:8>(v8625)
  t819 = extract<63:56>(v8809)
  t820 = extract<55:48>(v8809)
  t821 = extract<47:40>(v8809)
  t822 = extract<39:32>(v8809)
  t823 = extract<31:24>(v8809)
  t824 = extract<23:16>(v8809)
  t825 = extract<15:8>(v8809)
  t826 = (extract<31:0>(v8989) * 0xcdddc476)
  t827 = (v9012 ^ 0xffffffff)
  t828 = (v9019 - 0xe2eaae55)
  t829 = extract<63:56>(v9002)
  t830 = extract<55:48>(v9002)
  t831 = extract<47:40>(v9002)
  t832 = extract<39:32>(v9002)
  t833 = extract<31:24>(v9002)
  t834 = extract<23:16>(v9002)
  t835 = extract<15:8>(v9002)
  t836 = extract<63:56>(v8941)
  t837 = extract<55:48>(v8941)
  t838 = extract<47:40>(v8941)
  t839 = extract<39:32>(v8941)
  t840 = extract<31:24>(v8941)
  t841 = extract<23:16>(v8941)
  t842 = extract<15:8>(v8941)
  t843 = extract<63:56>(v9013)
  t844 = extract<55:48>(v9013)
  t845 = extract<47:40>(v9013)
  t846 = extract<39:32>(v9013)
  t847 = extract<31:24>(v9012)
  t848 = extract<23:16>(v9012)
  t849 = extract<15:8>(v9012)
  t850 = extract<63:56>(v9194)
  t851 = extract<55:48>(v9194)
  t852 = extract<47:40>(v9194)
  t853 = extract<39:32>(v9194)
  t854 = extract<31:24>(v9194)
  t855 = extract<23:16>(v9194)
  t856 = extract<15:8>(v9194)
  t857 = extract<63:56>(v9244)
  t858 = extract<55:48>(v9244)
  t859 = extract<47:40>(v9244)
  t860 = extract<39:32>(v9244)
  t861 = extract<31:24>(v9244)
  t862 = extract<23:16>(v9244)
  t863 = extract<15:8>(v9244)
  t864 = (v9449 & v9434)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab74aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414327f5: mov rbp, rsp
    rbp = v2770;

    // 0x1414327ff: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14143280b: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x141432824: mov rcx, rdx
    rcx = v2792;

    // 0x141432827: and rcx, r8
    rcx = t1;

    // 0x14143282a: lea rsi, [r11 + rdx]
    rsi = t2;

    // 0x14143282e: and rsi, r8
    rsi = t3;

    // 0x141432835: lea rax, [r11 + rdx]
    rax = t2;

    // 0x141432839: add rax, 0x20
    rax = t4;

    // 0x14143283d: shr rdx, 0x28
    rdx = t5;

    // 0x141432841: shr r11, 0x28
    r11 = t6;

    // 0x141432845: add r11d, edx
    r11 = t7;

    // 0x14143284d: seta dl
    rdx = t8;

    // 0x141432854: and rax, r8
    rax = t9;

    // 0x14143285b: mov r8d, r11d
    r8 = t7;

    // 0x14143285e: adc r8d, edx
    r8 = t10;

    // 0x141432865: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141432881: mov r14, rcx
    r14 = v2960;

    // 0x141432884: mov rsi, rcx
    rsi = v2960;

    // 0x141432887: xor r14, rbx
    r14 = v2962;

    // 0x14143288e: mov rdx, r14
    rdx = v2975;

    // 0x141432895: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1414328a4: mov r9, r14
    r9 = v2975;

    // 0x1414328b2: shl r8, 0x28
    r8 = t11;

    // 0x1414328b6: or r8, rax
    r8 = t12;

    // 0x1414328b9: mov r15, r8
    r15 = v3026;

    // 0x1414328d1: mov rbx, rsi
    rbx = v2966;

    // 0x1414328d4: xor rbx, rax
    rbx = v3057;

    // 0x1414328db: mov rdx, rbx
    rdx = v3068;

    // 0x1414328e2: mov r8, rbx
    r8 = v3068;

    // 0x1414328fe: mov r10, rcx
    r10 = v3112;

    // 0x141432901: mov r13, rcx
    r13 = v3112;

    // 0x141432904: sub r10, r15
    r10 = t13;

    // 0x14143290a: mov r14, r8
    r14 = v3108;

    // 0x141432932: mov r9, rsi
    r9 = v2966;

    // 0x141432935: mov r15, rsi
    r15 = v2966;

    // 0x14143293c: xor r9, rax
    r9 = v3163;

    // 0x141432943: mov rdx, r9
    rdx = v3187;

    // 0x14143294a: mov rbx, r9
    rbx = v3187;

    // 0x141432991: mov r9, r15
    r9 = v3167;

    // 0x141432994: xor r9, rsi
    r9 = v3281;

    // 0x14143299b: mov rdx, r9
    rdx = v3292;

    // 0x1414329a2: mov rbx, r9
    rbx = v3292;

    // 0x1414329e0: mov r12, r10
    r12 = v3118;

    // 0x1414329e3: imul r12, r14
    r12 = v3389;

    // 0x141432a57: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x141432a5b: mov rdi, qword ptr [rax + 0xa8]
    rdi = v2315;

    // 0x141432a62: mov r10, r13
    r10 = v3116;

    // 0x141432a65: mov rax, r13
    rax = v3116;

    // 0x141432a7c: imul rbx, r14
    rbx = v3542;

    // 0x141432a87: mov rdx, r13
    rdx = v3548;

    // 0x141432aa0: imul r15, rbx
    r15 = v3568;

    // 0x141432aab: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2897;

    // 0x141432aaf: lea esi, [r11 + rcx]
    rsi = t14;

    // 0x141432ab3: shl rsi, 0x28
    rsi = t15;

    // 0x141432ab7: add rsi, qword ptr [rbp - 0x60]
    rsi = t16;

    // 0x141432abf: mov r8, r13
    r8 = v3548;

    // 0x141432ac2: sub r8, qword ptr [rbp - 0x18]
    r8 = t17;

    // 0x141432ac6: sub r8, r12
    r8 = t18;

    // 0x141432ac9: imul r8, rbx
    r8 = v3667;

    // 0x141432ad4: mov r8, r10
    r8 = v3520;

    // 0x141432ad7: sub r8, rsi
    r8 = t19;

    // 0x141432ada: imul r8, r14
    r8 = v3692;

    // 0x141432ae2: mov r15, r13
    r15 = v3548;

    // 0x141432ae5: sub r15, rsi
    r15 = t20;

    // 0x141432ae8: sub r15, r8
    r15 = t21;

    // 0x141432aeb: imul r15, rbx
    r15 = v3725;

    // 0x141432af3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2805;

    // 0x141432afa: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x141432afe: lea r15, [rsi + r8]
    r15 = t22;

    // 0x141432b02: add r15, 0x10
    r15 = t23;

    // 0x141432b10: and r15, rsi
    r15 = t24;

    // 0x141432b17: adc r11d, ecx
    r11 = t25;

    // 0x141432b1a: shl r11, 0x28
    r11 = t26;

    // 0x141432b1e: or r11, r15
    r11 = t27;

    // 0x141432b2b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2988;

    // 0x141432b46: imul r15, r14
    r15 = v3823;

    // 0x141432b56: imul rsi, rbx
    rsi = v3837;

    // 0x141432b64: mov rsi, r10
    rsi = v3520;

    // 0x141432b67: mov r10, r11
    r10 = v3795;

    // 0x141432b71: sub rsi, r11
    rsi = t28;

    // 0x141432b74: imul rsi, r14
    rsi = v3899;

    // 0x141432b78: mov r11, rsi
    r11 = v3907;

    // 0x141432b8f: mov r15, rcx
    r15 = v3804;

    // 0x141432ba2: imul rax, r14
    rax = v3945;

    // 0x141432ba9: mov rcx, r13
    rcx = v3548;

    // 0x141432bac: sub rcx, r10
    rcx = t29;

    // 0x141432baf: sub rcx, r11
    rcx = t30;

    // 0x141432bb2: imul rcx, rbx
    rcx = v3975;

    // 0x141432bc0: imul rsi, rbx
    rsi = v3998;

    // 0x141432bdb: mov rax, rdi
    rax = v3518;

    // 0x141432beb: mov r14, r15
    r14 = v3933;

    // 0x141432c01: imul rdx, qword ptr [rbp - 0xd8]
    rdx = v4087;

    // 0x141432c29: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3437;

    // 0x141432c30: imul r8, r10
    r8 = v4126;

    // 0x141432c75: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x141432c79: mov rdx, qword ptr [rdi + 0xc0]
    rdx = v2390;

    // 0x141432c97: imul rsi, r10
    rsi = v4195;

    // 0x141432cb5: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x141432cc3: mov r12, rax
    r12 = v4276;

    // 0x141432cc6: xor r12, r15
    r12 = t31;

    // 0x141432cc9: imul r12, r15
    r12 = t32;

    // 0x141432ccd: mov rsi, r12
    rsi = v4289;

    // 0x141432cd0: shr rsi, 0x3c
    rsi = t33;

    // 0x141432cdd: mov rdi, r12
    rdi = v4289;

    // 0x141432ce2: shr rdi, cl
    rdi = t34;

    // 0x141432ce5: mov ecx, esi
    rcx = t35;

    // 0x141432ce7: shr rdi, cl
    rdi = t36;

    // 0x141432cf7: xor rdi, r12
    rdi = t37;

    // 0x141432cfa: imul rdi, r15
    rdi = t38;

    // 0x141432cfe: mov r11, rdi
    r11 = v4357;

    // 0x141432d0b: mov r12, rax
    r12 = v4276;

    // 0x141432d0e: xor r12, rbx
    r12 = t39;

    // 0x141432d11: imul r12, rbx
    r12 = t40;

    // 0x141432d15: mov rsi, r12
    rsi = v4374;

    // 0x141432d18: shr rsi, 0x3c
    rsi = t41;

    // 0x141432d1c: mov r15, r12
    r15 = v4374;

    // 0x141432d21: shr r15, cl
    r15 = t42;

    // 0x141432d24: mov ecx, esi
    rcx = t43;

    // 0x141432d26: shr r15, cl
    r15 = t44;

    // 0x141432d29: xor r15, r12
    r15 = t45;

    // 0x141432d2c: imul r15, rbx
    r15 = t46;

    // 0x141432d3a: mov r12, rax
    r12 = v4276;

    // 0x141432d3d: xor r12, rbx
    r12 = t47;

    // 0x141432d40: imul r12, rbx
    r12 = t48;

    // 0x141432d44: mov rsi, r12
    rsi = v4430;

    // 0x141432d47: shr rsi, 0x3c
    rsi = t49;

    // 0x141432d4b: mov r13, r12
    r13 = v4430;

    // 0x141432d50: shr r13, cl
    r13 = t50;

    // 0x141432d53: mov ecx, esi
    rcx = t51;

    // 0x141432d55: shr r13, cl
    r13 = t52;

    // 0x141432d58: xor r13, r12
    r13 = t53;

    // 0x141432d5b: imul r13, rbx
    r13 = t54;

    // 0x141432d5f: xor r13, r15
    r13 = t55;

    // 0x141432d6c: xor r12, r13
    r12 = t56;

    // 0x141432d79: mov rsi, rax
    rsi = v4276;

    // 0x141432d7c: xor rsi, rdi
    rsi = t57;

    // 0x141432d7f: imul rsi, rdi
    rsi = t58;

    // 0x141432d83: mov rbx, rsi
    rbx = v4502;

    // 0x141432d86: shr rbx, 0x3c
    rbx = t59;

    // 0x141432d8a: mov r13, rsi
    r13 = v4502;

    // 0x141432d8f: shr r13, cl
    r13 = t60;

    // 0x141432d92: mov ecx, ebx
    rcx = t61;

    // 0x141432d94: shr r13, cl
    r13 = t62;

    // 0x141432d97: xor r13, rsi
    r13 = t63;

    // 0x141432d9a: imul r13, rdi
    r13 = t64;

    // 0x141432d9e: xor r13, r15
    r13 = t65;

    // 0x141432dab: xor rcx, r13
    rcx = t66;

    // 0x141432de0: mov r9, r14
    r9 = v4068;

    // 0x141432df5: xor r11, r15
    r11 = t67;

    // 0x141432e09: add rbx, r11
    rbx = t68;

    // 0x141432e0f: or rcx, r12
    rcx = t69;

    // 0x141432e12: sete r13b
    r13 = t70;

    // 0x141432e20: xor rax, rdi
    rax = t71;

    // 0x141432e23: imul rax, rdi
    rax = t72;

    // 0x141432e27: mov rsi, rax
    rsi = v4712;

    // 0x141432e2a: shr rsi, 0x3c
    rsi = t73;

    // 0x141432e2e: mov r12, rax
    r12 = v4712;

    // 0x141432e33: shr r12, cl
    r12 = t74;

    // 0x141432e36: mov ecx, esi
    rcx = t75;

    // 0x141432e38: shr r12, cl
    r12 = t76;

    // 0x141432e3b: xor r12, rax
    r12 = t77;

    // 0x141432e3e: imul r12, rdi
    r12 = t78;

    // 0x141432e42: xor r12, r15
    r12 = t79;

    // 0x141432e54: sete cl
    rcx = t80;

    // 0x141432e57: mov rdi, rcx
    rdi = v4781;

    // 0x141432e64: mov rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x141432e68: mov r12, rax
    r12 = v4787;

    // 0x141432e6b: xor r12, r15
    r12 = t81;

    // 0x141432e6e: imul r12, r15
    r12 = t82;

    // 0x141432e72: mov rdx, r12
    rdx = v4798;

    // 0x141432e75: shr rdx, 0x3c
    rdx = t83;

    // 0x141432e79: mov rsi, r12
    rsi = v4798;

    // 0x141432e86: shr rsi, cl
    rsi = t84;

    // 0x141432e89: mov ecx, edx
    rcx = t85;

    // 0x141432e8b: shr rsi, cl
    rsi = t86;

    // 0x141432e8e: and edi, r13d
    rdi = t87;

    // 0x141432e91: mov r8, rdi
    r8 = v4835;

    // 0x141432ea2: mov r13, rax
    r13 = v4787;

    // 0x141432ea5: mov r11, rax
    r11 = v4787;

    // 0x141432ea8: xor r13, rdi
    r13 = t88;

    // 0x141432eab: imul r13, rdi
    r13 = t89;

    // 0x141432eaf: mov rdx, r13
    rdx = v4868;

    // 0x141432eb2: shr rdx, 0x3c
    rdx = t90;

    // 0x141432eb6: mov rax, r13
    rax = v4868;

    // 0x141432ebc: shr rax, cl
    rax = t91;

    // 0x141432ebf: mov ecx, edx
    rcx = t92;

    // 0x141432ec1: shr rax, cl
    rax = t93;

    // 0x141432ec4: xor rsi, r12
    rsi = t94;

    // 0x141432ec7: imul rsi, r15
    rsi = t95;

    // 0x141432ecb: xor rax, r13
    rax = t96;

    // 0x141432ece: imul rax, rdi
    rax = t97;

    // 0x141432ed2: xor rsi, rax
    rsi = t98;

    // 0x141432edf: mov r15, r11
    r15 = v4859;

    // 0x141432ee2: xor r15, rdi
    r15 = t99;

    // 0x141432ee5: imul r15, rdi
    r15 = t100;

    // 0x141432ee9: mov rdx, r15
    rdx = v4942;

    // 0x141432eec: shr rdx, 0x3c
    rdx = t101;

    // 0x141432ef0: mov r12, r15
    r12 = v4942;

    // 0x141432ef6: shr r12, cl
    r12 = t102;

    // 0x141432ef9: mov ecx, edx
    rcx = t103;

    // 0x141432efb: shr r12, cl
    r12 = t104;

    // 0x141432f08: xor rcx, rsi
    rcx = t105;

    // 0x141432f0b: xor r12, r15
    r12 = t106;

    // 0x141432f0e: imul r12, rdi
    r12 = t107;

    // 0x141432f12: xor r12, rax
    r12 = t108;

    // 0x141432f1f: xor rsi, r12
    rsi = t109;

    // 0x141432f22: or rsi, rcx
    rsi = t110;

    // 0x141432f2f: mov r15, r11
    r15 = v4859;

    // 0x141432f32: xor r15, rdi
    r15 = t111;

    // 0x141432f35: imul r15, rdi
    r15 = t112;

    // 0x141432f39: mov rdx, r15
    rdx = v5030;

    // 0x141432f3c: shr rdx, 0x3c
    rdx = t113;

    // 0x141432f40: mov r12, r15
    r12 = v5030;

    // 0x141432f46: shr r12, cl
    r12 = t114;

    // 0x141432f49: mov ecx, edx
    rcx = t115;

    // 0x141432f4b: shr r12, cl
    r12 = t116;

    // 0x141432f4e: xor r12, r15
    r12 = t117;

    // 0x141432f51: imul r12, rdi
    r12 = t118;

    // 0x141432f55: xor r12, rax
    r12 = t119;

    // 0x141432f62: xor rax, r12
    rax = t120;

    // 0x141432f65: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3467;

    // 0x141432f74: mov r11, rdx
    r11 = v5102;

    // 0x141432f77: imul rbx, r8
    rbx = t121;

    // 0x141432f7b: mov r12, r9
    r12 = v4635;

    // 0x141432f8b: sub r13, rbx
    r13 = t122;

    // 0x141432f95: imul r13, rcx
    r13 = v5126;

    // 0x141432f9b: or rax, rsi
    rax = t123;

    // 0x141432f9e: mov rax, qword ptr [rbp - 0x18]
    rax = v3026;

    // 0x141432fa2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3391;

    // 0x141432fa6: lea rax, [rcx + rax]
    rax = t124;

    // 0x141432faa: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x141432fae: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x141432fb5: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x141432fc0: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x141432fe4: mov rsi, qword ptr [rdi + 0x158]
    rsi = v2059;

    // 0x141433007: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x141433031: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3675;

    // 0x141433043: setne dl
    rdx = t125;

    // 0x141433046: mov r9d, edx
    r9 = t126;

    // 0x141433059: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2966;

    // 0x14143305d: xor rcx, rax
    rcx = v5332;

    // 0x141433064: mov rdx, rcx
    rdx = v5343;

    // 0x14143306b: mov rdi, rcx
    rdi = v5343;

    // 0x14143306e: mov r8, rcx
    r8 = v5343;

    // 0x141433086: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3607;

    // 0x141433099: add r13, rbx
    r13 = t127;

    // 0x14143309c: sub rdi, r13
    rdi = t128;

    // 0x1414330a9: add rbx, rdi
    rbx = t129;

    // 0x1414330ac: and r11d, r9d
    r11 = t130;

    // 0x1414330bd: mov r10, rsi
    r10 = v5238;

    // 0x1414330c0: xor r10, rdi
    r10 = t131;

    // 0x1414330c3: imul r10, rdi
    r10 = t132;

    // 0x1414330c7: mov rdx, r10
    rdx = v5467;

    // 0x1414330ca: shr rdx, 0x3c
    rdx = t133;

    // 0x1414330ce: mov r8, r12
    r8 = v5115;

    // 0x1414330d8: mov r9, r10
    r9 = v5467;

    // 0x1414330dd: shr r9, cl
    r9 = t134;

    // 0x1414330e0: mov ecx, edx
    rcx = t135;

    // 0x1414330e2: shr r9, cl
    r9 = t136;

    // 0x1414330e5: imul rbx, r11
    rbx = t137;

    // 0x1414330e9: add rbx, r13
    rbx = t138;

    // 0x1414330ec: xor r9, r10
    r9 = t139;

    // 0x1414330ef: imul r9, rdi
    r9 = t140;

    // 0x1414330fd: mov r11, rsi
    r11 = v5238;

    // 0x141433100: xor r11, r10
    r11 = t141;

    // 0x141433103: imul r11, r10
    r11 = t142;

    // 0x141433107: mov rdx, r11
    rdx = v5554;

    // 0x14143310a: shr rdx, 0x3c
    rdx = t143;

    // 0x14143310e: mov rdi, r11
    rdi = v5554;

    // 0x141433113: shr rdi, cl
    rdi = t144;

    // 0x141433116: mov ecx, edx
    rcx = t145;

    // 0x141433118: shr rdi, cl
    rdi = t146;

    // 0x14143311b: xor rdi, r11
    rdi = t147;

    // 0x14143311e: imul rdi, r10
    rdi = t148;

    // 0x14143312e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3437;

    // 0x141433142: sub rdx, rbx
    rdx = t149;

    // 0x141433145: mov r13, rbx
    r13 = v5524;

    // 0x141433153: imul rdx, rcx
    rdx = v5625;

    // 0x141433157: mov r15, rdx
    r15 = v5659;

    // 0x14143315a: xor r9, rdi
    r9 = t150;

    // 0x14143316a: sete bl
    rbx = t151;

    // 0x14143317a: mov r10, rsi
    r10 = v5238;

    // 0x14143317d: xor r10, r9
    r10 = t152;

    // 0x141433180: imul r10, r9
    r10 = t153;

    // 0x141433184: mov rdx, r10
    rdx = v5699;

    // 0x141433187: shr rdx, 0x3c
    rdx = t154;

    // 0x14143318b: mov r11, r10
    r11 = v5699;

    // 0x141433190: shr r11, cl
    r11 = t155;

    // 0x141433193: mov ecx, edx
    rcx = t156;

    // 0x141433195: shr r11, cl
    r11 = t157;

    // 0x141433198: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3638;

    // 0x14143319c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3700;

    // 0x1414331a0: add rcx, rdx
    rcx = t158;

    // 0x1414331a3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3733;

    // 0x1414331ac: xor r11, r10
    r11 = t159;

    // 0x1414331af: imul r11, r9
    r11 = t160;

    // 0x1414331b3: xor r11, rdi
    r11 = t161;

    // 0x1414331c5: sete dl
    rdx = t162;

    // 0x1414331c8: mov r14, rdx
    r14 = v5784;

    // 0x1414331dc: mov r10, rsi
    r10 = v5238;

    // 0x1414331df: xor r10, r9
    r10 = t163;

    // 0x1414331e2: imul r10, r9
    r10 = t164;

    // 0x1414331e6: mov rdx, r10
    rdx = v5810;

    // 0x1414331e9: shr rdx, 0x3c
    rdx = t165;

    // 0x1414331ed: mov r11, r10
    r11 = v5810;

    // 0x1414331f2: shr r11, cl
    r11 = t166;

    // 0x1414331f5: mov ecx, edx
    rcx = t167;

    // 0x1414331f7: shr r11, cl
    r11 = t168;

    // 0x1414331fa: xor r11, r10
    r11 = t169;

    // 0x1414331fd: imul r11, r9
    r11 = t170;

    // 0x141433201: mov r10d, ebx
    r10 = t171;

    // 0x141433204: and r10b, r14b
    r10 = t172;

    // 0x141433207: and r10b, r8b
    r10 = t173;

    // 0x14143320a: xor r11, rdi
    r11 = t174;

    // 0x14143321c: sete dl
    rdx = t175;

    // 0x14143322c: xor rsi, r9
    rsi = t176;

    // 0x14143322f: imul rsi, r9
    rsi = t177;

    // 0x141433233: mov rdx, rsi
    rdx = v5914;

    // 0x141433236: shr rdx, 0x3c
    rdx = t178;

    // 0x14143323a: mov r11, rsi
    r11 = v5914;

    // 0x14143323f: shr r11, cl
    r11 = t179;

    // 0x141433242: mov ecx, edx
    rcx = t180;

    // 0x141433244: shr r11, cl
    r11 = t181;

    // 0x141433247: mov rax, qword ptr [rbp - 0x98]
    rax = v3795;

    // 0x14143324e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3907;

    // 0x141433255: add rax, rcx
    rax = t182;

    // 0x141433258: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3983;

    // 0x141433264: xor r11, rsi
    r11 = t183;

    // 0x141433267: imul r11, r9
    r11 = t184;

    // 0x14143326b: xor r11, rdi
    r11 = t185;

    // 0x14143326e: sub r11, r13
    r11 = t186;

    // 0x141433271: mov r9, r15
    r9 = v5663;

    // 0x14143327b: sub r11, r15
    r11 = t187;

    // 0x141433288: imul rax, qword ptr [rbp - 0x40]
    rax = t188;

    // 0x141433297: mov r14, rax
    r14 = v6013;

    // 0x14143329a: mov rsi, rax
    rsi = v6013;

    // 0x14143329d: xor r14, rbx
    r14 = t189;

    // 0x1414332a0: imul r14, rbx
    r14 = t190;

    // 0x1414332a4: mov rdx, r14
    rdx = v6030;

    // 0x1414332a7: shr rdx, 0x3c
    rdx = t191;

    // 0x1414332b2: mov rdi, r14
    rdi = v6030;

    // 0x1414332b7: shr rdi, cl
    rdi = t192;

    // 0x1414332ba: mov ecx, edx
    rcx = t193;

    // 0x1414332bc: shr rdi, cl
    rdi = t194;

    // 0x1414332c9: add r15, r11
    r15 = t195;

    // 0x1414332d6: mov rdx, rsi
    rdx = v6021;

    // 0x1414332d9: xor rdx, r11
    rdx = t196;

    // 0x1414332dc: imul rdx, r11
    rdx = t197;

    // 0x1414332e0: mov r8, rdx
    r8 = v6102;

    // 0x1414332e3: shr r8, 0x3c
    r8 = t198;

    // 0x1414332e7: mov r13, rdx
    r13 = v6102;

    // 0x1414332ec: shr r13, cl
    r13 = t199;

    // 0x1414332ef: mov ecx, r8d
    rcx = t200;

    // 0x1414332f2: shr r13, cl
    r13 = t201;

    // 0x1414332f5: xor rdi, r14
    rdi = t202;

    // 0x1414332f8: imul rdi, rbx
    rdi = t203;

    // 0x1414332fc: xor r13, rdx
    r13 = t204;

    // 0x1414332ff: imul r13, r11
    r13 = t205;

    // 0x141433303: movzx ecx, r10b
    rcx = t206;

    // 0x141433307: and ecx, dword ptr [rbp - 0x48]
    rcx = t207;

    // 0x14143330e: imul r15, rcx
    r15 = t208;

    // 0x141433315: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4165;

    // 0x14143331f: lea r10, [r9 + r15]
    r10 = t209;

    // 0x141433323: add r10, qword ptr [rbp - 0x10]
    r10 = t210;

    // 0x141433331: sub r11, r10
    r11 = t211;

    // 0x14143333f: xor r13, rdi
    r13 = t212;

    // 0x141433351: sete dl
    rdx = t213;

    // 0x141433354: mov r13, rdx
    r13 = v6257;

    // 0x141433368: mov rbx, rsi
    rbx = v6021;

    // 0x14143336b: mov r8, rsi
    r8 = v6021;

    // 0x14143336e: xor rbx, r9
    rbx = t214;

    // 0x141433371: imul rbx, r9
    rbx = t215;

    // 0x141433375: mov rdx, rbx
    rdx = v6285;

    // 0x141433378: shr rdx, 0x3c
    rdx = t216;

    // 0x14143337c: mov r14, rbx
    r14 = v6285;

    // 0x141433381: shr r14, cl
    r14 = t217;

    // 0x141433384: mov ecx, edx
    rcx = t218;

    // 0x141433386: shr r14, cl
    r14 = t219;

    // 0x141433389: xor r14, rbx
    r14 = t220;

    // 0x14143338c: imul r14, r9
    r14 = t221;

    // 0x141433390: xor r14, rdi
    r14 = t222;

    // 0x1414333a0: sete sil
    rsi = t223;

    // 0x1414333b5: mov r14, r8
    r14 = v6276;

    // 0x1414333bf: xor r14, r9
    r14 = t224;

    // 0x1414333c2: imul r14, r9
    r14 = t225;

    // 0x1414333c6: mov rdx, r14
    rdx = v6375;

    // 0x1414333c9: shr rdx, 0x3c
    rdx = t226;

    // 0x1414333cd: mov rbx, r14
    rbx = v6375;

    // 0x1414333d2: shr rbx, cl
    rbx = t227;

    // 0x1414333d5: mov ecx, edx
    rcx = t228;

    // 0x1414333d7: shr rbx, cl
    rbx = t229;

    // 0x1414333e4: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3865;

    // 0x1414333f0: xor rbx, r14
    rbx = t230;

    // 0x1414333f3: imul rbx, r9
    rbx = t231;

    // 0x1414333f7: mov r14d, r13d
    r14 = t232;

    // 0x1414333fa: and r14b, sil
    r14 = t233;

    // 0x1414333fd: and r14b, r12b
    r14 = t234;

    // 0x141433400: xor rbx, rdi
    rbx = t235;

    // 0x141433412: sete dl
    rdx = t236;

    // 0x141433415: mov esi, edx
    rsi = t237;

    // 0x141433427: mov rdx, r8
    rdx = v6276;

    // 0x14143342a: xor rdx, r9
    rdx = t238;

    // 0x14143342d: imul rdx, r9
    rdx = t239;

    // 0x141433431: mov rbx, rdx
    rbx = v6507;

    // 0x141433434: shr rbx, 0x3c
    rbx = t240;

    // 0x141433438: mov r8, rdx
    r8 = v6507;

    // 0x14143343d: shr r8, cl
    r8 = t241;

    // 0x141433440: mov ecx, ebx
    rcx = t242;

    // 0x141433442: shr r8, cl
    r8 = t243;

    // 0x14143344f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4037;

    // 0x14143345b: mov rax, qword ptr [rbp - 0xa8]
    rax = v4240;

    // 0x141433462: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4565;

    // 0x141433466: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4603;

    // 0x141433471: xor r8, rdx
    r8 = t244;

    // 0x141433474: imul r8, r9
    r8 = t245;

    // 0x141433478: xor r8, rdi
    r8 = t246;

    // 0x141433482: mov rax, r8
    rax = v6592;

    // 0x141433485: sub rax, qword ptr [rbp - 0x10]
    rax = t247;

    // 0x141433489: sub rax, qword ptr [rbp - 0x108]
    rax = t248;

    // 0x141433490: sub rax, r15
    rax = t249;

    // 0x141433493: sub rax, r11
    rax = v6628;

    // 0x1414334a0: add rcx, rax
    rcx = t250;

    // 0x1414334a3: add r10, qword ptr [rbp - 0x68]
    r10 = t251;

    // 0x1414334a7: add r10, r11
    r10 = v6654;

    // 0x1414334b4: add rax, r10
    rax = t252;

    // 0x1414334c2: add rax, rcx
    rax = v6672;

    // 0x1414334d3: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2988;

    // 0x1414334dd: mov r15, qword ptr [rbp - 0x110]
    r15 = v5186;

    // 0x1414334e4: sub rax, r15
    rax = t253;

    // 0x1414334f1: add r9, rax
    r9 = t254;

    // 0x1414334f4: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2947;

    // 0x1414334fb: mov rcx, rsi
    rcx = v6743;

    // 0x14143350c: mov rax, rcx
    rax = v6747;

    // 0x141433512: mov rdi, rax
    rdi = v6758;

    // 0x141433538: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5438;

    // 0x14143353c: or rsi, qword ptr [rbp - 0x58]
    rsi = t255;

    // 0x141433547: imul r9, rsi
    r9 = t256;

    // 0x14143354b: add rax, rdi
    rax = v6763;

    // 0x14143355a: mov rdi, rax
    rdi = v6823;

    // 0x141433560: add rdi, rdi
    rdi = v6843;

    // 0x141433563: add rcx, rax
    rcx = v6839;

    // 0x141433566: mov r10, rcx
    r10 = v6858;

    // 0x141433569: sub rcx, rdi
    rcx = v6858;

    // 0x141433572: mov rdi, rax
    rdi = v6823;

    // 0x14143357b: mov rdx, rax
    rdx = v6823;

    // 0x1414335b4: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4618;

    // 0x1414335d1: mov rdx, r15
    rdx = v6723;

    // 0x1414335d4: sub rcx, r15
    rcx = t257;

    // 0x1414335d7: add rcx, rdi
    rcx = t258;

    // 0x1414335da: sub rcx, r9
    rcx = t259;

    // 0x1414335dd: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7039;

    // 0x1414335e2: add rcx, r9
    rcx = t260;

    // 0x1414335e5: add rdx, rcx
    rdx = t261;

    // 0x1414335ec: mov rax, r13
    rax = v6682;

    // 0x1414335ef: mov r11, qword ptr [rbp - 0x28]
    r11 = v6216;

    // 0x1414335f3: or rax, r11
    rax = v7080;

    // 0x141433600: mov r15, qword ptr [rbp - 0x78]
    r15 = v2792;

    // 0x141433604: imul r9, r15
    r9 = t262;

    // 0x14143360c: mov r10, qword ptr [rbp - 0x30]
    r10 = v6163;

    // 0x141433610: or rax, r10
    rax = v7101;

    // 0x141433613: neg rcx
    rcx = t263;

    // 0x141433616: imul rcx, rax
    rcx = t264;

    // 0x14143361a: add rcx, rdx
    rcx = t265;

    // 0x14143361d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2673;

    // 0x141433621: mov rax, qword ptr [rbp - 0x10]
    rax = v6693;

    // 0x141433643: mov r14, qword ptr [rbp - 0x168]
    r14 = v3518;

    // 0x14143364d: mov rax, qword ptr [rbp - 0x40]
    rax = v5199;

    // 0x141433651: lea rdx, [rbx + rax]
    rdx = t266;

    // 0x141433655: sub rdx, r12
    rdx = t267;

    // 0x141433667: mov r8, rdi
    r8 = v7200;

    // 0x14143366a: or r8, r10
    r8 = v7101;

    // 0x14143366d: imul r8, rdx
    r8 = t268;

    // 0x14143367b: imul r10, rax
    r10 = t269;

    // 0x14143368c: add r10, rbx
    r10 = t270;

    // 0x14143368f: sub r10, r12
    r10 = t271;

    // 0x141433692: sub r10, r8
    r10 = t272;

    // 0x141433699: mov rax, qword ptr [rbp - 0x88]
    rax = v6276;

    // 0x1414336a0: add rax, rbx
    rax = t273;

    // 0x1414336a3: sub rax, r12
    rax = t274;

    // 0x1414336a6: sub rax, r8
    rax = t275;

    // 0x1414336a9: sub rax, r10
    rax = v7282;

    // 0x1414336af: add r8, rdx
    r8 = t276;

    // 0x1414336b2: add r8, r10
    r8 = v7306;

    // 0x1414336b9: add r8, rax
    r8 = v7314;

    // 0x1414336c0: add r9, r15
    r9 = v7091;

    // 0x1414336ca: mov r15, rsi
    r15 = v7130;

    // 0x1414336db: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2947;

    // 0x1414336e6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4835;

    // 0x1414336f8: mov r9, rsi
    r9 = v7378;

    // 0x1414336ff: add r9, r10
    r9 = v7372;

    // 0x14143370e: add r8, rsi
    r8 = v7398;

    // 0x141433711: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5307;

    // 0x141433718: add rcx, r8
    rcx = v7408;

    // 0x141433720: mov r13, qword ptr [rbp - 0x30]
    r13 = v6163;

    // 0x141433724: mov r10, r13
    r10 = v7430;

    // 0x141433727: or r10, qword ptr [rbp - 0x18]
    r10 = t277;

    // 0x14143372b: or r10, qword ptr [rbp - 0x38]
    r10 = t278;

    // 0x141433733: sub rsi, rcx
    rsi = v7398;

    // 0x141433736: add rsi, r14
    rsi = v7448;

    // 0x14143373d: sub r8, rcx
    r8 = v7408;

    // 0x141433740: sub r8, r10
    r8 = v7472;

    // 0x14143374d: add r11, r8
    r11 = v7488;

    // 0x141433750: add rcx, r9
    rcx = v7390;

    // 0x141433753: sub rsi, r10
    rsi = v7460;

    // 0x141433756: add rcx, r10
    rcx = v7468;

    // 0x141433759: mov r9, qword ptr [rbp - 0x28]
    r9 = v6216;

    // 0x141433761: sub rsi, r11
    rsi = v7506;

    // 0x141433764: add rcx, r11
    rcx = v7524;

    // 0x141433767: mov r14, qword ptr [rbp - 0x80]
    r14 = v6682;

    // 0x14143376f: add rcx, rsi
    rcx = v7546;

    // 0x141433783: mov r8, qword ptr [rbp - 0x130]
    r8 = v5212;

    // 0x141433792: add rsi, r8
    rsi = v7571;

    // 0x14143379c: mov rsi, r9
    rsi = v7522;

    // 0x14143379f: mov rax, r9
    rax = v7522;

    // 0x1414337a2: mov r10, qword ptr [rbp - 0x138]
    r10 = v5225;

    // 0x1414337bb: add r8, r10
    r8 = v7604;

    // 0x1414337da: add r10, r9
    r10 = v7626;

    // 0x1414337e1: add r10, r8
    r10 = v7616;

    // 0x1414337eb: add rbx, qword ptr [rbp - 0x100]
    rbx = t279;

    // 0x1414337f2: sub rbx, r12
    rbx = t280;

    // 0x1414337f5: or rdi, rax
    rdi = v7602;

    // 0x1414337f8: mov r12, rax
    r12 = v7602;

    // 0x1414337fb: or rdi, r13
    rdi = v7430;

    // 0x1414337fe: or rdi, r14
    rdi = v7692;

    // 0x141433801: imul rdi, rbx
    rdi = t281;

    // 0x141433805: add rdi, rdx
    rdi = t282;

    // 0x141433812: mov r10, qword ptr [rbp - 0x140]
    r10 = v5253;

    // 0x141433819: sub r10, rsi
    r10 = v7722;

    // 0x141433821: mov r8, qword ptr [rbp - 0x148]
    r8 = v5240;

    // 0x141433828: sbb r8, r9
    r8 = v7734;

    // 0x141433831: mov ebx, dword ptr [rbp - 0xb0]
    rbx = t283;

    // 0x141433837: and bl, byte ptr [rbp - 0x90]
    rbx = t284;

    // 0x141433843: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2988;

    // 0x141433850: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4165;

    // 0x141433857: and bl, dl
    rbx = t285;

    // 0x14143385b: or rdx, rax
    rdx = v7765;

    // 0x14143385e: mov rax, qword ptr [rbp - 0xd0]
    rax = v3437;

    // 0x141433867: or rcx, rdx
    rcx = v7808;

    // 0x14143386a: mov edx, dword ptr [rbp - 0x48]
    rdx = t286;

    // 0x14143386d: and dl, byte ptr [rbp - 1]
    rdx = t287;

    // 0x141433870: and dl, al
    rdx = t288;

    // 0x141433872: movzx eax, dl
    rax = t289;

    // 0x141433875: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5784;

    // 0x14143387c: and edx, eax
    rdx = t290;

    // 0x14143387e: or rdx, rcx
    rdx = t291;

    // 0x141433884: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6257;

    // 0x1414338a7: and ecx, dword ptr [rbp - 0xc0]
    rcx = t292;

    // 0x1414338ad: or rcx, rdx
    rcx = t293;

    // 0x1414338b0: or rcx, rbx
    rcx = v7906;

    // 0x1414338b7: mov rax, rcx
    rax = v7913;

    // 0x1414338bd: add rdx, r8
    rdx = v7920;

    // 0x1414338c0: add rax, rsi
    rax = v7720;

    // 0x1414338db: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1414338df: mov r9, qword ptr [rbp - 0x150]
    r9 = v5266;

    // 0x1414338e6: sub rdi, r9
    rdi = t294;

    // 0x1414338e9: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v6801;

    // 0x1414338f0: imul rdi, rbx
    rdi = t295;

    // 0x141433901: add r9, rdi
    r9 = t296;

    // 0x141433904: sub rdx, r9
    rdx = t297;

    // 0x141433911: add rax, rdx
    rax = t298;

    // 0x141433921: mov r11, qword ptr [rbp - 0x18]
    r11 = v5646;

    // 0x141433925: imul rax, r11
    rax = v8033;

    // 0x141433929: add rdi, rax
    rdi = t299;

    // 0x14143392c: neg rdi
    rdi = t300;

    // 0x14143392f: mov rsi, rdi
    rsi = v8064;

    // 0x141433932: mov r8, rdi
    r8 = v8064;

    // 0x141433935: imul rsi, r13
    rsi = t301;

    // 0x141433939: sub rdx, r9
    rdx = t302;

    // 0x14143393c: sub rdx, rax
    rdx = t303;

    // 0x14143393f: sub rdx, rsi
    rdx = t304;

    // 0x14143394c: add rdi, rdx
    rdi = t305;

    // 0x14143394f: add rax, r9
    rax = t306;

    // 0x141433952: sub r8, rsi
    r8 = t307;

    // 0x141433955: add rax, rsi
    rax = t308;

    // 0x14143395c: sub r8, rdi
    r8 = v8122;

    // 0x14143395f: add rax, rdi
    rax = v8130;

    // 0x141433966: add rax, r8
    rax = v8150;

    // 0x14143397a: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5292;

    // 0x141433981: sub rdx, rsi
    rdx = v8185;

    // 0x141433989: mov rax, qword ptr [rbp - 0x160]
    rax = v5279;

    // 0x141433990: sbb rax, rdi
    rax = v8197;

    // 0x141433997: mov r8, rax
    r8 = v8207;

    // 0x14143399a: mov rax, rcx
    rax = v7913;

    // 0x1414339a0: add rdx, r8
    rdx = v8211;

    // 0x1414339a3: add rax, rsi
    rax = v8183;

    // 0x1414339c1: add rax, qword ptr [rbp - 0x170]
    rax = t309;

    // 0x1414339c8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4835;

    // 0x1414339cc: imul rax, rsi
    rax = t310;

    // 0x1414339da: sub rcx, rax
    rcx = t311;

    // 0x1414339e1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6592;

    // 0x1414339e8: sub rdx, rax
    rdx = t312;

    // 0x1414339eb: sub rdx, rcx
    rdx = v8298;

    // 0x1414339ee: mov rdi, rdx
    rdi = v8306;

    // 0x1414339fb: add rdx, rdi
    rdx = t313;

    // 0x1414339fe: add rax, qword ptr [rbp - 0x68]
    rax = t314;

    // 0x141433a02: add rax, rcx
    rax = v8326;

    // 0x141433a0f: add rcx, rax
    rcx = t315;

    // 0x141433a16: add rcx, rdx
    rcx = v8344;

    // 0x141433a2a: imul rax, rsi
    rax = t316;

    // 0x141433a38: imul rdx, rsi
    rdx = t317;

    // 0x141433a46: add rcx, rdx
    rcx = t318;

    // 0x141433a49: imul rcx, rbx
    rcx = t319;

    // 0x141433a4d: sub rdx, rcx
    rdx = t320;

    // 0x141433a5a: add rsi, rdx
    rsi = t321;

    // 0x141433a5d: imul rsi, r11
    rsi = v8411;

    // 0x141433a61: sub rdx, rsi
    rdx = t322;

    // 0x141433a6e: add rdi, rdx
    rdi = t323;

    // 0x141433a71: imul rdi, r13
    rdi = t324;

    // 0x141433a75: sub rdx, rdi
    rdx = t325;

    // 0x141433a82: add r8, rdx
    r8 = t326;

    // 0x141433a89: sub rdx, r8
    rdx = v8445;

    // 0x141433a96: add r9, rdx
    r9 = t327;

    // 0x141433a9d: add rax, qword ptr [rbp - 0x178]
    rax = t328;

    // 0x141433aa4: add rax, rcx
    rax = t329;

    // 0x141433aa7: add rax, rsi
    rax = t330;

    // 0x141433aaa: add rax, rdi
    rax = t331;

    // 0x141433aad: add rax, r8
    rax = v8513;

    // 0x141433ab0: add rax, r9
    rax = v8521;

    // 0x141433abd: add rcx, rax
    rcx = t332;

    // 0x141433ac0: add rcx, qword ptr [rbp - 0x10]
    rcx = t333;

    // 0x141433ac4: mov r12, r15
    r12 = v7364;

    // 0x141433ace: pop rbp
    rbp = v2057;

    // 0x14043eab0: mov rsp, r12
    rsp = v8555;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7122;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7326;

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
    rsi = v7345;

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
    rax = v7550;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7581;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7648;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7710;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8162;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008ec85: mov rsi, r8
    rsi = v8589;

    // 0x14008ec88: mov rax, rcx
    rax = v8583;

    // 0x14008ec9f: mov r10, rdx
    r10 = v8639;

    // 0x14008eca2: imul r10, r9
    r10 = t334;

    // 0x14008eca6: mov rbx, r10
    rbx = v8727;

    // 0x14008eca9: shr rbx, 0x20
    rbx = t335;

    // 0x14008ecad: mov rcx, r10
    rcx = v8727;

    // 0x14008ecb0: shr rcx, 0x3c
    rcx = t336;

    // 0x14008ecb4: shr rbx, cl
    rbx = t337;

    // 0x14008ecb7: xor rbx, r10
    rbx = t338;

    // 0x14008ecba: imul rbx, r9
    rbx = t339;

    // 0x14008ecbe: xor rbx, rdx
    rbx = t340;

    // 0x14008ecd7: imul rax, rbx
    rax = t341;

    // 0x14008ece5: xor rdi, rdx
    rdi = t342;

    // 0x14008ece8: xor rdi, rax
    rdi = t343;

    // 0x14008eceb: imul rbx, r8
    rbx = t344;

    // 0x14008ecf6: sub rax, rbx
    rax = t345;

    // 0x14008ecf9: mov rcx, rdi
    rcx = v8802;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8823;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8823;

    // 0x1400bd978: imul rdx, rax
    rdx = t346;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8947;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t347;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8947;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t348;

    // 0x1400bd98a: shr r15, cl
    r15 = t349;

    // 0x1400bd997: xor r15, rdx
    r15 = t350;

    // 0x1400bd99a: imul r15, rax
    r15 = t351;

    // 0x1400bd99e: xor r15, rsi
    r15 = t352;

    // 0x1400bd9a1: imul r14, r15
    r14 = t353;

    // 0x1400bd9ac: neg r14
    r14 = t354;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t355;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t355;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t356;

    // 0x1400bd9d4: imul rax, r15
    rax = t357;

    // 0x1400bd9df: neg rax
    rax = t358;

    // 0x1400bd9f0: imul rax, r15
    rax = t359;

    // 0x1400bd9fb: neg rax
    rax = t360;

    // 0x1400bda0c: imul rax, r15
    rax = t361;

    // 0x1400bda1a: xor r8, rsi
    r8 = t362;

    // 0x1400bda1d: xor r8, rax
    r8 = t363;

    // 0x1400bda3b: imul rax, r15
    rax = t364;

    // 0x1400bda46: sub r10, rax
    r10 = t365;

    // 0x14014ff78: mov rsi, r8
    rsi = v9087;

    // 0x14014ff7b: mov rax, rcx
    rax = v9103;

    // 0x14014ff88: mov r10, rsi
    r10 = v9194;

    // 0x14014ff8b: imul r10, r8
    r10 = t366;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9202;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t367;

    // 0x14014ff96: mov rcx, r10
    rcx = v9202;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t368;

    // 0x14014ff9d: shr rbx, cl
    rbx = t369;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9070;

    // 0x14014ffa3: xor rbx, r10
    rbx = t370;

    // 0x14014ffa6: imul rbx, r8
    rbx = t371;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t372;

    // 0x14014ffb1: or rax, r9
    rax = v9096;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t373;

    // 0x14014ffc9: neg rcx
    rcx = t374;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t375;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t376;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t377;

    // 0x14014fff8: imul rdx, rbx
    rdx = t378;

    // 0x140150003: sub r9, rdx
    r9 = t379;

    // 0x140150006: mov rdx, rax
    rdx = v9258;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v9321;

    // 0x140097d94: mov rax, rcx
    rax = v9298;

    // 0x140097da1: mov r10, rcx
    r10 = v9298;

    // 0x140097da4: imul r10, rdx
    r10 = t380;

    // 0x140097da8: mov rsi, r10
    rsi = v9379;

    // 0x140097dab: shr rsi, 0x20
    rsi = t381;

    // 0x140097daf: mov rcx, r10
    rcx = v9379;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t382;

    // 0x140097db6: shr rsi, cl
    rsi = t383;

    // 0x140097db9: xor rsi, r10
    rsi = t384;

    // 0x140097dbc: imul rsi, rdx
    rsi = t385;

    // 0x140097dc0: xor rsi, rax
    rsi = t386;

    // 0x140097dcd: imul rax, rsi
    rax = t387;

    // 0x140097ddb: xor rcx, rax
    rcx = t388;

    // 0x140097de8: imul rax, rsi
    rax = t389;

    // 0x140097df6: xor r11, rax
    r11 = t390;

    // 0x140097e03: imul rax, rsi
    rax = t391;

    // 0x140097e11: xor rsi, rax
    rsi = t392;

    // 0x140097e14: mov r10, rcx
    r10 = v9434;

    // 0x140097e1c: mov rax, r10
    rax = v9471;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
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
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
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
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t435;
    *(uint8_t*)0x7fff001fef3e = t436;
    *(uint8_t*)0x7fff001fef3d = t437;
    *(uint8_t*)0x7fff001fef3c = t438;
    *(uint8_t*)0x7fff001fef3b = t439;
    *(uint8_t*)0x7fff001fef3a = t440;
    *(uint8_t*)0x7fff001fef39 = t441;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14049f0c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab74bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab74cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414327f4: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141432807: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t477;
    *(uint8_t*)0x7fff001fedbe = t478;
    *(uint8_t*)0x7fff001fedbd = t479;
    *(uint8_t*)0x7fff001fedbc = t480;
    *(uint8_t*)0x7fff001fedbb = t481;
    *(uint8_t*)0x7fff001fedba = t482;
    *(uint8_t*)0x7fff001fedb9 = t483;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141432813: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t484;
    *(uint8_t*)0x7fff001fed36 = t485;
    *(uint8_t*)0x7fff001fed35 = t486;
    *(uint8_t*)0x7fff001fed34 = t487;
    *(uint8_t*)0x7fff001fed33 = t488;
    *(uint8_t*)0x7fff001fed32 = t489;
    *(uint8_t*)0x7fff001fed31 = t490;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x141432831: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t491;
    *(uint8_t*)0x7fff001fedd6 = t492;
    *(uint8_t*)0x7fff001fedd5 = t493;
    *(uint8_t*)0x7fff001fedd4 = t494;
    *(uint8_t*)0x7fff001fedd3 = t495;
    *(uint8_t*)0x7fff001fedd2 = t496;
    *(uint8_t*)0x7fff001fedd1 = t497;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x141432845: add r11d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x14143284a: cmp rcx, rsi
    *(bytes<0>*)<sym> = t499;

    // 0x141432850: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x141432857: cmp rax, 0x20
    *(bytes<0>*)<sym> = t500;

    // 0x14143285e: adc r8d, edx
    *(bytes<0>*)<sym> = t501;

    // 0x141432861: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14143286d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2947;

    // 0x1414328bc: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t502;
    *(uint8_t*)0x7fff001fee1e = t503;
    *(uint8_t*)0x7fff001fee1d = t504;
    *(uint8_t*)0x7fff001fee1c = t505;
    *(uint8_t*)0x7fff001fee1b = t506;
    *(uint8_t*)0x7fff001fee1a = t507;
    *(uint8_t*)0x7fff001fee19 = t508;
    *(uint64_t*)0x7fff001fee18 = v3026;

    // 0x141432919: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141432922: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x141432938: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2966;

    // 0x141432969: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3133;

    // 0x141432979: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141432981: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x1414329bc: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1414329cc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414329d7: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x1414329e7: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t509;
    *(uint8_t*)0x7fff001fedf6 = t510;
    *(uint8_t*)0x7fff001fedf5 = t511;
    *(uint8_t*)0x7fff001fedf4 = t512;
    *(uint8_t*)0x7fff001fedf3 = t513;
    *(uint8_t*)0x7fff001fedf2 = t514;
    *(uint8_t*)0x7fff001fedf1 = t515;
    *(uint64_t*)0x7fff001fedf0 = v3391;

    // 0x1414329f5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x28973dc682311eb;

    // 0x1414329f8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141432a08: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x28973dc682311ec;

    // 0x141432a0e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3437;

    // 0x141432a21: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x80e48655afab249a;

    // 0x141432a27: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3467;

    // 0x141432a38: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x80e48655afab2499;

    // 0x141432a3b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xd1;
    *(uint8_t*)0x7fff001fed6e = 0x4f;
    *(uint8_t*)0x7fff001fed6d = 0xe8;
    *(uint8_t*)0x7fff001fed6c = 0x36;
    *(uint8_t*)0x7fff001fed6b = 0x64;
    *(uint8_t*)0x7fff001fed6a = 0xd2;
    *(uint8_t*)0x7fff001fed69 = 0x43;
    *(uint64_t*)0x7fff001fed68 = v2988;

    // 0x141432a46: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141432aa7: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3607;

    // 0x141432aaf: lea esi, [r11 + rcx]
    *(bytes<0>*)<sym> = t516;

    // 0x141432abb: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t517;
    *(uint8_t*)0x7fff001fedee = t518;
    *(uint8_t*)0x7fff001feded = t519;
    *(uint8_t*)0x7fff001fedec = t520;
    *(uint8_t*)0x7fff001fedeb = t521;
    *(uint8_t*)0x7fff001fedea = t522;
    *(uint8_t*)0x7fff001fede9 = t523;
    *(uint64_t*)0x7fff001fede8 = v3638;

    // 0x141432acd: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t524;
    *(uint8_t*)0x7fff001fed76 = t525;
    *(uint8_t*)0x7fff001fed75 = t526;
    *(uint8_t*)0x7fff001fed74 = t527;
    *(uint8_t*)0x7fff001fed73 = t528;
    *(uint8_t*)0x7fff001fed72 = t529;
    *(uint8_t*)0x7fff001fed71 = t530;
    *(uint64_t*)0x7fff001fed70 = v3675;

    // 0x141432ade: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t531;
    *(uint8_t*)0x7fff001fee06 = t532;
    *(uint8_t*)0x7fff001fee05 = t533;
    *(uint8_t*)0x7fff001fee04 = t534;
    *(uint8_t*)0x7fff001fee03 = t535;
    *(uint8_t*)0x7fff001fee02 = t536;
    *(uint8_t*)0x7fff001fee01 = t537;
    *(uint64_t*)0x7fff001fee00 = v3700;

    // 0x141432aef: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t538;
    *(uint8_t*)0x7fff001fee0e = t539;
    *(uint8_t*)0x7fff001fee0d = t540;
    *(uint8_t*)0x7fff001fee0c = t541;
    *(uint8_t*)0x7fff001fee0b = t542;
    *(uint8_t*)0x7fff001fee0a = t543;
    *(uint8_t*)0x7fff001fee09 = t544;
    *(uint64_t*)0x7fff001fee08 = v3733;

    // 0x141432b13: cmp r15, 0x10
    *(bytes<0>*)<sym> = t545;

    // 0x141432b17: adc r11d, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x141432b5d: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x79;
    *(uint8_t*)0x7fff001fed86 = 0x15;
    *(uint8_t*)0x7fff001fed85 = 0xcd;
    *(uint8_t*)0x7fff001fed84 = 0xfc;
    *(uint64_t*)0x7fff001fed80 = v3865;

    // 0x141432b6a: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t547;
    *(uint8_t*)0x7fff001fed9e = t548;
    *(uint8_t*)0x7fff001fed9d = t549;
    *(uint8_t*)0x7fff001fed9c = t550;
    *(uint8_t*)0x7fff001fed9b = t551;
    *(uint8_t*)0x7fff001fed9a = t552;
    *(uint8_t*)0x7fff001fed99 = t553;
    *(uint64_t*)0x7fff001fed98 = v3795;

    // 0x141432b7b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t554;
    *(uint8_t*)0x7fff001feda6 = t555;
    *(uint8_t*)0x7fff001feda5 = t556;
    *(uint8_t*)0x7fff001feda4 = t557;
    *(uint8_t*)0x7fff001feda3 = t558;
    *(uint8_t*)0x7fff001feda2 = t559;
    *(uint8_t*)0x7fff001feda1 = t560;
    *(uint64_t*)0x7fff001feda0 = v3907;

    // 0x141432bb6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t561;
    *(uint8_t*)0x7fff001fedae = t562;
    *(uint8_t*)0x7fff001fedad = t563;
    *(uint8_t*)0x7fff001fedac = t564;
    *(uint8_t*)0x7fff001fedab = t565;
    *(uint8_t*)0x7fff001fedaa = t566;
    *(uint8_t*)0x7fff001feda9 = t567;
    *(uint64_t*)0x7fff001feda8 = v3983;

    // 0x141432bc4: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v3518;

    // 0x141432bd4: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v4037;

    // 0x141432c44: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe4cae42d1eaaef98;

    // 0x141432c80: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v4205;

    // 0x141432c9e: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4240;

    // 0x141432ce5: mov ecx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x141432d24: mov ecx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x141432d53: mov ecx, esi
    *(bytes<0>*)<sym> = t570;

    // 0x141432d92: mov ecx, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x141432db9: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4565;

    // 0x141432dc0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4165;

    // 0x141432dcb: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4603;

    // 0x141432dd6: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4618;

    // 0x141432def: mov dword ptr [rbp - 0xdc], esi
    *(uint8_t*)0x7fff001fed57 = 0x13;
    *(uint8_t*)0x7fff001fed56 = 0x59;
    *(uint8_t*)0x7fff001fed55 = 0x38;
    *(uint8_t*)0x7fff001fed54 = 0x14;
    *(uint32_t*)0x7fff001fed54 = 0x13593814;

    // 0x141432df8: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t572;
    *(uint8_t*)0x7fff001fecc6 = t573;
    *(uint8_t*)0x7fff001fecc5 = t574;
    *(uint8_t*)0x7fff001fecc4 = t575;
    *(uint8_t*)0x7fff001fecc3 = t576;
    *(uint8_t*)0x7fff001fecc2 = t577;
    *(uint8_t*)0x7fff001fecc1 = t578;
    *(uint64_t*)0x7fff001fecc0 = v4659;

    // 0x141432e36: mov ecx, esi
    *(bytes<0>*)<sym> = t579;

    // 0x141432e51: cmp r12, rax
    *(bytes<0>*)<sym> = t580;

    // 0x141432e89: mov ecx, edx
    *(bytes<0>*)<sym> = t581;

    // 0x141432e8e: and edi, r13d
    *(bytes<0>*)<sym> = t582;

    // 0x141432e94: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t583;
    *(uint8_t*)0x7fff001fedd6 = t584;
    *(uint8_t*)0x7fff001fedd5 = t585;
    *(uint8_t*)0x7fff001fedd4 = t586;
    *(uint8_t*)0x7fff001fedd3 = t587;
    *(uint8_t*)0x7fff001fedd2 = t588;
    *(uint8_t*)0x7fff001fedd1 = t589;
    *(uint64_t*)0x7fff001fedd0 = v4835;

    // 0x141432ebf: mov ecx, edx
    *(bytes<0>*)<sym> = t590;

    // 0x141432ef9: mov ecx, edx
    *(bytes<0>*)<sym> = t591;

    // 0x141432f49: mov ecx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x141432f91: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5134;

    // 0x141432fb1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x6;
    *(uint8_t*)0x7fff001fedce = 0x1d;
    *(uint8_t*)0x7fff001fedcd = 0x56;
    *(uint8_t*)0x7fff001fedcc = 0x50;
    *(uint8_t*)0x7fff001fedcb = 0xae;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0xa3;
    *(uint64_t*)0x7fff001fedc8 = v5173;

    // 0x141432fb9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t593;
    *(uint8_t*)0x7fff001fed26 = t594;
    *(uint8_t*)0x7fff001fed25 = t595;
    *(uint8_t*)0x7fff001fed24 = t596;
    *(uint8_t*)0x7fff001fed23 = t597;
    *(uint8_t*)0x7fff001fed22 = t598;
    *(uint8_t*)0x7fff001fed21 = t599;
    *(uint64_t*)0x7fff001fed20 = v5186;

    // 0x141432fc4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t600;
    *(uint8_t*)0x7fff001fedf6 = t601;
    *(uint8_t*)0x7fff001fedf5 = t602;
    *(uint8_t*)0x7fff001fedf4 = t603;
    *(uint8_t*)0x7fff001fedf3 = t604;
    *(uint8_t*)0x7fff001fedf2 = t605;
    *(uint8_t*)0x7fff001fedf1 = t606;
    *(uint64_t*)0x7fff001fedf0 = v5199;

    // 0x141432fcf: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5212;

    // 0x141432fdd: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5225;

    // 0x141432ff2: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5240;

    // 0x141433000: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5253;

    // 0x14143300e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t607;
    *(uint8_t*)0x7fff001fece6 = t608;
    *(uint8_t*)0x7fff001fece5 = t609;
    *(uint8_t*)0x7fff001fece4 = t610;
    *(uint8_t*)0x7fff001fece3 = t611;
    *(uint8_t*)0x7fff001fece2 = t612;
    *(uint8_t*)0x7fff001fece1 = t613;
    *(uint64_t*)0x7fff001fece0 = v5266;

    // 0x14143301c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5279;

    // 0x14143302a: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5292;

    // 0x14143303c: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5307;

    // 0x141433046: mov r9d, edx
    *(bytes<0>*)<sym> = t614;

    // 0x141433049: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t614;

    // 0x14143308a: mov qword ptr [rcx + rdx], r10
    *(uint64_t*)0x7fff001feca0 = v5307;

    // 0x1414330ac: and r11d, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x1414330af: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t616;
    *(uint8_t*)0x7fff001fedfe = t617;
    *(uint8_t*)0x7fff001fedfd = t618;
    *(uint8_t*)0x7fff001fedfc = t619;
    *(uint8_t*)0x7fff001fedfb = t620;
    *(uint8_t*)0x7fff001fedfa = t621;
    *(uint8_t*)0x7fff001fedf9 = t622;
    *(uint64_t*)0x7fff001fedf8 = v5438;

    // 0x1414330e0: mov ecx, edx
    *(bytes<0>*)<sym> = t623;

    // 0x141433116: mov ecx, edx
    *(bytes<0>*)<sym> = t624;

    // 0x141433148: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t625;
    *(uint8_t*)0x7fff001fee26 = t626;
    *(uint8_t*)0x7fff001fee25 = t627;
    *(uint8_t*)0x7fff001fee24 = t628;
    *(uint8_t*)0x7fff001fee23 = t629;
    *(uint8_t*)0x7fff001fee22 = t630;
    *(uint8_t*)0x7fff001fee21 = t631;
    *(uint64_t*)0x7fff001fee20 = v5524;

    // 0x14143314f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5646;

    // 0x141433167: cmp r9, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x14143316d: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t633;
    *(uint8_t*)0x7fff001fee2f = t633;

    // 0x141433193: mov ecx, edx
    *(bytes<0>*)<sym> = t634;

    // 0x1414331c2: cmp r11, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x1414331cb: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5784;

    // 0x1414331f5: mov ecx, edx
    *(bytes<0>*)<sym> = t636;

    // 0x141433201: mov r10d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x141433219: cmp r11, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x14143321f: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t639;

    // 0x141433242: mov ecx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x141433274: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t641;
    *(uint8_t*)0x7fff001fed2e = t642;
    *(uint8_t*)0x7fff001fed2d = t643;
    *(uint8_t*)0x7fff001fed2c = t644;
    *(uint8_t*)0x7fff001fed2b = t645;
    *(uint8_t*)0x7fff001fed2a = t646;
    *(uint8_t*)0x7fff001fed29 = t647;
    *(uint64_t*)0x7fff001fed28 = v5663;

    // 0x1414332ba: mov ecx, edx
    *(bytes<0>*)<sym> = t648;

    // 0x1414332ef: mov ecx, r8d
    *(bytes<0>*)<sym> = t649;

    // 0x141433303: movzx ecx, r10b
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x141433307: and ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t652;

    // 0x14143330a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t653;
    *(uint8_t*)0x7fff001fee06 = t654;
    *(uint8_t*)0x7fff001fee05 = t655;
    *(uint8_t*)0x7fff001fee04 = t656;
    *(uint8_t*)0x7fff001fee03 = t657;
    *(uint8_t*)0x7fff001fee02 = t658;
    *(uint8_t*)0x7fff001fee01 = t659;
    *(uint64_t*)0x7fff001fee00 = v6163;

    // 0x141433337: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6216;

    // 0x14143334e: cmp r13, rcx
    *(bytes<0>*)<sym> = t660;

    // 0x141433357: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6257;

    // 0x141433384: mov ecx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x14143339d: cmp r14, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x1414333b8: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t663;
    *(uint8_t*)0x7fff001fedae = t664;
    *(uint8_t*)0x7fff001fedad = t665;
    *(uint8_t*)0x7fff001fedac = t666;
    *(uint8_t*)0x7fff001fedab = t667;
    *(uint8_t*)0x7fff001fedaa = t668;
    *(uint8_t*)0x7fff001feda9 = t669;
    *(uint64_t*)0x7fff001feda8 = v6276;

    // 0x1414333d5: mov ecx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x1414333f7: mov r14d, r13d
    *(bytes<0>*)<sym> = t671;

    // 0x14143340f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t672;

    // 0x141433415: mov esi, edx
    *(bytes<0>*)<sym> = t673;

    // 0x141433417: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t673;

    // 0x141433440: mov ecx, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x141433456: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14143346d: mov qword ptr [rbx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xec;
    *(uint64_t*)0x7fff001ff008 = v6564;

    // 0x14143347b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t675;
    *(uint8_t*)0x7fff001fed8e = t676;
    *(uint8_t*)0x7fff001fed8d = t677;
    *(uint8_t*)0x7fff001fed8c = t678;
    *(uint8_t*)0x7fff001fed8b = t679;
    *(uint8_t*)0x7fff001fed8a = t680;
    *(uint8_t*)0x7fff001fed89 = t681;
    *(uint64_t*)0x7fff001fed88 = v6592;

    // 0x1414334c5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t682;
    *(uint8_t*)0x7fff001fee26 = t683;
    *(uint8_t*)0x7fff001fee25 = t684;
    *(uint8_t*)0x7fff001fee24 = t685;
    *(uint8_t*)0x7fff001fee23 = t686;
    *(uint8_t*)0x7fff001fee22 = t687;
    *(uint8_t*)0x7fff001fee21 = t688;
    *(uint64_t*)0x7fff001fee20 = v6693;

    // 0x141433540: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t689;
    *(uint8_t*)0x7fff001fed7e = t690;
    *(uint8_t*)0x7fff001fed7d = t691;
    *(uint8_t*)0x7fff001fed7c = t692;
    *(uint8_t*)0x7fff001fed7b = t693;
    *(uint8_t*)0x7fff001fed7a = t694;
    *(uint8_t*)0x7fff001fed79 = t695;
    *(uint64_t*)0x7fff001fed78 = v6801;

    // 0x14143359d: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414335a7: cmp r10, rdx
    *(bytes<0>*)<sym> = v6917;

    // 0x1414335c1: mov dword ptr [rdx + rax], ebx
    *(uint8_t*)0x7fff001feca3 = 0x13;
    *(uint8_t*)0x7fff001feca2 = 0x59;
    *(uint8_t*)0x7fff001feca1 = 0x38;
    *(uint32_t*)0x7fff001feca0 = 0x13593814;

    // 0x1414335e8: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6682;

    // 0x141433625: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t696;
    *(uint8_t*)0x7fff001fee46 = t697;
    *(uint8_t*)0x7fff001fee45 = t698;
    *(uint8_t*)0x7fff001fee44 = t699;
    *(uint8_t*)0x7fff001fee43 = t700;
    *(uint8_t*)0x7fff001fee42 = t701;
    *(uint8_t*)0x7fff001fee41 = t702;
    *(uint64_t*)0x7fff001fee40 = v7132;

    // 0x141433628: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t703;
    *(uint8_t*)0x7fff001fee4e = t704;
    *(uint8_t*)0x7fff001fee4d = t705;
    *(uint8_t*)0x7fff001fee4c = t706;
    *(uint8_t*)0x7fff001fee4b = t707;
    *(uint8_t*)0x7fff001fee4a = t708;
    *(uint8_t*)0x7fff001fee49 = t709;
    *(uint64_t*)0x7fff001fee48 = v7122;

    // 0x1414336bc: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t710;
    *(uint8_t*)0x7fff001fee76 = t711;
    *(uint8_t*)0x7fff001fee75 = t712;
    *(uint8_t*)0x7fff001fee74 = t713;
    *(uint8_t*)0x7fff001fee73 = t714;
    *(uint8_t*)0x7fff001fee72 = t715;
    *(uint8_t*)0x7fff001fee71 = t716;
    *(uint64_t*)0x7fff001fee70 = v7326;

    // 0x1414336c3: mov qword ptr [rsi + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t717;
    *(uint8_t*)0x7fff001feece = t718;
    *(uint8_t*)0x7fff001feecd = t719;
    *(uint8_t*)0x7fff001feecc = t720;
    *(uint8_t*)0x7fff001feecb = t721;
    *(uint8_t*)0x7fff001feeca = t722;
    *(uint8_t*)0x7fff001feec9 = t723;
    *(uint64_t*)0x7fff001feec8 = v7345;

    // 0x141433772: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7550;

    // 0x141433795: mov qword ptr [r15 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7581;

    // 0x1414337e4: mov qword ptr [r15 + 0x128], r10
    *(uint64_t*)0x7fff001fef68 = v7648;

    // 0x141433831: mov ebx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t673;

    // 0x14143386a: mov edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t639;

    // 0x141433872: movzx eax, dl
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x14143387c: and edx, eax
    *(bytes<0>*)<sym> = t726;

    // 0x1414338a7: and ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t727;

    // 0x1414338c6: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t728;
    *(uint8_t*)0x7fff001fef96 = t729;
    *(uint8_t*)0x7fff001fef95 = t730;
    *(uint8_t*)0x7fff001fef94 = t731;
    *(uint8_t*)0x7fff001fef93 = t732;
    *(uint8_t*)0x7fff001fef92 = t733;
    *(uint8_t*)0x7fff001fef91 = t734;
    *(uint64_t*)0x7fff001fef90 = v7710;

    // 0x1414338cd: mov qword ptr [r15 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7939;

    // 0x1414338d4: mov qword ptr [r15 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7947;

    // 0x141433969: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t735;
    *(uint8_t*)0x7fff001fefb6 = t736;
    *(uint8_t*)0x7fff001fefb5 = t737;
    *(uint8_t*)0x7fff001fefb4 = t738;
    *(uint8_t*)0x7fff001fefb3 = t739;
    *(uint8_t*)0x7fff001fefb2 = t740;
    *(uint8_t*)0x7fff001fefb1 = t741;
    *(uint64_t*)0x7fff001fefb0 = v8162;

    // 0x1414339a9: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8228;

    // 0x1414339b0: mov qword ptr [r15 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8236;

    // 0x141433a19: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t742;
    *(uint8_t*)0x7fff001fefde = t743;
    *(uint8_t*)0x7fff001fefdd = t744;
    *(uint8_t*)0x7fff001fefdc = t745;
    *(uint8_t*)0x7fff001fefdb = t746;
    *(uint8_t*)0x7fff001fefda = t747;
    *(uint8_t*)0x7fff001fefd9 = t748;
    *(uint64_t*)0x7fff001fefd8 = v8356;

    // 0x14043eab3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x14043eab8;

    // 0x14043eac0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x14043eac4;

    // 0x14008ec7c: push r14
    *(uint8_t*)0x7fff001feff7 = t749;
    *(uint8_t*)0x7fff001feff6 = t750;
    *(uint8_t*)0x7fff001feff5 = t751;
    *(uint8_t*)0x7fff001feff4 = t752;
    *(uint8_t*)0x7fff001feff3 = t753;
    *(uint8_t*)0x7fff001feff2 = t754;
    *(uint8_t*)0x7fff001feff1 = t755;
    *(uint64_t*)0x7fff001feff0 = v8595;

    // 0x14008ec7e: push rsi
    *(uint8_t*)0x7fff001fefef = t756;
    *(uint8_t*)0x7fff001fefee = t757;
    *(uint8_t*)0x7fff001fefed = t758;
    *(uint8_t*)0x7fff001fefec = t759;
    *(uint8_t*)0x7fff001fefeb = t760;
    *(uint8_t*)0x7fff001fefea = t761;
    *(uint8_t*)0x7fff001fefe9 = t762;
    *(uint64_t*)0x7fff001fefe8 = v8603;

    // 0x14008ec7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t763;
    *(uint8_t*)0x7fff001fefe6 = t764;
    *(uint8_t*)0x7fff001fefe5 = t765;
    *(uint8_t*)0x7fff001fefe4 = t766;
    *(uint8_t*)0x7fff001fefe3 = t767;
    *(uint8_t*)0x7fff001fefe2 = t768;
    *(uint8_t*)0x7fff001fefe1 = t769;
    *(uint64_t*)0x7fff001fefe0 = v8635;

    // 0x14008ec80: push rbx
    *(uint8_t*)0x7fff001fefdf = t770;
    *(uint8_t*)0x7fff001fefde = t771;
    *(uint8_t*)0x7fff001fefdd = t772;
    *(uint8_t*)0x7fff001fefdc = t773;
    *(uint8_t*)0x7fff001fefdb = t774;
    *(uint8_t*)0x7fff001fefda = t775;
    *(uint8_t*)0x7fff001fefd9 = t776;
    *(uint64_t*)0x7fff001fefd8 = v8633;

    // 0x14008ecc1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff097 = t777;
    *(uint8_t*)0x7fff001ff096 = t778;
    *(uint8_t*)0x7fff001ff095 = t779;
    *(uint8_t*)0x7fff001ff094 = t780;
    *(uint8_t*)0x7fff001ff093 = t781;
    *(uint8_t*)0x7fff001ff092 = t782;
    *(uint8_t*)0x7fff001ff091 = t783;
    *(uint64_t*)0x7fff001ff090 = v8719;

    // 0x14008ecfc: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xec;
    *(uint64_t*)0x7fff001fefa8 = 0x14008ecfe;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t784;
    *(uint8_t*)0x7fff001fefa6 = t785;
    *(uint8_t*)0x7fff001fefa5 = t786;
    *(uint8_t*)0x7fff001fefa4 = t787;
    *(uint8_t*)0x7fff001fefa3 = t788;
    *(uint8_t*)0x7fff001fefa2 = t789;
    *(uint8_t*)0x7fff001fefa1 = t790;
    *(uint64_t*)0x7fff001fefa0 = v8619;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8785;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t791;
    *(uint8_t*)0x7fff001fef96 = t792;
    *(uint8_t*)0x7fff001fef95 = t793;
    *(uint8_t*)0x7fff001fef94 = t794;
    *(uint8_t*)0x7fff001fef93 = t795;
    *(uint8_t*)0x7fff001fef92 = t796;
    *(uint8_t*)0x7fff001fef91 = t797;
    *(uint64_t*)0x7fff001fef90 = v8617;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v8593;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = t798;
    *(uint8_t*)0x7fff001fef86 = t799;
    *(uint8_t*)0x7fff001fef85 = t800;
    *(uint8_t*)0x7fff001fef84 = t801;
    *(uint8_t*)0x7fff001fef83 = t802;
    *(uint8_t*)0x7fff001fef82 = t803;
    *(uint8_t*)0x7fff001fef81 = t804;
    *(uint64_t*)0x7fff001fef80 = v8717;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t805;
    *(uint8_t*)0x7fff001fef7e = t806;
    *(uint8_t*)0x7fff001fef7d = t807;
    *(uint8_t*)0x7fff001fef7c = t808;
    *(uint8_t*)0x7fff001fef7b = t809;
    *(uint8_t*)0x7fff001fef7a = t810;
    *(uint8_t*)0x7fff001fef79 = t811;
    *(uint64_t*)0x7fff001fef78 = v8802;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = t812;
    *(uint8_t*)0x7fff001fef76 = t813;
    *(uint8_t*)0x7fff001fef75 = t814;
    *(uint8_t*)0x7fff001fef74 = t815;
    *(uint8_t*)0x7fff001fef73 = t816;
    *(uint8_t*)0x7fff001fef72 = t817;
    *(uint8_t*)0x7fff001fef71 = t818;
    *(uint64_t*)0x7fff001fef70 = v8625;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t819;
    *(uint8_t*)0x7fff001fef6e = t820;
    *(uint8_t*)0x7fff001fef6d = t821;
    *(uint8_t*)0x7fff001fef6c = t822;
    *(uint8_t*)0x7fff001fef6b = t823;
    *(uint8_t*)0x7fff001fef6a = t824;
    *(uint8_t*)0x7fff001fef69 = t825;
    *(uint64_t*)0x7fff001fef68 = v8809;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t826;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t827;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t828;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t829;
    *(uint8_t*)0x7fff001fef06 = t830;
    *(uint8_t*)0x7fff001fef05 = t831;
    *(uint8_t*)0x7fff001fef04 = t832;
    *(uint8_t*)0x7fff001fef03 = t833;
    *(uint8_t*)0x7fff001fef02 = t834;
    *(uint8_t*)0x7fff001fef01 = t835;
    *(uint64_t*)0x7fff001fef00 = v9002;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t836;
    *(uint8_t*)0x7fff001feefe = t837;
    *(uint8_t*)0x7fff001feefd = t838;
    *(uint8_t*)0x7fff001feefc = t839;
    *(uint8_t*)0x7fff001feefb = t840;
    *(uint8_t*)0x7fff001feefa = t841;
    *(uint8_t*)0x7fff001feef9 = t842;
    *(uint64_t*)0x7fff001feef8 = v8941;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t805;
    *(uint8_t*)0x7fff001feef6 = t806;
    *(uint8_t*)0x7fff001feef5 = t807;
    *(uint8_t*)0x7fff001feef4 = t808;
    *(uint8_t*)0x7fff001feef3 = t809;
    *(uint8_t*)0x7fff001feef2 = t810;
    *(uint8_t*)0x7fff001feef1 = t811;
    *(uint64_t*)0x7fff001feef0 = v8802;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t843;
    *(uint8_t*)0x7fff001feeee = t844;
    *(uint8_t*)0x7fff001feeed = t845;
    *(uint8_t*)0x7fff001feeec = t846;
    *(uint8_t*)0x7fff001feeeb = t847;
    *(uint8_t*)0x7fff001feeea = t848;
    *(uint8_t*)0x7fff001feee9 = t849;
    *(uint64_t*)0x7fff001feee8 = v9013;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t850;
    *(uint8_t*)0x7fff001feeb6 = t851;
    *(uint8_t*)0x7fff001feeb5 = t852;
    *(uint8_t*)0x7fff001feeb4 = t853;
    *(uint8_t*)0x7fff001feeb3 = t854;
    *(uint8_t*)0x7fff001feeb2 = t855;
    *(uint8_t*)0x7fff001feeb1 = t856;
    *(uint64_t*)0x7fff001feeb0 = v9194;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9231;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t857;
    *(uint8_t*)0x7fff001feea6 = t858;
    *(uint8_t*)0x7fff001feea5 = t859;
    *(uint8_t*)0x7fff001feea4 = t860;
    *(uint8_t*)0x7fff001feea3 = t861;
    *(uint8_t*)0x7fff001feea2 = t862;
    *(uint8_t*)0x7fff001feea1 = t863;
    *(uint64_t*)0x7fff001feea0 = v9244;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t864;
```
