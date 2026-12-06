# Devirtualized pseudocode — chain bdll_18040a860

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040a860` |
| seed | `0x9c95ba44bfbb3584` |
| insns_emulated | `1723` |
| expected_insns | `6578` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x18039f81b)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18039f81b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1539 |
| raw mem_writes | 1646 |
| stmts after lifting | 3183 |
| constant-only writes before fold | 1305 |
| constant-only writes after fold  | 1305 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 756 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0xebc1437375477ce6
   r12 = 0x7fff001fee40
   r13 = 0x7fff001fee40
   rsp = 0x7fff001fee38
   rip = 0x18039f81b
```

## CSE common sub-expressions

```
    t1 = (v3160 + v2818)
    t2 = (v3175 - v3167)
    t3 = (v3177 + v2968)
    t4 = (v3215 + v3177)
    t5 = (v3258 - v3187)
    t6 = (v3187 + v3167)
    t7 = (v3289 + v3308)
    t8 = (v4274 ^ v4270)
    t9 = (v4276 * v4270)
   t10 = (v4287 >> 0x3c)
   t11 = (v4313 >> 0x4)
   t12 = zext<?>(v4324)
   t13 = (v4317 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t14 = (v4327 ^ v4283)
   t15 = (v4357 * v4270)
   t16 = (v4370 ^ v4368)
   t17 = (v4372 * v4368)
   t18 = (v4383 >> 0x3c)
   t19 = (v4392 >> 0x4)
   t20 = zext<?>(v4403)
   t21 = (v4396 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t22 = (v4406 ^ v4379)
   t23 = (v4413 * v4368)
   t24 = (v4428 ^ v4426)
   t25 = (v4430 * v4426)
   t26 = (v4441 >> 0x3c)
   t27 = (v4450 >> 0x4)
   t28 = zext<?>(v4461)
   t29 = (v4454 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t30 = (v4464 ^ v4437)
   t31 = (v4471 * v4426)
   t32 = (v4478 ^ v4364)
   t33 = (v4489 ^ v4482)
   t34 = (v4500 ^ v4498)
   t35 = (v4504 * v4498)
   t36 = (v4515 >> 0x3c)
   t37 = (v4524 >> 0x4)
   t38 = zext<?>(v4535)
   t39 = (v4528 >> (zext<64>(extract<7:0>(v4517)) & 0x3f))
   t40 = (v4538 ^ v4511)
   t41 = (v4545 * v4498)
   t42 = (v4552 ^ v4364)
   t43 = (v4563 ^ v4556)
   t44 = (v4424 ^ v4364)
   t45 = (v4645 + v4625)
   t46 = (v4565 | v4491)
   t47 = concat(0x0, ((v4668 == 1) ? 0x1 : 0x0))
   t48 = (v4674 ^ v4672)
   t49 = (v4676 * v4672)
   t50 = (v4687 >> 0x3c)
   t51 = (v4696 >> 0x4)
   t52 = zext<?>(v4707)
   t53 = (v4700 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
   t54 = concat(0x0, (((v4668 == 1) ? 0x1 : 0x0) & 0x1))
   t55 = (v4710 ^ v4683)
   t56 = (v4724 * v4672)
   t57 = (v4731 ^ v4364)
   t58 = concat(0x0, ((v4750 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4757)
   t60 = zext<?>(v4760)
   t61 = (v4783 ^ v4779)
   t62 = (v4785 * v4779)
   t63 = (v4796 >> 0x3c)
   t64 = (v4822 >> 0x1a)
   t65 = zext<?>(v4833)
   t66 = (v4826 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t67 = (v4836 ^ v4792)
   t68 = (v4852 ^ v4850)
   t69 = (v4854 * v4850)
   t70 = (v4865 >> 0x3c)
   t71 = (v4874 >> 0x1a)
   t72 = zext<?>(v4885)
   t73 = (v4878 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t74 = (v4843 * v4779)
   t75 = (v4888 ^ v4861)
   t76 = (v4899 * v4850)
   t77 = (v4906 ^ v4895)
   t78 = (v4919 ^ v4917)
   t79 = (v4921 * v4917)
   t80 = (v4932 >> 0x3c)
   t81 = (v4941 >> 0x1a)
   t82 = zext<?>(v4956)
   t83 = (v4949 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t84 = (v4966 ^ v4910)
   t85 = (v4959 ^ v4928)
   t86 = (v4975 * v4917)
   t87 = (v4982 ^ v4895)
   t88 = (v4995 ^ v4993)
   t89 = (v4997 * v4993)
   t90 = (v5008 >> 0x3c)
   t91 = (v5017 >> 0x1a)
   t92 = zext<?>(v5028)
   t93 = (v5021 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t94 = (v5038 ^ v4986)
   t95 = (v5040 | v4968)
   t96 = (v5031 ^ v5004)
   t97 = (v5067 * v4993)
   t98 = (v5074 ^ v4895)
   t99 = (v4661 * v4761)
  t100 = (v4621 - v5085)
  t101 = (v5119 + v5100)
  t102 = (v5140 ^ v5078)
  t103 = concat(0x0, ((v5154 == 1) ? 0x1 : 0x0))
  t104 = (v5149 | v5054)
  t105 = concat(0x0, ((v5177 == 0) ? 0x1 : 0x0))
  t106 = zext<?>(v5211)
  t107 = (v5252 * v3067)
  t108 = (v5254 >> 0x29)
  t109 = zext<?>(v5285)
  t110 = (v5315 >>a 0x15)
  t111 = (v5324 >> 0x29)
  t112 = zext<?>(v5344)
  t113 = zext<?>(v5353)
  t114 = zext<?>(v5356)
  t115 = zext<?>(v5364)
  t116 = (v5375 & v5377)
  t117 = (v5317 + v5230)
  t118 = (v5390 & v5377)
  t119 = concat(0x0, (((~(v5401) & ~(v5405)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5418)
  t121 = (v5438 | v5388)
  t122 = (v5447 + v5317)
  t123 = (v5462 - v5440)
  t124 = (v5478 & v5377)
  t125 = concat(0x0, (((~(v5500) & ~(v5504)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5517)
  t127 = (v5386 - v5440)
  t128 = (v5534 & v5377)
  t129 = concat(0x0, (((~(v5545) & ~(v5549)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5555)
  t131 = (v5571 & v5377)
  t132 = zext<?>(v5616)
  t133 = zext<?>(v5626)
  t134 = zext<?>(v5646)
  t135 = zext<?>(v5655)
  t136 = zext<?>(v5658)
  t137 = zext<?>(v5667)
  t138 = (v5440 - v5317)
  t139 = (v5683 - v5447)
  t140 = zext<?>(v5719)
  t141 = zext<?>(v5728)
  t142 = zext<?>(v5737)
  t143 = zext<?>(v5748)
  t144 = zext<?>(v5757)
  t145 = zext<?>(v5767)
  t146 = zext<?>(v5770)
  t147 = (v5816 & v5829)
  t148 = (v5838 + 0x9)
  t149 = (v5840 & v5829)
  t150 = zext<?>(v5872)
  t151 = zext<?>(v5889)
  t152 = (v5918 >> 0x3f)
  t153 = zext<?>(v5950)
  t154 = zext<?>(v5958)
  t155 = concat(0x0, extract<7:0>(v5958))
  t156 = zext<?>(v5984)
  t157 = zext<?>(v5993)
  t158 = zext<?>(v6002)
  t159 = zext<?>(v6011)
  t160 = (v6028 << 0x29)
  t161 = (v6047 + v5579)
  t162 = (v6064 ^ v6062)
  t163 = (v6068 * v6062)
  t164 = (v6079 >> 0x3c)
  t165 = concat(extract<63:8>(v5768), 0x9a)
  t166 = zext<?>(v6092)
  t167 = (v6088 >> 0x1a)
  t168 = zext<?>(v6102)
  t169 = (v6095 >> (zext<64>(extract<7:0>(v6081)) & 0x3f))
  t170 = (v6105 ^ v6075)
  t171 = (v6112 * v6062)
  t172 = (v6125 ^ v6123)
  t173 = (v6129 * v6123)
  t174 = (v6140 >> 0x3c)
  t175 = zext<?>(v6151)
  t176 = (v6149 >> 0x1a)
  t177 = zext<?>(v6161)
  t178 = (v6154 >> (zext<64>(extract<7:0>(v6142)) & 0x3f))
  t179 = (v6164 ^ v6136)
  t180 = (v6171 * v6123)
  t181 = (v6178 ^ v6119)
  t182 = (v6189 ^ v6182)
  t183 = (v6200 ^ v6198)
  t184 = (v6213 * v6198)
  t185 = (v6224 >> 0x3c)
  t186 = zext<?>(v6235)
  t187 = (v6233 >> 0x1a)
  t188 = zext<?>(v6245)
  t189 = (v6238 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
  t190 = (v6248 ^ v6220)
  t191 = (v6255 * v6198)
  t192 = (v6262 ^ v6119)
  t193 = (v6273 ^ v6266)
  t194 = (v6284 ^ v6282)
  t195 = (v6286 * v6282)
  t196 = (v6297 >> 0x3c)
  t197 = zext<?>(v6308)
  t198 = (v6306 >> 0x1a)
  t199 = zext<?>(v6318)
  t200 = (v6311 >> (zext<64>(extract<7:0>(v6299)) & 0x3f))
  t201 = (v6275 | v6191)
  t202 = (v6321 ^ v6293)
  t203 = (v6335 * v6282)
  t204 = (v6342 ^ v6119)
  t205 = (v6353 ^ v6346)
  t206 = (v6355 | v6328)
  t207 = concat(0x0, ~(extract<7:0>(v5958)))
  t208 = concat(extract<63:8>(v6328), ((v6367 == 0) ? 0x1 : 0x0))
  t209 = concat(extract<63:8>(v6328), (((v6367 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v5958))))
  t210 = concat(extract<63:8>(v5863), 0x6)
  t211 = zext<?>(v6382)
  t212 = concat(extract<63:8>(v6383), (0x6 ^ (((v6367 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v5958)))))
  t213 = concat(extract<63:8>(v6383), 0x0)
  t214 = concat(extract<63:8>(v6383), (((v6367 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v5958))))
  t215 = zext<?>(v6407)
  t216 = zext<?>(v6412)
  t217 = zext<?>(v6420)
  t218 = (v6436 & v6438)
  t219 = (v6451 + 0x8)
  t220 = zext<?>(v6463)
  t221 = (v6453 * v6464)
  t222 = (v6497 + v6434)
  t223 = (v6507 + v6482)
  t224 = (v6515 & v6438)
  t225 = zext<?>(v6538)
  t226 = zext<?>(v6560)
  t227 = concat(extract<63:8>(v6561), 0x6)
  t228 = concat(extract<63:8>(v6408), (v6406 & 0x6))
  t229 = (v6539 << 0x29)
  t230 = (v6586 | v6523)
  t231 = zext<?>(v6600)
  t232 = zext<?>(v6608)
  t233 = (v6616 >> 0x3f)
  t234 = zext<?>(v6636)
  t235 = concat(extract<63:8>(v6637), (extract<7:0>(v6618) ^ (v6406 & 0x6)))
  t236 = zext<?>(v6657)
  t237 = concat(extract<63:8>(v6658), ((v6406 & 0x6) ^ extract<7:0>(v6608)))
  t238 = concat(extract<63:8>(v6658), (((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))))
  t239 = (v6676 ^ v6674)
  t240 = (v6678 * v6674)
  t241 = (v6689 >> 0x3c)
  t242 = zext<?>(v6700)
  t243 = (v6698 >> 0x1a)
  t244 = zext<?>(v6710)
  t245 = (v6703 >> (zext<64>(extract<7:0>(v6691)) & 0x3f))
  t246 = concat(extract<63:8>(v6658), ((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608)))
  t247 = (v6729 ^ v6727)
  t248 = (v6731 * v6727)
  t249 = (v6742 >> 0x3c)
  t250 = zext<?>(v6753)
  t251 = (v6751 >> 0x1a)
  t252 = zext<?>(v6763)
  t253 = (v6756 >> (zext<64>(extract<7:0>(v6744)) & 0x3f))
  t254 = (v6713 ^ v6685)
  t255 = (v6773 * v6674)
  t256 = (v6766 ^ v6738)
  t257 = (v6784 * v6727)
  t258 = (v6791 ^ v6780)
  t259 = (v6804 ^ v6802)
  t260 = (v6806 * v6802)
  t261 = (v6817 >> 0x3c)
  t262 = zext<?>(v6828)
  t263 = (v6826 >> 0x1a)
  t264 = zext<?>(v6838)
  t265 = (v6831 >> (zext<64>(extract<7:0>(v6819)) & 0x3f))
  t266 = (v6848 ^ v6795)
  t267 = (v6841 ^ v6813)
  t268 = (v6857 * v6802)
  t269 = (v6864 ^ v6780)
  t270 = (v6593 ^ v6875)
  t271 = (v6877 * v6875)
  t272 = (v6888 >> 0x3c)
  t273 = zext<?>(v6899)
  t274 = (v6897 >> 0x1a)
  t275 = zext<?>(v6909)
  t276 = (v6902 >> (zext<64>(extract<7:0>(v6890)) & 0x3f))
  t277 = (v6919 ^ v6868)
  t278 = (v6921 | v6850)
  t279 = (v6912 ^ v6884)
  t280 = (v6935 * v6875)
  t281 = (v6942 ^ v6780)
  t282 = (v6953 ^ v6946)
  t283 = (v6955 | v6928)
  t284 = concat(extract<63:8>(v6884), ((v6967 == 0) ? 0x1 : 0x0))
  t285 = concat(extract<63:8>(v6658), ~(((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608))))
  t286 = concat(extract<63:8>(v6884), (((v6967 == 0) ? 0x1 : 0x0) & ~(((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608)))))
  t287 = concat(extract<63:8>(v6408), ((v6406 & 0x6) ^ (((v6967 == 0) ? 0x1 : 0x0) & ~(((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608))))))
  t288 = concat(extract<63:8>(v6408), (((v6406 & 0x6) ^ (((v6967 == 0) ? 0x1 : 0x0) & ~(((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608))))) & (extract<7:0>(v6618) ^ (v6406 & 0x6))))
  t289 = concat(extract<63:8>(v6408), ((((v6406 & 0x6) ^ (((v6967 == 0) ? 0x1 : 0x0) & ~(((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608))))) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ (((v6967 == 0) ? 0x1 : 0x0) & ~(((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608))))))
  t290 = zext<?>(v7321)
  t291 = zext<?>(v7326)
  t292 = (v7345 | v5212)
  t293 = (v7354 * v7347)
  t294 = (v7400 - v7356)
  t295 = (v7410 + v7402)
  t296 = (v7420 - v7422)
  t297 = (v7511 + v7503)
  t298 = (v7523 + v5085)
  t299 = (v7531 + v7356)
  t300 = (v7539 + v7422)
  t301 = (v7557 + v7555)
  t302 = concat(0x0, ((v7685 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v7689)
  t304 = zext<?>(v7692)
  t305 = concat(extract<63:8>(v7322), ~(v7320))
  t306 = concat(0x0, ~(v7320))
  t307 = zext<?>(v7719)
  t308 = zext<?>(v7722)
  t309 = -(v7764)
  t310 = (v7776 | v7778)
  t311 = (v7766 * v7780)
  t312 = (v7754 ^ v7802)
  t313 = (v7804 - v7764)
  t314 = (v7811 - v7798)
  t315 = (v7819 * v7360)
  t316 = (v7827 + v7798)
  t317 = (v7764 + v7831)
  t318 = -(v7831)
  t319 = (v7855 + v7839)
  t320 = (v7889 ^ v7802)
  t321 = (v7908 ^ v7802)
  t322 = (v7930 * v7923)
  t323 = (v7923 - v7916)
  t324 = (v7944 + v7916)
  t325 = (v7965 - v7948)
  t326 = (v8053 | v7654)
  t327 = (v8055 * v2818)
  t328 = (v7932 - v7948)
  t329 = (v8098 * v7774)
  t330 = -(v7948)
  t331 = (v8110 - v8106)
  t332 = (v8118 * v7347)
  t333 = (v7948 + v8106)
  t334 = (v8130 + v8126)
  t335 = (v7975 - v8106)
  t336 = (v8140 - v8126)
  t337 = (v8132 + v8156)
  t338 = (v8248 - v7948)
  t339 = (v8271 - v8106)
  t340 = (v8294 - v8126)
  t341 = (v8302 - v8156)
  t342 = (v8654 - v8646)
  t343 = (v8656 * v7780)
  t344 = (v8704 + v8702)
  t345 = (v8706 | v8683)
  t346 = zext<?>(v8720)
  t347 = zext<?>(v8728)
  t348 = zext<?>(v8742)
  t349 = concat(extract<63:8>(v8743), (extract<7:0>(v8742) + 0x62))
  t350 = concat(extract<63:8>(v8743), ((extract<7:0>(v8742) + 0x62) ^ 0x95))
  t351 = concat(extract<63:16>(v8743), (zext<16>(((extract<7:0>(v8742) + 0x62) ^ 0x95)) * 0x49))
  t352 = (v8668 + v8646)
  t353 = (v8831 * v8702)
  t354 = (v8854 - v8850)
  t355 = (v8894 + v5254)
  t356 = concat(0x0, (0x95 & extract<7:0>((zext<16>(((extract<7:0>(v8742) + 0x62) ^ 0x95)) * 0x49))))
  t357 = (v8810 << (zext<64>((0x95 & extract<7:0>((zext<16>(((extract<7:0>(v8742) + 0x62) ^ 0x95)) * 0x49)))) & 0x3f))
  t358 = (v8962 >> 0xe)
  t359 = (v8902 >> 0x3f)
  t360 = (v8980 ^ v8978)
  t361 = (v8984 * v8978)
  t362 = (v8995 >> 0x3c)
  t363 = (v9004 >> 0x1a)
  t364 = zext<?>(v9017)
  t365 = (v9010 >> (zext<64>(extract<7:0>(v8997)) & 0x3f))
  t366 = concat(extract<63:8>(v9027), (extract<7:0>(v9027) & extract<7:0>(v8971)))
  t367 = concat(extract<63:8>(v9027), ((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971)))
  t368 = (v9020 ^ v8991)
  t369 = (v9043 * v8978)
  t370 = (v9056 ^ v9054)
  t371 = (v9058 * v9054)
  t372 = (v9069 >> 0x3c)
  t373 = (v9078 >> 0x1a)
  t374 = zext<?>(v9089)
  t375 = (v9082 >> (zext<64>(extract<7:0>(v9071)) & 0x3f))
  t376 = (v9092 ^ v9065)
  t377 = (v9099 * v9054)
  t378 = (v9050 ^ v9106)
  t379 = (v9117 ^ v9110)
  t380 = (v9130 ^ v9126)
  t381 = (v9132 * v9126)
  t382 = (v9143 >> 0x3c)
  t383 = (v9152 >> 0x1a)
  t384 = zext<?>(v9163)
  t385 = (v9156 >> (zext<64>(extract<7:0>(v9145)) & 0x3f))
  t386 = (v9166 ^ v9139)
  t387 = (v9173 * v9126)
  t388 = (v9180 ^ v9106)
  t389 = (v9191 ^ v9184)
  t390 = (v9193 | v9119)
  t391 = (v9209 ^ v9207)
  t392 = (v9211 * v9207)
  t393 = (v9222 >> 0x3c)
  t394 = (v9231 >> 0x1a)
  t395 = zext<?>(v9242)
  t396 = (v9235 >> (zext<64>(extract<7:0>(v9224)) & 0x3f))
  t397 = (v9245 ^ v9218)
  t398 = (v9252 * v9207)
  t399 = (v9259 ^ v9106)
  t400 = (v9270 ^ v9263)
  t401 = (v8964 - v8812)
  t402 = (v9290 * v5212)
  t403 = -(v8812)
  t404 = (v9313 - v9298)
  t405 = (v9340 & v9342)
  t406 = (v9272 | v9200)
  t407 = concat(extract<63:8>(v9027), ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))
  t408 = concat(extract<63:8>(v9224), ((v9375 == 0) ? 0x1 : 0x0))
  t409 = concat(extract<63:8>(v9224), (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971)))))
  t410 = concat(extract<63:8>(v9128), 0x6)
  t411 = concat(extract<63:8>(v9128), (0x6 ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))))
  t412 = concat(extract<63:8>(v9128), ((0x6 ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))) & v6633))
  t413 = (v9404 + v8850)
  t414 = (v9406 - v9351)
  t415 = (v9404 - v9351)
  t416 = (v9424 >> 0x29)
  t417 = zext<?>(v9455)
  t418 = zext<?>(v9464)
  t419 = zext<?>(v9473)
  t420 = zext<?>(v9482)
  t421 = zext<?>(v9491)
  t422 = zext<?>(v9500)
  t423 = concat(extract<63:8>(v9128), (((0x6 ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))) & v6633) ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))))
  t424 = concat(extract<63:8>(v9128), ((((0x6 ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))) & v6633) ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))) ^ 0x1))
  t425 = (v9416 & v9342)
  t426 = (v9408 & v9342)
  t427 = zext<?>(v9553)
  t428 = zext<?>(v9570)
  t429 = zext<?>(v9579)
  t430 = (v9580 << 0x29)
  t431 = (v9590 | v9538)
  t432 = zext<?>(v9604)
  t433 = zext<?>(v9612)
  t434 = (v8850 >> 0x3f)
  t435 = concat(extract<63:8>(v6408), ((v6406 & 0x6) ^ extract<7:0>(v9620)))
  t436 = zext<?>(v9647)
  t437 = concat(extract<63:8>(v9648), (extract<7:0>(v9620) ^ extract<7:0>(v9612)))
  t438 = concat(extract<63:8>(v9648), ((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))))
  t439 = (v9666 ^ v9664)
  t440 = (v9668 * v9664)
  t441 = (v9679 >> 0x3c)
  t442 = concat(extract<63:8>(v9321), 0x9a)
  t443 = zext<?>(v9692)
  t444 = (v9688 >> 0x1a)
  t445 = zext<?>(v9702)
  t446 = (v9695 >> (zext<64>(extract<7:0>(v9681)) & 0x3f))
  t447 = concat(extract<63:8>(v9648), (((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612)))
  t448 = (v9721 ^ v9719)
  t449 = (v9723 * v9719)
  t450 = (v9734 >> 0x3c)
  t451 = zext<?>(v9745)
  t452 = (v9743 >> 0x1a)
  t453 = zext<?>(v9755)
  t454 = (v9748 >> (zext<64>(extract<7:0>(v9736)) & 0x3f))
  t455 = (v9705 ^ v9675)
  t456 = (v9765 * v9664)
  t457 = (v9758 ^ v9730)
  t458 = (v9776 * v9719)
  t459 = (v9772 ^ v9783)
  t460 = (v9796 ^ v9794)
  t461 = (v9798 * v9794)
  t462 = (v9809 >> 0x3c)
  t463 = zext<?>(v9820)
  t464 = (v9818 >> 0x1a)
  t465 = zext<?>(v9830)
  t466 = (v9823 >> (zext<64>(extract<7:0>(v9811)) & 0x3f))
  t467 = (v9840 ^ v9787)
  t468 = (v9833 ^ v9805)
  t469 = (v9849 * v9794)
  t470 = (v9856 ^ v9783)
  t471 = (v9597 ^ v9867)
  t472 = (v9869 * v9867)
  t473 = (v9880 >> 0x3c)
  t474 = zext<?>(v9891)
  t475 = (v9889 >> 0x1a)
  t476 = zext<?>(v9901)
  t477 = (v9894 >> (zext<64>(extract<7:0>(v9882)) & 0x3f))
  t478 = (v9911 ^ v9860)
  t479 = (v9913 | v9842)
  t480 = (v9904 ^ v9876)
  t481 = (v9927 * v9867)
  t482 = (v9934 ^ v9783)
  t483 = (v9945 ^ v9938)
  t484 = (v9947 | v9920)
  t485 = concat(extract<63:8>(v9648), ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))
  t486 = concat(extract<63:8>(v9976), ((v9959 == 0) ? 0x1 : 0x0))
  t487 = concat(extract<63:8>(v9976), (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612)))))
  t488 = concat(extract<63:8>(v9620), (extract<7:0>(v9620) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))))
  t489 = concat(extract<63:8>(v9620), ((extract<7:0>(v9620) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))) & v9644))
  t490 = concat(extract<63:8>(v9620), (((extract<7:0>(v9620) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))) & v9644) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))))
  t491 = concat(extract<63:8>(v9620), ((((extract<7:0>(v9620) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))) & v9644) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))) ^ 0x1))
  t492 = concat(extract<63:8>(v9620), (((((extract<7:0>(v9620) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))) & v9644) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))) ^ 0x1) | ((((0x6 ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))) & v6633) ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))) ^ 0x1)))
  t493 = zext<?>(v10036)
  t494 = zext<?>(v10041)
  t495 = (v10042 * (v8864 + v9351))
  t496 = (v10049 + v8850)
  t497 = (v10053 + v10061)
  t498 = zext<?>(v10067)
  t499 = (v10053 - v10068)
  t500 = zext<?>(v10089)
  t501 = zext<?>(v10098)
  t502 = zext<?>(v10107)
  t503 = zext<?>(v10115)
  t504 = (v10075 & v10061)
  t505 = (v10065 & v10061)
  t506 = concat(0x0, ((v10147 == 0) ? 0x1 : 0x0))
  t507 = zext<?>(v10159)
  t508 = zext<?>(v10181)
  t509 = (v10077 & v10061)
  t510 = zext<?>(v10207)
  t511 = zext<?>(v10216)
  t512 = (v10217 << 0x29)
  t513 = (v10225 | v10190)
  t514 = (v10241 ^ 0xffffffffffffffc0)
  t515 = (v10244 + 0x40)
  t516 = concat(extract<63:8>(v10232), 0x6)
  t517 = concat(extract<63:8>(v10232), 0x0)
  t518 = zext<?>(v10268)
  t519 = concat(extract<63:8>(v10232), extract<7:0>((v10251 + v10251)))
  t520 = zext<?>(v10278)
  t521 = concat(extract<63:8>(v10279), (extract<7:0>((0x1f + v10251)) - extract<7:0>((v10251 + v10251))))
  t522 = concat(extract<63:8>(v10232), (extract<7:0>((v10251 + v10251)) - extract<7:0>(v10251)))
  t523 = zext<?>(v10299)
  t524 = zext<?>(v10302)
  t525 = concat(extract<63:8>(v10300), (extract<7:0>(v10251) & 0x1f))
  t526 = concat(extract<63:8>(v10232), ((extract<7:0>((v10251 + v10251)) - extract<7:0>(v10251)) + 0x1))
  t527 = concat(extract<63:8>(v10232), (((extract<7:0>((v10251 + v10251)) - extract<7:0>(v10251)) + 0x1) & 0x1f))
  t528 = concat(extract<63:8>(v10303), (extract<7:0>(v10251) >> 0x4))
  t529 = concat(extract<63:8>(v10303), ((extract<7:0>(v10251) >> 0x4) & 0x3))
  t530 = zext<?>(v10340)
  t531 = concat(extract<63:8>(v10281), (extract<7:0>((0x1f + v10251)) & 0x1f))
  t532 = concat(extract<63:8>(v10279), ((extract<7:0>((0x1f + v10251)) - extract<7:0>((v10251 + v10251))) & 0x1f))
  t533 = concat(extract<63:8>(v10303), (((extract<7:0>(v10251) >> 0x4) & 0x3) + zext<?>(v10364)))
  t534 = concat(extract<63:8>(v10303), (((((extract<7:0>(v10251) >> 0x4) & 0x3) + zext<?>(v10364)) + 0xff) + zext<?>(v10380)))
  t535 = concat(extract<63:8>(v10303), ((((((extract<7:0>(v10251) >> 0x4) & 0x3) + zext<?>(v10364)) + 0xff) + zext<?>(v10380)) - (extract<7:0>(v10340) + zext<?>(v10396))))
  t536 = zext<?>(v10410)
  t537 = concat(extract<63:8>(v10411), (extract<7:0>((0xffffffffffffffff + v10402)) | 0x1))
  t538 = concat(extract<63:8>(v10303), (((((((extract<7:0>(v10251) >> 0x4) & 0x3) + zext<?>(v10364)) + 0xff) + zext<?>(v10380)) - (extract<7:0>(v10340) + zext<?>(v10396))) - (extract<7:0>((0xffffffffffffffff + v10402)) | 0x1)))
  t539 = concat(extract<63:8>(v10303), ((((((((extract<7:0>(v10251) >> 0x4) & 0x3) + zext<?>(v10364)) + 0xff) + zext<?>(v10380)) - (extract<7:0>(v10340) + zext<?>(v10396))) - (extract<7:0>((0xffffffffffffffff + v10402)) | 0x1)) << 0x5))
  t540 = concat(extract<63:8>(v10303), (((((((((extract<7:0>(v10251) >> 0x4) & 0x3) + zext<?>(v10364)) + 0xff) + zext<?>(v10380)) - (extract<7:0>(v10340) + zext<?>(v10396))) - (extract<7:0>((0xffffffffffffffff + v10402)) | 0x1)) << 0x5) | (((extract<7:0>((v10251 + v10251)) - extract<7:0>(v10251)) + 0x1) & 0x1f)))
  t541 = (v10442 << (zext<64>((((((((((extract<7:0>(v10251) >> 0x4) & 0x3) + zext<?>(v10364)) + 0xff) + zext<?>(v10380)) - (extract<7:0>(v10340) + zext<?>(v10396))) - (extract<7:0>((0xffffffffffffffff + v10402)) | 0x1)) << 0x5) | (((extract<7:0>((v10251 + v10251)) - extract<7:0>(v10251)) + 0x1) & 0x1f))) & 0x3f))
  t542 = (v10451 >> 0x28)
  t543 = zext<?>(v10460)
  t544 = zext<?>(v10463)
  t545 = (v10471 & v10444)
  t546 = (v10473 >> 0x27)
  t547 = zext<?>(v10498)
  t548 = (v10501 & v10444)
  t549 = zext<?>(v10510)
  t550 = (v10444 >> 0x27)
  t551 = zext<?>(v10520)
  t552 = zext<?>(v10528)
  t553 = zext<?>(v10536)
  t554 = zext<?>(v10544)
  t555 = (v10545 + (v10503 * 0x2))
  t556 = zext<?>(v10557)
  t557 = (v10558 << 0x28)
  t558 = (v10579 | v10547)
  t559 = concat(extract<63:8>(v10545), 0x8e)
  t560 = (v10593 >> 0xe)
  t561 = (v10597 + v10604)
  t562 = (v10604 + v3028)
  t563 = (v10622 + v8812)
  t564 = (v10606 * v10632)
  t565 = (v10614 - v10634)
  t566 = (v10624 + v10634)
  t567 = (v10646 + v10656)
  t568 = (v10690 - v10683)
  t569 = (v10700 + v10692)
  t570 = (v10702 * v8055)
  t571 = (v10716 + v10710)
  t572 = (v10743 & v8923)
  t573 = (v10760 | v10758)
  t574 = (v10586 + v10758)
  t575 = (v10771 - v10762)
  t576 = (v10751 - v10789)
  t577 = (v10791 * v10799)
  t578 = (v10789 + v10801)
  t579 = (v10769 & v10813)
  t580 = (v10779 & v10813)
  t581 = concat(0x0, (((~(v10838) & ~(v10842)) == 1) ? 0x1 : 0x0))
  t582 = (v10781 & v10813)
  t583 = zext<?>(v10861)
  t584 = (v10862 << 0x29)
  t585 = (v10846 - v10805)
  t586 = (v10888 + v10881)
  t587 = (v10896 * v10632)
  t588 = (v10805 + v10904)
  t589 = (v10904 + v10801)
  t590 = -(v10916)
  t591 = concat(extract<63:8>(v10801), (0x95 & extract<7:0>((zext<16>(((extract<7:0>(v8742) + 0x62) ^ 0x95)) * 0x49))))
  t592 = (v10934 << (zext<64>((0x95 & extract<7:0>((zext<16>(((extract<7:0>(v8742) + 0x62) ^ 0x95)) * 0x49)))) & 0x3f))
  t593 = (v10943 + v10908)
  t594 = (v10936 - v10955)
  t595 = (v10957 * v10799)
  t596 = (v10955 + v10965)
  t597 = zext<?>(v10987)
  t598 = (v10988 << 0x28)
  t599 = (v11014 - v10969)
  t600 = (v11016 + v11007)
  t601 = (v11024 * v10632)
  t602 = (v10969 + v11032)
  t603 = (v11032 + v10965)
  t604 = -(v11044)
  t605 = (v11060 + v11036)
  t606 = (v11085 - v11083)
  t607 = (v11087 * v6464)
  t608 = (v11095 + v11101)
  t609 = (v11109 * v11117)
  t610 = -(v11119)
  t611 = (v11149 + v11133)
  t612 = (v11295 - v11305)
  t613 = (v11315 + v11307)
  t614 = (v11305 + v2805)
  t615 = (v11353 * v4761)
  t616 = (v11347 - v11361)
  t617 = (v11373 + v11365)
  t618 = (v11375 * v11117)
  t619 = (v11365 - v11383)
  t620 = (v11395 + v11387)
  t621 = (v11317 - v11413)
  t622 = (v11333 + v11413)
  t623 = (v11433 + v11425)
  t624 = (v11417 + 0x5c1e6)
  t625 = (v11405 - v11409)
  t626 = (v11484 + v11476)
  t627 = (v11498 + v11361)
  t628 = (v11500 + v11383)
  t629 = (v11508 + v11409)
  t630 = (v11524 + v7618)
  t631 = (v11540 + v11532)
  t632 = extract<63:56>(v2059)
  t633 = extract<55:48>(v2059)
  t634 = extract<47:40>(v2059)
  t635 = extract<39:32>(v2059)
  t636 = extract<31:24>(v2059)
  t637 = extract<23:16>(v2059)
  t638 = extract<15:8>(v2059)
  t639 = extract<63:56>(v2050)
  t640 = extract<55:48>(v2050)
  t641 = extract<47:40>(v2050)
  t642 = extract<39:32>(v2050)
  t643 = extract<31:24>(v2050)
  t644 = extract<23:16>(v2050)
  t645 = extract<15:8>(v2050)
  t646 = extract<63:56>(v2056)
  t647 = extract<55:48>(v2056)
  t648 = extract<47:40>(v2056)
  t649 = extract<39:32>(v2056)
  t650 = extract<31:24>(v2056)
  t651 = extract<23:16>(v2056)
  t652 = extract<15:8>(v2056)
  t653 = extract<63:56>(v2048)
  t654 = extract<55:48>(v2048)
  t655 = extract<47:40>(v2048)
  t656 = extract<39:32>(v2048)
  t657 = extract<31:24>(v2048)
  t658 = extract<23:16>(v2048)
  t659 = extract<15:8>(v2048)
  t660 = extract<63:56>(v2049)
  t661 = extract<55:48>(v2049)
  t662 = extract<47:40>(v2049)
  t663 = extract<39:32>(v2049)
  t664 = extract<31:24>(v2049)
  t665 = extract<23:16>(v2049)
  t666 = extract<15:8>(v2049)
  t667 = extract<63:56>(v2055)
  t668 = extract<55:48>(v2055)
  t669 = extract<47:40>(v2055)
  t670 = extract<39:32>(v2055)
  t671 = extract<31:24>(v2055)
  t672 = extract<23:16>(v2055)
  t673 = extract<15:8>(v2055)
  t674 = extract<63:56>(v2054)
  t675 = extract<55:48>(v2054)
  t676 = extract<47:40>(v2054)
  t677 = extract<39:32>(v2054)
  t678 = extract<31:24>(v2054)
  t679 = extract<23:16>(v2054)
  t680 = extract<15:8>(v2054)
  t681 = extract<63:56>(v2051)
  t682 = extract<55:48>(v2051)
  t683 = extract<47:40>(v2051)
  t684 = extract<39:32>(v2051)
  t685 = extract<31:24>(v2051)
  t686 = extract<23:16>(v2051)
  t687 = extract<15:8>(v2051)
  t688 = extract<63:56>(v2247)
  t689 = extract<55:48>(v2247)
  t690 = extract<47:40>(v2247)
  t691 = extract<39:32>(v2247)
  t692 = extract<31:24>(v2247)
  t693 = extract<23:16>(v2247)
  t694 = extract<15:8>(v2247)
  t695 = extract<63:56>(v2058)
  t696 = extract<55:48>(v2058)
  t697 = extract<47:40>(v2058)
  t698 = extract<39:32>(v2058)
  t699 = extract<31:24>(v2058)
  t700 = extract<23:16>(v2058)
  t701 = extract<15:8>(v2058)
  t702 = extract<63:56>(v2053)
  t703 = extract<55:48>(v2053)
  t704 = extract<47:40>(v2053)
  t705 = extract<39:32>(v2053)
  t706 = extract<31:24>(v2053)
  t707 = extract<23:16>(v2053)
  t708 = extract<15:8>(v2053)
  t709 = extract<63:56>(v2057)
  t710 = extract<55:48>(v2057)
  t711 = extract<47:40>(v2057)
  t712 = extract<39:32>(v2057)
  t713 = extract<31:24>(v2057)
  t714 = extract<23:16>(v2057)
  t715 = extract<15:8>(v2057)
  t716 = extract<63:56>(v2818)
  t717 = extract<55:48>(v2818)
  t718 = extract<47:40>(v2818)
  t719 = extract<39:32>(v2818)
  t720 = extract<31:24>(v2818)
  t721 = extract<23:16>(v2818)
  t722 = extract<15:8>(v2818)
  t723 = extract<63:56>(v2831)
  t724 = extract<55:48>(v2831)
  t725 = extract<47:40>(v2831)
  t726 = extract<39:32>(v2831)
  t727 = extract<31:24>(v2831)
  t728 = extract<23:16>(v2831)
  t729 = extract<15:8>(v2831)
  t730 = extract<63:56>(v3015)
  t731 = extract<55:48>(v3015)
  t732 = extract<47:40>(v3015)
  t733 = extract<39:32>(v3015)
  t734 = extract<31:24>(v3015)
  t735 = extract<23:16>(v3015)
  t736 = extract<15:8>(v3015)
  t737 = extract<63:56>(v3028)
  t738 = extract<55:48>(v3028)
  t739 = extract<47:40>(v3028)
  t740 = extract<39:32>(v3028)
  t741 = extract<31:24>(v3028)
  t742 = extract<23:16>(v3028)
  t743 = extract<15:8>(v3028)
  t744 = extract<63:56>(v3041)
  t745 = extract<55:48>(v3041)
  t746 = extract<47:40>(v3041)
  t747 = extract<39:32>(v3041)
  t748 = extract<31:24>(v3041)
  t749 = extract<23:16>(v3041)
  t750 = extract<15:8>(v3041)
  t751 = extract<63:56>(v3054)
  t752 = extract<55:48>(v3054)
  t753 = extract<47:40>(v3054)
  t754 = extract<39:32>(v3054)
  t755 = extract<31:24>(v3054)
  t756 = extract<23:16>(v3054)
  t757 = extract<15:8>(v3054)
  t758 = extract<63:56>(v3067)
  t759 = extract<55:48>(v3067)
  t760 = extract<47:40>(v3067)
  t761 = extract<39:32>(v3067)
  t762 = extract<31:24>(v3067)
  t763 = extract<23:16>(v3067)
  t764 = extract<15:8>(v3067)
  t765 = extract<63:56>(v3080)
  t766 = extract<55:48>(v3080)
  t767 = extract<47:40>(v3080)
  t768 = extract<39:32>(v3080)
  t769 = extract<31:24>(v3080)
  t770 = extract<23:16>(v3080)
  t771 = extract<15:8>(v3080)
  t772 = extract<31:0>(v4289)
  t773 = extract<31:0>(v4385)
  t774 = extract<31:0>(v4443)
  t775 = extract<31:0>(v4517)
  t776 = extract<63:56>(v4625)
  t777 = extract<55:48>(v4625)
  t778 = extract<47:40>(v4625)
  t779 = extract<39:32>(v4625)
  t780 = extract<31:24>(v4625)
  t781 = extract<23:16>(v4625)
  t782 = extract<15:8>(v4625)
  t783 = extract<31:0>(v4689)
  t784 = (v4735 - v4742)
  t785 = (((v4668 == 1) ? 0x1 : 0x0) & 0x1)
  t786 = zext<?>(v4756)
  t787 = (extract<31:0>(v4754) & v4757)
  t788 = extract<63:56>(v4761)
  t789 = extract<55:48>(v4761)
  t790 = extract<47:40>(v4761)
  t791 = extract<39:32>(v4761)
  t792 = extract<31:24>(v4760)
  t793 = extract<23:16>(v4760)
  t794 = extract<15:8>(v4760)
  t795 = extract<31:0>(v4798)
  t796 = extract<31:0>(v4867)
  t797 = extract<31:0>(v4934)
  t798 = extract<31:0>(v5010)
  t799 = extract<63:56>(v5047)
  t800 = extract<55:48>(v5047)
  t801 = extract<47:40>(v5047)
  t802 = extract<39:32>(v5047)
  t803 = extract<31:24>(v5047)
  t804 = extract<23:16>(v5047)
  t805 = extract<15:8>(v5047)
  t806 = extract<63:56>(v5085)
  t807 = extract<55:48>(v5085)
  t808 = extract<47:40>(v5085)
  t809 = extract<39:32>(v5085)
  t810 = extract<31:24>(v5085)
  t811 = extract<23:16>(v5085)
  t812 = extract<15:8>(v5085)
  t813 = extract<63:56>(v5100)
  t814 = extract<55:48>(v5100)
  t815 = extract<47:40>(v5100)
  t816 = extract<39:32>(v5100)
  t817 = extract<31:24>(v5100)
  t818 = extract<23:16>(v5100)
  t819 = extract<15:8>(v5100)
  t820 = extract<63:56>(v5121)
  t821 = extract<55:48>(v5121)
  t822 = extract<47:40>(v5121)
  t823 = extract<39:32>(v5121)
  t824 = extract<31:24>(v5121)
  t825 = extract<23:16>(v5121)
  t826 = extract<15:8>(v5121)
  t827 = extract<31:0>(v5156)
  t828 = (extract<31:0>(v5179) & 0x1)
  t829 = extract<63:56>(v5212)
  t830 = extract<55:48>(v5212)
  t831 = extract<47:40>(v5212)
  t832 = extract<39:32>(v5212)
  t833 = extract<31:24>(v5211)
  t834 = extract<23:16>(v5211)
  t835 = extract<15:8>(v5211)
  t836 = extract<63:56>(v5254)
  t837 = extract<55:48>(v5254)
  t838 = extract<47:40>(v5254)
  t839 = extract<39:32>(v5254)
  t840 = extract<31:24>(v5254)
  t841 = extract<23:16>(v5254)
  t842 = extract<15:8>(v5254)
  t843 = (extract<31:0>(v5269) + 0x35d4e5)
  t844 = extract<63:56>(v5326)
  t845 = extract<55:48>(v5326)
  t846 = extract<47:40>(v5326)
  t847 = extract<39:32>(v5326)
  t848 = extract<31:24>(v5326)
  t849 = extract<23:16>(v5326)
  t850 = extract<15:8>(v5326)
  t851 = (v5285 + extract<31:0>(v5326))
  t852 = extract<31:0>(v5326)
  t853 = (v5353 | 0x35d4e5)
  t854 = (v5344 - v5356)
  t855 = (v5379 - v5392)
  t856 = (((~(v5401) & ~(v5405)) == 1) ? 0x1 : 0x0)
  t857 = extract<31:0>(v5409)
  t858 = (v5364 + extract<31:0>(v5409))
  t859 = extract<63:56>(v5470)
  t860 = extract<55:48>(v5470)
  t861 = extract<47:40>(v5470)
  t862 = extract<39:32>(v5470)
  t863 = extract<31:24>(v5470)
  t864 = extract<23:16>(v5470)
  t865 = extract<15:8>(v5470)
  t866 = -(v5491)
  t867 = (((~(v5500) & ~(v5504)) == 1) ? 0x1 : 0x0)
  t868 = extract<31:0>(v5508)
  t869 = (v5418 + extract<31:0>(v5508))
  t870 = (v5536 - v5392)
  t871 = (v5517 - extract<31:0>(v5553))
  t872 = extract<63:56>(v5579)
  t873 = extract<55:48>(v5579)
  t874 = extract<47:40>(v5579)
  t875 = extract<39:32>(v5579)
  t876 = extract<31:24>(v5579)
  t877 = extract<23:16>(v5579)
  t878 = extract<15:8>(v5579)
  t879 = extract<31:0>(v5614)
  t880 = extract<31:24>(v5356)
  t881 = extract<23:16>(v5356)
  t882 = extract<15:8>(v5356)
  t883 = extract<7:0>(v5356)
  t884 = (v5616 - v5356)
  t885 = extract<63:56>(v5627)
  t886 = extract<55:48>(v5627)
  t887 = extract<47:40>(v5627)
  t888 = extract<39:32>(v5627)
  t889 = extract<31:24>(v5626)
  t890 = extract<23:16>(v5626)
  t891 = extract<15:8>(v5626)
  t892 = (0x35d4e5 + v5626)
  t893 = (v5646 + v5655)
  t894 = (v5658 - extract<31:0>(v5553))
  t895 = (v5356 - 0x35d4e5)
  t896 = (v5719 - extract<31:0>(v5614))
  t897 = (v5728 - v5655)
  t898 = (v5737 + extract<31:0>(v5553))
  t899 = extract<31:0>(v5553)
  t900 = (((~(v5545) & ~(v5549)) == 1) ? 0x1 : 0x0)
  t901 = (v5748 - v5767)
  t902 = extract<63:56>(v5691)
  t903 = extract<55:48>(v5691)
  t904 = extract<47:40>(v5691)
  t905 = extract<39:32>(v5691)
  t906 = extract<31:24>(v5691)
  t907 = extract<23:16>(v5691)
  t908 = extract<15:8>(v5691)
  t909 = extract<63:56>(v5816)
  t910 = extract<55:48>(v5816)
  t911 = extract<47:40>(v5816)
  t912 = extract<39:32>(v5816)
  t913 = extract<31:24>(v5816)
  t914 = extract<23:16>(v5816)
  t915 = extract<15:8>(v5816)
  t916 = (v5831 - 0x1)
  t917 = extract<31:24>(v5770)
  t918 = extract<23:16>(v5770)
  t919 = extract<15:8>(v5770)
  t920 = ((v5770 + 0xffffffff) + zext<?>(v5857))
  t921 = (v5848 - v5831)
  t922 = (v5872 + zext<?>(v5883))
  t923 = (v5889 >> 0x16)
  t924 = (v5950 & 0x1)
  t925 = (v5626 + 0x35d4e5)
  t926 = (v5984 + v5655)
  t927 = (v5993 + v5767)
  t928 = (v6002 - v5757)
  t929 = extract<63:56>(v6028)
  t930 = extract<55:48>(v6028)
  t931 = extract<47:40>(v6028)
  t932 = extract<39:32>(v6028)
  t933 = extract<31:24>(v6011)
  t934 = extract<23:16>(v6011)
  t935 = extract<15:8>(v6011)
  t936 = extract<31:0>(v6090)
  t937 = extract<31:0>(v6081)
  t938 = extract<31:0>(v6142)
  t939 = extract<63:56>(v6127)
  t940 = extract<55:48>(v6127)
  t941 = extract<47:40>(v6127)
  t942 = extract<39:32>(v6127)
  t943 = extract<31:24>(v6127)
  t944 = extract<23:16>(v6127)
  t945 = extract<15:8>(v6127)
  t946 = extract<31:0>(v6226)
  t947 = extract<31:0>(v6299)
  t948 = extract<31:0>(v6380)
  t949 = (((v6367 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v5958)))
  t950 = zext<?>(v6406)
  t951 = (v6407 & 0x1)
  t952 = (v6412 * v5770)
  t953 = extract<31:24>(v6420)
  t954 = extract<23:16>(v6420)
  t955 = extract<15:8>(v6420)
  t956 = extract<63:56>(v6464)
  t957 = extract<55:48>(v6464)
  t958 = extract<47:40>(v6464)
  t959 = extract<39:32>(v6464)
  t960 = extract<31:24>(v6463)
  t961 = extract<23:16>(v6463)
  t962 = extract<15:8>(v6463)
  t963 = extract<63:56>(v6482)
  t964 = extract<55:48>(v6482)
  t965 = extract<47:40>(v6482)
  t966 = extract<39:32>(v6482)
  t967 = extract<31:24>(v6482)
  t968 = extract<23:16>(v6482)
  t969 = extract<15:8>(v6482)
  t970 = (v6523 - v6440)
  t971 = ((v5555 + v6420) + zext<?>(v6532))
  t972 = extract<31:24>(v6549)
  t973 = extract<23:16>(v6549)
  t974 = extract<15:8>(v6549)
  t975 = extract<31:0>(v6549)
  t976 = (v6538 >> 0x16)
  t977 = (v6600 & 0x1)
  t978 = extract<63:56>(v6618)
  t979 = extract<55:48>(v6618)
  t980 = extract<47:40>(v6618)
  t981 = extract<39:32>(v6618)
  t982 = extract<31:24>(v6618)
  t983 = extract<23:16>(v6618)
  t984 = extract<15:8>(v6618)
  t985 = extract<31:0>(v6618)
  t986 = extract<63:56>(v6408)
  t987 = extract<55:48>(v6408)
  t988 = extract<47:40>(v6408)
  t989 = extract<39:32>(v6408)
  t990 = extract<31:24>(v6407)
  t991 = extract<23:16>(v6407)
  t992 = extract<15:8>(v6407)
  t993 = extract<31:0>(v6577)
  t994 = extract<31:0>(v6691)
  t995 = extract<31:0>(v6744)
  t996 = extract<31:0>(v6819)
  t997 = extract<31:0>(v6890)
  t998 = extract<63:56>(v7038)
  t999 = extract<55:48>(v7038)
  t1000 = extract<47:40>(v7038)
  t1001 = extract<39:32>(v7038)
  t1002 = extract<31:24>(v7038)
  t1003 = extract<23:16>(v7038)
  t1004 = extract<15:8>(v7038)
  t1005 = ((((v6406 & 0x6) ^ (((v6967 == 0) ? 0x1 : 0x0) & ~(((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608))))) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ (((v6967 == 0) ? 0x1 : 0x0) & ~(((((v6406 & 0x6) ^ extract<7:0>(v6608)) & (extract<7:0>(v6618) ^ (v6406 & 0x6))) ^ extract<7:0>(v6608)))))
  t1006 = zext<?>(v7320)
  t1007 = (0x1 & v7321)
  t1008 = extract<63:56>(v7327)
  t1009 = extract<55:48>(v7327)
  t1010 = extract<47:40>(v7327)
  t1011 = extract<39:32>(v7327)
  t1012 = extract<31:24>(v7326)
  t1013 = extract<23:16>(v7326)
  t1014 = extract<15:8>(v7326)
  t1015 = extract<63:56>(v7347)
  t1016 = extract<55:48>(v7347)
  t1017 = extract<47:40>(v7347)
  t1018 = extract<39:32>(v7347)
  t1019 = extract<31:24>(v7347)
  t1020 = extract<23:16>(v7347)
  t1021 = extract<15:8>(v7347)
  t1022 = extract<63:56>(v7618)
  t1023 = extract<55:48>(v7618)
  t1024 = extract<47:40>(v7618)
  t1025 = extract<39:32>(v7618)
  t1026 = extract<31:24>(v7618)
  t1027 = extract<23:16>(v7618)
  t1028 = extract<15:8>(v7618)
  t1029 = (v7689 & extract<31:0>(v7687))
  t1030 = ~(v7320)
  t1031 = zext<?>(v7718)
  t1032 = (v7719 & v7692)
  t1033 = extract<63:56>(v7723)
  t1034 = extract<55:48>(v7723)
  t1035 = extract<47:40>(v7723)
  t1036 = extract<39:32>(v7723)
  t1037 = extract<31:24>(v7722)
  t1038 = extract<23:16>(v7722)
  t1039 = extract<15:8>(v7722)
  t1040 = extract<63:56>(v7780)
  t1041 = extract<55:48>(v7780)
  t1042 = extract<47:40>(v7780)
  t1043 = extract<39:32>(v7780)
  t1044 = extract<31:24>(v7780)
  t1045 = extract<23:16>(v7780)
  t1046 = extract<15:8>(v7780)
  t1047 = extract<63:56>(v7859)
  t1048 = extract<55:48>(v7859)
  t1049 = extract<47:40>(v7859)
  t1050 = extract<39:32>(v7859)
  t1051 = extract<31:24>(v7859)
  t1052 = extract<23:16>(v7859)
  t1053 = extract<15:8>(v7859)
  t1054 = extract<63:56>(v8055)
  t1055 = extract<55:48>(v8055)
  t1056 = extract<47:40>(v8055)
  t1057 = extract<39:32>(v8055)
  t1058 = extract<31:24>(v8055)
  t1059 = extract<23:16>(v8055)
  t1060 = extract<15:8>(v8055)
  t1061 = extract<63:56>(v8079)
  t1062 = extract<55:48>(v8079)
  t1063 = extract<47:40>(v8079)
  t1064 = extract<39:32>(v8079)
  t1065 = extract<31:24>(v8079)
  t1066 = extract<23:16>(v8079)
  t1067 = extract<15:8>(v8079)
  t1068 = (extract<31:0>(v8717) ^ 0x3f)
  t1069 = (0x219e89 * v8720)
  t1070 = (v8728 + 0xb634ba67)
  t1071 = extract<63:56>(v8864)
  t1072 = extract<55:48>(v8864)
  t1073 = extract<47:40>(v8864)
  t1074 = extract<39:32>(v8864)
  t1075 = extract<31:24>(v8864)
  t1076 = extract<23:16>(v8864)
  t1077 = extract<15:8>(v8864)
  t1078 = extract<63:56>(v8923)
  t1079 = extract<55:48>(v8923)
  t1080 = extract<47:40>(v8923)
  t1081 = extract<39:32>(v8923)
  t1082 = extract<31:24>(v8923)
  t1083 = extract<23:16>(v8923)
  t1084 = extract<15:8>(v8923)
  t1085 = extract<31:0>(v8997)
  t1086 = extract<31:0>(v9071)
  t1087 = extract<31:0>(v9145)
  t1088 = extract<31:0>(v9224)
  t1089 = extract<63:56>(v8812)
  t1090 = extract<55:48>(v8812)
  t1091 = extract<47:40>(v8812)
  t1092 = extract<39:32>(v8812)
  t1093 = extract<31:24>(v8812)
  t1094 = extract<23:16>(v8812)
  t1095 = extract<15:8>(v8812)
  t1096 = extract<63:56>(v9298)
  t1097 = extract<55:48>(v9298)
  t1098 = extract<47:40>(v9298)
  t1099 = extract<39:32>(v9298)
  t1100 = extract<31:24>(v9298)
  t1101 = extract<23:16>(v9298)
  t1102 = extract<15:8>(v9298)
  t1103 = extract<63:56>(v9321)
  t1104 = extract<55:48>(v9321)
  t1105 = extract<47:40>(v9321)
  t1106 = extract<39:32>(v9321)
  t1107 = extract<31:24>(v9321)
  t1108 = extract<23:16>(v9321)
  t1109 = extract<15:8>(v9321)
  t1110 = extract<63:56>((v8864 + v9351))
  t1111 = extract<55:48>((v8864 + v9351))
  t1112 = extract<47:40>((v8864 + v9351))
  t1113 = extract<39:32>((v8864 + v9351))
  t1114 = extract<31:24>((v8864 + v9351))
  t1115 = extract<23:16>((v8864 + v9351))
  t1116 = extract<15:8>((v8864 + v9351))
  t1117 = (v8864 + v9351)
  t1118 = extract<63:56>(v8850)
  t1119 = extract<55:48>(v8850)
  t1120 = extract<47:40>(v8850)
  t1121 = extract<39:32>(v8850)
  t1122 = extract<31:24>(v8850)
  t1123 = extract<23:16>(v8850)
  t1124 = extract<15:8>(v8850)
  t1125 = extract<63:56>(v9437)
  t1126 = extract<55:48>(v9437)
  t1127 = extract<47:40>(v9437)
  t1128 = extract<39:32>(v9437)
  t1129 = extract<31:24>(v9437)
  t1130 = extract<23:16>(v9437)
  t1131 = extract<15:8>(v9437)
  t1132 = (extract<31:0>(v9437) - 0x35d4e5)
  t1133 = (v9455 + v5356)
  t1134 = (v9464 - extract<31:0>(v5326))
  t1135 = (v9473 - extract<31:0>(v5409))
  t1136 = (v9482 + extract<31:0>(v5553))
  t1137 = (v9491 - extract<31:0>(v5508))
  t1138 = (v9538 - v9344)
  t1139 = (v9500 + zext<?>(v9547))
  t1140 = (v9531 - 0x1)
  t1141 = ((v9553 + 0xffffffff) + zext<?>(v9564))
  t1142 = (v9570 - v6420)
  t1143 = (v9579 >> 0x16)
  t1144 = (v9604 & 0x1)
  t1145 = extract<31:0>(v9620)
  t1146 = extract<31:0>(v9690)
  t1147 = extract<31:0>(v9681)
  t1148 = extract<31:0>(v9736)
  t1149 = extract<31:0>(v9811)
  t1150 = extract<31:0>(v9882)
  t1151 = extract<63:56>(v9963)
  t1152 = extract<55:48>(v9963)
  t1153 = extract<47:40>(v9963)
  t1154 = extract<39:32>(v9963)
  t1155 = extract<31:24>(v9963)
  t1156 = extract<23:16>(v9963)
  t1157 = extract<15:8>(v9963)
  t1158 = extract<63:56>(v9976)
  t1159 = extract<55:48>(v9976)
  t1160 = extract<47:40>(v9976)
  t1161 = extract<39:32>(v9976)
  t1162 = extract<31:24>(v9976)
  t1163 = extract<23:16>(v9976)
  t1164 = extract<15:8>(v9976)
  t1165 = (((((extract<7:0>(v9620) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))) & v9644) ^ (((v9959 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9620) ^ extract<7:0>(v9612)) & ((v6406 & 0x6) ^ extract<7:0>(v9620))) ^ extract<7:0>(v9612))))) ^ 0x1) | ((((0x6 ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))) & v6633) ^ (((v9375 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v9027) & extract<7:0>(v8971)) ^ extract<7:0>(v8971))))) ^ 0x1))
  t1166 = zext<?>(v10035)
  t1167 = (v10036 & 0x1)
  t1168 = (extract<31:0>(v10063) & 0x1)
  t1169 = (v6011 - extract<31:0>(v10087))
  t1170 = (v10089 + v6420)
  t1171 = (v10107 * v10098)
  t1172 = (v10127 - v10061)
  t1173 = (v10120 - v10127)
  t1174 = ((v10115 + extract<31:0>(v10087)) + zext<?>(v10153))
  t1175 = extract<63:56>(v10168)
  t1176 = extract<55:48>(v10168)
  t1177 = extract<47:40>(v10168)
  t1178 = extract<39:32>(v10168)
  t1179 = extract<31:24>(v10168)
  t1180 = extract<23:16>(v10168)
  t1181 = extract<15:8>(v10168)
  t1182 = (v10159 + extract<31:0>(v10149))
  t1183 = (v10120 - v10190)
  t1184 = (0xffffffff - zext<?>(v10199))
  t1185 = (v10207 + v10181)
  t1186 = extract<31:0>((v10251 + v10251))
  t1187 = extract<31:0>((0x1f + v10251))
  t1188 = extract<31:0>(v10251)
  t1189 = (extract<31:0>(v10251) >> 0x5)
  t1190 = ((extract<7:0>((0x1f + v10251)) & 0x1f) - ((extract<7:0>((0x1f + v10251)) - extract<7:0>((v10251 + v10251))) & 0x1f))
  t1191 = ((((extract<7:0>((v10251 + v10251)) - extract<7:0>(v10251)) + 0x1) & 0x1f) - 0x1)
  t1192 = ((extract<7:0>((0x1f + v10251)) & 0x1f) - (extract<7:0>(v10251) & 0x1f))
  t1193 = extract<31:0>((0xffffffffffffffff + v10402))
  t1194 = extract<31:0>(v10453)
  t1195 = (v10460 & 0xfffff)
  t1196 = extract<63:56>(v10473)
  t1197 = extract<55:48>(v10473)
  t1198 = extract<47:40>(v10473)
  t1199 = extract<39:32>(v10473)
  t1200 = extract<31:24>(v10473)
  t1201 = extract<23:16>(v10473)
  t1202 = extract<15:8>(v10473)
  t1203 = extract<31:0>((v10491 + (v10464 * 0x2)))
  t1204 = extract<31:0>(v10444)
  t1205 = (extract<31:0>(v10513) & 0xe00000)
  t1206 = (v10520 | v10498)
  t1207 = (v10510 & 0xfffff)
  t1208 = extract<31:0>((v10537 + v10537))
  t1209 = (v10547 - v10545)
  t1210 = (v10528 + zext<?>(v10551))
  t1211 = extract<63:56>(v8322)
  t1212 = extract<55:48>(v8322)
  t1213 = extract<47:40>(v8322)
  t1214 = extract<39:32>(v8322)
  t1215 = extract<31:24>(v8322)
  t1216 = extract<23:16>(v8322)
  t1217 = extract<15:8>(v8322)
  t1218 = extract<63:56>(v10660)
  t1219 = extract<55:48>(v10660)
  t1220 = extract<47:40>(v10660)
  t1221 = extract<39:32>(v10660)
  t1222 = extract<31:24>(v10660)
  t1223 = extract<23:16>(v10660)
  t1224 = extract<15:8>(v10660)
  t1225 = (v10815 - v10822)
  t1226 = (v10822 - v10846)
  t1227 = (extract<31:0>(v10844) - zext<?>(v10855))
  t1228 = extract<63:56>(v10724)
  t1229 = extract<55:48>(v10724)
  t1230 = extract<47:40>(v10724)
  t1231 = extract<39:32>(v10724)
  t1232 = extract<31:24>(v10724)
  t1233 = extract<23:16>(v10724)
  t1234 = extract<15:8>(v10724)
  t1235 = (v10977 - v10537)
  t1236 = (extract<31:0>(v10453) + zext<?>(v10981))
  t1237 = extract<63:56>(v10947)
  t1238 = extract<55:48>(v10947)
  t1239 = extract<47:40>(v10947)
  t1240 = extract<39:32>(v10947)
  t1241 = extract<31:24>(v10947)
  t1242 = extract<23:16>(v10947)
  t1243 = extract<15:8>(v10947)
  t1244 = extract<63:56>(v11064)
  t1245 = extract<55:48>(v11064)
  t1246 = extract<47:40>(v11064)
  t1247 = extract<39:32>(v11064)
  t1248 = extract<31:24>(v11064)
  t1249 = extract<23:16>(v11064)
  t1250 = extract<15:8>(v11064)
  t1251 = extract<63:56>(v11161)
  t1252 = extract<55:48>(v11161)
  t1253 = extract<47:40>(v11161)
  t1254 = extract<39:32>(v11161)
  t1255 = extract<31:24>(v11161)
  t1256 = extract<23:16>(v11161)
  t1257 = extract<15:8>(v11161)
  t1258 = extract<63:56>(v11457)
  t1259 = extract<55:48>(v11457)
  t1260 = extract<47:40>(v11457)
  t1261 = extract<39:32>(v11457)
  t1262 = extract<31:24>(v11457)
  t1263 = extract<23:16>(v11457)
  t1264 = extract<15:8>(v11457)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bd3630: mov rax, qword ptr [r12]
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

    // 0x1805db44c: imul rax, rdx
    rax = v2990;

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

    // 0x1805db551: imul rdi, rdx
    rdi = v3281;

    // 0x1805db555: add rcx, rdi
    rcx = t7;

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

    // 0x1805db7eb: imul rax, rcx
    rax = v4154;

    // 0x1805db7ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3145;

    // 0x1805db80b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3224;

    // 0x1805db81a: add rdi, rcx
    rdi = v4199;

    // 0x1805db839: mov r9, qword ptr [rbp - 0x18]
    r9 = v2818;

    // 0x1805db83d: mov r8, r9
    r8 = v4272;

    // 0x1805db840: xor r8, rsi
    r8 = t8;

    // 0x1805db843: imul r8, rsi
    r8 = t9;

    // 0x1805db847: mov rdx, r8
    rdx = v4283;

    // 0x1805db84a: shr rdx, 0x3c
    rdx = t10;

    // 0x1805db855: mov r11, r8
    r11 = v4283;

    // 0x1805db85a: shr r11, cl
    r11 = t11;

    // 0x1805db85d: mov ecx, edx
    rcx = t12;

    // 0x1805db85f: shr r11, cl
    r11 = t13;

    // 0x1805db862: imul rdi, qword ptr [rbp - 0x120]
    rdi = v4254;

    // 0x1805db871: xor r11, r8
    r11 = t14;

    // 0x1805db874: imul r11, rsi
    r11 = t15;

    // 0x1805db882: mov rdi, r9
    rdi = v4272;

    // 0x1805db885: xor rdi, rsi
    rdi = t16;

    // 0x1805db888: imul rdi, rsi
    rdi = t17;

    // 0x1805db88c: mov rdx, rdi
    rdx = v4379;

    // 0x1805db88f: shr rdx, 0x3c
    rdx = t18;

    // 0x1805db893: mov r8, rdi
    r8 = v4379;

    // 0x1805db898: shr r8, cl
    r8 = t19;

    // 0x1805db89b: mov ecx, edx
    rcx = t20;

    // 0x1805db89d: shr r8, cl
    r8 = t21;

    // 0x1805db8a0: xor r8, rdi
    r8 = t22;

    // 0x1805db8a3: imul r8, rsi
    r8 = t23;

    // 0x1805db8a7: mov r10, r8
    r10 = v4420;

    // 0x1805db8b4: mov rdi, r9
    rdi = v4272;

    // 0x1805db8b7: xor rdi, rsi
    rdi = t24;

    // 0x1805db8ba: imul rdi, rsi
    rdi = t25;

    // 0x1805db8be: mov rdx, rdi
    rdx = v4437;

    // 0x1805db8c1: shr rdx, 0x3c
    rdx = t26;

    // 0x1805db8c5: mov r8, rdi
    r8 = v4437;

    // 0x1805db8ca: shr r8, cl
    r8 = t27;

    // 0x1805db8cd: mov ecx, edx
    rcx = t28;

    // 0x1805db8cf: shr r8, cl
    r8 = t29;

    // 0x1805db8d2: xor r8, rdi
    r8 = t30;

    // 0x1805db8d5: imul r8, rsi
    r8 = t31;

    // 0x1805db8d9: xor r8, r11
    r8 = t32;

    // 0x1805db8e6: xor rsi, r8
    rsi = t33;

    // 0x1805db8f3: mov r8, r9
    r8 = v4272;

    // 0x1805db8f6: mov r15, r9
    r15 = v4272;

    // 0x1805db8f9: xor r8, rdi
    r8 = t34;

    // 0x1805db8fc: imul r8, rdi
    r8 = t35;

    // 0x1805db900: mov rdx, r8
    rdx = v4511;

    // 0x1805db903: shr rdx, 0x3c
    rdx = t36;

    // 0x1805db907: mov r9, r8
    r9 = v4511;

    // 0x1805db90c: shr r9, cl
    r9 = t37;

    // 0x1805db90f: mov ecx, edx
    rcx = t38;

    // 0x1805db911: shr r9, cl
    r9 = t39;

    // 0x1805db914: xor r9, r8
    r9 = t40;

    // 0x1805db917: imul r9, rdi
    r9 = t41;

    // 0x1805db91b: xor r9, r11
    r9 = t42;

    // 0x1805db928: xor rcx, r9
    rcx = t43;

    // 0x1805db92b: mov r9, rbx
    r9 = v4130;

    // 0x1805db948: mov r8, rdi
    r8 = v4583;

    // 0x1805db94b: imul r8, rdx
    r8 = v4596;

    // 0x1805db96a: imul r13, rdi
    r13 = v4619;

    // 0x1805db96e: xor r10, r11
    r10 = t44;

    // 0x1805db985: add rdx, r10
    rdx = t45;

    // 0x1805db988: mov r12, rdx
    r12 = v4653;

    // 0x1805db98b: or rcx, rsi
    rcx = t46;

    // 0x1805db98e: sete bl
    rbx = t47;

    // 0x1805db99b: mov rdi, r15
    rdi = v4502;

    // 0x1805db99e: xor rdi, rsi
    rdi = t48;

    // 0x1805db9a1: imul rdi, rsi
    rdi = t49;

    // 0x1805db9a5: mov rdx, rdi
    rdx = v4683;

    // 0x1805db9a8: shr rdx, 0x3c
    rdx = t50;

    // 0x1805db9ac: mov r8, rdi
    r8 = v4683;

    // 0x1805db9b1: shr r8, cl
    r8 = t51;

    // 0x1805db9b4: mov ecx, edx
    rcx = t52;

    // 0x1805db9b6: shr r8, cl
    r8 = t53;

    // 0x1805db9b9: and bl, r9b
    rbx = t54;

    // 0x1805db9bc: xor r8, rdi
    r8 = t55;

    // 0x1805db9bf: imul r8, rsi
    r8 = t56;

    // 0x1805db9c3: xor r8, r11
    r8 = t57;

    // 0x1805db9d8: sete cl
    rcx = t58;

    // 0x1805db9db: movzx eax, bl
    rax = t59;

    // 0x1805db9de: and ecx, eax
    rcx = t60;

    // 0x1805db9ee: mov r9, qword ptr [rbp - 0x58]
    r9 = v3015;

    // 0x1805db9f2: mov rdi, r9
    rdi = v4781;

    // 0x1805db9f5: xor rdi, rsi
    rdi = t61;

    // 0x1805db9f8: imul rdi, rsi
    rdi = t62;

    // 0x1805db9fc: mov rax, rdi
    rax = v4792;

    // 0x1805db9ff: shr rax, 0x3c
    rax = t63;

    // 0x1805dba0c: mov rdx, rdi
    rdx = v4792;

    // 0x1805dba11: shr rdx, cl
    rdx = t64;

    // 0x1805dba14: mov ecx, eax
    rcx = t65;

    // 0x1805dba16: shr rdx, cl
    rdx = t66;

    // 0x1805dba19: xor rdx, rdi
    rdx = t67;

    // 0x1805dba26: mov r10, r9
    r10 = v4781;

    // 0x1805dba29: xor r10, r8
    r10 = t68;

    // 0x1805dba2c: imul r10, r8
    r10 = t69;

    // 0x1805dba30: mov rax, r10
    rax = v4861;

    // 0x1805dba33: shr rax, 0x3c
    rax = t70;

    // 0x1805dba37: mov rdi, r10
    rdi = v4861;

    // 0x1805dba3c: shr rdi, cl
    rdi = t71;

    // 0x1805dba3f: mov ecx, eax
    rcx = t72;

    // 0x1805dba41: shr rdi, cl
    rdi = t73;

    // 0x1805dba44: imul rdx, rsi
    rdx = t74;

    // 0x1805dba48: xor rdi, r10
    rdi = t75;

    // 0x1805dba4b: imul rdi, r8
    rdi = t76;

    // 0x1805dba4f: xor rdi, rdx
    rdi = t77;

    // 0x1805dba5c: mov r11, r9
    r11 = v4781;

    // 0x1805dba5f: xor r11, r10
    r11 = t78;

    // 0x1805dba62: imul r11, r10
    r11 = t79;

    // 0x1805dba66: mov rax, r11
    rax = v4928;

    // 0x1805dba69: shr rax, 0x3c
    rax = t80;

    // 0x1805dba6d: mov rsi, r11
    rsi = v4928;

    // 0x1805dba75: shr rsi, cl
    rsi = t81;

    // 0x1805dba78: mov ecx, eax
    rcx = t82;

    // 0x1805dba7a: shr rsi, cl
    rsi = t83;

    // 0x1805dba87: xor r8, rdi
    r8 = t84;

    // 0x1805dba8a: xor rsi, r11
    rsi = t85;

    // 0x1805dba8d: imul rsi, r10
    rsi = t86;

    // 0x1805dba91: xor rsi, rdx
    rsi = t87;

    // 0x1805dba9e: mov r10, r9
    r10 = v4781;

    // 0x1805dbaa1: xor r10, rdi
    r10 = t88;

    // 0x1805dbaa4: imul r10, rdi
    r10 = t89;

    // 0x1805dbaa8: mov rax, r10
    rax = v5004;

    // 0x1805dbaab: shr rax, 0x3c
    rax = t90;

    // 0x1805dbaaf: mov r11, r10
    r11 = v5004;

    // 0x1805dbab4: shr r11, cl
    r11 = t91;

    // 0x1805dbab7: mov ecx, eax
    rcx = t92;

    // 0x1805dbab9: shr r11, cl
    r11 = t93;

    // 0x1805dbac6: xor rax, rsi
    rax = t94;

    // 0x1805dbac9: or rax, r8
    rax = t95;

    // 0x1805dbacc: mov rsi, rax
    rsi = v5047;

    // 0x1805dbad6: xor r11, r10
    r11 = t96;

    // 0x1805dbad9: imul r11, rdi
    r11 = t97;

    // 0x1805dbadd: xor r11, rdx
    r11 = t98;

    // 0x1805dbae0: imul r12, qword ptr [rbp - 0x70]
    r12 = t99;

    // 0x1805dbaec: sub r13, r12
    r13 = t100;

    // 0x1805dbb00: add rax, r13
    rax = t101;

    // 0x1805dbb16: xor rax, r11
    rax = t102;

    // 0x1805dbb19: sete cl
    rcx = t103;

    // 0x1805dbb21: or rax, rsi
    rax = t104;

    // 0x1805dbb24: setne cl
    rcx = t105;

    // 0x1805dbb48: and ecx, dword ptr [rbp - 0x90]
    rcx = t106;

    // 0x1805dbb52: mov r8, qword ptr [rbp - 0x28]
    r8 = v3132;

    // 0x1805dbb56: mov r11, r8
    r11 = v5230;

    // 0x1805dbb5d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3093;

    // 0x1805dbb64: mov r15, rbx
    r15 = v5241;

    // 0x1805dbb6b: mov r10, rsi
    r10 = v5192;

    // 0x1805dbb6e: imul r10, qword ptr [rbp - 0xd8]
    r10 = t107;

    // 0x1805dbb7d: shr r10, 0x29
    r10 = t108;

    // 0x1805dbb8b: add r10d, eax
    r10 = t109;

    // 0x1805dbb9a: mov rdi, r9
    rdi = v4781;

    // 0x1805dbb9d: sar rdi, cl
    rdi = t110;

    // 0x1805dbba0: mov rax, rdi
    rax = v5317;

    // 0x1805dbba3: shr rax, 0x29
    rax = t111;

    // 0x1805dbbae: add r10d, eax
    r10 = t112;

    // 0x1805dbbb1: mov ecx, eax
    rcx = t113;

    // 0x1805dbbb3: or ecx, r11d
    rcx = t114;

    // 0x1805dbbb6: sub r10d, ecx
    r10 = t115;

    // 0x1805dbbb9: mov r13d, ecx
    r13 = t114;

    // 0x1805dbbbc: mov rax, rdi
    rax = v5317;

    // 0x1805dbbc9: and rax, r12
    rax = t116;

    // 0x1805dbbcc: lea r14, [rdi + r8]
    r14 = t117;

    // 0x1805dbbd0: mov r9, r8
    r9 = v5230;

    // 0x1805dbbd3: mov rcx, r14
    rcx = v5386;

    // 0x1805dbbd6: and rcx, r12
    rcx = t118;

    // 0x1805dbbe1: seta al
    rax = t119;

    // 0x1805dbbea: add r10d, eax
    r10 = t120;

    // 0x1805dbbed: mov r8, rbx
    r8 = v5241;

    // 0x1805dbbf0: mov rax, rbx
    rax = v5241;

    // 0x1805dbbf6: mov rbx, rdi
    rbx = v5317;

    // 0x1805dbbf9: or rbx, r9
    rbx = t121;

    // 0x1805dbbfc: lea rdx, [r9 + r8]
    rdx = v5388;

    // 0x1805dbc04: mov r9, r8
    r9 = v5427;

    // 0x1805dbc07: add rdx, rdi
    rdx = t122;

    // 0x1805dbc0a: sub rdx, rbx
    rdx = t123;

    // 0x1805dbc0d: mov r8, rdx
    r8 = v5470;

    // 0x1805dbc14: and r8, r12
    r8 = t124;

    // 0x1805dbc1f: seta al
    rax = t125;

    // 0x1805dbc28: add r10d, eax
    r10 = t126;

    // 0x1805dbc2b: sub r14, rbx
    r14 = t127;

    // 0x1805dbc2e: mov rax, r14
    rax = v5526;

    // 0x1805dbc31: and rax, r12
    rax = t128;

    // 0x1805dbc3c: seta al
    rax = t129;

    // 0x1805dbc3f: sub r10d, eax
    r10 = t130;

    // 0x1805dbc45: sub rdx, r14
    rdx = v5470;

    // 0x1805dbc48: and rdx, r12
    rdx = t131;

    // 0x1805dbc57: mov r12, qword ptr [rbp - 0x148]
    r12 = v5326;

    // 0x1805dbc5e: mov edx, r12d
    rdx = t132;

    // 0x1805dbc68: sub edx, r13d
    rdx = t133;

    // 0x1805dbc6f: add r11d, edx
    r11 = t134;

    // 0x1805dbc72: mov r9d, dword ptr [rbp - 0x98]
    r9 = t135;

    // 0x1805dbc79: add r11d, r9d
    r11 = t136;

    // 0x1805dbc7c: sub r11d, eax
    r11 = t137;

    // 0x1805dbc82: sub rbx, rdi
    rbx = t138;

    // 0x1805dbc85: sub rbx, qword ptr [rbp - 0x38]
    rbx = t139;

    // 0x1805dbc89: sub r10d, ecx
    r10 = t130;

    // 0x1805dbc8c: sub r10d, r11d
    r10 = t130;

    // 0x1805dbc8f: mov esi, r13d
    rsi = t114;

    // 0x1805dbc99: sub esi, r8d
    rsi = t140;

    // 0x1805dbc9c: sub esi, r12d
    rsi = t141;

    // 0x1805dbc9f: sub esi, r9d
    rsi = t142;

    // 0x1805dbca2: mov r13d, r9d
    r13 = t135;

    // 0x1805dbca5: add esi, eax
    rsi = t143;

    // 0x1805dbca7: mov r9d, eax
    r9 = t144;

    // 0x1805dbcb0: mov r15d, dword ptr [rbp - 0x9c]
    r15 = t145;

    // 0x1805dbcb7: sub esi, r15d
    rsi = t146;

    // 0x1805dbcba: add esi, ecx
    rsi = t146;

    // 0x1805dbcd0: lea rax, [rbx + r14]
    rax = v5691;

    // 0x1805dbce5: and rax, rdx
    rax = t147;

    // 0x1805dbce8: lea rdi, [rbx + r14]
    rdi = v5691;

    // 0x1805dbcec: add rdi, 9
    rdi = t148;

    // 0x1805dbcf0: and rdi, rdx
    rdi = t149;

    // 0x1805dbcf7: lea edx, [rsi + r11]
    rdx = t146;

    // 0x1805dbcfe: adc esi, -1
    rsi = t150;

    // 0x1805dbd04: adc esi, r11d
    rsi = t151;

    // 0x1805dbd0e: mov r12, qword ptr [rbp - 0x28]
    r12 = v3132;

    // 0x1805dbd16: mov rax, qword ptr [rbp - 0x58]
    rax = v3015;

    // 0x1805dbd1a: shr rax, 0x3f
    rax = t152;

    // 0x1805dbd21: mov rax, qword ptr [rbp - 0x88]
    rax = v3093;

    // 0x1805dbd2f: shr esi, 0x16
    rsi = t153;

    // 0x1805dbd32: and esi, 1
    rsi = t154;

    // 0x1805dbd3b: xor bl, sil
    rbx = t155;

    // 0x1805dbd3e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5627;

    // 0x1805dbd42: add esi, r8d
    rsi = t156;

    // 0x1805dbd45: add esi, r13d
    rsi = t157;

    // 0x1805dbd48: add esi, r15d
    rsi = t158;

    // 0x1805dbd4b: sub esi, r9d
    rsi = t159;

    // 0x1805dbd4e: sub esi, ecx
    rsi = t159;

    // 0x1805dbd50: sub esi, r11d
    rsi = t159;

    // 0x1805dbd57: shl rsi, 0x29
    rsi = t160;

    // 0x1805dbd5b: add rsi, qword ptr [rbp - 0x30]
    rsi = t161;

    // 0x1805dbd69: mov r8, rsi
    r8 = v6054;

    // 0x1805dbd6c: mov r11, rsi
    r11 = v6054;

    // 0x1805dbd6f: xor r8, rax
    r8 = t162;

    // 0x1805dbd72: imul r8, rax
    r8 = t163;

    // 0x1805dbd76: mov rdi, r8
    rdi = v6075;

    // 0x1805dbd79: shr rdi, 0x3c
    rdi = t164;

    // 0x1805dbd7d: mov rsi, r8
    rsi = v6075;

    // 0x1805dbd80: mov r15b, byte ptr [rbp - 0x60]
    r15 = t165;

    // 0x1805dbd84: mov ecx, r15d
    rcx = t166;

    // 0x1805dbd87: shr rsi, cl
    rsi = t167;

    // 0x1805dbd8a: mov ecx, edi
    rcx = t168;

    // 0x1805dbd8c: shr rsi, cl
    rsi = t169;

    // 0x1805dbd8f: xor rsi, r8
    rsi = t170;

    // 0x1805dbd92: imul rsi, rax
    rsi = t171;

    // 0x1805dbda0: mov r8, r11
    r8 = v6066;

    // 0x1805dbda3: mov r13, r11
    r13 = v6066;

    // 0x1805dbda6: xor r8, rax
    r8 = t172;

    // 0x1805dbda9: imul r8, rax
    r8 = t173;

    // 0x1805dbdad: mov rdi, r8
    rdi = v6136;

    // 0x1805dbdb0: shr rdi, 0x3c
    rdi = t174;

    // 0x1805dbdb4: mov r14, r8
    r14 = v6136;

    // 0x1805dbdb7: mov ecx, r15d
    rcx = t175;

    // 0x1805dbdba: shr r14, cl
    r14 = t176;

    // 0x1805dbdbd: mov ecx, edi
    rcx = t177;

    // 0x1805dbdbf: shr r14, cl
    r14 = t178;

    // 0x1805dbdc2: xor r14, r8
    r14 = t179;

    // 0x1805dbdc5: imul r14, rax
    r14 = t180;

    // 0x1805dbdc9: xor r14, rsi
    r14 = t181;

    // 0x1805dbdd6: xor r11, r14
    r11 = t182;

    // 0x1805dbde3: mov r8, r13
    r8 = v6127;

    // 0x1805dbded: xor r8, rax
    r8 = t183;

    // 0x1805dbdf0: imul r8, rax
    r8 = t184;

    // 0x1805dbdf4: mov rdi, r8
    rdi = v6220;

    // 0x1805dbdf7: shr rdi, 0x3c
    rdi = t185;

    // 0x1805dbdfb: mov r14, r8
    r14 = v6220;

    // 0x1805dbdfe: mov ecx, r15d
    rcx = t186;

    // 0x1805dbe01: shr r14, cl
    r14 = t187;

    // 0x1805dbe04: mov ecx, edi
    rcx = t188;

    // 0x1805dbe06: shr r14, cl
    r14 = t189;

    // 0x1805dbe09: xor r14, r8
    r14 = t190;

    // 0x1805dbe0c: imul r14, rax
    r14 = t191;

    // 0x1805dbe10: xor r14, rsi
    r14 = t192;

    // 0x1805dbe1d: xor rax, r14
    rax = t193;

    // 0x1805dbe2a: mov r14, r13
    r14 = v6127;

    // 0x1805dbe2d: xor r14, r8
    r14 = t194;

    // 0x1805dbe30: imul r14, r8
    r14 = t195;

    // 0x1805dbe34: mov rdi, r14
    rdi = v6293;

    // 0x1805dbe37: shr rdi, 0x3c
    rdi = t196;

    // 0x1805dbe3b: mov r13, r14
    r13 = v6293;

    // 0x1805dbe3e: mov ecx, r15d
    rcx = t197;

    // 0x1805dbe41: shr r13, cl
    r13 = t198;

    // 0x1805dbe44: mov ecx, edi
    rcx = t199;

    // 0x1805dbe46: shr r13, cl
    r13 = t200;

    // 0x1805dbe49: or rax, r11
    rax = t201;

    // 0x1805dbe4c: xor r13, r14
    r13 = t202;

    // 0x1805dbe4f: imul r13, r8
    r13 = t203;

    // 0x1805dbe53: xor r13, rsi
    r13 = t204;

    // 0x1805dbe60: xor rcx, r13
    rcx = t205;

    // 0x1805dbe63: or rcx, rax
    rcx = t206;

    // 0x1805dbe66: not bl
    rbx = t207;

    // 0x1805dbe68: setne al
    rax = t208;

    // 0x1805dbe6b: and al, bl
    rax = t209;

    // 0x1805dbe6d: mov dl, byte ptr [rbp - 1]
    rdx = t210;

    // 0x1805dbe70: mov ecx, edx
    rcx = t211;

    // 0x1805dbe72: xor cl, al
    rcx = t212;

    // 0x1805dbe74: and cl, r12b
    rcx = t213;

    // 0x1805dbe77: xor cl, al
    rcx = t214;

    // 0x1805dbe79: movzx edi, cl
    rdi = t215;

    // 0x1805dbe7c: mov eax, edi
    rax = t215;

    // 0x1805dbe7e: and eax, 1
    rax = t216;

    // 0x1805dbe81: imul eax, dword ptr [rbp - 0x38]
    rax = t217;

    // 0x1805dbe85: mov esi, eax
    rsi = t217;

    // 0x1805dbe8a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5254;

    // 0x1805dbe91: mov rax, r8
    rax = v6434;

    // 0x1805dbe9e: and rax, rbx
    rax = t218;

    // 0x1805dbea1: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5564;

    // 0x1805dbea8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5691;

    // 0x1805dbeaf: lea r11, [rcx + r9]
    r11 = v6449;

    // 0x1805dbeb3: add r11, 8
    r11 = t219;

    // 0x1805dbeb7: mov ecx, edi
    rcx = t215;

    // 0x1805dbeb9: and ecx, 1
    rcx = t220;

    // 0x1805dbec3: imul r11, rcx
    r11 = t221;

    // 0x1805dbece: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5470;

    // 0x1805dbed2: add rcx, r8
    rcx = t222;

    // 0x1805dbed5: sub rcx, r9
    rcx = v6499;

    // 0x1805dbed8: add rcx, r11
    rcx = t223;

    // 0x1805dbedb: and rcx, rbx
    rcx = t224;

    // 0x1805dbee1: adc r10d, esi
    r10 = t225;

    // 0x1805dbeee: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2818;

    // 0x1805dbef2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3399;

    // 0x1805dbefd: mov eax, edx
    rax = t226;

    // 0x1805dbeff: xor al, r12b
    rax = t227;

    // 0x1805dbf02: and dil, al
    rdi = t228;

    // 0x1805dbf05: xor dil, r12b
    rdi = t228;

    // 0x1805dbf08: mov esi, r10d
    rsi = t225;

    // 0x1805dbf0b: shl r10, 0x29
    r10 = t229;

    // 0x1805dbf0f: or r10, rcx
    r10 = t230;

    // 0x1805dbf12: shr esi, 0x16
    rsi = t231;

    // 0x1805dbf15: and esi, 1
    rsi = t232;

    // 0x1805dbf18: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3067;

    // 0x1805dbf1f: shr rcx, 0x3f
    rcx = t233;

    // 0x1805dbf27: mov r9d, ecx
    r9 = t234;

    // 0x1805dbf2e: xor r9b, dil
    r9 = t235;

    // 0x1805dbf31: mov r12d, edi
    r12 = t236;

    // 0x1805dbf34: xor r12b, sil
    r12 = t237;

    // 0x1805dbf37: and r12b, r9b
    r12 = t238;

    // 0x1805dbf44: mov rbx, r10
    rbx = v6593;

    // 0x1805dbf47: xor rbx, r11
    rbx = t239;

    // 0x1805dbf4a: imul rbx, r11
    rbx = t240;

    // 0x1805dbf4e: mov rdi, rbx
    rdi = v6685;

    // 0x1805dbf51: shr rdi, 0x3c
    rdi = t241;

    // 0x1805dbf55: mov r8, rbx
    r8 = v6685;

    // 0x1805dbf58: mov ecx, r15d
    rcx = t242;

    // 0x1805dbf5b: shr r8, cl
    r8 = t243;

    // 0x1805dbf5e: mov ecx, edi
    rcx = t244;

    // 0x1805dbf60: shr r8, cl
    r8 = t245;

    // 0x1805dbf63: xor r12b, sil
    r12 = t246;

    // 0x1805dbf70: mov rsi, r10
    rsi = v6593;

    // 0x1805dbf73: xor rsi, rdx
    rsi = t247;

    // 0x1805dbf76: imul rsi, rdx
    rsi = t248;

    // 0x1805dbf7a: mov rdi, rsi
    rdi = v6738;

    // 0x1805dbf7d: shr rdi, 0x3c
    rdi = t249;

    // 0x1805dbf81: mov r14, rsi
    r14 = v6738;

    // 0x1805dbf84: mov ecx, r15d
    rcx = t250;

    // 0x1805dbf87: shr r14, cl
    r14 = t251;

    // 0x1805dbf8a: mov ecx, edi
    rcx = t252;

    // 0x1805dbf8c: shr r14, cl
    r14 = t253;

    // 0x1805dbf8f: xor r8, rbx
    r8 = t254;

    // 0x1805dbf92: imul r8, r11
    r8 = t255;

    // 0x1805dbf96: xor r14, rsi
    r14 = t256;

    // 0x1805dbf99: imul r14, rdx
    r14 = t257;

    // 0x1805dbf9d: xor r14, r8
    r14 = t258;

    // 0x1805dbfaa: mov rbx, r10
    rbx = v6593;

    // 0x1805dbfad: xor rbx, r11
    rbx = t259;

    // 0x1805dbfb0: imul rbx, r11
    rbx = t260;

    // 0x1805dbfb4: mov rdi, rbx
    rdi = v6813;

    // 0x1805dbfb7: shr rdi, 0x3c
    rdi = t261;

    // 0x1805dbfbb: mov rsi, rbx
    rsi = v6813;

    // 0x1805dbfbe: mov ecx, r15d
    rcx = t262;

    // 0x1805dbfc1: shr rsi, cl
    rsi = t263;

    // 0x1805dbfc4: mov ecx, edi
    rcx = t264;

    // 0x1805dbfc6: shr rsi, cl
    rsi = t265;

    // 0x1805dbfd3: xor rdx, r14
    rdx = t266;

    // 0x1805dbfd6: xor rsi, rbx
    rsi = t267;

    // 0x1805dbfd9: imul rsi, r11
    rsi = t268;

    // 0x1805dbfdd: xor rsi, r8
    rsi = t269;

    // 0x1805dbfea: xor r10, r11
    r10 = t270;

    // 0x1805dbfed: imul r10, r11
    r10 = t271;

    // 0x1805dbff1: mov rdi, r10
    rdi = v6884;

    // 0x1805dbff4: shr rdi, 0x3c
    rdi = t272;

    // 0x1805dbff8: mov rbx, r10
    rbx = v6884;

    // 0x1805dbffb: mov ecx, r15d
    rcx = t273;

    // 0x1805dbffe: shr rbx, cl
    rbx = t274;

    // 0x1805dc001: mov ecx, edi
    rcx = t275;

    // 0x1805dc003: shr rbx, cl
    rbx = t276;

    // 0x1805dc010: xor rcx, rsi
    rcx = t277;

    // 0x1805dc013: or rcx, rdx
    rcx = t278;

    // 0x1805dc016: xor rbx, r10
    rbx = t279;

    // 0x1805dc019: imul rbx, r11
    rbx = t280;

    // 0x1805dc01d: xor rbx, r8
    rbx = t281;

    // 0x1805dc02a: xor rdx, rbx
    rdx = t282;

    // 0x1805dc02d: or rdx, rcx
    rdx = t283;

    // 0x1805dc030: setne r10b
    r10 = t284;

    // 0x1805dc03e: mov r14, qword ptr [rbp - 0x40]
    r14 = v3145;

    // 0x1805dc042: mov r11, r14
    r11 = v6973;

    // 0x1805dc045: xor r11, rsi
    r11 = v6971;

    // 0x1805dc04c: mov r8, r11
    r8 = v6984;

    // 0x1805dc053: mov rax, qword ptr [rbp - 0x48]
    rax = v2844;

    // 0x1805dc061: mov rbx, r11
    rbx = v6984;

    // 0x1805dc079: mov rax, qword ptr [rbp - 0x128]
    rax = v3041;

    // 0x1805dc080: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3470;

    // 0x1805dc095: mov r13, r14
    r13 = v6973;

    // 0x1805dc098: mov rax, r14
    rax = v6973;

    // 0x1805dc09b: xor r13, rdx
    r13 = v7053;

    // 0x1805dc0a2: mov r8, r13
    r8 = v7066;

    // 0x1805dc0a9: mov r14, r13
    r14 = v7066;

    // 0x1805dc0cf: mov r11, rax
    r11 = v7057;

    // 0x1805dc0d2: xor r11, rsi
    r11 = v7121;

    // 0x1805dc0d9: mov r8, r11
    r8 = v7132;

    // 0x1805dc0e0: mov r13, r11
    r13 = v7132;

    // 0x1805dc108: mov rcx, rax
    rcx = v7057;

    // 0x1805dc10b: xor rcx, r14
    rcx = v7181;

    // 0x1805dc112: mov r8, rcx
    r8 = v7192;

    // 0x1805dc119: mov rax, rcx
    rax = v7192;

    // 0x1805dc11c: mov r15, rcx
    r15 = v7192;

    // 0x1805dc15b: not r12b
    r12 = t285;

    // 0x1805dc15e: and r10b, r12b
    r10 = t286;

    // 0x1805dc161: mov rax, qword ptr [rbp - 0x28]
    rax = v6577;

    // 0x1805dc165: xor al, r10b
    rax = t287;

    // 0x1805dc168: and al, r9b
    rax = t288;

    // 0x1805dc16b: xor al, r10b
    rax = t289;

    // 0x1805dc16e: movzx esi, al
    rsi = t290;

    // 0x1805dc171: mov rax, qword ptr [rbp - 0x90]
    rax = v2863;

    // 0x1805dc178: and eax, esi
    rax = t291;

    // 0x1805dc181: mov rdi, rax
    rdi = v7327;

    // 0x1805dc184: or rdi, qword ptr [rbp - 0x80]
    rdi = t292;

    // 0x1805dc188: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5121;

    // 0x1805dc18f: imul r11, rdi
    r11 = t293;

    // 0x1805dc193: mov r15, rdi
    r15 = v7347;

    // 0x1805dc1ae: mov r8, qword ptr [rbp - 0x120]
    r8 = v2955;

    // 0x1805dc1b8: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5100;

    // 0x1805dc1bf: sub rcx, r11
    rcx = t294;

    // 0x1805dc1cc: add rdx, rcx
    rdx = t295;

    // 0x1805dc1cf: mov rbx, rcx
    rbx = v7402;

    // 0x1805dc1d2: imul rdx, rax
    rdx = v7412;

    // 0x1805dc1d6: mov r9, rax
    r9 = v7393;

    // 0x1805dc1e0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3572;

    // 0x1805dc1e7: mov rcx, rax
    rcx = v7439;

    // 0x1805dc1f1: mov rdi, rax
    rdi = v7450;

    // 0x1805dc1f4: mov r14, rax
    r14 = v7450;

    // 0x1805dc215: mov r10, qword ptr [rbp - 0x20]
    r10 = v4338;

    // 0x1805dc221: sub rbx, rdx
    rbx = t296;

    // 0x1805dc22e: add rax, rbx
    rax = t297;

    // 0x1805dc231: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4600;

    // 0x1805dc23f: add r10, qword ptr [rbp - 0x168]
    r10 = t298;

    // 0x1805dc246: add r10, r11
    r10 = t299;

    // 0x1805dc249: add r10, rdx
    r10 = t300;

    // 0x1805dc24c: mov rdx, r10
    rdx = v7547;

    // 0x1805dc259: add r10, rdx
    r10 = t301;

    // 0x1805dc280: add r10, rax
    r10 = v7559;

    // 0x1805dc28b: or r9, r11
    r9 = v7426;

    // 0x1805dc29f: sete al
    rax = t302;

    // 0x1805dc2a2: mov ebx, dword ptr [rbp - 0x50]
    rbx = t303;

    // 0x1805dc2a5: and ebx, eax
    rbx = t304;

    // 0x1805dc2ad: or ebx, eax
    rbx = t304;

    // 0x1805dc2af: not sil
    rsi = t305;

    // 0x1805dc2b2: or al, sil
    rax = t306;

    // 0x1805dc2b5: movzx eax, al
    rax = t307;

    // 0x1805dc2b8: and eax, ebx
    rax = t308;

    // 0x1805dc2c8: mov r12, qword ptr [rbp - 0x48]
    r12 = v2844;

    // 0x1805dc2dc: mov rax, qword ptr [rbp - 0x88]
    rax = v3093;

    // 0x1805dc2e3: mov r8, qword ptr [rbp - 0x118]
    r8 = v2831;

    // 0x1805dc2ea: sub rax, r8
    rax = t309;

    // 0x1805dc2ed: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4761;

    // 0x1805dc2f1: mov rbx, rsi
    rbx = v7774;

    // 0x1805dc2f4: mov r11, qword ptr [rbp - 0x140]
    r11 = v4583;

    // 0x1805dc2fb: or rbx, r11
    rbx = t310;

    // 0x1805dc302: imul rax, rbx
    rax = t311;

    // 0x1805dc306: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3080;

    // 0x1805dc30d: xor r10, rbx
    r10 = t312;

    // 0x1805dc310: sub r10, r8
    r10 = t313;

    // 0x1805dc313: sub r10, rax
    r10 = t314;

    // 0x1805dc316: imul r10, r15
    r10 = t315;

    // 0x1805dc31a: add r10, rax
    r10 = t316;

    // 0x1805dc31d: add r8, r10
    r8 = t317;

    // 0x1805dc320: neg r10
    r10 = t318;

    // 0x1805dc323: imul r10, r9
    r10 = v7847;

    // 0x1805dc327: add r10, r8
    r10 = t319;

    // 0x1805dc365: xor r9, rbx
    r9 = t320;

    // 0x1805dc368: xor r10, rbx
    r10 = t321;

    // 0x1805dc375: imul r8, r10
    r8 = t322;

    // 0x1805dc379: sub r10, r9
    r10 = t323;

    // 0x1805dc37c: imul r10, r11
    r10 = v7936;

    // 0x1805dc380: add r10, r9
    r10 = t324;

    // 0x1805dc383: mov rax, rcx
    rax = v7478;

    // 0x1805dc38a: mov rbx, rdi
    rbx = v7463;

    // 0x1805dc38d: sub rbx, r10
    rbx = t325;

    // 0x1805dc390: add rbx, rax
    rbx = v7967;

    // 0x1805dc39a: or rcx, rdi
    rcx = v7983;

    // 0x1805dc3a0: mov rax, r11
    rax = v8004;

    // 0x1805dc3b1: mov r12, rcx
    r12 = v7997;

    // 0x1805dc3bb: mov r14, r15
    r14 = v8034;

    // 0x1805dc3be: sub r15, rcx
    r15 = v8034;

    // 0x1805dc3c1: mov rax, qword ptr [rbp - 0x40]
    rax = v7723;

    // 0x1805dc3c5: or rax, qword ptr [rbp - 0xb8]
    rax = t326;

    // 0x1805dc3d0: imul rax, qword ptr [rbp - 0x18]
    rax = t327;

    // 0x1805dc3d5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7490;

    // 0x1805dc3d9: add rax, rdi
    rax = v8073;

    // 0x1805dc3e3: sub r8, r10
    r8 = t328;

    // 0x1805dc3e6: imul r8, rsi
    r8 = t329;

    // 0x1805dc3ea: sub rdi, r10
    rdi = t330;

    // 0x1805dc3ed: sub rdi, r8
    rdi = t331;

    // 0x1805dc3f0: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t332;

    // 0x1805dc3f8: lea rcx, [r10 + r8]
    rcx = t333;

    // 0x1805dc3fc: add rcx, rdi
    rcx = t334;

    // 0x1805dc3ff: sub rbx, r8
    rbx = t335;

    // 0x1805dc402: sub rbx, rdi
    rbx = t336;

    // 0x1805dc405: imul rbx, qword ptr [rbp - 0xc8]
    rbx = v8148;

    // 0x1805dc40d: add rcx, rbx
    rcx = t337;

    // 0x1805dc444: sub r15, r10
    r15 = t338;

    // 0x1805dc447: sub r15, r8
    r15 = t339;

    // 0x1805dc44e: add r15, rax
    r15 = v8279;

    // 0x1805dc451: sub r15, rdi
    r15 = t340;

    // 0x1805dc454: sub r15, rbx
    r15 = t341;

    // 0x1805dc45f: add r15, rcx
    r15 = v8160;

    // 0x1805dc46c: mov r11, qword ptr [rbp - 0x88]
    r11 = v3093;

    // 0x1805dc473: mov rax, r11
    rax = v8332;

    // 0x1805dc476: xor rax, r8
    rax = v8330;

    // 0x1805dc47d: mov rdi, rax
    rdi = v8343;

    // 0x1805dc484: mov rdx, rax
    rdx = v8343;

    // 0x1805dc4a5: mov r10, r11
    r10 = v8332;

    // 0x1805dc4a8: xor r10, r9
    r10 = v8385;

    // 0x1805dc4af: mov rdi, r10
    rdi = v8396;

    // 0x1805dc4b6: mov rax, r10
    rax = v8396;

    // 0x1805dc4db: mov r9, r11
    r9 = v8332;

    // 0x1805dc4de: xor r9, r8
    r9 = v8451;

    // 0x1805dc4e5: mov rdi, r9
    rdi = v8462;

    // 0x1805dc4ec: mov r10, r9
    r10 = v8462;

    // 0x1805dc52f: mov r8, r11
    r8 = v8332;

    // 0x1805dc532: xor r8, rax
    r8 = v8547;

    // 0x1805dc539: mov rdi, r8
    rdi = v8558;

    // 0x1805dc540: mov r9, r8
    r9 = v8558;

    // 0x1805dc56b: or rcx, qword ptr [rbp - 0x108]
    rcx = v4105;

    // 0x1805dc572: imul rcx, qword ptr [rbp - 0x18]
    rcx = v2818;

    // 0x1805dc577: add rcx, qword ptr [rbp - 0x20]
    rcx = v8642;

    // 0x1805dc57b: mov rax, qword ptr [rbp - 0x128]
    rax = v3041;

    // 0x1805dc582: sub rax, rcx
    rax = t342;

    // 0x1805dc585: imul rax, qword ptr [rbp - 0x50]
    rax = t343;

    // 0x1805dc58a: mov r14, rax
    r14 = v8664;

    // 0x1805dc597: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2844;

    // 0x1805dc5af: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3067;

    // 0x1805dc5b6: mov rax, qword ptr [rbp - 0xe0]
    rax = v5192;

    // 0x1805dc5bd: lea r8, [rax + rdi]
    r8 = t344;

    // 0x1805dc5c1: or r8, rdx
    r8 = t345;

    // 0x1805dc5cd: xor edx, 0x3f
    rdx = t346;

    // 0x1805dc5d0: imul eax, edx
    rax = t347;

    // 0x1805dc5d8: add eax, edx
    rax = t348;

    // 0x1805dc5e2: add al, 0x62
    rax = t349;

    // 0x1805dc5e7: xor al, bl
    rax = t350;

    // 0x1805dc5e9: mul dl
    rax = t351;

    // 0x1805dc5f8: mov r9, rsi
    r9 = v8672;

    // 0x1805dc608: mov r8, rsi
    r8 = v8802;

    // 0x1805dc60b: add r14, rcx
    r14 = t352;

    // 0x1805dc62f: imul r13, rdi
    r13 = t353;

    // 0x1805dc633: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5470;

    // 0x1805dc637: sub rcx, r13
    rcx = t354;

    // 0x1805dc63a: sub rcx, qword ptr [rbp - 0xa8]
    rcx = v8856;

    // 0x1805dc65f: add rdx, qword ptr [rbp - 0xb0]
    rdx = t355;

    // 0x1805dc668: and cl, al
    rcx = t356;

    // 0x1805dc66d: shl r8, cl
    r8 = t357;

    // 0x1805dc686: mov r12, r8
    r12 = v8923;

    // 0x1805dc689: shr r12, cl
    r12 = t358;

    // 0x1805dc68c: shr rdx, 0x3f
    rdx = t359;

    // 0x1805dc69a: mov r9, rdi
    r9 = v8702;

    // 0x1805dc69d: mov r10, rdi
    r10 = v8702;

    // 0x1805dc6a0: xor r9, r8
    r9 = t360;

    // 0x1805dc6a3: imul r9, r8
    r9 = t361;

    // 0x1805dc6a7: mov rsi, r9
    rsi = v8991;

    // 0x1805dc6aa: shr rsi, 0x3c
    rsi = t362;

    // 0x1805dc6ae: mov rdi, r9
    rdi = v8991;

    // 0x1805dc6b8: shr rdi, cl
    rdi = t363;

    // 0x1805dc6bb: mov ecx, esi
    rcx = t364;

    // 0x1805dc6bd: shr rdi, cl
    rdi = t365;

    // 0x1805dc6c0: mov rax, qword ptr [rbp - 0x30]
    rax = v6618;

    // 0x1805dc6c4: and al, dl
    rax = t366;

    // 0x1805dc6c6: xor al, dl
    rax = t367;

    // 0x1805dc6c8: xor rdi, r9
    rdi = t368;

    // 0x1805dc6cb: imul rdi, r8
    rdi = t369;

    // 0x1805dc6d9: mov r9, r10
    r9 = v8982;

    // 0x1805dc6dc: xor r9, r8
    r9 = t370;

    // 0x1805dc6df: imul r9, r8
    r9 = t371;

    // 0x1805dc6e3: mov rsi, r9
    rsi = v9065;

    // 0x1805dc6e6: shr rsi, 0x3c
    rsi = t372;

    // 0x1805dc6ea: mov rdx, r9
    rdx = v9065;

    // 0x1805dc6f0: shr rdx, cl
    rdx = t373;

    // 0x1805dc6f3: mov ecx, esi
    rcx = t374;

    // 0x1805dc6f5: shr rdx, cl
    rdx = t375;

    // 0x1805dc6f8: xor rdx, r9
    rdx = t376;

    // 0x1805dc6fb: imul rdx, r8
    rdx = t377;

    // 0x1805dc6ff: xor rdi, rdx
    rdi = t378;

    // 0x1805dc70c: xor r8, rdi
    r8 = t379;

    // 0x1805dc719: mov rbx, r10
    rbx = v8982;

    // 0x1805dc71c: mov r9, r10
    r9 = v8982;

    // 0x1805dc71f: xor r9, rdi
    r9 = t380;

    // 0x1805dc722: imul r9, rdi
    r9 = t381;

    // 0x1805dc726: mov rsi, r9
    rsi = v9139;

    // 0x1805dc729: shr rsi, 0x3c
    rsi = t382;

    // 0x1805dc72d: mov r10, r9
    r10 = v9139;

    // 0x1805dc733: shr r10, cl
    r10 = t383;

    // 0x1805dc736: mov ecx, esi
    rcx = t384;

    // 0x1805dc738: shr r10, cl
    r10 = t385;

    // 0x1805dc73b: xor r10, r9
    r10 = t386;

    // 0x1805dc73e: imul r10, rdi
    r10 = t387;

    // 0x1805dc742: xor r10, rdx
    r10 = t388;

    // 0x1805dc74f: xor rdi, r10
    rdi = t389;

    // 0x1805dc752: or rdi, r8
    rdi = t390;

    // 0x1805dc75f: mov r9, rbx
    r9 = v9128;

    // 0x1805dc762: xor r9, r8
    r9 = t391;

    // 0x1805dc765: imul r9, r8
    r9 = t392;

    // 0x1805dc769: mov rsi, r9
    rsi = v9218;

    // 0x1805dc76c: shr rsi, 0x3c
    rsi = t393;

    // 0x1805dc770: mov r10, r9
    r10 = v9218;

    // 0x1805dc776: shr r10, cl
    r10 = t394;

    // 0x1805dc779: mov ecx, esi
    rcx = t395;

    // 0x1805dc77b: shr r10, cl
    r10 = t396;

    // 0x1805dc77e: xor r10, r9
    r10 = t397;

    // 0x1805dc781: imul r10, r8
    r10 = t398;

    // 0x1805dc785: xor r10, rdx
    r10 = t399;

    // 0x1805dc792: xor rcx, r10
    rcx = t400;

    // 0x1805dc79c: sub r12, r14
    r12 = t401;

    // 0x1805dc79f: imul r12, qword ptr [rbp - 0x80]
    r12 = t402;

    // 0x1805dc7ab: neg r14
    r14 = t403;

    // 0x1805dc7ae: sub r14, r12
    r14 = t404;

    // 0x1805dc7b8: mov rdx, r13
    rdx = v8850;

    // 0x1805dc7c5: and rdx, r9
    rdx = t405;

    // 0x1805dc7c8: mov r8, qword ptr [rbp - 0x178]
    r8 = v6482;

    // 0x1805dc7d3: or rcx, rdi
    rcx = t406;

    // 0x1805dc7d6: not al
    rax = t407;

    // 0x1805dc7d8: setne sil
    rsi = t408;

    // 0x1805dc7dc: and sil, al
    rsi = t409;

    // 0x1805dc7df: mov bl, byte ptr [rbp - 1]
    rbx = t410;

    // 0x1805dc7e2: xor bl, sil
    rbx = t411;

    // 0x1805dc7e5: and bl, byte ptr [rbp - 0x30]
    rbx = t412;

    // 0x1805dc7e8: mov rax, qword ptr [rbp - 0x188]
    rax = v5816;

    // 0x1805dc7ef: lea rcx, [rax + r13]
    rcx = t413;

    // 0x1805dc7f3: sub rcx, r8
    rcx = t414;

    // 0x1805dc7f6: sub rax, r8
    rax = t415;

    // 0x1805dc7f9: mov r12, r13
    r12 = v8850;

    // 0x1805dc800: shr r12, 0x29
    r12 = t416;

    // 0x1805dc808: sub r12d, dword ptr [rbp - 0x94]
    r12 = t417;

    // 0x1805dc80f: add r12d, dword ptr [rbp - 0x134]
    r12 = t418;

    // 0x1805dc816: sub r12d, dword ptr [rbp - 0x148]
    r12 = t419;

    // 0x1805dc81d: sub r12d, dword ptr [rbp - 0x98]
    r12 = t420;

    // 0x1805dc824: add r12d, dword ptr [rbp - 0x12c]
    r12 = t421;

    // 0x1805dc82b: sub r12d, dword ptr [rbp - 0x9c]
    r12 = t422;

    // 0x1805dc832: add r12d, dword ptr [rbp - 0x130]
    r12 = t422;

    // 0x1805dc839: xor bl, sil
    rbx = t423;

    // 0x1805dc83c: xor bl, 1
    rbx = t424;

    // 0x1805dc83f: and rax, r9
    rax = t425;

    // 0x1805dc842: and rcx, r9
    rcx = t426;

    // 0x1805dc848: adc r12d, dword ptr [rbp - 0x180]
    r12 = t427;

    // 0x1805dc853: adc r12d, -1
    r12 = t428;

    // 0x1805dc857: sub r12d, dword ptr [rbp - 0x38]
    r12 = t429;

    // 0x1805dc85b: mov edi, r12d
    rdi = t429;

    // 0x1805dc85e: shl r12, 0x29
    r12 = t430;

    // 0x1805dc862: or r12, rcx
    r12 = t431;

    // 0x1805dc865: shr edi, 0x16
    rdi = t432;

    // 0x1805dc868: and edi, 1
    rdi = t433;

    // 0x1805dc86b: shr r13, 0x3f
    r13 = t434;

    // 0x1805dc86f: mov rax, qword ptr [rbp - 0x28]
    rax = v6577;

    // 0x1805dc873: xor al, r13b
    rax = t435;

    // 0x1805dc87a: mov edx, r13d
    rdx = t436;

    // 0x1805dc87d: xor dl, dil
    rdx = t437;

    // 0x1805dc880: and dl, al
    rdx = t438;

    // 0x1805dc88c: mov rsi, r12
    rsi = v9597;

    // 0x1805dc88f: xor rsi, r11
    rsi = t439;

    // 0x1805dc892: imul rsi, r11
    rsi = t440;

    // 0x1805dc896: mov r8, rsi
    r8 = v9675;

    // 0x1805dc899: shr r8, 0x3c
    r8 = t441;

    // 0x1805dc89d: mov rax, rsi
    rax = v9675;

    // 0x1805dc8a0: mov r14b, byte ptr [rbp - 0x60]
    r14 = t442;

    // 0x1805dc8a4: mov ecx, r14d
    rcx = t443;

    // 0x1805dc8a7: shr rax, cl
    rax = t444;

    // 0x1805dc8aa: mov ecx, r8d
    rcx = t445;

    // 0x1805dc8ad: shr rax, cl
    rax = t446;

    // 0x1805dc8b0: xor dl, dil
    rdx = t447;

    // 0x1805dc8bd: mov r8, r12
    r8 = v9597;

    // 0x1805dc8c0: xor r8, r9
    r8 = t448;

    // 0x1805dc8c3: imul r8, r9
    r8 = t449;

    // 0x1805dc8c7: mov r10, r8
    r10 = v9730;

    // 0x1805dc8ca: shr r10, 0x3c
    r10 = t450;

    // 0x1805dc8ce: mov rdi, r8
    rdi = v9730;

    // 0x1805dc8d1: mov ecx, r14d
    rcx = t451;

    // 0x1805dc8d4: shr rdi, cl
    rdi = t452;

    // 0x1805dc8d7: mov ecx, r10d
    rcx = t453;

    // 0x1805dc8da: shr rdi, cl
    rdi = t454;

    // 0x1805dc8dd: xor rax, rsi
    rax = t455;

    // 0x1805dc8e0: imul rax, r11
    rax = t456;

    // 0x1805dc8e4: xor rdi, r8
    rdi = t457;

    // 0x1805dc8e7: imul rdi, r9
    rdi = t458;

    // 0x1805dc8eb: xor rax, rdi
    rax = t459;

    // 0x1805dc8f8: mov r11, r12
    r11 = v9597;

    // 0x1805dc8fb: xor r11, r10
    r11 = t460;

    // 0x1805dc8fe: imul r11, r10
    r11 = t461;

    // 0x1805dc902: mov rsi, r11
    rsi = v9805;

    // 0x1805dc905: shr rsi, 0x3c
    rsi = t462;

    // 0x1805dc909: mov r8, r11
    r8 = v9805;

    // 0x1805dc90c: mov ecx, r14d
    rcx = t463;

    // 0x1805dc90f: shr r8, cl
    r8 = t464;

    // 0x1805dc912: mov ecx, esi
    rcx = t465;

    // 0x1805dc914: shr r8, cl
    r8 = t466;

    // 0x1805dc921: xor r9, rax
    r9 = t467;

    // 0x1805dc924: xor r8, r11
    r8 = t468;

    // 0x1805dc927: imul r8, r10
    r8 = t469;

    // 0x1805dc92b: xor r8, rdi
    r8 = t470;

    // 0x1805dc938: xor r12, rax
    r12 = t471;

    // 0x1805dc93b: imul r12, rax
    r12 = t472;

    // 0x1805dc93f: mov rsi, r12
    rsi = v9876;

    // 0x1805dc942: shr rsi, 0x3c
    rsi = t473;

    // 0x1805dc946: mov r10, r12
    r10 = v9876;

    // 0x1805dc949: mov ecx, r14d
    rcx = t474;

    // 0x1805dc94c: shr r10, cl
    r10 = t475;

    // 0x1805dc94f: mov ecx, esi
    rcx = t476;

    // 0x1805dc951: shr r10, cl
    r10 = t477;

    // 0x1805dc95e: xor rcx, r8
    rcx = t478;

    // 0x1805dc961: or rcx, r9
    rcx = t479;

    // 0x1805dc964: xor r10, r12
    r10 = t480;

    // 0x1805dc967: imul r10, rax
    r10 = t481;

    // 0x1805dc96b: xor r10, rdi
    r10 = t482;

    // 0x1805dc978: xor rax, r10
    rax = t483;

    // 0x1805dc97b: or rax, rcx
    rax = t484;

    // 0x1805dc97e: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v2673;

    // 0x1805dc985: mov rax, qword ptr [rbp - 0x58]
    rax = v7618;

    // 0x1805dc98d: mov rax, qword ptr [rbp - 0xf8]
    rax = v8079;

    // 0x1805dc999: not dl
    rdx = t485;

    // 0x1805dc99b: setne al
    rax = t486;

    // 0x1805dc99e: and al, dl
    rax = t487;

    // 0x1805dc9a0: xor r13b, al
    r13 = t488;

    // 0x1805dc9a3: and r13b, byte ptr [rbp - 0x28]
    r13 = t489;

    // 0x1805dc9a7: xor r13b, al
    r13 = t490;

    // 0x1805dc9aa: xor r13b, 1
    r13 = t491;

    // 0x1805dc9ae: or r13b, bl
    r13 = t492;

    // 0x1805dc9b1: movzx ecx, r13b
    rcx = t493;

    // 0x1805dc9b5: mov eax, ecx
    rax = t493;

    // 0x1805dc9b7: and eax, 1
    rax = t494;

    // 0x1805dc9ba: imul rax, qword ptr [rbp - 0x10]
    rax = t495;

    // 0x1805dc9bf: add rax, qword ptr [rbp - 0x50]
    rax = t496;

    // 0x1805dc9cd: lea rdx, [rax + r8]
    rdx = t497;

    // 0x1805dc9d1: mov rsi, rdx
    rsi = v10063;

    // 0x1805dc9d4: and edx, 1
    rdx = t498;

    // 0x1805dc9d7: mov rdi, rax
    rdi = v10053;

    // 0x1805dc9da: sub rax, rdx
    rax = t499;

    // 0x1805dc9dd: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6028;

    // 0x1805dc9e1: mov r9, qword ptr [rbp - 0x30]
    r9 = v9437;

    // 0x1805dc9e5: sub edx, r9d
    rdx = t500;

    // 0x1805dc9e8: add edx, dword ptr [rbp - 0x38]
    rdx = t501;

    // 0x1805dc9eb: and ecx, 1
    rcx = t502;

    // 0x1805dc9ee: imul ecx, edx
    rcx = t503;

    // 0x1805dc9f1: and rdi, r8
    rdi = t504;

    // 0x1805dc9f4: and rsi, r8
    rsi = t505;

    // 0x1805dc9fc: setne dl
    rdx = t506;

    // 0x1805dca02: adc ecx, r9d
    rcx = t507;

    // 0x1805dca05: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7859;

    // 0x1805dca11: add ecx, edx
    rcx = t508;

    // 0x1805dca13: and rax, r8
    rax = t509;

    // 0x1805dca1e: sbb edx, 0
    rdx = t510;

    // 0x1805dca21: add edx, ecx
    rdx = t511;

    // 0x1805dca23: shl rdx, 0x29
    rdx = t512;

    // 0x1805dca27: or rdx, rax
    rdx = t513;

    // 0x1805dca33: xor rax, 0xffffffffffffffc0
    rax = t514;

    // 0x1805dca37: add rax, 0x40
    rax = t515;

    // 0x1805dca3b: mov dl, byte ptr [rbp - 1]
    rdx = t516;

    // 0x1805dca3e: and dl, 1
    rdx = t517;

    // 0x1805dca41: lea ecx, [rax + rax]
    rcx = t518;

    // 0x1805dca44: or dl, cl
    rdx = t519;

    // 0x1805dca46: lea esi, [rax + 0x1f]
    rsi = t520;

    // 0x1805dca49: mov ebx, esi
    rbx = t520;

    // 0x1805dca4b: sub sil, dl
    rsi = t521;

    // 0x1805dca4e: sub dl, al
    rdx = t522;

    // 0x1805dca50: mov edi, eax
    rdi = t523;

    // 0x1805dca52: mov ecx, eax
    rcx = t524;

    // 0x1805dca54: and dil, 0x1f
    rdi = t525;

    // 0x1805dca58: inc dl
    rdx = t526;

    // 0x1805dca5a: and dl, 0x1f
    rdx = t527;

    // 0x1805dca5d: shr cl, 4
    rcx = t528;

    // 0x1805dca60: and cl, 3
    rcx = t529;

    // 0x1805dca63: shr eax, 5
    rax = t530;

    // 0x1805dca66: and bl, 0x1f
    rbx = t531;

    // 0x1805dca69: and sil, 0x1f
    rsi = t532;

    // 0x1805dca70: adc cl, 0
    rcx = t533;

    // 0x1805dca76: adc cl, 0xff
    rcx = t534;

    // 0x1805dca7c: sbb cl, al
    rcx = t535;

    // 0x1805dca7e: lea eax, [rcx - 1]
    rax = t536;

    // 0x1805dca81: or al, 1
    rax = t537;

    // 0x1805dca83: sub cl, al
    rcx = t538;

    // 0x1805dca85: shl cl, 5
    rcx = t539;

    // 0x1805dca88: or cl, dl
    rcx = t540;

    // 0x1805dca8a: mov rax, qword ptr [rbp - 0x18]
    rax = v8683;

    // 0x1805dca8e: shl rax, cl
    rax = t541;

    // 0x1805dca91: mov rsi, rax
    rsi = v10444;

    // 0x1805dca94: shr rsi, 0x28
    rsi = t542;

    // 0x1805dca98: mov ecx, esi
    rcx = t543;

    // 0x1805dca9a: and ecx, 0xfffff
    rcx = t544;

    // 0x1805dcaaa: and rdx, rax
    rdx = t545;

    // 0x1805dcab1: shr rdx, 0x27
    rdx = t546;

    // 0x1805dcab5: lea ecx, [rdx + rcx*2]
    rcx = t547;

    // 0x1805dcac2: and rdx, rax
    rdx = t548;

    // 0x1805dcac5: mov r11d, eax
    r11 = t549;

    // 0x1805dcac8: shr rax, 0x27
    rax = t550;

    // 0x1805dcacc: and eax, 0xe00000
    rax = t551;

    // 0x1805dcad1: or eax, ecx
    rax = t552;

    // 0x1805dcad3: and r11d, 0xfffff
    r11 = t553;

    // 0x1805dcada: lea ecx, [r11 + r11]
    rcx = t554;

    // 0x1805dcade: lea rdx, [rcx + rdx*2]
    rdx = t555;

    // 0x1805dcae5: adc eax, 0
    rax = t556;

    // 0x1805dcae8: mov r13, r12
    r13 = v9961;

    // 0x1805dcaf0: shl rax, 0x28
    rax = t557;

    // 0x1805dcaf4: or rax, rdx
    rax = t558;

    // 0x1805dcaf7: mov rdx, rax
    rdx = v10586;

    // 0x1805dcafa: mov cl, byte ptr [rbp - 0xa8]
    rcx = t559;

    // 0x1805dcb00: shr rdx, cl
    rdx = t560;

    // 0x1805dcb03: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9321;

    // 0x1805dcb0a: add rdx, rdi
    rdx = t561;

    // 0x1805dcb0d: add rdi, qword ptr [rbp - 0x1b0]
    rdi = t562;

    // 0x1805dcb14: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9298;

    // 0x1805dcb1b: add rcx, qword ptr [rbp - 0x108]
    rcx = t563;

    // 0x1805dcb22: mov r15, qword ptr [rbp - 0x90]
    r15 = v7327;

    // 0x1805dcb29: imul rdx, r15
    rdx = t564;

    // 0x1805dcb2d: sub rdi, rdx
    rdi = t565;

    // 0x1805dcb30: add rcx, rdx
    rcx = t566;

    // 0x1805dcb33: mov r12, qword ptr [rbp - 0xb8]
    r12 = v7654;

    // 0x1805dcb3a: imul rdi, r12
    rdi = v10638;

    // 0x1805dcb3e: add rcx, rdi
    rcx = t567;

    // 0x1805dcb52: mov r8, qword ptr [rbp - 0x48]
    r8 = v2844;

    // 0x1805dcb59: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3041;

    // 0x1805dcb60: sub rdx, rcx
    rdx = t568;

    // 0x1805dcb6d: add rdi, rdx
    rdi = t569;

    // 0x1805dcb70: imul rdi, qword ptr [rbp - 0x40]
    rdi = t570;

    // 0x1805dcb82: add rdx, rdi
    rdx = t571;

    // 0x1805dcb9f: and rcx, qword ptr [rbp - 0xb0]
    rcx = t572;

    // 0x1805dcbb0: mov r8, rax
    r8 = v10586;

    // 0x1805dcbb3: or r8, rdi
    r8 = t573;

    // 0x1805dcbb6: mov r9, rax
    r9 = v10586;

    // 0x1805dcbb9: add rax, rdi
    rax = t574;

    // 0x1805dcbbc: mov rdi, rax
    rdi = v10771;

    // 0x1805dcbbf: sub rax, r8
    rax = t575;

    // 0x1805dcbc2: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v3054;

    // 0x1805dcbc9: sub rcx, rbx
    rcx = t576;

    // 0x1805dcbcc: mov r14, qword ptr [rbp - 0x80]
    r14 = v5212;

    // 0x1805dcbd0: imul rcx, r14
    rcx = t577;

    // 0x1805dcbd4: add rbx, rcx
    rbx = t578;

    // 0x1805dcbe1: and r9, r8
    r9 = t579;

    // 0x1805dcbe4: and rdi, r8
    rdi = t580;

    // 0x1805dcbed: seta r10b
    r10 = t581;

    // 0x1805dcbf1: and rax, r8
    rax = t582;

    // 0x1805dcbf7: sbb r10d, 0
    r10 = t583;

    // 0x1805dcc02: shl r10, 0x29
    r10 = t584;

    // 0x1805dcc06: sub rax, rbx
    rax = t585;

    // 0x1805dcc09: add rax, r10
    rax = t586;

    // 0x1805dcc0c: imul rax, r15
    rax = t587;

    // 0x1805dcc10: add rbx, rax
    rbx = t588;

    // 0x1805dcc13: add rax, rcx
    rax = t589;

    // 0x1805dcc16: neg rax
    rax = t590;

    // 0x1805dcc19: mov cl, byte ptr [rbp - 0x68]
    rcx = t591;

    // 0x1805dcc1c: mov r8, qword ptr [rbp - 0x18]
    r8 = v8683;

    // 0x1805dcc20: shl r8, cl
    r8 = t592;

    // 0x1805dcc23: imul rax, r12
    rax = v10924;

    // 0x1805dcc27: add rax, rbx
    rax = t593;

    // 0x1805dcc2a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3067;

    // 0x1805dcc31: sub r8, rcx
    r8 = t594;

    // 0x1805dcc34: imul r8, r14
    r8 = t595;

    // 0x1805dcc38: add rcx, r8
    rcx = t596;

    // 0x1805dcc3b: mov r9, qword ptr [rbp - 0x10]
    r9 = v10473;

    // 0x1805dcc42: adc esi, 0
    rsi = t597;

    // 0x1805dcc4c: shl rsi, 0x28
    rsi = t598;

    // 0x1805dcc50: mov rax, r9
    rax = v10977;

    // 0x1805dcc53: sub rax, rcx
    rax = t599;

    // 0x1805dcc56: add rax, rsi
    rax = t600;

    // 0x1805dcc59: imul rax, r15
    rax = t601;

    // 0x1805dcc5d: add rcx, rax
    rcx = t602;

    // 0x1805dcc60: add rax, r8
    rax = t603;

    // 0x1805dcc63: neg rax
    rax = t604;

    // 0x1805dcc66: imul rax, r12
    rax = v11052;

    // 0x1805dcc6a: add rax, rcx
    rax = t605;

    // 0x1805dcc74: mov rcx, qword ptr [rbp - 0x198]
    rcx = v6127;

    // 0x1805dcc7b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8831;

    // 0x1805dcc82: sub rdx, rcx
    rdx = t606;

    // 0x1805dcc85: imul rdx, qword ptr [rbp - 0x190]
    rdx = t607;

    // 0x1805dcc8d: mov rax, qword ptr [rbp - 0x88]
    rax = v3093;

    // 0x1805dcc94: sub rcx, rax
    rcx = v11083;

    // 0x1805dcc97: add rdx, rcx
    rdx = t608;

    // 0x1805dcc9a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7347;

    // 0x1805dcca1: imul rdx, r9
    rdx = t609;

    // 0x1805dcca5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7490;

    // 0x1805dcca9: sub rcx, rax
    rcx = v11123;

    // 0x1805dccac: add rax, rdx
    rax = v11119;

    // 0x1805dccaf: sub rcx, rdx
    rcx = t610;

    // 0x1805dccb2: imul rcx, r12
    rcx = v11141;

    // 0x1805dccb6: add rcx, rax
    rcx = t611;

    // 0x1805dccb9: mov r8, rcx
    r8 = v11153;

    // 0x1805dccca: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3119;

    // 0x1805dccd1: sub rax, rdi
    rax = v11165;

    // 0x1805dccde: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3106;

    // 0x1805dcce5: sbb rcx, rsi
    rcx = v11182;

    // 0x1805dcd09: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7578;

    // 0x1805dcd24: add rdx, rdi
    rdx = v11172;

    // 0x1805dcd42: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4583;

    // 0x1805dcd49: imul r10, rsi
    r10 = v11287;

    // 0x1805dcd4d: mov rax, qword ptr [rbp - 0x150]
    rax = v2998;

    // 0x1805dcd54: add r10, rax
    r10 = 0xac092a5c3777b47b;

    // 0x1805dcd57: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4625;

    // 0x1805dcd5e: sub rax, rdx
    rax = t612;

    // 0x1805dcd6b: add rcx, rax
    rcx = t613;

    // 0x1805dcd6e: add rdx, qword ptr [rbp - 0x158]
    rdx = t614;

    // 0x1805dcd75: mov r8, rdx
    r8 = v11325;

    // 0x1805dcd8a: imul rdi, rsi
    rdi = v11339;

    // 0x1805dcd9b: imul rax, qword ptr [rbp - 0x70]
    rax = t615;

    // 0x1805dcda0: sub rdi, rax
    rdi = t616;

    // 0x1805dcdad: add rdx, rdi
    rdx = t617;

    // 0x1805dcdb0: imul rdx, r9
    rdx = t618;

    // 0x1805dcdb4: sub rdi, rdx
    rdi = t619;

    // 0x1805dcdc1: add rsi, rdi
    rsi = t620;

    // 0x1805dcdc4: mov r9, rdi
    r9 = v11387;

    // 0x1805dcdc7: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7393;

    // 0x1805dcdce: imul rsi, rdi
    rsi = v11397;

    // 0x1805dcdd2: imul rdi, rcx
    rdi = v11317;

    // 0x1805dcdd6: sub rcx, rdi
    rcx = t621;

    // 0x1805dcdd9: add r8, rdi
    r8 = t622;

    // 0x1805dcde6: add rdi, r8
    rdi = t623;

    // 0x1805dcde9: add rcx, 0x5c1e6
    rcx = t624;

    // 0x1805dcdf0: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7596;

    // 0x1805dcdfb: add rdi, rcx
    rdi = v11435;

    // 0x1805dce05: sub r9, rsi
    r9 = t625;

    // 0x1805dce12: add rcx, r9
    rcx = t626;

    // 0x1805dce15: imul rcx, r8
    rcx = 0x0;

    // 0x1805dce19: mov rdi, r10
    rdi = v11297;

    // 0x1805dce1c: add rdi, rax
    rdi = t627;

    // 0x1805dce1f: add rdi, rdx
    rdi = t628;

    // 0x1805dce22: add rdi, rsi
    rdi = t629;

    // 0x1805dce25: add rdi, rcx
    rdi = v11516;

    // 0x1805dce28: add rdi, qword ptr [rbp - 0x58]
    rdi = t630;

    // 0x1805dce36: add rax, rdi
    rax = t631;

    // 0x1805dce39: mov r12, r13
    r12 = v10566;

    // 0x1805dce43: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x18039f80e: mov rbp, qword ptr [r12 + 0x198]
    rbp = v11457;

    // 0x18039f816: mov rax, qword ptr [r12 + 0x78]
    rax = v8322;

    // 0x18040a868: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x18040a86d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t632;
    *(uint8_t*)0x7fff001fee4e = t633;
    *(uint8_t*)0x7fff001fee4d = t634;
    *(uint8_t*)0x7fff001fee4c = t635;
    *(uint8_t*)0x7fff001fee4b = t636;
    *(uint8_t*)0x7fff001fee4a = t637;
    *(uint8_t*)0x7fff001fee49 = t638;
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
    *(uint8_t*)0x7fff001fee7f = t639;
    *(uint8_t*)0x7fff001fee7e = t640;
    *(uint8_t*)0x7fff001fee7d = t641;
    *(uint8_t*)0x7fff001fee7c = t642;
    *(uint8_t*)0x7fff001fee7b = t643;
    *(uint8_t*)0x7fff001fee7a = t644;
    *(uint8_t*)0x7fff001fee79 = t645;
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
    *(uint8_t*)0x7fff001fee27 = t646;
    *(uint8_t*)0x7fff001fee26 = t647;
    *(uint8_t*)0x7fff001fee25 = t648;
    *(uint8_t*)0x7fff001fee24 = t649;
    *(uint8_t*)0x7fff001fee23 = t650;
    *(uint8_t*)0x7fff001fee22 = t651;
    *(uint8_t*)0x7fff001fee21 = t652;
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
    *(uint8_t*)0x7fff001feebf = t653;
    *(uint8_t*)0x7fff001feebe = t654;
    *(uint8_t*)0x7fff001feebd = t655;
    *(uint8_t*)0x7fff001feebc = t656;
    *(uint8_t*)0x7fff001feebb = t657;
    *(uint8_t*)0x7fff001feeba = t658;
    *(uint8_t*)0x7fff001feeb9 = t659;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t660;
    *(uint8_t*)0x7fff001feec6 = t661;
    *(uint8_t*)0x7fff001feec5 = t662;
    *(uint8_t*)0x7fff001feec4 = t663;
    *(uint8_t*)0x7fff001feec3 = t664;
    *(uint8_t*)0x7fff001feec2 = t665;
    *(uint8_t*)0x7fff001feec1 = t666;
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
    *(uint8_t*)0x7fff001feee7 = t667;
    *(uint8_t*)0x7fff001feee6 = t668;
    *(uint8_t*)0x7fff001feee5 = t669;
    *(uint8_t*)0x7fff001feee4 = t670;
    *(uint8_t*)0x7fff001feee3 = t671;
    *(uint8_t*)0x7fff001feee2 = t672;
    *(uint8_t*)0x7fff001feee1 = t673;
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
    *(uint8_t*)0x7fff001feeff = t674;
    *(uint8_t*)0x7fff001feefe = t675;
    *(uint8_t*)0x7fff001feefd = t676;
    *(uint8_t*)0x7fff001feefc = t677;
    *(uint8_t*)0x7fff001feefb = t678;
    *(uint8_t*)0x7fff001feefa = t679;
    *(uint8_t*)0x7fff001feef9 = t680;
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
    *(uint8_t*)0x7fff001fef0f = t681;
    *(uint8_t*)0x7fff001fef0e = t682;
    *(uint8_t*)0x7fff001fef0d = t683;
    *(uint8_t*)0x7fff001fef0c = t684;
    *(uint8_t*)0x7fff001fef0b = t685;
    *(uint8_t*)0x7fff001fef0a = t686;
    *(uint8_t*)0x7fff001fef09 = t687;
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
    *(uint8_t*)0x7fff001fef37 = t688;
    *(uint8_t*)0x7fff001fef36 = t689;
    *(uint8_t*)0x7fff001fef35 = t690;
    *(uint8_t*)0x7fff001fef34 = t691;
    *(uint8_t*)0x7fff001fef33 = t692;
    *(uint8_t*)0x7fff001fef32 = t693;
    *(uint8_t*)0x7fff001fef31 = t694;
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
    *(uint8_t*)0x7fff001fef67 = t695;
    *(uint8_t*)0x7fff001fef66 = t696;
    *(uint8_t*)0x7fff001fef65 = t697;
    *(uint8_t*)0x7fff001fef64 = t698;
    *(uint8_t*)0x7fff001fef63 = t699;
    *(uint8_t*)0x7fff001fef62 = t700;
    *(uint8_t*)0x7fff001fef61 = t701;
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
    *(uint8_t*)0x7fff001fef7f = t702;
    *(uint8_t*)0x7fff001fef7e = t703;
    *(uint8_t*)0x7fff001fef7d = t704;
    *(uint8_t*)0x7fff001fef7c = t705;
    *(uint8_t*)0x7fff001fef7b = t706;
    *(uint8_t*)0x7fff001fef7a = t707;
    *(uint8_t*)0x7fff001fef79 = t708;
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
    *(uint8_t*)0x7fff001fefbf = t709;
    *(uint8_t*)0x7fff001fefbe = t710;
    *(uint8_t*)0x7fff001fefbd = t711;
    *(uint8_t*)0x7fff001fefbc = t712;
    *(uint8_t*)0x7fff001fefbb = t713;
    *(uint8_t*)0x7fff001fefba = t714;
    *(uint8_t*)0x7fff001fefb9 = t715;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18040a877: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bd3641: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bd364f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180bd3664: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xe4;
    *(uint8_t*)0x7fff001fefe6 = 0x14;
    *(uint8_t*)0x7fff001fefe5 = 0x22;
    *(uint8_t*)0x7fff001fefe4 = 0x30;
    *(uint8_t*)0x7fff001fefe3 = 0xb6;
    *(uint8_t*)0x7fff001fefe2 = 0x34;
    *(uint8_t*)0x7fff001fefe1 = 0xba;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1805db37a: push rbp
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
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
    *(uint8_t*)0x7fff001fee1f = t716;
    *(uint8_t*)0x7fff001fee1e = t717;
    *(uint8_t*)0x7fff001fee1d = t718;
    *(uint8_t*)0x7fff001fee1c = t719;
    *(uint8_t*)0x7fff001fee1b = t720;
    *(uint8_t*)0x7fff001fee1a = t721;
    *(uint8_t*)0x7fff001fee19 = t722;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1805db39e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t723;
    *(uint8_t*)0x7fff001fed1e = t724;
    *(uint8_t*)0x7fff001fed1d = t725;
    *(uint8_t*)0x7fff001fed1c = t726;
    *(uint8_t*)0x7fff001fed1b = t727;
    *(uint8_t*)0x7fff001fed1a = t728;
    *(uint8_t*)0x7fff001fed19 = t729;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x1805db3b9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5681e1f7db8dadd2;

    // 0x1805db3bf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2863;

    // 0x1805db3d2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5681e1f7db8dadd1;

    // 0x1805db3da: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1805db3ec: cmp r8, rax
    *(bytes<0>*)<sym> = 0x992bdf19fd07615a;

    // 0x1805db3f5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2921;

    // 0x1805db405: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1aaf41774148d6b4;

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
    *(uint8_t*)0x7fff001feddf = t730;
    *(uint8_t*)0x7fff001fedde = t731;
    *(uint8_t*)0x7fff001feddd = t732;
    *(uint8_t*)0x7fff001feddc = t733;
    *(uint8_t*)0x7fff001feddb = t734;
    *(uint8_t*)0x7fff001fedda = t735;
    *(uint8_t*)0x7fff001fedd9 = t736;
    *(uint64_t*)0x7fff001fedd8 = v3015;

    // 0x1805db461: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t737;
    *(uint8_t*)0x7fff001fec86 = t738;
    *(uint8_t*)0x7fff001fec85 = t739;
    *(uint8_t*)0x7fff001fec84 = t740;
    *(uint8_t*)0x7fff001fec83 = t741;
    *(uint8_t*)0x7fff001fec82 = t742;
    *(uint8_t*)0x7fff001fec81 = t743;
    *(uint64_t*)0x7fff001fec80 = v3028;

    // 0x1805db470: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t744;
    *(uint8_t*)0x7fff001fed0e = t745;
    *(uint8_t*)0x7fff001fed0d = t746;
    *(uint8_t*)0x7fff001fed0c = t747;
    *(uint8_t*)0x7fff001fed0b = t748;
    *(uint8_t*)0x7fff001fed0a = t749;
    *(uint8_t*)0x7fff001fed09 = t750;
    *(uint64_t*)0x7fff001fed08 = v3041;

    // 0x1805db47f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t751;
    *(uint8_t*)0x7fff001fec7e = t752;
    *(uint8_t*)0x7fff001fec7d = t753;
    *(uint8_t*)0x7fff001fec7c = t754;
    *(uint8_t*)0x7fff001fec7b = t755;
    *(uint8_t*)0x7fff001fec7a = t756;
    *(uint8_t*)0x7fff001fec79 = t757;
    *(uint64_t*)0x7fff001fec78 = v3054;

    // 0x1805db48e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t758;
    *(uint8_t*)0x7fff001fed5e = t759;
    *(uint8_t*)0x7fff001fed5d = t760;
    *(uint8_t*)0x7fff001fed5c = t761;
    *(uint8_t*)0x7fff001fed5b = t762;
    *(uint8_t*)0x7fff001fed5a = t763;
    *(uint8_t*)0x7fff001fed59 = t764;
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x1805db49d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t765;
    *(uint8_t*)0x7fff001fed26 = t766;
    *(uint8_t*)0x7fff001fed25 = t767;
    *(uint8_t*)0x7fff001fed24 = t768;
    *(uint8_t*)0x7fff001fed23 = t769;
    *(uint8_t*)0x7fff001fed22 = t770;
    *(uint8_t*)0x7fff001fed21 = t771;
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
    *(uint8_t*)0x7fff001fedef = 0xe4;
    *(uint8_t*)0x7fff001fedee = 0x14;
    *(uint8_t*)0x7fff001feded = 0x22;
    *(uint8_t*)0x7fff001fedec = 0x30;
    *(uint8_t*)0x7fff001fedeb = 0xb6;
    *(uint8_t*)0x7fff001fedea = 0x34;
    *(uint8_t*)0x7fff001fede9 = 0xba;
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
    *(uint8_t*)0x7fff001fee2f = 0x6;

    // 0x1805db7bb: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4105;

    // 0x1805db807: cmp rdi, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = v4174;

    // 0x1805db85d: mov ecx, edx
    *(bytes<0>*)<sym> = t772;

    // 0x1805db86d: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4338;

    // 0x1805db89b: mov ecx, edx
    *(bytes<0>*)<sym> = t773;

    // 0x1805db8cd: mov ecx, edx
    *(bytes<0>*)<sym> = t774;

    // 0x1805db90f: mov ecx, edx
    *(bytes<0>*)<sym> = t775;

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
    *(uint8_t*)0x7fff001fec8f = t776;
    *(uint8_t*)0x7fff001fec8e = t777;
    *(uint8_t*)0x7fff001fec8d = t778;
    *(uint8_t*)0x7fff001fec8c = t779;
    *(uint8_t*)0x7fff001fec8b = t780;
    *(uint8_t*)0x7fff001fec8a = t781;
    *(uint8_t*)0x7fff001fec89 = t782;
    *(uint64_t*)0x7fff001fec88 = v4625;

    // 0x1805db9b4: mov ecx, edx
    *(bytes<0>*)<sym> = t783;

    // 0x1805db9d0: cmp r8, rax
    *(bytes<0>*)<sym> = t784;

    // 0x1805db9db: movzx eax, bl
    *(bytes<0>*)<sym> = t785;
    *(bytes<0>*)<sym> = t786;

    // 0x1805db9de: and ecx, eax
    *(bytes<0>*)<sym> = t787;

    // 0x1805db9e0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t788;
    *(uint8_t*)0x7fff001fedc6 = t789;
    *(uint8_t*)0x7fff001fedc5 = t790;
    *(uint8_t*)0x7fff001fedc4 = t791;
    *(uint8_t*)0x7fff001fedc3 = t792;
    *(uint8_t*)0x7fff001fedc2 = t793;
    *(uint8_t*)0x7fff001fedc1 = t794;
    *(uint64_t*)0x7fff001fedc0 = v4761;

    // 0x1805dba14: mov ecx, eax
    *(bytes<0>*)<sym> = t795;

    // 0x1805dba3f: mov ecx, eax
    *(bytes<0>*)<sym> = t796;

    // 0x1805dba78: mov ecx, eax
    *(bytes<0>*)<sym> = t797;

    // 0x1805dbab7: mov ecx, eax
    *(bytes<0>*)<sym> = t798;

    // 0x1805dbacf: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t799;
    *(uint8_t*)0x7fff001fecc6 = t800;
    *(uint8_t*)0x7fff001fecc5 = t801;
    *(uint8_t*)0x7fff001fecc4 = t802;
    *(uint8_t*)0x7fff001fecc3 = t803;
    *(uint8_t*)0x7fff001fecc2 = t804;
    *(uint8_t*)0x7fff001fecc1 = t805;
    *(uint64_t*)0x7fff001fecc0 = v5047;

    // 0x1805dbae5: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = t806;
    *(uint8_t*)0x7fff001fecce = t807;
    *(uint8_t*)0x7fff001feccd = t808;
    *(uint8_t*)0x7fff001feccc = t809;
    *(uint8_t*)0x7fff001feccb = t810;
    *(uint8_t*)0x7fff001fecca = t811;
    *(uint8_t*)0x7fff001fecc9 = t812;
    *(uint64_t*)0x7fff001fecc8 = v5085;

    // 0x1805dbaef: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t813;
    *(uint8_t*)0x7fff001fecd6 = t814;
    *(uint8_t*)0x7fff001fecd5 = t815;
    *(uint8_t*)0x7fff001fecd4 = t816;
    *(uint8_t*)0x7fff001fecd3 = t817;
    *(uint8_t*)0x7fff001fecd2 = t818;
    *(uint8_t*)0x7fff001fecd1 = t819;
    *(uint64_t*)0x7fff001fecd0 = v5100;

    // 0x1805dbb03: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t820;
    *(uint8_t*)0x7fff001fed46 = t821;
    *(uint8_t*)0x7fff001fed45 = t822;
    *(uint8_t*)0x7fff001fed44 = t823;
    *(uint8_t*)0x7fff001fed43 = t824;
    *(uint8_t*)0x7fff001fed42 = t825;
    *(uint8_t*)0x7fff001fed41 = t826;
    *(uint64_t*)0x7fff001fed40 = v5121;

    // 0x1805dbb1c: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = t827;

    // 0x1805dbb41: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5192;

    // 0x1805dbb48: and ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t828;

    // 0x1805dbb4e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t829;
    *(uint8_t*)0x7fff001fedb6 = t830;
    *(uint8_t*)0x7fff001fedb5 = t831;
    *(uint8_t*)0x7fff001fedb4 = t832;
    *(uint8_t*)0x7fff001fedb3 = t833;
    *(uint8_t*)0x7fff001fedb2 = t834;
    *(uint8_t*)0x7fff001fedb1 = t835;
    *(uint64_t*)0x7fff001fedb0 = v5212;

    // 0x1805dbb76: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t836;
    *(uint8_t*)0x7fff001fed86 = t837;
    *(uint8_t*)0x7fff001fed85 = t838;
    *(uint8_t*)0x7fff001fed84 = t839;
    *(uint8_t*)0x7fff001fed83 = t840;
    *(uint8_t*)0x7fff001fed82 = t841;
    *(uint8_t*)0x7fff001fed81 = t842;
    *(uint64_t*)0x7fff001fed80 = v5254;

    // 0x1805dbb85: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x35;
    *(uint8_t*)0x7fff001fed9d = 0xd4;
    *(uint8_t*)0x7fff001fed9c = 0xe5;
    *(uint32_t*)0x7fff001fed9c = 0x35d4e5;

    // 0x1805dbb8b: add r10d, eax
    *(bytes<0>*)<sym> = t843;

    // 0x1805dbba7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t844;
    *(uint8_t*)0x7fff001fecee = t845;
    *(uint8_t*)0x7fff001feced = t846;
    *(uint8_t*)0x7fff001fecec = t847;
    *(uint8_t*)0x7fff001feceb = t848;
    *(uint8_t*)0x7fff001fecea = t849;
    *(uint8_t*)0x7fff001fece9 = t850;
    *(uint64_t*)0x7fff001fece8 = v5326;

    // 0x1805dbbae: add r10d, eax
    *(bytes<0>*)<sym> = t851;

    // 0x1805dbbb1: mov ecx, eax
    *(bytes<0>*)<sym> = t852;

    // 0x1805dbbb3: or ecx, r11d
    *(bytes<0>*)<sym> = t853;

    // 0x1805dbbb6: sub r10d, ecx
    *(bytes<0>*)<sym> = t854;

    // 0x1805dbbd9: cmp rax, rcx
    *(bytes<0>*)<sym> = t855;

    // 0x1805dbbe4: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t856;
    *(uint32_t*)0x7fff001fed98 = t857;

    // 0x1805dbbea: add r10d, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1805dbc00: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x6b;
    *(uint8_t*)0x7fff001fedfe = 0xa9;
    *(uint8_t*)0x7fff001fedfd = 0xcb;
    *(uint8_t*)0x7fff001fedfc = 0xf8;
    *(uint64_t*)0x7fff001fedf8 = v5447;

    // 0x1805dbc10: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t859;
    *(uint8_t*)0x7fff001fee26 = t860;
    *(uint8_t*)0x7fff001fee25 = t861;
    *(uint8_t*)0x7fff001fee24 = t862;
    *(uint8_t*)0x7fff001fee23 = t863;
    *(uint8_t*)0x7fff001fee22 = t864;
    *(uint8_t*)0x7fff001fee21 = t865;
    *(uint64_t*)0x7fff001fee20 = v5470;

    // 0x1805dbc17: cmp rax, r8
    *(bytes<0>*)<sym> = t866;

    // 0x1805dbc22: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t867;
    *(uint32_t*)0x7fff001fed94 = t868;

    // 0x1805dbc28: add r10d, eax
    *(bytes<0>*)<sym> = t869;

    // 0x1805dbc34: cmp rax, rcx
    *(bytes<0>*)<sym> = t870;

    // 0x1805dbc3f: sub r10d, eax
    *(bytes<0>*)<sym> = t871;

    // 0x1805dbc4b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t872;
    *(uint8_t*)0x7fff001fee06 = t873;
    *(uint8_t*)0x7fff001fee05 = t874;
    *(uint8_t*)0x7fff001fee04 = t875;
    *(uint8_t*)0x7fff001fee03 = t876;
    *(uint8_t*)0x7fff001fee02 = t877;
    *(uint8_t*)0x7fff001fee01 = t878;
    *(uint64_t*)0x7fff001fee00 = v5579;

    // 0x1805dbc51: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805dbc5e: mov edx, r12d
    *(bytes<0>*)<sym> = t879;

    // 0x1805dbc61: mov dword ptr [rbp - 0x134], r13d
    *(uint8_t*)0x7fff001fecff = t880;
    *(uint8_t*)0x7fff001fecfe = t881;
    *(uint8_t*)0x7fff001fecfd = t882;
    *(uint8_t*)0x7fff001fecfc = t883;
    *(uint32_t*)0x7fff001fecfc = v5356;

    // 0x1805dbc68: sub edx, r13d
    *(bytes<0>*)<sym> = t884;

    // 0x1805dbc6b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t885;
    *(uint8_t*)0x7fff001fedbe = t886;
    *(uint8_t*)0x7fff001fedbd = t887;
    *(uint8_t*)0x7fff001fedbc = t888;
    *(uint8_t*)0x7fff001fedbb = t889;
    *(uint8_t*)0x7fff001fedba = t890;
    *(uint8_t*)0x7fff001fedb9 = t891;
    *(uint64_t*)0x7fff001fedb8 = v5627;

    // 0x1805dbc6f: add r11d, edx
    *(bytes<0>*)<sym> = t892;

    // 0x1805dbc72: mov r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t857;

    // 0x1805dbc79: add r11d, r9d
    *(bytes<0>*)<sym> = t893;

    // 0x1805dbc7c: sub r11d, eax
    *(bytes<0>*)<sym> = t894;

    // 0x1805dbc99: sub esi, r8d
    *(bytes<0>*)<sym> = t895;

    // 0x1805dbc9c: sub esi, r12d
    *(bytes<0>*)<sym> = t896;

    // 0x1805dbc9f: sub esi, r9d
    *(bytes<0>*)<sym> = t897;

    // 0x1805dbca5: add esi, eax
    *(bytes<0>*)<sym> = t898;

    // 0x1805dbca7: mov r9d, eax
    *(bytes<0>*)<sym> = t899;

    // 0x1805dbcaa: mov dword ptr [rbp - 0x12c], eax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = t900;
    *(uint32_t*)0x7fff001fed04 = t899;

    // 0x1805dbcb0: mov r15d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t868;

    // 0x1805dbcb7: sub esi, r15d
    *(bytes<0>*)<sym> = t901;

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
    *(uint64_t*)0x7fff001fed88 = v5564;

    // 0x1805dbcc9: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t902;
    *(uint8_t*)0x7fff001fed76 = t903;
    *(uint8_t*)0x7fff001fed75 = t904;
    *(uint8_t*)0x7fff001fed74 = t905;
    *(uint8_t*)0x7fff001fed73 = t906;
    *(uint8_t*)0x7fff001fed72 = t907;
    *(uint8_t*)0x7fff001fed71 = t908;
    *(uint64_t*)0x7fff001fed70 = v5691;

    // 0x1805dbcd4: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t909;
    *(uint8_t*)0x7fff001fecae = t910;
    *(uint8_t*)0x7fff001fecad = t911;
    *(uint8_t*)0x7fff001fecac = t912;
    *(uint8_t*)0x7fff001fecab = t913;
    *(uint8_t*)0x7fff001fecaa = t914;
    *(uint8_t*)0x7fff001feca9 = t915;
    *(uint64_t*)0x7fff001feca8 = v5816;

    // 0x1805dbcf3: cmp rax, 1
    *(bytes<0>*)<sym> = t916;

    // 0x1805dbcfb: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t917;
    *(uint8_t*)0x7fff001fedfa = t918;
    *(uint8_t*)0x7fff001fedf9 = t919;
    *(uint32_t*)0x7fff001fedf8 = v5770;

    // 0x1805dbcfe: adc esi, -1
    *(bytes<0>*)<sym> = t920;

    // 0x1805dbd01: cmp rdi, rax
    *(bytes<0>*)<sym> = t921;

    // 0x1805dbd04: adc esi, r11d
    *(bytes<0>*)<sym> = t922;

    // 0x1805dbd07: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5676;

    // 0x1805dbd2f: shr esi, 0x16
    *(bytes<0>*)<sym> = t923;

    // 0x1805dbd32: and esi, 1
    *(bytes<0>*)<sym> = t924;

    // 0x1805dbd42: add esi, r8d
    *(bytes<0>*)<sym> = t925;

    // 0x1805dbd45: add esi, r13d
    *(bytes<0>*)<sym> = t926;

    // 0x1805dbd48: add esi, r15d
    *(bytes<0>*)<sym> = t927;

    // 0x1805dbd4b: sub esi, r9d
    *(bytes<0>*)<sym> = t928;

    // 0x1805dbd53: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t929;
    *(uint8_t*)0x7fff001fedbe = t930;
    *(uint8_t*)0x7fff001fedbd = t931;
    *(uint8_t*)0x7fff001fedbc = t932;
    *(uint8_t*)0x7fff001fedbb = t933;
    *(uint8_t*)0x7fff001fedba = t934;
    *(uint8_t*)0x7fff001fedb9 = t935;
    *(uint64_t*)0x7fff001fedb8 = v6028;

    // 0x1805dbd84: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x1805dbd8a: mov ecx, edi
    *(bytes<0>*)<sym> = t937;

    // 0x1805dbdb7: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x1805dbdbd: mov ecx, edi
    *(bytes<0>*)<sym> = t938;

    // 0x1805dbde6: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t939;
    *(uint8_t*)0x7fff001fec9e = t940;
    *(uint8_t*)0x7fff001fec9d = t941;
    *(uint8_t*)0x7fff001fec9c = t942;
    *(uint8_t*)0x7fff001fec9b = t943;
    *(uint8_t*)0x7fff001fec9a = t944;
    *(uint8_t*)0x7fff001fec99 = t945;
    *(uint64_t*)0x7fff001fec98 = v6127;

    // 0x1805dbdfe: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x1805dbe04: mov ecx, edi
    *(bytes<0>*)<sym> = t946;

    // 0x1805dbe3e: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x1805dbe44: mov ecx, edi
    *(bytes<0>*)<sym> = t947;

    // 0x1805dbe70: mov ecx, edx
    *(bytes<0>*)<sym> = t948;

    // 0x1805dbe79: movzx edi, cl
    *(bytes<0>*)<sym> = t949;
    *(bytes<0>*)<sym> = t950;

    // 0x1805dbe7e: and eax, 1
    *(bytes<0>*)<sym> = t951;

    // 0x1805dbe81: imul eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t952;

    // 0x1805dbe87: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t953;
    *(uint8_t*)0x7fff001fedfa = t954;
    *(uint8_t*)0x7fff001fedf9 = t955;
    *(uint32_t*)0x7fff001fedf8 = v6420;

    // 0x1805dbeb9: and ecx, 1
    *(bytes<0>*)<sym> = t951;

    // 0x1805dbebc: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t956;
    *(uint8_t*)0x7fff001feca6 = t957;
    *(uint8_t*)0x7fff001feca5 = t958;
    *(uint8_t*)0x7fff001feca4 = t959;
    *(uint8_t*)0x7fff001feca3 = t960;
    *(uint8_t*)0x7fff001feca2 = t961;
    *(uint8_t*)0x7fff001feca1 = t962;
    *(uint64_t*)0x7fff001feca0 = v6464;

    // 0x1805dbec7: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t963;
    *(uint8_t*)0x7fff001fecbe = t964;
    *(uint8_t*)0x7fff001fecbd = t965;
    *(uint8_t*)0x7fff001fecbc = t966;
    *(uint8_t*)0x7fff001fecbb = t967;
    *(uint8_t*)0x7fff001fecba = t968;
    *(uint8_t*)0x7fff001fecb9 = t969;
    *(uint64_t*)0x7fff001fecb8 = v6482;

    // 0x1805dbede: cmp rcx, rax
    *(bytes<0>*)<sym> = t970;

    // 0x1805dbee1: adc r10d, esi
    *(bytes<0>*)<sym> = t971;

    // 0x1805dbef9: mov dword ptr [rax + r8], esi
    *(uint8_t*)0x7fff001fec5b = t972;
    *(uint8_t*)0x7fff001fec5a = t973;
    *(uint8_t*)0x7fff001fec59 = t974;
    *(uint32_t*)0x7fff001fec58 = t975;

    // 0x1805dbefd: mov eax, edx
    *(bytes<0>*)<sym> = t948;

    // 0x1805dbf12: shr esi, 0x16
    *(bytes<0>*)<sym> = t976;

    // 0x1805dbf15: and esi, 1
    *(bytes<0>*)<sym> = t977;

    // 0x1805dbf23: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t978;
    *(uint8_t*)0x7fff001fee06 = t979;
    *(uint8_t*)0x7fff001fee05 = t980;
    *(uint8_t*)0x7fff001fee04 = t981;
    *(uint8_t*)0x7fff001fee03 = t982;
    *(uint8_t*)0x7fff001fee02 = t983;
    *(uint8_t*)0x7fff001fee01 = t984;
    *(uint64_t*)0x7fff001fee00 = v6618;

    // 0x1805dbf27: mov r9d, ecx
    *(bytes<0>*)<sym> = t985;

    // 0x1805dbf2a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t986;
    *(uint8_t*)0x7fff001fee0e = t987;
    *(uint8_t*)0x7fff001fee0d = t988;
    *(uint8_t*)0x7fff001fee0c = t989;
    *(uint8_t*)0x7fff001fee0b = t990;
    *(uint8_t*)0x7fff001fee0a = t991;
    *(uint8_t*)0x7fff001fee09 = t992;
    *(uint64_t*)0x7fff001fee08 = v6577;

    // 0x1805dbf31: mov r12d, edi
    *(bytes<0>*)<sym> = t993;

    // 0x1805dbf58: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x1805dbf5e: mov ecx, edi
    *(bytes<0>*)<sym> = t994;

    // 0x1805dbf84: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x1805dbf8a: mov ecx, edi
    *(bytes<0>*)<sym> = t995;

    // 0x1805dbfbe: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x1805dbfc4: mov ecx, edi
    *(bytes<0>*)<sym> = t996;

    // 0x1805dbffb: mov ecx, r15d
    *(bytes<0>*)<sym> = t936;

    // 0x1805dc001: mov ecx, edi
    *(bytes<0>*)<sym> = t997;

    // 0x1805dc087: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fec5f = t998;
    *(uint8_t*)0x7fff001fec5e = t999;
    *(uint8_t*)0x7fff001fec5d = t1000;
    *(uint8_t*)0x7fff001fec5c = t1001;
    *(uint8_t*)0x7fff001fec5b = t1002;
    *(uint8_t*)0x7fff001fec5a = t1003;
    *(uint8_t*)0x7fff001fec59 = t1004;
    *(uint64_t*)0x7fff001fec58 = v7038;

    // 0x1805dc16e: movzx esi, al
    *(bytes<0>*)<sym> = t1005;
    *(bytes<0>*)<sym> = t1006;

    // 0x1805dc178: and eax, esi
    *(bytes<0>*)<sym> = t1007;

    // 0x1805dc17a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1008;
    *(uint8_t*)0x7fff001feda6 = t1009;
    *(uint8_t*)0x7fff001feda5 = t1010;
    *(uint8_t*)0x7fff001feda4 = t1011;
    *(uint8_t*)0x7fff001feda3 = t1012;
    *(uint8_t*)0x7fff001feda2 = t1013;
    *(uint8_t*)0x7fff001feda1 = t1014;
    *(uint64_t*)0x7fff001feda0 = v7327;

    // 0x1805dc196: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t1015;
    *(uint8_t*)0x7fff001fed76 = t1016;
    *(uint8_t*)0x7fff001fed75 = t1017;
    *(uint8_t*)0x7fff001fed74 = t1018;
    *(uint8_t*)0x7fff001fed73 = t1019;
    *(uint8_t*)0x7fff001fed72 = t1020;
    *(uint8_t*)0x7fff001fed71 = t1021;
    *(uint64_t*)0x7fff001fed70 = v7347;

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
    *(uint64_t*)0x7fff001fed68 = v7393;

    // 0x1805dc204: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805dc21d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7490;

    // 0x1805dc26b: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7578;

    // 0x1805dc275: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7596;

    // 0x1805dc283: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t1022;
    *(uint8_t*)0x7fff001fedde = t1023;
    *(uint8_t*)0x7fff001feddd = t1024;
    *(uint8_t*)0x7fff001feddc = t1025;
    *(uint8_t*)0x7fff001feddb = t1026;
    *(uint8_t*)0x7fff001fedda = t1027;
    *(uint8_t*)0x7fff001fedd9 = t1028;
    *(uint64_t*)0x7fff001fedd8 = v7618;

    // 0x1805dc287: sub qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t716;
    *(uint8_t*)0x7fff001fee1e = t717;
    *(uint8_t*)0x7fff001fee1d = t718;
    *(uint8_t*)0x7fff001fee1c = t719;
    *(uint8_t*)0x7fff001fee1b = t720;
    *(uint8_t*)0x7fff001fee1a = t721;
    *(uint8_t*)0x7fff001fee19 = t722;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1805dc28e: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7654;

    // 0x1805dc297: cmp qword ptr [rbp - 0x170], 0
    *(bytes<0>*)<sym> = v5047;

    // 0x1805dc2a2: mov ebx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t827;

    // 0x1805dc2a5: and ebx, eax
    *(bytes<0>*)<sym> = t1029;

    // 0x1805dc2b5: movzx eax, al
    *(bytes<0>*)<sym> = t1030;
    *(bytes<0>*)<sym> = t1031;

    // 0x1805dc2b8: and eax, ebx
    *(bytes<0>*)<sym> = t1032;

    // 0x1805dc2ba: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1033;
    *(uint8_t*)0x7fff001fedf6 = t1034;
    *(uint8_t*)0x7fff001fedf5 = t1035;
    *(uint8_t*)0x7fff001fedf4 = t1036;
    *(uint8_t*)0x7fff001fedf3 = t1037;
    *(uint8_t*)0x7fff001fedf2 = t1038;
    *(uint8_t*)0x7fff001fedf1 = t1039;
    *(uint64_t*)0x7fff001fedf0 = v7723;

    // 0x1805dc2fe: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t1040;
    *(uint8_t*)0x7fff001fede6 = t1041;
    *(uint8_t*)0x7fff001fede5 = t1042;
    *(uint8_t*)0x7fff001fede4 = t1043;
    *(uint8_t*)0x7fff001fede3 = t1044;
    *(uint8_t*)0x7fff001fede2 = t1045;
    *(uint8_t*)0x7fff001fede1 = t1046;
    *(uint64_t*)0x7fff001fede0 = v7780;

    // 0x1805dc32a: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t1047;
    *(uint8_t*)0x7fff001fed1e = t1048;
    *(uint8_t*)0x7fff001fed1d = t1049;
    *(uint8_t*)0x7fff001fed1c = t1050;
    *(uint8_t*)0x7fff001fed1b = t1051;
    *(uint8_t*)0x7fff001fed1a = t1052;
    *(uint8_t*)0x7fff001fed19 = t1053;
    *(uint64_t*)0x7fff001fed18 = v7859;

    // 0x1805dc3cc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1054;
    *(uint8_t*)0x7fff001fedf6 = t1055;
    *(uint8_t*)0x7fff001fedf5 = t1056;
    *(uint8_t*)0x7fff001fedf4 = t1057;
    *(uint8_t*)0x7fff001fedf3 = t1058;
    *(uint8_t*)0x7fff001fedf2 = t1059;
    *(uint8_t*)0x7fff001fedf1 = t1060;
    *(uint64_t*)0x7fff001fedf0 = v8055;

    // 0x1805dc3dc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1061;
    *(uint8_t*)0x7fff001fed3e = t1062;
    *(uint8_t*)0x7fff001fed3d = t1063;
    *(uint8_t*)0x7fff001fed3c = t1064;
    *(uint8_t*)0x7fff001fed3b = t1065;
    *(uint8_t*)0x7fff001fed3a = t1066;
    *(uint8_t*)0x7fff001fed39 = t1067;
    *(uint64_t*)0x7fff001fed38 = v8079;

    // 0x1805dc42a: cmp r11, r13
    *(bytes<0>*)<sym> = 0x1;

    // 0x1805dc436: cmp r14, r12
    *(bytes<0>*)<sym> = v8177;

    // 0x1805dc43e: cmp r14, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805dc563: cmp r9, rax
    *(bytes<0>*)<sym> = 0xce2f809e60f53f9f;

    // 0x1805dc5ab: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x23;
    *(uint8_t*)0x7fff001fee1e = 0x27;
    *(uint8_t*)0x7fff001fee1d = 0xfe;
    *(uint8_t*)0x7fff001fee1c = 0xc2;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1e;
    *(uint8_t*)0x7fff001fee19 = 0xa0;
    *(uint64_t*)0x7fff001fee18 = v8683;

    // 0x1805dc5cd: xor edx, 0x3f
    *(bytes<0>*)<sym> = t1068;

    // 0x1805dc5d0: imul eax, edx
    *(bytes<0>*)<sym> = t1069;

    // 0x1805dc5d8: add eax, edx
    *(bytes<0>*)<sym> = t1070;

    // 0x1805dc628: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x23;
    *(uint8_t*)0x7fff001fed26 = 0x28;
    *(uint8_t*)0x7fff001fed25 = 0x2;
    *(uint8_t*)0x7fff001fed24 = 0xd5;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xdf;
    *(uint8_t*)0x7fff001fed21 = 0x5f;
    *(uint64_t*)0x7fff001fed20 = v8831;

    // 0x1805dc641: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1071;
    *(uint8_t*)0x7fff001fee26 = t1072;
    *(uint8_t*)0x7fff001fee25 = t1073;
    *(uint8_t*)0x7fff001fee24 = t1074;
    *(uint8_t*)0x7fff001fee23 = t1075;
    *(uint8_t*)0x7fff001fee22 = t1076;
    *(uint8_t*)0x7fff001fee21 = t1077;
    *(uint64_t*)0x7fff001fee20 = v8864;

    // 0x1805dc670: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t1078;
    *(uint8_t*)0x7fff001fed86 = t1079;
    *(uint8_t*)0x7fff001fed85 = t1080;
    *(uint8_t*)0x7fff001fed84 = t1081;
    *(uint8_t*)0x7fff001fed83 = t1082;
    *(uint8_t*)0x7fff001fed82 = t1083;
    *(uint8_t*)0x7fff001fed81 = t1084;
    *(uint64_t*)0x7fff001fed80 = v8923;

    // 0x1805dc6bb: mov ecx, esi
    *(bytes<0>*)<sym> = t1085;

    // 0x1805dc6f3: mov ecx, esi
    *(bytes<0>*)<sym> = t1086;

    // 0x1805dc736: mov ecx, esi
    *(bytes<0>*)<sym> = t1087;

    // 0x1805dc779: mov ecx, esi
    *(bytes<0>*)<sym> = t1088;

    // 0x1805dc795: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t1089;
    *(uint8_t*)0x7fff001fed2e = t1090;
    *(uint8_t*)0x7fff001fed2d = t1091;
    *(uint8_t*)0x7fff001fed2c = t1092;
    *(uint8_t*)0x7fff001fed2b = t1093;
    *(uint8_t*)0x7fff001fed2a = t1094;
    *(uint8_t*)0x7fff001fed29 = t1095;
    *(uint64_t*)0x7fff001fed28 = v8812;

    // 0x1805dc7a4: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t1096;
    *(uint8_t*)0x7fff001fed36 = t1097;
    *(uint8_t*)0x7fff001fed35 = t1098;
    *(uint8_t*)0x7fff001fed34 = t1099;
    *(uint8_t*)0x7fff001fed33 = t1100;
    *(uint8_t*)0x7fff001fed32 = t1101;
    *(uint8_t*)0x7fff001fed31 = t1102;
    *(uint64_t*)0x7fff001fed30 = v9298;

    // 0x1805dc7b1: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t1103;
    *(uint8_t*)0x7fff001fed56 = t1104;
    *(uint8_t*)0x7fff001fed55 = t1105;
    *(uint8_t*)0x7fff001fed54 = t1106;
    *(uint8_t*)0x7fff001fed53 = t1107;
    *(uint8_t*)0x7fff001fed52 = t1108;
    *(uint8_t*)0x7fff001fed51 = t1109;
    *(uint64_t*)0x7fff001fed50 = v9321;

    // 0x1805dc7cf: add qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t1110;
    *(uint8_t*)0x7fff001fee26 = t1111;
    *(uint8_t*)0x7fff001fee25 = t1112;
    *(uint8_t*)0x7fff001fee24 = t1113;
    *(uint8_t*)0x7fff001fee23 = t1114;
    *(uint8_t*)0x7fff001fee22 = t1115;
    *(uint8_t*)0x7fff001fee21 = t1116;
    *(uint64_t*)0x7fff001fee20 = t1117;

    // 0x1805dc7fc: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t1118;
    *(uint8_t*)0x7fff001fede6 = t1119;
    *(uint8_t*)0x7fff001fede5 = t1120;
    *(uint8_t*)0x7fff001fede4 = t1121;
    *(uint8_t*)0x7fff001fede3 = t1122;
    *(uint8_t*)0x7fff001fede2 = t1123;
    *(uint8_t*)0x7fff001fede1 = t1124;
    *(uint64_t*)0x7fff001fede0 = v8850;

    // 0x1805dc804: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t1125;
    *(uint8_t*)0x7fff001fee06 = t1126;
    *(uint8_t*)0x7fff001fee05 = t1127;
    *(uint8_t*)0x7fff001fee04 = t1128;
    *(uint8_t*)0x7fff001fee03 = t1129;
    *(uint8_t*)0x7fff001fee02 = t1130;
    *(uint8_t*)0x7fff001fee01 = t1131;
    *(uint64_t*)0x7fff001fee00 = v9437;

    // 0x1805dc808: sub r12d, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t1132;

    // 0x1805dc80f: add r12d, dword ptr [rbp - 0x134]
    *(bytes<0>*)<sym> = t1133;

    // 0x1805dc816: sub r12d, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t1134;

    // 0x1805dc81d: sub r12d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1135;

    // 0x1805dc824: add r12d, dword ptr [rbp - 0x12c]
    *(bytes<0>*)<sym> = t1136;

    // 0x1805dc82b: sub r12d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t1137;

    // 0x1805dc845: cmp rcx, rdx
    *(bytes<0>*)<sym> = t1138;

    // 0x1805dc848: adc r12d, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t1139;

    // 0x1805dc84f: cmp rax, 1
    *(bytes<0>*)<sym> = t1140;

    // 0x1805dc853: adc r12d, -1
    *(bytes<0>*)<sym> = t1141;

    // 0x1805dc857: sub r12d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1142;

    // 0x1805dc865: shr edi, 0x16
    *(bytes<0>*)<sym> = t1143;

    // 0x1805dc868: and edi, 1
    *(bytes<0>*)<sym> = t1144;

    // 0x1805dc876: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t986;
    *(uint8_t*)0x7fff001fee0e = t987;
    *(uint8_t*)0x7fff001fee0d = t988;
    *(uint8_t*)0x7fff001fee0c = t989;
    *(uint8_t*)0x7fff001fee0b = t990;
    *(uint8_t*)0x7fff001fee0a = t991;
    *(uint8_t*)0x7fff001fee09 = t992;
    *(uint64_t*)0x7fff001fee08 = v9629;

    // 0x1805dc87a: mov edx, r13d
    *(bytes<0>*)<sym> = t1145;

    // 0x1805dc8a4: mov ecx, r14d
    *(bytes<0>*)<sym> = t1146;

    // 0x1805dc8aa: mov ecx, r8d
    *(bytes<0>*)<sym> = t1147;

    // 0x1805dc8d1: mov ecx, r14d
    *(bytes<0>*)<sym> = t1146;

    // 0x1805dc8d7: mov ecx, r10d
    *(bytes<0>*)<sym> = t1148;

    // 0x1805dc90c: mov ecx, r14d
    *(bytes<0>*)<sym> = t1146;

    // 0x1805dc912: mov ecx, esi
    *(bytes<0>*)<sym> = t1149;

    // 0x1805dc949: mov ecx, r14d
    *(bytes<0>*)<sym> = t1146;

    // 0x1805dc94f: mov ecx, esi
    *(bytes<0>*)<sym> = t1150;

    // 0x1805dc989: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1151;
    *(uint8_t*)0x7fff001fee46 = t1152;
    *(uint8_t*)0x7fff001fee45 = t1153;
    *(uint8_t*)0x7fff001fee44 = t1154;
    *(uint8_t*)0x7fff001fee43 = t1155;
    *(uint8_t*)0x7fff001fee42 = t1156;
    *(uint8_t*)0x7fff001fee41 = t1157;
    *(uint64_t*)0x7fff001fee40 = v9963;

    // 0x1805dc994: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1158;
    *(uint8_t*)0x7fff001fee4e = t1159;
    *(uint8_t*)0x7fff001fee4d = t1160;
    *(uint8_t*)0x7fff001fee4c = t1161;
    *(uint8_t*)0x7fff001fee4b = t1162;
    *(uint8_t*)0x7fff001fee4a = t1163;
    *(uint8_t*)0x7fff001fee49 = t1164;
    *(uint64_t*)0x7fff001fee48 = v9976;

    // 0x1805dc9b1: movzx ecx, r13b
    *(bytes<0>*)<sym> = t1165;
    *(bytes<0>*)<sym> = t1166;

    // 0x1805dc9b7: and eax, 1
    *(bytes<0>*)<sym> = t1167;

    // 0x1805dc9d4: and edx, 1
    *(bytes<0>*)<sym> = t1168;

    // 0x1805dc9e5: sub edx, r9d
    *(bytes<0>*)<sym> = t1169;

    // 0x1805dc9e8: add edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1170;

    // 0x1805dc9eb: and ecx, 1
    *(bytes<0>*)<sym> = t1167;

    // 0x1805dc9ee: imul ecx, edx
    *(bytes<0>*)<sym> = t1171;

    // 0x1805dc9f9: cmp rsi, r8
    *(bytes<0>*)<sym> = t1172;

    // 0x1805dc9ff: cmp rdi, rsi
    *(bytes<0>*)<sym> = t1173;

    // 0x1805dca02: adc ecx, r9d
    *(bytes<0>*)<sym> = t1174;

    // 0x1805dca0c: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t1175;
    *(uint8_t*)0x7fff001fee7e = t1176;
    *(uint8_t*)0x7fff001fee7d = t1177;
    *(uint8_t*)0x7fff001fee7c = t1178;
    *(uint8_t*)0x7fff001fee7b = t1179;
    *(uint8_t*)0x7fff001fee7a = t1180;
    *(uint8_t*)0x7fff001fee79 = t1181;
    *(uint64_t*)0x7fff001fee78 = v10168;

    // 0x1805dca11: add ecx, edx
    *(bytes<0>*)<sym> = t1182;

    // 0x1805dca16: cmp rdi, rax
    *(bytes<0>*)<sym> = t1183;

    // 0x1805dca1e: sbb edx, 0
    *(bytes<0>*)<sym> = t1184;

    // 0x1805dca21: add edx, ecx
    *(bytes<0>*)<sym> = t1185;

    // 0x1805dca41: lea ecx, [rax + rax]
    *(bytes<0>*)<sym> = t1186;

    // 0x1805dca46: lea esi, [rax + 0x1f]
    *(bytes<0>*)<sym> = t1187;

    // 0x1805dca50: mov edi, eax
    *(bytes<0>*)<sym> = t1188;

    // 0x1805dca52: mov ecx, eax
    *(bytes<0>*)<sym> = t1188;

    // 0x1805dca63: shr eax, 5
    *(bytes<0>*)<sym> = t1189;

    // 0x1805dca6d: cmp bl, sil
    *(bytes<0>*)<sym> = t1190;

    // 0x1805dca73: cmp dl, 1
    *(bytes<0>*)<sym> = t1191;

    // 0x1805dca79: cmp bl, dil
    *(bytes<0>*)<sym> = t1192;

    // 0x1805dca7e: lea eax, [rcx - 1]
    *(bytes<0>*)<sym> = t1193;

    // 0x1805dca98: mov ecx, esi
    *(bytes<0>*)<sym> = t1194;

    // 0x1805dca9a: and ecx, 0xfffff
    *(bytes<0>*)<sym> = t1195;

    // 0x1805dcaad: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1196;
    *(uint8_t*)0x7fff001fee26 = t1197;
    *(uint8_t*)0x7fff001fee25 = t1198;
    *(uint8_t*)0x7fff001fee24 = t1199;
    *(uint8_t*)0x7fff001fee23 = t1200;
    *(uint8_t*)0x7fff001fee22 = t1201;
    *(uint8_t*)0x7fff001fee21 = t1202;
    *(uint64_t*)0x7fff001fee20 = v10473;

    // 0x1805dcab5: lea ecx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t1203;

    // 0x1805dcac5: mov r11d, eax
    *(bytes<0>*)<sym> = t1204;

    // 0x1805dcacc: and eax, 0xe00000
    *(bytes<0>*)<sym> = t1205;

    // 0x1805dcad1: or eax, ecx
    *(bytes<0>*)<sym> = t1206;

    // 0x1805dcad3: and r11d, 0xfffff
    *(bytes<0>*)<sym> = t1207;

    // 0x1805dcada: lea ecx, [r11 + r11]
    *(bytes<0>*)<sym> = t1208;

    // 0x1805dcae2: cmp rdx, rcx
    *(bytes<0>*)<sym> = t1209;

    // 0x1805dcae5: adc eax, 0
    *(bytes<0>*)<sym> = t1210;

    // 0x1805dcaeb: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t1211;
    *(uint8_t*)0x7fff001feebe = t1212;
    *(uint8_t*)0x7fff001feebd = t1213;
    *(uint8_t*)0x7fff001feebc = t1214;
    *(uint8_t*)0x7fff001feebb = t1215;
    *(uint8_t*)0x7fff001feeba = t1216;
    *(uint8_t*)0x7fff001feeb9 = t1217;
    *(uint64_t*)0x7fff001feeb8 = v8322;

    // 0x1805dcb41: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1218;
    *(uint8_t*)0x7fff001feec6 = t1219;
    *(uint8_t*)0x7fff001feec5 = t1220;
    *(uint8_t*)0x7fff001feec4 = t1221;
    *(uint8_t*)0x7fff001feec3 = t1222;
    *(uint8_t*)0x7fff001feec2 = t1223;
    *(uint8_t*)0x7fff001feec1 = t1224;
    *(uint64_t*)0x7fff001feec0 = v10660;

    // 0x1805dcbea: cmp r9, rdi
    *(bytes<0>*)<sym> = t1225;

    // 0x1805dcbf4: cmp rdi, rax
    *(bytes<0>*)<sym> = t1226;

    // 0x1805dcbf7: sbb r10d, 0
    *(bytes<0>*)<sym> = t1227;

    // 0x1805dcbfb: mov qword ptr [r13 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t1228;
    *(uint8_t*)0x7fff001feefe = t1229;
    *(uint8_t*)0x7fff001feefd = t1230;
    *(uint8_t*)0x7fff001feefc = t1231;
    *(uint8_t*)0x7fff001feefb = t1232;
    *(uint8_t*)0x7fff001feefa = t1233;
    *(uint8_t*)0x7fff001feef9 = t1234;
    *(uint64_t*)0x7fff001feef8 = v10724;

    // 0x1805dcc3f: cmp r9, r11
    *(bytes<0>*)<sym> = t1235;

    // 0x1805dcc42: adc esi, 0
    *(bytes<0>*)<sym> = t1236;

    // 0x1805dcc45: mov qword ptr [r13 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1237;
    *(uint8_t*)0x7fff001fef0e = t1238;
    *(uint8_t*)0x7fff001fef0d = t1239;
    *(uint8_t*)0x7fff001fef0c = t1240;
    *(uint8_t*)0x7fff001fef0b = t1241;
    *(uint8_t*)0x7fff001fef0a = t1242;
    *(uint8_t*)0x7fff001fef09 = t1243;
    *(uint64_t*)0x7fff001fef08 = v10947;

    // 0x1805dcc6d: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1244;
    *(uint8_t*)0x7fff001fef66 = t1245;
    *(uint8_t*)0x7fff001fef65 = t1246;
    *(uint8_t*)0x7fff001fef64 = t1247;
    *(uint8_t*)0x7fff001fef63 = t1248;
    *(uint8_t*)0x7fff001fef62 = t1249;
    *(uint8_t*)0x7fff001fef61 = t1250;
    *(uint64_t*)0x7fff001fef60 = v11064;

    // 0x1805dcd02: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t1251;
    *(uint8_t*)0x7fff001fefb6 = t1252;
    *(uint8_t*)0x7fff001fefb5 = t1253;
    *(uint8_t*)0x7fff001fefb4 = t1254;
    *(uint8_t*)0x7fff001fefb3 = t1255;
    *(uint8_t*)0x7fff001fefb2 = t1256;
    *(uint8_t*)0x7fff001fefb1 = t1257;
    *(uint64_t*)0x7fff001fefb0 = v11161;

    // 0x1805dcd2a: mov qword ptr [r13 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v11257;

    // 0x1805dcd31: mov qword ptr [r13 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11249;

    // 0x1805dcdfe: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t1258;
    *(uint8_t*)0x7fff001fefde = t1259;
    *(uint8_t*)0x7fff001fefdd = t1260;
    *(uint8_t*)0x7fff001fefdc = t1261;
    *(uint8_t*)0x7fff001fefdb = t1262;
    *(uint8_t*)0x7fff001fefda = t1263;
    *(uint8_t*)0x7fff001fefd9 = t1264;
    *(uint64_t*)0x7fff001fefd8 = v11457;
```
