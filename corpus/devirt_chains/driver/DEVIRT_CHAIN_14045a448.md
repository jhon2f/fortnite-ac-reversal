# Devirtualized pseudocode — chain driver_14045a448

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045a448` |
| seed | `0x9941feea7b921126` |
| insns_emulated | `3907` |
| expected_insns | `1248` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2398a20ef73b57b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1177 |
| raw mem_writes | 6450 |
| stmts after lifting | 2517 |
| constant-only writes before fold | 1041 |
| constant-only writes after fold  | 1041 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 516 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xd2398a20ef73a131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2398a20ef73b57d
```

## CSE common sub-expressions

```
    t1 = (v3618 * v3605)
    t2 = zext<?>(v3635)
    t3 = zext<?>(v3638)
    t4 = (v3664 >> 0x1d)
    t5 = concat(0x0, (((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3714)
    t7 = (v3717 << 0x1d)
    t8 = (v3639 | v3727)
    t9 = zext<?>(v3741)
   t10 = (v3749 >> 0x3a)
   t11 = concat(0x0, extract<7:0>(v3751))
   t12 = concat(0x0, (((~(v3786) & ~(v3790)) == 1) ? 0x1 : 0x0))
   t13 = concat(extract<63:8>(v3715), ((v3872 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, ((((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0) & ((v3872 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, (((((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0) & ((v3872 == 1) ? 0x1 : 0x0)) | (((~(v3786) & ~(v3790)) == 1) ? 0x1 : 0x0)))
   t16 = concat(0x0, ((((((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0) & ((v3872 == 1) ? 0x1 : 0x0)) | (((~(v3786) & ~(v3790)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3751)))
   t17 = zext<?>(v3899)
   t18 = (v3900 << 0x3a)
   t19 = (v3734 & v3909)
   t20 = (v3911 | v3902)
   t21 = concat(extract<63:8>(v3715), 0x0)
   t22 = (v3965 - v3918)
   t23 = (v4043 * v3820)
   t24 = zext<?>(v4050)
   t25 = zext<?>(v4053)
   t26 = zext<?>(v4061)
   t27 = zext<?>(v4064)
   t28 = zext<?>(v4072)
   t29 = zext<?>(v4081)
   t30 = zext<?>(v4084)
   t31 = zext<?>(v4103)
   t32 = zext<?>(v4111)
   t33 = zext<?>(v4119)
   t34 = zext<?>(v4127)
   t35 = zext<?>(v4143)
   t36 = zext<?>(v4151)
   t37 = zext<?>(v4166)
   t38 = zext<?>(v4188)
   t39 = concat(0x0, (((~(v4205) & ~(v4209)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4213)
   t41 = zext<?>(v4216)
   t42 = zext<?>(v4226)
   t43 = zext<?>(v4236)
   t44 = zext<?>(v4244)
   t45 = zext<?>(v4252)
   t46 = zext<?>(v4260)
   t47 = zext<?>(v4270)
   t48 = concat(extract<63:16>(v4261), (extract<15:0>(v4260) + zext<?>(v4280)))
   t49 = zext<?>(v4294)
   t50 = zext<?>(v4304)
   t51 = zext<?>(v4312)
   t52 = zext<?>(v4320)
   t53 = zext<?>(v4331)
   t54 = zext<?>(v4339)
   t55 = zext<?>(v4347)
   t56 = concat(extract<63:8>(v4348), (extract<7:0>((extract<15:0>(v4260) + zext<?>(v4280))) >> 0x2))
   t57 = concat(extract<63:8>(v4321), ((v4362 == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, ((((~(v4205) & ~(v4209)) == 1) ? 0x1 : 0x0) & ((v4362 == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, (((((~(v4205) & ~(v4209)) == 1) ? 0x1 : 0x0) & ((v4362 == 1) ? 0x1 : 0x0)) + (extract<7:0>((extract<15:0>(v4260) + zext<?>(v4280))) >> 0x2)))
   t60 = zext<?>(v4382)
   t61 = zext<?>(v4385)
   t62 = zext<?>(v4393)
   t63 = zext<?>(v4401)
   t64 = (v4418 ^ v4416)
   t65 = (v4420 * v4416)
   t66 = (v4431 >> 0x3c)
   t67 = (v4457 >> 0x38)
   t68 = zext<?>(v4468)
   t69 = (v4461 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
   t70 = (v4471 ^ v4427)
   t71 = (v4478 * v4416)
   t72 = (v4491 ^ v4489)
   t73 = (v4493 * v4489)
   t74 = (v4504 >> 0x3c)
   t75 = (v4513 >> 0x38)
   t76 = zext<?>(v4524)
   t77 = (v4517 >> (zext<64>(extract<7:0>(v4506)) & 0x3f))
   t78 = (v4527 ^ v4500)
   t79 = (v4534 * v4489)
   t80 = (v4485 ^ v4541)
   t81 = (v4552 + v4545)
   t82 = (v4564 ^ v4562)
   t83 = (v4566 * v4562)
   t84 = (v4577 >> 0x3c)
   t85 = (v4586 >> 0x38)
   t86 = zext<?>(v4597)
   t87 = (v4590 >> (zext<64>(extract<7:0>(v4579)) & 0x3f))
   t88 = (v4600 ^ v4573)
   t89 = (v4607 * v4562)
   t90 = (v4614 ^ v4541)
   t91 = (v4625 ^ v4618)
   t92 = (v4636 ^ v4634)
   t93 = (v4649 * v4634)
   t94 = (v4660 >> 0x3c)
   t95 = (v4669 >> 0x38)
   t96 = zext<?>(v4680)
   t97 = (v4673 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t98 = (v4683 ^ v4656)
   t99 = (v4690 * v4634)
  t100 = (v4697 ^ v4541)
  t101 = (v4708 ^ v4701)
  t102 = (v4710 | v4627)
  t103 = concat(0x0, ((v4729 == 1) ? 0x1 : 0x0))
  t104 = (v4735 ^ v4733)
  t105 = (v4737 * v4733)
  t106 = (v4748 >> 0x3c)
  t107 = (v4757 >> 0x38)
  t108 = zext<?>(v4768)
  t109 = (v4761 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t110 = (v4771 ^ v4744)
  t111 = (v4778 * v4733)
  t112 = (v4785 ^ v4541)
  t113 = concat(0x0, ((v4811 == 1) ? 0x1 : 0x0))
  t114 = (v4817 ^ v4815)
  t115 = (v4819 * v4815)
  t116 = (v4830 >> 0x3c)
  t117 = (v4856 >> 0x20)
  t118 = zext<?>(v4867)
  t119 = (v4860 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
  t120 = zext<?>(v4877)
  t121 = (v4898 ^ v4896)
  t122 = (v4900 * v4896)
  t123 = (v4911 >> 0x3c)
  t124 = (v4920 >> 0x20)
  t125 = zext<?>(v4931)
  t126 = (v4924 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
  t127 = (v4870 ^ v4826)
  t128 = (v4941 * v4815)
  t129 = (v4934 ^ v4907)
  t130 = (v4952 * v4896)
  t131 = (v4959 ^ v4948)
  t132 = (v4972 ^ v4970)
  t133 = (v4974 * v4970)
  t134 = (v4985 >> 0x3c)
  t135 = (v4994 >> 0x20)
  t136 = zext<?>(v5005)
  t137 = (v4998 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
  t138 = (v5015 ^ v4963)
  t139 = (v5008 ^ v4981)
  t140 = (v5024 * v4970)
  t141 = (v5031 ^ v4948)
  t142 = (v5042 ^ v5035)
  t143 = (v4554 * v4878)
  t144 = (v5066 - v5051)
  t145 = (v5044 | v5017)
  t146 = concat(0x0, ((v5098 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (((v5098 == 1) ? 0x1 : 0x0) & 0x1))
  t148 = (v5111 ^ v5109)
  t149 = (v5124 * v5109)
  t150 = (v5135 >> 0x3c)
  t151 = (v5144 >> 0x20)
  t152 = zext<?>(v5155)
  t153 = (v5148 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
  t154 = (v5158 ^ v5131)
  t155 = (v5165 * v5109)
  t156 = (v5172 ^ v4948)
  t157 = concat(0x0, ((v5191 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v5198)
  t159 = zext<?>(v5201)
  t160 = (v5224 ^ v5222)
  t161 = (v5226 * v5222)
  t162 = (v5237 >> 0x3c)
  t163 = (v5246 >> 0x20)
  t164 = zext<?>(v5257)
  t165 = (v5250 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
  t166 = (v5260 ^ v5233)
  t167 = (v5267 * v5222)
  t168 = (v5274 ^ v4948)
  t169 = (v5089 + v5051)
  t170 = (v5278 - v5285)
  t171 = (v5301 + v5293)
  t172 = (v5311 * v3807)
  t173 = (v5319 ^ v5317)
  t174 = (v5321 * v5317)
  t175 = (v5332 >> 0x3c)
  t176 = (v5360 >> 0x38)
  t177 = zext<?>(v5371)
  t178 = (v5364 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
  t179 = (v5374 ^ v5328)
  t180 = (v5381 * v5317)
  t181 = (v5394 ^ v5392)
  t182 = (v5396 * v5392)
  t183 = (v5407 >> 0x3c)
  t184 = (v5416 >> 0x38)
  t185 = zext<?>(v5427)
  t186 = (v5420 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
  t187 = (v5430 ^ v5403)
  t188 = (v5437 * v5392)
  t189 = (v5388 ^ v5444)
  t190 = (v5455 ^ v5448)
  t191 = (v5479 ^ v5477)
  t192 = (v5481 * v5477)
  t193 = (v5492 >> 0x3c)
  t194 = (v5501 >> 0x38)
  t195 = zext<?>(v5512)
  t196 = (v5505 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
  t197 = (v5515 ^ v5488)
  t198 = (v5522 * v5477)
  t199 = (v5303 * v5209)
  t200 = (v5533 + v5285)
  t201 = -(v5561)
  t202 = (v5571 - v5559)
  t203 = (v5529 ^ v5444)
  t204 = (v5616 ^ v5609)
  t205 = concat(0x0, ((v5630 == 1) ? 0x1 : 0x0))
  t206 = (v5647 ^ v5645)
  t207 = (v5649 * v5645)
  t208 = (v5660 >> 0x3c)
  t209 = (v5669 >> 0x38)
  t210 = zext<?>(v5680)
  t211 = (v5673 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
  t212 = (v5683 ^ v5656)
  t213 = (v5690 * v5645)
  t214 = (v5697 ^ v5444)
  t215 = (v5708 ^ v5701)
  t216 = (v5625 | v5464)
  t217 = (v5728 | v5710)
  t218 = concat(extract<63:8>(v5656), ((v5740 == 0) ? 0x1 : 0x0))
  t219 = concat(extract<63:8>(v5656), 0x0)
  t220 = (v5751 * v3605)
  t221 = zext<?>(v5757)
  t222 = zext<?>(v5762)
  t223 = zext<?>(v5770)
  t224 = zext<?>(v5773)
  t225 = (v5781 >> 0x1d)
  t226 = zext<?>(v5790)
  t227 = zext<?>(v5793)
  t228 = (v5803 >> 0x1d)
  t229 = concat(0x0, (((~(v5821) & ~(v5825)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v5829)
  t231 = zext<?>(v5838)
  t232 = (v5839 << 0x1d)
  t233 = (v5774 | v5849)
  t234 = (v5753 >> 0x3a)
  t235 = (v5313 >> 0x3a)
  t236 = concat(extract<63:8>(v5870), (extract<7:0>(v5870) + extract<7:0>(v5863)))
  t237 = zext<?>(v5885)
  t238 = concat(extract<63:8>(v5863), (((~(v5895) & ~(v5899)) == 1) ? 0x1 : 0x0))
  t239 = concat(extract<63:8>(v5794), ((v5908 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, ((((~(v5821) & ~(v5825)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)))
  t241 = concat(0x0, (((((~(v5821) & ~(v5825)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5895) & ~(v5899)) == 1) ? 0x1 : 0x0)))
  t242 = concat(0x0, ((((((~(v5821) & ~(v5825)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5895) & ~(v5899)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5870) + extract<7:0>(v5863))))
  t243 = zext<?>(v5935)
  t244 = (v5936 << 0x3a)
  t245 = (v5947 & v5945)
  t246 = (v5949 | v5938)
  t247 = (v5965 ^ v5963)
  t248 = (v5969 * v5963)
  t249 = (v5980 >> 0x3c)
  t250 = (v5989 >> 0x38)
  t251 = zext<?>(v6000)
  t252 = (v5993 >> (zext<64>(extract<7:0>(v5982)) & 0x3f))
  t253 = (v6003 ^ v5976)
  t254 = (v6010 * v5963)
  t255 = (v6023 ^ v6021)
  t256 = (v6025 * v6021)
  t257 = (v6036 >> 0x3c)
  t258 = (v6045 >> 0x38)
  t259 = zext<?>(v6056)
  t260 = (v6049 >> (zext<64>(extract<7:0>(v6038)) & 0x3f))
  t261 = (v6059 ^ v6032)
  t262 = (v6066 * v6021)
  t263 = (v6017 ^ v6073)
  t264 = concat(0x0, ((v6099 == 0) ? 0x1 : 0x0))
  t265 = concat(extract<63:8>(v6077), ((v6099 == 1) ? 0x1 : 0x0))
  t266 = (v6118 ^ v6116)
  t267 = (v6120 * v6116)
  t268 = (v6131 >> 0x3c)
  t269 = (v6140 >> 0x38)
  t270 = zext<?>(v6151)
  t271 = (v6144 >> (zext<64>(extract<7:0>(v6133)) & 0x3f))
  t272 = (v6154 ^ v6127)
  t273 = (v6161 * v6116)
  t274 = concat(extract<63:8>(v6077), 0x0)
  t275 = (v6168 ^ v6073)
  t276 = concat(0x0, ((v6201 == 0) ? 0x1 : 0x0))
  t277 = concat(extract<63:8>(v5656), ((v6201 == 1) ? 0x1 : 0x0))
  t278 = (v6220 ^ v6218)
  t279 = (v6233 * v6218)
  t280 = (v6244 >> 0x3c)
  t281 = (v6253 >> 0x38)
  t282 = zext<?>(v6268)
  t283 = (v6261 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
  t284 = (v6271 ^ v6240)
  t285 = (v6278 * v6218)
  t286 = (v6285 ^ v6073)
  t287 = concat(0x0, ((v6325 == 0) ? 0x1 : 0x0))
  t288 = concat(0x0, ((v6325 == 1) ? 0x1 : 0x0))
  t289 = (v6346 ^ v6344)
  t290 = (v6348 * v6344)
  t291 = (v6359 >> 0x3c)
  t292 = (v6368 >> 0x38)
  t293 = zext<?>(v6379)
  t294 = (v6372 >> (zext<64>(extract<7:0>(v6361)) & 0x3f))
  t295 = (v6382 ^ v6355)
  t296 = (v6409 * v6344)
  t297 = (v6416 ^ v6073)
  t298 = (v6438 - v5559)
  t299 = (v6458 + v6450)
  t300 = (v6497 ^ v6493)
  t301 = (v6499 * v6493)
  t302 = (v6510 >> 0x3c)
  t303 = (v6538 >> 0xc)
  t304 = zext<?>(v6549)
  t305 = (v6542 >> (zext<64>(extract<7:0>(v6512)) & 0x3f))
  t306 = (v6559 + v6485)
  t307 = (v6571 ^ v6569)
  t308 = (v6573 * v6569)
  t309 = (v6584 >> 0x3c)
  t310 = (v6593 >> 0xc)
  t311 = zext<?>(v6604)
  t312 = (v6597 >> (zext<64>(extract<7:0>(v6586)) & 0x3f))
  t313 = (v6552 ^ v6506)
  t314 = (v6614 * v6493)
  t315 = (v6607 ^ v6580)
  t316 = (v6625 * v6569)
  t317 = (v6632 ^ v6621)
  t318 = (v6645 ^ v6643)
  t319 = (v6647 * v6643)
  t320 = (v6658 >> 0x3c)
  t321 = (v6667 >> 0xc)
  t322 = zext<?>(v6678)
  t323 = (v6671 >> (zext<64>(extract<7:0>(v6660)) & 0x3f))
  t324 = (v6688 ^ v6636)
  t325 = (v6681 ^ v6654)
  t326 = (v6697 * v6643)
  t327 = (v6704 ^ v6621)
  t328 = (v6715 ^ v6708)
  t329 = concat(extract<63:8>(v6506), 0x0)
  t330 = zext<?>(v6726)
  t331 = concat(extract<63:8>(v6727), 0x0)
  t332 = (v6717 | v6690)
  t333 = concat(extract<63:8>(v6727), ((v6758 == 1) ? 0x1 : 0x0))
  t334 = (v6764 ^ v6762)
  t335 = (v6766 * v6762)
  t336 = (v6777 >> 0x3c)
  t337 = (v6786 >> 0xc)
  t338 = zext<?>(v6797)
  t339 = (v6790 >> (zext<64>(extract<7:0>(v6779)) & 0x3f))
  t340 = (v6800 ^ v6773)
  t341 = (v6807 * v6762)
  t342 = (v6814 ^ v6621)
  t343 = concat(0x0, ((v6840 == 1) ? 0x1 : 0x0))
  t344 = (v6495 ^ v6857)
  t345 = (v6859 * v6857)
  t346 = (v6870 >> 0x3c)
  t347 = (v6879 >> 0xc)
  t348 = zext<?>(v6890)
  t349 = (v6883 >> (zext<64>(extract<7:0>(v6872)) & 0x3f))
  t350 = (v6893 ^ v6866)
  t351 = (v6900 * v6857)
  t352 = (v6907 ^ v6621)
  t353 = (v6929 - v5285)
  t354 = (v6931 - v6939)
  t355 = (v6973 + v6965)
  t356 = (v6983 + v3794)
  t357 = (v6985 + v6939)
  t358 = (v7009 + v7034)
  t359 = (v7069 * v7071)
  t360 = (v7089 * v7079)
  t361 = (v7103 - v7095)
  t362 = (v7091 + v7115)
  t363 = (v7079 - v7119)
  t364 = (v7073 - v7095)
  t365 = (v7135 - v7115)
  t366 = (v7115 + v7095)
  t367 = (v7172 * v7165)
  t368 = (v7143 - v7174)
  t369 = (v7127 - v7174)
  t370 = (v7151 + v7174)
  t371 = zext<?>(v7254)
  t372 = zext<?>(v7262)
  t373 = zext<?>(v7271)
  t374 = zext<?>(v7276)
  t375 = zext<?>(v7284)
  t376 = zext<?>(v7292)
  t377 = (v7087 | v7113)
  t378 = (v7324 | v7159)
  t379 = (v7331 * v7316)
  t380 = zext<?>(v7350)
  t381 = zext<?>(v7360)
  t382 = zext<?>(v7368)
  t383 = zext<?>(v7376)
  t384 = zext<?>(v7396)
  t385 = (v7423 << 0x1d)
  t386 = (v7361 | v7425)
  t387 = concat(extract<63:8>(v7425), (((~(v7441) & ~(v7445)) == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v7466)
  t389 = (v7467 << 0x3a)
  t390 = (v7432 & v7476)
  t391 = (v7478 | v7469)
  t392 = (v7492 * v7485)
  t393 = (v7494 - v7342)
  t394 = (v7316 - v7510)
  t395 = (v7526 * v7310)
  t396 = (v7532 - v7342)
  t397 = (v7528 - v7342)
  t398 = (v7652 | v5457)
  t399 = concat(0x0, ((v7659 == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v7665)
  t401 = (v7673 | v6203)
  t402 = (v7686 | v4878)
  t403 = (v7693 | v7700)
  t404 = (v7716 | v7666)
  t405 = (v7723 | v6101)
  t406 = (v7730 | v7675)
  t407 = (v7744 * v7737)
  t408 = (v7750 + v7746)
  t409 = (v7752 * v3833)
  t410 = (v7786 - v7779)
  t411 = (v7796 + v7788)
  t412 = (v7806 * v7798)
  t413 = (v7821 + v7815)
  t414 = (v7165 * v7891)
  t415 = (v7866 + v7899)
  t416 = -(v7909)
  t417 = (v7872 + v7929)
  t418 = (v7891 - v7929)
  t419 = (v8030 * v8026)
  t420 = (v8048 * v8028)
  t421 = (v8055 - v8044)
  t422 = (v8069 * v8061)
  t423 = (v8044 + v8071)
  t424 = (v8100 ^ v8096)
  t425 = (v8102 * v8096)
  t426 = (v8113 >> 0x3c)
  t427 = concat(extract<63:8>(v7700), 0xb8)
  t428 = zext<?>(v8126)
  t429 = (v8122 >> 0x38)
  t430 = zext<?>(v8136)
  t431 = (v8129 >> (zext<64>(extract<7:0>(v8115)) & 0x3f))
  t432 = (v8061 - v8071)
  t433 = (v8139 ^ v8109)
  t434 = (v8163 ^ v8161)
  t435 = (v8165 * v8161)
  t436 = (v8176 >> 0x3c)
  t437 = zext<?>(v8189)
  t438 = (v8185 >> 0x38)
  t439 = zext<?>(v8199)
  t440 = (v8192 >> (zext<64>(extract<7:0>(v8178)) & 0x3f))
  t441 = (v8154 * v8096)
  t442 = (v8202 ^ v8187)
  t443 = (v8213 * v8161)
  t444 = (v8220 ^ v8209)
  t445 = (v8231 ^ v8224)
  t446 = (v8240 + v8233)
  t447 = (v8250 * v8059)
  t448 = (v8252 + v8083)
  t449 = (v8264 + v8146)
  t450 = zext<?>(v8286)
  t451 = zext<?>(v8291)
  t452 = zext<?>(v8301)
  t453 = zext<?>(v8304)
  t454 = (v8312 >> 0x1d)
  t455 = zext<?>(v8321)
  t456 = zext<?>(v8324)
  t457 = concat(0x0, (((~(v8343) & ~(v8347)) == 1) ? 0x1 : 0x0))
  t458 = zext<?>(v8366)
  t459 = zext<?>(v8375)
  t460 = zext<?>(v8384)
  t461 = (v8376 << 0x1d)
  t462 = (v8305 | v8392)
  t463 = (v8242 >> 0x3a)
  t464 = concat(extract<63:8>(v8406), (extract<7:0>(v8406) + v3766))
  t465 = concat(extract<63:8>(v8483), (((~(v8423) & ~(v8427)) == 1) ? 0x1 : 0x0))
  t466 = concat(extract<63:8>(v7999), ((v8514 == 1) ? 0x1 : 0x0))
  t467 = concat(0x0, ((((~(v8343) & ~(v8347)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)))
  t468 = concat(0x0, (((((~(v8343) & ~(v8347)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8423) & ~(v8427)) == 1) ? 0x1 : 0x0)))
  t469 = concat(0x0, ((((((~(v8343) & ~(v8347)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8423) & ~(v8427)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8406) + v3766)))
  t470 = (v8399 & v8540)
  t471 = zext<?>(v8550)
  t472 = (v8551 << 0x3a)
  t473 = (v8542 | v8553)
  t474 = (v8567 * v8560)
  t475 = (v8032 - v8573)
  t476 = (v8583 + v8569)
  t477 = (v8621 * v3605)
  t478 = (v8623 - v8573)
  t479 = (v8706 + v6420)
  t480 = (v8754 + v8752)
  t481 = (v8813 * v8815)
  t482 = (v8821 * v8815)
  t483 = (v8827 + v8823)
  t484 = (v8823 - v8837)
  t485 = (v8849 + v8841)
  t486 = (v8851 * v5202)
  t487 = (v8841 - v8859)
  t488 = (v8871 + v8863)
  t489 = (v8873 + 0x9a61c)
  t490 = (v8901 + v8893)
  t491 = (v8923 + v8915)
  t492 = (v8945 + v8937)
  t493 = (v8817 + v3534)
  t494 = (v8959 + v8837)
  t495 = (v8967 + v8859)
  t496 = (v9015 + v9007)
  t497 = (v9017 + v8431)
  t498 = extract<63:56>(v2048)
  t499 = extract<55:48>(v2048)
  t500 = extract<47:40>(v2048)
  t501 = extract<39:32>(v2048)
  t502 = extract<31:24>(v2048)
  t503 = extract<23:16>(v2048)
  t504 = extract<15:8>(v2048)
  t505 = extract<63:56>(v2050)
  t506 = extract<55:48>(v2050)
  t507 = extract<47:40>(v2050)
  t508 = extract<39:32>(v2050)
  t509 = extract<31:24>(v2050)
  t510 = extract<23:16>(v2050)
  t511 = extract<15:8>(v2050)
  t512 = extract<63:56>(v2054)
  t513 = extract<55:48>(v2054)
  t514 = extract<47:40>(v2054)
  t515 = extract<39:32>(v2054)
  t516 = extract<31:24>(v2054)
  t517 = extract<23:16>(v2054)
  t518 = extract<15:8>(v2054)
  t519 = extract<63:56>(v2058)
  t520 = extract<55:48>(v2058)
  t521 = extract<47:40>(v2058)
  t522 = extract<39:32>(v2058)
  t523 = extract<31:24>(v2058)
  t524 = extract<23:16>(v2058)
  t525 = extract<15:8>(v2058)
  t526 = extract<63:56>(v2056)
  t527 = extract<55:48>(v2056)
  t528 = extract<47:40>(v2056)
  t529 = extract<39:32>(v2056)
  t530 = extract<31:24>(v2056)
  t531 = extract<23:16>(v2056)
  t532 = extract<15:8>(v2056)
  t533 = extract<63:56>(v2051)
  t534 = extract<55:48>(v2051)
  t535 = extract<47:40>(v2051)
  t536 = extract<39:32>(v2051)
  t537 = extract<31:24>(v2051)
  t538 = extract<23:16>(v2051)
  t539 = extract<15:8>(v2051)
  t540 = extract<63:56>(v2053)
  t541 = extract<55:48>(v2053)
  t542 = extract<47:40>(v2053)
  t543 = extract<39:32>(v2053)
  t544 = extract<31:24>(v2053)
  t545 = extract<23:16>(v2053)
  t546 = extract<15:8>(v2053)
  t547 = extract<63:56>(v2055)
  t548 = extract<55:48>(v2055)
  t549 = extract<47:40>(v2055)
  t550 = extract<39:32>(v2055)
  t551 = extract<31:24>(v2055)
  t552 = extract<23:16>(v2055)
  t553 = extract<15:8>(v2055)
  t554 = extract<63:56>(v2057)
  t555 = extract<55:48>(v2057)
  t556 = extract<47:40>(v2057)
  t557 = extract<39:32>(v2057)
  t558 = extract<31:24>(v2057)
  t559 = extract<23:16>(v2057)
  t560 = extract<15:8>(v2057)
  t561 = extract<63:56>(v2403)
  t562 = extract<55:48>(v2403)
  t563 = extract<47:40>(v2403)
  t564 = extract<39:32>(v2403)
  t565 = extract<31:24>(v2403)
  t566 = extract<23:16>(v2403)
  t567 = extract<15:8>(v2403)
  t568 = extract<63:56>(v2059)
  t569 = extract<55:48>(v2059)
  t570 = extract<47:40>(v2059)
  t571 = extract<39:32>(v2059)
  t572 = extract<31:24>(v2059)
  t573 = extract<23:16>(v2059)
  t574 = extract<15:8>(v2059)
  t575 = extract<63:56>(v2049)
  t576 = extract<55:48>(v2049)
  t577 = extract<47:40>(v2049)
  t578 = extract<39:32>(v2049)
  t579 = extract<31:24>(v2049)
  t580 = extract<23:16>(v2049)
  t581 = extract<15:8>(v2049)
  t582 = extract<63:56>(v3605)
  t583 = extract<55:48>(v3605)
  t584 = extract<47:40>(v3605)
  t585 = extract<39:32>(v3605)
  t586 = extract<31:24>(v3605)
  t587 = extract<23:16>(v3605)
  t588 = extract<15:8>(v3605)
  t589 = extract<31:0>(v3620)
  t590 = (v3635 & 0x1fffffff)
  t591 = extract<63:56>(v3620)
  t592 = extract<55:48>(v3620)
  t593 = extract<47:40>(v3620)
  t594 = extract<39:32>(v3620)
  t595 = extract<31:24>(v3620)
  t596 = extract<23:16>(v3620)
  t597 = extract<15:8>(v3620)
  t598 = extract<63:56>(v3679)
  t599 = extract<55:48>(v3679)
  t600 = extract<47:40>(v3679)
  t601 = extract<39:32>(v3679)
  t602 = extract<31:24>(v3679)
  t603 = extract<23:16>(v3679)
  t604 = extract<15:8>(v3679)
  t605 = -(v3638)
  t606 = extract<31:0>((v3712 + v3679))
  t607 = (v3714 & 0x1fffffff)
  t608 = extract<63:56>(v3751)
  t609 = extract<55:48>(v3751)
  t610 = extract<47:40>(v3751)
  t611 = extract<39:32>(v3751)
  t612 = extract<31:24>(v3751)
  t613 = extract<23:16>(v3751)
  t614 = extract<15:8>(v3751)
  t615 = -(v3741)
  t616 = extract<63:56>(v3807)
  t617 = extract<55:48>(v3807)
  t618 = extract<47:40>(v3807)
  t619 = extract<39:32>(v3807)
  t620 = extract<31:24>(v3807)
  t621 = extract<23:16>(v3807)
  t622 = extract<15:8>(v3807)
  t623 = extract<63:56>(v3820)
  t624 = extract<55:48>(v3820)
  t625 = extract<47:40>(v3820)
  t626 = extract<39:32>(v3820)
  t627 = extract<31:24>(v3820)
  t628 = extract<23:16>(v3820)
  t629 = extract<15:8>(v3820)
  t630 = extract<63:56>(v3837)
  t631 = extract<55:48>(v3837)
  t632 = extract<47:40>(v3837)
  t633 = extract<39:32>(v3837)
  t634 = extract<31:24>(v3837)
  t635 = extract<23:16>(v3837)
  t636 = extract<15:8>(v3837)
  t637 = ((((((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0) & ((v3872 == 1) ? 0x1 : 0x0)) | (((~(v3786) & ~(v3790)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3751))
  t638 = zext<?>(v3898)
  t639 = extract<15:0>(v4045)
  t640 = zext<?>(v4049)
  t641 = (v4050 >> 0x4)
  t642 = extract<31:0>(v4045)
  t643 = (v4061 >> 0xc)
  t644 = (v4064 << 0x8)
  t645 = extract<7:0>(v4053)
  t646 = zext<?>(v4080)
  t647 = (v4081 | v4072)
  t648 = extract<63:56>(v4085)
  t649 = extract<55:48>(v4085)
  t650 = extract<47:40>(v4085)
  t651 = extract<39:32>(v4085)
  t652 = extract<31:24>(v4084)
  t653 = extract<23:16>(v4084)
  t654 = extract<15:8>(v4084)
  t655 = (v4072 & 0xf00)
  t656 = (v4084 & 0xfff)
  t657 = (v4053 << 0xc)
  t658 = extract<63:56>(v4045)
  t659 = extract<55:48>(v4045)
  t660 = extract<47:40>(v4045)
  t661 = extract<39:32>(v4045)
  t662 = extract<31:24>(v4045)
  t663 = extract<23:16>(v4045)
  t664 = extract<15:8>(v4045)
  t665 = (v4127 & 0xf)
  t666 = (v4143 << 0x8)
  t667 = extract<31:24>(v4151)
  t668 = extract<23:16>(v4151)
  t669 = extract<15:8>(v4151)
  t670 = extract<7:0>(v4151)
  t671 = (v4119 | v4151)
  t672 = (v4166 & 0x1fff)
  t673 = -(extract<15:0>(v4188))
  t674 = extract<31:0>(v4130)
  t675 = (v4213 >> 0x10)
  t676 = (v4216 & 0xfc)
  t677 = (v4216 & 0xff00)
  t678 = (v4236 | v4226)
  t679 = (v4216 & 0x3)
  t680 = (v4244 | v4252)
  t681 = (v4111 >> 0x1)
  t682 = (extract<15:0>(v4111) - extract<15:0>(v4103))
  t683 = extract<31:0>(v4286)
  t684 = extract<31:24>(v4260)
  t685 = extract<23:16>(v4260)
  t686 = extract<15:8>((extract<15:0>(v4260) + zext<?>(v4280)))
  t687 = extract<7:0>((extract<15:0>(v4260) + zext<?>(v4280)))
  t688 = (v4294 << 0xb)
  t689 = (v4304 | v4270)
  t690 = (v4312 + extract<31:0>(v4211))
  t691 = (v4320 << 0xd)
  t692 = (v4331 | v4188)
  t693 = (v4320 & 0x1fff)
  t694 = (((((~(v4205) & ~(v4209)) == 1) ? 0x1 : 0x0) & ((v4362 == 1) ? 0x1 : 0x0)) + (extract<7:0>((extract<15:0>(v4260) + zext<?>(v4280))) >> 0x2))
  t695 = zext<?>(v4381)
  t696 = (v4382 << 0x1a)
  t697 = (v4339 & 0x3ffffff)
  t698 = (v4393 | v4385)
  t699 = extract<31:24>(v4401)
  t700 = extract<23:16>(v4401)
  t701 = extract<15:8>(v4401)
  t702 = extract<7:0>(v4401)
  t703 = extract<31:0>(v4433)
  t704 = extract<31:0>(v4506)
  t705 = extract<31:0>(v4579)
  t706 = extract<63:56>(v3835)
  t707 = extract<55:48>(v3835)
  t708 = extract<47:40>(v3835)
  t709 = extract<39:32>(v3835)
  t710 = extract<31:24>(v3835)
  t711 = extract<23:16>(v3835)
  t712 = extract<15:8>(v3835)
  t713 = extract<31:0>(v4662)
  t714 = extract<31:0>(v4750)
  t715 = (v4789 - v4796)
  t716 = extract<31:0>(v4832)
  t717 = (extract<31:0>(v4813) & extract<31:0>(v4731))
  t718 = extract<63:56>(v4878)
  t719 = extract<55:48>(v4878)
  t720 = extract<47:40>(v4878)
  t721 = extract<39:32>(v4878)
  t722 = extract<31:24>(v4877)
  t723 = extract<23:16>(v4877)
  t724 = extract<15:8>(v4877)
  t725 = extract<31:0>(v4913)
  t726 = extract<31:0>(v4987)
  t727 = extract<63:56>(v3833)
  t728 = extract<55:48>(v3833)
  t729 = extract<47:40>(v3833)
  t730 = extract<39:32>(v3833)
  t731 = extract<31:24>(v3833)
  t732 = extract<23:16>(v3833)
  t733 = extract<15:8>(v3833)
  t734 = extract<31:0>(v5137)
  t735 = (v5176 - v5183)
  t736 = (((v5098 == 1) ? 0x1 : 0x0) & 0x1)
  t737 = zext<?>(v5197)
  t738 = (extract<31:0>(v5195) & v5198)
  t739 = extract<63:56>(v5202)
  t740 = extract<55:48>(v5202)
  t741 = extract<47:40>(v5202)
  t742 = extract<39:32>(v5202)
  t743 = extract<31:24>(v5201)
  t744 = extract<23:16>(v5201)
  t745 = extract<15:8>(v5201)
  t746 = extract<31:0>(v5239)
  t747 = extract<31:0>(v5334)
  t748 = extract<31:0>(v5409)
  t749 = extract<63:56>(v5457)
  t750 = extract<55:48>(v5457)
  t751 = extract<47:40>(v5457)
  t752 = extract<39:32>(v5457)
  t753 = extract<31:24>(v5457)
  t754 = extract<23:16>(v5457)
  t755 = extract<15:8>(v5457)
  t756 = extract<31:0>(v5494)
  t757 = extract<63:56>(v5533)
  t758 = extract<55:48>(v5533)
  t759 = extract<47:40>(v5533)
  t760 = extract<39:32>(v5533)
  t761 = extract<31:24>(v5533)
  t762 = extract<23:16>(v5533)
  t763 = extract<15:8>(v5533)
  t764 = extract<31:0>(v5662)
  t765 = extract<63:56>(v5710)
  t766 = extract<55:48>(v5710)
  t767 = extract<47:40>(v5710)
  t768 = extract<39:32>(v5710)
  t769 = extract<31:24>(v5710)
  t770 = extract<23:16>(v5710)
  t771 = extract<15:8>(v5710)
  t772 = extract<31:0>(v5313)
  t773 = (v5757 & 0x1fffffff)
  t774 = extract<31:0>((v5753 + v5313))
  t775 = (v5770 & 0x1fffffff)
  t776 = extract<31:0>(v5783)
  t777 = (v5790 & 0x1fffffff)
  t778 = (v5762 - v5773)
  t779 = (extract<31:0>(v5805) + extract<31:0>(v5827))
  t780 = (extract<31:0>(v5783) + v5829)
  t781 = (v5838 & 0x1fffffff)
  t782 = (v5793 - v5885)
  t783 = (v5829 & 0x1fffffff)
  t784 = ((((((~(v5821) & ~(v5825)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5895) & ~(v5899)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5870) + extract<7:0>(v5863)))
  t785 = zext<?>(v5934)
  t786 = extract<31:0>(v5982)
  t787 = extract<31:0>(v6038)
  t788 = (v6077 - v6084)
  t789 = extract<31:0>(v6133)
  t790 = (v6179 - v6186)
  t791 = extract<63:56>(v5967)
  t792 = extract<55:48>(v5967)
  t793 = extract<47:40>(v5967)
  t794 = extract<39:32>(v5967)
  t795 = extract<31:24>(v5967)
  t796 = extract<23:16>(v5967)
  t797 = extract<15:8>(v5967)
  t798 = extract<31:0>(v6246)
  t799 = (v6296 - v6303)
  t800 = extract<31:0>(v6361)
  t801 = extract<63:56>(v6420)
  t802 = extract<55:48>(v6420)
  t803 = extract<47:40>(v6420)
  t804 = extract<39:32>(v6420)
  t805 = extract<31:24>(v6420)
  t806 = extract<23:16>(v6420)
  t807 = extract<15:8>(v6420)
  t808 = extract<31:0>(v6512)
  t809 = extract<31:0>(v6586)
  t810 = extract<31:0>(v6660)
  t811 = extract<31:0>(v6724)
  t812 = extract<31:0>(v6779)
  t813 = (v6825 - v6832)
  t814 = extract<31:0>(v6872)
  t815 = extract<63:56>(v6911)
  t816 = extract<55:48>(v6911)
  t817 = extract<47:40>(v6911)
  t818 = extract<39:32>(v6911)
  t819 = extract<31:24>(v6911)
  t820 = extract<23:16>(v6911)
  t821 = extract<15:8>(v6911)
  t822 = extract<63:56>(v7044)
  t823 = extract<55:48>(v7044)
  t824 = extract<47:40>(v7044)
  t825 = extract<39:32>(v7044)
  t826 = extract<31:24>(v7044)
  t827 = extract<23:16>(v7044)
  t828 = extract<15:8>(v7044)
  t829 = extract<63:56>(v7233)
  t830 = extract<55:48>(v7233)
  t831 = extract<47:40>(v7233)
  t832 = extract<39:32>(v7233)
  t833 = extract<31:24>(v7233)
  t834 = extract<23:16>(v7233)
  t835 = extract<15:8>(v7233)
  t836 = (v4084 << 0xc)
  t837 = (v7254 + v4151)
  t838 = (v7271 << 0x18)
  t839 = (v7262 & 0xffff00)
  t840 = (v7284 | v7276)
  t841 = (v7292 & 0x1fffff00)
  t842 = (v7292 & 0x1fffffff)
  t843 = (v7271 >> 0x5)
  t844 = (v7368 & 0x7)
  t845 = (v7360 - v7350)
  t846 = (v7376 + zext<?>(v7386))
  t847 = (v7376 - v7396)
  t848 = (((~(v7441) & ~(v7445)) == 1) ? 0x1 : 0x0)
  t849 = zext<?>(v7465)
  t850 = extract<63:56>(v7626)
  t851 = extract<55:48>(v7626)
  t852 = extract<47:40>(v7626)
  t853 = extract<39:32>(v7626)
  t854 = extract<31:24>(v7626)
  t855 = extract<23:16>(v7626)
  t856 = extract<15:8>(v7626)
  t857 = (extract<31:0>(v7663) & extract<31:0>(v7661))
  t858 = extract<63:56>(v7760)
  t859 = extract<55:48>(v7760)
  t860 = extract<47:40>(v7760)
  t861 = extract<39:32>(v7760)
  t862 = extract<31:24>(v7760)
  t863 = extract<23:16>(v7760)
  t864 = extract<15:8>(v7760)
  t865 = extract<63:56>(v7829)
  t866 = extract<55:48>(v7829)
  t867 = extract<47:40>(v7829)
  t868 = extract<39:32>(v7829)
  t869 = extract<31:24>(v7829)
  t870 = extract<23:16>(v7829)
  t871 = extract<15:8>(v7829)
  t872 = extract<63:56>(v8075)
  t873 = extract<55:48>(v8075)
  t874 = extract<47:40>(v8075)
  t875 = extract<39:32>(v8075)
  t876 = extract<31:24>(v8075)
  t877 = extract<23:16>(v8075)
  t878 = extract<15:8>(v8075)
  t879 = extract<31:0>(v8124)
  t880 = extract<31:0>(v8115)
  t881 = extract<31:0>(v8178)
  t882 = extract<31:0>(v8242)
  t883 = (v8286 & 0x1fffffff)
  t884 = extract<31:0>((v8242 + v8299))
  t885 = (v8301 & 0x1fffffff)
  t886 = extract<31:0>(v8314)
  t887 = (v8321 & 0x1fffffff)
  t888 = (v8291 - v8304)
  t889 = (extract<31:0>(v8364) + extract<31:0>(v8349))
  t890 = (extract<31:0>(v8314) + v8366)
  t891 = (0x1fffffff & v8375)
  t892 = (v8324 - v8384)
  t893 = extract<63:56>(v8431)
  t894 = extract<55:48>(v8431)
  t895 = extract<47:40>(v8431)
  t896 = extract<39:32>(v8431)
  t897 = extract<31:24>(v8431)
  t898 = extract<23:16>(v8431)
  t899 = extract<15:8>(v8431)
  t900 = extract<63:56>(v8444)
  t901 = extract<55:48>(v8444)
  t902 = extract<47:40>(v8444)
  t903 = extract<39:32>(v8444)
  t904 = extract<31:24>(v8444)
  t905 = extract<23:16>(v8444)
  t906 = extract<15:8>(v8444)
  t907 = extract<63:56>(v8457)
  t908 = extract<55:48>(v8457)
  t909 = extract<47:40>(v8457)
  t910 = extract<39:32>(v8457)
  t911 = extract<31:24>(v8457)
  t912 = extract<23:16>(v8457)
  t913 = extract<15:8>(v8457)
  t914 = extract<63:56>(v8470)
  t915 = extract<55:48>(v8470)
  t916 = extract<47:40>(v8470)
  t917 = extract<39:32>(v8470)
  t918 = extract<31:24>(v8470)
  t919 = extract<23:16>(v8470)
  t920 = extract<15:8>(v8470)
  t921 = extract<63:56>(v8483)
  t922 = extract<55:48>(v8483)
  t923 = extract<47:40>(v8483)
  t924 = extract<39:32>(v8483)
  t925 = extract<31:24>(v8483)
  t926 = extract<23:16>(v8483)
  t927 = extract<15:8>(v8483)
  t928 = extract<63:56>(v7999)
  t929 = extract<55:48>(v7999)
  t930 = extract<47:40>(v7999)
  t931 = extract<39:32>(v7999)
  t932 = extract<31:24>(v7999)
  t933 = extract<23:16>(v7999)
  t934 = extract<15:8>(v7999)
  t935 = (v8366 & 0x1fffffff)
  t936 = ((((((~(v8343) & ~(v8347)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8423) & ~(v8427)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8406) + v3766))
  t937 = zext<?>(v8549)
  t938 = extract<63:56>(v8687)
  t939 = extract<55:48>(v8687)
  t940 = extract<47:40>(v8687)
  t941 = extract<39:32>(v8687)
  t942 = extract<31:24>(v8687)
  t943 = extract<23:16>(v8687)
  t944 = extract<15:8>(v8687)
  t945 = extract<7:0>(v9091)
  t946 = (0x2 * extract<7:0>(v9091))
  t947 = (0x3 * extract<7:0>(v9091))
  t948 = (0x4 * extract<7:0>(v9091))
  t949 = (0x5 * extract<7:0>(v9091))
  t950 = (0x6 * extract<7:0>(v9091))
  t951 = (0x7 * extract<7:0>(v9091))
  t952 = (0x8 * extract<7:0>(v9091))
  t953 = (0x9 * extract<7:0>(v9091))
  t954 = (0xa * extract<7:0>(v9091))
  t955 = (0xb * extract<7:0>(v9091))
  t956 = (0xc * extract<7:0>(v9091))
  t957 = (0xd * extract<7:0>(v9091))
  t958 = (0xe * extract<7:0>(v9091))
  t959 = (0xf * extract<7:0>(v9091))
  t960 = (0x10 * extract<7:0>(v9091))
  t961 = (0x11 * extract<7:0>(v9091))
  t962 = (0x12 * extract<7:0>(v9091))
  t963 = (0x13 * extract<7:0>(v9091))
  t964 = (0x14 * extract<7:0>(v9091))
  t965 = (0x15 * extract<7:0>(v9091))
  t966 = (0x16 * extract<7:0>(v9091))
  t967 = (0x17 * extract<7:0>(v9091))
  t968 = (0x18 * extract<7:0>(v9091))
  t969 = (0x19 * extract<7:0>(v9091))
  t970 = (0x1a * extract<7:0>(v9091))
  t971 = (0x1b * extract<7:0>(v9091))
  t972 = (0x1c * extract<7:0>(v9091))
  t973 = (0x1d * extract<7:0>(v9091))
  t974 = (0x1e * extract<7:0>(v9091))
  t975 = (0x1f * extract<7:0>(v9091))
  t976 = (0x20 * extract<7:0>(v9091))
  t977 = (0x21 * extract<7:0>(v9091))
  t978 = (0x22 * extract<7:0>(v9091))
  t979 = (0x23 * extract<7:0>(v9091))
  t980 = (0x24 * extract<7:0>(v9091))
  t981 = (0x25 * extract<7:0>(v9091))
  t982 = (0x26 * extract<7:0>(v9091))
  t983 = (0x27 * extract<7:0>(v9091))
  t984 = (0x28 * extract<7:0>(v9091))
  t985 = (0x29 * extract<7:0>(v9091))
  t986 = (0x2a * extract<7:0>(v9091))
  t987 = (0x2b * extract<7:0>(v9091))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140112dd3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424593c4: mov rbp, rsp
    rbp = v2770;

    // 0x1424593ce: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1424593f5: mov rsi, rcx
    rsi = v2820;

    // 0x1424593f8: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14245940a: mov rax, rcx
    rax = v2828;

    // 0x14245940d: mov r10, rcx
    r10 = v2828;

    // 0x142459424: imul rcx, rsi
    rcx = v2861;

    // 0x142459464: imul rax, rsi
    rax = v2950;

    // 0x142459496: mov rcx, r10
    rcx = v2838;

    // 0x1424594ac: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1424594be: add r8, rdx
    r8 = v3064;

    // 0x1424594c1: mov rdx, rcx
    rdx = v3050;

    // 0x1424594c8: mov rax, rcx
    rax = v3050;

    // 0x1424594f8: add r11, rcx
    r11 = v3104;

    // 0x142459534: mov rax, r11
    rax = v3123;

    // 0x14245953b: mov r15, r11
    r15 = v3123;

    // 0x142459584: mov rsi, r11
    rsi = v3123;

    // 0x142459601: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2673;

    // 0x142459608: mov rax, qword ptr [r9 + 0xc0]
    rax = v2390;

    // 0x142459619: mov rax, rcx
    rax = v3514;

    // 0x142459639: mov r13, qword ptr [rbp - 0x10]
    r13 = v2822;

    // 0x14245963d: imul rcx, r13
    rcx = v3567;

    // 0x142459653: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x142459668: imul rax, rcx
    rax = t1;

    // 0x142459677: lea r10d, [rax + rbx]
    r10 = t2;

    // 0x14245967b: and r10d, r14d
    r10 = t3;

    // 0x14245967e: mov rsi, rbx
    rsi = v3601;

    // 0x14245968a: mov rdi, rax
    rdi = v3620;

    // 0x14245968d: mov r15, rax
    r15 = v3620;

    // 0x142459697: shr rdi, 0x1d
    rdi = t4;

    // 0x1424596a7: seta al
    rax = t5;

    // 0x1424596aa: lea edx, [rax + rdi]
    rdx = t6;

    // 0x1424596ad: add esi, edx
    rsi = t6;

    // 0x1424596af: mov edi, esi
    rdi = t6;

    // 0x1424596b1: shl rsi, 0x1d
    rsi = t7;

    // 0x1424596b5: or r10, rsi
    r10 = t8;

    // 0x1424596b8: and edi, r14d
    rdi = t9;

    // 0x1424596bb: mov rsi, r15
    rsi = v3666;

    // 0x1424596be: shr rsi, 0x3a
    rsi = t10;

    // 0x1424596cd: add bl, sil
    rbx = t11;

    // 0x1424596d2: seta cl
    rcx = t12;

    // 0x1424596d5: mov rdi, qword ptr [r9]
    rdi = v2710;

    // 0x1424596df: mov rdi, qword ptr [r9 + 8]
    rdi = v2048;

    // 0x1424596e7: mov rdi, qword ptr [r9 + 0x30]
    rdi = v2050;

    // 0x1424596f2: mov r15, qword ptr [r9 + 0x88]
    r15 = v2058;

    // 0x1424596f9: mov r14, qword ptr [r9 + 0xe8]
    r14 = v2051;

    // 0x142459700: mov rsi, qword ptr [r9 + 0x158]
    rsi = v2059;

    // 0x142459715: mov r9, qword ptr [rbp - 0x20]
    r9 = v2903;

    // 0x142459727: sete dl
    rdx = t13;

    // 0x14245972a: and al, dl
    rax = t14;

    // 0x14245972c: or al, cl
    rax = t15;

    // 0x14245972e: add al, bl
    rax = t16;

    // 0x142459730: movzx eax, al
    rax = t17;

    // 0x142459733: shl rax, 0x3a
    rax = t18;

    // 0x142459741: and r10, rcx
    r10 = t19;

    // 0x142459744: or r10, rax
    r10 = t20;

    // 0x142459751: mov r12, qword ptr [rbp - 0x78]
    r12 = v2792;

    // 0x142459758: seta dl
    rdx = t21;

    // 0x14245976c: mov rax, qword ptr [rbp - 0x60]
    rax = v2979;

    // 0x142459779: sub rdx, r10
    rdx = t22;

    // 0x14245977f: imul rdx, rax
    rdx = v3967;

    // 0x142459795: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2828;

    // 0x1424597a9: imul rcx, rax
    rcx = v4004;

    // 0x1424597c5: imul rdx, rdi
    rdx = t23;

    // 0x1424597c9: movzx eax, dx
    rax = t24;

    // 0x1424597cc: shr eax, 4
    rax = t25;

    // 0x1424597cf: mov ecx, edx
    rcx = t26;

    // 0x1424597d1: shr ecx, 0xc
    rcx = t27;

    // 0x1424597d4: shl ecx, 8
    rcx = t28;

    // 0x1424597d7: movzx esi, al
    rsi = t29;

    // 0x1424597da: or esi, ecx
    rsi = t30;

    // 0x1424597e3: and ecx, 0xf00
    rcx = t31;

    // 0x1424597e9: and esi, 0xfff
    rsi = t32;

    // 0x1424597ef: shl eax, 0xc
    rax = t33;

    // 0x1424597f2: mov r8d, edx
    r8 = t34;

    // 0x1424597f5: mov rdi, rdx
    rdi = v4045;

    // 0x1424597ff: and r8d, 0xf
    r8 = t35;

    // 0x142459803: shl r8d, 8
    r8 = t36;

    // 0x14245980e: or eax, r8d
    rax = t37;

    // 0x142459817: or eax, ebx
    rax = t37;

    // 0x142459819: and eax, 0x1fff
    rax = t38;

    // 0x142459823: seta dl
    rdx = t39;

    // 0x142459826: mov r8d, edi
    r8 = t40;

    // 0x142459829: shr r8d, 0x10
    r8 = t41;

    // 0x14245982d: mov edi, r8d
    rdi = t41;

    // 0x142459830: and edi, 0xfc
    rdi = t42;

    // 0x142459836: mov ebx, r8d
    rbx = t41;

    // 0x142459839: and r8d, 0xff00
    r8 = t43;

    // 0x142459840: or r8d, edi
    r8 = t44;

    // 0x142459843: and ebx, 3
    rbx = t45;

    // 0x142459846: or r8d, ebx
    r8 = t46;

    // 0x142459849: mov edi, esi
    rdi = t32;

    // 0x14245984b: shr edi, 1
    rdi = t47;

    // 0x142459850: adc r8w, 0
    r8 = t48;

    // 0x142459855: mov ecx, r8d
    rcx = t49;

    // 0x14245985f: shl ecx, 0xb
    rcx = t50;

    // 0x142459862: or ecx, edi
    rcx = t51;

    // 0x142459864: add ecx, edx
    rcx = t52;

    // 0x142459866: mov esi, ecx
    rsi = t52;

    // 0x142459868: shl esi, 0xd
    rsi = t53;

    // 0x14245986b: or esi, eax
    rsi = t54;

    // 0x14245986d: mov eax, r8d
    rax = t55;

    // 0x142459870: shr al, 2
    rax = t56;

    // 0x142459879: sete cl
    rcx = t57;

    // 0x14245987c: and dl, cl
    rdx = t58;

    // 0x14245987e: add dl, al
    rdx = t59;

    // 0x142459880: movzx eax, dl
    rax = t60;

    // 0x142459883: shl eax, 0x1a
    rax = t61;

    // 0x142459886: and esi, 0x3ffffff
    rsi = t62;

    // 0x14245988c: or esi, eax
    rsi = t63;

    // 0x14245989e: mov r8, r14
    r8 = v3835;

    // 0x1424598a1: xor r8, rdi
    r8 = t64;

    // 0x1424598a4: imul r8, rdi
    r8 = t65;

    // 0x1424598a8: mov rdx, r8
    rdx = v4427;

    // 0x1424598ab: shr rdx, 0x3c
    rdx = t66;

    // 0x1424598b6: mov rsi, r8
    rsi = v4427;

    // 0x1424598bb: shr rsi, cl
    rsi = t67;

    // 0x1424598be: mov ecx, edx
    rcx = t68;

    // 0x1424598c0: shr rsi, cl
    rsi = t69;

    // 0x1424598c3: xor rsi, r8
    rsi = t70;

    // 0x1424598c6: imul rsi, rdi
    rsi = t71;

    // 0x1424598d4: mov r9, r14
    r9 = v3835;

    // 0x1424598d7: xor r9, rdi
    r9 = t72;

    // 0x1424598da: imul r9, rdi
    r9 = t73;

    // 0x1424598de: mov rdx, r9
    rdx = v4500;

    // 0x1424598e1: shr rdx, 0x3c
    rdx = t74;

    // 0x1424598e5: mov r8, r9
    r8 = v4500;

    // 0x1424598ea: shr r8, cl
    r8 = t75;

    // 0x1424598ed: mov ecx, edx
    rcx = t76;

    // 0x1424598ef: shr r8, cl
    r8 = t77;

    // 0x1424598f2: xor r8, r9
    r8 = t78;

    // 0x1424598f5: imul r8, rdi
    r8 = t79;

    // 0x1424598f9: xor rsi, r8
    rsi = t80;

    // 0x142459906: add r11, rsi
    r11 = t81;

    // 0x142459913: mov r9, r14
    r9 = v3835;

    // 0x142459916: xor r9, rsi
    r9 = t82;

    // 0x142459919: imul r9, rsi
    r9 = t83;

    // 0x14245991d: mov rdx, r9
    rdx = v4573;

    // 0x142459920: shr rdx, 0x3c
    rdx = t84;

    // 0x142459924: mov r10, r9
    r10 = v4573;

    // 0x142459929: shr r10, cl
    r10 = t85;

    // 0x14245992c: mov ecx, edx
    rcx = t86;

    // 0x14245992e: shr r10, cl
    r10 = t87;

    // 0x142459931: xor r10, r9
    r10 = t88;

    // 0x142459934: imul r10, rsi
    r10 = t89;

    // 0x142459938: xor r10, r8
    r10 = t90;

    // 0x142459945: xor rsi, r10
    rsi = t91;

    // 0x142459952: mov r10, r14
    r10 = v3835;

    // 0x14245995c: xor r10, r9
    r10 = t92;

    // 0x14245995f: imul r10, r9
    r10 = t93;

    // 0x142459963: mov rdx, r10
    rdx = v4656;

    // 0x142459966: shr rdx, 0x3c
    rdx = t94;

    // 0x14245996a: mov rbx, r10
    rbx = v4656;

    // 0x14245996f: shr rbx, cl
    rbx = t95;

    // 0x142459972: mov ecx, edx
    rcx = t96;

    // 0x142459974: shr rbx, cl
    rbx = t97;

    // 0x142459977: xor rbx, r10
    rbx = t98;

    // 0x14245997a: imul rbx, r9
    rbx = t99;

    // 0x14245997e: xor rbx, r8
    rbx = t100;

    // 0x14245998b: xor rcx, rbx
    rcx = t101;

    // 0x142459990: or rcx, rsi
    rcx = t102;

    // 0x142459993: sete bl
    rbx = t103;

    // 0x1424599a0: mov r9, r14
    r9 = v3835;

    // 0x1424599a3: xor r9, rsi
    r9 = t104;

    // 0x1424599a6: imul r9, rsi
    r9 = t105;

    // 0x1424599aa: mov rdx, r9
    rdx = v4744;

    // 0x1424599ad: shr rdx, 0x3c
    rdx = t106;

    // 0x1424599b1: mov r10, r9
    r10 = v4744;

    // 0x1424599b6: shr r10, cl
    r10 = t107;

    // 0x1424599b9: mov ecx, edx
    rcx = t108;

    // 0x1424599bb: shr r10, cl
    r10 = t109;

    // 0x1424599be: xor r10, r9
    r10 = t110;

    // 0x1424599c1: imul r10, rsi
    r10 = t111;

    // 0x1424599c5: xor r10, r8
    r10 = t112;

    // 0x1424599d7: sete dil
    rdi = t113;

    // 0x1424599e5: mov r9, r15
    r9 = v3833;

    // 0x1424599e8: xor r9, rsi
    r9 = t114;

    // 0x1424599eb: imul r9, rsi
    r9 = t115;

    // 0x1424599ef: mov rdx, r9
    rdx = v4826;

    // 0x1424599f2: shr rdx, 0x3c
    rdx = t116;

    // 0x1424599fd: mov r8, r9
    r8 = v4826;

    // 0x142459a02: shr r8, cl
    r8 = t117;

    // 0x142459a05: mov ecx, edx
    rcx = t118;

    // 0x142459a07: shr r8, cl
    r8 = t119;

    // 0x142459a0a: and edi, ebx
    rdi = t120;

    // 0x142459a1a: mov r14, r15
    r14 = v3833;

    // 0x142459a1d: xor r14, rbx
    r14 = t121;

    // 0x142459a20: imul r14, rbx
    r14 = t122;

    // 0x142459a24: mov rdx, r14
    rdx = v4907;

    // 0x142459a27: shr rdx, 0x3c
    rdx = t123;

    // 0x142459a2b: mov r10, r14
    r10 = v4907;

    // 0x142459a30: shr r10, cl
    r10 = t124;

    // 0x142459a33: mov ecx, edx
    rcx = t125;

    // 0x142459a35: shr r10, cl
    r10 = t126;

    // 0x142459a38: xor r8, r9
    r8 = t127;

    // 0x142459a3b: imul r8, rsi
    r8 = t128;

    // 0x142459a3f: xor r10, r14
    r10 = t129;

    // 0x142459a42: imul r10, rbx
    r10 = t130;

    // 0x142459a46: xor r10, r8
    r10 = t131;

    // 0x142459a53: mov r9, r15
    r9 = v3833;

    // 0x142459a56: xor r9, rsi
    r9 = t132;

    // 0x142459a59: imul r9, rsi
    r9 = t133;

    // 0x142459a5d: mov rdx, r9
    rdx = v4981;

    // 0x142459a60: shr rdx, 0x3c
    rdx = t134;

    // 0x142459a64: mov rbx, r9
    rbx = v4981;

    // 0x142459a69: shr rbx, cl
    rbx = t135;

    // 0x142459a6c: mov ecx, edx
    rcx = t136;

    // 0x142459a6e: shr rbx, cl
    rbx = t137;

    // 0x142459a7b: xor rcx, r10
    rcx = t138;

    // 0x142459a7e: xor rbx, r9
    rbx = t139;

    // 0x142459a81: imul rbx, rsi
    rbx = t140;

    // 0x142459a85: xor rbx, r8
    rbx = t141;

    // 0x142459a92: xor rdx, rbx
    rdx = t142;

    // 0x142459a95: imul r11, rdi
    r11 = t143;

    // 0x142459a99: mov rdi, r13
    rdi = v3585;

    // 0x142459aab: sub r13, r11
    r13 = t144;

    // 0x142459ab5: imul r13, rsi
    r13 = v5068;

    // 0x142459ab9: or rdx, rcx
    rdx = t145;

    // 0x142459abc: sete bl
    rbx = t146;

    // 0x142459abf: and bl, dil
    rbx = t147;

    // 0x142459acc: mov r9, r15
    r9 = v3833;

    // 0x142459ad3: xor r9, rsi
    r9 = t148;

    // 0x142459ad6: imul r9, rsi
    r9 = t149;

    // 0x142459ada: mov rdx, r9
    rdx = v5131;

    // 0x142459add: shr rdx, 0x3c
    rdx = t150;

    // 0x142459ae1: mov r10, r9
    r10 = v5131;

    // 0x142459ae6: shr r10, cl
    r10 = t151;

    // 0x142459ae9: mov ecx, edx
    rcx = t152;

    // 0x142459aeb: shr r10, cl
    r10 = t153;

    // 0x142459aee: xor r10, r9
    r10 = t154;

    // 0x142459af1: imul r10, rsi
    r10 = t155;

    // 0x142459af5: xor r10, r8
    r10 = t156;

    // 0x142459b0a: sete dl
    rdx = t157;

    // 0x142459b0d: movzx ecx, bl
    rcx = t158;

    // 0x142459b10: and edx, ecx
    rdx = t159;

    // 0x142459b12: mov rbx, rdx
    rbx = v5202;

    // 0x142459b23: mov r9, r15
    r9 = v3833;

    // 0x142459b26: xor r9, rsi
    r9 = t160;

    // 0x142459b29: imul r9, rsi
    r9 = t161;

    // 0x142459b2d: mov rdx, r9
    rdx = v5233;

    // 0x142459b30: shr rdx, 0x3c
    rdx = t162;

    // 0x142459b34: mov r10, r9
    r10 = v5233;

    // 0x142459b39: shr r10, cl
    r10 = t163;

    // 0x142459b3c: mov ecx, edx
    rcx = t164;

    // 0x142459b3e: shr r10, cl
    r10 = t165;

    // 0x142459b41: xor r10, r9
    r10 = t166;

    // 0x142459b44: imul r10, rsi
    r10 = t167;

    // 0x142459b48: xor r10, r8
    r10 = t168;

    // 0x142459b4b: add r13, r11
    r13 = t169;

    // 0x142459b4e: sub r10, r13
    r10 = t170;

    // 0x142459b5b: add r15, r10
    r15 = t171;

    // 0x142459b68: imul rax, qword ptr [rbp - 0x50]
    rax = t172;

    // 0x142459b77: mov r8, rax
    r8 = v5313;

    // 0x142459b7a: xor r8, rdi
    r8 = t173;

    // 0x142459b7d: imul r8, rdi
    r8 = t174;

    // 0x142459b81: mov rdx, r8
    rdx = v5328;

    // 0x142459b84: shr rdx, 0x3c
    rdx = t175;

    // 0x142459b88: mov r11, r12
    r11 = v3927;

    // 0x142459b96: mov rsi, r8
    rsi = v5328;

    // 0x142459b9c: shr rsi, cl
    rsi = t176;

    // 0x142459b9f: mov ecx, edx
    rcx = t177;

    // 0x142459ba1: shr rsi, cl
    rsi = t178;

    // 0x142459ba4: xor rsi, r8
    rsi = t179;

    // 0x142459ba7: imul rsi, rdi
    rsi = t180;

    // 0x142459bb5: mov r9, rax
    r9 = v5313;

    // 0x142459bb8: xor r9, rdi
    r9 = t181;

    // 0x142459bbb: imul r9, rdi
    r9 = t182;

    // 0x142459bbf: mov rdx, r9
    rdx = v5403;

    // 0x142459bc2: shr rdx, 0x3c
    rdx = t183;

    // 0x142459bc6: mov r8, r9
    r8 = v5403;

    // 0x142459bcc: shr r8, cl
    r8 = t184;

    // 0x142459bcf: mov ecx, edx
    rcx = t185;

    // 0x142459bd1: shr r8, cl
    r8 = t186;

    // 0x142459bd4: xor r8, r9
    r8 = t187;

    // 0x142459bd7: imul r8, rdi
    r8 = t188;

    // 0x142459bdb: xor rsi, r8
    rsi = t189;

    // 0x142459be8: xor rcx, rsi
    rcx = t190;

    // 0x142459beb: mov r12, rcx
    r12 = v5457;

    // 0x142459bff: mov rdi, rax
    rdi = v5313;

    // 0x142459c02: xor rdi, rsi
    rdi = t191;

    // 0x142459c05: imul rdi, rsi
    rdi = t192;

    // 0x142459c09: mov rdx, rdi
    rdx = v5488;

    // 0x142459c0c: shr rdx, 0x3c
    rdx = t193;

    // 0x142459c10: mov r10, rdi
    r10 = v5488;

    // 0x142459c16: shr r10, cl
    r10 = t194;

    // 0x142459c19: mov ecx, edx
    rcx = t195;

    // 0x142459c1b: shr r10, cl
    r10 = t196;

    // 0x142459c1e: xor r10, rdi
    r10 = t197;

    // 0x142459c21: imul r10, rsi
    r10 = t198;

    // 0x142459c25: imul r15, rbx
    r15 = t199;

    // 0x142459c33: mov r11, qword ptr [rbp - 0x18]
    r11 = v3009;

    // 0x142459c3a: lea r9, [r15 + r13]
    r9 = t200;

    // 0x142459c3e: mov rdi, r9
    rdi = v5559;

    // 0x142459c41: neg rdi
    rdi = t201;

    // 0x142459c4e: sub rdx, r9
    rdx = t202;

    // 0x142459c63: xor r10, r8
    r10 = t203;

    // 0x142459c72: xor rsi, r10
    rsi = t204;

    // 0x142459c75: sete cl
    rcx = t205;

    // 0x142459c89: mov rbx, rax
    rbx = v5313;

    // 0x142459c8c: xor rbx, r10
    rbx = t206;

    // 0x142459c8f: imul rbx, r10
    rbx = t207;

    // 0x142459c93: mov rdx, rbx
    rdx = v5656;

    // 0x142459c96: shr rdx, 0x3c
    rdx = t208;

    // 0x142459c9a: mov r15, rbx
    r15 = v5656;

    // 0x142459ca0: shr r15, cl
    r15 = t209;

    // 0x142459ca3: mov ecx, edx
    rcx = t210;

    // 0x142459ca5: shr r15, cl
    r15 = t211;

    // 0x142459ca8: xor r15, rbx
    r15 = t212;

    // 0x142459cab: imul r15, r10
    r15 = t213;

    // 0x142459caf: xor r15, r8
    r15 = t214;

    // 0x142459cbc: xor rcx, r15
    rcx = t215;

    // 0x142459cc6: or rsi, r12
    rsi = t216;

    // 0x142459cc9: or rsi, rcx
    rsi = t217;

    // 0x142459ccc: setne bl
    rbx = t218;

    // 0x142459ccf: and bl, r11b
    rbx = t219;

    // 0x142459cdc: imul rcx, qword ptr [rbp - 0x80]
    rcx = t220;

    // 0x142459ce1: mov r10d, eax
    r10 = t221;

    // 0x142459ce9: and r10d, edx
    r10 = t222;

    // 0x142459cec: lea r11d, [rcx + rax]
    r11 = t223;

    // 0x142459cf0: and r11d, edx
    r11 = t224;

    // 0x142459cf3: mov r15, rax
    r15 = v5313;

    // 0x142459cf6: shr r15, 0x1d
    r15 = t225;

    // 0x142459cfa: mov esi, r15d
    rsi = t226;

    // 0x142459cfd: and esi, edx
    rsi = t227;

    // 0x142459d05: mov r8, rcx
    r8 = v5753;

    // 0x142459d08: shr r8, 0x1d
    r8 = t228;

    // 0x142459d11: seta dl
    rdx = t229;

    // 0x142459d14: add r8d, edx
    r8 = t230;

    // 0x142459d17: add r15d, r8d
    r15 = t231;

    // 0x142459d1a: mov r10d, r15d
    r10 = t231;

    // 0x142459d1d: shl r15, 0x1d
    r15 = t232;

    // 0x142459d21: or r11, r15
    r11 = t233;

    // 0x142459d24: shr rcx, 0x3a
    rcx = t234;

    // 0x142459d28: shr rax, 0x3a
    rax = t235;

    // 0x142459d2c: add al, cl
    rax = t236;

    // 0x142459d2e: and r10d, r12d
    r10 = t237;

    // 0x142459d34: seta cl
    rcx = t238;

    // 0x142459d3e: sete sil
    rsi = t239;

    // 0x142459d42: and dl, sil
    rdx = t240;

    // 0x142459d45: or dl, cl
    rdx = t241;

    // 0x142459d47: add dl, al
    rdx = t242;

    // 0x142459d49: movzx eax, dl
    rax = t243;

    // 0x142459d4c: shl rax, 0x3a
    rax = t244;

    // 0x142459d5a: mov rdx, r11
    rdx = v5856;

    // 0x142459d5d: and rdx, rcx
    rdx = t245;

    // 0x142459d60: or rdx, rax
    rdx = t246;

    // 0x142459d6d: mov r8, rdx
    r8 = v5956;

    // 0x142459d70: mov r11, rdx
    r11 = v5956;

    // 0x142459d73: xor r8, rax
    r8 = t247;

    // 0x142459d76: imul r8, rax
    r8 = t248;

    // 0x142459d7a: mov rdx, r8
    rdx = v5976;

    // 0x142459d7d: shr rdx, 0x3c
    rdx = t249;

    // 0x142459d81: mov rsi, r8
    rsi = v5976;

    // 0x142459d87: shr rsi, cl
    rsi = t250;

    // 0x142459d8a: mov ecx, edx
    rcx = t251;

    // 0x142459d8c: shr rsi, cl
    rsi = t252;

    // 0x142459d8f: xor rsi, r8
    rsi = t253;

    // 0x142459d92: imul rsi, rax
    rsi = t254;

    // 0x142459da0: mov r10, r11
    r10 = v5967;

    // 0x142459da3: xor r10, r8
    r10 = t255;

    // 0x142459da6: imul r10, r8
    r10 = t256;

    // 0x142459daa: mov rdx, r10
    rdx = v6032;

    // 0x142459dad: shr rdx, 0x3c
    rdx = t257;

    // 0x142459db1: mov rax, r10
    rax = v6032;

    // 0x142459db7: shr rax, cl
    rax = t258;

    // 0x142459dba: mov ecx, edx
    rcx = t259;

    // 0x142459dbc: shr rax, cl
    rax = t260;

    // 0x142459dbf: xor rax, r10
    rax = t261;

    // 0x142459dc2: imul rax, r8
    rax = t262;

    // 0x142459dc6: xor rsi, rax
    rsi = t263;

    // 0x142459dd8: setne dl
    rdx = t264;

    // 0x142459de2: sete sil
    rsi = t265;

    // 0x142459df0: mov r10, r11
    r10 = v5967;

    // 0x142459df3: xor r10, r8
    r10 = t266;

    // 0x142459df6: imul r10, r8
    r10 = t267;

    // 0x142459dfa: mov rdx, r10
    rdx = v6127;

    // 0x142459dfd: shr rdx, 0x3c
    rdx = t268;

    // 0x142459e01: mov r15, r10
    r15 = v6127;

    // 0x142459e07: shr r15, cl
    r15 = t269;

    // 0x142459e0a: mov ecx, edx
    rcx = t270;

    // 0x142459e0c: shr r15, cl
    r15 = t271;

    // 0x142459e0f: xor r15, r10
    r15 = t272;

    // 0x142459e12: imul r15, r8
    r15 = t273;

    // 0x142459e16: and sil, bl
    rsi = t274;

    // 0x142459e19: xor r15, rax
    r15 = t275;

    // 0x142459e2b: setne dl
    rdx = t276;

    // 0x142459e35: sete bl
    rbx = t277;

    // 0x142459e42: mov r10, r11
    r10 = v5967;

    // 0x142459e4c: xor r10, r8
    r10 = t278;

    // 0x142459e4f: imul r10, r8
    r10 = t279;

    // 0x142459e53: mov rdx, r10
    rdx = v6240;

    // 0x142459e56: shr rdx, 0x3c
    rdx = t280;

    // 0x142459e5a: mov r15, r10
    r15 = v6240;

    // 0x142459e64: shr r15, cl
    r15 = t281;

    // 0x142459e67: mov ecx, edx
    rcx = t282;

    // 0x142459e69: shr r15, cl
    r15 = t283;

    // 0x142459e6c: xor r15, r10
    r15 = t284;

    // 0x142459e6f: imul r15, r8
    r15 = t285;

    // 0x142459e73: and bl, sil
    rbx = t219;

    // 0x142459e76: xor r15, rax
    r15 = t286;

    // 0x142459e8a: setne sil
    rsi = t287;

    // 0x142459e95: sete dl
    rdx = t288;

    // 0x142459e98: mov r10, rdx
    r10 = v6340;

    // 0x142459ea5: mov r8, r11
    r8 = v5967;

    // 0x142459ea8: xor r8, rsi
    r8 = t289;

    // 0x142459eab: imul r8, rsi
    r8 = t290;

    // 0x142459eaf: mov rdx, r8
    rdx = v6355;

    // 0x142459eb2: shr rdx, 0x3c
    rdx = t291;

    // 0x142459eb6: mov r11, r8
    r11 = v6355;

    // 0x142459ebc: shr r11, cl
    r11 = t292;

    // 0x142459ebf: mov ecx, edx
    rcx = t293;

    // 0x142459ec1: shr r11, cl
    r11 = t294;

    // 0x142459ece: xor r11, r8
    r11 = t295;

    // 0x142459ed1: imul r11, rsi
    r11 = t296;

    // 0x142459ed5: xor r11, rax
    r11 = t297;

    // 0x142459edf: mov rax, r11
    rax = v6420;

    // 0x142459ee2: sub rax, r9
    rax = t298;

    // 0x142459ee5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5594;

    // 0x142459ee9: sub rax, rcx
    rax = v6440;

    // 0x142459ef6: add r8, rax
    r8 = t299;

    // 0x142459f08: sub rdi, rax
    rdi = v5563;

    // 0x142459f15: mov r14, qword ptr [rbp - 0x68]
    r14 = v3837;

    // 0x142459f19: mov r15, r14
    r15 = v6495;

    // 0x142459f1c: xor r15, r11
    r15 = t300;

    // 0x142459f1f: imul r15, r11
    r15 = t301;

    // 0x142459f23: mov rsi, r15
    rsi = v6506;

    // 0x142459f26: shr rsi, 0x3c
    rsi = t302;

    // 0x142459f2a: mov r12, qword ptr [rbp - 0x78]
    r12 = v2792;

    // 0x142459f37: mov rax, r15
    rax = v6506;

    // 0x142459f3c: shr rax, cl
    rax = t303;

    // 0x142459f3f: mov ecx, esi
    rcx = t304;

    // 0x142459f41: shr rax, cl
    rax = t305;

    // 0x142459f4e: add r9, rdi
    r9 = t306;

    // 0x142459f5b: mov rsi, r14
    rsi = v6495;

    // 0x142459f5e: xor rsi, r10
    rsi = t307;

    // 0x142459f61: imul rsi, r10
    rsi = t308;

    // 0x142459f65: mov rbx, rsi
    rbx = v6580;

    // 0x142459f68: shr rbx, 0x3c
    rbx = t309;

    // 0x142459f6c: mov rdi, rsi
    rdi = v6580;

    // 0x142459f71: shr rdi, cl
    rdi = t310;

    // 0x142459f74: mov ecx, ebx
    rcx = t311;

    // 0x142459f76: shr rdi, cl
    rdi = t312;

    // 0x142459f79: xor rax, r15
    rax = t313;

    // 0x142459f7c: imul rax, r11
    rax = t314;

    // 0x142459f80: xor rdi, rsi
    rdi = t315;

    // 0x142459f83: imul rdi, r10
    rdi = t316;

    // 0x142459f87: xor rdi, rax
    rdi = t317;

    // 0x142459f94: mov r11, r14
    r11 = v6495;

    // 0x142459f97: xor r11, r10
    r11 = t318;

    // 0x142459f9a: imul r11, r10
    r11 = t319;

    // 0x142459f9e: mov rsi, r11
    rsi = v6654;

    // 0x142459fa1: shr rsi, 0x3c
    rsi = t320;

    // 0x142459fa5: mov rbx, r11
    rbx = v6654;

    // 0x142459faa: shr rbx, cl
    rbx = t321;

    // 0x142459fad: mov ecx, esi
    rcx = t322;

    // 0x142459faf: shr rbx, cl
    rbx = t323;

    // 0x142459fbc: xor rcx, rdi
    rcx = t324;

    // 0x142459fbf: xor rbx, r11
    rbx = t325;

    // 0x142459fc2: imul rbx, r10
    rbx = t326;

    // 0x142459fc6: xor rbx, rax
    rbx = t327;

    // 0x142459fd3: xor rsi, rbx
    rsi = t328;

    // 0x142459fd6: mov r15b, byte ptr [rbp - 0x40]
    r15 = t329;

    // 0x142459fda: mov ebx, r15d
    rbx = t330;

    // 0x142459fdd: and bl, r12b
    rbx = t331;

    // 0x142459feb: or rsi, rcx
    rsi = t332;

    // 0x142459fee: sete bl
    rbx = t333;

    // 0x142459ffb: mov r10, r14
    r10 = v6495;

    // 0x142459ffe: xor r10, rdi
    r10 = t334;

    // 0x14245a001: imul r10, rdi
    r10 = t335;

    // 0x14245a005: mov rsi, r10
    rsi = v6773;

    // 0x14245a008: shr rsi, 0x3c
    rsi = t336;

    // 0x14245a00c: mov r11, r10
    r11 = v6773;

    // 0x14245a011: shr r11, cl
    r11 = t337;

    // 0x14245a014: mov ecx, esi
    rcx = t338;

    // 0x14245a016: shr r11, cl
    r11 = t339;

    // 0x14245a019: xor r11, r10
    r11 = t340;

    // 0x14245a01c: imul r11, rdi
    r11 = t341;

    // 0x14245a020: and bl, r15b
    rbx = t331;

    // 0x14245a023: xor r11, rax
    r11 = t342;

    // 0x14245a038: sete sil
    rsi = t343;

    // 0x14245a041: mov rbx, rsi
    rbx = v6848;

    // 0x14245a04e: xor r14, rdi
    r14 = t344;

    // 0x14245a051: imul r14, rdi
    r14 = t345;

    // 0x14245a055: mov rsi, r14
    rsi = v6866;

    // 0x14245a058: shr rsi, 0x3c
    rsi = t346;

    // 0x14245a05c: mov r11, r14
    r11 = v6866;

    // 0x14245a061: shr r11, cl
    r11 = t347;

    // 0x14245a064: mov ecx, esi
    rcx = t348;

    // 0x14245a066: shr r11, cl
    r11 = t349;

    // 0x14245a069: xor r11, r14
    r11 = t350;

    // 0x14245a06c: imul r11, rdi
    r11 = t351;

    // 0x14245a070: xor r11, rax
    r11 = t352;

    // 0x14245a077: mov rax, r11
    rax = v6911;

    // 0x14245a07a: sub rax, r13
    rax = t353;

    // 0x14245a07d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5533;

    // 0x14245a084: sub rax, rdx
    rax = t354;

    // 0x14245a087: sub rax, qword ptr [rbp - 0x48]
    rax = v6941;

    // 0x14245a08b: sub rax, r8
    rax = v6949;

    // 0x14245a08e: sub rax, r9
    rax = v6957;

    // 0x14245a09b: add rcx, rax
    rcx = t355;

    // 0x14245a09e: mov rax, r13
    rax = v5285;

    // 0x14245a0a1: add rax, qword ptr [rbp - 0xa8]
    rax = t356;

    // 0x14245a0a8: add rax, rdx
    rax = t357;

    // 0x14245a0ab: add rax, qword ptr [rbp - 0xb0]
    rax = v6993;

    // 0x14245a0b2: add rax, r9
    rax = v7001;

    // 0x14245a0b9: mov r13, rbx
    r13 = v6855;

    // 0x14245a0ca: add rax, rdx
    rax = t358;

    // 0x14245a0cd: add rax, rcx
    rax = v7036;

    // 0x14245a0ed: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3807;

    // 0x14245a0f1: imul rax, rsi
    rax = t359;

    // 0x14245a0f8: sub rsi, rdx
    rsi = v7071;

    // 0x14245a0fb: mov r10, qword ptr [rbp - 0x30]
    r10 = v4878;

    // 0x14245a0ff: mov rdi, r10
    rdi = v7087;

    // 0x14245a102: imul rdi, rsi
    rdi = t360;

    // 0x14245a106: add rdx, rdi
    rdx = v7091;

    // 0x14245a109: mov r8, qword ptr [rbp - 0x58]
    r8 = v3833;

    // 0x14245a10d: sub r8, rdx
    r8 = t361;

    // 0x14245a110: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5076;

    // 0x14245a114: imul r8, rcx
    r8 = v7105;

    // 0x14245a118: add rdi, r8
    rdi = t362;

    // 0x14245a11b: sub rsi, rdi
    rsi = t363;

    // 0x14245a11e: sub rax, rdx
    rax = t364;

    // 0x14245a121: sub rax, r8
    rax = t365;

    // 0x14245a124: add r8, rdx
    r8 = t366;

    // 0x14245a127: mov r9, qword ptr [rbp - 0x20]
    r9 = v5202;

    // 0x14245a12b: mov rdx, r9
    rdx = v7159;

    // 0x14245a12e: mov r15, qword ptr [rbp - 0x98]
    r15 = v5581;

    // 0x14245a135: or rdx, r15
    rdx = v7161;

    // 0x14245a138: mov rdi, rsi
    rdi = v7127;

    // 0x14245a13b: imul rdi, rdx
    rdi = t367;

    // 0x14245a13f: sub rax, rdi
    rax = t368;

    // 0x14245a142: sub rsi, rdi
    rsi = t369;

    // 0x14245a145: add r8, rdi
    r8 = t370;

    // 0x14245a14d: sub rsi, rax
    rsi = v7186;

    // 0x14245a150: add r8, rax
    r8 = v7194;

    // 0x14245a153: or r13, qword ptr [rbp - 0x10]
    r13 = v6736;

    // 0x14245a15b: add r8, rsi
    r8 = v7214;

    // 0x14245a162: mov rax, qword ptr [rbp - 0x100]
    rax = v4085;

    // 0x14245a169: shl eax, 0xc
    rax = t371;

    // 0x14245a16c: add eax, dword ptr [rbp - 0x88]
    rax = t372;

    // 0x14245a172: mov r8d, dword ptr [rbp - 0x84]
    r8 = t373;

    // 0x14245a179: mov esi, r8d
    rsi = t373;

    // 0x14245a17c: shl esi, 0x18
    rsi = t374;

    // 0x14245a17f: and eax, 0xffff00
    rax = t375;

    // 0x14245a184: or eax, esi
    rax = t376;

    // 0x14245a186: mov ebx, eax
    rbx = t376;

    // 0x14245a188: add eax, dword ptr [rbp - 0x8c]
    rax = t376;

    // 0x14245a18e: mov r14, qword ptr [rbp - 0x110]
    r14 = v3820;

    // 0x14245a195: mov rsi, r14
    rsi = v7310;

    // 0x14245a198: mov r11, qword ptr [rbp - 0x70]
    r11 = v3854;

    // 0x14245a19c: sub rsi, r11
    rsi = v7312;

    // 0x14245a19f: or r10, rcx
    r10 = t377;

    // 0x14245a1a2: or r10, r9
    r10 = t378;

    // 0x14245a1a5: imul r10, rsi
    r10 = t379;

    // 0x14245a1a9: add r11, r10
    r11 = v7338;

    // 0x14245a1ac: and ebx, 0x1fffff00
    rbx = t380;

    // 0x14245a1b7: and eax, ecx
    rax = t381;

    // 0x14245a1b9: shr r8d, 5
    r8 = t382;

    // 0x14245a1bd: and r8d, 7
    r8 = t383;

    // 0x14245a1c3: mov ebx, r8d
    rbx = t383;

    // 0x14245a1c6: mov ecx, r8d
    rcx = t383;

    // 0x14245a1c9: adc ebx, 0
    rbx = t384;

    // 0x14245a1ce: mov r8d, ebx
    r8 = t384;

    // 0x14245a1d1: sbb r8d, 0
    r8 = t384;

    // 0x14245a1d5: mov r9, r8
    r9 = v7415;

    // 0x14245a1d8: shl r9, 0x1d
    r9 = t385;

    // 0x14245a1dc: or rax, r9
    rax = t386;

    // 0x14245a1e1: seta r9b
    r9 = t387;

    // 0x14245a1e8: sbb r9b, 0
    r9 = t387;

    // 0x14245a1ec: movzx r8d, r9b
    r8 = t388;

    // 0x14245a1f0: shl r8, 0x3a
    r8 = t389;

    // 0x14245a1fe: and rax, r9
    rax = t390;

    // 0x14245a201: or rax, r8
    rax = t391;

    // 0x14245a20e: imul r8, rax
    r8 = t392;

    // 0x14245a212: sub r8, r11
    r8 = t393;

    // 0x14245a219: add r10, r8
    r10 = v7338;

    // 0x14245a21c: sub rsi, r10
    rsi = t394;

    // 0x14245a229: imul rax, r14
    rax = t395;

    // 0x14245a22d: mov r9, qword ptr [rbp - 0x118]
    r9 = v4045;

    // 0x14245a234: sub r9, r11
    r9 = t396;

    // 0x14245a237: sub rax, r11
    rax = t397;

    // 0x14245a23a: lea rdi, [r11 + r8]
    rdi = v7342;

    // 0x14245a23e: sub r9, r8
    r9 = v7534;

    // 0x14245a241: sub rax, r8
    rax = v7542;

    // 0x14245a244: mov r10, qword ptr [rbp - 0x18]
    r10 = v6391;

    // 0x14245a24c: add rdi, r9
    rdi = v7550;

    // 0x14245a24f: sub rsi, r9
    rsi = v7518;

    // 0x14245a252: sub rax, r9
    rax = v7560;

    // 0x14245a255: mov r11, qword ptr [rbp - 0x10]
    r11 = v6736;

    // 0x14245a25d: add rdi, rsi
    rdi = v7574;

    // 0x14245a260: sub rax, rsi
    rax = v7590;

    // 0x14245a263: mov r14, qword ptr [rbp - 0x40]
    r14 = v6855;

    // 0x14245a26b: add rax, rdi
    rax = v7604;

    // 0x14245a274: mov rax, qword ptr [rbp - 0xe0]
    rax = v5710;

    // 0x14245a27b: or rax, qword ptr [rbp - 0xe8]
    rax = t398;

    // 0x14245a282: sete sil
    rsi = t399;

    // 0x14245a286: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5632;

    // 0x14245a28d: and ecx, esi
    rcx = t400;

    // 0x14245a28f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6327;

    // 0x14245a296: or rdi, qword ptr [rbp - 0xc8]
    rdi = t401;

    // 0x14245a29d: mov r9, qword ptr [rbp - 0x28]
    r9 = v5076;

    // 0x14245a2a1: mov rsi, r9
    rsi = v7682;

    // 0x14245a2a4: or rsi, r15
    rsi = v7684;

    // 0x14245a2a7: or rsi, qword ptr [rbp - 0x30]
    rsi = t402;

    // 0x14245a2ab: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5202;

    // 0x14245a2af: or rsi, rbx
    rsi = t403;

    // 0x14245a2b2: or rsi, r13
    rsi = v7702;

    // 0x14245a2b5: or r13, qword ptr [rbp - 0x60]
    r13 = v2979;

    // 0x14245a2b9: or r13, rcx
    r13 = t404;

    // 0x14245a2bc: or r13, qword ptr [rbp - 0xd0]
    r13 = t405;

    // 0x14245a2c3: or r13, rdi
    r13 = t406;

    // 0x14245a2d0: imul rdi, r13
    rdi = t407;

    // 0x14245a2de: add rax, rdi
    rax = t408;

    // 0x14245a2e1: imul rax, qword ptr [rbp - 0x58]
    rax = t409;

    // 0x14245a2f4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x14245a2fb: mov r8, qword ptr [rbp - 0x108]
    r8 = v3835;

    // 0x14245a302: sub r8, rax
    r8 = t410;

    // 0x14245a30f: add rdi, r8
    rdi = t411;

    // 0x14245a312: or rsi, r10
    rsi = v7709;

    // 0x14245a315: mov r13, r10
    r13 = v7568;

    // 0x14245a318: imul rsi, rdi
    rsi = t412;

    // 0x14245a329: add rdi, rsi
    rdi = t413;

    // 0x14245a33a: mov r8, qword ptr [rbp - 0x38]
    r8 = v3050;

    // 0x14245a33e: mov rsi, r8
    rsi = v7850;

    // 0x14245a345: add rsi, qword ptr [rbp - 0x120]
    rsi = v3514;

    // 0x14245a34c: imul rsi, r9
    rsi = v7858;

    // 0x14245a350: mov r10, r9
    r10 = v7682;

    // 0x14245a353: add r12, rsi
    r12 = v7866;

    // 0x14245a360: imul rdx, rax
    rdx = t414;

    // 0x14245a372: add rsi, rdx
    rsi = t415;

    // 0x14245a375: sub rdi, rsi
    rdi = t416;

    // 0x14245a37c: add rdx, rdi
    rdx = v7899;

    // 0x14245a37f: add r12, rdx
    r12 = t417;

    // 0x14245a382: sub rax, rdx
    rax = t418;

    // 0x14245a393: sub r9, rsi
    r9 = t416;

    // 0x14245a396: sub r9, rdi
    r9 = v7959;

    // 0x14245a39d: add r12, rax
    r12 = v7937;

    // 0x14245a3a0: sub r9, rax
    r9 = v7967;

    // 0x14245a3a7: add r9, r12
    r9 = v7979;

    // 0x14245a3ce: mov rax, qword ptr [rbp - 0x80]
    rax = v3605;

    // 0x14245a3d2: mov rsi, rax
    rsi = v8028;

    // 0x14245a3d5: imul rsi, rdi
    rsi = t419;

    // 0x14245a3d9: add rcx, rsi
    rcx = v8032;

    // 0x14245a3dc: imul rcx, r10
    rcx = v8036;

    // 0x14245a3e3: imul rdi, rax
    rdi = t420;

    // 0x14245a3e7: mov r14, rax
    r14 = v8028;

    // 0x14245a3ea: sub rdi, rcx
    rdi = t421;

    // 0x14245a3ed: mov rax, rbx
    rax = v7700;

    // 0x14245a3f0: imul rax, rdi
    rax = t422;

    // 0x14245a3f4: add rcx, rax
    rcx = t423;

    // 0x14245a3f7: mov r13, rcx
    r13 = v8075;

    // 0x14245a408: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5967;

    // 0x14245a40f: mov r12, r8
    r12 = v8098;

    // 0x14245a412: xor r12, r10
    r12 = t424;

    // 0x14245a415: imul r12, r10
    r12 = t425;

    // 0x14245a419: mov rdx, r12
    rdx = v8109;

    // 0x14245a41c: shr rdx, 0x3c
    rdx = t426;

    // 0x14245a420: mov r11, r12
    r11 = v8109;

    // 0x14245a423: mov bl, byte ptr [rbp - 1]
    rbx = t427;

    // 0x14245a426: mov ecx, ebx
    rcx = t428;

    // 0x14245a428: shr r11, cl
    r11 = t429;

    // 0x14245a42b: mov ecx, edx
    rcx = t430;

    // 0x14245a42d: shr r11, cl
    r11 = t431;

    // 0x14245a430: sub rdi, rax
    rdi = t432;

    // 0x14245a433: xor r11, r12
    r11 = t433;

    // 0x14245a440: mov rcx, r8
    rcx = v8098;

    // 0x14245a443: xor rcx, rax
    rcx = t434;

    // 0x14245a446: imul rcx, rax
    rcx = t435;

    // 0x14245a44a: mov rdx, rcx
    rdx = v8172;

    // 0x14245a44d: shr rdx, 0x3c
    rdx = t436;

    // 0x14245a451: mov r12, rcx
    r12 = v8172;

    // 0x14245a454: mov r8, rcx
    r8 = v8172;

    // 0x14245a457: mov ecx, ebx
    rcx = t437;

    // 0x14245a459: shr r12, cl
    r12 = t438;

    // 0x14245a45c: mov ecx, edx
    rcx = t439;

    // 0x14245a45e: shr r12, cl
    r12 = t440;

    // 0x14245a461: imul r11, r10
    r11 = t441;

    // 0x14245a465: xor r12, r8
    r12 = t442;

    // 0x14245a468: imul r12, rax
    r12 = t443;

    // 0x14245a46c: xor r12, r11
    r12 = t444;

    // 0x14245a479: xor rax, r12
    rax = t445;

    // 0x14245a486: add r10, rax
    r10 = t446;

    // 0x14245a493: imul r11, r14
    r11 = t447;

    // 0x14245a497: add r11, r13
    r11 = t448;

    // 0x14245a4a4: add r8, rdi
    r8 = t449;

    // 0x14245a4ab: add r11, r8
    r11 = v8256;

    // 0x14245a4ae: mov r12d, r10d
    r12 = t450;

    // 0x14245a4b7: and r12d, r14d
    r12 = t451;

    // 0x14245a4ba: mov rax, qword ptr [rbp - 0x130]
    rax = v3620;

    // 0x14245a4c1: lea ecx, [r10 + rax]
    rcx = t452;

    // 0x14245a4c5: and ecx, r14d
    rcx = t453;

    // 0x14245a4c8: mov r13, r10
    r13 = v8242;

    // 0x14245a4cb: shr r13, 0x1d
    r13 = t454;

    // 0x14245a4cf: mov ebx, r13d
    rbx = t455;

    // 0x14245a4d2: and ebx, r14d
    rbx = t456;

    // 0x14245a4df: seta al
    rax = t457;

    // 0x14245a4ec: mov r15, qword ptr [rbp - 0x128]
    r15 = v4024;

    // 0x14245a4f3: mov r14d, dword ptr [rbp - 0x90]
    r14 = t63;

    // 0x14245a4fe: mov r15, qword ptr [rbp - 0x140]
    r15 = v3679;

    // 0x14245a505: add r15d, eax
    r15 = t458;

    // 0x14245a508: add r13d, r15d
    r13 = t459;

    // 0x14245a50b: and edx, r13d
    rdx = t460;

    // 0x14245a50e: shl r13, 0x1d
    r13 = t461;

    // 0x14245a512: or rcx, r13
    rcx = t462;

    // 0x14245a515: shr r10, 0x3a
    r10 = t463;

    // 0x14245a519: add r10b, byte ptr [rbp - 0x138]
    r10 = t464;

    // 0x14245a522: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x14245a529: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7044;

    // 0x14245a531: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7233;

    // 0x14245a53a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7626;

    // 0x14245a543: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7760;

    // 0x14245a54f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7829;

    // 0x14245a55b: seta dl
    rdx = t465;

    // 0x14245a56d: sete r9b
    r9 = t466;

    // 0x14245a571: and al, r9b
    rax = t467;

    // 0x14245a574: or al, dl
    rax = t468;

    // 0x14245a576: add al, r10b
    rax = t469;

    // 0x14245a583: and rcx, rdx
    rcx = t470;

    // 0x14245a586: movzx eax, al
    rax = t471;

    // 0x14245a589: shl rax, 0x3a
    rax = t472;

    // 0x14245a58d: or rcx, rax
    rcx = t473;

    // 0x14245a59a: imul rax, rcx
    rax = t474;

    // 0x14245a59e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8075;

    // 0x14245a5a2: sub rsi, rcx
    rsi = t475;

    // 0x14245a5a5: sub rsi, r8
    rsi = v8575;

    // 0x14245a5a8: add rsi, rax
    rsi = t476;

    // 0x14245a5ab: mov r9, qword ptr [rbp - 0x18]
    r9 = v6391;

    // 0x14245a5b3: sub rdi, r8
    rdi = v8146;

    // 0x14245a5b6: sub rdi, rsi
    rdi = v8605;

    // 0x14245a5c3: imul rax, qword ptr [rbp - 0x80]
    rax = t477;

    // 0x14245a5c8: sub rax, rcx
    rax = t478;

    // 0x14245a5cb: sub rax, r8
    rax = v8627;

    // 0x14245a5ce: mov r10, qword ptr [rbp - 0x10]
    r10 = v6736;

    // 0x14245a5d6: sub rax, rdi
    rax = v8635;

    // 0x14245a5d9: sub rax, rsi
    rax = v8649;

    // 0x14245a5dc: add rsi, r11
    rsi = v8278;

    // 0x14245a5df: add rsi, rdi
    rsi = v8665;

    // 0x14245a5e2: mov r11, qword ptr [rbp - 0x40]
    r11 = v6855;

    // 0x14245a5ea: add rsi, rax
    rsi = v8673;

    // 0x14245a5ff: add rax, qword ptr [rbp - 0xf8]
    rax = t479;

    // 0x14245a614: sub rcx, rax
    rcx = v8720;

    // 0x14245a61b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6911;

    // 0x14245a61f: sub rdx, rax
    rdx = v8734;

    // 0x14245a622: sub rdx, rcx
    rdx = v8736;

    // 0x14245a625: mov rsi, rdx
    rsi = v8744;

    // 0x14245a632: add rdx, rsi
    rdx = t480;

    // 0x14245a635: add rax, qword ptr [rbp - 0xa8]
    rax = v3794;

    // 0x14245a63c: add rax, rcx
    rax = v8764;

    // 0x14245a650: add rcx, rdx
    rcx = v8782;

    // 0x14245a665: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4878;

    // 0x14245a669: imul rax, rcx
    rax = t481;

    // 0x14245a677: imul rdx, rcx
    rdx = t482;

    // 0x14245a685: add rcx, rdx
    rcx = t483;

    // 0x14245a688: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8829;

    // 0x14245a68d: sub rdx, rcx
    rdx = t484;

    // 0x14245a69a: add rsi, rdx
    rsi = t485;

    // 0x14245a69d: imul rsi, qword ptr [rbp - 0x20]
    rsi = t486;

    // 0x14245a6a2: sub rdx, rsi
    rdx = t487;

    // 0x14245a6af: add rdi, rdx
    rdi = t488;

    // 0x14245a6b2: add rdi, 0x9a61c
    rdi = t489;

    // 0x14245a6c1: sub rdx, rdi
    rdx = v8863;

    // 0x14245a6ce: add r8, rdx
    r8 = t490;

    // 0x14245a6d5: sub rdx, r8
    rdx = v8893;

    // 0x14245a6e2: add r9, rdx
    r9 = t491;

    // 0x14245a6e9: sub rdx, r9
    rdx = v8915;

    // 0x14245a6f6: add r10, rdx
    r10 = t492;

    // 0x14245a6fd: add rax, qword ptr [rbp - 0x148]
    rax = t493;

    // 0x14245a704: add rax, rcx
    rax = t494;

    // 0x14245a707: add rax, rsi
    rax = t495;

    // 0x14245a70a: add rax, rdi
    rax = v8975;

    // 0x14245a70d: add rax, r8
    rax = v8983;

    // 0x14245a710: add rax, r9
    rax = v8991;

    // 0x14245a713: add rax, r10
    rax = v8999;

    // 0x14245a720: add rcx, rax
    rcx = t496;

    // 0x14245a723: add rcx, rbx
    rcx = t497;

    // 0x14245a72d: pop rbp
    rbp = v2057;

    // 0x140444b6b: mov rsp, r12
    rsp = v8429;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8444;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8457;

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
    rsi = v8470;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8483;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7999;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8687;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140444b7b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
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
    *(uint8_t*)0x7fff001fee77 = t505;
    *(uint8_t*)0x7fff001fee76 = t506;
    *(uint8_t*)0x7fff001fee75 = t507;
    *(uint8_t*)0x7fff001fee74 = t508;
    *(uint8_t*)0x7fff001fee73 = t509;
    *(uint8_t*)0x7fff001fee72 = t510;
    *(uint8_t*)0x7fff001fee71 = t511;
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
    *(uint8_t*)0x7fff001fee97 = t512;
    *(uint8_t*)0x7fff001fee96 = t513;
    *(uint8_t*)0x7fff001fee95 = t514;
    *(uint8_t*)0x7fff001fee94 = t515;
    *(uint8_t*)0x7fff001fee93 = t516;
    *(uint8_t*)0x7fff001fee92 = t517;
    *(uint8_t*)0x7fff001fee91 = t518;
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
    *(uint8_t*)0x7fff001feecf = t519;
    *(uint8_t*)0x7fff001feece = t520;
    *(uint8_t*)0x7fff001feecd = t521;
    *(uint8_t*)0x7fff001feecc = t522;
    *(uint8_t*)0x7fff001feecb = t523;
    *(uint8_t*)0x7fff001feeca = t524;
    *(uint8_t*)0x7fff001feec9 = t525;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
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
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t540;
    *(uint8_t*)0x7fff001fef3e = t541;
    *(uint8_t*)0x7fff001fef3d = t542;
    *(uint8_t*)0x7fff001fef3c = t543;
    *(uint8_t*)0x7fff001fef3b = t544;
    *(uint8_t*)0x7fff001fef3a = t545;
    *(uint8_t*)0x7fff001fef39 = t546;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t547;
    *(uint8_t*)0x7fff001fef46 = t548;
    *(uint8_t*)0x7fff001fef45 = t549;
    *(uint8_t*)0x7fff001fef44 = t550;
    *(uint8_t*)0x7fff001fef43 = t551;
    *(uint8_t*)0x7fff001fef42 = t552;
    *(uint8_t*)0x7fff001fef41 = t553;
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
    *(uint8_t*)0x7fff001fef67 = t554;
    *(uint8_t*)0x7fff001fef66 = t555;
    *(uint8_t*)0x7fff001fef65 = t556;
    *(uint8_t*)0x7fff001fef64 = t557;
    *(uint8_t*)0x7fff001fef63 = t558;
    *(uint8_t*)0x7fff001fef62 = t559;
    *(uint8_t*)0x7fff001fef61 = t560;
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
    *(uint8_t*)0x7fff001fef97 = t561;
    *(uint8_t*)0x7fff001fef96 = t562;
    *(uint8_t*)0x7fff001fef95 = t563;
    *(uint8_t*)0x7fff001fef94 = t564;
    *(uint8_t*)0x7fff001fef93 = t565;
    *(uint8_t*)0x7fff001fef92 = t566;
    *(uint8_t*)0x7fff001fef91 = t567;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t568;
    *(uint8_t*)0x7fff001fef9e = t569;
    *(uint8_t*)0x7fff001fef9d = t570;
    *(uint8_t*)0x7fff001fef9c = t571;
    *(uint8_t*)0x7fff001fef9b = t572;
    *(uint8_t*)0x7fff001fef9a = t573;
    *(uint8_t*)0x7fff001fef99 = t574;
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
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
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

    // 0x14045a45f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140112de4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140112df5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424593c3: push rbp
    *(uint8_t*)0x7fff001fee37 = t554;
    *(uint8_t*)0x7fff001fee36 = t555;
    *(uint8_t*)0x7fff001fee35 = t556;
    *(uint8_t*)0x7fff001fee34 = t557;
    *(uint8_t*)0x7fff001fee33 = t558;
    *(uint8_t*)0x7fff001fee32 = t559;
    *(uint8_t*)0x7fff001fee31 = t560;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424593ef: cmp r9, rax
    *(bytes<0>*)<sym> = 0x17f901c3bfbc7900;

    // 0x142459410: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2828;

    // 0x142459428: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2822;

    // 0x14245942f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2824;

    // 0x142459436: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2903;

    // 0x142459474: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf085cb57dc69e621;

    // 0x14245947b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2979;

    // 0x14245948b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf085cb57dc69e622;

    // 0x142459492: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3009;

    // 0x1424594c4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3050;

    // 0x142459508: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x53;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0x51;
    *(uint8_t*)0x7fff001fedbc = 0xdd;
    *(uint8_t*)0x7fff001fedbb = 0xe5;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0x4f;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x14245954b: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142459551: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x14245955b: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424595a7: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424595b4: cmp r13d, 0x8a20ef
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424595cd: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424595fa: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xd2;
    *(uint8_t*)0x7fff001fed16 = 0x39;
    *(uint8_t*)0x7fff001fed15 = 0x8a;
    *(uint8_t*)0x7fff001fed14 = 0x20;
    *(uint8_t*)0x7fff001fed13 = 0xef;
    *(uint8_t*)0x7fff001fed12 = 0x73;
    *(uint8_t*)0x7fff001fed11 = 0xa1;
    *(uint64_t*)0x7fff001fed10 = v3514;

    // 0x14245960f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3534;

    // 0x14245965a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t582;
    *(uint8_t*)0x7fff001fedb6 = t583;
    *(uint8_t*)0x7fff001fedb5 = t584;
    *(uint8_t*)0x7fff001fedb4 = t585;
    *(uint8_t*)0x7fff001fedb3 = t586;
    *(uint8_t*)0x7fff001fedb2 = t587;
    *(uint8_t*)0x7fff001fedb1 = t588;
    *(uint64_t*)0x7fff001fedb0 = v3605;

    // 0x142459677: lea r10d, [rax + rbx]
    *(bytes<0>*)<sym> = t589;

    // 0x14245967b: and r10d, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x142459690: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t591;
    *(uint8_t*)0x7fff001fed06 = t592;
    *(uint8_t*)0x7fff001fed05 = t593;
    *(uint8_t*)0x7fff001fed04 = t594;
    *(uint8_t*)0x7fff001fed03 = t595;
    *(uint8_t*)0x7fff001fed02 = t596;
    *(uint8_t*)0x7fff001fed01 = t597;
    *(uint64_t*)0x7fff001fed00 = v3620;

    // 0x14245969b: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t598;
    *(uint8_t*)0x7fff001fecf6 = t599;
    *(uint8_t*)0x7fff001fecf5 = t600;
    *(uint8_t*)0x7fff001fecf4 = t601;
    *(uint8_t*)0x7fff001fecf3 = t602;
    *(uint8_t*)0x7fff001fecf2 = t603;
    *(uint8_t*)0x7fff001fecf1 = t604;
    *(uint64_t*)0x7fff001fecf0 = v3679;

    // 0x1424596a4: cmp edx, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x1424596aa: lea edx, [rax + rdi]
    *(bytes<0>*)<sym> = t606;

    // 0x1424596b8: and edi, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x1424596c2: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t608;
    *(uint8_t*)0x7fff001fecfe = t609;
    *(uint8_t*)0x7fff001fecfd = t610;
    *(uint8_t*)0x7fff001fecfc = t611;
    *(uint8_t*)0x7fff001fecfb = t612;
    *(uint8_t*)0x7fff001fecfa = t613;
    *(uint8_t*)0x7fff001fecf9 = t614;
    *(uint64_t*)0x7fff001fecf8 = v3751;

    // 0x1424596d0: cmp ecx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x1424596d8: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x58;
    *(uint8_t*)0x7fff001fed8e = 0x78;
    *(uint8_t*)0x7fff001fed8d = 0x20;
    *(uint8_t*)0x7fff001fed8c = 0x27;
    *(uint8_t*)0x7fff001fed8b = 0xf0;
    *(uint8_t*)0x7fff001fed8a = 0x86;
    *(uint8_t*)0x7fff001fed89 = 0xb5;
    *(uint64_t*)0x7fff001fed88 = v3794;

    // 0x1424596e3: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t616;
    *(uint8_t*)0x7fff001fede6 = t617;
    *(uint8_t*)0x7fff001fede5 = t618;
    *(uint8_t*)0x7fff001fede4 = t619;
    *(uint8_t*)0x7fff001fede3 = t620;
    *(uint8_t*)0x7fff001fede2 = t621;
    *(uint8_t*)0x7fff001fede1 = t622;
    *(uint64_t*)0x7fff001fede0 = v3807;

    // 0x1424596eb: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t623;
    *(uint8_t*)0x7fff001fed26 = t624;
    *(uint8_t*)0x7fff001fed25 = t625;
    *(uint8_t*)0x7fff001fed24 = t626;
    *(uint8_t*)0x7fff001fed23 = t627;
    *(uint8_t*)0x7fff001fed22 = t628;
    *(uint8_t*)0x7fff001fed21 = t629;
    *(uint64_t*)0x7fff001fed20 = v3820;

    // 0x142459707: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t630;
    *(uint8_t*)0x7fff001fedce = t631;
    *(uint8_t*)0x7fff001fedcd = t632;
    *(uint8_t*)0x7fff001fedcc = t633;
    *(uint8_t*)0x7fff001fedcb = t634;
    *(uint8_t*)0x7fff001fedca = t635;
    *(uint8_t*)0x7fff001fedc9 = t636;
    *(uint64_t*)0x7fff001fedc8 = v3837;

    // 0x14245971d: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3854;

    // 0x142459721: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t607;

    // 0x142459730: movzx eax, al
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x142459755: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd0b9fe3c36375688;

    // 0x142459768: mov qword ptr [rax + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0xd2;
    *(uint8_t*)0x7fff001ff00e = 0x39;
    *(uint8_t*)0x7fff001ff00d = 0x8a;
    *(uint8_t*)0x7fff001ff00c = 0x20;
    *(uint8_t*)0x7fff001ff00b = 0xef;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0xa1;
    *(uint64_t*)0x7fff001ff008 = v3591;

    // 0x1424597b4: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x30;
    *(uint8_t*)0x7fff001fed0e = 0x39;
    *(uint8_t*)0x7fff001fed0d = 0x16;
    *(uint8_t*)0x7fff001fed0c = 0x57;
    *(uint8_t*)0x7fff001fed0b = 0xe9;
    *(uint8_t*)0x7fff001fed0a = 0x19;
    *(uint8_t*)0x7fff001fed09 = 0x93;
    *(uint64_t*)0x7fff001fed08 = v4024;

    // 0x1424597c9: movzx eax, dx
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x1424597cc: shr eax, 4
    *(bytes<0>*)<sym> = t641;

    // 0x1424597cf: mov ecx, edx
    *(bytes<0>*)<sym> = t642;

    // 0x1424597d1: shr ecx, 0xc
    *(bytes<0>*)<sym> = t643;

    // 0x1424597d4: shl ecx, 8
    *(bytes<0>*)<sym> = t644;

    // 0x1424597d7: movzx esi, al
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1424597da: or esi, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x1424597dc: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t648;
    *(uint8_t*)0x7fff001fed36 = t649;
    *(uint8_t*)0x7fff001fed35 = t650;
    *(uint8_t*)0x7fff001fed34 = t651;
    *(uint8_t*)0x7fff001fed33 = t652;
    *(uint8_t*)0x7fff001fed32 = t653;
    *(uint8_t*)0x7fff001fed31 = t654;
    *(uint64_t*)0x7fff001fed30 = v4085;

    // 0x1424597e3: and ecx, 0xf00
    *(bytes<0>*)<sym> = t655;

    // 0x1424597e9: and esi, 0xfff
    *(bytes<0>*)<sym> = t656;

    // 0x1424597ef: shl eax, 0xc
    *(bytes<0>*)<sym> = t657;

    // 0x1424597f2: mov r8d, edx
    *(bytes<0>*)<sym> = t642;

    // 0x1424597f8: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t658;
    *(uint8_t*)0x7fff001fed1e = t659;
    *(uint8_t*)0x7fff001fed1d = t660;
    *(uint8_t*)0x7fff001fed1c = t661;
    *(uint8_t*)0x7fff001fed1b = t662;
    *(uint8_t*)0x7fff001fed1a = t663;
    *(uint8_t*)0x7fff001fed19 = t664;
    *(uint64_t*)0x7fff001fed18 = v4045;

    // 0x1424597ff: and r8d, 0xf
    *(bytes<0>*)<sym> = t665;

    // 0x142459803: shl r8d, 8
    *(bytes<0>*)<sym> = t666;

    // 0x142459807: mov dword ptr [rbp - 0x88], r8d
    *(uint8_t*)0x7fff001fedab = t667;
    *(uint8_t*)0x7fff001fedaa = t668;
    *(uint8_t*)0x7fff001feda9 = t669;
    *(uint8_t*)0x7fff001feda8 = t670;
    *(uint32_t*)0x7fff001feda8 = v4151;

    // 0x14245980e: or eax, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x142459811: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x142459819: and eax, 0x1fff
    *(bytes<0>*)<sym> = t672;

    // 0x142459820: cmp bx, ax
    *(bytes<0>*)<sym> = t673;

    // 0x142459826: mov r8d, edi
    *(bytes<0>*)<sym> = t674;

    // 0x142459829: shr r8d, 0x10
    *(bytes<0>*)<sym> = t675;

    // 0x142459830: and edi, 0xfc
    *(bytes<0>*)<sym> = t676;

    // 0x142459839: and r8d, 0xff00
    *(bytes<0>*)<sym> = t677;

    // 0x142459840: or r8d, edi
    *(bytes<0>*)<sym> = t678;

    // 0x142459843: and ebx, 3
    *(bytes<0>*)<sym> = t679;

    // 0x142459846: or r8d, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x14245984b: shr edi, 1
    *(bytes<0>*)<sym> = t681;

    // 0x14245984d: cmp si, cx
    *(bytes<0>*)<sym> = t682;

    // 0x142459855: mov ecx, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x142459858: mov dword ptr [rbp - 0x84], r8d
    *(uint8_t*)0x7fff001fedaf = t684;
    *(uint8_t*)0x7fff001fedae = t685;
    *(uint8_t*)0x7fff001fedad = t686;
    *(uint8_t*)0x7fff001fedac = t687;
    *(uint32_t*)0x7fff001fedac = t683;

    // 0x14245985f: shl ecx, 0xb
    *(bytes<0>*)<sym> = t688;

    // 0x142459862: or ecx, edi
    *(bytes<0>*)<sym> = t689;

    // 0x142459864: add ecx, edx
    *(bytes<0>*)<sym> = t690;

    // 0x142459868: shl esi, 0xd
    *(bytes<0>*)<sym> = t691;

    // 0x14245986b: or esi, eax
    *(bytes<0>*)<sym> = t692;

    // 0x14245986d: mov eax, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x142459873: test ecx, 0x1fff
    *(bytes<0>*)<sym> = t693;

    // 0x142459880: movzx eax, dl
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x142459883: shl eax, 0x1a
    *(bytes<0>*)<sym> = t696;

    // 0x142459886: and esi, 0x3ffffff
    *(bytes<0>*)<sym> = t697;

    // 0x14245988c: or esi, eax
    *(bytes<0>*)<sym> = t698;

    // 0x14245988e: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = t699;
    *(uint8_t*)0x7fff001feda2 = t700;
    *(uint8_t*)0x7fff001feda1 = t701;
    *(uint8_t*)0x7fff001feda0 = t702;
    *(uint32_t*)0x7fff001feda0 = v4401;

    // 0x1424598be: mov ecx, edx
    *(bytes<0>*)<sym> = t703;

    // 0x1424598ed: mov ecx, edx
    *(bytes<0>*)<sym> = t704;

    // 0x14245992c: mov ecx, edx
    *(bytes<0>*)<sym> = t705;

    // 0x142459955: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t706;
    *(uint8_t*)0x7fff001fed2e = t707;
    *(uint8_t*)0x7fff001fed2d = t708;
    *(uint8_t*)0x7fff001fed2c = t709;
    *(uint8_t*)0x7fff001fed2b = t710;
    *(uint8_t*)0x7fff001fed2a = t711;
    *(uint8_t*)0x7fff001fed29 = t712;
    *(uint64_t*)0x7fff001fed28 = v3835;

    // 0x142459972: mov ecx, edx
    *(bytes<0>*)<sym> = t713;

    // 0x1424599b9: mov ecx, edx
    *(bytes<0>*)<sym> = t714;

    // 0x1424599d4: cmp r10, rax
    *(bytes<0>*)<sym> = t715;

    // 0x142459a05: mov ecx, edx
    *(bytes<0>*)<sym> = t716;

    // 0x142459a0a: and edi, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x142459a0c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t718;
    *(uint8_t*)0x7fff001fee06 = t719;
    *(uint8_t*)0x7fff001fee05 = t720;
    *(uint8_t*)0x7fff001fee04 = t721;
    *(uint8_t*)0x7fff001fee03 = t722;
    *(uint8_t*)0x7fff001fee02 = t723;
    *(uint8_t*)0x7fff001fee01 = t724;
    *(uint64_t*)0x7fff001fee00 = v4878;

    // 0x142459a33: mov ecx, edx
    *(bytes<0>*)<sym> = t725;

    // 0x142459a6c: mov ecx, edx
    *(bytes<0>*)<sym> = t726;

    // 0x142459ab1: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5076;

    // 0x142459acf: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t727;
    *(uint8_t*)0x7fff001fedde = t728;
    *(uint8_t*)0x7fff001feddd = t729;
    *(uint8_t*)0x7fff001feddc = t730;
    *(uint8_t*)0x7fff001feddb = t731;
    *(uint8_t*)0x7fff001fedda = t732;
    *(uint8_t*)0x7fff001fedd9 = t733;
    *(uint64_t*)0x7fff001fedd8 = v3833;

    // 0x142459ae9: mov ecx, edx
    *(bytes<0>*)<sym> = t734;

    // 0x142459b02: cmp r10, rcx
    *(bytes<0>*)<sym> = t735;

    // 0x142459b0d: movzx ecx, bl
    *(bytes<0>*)<sym> = t736;
    *(bytes<0>*)<sym> = t737;

    // 0x142459b10: and edx, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x142459b15: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t739;
    *(uint8_t*)0x7fff001fee16 = t740;
    *(uint8_t*)0x7fff001fee15 = t741;
    *(uint8_t*)0x7fff001fee14 = t742;
    *(uint8_t*)0x7fff001fee13 = t743;
    *(uint8_t*)0x7fff001fee12 = t744;
    *(uint8_t*)0x7fff001fee11 = t745;
    *(uint64_t*)0x7fff001fee10 = v5202;

    // 0x142459b3c: mov ecx, edx
    *(bytes<0>*)<sym> = t746;

    // 0x142459b9f: mov ecx, edx
    *(bytes<0>*)<sym> = t747;

    // 0x142459bcf: mov ecx, edx
    *(bytes<0>*)<sym> = t748;

    // 0x142459bee: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t749;
    *(uint8_t*)0x7fff001fed4e = t750;
    *(uint8_t*)0x7fff001fed4d = t751;
    *(uint8_t*)0x7fff001fed4c = t752;
    *(uint8_t*)0x7fff001fed4b = t753;
    *(uint8_t*)0x7fff001fed4a = t754;
    *(uint8_t*)0x7fff001fed49 = t755;
    *(uint64_t*)0x7fff001fed48 = v5457;

    // 0x142459c19: mov ecx, edx
    *(bytes<0>*)<sym> = t756;

    // 0x142459c29: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t757;
    *(uint8_t*)0x7fff001fed7e = t758;
    *(uint8_t*)0x7fff001fed7d = t759;
    *(uint8_t*)0x7fff001fed7c = t760;
    *(uint8_t*)0x7fff001fed7b = t761;
    *(uint8_t*)0x7fff001fed7a = t762;
    *(uint8_t*)0x7fff001fed79 = t763;
    *(uint64_t*)0x7fff001fed78 = v5533;

    // 0x142459c54: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5581;

    // 0x142459c5f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5594;

    // 0x142459c78: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5632;

    // 0x142459ca3: mov ecx, edx
    *(bytes<0>*)<sym> = t764;

    // 0x142459cbf: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t765;
    *(uint8_t*)0x7fff001fed56 = t766;
    *(uint8_t*)0x7fff001fed55 = t767;
    *(uint8_t*)0x7fff001fed54 = t768;
    *(uint8_t*)0x7fff001fed53 = t769;
    *(uint8_t*)0x7fff001fed52 = t770;
    *(uint8_t*)0x7fff001fed51 = t771;
    *(uint64_t*)0x7fff001fed50 = v5710;

    // 0x142459ce1: mov r10d, eax
    *(bytes<0>*)<sym> = t772;

    // 0x142459ce9: and r10d, edx
    *(bytes<0>*)<sym> = t773;

    // 0x142459cec: lea r11d, [rcx + rax]
    *(bytes<0>*)<sym> = t774;

    // 0x142459cf0: and r11d, edx
    *(bytes<0>*)<sym> = t775;

    // 0x142459cfa: mov esi, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x142459cfd: and esi, edx
    *(bytes<0>*)<sym> = t777;

    // 0x142459d0e: cmp r10d, r11d
    *(bytes<0>*)<sym> = t778;

    // 0x142459d14: add r8d, edx
    *(bytes<0>*)<sym> = t779;

    // 0x142459d17: add r15d, r8d
    *(bytes<0>*)<sym> = t780;

    // 0x142459d2e: and r10d, r12d
    *(bytes<0>*)<sym> = t781;

    // 0x142459d31: cmp esi, r10d
    *(bytes<0>*)<sym> = t782;

    // 0x142459d37: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t783;

    // 0x142459d49: movzx eax, dl
    *(bytes<0>*)<sym> = t784;
    *(bytes<0>*)<sym> = t785;

    // 0x142459d8a: mov ecx, edx
    *(bytes<0>*)<sym> = t786;

    // 0x142459dba: mov ecx, edx
    *(bytes<0>*)<sym> = t787;

    // 0x142459dd5: cmp rsi, rcx
    *(bytes<0>*)<sym> = t788;

    // 0x142459ddb: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6101;

    // 0x142459e0a: mov ecx, edx
    *(bytes<0>*)<sym> = t789;

    // 0x142459e28: cmp r15, rcx
    *(bytes<0>*)<sym> = t790;

    // 0x142459e2e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6203;

    // 0x142459e45: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t791;
    *(uint8_t*)0x7fff001fed5e = t792;
    *(uint8_t*)0x7fff001fed5d = t793;
    *(uint8_t*)0x7fff001fed5c = t794;
    *(uint8_t*)0x7fff001fed5b = t795;
    *(uint8_t*)0x7fff001fed5a = t796;
    *(uint8_t*)0x7fff001fed59 = t797;
    *(uint64_t*)0x7fff001fed58 = v5967;

    // 0x142459e60: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0xb8;

    // 0x142459e67: mov ecx, edx
    *(bytes<0>*)<sym> = t798;

    // 0x142459e87: cmp r15, rcx
    *(bytes<0>*)<sym> = t799;

    // 0x142459e8e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6327;

    // 0x142459ebf: mov ecx, edx
    *(bytes<0>*)<sym> = t800;

    // 0x142459eca: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6391;

    // 0x142459ed8: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t801;
    *(uint8_t*)0x7fff001fed3e = t802;
    *(uint8_t*)0x7fff001fed3d = t803;
    *(uint8_t*)0x7fff001fed3c = t804;
    *(uint8_t*)0x7fff001fed3b = t805;
    *(uint8_t*)0x7fff001fed3a = t806;
    *(uint8_t*)0x7fff001fed39 = t807;
    *(uint64_t*)0x7fff001fed38 = v6420;

    // 0x142459f01: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6472;

    // 0x142459f3f: mov ecx, esi
    *(bytes<0>*)<sym> = t808;

    // 0x142459f74: mov ecx, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x142459fad: mov ecx, esi
    *(bytes<0>*)<sym> = t810;

    // 0x142459fda: mov ebx, r15d
    *(bytes<0>*)<sym> = t811;

    // 0x142459fe3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6736;

    // 0x14245a014: mov ecx, esi
    *(bytes<0>*)<sym> = t812;

    // 0x14245a030: cmp r11, rcx
    *(bytes<0>*)<sym> = t813;

    // 0x14245a064: mov ecx, esi
    *(bytes<0>*)<sym> = t814;

    // 0x14245a073: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t815;
    *(uint8_t*)0x7fff001fedce = t816;
    *(uint8_t*)0x7fff001fedcd = t817;
    *(uint8_t*)0x7fff001fedcc = t818;
    *(uint8_t*)0x7fff001fedcb = t819;
    *(uint8_t*)0x7fff001fedca = t820;
    *(uint8_t*)0x7fff001fedc9 = t821;
    *(uint64_t*)0x7fff001fedc8 = v6911;

    // 0x14245a0bc: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6855;

    // 0x14245a0d0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t822;
    *(uint8_t*)0x7fff001fedee = t823;
    *(uint8_t*)0x7fff001feded = t824;
    *(uint8_t*)0x7fff001fedec = t825;
    *(uint8_t*)0x7fff001fedeb = t826;
    *(uint8_t*)0x7fff001fedea = t827;
    *(uint8_t*)0x7fff001fede9 = t828;
    *(uint64_t*)0x7fff001fede8 = v7044;

    // 0x14245a15e: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t829;
    *(uint8_t*)0x7fff001fede6 = t830;
    *(uint8_t*)0x7fff001fede5 = t831;
    *(uint8_t*)0x7fff001fede4 = t832;
    *(uint8_t*)0x7fff001fede3 = t833;
    *(uint8_t*)0x7fff001fede2 = t834;
    *(uint8_t*)0x7fff001fede1 = t835;
    *(uint64_t*)0x7fff001fede0 = v7233;

    // 0x14245a169: shl eax, 0xc
    *(bytes<0>*)<sym> = t836;

    // 0x14245a16c: add eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t837;

    // 0x14245a172: mov r8d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t683;

    // 0x14245a17c: shl esi, 0x18
    *(bytes<0>*)<sym> = t838;

    // 0x14245a17f: and eax, 0xffff00
    *(bytes<0>*)<sym> = t839;

    // 0x14245a184: or eax, esi
    *(bytes<0>*)<sym> = t840;

    // 0x14245a1ac: and ebx, 0x1fffff00
    *(bytes<0>*)<sym> = t841;

    // 0x14245a1b7: and eax, ecx
    *(bytes<0>*)<sym> = t842;

    // 0x14245a1b9: shr r8d, 5
    *(bytes<0>*)<sym> = t843;

    // 0x14245a1bd: and r8d, 7
    *(bytes<0>*)<sym> = t844;

    // 0x14245a1c1: cmp eax, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x14245a1c9: adc ebx, 0
    *(bytes<0>*)<sym> = t846;

    // 0x14245a1cc: cmp eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245a1df: cmp ecx, ebx
    *(bytes<0>*)<sym> = t847;

    // 0x14245a1e5: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245a1ec: movzx r8d, r9b
    *(bytes<0>*)<sym> = t848;
    *(bytes<0>*)<sym> = t849;

    // 0x14245a26e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t850;
    *(uint8_t*)0x7fff001fedc6 = t851;
    *(uint8_t*)0x7fff001fedc5 = t852;
    *(uint8_t*)0x7fff001fedc4 = t853;
    *(uint8_t*)0x7fff001fedc3 = t854;
    *(uint8_t*)0x7fff001fedc2 = t855;
    *(uint8_t*)0x7fff001fedc1 = t856;
    *(uint64_t*)0x7fff001fedc0 = v7626;

    // 0x14245a28d: and ecx, esi
    *(bytes<0>*)<sym> = t857;

    // 0x14245a2e6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t858;
    *(uint8_t*)0x7fff001fedd6 = t859;
    *(uint8_t*)0x7fff001fedd5 = t860;
    *(uint8_t*)0x7fff001fedd4 = t861;
    *(uint8_t*)0x7fff001fedd3 = t862;
    *(uint8_t*)0x7fff001fedd2 = t863;
    *(uint8_t*)0x7fff001fedd1 = t864;
    *(uint64_t*)0x7fff001fedd0 = v7760;

    // 0x14245a32c: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t865;
    *(uint8_t*)0x7fff001fedde = t866;
    *(uint8_t*)0x7fff001feddd = t867;
    *(uint8_t*)0x7fff001feddc = t868;
    *(uint8_t*)0x7fff001feddb = t869;
    *(uint8_t*)0x7fff001fedda = t870;
    *(uint8_t*)0x7fff001fedd9 = t871;
    *(uint64_t*)0x7fff001fedd8 = v7829;

    // 0x14245a3fa: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t872;
    *(uint8_t*)0x7fff001fedfe = t873;
    *(uint8_t*)0x7fff001fedfd = t874;
    *(uint8_t*)0x7fff001fedfc = t875;
    *(uint8_t*)0x7fff001fedfb = t876;
    *(uint8_t*)0x7fff001fedfa = t877;
    *(uint8_t*)0x7fff001fedf9 = t878;
    *(uint64_t*)0x7fff001fedf8 = v8075;

    // 0x14245a426: mov ecx, ebx
    *(bytes<0>*)<sym> = t879;

    // 0x14245a42b: mov ecx, edx
    *(bytes<0>*)<sym> = t880;

    // 0x14245a457: mov ecx, ebx
    *(bytes<0>*)<sym> = t879;

    // 0x14245a45c: mov ecx, edx
    *(bytes<0>*)<sym> = t881;

    // 0x14245a4ae: mov r12d, r10d
    *(bytes<0>*)<sym> = t882;

    // 0x14245a4b7: and r12d, r14d
    *(bytes<0>*)<sym> = t883;

    // 0x14245a4c1: lea ecx, [r10 + rax]
    *(bytes<0>*)<sym> = t884;

    // 0x14245a4c5: and ecx, r14d
    *(bytes<0>*)<sym> = t885;

    // 0x14245a4cf: mov ebx, r13d
    *(bytes<0>*)<sym> = t886;

    // 0x14245a4d2: and ebx, r14d
    *(bytes<0>*)<sym> = t887;

    // 0x14245a4dc: cmp r12d, ecx
    *(bytes<0>*)<sym> = t888;

    // 0x14245a4fa: mov dword ptr [r12 + r15], r14d
    *(uint8_t*)0x7fff001fece3 = t699;
    *(uint8_t*)0x7fff001fece2 = t700;
    *(uint8_t*)0x7fff001fece1 = t701;
    *(uint8_t*)0x7fff001fece0 = t702;
    *(uint32_t*)0x7fff001fece0 = v4401;

    // 0x14245a505: add r15d, eax
    *(bytes<0>*)<sym> = t889;

    // 0x14245a508: add r13d, r15d
    *(bytes<0>*)<sym> = t890;

    // 0x14245a50b: and edx, r13d
    *(bytes<0>*)<sym> = t891;

    // 0x14245a520: cmp ebx, edx
    *(bytes<0>*)<sym> = t892;

    // 0x14245a52d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t893;
    *(uint8_t*)0x7fff001fee46 = t894;
    *(uint8_t*)0x7fff001fee45 = t895;
    *(uint8_t*)0x7fff001fee44 = t896;
    *(uint8_t*)0x7fff001fee43 = t897;
    *(uint8_t*)0x7fff001fee42 = t898;
    *(uint8_t*)0x7fff001fee41 = t899;
    *(uint64_t*)0x7fff001fee40 = v8431;

    // 0x14245a535: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t900;
    *(uint8_t*)0x7fff001fee4e = t901;
    *(uint8_t*)0x7fff001fee4d = t902;
    *(uint8_t*)0x7fff001fee4c = t903;
    *(uint8_t*)0x7fff001fee4b = t904;
    *(uint8_t*)0x7fff001fee4a = t905;
    *(uint8_t*)0x7fff001fee49 = t906;
    *(uint64_t*)0x7fff001fee48 = v8444;

    // 0x14245a53e: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t907;
    *(uint8_t*)0x7fff001fee76 = t908;
    *(uint8_t*)0x7fff001fee75 = t909;
    *(uint8_t*)0x7fff001fee74 = t910;
    *(uint8_t*)0x7fff001fee73 = t911;
    *(uint8_t*)0x7fff001fee72 = t912;
    *(uint8_t*)0x7fff001fee71 = t913;
    *(uint64_t*)0x7fff001fee70 = v8457;

    // 0x14245a547: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t914;
    *(uint8_t*)0x7fff001feece = t915;
    *(uint8_t*)0x7fff001feecd = t916;
    *(uint8_t*)0x7fff001feecc = t917;
    *(uint8_t*)0x7fff001feecb = t918;
    *(uint8_t*)0x7fff001feeca = t919;
    *(uint8_t*)0x7fff001feec9 = t920;
    *(uint64_t*)0x7fff001feec8 = v8470;

    // 0x14245a553: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t921;
    *(uint8_t*)0x7fff001fef2e = t922;
    *(uint8_t*)0x7fff001fef2d = t923;
    *(uint8_t*)0x7fff001fef2c = t924;
    *(uint8_t*)0x7fff001fef2b = t925;
    *(uint8_t*)0x7fff001fef2a = t926;
    *(uint8_t*)0x7fff001fef29 = t927;
    *(uint64_t*)0x7fff001fef28 = v8483;

    // 0x14245a55e: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t928;
    *(uint8_t*)0x7fff001fef36 = t929;
    *(uint8_t*)0x7fff001fef35 = t930;
    *(uint8_t*)0x7fff001fef34 = t931;
    *(uint8_t*)0x7fff001fef33 = t932;
    *(uint8_t*)0x7fff001fef32 = t933;
    *(uint8_t*)0x7fff001fef31 = t934;
    *(uint64_t*)0x7fff001fef30 = v7999;

    // 0x14245a566: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t935;

    // 0x14245a586: movzx eax, al
    *(bytes<0>*)<sym> = t936;
    *(bytes<0>*)<sym> = t937;

    // 0x14245a5ed: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t938;
    *(uint8_t*)0x7fff001fefb6 = t939;
    *(uint8_t*)0x7fff001fefb5 = t940;
    *(uint8_t*)0x7fff001fefb4 = t941;
    *(uint8_t*)0x7fff001fefb3 = t942;
    *(uint8_t*)0x7fff001fefb2 = t943;
    *(uint8_t*)0x7fff001fefb1 = t944;
    *(uint64_t*)0x7fff001fefb0 = v8687;

    // 0x14245a653: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x69;
    *(uint8_t*)0x7fff001fefde = 0x6d;
    *(uint8_t*)0x7fff001fefdd = 0xfb;
    *(uint8_t*)0x7fff001fefdc = 0x38;
    *(uint8_t*)0x7fff001fefdb = 0x88;
    *(uint8_t*)0x7fff001fefda = 0xcb;
    *(uint8_t*)0x7fff001fefd9 = 0x45;
    *(uint64_t*)0x7fff001fefd8 = v8794;

    // 0x140444b6e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x140444b73;

    // 0x140444b7b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x140444b7f;

    // 0xd2398a20ef73a131: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t945;
    *(uint8_t*)0xd2398a20ef73a131 = t945;

    // 0xd2398a20ef73a133: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t946;
    *(uint8_t*)0xd2398a20ef73a131 = t946;

    // 0xd2398a20ef73a135: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t947;
    *(uint8_t*)0xd2398a20ef73a131 = t947;

    // 0xd2398a20ef73a137: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t948;
    *(uint8_t*)0xd2398a20ef73a131 = t948;

    // 0xd2398a20ef73a139: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t949;
    *(uint8_t*)0xd2398a20ef73a131 = t949;

    // 0xd2398a20ef73a13b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t950;
    *(uint8_t*)0xd2398a20ef73a131 = t950;

    // 0xd2398a20ef73a13d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t951;
    *(uint8_t*)0xd2398a20ef73a131 = t951;

    // 0xd2398a20ef73a13f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t952;
    *(uint8_t*)0xd2398a20ef73a131 = t952;

    // 0xd2398a20ef73a141: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t953;
    *(uint8_t*)0xd2398a20ef73a131 = t953;

    // 0xd2398a20ef73a143: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t954;
    *(uint8_t*)0xd2398a20ef73a131 = t954;

    // 0xd2398a20ef73a145: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t955;
    *(uint8_t*)0xd2398a20ef73a131 = t955;

    // 0xd2398a20ef73a147: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t956;
    *(uint8_t*)0xd2398a20ef73a131 = t956;

    // 0xd2398a20ef73a149: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t957;
    *(uint8_t*)0xd2398a20ef73a131 = t957;

    // 0xd2398a20ef73a14b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t958;
    *(uint8_t*)0xd2398a20ef73a131 = t958;

    // 0xd2398a20ef73a14d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t959;
    *(uint8_t*)0xd2398a20ef73a131 = t959;

    // 0xd2398a20ef73a14f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t960;
    *(uint8_t*)0xd2398a20ef73a131 = t960;

    // 0xd2398a20ef73a151: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t961;
    *(uint8_t*)0xd2398a20ef73a131 = t961;

    // 0xd2398a20ef73a153: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t962;
    *(uint8_t*)0xd2398a20ef73a131 = t962;

    // 0xd2398a20ef73a155: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t963;
    *(uint8_t*)0xd2398a20ef73a131 = t963;

    // 0xd2398a20ef73a157: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t964;
    *(uint8_t*)0xd2398a20ef73a131 = t964;

    // 0xd2398a20ef73a159: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t965;
    *(uint8_t*)0xd2398a20ef73a131 = t965;

    // 0xd2398a20ef73a15b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t966;
    *(uint8_t*)0xd2398a20ef73a131 = t966;

    // 0xd2398a20ef73a15d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t967;
    *(uint8_t*)0xd2398a20ef73a131 = t967;

    // 0xd2398a20ef73a15f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t968;
    *(uint8_t*)0xd2398a20ef73a131 = t968;

    // 0xd2398a20ef73a161: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t969;
    *(uint8_t*)0xd2398a20ef73a131 = t969;

    // 0xd2398a20ef73a163: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t970;
    *(uint8_t*)0xd2398a20ef73a131 = t970;

    // 0xd2398a20ef73a165: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t971;
    *(uint8_t*)0xd2398a20ef73a131 = t971;

    // 0xd2398a20ef73a167: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t972;
    *(uint8_t*)0xd2398a20ef73a131 = t972;

    // 0xd2398a20ef73a169: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t973;
    *(uint8_t*)0xd2398a20ef73a131 = t973;

    // 0xd2398a20ef73a16b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t974;
    *(uint8_t*)0xd2398a20ef73a131 = t974;

    // 0xd2398a20ef73a16d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t975;
    *(uint8_t*)0xd2398a20ef73a131 = t975;

    // 0xd2398a20ef73a16f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t976;
    *(uint8_t*)0xd2398a20ef73a131 = t976;

    // 0xd2398a20ef73a171: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t977;
    *(uint8_t*)0xd2398a20ef73a131 = t977;

    // 0xd2398a20ef73a173: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t978;
    *(uint8_t*)0xd2398a20ef73a131 = t978;

    // 0xd2398a20ef73a175: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t979;
    *(uint8_t*)0xd2398a20ef73a131 = t979;

    // 0xd2398a20ef73a177: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t980;
    *(uint8_t*)0xd2398a20ef73a131 = t980;

    // 0xd2398a20ef73a179: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t981;
    *(uint8_t*)0xd2398a20ef73a131 = t981;

    // 0xd2398a20ef73a17b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t982;
    *(uint8_t*)0xd2398a20ef73a131 = t982;

    // 0xd2398a20ef73a17d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t983;
    *(uint8_t*)0xd2398a20ef73a131 = t983;

    // 0xd2398a20ef73a17f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t984;
    *(uint8_t*)0xd2398a20ef73a131 = t984;

    // 0xd2398a20ef73a181: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t985;
    *(uint8_t*)0xd2398a20ef73a131 = t985;

    // 0xd2398a20ef73a183: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t986;
    *(uint8_t*)0xd2398a20ef73a131 = t986;

    // 0xd2398a20ef73a185: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t987;
    *(uint8_t*)0xd2398a20ef73a131 = t987;
```
