# Devirtualized pseudocode — chain driver_14042998e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042998e` |
| seed | `0xd2a290224083e7d1` |
| insns_emulated | `4000` |
| expected_insns | `4750` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1405d1568` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3359 |
| raw mem_writes | 4171 |
| stmts after lifting | 7530 |
| constant-only writes before fold | 5015 |
| constant-only writes after fold  | 5015 |
| byte-stores coalesced | 433 |
| stmts killed by DCE | 3495 |
| CSE duplicate RHS avoided | 209 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x3f70ad072351a8f6
   rcx = 0x8
   rdx = 0x672b6555a95256c5
   r12 = 0x7fff001fef18
   r13 = 0x0
   rsp = 0x7fff001feda0
   rip = 0x1405d156c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3514)
    t2 = zext<?>(v3517)
    t3 = zext<?>(v3525)
    t4 = zext<?>(v3528)
    t5 = (v3536 >> 0x16)
    t6 = zext<?>(v3556)
    t7 = zext<?>(v3559)
    t8 = zext<?>(v3575)
    t9 = zext<?>(v3584)
   t10 = (v3576 << 0x16)
   t11 = (v3529 | v3592)
   t12 = (v3283 >> 0x2c)
   t13 = zext<?>(v3625)
   t14 = (v3634 & v3599)
   t15 = (v3626 << 0x2c)
   t16 = (v3636 | v3643)
   t17 = (v3668 - v3650)
   t18 = (v4143 ^ v4139)
   t19 = (v4145 * v4139)
   t20 = (v4156 >> 0x3c)
   t21 = (v4165 >> 0x20)
   t22 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t23 = (v4174 ^ v4152)
   t24 = (v4190 ^ v4188)
   t25 = (v4192 * v4188)
   t26 = (v4203 >> 0x3c)
   t27 = (v4212 >> 0x20)
   t28 = (v4214 >> (zext<64>(extract<7:0>(v4205)) & 0x3f))
   t29 = (v4181 * v4139)
   t30 = (v4221 ^ v4199)
   t31 = (v4232 * v4188)
   t32 = (v4239 ^ v4228)
   t33 = (v4252 ^ v4250)
   t34 = (v4254 * v4250)
   t35 = (v4265 >> 0x3c)
   t36 = (v4274 >> 0x20)
   t37 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t38 = (v4290 ^ v4243)
   t39 = (v4283 ^ v4261)
   t40 = (v4312 * v4250)
   t41 = (v4319 ^ v4228)
   t42 = (v4330 ^ v4323)
   t43 = (v4434 | v4339)
   t44 = concat(extract<63:8>(v4323), ((v4441 == 1) ? 0x1 : 0x0))
   t45 = (v4447 ^ v4445)
   t46 = (v4451 * v4445)
   t47 = (v4462 >> 0x3c)
   t48 = (v4471 >> 0x20)
   t49 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t50 = (v4480 ^ v4458)
   t51 = (v4487 * v4445)
   t52 = (v4494 ^ v4228)
   t53 = (v4514 ^ v4507)
   t54 = concat(0x0, ((v4521 == 1) ? 0x1 : 0x0))
   t55 = (v4562 ^ v4560)
   t56 = (v4564 * v4560)
   t57 = (v4575 >> 0x3c)
   t58 = (v4584 >> 0x20)
   t59 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t60 = (v4593 ^ v4571)
   t61 = (v4600 * v4560)
   t62 = (v4607 ^ v4228)
   t63 = (v4647 + v4639)
   t64 = (v4661 ^ v4657)
   t65 = (v4663 * v4657)
   t66 = (v4674 >> 0x3c)
   t67 = (v4683 >> 0x20)
   t68 = (v4685 >> (zext<64>(extract<7:0>(v4676)) & 0x3f))
   t69 = (v4692 ^ v4670)
   t70 = (v4711 * v4657)
   t71 = (v4724 ^ v4722)
   t72 = (v4726 * v4722)
   t73 = (v4737 >> 0x3c)
   t74 = (v4746 >> 0x20)
   t75 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t76 = (v4755 ^ v4733)
   t77 = (v4762 * v4722)
   t78 = (v4769 ^ v4718)
   t79 = (v4782 ^ v4780)
   t80 = (v4786 * v4780)
   t81 = (v4797 >> 0x3c)
   t82 = (v4806 >> 0x20)
   t83 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
   t84 = (v4822 ^ v4773)
   t85 = (v4815 ^ v4793)
   t86 = (v4831 * v4780)
   t87 = (v4838 ^ v4718)
   t88 = (v4849 ^ v4842)
   t89 = concat(extract<63:8>(v4507), 0x0)
   t90 = (v4851 | v4824)
   t91 = concat(0xd465f5, ((v4913 == 1) ? 0x1 : 0x0))
   t92 = (v4919 ^ v4917)
   t93 = (v4923 * v4917)
   t94 = (v4934 >> 0x3c)
   t95 = (v4943 >> 0x20)
   t96 = (v4945 >> (zext<64>(extract<7:0>(v4936)) & 0x3f))
   t97 = (v4952 ^ v4930)
   t98 = (v4985 * v4917)
   t99 = (v4992 ^ v4718)
  t100 = concat(0x0, ((v5018 == 1) ? 0x1 : 0x0))
  t101 = (v4921 ^ v5046)
  t102 = (v5048 * v5046)
  t103 = (v5059 >> 0x3c)
  t104 = (v5068 >> 0x20)
  t105 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t106 = (v5077 ^ v5055)
  t107 = (v5084 * v5046)
  t108 = (v5091 ^ v4718)
  t109 = (v5143 + v5135)
  t110 = (v5182 ^ v5178)
  t111 = (v5184 * v5178)
  t112 = (v5195 >> 0x3c)
  t113 = (v5204 >> 0x20)
  t114 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
  t115 = (v5213 ^ v5191)
  t116 = (v5230 * v5178)
  t117 = (v5243 ^ v5241)
  t118 = (v5245 * v5241)
  t119 = (v5256 >> 0x3c)
  t120 = (v5265 >> 0x20)
  t121 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t122 = (v5274 ^ v5252)
  t123 = (v5281 * v5241)
  t124 = (v5288 ^ v5237)
  t125 = (v5301 ^ v5299)
  t126 = (v5305 * v5299)
  t127 = (v5316 >> 0x3c)
  t128 = (v5325 >> 0x20)
  t129 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
  t130 = (v5341 ^ v5292)
  t131 = (v5334 ^ v5312)
  t132 = (v5350 * v5299)
  t133 = (v5357 ^ v5237)
  t134 = (v5368 ^ v5361)
  t135 = (v5370 | v5343)
  t136 = concat(extract<63:8>(v5407), ((v5412 == 1) ? 0x1 : 0x0))
  t137 = (v5418 ^ v5416)
  t138 = (v5420 * v5416)
  t139 = (v5431 >> 0x3c)
  t140 = (v5440 >> 0x20)
  t141 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
  t142 = concat(extract<63:8>(v5407), 0x0)
  t143 = (v5449 ^ v5427)
  t144 = (v5463 * v5416)
  t145 = (v5470 ^ v5237)
  t146 = concat(0x0, ((v5496 == 1) ? 0x1 : 0x0))
  t147 = (v5504 ^ v5502)
  t148 = (v5506 * v5502)
  t149 = (v5517 >> 0x3c)
  t150 = (v5526 >> 0x20)
  t151 = (v5528 >> (zext<64>(extract<7:0>(v5519)) & 0x3f))
  t152 = (v5535 ^ v5513)
  t153 = (v5551 * v5502)
  t154 = (v5558 ^ v5237)
  t155 = (v5611 + v5603)
  t156 = (v5682 | v4292)
  t157 = (v5699 * v5695)
  t158 = (v5684 | v4332)
  t159 = concat(extract<63:8>(v5736), ((v5741 == 0) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v5736), (((v5741 == 0) ? 0x1 : 0x0) | 0x1))
  t161 = concat(extract<63:8>(v5736), ((((v5741 == 0) ? 0x1 : 0x0) | 0x1) & 0xa1))
  t162 = zext<?>(v5760)
  t163 = (v5770 * v5697)
  t164 = (v5778 * v5772)
  t165 = (v5780 + v5701)
  t166 = (v5697 * v5776)
  t167 = (v5796 * v5772)
  t168 = (v5798 + v5792)
  t169 = (v5890 * v5886)
  t170 = (v5763 * v5888)
  t171 = (v5902 * v5896)
  t172 = (v5904 + v5892)
  t173 = (v5888 * v5900)
  t174 = (v5922 & v5924)
  t175 = (v5926 + v5926)
  t176 = (v5941 + v5924)
  t177 = (v5943 - v5933)
  t178 = (v5963 & v5961)
  t179 = (v5951 & v5961)
  t180 = (v5979 >> 0x2a)
  t181 = (v5924 >> 0x29)
  t182 = zext<?>(v5995)
  t183 = zext<?>(v6011)
  t184 = (v5953 & v5961)
  t185 = zext<?>(v6035)
  t186 = zext<?>(v6044)
  t187 = (v6045 << 0x2a)
  t188 = (v6053 | v6020)
  t189 = (v6067 * v5896)
  t190 = (v6069 + v5920)
  t191 = (v6073 + v6060)
  t192 = (v6060 * v5886)
  t193 = (v6083 + v6073)
  t194 = (v6372 - v6379)
  t195 = (v6389 + v6381)
  t196 = (v6525 * v6505)
  t197 = (v6592 + v6584)
  t198 = (v6656 + v6648)
  t199 = (v6694 + v6686)
  t200 = (v11095 >> 0x2)
  t201 = zext<?>(v11121)
  t202 = zext<?>(v11222)
  t203 = zext<?>(v11239)
  t204 = zext<?>(v11249)
  t205 = zext<?>(v11263)
  t206 = zext<?>(v11271)
  t207 = zext<?>(v11280)
  t208 = zext<?>(v11289)
  t209 = zext<?>(v11297)
  t210 = zext<?>(v11306)
  t211 = zext<?>(v11309)
  t212 = zext<?>(v11318)
  t213 = zext<?>(v11377)
  t214 = zext<?>(v11400)
  t215 = zext<?>(v11439)
  t216 = zext<?>(v11517)
  t217 = zext<?>(v11543)
  t218 = concat(extract<63:16>(v11566), (extract<15:0>(v11377) + zext<?>(v11560)))
  t219 = zext<?>(v11576)
  t220 = zext<?>(v11585)
  t221 = concat(0x0, (((~(v11602) & ~(v11606)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v11610)
  t223 = zext<?>(v11621)
  t224 = zext<?>(v11630)
  t225 = zext<?>(v11641)
  t226 = zext<?>(v11649)
  t227 = zext<?>(v11688)
  t228 = zext<?>(v11727)
  t229 = concat(extract<63:8>(v11751), extract<7:0>(v11688))
  t230 = zext<?>(v11763)
  t231 = zext<?>(v11771)
  t232 = concat(0x0, extract<7:0>(v11688))
  t233 = concat(extract<63:8>(v11751), 0x1)
  t234 = zext<?>(v11883)
  t235 = concat(extract<63:8>(v11884), (extract<7:0>((v11875 + v11875)) & 0x56))
  t236 = concat(extract<63:8>(v11751), (((~(v11895) & ~(v11899)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v11903)
  t238 = concat(extract<63:16>(v11904), (extract<15:0>(v11608) | extract<15:0>(v11585)))
  t239 = concat(0x0, ((v11911 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, ((((~(v11602) & ~(v11606)) == 1) ? 0x1 : 0x0) & ((v11911 == 1) ? 0x1 : 0x0)))
  t241 = concat(0x0, (((((~(v11602) & ~(v11606)) == 1) ? 0x1 : 0x0) & ((v11911 == 1) ? 0x1 : 0x0)) | (((~(v11895) & ~(v11899)) == 1) ? 0x1 : 0x0)))
  t242 = concat(0x0, ((((((~(v11602) & ~(v11606)) == 1) ? 0x1 : 0x0) & ((v11911 == 1) ? 0x1 : 0x0)) | (((~(v11895) & ~(v11899)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v11875 + v11875)) & 0x56)))
  t243 = concat(0x0, (extract<7:0>(v11688) + zext<?>(v11938)))
  t244 = concat(0x0, ((extract<7:0>(v11688) + zext<?>(v11938)) - ((((((~(v11602) & ~(v11606)) == 1) ? 0x1 : 0x0) & ((v11911 == 1) ? 0x1 : 0x0)) | (((~(v11895) & ~(v11899)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v11875 + v11875)) & 0x56))))
  t245 = concat(0x0, (((extract<7:0>(v11688) + zext<?>(v11938)) - ((((((~(v11602) & ~(v11606)) == 1) ? 0x1 : 0x0) & ((v11911 == 1) ? 0x1 : 0x0)) | (((~(v11895) & ~(v11899)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v11875 + v11875)) & 0x56))) + 0xab))
  t246 = zext<?>(v11969)
  t247 = zext<?>(v11972)
  t248 = zext<?>(v11984)
  t249 = zext<?>(v11992)
  t250 = zext<?>(v13210)
  t251 = zext<?>(v13218)
  t252 = zext<?>(v13229)
  t253 = zext<?>(v13240)
  t254 = zext<?>(v13378)
  t255 = zext<?>(v13393)
  t256 = zext<?>(v13408)
  t257 = zext<?>(v13427)
  t258 = zext<?>(v13442)
  t259 = zext<?>(v13457)
  t260 = concat(0x0, (((~(v14506) & ~(v14510)) == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v14514)
  t262 = zext<?>(v14537)
  t263 = zext<?>(v14788)
  t264 = concat(0x0, ((v14850 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v14939)
  t266 = zext<?>(v14965)
  t267 = zext<?>(v14984)
  t268 = zext<?>(v15016)
  t269 = zext<?>(v15043)
  t270 = zext<?>(v15058)
  t271 = zext<?>(v15072)
  t272 = zext<?>(v15081)
  t273 = concat(0x0, (((~(v15113) & ~(v15117)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v15121)
  t275 = zext<?>(v15133)
  t276 = zext<?>(v15140)
  t277 = zext<?>(v15155)
  t278 = zext<?>(v15164)
  t279 = zext<?>(v15173)
  t280 = zext<?>(v15188)
  t281 = zext<?>(v15196)
  t282 = concat(extract<63:8>(v15109), 0x0)
  t283 = concat(extract<63:8>(v15122), 0x1)
  t284 = concat(extract<63:8>(v15310), extract<7:0>(v11688))
  t285 = concat(extract<63:8>(v15881), 0x0)
  t286 = concat(extract<63:8>(v16142), (((~(v16146) & ~(v16150)) == 1) ? 0x1 : 0x0))
  t287 = zext<?>(v16154)
  t288 = zext<?>(v16157)
  t289 = concat(0x0, ((v16171 == 1) ? 0x1 : 0x0))
  t290 = concat(extract<63:8>(v16155), ((((~(v14506) & ~(v14510)) == 1) ? 0x1 : 0x0) & ((v16171 == 1) ? 0x1 : 0x0)))
  t291 = concat(extract<63:8>(v16155), (((((~(v14506) & ~(v14510)) == 1) ? 0x1 : 0x0) & ((v16171 == 1) ? 0x1 : 0x0)) | (((~(v16146) & ~(v16150)) == 1) ? 0x1 : 0x0)))
  t292 = concat(0x0, (extract<7:0>(v11688) + v16193))
  t293 = concat(0x0, ((v16633 == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, (((v14850 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0)))
  t295 = concat(0xe, ((v16652 == 1) ? 0x1 : 0x0))
  t296 = concat(0xe, (((v16652 == 1) ? 0x1 : 0x0) | (((v14850 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0))))
  t297 = zext<?>(v16783)
  t298 = concat(extract<63:8>(v15310), (0x2 * extract<7:0>(v11688)))
  t299 = concat(extract<63:8>(v16784), (extract<7:0>(v16783) | (0x2 * extract<7:0>(v11688))))
  t300 = concat(extract<63:8>(v16784), 0x0)
  t301 = zext<?>(v16813)
  t302 = zext<?>(v16816)
  t303 = zext<?>(v16821)
  t304 = zext<?>(v16829)
  t305 = concat(extract<63:8>(v16830), ((v16843 == 1) ? 0x1 : 0x0))
  t306 = concat(extract<63:8>(v16817), ((((~(v15113) & ~(v15117)) == 1) ? 0x1 : 0x0) & ((v16843 == 1) ? 0x1 : 0x0)))
  t307 = zext<?>(v16854)
  t308 = concat(0xf6835be4c9535c, (((~(v16859) & ~(v16863)) == 1) ? 0x1 : 0x0))
  t309 = concat(0xf6835be4c9535c, ((((~(v16859) & ~(v16863)) == 1) ? 0x1 : 0x0) | ((((~(v15113) & ~(v15117)) == 1) ? 0x1 : 0x0) & ((v16843 == 1) ? 0x1 : 0x0))))
  t310 = zext<?>(v16890)
  t311 = zext<?>(v16898)
  t312 = concat(extract<63:8>(v16891), (extract<7:0>(v16890) | extract<7:0>((v16880 + v16880))))
  t313 = concat(extract<63:8>(v16891), ((extract<7:0>(v16890) | extract<7:0>((v16880 + v16880))) & 0xe7))
  t314 = concat(extract<63:8>(v16891), (((extract<7:0>(v16890) | extract<7:0>((v16880 + v16880))) & 0xe7) + ((((~(v16859) & ~(v16863)) == 1) ? 0x1 : 0x0) | ((((~(v15113) & ~(v15117)) == 1) ? 0x1 : 0x0) & ((v16843 == 1) ? 0x1 : 0x0)))))
  t315 = concat(0x0, ((extract<7:0>(v11688) + v16193) + (((v16652 == 1) ? 0x1 : 0x0) | (((v14850 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0)))))
  t316 = concat(0x0, (((extract<7:0>(v11688) + v16193) + (((v16652 == 1) ? 0x1 : 0x0) | (((v14850 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0)))) - (((extract<7:0>(v16890) | extract<7:0>((v16880 + v16880))) & 0xe7) + ((((~(v16859) & ~(v16863)) == 1) ? 0x1 : 0x0) | ((((~(v15113) & ~(v15117)) == 1) ? 0x1 : 0x0) & ((v16843 == 1) ? 0x1 : 0x0))))))
  t317 = zext<?>(v16943)
  t318 = concat(0x0, ((((extract<7:0>(v11688) + v16193) + (((v16652 == 1) ? 0x1 : 0x0) | (((v14850 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0)))) - (((extract<7:0>(v16890) | extract<7:0>((v16880 + v16880))) & 0xe7) + ((((~(v16859) & ~(v16863)) == 1) ? 0x1 : 0x0) | ((((~(v15113) & ~(v15117)) == 1) ? 0x1 : 0x0) & ((v16843 == 1) ? 0x1 : 0x0))))) + 0xf3))
  t319 = zext<?>(v16960)
  t320 = zext<?>(v16963)
  t321 = zext<?>(v16971)
  t322 = (v18077 ^ v18073)
  t323 = (v18079 * v18073)
  t324 = (v18090 >> 0x3c)
  t325 = (v18099 >> 0x20)
  t326 = (v18101 >> (zext<64>(extract<7:0>(v18092)) & 0x3f))
  t327 = (v18108 ^ v18086)
  t328 = (v18125 * v18073)
  t329 = (v18138 ^ v18136)
  t330 = (v18140 * v18136)
  t331 = (v18151 >> 0x3c)
  t332 = (v18160 >> 0x20)
  t333 = (v18162 >> (zext<64>(extract<7:0>(v18153)) & 0x3f))
  t334 = (v18169 ^ v18147)
  t335 = (v18176 * v18136)
  t336 = (v18183 ^ v18132)
  t337 = (v18194 ^ v18187)
  t338 = (v18205 ^ v18203)
  t339 = (v18207 * v18203)
  t340 = (v18218 >> 0x3c)
  t341 = (v18227 >> 0x20)
  t342 = (v18229 >> (zext<64>(extract<7:0>(v18220)) & 0x3f))
  t343 = (v18236 ^ v18214)
  t344 = (v18243 * v18203)
  t345 = (v18250 ^ v18132)
  t346 = (v18261 ^ v18254)
  t347 = (v18263 | v18196)
  t348 = concat(extract<63:8>(v18196), ((v18319 == 1) ? 0x1 : 0x0))
  t349 = concat(extract<63:8>(v18196), 0x0)
  t350 = (v18332 ^ v18330)
  t351 = (v18336 * v18330)
  t352 = (v18347 >> 0x3c)
  t353 = (v18356 >> 0x20)
  t354 = (v18358 >> (zext<64>(extract<7:0>(v18349)) & 0x3f))
  t355 = (v18365 ^ v18343)
  t356 = (v18372 * v18330)
  t357 = (v18379 ^ v18132)
  t358 = concat(0x0, ((v18405 == 1) ? 0x1 : 0x0))
  t359 = (v18334 ^ v18411)
  t360 = (v18413 * v18411)
  t361 = (v18424 >> 0x3c)
  t362 = (v18433 >> 0x20)
  t363 = (v18435 >> (zext<64>(extract<7:0>(v18426)) & 0x3f))
  t364 = (v18442 ^ v18420)
  t365 = (v18458 * v18411)
  t366 = (v18465 ^ v18132)
  t367 = (v18511 + v18503)
  t368 = (v18581 - v18583)
  t369 = (v18601 - v18583)
  t370 = (v18624 + v18616)
  t371 = zext<?>(v18899)
  t372 = zext<?>(v18916)
  t373 = zext<?>(v18930)
  t374 = zext<?>(v18938)
  t375 = zext<?>(v18947)
  t376 = zext<?>(v18956)
  t377 = zext<?>(v18959)
  t378 = zext<?>(v18974)
  t379 = zext<?>(v18982)
  t380 = zext<?>(v18991)
  t381 = zext<?>(v18999)
  t382 = zext<?>(v19020)
  t383 = concat(0x0, (((~(v19050) & ~(v19054)) == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v19078)
  t385 = zext<?>(v19100)
  t386 = concat(0x0, ((v19148 == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v19194)
  t388 = zext<?>(v19197)
  t389 = concat(0x0, (((~(v19214) & ~(v19218)) == 1) ? 0x1 : 0x0))
  t390 = zext<?>(v19222)
  t391 = zext<?>(v19238)
  t392 = zext<?>(v19249)
  t393 = zext<?>(v19258)
  t394 = (v19259 << 0x16)
  t395 = (v19000 | v19269)
  t396 = zext<?>(v19285)
  t397 = zext<?>(v19293)
  t398 = concat(0x0, (((~(v19317) & ~(v19321)) == 1) ? 0x1 : 0x0))
  t399 = concat(0x0, ((v19351 == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v19355)
  t401 = zext<?>(v19363)
  t402 = concat(0x0, ((v19432 == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v19436)
  t404 = concat(0x0, ((v19455 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v19463)
  t406 = zext<?>(v19478)
  t407 = concat(0x0, ((v19484 == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v19488)
  t409 = concat(0x0, (((~(v19505) & ~(v19509)) == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v19513)
  t411 = zext<?>(v19529)
  t412 = zext<?>(v19538)
  t413 = (v19539 << 0x2c)
  t414 = (v19276 & v19554)
  t415 = (v19556 | v19547)
  t416 = (v19570 * v19563)
  t417 = (v19572 - v19576)
  t418 = (v19563 - v19576)
  t419 = zext<?>(v21099)
  t420 = zext<?>(v21107)
  t421 = zext<?>(v21126)
  t422 = zext<?>(v21137)
  t423 = zext<?>(v21325)
  t424 = zext<?>(v21370)
  t425 = zext<?>(v21385)
  t426 = zext<?>(v21402)
  t427 = zext<?>(v22691)
  t428 = zext<?>(v22723)
  t429 = zext<?>(v22726)
  t430 = zext<?>(v22744)
  t431 = zext<?>(v22776)
  t432 = zext<?>(v22798)
  t433 = (v22799 << 0x16)
  t434 = (v22766 | v22807)
  t435 = (v22814 & v22821)
  t436 = (v22830 & v22832)
  t437 = (v22823 | v22834)
  t438 = (v22886 * v22841)
  t439 = (v22892 * v22841)
  t440 = (v22894 + v22832)
  t441 = (v22924 + v22888)
  t442 = (v23128 + v18469)
  t443 = zext<?>(v23396)
  t444 = zext<?>(v23607)
  t445 = zext<?>(v23638)
  t446 = zext<?>(v23669)
  t447 = zext<?>(v24000)
  t448 = zext<?>(v24091)
  t449 = extract<63:56>(v2048)
  t450 = extract<55:48>(v2048)
  t451 = extract<47:40>(v2048)
  t452 = extract<39:32>(v2048)
  t453 = extract<31:24>(v2048)
  t454 = extract<23:16>(v2048)
  t455 = extract<15:8>(v2048)
  t456 = extract<63:56>(v2050)
  t457 = extract<55:48>(v2050)
  t458 = extract<47:40>(v2050)
  t459 = extract<39:32>(v2050)
  t460 = extract<31:24>(v2050)
  t461 = extract<23:16>(v2050)
  t462 = extract<15:8>(v2050)
  t463 = extract<63:56>(v2054)
  t464 = extract<55:48>(v2054)
  t465 = extract<47:40>(v2054)
  t466 = extract<39:32>(v2054)
  t467 = extract<31:24>(v2054)
  t468 = extract<23:16>(v2054)
  t469 = extract<15:8>(v2054)
  t470 = extract<63:56>(v2058)
  t471 = extract<55:48>(v2058)
  t472 = extract<47:40>(v2058)
  t473 = extract<39:32>(v2058)
  t474 = extract<31:24>(v2058)
  t475 = extract<23:16>(v2058)
  t476 = extract<15:8>(v2058)
  t477 = extract<63:56>(v2056)
  t478 = extract<55:48>(v2056)
  t479 = extract<47:40>(v2056)
  t480 = extract<39:32>(v2056)
  t481 = extract<31:24>(v2056)
  t482 = extract<23:16>(v2056)
  t483 = extract<15:8>(v2056)
  t484 = extract<63:56>(v2051)
  t485 = extract<55:48>(v2051)
  t486 = extract<47:40>(v2051)
  t487 = extract<39:32>(v2051)
  t488 = extract<31:24>(v2051)
  t489 = extract<23:16>(v2051)
  t490 = extract<15:8>(v2051)
  t491 = extract<63:56>(v2053)
  t492 = extract<55:48>(v2053)
  t493 = extract<47:40>(v2053)
  t494 = extract<39:32>(v2053)
  t495 = extract<31:24>(v2053)
  t496 = extract<23:16>(v2053)
  t497 = extract<15:8>(v2053)
  t498 = extract<63:56>(v2055)
  t499 = extract<55:48>(v2055)
  t500 = extract<47:40>(v2055)
  t501 = extract<39:32>(v2055)
  t502 = extract<31:24>(v2055)
  t503 = extract<23:16>(v2055)
  t504 = extract<15:8>(v2055)
  t505 = extract<63:56>(v2057)
  t506 = extract<55:48>(v2057)
  t507 = extract<47:40>(v2057)
  t508 = extract<39:32>(v2057)
  t509 = extract<31:24>(v2057)
  t510 = extract<23:16>(v2057)
  t511 = extract<15:8>(v2057)
  t512 = extract<63:56>(v2403)
  t513 = extract<55:48>(v2403)
  t514 = extract<47:40>(v2403)
  t515 = extract<39:32>(v2403)
  t516 = extract<31:24>(v2403)
  t517 = extract<23:16>(v2403)
  t518 = extract<15:8>(v2403)
  t519 = extract<63:56>(v2059)
  t520 = extract<55:48>(v2059)
  t521 = extract<47:40>(v2059)
  t522 = extract<39:32>(v2059)
  t523 = extract<31:24>(v2059)
  t524 = extract<23:16>(v2059)
  t525 = extract<15:8>(v2059)
  t526 = extract<63:56>(v2049)
  t527 = extract<55:48>(v2049)
  t528 = extract<47:40>(v2049)
  t529 = extract<39:32>(v2049)
  t530 = extract<31:24>(v2049)
  t531 = extract<23:16>(v2049)
  t532 = extract<15:8>(v2049)
  t533 = extract<63:56>(v3270)
  t534 = extract<55:48>(v3270)
  t535 = extract<47:40>(v3270)
  t536 = extract<39:32>(v3270)
  t537 = extract<31:24>(v3270)
  t538 = extract<23:16>(v3270)
  t539 = extract<15:8>(v3270)
  t540 = extract<63:56>(v3285)
  t541 = extract<55:48>(v3285)
  t542 = extract<47:40>(v3285)
  t543 = extract<39:32>(v3285)
  t544 = extract<31:24>(v3285)
  t545 = extract<23:16>(v3285)
  t546 = extract<15:8>(v3285)
  t547 = extract<63:56>(v3311)
  t548 = extract<55:48>(v3311)
  t549 = extract<47:40>(v3311)
  t550 = extract<39:32>(v3311)
  t551 = extract<31:24>(v3311)
  t552 = extract<23:16>(v3311)
  t553 = extract<15:8>(v3311)
  t554 = extract<63:56>(v3324)
  t555 = extract<55:48>(v3324)
  t556 = extract<47:40>(v3324)
  t557 = extract<39:32>(v3324)
  t558 = extract<31:24>(v3324)
  t559 = extract<23:16>(v3324)
  t560 = extract<15:8>(v3324)
  t561 = extract<31:0>(v3283)
  t562 = (v3514 & 0x3fffff)
  t563 = extract<31:0>((0x1c + v3283))
  t564 = (v3525 & 0x3fffff)
  t565 = extract<63:56>(v3283)
  t566 = extract<55:48>(v3283)
  t567 = extract<47:40>(v3283)
  t568 = extract<39:32>(v3283)
  t569 = extract<31:24>(v3283)
  t570 = extract<23:16>(v3283)
  t571 = extract<15:8>(v3283)
  t572 = extract<31:0>(v3549)
  t573 = (v3556 & 0x3fffff)
  t574 = (v3528 - v3517)
  t575 = (extract<31:0>(v3549) + zext<?>(v3569))
  t576 = (0x3fffff & v3575)
  t577 = (v3584 - v3559)
  t578 = (extract<31:0>(v3606) + zext<?>(v3615))
  t579 = extract<63:56>(v3650)
  t580 = extract<55:48>(v3650)
  t581 = extract<47:40>(v3650)
  t582 = extract<39:32>(v3650)
  t583 = extract<31:24>(v3650)
  t584 = extract<23:16>(v3650)
  t585 = extract<15:8>(v3650)
  t586 = extract<63:56>(v3680)
  t587 = extract<55:48>(v3680)
  t588 = extract<47:40>(v3680)
  t589 = extract<39:32>(v3680)
  t590 = extract<31:24>(v3680)
  t591 = extract<23:16>(v3680)
  t592 = extract<15:8>(v3680)
  t593 = extract<63:56>(v4292)
  t594 = extract<55:48>(v4292)
  t595 = extract<47:40>(v4292)
  t596 = extract<39:32>(v4292)
  t597 = extract<31:24>(v4292)
  t598 = extract<23:16>(v4292)
  t599 = extract<15:8>(v4292)
  t600 = extract<63:56>(v4332)
  t601 = extract<55:48>(v4332)
  t602 = extract<47:40>(v4332)
  t603 = extract<39:32>(v4332)
  t604 = extract<31:24>(v4332)
  t605 = extract<23:16>(v4332)
  t606 = extract<15:8>(v4332)
  t607 = extract<63:56>(v4516)
  t608 = extract<55:48>(v4516)
  t609 = extract<47:40>(v4516)
  t610 = extract<39:32>(v4516)
  t611 = extract<31:24>(v4516)
  t612 = extract<23:16>(v4516)
  t613 = extract<15:8>(v4516)
  t614 = extract<63:56>(v4618)
  t615 = extract<55:48>(v4618)
  t616 = extract<47:40>(v4618)
  t617 = extract<39:32>(v4618)
  t618 = extract<31:24>(v4618)
  t619 = extract<23:16>(v4618)
  t620 = extract<15:8>(v4618)
  t621 = (v5003 - v5010)
  t622 = extract<63:56>(v5104)
  t623 = extract<55:48>(v5104)
  t624 = extract<47:40>(v5104)
  t625 = extract<39:32>(v5104)
  t626 = extract<31:24>(v5104)
  t627 = extract<23:16>(v5104)
  t628 = extract<15:8>(v5104)
  t629 = (v5474 - v5481)
  t630 = ((((v5741 == 0) ? 0x1 : 0x0) | 0x1) & 0xa1)
  t631 = zext<?>(v5759)
  t632 = extract<63:56>(v5854)
  t633 = extract<55:48>(v5854)
  t634 = extract<47:40>(v5854)
  t635 = extract<39:32>(v5854)
  t636 = extract<31:24>(v5854)
  t637 = extract<23:16>(v5854)
  t638 = extract<15:8>(v5854)
  t639 = (extract<31:0>(v5988) & 0x21c815)
  t640 = (v5972 - v5965)
  t641 = (extract<31:0>(v5981) + zext<?>(v6005))
  t642 = (v5972 - v6020)
  t643 = (v6011 - (v5995 + zext<?>(v6029)))
  t644 = (v6035 + 0x10e40a)
  t645 = extract<63:56>(v6121)
  t646 = extract<55:48>(v6121)
  t647 = extract<47:40>(v6121)
  t648 = extract<39:32>(v6121)
  t649 = extract<31:24>(v6121)
  t650 = extract<23:16>(v6121)
  t651 = extract<15:8>(v6121)
  t652 = extract<63:56>(v6403)
  t653 = extract<55:48>(v6403)
  t654 = extract<47:40>(v6403)
  t655 = extract<39:32>(v6403)
  t656 = extract<31:24>(v6403)
  t657 = extract<23:16>(v6403)
  t658 = extract<15:8>(v6403)
  t659 = extract<63:56>(v6549)
  t660 = extract<55:48>(v6549)
  t661 = extract<47:40>(v6549)
  t662 = extract<39:32>(v6549)
  t663 = extract<31:24>(v6549)
  t664 = extract<23:16>(v6549)
  t665 = extract<15:8>(v6549)
  t666 = extract<63:56>(v6845)
  t667 = extract<55:48>(v6845)
  t668 = extract<47:40>(v6845)
  t669 = extract<39:32>(v6845)
  t670 = extract<31:24>(v6845)
  t671 = extract<23:16>(v6845)
  t672 = extract<15:8>(v6845)
  t673 = extract<63:56>(v6885)
  t674 = extract<55:48>(v6885)
  t675 = extract<47:40>(v6885)
  t676 = extract<39:32>(v6885)
  t677 = extract<31:24>(v6885)
  t678 = extract<23:16>(v6885)
  t679 = extract<15:8>(v6885)
  t680 = extract<63:56>(v7008)
  t681 = extract<55:48>(v7008)
  t682 = extract<47:40>(v7008)
  t683 = extract<39:32>(v7008)
  t684 = extract<31:24>(v7008)
  t685 = extract<23:16>(v7008)
  t686 = extract<15:8>(v7008)
  t687 = extract<63:56>(v7072)
  t688 = extract<55:48>(v7072)
  t689 = extract<47:40>(v7072)
  t690 = extract<39:32>(v7072)
  t691 = extract<31:24>(v7072)
  t692 = extract<23:16>(v7072)
  t693 = extract<15:8>(v7072)
  t694 = extract<63:56>(v7111)
  t695 = extract<55:48>(v7111)
  t696 = extract<47:40>(v7111)
  t697 = extract<39:32>(v7111)
  t698 = extract<31:24>(v7111)
  t699 = extract<23:16>(v7111)
  t700 = extract<15:8>(v7111)
  t701 = extract<63:56>(v7126)
  t702 = extract<55:48>(v7126)
  t703 = extract<47:40>(v7126)
  t704 = extract<39:32>(v7126)
  t705 = extract<31:24>(v7126)
  t706 = extract<23:16>(v7126)
  t707 = extract<15:8>(v7126)
  t708 = extract<63:56>(v7139)
  t709 = extract<55:48>(v7139)
  t710 = extract<47:40>(v7139)
  t711 = extract<39:32>(v7139)
  t712 = extract<31:24>(v7139)
  t713 = extract<23:16>(v7139)
  t714 = extract<15:8>(v7139)
  t715 = extract<63:56>(v7165)
  t716 = extract<55:48>(v7165)
  t717 = extract<47:40>(v7165)
  t718 = extract<39:32>(v7165)
  t719 = extract<31:24>(v7165)
  t720 = extract<23:16>(v7165)
  t721 = extract<15:8>(v7165)
  t722 = extract<63:56>(v7178)
  t723 = extract<55:48>(v7178)
  t724 = extract<47:40>(v7178)
  t725 = extract<39:32>(v7178)
  t726 = extract<31:24>(v7178)
  t727 = extract<23:16>(v7178)
  t728 = extract<15:8>(v7178)
  t729 = extract<63:56>(v7191)
  t730 = extract<55:48>(v7191)
  t731 = extract<47:40>(v7191)
  t732 = extract<39:32>(v7191)
  t733 = extract<31:24>(v7191)
  t734 = extract<23:16>(v7191)
  t735 = extract<15:8>(v7191)
  t736 = (extract<31:0>(v11097) * 0xd2508a1b)
  t737 = extract<31:24>(v11121)
  t738 = extract<23:16>(v11121)
  t739 = extract<15:8>(v11121)
  t740 = extract<7:0>(v11121)
  t741 = extract<63:56>(v11156)
  t742 = extract<55:48>(v11156)
  t743 = extract<47:40>(v11156)
  t744 = extract<39:32>(v11156)
  t745 = (v11121 & 0xfff)
  t746 = extract<31:24>(v11222)
  t747 = extract<23:16>(v11222)
  t748 = extract<15:8>(v11222)
  t749 = extract<7:0>(v11222)
  t750 = (v11121 & 0x326)
  t751 = (v11263 + v11263)
  t752 = (0x326 + v11121)
  t753 = (v11280 & 0xfff)
  t754 = -(v11271)
  t755 = extract<31:0>((v11156 + v11298))
  t756 = (v11306 + 0x326)
  t757 = (v11309 & 0xfff)
  t758 = extract<63:56>(v11122)
  t759 = extract<55:48>(v11122)
  t760 = extract<47:40>(v11122)
  t761 = extract<39:32>(v11122)
  t762 = (v11121 >> 0xc)
  t763 = extract<63:56>(v11378)
  t764 = extract<55:48>(v11378)
  t765 = extract<47:40>(v11378)
  t766 = extract<39:32>(v11378)
  t767 = extract<31:24>(v11377)
  t768 = extract<23:16>(v11377)
  t769 = extract<15:8>(v11377)
  t770 = (v11377 & 0xfff)
  t771 = extract<31:24>(v11400)
  t772 = extract<23:16>(v11400)
  t773 = extract<15:8>(v11400)
  t774 = extract<7:0>(v11400)
  t775 = (v11121 >> 0xb)
  t776 = extract<31:24>(v11439)
  t777 = extract<23:16>(v11439)
  t778 = extract<15:8>(v11439)
  t779 = extract<7:0>(v11439)
  t780 = extract<31:24>(v11543)
  t781 = extract<23:16>(v11543)
  t782 = extract<15:8>(v11543)
  t783 = (extract<15:0>(v11289) - extract<15:0>(v11249))
  t784 = (v11377 + v11377)
  t785 = (v11576 & 0x1b4)
  t786 = (extract<15:0>(v11318) - extract<15:0>(v11289))
  t787 = (extract<31:0>(v11568) + 0xda)
  t788 = (v11610 - extract<31:0>(v11608))
  t789 = (v11621 - v11585)
  t790 = (v11630 << 0xc)
  t791 = (v11641 | v11318)
  t792 = extract<31:24>(v11649)
  t793 = extract<23:16>(v11649)
  t794 = extract<15:8>(v11649)
  t795 = extract<7:0>(v11649)
  t796 = (v11121 >> 0x18)
  t797 = extract<63:56>(v11689)
  t798 = extract<55:48>(v11689)
  t799 = extract<47:40>(v11689)
  t800 = extract<39:32>(v11689)
  t801 = extract<31:24>(v11688)
  t802 = extract<23:16>(v11688)
  t803 = extract<15:8>(v11688)
  t804 = (v11121 >> 0x17)
  t805 = extract<31:24>(v11727)
  t806 = extract<23:16>(v11727)
  t807 = extract<15:8>(v11727)
  t808 = extract<7:0>(v11727)
  t809 = (v11610 & 0xfff)
  t810 = (v11630 & 0xfff)
  t811 = extract<31:0>((v11875 + v11875))
  t812 = (extract<15:0>(v11771) - extract<15:0>(v11763))
  t813 = extract<31:0>(v11608)
  t814 = (extract<15:0>(v11763) - extract<15:0>(v11543))
  t815 = (((extract<7:0>(v11688) + zext<?>(v11938)) - ((((((~(v11602) & ~(v11606)) == 1) ? 0x1 : 0x0) & ((v11911 == 1) ? 0x1 : 0x0)) | (((~(v11895) & ~(v11899)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v11875 + v11875)) & 0x56))) + 0xab)
  t816 = zext<?>(v11968)
  t817 = (v11969 << 0x18)
  t818 = (v11649 & 0xffffff)
  t819 = (v11984 | v11972)
  t820 = extract<31:24>(v11992)
  t821 = extract<23:16>(v11992)
  t822 = extract<15:8>(v11992)
  t823 = extract<7:0>(v11992)
  t824 = (v11121 & 0x42a)
  t825 = (v13210 + v13210)
  t826 = (v11121 + 0x42a)
  t827 = (v13229 - v13218)
  t828 = extract<31:24>(v13378)
  t829 = extract<23:16>(v13378)
  t830 = extract<15:8>(v13378)
  t831 = extract<31:24>(v13393)
  t832 = extract<23:16>(v13393)
  t833 = extract<15:8>(v13393)
  t834 = extract<7:0>(v13393)
  t835 = extract<63:56>(v13409)
  t836 = extract<55:48>(v13409)
  t837 = extract<47:40>(v13409)
  t838 = extract<39:32>(v13409)
  t839 = extract<31:24>(v13408)
  t840 = extract<23:16>(v13408)
  t841 = extract<15:8>(v13408)
  t842 = extract<31:24>(v13427)
  t843 = extract<23:16>(v13427)
  t844 = extract<15:8>(v13427)
  t845 = extract<7:0>(v13427)
  t846 = (v13229 & 0xfff)
  t847 = extract<31:24>(v13442)
  t848 = extract<23:16>(v13442)
  t849 = extract<15:8>(v13442)
  t850 = extract<7:0>(v13442)
  t851 = (v13240 & 0xfff)
  t852 = extract<31:24>(v13457)
  t853 = extract<23:16>(v13457)
  t854 = extract<15:8>(v13457)
  t855 = extract<7:0>(v13457)
  t856 = -(extract<15:0>(v13378))
  t857 = extract<31:0>(v14512)
  t858 = (v11377 + v14514)
  t859 = (v14537 & 0xfff)
  t860 = extract<31:24>(v14788)
  t861 = extract<23:16>(v14788)
  t862 = extract<15:8>(v14788)
  t863 = (v13442 - 0x42a)
  t864 = (v13408 >> 0xb)
  t865 = extract<31:0>((v14940 + (v14957 * 0x2)))
  t866 = extract<31:24>(v14984)
  t867 = extract<23:16>(v14984)
  t868 = extract<15:8>(v14984)
  t869 = extract<31:24>(v15016)
  t870 = extract<23:16>(v15016)
  t871 = extract<15:8>(v15016)
  t872 = extract<31:24>(v15043)
  t873 = extract<23:16>(v15043)
  t874 = extract<15:8>(v15043)
  t875 = extract<31:0>((v15033 + v14858))
  t876 = extract<63:56>(v15059)
  t877 = extract<55:48>(v15059)
  t878 = extract<47:40>(v15059)
  t879 = extract<39:32>(v15059)
  t880 = extract<31:24>((v15033 + v14858))
  t881 = extract<23:16>((v15033 + v14858))
  t882 = extract<15:8>((v15033 + v14858))
  t883 = (v14537 + v14537)
  t884 = (v15072 & 0xdf8)
  t885 = extract<63:56>(v15082)
  t886 = extract<55:48>(v15082)
  t887 = extract<47:40>(v15082)
  t888 = extract<39:32>(v15082)
  t889 = extract<31:24>(v15081)
  t890 = extract<23:16>(v15081)
  t891 = extract<15:8>(v15081)
  t892 = (extract<15:0>(v13457) - extract<15:0>(v13442))
  t893 = extract<31:0>(v15119)
  t894 = extract<31:0>((v15059 + v15131))
  t895 = (v15133 & 0xfff)
  t896 = extract<31:24>(v15140)
  t897 = extract<23:16>(v15140)
  t898 = extract<15:8>(v15140)
  t899 = extract<7:0>(v15140)
  t900 = (v15133 - v15121)
  t901 = (v15155 - v15081)
  t902 = (0xfff & v15164)
  t903 = extract<31:24>(v15173)
  t904 = extract<23:16>(v15173)
  t905 = extract<15:8>(v15173)
  t906 = (v15164 << 0xc)
  t907 = (v15188 | v13457)
  t908 = extract<31:24>(v15196)
  t909 = extract<23:16>(v15196)
  t910 = extract<15:8>(v15196)
  t911 = extract<7:0>(v15196)
  t912 = extract<63:56>(v15310)
  t913 = extract<55:48>(v15310)
  t914 = extract<47:40>(v15310)
  t915 = extract<39:32>(v15310)
  t916 = -(extract<15:0>(v14788))
  t917 = (v11377 + v16154)
  t918 = (v16157 & 0xfff)
  t919 = extract<31:0>(v16182)
  t920 = (extract<31:0>((v15033 + v14858)) & 0xfff)
  t921 = (v15140 - 0xefc)
  t922 = (v15016 >> 0xb)
  t923 = extract<31:0>(v16806)
  t924 = (v15081 | v16816)
  t925 = -(v16821)
  t926 = (v16829 & 0xfff)
  t927 = extract<31:0>(v16847)
  t928 = (extract<15:0>(v15173) - extract<15:0>(v15140))
  t929 = (v15043 >> 0xb)
  t930 = extract<31:0>((v16880 + v16880))
  t931 = (v15196 & 0xffffff)
  t932 = ((((extract<7:0>(v11688) + v16193) + (((v16652 == 1) ? 0x1 : 0x0) | (((v14850 == 1) ? 0x1 : 0x0) & ((v16633 == 1) ? 0x1 : 0x0)))) - (((extract<7:0>(v16890) | extract<7:0>((v16880 + v16880))) & 0xe7) + ((((~(v16859) & ~(v16863)) == 1) ? 0x1 : 0x0) | ((((~(v15113) & ~(v15117)) == 1) ? 0x1 : 0x0) & ((v16843 == 1) ? 0x1 : 0x0))))) + 0xf3)
  t933 = zext<?>(v16959)
  t934 = (v16960 << 0x18)
  t935 = (v16943 | v16963)
  t936 = extract<31:24>(v16971)
  t937 = extract<23:16>(v16971)
  t938 = extract<15:8>(v16971)
  t939 = (v18383 - v18390)
  t940 = extract<63:56>(v18469)
  t941 = extract<55:48>(v18469)
  t942 = extract<47:40>(v18469)
  t943 = extract<39:32>(v18469)
  t944 = extract<31:24>(v18469)
  t945 = extract<23:16>(v18469)
  t946 = extract<15:8>(v18469)
  t947 = extract<63:56>(v18695)
  t948 = extract<55:48>(v18695)
  t949 = extract<47:40>(v18695)
  t950 = extract<39:32>(v18695)
  t951 = extract<31:24>(v18695)
  t952 = extract<23:16>(v18695)
  t953 = extract<15:8>(v18695)
  t954 = (v11121 & 0x3fffff)
  t955 = extract<31:24>(v18899)
  t956 = extract<23:16>(v18899)
  t957 = extract<15:8>(v18899)
  t958 = (v11121 & 0xda326)
  t959 = (v18930 + v18930)
  t960 = -(v18938)
  t961 = extract<31:0>((v18926 + v18948))
  t962 = (v18956 + 0xda326)
  t963 = (v11121 + 0xda326)
  t964 = (v18982 & 0x3fffff)
  t965 = (v18959 & 0x3fffff)
  t966 = (v11121 >> 0x16)
  t967 = extract<63:56>(v19021)
  t968 = extract<55:48>(v19021)
  t969 = extract<47:40>(v19021)
  t970 = extract<39:32>(v19021)
  t971 = extract<31:24>(v19020)
  t972 = extract<23:16>(v19020)
  t973 = extract<15:8>(v19020)
  t974 = -(v18916)
  t975 = (v11121 >> 0x15)
  t976 = extract<31:24>(v19078)
  t977 = extract<23:16>(v19078)
  t978 = extract<15:8>(v19078)
  t979 = extract<31:0>((v19058 + v19028))
  t980 = extract<63:56>(v19101)
  t981 = extract<55:48>(v19101)
  t982 = extract<47:40>(v19101)
  t983 = extract<39:32>(v19101)
  t984 = extract<31:24>((v19058 + v19028))
  t985 = extract<23:16>((v19058 + v19028))
  t986 = extract<15:8>((v19058 + v19028))
  t987 = (v18991 - 0xda326)
  t988 = extract<31:0>((v19186 + v19186))
  t989 = (v19194 & 0x558)
  t990 = (v18999 - v18991)
  t991 = extract<31:0>((v19186 + v19154))
  t992 = extract<63:56>(v19223)
  t993 = extract<55:48>(v19223)
  t994 = extract<47:40>(v19223)
  t995 = extract<39:32>(v19223)
  t996 = extract<31:24>((v19186 + v19154))
  t997 = extract<23:16>((v19186 + v19154))
  t998 = extract<15:8>((v19186 + v19154))
  t999 = (0x2ac + v19222)
  t1000 = (v19238 - extract<31:0>(v19220))
  t1001 = (v19249 - v19197)
  t1002 = (v19238 & 0x3fffff)
  t1003 = (v19258 & 0x3fffff)
  t1004 = extract<31:24>(v19293)
  t1005 = extract<23:16>(v19293)
  t1006 = extract<15:8>(v19293)
  t1007 = -(v19100)
  t1008 = (extract<31:0>(v19353) & extract<31:0>(v19058))
  t1009 = (v19355 | extract<31:0>(v19323))
  t1010 = (extract<31:0>(v19434) & extract<31:0>(v19154))
  t1011 = (v19285 - 0x2ac)
  t1012 = (extract<31:0>(v19461) | v19436)
  t1013 = (v19197 | extract<31:0>(v19220))
  t1014 = (extract<31:0>(v19486) & extract<31:0>(v19220))
  t1015 = (v19293 - v19285)
  t1016 = (extract<31:0>(v19511) | v19488)
  t1017 = (v19463 + v19363)
  t1018 = (v19529 - v19513)
  t1019 = extract<63:56>(v20350)
  t1020 = extract<55:48>(v20350)
  t1021 = extract<47:40>(v20350)
  t1022 = extract<39:32>(v20350)
  t1023 = extract<31:24>(v20350)
  t1024 = extract<23:16>(v20350)
  t1025 = extract<15:8>(v20350)
  t1026 = extract<63:56>(v19644)
  t1027 = extract<55:48>(v19644)
  t1028 = extract<47:40>(v19644)
  t1029 = extract<39:32>(v19644)
  t1030 = extract<31:24>(v19644)
  t1031 = extract<23:16>(v19644)
  t1032 = extract<15:8>(v19644)
  t1033 = (v11121 & 0xfc42a)
  t1034 = (v21099 + v21099)
  t1035 = (v11121 + 0x2fc42a)
  t1036 = (v21126 - v21107)
  t1037 = extract<31:24>(v21325)
  t1038 = extract<23:16>(v21325)
  t1039 = extract<15:8>(v21325)
  t1040 = extract<31:24>(v21370)
  t1041 = extract<23:16>(v21370)
  t1042 = extract<15:8>(v21370)
  t1043 = (v21126 & 0x3fffff)
  t1044 = extract<31:24>(v21385)
  t1045 = extract<23:16>(v21385)
  t1046 = extract<15:8>(v21385)
  t1047 = (v21137 & 0x3fffff)
  t1048 = extract<63:56>(v21403)
  t1049 = extract<55:48>(v21403)
  t1050 = extract<47:40>(v21403)
  t1051 = extract<39:32>(v21403)
  t1052 = extract<31:24>(v21402)
  t1053 = extract<23:16>(v21402)
  t1054 = extract<15:8>(v21402)
  t1055 = (v21370 >> 0x15)
  t1056 = extract<31:0>((v22692 + (v22715 * 0x2)))
  t1057 = (v22723 & 0x79f)
  t1058 = (v21385 - v21370)
  t1059 = (v19020 + zext<?>(v22738))
  t1060 = (v21385 - v21402)
  t1061 = (v22744 - (v22726 + zext<?>(v22770)))
  t1062 = (v22776 + 0x3cf)
  t1063 = extract<63:56>(v22928)
  t1064 = extract<55:48>(v22928)
  t1065 = extract<47:40>(v22928)
  t1066 = extract<39:32>(v22928)
  t1067 = extract<31:24>(v22928)
  t1068 = extract<23:16>(v22928)
  t1069 = extract<15:8>(v22928)
  t1070 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v22937, v22938, v22939, v22940, v22941, v22942, v22943, v22944)
  t1071 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t1072 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v20427, v20428, v20429, v20430, v20431, v20432, v20433, v20434)
  t1073 = concat(v20416, v20417, v20418, v20419, v20420, v20421, v20422, v20423, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t1074 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v20353, v20354, v20355, v20356, v20357, v20358, v20359, v20360)
  t1075 = concat(v5876, v5877, v5878, v5879, v5880, v5881, v5882, v5883, v20340, v20341, v20342, v20343, v20344, v20345, v20346, v20347)
  t1076 = extract<63:56>(v23306)
  t1077 = extract<55:48>(v23306)
  t1078 = extract<47:40>(v23306)
  t1079 = extract<39:32>(v23306)
  t1080 = extract<31:24>(v23306)
  t1081 = extract<23:16>(v23306)
  t1082 = extract<15:8>(v23306)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cfb26b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e0a7bf: mov rbp, rsp
    rbp = v2770;

    // 0x141e0a7c9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141e0a7d8: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141e0a82b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141e0a867: mov r10, rdi
    r10 = v2874;

    // 0x141e0a86a: mov r14, rdi
    r14 = v2874;

    // 0x141e0a86d: xor r10, r9
    r10 = v2925;

    // 0x141e0a874: mov rcx, r10
    rcx = v2938;

    // 0x141e0a87b: mov rdx, r10
    rdx = v2938;

    // 0x141e0a888: imul rdi, r8
    rdi = v2836;

    // 0x141e0a8a0: mov r8, r14
    r8 = v2929;

    // 0x141e0a8a3: xor r8, rsi
    r8 = v2992;

    // 0x141e0a8aa: mov rcx, r8
    rcx = v3003;

    // 0x141e0a8b1: mov r9, r8
    r9 = v3003;

    // 0x141e0a8cf: mov rbx, r14
    rbx = v2929;

    // 0x141e0a8d2: xor rbx, r10
    rbx = v3050;

    // 0x141e0a8d9: mov rcx, rbx
    rcx = v3061;

    // 0x141e0a8e0: mov r8, rbx
    r8 = v3061;

    // 0x141e0a90b: mov r10, r14
    r10 = v2929;

    // 0x141e0a915: xor r10, r9
    r10 = v3118;

    // 0x141e0a91c: mov rcx, r10
    rcx = v3140;

    // 0x141e0a923: mov rbx, r10
    rbx = v3140;

    // 0x141e0a96a: mov r10, r14
    r10 = v2929;

    // 0x141e0a96d: xor r10, r9
    r10 = v3230;

    // 0x141e0a974: mov rcx, r10
    rcx = v3241;

    // 0x141e0a97b: mov r14, r10
    r14 = v3241;

    // 0x141e0a985: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e0a991: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x141e0a996: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141e0a9a2: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141e0a9b1: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141e0a9bd: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141e0a9cc: mov r13, qword ptr [r12]
    r13 = v2710;

    // 0x141e0aa03: mov rdi, rcx
    rdi = v3384;

    // 0x141e0aa21: mov rcx, r9
    rcx = v3418;

    // 0x141e0aa34: add r13, rdi
    r13 = v3337;

    // 0x141e0aa5c: imul rdx, rcx
    rdx = v3432;

    // 0x141e0aa68: mov edi, r11d
    rdi = t1;

    // 0x141e0aa6b: and edi, esi
    rdi = t2;

    // 0x141e0aa6d: lea eax, [r11 + 0x1c]
    rax = t3;

    // 0x141e0aa71: and eax, esi
    rax = t4;

    // 0x141e0aa73: mov r8, r11
    r8 = v3283;

    // 0x141e0aa7a: shr r8, 0x16
    r8 = t5;

    // 0x141e0aa7e: mov ebx, r8d
    rbx = t6;

    // 0x141e0aa81: and ebx, esi
    rbx = t7;

    // 0x141e0aa85: adc r8d, 0
    r8 = t8;

    // 0x141e0aa89: and esi, r8d
    rsi = t9;

    // 0x141e0aa8c: shl r8, 0x16
    r8 = t10;

    // 0x141e0aa90: or rax, r8
    rax = t11;

    // 0x141e0aa93: shr r11, 0x2c
    r11 = t12;

    // 0x141e0aaa7: adc r11d, 0
    r11 = t13;

    // 0x141e0aab5: and rdx, rax
    rdx = t14;

    // 0x141e0aab8: shl r11, 0x2c
    r11 = t15;

    // 0x141e0aabc: or rdx, r11
    rdx = t16;

    // 0x141e0aac3: mov rax, r9
    rax = v3418;

    // 0x141e0aac6: mov r11, r9
    r11 = v3418;

    // 0x141e0aac9: sub rax, rdx
    rax = t17;

    // 0x141e0aacc: imul rax, rcx
    rax = v3672;

    // 0x141e0abb0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3298;

    // 0x141e0abca: mov r11, rax
    r11 = v4089;

    // 0x141e0abda: mov rax, r15
    rax = v2805;

    // 0x141e0abff: mov r14, qword ptr [rbp - 0x28]
    r14 = v3285;

    // 0x141e0ac03: mov r8, r14
    r8 = v4141;

    // 0x141e0ac06: xor r8, rdx
    r8 = t18;

    // 0x141e0ac09: imul r8, rdx
    r8 = t19;

    // 0x141e0ac0d: mov rcx, r8
    rcx = v4152;

    // 0x141e0ac10: shr rcx, 0x3c
    rcx = t20;

    // 0x141e0ac14: mov rdi, r8
    rdi = v4152;

    // 0x141e0ac17: shr rdi, 0x20
    rdi = t21;

    // 0x141e0ac1b: shr rdi, cl
    rdi = t22;

    // 0x141e0ac1e: xor rdi, r8
    rdi = t23;

    // 0x141e0ac2b: mov rbx, r14
    rbx = v4141;

    // 0x141e0ac2e: xor rbx, r10
    rbx = t24;

    // 0x141e0ac31: imul rbx, r10
    rbx = t25;

    // 0x141e0ac35: mov rcx, rbx
    rcx = v4199;

    // 0x141e0ac38: shr rcx, 0x3c
    rcx = t26;

    // 0x141e0ac3c: mov r8, rbx
    r8 = v4199;

    // 0x141e0ac3f: shr r8, 0x20
    r8 = t27;

    // 0x141e0ac43: shr r8, cl
    r8 = t28;

    // 0x141e0ac46: imul rdi, rdx
    rdi = t29;

    // 0x141e0ac4a: xor r8, rbx
    r8 = t30;

    // 0x141e0ac4d: imul r8, r10
    r8 = t31;

    // 0x141e0ac51: xor r8, rdi
    r8 = t32;

    // 0x141e0ac5e: mov r10, r14
    r10 = v4141;

    // 0x141e0ac61: xor r10, rdx
    r10 = t33;

    // 0x141e0ac64: imul r10, rdx
    r10 = t34;

    // 0x141e0ac68: mov rcx, r10
    rcx = v4261;

    // 0x141e0ac6b: shr rcx, 0x3c
    rcx = t35;

    // 0x141e0ac6f: mov rbx, r10
    rbx = v4261;

    // 0x141e0ac72: shr rbx, 0x20
    rbx = t36;

    // 0x141e0ac76: shr rbx, cl
    rbx = t37;

    // 0x141e0ac83: xor rcx, r8
    rcx = t38;

    // 0x141e0ac86: mov r12, rcx
    r12 = v4292;

    // 0x141e0ac90: xor rbx, r10
    rbx = t39;

    // 0x141e0ac93: imul rbx, rdx
    rbx = t40;

    // 0x141e0ac97: xor rbx, rdi
    rbx = t41;

    // 0x141e0aca4: xor rcx, rbx
    rcx = t42;

    // 0x141e0aca7: mov r10, rcx
    r10 = v4332;

    // 0x141e0acc8: mov rax, qword ptr [rbp - 0x60]
    rax = v3384;

    // 0x141e0accc: mov rcx, rax
    rcx = v4389;

    // 0x141e0ace0: sub rdx, rax
    rdx = v4412;

    // 0x141e0acee: mov rcx, r12
    rcx = v4299;

    // 0x141e0acf1: or rcx, r10
    rcx = t43;

    // 0x141e0acf4: sete bl
    rbx = t44;

    // 0x141e0ad01: mov r10, r14
    r10 = v4141;

    // 0x141e0ad04: mov r12, r14
    r12 = v4141;

    // 0x141e0ad07: xor r10, r8
    r10 = t45;

    // 0x141e0ad0a: imul r10, r8
    r10 = t46;

    // 0x141e0ad0e: mov rcx, r10
    rcx = v4458;

    // 0x141e0ad11: shr rcx, 0x3c
    rcx = t47;

    // 0x141e0ad15: mov r14, r10
    r14 = v4458;

    // 0x141e0ad18: shr r14, 0x20
    r14 = t48;

    // 0x141e0ad1c: shr r14, cl
    r14 = t49;

    // 0x141e0ad1f: xor r14, r10
    r14 = t50;

    // 0x141e0ad22: imul r14, r8
    r14 = t51;

    // 0x141e0ad2b: xor r14, rdi
    r14 = t52;

    // 0x141e0ad38: xor r8, r14
    r8 = t53;

    // 0x141e0ad48: sete r8b
    r8 = t54;

    // 0x141e0ad52: mov rbx, r8
    rbx = v4540;

    // 0x141e0ad63: mov r10, r12
    r10 = v4449;

    // 0x141e0ad66: xor r10, r8
    r10 = t55;

    // 0x141e0ad69: imul r10, r8
    r10 = t56;

    // 0x141e0ad6d: mov rcx, r10
    rcx = v4571;

    // 0x141e0ad70: shr rcx, 0x3c
    rcx = t57;

    // 0x141e0ad74: mov r11, r10
    r11 = v4571;

    // 0x141e0ad77: shr r11, 0x20
    r11 = t58;

    // 0x141e0ad7b: shr r11, cl
    r11 = t59;

    // 0x141e0ad7e: xor r11, r10
    r11 = t60;

    // 0x141e0ad81: imul r11, r8
    r11 = t61;

    // 0x141e0ad85: xor r11, rdi
    r11 = t62;

    // 0x141e0ad88: sub r11, rax
    r11 = v4611;

    // 0x141e0ad92: mov rcx, r11
    rcx = v4618;

    // 0x141e0ad95: sub rcx, rdx
    rcx = v4637;

    // 0x141e0ada2: add r15, rcx
    r15 = t63;

    // 0x141e0adaf: mov rax, qword ptr [rbp - 0x20]
    rax = v3283;

    // 0x141e0adb3: mov r8, rax
    r8 = v4659;

    // 0x141e0adb6: xor r8, rdi
    r8 = t64;

    // 0x141e0adb9: imul r8, rdi
    r8 = t65;

    // 0x141e0adbd: mov rcx, r8
    rcx = v4670;

    // 0x141e0adc0: shr rcx, 0x3c
    rcx = t66;

    // 0x141e0adc4: mov r13, r8
    r13 = v4670;

    // 0x141e0adc7: shr r13, 0x20
    r13 = t67;

    // 0x141e0adcb: shr r13, cl
    r13 = t68;

    // 0x141e0add2: add r15, rdx
    r15 = v4430;

    // 0x141e0add5: xor r13, r8
    r13 = t69;

    // 0x141e0add8: imul r13, rdi
    r13 = t70;

    // 0x141e0ade6: mov r8, rax
    r8 = v4659;

    // 0x141e0ade9: xor r8, rdi
    r8 = t71;

    // 0x141e0adec: imul r8, rdi
    r8 = t72;

    // 0x141e0adf0: mov rcx, r8
    rcx = v4733;

    // 0x141e0adf3: shr rcx, 0x3c
    rcx = t73;

    // 0x141e0adf7: mov rdx, r8
    rdx = v4733;

    // 0x141e0adfa: shr rdx, 0x20
    rdx = t74;

    // 0x141e0adfe: shr rdx, cl
    rdx = t75;

    // 0x141e0ae01: xor rdx, r8
    rdx = t76;

    // 0x141e0ae04: imul rdx, rdi
    rdx = t77;

    // 0x141e0ae08: xor rdx, r13
    rdx = t78;

    // 0x141e0ae15: mov r8, rax
    r8 = v4659;

    // 0x141e0ae18: mov r12, rax
    r12 = v4659;

    // 0x141e0ae1b: xor r8, rdi
    r8 = t79;

    // 0x141e0ae1e: imul r8, rdi
    r8 = t80;

    // 0x141e0ae22: mov rcx, r8
    rcx = v4793;

    // 0x141e0ae25: shr rcx, 0x3c
    rcx = t81;

    // 0x141e0ae29: mov r10, r8
    r10 = v4793;

    // 0x141e0ae2c: shr r10, 0x20
    r10 = t82;

    // 0x141e0ae30: shr r10, cl
    r10 = t83;

    // 0x141e0ae3d: xor rcx, rdx
    rcx = t84;

    // 0x141e0ae40: xor r10, r8
    r10 = t85;

    // 0x141e0ae43: imul r10, rdi
    r10 = t86;

    // 0x141e0ae47: xor r10, r13
    r10 = t87;

    // 0x141e0ae54: xor rdi, r10
    rdi = t88;

    // 0x141e0ae57: mov rax, qword ptr [rbp - 0x58]
    rax = v2805;

    // 0x141e0ae5d: mov r14b, byte ptr [rbp - 0x30]
    r14 = t89;

    // 0x141e0ae64: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4393;

    // 0x141e0ae68: sub rdx, r15
    rdx = v4871;

    // 0x141e0ae75: add r11, rdx
    r11 = v4881;

    // 0x141e0ae83: or rdi, rcx
    rdi = t90;

    // 0x141e0ae86: sete bl
    rbx = t91;

    // 0x141e0ae93: mov rax, r12
    rax = v4784;

    // 0x141e0ae96: mov r8, r12
    r8 = v4784;

    // 0x141e0ae99: xor rax, rdi
    rax = t92;

    // 0x141e0ae9c: imul rax, rdi
    rax = t93;

    // 0x141e0aea0: mov rcx, rax
    rcx = v4930;

    // 0x141e0aea3: shr rcx, 0x3c
    rcx = t94;

    // 0x141e0aea7: mov r10, rax
    r10 = v4930;

    // 0x141e0aeaa: shr r10, 0x20
    r10 = t95;

    // 0x141e0aeae: shr r10, cl
    r10 = t96;

    // 0x141e0aeb1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3680;

    // 0x141e0aeb5: mov r12, qword ptr [rbp - 0x10]
    r12 = v3650;

    // 0x141e0aec4: mov r9, qword ptr [rbp - 0x48]
    r9 = v4352;

    // 0x141e0aecc: xor r10, rax
    r10 = t97;

    // 0x141e0aecf: imul r10, rdi
    r10 = t98;

    // 0x141e0aed6: xor r10, r13
    r10 = t99;

    // 0x141e0aeeb: sete cl
    rcx = t100;

    // 0x141e0aef3: mov rdi, rcx
    rdi = v5026;

    // 0x141e0af04: xor r8, rax
    r8 = t101;

    // 0x141e0af07: imul r8, rax
    r8 = t102;

    // 0x141e0af0b: mov rcx, r8
    rcx = v5055;

    // 0x141e0af0e: shr rcx, 0x3c
    rcx = t103;

    // 0x141e0af12: mov r9, r8
    r9 = v5055;

    // 0x141e0af15: shr r9, 0x20
    r9 = t104;

    // 0x141e0af19: shr r9, cl
    r9 = t105;

    // 0x141e0af1c: xor r9, r8
    r9 = t106;

    // 0x141e0af1f: imul r9, rax
    r9 = t107;

    // 0x141e0af23: xor r9, r13
    r9 = t108;

    // 0x141e0af26: mov r12, qword ptr [rbp - 0x60]
    r12 = v3384;

    // 0x141e0af2a: sub r9, r12
    r9 = v5095;

    // 0x141e0af31: mov rax, r9
    rax = v5104;

    // 0x141e0af34: mov r8, r15
    r8 = v4703;

    // 0x141e0af37: sub rax, r15
    rax = v5123;

    // 0x141e0af3a: sub rax, r11
    rax = v5127;

    // 0x141e0af47: add r13, rax
    r13 = t109;

    // 0x141e0af56: sub rdx, rax
    rdx = v4873;

    // 0x141e0af63: mov r10, qword ptr [rbp - 0x70]
    r10 = v3311;

    // 0x141e0af67: mov rbx, r10
    rbx = v5180;

    // 0x141e0af6a: xor rbx, rdi
    rbx = t110;

    // 0x141e0af6d: imul rbx, rdi
    rbx = t111;

    // 0x141e0af71: mov rcx, rbx
    rcx = v5191;

    // 0x141e0af74: shr rcx, 0x3c
    rcx = t112;

    // 0x141e0af78: mov rax, rbx
    rax = v5191;

    // 0x141e0af7b: shr rax, 0x20
    rax = t113;

    // 0x141e0af7f: shr rax, cl
    rax = t114;

    // 0x141e0af8c: add rsi, rdx
    rsi = v5220;

    // 0x141e0af8f: xor rax, rbx
    rax = t115;

    // 0x141e0af92: imul rax, rdi
    rax = t116;

    // 0x141e0afa0: mov rbx, r10
    rbx = v5180;

    // 0x141e0afa3: xor rbx, rdi
    rbx = t117;

    // 0x141e0afa6: imul rbx, rdi
    rbx = t118;

    // 0x141e0afaa: mov rcx, rbx
    rcx = v5252;

    // 0x141e0afad: shr rcx, 0x3c
    rcx = t119;

    // 0x141e0afb1: mov rdx, rbx
    rdx = v5252;

    // 0x141e0afb4: shr rdx, 0x20
    rdx = t120;

    // 0x141e0afb8: shr rdx, cl
    rdx = t121;

    // 0x141e0afbb: xor rdx, rbx
    rdx = t122;

    // 0x141e0afbe: imul rdx, rdi
    rdx = t123;

    // 0x141e0afc2: xor rdx, rax
    rdx = t124;

    // 0x141e0afcf: mov rbx, r10
    rbx = v5180;

    // 0x141e0afd2: mov r14, r10
    r14 = v5180;

    // 0x141e0afd5: xor rbx, rdi
    rbx = t125;

    // 0x141e0afd8: imul rbx, rdi
    rbx = t126;

    // 0x141e0afdc: mov rcx, rbx
    rcx = v5312;

    // 0x141e0afdf: shr rcx, 0x3c
    rcx = t127;

    // 0x141e0afe3: mov r15, rbx
    r15 = v5312;

    // 0x141e0afe6: shr r15, 0x20
    r15 = t128;

    // 0x141e0afea: shr r15, cl
    r15 = t129;

    // 0x141e0aff7: xor rcx, rdx
    rcx = t130;

    // 0x141e0affa: xor r15, rbx
    r15 = t131;

    // 0x141e0affd: imul r15, rdi
    r15 = t132;

    // 0x141e0b001: xor r15, rax
    r15 = t133;

    // 0x141e0b00e: xor rdx, r15
    rdx = t134;

    // 0x141e0b011: mov r9, qword ptr [rbp - 0x58]
    r9 = v2805;

    // 0x141e0b018: mov r10, qword ptr [rbp - 0x38]
    r10 = v3476;

    // 0x141e0b02a: or rdx, rcx
    rdx = t135;

    // 0x141e0b02d: sete dl
    rdx = t136;

    // 0x141e0b03a: mov rbx, r14
    rbx = v5303;

    // 0x141e0b03d: xor rbx, rdi
    rbx = t137;

    // 0x141e0b040: imul rbx, rdi
    rbx = t138;

    // 0x141e0b044: mov rcx, rbx
    rcx = v5427;

    // 0x141e0b047: shr rcx, 0x3c
    rcx = t139;

    // 0x141e0b04b: mov r15, rbx
    r15 = v5427;

    // 0x141e0b04e: shr r15, 0x20
    r15 = t140;

    // 0x141e0b052: shr r15, cl
    r15 = t141;

    // 0x141e0b055: and dl, r10b
    rdx = t142;

    // 0x141e0b058: xor r15, rbx
    r15 = t143;

    // 0x141e0b05b: imul r15, rdi
    r15 = t144;

    // 0x141e0b05f: xor r15, rax
    r15 = t145;

    // 0x141e0b071: sete dil
    rdi = t146;

    // 0x141e0b075: mov r10, rdi
    r10 = v5498;

    // 0x141e0b082: mov rdi, r14
    rdi = v5303;

    // 0x141e0b085: xor rdi, r15
    rdi = t147;

    // 0x141e0b088: imul rdi, r15
    rdi = t148;

    // 0x141e0b08c: mov rcx, rdi
    rcx = v5513;

    // 0x141e0b08f: shr rcx, 0x3c
    rcx = t149;

    // 0x141e0b093: mov r14, rdi
    r14 = v5513;

    // 0x141e0b096: shr r14, 0x20
    r14 = t150;

    // 0x141e0b09a: shr r14, cl
    r14 = t151;

    // 0x141e0b0a3: xor r14, rdi
    r14 = t152;

    // 0x141e0b0a6: imul r14, r15
    r14 = t153;

    // 0x141e0b0aa: xor r14, rax
    r14 = t154;

    // 0x141e0b0ad: sub r14, r12
    r14 = v5562;

    // 0x141e0b0b0: mov rax, r14
    rax = v5569;

    // 0x141e0b0b3: sub rax, r8
    rax = v5577;

    // 0x141e0b0b6: sub rax, r11
    rax = v5579;

    // 0x141e0b0b9: sub rax, r13
    rax = v5587;

    // 0x141e0b0bc: sub rax, rsi
    rax = v5595;

    // 0x141e0b0c9: add rcx, rax
    rcx = t155;

    // 0x141e0b0cc: mov r11, r8
    r11 = v5125;

    // 0x141e0b0cf: add r11, qword ptr [rbp - 0x98]
    r11 = v3440;

    // 0x141e0b0d6: add r11, qword ptr [rbp - 0x10]
    r11 = v5623;

    // 0x141e0b0da: add r11, rsi
    r11 = v5631;

    // 0x141e0b0e1: mov r13, r10
    r13 = v5544;

    // 0x141e0b0f1: add r11, rcx
    r11 = v5655;

    // 0x141e0b0f8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4516;

    // 0x141e0b0ff: or rdx, qword ptr [rbp - 0xc0]
    rdx = t156;

    // 0x141e0b115: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3270;

    // 0x141e0b11c: mov rsi, r9
    rsi = v5697;

    // 0x141e0b11f: imul rsi, rcx
    rsi = t157;

    // 0x141e0b123: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5026;

    // 0x141e0b127: or rdi, qword ptr [rbp - 0x78]
    rdi = v4891;

    // 0x141e0b12b: mov r8, rdi
    r8 = v5707;

    // 0x141e0b139: or rdx, qword ptr [rbp - 0xc8]
    rdx = t158;

    // 0x141e0b140: setne dl
    rdx = t159;

    // 0x141e0b143: or dl, dil
    rdx = t160;

    // 0x141e0b146: and dl, al
    rdx = t161;

    // 0x141e0b148: movzx eax, dl
    rax = t162;

    // 0x141e0b14b: or rax, r8
    rax = v5761;

    // 0x141e0b14e: mov rdi, rax
    rdi = v5763;

    // 0x141e0b151: imul rdi, r9
    rdi = t163;

    // 0x141e0b163: imul rdx, rdi
    rdx = t164;

    // 0x141e0b167: add rdx, rsi
    rdx = t165;

    // 0x141e0b16a: imul r9, r8
    r9 = t166;

    // 0x141e0b172: imul rsi, rdi
    rsi = t167;

    // 0x141e0b176: add rsi, r9
    rsi = t168;

    // 0x141e0b183: lea r8, [rsi + rdi]
    r8 = v5802;

    // 0x141e0b18b: add rdi, rsi
    rdi = v5802;

    // 0x141e0b18e: mov r10, qword ptr [rbp - 0x48]
    r10 = v5390;

    // 0x141e0b196: sub rdi, r8
    rdi = v5820;

    // 0x141e0b199: add r8, rdx
    r8 = v5784;

    // 0x141e0b1a0: add r8, rdi
    r8 = v5842;

    // 0x141e0b1a3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x141e0b1b8: mov r8, qword ptr [rbp - 0x20]
    r8 = v3283;

    // 0x141e0b1bc: mov rcx, r8
    rcx = v5888;

    // 0x141e0b1bf: imul rcx, rbx
    rcx = t169;

    // 0x141e0b1c3: imul rax, r8
    rax = t170;

    // 0x141e0b1d5: imul rsi, rax
    rsi = t171;

    // 0x141e0b1d9: add rsi, rcx
    rsi = t172;

    // 0x141e0b1dc: imul r8, rdi
    r8 = t173;

    // 0x141e0b1e0: mov r11, r8
    r11 = v5916;

    // 0x141e0b1ed: mov r12, qword ptr [rbp - 0x28]
    r12 = v3285;

    // 0x141e0b1f1: and rdi, r12
    rdi = t174;

    // 0x141e0b1f4: add rdi, rdi
    rdi = t175;

    // 0x141e0b201: add rcx, r12
    rcx = t176;

    // 0x141e0b204: mov r9, rcx
    r9 = v5943;

    // 0x141e0b207: sub rcx, rdi
    rcx = t177;

    // 0x141e0b214: mov r15, r12
    r15 = v5924;

    // 0x141e0b217: and r15, rdi
    r15 = t178;

    // 0x141e0b21a: and r9, rdi
    r9 = t179;

    // 0x141e0b21d: mov r8, r12
    r8 = v5924;

    // 0x141e0b220: shr r8, 0x2a
    r8 = t180;

    // 0x141e0b224: shr r12, 0x29
    r12 = t181;

    // 0x141e0b228: and r12d, 0x21c815
    r12 = t182;

    // 0x141e0b232: adc r8d, 0
    r8 = t183;

    // 0x141e0b236: and rcx, rdi
    rcx = t184;

    // 0x141e0b23c: sbb r8d, r12d
    r8 = t185;

    // 0x141e0b23f: add r8d, 0x10e40a
    r8 = t186;

    // 0x141e0b246: shl r8, 0x2a
    r8 = t187;

    // 0x141e0b24a: or r8, rcx
    r8 = t188;

    // 0x141e0b251: imul rcx, rax
    rcx = t189;

    // 0x141e0b255: add rcx, r11
    rcx = t190;

    // 0x141e0b258: lea rax, [rcx + r8]
    rax = t191;

    // 0x141e0b25c: imul r8, rbx
    r8 = t192;

    // 0x141e0b260: add r8, rcx
    r8 = t193;

    // 0x141e0b267: mov rdi, r10
    rdi = v5828;

    // 0x141e0b26a: add rsi, rax
    rsi = v5908;

    // 0x141e0b26d: sub r8, rax
    r8 = v6087;

    // 0x141e0b274: add r8, rsi
    r8 = v6101;

    // 0x141e0b27b: mov r9, qword ptr [rbp - 0x18]
    r9 = v4540;

    // 0x141e0b27f: mov rax, qword ptr [rbp - 0x68]
    rax = v4371;

    // 0x141e0b283: or r9, rax
    r9 = v6142;

    // 0x141e0b286: mov r8, r9
    r8 = v6144;

    // 0x141e0b289: mov rsi, r9
    rsi = v6144;

    // 0x141e0b29a: mov r12, r13
    r12 = v5651;

    // 0x141e0b2a4: mov r10, r13
    r10 = v5651;

    // 0x141e0b2a7: or r10, rdi
    r10 = v6099;

    // 0x141e0b2aa: mov r11, qword ptr [rbp - 0x88]
    r11 = v2929;

    // 0x141e0b2b1: mov rcx, r8
    rcx = v6151;

    // 0x141e0b2d8: add r13, r8
    r13 = v6210;

    // 0x141e0b2db: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5707;

    // 0x141e0b2f1: sub r8, r13
    r8 = v6210;

    // 0x141e0b2f4: add rcx, r8
    rcx = v6234;

    // 0x141e0b305: add rdx, r9
    rdx = v6254;

    // 0x141e0b317: sub r9, rdx
    r9 = v6157;

    // 0x141e0b324: add r15, r9
    r15 = v6295;

    // 0x141e0b32b: or rdi, rax
    rdi = v6142;

    // 0x141e0b32e: or rdi, qword ptr [rbp - 0x18]
    rdi = v4540;

    // 0x141e0b332: or rdi, rbx
    rdi = v6222;

    // 0x141e0b335: or rdi, r12
    rdi = v6161;

    // 0x141e0b350: add rdi, rax
    rdi = v6343;

    // 0x141e0b35b: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x141e0b375: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3311;

    // 0x141e0b379: sub rax, rdx
    rax = t194;

    // 0x141e0b386: add rdi, rax
    rdi = t195;

    // 0x141e0b38d: add rdi, rdx
    rdi = v6379;

    // 0x141e0b3b5: add rax, rdi
    rax = v6430;

    // 0x141e0b3b8: add rax, r13
    rax = v6224;

    // 0x141e0b3c9: add rdi, r8
    rdi = v6234;

    // 0x141e0b3cc: add rax, rcx
    rax = v6250;

    // 0x141e0b3cf: sub rdi, rcx
    rdi = v6456;

    // 0x141e0b3d2: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5651;

    // 0x141e0b3dd: add rdi, rax
    rdi = v6464;

    // 0x141e0b3e8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3324;

    // 0x141e0b401: add rcx, rdx
    rcx = v6505;

    // 0x141e0b40e: imul rdi, rdx
    rdi = t196;

    // 0x141e0b420: add r8, rdi
    r8 = v6527;

    // 0x141e0b427: add r8, rcx
    r8 = v6517;

    // 0x141e0b43c: sub rax, qword ptr [rbp - 0x60]
    rax = v6568;

    // 0x141e0b445: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4618;

    // 0x141e0b44c: sub rdx, rax
    rdx = v6582;

    // 0x141e0b459: add rcx, rdx
    rcx = t197;

    // 0x141e0b461: add rcx, rax
    rcx = v6578;

    // 0x141e0b464: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4393;

    // 0x141e0b468: sub rdx, rcx
    rdx = v6614;

    // 0x141e0b475: add rax, rdx
    rax = v6624;

    // 0x141e0b47d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5104;

    // 0x141e0b481: sub rdx, rcx
    rdx = v6638;

    // 0x141e0b484: sub rdx, rax
    rdx = v6640;

    // 0x141e0b491: add rdi, rdx
    rdi = t198;

    // 0x141e0b499: sub r14, rcx
    r14 = v5569;

    // 0x141e0b49c: sub r14, rax
    r14 = v6670;

    // 0x141e0b49f: sub r14, rdi
    r14 = v6678;

    // 0x141e0b4ac: add r8, r14
    r8 = t199;

    // 0x141e0b4af: add rcx, qword ptr [rbp - 0x98]
    rcx = v3440;

    // 0x141e0b4b6: add rcx, rax
    rcx = v6704;

    // 0x141e0b4b9: add rcx, rdi
    rcx = v6712;

    // 0x141e0b4cd: add rax, r8
    rax = v6730;

    // 0x141e0b4e6: sub r9, r15
    r9 = v6287;

    // 0x141e0b4e9: add r9, rax
    r9 = v6761;

    // 0x141e0b4f0: add rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x141e0b4f7: add rsi, qword ptr [rbp - 0x28]
    rsi = v6787;

    // 0x141e0b4fb: add rsi, r15
    rsi = v6795;

    // 0x141e0b4fe: add rsi, r9
    rsi = v6803;

    // 0x141e0b519: pop rbp
    rbp = v2057;

    // 0x14144e943: mov rbp, rsp
    rbp = v6850;

    // 0x14144e94d: mov rax, qword ptr [r12]
    rax = v5663;

    // 0x14144e958: mov rax, qword ptr [r12 + 0x30]
    rax = v6121;

    // 0x14144e970: mov r11, qword ptr [r12 + 0x198]
    r11 = v6742;

    // 0x14144e98c: mov rdx, rax
    rdx = v6922;

    // 0x14144e98f: mov r8, rax
    r8 = v6922;

    // 0x14144e9b5: mov rdi, rsi
    rdi = v6963;

    // 0x14144e9d9: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14144e9ff: or rsi, rdi
    rsi = v7038;

    // 0x14144ea02: imul rax, rsi
    rax = v6938;

    // 0x14144ea06: mov r9, rsi
    r9 = v7051;

    // 0x14144ea0c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14144ea1b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v6353;

    // 0x14144ea2a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14144ea39: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6403;

    // 0x14144ea48: mov r13, qword ptr [r12 + 0xf0]
    r13 = v6486;

    // 0x14144ea50: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14144ea5f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14144ea7d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14144ea8c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14144ea9b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6549;

    // 0x14144eacb: mov rdi, r8
    rdi = v6926;

    // 0x14144eace: mov rcx, r8
    rcx = v6926;

    // 0x14144eae1: imul rdx, rsi
    rdx = v7242;

    // 0x14144eb03: mov rcx, rdi
    rcx = v7228;

    // 0x14144eb06: mov r10, rdi
    r10 = v7228;

    // 0x14144eb19: imul rdx, rsi
    rdx = v7289;

    // 0x14144eb3a: mov rcx, r10
    rcx = v7277;

    // 0x14144eb4d: imul rdx, rsi
    rdx = v7334;

    // 0x14144eb65: mov rcx, r10
    rcx = v7277;

    // 0x14144eb78: imul rdx, rsi
    rdx = v7386;

    // 0x14144eb93: mov rcx, r10
    rcx = v7277;

    // 0x14144eba6: imul rdx, rsi
    rdx = v7438;

    // 0x14144ebc1: mov rdx, r11
    rdx = v6911;

    // 0x14144ebdf: mov rax, r10
    rax = v7277;

    // 0x14144ebe2: sub rax, r13
    rax = v7512;

    // 0x14144ebe5: imul rax, rsi
    rax = v7514;

    // 0x14144ec04: mov rcx, r13
    rcx = v7124;

    // 0x14144ec1e: mov r14, rcx
    r14 = v7568;

    // 0x14144ec2e: or r15, rax
    r15 = v7559;

    // 0x14144ec39: mov rsi, r13
    rsi = v7124;

    // 0x14144ec4b: mov rbx, rsi
    rbx = v7664;

    // 0x14144ec66: or r15, rax
    r15 = v7711;

    // 0x14144ec6d: mov rax, r10
    rax = v7277;

    // 0x14144ec73: imul rax, r9
    rax = v7738;

    // 0x14144ec7e: mov r10, r9
    r10 = v7062;

    // 0x14144ecab: mov rdx, rcx
    rdx = v7824;

    // 0x14144ecb2: or r9, rdx
    r9 = v7800;

    // 0x14144eccb: or r9, rdx
    r9 = v7880;

    // 0x14144ecce: mov rcx, r9
    rcx = v7887;

    // 0x14144ece6: mov r9, r8
    r9 = v7264;

    // 0x14144ecf7: imul rax, r10
    rax = v7947;

    // 0x14144ed0a: mov rdx, rdi
    rdx = v7311;

    // 0x14144ed12: mov rcx, rsi
    rcx = v7937;

    // 0x14144ed69: mov r14, rax
    r14 = v8128;

    // 0x14144ed75: mov rax, rdx
    rax = v7974;

    // 0x14144ee1f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7933;

    // 0x14144ee69: mov rsi, qword ptr [rbp - 0x150]
    rsi = v8128;

    // 0x14144eee5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7346;

    // 0x14144ef09: mov r8, qword ptr [rbp - 0x98]
    r8 = v7124;

    // 0x14144ef23: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7568;

    // 0x14144ef29: mov rdx, rcx
    rdx = v8791;

    // 0x14144ef30: or rdi, rdx
    rdi = v8765;

    // 0x14144ef54: or rdi, rdx
    rdi = v8855;

    // 0x14144ef57: mov r10, rdi
    r10 = v8862;

    // 0x14144ef81: mov r8, rax
    r8 = v8915;

    // 0x14144ef9b: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8962;

    // 0x14144efac: mov r12, rsi
    r12 = v8707;

    // 0x14144f027: mov r12, r8
    r12 = v9143;

    // 0x14144f04c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7124;

    // 0x14144f0a3: mov rsi, rdx
    rsi = v9339;

    // 0x14144f0cc: mov rbx, qword ptr [rbp - 0x178]
    rbx = v8707;

    // 0x14144f134: mov r10, rbx
    r10 = v9407;

    // 0x14144f17e: mov rax, qword ptr [rbp - 0x40]
    rax = v9339;

    // 0x14144f1f7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7398;

    // 0x14144f20b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7450;

    // 0x14144f22e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9547;

    // 0x14144f23f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7124;

    // 0x14144f253: mov rax, qword ptr [rbp - 0x38]
    rax = v7568;

    // 0x14144f260: or rdi, rax
    rdi = v9946;

    // 0x14144f268: mov rax, qword ptr [rbp - 0x70]
    rax = v7664;

    // 0x14144f26f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7493;

    // 0x14144f276: mov r8, qword ptr [rbp - 0x10]
    r8 = v7522;

    // 0x14144f28f: or rdi, rax
    rdi = v10036;

    // 0x14144f2a3: imul rax, qword ptr [rbp - 0xb8]
    rax = v10063;

    // 0x14144f2bd: mov rax, qword ptr [rbp - 0x108]
    rax = v7206;

    // 0x14144f2d7: mov r10, rsi
    r10 = v9859;

    // 0x14144f2dc: mov rbx, rax
    rbx = v10097;

    // 0x14144f2e8: mov r9, rcx
    r9 = v10125;

    // 0x14144f2f4: mov r15, rax
    r15 = v10155;

    // 0x14144f31c: mov r13, r10
    r13 = v10123;

    // 0x14144f32d: mov r11, r8
    r11 = v10241;

    // 0x14144f33d: mov r14, rbx
    r14 = v10132;

    // 0x14144f344: mov r10, r8
    r10 = v10274;

    // 0x14144f34e: mov r12, r9
    r12 = v10143;

    // 0x14144f35c: mov r9, r8
    r9 = v10309;

    // 0x14144f43e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7718;

    // 0x14144f442: mov r12, qword ptr [rbp - 0x90]
    r12 = v7746;

    // 0x14144f451: mov r14, qword ptr [rbp - 0x10]
    r14 = v10344;

    // 0x14144f455: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10274;

    // 0x14144f479: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10413;

    // 0x14144f480: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10309;

    // 0x14144f4ab: mov rsi, rax
    rsi = v10778;

    // 0x14144f527: mov rax, qword ptr [rbp - 0x98]
    rax = v7124;

    // 0x14144f53b: mov rax, qword ptr [rbp - 0x38]
    rax = v7568;

    // 0x14144f548: or rdx, rax
    rdx = v10993;

    // 0x14144f550: mov rax, qword ptr [rbp - 0x70]
    rax = v7664;

    // 0x14144f568: or rdx, rax
    rdx = v11068;

    // 0x14144f56b: mov rsi, rdx
    rsi = v11075;

    // 0x14144f575: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7126;

    // 0x14144f57c: shr rcx, 2
    rcx = t200;

    // 0x14144f580: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6911;

    // 0x14144f591: imul ecx, eax
    rcx = t201;

    // 0x14144f594: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9865;

    // 0x14144f5a2: lea edx, [r8 + rcx]
    rdx = t201;

    // 0x14144f5ac: mov edi, edx
    rdi = t201;

    // 0x14144f5ae: sub edi, eax
    rdi = t201;

    // 0x14144f5c1: imul rax, qword ptr [rbp - 0xb8]
    rax = v11177;

    // 0x14144f5d3: mov r10, r8
    r10 = v11126;

    // 0x14144f5e0: mov esi, ecx
    rsi = t201;

    // 0x14144f5e2: and esi, eax
    rsi = t202;

    // 0x14144f5e4: mov ebx, esi
    rbx = t202;

    // 0x14144f5ec: and edx, eax
    rdx = t203;

    // 0x14144f5ee: mov r8d, edi
    r8 = t201;

    // 0x14144f5f1: and r8d, eax
    r8 = t204;

    // 0x14144f5ff: mov eax, edi
    rax = t201;

    // 0x14144f601: and eax, esi
    rax = t205;

    // 0x14144f603: add eax, eax
    rax = t206;

    // 0x14144f605: add esi, edi
    rsi = t207;

    // 0x14144f607: and esi, r9d
    rsi = t208;

    // 0x14144f60a: neg eax
    rax = t209;

    // 0x14144f60c: lea r14d, [rdi + rax]
    r14 = t210;

    // 0x14144f610: add r14d, 0x326
    r14 = t211;

    // 0x14144f617: and r14d, r9d
    r14 = t212;

    // 0x14144f622: mov r11, rdi
    r11 = v11328;

    // 0x14144f63c: mov edi, ecx
    rdi = t201;

    // 0x14144f63e: shr edi, 0xc
    rdi = t213;

    // 0x14144f641: mov eax, edi
    rax = t213;

    // 0x14144f643: mov r15, rdi
    r15 = v11378;

    // 0x14144f64d: and eax, r9d
    rax = t214;

    // 0x14144f659: mov rax, r10
    rax = v11202;

    // 0x14144f667: mov edi, ecx
    rdi = t201;

    // 0x14144f669: shr edi, 0xb
    rdi = t215;

    // 0x14144f68b: add r15d, r11d
    r15 = t213;

    // 0x14144f68e: add r15d, ecx
    r15 = t213;

    // 0x14144f691: mov r11d, r15d
    r11 = t213;

    // 0x14144f699: and r11d, edi
    r11 = t216;

    // 0x14144f69c: sub r15d, r10d
    r15 = t213;

    // 0x14144f69f: sub r15d, r9d
    r15 = t213;

    // 0x14144f6a2: mov edx, r15d
    rdx = t213;

    // 0x14144f6a5: and edx, edi
    rdx = t217;

    // 0x14144f6b1: mov edx, r15d
    rdx = t213;

    // 0x14144f6b4: adc dx, 0
    rdx = t218;

    // 0x14144f6b8: add r15d, r15d
    r15 = t219;

    // 0x14144f6bb: and r15d, 0x1b4
    r15 = t220;

    // 0x14144f6c9: seta r8b
    r8 = t221;

    // 0x14144f6cd: add edx, 0xda
    rdx = t222;

    // 0x14144f6d3: mov r12d, edx
    r12 = t222;

    // 0x14144f6d6: sub edx, r8d
    rdx = t223;

    // 0x14144f6d9: sub edx, r15d
    rdx = t224;

    // 0x14144f6dc: mov r13d, edx
    r13 = t224;

    // 0x14144f6df: shl edx, 0xc
    rdx = t225;

    // 0x14144f6e2: or edx, r14d
    rdx = t226;

    // 0x14144f6f7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11122;

    // 0x14144f6fe: mov esi, edx
    rsi = t201;

    // 0x14144f700: shr esi, 0x18
    rsi = t227;

    // 0x14144f703: mov r14, rsi
    r14 = v11689;

    // 0x14144f718: mov esi, edx
    rsi = t201;

    // 0x14144f71a: shr esi, 0x17
    rsi = t228;

    // 0x14144f728: lea esi, [rdi + r14]
    rsi = t227;

    // 0x14144f72c: sub sil, al
    rsi = t229;

    // 0x14144f734: and r12d, eax
    r12 = t230;

    // 0x14144f737: and r13d, eax
    r13 = t231;

    // 0x14144f745: mov rdi, qword ptr [rbp - 0x130]
    rdi = v11328;

    // 0x14144f760: add cl, sil
    rcx = t232;

    // 0x14144f763: mov edx, dword ptr [rbp - 0xe8]
    rdx = t217;

    // 0x14144f77d: sete sil
    rsi = t233;

    // 0x14144f787: sub cl, r9b
    rcx = t232;

    // 0x14144f78a: lea eax, [rcx + rcx]
    rax = t234;

    // 0x14144f78d: and al, 0x56
    rax = t235;

    // 0x14144f793: seta sil
    rsi = t236;

    // 0x14144f797: mov edi, r8d
    rdi = t237;

    // 0x14144f79a: or di, r15w
    rdi = t238;

    // 0x14144f79e: sete bl
    rbx = t239;

    // 0x14144f7a1: and r8b, bl
    r8 = t240;

    // 0x14144f7a4: or r8b, sil
    r8 = t241;

    // 0x14144f7a7: or r8b, al
    r8 = t242;

    // 0x14144f7ae: adc cl, 0
    rcx = t243;

    // 0x14144f7b1: sub cl, r8b
    rcx = t244;

    // 0x14144f7b4: add cl, 0xab
    rcx = t245;

    // 0x14144f7b7: movzx eax, cl
    rax = t246;

    // 0x14144f7ba: shl eax, 0x18
    rax = t247;

    // 0x14144f7c2: mov edx, dword ptr [rbp - 0xa4]
    rdx = t226;

    // 0x14144f7c8: and edx, ecx
    rdx = t248;

    // 0x14144f7ca: or edx, eax
    rdx = t249;

    // 0x14144f7dc: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v6911;

    // 0x14144f7f0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7085;

    // 0x14144f7fb: mov rdi, rax
    rdi = v12022;

    // 0x14144f808: mov rax, rcx
    rax = v12020;

    // 0x14144f80b: mov r8, rcx
    r8 = v12020;

    // 0x14144f812: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7124;

    // 0x14144f828: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7568;

    // 0x14144f835: or rcx, rsi
    rcx = v12050;

    // 0x14144f83e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10462;

    // 0x14144f842: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10428;

    // 0x14144f852: mov r9, qword ptr [rbp - 0x70]
    r9 = v7664;

    // 0x14144f87a: mov rsi, r9
    rsi = v12121;

    // 0x14144f881: add rcx, rsi
    rcx = v12156;

    // 0x14144f884: mov r9, qword ptr [rbp - 0x268]
    r9 = v6995;

    // 0x14144f89c: sub rdx, rcx
    rdx = v12197;

    // 0x14144f8a2: add rbx, rcx
    rbx = v12213;

    // 0x14144f8ad: add rbx, rdx
    rbx = v12221;

    // 0x14144f8f2: add rdx, rsi
    rdx = v12298;

    // 0x14144f909: mov rcx, rax
    rcx = v12189;

    // 0x14144f91c: mov rsi, r9
    rsi = v12181;

    // 0x14144f926: add rbx, rdx
    rbx = v12356;

    // 0x14144f93d: mov rcx, rax
    rcx = v12189;

    // 0x14144f957: add r9, rdx
    r9 = v12416;

    // 0x14144f96e: mov rcx, rax
    rcx = v12189;

    // 0x14144f988: add r9, rdx
    r9 = v12476;

    // 0x14144f99f: mov rcx, rax
    rcx = v12189;

    // 0x14144f9b9: add r9, rdx
    r9 = v12536;

    // 0x14144f9d0: mov rcx, rax
    rcx = v12189;

    // 0x14144f9ea: add r9, rdx
    r9 = v12596;

    // 0x14144fa01: mov rcx, rax
    rcx = v12189;

    // 0x14144fa22: add r9, rdx
    r9 = v12656;

    // 0x14144fa50: add rdx, rcx
    rdx = v12725;

    // 0x14144fa67: mov rax, r11
    rax = v12187;

    // 0x14144fa84: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v12792;

    // 0x14144fa99: mov r9, qword ptr [rbp - 0x170]
    r9 = v8150;

    // 0x14144faa0: mov rax, qword ptr [rbp - 0x168]
    rax = v10123;

    // 0x14144faaa: mov r12, qword ptr [rbp - 0xb0]
    r12 = v7933;

    // 0x14144fab1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7206;

    // 0x14144fabe: mov rdx, qword ptr [rbp - 0x280]
    rdx = v10145;

    // 0x14144fac5: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9865;

    // 0x14144fae0: mov rdi, qword ptr [rbp - 0x290]
    rdi = v10099;

    // 0x14144fb05: mov r11, qword ptr [rbp - 0x178]
    r11 = v8707;

    // 0x14144fb0c: mov rdx, r14
    rdx = v12859;

    // 0x14144fb20: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10143;

    // 0x14144fb2f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v11122;

    // 0x14144fb36: add edx, r13d
    rdx = t201;

    // 0x14144fb39: sub edx, edi
    rdx = t201;

    // 0x14144fb51: sub edx, eax
    rdx = t201;

    // 0x14144fb62: sub edx, r9d
    rdx = t201;

    // 0x14144fb6d: mov rax, qword ptr [rbp - 0x278]
    rax = v8923;

    // 0x14144fb74: lea ecx, [rdx + rax]
    rcx = t201;

    // 0x14144fb77: sub ecx, esi
    rcx = t201;

    // 0x14144fb79: mov r11d, edx
    r11 = t201;

    // 0x14144fb7c: sub edx, esi
    rdx = t201;

    // 0x14144fb7e: mov esi, edx
    rsi = t201;

    // 0x14144fb84: mov edi, ecx
    rdi = t201;

    // 0x14144fb86: sub ecx, edx
    rcx = t201;

    // 0x14144fb8d: mov eax, ecx
    rax = t201;

    // 0x14144fb8f: and eax, edx
    rax = t250;

    // 0x14144fb91: add eax, eax
    rax = t251;

    // 0x14144fb93: mov r9d, ecx
    r9 = t201;

    // 0x14144fb96: add ecx, edx
    rcx = t252;

    // 0x14144fb98: mov edx, ecx
    rdx = t252;

    // 0x14144fb9a: sub ecx, eax
    rcx = t253;

    // 0x14144fba3: mov r12, qword ptr [rbp - 0x18]
    r12 = v12926;

    // 0x14144fbb9: mov r13, qword ptr [rbp - 0x30]
    r13 = v13043;

    // 0x14144fbec: and edi, eax
    rdi = t254;

    // 0x14144fbf4: and r11d, eax
    r11 = t255;

    // 0x14144fbfe: and esi, eax
    rsi = t256;

    // 0x14144fc07: and r9d, eax
    r9 = t257;

    // 0x14144fc11: and edx, eax
    rdx = t258;

    // 0x14144fc19: and ecx, eax
    rcx = t259;

    // 0x14144fc21: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10241;

    // 0x14144fc35: mov rax, qword ptr [rbp - 0x58]
    rax = v10274;

    // 0x14144fc39: mov rdx, qword ptr [rbp - 0x150]
    rdx = v8128;

    // 0x14144fc4a: mov rsi, qword ptr [rbp - 0x130]
    rsi = v11328;

    // 0x14144fc53: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10309;

    // 0x14144fc64: mov r13, qword ptr [rbp - 0x50]
    r13 = v9143;

    // 0x14144fc80: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13260;

    // 0x14144fc8b: mov r8, rdx
    r8 = v13615;

    // 0x14144fc9a: mov r9, rdx
    r9 = v13645;

    // 0x14144fc9d: mov rax, qword ptr [rbp - 0x90]
    rax = v11419;

    // 0x14144fcb7: mov r14, qword ptr [rbp - 0x10]
    r14 = v10344;

    // 0x14144fcbb: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v11378;

    // 0x14144fcc2: add r12d, r14d
    r12 = t213;

    // 0x14144fcc5: add r12d, r13d
    r12 = t213;

    // 0x14144fcc8: add r12d, ecx
    r12 = t213;

    // 0x14144fccb: add r12d, r8d
    r12 = t213;

    // 0x14144fcce: sub r12d, r9d
    r12 = t213;

    // 0x14144fcd1: mov r8, rdx
    r8 = v13645;

    // 0x14144fcd4: sub r12d, eax
    r12 = t213;

    // 0x14144fcd7: mov r15, qword ptr [rbp - 0x40]
    r15 = v9339;

    // 0x14144fcdb: add r15d, r12d
    r15 = t213;

    // 0x14144fce1: mov rax, qword ptr [rbp - 0x30]
    rax = v13296;

    // 0x14144fcf8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7887;

    // 0x14144fcfc: mov r9, qword ptr [rbp - 0x100]
    r9 = v7955;

    // 0x14144fd0a: add r15d, r11d
    r15 = t213;

    // 0x14144fd16: mov rax, rdx
    rax = v13805;

    // 0x14144fd1c: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v10357;

    // 0x14144fd23: mov rbx, rsi
    rbx = v13520;

    // 0x14144fd3d: mov r14, qword ptr [rbp - 0x90]
    r14 = v13651;

    // 0x14144fd56: mov rdi, rax
    rdi = v13807;

    // 0x14144fd5d: sub r15d, edi
    r15 = t213;

    // 0x14144fd80: sub r15d, r11d
    r15 = t213;

    // 0x14144fd9d: add r15d, ecx
    r15 = t213;

    // 0x14144fdae: mov r9, qword ptr [rbp - 0xc0]
    r9 = v13474;

    // 0x14144fdc2: mov r10, qword ptr [rbp - 0x10]
    r10 = v10344;

    // 0x14144fdc6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13615;

    // 0x14144fdd0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13296;

    // 0x14144fde4: mov r13, r14
    r13 = v13863;

    // 0x14144fdfb: sub r15d, esi
    r15 = t213;

    // 0x14144fdfe: mov r14, rsi
    r14 = v14024;

    // 0x14144fe1e: sub r15d, edi
    r15 = t213;

    // 0x14144fe23: mov edx, dword ptr [rbp - 0xd4]
    rdx = t255;

    // 0x14144fe37: add r15d, ecx
    r15 = t213;

    // 0x14144fe4c: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v8862;

    // 0x14144fe53: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v8970;

    // 0x14144fe5a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9922;

    // 0x14144fe62: mov rax, qword ptr [rbp - 0xf8]
    rax = v13526;

    // 0x14144fe6f: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v13328;

    // 0x14144fe9b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13877;

    // 0x14144fec6: sub r15d, r11d
    r15 = t213;

    // 0x14144feeb: sub r15d, ebx
    r15 = t213;

    // 0x14144fef0: mov r9d, dword ptr [rbp - 0xd8]
    r9 = t254;

    // 0x14144feff: seta dl
    rdx = t260;

    // 0x14144ff02: mov r9d, edx
    r9 = t261;

    // 0x14144ff0b: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v10043;

    // 0x14144ff12: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v10071;

    // 0x14144ff24: add r15d, r9d
    r15 = t262;

    // 0x14144ff29: mov r9d, dword ptr [rbp - 0xd4]
    r9 = t255;

    // 0x14144ff3e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v13555;

    // 0x14144ff62: mov r8, qword ptr [rbp - 0x38]
    r8 = v13807;

    // 0x14144ff6b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13988;

    // 0x14144ff76: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v13360;

    // 0x14144ff82: mov r11, rdx
    r11 = v14663;

    // 0x14144ff85: mov r14, qword ptr [rbp - 0x58]
    r14 = v14257;

    // 0x14144ff9f: sub r15d, r13d
    r15 = t262;

    // 0x14144ffc8: sub r15d, r10d
    r15 = t262;

    // 0x14144ffcb: mov esi, r15d
    rsi = t262;

    // 0x14144ffce: and esi, edx
    rsi = t263;

    // 0x14144ffd8: mov esi, dword ptr [rbp - 0x220]
    rsi = t257;

    // 0x14144ffee: sub r15d, edx
    r15 = t262;

    // 0x14144fff3: mov r9d, dword ptr [rbp - 0x224]
    r9 = t258;

    // 0x141450002: setb dl
    rdx = t264;

    // 0x141450005: mov rsi, rdx
    rsi = v14856;

    // 0x14145000f: sub r12d, dword ptr [rbp - 0xf0]
    r12 = t213;

    // 0x141450016: add r12d, eax
    r12 = t213;

    // 0x141450019: sub r12d, r8d
    r12 = t213;

    // 0x14145001c: sub r12d, dword ptr [rbp - 0x40]
    r12 = t213;

    // 0x141450020: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14221;

    // 0x141450024: add r12d, ecx
    r12 = t213;

    // 0x141450027: add r12d, edx
    r12 = t213;

    // 0x14145002a: sub r12d, r14d
    r12 = t213;

    // 0x14145002d: sub r12d, ebx
    r12 = t213;

    // 0x141450030: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13409;

    // 0x141450037: shr edx, 0xb
    rdx = t265;

    // 0x14145003d: mov eax, r12d
    rax = t213;

    // 0x141450040: sub r12d, r10d
    r12 = t213;

    // 0x141450043: lea ecx, [rdx + r12*2]
    rcx = t266;

    // 0x141450058: and eax, edx
    rax = t267;

    // 0x14145006a: mov edi, r12d
    rdi = t213;

    // 0x14145006d: and edi, edx
    rdi = t268;

    // 0x141450075: mov r8, r15
    r8 = v14829;

    // 0x141450078: sub r8d, ecx
    r8 = t262;

    // 0x14145007b: mov ecx, r8d
    rcx = t262;

    // 0x14145007e: and ecx, edx
    rcx = t269;

    // 0x141450086: lea edi, [r8 + rsi]
    rdi = t270;

    // 0x141450091: add r8d, r8d
    r8 = t271;

    // 0x141450094: and r8d, 0xdf8
    r8 = t272;

    // 0x14145009b: mov rsi, r8
    rsi = v15082;

    // 0x1414500a4: mov ecx, dword ptr [rbp - 0x228]
    rcx = t259;

    // 0x1414500ae: seta dl
    rdx = t273;

    // 0x1414500b1: mov r9d, edx
    r9 = t274;

    // 0x1414500bf: lea ebx, [rdi + rdx]
    rbx = t275;

    // 0x1414500c2: mov edi, ebx
    rdi = t275;

    // 0x1414500c9: and edi, edx
    rdi = t276;

    // 0x1414500d1: sub ebx, r9d
    rbx = t277;

    // 0x1414500d4: sub ebx, esi
    rbx = t278;

    // 0x1414500d6: and edx, ebx
    rdx = t279;

    // 0x1414500de: shl ebx, 0xc
    rbx = t280;

    // 0x1414500e1: or ebx, ecx
    rbx = t281;

    // 0x1414500f7: mov rdx, qword ptr [rbp - 0x140]
    rdx = v10590;

    // 0x141450107: mov r13, rdx
    r13 = v15223;

    // 0x141450125: seta cl
    rcx = t282;

    // 0x14145013a: sete r9b
    r9 = t283;

    // 0x141450149: mov r8, qword ptr [rbp - 0x138]
    r8 = v11689;

    // 0x141450150: add r8b, r15b
    r8 = t284;

    // 0x141450153: add r8b, byte ptr [rbp - 0x61]
    r8 = t284;

    // 0x141450157: add r8b, al
    r8 = t284;

    // 0x141450161: mov rcx, qword ptr [rbp - 0x158]
    rcx = v9600;

    // 0x141450168: add cl, r8b
    rcx = t232;

    // 0x141450172: mov rcx, qword ptr [rbp - 0x270]
    rcx = v8081;

    // 0x141450179: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13615;

    // 0x1414501bd: sete r9b
    r9 = t283;

    // 0x1414501c1: mov rcx, qword ptr [rbp - 0x260]
    rcx = v13721;

    // 0x1414501e9: mov r11, qword ptr [rbp - 0x150]
    r11 = v8128;

    // 0x141450212: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v11075;

    // 0x141450219: mov r11, qword ptr [rbp - 0x2d8]
    r11 = v11185;

    // 0x141450220: mov r14d, dword ptr [rbp - 0xa4]
    r14 = t249;

    // 0x14145023b: mov r11, qword ptr [rbp - 0x300]
    r11 = v10778;

    // 0x141450246: mov rdi, r13
    rdi = v15239;

    // 0x141450268: mov r14, qword ptr [rbp - 0x38]
    r14 = v13807;

    // 0x141450285: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13988;

    // 0x141450289: mov rax, qword ptr [rbp - 0xf8]
    rax = v14395;

    // 0x141450309: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14147;

    // 0x141450316: mov eax, dword ptr [rbp - 0xe8]
    rax = t267;

    // 0x141450323: seta al
    rax = t285;

    // 0x141450326: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14221;

    // 0x14145032a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14688;

    // 0x141450348: seta al
    rax = t285;

    // 0x141450359: mov r11, qword ptr [rbp - 0x348]
    r11 = v8414;

    // 0x14145039d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v15863;

    // 0x1414503b6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14257;

    // 0x1414503c3: mov eax, dword ptr [rbp - 0x90]
    rax = t263;

    // 0x1414503d0: seta al
    rax = t286;

    // 0x1414503d3: mov ecx, dword ptr [rbp - 0xc0]
    rcx = t287;

    // 0x1414503d9: add r12d, ecx
    r12 = t288;

    // 0x1414503e3: sete sil
    rsi = t289;

    // 0x1414503e7: and cl, sil
    rcx = t290;

    // 0x1414503ea: or cl, al
    rcx = t291;

    // 0x1414503f2: mov eax, dword ptr [rbp - 0xe8]
    rax = t267;

    // 0x14145040d: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v12233;

    // 0x141450414: mov r11, qword ptr [rbp - 0x2c0]
    r11 = v12302;

    // 0x141450461: mov rax, qword ptr [rbp - 0x38]
    rax = v15631;

    // 0x14145046b: mov r9, qword ptr [rbp - 0x80]
    r9 = v15678;

    // 0x14145047b: mov r13, qword ptr [rbp - 0x58]
    r13 = v16124;

    // 0x1414504aa: mov ecx, dword ptr [rbp - 0x90]
    rcx = t263;

    // 0x1414504d7: mov rdi, qword ptr [rbp - 0x158]
    rdi = v15349;

    // 0x1414504de: sub dil, dl
    rdi = t232;

    // 0x1414504e1: add dil, r15b
    rdi = t232;

    // 0x1414504e4: sub dil, r14b
    rdi = t232;

    // 0x1414504e7: add dil, r8b
    rdi = t232;

    // 0x1414504ea: sub dil, al
    rdi = t232;

    // 0x1414504ed: mov r15, rax
    r15 = v16311;

    // 0x1414504f6: sub dil, dl
    rdi = t232;

    // 0x1414504f9: add dil, r9b
    rdi = t232;

    // 0x1414504fc: mov r14, qword ptr [rbp - 0x18]
    r14 = v15863;

    // 0x141450500: sub dil, r14b
    rdi = t232;

    // 0x141450503: sub dil, bl
    rdi = t232;

    // 0x141450506: mov r8, qword ptr [rbp - 0x30]
    r8 = v15921;

    // 0x14145050a: add dil, r8b
    rdi = t232;

    // 0x14145050d: sub dil, r13b
    rdi = t232;

    // 0x141450510: sub dil, r12b
    rdi = t232;

    // 0x141450513: add dil, byte ptr [rbp - 0xc0]
    rdi = t292;

    // 0x141450526: sub dil, cl
    rdi = t292;

    // 0x14145052d: sub dil, r10b
    rdi = t292;

    // 0x141450530: sub dil, r11b
    rdi = t292;

    // 0x141450533: mov rsi, rdi
    rsi = v16618;

    // 0x141450540: sete al
    rax = t293;

    // 0x141450543: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v14856;

    // 0x14145054a: and dil, al
    rdi = t294;

    // 0x14145054d: mov r11d, dword ptr [rbp - 0x124]
    r11 = t276;

    // 0x14145055c: setb al
    rax = t295;

    // 0x14145055f: or al, dil
    rax = t296;

    // 0x141450562: mov rdi, qword ptr [rbp - 0x138]
    rdi = v15328;

    // 0x141450569: sub dil, byte ptr [rbp - 0x48]
    rdi = t284;

    // 0x14145056d: add dil, byte ptr [rbp - 0x88]
    rdi = t284;

    // 0x141450574: sub dil, byte ptr [rbp - 0x28]
    rdi = t284;

    // 0x141450578: add dil, byte ptr [rbp - 0x70]
    rdi = t284;

    // 0x14145057c: sub dil, r15b
    rdi = t284;

    // 0x14145057f: sub dil, dl
    rdi = t284;

    // 0x141450582: add dil, r9b
    rdi = t284;

    // 0x141450585: sub dil, r14b
    rdi = t284;

    // 0x141450588: sub dil, bl
    rdi = t284;

    // 0x14145058b: add dil, r8b
    rdi = t284;

    // 0x14145058e: sub dil, r13b
    rdi = t284;

    // 0x141450591: sub dil, r12b
    rdi = t284;

    // 0x141450594: sub dil, cl
    rdi = t284;

    // 0x141450597: sub dil, r10b
    rdi = t284;

    // 0x14145059a: mov ecx, dword ptr [rbp - 0x130]
    rcx = t268;

    // 0x1414505a0: shr ecx, 0xb
    rcx = t297;

    // 0x1414505a3: add dil, dil
    rdi = t298;

    // 0x1414505a6: or cl, dil
    rcx = t299;

    // 0x1414505a9: and cl, byte ptr [rbp - 0x248]
    rcx = t300;

    // 0x1414505af: mov ebx, ecx
    rbx = t301;

    // 0x1414505b1: mov edx, dword ptr [rbp - 0x1c8]
    rdx = t302;

    // 0x1414505b7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15082;

    // 0x1414505bb: or ecx, edx
    rcx = t303;

    // 0x1414505bd: neg ecx
    rcx = t304;

    // 0x1414505c5: sete cl
    rcx = t305;

    // 0x1414505c8: and dl, cl
    rdx = t306;

    // 0x1414505ca: mov r9d, edx
    r9 = t307;

    // 0x1414505df: mov rdx, qword ptr [rbp - 0x2e8]
    rdx = v12364;

    // 0x1414505ea: seta cl
    rcx = t308;

    // 0x1414505ed: or cl, r9b
    rcx = t309;

    // 0x1414505f0: sub sil, bl
    rsi = t292;

    // 0x1414505f3: mov ebx, dword ptr [rbp - 0xf0]
    rbx = t269;

    // 0x1414505f9: shr ebx, 0xb
    rbx = t310;

    // 0x1414505fc: lea edx, [rsi + rsi]
    rdx = t311;

    // 0x1414505ff: or bl, dl
    rbx = t312;

    // 0x141450601: and bl, 0xe7
    rbx = t313;

    // 0x141450604: add bl, cl
    rbx = t314;

    // 0x141450606: add sil, al
    rsi = t315;

    // 0x141450609: sub sil, bl
    rsi = t316;

    // 0x141450611: mov r8d, dword ptr [rbp - 0x11c]
    r8 = t281;

    // 0x141450618: and r8d, eax
    r8 = t317;

    // 0x14145061b: add sil, 0xf3
    rsi = t318;

    // 0x14145061f: movzx eax, sil
    rax = t319;

    // 0x141450623: shl eax, 0x18
    rax = t320;

    // 0x141450626: or r8d, eax
    r8 = t321;

    // 0x141450633: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v6911;

    // 0x14145063d: mov r9, qword ptr [rbp - 0x2d0]
    r9 = v12763;

    // 0x141450644: mov rax, r9
    rax = v16990;

    // 0x141450657: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7062;

    // 0x14145065e: imul rcx, rdx
    rcx = v17004;

    // 0x141450662: mov rsi, qword ptr [rbp - 0x148]
    rsi = v7085;

    // 0x141450680: mov rcx, r9
    rcx = v16990;

    // 0x141450693: imul rax, rdx
    rax = v17068;

    // 0x14145069a: mov r9, r10
    r9 = v17080;

    // 0x1414506a7: mov rsi, rdi
    rsi = v16869;

    // 0x1414506aa: xor rsi, rdx
    rsi = v17090;

    // 0x1414506b1: mov rcx, rsi
    rcx = v17101;

    // 0x1414506b8: mov r10, rsi
    r10 = v17101;

    // 0x1414506da: mov rdx, rdi
    rdx = v16869;

    // 0x1414506dd: xor rdx, rax
    rdx = v17160;

    // 0x1414506e4: mov rcx, rdx
    rcx = v17171;

    // 0x1414506eb: mov rsi, rdx
    rsi = v17171;

    // 0x141450716: mov rsi, rdi
    rsi = v16869;

    // 0x141450719: xor rsi, rdx
    rsi = v17228;

    // 0x141450720: mov rcx, rsi
    rcx = v17239;

    // 0x141450727: mov rax, rsi
    rax = v17239;

    // 0x141450745: mov rsi, rdi
    rsi = v16869;

    // 0x141450748: mov rbx, rdi
    rbx = v16869;

    // 0x14145074f: xor rsi, rdx
    rsi = v17286;

    // 0x141450756: mov rcx, rsi
    rcx = v17310;

    // 0x14145075d: mov rdi, rsi
    rdi = v17310;

    // 0x1414507bf: mov rcx, qword ptr [rbp - 0x328]
    rcx = v12424;

    // 0x1414507d8: mov rcx, qword ptr [rbp - 0x320]
    rcx = v12484;

    // 0x1414507f1: mov rcx, qword ptr [rbp - 0x318]
    rcx = v12544;

    // 0x14145080a: mov rax, qword ptr [rbp - 0x310]
    rax = v12604;

    // 0x141450823: mov rax, qword ptr [rbp - 0x308]
    rax = v12675;

    // 0x14145083c: mov rax, qword ptr [rbp - 0x2f8]
    rax = v12733;

    // 0x14145085c: xor rbx, rdx
    rbx = v17541;

    // 0x141450863: mov rcx, rbx
    rcx = v17550;

    // 0x14145086a: mov r14, rbx
    r14 = v17550;

    // 0x14145087e: mov rax, qword ptr [rbp - 0x2f0]
    rax = v12812;

    // 0x1414508b0: mov rax, qword ptr [rbp - 0x168]
    rax = v10123;

    // 0x1414508b7: mov r10, rax
    r10 = v17629;

    // 0x1414508ba: xor r10, r8
    r10 = v17627;

    // 0x1414508c1: mov rcx, r10
    rcx = v17640;

    // 0x1414508c8: mov rdx, r10
    rdx = v17640;

    // 0x1414508ea: mov r10, rax
    r10 = v17629;

    // 0x1414508ed: xor r10, r8
    r10 = v17691;

    // 0x1414508f4: mov rcx, r10
    rcx = v17702;

    // 0x1414508fb: mov r9, r10
    r9 = v17702;

    // 0x141450919: mov r10, rax
    r10 = v17629;

    // 0x14145091c: mov rdi, rax
    rdi = v17629;

    // 0x14145091f: xor r10, r8
    r10 = v17749;

    // 0x141450926: mov rcx, r10
    rcx = v17762;

    // 0x14145092d: mov r11, r10
    r11 = v17762;

    // 0x14145095e: mov rax, qword ptr [rbp - 0x268]
    rax = v6995;

    // 0x141450980: sub r8, rsi
    r8 = v17849;

    // 0x14145099e: mov r11, rdi
    r11 = v17753;

    // 0x1414509a1: xor r11, r10
    r11 = v17891;

    // 0x1414509a8: mov rcx, r11
    rcx = v17902;

    // 0x1414509af: mov rbx, r11
    rbx = v17902;

    // 0x1414509c0: mov r10, rax
    r10 = v17829;

    // 0x1414509eb: mov r11, rdi
    r11 = v17753;

    // 0x1414509ee: xor r11, r10
    r11 = v17979;

    // 0x1414509f5: mov rcx, r11
    rcx = v17990;

    // 0x1414509fc: mov rax, r11
    rax = v17990;

    // 0x141450a1a: add r8, rsi
    r8 = v17676;

    // 0x141450a1d: mov rdx, rax
    rdx = v18037;

    // 0x141450a20: sub rdx, r8
    rdx = v18063;

    // 0x141450a2d: mov r13, qword ptr [rbp - 0x288]
    r13 = v7191;

    // 0x141450a34: mov rbx, r13
    rbx = v18075;

    // 0x141450a37: xor rbx, r11
    rbx = t322;

    // 0x141450a3a: imul rbx, r11
    rbx = t323;

    // 0x141450a3e: mov rcx, rbx
    rcx = v18086;

    // 0x141450a41: shr rcx, 0x3c
    rcx = t324;

    // 0x141450a45: mov r9, rbx
    r9 = v18086;

    // 0x141450a48: shr r9, 0x20
    r9 = t325;

    // 0x141450a4c: shr r9, cl
    r9 = t326;

    // 0x141450a5c: xor r9, rbx
    r9 = t327;

    // 0x141450a5f: imul r9, r11
    r9 = t328;

    // 0x141450a6d: mov r11, r13
    r11 = v18075;

    // 0x141450a70: xor r11, rdx
    r11 = t329;

    // 0x141450a73: imul r11, rdx
    r11 = t330;

    // 0x141450a77: mov rcx, r11
    rcx = v18147;

    // 0x141450a7a: shr rcx, 0x3c
    rcx = t331;

    // 0x141450a7e: mov rbx, r11
    rbx = v18147;

    // 0x141450a81: shr rbx, 0x20
    rbx = t332;

    // 0x141450a85: shr rbx, cl
    rbx = t333;

    // 0x141450a88: xor rbx, r11
    rbx = t334;

    // 0x141450a8b: imul rbx, rdx
    rbx = t335;

    // 0x141450a8f: xor rbx, r9
    rbx = t336;

    // 0x141450a9c: xor rdx, rbx
    rdx = t337;

    // 0x141450aa9: mov rbx, r13
    rbx = v18075;

    // 0x141450aac: xor rbx, r11
    rbx = t338;

    // 0x141450aaf: imul rbx, r11
    rbx = t339;

    // 0x141450ab3: mov rcx, rbx
    rcx = v18214;

    // 0x141450ab6: shr rcx, 0x3c
    rcx = t340;

    // 0x141450aba: mov r14, rbx
    r14 = v18214;

    // 0x141450abd: shr r14, 0x20
    r14 = t341;

    // 0x141450ac1: shr r14, cl
    r14 = t342;

    // 0x141450ac4: xor r14, rbx
    r14 = t343;

    // 0x141450ac7: imul r14, r11
    r14 = t344;

    // 0x141450acb: xor r14, r9
    r14 = t345;

    // 0x141450ad8: xor rcx, r14
    rcx = t346;

    // 0x141450ae2: mov rax, qword ptr [rbp - 0x298]
    rax = v6963;

    // 0x141450af9: sub r14, r11
    r14 = v18287;

    // 0x141450b0a: or rcx, rdx
    rcx = t347;

    // 0x141450b0d: sete dl
    rdx = t348;

    // 0x141450b10: and dl, al
    rdx = t349;

    // 0x141450b1c: mov rax, r13
    rax = v18075;

    // 0x141450b1f: mov rsi, r13
    rsi = v18075;

    // 0x141450b22: xor rax, rbx
    rax = t350;

    // 0x141450b25: imul rax, rbx
    rax = t351;

    // 0x141450b29: mov rcx, rax
    rcx = v18343;

    // 0x141450b2c: shr rcx, 0x3c
    rcx = t352;

    // 0x141450b30: mov r13, rax
    r13 = v18343;

    // 0x141450b33: shr r13, 0x20
    r13 = t353;

    // 0x141450b37: shr r13, cl
    r13 = t354;

    // 0x141450b3a: xor r13, rax
    r13 = t355;

    // 0x141450b3d: imul r13, rbx
    r13 = t356;

    // 0x141450b41: xor r13, r9
    r13 = t357;

    // 0x141450b53: sete cl
    rcx = t358;

    // 0x141450b56: mov r13, rcx
    r13 = v18407;

    // 0x141450b63: xor rsi, rdi
    rsi = t359;

    // 0x141450b66: imul rsi, rdi
    rsi = t360;

    // 0x141450b6a: mov rcx, rsi
    rcx = v18420;

    // 0x141450b6d: shr rcx, 0x3c
    rcx = t361;

    // 0x141450b71: mov rbx, rsi
    rbx = v18420;

    // 0x141450b74: shr rbx, 0x20
    rbx = t362;

    // 0x141450b78: shr rbx, cl
    rbx = t363;

    // 0x141450b81: xor rbx, rsi
    rbx = t364;

    // 0x141450b84: imul rbx, rdi
    rbx = t365;

    // 0x141450b88: xor rbx, r9
    rbx = t366;

    // 0x141450b92: sub rbx, r8
    rbx = v18469;

    // 0x141450b95: sub rbx, r10
    rbx = v18487;

    // 0x141450b98: sub rbx, r14
    rbx = v18495;

    // 0x141450ba5: add rcx, rbx
    rcx = t367;

    // 0x141450ba8: add r11, qword ptr [rbp - 0x2b0]
    r11 = v6872;

    // 0x141450baf: add r11, r14
    r11 = v18521;

    // 0x141450bca: add rax, rcx
    rax = v18539;

    // 0x141450bde: mov rdx, qword ptr [rbp - 0x358]
    rdx = v6885;

    // 0x141450be5: sub rax, rdx
    rax = t368;

    // 0x141450be8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v17831;

    // 0x141450c00: sub rcx, rdx
    rcx = t369;

    // 0x141450c03: sub rcx, rax
    rcx = v18608;

    // 0x141450c10: add rsi, rcx
    rsi = t370;

    // 0x141450c1b: add rsi, rax
    rsi = v18595;

    // 0x141450c1e: add rdx, rsi
    rdx = v18583;

    // 0x141450c21: or r13, qword ptr [rbp - 0x90]
    r13 = v18297;

    // 0x141450c33: add rsi, rdx
    rsi = v18657;

    // 0x141450c3a: mov rax, qword ptr [rbp - 0x190]
    rax = v6898;

    // 0x141450c41: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17492;

    // 0x141450c45: sub rax, rsi
    rax = v18714;

    // 0x141450c48: mov rdx, r13
    rdx = v18665;

    // 0x141450c4b: or rdx, rdi
    rdx = v18593;

    // 0x141450c4e: or rdx, r15
    rdx = v18019;

    // 0x141450c59: add rax, rsi
    rax = v18716;

    // 0x141450c63: mov rax, qword ptr [rbp - 0x188]
    rax = v7008;

    // 0x141450c6a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v17509;

    // 0x141450c6e: sub rax, rcx
    rax = v18776;

    // 0x141450c75: add rax, rcx
    rax = v18778;

    // 0x141450c7f: mov rax, qword ptr [rbp - 0x180]
    rax = v7072;

    // 0x141450c86: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17475;

    // 0x141450c8a: sub rax, rcx
    rax = v18811;

    // 0x141450c91: add rax, rcx
    rax = v18813;

    // 0x141450cb4: add rax, qword ptr [rbp - 0x338]
    rax = v12026;

    // 0x141450cbf: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9865;

    // 0x141450ccf: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11122;

    // 0x141450cd6: mov esi, edx
    rsi = t201;

    // 0x141450cd8: and esi, eax
    rsi = t371;

    // 0x141450ce0: mov esi, dword ptr [rbp - 0x254]
    rsi = t201;

    // 0x141450ce6: and esi, eax
    rsi = t372;

    // 0x141450ced: mov r8, qword ptr [rbp - 0x350]
    r8 = v11156;

    // 0x141450cf4: mov eax, r8d
    rax = t201;

    // 0x141450cf7: and eax, ebx
    rax = t373;

    // 0x141450cf9: add eax, eax
    rax = t374;

    // 0x141450cfb: neg eax
    rax = t375;

    // 0x141450cfd: lea r10d, [r8 + rax]
    r10 = t376;

    // 0x141450d01: add r10d, 0xda326
    r10 = t377;

    // 0x141450d08: mov eax, r8d
    rax = t201;

    // 0x141450d0b: mov r9d, r8d
    r9 = t201;

    // 0x141450d14: and r9d, r8d
    r9 = t378;

    // 0x141450d17: add eax, ebx
    rax = t379;

    // 0x141450d19: and eax, r8d
    rax = t380;

    // 0x141450d1c: and r10d, r8d
    r10 = t381;

    // 0x141450d26: mov r14, r8
    r14 = v19009;

    // 0x141450d29: mov r8d, edx
    r8 = t201;

    // 0x141450d2c: shr r8d, 0x16
    r8 = t382;

    // 0x141450d30: mov r15, r8
    r15 = v19021;

    // 0x141450d3f: mov r11d, esi
    r11 = t372;

    // 0x141450d42: seta r8b
    r8 = t383;

    // 0x141450d51: mov ecx, edx
    rcx = t201;

    // 0x141450d53: shr ecx, 0x15
    rcx = t384;

    // 0x141450d5e: lea ecx, [r8 + r15]
    rcx = t385;

    // 0x141450d66: lea r12d, [rcx + r14]
    r12 = t385;

    // 0x141450d6a: mov rdx, r14
    rdx = v19016;

    // 0x141450d71: mov ecx, r12d
    rcx = t385;

    // 0x141450d74: sub ecx, esi
    rcx = t385;

    // 0x141450d7a: setb dil
    rdi = t386;

    // 0x141450d92: mov r11, qword ptr [rbp - 0x20]
    r11 = v17028;

    // 0x141450d9d: sub ecx, r14d
    rcx = t385;

    // 0x141450da0: lea r11d, [rcx + rcx]
    r11 = t387;

    // 0x141450da4: and r11d, 0x558
    r11 = t388;

    // 0x141450db0: seta bl
    rbx = t389;

    // 0x141450db3: lea r9d, [rcx + rdi]
    r9 = t390;

    // 0x141450dc0: add eax, r9d
    rax = t391;

    // 0x141450dc3: mov r15d, eax
    r15 = t391;

    // 0x141450dc6: sub eax, ebx
    rax = t392;

    // 0x141450dc8: sub eax, r11d
    rax = t393;

    // 0x141450dcb: mov r9d, eax
    r9 = t393;

    // 0x141450dce: shl rax, 0x16
    rax = t394;

    // 0x141450dd2: or r10, rax
    r10 = t395;

    // 0x141450dda: and r15d, eax
    r15 = t396;

    // 0x141450ddd: and r9d, eax
    r9 = t397;

    // 0x141450de9: seta al
    rax = t398;

    // 0x141450df6: mov r13, qword ptr [rbp - 0x60]
    r13 = v17130;

    // 0x141450e08: sete dl
    rdx = t399;

    // 0x141450e0b: and edx, r8d
    rdx = t400;

    // 0x141450e0e: or edx, eax
    rdx = t401;

    // 0x141450e2b: sete al
    rax = t402;

    // 0x141450e2e: and eax, edi
    rax = t403;

    // 0x141450e3a: setb dil
    rdi = t404;

    // 0x141450e3e: or edi, eax
    rdi = t405;

    // 0x141450e42: or r11d, ebx
    r11 = t406;

    // 0x141450e45: sete al
    rax = t407;

    // 0x141450e48: and eax, ebx
    rax = t408;

    // 0x141450e50: seta sil
    rsi = t409;

    // 0x141450e54: or esi, eax
    rsi = t410;

    // 0x141450e56: add esi, ecx
    rsi = t410;

    // 0x141450e58: add edi, edx
    rdi = t411;

    // 0x141450e5a: sub edi, esi
    rdi = t412;

    // 0x141450e5c: shl rdi, 0x2c
    rdi = t413;

    // 0x141450e6a: and r10, rax
    r10 = t414;

    // 0x141450e6d: or r10, rdi
    r10 = t415;

    // 0x141450e7a: imul rax, r10
    rax = t416;

    // 0x141450e7e: mov rcx, qword ptr [rbp - 0x368]
    rcx = v7111;

    // 0x141450e85: sub rax, rcx
    rax = t417;

    // 0x141450e88: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v17831;

    // 0x141450e93: sub r10, rcx
    r10 = t418;

    // 0x141450e96: sub r10, rax
    r10 = v19592;

    // 0x141450e99: mov r9, qword ptr [rbp - 0x38]
    r9 = v18019;

    // 0x141450ea1: add r10, rax
    r10 = v19588;

    // 0x141450ea4: add rcx, r10
    rcx = v19576;

    // 0x141450eaa: mov r8, qword ptr [rbp - 0x70]
    r8 = v18665;

    // 0x141450eb2: add r10, rcx
    r10 = v19622;

    // 0x141450edd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7124;

    // 0x141450ee4: mov rax, rdx
    rax = v19673;

    // 0x141450eeb: add rcx, rax
    rcx = v19663;

    // 0x141450eee: mov rax, r9
    rax = v19608;

    // 0x141450ef1: or rax, rsi
    rax = v19586;

    // 0x141450f0d: add rcx, rax
    rcx = v19698;

    // 0x141450f10: sub rdi, rax
    rdi = v19715;

    // 0x141450f17: add rdi, rcx
    rdi = v19719;

    // 0x141450f1a: mov rax, qword ptr [rbp - 0x198]
    rax = v7139;

    // 0x141450f21: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17441;

    // 0x141450f25: sub rax, rcx
    rax = v19747;

    // 0x141450f2d: add rax, rcx
    rax = v19749;

    // 0x141450f37: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7933;

    // 0x141450f58: mov rdx, qword ptr [rbp - 0x360]
    rdx = v7990;

    // 0x141450f8c: mov rdx, qword ptr [rbp - 0x170]
    rdx = v8150;

    // 0x141450fe3: mov r14, rsi
    r14 = v20013;

    // 0x141451004: mov rax, qword ptr [rbp - 0x98]
    rax = v19871;

    // 0x14145109d: mov r8, qword ptr [rbp - 0x2a0]
    r8 = v6357;

    // 0x1414510a4: mov rbx, qword ptr [rbp - 0x88]
    rbx = v18562;

    // 0x1414510ae: mov rbx, qword ptr [rbp - 0x28]
    rbx = v18695;

    // 0x1414510b6: mov rbx, qword ptr [rbp - 0x190]
    rbx = v18757;

    // 0x1414510c1: mov rbx, qword ptr [rbp - 0x188]
    rbx = v18792;

    // 0x1414510cc: mov rbx, qword ptr [rbp - 0x180]
    rbx = v18827;

    // 0x1414510da: mov rbx, qword ptr [rbp - 0x80]
    rbx = v18863;

    // 0x1414510f3: mov rdi, qword ptr [rbp - 0x198]
    rdi = v19763;

    // 0x141451127: mov rdx, qword ptr [rbp - 0x98]
    rdx = v20131;

    // 0x141451131: or rdx, r11
    rdx = v20517;

    // 0x141451142: mov rcx, qword ptr [rbp - 0x378]
    rcx = v7152;

    // 0x141451149: sub rax, rcx
    rax = v20533;

    // 0x141451154: sub rdx, rcx
    rdx = v20524;

    // 0x141451157: sub rdx, rax
    rdx = v20551;

    // 0x14145115f: add rdx, rax
    rdx = v20547;

    // 0x141451162: add rcx, rdx
    rcx = v20571;

    // 0x14145116d: add rdx, rcx
    rdx = v20579;

    // 0x141451177: mov rax, qword ptr [rbp - 0x208]
    rax = v7165;

    // 0x14145117e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16869;

    // 0x141451182: sub rax, rcx
    rax = v20618;

    // 0x141451185: mov rdx, qword ptr [rbp - 0x48]
    rdx = v18735;

    // 0x14145118d: add rax, rcx
    rax = v20620;

    // 0x141451197: mov rax, qword ptr [rbp - 0x210]
    rax = v7178;

    // 0x14145119e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v17458;

    // 0x1414511a2: sub rax, rcx
    rax = v20655;

    // 0x1414511a9: add rax, rcx
    rax = v20657;

    // 0x1414511b3: mov r11, qword ptr [rbp - 0x178]
    r11 = v8707;

    // 0x1414511ba: mov rax, qword ptr [rbp - 0x108]
    rax = v7206;

    // 0x1414511c4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7933;

    // 0x1414511cd: mov rdx, qword ptr [rbp - 0x280]
    rdx = v10145;

    // 0x1414511f5: mov r10, rdx
    r10 = v20774;

    // 0x1414511f8: mov r13, qword ptr [rbp - 0x168]
    r13 = v10123;

    // 0x141451203: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9865;

    // 0x14145120a: mov rsi, qword ptr [rbp - 0x170]
    rsi = v8150;

    // 0x14145125d: mov r15, qword ptr [rbp - 0x278]
    r15 = v8923;

    // 0x141451289: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11122;

    // 0x141451290: lea eax, [rdi + rdx]
    rax = t201;

    // 0x141451293: sub eax, ecx
    rax = t201;

    // 0x1414512a4: mov ecx, eax
    rcx = t201;

    // 0x1414512a6: sub ecx, edi
    rcx = t201;

    // 0x1414512a8: mov ebx, ecx
    rbx = t201;

    // 0x1414512aa: and ecx, 0xfc42a
    rcx = t419;

    // 0x1414512b0: add ecx, ecx
    rcx = t420;

    // 0x1414512b4: lea edx, [rax + rdi]
    rdx = t201;

    // 0x1414512b7: add edx, 0x2fc42a
    rdx = t421;

    // 0x1414512bd: mov esi, edx
    rsi = t421;

    // 0x1414512bf: sub edx, ecx
    rdx = t422;

    // 0x1414512c1: mov r15, rdx
    r15 = v21138;

    // 0x1414512ce: mov r9, r13
    r9 = v20783;

    // 0x1414512d6: mov r10, qword ptr [rbp - 0x290]
    r10 = v10099;

    // 0x1414512e0: mov r13, qword ptr [rbp - 0x48]
    r13 = v20723;

    // 0x1414512ee: mov r13, qword ptr [rbp - 0x10]
    r13 = v20761;

    // 0x1414512fc: mov r13, qword ptr [rbp - 0x40]
    r13 = v20844;

    // 0x14145130a: mov r13, qword ptr [rbp - 0xb0]
    r13 = v20923;

    // 0x141451325: and eax, edi
    rax = t423;

    // 0x14145133d: and ebx, edi
    rbx = t424;

    // 0x141451345: and esi, edi
    rsi = t425;

    // 0x141451352: and r15d, eax
    r15 = t426;

    // 0x14145135f: mov rax, r11
    rax = v20690;

    // 0x14145136a: mov rdi, r9
    rdi = v21432;

    // 0x14145136d: mov r9, qword ptr [rbp - 0x108]
    r9 = v7206;

    // 0x141451383: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10143;

    // 0x141451393: mov rsi, qword ptr [rbp - 0x50]
    rsi = v19893;

    // 0x1414513bf: mov rsi, qword ptr [rbp - 0x48]
    rsi = v21181;

    // 0x1414513cc: mov r11, qword ptr [rbp - 0x10]
    r11 = v21213;

    // 0x1414513ed: mov r8, r9
    r8 = v21467;

    // 0x141451400: mov rcx, rax
    rcx = v21423;

    // 0x141451409: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v9322;

    // 0x141451418: mov r14, qword ptr [rbp - 0x40]
    r14 = v21245;

    // 0x141451433: mov rsi, rcx
    rsi = v21763;

    // 0x14145143a: mov rcx, r8
    rcx = v21670;

    // 0x141451463: mov r15, rcx
    r15 = v21833;

    // 0x141451468: mov r11, qword ptr [rbp - 0xb0]
    r11 = v21277;

    // 0x14145148c: mov rax, qword ptr [rbp - 0xe0]
    rax = v21477;

    // 0x1414514af: mov rdx, r15
    rdx = v21840;

    // 0x1414514c5: mov rsi, qword ptr [rbp - 0x58]
    rsi = v21307;

    // 0x141451515: mov r13, qword ptr [rbp - 0x28]
    r13 = v21763;

    // 0x14145151f: mov rsi, rdx
    rsi = v21979;

    // 0x14145154c: mov rax, qword ptr [rbp - 0x370]
    rax = v9049;

    // 0x141451556: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v9322;

    // 0x141451566: mov r12, qword ptr [rbp - 0xf8]
    r12 = v19021;

    // 0x14145156d: add r12d, dword ptr [rbp - 0x128]
    r12 = t382;

    // 0x141451574: mov rcx, qword ptr [rbp - 0x50]
    rcx = v21526;

    // 0x141451578: add r12d, ecx
    r12 = t382;

    // 0x14145157d: add r12d, edi
    r12 = t382;

    // 0x14145159f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v21307;

    // 0x1414515ab: mov r15d, dword ptr [rbp - 0x20]
    r15 = 0x0;

    // 0x1414515c1: mov r14d, dword ptr [rbp - 0xb0]
    r14 = 0x0;

    // 0x1414515d4: sub r12d, r11d
    r12 = t382;

    // 0x1414515d7: add r12d, dword ptr [rbp - 0x80]
    r12 = t382;

    // 0x1414515db: sub r12d, r8d
    r12 = t382;

    // 0x1414515de: sub r12d, r10d
    r12 = t382;

    // 0x1414515ea: add r12d, r9d
    r12 = t382;

    // 0x1414515ed: sub r12d, r13d
    r12 = t382;

    // 0x1414515f0: sub r12d, esi
    r12 = t382;

    // 0x1414515f3: add r12d, r15d
    r12 = t382;

    // 0x1414515f9: sub r12d, esi
    r12 = t382;

    // 0x1414515fc: sub r12d, edx
    r12 = t382;

    // 0x141451603: add r12d, r8d
    r12 = t382;

    // 0x141451606: sub r12d, ebx
    r12 = t382;

    // 0x141451609: sub r12d, r14d
    r12 = t382;

    // 0x14145160c: mov ebx, dword ptr [rbp - 0x180]
    rbx = t423;

    // 0x141451618: adc r12d, 0
    r12 = t382;

    // 0x14145161c: mov r10, r12
    r10 = v22538;

    // 0x14145161f: mov r12, qword ptr [rbp - 0x2a0]
    r12 = v6357;

    // 0x141451626: mov rcx, qword ptr [rbp - 0x98]
    rcx = v20599;

    // 0x141451661: sub r10d, ecx
    r10 = t382;

    // 0x141451668: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v21352;

    // 0x14145167b: mov edx, dword ptr [rbp - 0x188]
    rdx = t424;

    // 0x141451681: mov ecx, edx
    rcx = t424;

    // 0x141451683: shr ecx, 0x15
    rcx = t427;

    // 0x141451688: sbb r10d, r11d
    r10 = t382;

    // 0x14145168b: sub r10d, eax
    r10 = t382;

    // 0x14145168e: lea eax, [rcx + r10*2]
    rax = t428;

    // 0x141451692: and eax, 0x79f
    rax = t429;

    // 0x141451697: mov esi, dword ptr [rbp - 0x190]
    rsi = t425;

    // 0x14145169f: adc r10d, 0
    r10 = t430;

    // 0x1414516a3: mov rcx, qword ptr [rbp - 0x208]
    rcx = v20636;

    // 0x1414516b2: mov r9, qword ptr [rbp - 0x198]
    r9 = v21403;

    // 0x1414516bc: sbb r10d, eax
    r10 = t431;

    // 0x1414516bf: mov rax, qword ptr [rbp - 0x210]
    rax = v20671;

    // 0x1414516ce: add r10d, 0x3cf
    r10 = t432;

    // 0x1414516d5: shl r10, 0x16
    r10 = t433;

    // 0x1414516d9: or r9, r10
    r9 = t434;

    // 0x1414516e6: and r9, rax
    r9 = t435;

    // 0x1414516f3: mov r8, qword ptr [rbp - 0x288]
    r8 = v7191;

    // 0x1414516fa: and rax, r8
    rax = t436;

    // 0x1414516fd: or r9, rax
    r9 = t437;

    // 0x14145170a: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v6911;

    // 0x141451729: or rdx, qword ptr [rbp - 0x380]
    rdx = v7038;

    // 0x14145173a: imul rsi, r9
    rsi = t438;

    // 0x141451748: imul rdi, r9
    rdi = t439;

    // 0x14145174c: add rdi, r8
    rdi = t440;

    // 0x14145174f: mov r11, qword ptr [rbp - 0x70]
    r11 = v18665;

    // 0x141451753: or rdx, r11
    rdx = v22879;

    // 0x141451756: mov r10, qword ptr [rbp - 0x38]
    r10 = v18019;

    // 0x14145175a: or rdx, r10
    rdx = v22908;

    // 0x14145175d: imul rdi, rdx
    rdi = v22898;

    // 0x141451761: add rdi, rsi
    rdi = t441;

    // 0x14145176c: mov r8, qword ptr [rbp - 0x2b0]
    r8 = v6872;

    // 0x141451773: mov rdx, r8
    rdx = v22947;

    // 0x141451776: mov r9, qword ptr [rbp - 0x160]
    r9 = v17526;

    // 0x14145177d: sub rdx, r9
    rdx = v22949;

    // 0x141451794: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v17831;

    // 0x14145179f: sub rdx, rsi
    rdx = v22971;

    // 0x1414517af: sub rcx, r9
    rcx = v22852;

    // 0x1414517b6: sub rcx, rsi
    rcx = v23003;

    // 0x1414517bd: add rdx, rdi
    rdx = v23021;

    // 0x1414517c0: sub rcx, rdi
    rcx = v23013;

    // 0x1414517d4: add rsi, rdx
    rsi = v23025;

    // 0x1414517df: mov r9, qword ptr [rbp - 0x388]
    r9 = v7098;

    // 0x1414517e9: mov rdx, r8
    rdx = v23076;

    // 0x141451811: sub rdx, rsi
    rdx = v23096;

    // 0x141451821: add rdi, qword ptr [rbp - 0x140]
    rdi = t442;

    // 0x141451830: add rsi, rax
    rsi = v22861;

    // 0x141451840: add rax, rdi
    rax = v23158;

    // 0x14145184b: add rcx, qword ptr [rbp - 0x158]
    rcx = v23088;

    // 0x141451864: mov rdx, rbx
    rdx = v22979;

    // 0x141451883: add rcx, rdx
    rcx = v23218;

    // 0x14145188a: sub rdx, rcx
    rdx = v23214;

    // 0x14145188d: mov rsi, rdx
    rsi = v23232;

    // 0x14145189a: add rdx, rsi
    rdx = v23242;

    // 0x1414518a1: add rax, r9
    rax = v23074;

    // 0x1414518a4: add rax, rcx
    rax = v23256;

    // 0x1414518a7: add rax, rdx
    rax = v23264;

    // 0x1414518c5: pop rbp
    rbp = v6845;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v23166;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v23185;

    // 0x14038d65a: mov rsp, r12
    rsp = v22548;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t443;
    zmm0 = t444;
    zmm0 = t445;
    zmm0 = t446;
    zmm0 = t447;
    zmm0 = t448;

    // 0x14038d691: mov r12, rsp
    r12 = v24114;

    // 0x1405d1442: mov rbp, rsp
    rbp = v24206;

    // 0x1405d1445: sub rsp, 0x160
    rsp = 0x7fff001feda0;

    // 0x1405d1458: mov r10, qword ptr [r12 + 0xf0]
    r10 = 0x0;

    // 0x1405d1460: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v24167;

    // 0x1405d1487: mov rdx, rcx
    rdx = v24271;

    // 0x1405d1491: sub r8, r9
    r8 = 0xfffffffffffffda0;

    // 0x1405d1494: mov rax, r8
    rax = v24277;

    // 0x1405d14a7: imul rcx, rdx
    rcx = v24297;

    // 0x1405d14ab: mov r11, rdx
    r11 = v24273;

    // 0x1405d1528: mov rsi, r10
    rsi = v24241;

    // 0x1405d152b: xor rsi, rdx
    rsi = v24450;

    // 0x1405d1532: mov rcx, rsi
    rcx = v24461;

    // 0x1405d1539: mov rax, rsi
    rax = v24461;

    // 0x1405d1546: imul rax, rdx
    rax = 0x3f70ad072351a8f6;

    // 0x1405d154a: movabs rdx, 0x672b6555a95256c5
    rdx = 0x672b6555a95256c5;

    // 0x1405d1554: mov rsi, r10
    rsi = v24241;

    // 0x1405d1557: xor rsi, rdx
    rsi = v24501;

    // 0x1405d155a: imul rsi, rdx
    rsi = 0x8550e1ddcd9cf399;

    // 0x1405d155e: mov rcx, rsi
    rcx = v24512;

    // 0x1405d1561: shr rcx, 0x3c
    rcx = 0x8;

    // 0x1405d1565: mov r9, rsi
    r9 = v24512;

    // 0x1405d1568: shr r9, 0x20
    r9 = 0x8550e1dd;

    // 0x140429996: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x14042999b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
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
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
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
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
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
    *(uint8_t*)0x7fff001fee27 = t477;
    *(uint8_t*)0x7fff001fee26 = t478;
    *(uint8_t*)0x7fff001fee25 = t479;
    *(uint8_t*)0x7fff001fee24 = t480;
    *(uint8_t*)0x7fff001fee23 = t481;
    *(uint8_t*)0x7fff001fee22 = t482;
    *(uint8_t*)0x7fff001fee21 = t483;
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
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t484;
    *(uint8_t*)0x7fff001fef2e = t485;
    *(uint8_t*)0x7fff001fef2d = t486;
    *(uint8_t*)0x7fff001fef2c = t487;
    *(uint8_t*)0x7fff001fef2b = t488;
    *(uint8_t*)0x7fff001fef2a = t489;
    *(uint8_t*)0x7fff001fef29 = t490;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t491;
    *(uint8_t*)0x7fff001fef3e = t492;
    *(uint8_t*)0x7fff001fef3d = t493;
    *(uint8_t*)0x7fff001fef3c = t494;
    *(uint8_t*)0x7fff001fef3b = t495;
    *(uint8_t*)0x7fff001fef3a = t496;
    *(uint8_t*)0x7fff001fef39 = t497;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t498;
    *(uint8_t*)0x7fff001fef46 = t499;
    *(uint8_t*)0x7fff001fef45 = t500;
    *(uint8_t*)0x7fff001fef44 = t501;
    *(uint8_t*)0x7fff001fef43 = t502;
    *(uint8_t*)0x7fff001fef42 = t503;
    *(uint8_t*)0x7fff001fef41 = t504;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t512;
    *(uint8_t*)0x7fff001fef96 = t513;
    *(uint8_t*)0x7fff001fef95 = t514;
    *(uint8_t*)0x7fff001fef94 = t515;
    *(uint8_t*)0x7fff001fef93 = t516;
    *(uint8_t*)0x7fff001fef92 = t517;
    *(uint8_t*)0x7fff001fef91 = t518;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t519;
    *(uint8_t*)0x7fff001fef9e = t520;
    *(uint8_t*)0x7fff001fef9d = t521;
    *(uint8_t*)0x7fff001fef9c = t522;
    *(uint8_t*)0x7fff001fef9b = t523;
    *(uint8_t*)0x7fff001fef9a = t524;
    *(uint8_t*)0x7fff001fef99 = t525;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404299a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cfb27c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cfb28d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e0a7be: push rbp
    *(uint8_t*)0x7fff001fee37 = t505;
    *(uint8_t*)0x7fff001fee36 = t506;
    *(uint8_t*)0x7fff001fee35 = t507;
    *(uint8_t*)0x7fff001fee34 = t508;
    *(uint8_t*)0x7fff001fee33 = t509;
    *(uint8_t*)0x7fff001fee32 = t510;
    *(uint8_t*)0x7fff001fee31 = t511;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e0a7d1: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141e0a811: cmp r15, rax
    *(bytes<0>*)<sym> = 0x84f92d99391574f5;

    // 0x141e0a822: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x84f92d99391574f6;

    // 0x141e0a83f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xee3b1b2f946c97c6;

    // 0x141e0a852: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xee3b1b2f946c97c5;

    // 0x141e0a90e: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v2929;

    // 0x141e0a98a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t533;
    *(uint8_t*)0x7fff001fed5e = t534;
    *(uint8_t*)0x7fff001fed5d = t535;
    *(uint8_t*)0x7fff001fed5c = t536;
    *(uint8_t*)0x7fff001fed5b = t537;
    *(uint8_t*)0x7fff001fed5a = t538;
    *(uint8_t*)0x7fff001fed59 = t539;
    *(uint64_t*)0x7fff001fed58 = v3270;

    // 0x141e0a99e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t540;
    *(uint8_t*)0x7fff001fee0e = t541;
    *(uint8_t*)0x7fff001fee0d = t542;
    *(uint8_t*)0x7fff001fee0c = t543;
    *(uint8_t*)0x7fff001fee0b = t544;
    *(uint8_t*)0x7fff001fee0a = t545;
    *(uint8_t*)0x7fff001fee09 = t546;
    *(uint64_t*)0x7fff001fee08 = v3285;

    // 0x141e0a9aa: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3298;

    // 0x141e0a9b9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t547;
    *(uint8_t*)0x7fff001fedc6 = t548;
    *(uint8_t*)0x7fff001fedc5 = t549;
    *(uint8_t*)0x7fff001fedc4 = t550;
    *(uint8_t*)0x7fff001fedc3 = t551;
    *(uint8_t*)0x7fff001fedc2 = t552;
    *(uint8_t*)0x7fff001fedc1 = t553;
    *(uint64_t*)0x7fff001fedc0 = v3311;

    // 0x141e0a9c5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t554;
    *(uint8_t*)0x7fff001fed56 = t555;
    *(uint8_t*)0x7fff001fed55 = t556;
    *(uint8_t*)0x7fff001fed54 = t557;
    *(uint8_t*)0x7fff001fed53 = t558;
    *(uint8_t*)0x7fff001fed52 = t559;
    *(uint8_t*)0x7fff001fed51 = t560;
    *(uint64_t*)0x7fff001fed50 = v3324;

    // 0x141e0a9f2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9797eb86d437e718;

    // 0x141e0aa06: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3384;

    // 0x141e0aa37: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v3440;

    // 0x141e0aa4a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x38851ee9d6496b5a;

    // 0x141e0aa50: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3476;

    // 0x141e0aa68: mov edi, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x141e0aa6b: and edi, esi
    *(bytes<0>*)<sym> = t562;

    // 0x141e0aa6d: lea eax, [r11 + 0x1c]
    *(bytes<0>*)<sym> = t563;

    // 0x141e0aa71: and eax, esi
    *(bytes<0>*)<sym> = t564;

    // 0x141e0aa76: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t565;
    *(uint8_t*)0x7fff001fee16 = t566;
    *(uint8_t*)0x7fff001fee15 = t567;
    *(uint8_t*)0x7fff001fee14 = t568;
    *(uint8_t*)0x7fff001fee13 = t569;
    *(uint8_t*)0x7fff001fee12 = t570;
    *(uint8_t*)0x7fff001fee11 = t571;
    *(uint64_t*)0x7fff001fee10 = v3283;

    // 0x141e0aa7e: mov ebx, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x141e0aa81: and ebx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x141e0aa83: cmp eax, edi
    *(bytes<0>*)<sym> = t574;

    // 0x141e0aa85: adc r8d, 0
    *(bytes<0>*)<sym> = t575;

    // 0x141e0aa89: and esi, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x141e0aa97: cmp esi, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x141e0aaa7: adc r11d, 0
    *(bytes<0>*)<sym> = t578;

    // 0x141e0aabf: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t579;
    *(uint8_t*)0x7fff001fee26 = t580;
    *(uint8_t*)0x7fff001fee25 = t581;
    *(uint8_t*)0x7fff001fee24 = t582;
    *(uint8_t*)0x7fff001fee23 = t583;
    *(uint8_t*)0x7fff001fee22 = t584;
    *(uint8_t*)0x7fff001fee21 = t585;
    *(uint64_t*)0x7fff001fee20 = v3650;

    // 0x141e0aad0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t586;
    *(uint8_t*)0x7fff001fede6 = t587;
    *(uint8_t*)0x7fff001fede5 = t588;
    *(uint8_t*)0x7fff001fede4 = t589;
    *(uint8_t*)0x7fff001fede3 = t590;
    *(uint8_t*)0x7fff001fede2 = t591;
    *(uint8_t*)0x7fff001fede1 = t592;
    *(uint64_t*)0x7fff001fede0 = v3680;

    // 0x141e0ab0d: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x141e0ab1a: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0xff81;

    // 0x141e0ab25: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xff02;

    // 0x141e0ab50: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e0ab5a: test r13d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e0ab6a: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e0ab77: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e0abdd: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x141e0ac89: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t593;
    *(uint8_t*)0x7fff001fed76 = t594;
    *(uint8_t*)0x7fff001fed75 = t595;
    *(uint8_t*)0x7fff001fed74 = t596;
    *(uint8_t*)0x7fff001fed73 = t597;
    *(uint8_t*)0x7fff001fed72 = t598;
    *(uint8_t*)0x7fff001fed71 = t599;
    *(uint64_t*)0x7fff001fed70 = v4292;

    // 0x141e0acaa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t600;
    *(uint8_t*)0x7fff001fed6e = t601;
    *(uint8_t*)0x7fff001fed6d = t602;
    *(uint8_t*)0x7fff001fed6c = t603;
    *(uint8_t*)0x7fff001fed6b = t604;
    *(uint8_t*)0x7fff001fed6a = t605;
    *(uint8_t*)0x7fff001fed69 = t606;
    *(uint64_t*)0x7fff001fed68 = v4332;

    // 0x141e0acb6: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4352;

    // 0x141e0acc4: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4371;

    // 0x141e0acd2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4393;

    // 0x141e0ad3b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t607;
    *(uint8_t*)0x7fff001fed7e = t608;
    *(uint8_t*)0x7fff001fed7d = t609;
    *(uint8_t*)0x7fff001fed7c = t610;
    *(uint8_t*)0x7fff001fed7b = t611;
    *(uint8_t*)0x7fff001fed7a = t612;
    *(uint8_t*)0x7fff001fed79 = t613;
    *(uint64_t*)0x7fff001fed78 = v4516;

    // 0x141e0ad55: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4540;

    // 0x141e0ad8b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t614;
    *(uint8_t*)0x7fff001fed66 = t615;
    *(uint8_t*)0x7fff001fed65 = t616;
    *(uint8_t*)0x7fff001fed64 = t617;
    *(uint8_t*)0x7fff001fed63 = t618;
    *(uint8_t*)0x7fff001fed62 = t619;
    *(uint8_t*)0x7fff001fed61 = t620;
    *(uint64_t*)0x7fff001fed60 = v4618;

    // 0x141e0ae7b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4891;

    // 0x141e0aeb9: mov dword ptr [rcx + r12], r9d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141e0aec8: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001fed8b = 0x1b;
    *(uint8_t*)0x7fff001fed8a = 0x41;
    *(uint8_t*)0x7fff001fed89 = 0x9b;
    *(uint64_t*)0x7fff001fed88 = v4131;

    // 0x141e0aee3: cmp r10, rax
    *(bytes<0>*)<sym> = t621;

    // 0x141e0aef6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5026;

    // 0x141e0af2d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t622;
    *(uint8_t*)0x7fff001fede6 = t623;
    *(uint8_t*)0x7fff001fede5 = t624;
    *(uint8_t*)0x7fff001fede4 = t625;
    *(uint8_t*)0x7fff001fede3 = t626;
    *(uint8_t*)0x7fff001fede2 = t627;
    *(uint8_t*)0x7fff001fede1 = t628;
    *(uint64_t*)0x7fff001fede0 = v5104;

    // 0x141e0af52: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5157;

    // 0x141e0b022: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5390;

    // 0x141e0b06e: cmp r15, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x141e0b0f4: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5663;

    // 0x141e0b12e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5707;

    // 0x141e0b148: movzx eax, dl
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x141e0b1a7: mov qword ptr [rdx], r11
    *(uint64_t*)0x7fff001fee40 = v5663;

    // 0x141e0b1aa: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t632;
    *(uint8_t*)0x7fff001fee4e = t633;
    *(uint8_t*)0x7fff001fee4d = t634;
    *(uint8_t*)0x7fff001fee4c = t635;
    *(uint8_t*)0x7fff001fee4b = t636;
    *(uint8_t*)0x7fff001fee4a = t637;
    *(uint8_t*)0x7fff001fee49 = t638;
    *(uint64_t*)0x7fff001fee48 = v5854;

    // 0x141e0b228: and r12d, 0x21c815
    *(bytes<0>*)<sym> = t639;

    // 0x141e0b22f: cmp r9, r15
    *(bytes<0>*)<sym> = t640;

    // 0x141e0b232: adc r8d, 0
    *(bytes<0>*)<sym> = t641;

    // 0x141e0b239: cmp r9, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x141e0b23c: sbb r8d, r12d
    *(bytes<0>*)<sym> = t643;

    // 0x141e0b23f: add r8d, 0x10e40a
    *(bytes<0>*)<sym> = t644;

    // 0x141e0b277: mov qword ptr [rdx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t645;
    *(uint8_t*)0x7fff001fee76 = t646;
    *(uint8_t*)0x7fff001fee75 = t647;
    *(uint8_t*)0x7fff001fee74 = t648;
    *(uint8_t*)0x7fff001fee73 = t649;
    *(uint8_t*)0x7fff001fee72 = t650;
    *(uint8_t*)0x7fff001fee71 = t651;
    *(uint64_t*)0x7fff001fee70 = v6121;

    // 0x141e0b29d: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5651;

    // 0x141e0b2b8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6187;

    // 0x141e0b313: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6272;

    // 0x141e0b35f: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v6353;

    // 0x141e0b390: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t652;
    *(uint8_t*)0x7fff001fef2e = t653;
    *(uint8_t*)0x7fff001fef2d = t654;
    *(uint8_t*)0x7fff001fef2c = t655;
    *(uint8_t*)0x7fff001fef2b = t656;
    *(uint8_t*)0x7fff001fef2a = t657;
    *(uint8_t*)0x7fff001fef29 = t658;
    *(uint64_t*)0x7fff001fef28 = v6403;

    // 0x141e0b3e0: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6486;

    // 0x141e0b42a: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t659;
    *(uint8_t*)0x7fff001fefb6 = t660;
    *(uint8_t*)0x7fff001fefb5 = t661;
    *(uint8_t*)0x7fff001fefb4 = t662;
    *(uint8_t*)0x7fff001fefb3 = t663;
    *(uint8_t*)0x7fff001fefb2 = t664;
    *(uint8_t*)0x7fff001fefb1 = t665;
    *(uint64_t*)0x7fff001fefb0 = v6549;

    // 0x141e0b4d0: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6742;

    // 0x14144e942: push rbp
    *(uint8_t*)0x7fff001fee37 = t666;
    *(uint8_t*)0x7fff001fee36 = t667;
    *(uint8_t*)0x7fff001fee35 = t668;
    *(uint8_t*)0x7fff001fee34 = t669;
    *(uint8_t*)0x7fff001fee33 = t670;
    *(uint8_t*)0x7fff001fee32 = t671;
    *(uint8_t*)0x7fff001fee31 = t672;
    *(uint64_t*)0x7fff001fee30 = v6845;

    // 0x14144e951: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x13;
    *(uint8_t*)0x7fff001feb86 = 0xdd;
    *(uint8_t*)0x7fff001feb85 = 0xc5;
    *(uint8_t*)0x7fff001feb84 = 0xd8;
    *(uint8_t*)0x7fff001feb83 = 0x8b;
    *(uint8_t*)0x7fff001feb82 = 0x4e;
    *(uint8_t*)0x7fff001feb81 = 0xd5;
    *(uint64_t*)0x7fff001feb80 = v6872;

    // 0x14144e95d: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = t673;
    *(uint8_t*)0x7fff001feade = t674;
    *(uint8_t*)0x7fff001feadd = t675;
    *(uint8_t*)0x7fff001feadc = t676;
    *(uint8_t*)0x7fff001feadb = t677;
    *(uint8_t*)0x7fff001feada = t678;
    *(uint8_t*)0x7fff001fead9 = t679;
    *(uint64_t*)0x7fff001fead8 = v6885;

    // 0x14144e969: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v6898;

    // 0x14144e9ae: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x724e05591ee4d37e;

    // 0x14144e9b8: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v6963;

    // 0x14144e9cb: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xa7afa64b29fedede;

    // 0x14144e9d2: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6995;

    // 0x14144e9de: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t680;
    *(uint8_t*)0x7fff001fecae = t681;
    *(uint8_t*)0x7fff001fecad = t682;
    *(uint8_t*)0x7fff001fecac = t683;
    *(uint8_t*)0x7fff001fecab = t684;
    *(uint8_t*)0x7fff001fecaa = t685;
    *(uint8_t*)0x7fff001feca9 = t686;
    *(uint64_t*)0x7fff001feca8 = v7008;

    // 0x14144e9f1: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xa7afa64b29fededd;

    // 0x14144e9f8: mov qword ptr [rbp - 0x380], rsi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v7038;

    // 0x14144ea14: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t687;
    *(uint8_t*)0x7fff001fecb6 = t688;
    *(uint8_t*)0x7fff001fecb5 = t689;
    *(uint8_t*)0x7fff001fecb4 = t690;
    *(uint8_t*)0x7fff001fecb3 = t691;
    *(uint8_t*)0x7fff001fecb2 = t692;
    *(uint8_t*)0x7fff001fecb1 = t693;
    *(uint64_t*)0x7fff001fecb0 = v7072;

    // 0x14144ea23: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x12;
    *(uint8_t*)0x7fff001fecee = 0x8f;
    *(uint8_t*)0x7fff001feced = 0x85;
    *(uint8_t*)0x7fff001fecec = 0xd3;
    *(uint64_t*)0x7fff001fece8 = v7085;

    // 0x14144ea32: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x1;
    *(uint8_t*)0x7fff001feaab = 0x40;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x3d;
    *(uint64_t*)0x7fff001feaa8 = v7098;

    // 0x14144ea41: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = t694;
    *(uint8_t*)0x7fff001feace = t695;
    *(uint8_t*)0x7fff001feacd = t696;
    *(uint8_t*)0x7fff001feacc = t697;
    *(uint8_t*)0x7fff001feacb = t698;
    *(uint8_t*)0x7fff001feaca = t699;
    *(uint8_t*)0x7fff001feac9 = t700;
    *(uint64_t*)0x7fff001feac8 = v7111;

    // 0x14144ea58: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t701;
    *(uint8_t*)0x7fff001fed66 = t702;
    *(uint8_t*)0x7fff001fed65 = t703;
    *(uint8_t*)0x7fff001fed64 = t704;
    *(uint8_t*)0x7fff001fed63 = t705;
    *(uint8_t*)0x7fff001fed62 = t706;
    *(uint8_t*)0x7fff001fed61 = t707;
    *(uint64_t*)0x7fff001fed60 = v7126;

    // 0x14144ea67: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t708;
    *(uint8_t*)0x7fff001fec9e = t709;
    *(uint8_t*)0x7fff001fec9d = t710;
    *(uint8_t*)0x7fff001fec9c = t711;
    *(uint8_t*)0x7fff001fec9b = t712;
    *(uint8_t*)0x7fff001fec9a = t713;
    *(uint8_t*)0x7fff001fec99 = t714;
    *(uint64_t*)0x7fff001fec98 = v7139;

    // 0x14144ea76: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v7152;

    // 0x14144ea85: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t715;
    *(uint8_t*)0x7fff001fec2e = t716;
    *(uint8_t*)0x7fff001fec2d = t717;
    *(uint8_t*)0x7fff001fec2c = t718;
    *(uint8_t*)0x7fff001fec2b = t719;
    *(uint8_t*)0x7fff001fec2a = t720;
    *(uint8_t*)0x7fff001fec29 = t721;
    *(uint64_t*)0x7fff001fec28 = v7165;

    // 0x14144ea94: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t722;
    *(uint8_t*)0x7fff001fec26 = t723;
    *(uint8_t*)0x7fff001fec25 = t724;
    *(uint8_t*)0x7fff001fec24 = t725;
    *(uint8_t*)0x7fff001fec23 = t726;
    *(uint8_t*)0x7fff001fec22 = t727;
    *(uint8_t*)0x7fff001fec21 = t728;
    *(uint64_t*)0x7fff001fec20 = v7178;

    // 0x14144eaa3: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t729;
    *(uint8_t*)0x7fff001febae = t730;
    *(uint8_t*)0x7fff001febad = t731;
    *(uint8_t*)0x7fff001febac = t732;
    *(uint8_t*)0x7fff001febab = t733;
    *(uint8_t*)0x7fff001febaa = t734;
    *(uint8_t*)0x7fff001feba9 = t735;
    *(uint64_t*)0x7fff001feba8 = v7191;

    // 0x14144eab7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7206;

    // 0x14144eb54: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7346;

    // 0x14144eb7f: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7398;

    // 0x14144ebad: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7450;

    // 0x14144ebc4: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = 0x5d;
    *(uint8_t*)0x7fff001fec96 = 0xd0;
    *(uint8_t*)0x7fff001fec95 = 0x92;
    *(uint8_t*)0x7fff001fec94 = 0x9d;
    *(uint8_t*)0x7fff001fec93 = 0xbf;
    *(uint8_t*)0x7fff001fec92 = 0x57;
    *(uint8_t*)0x7fff001fec91 = 0x77;
    *(uint64_t*)0x7fff001fec90 = v6911;

    // 0x14144ebd8: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v7493;

    // 0x14144ebe9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7522;

    // 0x14144ec11: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14144ec19: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x8;

    // 0x14144ec21: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7568;

    // 0x14144ec3c: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v7124;

    // 0x14144ec47: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ec4e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7664;

    // 0x14144ec69: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v7718;

    // 0x14144ec77: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7746;

    // 0x14144ec81: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v7062;

    // 0x14144eca0: cmp r9d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ecb7: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ecd1: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v7887;

    // 0x14144ece0: mov dword ptr [rbp - 0x258], ebx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x14144ecfb: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v7955;

    // 0x14144ed2e: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v7990;

    // 0x14144ed4f: mov qword ptr [rbp - 0x270], r10
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8081;

    // 0x14144ed5c: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v7933;

    // 0x14144ed6c: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v8128;

    // 0x14144ed95: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144eda0: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144edc5: cmp si, r13w
    *(bytes<0>*)<sym> = 0x6c2;

    // 0x14144eddb: mov qword ptr [rbp - 0x2a0], r12
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x7f;
    *(uint8_t*)0x7fff001feb94 = 0xff;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x1f;
    *(uint8_t*)0x7fff001feb91 = 0xee;
    *(uint64_t*)0x7fff001feb90 = v6357;

    // 0x14144ede5: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ee0a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8150;

    // 0x14144ee18: mov qword ptr [rbp - 0x340], r8
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v8392;

    // 0x14144ee2c: mov qword ptr [rbp - 0x348], rsi
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v8414;

    // 0x14144ee38: mov dword ptr [rbp - 0x24c], ecx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x14144ee44: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x14144ee62: cmp word ptr [rbp - 0x40], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ee74: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ee88: cmp r14w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ee94: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144eeba: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144eec7: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144eed3: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0xcba;

    // 0x14144ef1d: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ef35: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ef5a: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v8862;

    // 0x14144efa3: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint64_t*)0x7fff001fec40 = v8970;

    // 0x14144efaf: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8707;

    // 0x14144efd2: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v8923;

    // 0x14144efe9: mov dword ptr [rbp - 0x200], ecx
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x14144f02a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v9143;

    // 0x14144f031: mov dword ptr [rbp - 0x1b4], ebx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x14144f03a: cmp r14w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f045: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f088: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f08f: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f092: mov qword ptr [rbp - 0x370], r10
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v9049;

    // 0x14144f0a6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9339;

    // 0x14144f0c6: mov dword ptr [rbp - 0x244], edx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x14144f0f8: cmp cx, ax
    *(bytes<0>*)<sym> = 0xe27;

    // 0x14144f102: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f130: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9547;

    // 0x14144f13d: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v9569;

    // 0x14144f144: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v9322;

    // 0x14144f152: mov qword ptr [rbp - 0x158], r11
    *(uint64_t*)0x7fff001fecd8 = v9600;

    // 0x14144f15c: mov dword ptr [rbp - 0x240], ebx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x14144f164: mov dword ptr [rbp - 0x248], edi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x14144f186: cmp word ptr [rbp - 0x1b4], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f194: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f1a8: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f1af: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f1d2: cmp r13w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f1e9: cmp si, r15w
    *(bytes<0>*)<sym> = 0x89e;

    // 0x14144f215: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9865;

    // 0x14144f23b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9922;

    // 0x14144f250: cmp edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x14;

    // 0x14144f265: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f27a: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fec8f = 0x4;
    *(uint8_t*)0x7fff001fec8e = 0xcc;
    *(uint8_t*)0x7fff001fec8d = 0x68;
    *(uint8_t*)0x7fff001fec8c = 0xd;
    *(uint64_t*)0x7fff001fec88 = v10012;

    // 0x14144f292: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10043;

    // 0x14144f2ab: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint64_t*)0x7fff001fec50 = v10071;

    // 0x14144f2c8: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v10099;

    // 0x14144f2e2: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14144f303: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v10145;

    // 0x14144f31f: mov qword ptr [rbp - 0x168], r10
    *(uint64_t*)0x7fff001fecc8 = v10123;

    // 0x14144f330: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v10241;

    // 0x14144f347: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v10274;

    // 0x14144f351: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v10143;

    // 0x14144f35f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10309;

    // 0x14144f369: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f370: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10344;

    // 0x14144f378: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10357;

    // 0x14144f391: mov dword ptr [rbp - 0x23c], ebx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x14144f39a: cmp r15w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f3a2: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v10413;

    // 0x14144f3b8: cmp cx, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f3c4: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v10462;

    // 0x14144f3c8: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v10428;

    // 0x14144f3df: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f418: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v10590;

    // 0x14144f432: mov dword ptr [rbp - 0x1b0], esi
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14144f438: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f45c: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f46f: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14144f473: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f48b: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f49a: mov byte ptr [rbp - 0x62], sil
    *(uint8_t*)0x7fff001fedce = 0x0;

    // 0x14144f4a1: mov byte ptr [rbp - 0x61], r12b
    *(uint8_t*)0x7fff001fedcf = 0x0;

    // 0x14144f4ae: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v10778;

    // 0x14144f4ba: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f4bf: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f4e1: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f4ee: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f538: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x18;

    // 0x14144f54d: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f56e: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v11075;

    // 0x14144f591: imul ecx, eax
    *(bytes<0>*)<sym> = t736;

    // 0x14144f5a6: mov dword ptr [rbp - 0x254], edx
    *(uint8_t*)0x7fff001febdf = t737;
    *(uint8_t*)0x7fff001febde = t738;
    *(uint8_t*)0x7fff001febdd = t739;
    *(uint8_t*)0x7fff001febdc = t740;
    *(uint32_t*)0x7fff001febdc = v11121;

    // 0x14144f5b0: mov qword ptr [rbp - 0x350], rdi
    *(uint8_t*)0x7fff001feae7 = t741;
    *(uint8_t*)0x7fff001feae6 = t742;
    *(uint8_t*)0x7fff001feae5 = t743;
    *(uint8_t*)0x7fff001feae4 = t744;
    *(uint8_t*)0x7fff001feae3 = t737;
    *(uint8_t*)0x7fff001feae2 = t738;
    *(uint8_t*)0x7fff001feae1 = t739;
    *(uint64_t*)0x7fff001feae0 = v11156;

    // 0x14144f5c9: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x7f;
    *(uint8_t*)0x7fff001feb5c = 0xff;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x1f;
    *(uint8_t*)0x7fff001feb59 = 0xec;
    *(uint64_t*)0x7fff001feb58 = v11185;

    // 0x14144f5e2: and esi, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14144f5e6: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = t746;
    *(uint8_t*)0x7fff001fed22 = t747;
    *(uint8_t*)0x7fff001fed21 = t748;
    *(uint8_t*)0x7fff001fed20 = t749;
    *(uint32_t*)0x7fff001fed20 = v11222;

    // 0x14144f5ec: and edx, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14144f5f1: and r8d, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14144f601: and eax, esi
    *(bytes<0>*)<sym> = t750;

    // 0x14144f603: add eax, eax
    *(bytes<0>*)<sym> = t751;

    // 0x14144f605: add esi, edi
    *(bytes<0>*)<sym> = t752;

    // 0x14144f607: and esi, r9d
    *(bytes<0>*)<sym> = t753;

    // 0x14144f60a: neg eax
    *(bytes<0>*)<sym> = t754;

    // 0x14144f60c: lea r14d, [rdi + rax]
    *(bytes<0>*)<sym> = t755;

    // 0x14144f610: add r14d, 0x326
    *(bytes<0>*)<sym> = t756;

    // 0x14144f617: and r14d, r9d
    *(bytes<0>*)<sym> = t757;

    // 0x14144f625: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11328;

    // 0x14144f62f: mov dword ptr [rbp - 0x234], eax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x14144f635: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t758;
    *(uint8_t*)0x7fff001fed66 = t759;
    *(uint8_t*)0x7fff001fed65 = t760;
    *(uint8_t*)0x7fff001fed64 = t761;
    *(uint8_t*)0x7fff001fed63 = t737;
    *(uint8_t*)0x7fff001fed62 = t738;
    *(uint8_t*)0x7fff001fed61 = t739;
    *(uint64_t*)0x7fff001fed60 = v11122;

    // 0x14144f63e: shr edi, 0xc
    *(bytes<0>*)<sym> = t762;

    // 0x14144f646: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t763;
    *(uint8_t*)0x7fff001fec66 = t764;
    *(uint8_t*)0x7fff001fec65 = t765;
    *(uint8_t*)0x7fff001fec64 = t766;
    *(uint8_t*)0x7fff001fec63 = t767;
    *(uint8_t*)0x7fff001fec62 = t768;
    *(uint8_t*)0x7fff001fec61 = t769;
    *(uint64_t*)0x7fff001fec60 = v11378;

    // 0x14144f64d: and eax, r9d
    *(bytes<0>*)<sym> = t770;

    // 0x14144f650: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = t771;
    *(uint8_t*)0x7fff001fec86 = t772;
    *(uint8_t*)0x7fff001fec85 = t773;
    *(uint8_t*)0x7fff001fec84 = t774;
    *(uint32_t*)0x7fff001fec84 = v11400;

    // 0x14144f660: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v11419;

    // 0x14144f669: shr edi, 0xb
    *(bytes<0>*)<sym> = t775;

    // 0x14144f66c: mov dword ptr [rbp - 0x22c], edi
    *(uint8_t*)0x7fff001fec07 = t776;
    *(uint8_t*)0x7fff001fec06 = t777;
    *(uint8_t*)0x7fff001fec05 = t778;
    *(uint8_t*)0x7fff001fec04 = t779;
    *(uint32_t*)0x7fff001fec04 = v11439;

    // 0x14144f67a: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f683: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f699: and r11d, edi
    *(bytes<0>*)<sym> = t770;

    // 0x14144f6a5: and edx, edi
    *(bytes<0>*)<sym> = t770;

    // 0x14144f6a7: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = t780;
    *(uint8_t*)0x7fff001fed4a = t781;
    *(uint8_t*)0x7fff001fed49 = t782;
    *(uint32_t*)0x7fff001fed48 = v11543;

    // 0x14144f6ad: cmp si, r8w
    *(bytes<0>*)<sym> = t783;

    // 0x14144f6b8: add r15d, r15d
    *(bytes<0>*)<sym> = t784;

    // 0x14144f6bb: and r15d, 0x1b4
    *(bytes<0>*)<sym> = t785;

    // 0x14144f6c5: cmp r14w, si
    *(bytes<0>*)<sym> = t786;

    // 0x14144f6cd: add edx, 0xda
    *(bytes<0>*)<sym> = t787;

    // 0x14144f6d6: sub edx, r8d
    *(bytes<0>*)<sym> = t788;

    // 0x14144f6d9: sub edx, r15d
    *(bytes<0>*)<sym> = t789;

    // 0x14144f6df: shl edx, 0xc
    *(bytes<0>*)<sym> = t790;

    // 0x14144f6e2: or edx, r14d
    *(bytes<0>*)<sym> = t791;

    // 0x14144f6e5: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = t792;
    *(uint8_t*)0x7fff001fed8e = t793;
    *(uint8_t*)0x7fff001fed8d = t794;
    *(uint8_t*)0x7fff001fed8c = t795;
    *(uint32_t*)0x7fff001fed8c = v11649;

    // 0x14144f6f0: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11666;

    // 0x14144f700: shr esi, 0x18
    *(bytes<0>*)<sym> = t796;

    // 0x14144f706: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t797;
    *(uint8_t*)0x7fff001fecfe = t798;
    *(uint8_t*)0x7fff001fecfd = t799;
    *(uint8_t*)0x7fff001fecfc = t800;
    *(uint8_t*)0x7fff001fecfb = t801;
    *(uint8_t*)0x7fff001fecfa = t802;
    *(uint8_t*)0x7fff001fecf9 = t803;
    *(uint64_t*)0x7fff001fecf8 = v11689;

    // 0x14144f712: mov dword ptr [rbp - 0x230], ebx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x14144f71a: shr esi, 0x17
    *(bytes<0>*)<sym> = t804;

    // 0x14144f71d: mov dword ptr [rbp - 0x238], esi
    *(uint8_t*)0x7fff001febfb = t805;
    *(uint8_t*)0x7fff001febfa = t806;
    *(uint8_t*)0x7fff001febf9 = t807;
    *(uint8_t*)0x7fff001febf8 = t808;
    *(uint32_t*)0x7fff001febf8 = v11727;

    // 0x14144f734: and r12d, eax
    *(bytes<0>*)<sym> = t809;

    // 0x14144f737: and r13d, eax
    *(bytes<0>*)<sym> = t810;

    // 0x14144f73a: cmp word ptr [rbp - 0x1ac], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f750: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f769: cmp dx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f776: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f78a: lea eax, [rcx + rcx]
    *(bytes<0>*)<sym> = t811;

    // 0x14144f78f: cmp r13w, r12w
    *(bytes<0>*)<sym> = t812;

    // 0x14144f797: mov edi, r8d
    *(bytes<0>*)<sym> = t813;

    // 0x14144f7aa: cmp r12w, dx
    *(bytes<0>*)<sym> = t814;

    // 0x14144f7b7: movzx eax, cl
    *(bytes<0>*)<sym> = t815;
    *(bytes<0>*)<sym> = t816;

    // 0x14144f7ba: shl eax, 0x18
    *(bytes<0>*)<sym> = t817;

    // 0x14144f7c8: and edx, ecx
    *(bytes<0>*)<sym> = t818;

    // 0x14144f7ca: or edx, eax
    *(bytes<0>*)<sym> = t819;

    // 0x14144f7cc: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = t820;
    *(uint8_t*)0x7fff001fed8e = t821;
    *(uint8_t*)0x7fff001fed8d = t822;
    *(uint8_t*)0x7fff001fed8c = t823;
    *(uint32_t*)0x7fff001fed8c = v11992;

    // 0x14144f825: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x14144f83b: cmp edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144f8b0: mov qword ptr [rbp - 0x2c8], rbx
    *(uint8_t*)0x7fff001feb6f = 0x11;
    *(uint8_t*)0x7fff001feb6e = 0xc8;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x3a;
    *(uint8_t*)0x7fff001feb6b = 0xdc;
    *(uint8_t*)0x7fff001feb6a = 0xbf;
    *(uint8_t*)0x7fff001feb69 = 0xad;
    *(uint64_t*)0x7fff001feb68 = v12233;

    // 0x14144f8f5: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v12302;

    // 0x14144f929: mov qword ptr [rbp - 0x2e8], rbx
    *(uint8_t*)0x7fff001feb4f = 0x9;
    *(uint8_t*)0x7fff001feb4e = 0x7d;
    *(uint8_t*)0x7fff001feb4d = 0x24;
    *(uint8_t*)0x7fff001feb4c = 0x1a;
    *(uint8_t*)0x7fff001feb4b = 0x36;
    *(uint8_t*)0x7fff001feb4a = 0xcc;
    *(uint8_t*)0x7fff001feb49 = 0x94;
    *(uint64_t*)0x7fff001feb48 = v12364;

    // 0x14144f95a: mov qword ptr [rbp - 0x328], r9
    *(uint8_t*)0x7fff001feb0f = 0xce;
    *(uint8_t*)0x7fff001feb0e = 0x3a;
    *(uint8_t*)0x7fff001feb0d = 0x93;
    *(uint8_t*)0x7fff001feb0c = 0xef;
    *(uint8_t*)0x7fff001feb0b = 0x2c;
    *(uint8_t*)0x7fff001feb0a = 0x7d;
    *(uint8_t*)0x7fff001feb09 = 0x52;
    *(uint64_t*)0x7fff001feb08 = v12424;

    // 0x14144f98b: mov qword ptr [rbp - 0x320], r9
    *(uint8_t*)0x7fff001feb17 = 0x63;
    *(uint8_t*)0x7fff001feb16 = 0x1a;
    *(uint8_t*)0x7fff001feb15 = 0x98;
    *(uint8_t*)0x7fff001feb14 = 0xee;
    *(uint8_t*)0x7fff001feb13 = 0x22;
    *(uint8_t*)0x7fff001feb12 = 0xb8;
    *(uint8_t*)0x7fff001feb11 = 0x94;
    *(uint64_t*)0x7fff001feb10 = v12484;

    // 0x14144f9bc: mov qword ptr [rbp - 0x318], r9
    *(uint8_t*)0x7fff001feb1f = 0x8d;
    *(uint8_t*)0x7fff001feb1e = 0x44;
    *(uint8_t*)0x7fff001feb1d = 0x5b;
    *(uint8_t*)0x7fff001feb1c = 0x97;
    *(uint8_t*)0x7fff001feb1b = 0xd2;
    *(uint8_t*)0x7fff001feb1a = 0x6b;
    *(uint8_t*)0x7fff001feb19 = 0x4b;
    *(uint64_t*)0x7fff001feb18 = v12544;

    // 0x14144f9ed: mov qword ptr [rbp - 0x310], r9
    *(uint8_t*)0x7fff001feb27 = 0x76;
    *(uint8_t*)0x7fff001feb26 = 0xe9;
    *(uint8_t*)0x7fff001feb25 = 0x80;
    *(uint8_t*)0x7fff001feb24 = 0xa1;
    *(uint8_t*)0x7fff001feb23 = 0x79;
    *(uint8_t*)0x7fff001feb22 = 0x95;
    *(uint8_t*)0x7fff001feb21 = 0x6b;
    *(uint64_t*)0x7fff001feb20 = v12604;

    // 0x14144fa1b: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xf0;
    *(uint64_t*)0x7fff001feaf8 = v12026;

    // 0x14144fa25: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = 0x51;
    *(uint8_t*)0x7fff001feb2e = 0xa7;
    *(uint8_t*)0x7fff001feb2d = 0xab;
    *(uint8_t*)0x7fff001feb2c = 0x1d;
    *(uint8_t*)0x7fff001feb2b = 0xbe;
    *(uint8_t*)0x7fff001feb2a = 0xa8;
    *(uint8_t*)0x7fff001feb29 = 0xb4;
    *(uint64_t*)0x7fff001feb28 = v12675;

    // 0x14144fa53: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x16;
    *(uint8_t*)0x7fff001feb3e = 0xda;
    *(uint8_t*)0x7fff001feb3d = 0x4a;
    *(uint8_t*)0x7fff001feb3c = 0x1d;
    *(uint8_t*)0x7fff001feb3b = 0x47;
    *(uint8_t*)0x7fff001feb3a = 0xba;
    *(uint8_t*)0x7fff001feb39 = 0xba;
    *(uint64_t*)0x7fff001feb38 = v12733;

    // 0x14144fa6d: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0xed;
    *(uint8_t*)0x7fff001feb66 = 0x70;
    *(uint8_t*)0x7fff001feb65 = 0xfa;
    *(uint8_t*)0x7fff001feb64 = 0x2b;
    *(uint8_t*)0x7fff001feb63 = 0x91;
    *(uint8_t*)0x7fff001feb62 = 0xc5;
    *(uint8_t*)0x7fff001feb61 = 0x1c;
    *(uint64_t*)0x7fff001feb60 = v12763;

    // 0x14144fa92: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0x99;
    *(uint8_t*)0x7fff001feb46 = 0xe0;
    *(uint8_t*)0x7fff001feb45 = 0xe3;
    *(uint8_t*)0x7fff001feb44 = 0xd7;
    *(uint8_t*)0x7fff001feb43 = 0xac;
    *(uint8_t*)0x7fff001feb42 = 0xf0;
    *(uint8_t*)0x7fff001feb41 = 0x33;
    *(uint64_t*)0x7fff001feb40 = v12812;

    // 0x14144faf4: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v12926;

    // 0x14144fb3d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v13043;

    // 0x14144fb8f: and eax, edx
    *(bytes<0>*)<sym> = t824;

    // 0x14144fb91: add eax, eax
    *(bytes<0>*)<sym> = t825;

    // 0x14144fb96: add ecx, edx
    *(bytes<0>*)<sym> = t826;

    // 0x14144fb9a: sub ecx, eax
    *(bytes<0>*)<sym> = t827;

    // 0x14144fbaa: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v13260;

    // 0x14144fbb5: mov dword ptr [rbp - 0x38], r12d
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14144fbc0: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v13296;

    // 0x14144fbc7: mov dword ptr [rbp - 0x214], r10d
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x14144fbd1: mov qword ptr [rbp - 0x1c0], r14
    *(uint64_t*)0x7fff001fec70 = v13328;

    // 0x14144fbdb: mov dword ptr [rbp - 0x218], r15d
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x14144fbe5: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13360;

    // 0x14144fbec: and edi, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14144fbee: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = t828;
    *(uint8_t*)0x7fff001fed5a = t829;
    *(uint8_t*)0x7fff001fed59 = t830;
    *(uint32_t*)0x7fff001fed58 = v13378;

    // 0x14144fbf4: and r11d, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14144fbf7: mov dword ptr [rbp - 0xd4], r11d
    *(uint8_t*)0x7fff001fed5f = t831;
    *(uint8_t*)0x7fff001fed5e = t832;
    *(uint8_t*)0x7fff001fed5d = t833;
    *(uint8_t*)0x7fff001fed5c = t834;
    *(uint32_t*)0x7fff001fed5c = v13393;

    // 0x14144fbfe: and esi, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14144fc00: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t835;
    *(uint8_t*)0x7fff001fed4e = t836;
    *(uint8_t*)0x7fff001fed4d = t837;
    *(uint8_t*)0x7fff001fed4c = t838;
    *(uint8_t*)0x7fff001fed4b = t839;
    *(uint8_t*)0x7fff001fed4a = t840;
    *(uint8_t*)0x7fff001fed49 = t841;
    *(uint64_t*)0x7fff001fed48 = v13409;

    // 0x14144fc07: and r9d, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14144fc0a: mov dword ptr [rbp - 0x220], r9d
    *(uint8_t*)0x7fff001fec13 = t842;
    *(uint8_t*)0x7fff001fec12 = t843;
    *(uint8_t*)0x7fff001fec11 = t844;
    *(uint8_t*)0x7fff001fec10 = t845;
    *(uint32_t*)0x7fff001fec10 = v13427;

    // 0x14144fc11: and edx, eax
    *(bytes<0>*)<sym> = t846;

    // 0x14144fc13: mov dword ptr [rbp - 0x224], edx
    *(uint8_t*)0x7fff001fec0f = t847;
    *(uint8_t*)0x7fff001fec0e = t848;
    *(uint8_t*)0x7fff001fec0d = t849;
    *(uint8_t*)0x7fff001fec0c = t850;
    *(uint32_t*)0x7fff001fec0c = v13442;

    // 0x14144fc19: and ecx, eax
    *(bytes<0>*)<sym> = t851;

    // 0x14144fc1b: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = t852;
    *(uint8_t*)0x7fff001fec0a = t853;
    *(uint8_t*)0x7fff001fec09 = t854;
    *(uint8_t*)0x7fff001fec08 = t855;
    *(uint32_t*)0x7fff001fec08 = v13457;

    // 0x14144fc2e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13474;

    // 0x14144fc44: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x14144fc5d: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v13526;

    // 0x14144fc6e: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v13555;

    // 0x14144fc74: cmp word ptr [rbp - 0x28], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fc84: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fc8e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13615;

    // 0x14144fc94: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fcaa: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13651;

    // 0x14144fcec: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fd0f: cmp ax, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fd2e: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14144fd59: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v13807;

    // 0x14144fd67: mov dword ptr [rbp - 0x1d8], esi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x14144fd6f: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x14144fd83: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v13877;

    // 0x14144fd8f: cmp word ptr [rbp - 0x114], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fd99: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v13988;

    // 0x14144fda2: cmp word ptr [rbp - 0x1c0], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fdda: mov qword ptr [rbp - 0x260], r8
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v13721;

    // 0x14144fe08: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x14144fe10: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x14144fe29: cmp word ptr [rbp - 0x110], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fe33: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v14221;

    // 0x14144fe3d: cmp word ptr [rbp - 0x1c8], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144fe48: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v14257;

    // 0x14144fea7: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v14147;

    // 0x14144feb5: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v14395;

    // 0x14144fed2: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14144fedd: mov dword ptr [rbp - 0x1f0], edx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x14144fef7: cmp word ptr [rbp - 0x200], r9w
    *(bytes<0>*)<sym> = t856;

    // 0x14144ff02: mov r9d, edx
    *(bytes<0>*)<sym> = t857;

    // 0x14144ff05: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = t857;

    // 0x14144ff24: add r15d, r9d
    *(bytes<0>*)<sym> = t858;

    // 0x14144ff30: cmp word ptr [rbp - 0xe8], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ff90: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v14688;

    // 0x14144ffb0: mov dword ptr [rbp - 0x1e0], edi
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x14144ffb9: mov dword ptr [rbp - 0x1e8], r9d
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x14144ffce: and esi, edx
    *(bytes<0>*)<sym> = t859;

    // 0x14144ffd0: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = t860;
    *(uint8_t*)0x7fff001feda2 = t861;
    *(uint8_t*)0x7fff001feda1 = t862;
    *(uint32_t*)0x7fff001feda0 = v14788;

    // 0x14144ffde: cmp si, word ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144ffe8: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x14144ffff: cmp r9d, esi
    *(bytes<0>*)<sym> = t863;

    // 0x141450008: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14856;

    // 0x141450037: shr edx, 0xb
    *(bytes<0>*)<sym> = t864;

    // 0x141450043: lea ecx, [rdx + r12*2]
    *(bytes<0>*)<sym> = t865;

    // 0x14145004d: mov dword ptr [rbp - 0x1f8], ecx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x141450058: and eax, edx
    *(bytes<0>*)<sym> = t770;

    // 0x14145005a: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = t866;
    *(uint8_t*)0x7fff001fed4a = t867;
    *(uint8_t*)0x7fff001fed49 = t868;
    *(uint32_t*)0x7fff001fed48 = v14984;

    // 0x141450063: mov dword ptr [rbp - 0x118], r10d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14145006d: and edi, edx
    *(bytes<0>*)<sym> = t770;

    // 0x14145006f: mov dword ptr [rbp - 0x130], edi
    *(uint8_t*)0x7fff001fed03 = t869;
    *(uint8_t*)0x7fff001fed02 = t870;
    *(uint8_t*)0x7fff001fed01 = t871;
    *(uint32_t*)0x7fff001fed00 = v15016;

    // 0x14145007e: and ecx, edx
    *(bytes<0>*)<sym> = t859;

    // 0x141450080: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = t872;
    *(uint8_t*)0x7fff001fed42 = t873;
    *(uint8_t*)0x7fff001fed41 = t874;
    *(uint32_t*)0x7fff001fed40 = v15043;

    // 0x141450086: lea edi, [r8 + rsi]
    *(bytes<0>*)<sym> = t875;

    // 0x14145008a: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = t876;
    *(uint8_t*)0x7fff001fec36 = t877;
    *(uint8_t*)0x7fff001fec35 = t878;
    *(uint8_t*)0x7fff001fec34 = t879;
    *(uint8_t*)0x7fff001fec33 = t880;
    *(uint8_t*)0x7fff001fec32 = t881;
    *(uint8_t*)0x7fff001fec31 = t882;
    *(uint64_t*)0x7fff001fec30 = v15059;

    // 0x141450091: add r8d, r8d
    *(bytes<0>*)<sym> = t883;

    // 0x141450094: and r8d, 0xdf8
    *(bytes<0>*)<sym> = t884;

    // 0x14145009e: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t885;
    *(uint8_t*)0x7fff001fedf6 = t886;
    *(uint8_t*)0x7fff001fedf5 = t887;
    *(uint8_t*)0x7fff001fedf4 = t888;
    *(uint8_t*)0x7fff001fedf3 = t889;
    *(uint8_t*)0x7fff001fedf2 = t890;
    *(uint8_t*)0x7fff001fedf1 = t891;
    *(uint64_t*)0x7fff001fedf0 = v15082;

    // 0x1414500aa: cmp cx, r9w
    *(bytes<0>*)<sym> = t892;

    // 0x1414500b1: mov r9d, edx
    *(bytes<0>*)<sym> = t893;

    // 0x1414500b4: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint32_t*)0x7fff001fec68 = t893;

    // 0x1414500bf: lea ebx, [rdi + rdx]
    *(bytes<0>*)<sym> = t894;

    // 0x1414500c9: and edi, edx
    *(bytes<0>*)<sym> = t895;

    // 0x1414500cb: mov dword ptr [rbp - 0x124], edi
    *(uint8_t*)0x7fff001fed0f = t896;
    *(uint8_t*)0x7fff001fed0e = t897;
    *(uint8_t*)0x7fff001fed0d = t898;
    *(uint8_t*)0x7fff001fed0c = t899;
    *(uint32_t*)0x7fff001fed0c = v15140;

    // 0x1414500d1: sub ebx, r9d
    *(bytes<0>*)<sym> = t900;

    // 0x1414500d4: sub ebx, esi
    *(bytes<0>*)<sym> = t901;

    // 0x1414500d6: and edx, ebx
    *(bytes<0>*)<sym> = t902;

    // 0x1414500d8: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = t903;
    *(uint8_t*)0x7fff001fed5a = t904;
    *(uint8_t*)0x7fff001fed59 = t905;
    *(uint32_t*)0x7fff001fed58 = v15173;

    // 0x1414500de: shl ebx, 0xc
    *(bytes<0>*)<sym> = t906;

    // 0x1414500e1: or ebx, ecx
    *(bytes<0>*)<sym> = t907;

    // 0x1414500e3: mov dword ptr [rbp - 0x11c], ebx
    *(uint8_t*)0x7fff001fed17 = t908;
    *(uint8_t*)0x7fff001fed16 = t909;
    *(uint8_t*)0x7fff001fed15 = t910;
    *(uint8_t*)0x7fff001fed14 = t911;
    *(uint32_t*)0x7fff001fed14 = v15196;

    // 0x141450111: mov dword ptr [rbp - 0x160], r15d
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x14145011e: cmp word ptr [rbp - 0x234], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450134: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145015a: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t912;
    *(uint8_t*)0x7fff001fecfe = t913;
    *(uint8_t*)0x7fff001fecfd = t914;
    *(uint8_t*)0x7fff001fecfc = t915;
    *(uint8_t*)0x7fff001fecfb = t801;
    *(uint8_t*)0x7fff001fecfa = t802;
    *(uint8_t*)0x7fff001fecf9 = t803;
    *(uint64_t*)0x7fff001fecf8 = v15328;

    // 0x14145016b: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v15349;

    // 0x14145017f: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450198: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414501b3: test dword ptr [rbp - 0x120], 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414501cb: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414501e1: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414501f6: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450207: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14145020a: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450227: mov dword ptr [r11 + rcx], r14d
    *(uint8_t*)0x7fff001fec8b = t820;
    *(uint8_t*)0x7fff001fec8a = t821;
    *(uint8_t*)0x7fff001fec89 = t822;
    *(uint32_t*)0x7fff001fec88 = v11992;

    // 0x14145022b: test dword ptr [rbp - 0x114], 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450279: cmp word ptr [rbp - 0x1b4], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450292: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145029f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v15678;

    // 0x1414502a3: cmp word ptr [rbp - 0x20], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414502ab: test dword ptr [rbp - 0x1f0], 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414502c0: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v15715;

    // 0x1414502f1: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v15631;

    // 0x141450312: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15863;

    // 0x14145031c: cmp word ptr [rbp - 0x1ac], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450330: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145033f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15921;

    // 0x141450343: cmp word ptr [rbp - 0x10], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145034b: test dword ptr [rbp - 0x1e8], 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414503bf: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v16124;

    // 0x1414503c9: cmp word ptr [rbp - 0x244], ax
    *(bytes<0>*)<sym> = t916;

    // 0x1414503d3: mov ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t857;

    // 0x1414503d9: add r12d, ecx
    *(bytes<0>*)<sym> = t917;

    // 0x1414503dc: test r12d, 0xfff
    *(bytes<0>*)<sym> = t918;

    // 0x1414503ec: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = t919;

    // 0x1414503f8: cmp word ptr [rbp - 0x130], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145041b: mov qword ptr [rsi + rcx], r11
    *(uint64_t*)0x7fff001ff078 = v16214;

    // 0x14145041f: test dword ptr [rbp - 0x118], 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414504a4: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1414504b0: cmp word ptr [rbp - 0xf0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414504cd: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450536: test dword ptr [rbp - 0x200], 0xfff
    *(bytes<0>*)<sym> = t920;

    // 0x141450559: cmp r11d, eax
    *(bytes<0>*)<sym> = t921;

    // 0x1414505a0: shr ecx, 0xb
    *(bytes<0>*)<sym> = t922;

    // 0x1414505af: mov ebx, ecx
    *(bytes<0>*)<sym> = t923;

    // 0x1414505b1: mov edx, dword ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = t893;

    // 0x1414505bb: or ecx, edx
    *(bytes<0>*)<sym> = t924;

    // 0x1414505bd: neg ecx
    *(bytes<0>*)<sym> = t925;

    // 0x1414505bf: test ecx, 0xfff
    *(bytes<0>*)<sym> = t926;

    // 0x1414505ca: mov r9d, edx
    *(bytes<0>*)<sym> = t927;

    // 0x1414505cd: cmp word ptr [rbp - 0xd8], r11w
    *(bytes<0>*)<sym> = t928;

    // 0x1414505f9: shr ebx, 0xb
    *(bytes<0>*)<sym> = t929;

    // 0x1414505fc: lea edx, [rsi + rsi]
    *(bytes<0>*)<sym> = t930;

    // 0x141450618: and r8d, eax
    *(bytes<0>*)<sym> = t931;

    // 0x14145061f: movzx eax, sil
    *(bytes<0>*)<sym> = t932;
    *(bytes<0>*)<sym> = t933;

    // 0x141450623: shl eax, 0x18
    *(bytes<0>*)<sym> = t934;

    // 0x141450626: or r8d, eax
    *(bytes<0>*)<sym> = t935;

    // 0x14145066f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v17028;

    // 0x1414506c5: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v17130;

    // 0x14145074b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v16869;

    // 0x14145079a: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x6b416d3a;

    // 0x1414507ca: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v17441;

    // 0x1414507e3: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v17458;

    // 0x1414507fc: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17475;

    // 0x141450815: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v17492;

    // 0x14145082e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v17509;

    // 0x141450847: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17526;

    // 0x141450885: mov dword ptr [rcx + rax], r8d
    *(uint8_t*)0x7fff001fec8b = t936;
    *(uint8_t*)0x7fff001fec8a = t937;
    *(uint8_t*)0x7fff001fec89 = t938;
    *(uint32_t*)0x7fff001fec88 = v16971;

    // 0x14145089f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x550a7dc7db033726;

    // 0x141450968: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v17831;

    // 0x141450979: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17676;

    // 0x1414509d6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1216cccf8dd4db6d;

    // 0x141450a13: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x1e;
    *(uint8_t*)0x7fff001fece6 = 0x82;
    *(uint8_t*)0x7fff001fece5 = 0xba;
    *(uint8_t*)0x7fff001fece4 = 0x42;
    *(uint8_t*)0x7fff001fece3 = 0x36;
    *(uint8_t*)0x7fff001fece2 = 0x1c;
    *(uint8_t*)0x7fff001fece1 = 0x9a;
    *(uint64_t*)0x7fff001fece0 = v18037;

    // 0x141450aff: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v18297;

    // 0x141450b50: cmp r13, rax
    *(bytes<0>*)<sym> = t939;

    // 0x141450b8b: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t940;
    *(uint8_t*)0x7fff001fecf6 = t941;
    *(uint8_t*)0x7fff001fecf5 = t942;
    *(uint8_t*)0x7fff001fecf4 = t943;
    *(uint8_t*)0x7fff001fecf3 = t944;
    *(uint8_t*)0x7fff001fecf2 = t945;
    *(uint8_t*)0x7fff001fecf1 = t946;
    *(uint64_t*)0x7fff001fecf0 = v18469;

    // 0x141450bbf: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18451;

    // 0x141450bcd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd3;
    *(uint8_t*)0x7fff001fedae = 0xb0;
    *(uint8_t*)0x7fff001fedad = 0xbd;
    *(uint8_t*)0x7fff001fedac = 0xe7;
    *(uint8_t*)0x7fff001fedab = 0xeb;
    *(uint8_t*)0x7fff001fedaa = 0xbe;
    *(uint8_t*)0x7fff001feda9 = 0xb8;
    *(uint64_t*)0x7fff001feda8 = v18562;

    // 0x141450c13: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18019;

    // 0x141450c28: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v18665;

    // 0x141450c36: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t947;
    *(uint8_t*)0x7fff001fee0e = t948;
    *(uint8_t*)0x7fff001fee0d = t949;
    *(uint8_t*)0x7fff001fee0c = t950;
    *(uint8_t*)0x7fff001fee0b = t951;
    *(uint8_t*)0x7fff001fee0a = t952;
    *(uint8_t*)0x7fff001fee09 = t953;
    *(uint64_t*)0x7fff001fee08 = v18695;

    // 0x141450c55: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v18735;

    // 0x141450c5c: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18757;

    // 0x141450c78: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v18792;

    // 0x141450c94: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18827;

    // 0x141450cbb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v18863;

    // 0x141450cd8: and esi, eax
    *(bytes<0>*)<sym> = t954;

    // 0x141450cda: mov dword ptr [rbp - 0x148], esi
    *(uint8_t*)0x7fff001feceb = t955;
    *(uint8_t*)0x7fff001fecea = t956;
    *(uint8_t*)0x7fff001fece9 = t957;
    *(uint32_t*)0x7fff001fece8 = v18899;

    // 0x141450ce6: and esi, eax
    *(bytes<0>*)<sym> = t954;

    // 0x141450cf7: and eax, ebx
    *(bytes<0>*)<sym> = t958;

    // 0x141450cf9: add eax, eax
    *(bytes<0>*)<sym> = t959;

    // 0x141450cfb: neg eax
    *(bytes<0>*)<sym> = t960;

    // 0x141450cfd: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t961;

    // 0x141450d01: add r10d, 0xda326
    *(bytes<0>*)<sym> = t962;

    // 0x141450d14: and r9d, r8d
    *(bytes<0>*)<sym> = t954;

    // 0x141450d17: add eax, ebx
    *(bytes<0>*)<sym> = t963;

    // 0x141450d19: and eax, r8d
    *(bytes<0>*)<sym> = t964;

    // 0x141450d1c: and r10d, r8d
    *(bytes<0>*)<sym> = t965;

    // 0x141450d2c: shr r8d, 0x16
    *(bytes<0>*)<sym> = t966;

    // 0x141450d33: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t967;
    *(uint8_t*)0x7fff001fed3e = t968;
    *(uint8_t*)0x7fff001fed3d = t969;
    *(uint8_t*)0x7fff001fed3c = t970;
    *(uint8_t*)0x7fff001fed3b = t971;
    *(uint8_t*)0x7fff001fed3a = t972;
    *(uint8_t*)0x7fff001fed39 = t973;
    *(uint64_t*)0x7fff001fed38 = v19021;

    // 0x141450d3d: cmp ecx, esi
    *(bytes<0>*)<sym> = t974;

    // 0x141450d4b: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141450d53: shr ecx, 0x15
    *(bytes<0>*)<sym> = t975;

    // 0x141450d56: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = t976;
    *(uint8_t*)0x7fff001fecfa = t977;
    *(uint8_t*)0x7fff001fecf9 = t978;
    *(uint32_t*)0x7fff001fecf8 = v19078;

    // 0x141450d5e: lea ecx, [r8 + r15]
    *(bytes<0>*)<sym> = t979;

    // 0x141450d62: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t980;
    *(uint8_t*)0x7fff001fedbe = t981;
    *(uint8_t*)0x7fff001fedbd = t982;
    *(uint8_t*)0x7fff001fedbc = t983;
    *(uint8_t*)0x7fff001fedbb = t984;
    *(uint8_t*)0x7fff001fedba = t985;
    *(uint8_t*)0x7fff001fedb9 = t986;
    *(uint64_t*)0x7fff001fedb8 = v19101;

    // 0x141450d6d: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19016;

    // 0x141450d78: cmp eax, ebx
    *(bytes<0>*)<sym> = t987;

    // 0x141450d81: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450da0: lea r11d, [rcx + rcx]
    *(bytes<0>*)<sym> = t988;

    // 0x141450da4: and r11d, 0x558
    *(bytes<0>*)<sym> = t989;

    // 0x141450dad: cmp r10d, eax
    *(bytes<0>*)<sym> = t990;

    // 0x141450db3: lea r9d, [rcx + rdi]
    *(bytes<0>*)<sym> = t991;

    // 0x141450db7: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t992;
    *(uint8_t*)0x7fff001fedde = t993;
    *(uint8_t*)0x7fff001feddd = t994;
    *(uint8_t*)0x7fff001feddc = t995;
    *(uint8_t*)0x7fff001feddb = t996;
    *(uint8_t*)0x7fff001fedda = t997;
    *(uint8_t*)0x7fff001fedd9 = t998;
    *(uint64_t*)0x7fff001fedd8 = v19223;

    // 0x141450dc0: add eax, r9d
    *(bytes<0>*)<sym> = t999;

    // 0x141450dc6: sub eax, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x141450dc8: sub eax, r11d
    *(bytes<0>*)<sym> = t1001;

    // 0x141450dda: and r15d, eax
    *(bytes<0>*)<sym> = t1002;

    // 0x141450ddd: and r9d, eax
    *(bytes<0>*)<sym> = t1003;

    // 0x141450de0: mov dword ptr [rbp - 0x20], r9d
    *(uint8_t*)0x7fff001fee13 = t1004;
    *(uint8_t*)0x7fff001fee12 = t1005;
    *(uint8_t*)0x7fff001fee11 = t1006;
    *(uint32_t*)0x7fff001fee10 = v19293;

    // 0x141450de6: cmp edx, r12d
    *(bytes<0>*)<sym> = t1007;

    // 0x141450dfe: mov dword ptr [rdx + r13], r9d
    *(uint8_t*)0x7fff001fec8b = 0x55;
    *(uint8_t*)0x7fff001fec8a = 0x46;
    *(uint8_t*)0x7fff001fec89 = 0x8c;
    *(uint32_t*)0x7fff001fec88 = 0x55468c69;

    // 0x141450e04: cmp dword ptr [rbp - 0x78], 0
    *(bytes<0>*)<sym> = t979;

    // 0x141450e0b: and edx, r8d
    *(bytes<0>*)<sym> = t1008;

    // 0x141450e0e: or edx, eax
    *(bytes<0>*)<sym> = t1009;

    // 0x141450e12: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450e27: cmp dword ptr [rbp - 0x58], 0
    *(bytes<0>*)<sym> = t991;

    // 0x141450e2e: and eax, edi
    *(bytes<0>*)<sym> = t1010;

    // 0x141450e37: cmp r15d, esi
    *(bytes<0>*)<sym> = t1011;

    // 0x141450e3e: or edi, eax
    *(bytes<0>*)<sym> = t1012;

    // 0x141450e42: or r11d, ebx
    *(bytes<0>*)<sym> = t1013;

    // 0x141450e48: and eax, ebx
    *(bytes<0>*)<sym> = t1014;

    // 0x141450e4c: cmp dword ptr [rbp - 0x20], r15d
    *(bytes<0>*)<sym> = t1015;

    // 0x141450e54: or esi, eax
    *(bytes<0>*)<sym> = t1016;

    // 0x141450e58: add edi, edx
    *(bytes<0>*)<sym> = t1017;

    // 0x141450e5a: sub edi, esi
    *(bytes<0>*)<sym> = t1018;

    // 0x141450f30: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v19763;

    // 0x141450f85: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v19871;

    // 0x141450f9a: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v19893;

    // 0x141450fa7: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450fbe: mov dword ptr [rbp - 0xc0], r15d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141450fcb: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141450fdc: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141450fe6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20013;

    // 0x141450fed: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145100b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451015: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20081;

    // 0x141451034: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v20131;

    // 0x14145104c: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451064: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145107f: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451088: cmp dword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451099: cmp dword ptr [rbp - 0x18], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414510ab: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = 0xd3;
    *(uint8_t*)0x7fff001fee46 = 0xb0;
    *(uint8_t*)0x7fff001fee45 = 0xbd;
    *(uint8_t*)0x7fff001fee44 = 0xe7;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xbe;
    *(uint8_t*)0x7fff001fee41 = 0xb8;
    *(uint64_t*)0x7fff001fee40 = v20337;

    // 0x1414510b2: mov qword ptr [r8 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t1019;
    *(uint8_t*)0x7fff001fee76 = t1020;
    *(uint8_t*)0x7fff001fee75 = t1021;
    *(uint8_t*)0x7fff001fee74 = t1022;
    *(uint8_t*)0x7fff001fee73 = t1023;
    *(uint8_t*)0x7fff001fee72 = t1024;
    *(uint8_t*)0x7fff001fee71 = t1025;
    *(uint64_t*)0x7fff001fee70 = v20350;

    // 0x1414510bd: mov qword ptr [r8 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v20363;

    // 0x1414510c8: mov qword ptr [r8 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v20376;

    // 0x1414510d3: mov qword ptr [r8 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v20389;

    // 0x1414510de: mov qword ptr [r8 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v20402;

    // 0x1414510e5: mov qword ptr [r8 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t1026;
    *(uint8_t*)0x7fff001fef2e = t1027;
    *(uint8_t*)0x7fff001fef2d = t1028;
    *(uint8_t*)0x7fff001fef2c = t1029;
    *(uint8_t*)0x7fff001fef2b = t1030;
    *(uint8_t*)0x7fff001fef2a = t1031;
    *(uint8_t*)0x7fff001fef29 = t1032;
    *(uint64_t*)0x7fff001fef28 = v19644;

    // 0x1414510ec: mov qword ptr [r8 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v19739;

    // 0x1414510fa: mov qword ptr [r8 + 0x120], rdi
    *(uint64_t*)0x7fff001fef60 = v20437;

    // 0x141451170: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20599;

    // 0x141451190: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v20636;

    // 0x1414511ac: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v20671;

    // 0x1414511dc: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v20723;

    // 0x1414511ef: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20761;

    // 0x141451233: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v20844;

    // 0x141451254: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v20923;

    // 0x1414512aa: and ecx, 0xfc42a
    *(bytes<0>*)<sym> = t1033;

    // 0x1414512b0: add ecx, ecx
    *(bytes<0>*)<sym> = t1034;

    // 0x1414512b7: add edx, 0x2fc42a
    *(bytes<0>*)<sym> = t1035;

    // 0x1414512bf: sub edx, ecx
    *(bytes<0>*)<sym> = t1036;

    // 0x1414512e7: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21181;

    // 0x1414512f5: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21213;

    // 0x1414512f9: and dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141451303: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21245;

    // 0x141451307: and dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x141451314: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21277;

    // 0x14145131b: and dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141451321: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21307;

    // 0x141451325: and eax, edi
    *(bytes<0>*)<sym> = t954;

    // 0x141451327: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = t1037;
    *(uint8_t*)0x7fff001fecb2 = t1038;
    *(uint8_t*)0x7fff001fecb1 = t1039;
    *(uint32_t*)0x7fff001fecb0 = v21325;

    // 0x141451336: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21352;

    // 0x14145133d: and ebx, edi
    *(bytes<0>*)<sym> = t954;

    // 0x14145133f: mov dword ptr [rbp - 0x188], ebx
    *(uint8_t*)0x7fff001fecab = t1040;
    *(uint8_t*)0x7fff001fecaa = t1041;
    *(uint8_t*)0x7fff001feca9 = t1042;
    *(uint32_t*)0x7fff001feca8 = v21370;

    // 0x141451345: and esi, edi
    *(bytes<0>*)<sym> = t1043;

    // 0x141451347: mov dword ptr [rbp - 0x190], esi
    *(uint8_t*)0x7fff001feca3 = t1044;
    *(uint8_t*)0x7fff001feca2 = t1045;
    *(uint8_t*)0x7fff001feca1 = t1046;
    *(uint32_t*)0x7fff001feca0 = v21385;

    // 0x141451352: and r15d, eax
    *(bytes<0>*)<sym> = t1047;

    // 0x141451355: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = t1048;
    *(uint8_t*)0x7fff001fec9e = t1049;
    *(uint8_t*)0x7fff001fec9d = t1050;
    *(uint8_t*)0x7fff001fec9c = t1051;
    *(uint8_t*)0x7fff001fec9b = t1052;
    *(uint8_t*)0x7fff001fec9a = t1053;
    *(uint8_t*)0x7fff001fec99 = t1054;
    *(uint64_t*)0x7fff001fec98 = v21403;

    // 0x14145137a: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414513a1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21526;

    // 0x1414513a5: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v21477;

    // 0x1414513b2: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414513b9: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1414513c3: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414513d3: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414513d9: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1414513de: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414513e4: mov dword ptr [rbp - 0x170], ecx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x141451410: and dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x14145141f: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451425: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14145142d: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451436: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21763;

    // 0x141451472: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451478: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14145147d: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451483: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1414514bf: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1414514cf: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414514d5: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1414514dc: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414514e2: mov dword ptr [rbp - 0x108], r14d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141451535: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14145153d: cmp dword ptr [rbp - 0xd0], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141451546: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141451560: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141451591: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v22154;

    // 0x141451612: cmp ebx, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145162d: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v22550;

    // 0x141451683: shr ecx, 0x15
    *(bytes<0>*)<sym> = t1055;

    // 0x141451686: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14145168e: lea eax, [rcx + r10*2]
    *(bytes<0>*)<sym> = t1056;

    // 0x141451692: and eax, 0x79f
    *(bytes<0>*)<sym> = t1057;

    // 0x14145169d: cmp esi, edx
    *(bytes<0>*)<sym> = t1058;

    // 0x14145169f: adc r10d, 0
    *(bytes<0>*)<sym> = t1059;

    // 0x1414516aa: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v22753;

    // 0x1414516b9: cmp esi, r9d
    *(bytes<0>*)<sym> = t1060;

    // 0x1414516bc: sbb r10d, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x1414516c6: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v22785;

    // 0x1414516ce: add r10d, 0x3cf
    *(bytes<0>*)<sym> = t1062;

    // 0x141451764: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1063;
    *(uint8_t*)0x7fff001fefb6 = t1064;
    *(uint8_t*)0x7fff001fefb5 = t1065;
    *(uint8_t*)0x7fff001fefb4 = t1066;
    *(uint8_t*)0x7fff001fefb3 = t1067;
    *(uint8_t*)0x7fff001fefb2 = t1068;
    *(uint8_t*)0x7fff001fefb1 = t1069;
    *(uint64_t*)0x7fff001fefb0 = v22928;

    // 0x1414517d7: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v23055;

    // 0x141451843: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v23166;

    // 0x141451852: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v23185;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v23310;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1070;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2644;
    *(uint8_t*)0x7fff001ff096 = v2645;
    *(uint8_t*)0x7fff001ff095 = v2646;
    *(uint8_t*)0x7fff001ff094 = v2647;
    *(uint8_t*)0x7fff001ff093 = v2648;
    *(uint8_t*)0x7fff001ff092 = v2649;
    *(uint8_t*)0x7fff001ff091 = v2650;
    *(uint8_t*)0x7fff001ff090 = v2651;
    *(uint8_t*)0x7fff001ff08f = v22937;
    *(uint8_t*)0x7fff001ff08e = v22938;
    *(uint8_t*)0x7fff001ff08d = v22939;
    *(uint8_t*)0x7fff001ff08c = v22940;
    *(uint8_t*)0x7fff001ff08b = v22941;
    *(uint8_t*)0x7fff001ff08a = v22942;
    *(uint8_t*)0x7fff001ff089 = v22943;
    *(uint128_t*)0x7fff001ff088 = v23396;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1071;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2494;
    *(uint8_t*)0x7fff001ff026 = v2495;
    *(uint8_t*)0x7fff001ff025 = v2496;
    *(uint8_t*)0x7fff001ff024 = v2497;
    *(uint8_t*)0x7fff001ff023 = v2498;
    *(uint8_t*)0x7fff001ff022 = v2499;
    *(uint8_t*)0x7fff001ff021 = v2500;
    *(uint8_t*)0x7fff001ff020 = v2501;
    *(uint8_t*)0x7fff001ff01f = v2483;
    *(uint8_t*)0x7fff001ff01e = v2484;
    *(uint8_t*)0x7fff001ff01d = v2485;
    *(uint8_t*)0x7fff001ff01c = v2486;
    *(uint8_t*)0x7fff001ff01b = v2487;
    *(uint8_t*)0x7fff001ff01a = v2488;
    *(uint8_t*)0x7fff001ff019 = v2489;
    *(uint128_t*)0x7fff001ff018 = v23607;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1072;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2472;
    *(uint8_t*)0x7fff001ff016 = v2473;
    *(uint8_t*)0x7fff001ff015 = v2474;
    *(uint8_t*)0x7fff001ff014 = v2475;
    *(uint8_t*)0x7fff001ff013 = v2476;
    *(uint8_t*)0x7fff001ff012 = v2477;
    *(uint8_t*)0x7fff001ff011 = v2478;
    *(uint8_t*)0x7fff001ff010 = v2479;
    *(uint8_t*)0x7fff001ff00f = v20427;
    *(uint8_t*)0x7fff001ff00e = v20428;
    *(uint8_t*)0x7fff001ff00d = v20429;
    *(uint8_t*)0x7fff001ff00c = v20430;
    *(uint8_t*)0x7fff001ff00b = v20431;
    *(uint8_t*)0x7fff001ff00a = v20432;
    *(uint8_t*)0x7fff001ff009 = v20433;
    *(uint128_t*)0x7fff001ff008 = v23638;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1073;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v20416;
    *(uint8_t*)0x7fff001ff006 = v20417;
    *(uint8_t*)0x7fff001ff005 = v20418;
    *(uint8_t*)0x7fff001ff004 = v20419;
    *(uint8_t*)0x7fff001ff003 = v20420;
    *(uint8_t*)0x7fff001ff002 = v20421;
    *(uint8_t*)0x7fff001ff001 = v20422;
    *(uint8_t*)0x7fff001ff000 = v20423;
    *(uint8_t*)0x7fff001fefff = v2431;
    *(uint8_t*)0x7fff001feffe = v2432;
    *(uint8_t*)0x7fff001feffd = v2433;
    *(uint8_t*)0x7fff001feffc = v2434;
    *(uint8_t*)0x7fff001feffb = v2435;
    *(uint8_t*)0x7fff001feffa = v2436;
    *(uint8_t*)0x7fff001feff9 = v2437;
    *(uint128_t*)0x7fff001feff8 = v23669;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint128_t*)0x7fff001fefd8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x2;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1074;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2143;
    *(uint8_t*)0x7fff001fef56 = v2144;
    *(uint8_t*)0x7fff001fef55 = v2145;
    *(uint8_t*)0x7fff001fef54 = v2146;
    *(uint8_t*)0x7fff001fef53 = v2147;
    *(uint8_t*)0x7fff001fef52 = v2148;
    *(uint8_t*)0x7fff001fef51 = v2149;
    *(uint8_t*)0x7fff001fef4f = v20353;
    *(uint8_t*)0x7fff001fef4e = v20354;
    *(uint8_t*)0x7fff001fef4d = v20355;
    *(uint8_t*)0x7fff001fef4c = v20356;
    *(uint8_t*)0x7fff001fef4b = v20357;
    *(uint8_t*)0x7fff001fef4a = v20358;
    *(uint8_t*)0x7fff001fef49 = v20359;
    *(uint128_t*)0x7fff001fef48 = v24000;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1075;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5876;
    *(uint8_t*)0x7fff001fef26 = v5877;
    *(uint8_t*)0x7fff001fef25 = v5878;
    *(uint8_t*)0x7fff001fef24 = v5879;
    *(uint8_t*)0x7fff001fef23 = v5880;
    *(uint8_t*)0x7fff001fef22 = v5881;
    *(uint8_t*)0x7fff001fef21 = v5882;
    *(uint8_t*)0x7fff001fef20 = v5883;
    *(uint8_t*)0x7fff001fef1f = v20340;
    *(uint8_t*)0x7fff001fef1e = v20341;
    *(uint8_t*)0x7fff001fef1d = v20342;
    *(uint8_t*)0x7fff001fef1c = v20343;
    *(uint8_t*)0x7fff001fef1b = v20344;
    *(uint8_t*)0x7fff001fef1a = v20345;
    *(uint8_t*)0x7fff001fef19 = v20346;
    *(uint128_t*)0x7fff001fef18 = v24091;

    // 0x1428bb6fc: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef1f = 0xa1;
    *(uint8_t*)0x7fff001fef1e = 0x83;
    *(uint8_t*)0x7fff001fef1d = 0x85;
    *(uint8_t*)0x7fff001fef1c = 0x27;
    *(uint8_t*)0x7fff001fef1b = 0x21;
    *(uint8_t*)0x7fff001fef1a = 0x69;
    *(uint8_t*)0x7fff001fef19 = 0x70;
    *(uint64_t*)0x7fff001fef18 = v24146;

    // 0x1428bb70d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0bf = 0xbe;
    *(uint8_t*)0x7fff001ff0be = 0xbd;
    *(uint8_t*)0x7fff001ff0bd = 0x8d;
    *(uint8_t*)0x7fff001ff0bc = 0x7a;
    *(uint8_t*)0x7fff001ff0bb = 0x27;
    *(uint8_t*)0x7fff001ff0ba = 0x5b;
    *(uint8_t*)0x7fff001ff0b9 = 0x4b;
    *(uint64_t*)0x7fff001ff0b8 = v24167;

    // 0x1405d1441: push rbp
    *(uint8_t*)0x7fff001fef07 = t1076;
    *(uint8_t*)0x7fff001fef06 = t1077;
    *(uint8_t*)0x7fff001fef05 = t1078;
    *(uint8_t*)0x7fff001fef04 = t1079;
    *(uint8_t*)0x7fff001fef03 = t1080;
    *(uint8_t*)0x7fff001fef02 = t1081;
    *(uint8_t*)0x7fff001fef01 = t1082;
    *(uint64_t*)0x7fff001fef00 = v23306;

    // 0x1405d1454: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x7f;
    *(uint8_t*)0x7fff001feea4 = 0xff;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x1f;
    *(uint8_t*)0x7fff001feea1 = 0xf0;
    *(uint64_t*)0x7fff001feea0 = v24228;

    // 0x1405d1481: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2a18a2067a4338c8;

    // 0x1405d14b4: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fedbf = 0x5d;
    *(uint8_t*)0x7fff001fedbe = 0xc0;
    *(uint8_t*)0x7fff001fedbd = 0x35;
    *(uint8_t*)0x7fff001fedbc = 0x63;
    *(uint8_t*)0x7fff001fedbb = 0x5;
    *(uint8_t*)0x7fff001fedba = 0x64;
    *(uint8_t*)0x7fff001fedb9 = 0xd4;
    *(uint64_t*)0x7fff001fedb8 = v24319;

    // 0x1405d14c8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee9f = 0x94;
    *(uint8_t*)0x7fff001fee9e = 0x12;
    *(uint8_t*)0x7fff001fee9d = 0x3b;
    *(uint8_t*)0x7fff001fee9c = 0xc5;
    *(uint8_t*)0x7fff001fee9b = 0x9b;
    *(uint8_t*)0x7fff001fee9a = 0x7d;
    *(uint8_t*)0x7fff001fee99 = 0x66;
    *(uint64_t*)0x7fff001fee98 = v24340;

    // 0x1405d14d9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fedc7 = 0x24;
    *(uint8_t*)0x7fff001fedc6 = 0x59;
    *(uint8_t*)0x7fff001fedc5 = 0x1d;
    *(uint8_t*)0x7fff001fedc4 = 0xf7;
    *(uint8_t*)0x7fff001fedc3 = 0x7d;
    *(uint8_t*)0x7fff001fedc2 = 0xc0;
    *(uint8_t*)0x7fff001fedc1 = 0x95;
    *(uint64_t*)0x7fff001fedc0 = v24360;

    // 0x1405d14ed: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feef7 = 0x5;
    *(uint8_t*)0x7fff001feef6 = 0x88;
    *(uint8_t*)0x7fff001feef5 = 0x1e;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x64;
    *(uint8_t*)0x7fff001feef2 = 0x81;
    *(uint8_t*)0x7fff001feef1 = 0x28;
    *(uint64_t*)0x7fff001feef0 = v24381;

    // 0x1405d14fe: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee7f = 0xf8;
    *(uint8_t*)0x7fff001fee7e = 0x9b;
    *(uint8_t*)0x7fff001fee7d = 0x1a;
    *(uint8_t*)0x7fff001fee7c = 0x9;
    *(uint8_t*)0x7fff001fee7b = 0x7d;
    *(uint8_t*)0x7fff001fee7a = 0xbf;
    *(uint8_t*)0x7fff001fee79 = 0x74;
    *(uint64_t*)0x7fff001fee78 = v24401;

    // 0x1405d1511: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xdca3b9b2932ce162;

    // 0x1405d1517: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v24437;
```
