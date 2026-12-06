# Devirtualized pseudocode — chain bdll_1803fc40e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fc40e` |
| seed | `0x212078c770dc1d2e` |
| insns_emulated | `4000` |
| expected_insns | `1696` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd0ff6c72d9b572a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1612 |
| raw mem_writes | 6152 |
| stmts after lifting | 3436 |
| constant-only writes before fold | 1437 |
| constant-only writes after fold  | 1437 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 854 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.96 |

## Final register state (meta.final_regs)

```
   rax = 0xb2f4871f4df2134c
   rcx = 0x0
   rdx = 0x7fff001feeb0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fede8
   rip = 0xd0ff6c72d9b572a2
```

## CSE common sub-expressions

```
    t1 = (v3160 + v2818)
    t2 = (v3175 - v3167)
    t3 = (v3177 + v2968)
    t4 = (v3215 + v3177)
    t5 = (v3258 - v3187)
    t6 = (v3187 + v3167)
    t7 = (v4274 ^ v4270)
    t8 = (v4276 * v4270)
    t9 = (v4287 >> 0x3c)
   t10 = (v4313 >> 0x20)
   t11 = zext<?>(v4324)
   t12 = (v4317 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t13 = (v4327 ^ v4283)
   t14 = (v4357 * v4270)
   t15 = (v4370 ^ v4368)
   t16 = (v4372 * v4368)
   t17 = (v4383 >> 0x3c)
   t18 = (v4392 >> 0x20)
   t19 = zext<?>(v4403)
   t20 = (v4396 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t21 = (v4406 ^ v4379)
   t22 = (v4413 * v4368)
   t23 = (v4428 ^ v4426)
   t24 = (v4430 * v4426)
   t25 = (v4441 >> 0x3c)
   t26 = (v4450 >> 0x20)
   t27 = zext<?>(v4461)
   t28 = (v4454 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t29 = (v4464 ^ v4437)
   t30 = (v4471 * v4426)
   t31 = (v4478 ^ v4364)
   t32 = (v4489 ^ v4482)
   t33 = (v4500 ^ v4498)
   t34 = (v4504 * v4498)
   t35 = (v4515 >> 0x3c)
   t36 = (v4524 >> 0x20)
   t37 = zext<?>(v4535)
   t38 = (v4528 >> (zext<64>(extract<7:0>(v4517)) & 0x3f))
   t39 = (v4538 ^ v4511)
   t40 = (v4545 * v4498)
   t41 = (v4552 ^ v4364)
   t42 = (v4563 ^ v4556)
   t43 = (v4424 ^ v4364)
   t44 = (v4645 + v4625)
   t45 = (v4565 | v4491)
   t46 = concat(0x0, ((v4668 == 1) ? 0x1 : 0x0))
   t47 = (v4674 ^ v4672)
   t48 = (v4676 * v4672)
   t49 = (v4687 >> 0x3c)
   t50 = (v4696 >> 0x20)
   t51 = zext<?>(v4707)
   t52 = (v4700 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
   t53 = concat(0x0, (((v4668 == 1) ? 0x1 : 0x0) & 0x1))
   t54 = (v4710 ^ v4683)
   t55 = (v4724 * v4672)
   t56 = (v4731 ^ v4364)
   t57 = concat(0x0, ((v4750 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4757)
   t59 = zext<?>(v4760)
   t60 = (v4783 ^ v4779)
   t61 = (v4785 * v4779)
   t62 = (v4796 >> 0x3c)
   t63 = (v4822 >> 0x1e)
   t64 = zext<?>(v4833)
   t65 = (v4826 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t66 = (v4836 ^ v4792)
   t67 = (v4852 ^ v4850)
   t68 = (v4854 * v4850)
   t69 = (v4865 >> 0x3c)
   t70 = (v4874 >> 0x1e)
   t71 = zext<?>(v4885)
   t72 = (v4878 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t73 = (v4843 * v4779)
   t74 = (v4888 ^ v4861)
   t75 = (v4899 * v4850)
   t76 = (v4906 ^ v4895)
   t77 = (v4919 ^ v4917)
   t78 = (v4921 * v4917)
   t79 = (v4932 >> 0x3c)
   t80 = (v4941 >> 0x1e)
   t81 = zext<?>(v4956)
   t82 = (v4949 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t83 = (v4966 ^ v4910)
   t84 = (v4959 ^ v4928)
   t85 = (v4975 * v4917)
   t86 = (v4982 ^ v4895)
   t87 = (v4995 ^ v4993)
   t88 = (v4997 * v4993)
   t89 = (v5008 >> 0x3c)
   t90 = (v5017 >> 0x1e)
   t91 = zext<?>(v5028)
   t92 = (v5021 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t93 = (v5038 ^ v4986)
   t94 = (v5040 | v4968)
   t95 = (v5031 ^ v5004)
   t96 = (v5067 * v4993)
   t97 = (v5074 ^ v4895)
   t98 = (v4661 * v4761)
   t99 = (v4621 - v5085)
  t100 = (v5119 + v5100)
  t101 = (v5140 ^ v5078)
  t102 = concat(0x0, ((v5154 == 1) ? 0x1 : 0x0))
  t103 = (v5149 | v5054)
  t104 = concat(0x0, ((v5177 == 0) ? 0x1 : 0x0))
  t105 = (v5251 * v3067)
  t106 = (v5253 >> 0x29)
  t107 = zext<?>(v5284)
  t108 = (v5314 >>a 0x39)
  t109 = (v5323 >> 0x29)
  t110 = zext<?>(v5343)
  t111 = zext<?>(v5352)
  t112 = zext<?>(v5355)
  t113 = zext<?>(v5363)
  t114 = (v5374 & v5376)
  t115 = (v5316 + v5229)
  t116 = (v5389 & v5376)
  t117 = concat(0x0, (((~(v5400) & ~(v5404)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5417)
  t119 = (v5437 | v5387)
  t120 = (v5446 + v5316)
  t121 = (v5461 - v5439)
  t122 = (v5477 & v5376)
  t123 = concat(0x0, (((~(v5499) & ~(v5503)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5516)
  t125 = (v5385 - v5439)
  t126 = (v5533 & v5376)
  t127 = concat(0x0, (((~(v5544) & ~(v5548)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5554)
  t129 = (v5570 & v5376)
  t130 = zext<?>(v5615)
  t131 = zext<?>(v5625)
  t132 = zext<?>(v5645)
  t133 = zext<?>(v5654)
  t134 = zext<?>(v5657)
  t135 = zext<?>(v5666)
  t136 = (v5439 - v5316)
  t137 = (v5682 - v5446)
  t138 = zext<?>(v5718)
  t139 = zext<?>(v5727)
  t140 = zext<?>(v5736)
  t141 = zext<?>(v5747)
  t142 = zext<?>(v5756)
  t143 = zext<?>(v5766)
  t144 = zext<?>(v5769)
  t145 = (v5815 & v5828)
  t146 = (v5837 + 0x9)
  t147 = (v5839 & v5828)
  t148 = zext<?>(v5871)
  t149 = zext<?>(v5888)
  t150 = (v5917 >> 0x3f)
  t151 = zext<?>(v5949)
  t152 = zext<?>(v5957)
  t153 = concat(0x0, extract<7:0>(v5957))
  t154 = zext<?>(v5983)
  t155 = zext<?>(v5992)
  t156 = zext<?>(v6001)
  t157 = zext<?>(v6010)
  t158 = (v6027 << 0x29)
  t159 = (v6046 + v5578)
  t160 = (v6063 ^ v6061)
  t161 = (v6067 * v6061)
  t162 = (v6078 >> 0x3c)
  t163 = concat(extract<63:8>(v5767), 0x9e)
  t164 = zext<?>(v6091)
  t165 = (v6087 >> 0x1e)
  t166 = zext<?>(v6101)
  t167 = (v6094 >> (zext<64>(extract<7:0>(v6080)) & 0x3f))
  t168 = (v6104 ^ v6074)
  t169 = (v6111 * v6061)
  t170 = (v6124 ^ v6122)
  t171 = (v6128 * v6122)
  t172 = (v6139 >> 0x3c)
  t173 = zext<?>(v6150)
  t174 = (v6148 >> 0x1e)
  t175 = zext<?>(v6160)
  t176 = (v6153 >> (zext<64>(extract<7:0>(v6141)) & 0x3f))
  t177 = (v6163 ^ v6135)
  t178 = (v6170 * v6122)
  t179 = (v6177 ^ v6118)
  t180 = (v6188 ^ v6181)
  t181 = (v6199 ^ v6197)
  t182 = (v6212 * v6197)
  t183 = (v6223 >> 0x3c)
  t184 = zext<?>(v6234)
  t185 = (v6232 >> 0x1e)
  t186 = zext<?>(v6244)
  t187 = (v6237 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t188 = (v6247 ^ v6219)
  t189 = (v6254 * v6197)
  t190 = (v6261 ^ v6118)
  t191 = (v6272 ^ v6265)
  t192 = (v6283 ^ v6281)
  t193 = (v6285 * v6281)
  t194 = (v6296 >> 0x3c)
  t195 = zext<?>(v6307)
  t196 = (v6305 >> 0x1e)
  t197 = zext<?>(v6317)
  t198 = (v6310 >> (zext<64>(extract<7:0>(v6298)) & 0x3f))
  t199 = (v6274 | v6190)
  t200 = (v6320 ^ v6292)
  t201 = (v6334 * v6281)
  t202 = (v6341 ^ v6118)
  t203 = (v6352 ^ v6345)
  t204 = (v6354 | v6327)
  t205 = concat(0x0, ~(extract<7:0>(v5957)))
  t206 = concat(extract<63:8>(v6327), ((v6366 == 0) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v6327), (((v6366 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v5957))))
  t208 = concat(extract<63:8>(v5862), 0x3a)
  t209 = zext<?>(v6381)
  t210 = concat(extract<63:8>(v6382), (0x3a ^ (((v6366 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v5957)))))
  t211 = concat(extract<63:8>(v6382), 0x0)
  t212 = concat(extract<63:8>(v6382), (((v6366 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v5957))))
  t213 = zext<?>(v6406)
  t214 = zext<?>(v6411)
  t215 = zext<?>(v6419)
  t216 = (v6435 & v6437)
  t217 = (v6450 + 0x8)
  t218 = zext<?>(v6462)
  t219 = (v6452 * v6463)
  t220 = (v6496 + v6433)
  t221 = (v6506 + v6481)
  t222 = (v6514 & v6437)
  t223 = zext<?>(v6537)
  t224 = zext<?>(v6559)
  t225 = concat(extract<63:8>(v6560), 0x3a)
  t226 = concat(extract<63:8>(v6407), (v6405 & 0x3a))
  t227 = (v6538 << 0x29)
  t228 = (v6585 | v6522)
  t229 = zext<?>(v6599)
  t230 = zext<?>(v6607)
  t231 = (v6615 >> 0x3f)
  t232 = zext<?>(v6635)
  t233 = concat(extract<63:8>(v6636), (extract<7:0>(v6617) ^ (v6405 & 0x3a)))
  t234 = zext<?>(v6656)
  t235 = concat(extract<63:8>(v6657), ((v6405 & 0x3a) ^ extract<7:0>(v6607)))
  t236 = concat(extract<63:8>(v6657), (((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))))
  t237 = (v6675 ^ v6673)
  t238 = (v6677 * v6673)
  t239 = (v6688 >> 0x3c)
  t240 = zext<?>(v6699)
  t241 = (v6697 >> 0x1e)
  t242 = zext<?>(v6709)
  t243 = (v6702 >> (zext<64>(extract<7:0>(v6690)) & 0x3f))
  t244 = concat(extract<63:8>(v6657), ((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607)))
  t245 = (v6728 ^ v6726)
  t246 = (v6730 * v6726)
  t247 = (v6741 >> 0x3c)
  t248 = zext<?>(v6752)
  t249 = (v6750 >> 0x1e)
  t250 = zext<?>(v6762)
  t251 = (v6755 >> (zext<64>(extract<7:0>(v6743)) & 0x3f))
  t252 = (v6712 ^ v6684)
  t253 = (v6772 * v6673)
  t254 = (v6765 ^ v6737)
  t255 = (v6783 * v6726)
  t256 = (v6790 ^ v6779)
  t257 = (v6803 ^ v6801)
  t258 = (v6805 * v6801)
  t259 = (v6816 >> 0x3c)
  t260 = zext<?>(v6827)
  t261 = (v6825 >> 0x1e)
  t262 = zext<?>(v6837)
  t263 = (v6830 >> (zext<64>(extract<7:0>(v6818)) & 0x3f))
  t264 = (v6847 ^ v6794)
  t265 = (v6840 ^ v6812)
  t266 = (v6856 * v6801)
  t267 = (v6863 ^ v6779)
  t268 = (v6592 ^ v6874)
  t269 = (v6876 * v6874)
  t270 = (v6887 >> 0x3c)
  t271 = zext<?>(v6898)
  t272 = (v6896 >> 0x1e)
  t273 = zext<?>(v6908)
  t274 = (v6901 >> (zext<64>(extract<7:0>(v6889)) & 0x3f))
  t275 = (v6918 ^ v6867)
  t276 = (v6920 | v6849)
  t277 = (v6911 ^ v6883)
  t278 = (v6934 * v6874)
  t279 = (v6941 ^ v6779)
  t280 = (v6952 ^ v6945)
  t281 = (v6954 | v6927)
  t282 = concat(extract<63:8>(v6883), ((v6966 == 0) ? 0x1 : 0x0))
  t283 = concat(extract<63:8>(v6657), ~(((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607))))
  t284 = concat(extract<63:8>(v6883), (((v6966 == 0) ? 0x1 : 0x0) & ~(((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607)))))
  t285 = concat(extract<63:8>(v6407), ((v6405 & 0x3a) ^ (((v6966 == 0) ? 0x1 : 0x0) & ~(((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607))))))
  t286 = concat(extract<63:8>(v6407), (((v6405 & 0x3a) ^ (((v6966 == 0) ? 0x1 : 0x0) & ~(((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607))))) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))))
  t287 = concat(extract<63:8>(v6407), ((((v6405 & 0x3a) ^ (((v6966 == 0) ? 0x1 : 0x0) & ~(((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607))))) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ (((v6966 == 0) ? 0x1 : 0x0) & ~(((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607))))))
  t288 = zext<?>(v7320)
  t289 = (v7408 + v7400)
  t290 = (v7509 + v7501)
  t291 = (v7521 + v5085)
  t292 = (v7555 + v7553)
  t293 = concat(0x0, ((v7683 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v7687)
  t295 = zext<?>(v7690)
  t296 = zext<?>(v7700)
  t297 = concat(extract<63:8>(v7321), ~(v7319))
  t298 = concat(0x0, (0x1 | ~(v7319)))
  t299 = zext<?>(v7718)
  t300 = zext<?>(v7721)
  t301 = -(v7763)
  t302 = (v7775 | v7777)
  t303 = (v7765 * v7779)
  t304 = (v7753 ^ v7801)
  t305 = (v7803 - v7763)
  t306 = (v7810 - v7797)
  t307 = (v7763 + v7830)
  t308 = -(v7830)
  t309 = (v7888 ^ v7801)
  t310 = (v7907 ^ v7801)
  t311 = (v7929 * v7922)
  t312 = (v7922 - v7915)
  t313 = (v7943 + v7915)
  t314 = (v7964 - v7947)
  t315 = (v8054 * (v2818 - v7488))
  t316 = (v8072 + v8076)
  t317 = (v7931 - v7947)
  t318 = (v8097 * v7773)
  t319 = (v8076 - v7947)
  t320 = (v8109 - v8105)
  t321 = (v7947 + v8105)
  t322 = (v7974 - v8105)
  t323 = (v8247 - v7947)
  t324 = (v8270 - v8105)
  t325 = (v2818 - v7488)
  t326 = (v8641 + v7488)
  t327 = (v8653 - v8645)
  t328 = (v8655 * v7779)
  t329 = (v8703 + v8701)
  t330 = (v8705 | v8682)
  t331 = zext<?>(v8719)
  t332 = zext<?>(v8727)
  t333 = zext<?>(v8741)
  t334 = concat(extract<63:8>(v8742), (extract<7:0>(v8741) + 0x62))
  t335 = concat(extract<63:8>(v8742), ((extract<7:0>(v8741) + 0x62) ^ 0xb9))
  t336 = concat(extract<63:16>(v8742), (zext<16>(((extract<7:0>(v8741) + 0x62) ^ 0xb9)) * 0x85))
  t337 = (v8667 + v8645)
  t338 = (v8830 * v8701)
  t339 = (v8853 - v8849)
  t340 = (v8893 + v5253)
  t341 = concat(0x0, (0xb9 & extract<7:0>((zext<16>(((extract<7:0>(v8741) + 0x62) ^ 0xb9)) * 0x85))))
  t342 = (v8809 << (zext<64>((0xb9 & extract<7:0>((zext<16>(((extract<7:0>(v8741) + 0x62) ^ 0xb9)) * 0x85)))) & 0x3f))
  t343 = (v8961 >> 0x2a)
  t344 = (v8901 >> 0x3f)
  t345 = (v8979 ^ v8977)
  t346 = (v8983 * v8977)
  t347 = (v8994 >> 0x3c)
  t348 = (v9003 >> 0x1e)
  t349 = zext<?>(v9016)
  t350 = (v9009 >> (zext<64>(extract<7:0>(v8996)) & 0x3f))
  t351 = concat(extract<63:8>(v9026), (extract<7:0>(v9026) & extract<7:0>(v8970)))
  t352 = concat(extract<63:8>(v9026), ((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970)))
  t353 = (v9019 ^ v8990)
  t354 = (v9042 * v8977)
  t355 = (v9055 ^ v9053)
  t356 = (v9057 * v9053)
  t357 = (v9068 >> 0x3c)
  t358 = (v9077 >> 0x1e)
  t359 = zext<?>(v9088)
  t360 = (v9081 >> (zext<64>(extract<7:0>(v9070)) & 0x3f))
  t361 = (v9091 ^ v9064)
  t362 = (v9098 * v9053)
  t363 = (v9049 ^ v9105)
  t364 = (v9116 ^ v9109)
  t365 = (v9129 ^ v9125)
  t366 = (v9131 * v9125)
  t367 = (v9142 >> 0x3c)
  t368 = (v9151 >> 0x1e)
  t369 = zext<?>(v9162)
  t370 = (v9155 >> (zext<64>(extract<7:0>(v9144)) & 0x3f))
  t371 = (v9165 ^ v9138)
  t372 = (v9172 * v9125)
  t373 = (v9179 ^ v9105)
  t374 = (v9190 ^ v9183)
  t375 = (v9192 | v9118)
  t376 = (v9208 ^ v9206)
  t377 = (v9210 * v9206)
  t378 = (v9221 >> 0x3c)
  t379 = (v9230 >> 0x1e)
  t380 = zext<?>(v9241)
  t381 = (v9234 >> (zext<64>(extract<7:0>(v9223)) & 0x3f))
  t382 = (v9244 ^ v9217)
  t383 = (v9251 * v9206)
  t384 = (v9258 ^ v9105)
  t385 = (v9269 ^ v9262)
  t386 = (v8963 - v8811)
  t387 = -(v8811)
  t388 = (v9339 & v9341)
  t389 = (v9271 | v9199)
  t390 = concat(extract<63:8>(v9026), ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))
  t391 = concat(extract<63:8>(v9223), ((v9374 == 0) ? 0x1 : 0x0))
  t392 = concat(extract<63:8>(v9223), (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970)))))
  t393 = concat(extract<63:8>(v9127), 0x3a)
  t394 = concat(extract<63:8>(v9127), (0x3a ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))))
  t395 = concat(extract<63:8>(v9127), ((0x3a ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))) & v6632))
  t396 = (v9403 + v8849)
  t397 = (v9405 - v9350)
  t398 = (v9403 - v9350)
  t399 = (v9423 >> 0x29)
  t400 = zext<?>(v9454)
  t401 = zext<?>(v9463)
  t402 = zext<?>(v9472)
  t403 = zext<?>(v9481)
  t404 = zext<?>(v9490)
  t405 = zext<?>(v9499)
  t406 = concat(extract<63:8>(v9127), (((0x3a ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))) & v6632) ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))))
  t407 = concat(extract<63:8>(v9127), ((((0x3a ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))) & v6632) ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))) ^ 0x1))
  t408 = (v9415 & v9341)
  t409 = (v9407 & v9341)
  t410 = zext<?>(v9552)
  t411 = zext<?>(v9569)
  t412 = zext<?>(v9578)
  t413 = (v9579 << 0x29)
  t414 = (v9589 | v9537)
  t415 = zext<?>(v9603)
  t416 = zext<?>(v9611)
  t417 = (v8849 >> 0x3f)
  t418 = concat(extract<63:8>(v6407), ((v6405 & 0x3a) ^ extract<7:0>(v9619)))
  t419 = zext<?>(v9646)
  t420 = concat(extract<63:8>(v9647), (extract<7:0>(v9619) ^ extract<7:0>(v9611)))
  t421 = concat(extract<63:8>(v9647), ((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))))
  t422 = (v9665 ^ v9663)
  t423 = (v9667 * v9663)
  t424 = (v9678 >> 0x3c)
  t425 = concat(extract<63:8>(v9320), 0x9e)
  t426 = zext<?>(v9691)
  t427 = (v9687 >> 0x1e)
  t428 = zext<?>(v9701)
  t429 = (v9694 >> (zext<64>(extract<7:0>(v9680)) & 0x3f))
  t430 = concat(extract<63:8>(v9647), (((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611)))
  t431 = (v9720 ^ v9718)
  t432 = (v9722 * v9718)
  t433 = (v9733 >> 0x3c)
  t434 = zext<?>(v9744)
  t435 = (v9742 >> 0x1e)
  t436 = zext<?>(v9754)
  t437 = (v9747 >> (zext<64>(extract<7:0>(v9735)) & 0x3f))
  t438 = (v9704 ^ v9674)
  t439 = (v9764 * v9663)
  t440 = (v9757 ^ v9729)
  t441 = (v9775 * v9718)
  t442 = (v9771 ^ v9782)
  t443 = (v9795 ^ v9793)
  t444 = (v9797 * v9793)
  t445 = (v9808 >> 0x3c)
  t446 = zext<?>(v9819)
  t447 = (v9817 >> 0x1e)
  t448 = zext<?>(v9829)
  t449 = (v9822 >> (zext<64>(extract<7:0>(v9810)) & 0x3f))
  t450 = (v9839 ^ v9786)
  t451 = (v9832 ^ v9804)
  t452 = (v9848 * v9793)
  t453 = (v9855 ^ v9782)
  t454 = (v9596 ^ v9866)
  t455 = (v9868 * v9866)
  t456 = (v9879 >> 0x3c)
  t457 = zext<?>(v9890)
  t458 = (v9888 >> 0x1e)
  t459 = zext<?>(v9900)
  t460 = (v9893 >> (zext<64>(extract<7:0>(v9881)) & 0x3f))
  t461 = (v9910 ^ v9859)
  t462 = (v9912 | v9841)
  t463 = (v9903 ^ v9875)
  t464 = (v9926 * v9866)
  t465 = (v9933 ^ v9782)
  t466 = (v9944 ^ v9937)
  t467 = (v9946 | v9919)
  t468 = concat(extract<63:8>(v9647), ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))
  t469 = concat(extract<63:8>(v9975), ((v9958 == 0) ? 0x1 : 0x0))
  t470 = concat(extract<63:8>(v9975), (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611)))))
  t471 = concat(extract<63:8>(v9619), (extract<7:0>(v9619) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))))
  t472 = concat(extract<63:8>(v9619), ((extract<7:0>(v9619) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))) & v9643))
  t473 = concat(extract<63:8>(v9619), (((extract<7:0>(v9619) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))) & v9643) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))))
  t474 = concat(extract<63:8>(v9619), ((((extract<7:0>(v9619) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))) & v9643) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))) ^ 0x1))
  t475 = concat(extract<63:8>(v9619), (((((extract<7:0>(v9619) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))) & v9643) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))) ^ 0x1) | ((((0x3a ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))) & v6632) ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))) ^ 0x1)))
  t476 = zext<?>(v10035)
  t477 = zext<?>(v10040)
  t478 = (v10041 * (v8863 + v9350))
  t479 = (v10048 + v8849)
  t480 = (v10052 + v10060)
  t481 = zext<?>(v10066)
  t482 = (v10052 - v10067)
  t483 = zext<?>(v10088)
  t484 = zext<?>(v10097)
  t485 = zext<?>(v10106)
  t486 = zext<?>(v10114)
  t487 = (v10074 & v10060)
  t488 = (v10064 & v10060)
  t489 = concat(0x0, ((v10146 == 0) ? 0x1 : 0x0))
  t490 = zext<?>(v10158)
  t491 = zext<?>(v10180)
  t492 = (v10076 & v10060)
  t493 = zext<?>(v10206)
  t494 = zext<?>(v10215)
  t495 = (v10216 << 0x29)
  t496 = (v10224 | v10189)
  t497 = (v10240 ^ 0xffffffffffffffc0)
  t498 = (v10243 + 0x40)
  t499 = concat(extract<63:8>(v10231), 0x3a)
  t500 = concat(extract<63:8>(v10231), 0x0)
  t501 = zext<?>(v10267)
  t502 = concat(extract<63:8>(v10231), extract<7:0>((v10250 + v10250)))
  t503 = zext<?>(v10277)
  t504 = concat(extract<63:8>(v10278), (extract<7:0>((0x1f + v10250)) - extract<7:0>((v10250 + v10250))))
  t505 = concat(extract<63:8>(v10231), (extract<7:0>((v10250 + v10250)) - extract<7:0>(v10250)))
  t506 = zext<?>(v10298)
  t507 = zext<?>(v10301)
  t508 = concat(extract<63:8>(v10299), (extract<7:0>(v10250) & 0x1f))
  t509 = concat(extract<63:8>(v10231), ((extract<7:0>((v10250 + v10250)) - extract<7:0>(v10250)) + 0x1))
  t510 = concat(extract<63:8>(v10231), (((extract<7:0>((v10250 + v10250)) - extract<7:0>(v10250)) + 0x1) & 0x1f))
  t511 = concat(extract<63:8>(v10302), (extract<7:0>(v10250) >> 0x4))
  t512 = concat(extract<63:8>(v10302), ((extract<7:0>(v10250) >> 0x4) & 0x3))
  t513 = zext<?>(v10339)
  t514 = concat(extract<63:8>(v10280), (extract<7:0>((0x1f + v10250)) & 0x1f))
  t515 = concat(extract<63:8>(v10278), ((extract<7:0>((0x1f + v10250)) - extract<7:0>((v10250 + v10250))) & 0x1f))
  t516 = concat(extract<63:8>(v10302), (((extract<7:0>(v10250) >> 0x4) & 0x3) + zext<?>(v10363)))
  t517 = concat(extract<63:8>(v10302), (((((extract<7:0>(v10250) >> 0x4) & 0x3) + zext<?>(v10363)) + 0xff) + zext<?>(v10379)))
  t518 = concat(extract<63:8>(v10302), ((((((extract<7:0>(v10250) >> 0x4) & 0x3) + zext<?>(v10363)) + 0xff) + zext<?>(v10379)) - (extract<7:0>(v10339) + zext<?>(v10395))))
  t519 = zext<?>(v10409)
  t520 = concat(extract<63:8>(v10410), (extract<7:0>((0xffffffffffffffff + v10401)) | 0x1))
  t521 = concat(extract<63:8>(v10302), (((((((extract<7:0>(v10250) >> 0x4) & 0x3) + zext<?>(v10363)) + 0xff) + zext<?>(v10379)) - (extract<7:0>(v10339) + zext<?>(v10395))) - (extract<7:0>((0xffffffffffffffff + v10401)) | 0x1)))
  t522 = concat(extract<63:8>(v10302), ((((((((extract<7:0>(v10250) >> 0x4) & 0x3) + zext<?>(v10363)) + 0xff) + zext<?>(v10379)) - (extract<7:0>(v10339) + zext<?>(v10395))) - (extract<7:0>((0xffffffffffffffff + v10401)) | 0x1)) << 0x5))
  t523 = concat(extract<63:8>(v10302), (((((((((extract<7:0>(v10250) >> 0x4) & 0x3) + zext<?>(v10363)) + 0xff) + zext<?>(v10379)) - (extract<7:0>(v10339) + zext<?>(v10395))) - (extract<7:0>((0xffffffffffffffff + v10401)) | 0x1)) << 0x5) | (((extract<7:0>((v10250 + v10250)) - extract<7:0>(v10250)) + 0x1) & 0x1f)))
  t524 = (v10441 << (zext<64>((((((((((extract<7:0>(v10250) >> 0x4) & 0x3) + zext<?>(v10363)) + 0xff) + zext<?>(v10379)) - (extract<7:0>(v10339) + zext<?>(v10395))) - (extract<7:0>((0xffffffffffffffff + v10401)) | 0x1)) << 0x5) | (((extract<7:0>((v10250 + v10250)) - extract<7:0>(v10250)) + 0x1) & 0x1f))) & 0x3f))
  t525 = (v10450 >> 0x28)
  t526 = zext<?>(v10459)
  t527 = zext<?>(v10462)
  t528 = (v10470 & v10443)
  t529 = (v10472 >> 0x27)
  t530 = zext<?>(v10497)
  t531 = (v10500 & v10443)
  t532 = zext<?>(v10509)
  t533 = (v10443 >> 0x27)
  t534 = zext<?>(v10519)
  t535 = zext<?>(v10527)
  t536 = zext<?>(v10535)
  t537 = zext<?>(v10543)
  t538 = (v10544 + (v10502 * 0x2))
  t539 = zext<?>(v10556)
  t540 = (v10557 << 0x28)
  t541 = (v10578 | v10546)
  t542 = concat(extract<63:8>(v10544), 0xaa)
  t543 = (v10592 >> 0x2a)
  t544 = (v10596 + v10603)
  t545 = (v10603 + v3028)
  t546 = (v10689 - v10682)
  t547 = (v10699 + v10691)
  t548 = (v10701 * v8054)
  t549 = (v10715 + v10709)
  t550 = (v10742 & v8922)
  t551 = (v10759 | v10757)
  t552 = (v10585 + v10757)
  t553 = (v10770 - v10761)
  t554 = (v10750 - v10788)
  t555 = (v10768 & v10812)
  t556 = (v10778 & v10812)
  t557 = concat(0x0, (((~(v10837) & ~(v10841)) == 1) ? 0x1 : 0x0))
  t558 = (v10780 & v10812)
  t559 = zext<?>(v10860)
  t560 = (v10861 << 0x29)
  t561 = (v10845 - v10804)
  t562 = (v10887 + v10880)
  t563 = (v10933 << (zext<64>((0xb9 & extract<7:0>((zext<16>(((extract<7:0>(v8741) + 0x62) ^ 0xb9)) * 0x85)))) & 0x3f))
  t564 = (v10935 - v10954)
  t565 = zext<?>(v10986)
  t566 = (v10987 << 0x28)
  t567 = (v11013 - v10968)
  t568 = (v11015 + v11006)
  t569 = (v11084 - v11082)
  t570 = (v11086 * v6463)
  t571 = (v11094 + v11100)
  t572 = (v11294 - v11304)
  t573 = (v11314 + v11306)
  t574 = (v11304 + v2805)
  t575 = (v11352 * v4761)
  t576 = (v11346 - v11360)
  t577 = (v11372 + v11364)
  t578 = (v11394 + v11386)
  t579 = (v11432 + v11424)
  t580 = (v11416 + 0x5c1e6)
  t581 = (v11483 + v11475)
  t582 = (v11497 + v11360)
  t583 = (v11523 + v7616)
  t584 = (v11539 + v11531)
  t585 = (v11767 * v11765)
  t586 = (v11773 >> 0x20)
  t587 = (v11782 >> 0x3c)
  t588 = (v11775 >> (zext<64>(extract<7:0>(v11784)) & 0x3f))
  t589 = (v11791 ^ v11769)
  t590 = (v11798 * v11765)
  t591 = (v11805 ^ v11763)
  t592 = (v11816 * v11809)
  t593 = (v11822 ^ v11763)
  t594 = (v11824 ^ v11818)
  t595 = (v11838 * v11809)
  t596 = (v11844 ^ v11840)
  t597 = (v11853 * v11809)
  t598 = (v11859 - v11855)
  t599 = extract<63:56>(v2059)
  t600 = extract<55:48>(v2059)
  t601 = extract<47:40>(v2059)
  t602 = extract<39:32>(v2059)
  t603 = extract<31:24>(v2059)
  t604 = extract<23:16>(v2059)
  t605 = extract<15:8>(v2059)
  t606 = extract<63:56>(v2050)
  t607 = extract<55:48>(v2050)
  t608 = extract<47:40>(v2050)
  t609 = extract<39:32>(v2050)
  t610 = extract<31:24>(v2050)
  t611 = extract<23:16>(v2050)
  t612 = extract<15:8>(v2050)
  t613 = extract<63:56>(v2056)
  t614 = extract<55:48>(v2056)
  t615 = extract<47:40>(v2056)
  t616 = extract<39:32>(v2056)
  t617 = extract<31:24>(v2056)
  t618 = extract<23:16>(v2056)
  t619 = extract<15:8>(v2056)
  t620 = extract<63:56>(v2048)
  t621 = extract<55:48>(v2048)
  t622 = extract<47:40>(v2048)
  t623 = extract<39:32>(v2048)
  t624 = extract<31:24>(v2048)
  t625 = extract<23:16>(v2048)
  t626 = extract<15:8>(v2048)
  t627 = extract<63:56>(v2049)
  t628 = extract<55:48>(v2049)
  t629 = extract<47:40>(v2049)
  t630 = extract<39:32>(v2049)
  t631 = extract<31:24>(v2049)
  t632 = extract<23:16>(v2049)
  t633 = extract<15:8>(v2049)
  t634 = extract<63:56>(v2055)
  t635 = extract<55:48>(v2055)
  t636 = extract<47:40>(v2055)
  t637 = extract<39:32>(v2055)
  t638 = extract<31:24>(v2055)
  t639 = extract<23:16>(v2055)
  t640 = extract<15:8>(v2055)
  t641 = extract<63:56>(v2054)
  t642 = extract<55:48>(v2054)
  t643 = extract<47:40>(v2054)
  t644 = extract<39:32>(v2054)
  t645 = extract<31:24>(v2054)
  t646 = extract<23:16>(v2054)
  t647 = extract<15:8>(v2054)
  t648 = extract<63:56>(v2051)
  t649 = extract<55:48>(v2051)
  t650 = extract<47:40>(v2051)
  t651 = extract<39:32>(v2051)
  t652 = extract<31:24>(v2051)
  t653 = extract<23:16>(v2051)
  t654 = extract<15:8>(v2051)
  t655 = extract<63:56>(v2247)
  t656 = extract<55:48>(v2247)
  t657 = extract<47:40>(v2247)
  t658 = extract<39:32>(v2247)
  t659 = extract<31:24>(v2247)
  t660 = extract<23:16>(v2247)
  t661 = extract<15:8>(v2247)
  t662 = extract<63:56>(v2058)
  t663 = extract<55:48>(v2058)
  t664 = extract<47:40>(v2058)
  t665 = extract<39:32>(v2058)
  t666 = extract<31:24>(v2058)
  t667 = extract<23:16>(v2058)
  t668 = extract<15:8>(v2058)
  t669 = extract<63:56>(v2053)
  t670 = extract<55:48>(v2053)
  t671 = extract<47:40>(v2053)
  t672 = extract<39:32>(v2053)
  t673 = extract<31:24>(v2053)
  t674 = extract<23:16>(v2053)
  t675 = extract<15:8>(v2053)
  t676 = extract<63:56>(v2057)
  t677 = extract<55:48>(v2057)
  t678 = extract<47:40>(v2057)
  t679 = extract<39:32>(v2057)
  t680 = extract<31:24>(v2057)
  t681 = extract<23:16>(v2057)
  t682 = extract<15:8>(v2057)
  t683 = extract<63:56>(v2818)
  t684 = extract<55:48>(v2818)
  t685 = extract<47:40>(v2818)
  t686 = extract<39:32>(v2818)
  t687 = extract<31:24>(v2818)
  t688 = extract<23:16>(v2818)
  t689 = extract<15:8>(v2818)
  t690 = extract<63:56>(v2831)
  t691 = extract<55:48>(v2831)
  t692 = extract<47:40>(v2831)
  t693 = extract<39:32>(v2831)
  t694 = extract<31:24>(v2831)
  t695 = extract<23:16>(v2831)
  t696 = extract<15:8>(v2831)
  t697 = extract<63:56>(v3015)
  t698 = extract<55:48>(v3015)
  t699 = extract<47:40>(v3015)
  t700 = extract<39:32>(v3015)
  t701 = extract<31:24>(v3015)
  t702 = extract<23:16>(v3015)
  t703 = extract<15:8>(v3015)
  t704 = extract<63:56>(v3028)
  t705 = extract<55:48>(v3028)
  t706 = extract<47:40>(v3028)
  t707 = extract<39:32>(v3028)
  t708 = extract<31:24>(v3028)
  t709 = extract<23:16>(v3028)
  t710 = extract<15:8>(v3028)
  t711 = extract<63:56>(v3041)
  t712 = extract<55:48>(v3041)
  t713 = extract<47:40>(v3041)
  t714 = extract<39:32>(v3041)
  t715 = extract<31:24>(v3041)
  t716 = extract<23:16>(v3041)
  t717 = extract<15:8>(v3041)
  t718 = extract<63:56>(v3054)
  t719 = extract<55:48>(v3054)
  t720 = extract<47:40>(v3054)
  t721 = extract<39:32>(v3054)
  t722 = extract<31:24>(v3054)
  t723 = extract<23:16>(v3054)
  t724 = extract<15:8>(v3054)
  t725 = extract<63:56>(v3067)
  t726 = extract<55:48>(v3067)
  t727 = extract<47:40>(v3067)
  t728 = extract<39:32>(v3067)
  t729 = extract<31:24>(v3067)
  t730 = extract<23:16>(v3067)
  t731 = extract<15:8>(v3067)
  t732 = extract<63:56>(v3080)
  t733 = extract<55:48>(v3080)
  t734 = extract<47:40>(v3080)
  t735 = extract<39:32>(v3080)
  t736 = extract<31:24>(v3080)
  t737 = extract<23:16>(v3080)
  t738 = extract<15:8>(v3080)
  t739 = extract<31:0>(v4289)
  t740 = extract<31:0>(v4385)
  t741 = extract<31:0>(v4443)
  t742 = extract<31:0>(v4517)
  t743 = extract<63:56>(v4625)
  t744 = extract<55:48>(v4625)
  t745 = extract<47:40>(v4625)
  t746 = extract<39:32>(v4625)
  t747 = extract<31:24>(v4625)
  t748 = extract<23:16>(v4625)
  t749 = extract<15:8>(v4625)
  t750 = extract<31:0>(v4689)
  t751 = (v4735 - v4742)
  t752 = (((v4668 == 1) ? 0x1 : 0x0) & 0x1)
  t753 = zext<?>(v4756)
  t754 = (extract<31:0>(v4754) & v4757)
  t755 = extract<63:56>(v4761)
  t756 = extract<55:48>(v4761)
  t757 = extract<47:40>(v4761)
  t758 = extract<39:32>(v4761)
  t759 = extract<31:24>(v4760)
  t760 = extract<23:16>(v4760)
  t761 = extract<15:8>(v4760)
  t762 = extract<31:0>(v4798)
  t763 = extract<31:0>(v4867)
  t764 = extract<31:0>(v4934)
  t765 = extract<31:0>(v5010)
  t766 = extract<63:56>(v5047)
  t767 = extract<55:48>(v5047)
  t768 = extract<47:40>(v5047)
  t769 = extract<39:32>(v5047)
  t770 = extract<31:24>(v5047)
  t771 = extract<23:16>(v5047)
  t772 = extract<15:8>(v5047)
  t773 = extract<63:56>(v5085)
  t774 = extract<55:48>(v5085)
  t775 = extract<47:40>(v5085)
  t776 = extract<39:32>(v5085)
  t777 = extract<31:24>(v5085)
  t778 = extract<23:16>(v5085)
  t779 = extract<15:8>(v5085)
  t780 = extract<63:56>(v5100)
  t781 = extract<55:48>(v5100)
  t782 = extract<47:40>(v5100)
  t783 = extract<39:32>(v5100)
  t784 = extract<31:24>(v5100)
  t785 = extract<23:16>(v5100)
  t786 = extract<15:8>(v5100)
  t787 = extract<63:56>(v5121)
  t788 = extract<55:48>(v5121)
  t789 = extract<47:40>(v5121)
  t790 = extract<39:32>(v5121)
  t791 = extract<31:24>(v5121)
  t792 = extract<23:16>(v5121)
  t793 = extract<15:8>(v5121)
  t794 = extract<31:0>(v5156)
  t795 = extract<63:56>(v5253)
  t796 = extract<55:48>(v5253)
  t797 = extract<47:40>(v5253)
  t798 = extract<39:32>(v5253)
  t799 = extract<31:24>(v5253)
  t800 = extract<23:16>(v5253)
  t801 = extract<15:8>(v5253)
  t802 = (extract<31:0>(v5268) + 0x3b0aab)
  t803 = extract<63:56>(v5325)
  t804 = extract<55:48>(v5325)
  t805 = extract<47:40>(v5325)
  t806 = extract<39:32>(v5325)
  t807 = extract<31:24>(v5325)
  t808 = extract<23:16>(v5325)
  t809 = extract<15:8>(v5325)
  t810 = (v5284 + extract<31:0>(v5325))
  t811 = extract<31:0>(v5325)
  t812 = (v5352 | 0x3b0aab)
  t813 = (v5343 - v5355)
  t814 = (v5378 - v5391)
  t815 = (((~(v5400) & ~(v5404)) == 1) ? 0x1 : 0x0)
  t816 = extract<31:0>(v5408)
  t817 = (v5363 + extract<31:0>(v5408))
  t818 = extract<63:56>(v5469)
  t819 = extract<55:48>(v5469)
  t820 = extract<47:40>(v5469)
  t821 = extract<39:32>(v5469)
  t822 = extract<31:24>(v5469)
  t823 = extract<23:16>(v5469)
  t824 = extract<15:8>(v5469)
  t825 = -(v5490)
  t826 = (((~(v5499) & ~(v5503)) == 1) ? 0x1 : 0x0)
  t827 = extract<31:0>(v5507)
  t828 = (v5417 + extract<31:0>(v5507))
  t829 = (v5535 - v5391)
  t830 = (v5516 - extract<31:0>(v5552))
  t831 = extract<63:56>(v5578)
  t832 = extract<55:48>(v5578)
  t833 = extract<47:40>(v5578)
  t834 = extract<39:32>(v5578)
  t835 = extract<31:24>(v5578)
  t836 = extract<23:16>(v5578)
  t837 = extract<15:8>(v5578)
  t838 = extract<31:0>(v5613)
  t839 = extract<31:24>(v5355)
  t840 = extract<23:16>(v5355)
  t841 = extract<15:8>(v5355)
  t842 = extract<7:0>(v5355)
  t843 = (v5615 - v5355)
  t844 = extract<63:56>(v5626)
  t845 = extract<55:48>(v5626)
  t846 = extract<47:40>(v5626)
  t847 = extract<39:32>(v5626)
  t848 = extract<31:24>(v5625)
  t849 = extract<23:16>(v5625)
  t850 = extract<15:8>(v5625)
  t851 = (0x3b0aab + v5625)
  t852 = (v5645 + v5654)
  t853 = (v5657 - extract<31:0>(v5552))
  t854 = (v5355 - 0x3b0aab)
  t855 = (v5718 - extract<31:0>(v5613))
  t856 = (v5727 - v5654)
  t857 = (v5736 + extract<31:0>(v5552))
  t858 = extract<31:0>(v5552)
  t859 = (((~(v5544) & ~(v5548)) == 1) ? 0x1 : 0x0)
  t860 = (v5747 - v5766)
  t861 = extract<63:56>(v5690)
  t862 = extract<55:48>(v5690)
  t863 = extract<47:40>(v5690)
  t864 = extract<39:32>(v5690)
  t865 = extract<31:24>(v5690)
  t866 = extract<23:16>(v5690)
  t867 = extract<15:8>(v5690)
  t868 = extract<63:56>(v5815)
  t869 = extract<55:48>(v5815)
  t870 = extract<47:40>(v5815)
  t871 = extract<39:32>(v5815)
  t872 = extract<31:24>(v5815)
  t873 = extract<23:16>(v5815)
  t874 = extract<15:8>(v5815)
  t875 = (v5830 - 0x1)
  t876 = extract<31:24>(v5769)
  t877 = extract<23:16>(v5769)
  t878 = extract<15:8>(v5769)
  t879 = ((v5769 + 0xffffffff) + zext<?>(v5856))
  t880 = (v5847 - v5830)
  t881 = (v5871 + zext<?>(v5882))
  t882 = (v5888 >> 0x16)
  t883 = (v5949 & 0x1)
  t884 = (v5625 + 0x3b0aab)
  t885 = (v5983 + v5654)
  t886 = (v5992 + v5766)
  t887 = (v6001 - v5756)
  t888 = extract<63:56>(v6027)
  t889 = extract<55:48>(v6027)
  t890 = extract<47:40>(v6027)
  t891 = extract<39:32>(v6027)
  t892 = extract<31:24>(v6010)
  t893 = extract<23:16>(v6010)
  t894 = extract<15:8>(v6010)
  t895 = extract<31:0>(v6089)
  t896 = extract<31:0>(v6080)
  t897 = extract<31:0>(v6141)
  t898 = extract<63:56>(v6126)
  t899 = extract<55:48>(v6126)
  t900 = extract<47:40>(v6126)
  t901 = extract<39:32>(v6126)
  t902 = extract<31:24>(v6126)
  t903 = extract<23:16>(v6126)
  t904 = extract<15:8>(v6126)
  t905 = extract<31:0>(v6225)
  t906 = extract<31:0>(v6298)
  t907 = extract<31:0>(v6379)
  t908 = (((v6366 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v5957)))
  t909 = zext<?>(v6405)
  t910 = (v6406 & 0x1)
  t911 = (v6411 * v5769)
  t912 = extract<31:24>(v6419)
  t913 = extract<23:16>(v6419)
  t914 = extract<15:8>(v6419)
  t915 = extract<63:56>(v6463)
  t916 = extract<55:48>(v6463)
  t917 = extract<47:40>(v6463)
  t918 = extract<39:32>(v6463)
  t919 = extract<31:24>(v6462)
  t920 = extract<23:16>(v6462)
  t921 = extract<15:8>(v6462)
  t922 = extract<63:56>(v6481)
  t923 = extract<55:48>(v6481)
  t924 = extract<47:40>(v6481)
  t925 = extract<39:32>(v6481)
  t926 = extract<31:24>(v6481)
  t927 = extract<23:16>(v6481)
  t928 = extract<15:8>(v6481)
  t929 = (v6522 - v6439)
  t930 = ((v5554 + v6419) + zext<?>(v6531))
  t931 = extract<31:24>(v6548)
  t932 = extract<23:16>(v6548)
  t933 = extract<15:8>(v6548)
  t934 = extract<31:0>(v6548)
  t935 = (v6537 >> 0x16)
  t936 = (v6599 & 0x1)
  t937 = extract<63:56>(v6617)
  t938 = extract<55:48>(v6617)
  t939 = extract<47:40>(v6617)
  t940 = extract<39:32>(v6617)
  t941 = extract<31:24>(v6617)
  t942 = extract<23:16>(v6617)
  t943 = extract<15:8>(v6617)
  t944 = extract<31:0>(v6617)
  t945 = extract<63:56>(v6407)
  t946 = extract<55:48>(v6407)
  t947 = extract<47:40>(v6407)
  t948 = extract<39:32>(v6407)
  t949 = extract<31:24>(v6406)
  t950 = extract<23:16>(v6406)
  t951 = extract<15:8>(v6406)
  t952 = extract<31:0>(v6576)
  t953 = extract<31:0>(v6690)
  t954 = extract<31:0>(v6743)
  t955 = extract<31:0>(v6818)
  t956 = extract<31:0>(v6889)
  t957 = extract<63:56>(v7037)
  t958 = extract<55:48>(v7037)
  t959 = extract<47:40>(v7037)
  t960 = extract<39:32>(v7037)
  t961 = extract<31:24>(v7037)
  t962 = extract<23:16>(v7037)
  t963 = extract<15:8>(v7037)
  t964 = ((((v6405 & 0x3a) ^ (((v6966 == 0) ? 0x1 : 0x0) & ~(((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607))))) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ (((v6966 == 0) ? 0x1 : 0x0) & ~(((((v6405 & 0x3a) ^ extract<7:0>(v6607)) & (extract<7:0>(v6617) ^ (v6405 & 0x3a))) ^ extract<7:0>(v6607)))))
  t965 = zext<?>(v7319)
  t966 = extract<63:56>(v7488)
  t967 = extract<55:48>(v7488)
  t968 = extract<47:40>(v7488)
  t969 = extract<39:32>(v7488)
  t970 = extract<31:24>(v7488)
  t971 = extract<23:16>(v7488)
  t972 = extract<15:8>(v7488)
  t973 = extract<63:56>(v7616)
  t974 = extract<55:48>(v7616)
  t975 = extract<47:40>(v7616)
  t976 = extract<39:32>(v7616)
  t977 = extract<31:24>(v7616)
  t978 = extract<23:16>(v7616)
  t979 = extract<15:8>(v7616)
  t980 = extract<63:56>((v2818 - v7488))
  t981 = extract<55:48>((v2818 - v7488))
  t982 = extract<47:40>((v2818 - v7488))
  t983 = extract<39:32>((v2818 - v7488))
  t984 = extract<31:24>((v2818 - v7488))
  t985 = extract<23:16>((v2818 - v7488))
  t986 = extract<15:8>((v2818 - v7488))
  t987 = (v7687 & extract<31:0>(v7685))
  t988 = (v7690 | 0x1)
  t989 = (0x1 | ~(v7319))
  t990 = zext<?>(v7717)
  t991 = (v7718 & v7700)
  t992 = extract<63:56>(v7722)
  t993 = extract<55:48>(v7722)
  t994 = extract<47:40>(v7722)
  t995 = extract<39:32>(v7722)
  t996 = extract<31:24>(v7721)
  t997 = extract<23:16>(v7721)
  t998 = extract<15:8>(v7721)
  t999 = extract<63:56>(v7779)
  t1000 = extract<55:48>(v7779)
  t1001 = extract<47:40>(v7779)
  t1002 = extract<39:32>(v7779)
  t1003 = extract<31:24>(v7779)
  t1004 = extract<23:16>(v7779)
  t1005 = extract<15:8>(v7779)
  t1006 = extract<63:56>(v7858)
  t1007 = extract<55:48>(v7858)
  t1008 = extract<47:40>(v7858)
  t1009 = extract<39:32>(v7858)
  t1010 = extract<31:24>(v7858)
  t1011 = extract<23:16>(v7858)
  t1012 = extract<15:8>(v7858)
  t1013 = extract<63:56>(v8054)
  t1014 = extract<55:48>(v8054)
  t1015 = extract<47:40>(v8054)
  t1016 = extract<39:32>(v8054)
  t1017 = extract<63:56>(v8078)
  t1018 = extract<55:48>(v8078)
  t1019 = extract<47:40>(v8078)
  t1020 = extract<39:32>(v8078)
  t1021 = extract<31:24>(v8078)
  t1022 = extract<23:16>(v8078)
  t1023 = extract<15:8>(v8078)
  t1024 = (extract<31:0>(v8716) ^ 0x3f)
  t1025 = (0x16ea267d * v8719)
  t1026 = (v8727 + 0x9f7f225b)
  t1027 = extract<63:56>(v8863)
  t1028 = extract<55:48>(v8863)
  t1029 = extract<47:40>(v8863)
  t1030 = extract<39:32>(v8863)
  t1031 = extract<31:24>(v8863)
  t1032 = extract<23:16>(v8863)
  t1033 = extract<15:8>(v8863)
  t1034 = extract<63:56>(v8922)
  t1035 = extract<55:48>(v8922)
  t1036 = extract<47:40>(v8922)
  t1037 = extract<39:32>(v8922)
  t1038 = extract<31:24>(v8922)
  t1039 = extract<23:16>(v8922)
  t1040 = extract<15:8>(v8922)
  t1041 = extract<31:0>(v8996)
  t1042 = extract<31:0>(v9070)
  t1043 = extract<31:0>(v9144)
  t1044 = extract<31:0>(v9223)
  t1045 = extract<63:56>(v8811)
  t1046 = extract<55:48>(v8811)
  t1047 = extract<47:40>(v8811)
  t1048 = extract<39:32>(v8811)
  t1049 = extract<31:24>(v8811)
  t1050 = extract<23:16>(v8811)
  t1051 = extract<15:8>(v8811)
  t1052 = extract<63:56>(v9320)
  t1053 = extract<55:48>(v9320)
  t1054 = extract<47:40>(v9320)
  t1055 = extract<39:32>(v9320)
  t1056 = extract<31:24>(v9320)
  t1057 = extract<23:16>(v9320)
  t1058 = extract<15:8>(v9320)
  t1059 = extract<63:56>((v8863 + v9350))
  t1060 = extract<55:48>((v8863 + v9350))
  t1061 = extract<47:40>((v8863 + v9350))
  t1062 = extract<39:32>((v8863 + v9350))
  t1063 = extract<31:24>((v8863 + v9350))
  t1064 = extract<23:16>((v8863 + v9350))
  t1065 = extract<15:8>((v8863 + v9350))
  t1066 = (v8863 + v9350)
  t1067 = extract<63:56>(v8849)
  t1068 = extract<55:48>(v8849)
  t1069 = extract<47:40>(v8849)
  t1070 = extract<39:32>(v8849)
  t1071 = extract<31:24>(v8849)
  t1072 = extract<23:16>(v8849)
  t1073 = extract<15:8>(v8849)
  t1074 = extract<63:56>(v9436)
  t1075 = extract<55:48>(v9436)
  t1076 = extract<47:40>(v9436)
  t1077 = extract<39:32>(v9436)
  t1078 = extract<31:24>(v9436)
  t1079 = extract<23:16>(v9436)
  t1080 = extract<15:8>(v9436)
  t1081 = (extract<31:0>(v9436) - 0x3b0aab)
  t1082 = (v9454 + v5355)
  t1083 = (v9463 - extract<31:0>(v5325))
  t1084 = (v9472 - extract<31:0>(v5408))
  t1085 = (v9481 + extract<31:0>(v5552))
  t1086 = (v9490 - extract<31:0>(v5507))
  t1087 = (v9537 - v9343)
  t1088 = (v9499 + zext<?>(v9546))
  t1089 = (v9530 - 0x1)
  t1090 = ((v9552 + 0xffffffff) + zext<?>(v9563))
  t1091 = (v9569 - v6419)
  t1092 = (v9578 >> 0x16)
  t1093 = (v9603 & 0x1)
  t1094 = extract<31:0>(v9619)
  t1095 = extract<31:0>(v9689)
  t1096 = extract<31:0>(v9680)
  t1097 = extract<31:0>(v9735)
  t1098 = extract<31:0>(v9810)
  t1099 = extract<31:0>(v9881)
  t1100 = extract<63:56>(v9962)
  t1101 = extract<55:48>(v9962)
  t1102 = extract<47:40>(v9962)
  t1103 = extract<39:32>(v9962)
  t1104 = extract<31:24>(v9962)
  t1105 = extract<23:16>(v9962)
  t1106 = extract<15:8>(v9962)
  t1107 = extract<63:56>(v9975)
  t1108 = extract<55:48>(v9975)
  t1109 = extract<47:40>(v9975)
  t1110 = extract<39:32>(v9975)
  t1111 = extract<31:24>(v9975)
  t1112 = extract<23:16>(v9975)
  t1113 = extract<15:8>(v9975)
  t1114 = (((((extract<7:0>(v9619) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))) & v9643) ^ (((v9958 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9619) ^ extract<7:0>(v9611)) & ((v6405 & 0x3a) ^ extract<7:0>(v9619))) ^ extract<7:0>(v9611))))) ^ 0x1) | ((((0x3a ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))) & v6632) ^ (((v9374 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9026) & extract<7:0>(v8970)) ^ extract<7:0>(v8970))))) ^ 0x1))
  t1115 = zext<?>(v10034)
  t1116 = (v10035 & 0x1)
  t1117 = (extract<31:0>(v10062) & 0x1)
  t1118 = (v6010 - extract<31:0>(v10086))
  t1119 = (v10088 + v6419)
  t1120 = (v10106 * v10097)
  t1121 = (v10126 - v10060)
  t1122 = (v10119 - v10126)
  t1123 = ((v10114 + extract<31:0>(v10086)) + zext<?>(v10152))
  t1124 = extract<63:56>(v10167)
  t1125 = extract<55:48>(v10167)
  t1126 = extract<47:40>(v10167)
  t1127 = extract<39:32>(v10167)
  t1128 = extract<31:24>(v10167)
  t1129 = extract<23:16>(v10167)
  t1130 = extract<15:8>(v10167)
  t1131 = (v10158 + extract<31:0>(v10148))
  t1132 = (v10119 - v10189)
  t1133 = (0xffffffff - zext<?>(v10198))
  t1134 = (v10206 + v10180)
  t1135 = extract<31:0>((v10250 + v10250))
  t1136 = extract<31:0>((0x1f + v10250))
  t1137 = extract<31:0>(v10250)
  t1138 = (extract<31:0>(v10250) >> 0x5)
  t1139 = ((extract<7:0>((0x1f + v10250)) & 0x1f) - ((extract<7:0>((0x1f + v10250)) - extract<7:0>((v10250 + v10250))) & 0x1f))
  t1140 = ((((extract<7:0>((v10250 + v10250)) - extract<7:0>(v10250)) + 0x1) & 0x1f) - 0x1)
  t1141 = ((extract<7:0>((0x1f + v10250)) & 0x1f) - (extract<7:0>(v10250) & 0x1f))
  t1142 = extract<31:0>((0xffffffffffffffff + v10401))
  t1143 = extract<31:0>(v10452)
  t1144 = (v10459 & 0xfffff)
  t1145 = extract<63:56>(v10472)
  t1146 = extract<55:48>(v10472)
  t1147 = extract<47:40>(v10472)
  t1148 = extract<39:32>(v10472)
  t1149 = extract<31:24>(v10472)
  t1150 = extract<23:16>(v10472)
  t1151 = extract<15:8>(v10472)
  t1152 = extract<31:0>((v10490 + (v10463 * 0x2)))
  t1153 = extract<31:0>(v10443)
  t1154 = (extract<31:0>(v10512) & 0xe00000)
  t1155 = (v10519 | v10497)
  t1156 = (v10509 & 0xfffff)
  t1157 = extract<31:0>((v10536 + v10536))
  t1158 = (v10546 - v10544)
  t1159 = (v10527 + zext<?>(v10550))
  t1160 = extract<63:56>(v8321)
  t1161 = extract<55:48>(v8321)
  t1162 = extract<47:40>(v8321)
  t1163 = extract<39:32>(v8321)
  t1164 = extract<31:24>(v8321)
  t1165 = extract<23:16>(v8321)
  t1166 = extract<15:8>(v8321)
  t1167 = extract<63:56>(v10659)
  t1168 = extract<55:48>(v10659)
  t1169 = extract<47:40>(v10659)
  t1170 = extract<39:32>(v10659)
  t1171 = extract<31:24>(v10659)
  t1172 = extract<23:16>(v10659)
  t1173 = extract<15:8>(v10659)
  t1174 = (v10814 - v10821)
  t1175 = (v10821 - v10845)
  t1176 = (extract<31:0>(v10843) - zext<?>(v10854))
  t1177 = extract<63:56>(v10723)
  t1178 = extract<55:48>(v10723)
  t1179 = extract<47:40>(v10723)
  t1180 = extract<39:32>(v10723)
  t1181 = extract<31:24>(v10723)
  t1182 = extract<23:16>(v10723)
  t1183 = extract<15:8>(v10723)
  t1184 = (v10976 - v10536)
  t1185 = (extract<31:0>(v10452) + zext<?>(v10980))
  t1186 = extract<63:56>(v10946)
  t1187 = extract<55:48>(v10946)
  t1188 = extract<47:40>(v10946)
  t1189 = extract<39:32>(v10946)
  t1190 = extract<31:24>(v10946)
  t1191 = extract<23:16>(v10946)
  t1192 = extract<15:8>(v10946)
  t1193 = extract<63:56>(v11063)
  t1194 = extract<55:48>(v11063)
  t1195 = extract<47:40>(v11063)
  t1196 = extract<39:32>(v11063)
  t1197 = extract<31:24>(v11063)
  t1198 = extract<23:16>(v11063)
  t1199 = extract<15:8>(v11063)
  t1200 = extract<63:56>(v11456)
  t1201 = extract<55:48>(v11456)
  t1202 = extract<47:40>(v11456)
  t1203 = extract<39:32>(v11456)
  t1204 = extract<31:24>(v11456)
  t1205 = extract<23:16>(v11456)
  t1206 = extract<15:8>(v11456)
  t1207 = extract<63:56>(v11599)
  t1208 = extract<55:48>(v11599)
  t1209 = extract<47:40>(v11599)
  t1210 = extract<39:32>(v11599)
  t1211 = extract<31:24>(v11599)
  t1212 = extract<23:16>(v11599)
  t1213 = extract<15:8>(v11599)
  t1214 = extract<63:56>(v11603)
  t1215 = extract<55:48>(v11603)
  t1216 = extract<47:40>(v11603)
  t1217 = extract<39:32>(v11603)
  t1218 = extract<31:24>(v11603)
  t1219 = extract<23:16>(v11603)
  t1220 = extract<15:8>(v11603)
  t1221 = extract<63:56>(v11623)
  t1222 = extract<55:48>(v11623)
  t1223 = extract<47:40>(v11623)
  t1224 = extract<39:32>(v11623)
  t1225 = extract<31:24>(v11623)
  t1226 = extract<23:16>(v11623)
  t1227 = extract<15:8>(v11623)
  t1228 = extract<63:56>(v11619)
  t1229 = extract<55:48>(v11619)
  t1230 = extract<47:40>(v11619)
  t1231 = extract<39:32>(v11619)
  t1232 = extract<31:24>(v11619)
  t1233 = extract<23:16>(v11619)
  t1234 = extract<15:8>(v11619)
  t1235 = extract<63:56>(v11577)
  t1236 = extract<55:48>(v11577)
  t1237 = extract<47:40>(v11577)
  t1238 = extract<39:32>(v11577)
  t1239 = extract<31:24>(v11577)
  t1240 = extract<23:16>(v11577)
  t1241 = extract<15:8>(v11577)
  t1242 = extract<63:56>(v11633)
  t1243 = extract<55:48>(v11633)
  t1244 = extract<47:40>(v11633)
  t1245 = extract<39:32>(v11633)
  t1246 = extract<31:24>(v11633)
  t1247 = extract<23:16>(v11633)
  t1248 = extract<15:8>(v11633)
  t1249 = extract<63:56>(v11611)
  t1250 = extract<55:48>(v11611)
  t1251 = extract<47:40>(v11611)
  t1252 = extract<39:32>(v11611)
  t1253 = extract<31:24>(v11611)
  t1254 = extract<23:16>(v11611)
  t1255 = extract<15:8>(v11611)
  t1256 = extract<7:0>(v11855)
  t1257 = (0x2 * extract<7:0>(v11855))
  t1258 = (0x3 * extract<7:0>(v11855))
  t1259 = (0x4 * extract<7:0>(v11855))
  t1260 = (0x5 * extract<7:0>(v11855))
  t1261 = (0x6 * extract<7:0>(v11855))
  t1262 = (0x7 * extract<7:0>(v11855))
  t1263 = (0x8 * extract<7:0>(v11855))
  t1264 = (0x9 * extract<7:0>(v11855))
  t1265 = (0xa * extract<7:0>(v11855))
  t1266 = (0xb * extract<7:0>(v11855))
  t1267 = (0xc * extract<7:0>(v11855))
  t1268 = (0xd * extract<7:0>(v11855))
  t1269 = (0xe * extract<7:0>(v11855))
  t1270 = (0xf * extract<7:0>(v11855))
  t1271 = (0x10 * extract<7:0>(v11855))
  t1272 = (0x11 * extract<7:0>(v11855))
  t1273 = (0x12 * extract<7:0>(v11855))
  t1274 = (0x13 * extract<7:0>(v11855))
  t1275 = (0x14 * extract<7:0>(v11855))
  t1276 = (0x15 * extract<7:0>(v11855))
  t1277 = (0x16 * extract<7:0>(v11855))
  t1278 = (0x17 * extract<7:0>(v11855))
  t1279 = (0x18 * extract<7:0>(v11855))
  t1280 = (0x19 * extract<7:0>(v11855))
  t1281 = (0x1a * extract<7:0>(v11855))
  t1282 = (0x1b * extract<7:0>(v11855))
  t1283 = (0x1c * extract<7:0>(v11855))
  t1284 = (0x1d * extract<7:0>(v11855))
  t1285 = (0x1e * extract<7:0>(v11855))
  t1286 = (0x1f * extract<7:0>(v11855))
  t1287 = (0x20 * extract<7:0>(v11855))
  t1288 = (0x21 * extract<7:0>(v11855))
  t1289 = (0x22 * extract<7:0>(v11855))
  t1290 = (0x23 * extract<7:0>(v11855))
  t1291 = (0x24 * extract<7:0>(v11855))
  t1292 = (0x25 * extract<7:0>(v11855))
  t1293 = (0x26 * extract<7:0>(v11855))
  t1294 = (0x27 * extract<7:0>(v11855))
  t1295 = (0x28 * extract<7:0>(v11855))
  t1296 = (0x29 * extract<7:0>(v11855))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811a3242: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805db37b: mov rbp, rsp
    rbp = v2783;

    // 0x1805db385: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805db390: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1805db399: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805db3a5: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x1805db3f2: mov rdi, rcx
    rdi = v2921;

    // 0x1805db40b: mov rdx, rcx
    rdx = v2953;

    // 0x1805db40e: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1805db42a: mov rcx, r11
    rcx = v2957;

    // 0x1805db440: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1805db450: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1805db459: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1805db468: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1805db477: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1805db486: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1805db495: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1805db4a4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1805db4d1: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1805db4f2: add rax, rsi
    rax = t1;

    // 0x1805db4ff: sub rsi, rax
    rsi = t2;

    // 0x1805db502: lea rcx, [rsi + r14]
    rcx = t3;

    // 0x1805db506: imul rcx, rdi
    rcx = v3185;

    // 0x1805db514: mov r15, r9
    r15 = v3145;

    // 0x1805db528: mov r10, r9
    r10 = v3145;

    // 0x1805db53a: add rdi, rsi
    rdi = t4;

    // 0x1805db541: sub rdi, rcx
    rdi = t5;

    // 0x1805db544: add rdi, r10
    rdi = v3273;

    // 0x1805db547: add rcx, rax
    rcx = t6;

    // 0x1805db555: add rcx, rdi
    rcx = v3289;

    // 0x1805db573: mov rcx, r14
    rcx = v2968;

    // 0x1805db579: mov rax, rcx
    rax = v3335;

    // 0x1805db57c: mov r9, rcx
    r9 = v3335;

    // 0x1805db59a: imul rcx, rax
    rcx = v3368;

    // 0x1805db5b8: mov rcx, r9
    rcx = v3345;

    // 0x1805db5cb: imul rsi, rax
    rsi = v3439;

    // 0x1805db602: mov rax, r15
    rax = v3522;

    // 0x1805db61d: mov r11, rdi
    r11 = v3322;

    // 0x1805db620: mov rsi, rdi
    rsi = v3322;

    // 0x1805db627: mov rax, rdi
    rax = v3322;

    // 0x1805db63f: sub rcx, rdi
    rcx = v3602;

    // 0x1805db65a: mov r13, rdi
    r13 = v3322;

    // 0x1805db66b: mov rax, rdi
    rax = v3322;

    // 0x1805db66e: xor rax, rdx
    rax = v3682;

    // 0x1805db675: mov r10, rax
    r10 = v3693;

    // 0x1805db684: mov rbx, rax
    rbx = v3693;

    // 0x1805db6ad: mov rax, r11
    rax = v3572;

    // 0x1805db6b0: xor rax, rdi
    rax = v3768;

    // 0x1805db6b7: mov rdx, rax
    rdx = v3779;

    // 0x1805db6be: mov rsi, rax
    rsi = v3779;

    // 0x1805db6ed: mov rax, r11
    rax = v3572;

    // 0x1805db6f7: xor rax, r14
    rax = v3839;

    // 0x1805db6fe: mov rdi, rax
    rdi = v3861;

    // 0x1805db705: mov rbx, rax
    rbx = v3861;

    // 0x1805db73e: xor r11, rdx
    r11 = v3932;

    // 0x1805db745: mov rax, r11
    rax = v3941;

    // 0x1805db74c: mov rbx, r11
    rbx = v3941;

    // 0x1805db77e: mov r14, qword ptr [rbp - 0x48]
    r14 = v2844;

    // 0x1805db794: mov r13, qword ptr [rbp - 0x20]
    r13 = v3491;

    // 0x1805db7a9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2998;

    // 0x1805db7c2: imul r12, rax
    r12 = v3564;

    // 0x1805db7c9: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2921;

    // 0x1805db7cd: imul r15, rbx
    r15 = v4122;

    // 0x1805db7e4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2863;

    // 0x1805db7ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3145;

    // 0x1805db80b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3224;

    // 0x1805db81a: add rdi, rcx
    rdi = v4199;

    // 0x1805db829: sub rdi, rax
    rdi = v4238;

    // 0x1805db82c: add r13, rax
    r13 = v4246;

    // 0x1805db839: mov r9, qword ptr [rbp - 0x18]
    r9 = v2818;

    // 0x1805db83d: mov r8, r9
    r8 = v4272;

    // 0x1805db840: xor r8, rsi
    r8 = t7;

    // 0x1805db843: imul r8, rsi
    r8 = t8;

    // 0x1805db847: mov rdx, r8
    rdx = v4283;

    // 0x1805db84a: shr rdx, 0x3c
    rdx = t9;

    // 0x1805db855: mov r11, r8
    r11 = v4283;

    // 0x1805db85a: shr r11, cl
    r11 = t10;

    // 0x1805db85d: mov ecx, edx
    rcx = t11;

    // 0x1805db85f: shr r11, cl
    r11 = t12;

    // 0x1805db86a: add r13, rdi
    r13 = v4262;

    // 0x1805db871: xor r11, r8
    r11 = t13;

    // 0x1805db874: imul r11, rsi
    r11 = t14;

    // 0x1805db882: mov rdi, r9
    rdi = v4272;

    // 0x1805db885: xor rdi, rsi
    rdi = t15;

    // 0x1805db888: imul rdi, rsi
    rdi = t16;

    // 0x1805db88c: mov rdx, rdi
    rdx = v4379;

    // 0x1805db88f: shr rdx, 0x3c
    rdx = t17;

    // 0x1805db893: mov r8, rdi
    r8 = v4379;

    // 0x1805db898: shr r8, cl
    r8 = t18;

    // 0x1805db89b: mov ecx, edx
    rcx = t19;

    // 0x1805db89d: shr r8, cl
    r8 = t20;

    // 0x1805db8a0: xor r8, rdi
    r8 = t21;

    // 0x1805db8a3: imul r8, rsi
    r8 = t22;

    // 0x1805db8a7: mov r10, r8
    r10 = v4420;

    // 0x1805db8b4: mov rdi, r9
    rdi = v4272;

    // 0x1805db8b7: xor rdi, rsi
    rdi = t23;

    // 0x1805db8ba: imul rdi, rsi
    rdi = t24;

    // 0x1805db8be: mov rdx, rdi
    rdx = v4437;

    // 0x1805db8c1: shr rdx, 0x3c
    rdx = t25;

    // 0x1805db8c5: mov r8, rdi
    r8 = v4437;

    // 0x1805db8ca: shr r8, cl
    r8 = t26;

    // 0x1805db8cd: mov ecx, edx
    rcx = t27;

    // 0x1805db8cf: shr r8, cl
    r8 = t28;

    // 0x1805db8d2: xor r8, rdi
    r8 = t29;

    // 0x1805db8d5: imul r8, rsi
    r8 = t30;

    // 0x1805db8d9: xor r8, r11
    r8 = t31;

    // 0x1805db8e6: xor rsi, r8
    rsi = t32;

    // 0x1805db8f3: mov r8, r9
    r8 = v4272;

    // 0x1805db8f6: mov r15, r9
    r15 = v4272;

    // 0x1805db8f9: xor r8, rdi
    r8 = t33;

    // 0x1805db8fc: imul r8, rdi
    r8 = t34;

    // 0x1805db900: mov rdx, r8
    rdx = v4511;

    // 0x1805db903: shr rdx, 0x3c
    rdx = t35;

    // 0x1805db907: mov r9, r8
    r9 = v4511;

    // 0x1805db90c: shr r9, cl
    r9 = t36;

    // 0x1805db90f: mov ecx, edx
    rcx = t37;

    // 0x1805db911: shr r9, cl
    r9 = t38;

    // 0x1805db914: xor r9, r8
    r9 = t39;

    // 0x1805db917: imul r9, rdi
    r9 = t40;

    // 0x1805db91b: xor r9, r11
    r9 = t41;

    // 0x1805db928: xor rcx, r9
    rcx = t42;

    // 0x1805db92b: mov r9, rbx
    r9 = v4130;

    // 0x1805db948: mov r8, rdi
    r8 = v4583;

    // 0x1805db94b: imul r8, rdx
    r8 = v4596;

    // 0x1805db96a: imul r13, rdi
    r13 = v4619;

    // 0x1805db96e: xor r10, r11
    r10 = t43;

    // 0x1805db985: add rdx, r10
    rdx = t44;

    // 0x1805db988: mov r12, rdx
    r12 = v4653;

    // 0x1805db98b: or rcx, rsi
    rcx = t45;

    // 0x1805db98e: sete bl
    rbx = t46;

    // 0x1805db99b: mov rdi, r15
    rdi = v4502;

    // 0x1805db99e: xor rdi, rsi
    rdi = t47;

    // 0x1805db9a1: imul rdi, rsi
    rdi = t48;

    // 0x1805db9a5: mov rdx, rdi
    rdx = v4683;

    // 0x1805db9a8: shr rdx, 0x3c
    rdx = t49;

    // 0x1805db9ac: mov r8, rdi
    r8 = v4683;

    // 0x1805db9b1: shr r8, cl
    r8 = t50;

    // 0x1805db9b4: mov ecx, edx
    rcx = t51;

    // 0x1805db9b6: shr r8, cl
    r8 = t52;

    // 0x1805db9b9: and bl, r9b
    rbx = t53;

    // 0x1805db9bc: xor r8, rdi
    r8 = t54;

    // 0x1805db9bf: imul r8, rsi
    r8 = t55;

    // 0x1805db9c3: xor r8, r11
    r8 = t56;

    // 0x1805db9d8: sete cl
    rcx = t57;

    // 0x1805db9db: movzx eax, bl
    rax = t58;

    // 0x1805db9de: and ecx, eax
    rcx = t59;

    // 0x1805db9ee: mov r9, qword ptr [rbp - 0x58]
    r9 = v3015;

    // 0x1805db9f2: mov rdi, r9
    rdi = v4781;

    // 0x1805db9f5: xor rdi, rsi
    rdi = t60;

    // 0x1805db9f8: imul rdi, rsi
    rdi = t61;

    // 0x1805db9fc: mov rax, rdi
    rax = v4792;

    // 0x1805db9ff: shr rax, 0x3c
    rax = t62;

    // 0x1805dba0c: mov rdx, rdi
    rdx = v4792;

    // 0x1805dba11: shr rdx, cl
    rdx = t63;

    // 0x1805dba14: mov ecx, eax
    rcx = t64;

    // 0x1805dba16: shr rdx, cl
    rdx = t65;

    // 0x1805dba19: xor rdx, rdi
    rdx = t66;

    // 0x1805dba26: mov r10, r9
    r10 = v4781;

    // 0x1805dba29: xor r10, r8
    r10 = t67;

    // 0x1805dba2c: imul r10, r8
    r10 = t68;

    // 0x1805dba30: mov rax, r10
    rax = v4861;

    // 0x1805dba33: shr rax, 0x3c
    rax = t69;

    // 0x1805dba37: mov rdi, r10
    rdi = v4861;

    // 0x1805dba3c: shr rdi, cl
    rdi = t70;

    // 0x1805dba3f: mov ecx, eax
    rcx = t71;

    // 0x1805dba41: shr rdi, cl
    rdi = t72;

    // 0x1805dba44: imul rdx, rsi
    rdx = t73;

    // 0x1805dba48: xor rdi, r10
    rdi = t74;

    // 0x1805dba4b: imul rdi, r8
    rdi = t75;

    // 0x1805dba4f: xor rdi, rdx
    rdi = t76;

    // 0x1805dba5c: mov r11, r9
    r11 = v4781;

    // 0x1805dba5f: xor r11, r10
    r11 = t77;

    // 0x1805dba62: imul r11, r10
    r11 = t78;

    // 0x1805dba66: mov rax, r11
    rax = v4928;

    // 0x1805dba69: shr rax, 0x3c
    rax = t79;

    // 0x1805dba6d: mov rsi, r11
    rsi = v4928;

    // 0x1805dba75: shr rsi, cl
    rsi = t80;

    // 0x1805dba78: mov ecx, eax
    rcx = t81;

    // 0x1805dba7a: shr rsi, cl
    rsi = t82;

    // 0x1805dba87: xor r8, rdi
    r8 = t83;

    // 0x1805dba8a: xor rsi, r11
    rsi = t84;

    // 0x1805dba8d: imul rsi, r10
    rsi = t85;

    // 0x1805dba91: xor rsi, rdx
    rsi = t86;

    // 0x1805dba9e: mov r10, r9
    r10 = v4781;

    // 0x1805dbaa1: xor r10, rdi
    r10 = t87;

    // 0x1805dbaa4: imul r10, rdi
    r10 = t88;

    // 0x1805dbaa8: mov rax, r10
    rax = v5004;

    // 0x1805dbaab: shr rax, 0x3c
    rax = t89;

    // 0x1805dbaaf: mov r11, r10
    r11 = v5004;

    // 0x1805dbab4: shr r11, cl
    r11 = t90;

    // 0x1805dbab7: mov ecx, eax
    rcx = t91;

    // 0x1805dbab9: shr r11, cl
    r11 = t92;

    // 0x1805dbac6: xor rax, rsi
    rax = t93;

    // 0x1805dbac9: or rax, r8
    rax = t94;

    // 0x1805dbacc: mov rsi, rax
    rsi = v5047;

    // 0x1805dbad6: xor r11, r10
    r11 = t95;

    // 0x1805dbad9: imul r11, rdi
    r11 = t96;

    // 0x1805dbadd: xor r11, rdx
    r11 = t97;

    // 0x1805dbae0: imul r12, qword ptr [rbp - 0x70]
    r12 = t98;

    // 0x1805dbaec: sub r13, r12
    r13 = t99;

    // 0x1805dbb00: add rax, r13
    rax = t100;

    // 0x1805dbb16: xor rax, r11
    rax = t101;

    // 0x1805dbb19: sete cl
    rcx = t102;

    // 0x1805dbb21: or rax, rsi
    rax = t103;

    // 0x1805dbb24: setne cl
    rcx = t104;

    // 0x1805dbb52: mov r8, qword ptr [rbp - 0x28]
    r8 = v3132;

    // 0x1805dbb56: mov r11, r8
    r11 = v5229;

    // 0x1805dbb5d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3093;

    // 0x1805dbb64: mov r15, rbx
    r15 = v5240;

    // 0x1805dbb6b: mov r10, rsi
    r10 = v5192;

    // 0x1805dbb6e: imul r10, qword ptr [rbp - 0xd8]
    r10 = t105;

    // 0x1805dbb7d: shr r10, 0x29
    r10 = t106;

    // 0x1805dbb8b: add r10d, eax
    r10 = t107;

    // 0x1805dbb9a: mov rdi, r9
    rdi = v4781;

    // 0x1805dbb9d: sar rdi, cl
    rdi = t108;

    // 0x1805dbba0: mov rax, rdi
    rax = v5316;

    // 0x1805dbba3: shr rax, 0x29
    rax = t109;

    // 0x1805dbbae: add r10d, eax
    r10 = t110;

    // 0x1805dbbb1: mov ecx, eax
    rcx = t111;

    // 0x1805dbbb3: or ecx, r11d
    rcx = t112;

    // 0x1805dbbb6: sub r10d, ecx
    r10 = t113;

    // 0x1805dbbb9: mov r13d, ecx
    r13 = t112;

    // 0x1805dbbbc: mov rax, rdi
    rax = v5316;

    // 0x1805dbbc9: and rax, r12
    rax = t114;

    // 0x1805dbbcc: lea r14, [rdi + r8]
    r14 = t115;

    // 0x1805dbbd0: mov r9, r8
    r9 = v5229;

    // 0x1805dbbd3: mov rcx, r14
    rcx = v5385;

    // 0x1805dbbd6: and rcx, r12
    rcx = t116;

    // 0x1805dbbe1: seta al
    rax = t117;

    // 0x1805dbbea: add r10d, eax
    r10 = t118;

    // 0x1805dbbed: mov r8, rbx
    r8 = v5240;

    // 0x1805dbbf0: mov rax, rbx
    rax = v5240;

    // 0x1805dbbf6: mov rbx, rdi
    rbx = v5316;

    // 0x1805dbbf9: or rbx, r9
    rbx = t119;

    // 0x1805dbbfc: lea rdx, [r9 + r8]
    rdx = v5387;

    // 0x1805dbc04: mov r9, r8
    r9 = v5426;

    // 0x1805dbc07: add rdx, rdi
    rdx = t120;

    // 0x1805dbc0a: sub rdx, rbx
    rdx = t121;

    // 0x1805dbc0d: mov r8, rdx
    r8 = v5469;

    // 0x1805dbc14: and r8, r12
    r8 = t122;

    // 0x1805dbc1f: seta al
    rax = t123;

    // 0x1805dbc28: add r10d, eax
    r10 = t124;

    // 0x1805dbc2b: sub r14, rbx
    r14 = t125;

    // 0x1805dbc2e: mov rax, r14
    rax = v5525;

    // 0x1805dbc31: and rax, r12
    rax = t126;

    // 0x1805dbc3c: seta al
    rax = t127;

    // 0x1805dbc3f: sub r10d, eax
    r10 = t128;

    // 0x1805dbc45: sub rdx, r14
    rdx = v5469;

    // 0x1805dbc48: and rdx, r12
    rdx = t129;

    // 0x1805dbc57: mov r12, qword ptr [rbp - 0x148]
    r12 = v5325;

    // 0x1805dbc5e: mov edx, r12d
    rdx = t130;

    // 0x1805dbc68: sub edx, r13d
    rdx = t131;

    // 0x1805dbc6f: add r11d, edx
    r11 = t132;

    // 0x1805dbc72: mov r9d, dword ptr [rbp - 0x98]
    r9 = t133;

    // 0x1805dbc79: add r11d, r9d
    r11 = t134;

    // 0x1805dbc7c: sub r11d, eax
    r11 = t135;

    // 0x1805dbc82: sub rbx, rdi
    rbx = t136;

    // 0x1805dbc85: sub rbx, qword ptr [rbp - 0x38]
    rbx = t137;

    // 0x1805dbc89: sub r10d, ecx
    r10 = t128;

    // 0x1805dbc8c: sub r10d, r11d
    r10 = t128;

    // 0x1805dbc8f: mov esi, r13d
    rsi = t112;

    // 0x1805dbc99: sub esi, r8d
    rsi = t138;

    // 0x1805dbc9c: sub esi, r12d
    rsi = t139;

    // 0x1805dbc9f: sub esi, r9d
    rsi = t140;

    // 0x1805dbca2: mov r13d, r9d
    r13 = t133;

    // 0x1805dbca5: add esi, eax
    rsi = t141;

    // 0x1805dbca7: mov r9d, eax
    r9 = t142;

    // 0x1805dbcb0: mov r15d, dword ptr [rbp - 0x9c]
    r15 = t143;

    // 0x1805dbcb7: sub esi, r15d
    rsi = t144;

    // 0x1805dbcba: add esi, ecx
    rsi = t144;

    // 0x1805dbcd0: lea rax, [rbx + r14]
    rax = v5690;

    // 0x1805dbce5: and rax, rdx
    rax = t145;

    // 0x1805dbce8: lea rdi, [rbx + r14]
    rdi = v5690;

    // 0x1805dbcec: add rdi, 9
    rdi = t146;

    // 0x1805dbcf0: and rdi, rdx
    rdi = t147;

    // 0x1805dbcf7: lea edx, [rsi + r11]
    rdx = t144;

    // 0x1805dbcfe: adc esi, -1
    rsi = t148;

    // 0x1805dbd04: adc esi, r11d
    rsi = t149;

    // 0x1805dbd0e: mov r12, qword ptr [rbp - 0x28]
    r12 = v3132;

    // 0x1805dbd16: mov rax, qword ptr [rbp - 0x58]
    rax = v3015;

    // 0x1805dbd1a: shr rax, 0x3f
    rax = t150;

    // 0x1805dbd21: mov rax, qword ptr [rbp - 0x88]
    rax = v3093;

    // 0x1805dbd2f: shr esi, 0x16
    rsi = t151;

    // 0x1805dbd32: and esi, 1
    rsi = t152;

    // 0x1805dbd3b: xor bl, sil
    rbx = t153;

    // 0x1805dbd3e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5626;

    // 0x1805dbd42: add esi, r8d
    rsi = t154;

    // 0x1805dbd45: add esi, r13d
    rsi = t155;

    // 0x1805dbd48: add esi, r15d
    rsi = t156;

    // 0x1805dbd4b: sub esi, r9d
    rsi = t157;

    // 0x1805dbd4e: sub esi, ecx
    rsi = t157;

    // 0x1805dbd50: sub esi, r11d
    rsi = t157;

    // 0x1805dbd57: shl rsi, 0x29
    rsi = t158;

    // 0x1805dbd5b: add rsi, qword ptr [rbp - 0x30]
    rsi = t159;

    // 0x1805dbd69: mov r8, rsi
    r8 = v6053;

    // 0x1805dbd6c: mov r11, rsi
    r11 = v6053;

    // 0x1805dbd6f: xor r8, rax
    r8 = t160;

    // 0x1805dbd72: imul r8, rax
    r8 = t161;

    // 0x1805dbd76: mov rdi, r8
    rdi = v6074;

    // 0x1805dbd79: shr rdi, 0x3c
    rdi = t162;

    // 0x1805dbd7d: mov rsi, r8
    rsi = v6074;

    // 0x1805dbd80: mov r15b, byte ptr [rbp - 0x60]
    r15 = t163;

    // 0x1805dbd84: mov ecx, r15d
    rcx = t164;

    // 0x1805dbd87: shr rsi, cl
    rsi = t165;

    // 0x1805dbd8a: mov ecx, edi
    rcx = t166;

    // 0x1805dbd8c: shr rsi, cl
    rsi = t167;

    // 0x1805dbd8f: xor rsi, r8
    rsi = t168;

    // 0x1805dbd92: imul rsi, rax
    rsi = t169;

    // 0x1805dbda0: mov r8, r11
    r8 = v6065;

    // 0x1805dbda3: mov r13, r11
    r13 = v6065;

    // 0x1805dbda6: xor r8, rax
    r8 = t170;

    // 0x1805dbda9: imul r8, rax
    r8 = t171;

    // 0x1805dbdad: mov rdi, r8
    rdi = v6135;

    // 0x1805dbdb0: shr rdi, 0x3c
    rdi = t172;

    // 0x1805dbdb4: mov r14, r8
    r14 = v6135;

    // 0x1805dbdb7: mov ecx, r15d
    rcx = t173;

    // 0x1805dbdba: shr r14, cl
    r14 = t174;

    // 0x1805dbdbd: mov ecx, edi
    rcx = t175;

    // 0x1805dbdbf: shr r14, cl
    r14 = t176;

    // 0x1805dbdc2: xor r14, r8
    r14 = t177;

    // 0x1805dbdc5: imul r14, rax
    r14 = t178;

    // 0x1805dbdc9: xor r14, rsi
    r14 = t179;

    // 0x1805dbdd6: xor r11, r14
    r11 = t180;

    // 0x1805dbde3: mov r8, r13
    r8 = v6126;

    // 0x1805dbded: xor r8, rax
    r8 = t181;

    // 0x1805dbdf0: imul r8, rax
    r8 = t182;

    // 0x1805dbdf4: mov rdi, r8
    rdi = v6219;

    // 0x1805dbdf7: shr rdi, 0x3c
    rdi = t183;

    // 0x1805dbdfb: mov r14, r8
    r14 = v6219;

    // 0x1805dbdfe: mov ecx, r15d
    rcx = t184;

    // 0x1805dbe01: shr r14, cl
    r14 = t185;

    // 0x1805dbe04: mov ecx, edi
    rcx = t186;

    // 0x1805dbe06: shr r14, cl
    r14 = t187;

    // 0x1805dbe09: xor r14, r8
    r14 = t188;

    // 0x1805dbe0c: imul r14, rax
    r14 = t189;

    // 0x1805dbe10: xor r14, rsi
    r14 = t190;

    // 0x1805dbe1d: xor rax, r14
    rax = t191;

    // 0x1805dbe2a: mov r14, r13
    r14 = v6126;

    // 0x1805dbe2d: xor r14, r8
    r14 = t192;

    // 0x1805dbe30: imul r14, r8
    r14 = t193;

    // 0x1805dbe34: mov rdi, r14
    rdi = v6292;

    // 0x1805dbe37: shr rdi, 0x3c
    rdi = t194;

    // 0x1805dbe3b: mov r13, r14
    r13 = v6292;

    // 0x1805dbe3e: mov ecx, r15d
    rcx = t195;

    // 0x1805dbe41: shr r13, cl
    r13 = t196;

    // 0x1805dbe44: mov ecx, edi
    rcx = t197;

    // 0x1805dbe46: shr r13, cl
    r13 = t198;

    // 0x1805dbe49: or rax, r11
    rax = t199;

    // 0x1805dbe4c: xor r13, r14
    r13 = t200;

    // 0x1805dbe4f: imul r13, r8
    r13 = t201;

    // 0x1805dbe53: xor r13, rsi
    r13 = t202;

    // 0x1805dbe60: xor rcx, r13
    rcx = t203;

    // 0x1805dbe63: or rcx, rax
    rcx = t204;

    // 0x1805dbe66: not bl
    rbx = t205;

    // 0x1805dbe68: setne al
    rax = t206;

    // 0x1805dbe6b: and al, bl
    rax = t207;

    // 0x1805dbe6d: mov dl, byte ptr [rbp - 1]
    rdx = t208;

    // 0x1805dbe70: mov ecx, edx
    rcx = t209;

    // 0x1805dbe72: xor cl, al
    rcx = t210;

    // 0x1805dbe74: and cl, r12b
    rcx = t211;

    // 0x1805dbe77: xor cl, al
    rcx = t212;

    // 0x1805dbe79: movzx edi, cl
    rdi = t213;

    // 0x1805dbe7c: mov eax, edi
    rax = t213;

    // 0x1805dbe7e: and eax, 1
    rax = t214;

    // 0x1805dbe81: imul eax, dword ptr [rbp - 0x38]
    rax = t215;

    // 0x1805dbe85: mov esi, eax
    rsi = t215;

    // 0x1805dbe8a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5253;

    // 0x1805dbe91: mov rax, r8
    rax = v6433;

    // 0x1805dbe9e: and rax, rbx
    rax = t216;

    // 0x1805dbea1: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5563;

    // 0x1805dbea8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5690;

    // 0x1805dbeaf: lea r11, [rcx + r9]
    r11 = v6448;

    // 0x1805dbeb3: add r11, 8
    r11 = t217;

    // 0x1805dbeb7: mov ecx, edi
    rcx = t213;

    // 0x1805dbeb9: and ecx, 1
    rcx = t218;

    // 0x1805dbec3: imul r11, rcx
    r11 = t219;

    // 0x1805dbece: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5469;

    // 0x1805dbed2: add rcx, r8
    rcx = t220;

    // 0x1805dbed5: sub rcx, r9
    rcx = v6498;

    // 0x1805dbed8: add rcx, r11
    rcx = t221;

    // 0x1805dbedb: and rcx, rbx
    rcx = t222;

    // 0x1805dbee1: adc r10d, esi
    r10 = t223;

    // 0x1805dbeee: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2818;

    // 0x1805dbef2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3399;

    // 0x1805dbefd: mov eax, edx
    rax = t224;

    // 0x1805dbeff: xor al, r12b
    rax = t225;

    // 0x1805dbf02: and dil, al
    rdi = t226;

    // 0x1805dbf05: xor dil, r12b
    rdi = t226;

    // 0x1805dbf08: mov esi, r10d
    rsi = t223;

    // 0x1805dbf0b: shl r10, 0x29
    r10 = t227;

    // 0x1805dbf0f: or r10, rcx
    r10 = t228;

    // 0x1805dbf12: shr esi, 0x16
    rsi = t229;

    // 0x1805dbf15: and esi, 1
    rsi = t230;

    // 0x1805dbf18: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3067;

    // 0x1805dbf1f: shr rcx, 0x3f
    rcx = t231;

    // 0x1805dbf27: mov r9d, ecx
    r9 = t232;

    // 0x1805dbf2e: xor r9b, dil
    r9 = t233;

    // 0x1805dbf31: mov r12d, edi
    r12 = t234;

    // 0x1805dbf34: xor r12b, sil
    r12 = t235;

    // 0x1805dbf37: and r12b, r9b
    r12 = t236;

    // 0x1805dbf44: mov rbx, r10
    rbx = v6592;

    // 0x1805dbf47: xor rbx, r11
    rbx = t237;

    // 0x1805dbf4a: imul rbx, r11
    rbx = t238;

    // 0x1805dbf4e: mov rdi, rbx
    rdi = v6684;

    // 0x1805dbf51: shr rdi, 0x3c
    rdi = t239;

    // 0x1805dbf55: mov r8, rbx
    r8 = v6684;

    // 0x1805dbf58: mov ecx, r15d
    rcx = t240;

    // 0x1805dbf5b: shr r8, cl
    r8 = t241;

    // 0x1805dbf5e: mov ecx, edi
    rcx = t242;

    // 0x1805dbf60: shr r8, cl
    r8 = t243;

    // 0x1805dbf63: xor r12b, sil
    r12 = t244;

    // 0x1805dbf70: mov rsi, r10
    rsi = v6592;

    // 0x1805dbf73: xor rsi, rdx
    rsi = t245;

    // 0x1805dbf76: imul rsi, rdx
    rsi = t246;

    // 0x1805dbf7a: mov rdi, rsi
    rdi = v6737;

    // 0x1805dbf7d: shr rdi, 0x3c
    rdi = t247;

    // 0x1805dbf81: mov r14, rsi
    r14 = v6737;

    // 0x1805dbf84: mov ecx, r15d
    rcx = t248;

    // 0x1805dbf87: shr r14, cl
    r14 = t249;

    // 0x1805dbf8a: mov ecx, edi
    rcx = t250;

    // 0x1805dbf8c: shr r14, cl
    r14 = t251;

    // 0x1805dbf8f: xor r8, rbx
    r8 = t252;

    // 0x1805dbf92: imul r8, r11
    r8 = t253;

    // 0x1805dbf96: xor r14, rsi
    r14 = t254;

    // 0x1805dbf99: imul r14, rdx
    r14 = t255;

    // 0x1805dbf9d: xor r14, r8
    r14 = t256;

    // 0x1805dbfaa: mov rbx, r10
    rbx = v6592;

    // 0x1805dbfad: xor rbx, r11
    rbx = t257;

    // 0x1805dbfb0: imul rbx, r11
    rbx = t258;

    // 0x1805dbfb4: mov rdi, rbx
    rdi = v6812;

    // 0x1805dbfb7: shr rdi, 0x3c
    rdi = t259;

    // 0x1805dbfbb: mov rsi, rbx
    rsi = v6812;

    // 0x1805dbfbe: mov ecx, r15d
    rcx = t260;

    // 0x1805dbfc1: shr rsi, cl
    rsi = t261;

    // 0x1805dbfc4: mov ecx, edi
    rcx = t262;

    // 0x1805dbfc6: shr rsi, cl
    rsi = t263;

    // 0x1805dbfd3: xor rdx, r14
    rdx = t264;

    // 0x1805dbfd6: xor rsi, rbx
    rsi = t265;

    // 0x1805dbfd9: imul rsi, r11
    rsi = t266;

    // 0x1805dbfdd: xor rsi, r8
    rsi = t267;

    // 0x1805dbfea: xor r10, r11
    r10 = t268;

    // 0x1805dbfed: imul r10, r11
    r10 = t269;

    // 0x1805dbff1: mov rdi, r10
    rdi = v6883;

    // 0x1805dbff4: shr rdi, 0x3c
    rdi = t270;

    // 0x1805dbff8: mov rbx, r10
    rbx = v6883;

    // 0x1805dbffb: mov ecx, r15d
    rcx = t271;

    // 0x1805dbffe: shr rbx, cl
    rbx = t272;

    // 0x1805dc001: mov ecx, edi
    rcx = t273;

    // 0x1805dc003: shr rbx, cl
    rbx = t274;

    // 0x1805dc010: xor rcx, rsi
    rcx = t275;

    // 0x1805dc013: or rcx, rdx
    rcx = t276;

    // 0x1805dc016: xor rbx, r10
    rbx = t277;

    // 0x1805dc019: imul rbx, r11
    rbx = t278;

    // 0x1805dc01d: xor rbx, r8
    rbx = t279;

    // 0x1805dc02a: xor rdx, rbx
    rdx = t280;

    // 0x1805dc02d: or rdx, rcx
    rdx = t281;

    // 0x1805dc030: setne r10b
    r10 = t282;

    // 0x1805dc03e: mov r14, qword ptr [rbp - 0x40]
    r14 = v3145;

    // 0x1805dc042: mov r11, r14
    r11 = v6972;

    // 0x1805dc045: xor r11, rsi
    r11 = v6970;

    // 0x1805dc04c: mov r8, r11
    r8 = v6983;

    // 0x1805dc053: mov rax, qword ptr [rbp - 0x48]
    rax = v2844;

    // 0x1805dc061: mov rbx, r11
    rbx = v6983;

    // 0x1805dc079: mov rax, qword ptr [rbp - 0x128]
    rax = v3041;

    // 0x1805dc080: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3470;

    // 0x1805dc095: mov r13, r14
    r13 = v6972;

    // 0x1805dc098: mov rax, r14
    rax = v6972;

    // 0x1805dc09b: xor r13, rdx
    r13 = v7052;

    // 0x1805dc0a2: mov r8, r13
    r8 = v7065;

    // 0x1805dc0a9: mov r14, r13
    r14 = v7065;

    // 0x1805dc0cf: mov r11, rax
    r11 = v7056;

    // 0x1805dc0d2: xor r11, rsi
    r11 = v7120;

    // 0x1805dc0d9: mov r8, r11
    r8 = v7131;

    // 0x1805dc0e0: mov r13, r11
    r13 = v7131;

    // 0x1805dc108: mov rcx, rax
    rcx = v7056;

    // 0x1805dc10b: xor rcx, r14
    rcx = v7180;

    // 0x1805dc112: mov r8, rcx
    r8 = v7191;

    // 0x1805dc119: mov rax, rcx
    rax = v7191;

    // 0x1805dc11c: mov r15, rcx
    r15 = v7191;

    // 0x1805dc15b: not r12b
    r12 = t283;

    // 0x1805dc15e: and r10b, r12b
    r10 = t284;

    // 0x1805dc161: mov rax, qword ptr [rbp - 0x28]
    rax = v6576;

    // 0x1805dc165: xor al, r10b
    rax = t285;

    // 0x1805dc168: and al, r9b
    rax = t286;

    // 0x1805dc16b: xor al, r10b
    rax = t287;

    // 0x1805dc16e: movzx esi, al
    rsi = t288;

    // 0x1805dc171: mov rax, qword ptr [rbp - 0x90]
    rax = v2863;

    // 0x1805dc181: mov rdi, rax
    rdi = v7325;

    // 0x1805dc184: or rdi, qword ptr [rbp - 0x80]
    rdi = v5211;

    // 0x1805dc188: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5121;

    // 0x1805dc193: mov r15, rdi
    r15 = v7345;

    // 0x1805dc1ae: mov r8, qword ptr [rbp - 0x120]
    r8 = v2955;

    // 0x1805dc1b8: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5100;

    // 0x1805dc1bf: sub rcx, r11
    rcx = v7398;

    // 0x1805dc1cc: add rdx, rcx
    rdx = t289;

    // 0x1805dc1cf: mov rbx, rcx
    rbx = v7400;

    // 0x1805dc1d6: mov r9, rax
    r9 = v7391;

    // 0x1805dc1e0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3572;

    // 0x1805dc1e7: mov rcx, rax
    rcx = v7437;

    // 0x1805dc1f1: mov rdi, rax
    rdi = v7448;

    // 0x1805dc1f4: mov r14, rax
    r14 = v7448;

    // 0x1805dc215: mov r10, qword ptr [rbp - 0x20]
    r10 = v4338;

    // 0x1805dc219: mov r12, qword ptr [rax + r10]
    r12 = v7037;

    // 0x1805dc221: sub rbx, rdx
    rbx = v7418;

    // 0x1805dc22e: add rax, rbx
    rax = t290;

    // 0x1805dc231: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4600;

    // 0x1805dc23f: add r10, qword ptr [rbp - 0x168]
    r10 = t291;

    // 0x1805dc246: add r10, r11
    r10 = v7529;

    // 0x1805dc249: add r10, rdx
    r10 = v7537;

    // 0x1805dc24c: mov rdx, r10
    rdx = v7545;

    // 0x1805dc259: add r10, rdx
    r10 = t292;

    // 0x1805dc280: add r10, rax
    r10 = v7557;

    // 0x1805dc28b: or r9, r11
    r9 = v7594;

    // 0x1805dc29f: sete al
    rax = t293;

    // 0x1805dc2a2: mov ebx, dword ptr [rbp - 0x50]
    rbx = t294;

    // 0x1805dc2a5: and ebx, eax
    rbx = t295;

    // 0x1805dc2ad: or ebx, eax
    rbx = t296;

    // 0x1805dc2af: not sil
    rsi = t297;

    // 0x1805dc2b2: or al, sil
    rax = t298;

    // 0x1805dc2b5: movzx eax, al
    rax = t299;

    // 0x1805dc2b8: and eax, ebx
    rax = t300;

    // 0x1805dc2c8: mov r12, qword ptr [rbp - 0x48]
    r12 = v2844;

    // 0x1805dc2dc: mov rax, qword ptr [rbp - 0x88]
    rax = v3093;

    // 0x1805dc2e3: mov r8, qword ptr [rbp - 0x118]
    r8 = v2831;

    // 0x1805dc2ea: sub rax, r8
    rax = t301;

    // 0x1805dc2ed: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4761;

    // 0x1805dc2f1: mov rbx, rsi
    rbx = v7773;

    // 0x1805dc2f4: mov r11, qword ptr [rbp - 0x140]
    r11 = v4583;

    // 0x1805dc2fb: or rbx, r11
    rbx = t302;

    // 0x1805dc302: imul rax, rbx
    rax = t303;

    // 0x1805dc306: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3080;

    // 0x1805dc30d: xor r10, rbx
    r10 = t304;

    // 0x1805dc310: sub r10, r8
    r10 = t305;

    // 0x1805dc313: sub r10, rax
    r10 = t306;

    // 0x1805dc31a: add r10, rax
    r10 = v7797;

    // 0x1805dc31d: add r8, r10
    r8 = t307;

    // 0x1805dc320: neg r10
    r10 = t308;

    // 0x1805dc327: add r10, r8
    r10 = v7838;

    // 0x1805dc365: xor r9, rbx
    r9 = t309;

    // 0x1805dc368: xor r10, rbx
    r10 = t310;

    // 0x1805dc375: imul r8, r10
    r8 = t311;

    // 0x1805dc379: sub r10, r9
    r10 = t312;

    // 0x1805dc37c: imul r10, r11
    r10 = v7935;

    // 0x1805dc380: add r10, r9
    r10 = t313;

    // 0x1805dc383: mov rax, rcx
    rax = v7476;

    // 0x1805dc38a: mov rbx, rdi
    rbx = v7461;

    // 0x1805dc38d: sub rbx, r10
    rbx = t314;

    // 0x1805dc390: add rbx, rax
    rbx = v7966;

    // 0x1805dc39a: or rcx, rdi
    rcx = v7982;

    // 0x1805dc3a0: mov rax, r11
    rax = v8003;

    // 0x1805dc3b1: mov r12, rcx
    r12 = v7996;

    // 0x1805dc3bb: mov r14, r15
    r14 = v8033;

    // 0x1805dc3be: sub r15, rcx
    r15 = v8033;

    // 0x1805dc3c1: mov rax, qword ptr [rbp - 0x40]
    rax = v7722;

    // 0x1805dc3c5: or rax, qword ptr [rbp - 0xb8]
    rax = v8052;

    // 0x1805dc3d0: imul rax, qword ptr [rbp - 0x18]
    rax = t315;

    // 0x1805dc3d5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7488;

    // 0x1805dc3d9: add rax, rdi
    rax = t316;

    // 0x1805dc3e3: sub r8, r10
    r8 = t317;

    // 0x1805dc3e6: imul r8, rsi
    r8 = t318;

    // 0x1805dc3ea: sub rdi, r10
    rdi = t319;

    // 0x1805dc3ed: sub rdi, r8
    rdi = t320;

    // 0x1805dc3f8: lea rcx, [r10 + r8]
    rcx = t321;

    // 0x1805dc3fc: add rcx, rdi
    rcx = v8129;

    // 0x1805dc3ff: sub rbx, r8
    rbx = t322;

    // 0x1805dc402: sub rbx, rdi
    rbx = v8139;

    // 0x1805dc40d: add rcx, rbx
    rcx = v8131;

    // 0x1805dc444: sub r15, r10
    r15 = t323;

    // 0x1805dc447: sub r15, r8
    r15 = t324;

    // 0x1805dc44e: add r15, rax
    r15 = v8278;

    // 0x1805dc451: sub r15, rdi
    r15 = v8293;

    // 0x1805dc454: sub r15, rbx
    r15 = v8301;

    // 0x1805dc45f: add r15, rcx
    r15 = v8159;

    // 0x1805dc46c: mov r11, qword ptr [rbp - 0x88]
    r11 = v3093;

    // 0x1805dc473: mov rax, r11
    rax = v8331;

    // 0x1805dc476: xor rax, r8
    rax = v8329;

    // 0x1805dc47d: mov rdi, rax
    rdi = v8342;

    // 0x1805dc484: mov rdx, rax
    rdx = v8342;

    // 0x1805dc4a5: mov r10, r11
    r10 = v8331;

    // 0x1805dc4a8: xor r10, r9
    r10 = v8384;

    // 0x1805dc4af: mov rdi, r10
    rdi = v8395;

    // 0x1805dc4b6: mov rax, r10
    rax = v8395;

    // 0x1805dc4db: mov r9, r11
    r9 = v8331;

    // 0x1805dc4de: xor r9, r8
    r9 = v8450;

    // 0x1805dc4e5: mov rdi, r9
    rdi = v8461;

    // 0x1805dc4ec: mov r10, r9
    r10 = v8461;

    // 0x1805dc52f: mov r8, r11
    r8 = v8331;

    // 0x1805dc532: xor r8, rax
    r8 = v8546;

    // 0x1805dc539: mov rdi, r8
    rdi = v8557;

    // 0x1805dc540: mov r9, r8
    r9 = v8557;

    // 0x1805dc56b: or rcx, qword ptr [rbp - 0x108]
    rcx = v4105;

    // 0x1805dc572: imul rcx, qword ptr [rbp - 0x18]
    rcx = t325;

    // 0x1805dc577: add rcx, qword ptr [rbp - 0x20]
    rcx = t326;

    // 0x1805dc57b: mov rax, qword ptr [rbp - 0x128]
    rax = v3041;

    // 0x1805dc582: sub rax, rcx
    rax = t327;

    // 0x1805dc585: imul rax, qword ptr [rbp - 0x50]
    rax = t328;

    // 0x1805dc58a: mov r14, rax
    r14 = v8663;

    // 0x1805dc597: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2844;

    // 0x1805dc5af: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3067;

    // 0x1805dc5b6: mov rax, qword ptr [rbp - 0xe0]
    rax = v5192;

    // 0x1805dc5bd: lea r8, [rax + rdi]
    r8 = t329;

    // 0x1805dc5c1: or r8, rdx
    r8 = t330;

    // 0x1805dc5cd: xor edx, 0x3f
    rdx = t331;

    // 0x1805dc5d0: imul eax, edx
    rax = t332;

    // 0x1805dc5d8: add eax, edx
    rax = t333;

    // 0x1805dc5e2: add al, 0x62
    rax = t334;

    // 0x1805dc5e7: xor al, bl
    rax = t335;

    // 0x1805dc5e9: mul dl
    rax = t336;

    // 0x1805dc5f8: mov r9, rsi
    r9 = v8671;

    // 0x1805dc608: mov r8, rsi
    r8 = v8801;

    // 0x1805dc60b: add r14, rcx
    r14 = t337;

    // 0x1805dc62f: imul r13, rdi
    r13 = t338;

    // 0x1805dc633: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5469;

    // 0x1805dc637: sub rcx, r13
    rcx = t339;

    // 0x1805dc63a: sub rcx, qword ptr [rbp - 0xa8]
    rcx = v8855;

    // 0x1805dc65f: add rdx, qword ptr [rbp - 0xb0]
    rdx = t340;

    // 0x1805dc668: and cl, al
    rcx = t341;

    // 0x1805dc66d: shl r8, cl
    r8 = t342;

    // 0x1805dc686: mov r12, r8
    r12 = v8922;

    // 0x1805dc689: shr r12, cl
    r12 = t343;

    // 0x1805dc68c: shr rdx, 0x3f
    rdx = t344;

    // 0x1805dc69a: mov r9, rdi
    r9 = v8701;

    // 0x1805dc69d: mov r10, rdi
    r10 = v8701;

    // 0x1805dc6a0: xor r9, r8
    r9 = t345;

    // 0x1805dc6a3: imul r9, r8
    r9 = t346;

    // 0x1805dc6a7: mov rsi, r9
    rsi = v8990;

    // 0x1805dc6aa: shr rsi, 0x3c
    rsi = t347;

    // 0x1805dc6ae: mov rdi, r9
    rdi = v8990;

    // 0x1805dc6b8: shr rdi, cl
    rdi = t348;

    // 0x1805dc6bb: mov ecx, esi
    rcx = t349;

    // 0x1805dc6bd: shr rdi, cl
    rdi = t350;

    // 0x1805dc6c0: mov rax, qword ptr [rbp - 0x30]
    rax = v6617;

    // 0x1805dc6c4: and al, dl
    rax = t351;

    // 0x1805dc6c6: xor al, dl
    rax = t352;

    // 0x1805dc6c8: xor rdi, r9
    rdi = t353;

    // 0x1805dc6cb: imul rdi, r8
    rdi = t354;

    // 0x1805dc6d9: mov r9, r10
    r9 = v8981;

    // 0x1805dc6dc: xor r9, r8
    r9 = t355;

    // 0x1805dc6df: imul r9, r8
    r9 = t356;

    // 0x1805dc6e3: mov rsi, r9
    rsi = v9064;

    // 0x1805dc6e6: shr rsi, 0x3c
    rsi = t357;

    // 0x1805dc6ea: mov rdx, r9
    rdx = v9064;

    // 0x1805dc6f0: shr rdx, cl
    rdx = t358;

    // 0x1805dc6f3: mov ecx, esi
    rcx = t359;

    // 0x1805dc6f5: shr rdx, cl
    rdx = t360;

    // 0x1805dc6f8: xor rdx, r9
    rdx = t361;

    // 0x1805dc6fb: imul rdx, r8
    rdx = t362;

    // 0x1805dc6ff: xor rdi, rdx
    rdi = t363;

    // 0x1805dc70c: xor r8, rdi
    r8 = t364;

    // 0x1805dc719: mov rbx, r10
    rbx = v8981;

    // 0x1805dc71c: mov r9, r10
    r9 = v8981;

    // 0x1805dc71f: xor r9, rdi
    r9 = t365;

    // 0x1805dc722: imul r9, rdi
    r9 = t366;

    // 0x1805dc726: mov rsi, r9
    rsi = v9138;

    // 0x1805dc729: shr rsi, 0x3c
    rsi = t367;

    // 0x1805dc72d: mov r10, r9
    r10 = v9138;

    // 0x1805dc733: shr r10, cl
    r10 = t368;

    // 0x1805dc736: mov ecx, esi
    rcx = t369;

    // 0x1805dc738: shr r10, cl
    r10 = t370;

    // 0x1805dc73b: xor r10, r9
    r10 = t371;

    // 0x1805dc73e: imul r10, rdi
    r10 = t372;

    // 0x1805dc742: xor r10, rdx
    r10 = t373;

    // 0x1805dc74f: xor rdi, r10
    rdi = t374;

    // 0x1805dc752: or rdi, r8
    rdi = t375;

    // 0x1805dc75f: mov r9, rbx
    r9 = v9127;

    // 0x1805dc762: xor r9, r8
    r9 = t376;

    // 0x1805dc765: imul r9, r8
    r9 = t377;

    // 0x1805dc769: mov rsi, r9
    rsi = v9217;

    // 0x1805dc76c: shr rsi, 0x3c
    rsi = t378;

    // 0x1805dc770: mov r10, r9
    r10 = v9217;

    // 0x1805dc776: shr r10, cl
    r10 = t379;

    // 0x1805dc779: mov ecx, esi
    rcx = t380;

    // 0x1805dc77b: shr r10, cl
    r10 = t381;

    // 0x1805dc77e: xor r10, r9
    r10 = t382;

    // 0x1805dc781: imul r10, r8
    r10 = t383;

    // 0x1805dc785: xor r10, rdx
    r10 = t384;

    // 0x1805dc792: xor rcx, r10
    rcx = t385;

    // 0x1805dc79c: sub r12, r14
    r12 = t386;

    // 0x1805dc7ab: neg r14
    r14 = t387;

    // 0x1805dc7ae: sub r14, r12
    r14 = v9312;

    // 0x1805dc7b8: mov rdx, r13
    rdx = v8849;

    // 0x1805dc7c5: and rdx, r9
    rdx = t388;

    // 0x1805dc7c8: mov r8, qword ptr [rbp - 0x178]
    r8 = v6481;

    // 0x1805dc7d3: or rcx, rdi
    rcx = t389;

    // 0x1805dc7d6: not al
    rax = t390;

    // 0x1805dc7d8: setne sil
    rsi = t391;

    // 0x1805dc7dc: and sil, al
    rsi = t392;

    // 0x1805dc7df: mov bl, byte ptr [rbp - 1]
    rbx = t393;

    // 0x1805dc7e2: xor bl, sil
    rbx = t394;

    // 0x1805dc7e5: and bl, byte ptr [rbp - 0x30]
    rbx = t395;

    // 0x1805dc7e8: mov rax, qword ptr [rbp - 0x188]
    rax = v5815;

    // 0x1805dc7ef: lea rcx, [rax + r13]
    rcx = t396;

    // 0x1805dc7f3: sub rcx, r8
    rcx = t397;

    // 0x1805dc7f6: sub rax, r8
    rax = t398;

    // 0x1805dc7f9: mov r12, r13
    r12 = v8849;

    // 0x1805dc800: shr r12, 0x29
    r12 = t399;

    // 0x1805dc808: sub r12d, dword ptr [rbp - 0x94]
    r12 = t400;

    // 0x1805dc80f: add r12d, dword ptr [rbp - 0x134]
    r12 = t401;

    // 0x1805dc816: sub r12d, dword ptr [rbp - 0x148]
    r12 = t402;

    // 0x1805dc81d: sub r12d, dword ptr [rbp - 0x98]
    r12 = t403;

    // 0x1805dc824: add r12d, dword ptr [rbp - 0x12c]
    r12 = t404;

    // 0x1805dc82b: sub r12d, dword ptr [rbp - 0x9c]
    r12 = t405;

    // 0x1805dc832: add r12d, dword ptr [rbp - 0x130]
    r12 = t405;

    // 0x1805dc839: xor bl, sil
    rbx = t406;

    // 0x1805dc83c: xor bl, 1
    rbx = t407;

    // 0x1805dc83f: and rax, r9
    rax = t408;

    // 0x1805dc842: and rcx, r9
    rcx = t409;

    // 0x1805dc848: adc r12d, dword ptr [rbp - 0x180]
    r12 = t410;

    // 0x1805dc853: adc r12d, -1
    r12 = t411;

    // 0x1805dc857: sub r12d, dword ptr [rbp - 0x38]
    r12 = t412;

    // 0x1805dc85b: mov edi, r12d
    rdi = t412;

    // 0x1805dc85e: shl r12, 0x29
    r12 = t413;

    // 0x1805dc862: or r12, rcx
    r12 = t414;

    // 0x1805dc865: shr edi, 0x16
    rdi = t415;

    // 0x1805dc868: and edi, 1
    rdi = t416;

    // 0x1805dc86b: shr r13, 0x3f
    r13 = t417;

    // 0x1805dc86f: mov rax, qword ptr [rbp - 0x28]
    rax = v6576;

    // 0x1805dc873: xor al, r13b
    rax = t418;

    // 0x1805dc87a: mov edx, r13d
    rdx = t419;

    // 0x1805dc87d: xor dl, dil
    rdx = t420;

    // 0x1805dc880: and dl, al
    rdx = t421;

    // 0x1805dc88c: mov rsi, r12
    rsi = v9596;

    // 0x1805dc88f: xor rsi, r11
    rsi = t422;

    // 0x1805dc892: imul rsi, r11
    rsi = t423;

    // 0x1805dc896: mov r8, rsi
    r8 = v9674;

    // 0x1805dc899: shr r8, 0x3c
    r8 = t424;

    // 0x1805dc89d: mov rax, rsi
    rax = v9674;

    // 0x1805dc8a0: mov r14b, byte ptr [rbp - 0x60]
    r14 = t425;

    // 0x1805dc8a4: mov ecx, r14d
    rcx = t426;

    // 0x1805dc8a7: shr rax, cl
    rax = t427;

    // 0x1805dc8aa: mov ecx, r8d
    rcx = t428;

    // 0x1805dc8ad: shr rax, cl
    rax = t429;

    // 0x1805dc8b0: xor dl, dil
    rdx = t430;

    // 0x1805dc8bd: mov r8, r12
    r8 = v9596;

    // 0x1805dc8c0: xor r8, r9
    r8 = t431;

    // 0x1805dc8c3: imul r8, r9
    r8 = t432;

    // 0x1805dc8c7: mov r10, r8
    r10 = v9729;

    // 0x1805dc8ca: shr r10, 0x3c
    r10 = t433;

    // 0x1805dc8ce: mov rdi, r8
    rdi = v9729;

    // 0x1805dc8d1: mov ecx, r14d
    rcx = t434;

    // 0x1805dc8d4: shr rdi, cl
    rdi = t435;

    // 0x1805dc8d7: mov ecx, r10d
    rcx = t436;

    // 0x1805dc8da: shr rdi, cl
    rdi = t437;

    // 0x1805dc8dd: xor rax, rsi
    rax = t438;

    // 0x1805dc8e0: imul rax, r11
    rax = t439;

    // 0x1805dc8e4: xor rdi, r8
    rdi = t440;

    // 0x1805dc8e7: imul rdi, r9
    rdi = t441;

    // 0x1805dc8eb: xor rax, rdi
    rax = t442;

    // 0x1805dc8f8: mov r11, r12
    r11 = v9596;

    // 0x1805dc8fb: xor r11, r10
    r11 = t443;

    // 0x1805dc8fe: imul r11, r10
    r11 = t444;

    // 0x1805dc902: mov rsi, r11
    rsi = v9804;

    // 0x1805dc905: shr rsi, 0x3c
    rsi = t445;

    // 0x1805dc909: mov r8, r11
    r8 = v9804;

    // 0x1805dc90c: mov ecx, r14d
    rcx = t446;

    // 0x1805dc90f: shr r8, cl
    r8 = t447;

    // 0x1805dc912: mov ecx, esi
    rcx = t448;

    // 0x1805dc914: shr r8, cl
    r8 = t449;

    // 0x1805dc921: xor r9, rax
    r9 = t450;

    // 0x1805dc924: xor r8, r11
    r8 = t451;

    // 0x1805dc927: imul r8, r10
    r8 = t452;

    // 0x1805dc92b: xor r8, rdi
    r8 = t453;

    // 0x1805dc938: xor r12, rax
    r12 = t454;

    // 0x1805dc93b: imul r12, rax
    r12 = t455;

    // 0x1805dc93f: mov rsi, r12
    rsi = v9875;

    // 0x1805dc942: shr rsi, 0x3c
    rsi = t456;

    // 0x1805dc946: mov r10, r12
    r10 = v9875;

    // 0x1805dc949: mov ecx, r14d
    rcx = t457;

    // 0x1805dc94c: shr r10, cl
    r10 = t458;

    // 0x1805dc94f: mov ecx, esi
    rcx = t459;

    // 0x1805dc951: shr r10, cl
    r10 = t460;

    // 0x1805dc95e: xor rcx, r8
    rcx = t461;

    // 0x1805dc961: or rcx, r9
    rcx = t462;

    // 0x1805dc964: xor r10, r12
    r10 = t463;

    // 0x1805dc967: imul r10, rax
    r10 = t464;

    // 0x1805dc96b: xor r10, rdi
    r10 = t465;

    // 0x1805dc978: xor rax, r10
    rax = t466;

    // 0x1805dc97b: or rax, rcx
    rax = t467;

    // 0x1805dc97e: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v2673;

    // 0x1805dc985: mov rax, qword ptr [rbp - 0x58]
    rax = v7616;

    // 0x1805dc98d: mov rax, qword ptr [rbp - 0xf8]
    rax = v8078;

    // 0x1805dc999: not dl
    rdx = t468;

    // 0x1805dc99b: setne al
    rax = t469;

    // 0x1805dc99e: and al, dl
    rax = t470;

    // 0x1805dc9a0: xor r13b, al
    r13 = t471;

    // 0x1805dc9a3: and r13b, byte ptr [rbp - 0x28]
    r13 = t472;

    // 0x1805dc9a7: xor r13b, al
    r13 = t473;

    // 0x1805dc9aa: xor r13b, 1
    r13 = t474;

    // 0x1805dc9ae: or r13b, bl
    r13 = t475;

    // 0x1805dc9b1: movzx ecx, r13b
    rcx = t476;

    // 0x1805dc9b5: mov eax, ecx
    rax = t476;

    // 0x1805dc9b7: and eax, 1
    rax = t477;

    // 0x1805dc9ba: imul rax, qword ptr [rbp - 0x10]
    rax = t478;

    // 0x1805dc9bf: add rax, qword ptr [rbp - 0x50]
    rax = t479;

    // 0x1805dc9cd: lea rdx, [rax + r8]
    rdx = t480;

    // 0x1805dc9d1: mov rsi, rdx
    rsi = v10062;

    // 0x1805dc9d4: and edx, 1
    rdx = t481;

    // 0x1805dc9d7: mov rdi, rax
    rdi = v10052;

    // 0x1805dc9da: sub rax, rdx
    rax = t482;

    // 0x1805dc9dd: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6027;

    // 0x1805dc9e1: mov r9, qword ptr [rbp - 0x30]
    r9 = v9436;

    // 0x1805dc9e5: sub edx, r9d
    rdx = t483;

    // 0x1805dc9e8: add edx, dword ptr [rbp - 0x38]
    rdx = t484;

    // 0x1805dc9eb: and ecx, 1
    rcx = t485;

    // 0x1805dc9ee: imul ecx, edx
    rcx = t486;

    // 0x1805dc9f1: and rdi, r8
    rdi = t487;

    // 0x1805dc9f4: and rsi, r8
    rsi = t488;

    // 0x1805dc9fc: setne dl
    rdx = t489;

    // 0x1805dca02: adc ecx, r9d
    rcx = t490;

    // 0x1805dca05: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7858;

    // 0x1805dca11: add ecx, edx
    rcx = t491;

    // 0x1805dca13: and rax, r8
    rax = t492;

    // 0x1805dca1e: sbb edx, 0
    rdx = t493;

    // 0x1805dca21: add edx, ecx
    rdx = t494;

    // 0x1805dca23: shl rdx, 0x29
    rdx = t495;

    // 0x1805dca27: or rdx, rax
    rdx = t496;

    // 0x1805dca33: xor rax, 0xffffffffffffffc0
    rax = t497;

    // 0x1805dca37: add rax, 0x40
    rax = t498;

    // 0x1805dca3b: mov dl, byte ptr [rbp - 1]
    rdx = t499;

    // 0x1805dca3e: and dl, 1
    rdx = t500;

    // 0x1805dca41: lea ecx, [rax + rax]
    rcx = t501;

    // 0x1805dca44: or dl, cl
    rdx = t502;

    // 0x1805dca46: lea esi, [rax + 0x1f]
    rsi = t503;

    // 0x1805dca49: mov ebx, esi
    rbx = t503;

    // 0x1805dca4b: sub sil, dl
    rsi = t504;

    // 0x1805dca4e: sub dl, al
    rdx = t505;

    // 0x1805dca50: mov edi, eax
    rdi = t506;

    // 0x1805dca52: mov ecx, eax
    rcx = t507;

    // 0x1805dca54: and dil, 0x1f
    rdi = t508;

    // 0x1805dca58: inc dl
    rdx = t509;

    // 0x1805dca5a: and dl, 0x1f
    rdx = t510;

    // 0x1805dca5d: shr cl, 4
    rcx = t511;

    // 0x1805dca60: and cl, 3
    rcx = t512;

    // 0x1805dca63: shr eax, 5
    rax = t513;

    // 0x1805dca66: and bl, 0x1f
    rbx = t514;

    // 0x1805dca69: and sil, 0x1f
    rsi = t515;

    // 0x1805dca70: adc cl, 0
    rcx = t516;

    // 0x1805dca76: adc cl, 0xff
    rcx = t517;

    // 0x1805dca7c: sbb cl, al
    rcx = t518;

    // 0x1805dca7e: lea eax, [rcx - 1]
    rax = t519;

    // 0x1805dca81: or al, 1
    rax = t520;

    // 0x1805dca83: sub cl, al
    rcx = t521;

    // 0x1805dca85: shl cl, 5
    rcx = t522;

    // 0x1805dca88: or cl, dl
    rcx = t523;

    // 0x1805dca8a: mov rax, qword ptr [rbp - 0x18]
    rax = v8682;

    // 0x1805dca8e: shl rax, cl
    rax = t524;

    // 0x1805dca91: mov rsi, rax
    rsi = v10443;

    // 0x1805dca94: shr rsi, 0x28
    rsi = t525;

    // 0x1805dca98: mov ecx, esi
    rcx = t526;

    // 0x1805dca9a: and ecx, 0xfffff
    rcx = t527;

    // 0x1805dcaaa: and rdx, rax
    rdx = t528;

    // 0x1805dcab1: shr rdx, 0x27
    rdx = t529;

    // 0x1805dcab5: lea ecx, [rdx + rcx*2]
    rcx = t530;

    // 0x1805dcac2: and rdx, rax
    rdx = t531;

    // 0x1805dcac5: mov r11d, eax
    r11 = t532;

    // 0x1805dcac8: shr rax, 0x27
    rax = t533;

    // 0x1805dcacc: and eax, 0xe00000
    rax = t534;

    // 0x1805dcad1: or eax, ecx
    rax = t535;

    // 0x1805dcad3: and r11d, 0xfffff
    r11 = t536;

    // 0x1805dcada: lea ecx, [r11 + r11]
    rcx = t537;

    // 0x1805dcade: lea rdx, [rcx + rdx*2]
    rdx = t538;

    // 0x1805dcae5: adc eax, 0
    rax = t539;

    // 0x1805dcae8: mov r13, r12
    r13 = v9960;

    // 0x1805dcaf0: shl rax, 0x28
    rax = t540;

    // 0x1805dcaf4: or rax, rdx
    rax = t541;

    // 0x1805dcaf7: mov rdx, rax
    rdx = v10585;

    // 0x1805dcafa: mov cl, byte ptr [rbp - 0xa8]
    rcx = t542;

    // 0x1805dcb00: shr rdx, cl
    rdx = t543;

    // 0x1805dcb03: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9320;

    // 0x1805dcb0a: add rdx, rdi
    rdx = t544;

    // 0x1805dcb0d: add rdi, qword ptr [rbp - 0x1b0]
    rdi = t545;

    // 0x1805dcb14: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9297;

    // 0x1805dcb1b: add rcx, qword ptr [rbp - 0x108]
    rcx = v8811;

    // 0x1805dcb22: mov r15, qword ptr [rbp - 0x90]
    r15 = v7325;

    // 0x1805dcb2d: sub rdi, rdx
    rdi = v10613;

    // 0x1805dcb30: add rcx, rdx
    rcx = v10623;

    // 0x1805dcb33: mov r12, qword ptr [rbp - 0xb8]
    r12 = v7652;

    // 0x1805dcb3e: add rcx, rdi
    rcx = v10645;

    // 0x1805dcb52: mov r8, qword ptr [rbp - 0x48]
    r8 = v2844;

    // 0x1805dcb59: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3041;

    // 0x1805dcb60: sub rdx, rcx
    rdx = t546;

    // 0x1805dcb6d: add rdi, rdx
    rdi = t547;

    // 0x1805dcb70: imul rdi, qword ptr [rbp - 0x40]
    rdi = t548;

    // 0x1805dcb82: add rdx, rdi
    rdx = t549;

    // 0x1805dcb9f: and rcx, qword ptr [rbp - 0xb0]
    rcx = t550;

    // 0x1805dcbb0: mov r8, rax
    r8 = v10585;

    // 0x1805dcbb3: or r8, rdi
    r8 = t551;

    // 0x1805dcbb6: mov r9, rax
    r9 = v10585;

    // 0x1805dcbb9: add rax, rdi
    rax = t552;

    // 0x1805dcbbc: mov rdi, rax
    rdi = v10770;

    // 0x1805dcbbf: sub rax, r8
    rax = t553;

    // 0x1805dcbc2: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v3054;

    // 0x1805dcbc9: sub rcx, rbx
    rcx = t554;

    // 0x1805dcbcc: mov r14, qword ptr [rbp - 0x80]
    r14 = v5211;

    // 0x1805dcbd4: add rbx, rcx
    rbx = v10788;

    // 0x1805dcbe1: and r9, r8
    r9 = t555;

    // 0x1805dcbe4: and rdi, r8
    rdi = t556;

    // 0x1805dcbed: seta r10b
    r10 = t557;

    // 0x1805dcbf1: and rax, r8
    rax = t558;

    // 0x1805dcbf7: sbb r10d, 0
    r10 = t559;

    // 0x1805dcc02: shl r10, 0x29
    r10 = t560;

    // 0x1805dcc06: sub rax, rbx
    rax = t561;

    // 0x1805dcc09: add rax, r10
    rax = t562;

    // 0x1805dcc10: add rbx, rax
    rbx = v10804;

    // 0x1805dcc13: add rax, rcx
    rax = v10800;

    // 0x1805dcc19: mov cl, byte ptr [rbp - 0x68]
    rcx = t341;

    // 0x1805dcc1c: mov r8, qword ptr [rbp - 0x18]
    r8 = v8682;

    // 0x1805dcc20: shl r8, cl
    r8 = t563;

    // 0x1805dcc27: add rax, rbx
    rax = v10907;

    // 0x1805dcc2a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3067;

    // 0x1805dcc31: sub r8, rcx
    r8 = t564;

    // 0x1805dcc38: add rcx, r8
    rcx = v10954;

    // 0x1805dcc3b: mov r9, qword ptr [rbp - 0x10]
    r9 = v10472;

    // 0x1805dcc42: adc esi, 0
    rsi = t565;

    // 0x1805dcc4c: shl rsi, 0x28
    rsi = t566;

    // 0x1805dcc50: mov rax, r9
    rax = v10976;

    // 0x1805dcc53: sub rax, rcx
    rax = t567;

    // 0x1805dcc56: add rax, rsi
    rax = t568;

    // 0x1805dcc5d: add rcx, rax
    rcx = v10968;

    // 0x1805dcc60: add rax, r8
    rax = v10964;

    // 0x1805dcc6a: add rax, rcx
    rax = v11035;

    // 0x1805dcc74: mov rcx, qword ptr [rbp - 0x198]
    rcx = v6126;

    // 0x1805dcc7b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8830;

    // 0x1805dcc82: sub rdx, rcx
    rdx = t569;

    // 0x1805dcc85: imul rdx, qword ptr [rbp - 0x190]
    rdx = t570;

    // 0x1805dcc8d: mov rax, qword ptr [rbp - 0x88]
    rax = v3093;

    // 0x1805dcc94: sub rcx, rax
    rcx = v11082;

    // 0x1805dcc97: add rdx, rcx
    rdx = t571;

    // 0x1805dcc9a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7345;

    // 0x1805dcca5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7488;

    // 0x1805dcca9: sub rcx, rax
    rcx = v11122;

    // 0x1805dccac: add rax, rdx
    rax = v11118;

    // 0x1805dccaf: sub rcx, rdx
    rcx = v11124;

    // 0x1805dccb6: add rcx, rax
    rcx = v11132;

    // 0x1805dccb9: mov r8, rcx
    r8 = v11152;

    // 0x1805dccca: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3119;

    // 0x1805dccd1: sub rax, rdi
    rax = v11164;

    // 0x1805dccde: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3106;

    // 0x1805dcce5: sbb rcx, rsi
    rcx = v11181;

    // 0x1805dcd09: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7576;

    // 0x1805dcd24: add rdx, rdi
    rdx = v11171;

    // 0x1805dcd42: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4583;

    // 0x1805dcd49: imul r10, rsi
    r10 = v11286;

    // 0x1805dcd4d: mov rax, qword ptr [rbp - 0x150]
    rax = v2998;

    // 0x1805dcd57: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4625;

    // 0x1805dcd5e: sub rax, rdx
    rax = t572;

    // 0x1805dcd6b: add rcx, rax
    rcx = t573;

    // 0x1805dcd6e: add rdx, qword ptr [rbp - 0x158]
    rdx = t574;

    // 0x1805dcd75: mov r8, rdx
    r8 = v11324;

    // 0x1805dcd8a: imul rdi, rsi
    rdi = v11338;

    // 0x1805dcd9b: imul rax, qword ptr [rbp - 0x70]
    rax = t575;

    // 0x1805dcda0: sub rdi, rax
    rdi = t576;

    // 0x1805dcdad: add rdx, rdi
    rdx = t577;

    // 0x1805dcdb4: sub rdi, rdx
    rdi = v11364;

    // 0x1805dcdc1: add rsi, rdi
    rsi = t578;

    // 0x1805dcdc4: mov r9, rdi
    r9 = v11386;

    // 0x1805dcdc7: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7391;

    // 0x1805dcdd6: sub rcx, rdi
    rcx = v11316;

    // 0x1805dcdd9: add r8, rdi
    r8 = v11332;

    // 0x1805dcde6: add rdi, r8
    rdi = t579;

    // 0x1805dcde9: add rcx, 0x5c1e6
    rcx = t580;

    // 0x1805dcdf0: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7594;

    // 0x1805dcdfb: add rdi, rcx
    rdi = v11434;

    // 0x1805dce05: sub r9, rsi
    r9 = v11404;

    // 0x1805dce12: add rcx, r9
    rcx = t581;

    // 0x1805dce19: mov rdi, r10
    rdi = v11296;

    // 0x1805dce1c: add rdi, rax
    rdi = t582;

    // 0x1805dce1f: add rdi, rdx
    rdi = v11499;

    // 0x1805dce22: add rdi, rsi
    rdi = v11507;

    // 0x1805dce25: add rdi, rcx
    rdi = v11515;

    // 0x1805dce28: add rdi, qword ptr [rbp - 0x58]
    rdi = t583;

    // 0x1805dce36: add rax, rdi
    rax = t584;

    // 0x1805dce39: mov r12, r13
    r12 = v10565;

    // 0x1805dce43: pop rbp
    rbp = v2057;

    // 0x1803fa119: mov rsp, r12
    rsp = v11549;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9975;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10167;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8321;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10659;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10723;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10946;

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
    rsi = v11063;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11160;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fd39: mov rbx, r8
    rbx = v11583;

    // 0x18000fd3c: mov rdi, rdx
    rdi = v11593;

    // 0x18000fd3f: mov rsi, rcx
    rsi = v11591;

    // 0x18000fd4c: mov rdx, rcx
    rdx = v11591;

    // 0x18000fd4f: imul rdx, rax
    rdx = t585;

    // 0x18000fd53: mov r14, rdx
    r14 = v11769;

    // 0x18000fd56: shr r14, 0x20
    r14 = t586;

    // 0x18000fd5a: mov rcx, rdx
    rcx = v11769;

    // 0x18000fd5d: shr rcx, 0x3c
    rcx = t587;

    // 0x18000fd61: shr r14, cl
    r14 = t588;

    // 0x18000fd64: xor r14, rdx
    r14 = t589;

    // 0x18000fd67: imul r14, rax
    r14 = t590;

    // 0x18000fd6b: xor r14, rsi
    r14 = t591;

    // 0x18000fd78: imul rax, r14
    rax = t592;

    // 0x18000fd86: xor r9, rsi
    r9 = t593;

    // 0x18000fd89: xor r9, rax
    r9 = t594;

    // 0x18000fd96: imul rax, r14
    rax = t595;

    // 0x18000fda4: xor r8, rax
    r8 = t596;

    // 0x18000fdb1: imul rax, r14
    rax = t597;

    // 0x18000fdbc: sub r10, rax
    r10 = t598;

    // 0x18000fdbf: lea rdx, [rsp + 0xc0]
    rdx = 0x7fff001feeb0;

    // 0x18000fdc7: mov rcx, rbx
    rcx = v11759;

    // 0x18000fdca: call r10
    rsp = 0x7fff001fede8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t599;
    *(uint8_t*)0x7fff001fee4e = t600;
    *(uint8_t*)0x7fff001fee4d = t601;
    *(uint8_t*)0x7fff001fee4c = t602;
    *(uint8_t*)0x7fff001fee4b = t603;
    *(uint8_t*)0x7fff001fee4a = t604;
    *(uint8_t*)0x7fff001fee49 = t605;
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
    *(uint8_t*)0x7fff001fee7f = t606;
    *(uint8_t*)0x7fff001fee7e = t607;
    *(uint8_t*)0x7fff001fee7d = t608;
    *(uint8_t*)0x7fff001fee7c = t609;
    *(uint8_t*)0x7fff001fee7b = t610;
    *(uint8_t*)0x7fff001fee7a = t611;
    *(uint8_t*)0x7fff001fee79 = t612;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t613;
    *(uint8_t*)0x7fff001fee26 = t614;
    *(uint8_t*)0x7fff001fee25 = t615;
    *(uint8_t*)0x7fff001fee24 = t616;
    *(uint8_t*)0x7fff001fee23 = t617;
    *(uint8_t*)0x7fff001fee22 = t618;
    *(uint8_t*)0x7fff001fee21 = t619;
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
    *(uint8_t*)0x7fff001feebf = t620;
    *(uint8_t*)0x7fff001feebe = t621;
    *(uint8_t*)0x7fff001feebd = t622;
    *(uint8_t*)0x7fff001feebc = t623;
    *(uint8_t*)0x7fff001feebb = t624;
    *(uint8_t*)0x7fff001feeba = t625;
    *(uint8_t*)0x7fff001feeb9 = t626;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t627;
    *(uint8_t*)0x7fff001feec6 = t628;
    *(uint8_t*)0x7fff001feec5 = t629;
    *(uint8_t*)0x7fff001feec4 = t630;
    *(uint8_t*)0x7fff001feec3 = t631;
    *(uint8_t*)0x7fff001feec2 = t632;
    *(uint8_t*)0x7fff001feec1 = t633;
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
    *(uint8_t*)0x7fff001feee7 = t634;
    *(uint8_t*)0x7fff001feee6 = t635;
    *(uint8_t*)0x7fff001feee5 = t636;
    *(uint8_t*)0x7fff001feee4 = t637;
    *(uint8_t*)0x7fff001feee3 = t638;
    *(uint8_t*)0x7fff001feee2 = t639;
    *(uint8_t*)0x7fff001feee1 = t640;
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
    *(uint8_t*)0x7fff001feeff = t641;
    *(uint8_t*)0x7fff001feefe = t642;
    *(uint8_t*)0x7fff001feefd = t643;
    *(uint8_t*)0x7fff001feefc = t644;
    *(uint8_t*)0x7fff001feefb = t645;
    *(uint8_t*)0x7fff001feefa = t646;
    *(uint8_t*)0x7fff001feef9 = t647;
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
    *(uint8_t*)0x7fff001fef0f = t648;
    *(uint8_t*)0x7fff001fef0e = t649;
    *(uint8_t*)0x7fff001fef0d = t650;
    *(uint8_t*)0x7fff001fef0c = t651;
    *(uint8_t*)0x7fff001fef0b = t652;
    *(uint8_t*)0x7fff001fef0a = t653;
    *(uint8_t*)0x7fff001fef09 = t654;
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
    *(uint8_t*)0x7fff001fef37 = t655;
    *(uint8_t*)0x7fff001fef36 = t656;
    *(uint8_t*)0x7fff001fef35 = t657;
    *(uint8_t*)0x7fff001fef34 = t658;
    *(uint8_t*)0x7fff001fef33 = t659;
    *(uint8_t*)0x7fff001fef32 = t660;
    *(uint8_t*)0x7fff001fef31 = t661;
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
    *(uint8_t*)0x7fff001fef67 = t662;
    *(uint8_t*)0x7fff001fef66 = t663;
    *(uint8_t*)0x7fff001fef65 = t664;
    *(uint8_t*)0x7fff001fef64 = t665;
    *(uint8_t*)0x7fff001fef63 = t666;
    *(uint8_t*)0x7fff001fef62 = t667;
    *(uint8_t*)0x7fff001fef61 = t668;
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
    *(uint8_t*)0x7fff001fef7f = t669;
    *(uint8_t*)0x7fff001fef7e = t670;
    *(uint8_t*)0x7fff001fef7d = t671;
    *(uint8_t*)0x7fff001fef7c = t672;
    *(uint8_t*)0x7fff001fef7b = t673;
    *(uint8_t*)0x7fff001fef7a = t674;
    *(uint8_t*)0x7fff001fef79 = t675;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t676;
    *(uint8_t*)0x7fff001fefbe = t677;
    *(uint8_t*)0x7fff001fefbd = t678;
    *(uint8_t*)0x7fff001fefbc = t679;
    *(uint8_t*)0x7fff001fefbb = t680;
    *(uint8_t*)0x7fff001fefba = t681;
    *(uint8_t*)0x7fff001fefb9 = t682;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fc425: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811a3253: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811a3261: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1811a3276: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1805db37a: push rbp
    *(uint8_t*)0x7fff001fee37 = t676;
    *(uint8_t*)0x7fff001fee36 = t677;
    *(uint8_t*)0x7fff001fee35 = t678;
    *(uint8_t*)0x7fff001fee34 = t679;
    *(uint8_t*)0x7fff001fee33 = t680;
    *(uint8_t*)0x7fff001fee32 = t681;
    *(uint8_t*)0x7fff001fee31 = t682;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805db389: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x25;
    *(uint8_t*)0x7fff001fecde = 0xeb;
    *(uint8_t*)0x7fff001fecdd = 0x86;
    *(uint8_t*)0x7fff001fecdc = 0xb;
    *(uint8_t*)0x7fff001fecdb = 0x12;
    *(uint8_t*)0x7fff001fecda = 0x16;
    *(uint8_t*)0x7fff001fecd9 = 0x69;
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x1805db395: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t683;
    *(uint8_t*)0x7fff001fee1e = t684;
    *(uint8_t*)0x7fff001fee1d = t685;
    *(uint8_t*)0x7fff001fee1c = t686;
    *(uint8_t*)0x7fff001fee1b = t687;
    *(uint8_t*)0x7fff001fee1a = t688;
    *(uint8_t*)0x7fff001fee19 = t689;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1805db39e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t690;
    *(uint8_t*)0x7fff001fed1e = t691;
    *(uint8_t*)0x7fff001fed1d = t692;
    *(uint8_t*)0x7fff001fed1c = t693;
    *(uint8_t*)0x7fff001fed1b = t694;
    *(uint8_t*)0x7fff001fed1a = t695;
    *(uint8_t*)0x7fff001fed19 = t696;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x1805db3b9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbf308f0ec4d81606;

    // 0x1805db3bf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2863;

    // 0x1805db3d2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbf308f0ec4d81605;

    // 0x1805db3da: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x1805db3ec: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1da8c30e651c98e;

    // 0x1805db3f5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2921;

    // 0x1805db405: cmp r8, rax
    *(bytes<0>*)<sym> = 0x835dee8e2a933ee8;

    // 0x1805db445: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v2998;

    // 0x1805db455: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t697;
    *(uint8_t*)0x7fff001fedde = t698;
    *(uint8_t*)0x7fff001feddd = t699;
    *(uint8_t*)0x7fff001feddc = t700;
    *(uint8_t*)0x7fff001feddb = t701;
    *(uint8_t*)0x7fff001fedda = t702;
    *(uint8_t*)0x7fff001fedd9 = t703;
    *(uint64_t*)0x7fff001fedd8 = v3015;

    // 0x1805db461: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t704;
    *(uint8_t*)0x7fff001fec86 = t705;
    *(uint8_t*)0x7fff001fec85 = t706;
    *(uint8_t*)0x7fff001fec84 = t707;
    *(uint8_t*)0x7fff001fec83 = t708;
    *(uint8_t*)0x7fff001fec82 = t709;
    *(uint8_t*)0x7fff001fec81 = t710;
    *(uint64_t*)0x7fff001fec80 = v3028;

    // 0x1805db470: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t711;
    *(uint8_t*)0x7fff001fed0e = t712;
    *(uint8_t*)0x7fff001fed0d = t713;
    *(uint8_t*)0x7fff001fed0c = t714;
    *(uint8_t*)0x7fff001fed0b = t715;
    *(uint8_t*)0x7fff001fed0a = t716;
    *(uint8_t*)0x7fff001fed09 = t717;
    *(uint64_t*)0x7fff001fed08 = v3041;

    // 0x1805db47f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t718;
    *(uint8_t*)0x7fff001fec7e = t719;
    *(uint8_t*)0x7fff001fec7d = t720;
    *(uint8_t*)0x7fff001fec7c = t721;
    *(uint8_t*)0x7fff001fec7b = t722;
    *(uint8_t*)0x7fff001fec7a = t723;
    *(uint8_t*)0x7fff001fec79 = t724;
    *(uint64_t*)0x7fff001fec78 = v3054;

    // 0x1805db48e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t725;
    *(uint8_t*)0x7fff001fed5e = t726;
    *(uint8_t*)0x7fff001fed5d = t727;
    *(uint8_t*)0x7fff001fed5c = t728;
    *(uint8_t*)0x7fff001fed5b = t729;
    *(uint8_t*)0x7fff001fed5a = t730;
    *(uint8_t*)0x7fff001fed59 = t731;
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x1805db49d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t732;
    *(uint8_t*)0x7fff001fed26 = t733;
    *(uint8_t*)0x7fff001fed25 = t734;
    *(uint8_t*)0x7fff001fed24 = t735;
    *(uint8_t*)0x7fff001fed23 = t736;
    *(uint8_t*)0x7fff001fed22 = t737;
    *(uint8_t*)0x7fff001fed21 = t738;
    *(uint64_t*)0x7fff001fed20 = v3080;

    // 0x1805db4ac: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3093;

    // 0x1805db4bb: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3106;

    // 0x1805db4ca: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3119;

    // 0x1805db4d9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3132;

    // 0x1805db4e1: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3145;

    // 0x1805db51a: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3195;

    // 0x1805db52f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3224;

    // 0x1805db533: cmp rdi, r15
    *(bytes<0>*)<sym> = v3215;

    // 0x1805db54a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2955;

    // 0x1805db57f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0xff;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xfc;
    *(uint64_t*)0x7fff001fedc8 = v3335;

    // 0x1805db5a4: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3399;

    // 0x1805db5cf: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2957;

    // 0x1805db5d9: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3470;

    // 0x1805db5ed: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3491;

    // 0x1805db5f1: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x1805db608: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3532;

    // 0x1805db60c: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x1805db645: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1805db64c: cmp rcx, rax
    *(bytes<0>*)<sym> = v3612;

    // 0x1805db6f0: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3572;

    // 0x1805db788: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x3a;

    // 0x1805db7bb: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4105;

    // 0x1805db807: cmp rdi, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = v4174;

    // 0x1805db85d: mov ecx, edx
    *(bytes<0>*)<sym> = t739;

    // 0x1805db86d: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4338;

    // 0x1805db89b: mov ecx, edx
    *(bytes<0>*)<sym> = t740;

    // 0x1805db8cd: mov ecx, edx
    *(bytes<0>*)<sym> = t741;

    // 0x1805db90f: mov ecx, edx
    *(bytes<0>*)<sym> = t742;

    // 0x1805db937: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4583;

    // 0x1805db94f: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4600;

    // 0x1805db971: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t743;
    *(uint8_t*)0x7fff001fec8e = t744;
    *(uint8_t*)0x7fff001fec8d = t745;
    *(uint8_t*)0x7fff001fec8c = t746;
    *(uint8_t*)0x7fff001fec8b = t747;
    *(uint8_t*)0x7fff001fec8a = t748;
    *(uint8_t*)0x7fff001fec89 = t749;
    *(uint64_t*)0x7fff001fec88 = v4625;

    // 0x1805db9b4: mov ecx, edx
    *(bytes<0>*)<sym> = t750;

    // 0x1805db9d0: cmp r8, rax
    *(bytes<0>*)<sym> = t751;

    // 0x1805db9db: movzx eax, bl
    *(bytes<0>*)<sym> = t752;
    *(bytes<0>*)<sym> = t753;

    // 0x1805db9de: and ecx, eax
    *(bytes<0>*)<sym> = t754;

    // 0x1805db9e0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t755;
    *(uint8_t*)0x7fff001fedc6 = t756;
    *(uint8_t*)0x7fff001fedc5 = t757;
    *(uint8_t*)0x7fff001fedc4 = t758;
    *(uint8_t*)0x7fff001fedc3 = t759;
    *(uint8_t*)0x7fff001fedc2 = t760;
    *(uint8_t*)0x7fff001fedc1 = t761;
    *(uint64_t*)0x7fff001fedc0 = v4761;

    // 0x1805dba14: mov ecx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x1805dba3f: mov ecx, eax
    *(bytes<0>*)<sym> = t763;

    // 0x1805dba78: mov ecx, eax
    *(bytes<0>*)<sym> = t764;

    // 0x1805dbab7: mov ecx, eax
    *(bytes<0>*)<sym> = t765;

    // 0x1805dbacf: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t766;
    *(uint8_t*)0x7fff001fecc6 = t767;
    *(uint8_t*)0x7fff001fecc5 = t768;
    *(uint8_t*)0x7fff001fecc4 = t769;
    *(uint8_t*)0x7fff001fecc3 = t770;
    *(uint8_t*)0x7fff001fecc2 = t771;
    *(uint8_t*)0x7fff001fecc1 = t772;
    *(uint64_t*)0x7fff001fecc0 = v5047;

    // 0x1805dbae5: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = t773;
    *(uint8_t*)0x7fff001fecce = t774;
    *(uint8_t*)0x7fff001feccd = t775;
    *(uint8_t*)0x7fff001feccc = t776;
    *(uint8_t*)0x7fff001feccb = t777;
    *(uint8_t*)0x7fff001fecca = t778;
    *(uint8_t*)0x7fff001fecc9 = t779;
    *(uint64_t*)0x7fff001fecc8 = v5085;

    // 0x1805dbaef: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t780;
    *(uint8_t*)0x7fff001fecd6 = t781;
    *(uint8_t*)0x7fff001fecd5 = t782;
    *(uint8_t*)0x7fff001fecd4 = t783;
    *(uint8_t*)0x7fff001fecd3 = t784;
    *(uint8_t*)0x7fff001fecd2 = t785;
    *(uint8_t*)0x7fff001fecd1 = t786;
    *(uint64_t*)0x7fff001fecd0 = v5100;

    // 0x1805dbb03: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t787;
    *(uint8_t*)0x7fff001fed46 = t788;
    *(uint8_t*)0x7fff001fed45 = t789;
    *(uint8_t*)0x7fff001fed44 = t790;
    *(uint8_t*)0x7fff001fed43 = t791;
    *(uint8_t*)0x7fff001fed42 = t792;
    *(uint8_t*)0x7fff001fed41 = t793;
    *(uint64_t*)0x7fff001fed40 = v5121;

    // 0x1805dbb1c: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = t794;

    // 0x1805dbb41: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5192;

    // 0x1805dbb4e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5211;

    // 0x1805dbb76: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t795;
    *(uint8_t*)0x7fff001fed86 = t796;
    *(uint8_t*)0x7fff001fed85 = t797;
    *(uint8_t*)0x7fff001fed84 = t798;
    *(uint8_t*)0x7fff001fed83 = t799;
    *(uint8_t*)0x7fff001fed82 = t800;
    *(uint8_t*)0x7fff001fed81 = t801;
    *(uint64_t*)0x7fff001fed80 = v5253;

    // 0x1805dbb85: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x3b;
    *(uint8_t*)0x7fff001fed9d = 0xa;
    *(uint8_t*)0x7fff001fed9c = 0xab;
    *(uint32_t*)0x7fff001fed9c = 0x3b0aab;

    // 0x1805dbb8b: add r10d, eax
    *(bytes<0>*)<sym> = t802;

    // 0x1805dbba7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t803;
    *(uint8_t*)0x7fff001fecee = t804;
    *(uint8_t*)0x7fff001feced = t805;
    *(uint8_t*)0x7fff001fecec = t806;
    *(uint8_t*)0x7fff001feceb = t807;
    *(uint8_t*)0x7fff001fecea = t808;
    *(uint8_t*)0x7fff001fece9 = t809;
    *(uint64_t*)0x7fff001fece8 = v5325;

    // 0x1805dbbae: add r10d, eax
    *(bytes<0>*)<sym> = t810;

    // 0x1805dbbb1: mov ecx, eax
    *(bytes<0>*)<sym> = t811;

    // 0x1805dbbb3: or ecx, r11d
    *(bytes<0>*)<sym> = t812;

    // 0x1805dbbb6: sub r10d, ecx
    *(bytes<0>*)<sym> = t813;

    // 0x1805dbbd9: cmp rax, rcx
    *(bytes<0>*)<sym> = t814;

    // 0x1805dbbe4: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t815;
    *(uint32_t*)0x7fff001fed98 = t816;

    // 0x1805dbbea: add r10d, eax
    *(bytes<0>*)<sym> = t817;

    // 0x1805dbc00: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x76;
    *(uint8_t*)0x7fff001fedfe = 0x15;
    *(uint8_t*)0x7fff001fedfd = 0x57;
    *(uint8_t*)0x7fff001fedfc = 0x73;
    *(uint64_t*)0x7fff001fedf8 = v5446;

    // 0x1805dbc10: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t818;
    *(uint8_t*)0x7fff001fee26 = t819;
    *(uint8_t*)0x7fff001fee25 = t820;
    *(uint8_t*)0x7fff001fee24 = t821;
    *(uint8_t*)0x7fff001fee23 = t822;
    *(uint8_t*)0x7fff001fee22 = t823;
    *(uint8_t*)0x7fff001fee21 = t824;
    *(uint64_t*)0x7fff001fee20 = v5469;

    // 0x1805dbc17: cmp rax, r8
    *(bytes<0>*)<sym> = t825;

    // 0x1805dbc22: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t826;
    *(uint32_t*)0x7fff001fed94 = t827;

    // 0x1805dbc28: add r10d, eax
    *(bytes<0>*)<sym> = t828;

    // 0x1805dbc34: cmp rax, rcx
    *(bytes<0>*)<sym> = t829;

    // 0x1805dbc3f: sub r10d, eax
    *(bytes<0>*)<sym> = t830;

    // 0x1805dbc4b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t831;
    *(uint8_t*)0x7fff001fee06 = t832;
    *(uint8_t*)0x7fff001fee05 = t833;
    *(uint8_t*)0x7fff001fee04 = t834;
    *(uint8_t*)0x7fff001fee03 = t835;
    *(uint8_t*)0x7fff001fee02 = t836;
    *(uint8_t*)0x7fff001fee01 = t837;
    *(uint64_t*)0x7fff001fee00 = v5578;

    // 0x1805dbc51: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805dbc5e: mov edx, r12d
    *(bytes<0>*)<sym> = t838;

    // 0x1805dbc61: mov dword ptr [rbp - 0x134], r13d
    *(uint8_t*)0x7fff001fecff = t839;
    *(uint8_t*)0x7fff001fecfe = t840;
    *(uint8_t*)0x7fff001fecfd = t841;
    *(uint8_t*)0x7fff001fecfc = t842;
    *(uint32_t*)0x7fff001fecfc = v5355;

    // 0x1805dbc68: sub edx, r13d
    *(bytes<0>*)<sym> = t843;

    // 0x1805dbc6b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t844;
    *(uint8_t*)0x7fff001fedbe = t845;
    *(uint8_t*)0x7fff001fedbd = t846;
    *(uint8_t*)0x7fff001fedbc = t847;
    *(uint8_t*)0x7fff001fedbb = t848;
    *(uint8_t*)0x7fff001fedba = t849;
    *(uint8_t*)0x7fff001fedb9 = t850;
    *(uint64_t*)0x7fff001fedb8 = v5626;

    // 0x1805dbc6f: add r11d, edx
    *(bytes<0>*)<sym> = t851;

    // 0x1805dbc72: mov r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t816;

    // 0x1805dbc79: add r11d, r9d
    *(bytes<0>*)<sym> = t852;

    // 0x1805dbc7c: sub r11d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x1805dbc99: sub esi, r8d
    *(bytes<0>*)<sym> = t854;

    // 0x1805dbc9c: sub esi, r12d
    *(bytes<0>*)<sym> = t855;

    // 0x1805dbc9f: sub esi, r9d
    *(bytes<0>*)<sym> = t856;

    // 0x1805dbca5: add esi, eax
    *(bytes<0>*)<sym> = t857;

    // 0x1805dbca7: mov r9d, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1805dbcaa: mov dword ptr [rbp - 0x12c], eax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = t859;
    *(uint32_t*)0x7fff001fed04 = t858;

    // 0x1805dbcb0: mov r15d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t827;

    // 0x1805dbcb7: sub esi, r15d
    *(bytes<0>*)<sym> = t860;

    // 0x1805dbcbc: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1805dbcc2: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5563;

    // 0x1805dbcc9: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t861;
    *(uint8_t*)0x7fff001fed76 = t862;
    *(uint8_t*)0x7fff001fed75 = t863;
    *(uint8_t*)0x7fff001fed74 = t864;
    *(uint8_t*)0x7fff001fed73 = t865;
    *(uint8_t*)0x7fff001fed72 = t866;
    *(uint8_t*)0x7fff001fed71 = t867;
    *(uint64_t*)0x7fff001fed70 = v5690;

    // 0x1805dbcd4: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t868;
    *(uint8_t*)0x7fff001fecae = t869;
    *(uint8_t*)0x7fff001fecad = t870;
    *(uint8_t*)0x7fff001fecac = t871;
    *(uint8_t*)0x7fff001fecab = t872;
    *(uint8_t*)0x7fff001fecaa = t873;
    *(uint8_t*)0x7fff001feca9 = t874;
    *(uint64_t*)0x7fff001feca8 = v5815;

    // 0x1805dbcf3: cmp rax, 1
    *(bytes<0>*)<sym> = t875;

    // 0x1805dbcfb: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t876;
    *(uint8_t*)0x7fff001fedfa = t877;
    *(uint8_t*)0x7fff001fedf9 = t878;
    *(uint32_t*)0x7fff001fedf8 = v5769;

    // 0x1805dbcfe: adc esi, -1
    *(bytes<0>*)<sym> = t879;

    // 0x1805dbd01: cmp rdi, rax
    *(bytes<0>*)<sym> = t880;

    // 0x1805dbd04: adc esi, r11d
    *(bytes<0>*)<sym> = t881;

    // 0x1805dbd07: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5675;

    // 0x1805dbd2f: shr esi, 0x16
    *(bytes<0>*)<sym> = t882;

    // 0x1805dbd32: and esi, 1
    *(bytes<0>*)<sym> = t883;

    // 0x1805dbd42: add esi, r8d
    *(bytes<0>*)<sym> = t884;

    // 0x1805dbd45: add esi, r13d
    *(bytes<0>*)<sym> = t885;

    // 0x1805dbd48: add esi, r15d
    *(bytes<0>*)<sym> = t886;

    // 0x1805dbd4b: sub esi, r9d
    *(bytes<0>*)<sym> = t887;

    // 0x1805dbd53: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t888;
    *(uint8_t*)0x7fff001fedbe = t889;
    *(uint8_t*)0x7fff001fedbd = t890;
    *(uint8_t*)0x7fff001fedbc = t891;
    *(uint8_t*)0x7fff001fedbb = t892;
    *(uint8_t*)0x7fff001fedba = t893;
    *(uint8_t*)0x7fff001fedb9 = t894;
    *(uint64_t*)0x7fff001fedb8 = v6027;

    // 0x1805dbd84: mov ecx, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dbd8a: mov ecx, edi
    *(bytes<0>*)<sym> = t896;

    // 0x1805dbdb7: mov ecx, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dbdbd: mov ecx, edi
    *(bytes<0>*)<sym> = t897;

    // 0x1805dbde6: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t898;
    *(uint8_t*)0x7fff001fec9e = t899;
    *(uint8_t*)0x7fff001fec9d = t900;
    *(uint8_t*)0x7fff001fec9c = t901;
    *(uint8_t*)0x7fff001fec9b = t902;
    *(uint8_t*)0x7fff001fec9a = t903;
    *(uint8_t*)0x7fff001fec99 = t904;
    *(uint64_t*)0x7fff001fec98 = v6126;

    // 0x1805dbdfe: mov ecx, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dbe04: mov ecx, edi
    *(bytes<0>*)<sym> = t905;

    // 0x1805dbe3e: mov ecx, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dbe44: mov ecx, edi
    *(bytes<0>*)<sym> = t906;

    // 0x1805dbe70: mov ecx, edx
    *(bytes<0>*)<sym> = t907;

    // 0x1805dbe79: movzx edi, cl
    *(bytes<0>*)<sym> = t908;
    *(bytes<0>*)<sym> = t909;

    // 0x1805dbe7e: and eax, 1
    *(bytes<0>*)<sym> = t910;

    // 0x1805dbe81: imul eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t911;

    // 0x1805dbe87: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t912;
    *(uint8_t*)0x7fff001fedfa = t913;
    *(uint8_t*)0x7fff001fedf9 = t914;
    *(uint32_t*)0x7fff001fedf8 = v6419;

    // 0x1805dbeb9: and ecx, 1
    *(bytes<0>*)<sym> = t910;

    // 0x1805dbebc: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t915;
    *(uint8_t*)0x7fff001feca6 = t916;
    *(uint8_t*)0x7fff001feca5 = t917;
    *(uint8_t*)0x7fff001feca4 = t918;
    *(uint8_t*)0x7fff001feca3 = t919;
    *(uint8_t*)0x7fff001feca2 = t920;
    *(uint8_t*)0x7fff001feca1 = t921;
    *(uint64_t*)0x7fff001feca0 = v6463;

    // 0x1805dbec7: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t922;
    *(uint8_t*)0x7fff001fecbe = t923;
    *(uint8_t*)0x7fff001fecbd = t924;
    *(uint8_t*)0x7fff001fecbc = t925;
    *(uint8_t*)0x7fff001fecbb = t926;
    *(uint8_t*)0x7fff001fecba = t927;
    *(uint8_t*)0x7fff001fecb9 = t928;
    *(uint64_t*)0x7fff001fecb8 = v6481;

    // 0x1805dbede: cmp rcx, rax
    *(bytes<0>*)<sym> = t929;

    // 0x1805dbee1: adc r10d, esi
    *(bytes<0>*)<sym> = t930;

    // 0x1805dbef9: mov dword ptr [rax + r8], esi
    *(uint8_t*)0x7fff001fec5b = t931;
    *(uint8_t*)0x7fff001fec5a = t932;
    *(uint8_t*)0x7fff001fec59 = t933;
    *(uint32_t*)0x7fff001fec58 = t934;

    // 0x1805dbefd: mov eax, edx
    *(bytes<0>*)<sym> = t907;

    // 0x1805dbf12: shr esi, 0x16
    *(bytes<0>*)<sym> = t935;

    // 0x1805dbf15: and esi, 1
    *(bytes<0>*)<sym> = t936;

    // 0x1805dbf23: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t937;
    *(uint8_t*)0x7fff001fee06 = t938;
    *(uint8_t*)0x7fff001fee05 = t939;
    *(uint8_t*)0x7fff001fee04 = t940;
    *(uint8_t*)0x7fff001fee03 = t941;
    *(uint8_t*)0x7fff001fee02 = t942;
    *(uint8_t*)0x7fff001fee01 = t943;
    *(uint64_t*)0x7fff001fee00 = v6617;

    // 0x1805dbf27: mov r9d, ecx
    *(bytes<0>*)<sym> = t944;

    // 0x1805dbf2a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t945;
    *(uint8_t*)0x7fff001fee0e = t946;
    *(uint8_t*)0x7fff001fee0d = t947;
    *(uint8_t*)0x7fff001fee0c = t948;
    *(uint8_t*)0x7fff001fee0b = t949;
    *(uint8_t*)0x7fff001fee0a = t950;
    *(uint8_t*)0x7fff001fee09 = t951;
    *(uint64_t*)0x7fff001fee08 = v6576;

    // 0x1805dbf31: mov r12d, edi
    *(bytes<0>*)<sym> = t952;

    // 0x1805dbf58: mov ecx, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dbf5e: mov ecx, edi
    *(bytes<0>*)<sym> = t953;

    // 0x1805dbf84: mov ecx, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dbf8a: mov ecx, edi
    *(bytes<0>*)<sym> = t954;

    // 0x1805dbfbe: mov ecx, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dbfc4: mov ecx, edi
    *(bytes<0>*)<sym> = t955;

    // 0x1805dbffb: mov ecx, r15d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dc001: mov ecx, edi
    *(bytes<0>*)<sym> = t956;

    // 0x1805dc087: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fec5f = t957;
    *(uint8_t*)0x7fff001fec5e = t958;
    *(uint8_t*)0x7fff001fec5d = t959;
    *(uint8_t*)0x7fff001fec5c = t960;
    *(uint8_t*)0x7fff001fec5b = t961;
    *(uint8_t*)0x7fff001fec5a = t962;
    *(uint8_t*)0x7fff001fec59 = t963;
    *(uint64_t*)0x7fff001fec58 = v7037;

    // 0x1805dc16e: movzx esi, al
    *(bytes<0>*)<sym> = t964;
    *(bytes<0>*)<sym> = t965;

    // 0x1805dc17a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7325;

    // 0x1805dc196: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7345;

    // 0x1805dc1a8: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1805dc1d9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7391;

    // 0x1805dc204: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805dc21d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t966;
    *(uint8_t*)0x7fff001fee16 = t967;
    *(uint8_t*)0x7fff001fee15 = t968;
    *(uint8_t*)0x7fff001fee14 = t969;
    *(uint8_t*)0x7fff001fee13 = t970;
    *(uint8_t*)0x7fff001fee12 = t971;
    *(uint8_t*)0x7fff001fee11 = t972;
    *(uint64_t*)0x7fff001fee10 = v7488;

    // 0x1805dc26b: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7576;

    // 0x1805dc275: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7594;

    // 0x1805dc283: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t973;
    *(uint8_t*)0x7fff001fedde = t974;
    *(uint8_t*)0x7fff001feddd = t975;
    *(uint8_t*)0x7fff001feddc = t976;
    *(uint8_t*)0x7fff001feddb = t977;
    *(uint8_t*)0x7fff001fedda = t978;
    *(uint8_t*)0x7fff001fedd9 = t979;
    *(uint64_t*)0x7fff001fedd8 = v7616;

    // 0x1805dc287: sub qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t980;
    *(uint8_t*)0x7fff001fee1e = t981;
    *(uint8_t*)0x7fff001fee1d = t982;
    *(uint8_t*)0x7fff001fee1c = t983;
    *(uint8_t*)0x7fff001fee1b = t984;
    *(uint8_t*)0x7fff001fee1a = t985;
    *(uint8_t*)0x7fff001fee19 = t986;
    *(uint64_t*)0x7fff001fee18 = t325;

    // 0x1805dc28e: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7652;

    // 0x1805dc297: cmp qword ptr [rbp - 0x170], 0
    *(bytes<0>*)<sym> = v5047;

    // 0x1805dc2a2: mov ebx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t794;

    // 0x1805dc2a5: and ebx, eax
    *(bytes<0>*)<sym> = t987;

    // 0x1805dc2ad: or ebx, eax
    *(bytes<0>*)<sym> = t988;

    // 0x1805dc2b5: movzx eax, al
    *(bytes<0>*)<sym> = t989;
    *(bytes<0>*)<sym> = t990;

    // 0x1805dc2b8: and eax, ebx
    *(bytes<0>*)<sym> = t991;

    // 0x1805dc2ba: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t992;
    *(uint8_t*)0x7fff001fedf6 = t993;
    *(uint8_t*)0x7fff001fedf5 = t994;
    *(uint8_t*)0x7fff001fedf4 = t995;
    *(uint8_t*)0x7fff001fedf3 = t996;
    *(uint8_t*)0x7fff001fedf2 = t997;
    *(uint8_t*)0x7fff001fedf1 = t998;
    *(uint64_t*)0x7fff001fedf0 = v7722;

    // 0x1805dc2fe: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t999;
    *(uint8_t*)0x7fff001fede6 = t1000;
    *(uint8_t*)0x7fff001fede5 = t1001;
    *(uint8_t*)0x7fff001fede4 = t1002;
    *(uint8_t*)0x7fff001fede3 = t1003;
    *(uint8_t*)0x7fff001fede2 = t1004;
    *(uint8_t*)0x7fff001fede1 = t1005;
    *(uint64_t*)0x7fff001fede0 = v7779;

    // 0x1805dc32a: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t1006;
    *(uint8_t*)0x7fff001fed1e = t1007;
    *(uint8_t*)0x7fff001fed1d = t1008;
    *(uint8_t*)0x7fff001fed1c = t1009;
    *(uint8_t*)0x7fff001fed1b = t1010;
    *(uint8_t*)0x7fff001fed1a = t1011;
    *(uint8_t*)0x7fff001fed19 = t1012;
    *(uint64_t*)0x7fff001fed18 = v7858;

    // 0x1805dc3cc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1013;
    *(uint8_t*)0x7fff001fedf6 = t1014;
    *(uint8_t*)0x7fff001fedf5 = t1015;
    *(uint8_t*)0x7fff001fedf4 = t1016;
    *(uint8_t*)0x7fff001fedf3 = t996;
    *(uint8_t*)0x7fff001fedf2 = t997;
    *(uint8_t*)0x7fff001fedf1 = t998;
    *(uint64_t*)0x7fff001fedf0 = v8054;

    // 0x1805dc3dc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1017;
    *(uint8_t*)0x7fff001fed3e = t1018;
    *(uint8_t*)0x7fff001fed3d = t1019;
    *(uint8_t*)0x7fff001fed3c = t1020;
    *(uint8_t*)0x7fff001fed3b = t1021;
    *(uint8_t*)0x7fff001fed3a = t1022;
    *(uint8_t*)0x7fff001fed39 = t1023;
    *(uint64_t*)0x7fff001fed38 = v8078;

    // 0x1805dc42a: cmp r11, r13
    *(bytes<0>*)<sym> = 0x1;

    // 0x1805dc436: cmp r14, r12
    *(bytes<0>*)<sym> = v8176;

    // 0x1805dc43e: cmp r14, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805dc563: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa19888c6d7893438;

    // 0x1805dc5ab: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x8b;
    *(uint8_t*)0x7fff001fee1e = 0xf6;
    *(uint8_t*)0x7fff001fee1d = 0x59;
    *(uint8_t*)0x7fff001fee1c = 0xd9;
    *(uint8_t*)0x7fff001fee1b = 0x16;
    *(uint8_t*)0x7fff001fee1a = 0xea;
    *(uint8_t*)0x7fff001fee19 = 0x18;
    *(uint64_t*)0x7fff001fee18 = v8682;

    // 0x1805dc5cd: xor edx, 0x3f
    *(bytes<0>*)<sym> = t1024;

    // 0x1805dc5d0: imul eax, edx
    *(bytes<0>*)<sym> = t1025;

    // 0x1805dc5d8: add eax, edx
    *(bytes<0>*)<sym> = t1026;

    // 0x1805dc628: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x8b;
    *(uint8_t*)0x7fff001fed26 = 0xf2;
    *(uint8_t*)0x7fff001fed25 = 0x55;
    *(uint8_t*)0x7fff001fed24 = 0xe8;
    *(uint8_t*)0x7fff001fed23 = 0xd9;
    *(uint8_t*)0x7fff001fed22 = 0x15;
    *(uint8_t*)0x7fff001fed21 = 0xe7;
    *(uint64_t*)0x7fff001fed20 = v8830;

    // 0x1805dc641: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1027;
    *(uint8_t*)0x7fff001fee26 = t1028;
    *(uint8_t*)0x7fff001fee25 = t1029;
    *(uint8_t*)0x7fff001fee24 = t1030;
    *(uint8_t*)0x7fff001fee23 = t1031;
    *(uint8_t*)0x7fff001fee22 = t1032;
    *(uint8_t*)0x7fff001fee21 = t1033;
    *(uint64_t*)0x7fff001fee20 = v8863;

    // 0x1805dc670: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t1034;
    *(uint8_t*)0x7fff001fed86 = t1035;
    *(uint8_t*)0x7fff001fed85 = t1036;
    *(uint8_t*)0x7fff001fed84 = t1037;
    *(uint8_t*)0x7fff001fed83 = t1038;
    *(uint8_t*)0x7fff001fed82 = t1039;
    *(uint8_t*)0x7fff001fed81 = t1040;
    *(uint64_t*)0x7fff001fed80 = v8922;

    // 0x1805dc6bb: mov ecx, esi
    *(bytes<0>*)<sym> = t1041;

    // 0x1805dc6f3: mov ecx, esi
    *(bytes<0>*)<sym> = t1042;

    // 0x1805dc736: mov ecx, esi
    *(bytes<0>*)<sym> = t1043;

    // 0x1805dc779: mov ecx, esi
    *(bytes<0>*)<sym> = t1044;

    // 0x1805dc795: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t1045;
    *(uint8_t*)0x7fff001fed2e = t1046;
    *(uint8_t*)0x7fff001fed2d = t1047;
    *(uint8_t*)0x7fff001fed2c = t1048;
    *(uint8_t*)0x7fff001fed2b = t1049;
    *(uint8_t*)0x7fff001fed2a = t1050;
    *(uint8_t*)0x7fff001fed29 = t1051;
    *(uint64_t*)0x7fff001fed28 = v8811;

    // 0x1805dc7a4: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9297;

    // 0x1805dc7b1: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t1052;
    *(uint8_t*)0x7fff001fed56 = t1053;
    *(uint8_t*)0x7fff001fed55 = t1054;
    *(uint8_t*)0x7fff001fed54 = t1055;
    *(uint8_t*)0x7fff001fed53 = t1056;
    *(uint8_t*)0x7fff001fed52 = t1057;
    *(uint8_t*)0x7fff001fed51 = t1058;
    *(uint64_t*)0x7fff001fed50 = v9320;

    // 0x1805dc7cf: add qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t1059;
    *(uint8_t*)0x7fff001fee26 = t1060;
    *(uint8_t*)0x7fff001fee25 = t1061;
    *(uint8_t*)0x7fff001fee24 = t1062;
    *(uint8_t*)0x7fff001fee23 = t1063;
    *(uint8_t*)0x7fff001fee22 = t1064;
    *(uint8_t*)0x7fff001fee21 = t1065;
    *(uint64_t*)0x7fff001fee20 = t1066;

    // 0x1805dc7fc: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t1067;
    *(uint8_t*)0x7fff001fede6 = t1068;
    *(uint8_t*)0x7fff001fede5 = t1069;
    *(uint8_t*)0x7fff001fede4 = t1070;
    *(uint8_t*)0x7fff001fede3 = t1071;
    *(uint8_t*)0x7fff001fede2 = t1072;
    *(uint8_t*)0x7fff001fede1 = t1073;
    *(uint64_t*)0x7fff001fede0 = v8849;

    // 0x1805dc804: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t1074;
    *(uint8_t*)0x7fff001fee06 = t1075;
    *(uint8_t*)0x7fff001fee05 = t1076;
    *(uint8_t*)0x7fff001fee04 = t1077;
    *(uint8_t*)0x7fff001fee03 = t1078;
    *(uint8_t*)0x7fff001fee02 = t1079;
    *(uint8_t*)0x7fff001fee01 = t1080;
    *(uint64_t*)0x7fff001fee00 = v9436;

    // 0x1805dc808: sub r12d, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t1081;

    // 0x1805dc80f: add r12d, dword ptr [rbp - 0x134]
    *(bytes<0>*)<sym> = t1082;

    // 0x1805dc816: sub r12d, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t1083;

    // 0x1805dc81d: sub r12d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1084;

    // 0x1805dc824: add r12d, dword ptr [rbp - 0x12c]
    *(bytes<0>*)<sym> = t1085;

    // 0x1805dc82b: sub r12d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t1086;

    // 0x1805dc845: cmp rcx, rdx
    *(bytes<0>*)<sym> = t1087;

    // 0x1805dc848: adc r12d, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t1088;

    // 0x1805dc84f: cmp rax, 1
    *(bytes<0>*)<sym> = t1089;

    // 0x1805dc853: adc r12d, -1
    *(bytes<0>*)<sym> = t1090;

    // 0x1805dc857: sub r12d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1091;

    // 0x1805dc865: shr edi, 0x16
    *(bytes<0>*)<sym> = t1092;

    // 0x1805dc868: and edi, 1
    *(bytes<0>*)<sym> = t1093;

    // 0x1805dc876: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t945;
    *(uint8_t*)0x7fff001fee0e = t946;
    *(uint8_t*)0x7fff001fee0d = t947;
    *(uint8_t*)0x7fff001fee0c = t948;
    *(uint8_t*)0x7fff001fee0b = t949;
    *(uint8_t*)0x7fff001fee0a = t950;
    *(uint8_t*)0x7fff001fee09 = t951;
    *(uint64_t*)0x7fff001fee08 = v9628;

    // 0x1805dc87a: mov edx, r13d
    *(bytes<0>*)<sym> = t1094;

    // 0x1805dc8a4: mov ecx, r14d
    *(bytes<0>*)<sym> = t1095;

    // 0x1805dc8aa: mov ecx, r8d
    *(bytes<0>*)<sym> = t1096;

    // 0x1805dc8d1: mov ecx, r14d
    *(bytes<0>*)<sym> = t1095;

    // 0x1805dc8d7: mov ecx, r10d
    *(bytes<0>*)<sym> = t1097;

    // 0x1805dc90c: mov ecx, r14d
    *(bytes<0>*)<sym> = t1095;

    // 0x1805dc912: mov ecx, esi
    *(bytes<0>*)<sym> = t1098;

    // 0x1805dc949: mov ecx, r14d
    *(bytes<0>*)<sym> = t1095;

    // 0x1805dc94f: mov ecx, esi
    *(bytes<0>*)<sym> = t1099;

    // 0x1805dc989: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1100;
    *(uint8_t*)0x7fff001fee46 = t1101;
    *(uint8_t*)0x7fff001fee45 = t1102;
    *(uint8_t*)0x7fff001fee44 = t1103;
    *(uint8_t*)0x7fff001fee43 = t1104;
    *(uint8_t*)0x7fff001fee42 = t1105;
    *(uint8_t*)0x7fff001fee41 = t1106;
    *(uint64_t*)0x7fff001fee40 = v9962;

    // 0x1805dc994: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1107;
    *(uint8_t*)0x7fff001fee4e = t1108;
    *(uint8_t*)0x7fff001fee4d = t1109;
    *(uint8_t*)0x7fff001fee4c = t1110;
    *(uint8_t*)0x7fff001fee4b = t1111;
    *(uint8_t*)0x7fff001fee4a = t1112;
    *(uint8_t*)0x7fff001fee49 = t1113;
    *(uint64_t*)0x7fff001fee48 = v9975;

    // 0x1805dc9b1: movzx ecx, r13b
    *(bytes<0>*)<sym> = t1114;
    *(bytes<0>*)<sym> = t1115;

    // 0x1805dc9b7: and eax, 1
    *(bytes<0>*)<sym> = t1116;

    // 0x1805dc9d4: and edx, 1
    *(bytes<0>*)<sym> = t1117;

    // 0x1805dc9e5: sub edx, r9d
    *(bytes<0>*)<sym> = t1118;

    // 0x1805dc9e8: add edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1119;

    // 0x1805dc9eb: and ecx, 1
    *(bytes<0>*)<sym> = t1116;

    // 0x1805dc9ee: imul ecx, edx
    *(bytes<0>*)<sym> = t1120;

    // 0x1805dc9f9: cmp rsi, r8
    *(bytes<0>*)<sym> = t1121;

    // 0x1805dc9ff: cmp rdi, rsi
    *(bytes<0>*)<sym> = t1122;

    // 0x1805dca02: adc ecx, r9d
    *(bytes<0>*)<sym> = t1123;

    // 0x1805dca0c: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t1124;
    *(uint8_t*)0x7fff001fee7e = t1125;
    *(uint8_t*)0x7fff001fee7d = t1126;
    *(uint8_t*)0x7fff001fee7c = t1127;
    *(uint8_t*)0x7fff001fee7b = t1128;
    *(uint8_t*)0x7fff001fee7a = t1129;
    *(uint8_t*)0x7fff001fee79 = t1130;
    *(uint64_t*)0x7fff001fee78 = v10167;

    // 0x1805dca11: add ecx, edx
    *(bytes<0>*)<sym> = t1131;

    // 0x1805dca16: cmp rdi, rax
    *(bytes<0>*)<sym> = t1132;

    // 0x1805dca1e: sbb edx, 0
    *(bytes<0>*)<sym> = t1133;

    // 0x1805dca21: add edx, ecx
    *(bytes<0>*)<sym> = t1134;

    // 0x1805dca41: lea ecx, [rax + rax]
    *(bytes<0>*)<sym> = t1135;

    // 0x1805dca46: lea esi, [rax + 0x1f]
    *(bytes<0>*)<sym> = t1136;

    // 0x1805dca50: mov edi, eax
    *(bytes<0>*)<sym> = t1137;

    // 0x1805dca52: mov ecx, eax
    *(bytes<0>*)<sym> = t1137;

    // 0x1805dca63: shr eax, 5
    *(bytes<0>*)<sym> = t1138;

    // 0x1805dca6d: cmp bl, sil
    *(bytes<0>*)<sym> = t1139;

    // 0x1805dca73: cmp dl, 1
    *(bytes<0>*)<sym> = t1140;

    // 0x1805dca79: cmp bl, dil
    *(bytes<0>*)<sym> = t1141;

    // 0x1805dca7e: lea eax, [rcx - 1]
    *(bytes<0>*)<sym> = t1142;

    // 0x1805dca98: mov ecx, esi
    *(bytes<0>*)<sym> = t1143;

    // 0x1805dca9a: and ecx, 0xfffff
    *(bytes<0>*)<sym> = t1144;

    // 0x1805dcaad: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1145;
    *(uint8_t*)0x7fff001fee26 = t1146;
    *(uint8_t*)0x7fff001fee25 = t1147;
    *(uint8_t*)0x7fff001fee24 = t1148;
    *(uint8_t*)0x7fff001fee23 = t1149;
    *(uint8_t*)0x7fff001fee22 = t1150;
    *(uint8_t*)0x7fff001fee21 = t1151;
    *(uint64_t*)0x7fff001fee20 = v10472;

    // 0x1805dcab5: lea ecx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t1152;

    // 0x1805dcac5: mov r11d, eax
    *(bytes<0>*)<sym> = t1153;

    // 0x1805dcacc: and eax, 0xe00000
    *(bytes<0>*)<sym> = t1154;

    // 0x1805dcad1: or eax, ecx
    *(bytes<0>*)<sym> = t1155;

    // 0x1805dcad3: and r11d, 0xfffff
    *(bytes<0>*)<sym> = t1156;

    // 0x1805dcada: lea ecx, [r11 + r11]
    *(bytes<0>*)<sym> = t1157;

    // 0x1805dcae2: cmp rdx, rcx
    *(bytes<0>*)<sym> = t1158;

    // 0x1805dcae5: adc eax, 0
    *(bytes<0>*)<sym> = t1159;

    // 0x1805dcaeb: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t1160;
    *(uint8_t*)0x7fff001feebe = t1161;
    *(uint8_t*)0x7fff001feebd = t1162;
    *(uint8_t*)0x7fff001feebc = t1163;
    *(uint8_t*)0x7fff001feebb = t1164;
    *(uint8_t*)0x7fff001feeba = t1165;
    *(uint8_t*)0x7fff001feeb9 = t1166;
    *(uint64_t*)0x7fff001feeb8 = v8321;

    // 0x1805dcb41: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1167;
    *(uint8_t*)0x7fff001feec6 = t1168;
    *(uint8_t*)0x7fff001feec5 = t1169;
    *(uint8_t*)0x7fff001feec4 = t1170;
    *(uint8_t*)0x7fff001feec3 = t1171;
    *(uint8_t*)0x7fff001feec2 = t1172;
    *(uint8_t*)0x7fff001feec1 = t1173;
    *(uint64_t*)0x7fff001feec0 = v10659;

    // 0x1805dcbea: cmp r9, rdi
    *(bytes<0>*)<sym> = t1174;

    // 0x1805dcbf4: cmp rdi, rax
    *(bytes<0>*)<sym> = t1175;

    // 0x1805dcbf7: sbb r10d, 0
    *(bytes<0>*)<sym> = t1176;

    // 0x1805dcbfb: mov qword ptr [r13 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t1177;
    *(uint8_t*)0x7fff001feefe = t1178;
    *(uint8_t*)0x7fff001feefd = t1179;
    *(uint8_t*)0x7fff001feefc = t1180;
    *(uint8_t*)0x7fff001feefb = t1181;
    *(uint8_t*)0x7fff001feefa = t1182;
    *(uint8_t*)0x7fff001feef9 = t1183;
    *(uint64_t*)0x7fff001feef8 = v10723;

    // 0x1805dcc3f: cmp r9, r11
    *(bytes<0>*)<sym> = t1184;

    // 0x1805dcc42: adc esi, 0
    *(bytes<0>*)<sym> = t1185;

    // 0x1805dcc45: mov qword ptr [r13 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1186;
    *(uint8_t*)0x7fff001fef0e = t1187;
    *(uint8_t*)0x7fff001fef0d = t1188;
    *(uint8_t*)0x7fff001fef0c = t1189;
    *(uint8_t*)0x7fff001fef0b = t1190;
    *(uint8_t*)0x7fff001fef0a = t1191;
    *(uint8_t*)0x7fff001fef09 = t1192;
    *(uint64_t*)0x7fff001fef08 = v10946;

    // 0x1805dcc6d: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1193;
    *(uint8_t*)0x7fff001fef66 = t1194;
    *(uint8_t*)0x7fff001fef65 = t1195;
    *(uint8_t*)0x7fff001fef64 = t1196;
    *(uint8_t*)0x7fff001fef63 = t1197;
    *(uint8_t*)0x7fff001fef62 = t1198;
    *(uint8_t*)0x7fff001fef61 = t1199;
    *(uint64_t*)0x7fff001fef60 = v11063;

    // 0x1805dcd02: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11160;

    // 0x1805dcd2a: mov qword ptr [r13 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v11256;

    // 0x1805dcd31: mov qword ptr [r13 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v11248;

    // 0x1805dcdfe: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t1200;
    *(uint8_t*)0x7fff001fefde = t1201;
    *(uint8_t*)0x7fff001fefdd = t1202;
    *(uint8_t*)0x7fff001fefdc = t1203;
    *(uint8_t*)0x7fff001fefdb = t1204;
    *(uint8_t*)0x7fff001fefda = t1205;
    *(uint8_t*)0x7fff001fefd9 = t1206;
    *(uint64_t*)0x7fff001fefd8 = v11456;

    // 0x1803fa11c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x1803fa121;

    // 0x1803fa129: call 0x18000fd26
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x1803fa12e;

    // 0x18000fd26: push r15
    *(uint8_t*)0x7fff001feff7 = t1207;
    *(uint8_t*)0x7fff001feff6 = t1208;
    *(uint8_t*)0x7fff001feff5 = t1209;
    *(uint8_t*)0x7fff001feff4 = t1210;
    *(uint8_t*)0x7fff001feff3 = t1211;
    *(uint8_t*)0x7fff001feff2 = t1212;
    *(uint8_t*)0x7fff001feff1 = t1213;
    *(uint64_t*)0x7fff001feff0 = v11599;

    // 0x18000fd28: push r14
    *(uint8_t*)0x7fff001fefef = t1214;
    *(uint8_t*)0x7fff001fefee = t1215;
    *(uint8_t*)0x7fff001fefed = t1216;
    *(uint8_t*)0x7fff001fefec = t1217;
    *(uint8_t*)0x7fff001fefeb = t1218;
    *(uint8_t*)0x7fff001fefea = t1219;
    *(uint8_t*)0x7fff001fefe9 = t1220;
    *(uint64_t*)0x7fff001fefe8 = v11603;

    // 0x18000fd2a: push r13
    *(uint8_t*)0x7fff001fefe7 = t1221;
    *(uint8_t*)0x7fff001fefe6 = t1222;
    *(uint8_t*)0x7fff001fefe5 = t1223;
    *(uint8_t*)0x7fff001fefe4 = t1224;
    *(uint8_t*)0x7fff001fefe3 = t1225;
    *(uint8_t*)0x7fff001fefe2 = t1226;
    *(uint8_t*)0x7fff001fefe1 = t1227;
    *(uint64_t*)0x7fff001fefe0 = v11623;

    // 0x18000fd2c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11613;

    // 0x18000fd2e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1228;
    *(uint8_t*)0x7fff001fefd6 = t1229;
    *(uint8_t*)0x7fff001fefd5 = t1230;
    *(uint8_t*)0x7fff001fefd4 = t1231;
    *(uint8_t*)0x7fff001fefd3 = t1232;
    *(uint8_t*)0x7fff001fefd2 = t1233;
    *(uint8_t*)0x7fff001fefd1 = t1234;
    *(uint64_t*)0x7fff001fefd0 = v11619;

    // 0x18000fd2f: push rdi
    *(uint8_t*)0x7fff001fefcf = t1235;
    *(uint8_t*)0x7fff001fefce = t1236;
    *(uint8_t*)0x7fff001fefcd = t1237;
    *(uint8_t*)0x7fff001fefcc = t1238;
    *(uint8_t*)0x7fff001fefcb = t1239;
    *(uint8_t*)0x7fff001fefca = t1240;
    *(uint8_t*)0x7fff001fefc9 = t1241;
    *(uint64_t*)0x7fff001fefc8 = v11577;

    // 0x18000fd30: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1242;
    *(uint8_t*)0x7fff001fefc6 = t1243;
    *(uint8_t*)0x7fff001fefc5 = t1244;
    *(uint8_t*)0x7fff001fefc4 = t1245;
    *(uint8_t*)0x7fff001fefc3 = t1246;
    *(uint8_t*)0x7fff001fefc2 = t1247;
    *(uint8_t*)0x7fff001fefc1 = t1248;
    *(uint64_t*)0x7fff001fefc0 = v11633;

    // 0x18000fd31: push rbx
    *(uint8_t*)0x7fff001fefbf = t1249;
    *(uint8_t*)0x7fff001fefbe = t1250;
    *(uint8_t*)0x7fff001fefbd = t1251;
    *(uint8_t*)0x7fff001fefbc = t1252;
    *(uint8_t*)0x7fff001fefbb = t1253;
    *(uint8_t*)0x7fff001fefba = t1254;
    *(uint8_t*)0x7fff001fefb9 = t1255;
    *(uint64_t*)0x7fff001fefb8 = v11611;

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
    *(uint8_t*)0xb2f4871f4df2134c = t1256;
    *(uint8_t*)0xb2f4871f4df2134c = t1256;

    // 0xd0ff6c72d9b5616c: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1257;
    *(uint8_t*)0xb2f4871f4df2134c = t1257;

    // 0xd0ff6c72d9b5616e: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1258;
    *(uint8_t*)0xb2f4871f4df2134c = t1258;

    // 0xd0ff6c72d9b56170: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1259;
    *(uint8_t*)0xb2f4871f4df2134c = t1259;

    // 0xd0ff6c72d9b56172: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1260;
    *(uint8_t*)0xb2f4871f4df2134c = t1260;

    // 0xd0ff6c72d9b56174: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1261;
    *(uint8_t*)0xb2f4871f4df2134c = t1261;

    // 0xd0ff6c72d9b56176: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1262;
    *(uint8_t*)0xb2f4871f4df2134c = t1262;

    // 0xd0ff6c72d9b56178: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1263;
    *(uint8_t*)0xb2f4871f4df2134c = t1263;

    // 0xd0ff6c72d9b5617a: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1264;
    *(uint8_t*)0xb2f4871f4df2134c = t1264;

    // 0xd0ff6c72d9b5617c: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1265;
    *(uint8_t*)0xb2f4871f4df2134c = t1265;

    // 0xd0ff6c72d9b5617e: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1266;
    *(uint8_t*)0xb2f4871f4df2134c = t1266;

    // 0xd0ff6c72d9b56180: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1267;
    *(uint8_t*)0xb2f4871f4df2134c = t1267;

    // 0xd0ff6c72d9b56182: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1268;
    *(uint8_t*)0xb2f4871f4df2134c = t1268;

    // 0xd0ff6c72d9b56184: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1269;
    *(uint8_t*)0xb2f4871f4df2134c = t1269;

    // 0xd0ff6c72d9b56186: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1270;
    *(uint8_t*)0xb2f4871f4df2134c = t1270;

    // 0xd0ff6c72d9b56188: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1271;
    *(uint8_t*)0xb2f4871f4df2134c = t1271;

    // 0xd0ff6c72d9b5618a: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1272;
    *(uint8_t*)0xb2f4871f4df2134c = t1272;

    // 0xd0ff6c72d9b5618c: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1273;
    *(uint8_t*)0xb2f4871f4df2134c = t1273;

    // 0xd0ff6c72d9b5618e: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1274;
    *(uint8_t*)0xb2f4871f4df2134c = t1274;

    // 0xd0ff6c72d9b56190: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1275;
    *(uint8_t*)0xb2f4871f4df2134c = t1275;

    // 0xd0ff6c72d9b56192: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1276;
    *(uint8_t*)0xb2f4871f4df2134c = t1276;

    // 0xd0ff6c72d9b56194: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1277;
    *(uint8_t*)0xb2f4871f4df2134c = t1277;

    // 0xd0ff6c72d9b56196: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1278;
    *(uint8_t*)0xb2f4871f4df2134c = t1278;

    // 0xd0ff6c72d9b56198: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1279;
    *(uint8_t*)0xb2f4871f4df2134c = t1279;

    // 0xd0ff6c72d9b5619a: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1280;
    *(uint8_t*)0xb2f4871f4df2134c = t1280;

    // 0xd0ff6c72d9b5619c: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1281;
    *(uint8_t*)0xb2f4871f4df2134c = t1281;

    // 0xd0ff6c72d9b5619e: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1282;
    *(uint8_t*)0xb2f4871f4df2134c = t1282;

    // 0xd0ff6c72d9b561a0: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1283;
    *(uint8_t*)0xb2f4871f4df2134c = t1283;

    // 0xd0ff6c72d9b561a2: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1284;
    *(uint8_t*)0xb2f4871f4df2134c = t1284;

    // 0xd0ff6c72d9b561a4: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1285;
    *(uint8_t*)0xb2f4871f4df2134c = t1285;

    // 0xd0ff6c72d9b561a6: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1286;
    *(uint8_t*)0xb2f4871f4df2134c = t1286;

    // 0xd0ff6c72d9b561a8: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1287;
    *(uint8_t*)0xb2f4871f4df2134c = t1287;

    // 0xd0ff6c72d9b561aa: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1288;
    *(uint8_t*)0xb2f4871f4df2134c = t1288;

    // 0xd0ff6c72d9b561ac: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1289;
    *(uint8_t*)0xb2f4871f4df2134c = t1289;

    // 0xd0ff6c72d9b561ae: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1290;
    *(uint8_t*)0xb2f4871f4df2134c = t1290;

    // 0xd0ff6c72d9b561b0: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1291;
    *(uint8_t*)0xb2f4871f4df2134c = t1291;

    // 0xd0ff6c72d9b561b2: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1292;
    *(uint8_t*)0xb2f4871f4df2134c = t1292;

    // 0xd0ff6c72d9b561b4: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1293;
    *(uint8_t*)0xb2f4871f4df2134c = t1293;

    // 0xd0ff6c72d9b561b6: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1294;
    *(uint8_t*)0xb2f4871f4df2134c = t1294;

    // 0xd0ff6c72d9b561b8: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1295;
    *(uint8_t*)0xb2f4871f4df2134c = t1295;

    // 0xd0ff6c72d9b561ba: add byte ptr [rax], al
    *(uint8_t*)0xb2f4871f4df2134c = t1296;
    *(uint8_t*)0xb2f4871f4df2134c = t1296;
```
