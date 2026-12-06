# Devirtualized pseudocode — chain bdll_1803dc1a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dc1a0` |
| seed | `0xd8128b56aaa64654` |
| insns_emulated | `4000` |
| expected_insns | `1086` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681503` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1986 |
| raw mem_writes | 5393 |
| stmts after lifting | 3835 |
| constant-only writes before fold | 1850 |
| constant-only writes after fold  | 1850 |
| byte-stores coalesced | 185 |
| stmts killed by DCE | 1384 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681505
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = zext<?>(v4208)
    t3 = zext<?>(v4211)
    t4 = (v4219 >> 0x19)
    t5 = concat(0x0, ((v4239 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v4247)
    t7 = (v4256 << 0x19)
    t8 = (v4212 | v4258)
    t9 = (v4272 >> 0x32)
   t10 = concat(0x0, ((v4293 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v4297)
   t12 = zext<?>(v4305)
   t13 = (v4314 & v4265)
   t14 = (v4306 << 0x32)
   t15 = (v4316 | v4323)
   t16 = zext<?>(v4339)
   t17 = zext<?>(v4342)
   t18 = zext<?>(v4350)
   t19 = (v4358 >> 0x1f)
   t20 = zext<?>(v4367)
   t21 = zext<?>(v4370)
   t22 = zext<?>(v4386)
   t23 = zext<?>(v4395)
   t24 = (v4387 << 0x1f)
   t25 = (v4351 | v4403)
   t26 = (v4417 >> 0x3e)
   t27 = concat(extract<63:8>(v4419), (extract<7:0>(v4419) + zext<?>(v4428)))
   t28 = (v4442 & v4410)
   t29 = zext<?>(v4452)
   t30 = (v4453 << 0x3e)
   t31 = (v4444 | v4455)
   t32 = (v4471 + v4489)
   t33 = -(v4491)
   t34 = (v4499 + v2782)
   t35 = (v4507 + 0xfffffffffffffed8)
   t36 = (v4523 + v4515)
   t37 = (v4566 * v4604)
   t38 = (0xfff + v4606)
   t39 = (v4610 >> 0x3f)
   t40 = (v4585 + v4604)
   t41 = (v4619 >> 0x3f)
   t42 = zext<?>(v4628)
   t43 = concat(extract<63:8>(v4629), (extract<7:0>(v4621) & extract<7:0>(v4612)))
   t44 = concat(extract<63:8>(v4629), ((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612)))
   t45 = (v4647 ^ v4645)
   t46 = (v4649 * v4645)
   t47 = (v4660 >> 0x3c)
   t48 = (v4669 >> 0x20)
   t49 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t50 = (v4687 ^ v4685)
   t51 = (v4689 * v4685)
   t52 = (v4700 >> 0x3c)
   t53 = (v4709 >> 0x20)
   t54 = (v4711 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
   t55 = (v4678 ^ v4656)
   t56 = (v4725 * v4645)
   t57 = (v4718 ^ v4696)
   t58 = (v4736 * v4685)
   t59 = (v4743 ^ v4732)
   t60 = (v4754 ^ v4747)
   t61 = (v4765 ^ v4763)
   t62 = (v4767 * v4763)
   t63 = (v4778 >> 0x3c)
   t64 = (v4787 >> 0x20)
   t65 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t66 = (v4796 ^ v4774)
   t67 = (v4803 * v4763)
   t68 = (v4810 ^ v4732)
   t69 = (v4821 ^ v4814)
   t70 = (v4832 ^ v4830)
   t71 = (v4834 * v4830)
   t72 = (v4845 >> 0x3c)
   t73 = (v4854 >> 0x20)
   t74 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
   t75 = (v4823 | v4756)
   t76 = (v4863 ^ v4841)
   t77 = (v4877 * v4830)
   t78 = (v4884 ^ v4732)
   t79 = (v4895 ^ v4888)
   t80 = (v4462 - v4330)
   t81 = (v4897 | v4870)
   t82 = concat(extract<63:8>(v4629), ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))
   t83 = concat(extract<63:8>(v4756), ((v4921 == 0) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v4756), (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612)))))
   t85 = concat(0x1ff0, (0xe6 ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))))
   t86 = concat(0x1ff0, ((0xe6 ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & extract<7:0>(v4621)))
   t87 = zext<?>(v4952)
   t88 = (v4966 + v4606)
   t89 = (v4974 >> 0x3f)
   t90 = (v4989 >> 0x3f)
   t91 = (v4604 ^ v4998)
   t92 = (v5002 * v4998)
   t93 = (v5013 >> 0x3c)
   t94 = (v5022 >> 0x20)
   t95 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
   t96 = zext<?>(v5038)
   t97 = concat(extract<63:8>(v5039), (extract<7:0>(v4991) & extract<7:0>(v4982)))
   t98 = concat(extract<63:8>(v5039), ((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982)))
   t99 = (v5031 ^ v5009)
  t100 = (v5055 * v4998)
  t101 = (v5068 ^ v5066)
  t102 = (v5070 * v5066)
  t103 = (v5081 >> 0x3c)
  t104 = (v5090 >> 0x20)
  t105 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
  t106 = (v5099 ^ v5077)
  t107 = (v5106 * v5066)
  t108 = (v5113 ^ v5062)
  t109 = (v5126 ^ v5124)
  t110 = (v5128 * v5124)
  t111 = (v5139 >> 0x3c)
  t112 = (v5148 >> 0x20)
  t113 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
  t114 = (v5164 ^ v5117)
  t115 = (v5157 ^ v5135)
  t116 = (v5173 * v5124)
  t117 = (v5180 ^ v5062)
  t118 = (v5191 ^ v5184)
  t119 = (v5193 | v5166)
  t120 = (v5209 ^ v5207)
  t121 = (v5211 * v5207)
  t122 = (v5222 >> 0x3c)
  t123 = (v5231 >> 0x20)
  t124 = (v5233 >> (zext<64>(extract<7:0>(v5224)) & 0x3f))
  t125 = (v5240 ^ v5218)
  t126 = (v5247 * v5207)
  t127 = (v5254 ^ v5062)
  t128 = (v5265 ^ v5258)
  t129 = concat(extract<63:8>(v4953), (((0xe6 ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & extract<7:0>(v4621)) ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))))
  t130 = (v5267 | v5200)
  t131 = concat(extract<63:8>(v5039), ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))
  t132 = concat(extract<63:8>(v5285), ((v5290 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v5285), (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982)))))
  t134 = concat(0x7fff001ff0, (0xe6 ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))))
  t135 = concat(0x7fff001ff0, ((0xe6 ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & extract<7:0>(v4991)))
  t136 = concat(0x7fff001ff0, (((0xe6 ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & extract<7:0>(v4991)) ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))))
  t137 = concat(0x7fff001ff0, ((((0xe6 ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & extract<7:0>(v4991)) ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) | (((0xe6 ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & extract<7:0>(v4621)) ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612)))))))
  t138 = zext<?>(v5336)
  t139 = (v5337 * v4525)
  t140 = (v5343 - v4330)
  t141 = (v5345 + v4471)
  t142 = (v4912 + v4330)
  t143 = (v5353 - v4912)
  t144 = (v5371 + v5363)
  t145 = (v5373 + v5339)
  t146 = concat(0x0, (((0xe6 ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & extract<7:0>(v4621)) ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))))
  t147 = concat(0x0, ((((0xe6 ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & extract<7:0>(v4621)) ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & 0x1))
  t148 = concat(0x35125c557488a3, (((0xe6 ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & extract<7:0>(v4991)) ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))))
  t149 = concat(0x35125c557488a3, ((((0xe6 ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & extract<7:0>(v4991)) ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & 0x1))
  t150 = zext<?>(v6672)
  t151 = (v6675 | v6673)
  t152 = (v6720 * v6677)
  t153 = (v6710 + v6728)
  t154 = (v6740 - v6732)
  t155 = (v6766 + v6728)
  t156 = (v6782 + v6774)
  t157 = zext<?>(v6793)
  t158 = (v6742 * v6794)
  t159 = (v6784 + v6807)
  t160 = (v6832 - v6834)
  t161 = (v6844 + v6834)
  t162 = (v6856 - v6848)
  t163 = -(v6848)
  t164 = zext<?>(v7016)
  t165 = (v7017 - v6848)
  t166 = (v7044 - v7032)
  t167 = (v7052 + v6848)
  t168 = (v7070 - v7052)
  t169 = (v7060 * v6684)
  t170 = (v7068 + v7080)
  t171 = (v7072 - v7080)
  t172 = (v7092 * v7100)
  t173 = (v7102 + v7084)
  t174 = (v7149 ^ v7176)
  t175 = -(v7185)
  t176 = -(v7178)
  t177 = (v7211 - v7207)
  t178 = (v7221 + v7213)
  t179 = (v7176 ^ v7168)
  t180 = (v7231 + v7213)
  t181 = (v7207 + v7178)
  t182 = (v7270 * v6677)
  t183 = (v7262 + v7288)
  t184 = (v7286 - v7288)
  t185 = (v7300 * v7100)
  t186 = (v7308 + v7292)
  t187 = (v7420 - v7412)
  t188 = (v7463 + v7442)
  t189 = (v7473 + v7442)
  t190 = (v7516 + v7524)
  t191 = (v7538 - v7534)
  t192 = (v7450 + v7546)
  t193 = (v7570 - v7546)
  t194 = (v7554 * v7580)
  t195 = (v7562 + v7582)
  t196 = (v7572 - v7582)
  t197 = (v7594 * v7602)
  t198 = (v7604 + v7586)
  t199 = (v7631 - v7178)
  t200 = (v7187 - v7650)
  t201 = (v7650 + v7692)
  t202 = (v7629 >> 0x9)
  t203 = (v7682 + v7704)
  t204 = (v7711 - v7692)
  t205 = (v7178 + v7696)
  t206 = (v7633 - v7696)
  t207 = (v7719 * v7580)
  t208 = (v7727 + v7745)
  t209 = (v7735 - v7745)
  t210 = (v7757 * v7602)
  t211 = (v7767 + v7749)
  t212 = (v7792 - v7794)
  t213 = (v7806 + v7794)
  t214 = (v7818 - v7810)
  t215 = -(v7810)
  t216 = (v7704 - v7810)
  t217 = (v7864 - v7852)
  t218 = (v7810 + v7872)
  t219 = (v7820 - v7872)
  t220 = (v7880 * v7743)
  t221 = (v7888 + v7904)
  t222 = (v7896 - v7904)
  t223 = (v7916 * v7765)
  t224 = (v7924 + v7908)
  t225 = (v7743 | v7765)
  t226 = (v6646 | v7957)
  t227 = (v7949 * v7964)
  t228 = (v7971 + v7947)
  t229 = (v8111 * v8068)
  t230 = (v7454 + v3139)
  t231 = (v8122 + v8130)
  t232 = (v8132 + v8118)
  t233 = (v8163 * v7765)
  t234 = (v8175 + v8171)
  t235 = (v8255 * v6677)
  t236 = (v8245 - v8263)
  t237 = (v8275 + v8267)
  t238 = (v8277 * v7765)
  t239 = (v8289 + v8263)
  t240 = (v8297 + v8285)
  t241 = (v8313 + v8305)
  t242 = (v8315 + v6811)
  t243 = (v8381 ^ v8379)
  t244 = concat(0x0, (((~(v8401) & ~(v8405)) == 1) ? 0x1 : 0x0))
  t245 = (v8435 ^ v8379)
  t246 = (v8437 - v8383)
  t247 = (v8452 + v8444)
  t248 = (v8454 * v8409)
  t249 = concat(0x0, (((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0))
  t250 = (v8521 - v8383)
  t251 = (v8523 - v8462)
  t252 = (v8539 + v8531)
  t253 = (v8383 + v8498)
  t254 = (v8562 + v8462)
  t255 = (v8541 * v8485)
  t256 = (v8583 + v8604)
  t257 = (v8616 ^ v7975)
  t258 = (v8946 ^ v8379)
  t259 = (v8978 - v8961)
  t260 = (v9094 ^ v8948)
  t261 = (v8980 + v8970)
  t262 = (v8970 - v9096)
  t263 = (v9135 + v9127)
  t264 = zext<?>(v9577)
  t265 = concat(extract<63:8>(v9578), (extract<7:0>(v9575) ^ 0x1))
  t266 = zext<?>(v9587)
  t267 = concat(extract<63:8>(v9588), ((extract<7:0>(v9575) ^ 0x1) ^ 0x1))
  t268 = concat(extract<63:8>(v9588), 0x0)
  t269 = (v8961 + v9604)
  t270 = (v9614 - v9606)
  t271 = (v9624 + v9616)
  t272 = concat(extract<63:8>(v9588), 0x1)
  t273 = (v9626 + v9654)
  t274 = (v8980 + v8502)
  t275 = (v9666 - v9604)
  t276 = (v9658 * v8407)
  t277 = (v9674 - v9682)
  t278 = (v9606 + v9694)
  t279 = (v9696 + v9682)
  t280 = (v9686 * v8483)
  t281 = (v9704 + v9712)
  t282 = concat(extract<63:8>(v9578), ((extract<7:0>(v9575) ^ 0x1) ^ 0x1))
  t283 = concat(extract<63:8>(v9578), 0x0)
  t284 = concat(extract<63:8>(v9578), 0x1)
  t285 = (v10421 & v10423)
  t286 = (0x8 + v10419)
  t287 = (v10432 & v10423)
  t288 = (v10441 >> 0x23)
  t289 = zext<?>(v10458)
  t290 = (v10459 << 0x23)
  t291 = (v10434 - v10467)
  t292 = (v10482 + v10475)
  t293 = (v10490 * v10498)
  t294 = zext<?>(v10504)
  t295 = zext<?>(v10507)
  t296 = (v10515 >> 0x1d)
  t297 = concat(0x0, ((v10535 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v10543)
  t299 = (v10552 << 0x1d)
  t300 = (v10508 | v10554)
  t301 = (v10568 >> 0x3a)
  t302 = concat(0xbd60b1b1b7bca8, ((v10582 == 1) ? 0x1 : 0x0))
  t303 = concat(0x0, (((v10535 == 1) ? 0x1 : 0x0) & ((v10582 == 1) ? 0x1 : 0x0)))
  t304 = concat(0x0, ((((v10535 == 1) ? 0x1 : 0x0) & ((v10582 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10570)))
  t305 = (v10601 & v10561)
  t306 = zext<?>(v10611)
  t307 = (v10612 << 0x3a)
  t308 = (v10603 - v10467)
  t309 = (v10621 + v10614)
  t310 = (v10629 - v10500)
  t311 = (v10500 + v10467)
  t312 = (v10637 * v10653)
  t313 = (v10684 ^ v10686)
  t314 = (v10688 + v10676)
  t315 = (v10703 + v10695)
  t316 = (v10713 ^ v10686)
  t317 = (v10715 + v10676)
  t318 = (v10705 * v10498)
  t319 = (v10674 + v10730)
  t320 = (v10722 - v10730)
  t321 = (v10761 + v10753)
  t322 = (v10771 ^ v10686)
  t323 = (v10820 + v10773)
  t324 = (v10763 * v10653)
  t325 = (v11076 * v10653)
  t326 = zext<?>(v11122)
  t327 = concat(0x0, (0x1 & (((~(v8401) & ~(v8405)) == 1) ? 0x1 : 0x0)))
  t328 = zext<?>(v11153)
  t329 = (v11154 | v11123)
  t330 = (v11112 * v11167)
  t331 = concat(extract<63:8>(v11059), 0x0)
  t332 = (v11106 + v11185)
  t333 = (v11348 - v11355)
  t334 = (v11365 + v11357)
  t335 = (v11419 - v11355)
  t336 = zext<?>(v11584)
  t337 = concat(extract<63:8>(v11585), ((((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0) & v8958))
  t338 = zext<?>(v11595)
  t339 = (v11429 * v11596)
  t340 = concat(extract<63:8>(v11585), 0x0)
  t341 = (v11766 - v11355)
  t342 = (v11781 - v11609)
  t343 = (v11797 + v11789)
  t344 = (v11106 + v8366)
  t345 = (v11807 + v11185)
  t346 = (v11823 + v11609)
  t347 = (v11839 + v11831)
  t348 = (v12422 - v12416)
  t349 = (v12430 * v12438)
  t350 = (v12412 - v12416)
  t351 = (v12444 - v12440)
  t352 = (v12462 - v12416)
  t353 = (v12500 - v12440)
  t354 = (v12486 + v12440)
  t355 = (v12508 * v12532)
  t356 = (v12524 + v12539)
  t357 = (v12579 - v12577)
  t358 = (v12577 + v12593)
  t359 = (v12605 - v12597)
  t360 = (v12607 * v12438)
  t361 = (v12593 + v12615)
  t362 = (v12581 - v12619)
  t363 = -(v12597)
  t364 = (v12651 - v12615)
  t365 = (v12615 + v12597)
  t366 = (v12659 * v12532)
  t367 = (v12675 + v12683)
  t368 = -(v12819)
  t369 = (v12833 * v11123)
  t370 = (v12855 + v12847)
  t371 = (v12857 - v12819)
  t372 = (v12867 - v12841)
  t373 = (v12883 + v12875)
  t374 = (v12885 * v11154)
  t375 = (v12897 ^ v12899)
  t376 = (v12901 + v12865)
  t377 = (v12908 - v12819)
  t378 = (v12819 + v12841)
  t379 = (v12916 - v12841)
  t380 = (v12934 - v12924)
  t381 = (v12936 - v12893)
  t382 = (v12926 - v12893)
  t383 = (v12974 + v12964)
  t384 = (v12984 + v12893)
  t385 = (v12976 * v12532)
  t386 = concat(extract<63:8>(v13012), (extract<7:0>(v13012) ^ 0x9f))
  t387 = concat(extract<63:8>(v13012), ((extract<7:0>(v13012) ^ 0x9f) + 0xa1))
  t388 = (v13000 + v13008)
  t389 = (v13128 - v13122)
  t390 = (v13136 * v13144)
  t391 = (v13100 - v13122)
  t392 = (v13150 - v13146)
  t393 = (v13168 - v13122)
  t394 = (v13206 - v13146)
  t395 = (v13192 + v13146)
  t396 = (v13214 * v13238)
  t397 = (v13230 + v13240)
  t398 = (v13265 - v13263)
  t399 = (v13267 * v13238)
  t400 = (v13275 + v13263)
  t401 = (v13365 + v8366)
  t402 = (v13367 + v10894)
  t403 = (v13404 * v13144)
  t404 = (v13118 - v13412)
  t405 = (v13424 + v13416)
  t406 = (v13446 + v13438)
  t407 = (v13448 * v11596)
  t408 = (v13438 - v13456)
  t409 = (v13468 + v13460)
  t410 = (v13412 + v13394)
  t411 = (v13490 + v13456)
  t412 = (v13506 + v11866)
  t413 = (v13522 + v13514)
  t414 = (v13752 * v13750)
  t415 = (v13758 >> 0x20)
  t416 = (v13767 >> 0x3c)
  t417 = (v13760 >> (zext<64>(extract<7:0>(v13769)) & 0x3f))
  t418 = (v13754 ^ v13776)
  t419 = (v13814 * v13750)
  t420 = (v13821 ^ v13588)
  t421 = (v13876 * v13825)
  t422 = (v13882 ^ v13878)
  t423 = zext<?>(v13904)
  t424 = (v13914 * v13825)
  t425 = (v13920 ^ v13916)
  t426 = (((v13948 | v13952) == 1) ? v13866 : v13938)
  t427 = (((~(v13969) & ~(v13973)) == 1) ? v13922 : v13965)
  t428 = (v13977 * v13825)
  t429 = (v13983 ^ v13588)
  t430 = (v13996 ^ v13979)
  t431 = (v14010 * v13825)
  t432 = (v14016 - v14012)
  t433 = extract<63:56>(v2059)
  t434 = extract<55:48>(v2059)
  t435 = extract<47:40>(v2059)
  t436 = extract<39:32>(v2059)
  t437 = extract<31:24>(v2059)
  t438 = extract<23:16>(v2059)
  t439 = extract<15:8>(v2059)
  t440 = extract<63:56>(v2050)
  t441 = extract<55:48>(v2050)
  t442 = extract<47:40>(v2050)
  t443 = extract<39:32>(v2050)
  t444 = extract<31:24>(v2050)
  t445 = extract<23:16>(v2050)
  t446 = extract<15:8>(v2050)
  t447 = extract<63:56>(v2056)
  t448 = extract<55:48>(v2056)
  t449 = extract<47:40>(v2056)
  t450 = extract<39:32>(v2056)
  t451 = extract<31:24>(v2056)
  t452 = extract<23:16>(v2056)
  t453 = extract<15:8>(v2056)
  t454 = extract<63:56>(v2048)
  t455 = extract<55:48>(v2048)
  t456 = extract<47:40>(v2048)
  t457 = extract<39:32>(v2048)
  t458 = extract<31:24>(v2048)
  t459 = extract<23:16>(v2048)
  t460 = extract<15:8>(v2048)
  t461 = extract<63:56>(v2049)
  t462 = extract<55:48>(v2049)
  t463 = extract<47:40>(v2049)
  t464 = extract<39:32>(v2049)
  t465 = extract<31:24>(v2049)
  t466 = extract<23:16>(v2049)
  t467 = extract<15:8>(v2049)
  t468 = extract<63:56>(v2055)
  t469 = extract<55:48>(v2055)
  t470 = extract<47:40>(v2055)
  t471 = extract<39:32>(v2055)
  t472 = extract<31:24>(v2055)
  t473 = extract<23:16>(v2055)
  t474 = extract<15:8>(v2055)
  t475 = extract<63:56>(v2054)
  t476 = extract<55:48>(v2054)
  t477 = extract<47:40>(v2054)
  t478 = extract<39:32>(v2054)
  t479 = extract<31:24>(v2054)
  t480 = extract<23:16>(v2054)
  t481 = extract<15:8>(v2054)
  t482 = extract<63:56>(v2051)
  t483 = extract<55:48>(v2051)
  t484 = extract<47:40>(v2051)
  t485 = extract<39:32>(v2051)
  t486 = extract<31:24>(v2051)
  t487 = extract<23:16>(v2051)
  t488 = extract<15:8>(v2051)
  t489 = extract<63:56>(v2247)
  t490 = extract<55:48>(v2247)
  t491 = extract<47:40>(v2247)
  t492 = extract<39:32>(v2247)
  t493 = extract<31:24>(v2247)
  t494 = extract<23:16>(v2247)
  t495 = extract<15:8>(v2247)
  t496 = extract<63:56>(v2058)
  t497 = extract<55:48>(v2058)
  t498 = extract<47:40>(v2058)
  t499 = extract<39:32>(v2058)
  t500 = extract<31:24>(v2058)
  t501 = extract<23:16>(v2058)
  t502 = extract<15:8>(v2058)
  t503 = extract<63:56>(v2053)
  t504 = extract<55:48>(v2053)
  t505 = extract<47:40>(v2053)
  t506 = extract<39:32>(v2053)
  t507 = extract<31:24>(v2053)
  t508 = extract<23:16>(v2053)
  t509 = extract<15:8>(v2053)
  t510 = extract<63:56>(v2057)
  t511 = extract<55:48>(v2057)
  t512 = extract<47:40>(v2057)
  t513 = extract<39:32>(v2057)
  t514 = extract<31:24>(v2057)
  t515 = extract<23:16>(v2057)
  t516 = extract<15:8>(v2057)
  t517 = extract<63:56>(v2807)
  t518 = extract<55:48>(v2807)
  t519 = extract<47:40>(v2807)
  t520 = extract<39:32>(v2807)
  t521 = extract<31:24>(v2807)
  t522 = extract<23:16>(v2807)
  t523 = extract<15:8>(v2807)
  t524 = extract<63:56>(v2820)
  t525 = extract<55:48>(v2820)
  t526 = extract<47:40>(v2820)
  t527 = extract<39:32>(v2820)
  t528 = extract<31:24>(v2820)
  t529 = extract<23:16>(v2820)
  t530 = extract<15:8>(v2820)
  t531 = extract<63:56>(v2833)
  t532 = extract<55:48>(v2833)
  t533 = extract<47:40>(v2833)
  t534 = extract<39:32>(v2833)
  t535 = extract<31:24>(v2833)
  t536 = extract<23:16>(v2833)
  t537 = extract<15:8>(v2833)
  t538 = extract<63:56>(v3022)
  t539 = extract<55:48>(v3022)
  t540 = extract<47:40>(v3022)
  t541 = extract<39:32>(v3022)
  t542 = extract<31:24>(v3022)
  t543 = extract<23:16>(v3022)
  t544 = extract<15:8>(v3022)
  t545 = extract<63:56>(v3035)
  t546 = extract<55:48>(v3035)
  t547 = extract<47:40>(v3035)
  t548 = extract<39:32>(v3035)
  t549 = extract<31:24>(v3035)
  t550 = extract<23:16>(v3035)
  t551 = extract<15:8>(v3035)
  t552 = extract<63:56>(v3048)
  t553 = extract<55:48>(v3048)
  t554 = extract<47:40>(v3048)
  t555 = extract<39:32>(v3048)
  t556 = extract<31:24>(v3048)
  t557 = extract<23:16>(v3048)
  t558 = extract<15:8>(v3048)
  t559 = extract<63:56>(v3061)
  t560 = extract<55:48>(v3061)
  t561 = extract<47:40>(v3061)
  t562 = extract<39:32>(v3061)
  t563 = extract<31:24>(v3061)
  t564 = extract<23:16>(v3061)
  t565 = extract<15:8>(v3061)
  t566 = extract<63:56>(v3074)
  t567 = extract<55:48>(v3074)
  t568 = extract<47:40>(v3074)
  t569 = extract<39:32>(v3074)
  t570 = extract<31:24>(v3074)
  t571 = extract<23:16>(v3074)
  t572 = extract<15:8>(v3074)
  t573 = extract<63:56>(v3100)
  t574 = extract<55:48>(v3100)
  t575 = extract<47:40>(v3100)
  t576 = extract<39:32>(v3100)
  t577 = extract<31:24>(v3100)
  t578 = extract<23:16>(v3100)
  t579 = extract<15:8>(v3100)
  t580 = extract<63:56>(v3113)
  t581 = extract<55:48>(v3113)
  t582 = extract<47:40>(v3113)
  t583 = extract<39:32>(v3113)
  t584 = extract<31:24>(v3113)
  t585 = extract<23:16>(v3113)
  t586 = extract<15:8>(v3113)
  t587 = extract<63:56>(v3139)
  t588 = extract<55:48>(v3139)
  t589 = extract<47:40>(v3139)
  t590 = extract<39:32>(v3139)
  t591 = extract<31:24>(v3139)
  t592 = extract<23:16>(v3139)
  t593 = extract<15:8>(v3139)
  t594 = extract<31:0>((0x8 + v4206))
  t595 = (0x1ffffff & v4208)
  t596 = (v4211 - 0x8)
  t597 = (extract<31:0>(v4223) + extract<31:0>(v4245))
  t598 = (v4247 & 0x1ffffff)
  t599 = (extract<31:0>(v4295) & extract<31:0>(v4245))
  t600 = (v4297 + extract<31:0>(v4274))
  t601 = extract<31:0>(v4221)
  t602 = (v4339 & 0x7fffffff)
  t603 = (v4208 & 0x7fffffff)
  t604 = extract<31:0>(v4360)
  t605 = (v4367 & 0x7fffffff)
  t606 = (v4350 - v4342)
  t607 = (extract<31:0>(v4360) + zext<?>(v4380))
  t608 = (0x7fffffff & v4386)
  t609 = (v4395 - v4370)
  t610 = (extract<7:0>(v4419) + zext<?>(v4428))
  t611 = zext<?>(v4451)
  t612 = extract<63:56>(v4525)
  t613 = extract<55:48>(v4525)
  t614 = extract<47:40>(v4525)
  t615 = extract<39:32>(v4525)
  t616 = extract<31:24>(v4525)
  t617 = extract<23:16>(v4525)
  t618 = extract<15:8>(v4525)
  t619 = extract<31:0>(v4621)
  t620 = extract<31:0>(v4945)
  t621 = extract<31:0>(v4991)
  t622 = ((((0xe6 ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & extract<7:0>(v4991)) ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) | (((0xe6 ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & extract<7:0>(v4621)) ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))))
  t623 = zext<?>(v5335)
  t624 = extract<63:56>(v5739)
  t625 = extract<55:48>(v5739)
  t626 = extract<47:40>(v5739)
  t627 = extract<39:32>(v5739)
  t628 = extract<31:24>(v5739)
  t629 = extract<23:16>(v5739)
  t630 = extract<15:8>(v5739)
  t631 = ((((0xe6 ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & extract<7:0>(v4621)) ^ (((v4921 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4621) & extract<7:0>(v4612)) ^ extract<7:0>(v4612))))) & 0x1)
  t632 = zext<?>(v6671)
  t633 = extract<63:56>(v6673)
  t634 = extract<55:48>(v6673)
  t635 = extract<47:40>(v6673)
  t636 = extract<39:32>(v6673)
  t637 = extract<31:24>(v6672)
  t638 = extract<23:16>(v6672)
  t639 = extract<15:8>(v6672)
  t640 = extract<63:56>(v6677)
  t641 = extract<55:48>(v6677)
  t642 = extract<47:40>(v6677)
  t643 = extract<39:32>(v6677)
  t644 = extract<31:24>(v6677)
  t645 = extract<23:16>(v6677)
  t646 = extract<15:8>(v6677)
  t647 = ((((0xe6 ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & extract<7:0>(v4991)) ^ (((v5290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4991) & extract<7:0>(v4982)) ^ extract<7:0>(v4982))))) & 0x1)
  t648 = zext<?>(v6792)
  t649 = extract<63:56>(v6794)
  t650 = extract<55:48>(v6794)
  t651 = extract<47:40>(v6794)
  t652 = extract<39:32>(v6794)
  t653 = extract<31:24>(v6793)
  t654 = extract<23:16>(v6793)
  t655 = extract<15:8>(v6793)
  t656 = extract<63:56>(v6811)
  t657 = extract<55:48>(v6811)
  t658 = extract<47:40>(v6811)
  t659 = extract<39:32>(v6811)
  t660 = extract<31:24>(v6811)
  t661 = extract<23:16>(v6811)
  t662 = extract<15:8>(v6811)
  t663 = (extract<31:0>(v7014) & 0x1ff)
  t664 = extract<63:56>(v6819)
  t665 = extract<55:48>(v6819)
  t666 = extract<47:40>(v6819)
  t667 = extract<39:32>(v6819)
  t668 = extract<31:24>(v6819)
  t669 = extract<23:16>(v6819)
  t670 = extract<15:8>(v6819)
  t671 = extract<63:56>(v7106)
  t672 = extract<55:48>(v7106)
  t673 = extract<47:40>(v7106)
  t674 = extract<39:32>(v7106)
  t675 = extract<31:24>(v7106)
  t676 = extract<23:16>(v7106)
  t677 = extract<15:8>(v7106)
  t678 = extract<63:56>(v7312)
  t679 = extract<55:48>(v7312)
  t680 = extract<47:40>(v7312)
  t681 = extract<39:32>(v7312)
  t682 = extract<31:24>(v7312)
  t683 = extract<23:16>(v7312)
  t684 = extract<15:8>(v7312)
  t685 = extract<63:56>(v7608)
  t686 = extract<55:48>(v7608)
  t687 = extract<47:40>(v7608)
  t688 = extract<39:32>(v7608)
  t689 = extract<31:24>(v7608)
  t690 = extract<23:16>(v7608)
  t691 = extract<15:8>(v7608)
  t692 = extract<63:56>(v7771)
  t693 = extract<55:48>(v7771)
  t694 = extract<47:40>(v7771)
  t695 = extract<39:32>(v7771)
  t696 = extract<31:24>(v7771)
  t697 = extract<23:16>(v7771)
  t698 = extract<15:8>(v7771)
  t699 = extract<63:56>(v7928)
  t700 = extract<55:48>(v7928)
  t701 = extract<47:40>(v7928)
  t702 = extract<39:32>(v7928)
  t703 = extract<31:24>(v7928)
  t704 = extract<23:16>(v7928)
  t705 = extract<15:8>(v7928)
  t706 = extract<63:56>(v7975)
  t707 = extract<55:48>(v7975)
  t708 = extract<47:40>(v7975)
  t709 = extract<39:32>(v7975)
  t710 = extract<31:24>(v7975)
  t711 = extract<23:16>(v7975)
  t712 = extract<15:8>(v7975)
  t713 = extract<63:56>(v8140)
  t714 = extract<55:48>(v8140)
  t715 = extract<47:40>(v8140)
  t716 = extract<39:32>(v8140)
  t717 = extract<31:24>(v8140)
  t718 = extract<23:16>(v8140)
  t719 = extract<15:8>(v8140)
  t720 = extract<63:56>(v8177)
  t721 = extract<55:48>(v8177)
  t722 = extract<47:40>(v8177)
  t723 = extract<39:32>(v8177)
  t724 = extract<31:24>(v8177)
  t725 = extract<23:16>(v8177)
  t726 = extract<15:8>(v8177)
  t727 = extract<63:56>(v8339)
  t728 = extract<55:48>(v8339)
  t729 = extract<47:40>(v8339)
  t730 = extract<39:32>(v8339)
  t731 = extract<31:24>(v8339)
  t732 = extract<23:16>(v8339)
  t733 = extract<15:8>(v8339)
  t734 = extract<63:56>(v8366)
  t735 = extract<55:48>(v8366)
  t736 = extract<47:40>(v8366)
  t737 = extract<39:32>(v8366)
  t738 = extract<31:24>(v8366)
  t739 = extract<23:16>(v8366)
  t740 = extract<15:8>(v8366)
  t741 = (v8379 - v8390)
  t742 = extract<63:56>(v8422)
  t743 = extract<55:48>(v8422)
  t744 = extract<47:40>(v8422)
  t745 = extract<39:32>(v8422)
  t746 = extract<31:24>(v8422)
  t747 = extract<23:16>(v8422)
  t748 = extract<15:8>(v8422)
  t749 = (v8379 - v8466)
  t750 = extract<63:56>(v8549)
  t751 = extract<55:48>(v8549)
  t752 = extract<47:40>(v8549)
  t753 = extract<39:32>(v8549)
  t754 = extract<31:24>(v8549)
  t755 = extract<23:16>(v8549)
  t756 = extract<15:8>(v8549)
  t757 = extract<63:56>(v8618)
  t758 = extract<55:48>(v8618)
  t759 = extract<47:40>(v8618)
  t760 = extract<39:32>(v8618)
  t761 = extract<31:24>(v8618)
  t762 = extract<23:16>(v8618)
  t763 = extract<15:8>(v8618)
  t764 = extract<63:56>(v8636)
  t765 = extract<55:48>(v8636)
  t766 = extract<47:40>(v8636)
  t767 = extract<39:32>(v8636)
  t768 = extract<31:24>(v8636)
  t769 = extract<23:16>(v8636)
  t770 = extract<15:8>(v8636)
  t771 = extract<63:56>(v8649)
  t772 = extract<55:48>(v8649)
  t773 = extract<47:40>(v8649)
  t774 = extract<39:32>(v8649)
  t775 = extract<31:24>(v8649)
  t776 = extract<23:16>(v8649)
  t777 = extract<15:8>(v8649)
  t778 = extract<63:56>(v8662)
  t779 = extract<55:48>(v8662)
  t780 = extract<47:40>(v8662)
  t781 = extract<39:32>(v8662)
  t782 = extract<31:24>(v8662)
  t783 = extract<23:16>(v8662)
  t784 = extract<15:8>(v8662)
  t785 = extract<63:56>(v8675)
  t786 = extract<55:48>(v8675)
  t787 = extract<47:40>(v8675)
  t788 = extract<39:32>(v8675)
  t789 = extract<31:24>(v8675)
  t790 = extract<23:16>(v8675)
  t791 = extract<15:8>(v8675)
  t792 = extract<63:56>(v8688)
  t793 = extract<55:48>(v8688)
  t794 = extract<47:40>(v8688)
  t795 = extract<39:32>(v8688)
  t796 = extract<31:24>(v8688)
  t797 = extract<23:16>(v8688)
  t798 = extract<15:8>(v8688)
  t799 = extract<63:56>(v8701)
  t800 = extract<55:48>(v8701)
  t801 = extract<47:40>(v8701)
  t802 = extract<39:32>(v8701)
  t803 = extract<31:24>(v8701)
  t804 = extract<23:16>(v8701)
  t805 = extract<15:8>(v8701)
  t806 = extract<63:56>(v8714)
  t807 = extract<55:48>(v8714)
  t808 = extract<47:40>(v8714)
  t809 = extract<39:32>(v8714)
  t810 = extract<31:24>(v8714)
  t811 = extract<23:16>(v8714)
  t812 = extract<15:8>(v8714)
  t813 = extract<63:56>(v8379)
  t814 = extract<55:48>(v8379)
  t815 = extract<47:40>(v8379)
  t816 = extract<39:32>(v8379)
  t817 = extract<31:24>(v8379)
  t818 = extract<23:16>(v8379)
  t819 = extract<15:8>(v8379)
  t820 = extract<63:56>(v9096)
  t821 = extract<55:48>(v9096)
  t822 = extract<47:40>(v9096)
  t823 = extract<39:32>(v9096)
  t824 = extract<31:24>(v9096)
  t825 = extract<23:16>(v9096)
  t826 = extract<15:8>(v9096)
  t827 = extract<63:56>(v9145)
  t828 = extract<55:48>(v9145)
  t829 = extract<47:40>(v9145)
  t830 = extract<39:32>(v9145)
  t831 = extract<31:24>(v9145)
  t832 = extract<23:16>(v9145)
  t833 = extract<15:8>(v9145)
  t834 = extract<31:0>(v9575)
  t835 = extract<31:0>(v9580)
  t836 = (v10434 - v10425)
  t837 = (extract<31:0>(v10443) + zext<?>(v10452))
  t838 = extract<31:0>((0x8 + v10419))
  t839 = (v10504 & 0x1fffffff)
  t840 = (v10507 - 0x8)
  t841 = (extract<31:0>(v10519) + extract<31:0>(v10541))
  t842 = (v10543 & 0x1fffffff)
  t843 = ((((v10535 == 1) ? 0x1 : 0x0) & ((v10582 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10570))
  t844 = zext<?>(v10610)
  t845 = extract<63:56>(v10734)
  t846 = extract<55:48>(v10734)
  t847 = extract<47:40>(v10734)
  t848 = extract<39:32>(v10734)
  t849 = extract<31:24>(v10734)
  t850 = extract<23:16>(v10734)
  t851 = extract<15:8>(v10734)
  t852 = extract<63:56>(v10822)
  t853 = extract<55:48>(v10822)
  t854 = extract<47:40>(v10822)
  t855 = extract<39:32>(v10822)
  t856 = extract<31:24>(v10822)
  t857 = extract<23:16>(v10822)
  t858 = extract<15:8>(v10822)
  t859 = extract<63:56>(v11059)
  t860 = extract<55:48>(v11059)
  t861 = extract<47:40>(v11059)
  t862 = extract<39:32>(v11059)
  t863 = extract<31:24>(v11059)
  t864 = extract<23:16>(v11059)
  t865 = extract<15:8>(v11059)
  t866 = (extract<31:0>(v10686) & extract<31:0>(v11120))
  t867 = extract<63:56>(v11123)
  t868 = extract<55:48>(v11123)
  t869 = extract<47:40>(v11123)
  t870 = extract<39:32>(v11123)
  t871 = extract<31:24>(v11122)
  t872 = extract<23:16>(v11122)
  t873 = extract<15:8>(v11122)
  t874 = (0x1 & (((~(v8401) & ~(v8405)) == 1) ? 0x1 : 0x0))
  t875 = zext<?>(v11152)
  t876 = extract<63:56>(v11154)
  t877 = extract<55:48>(v11154)
  t878 = extract<47:40>(v11154)
  t879 = extract<39:32>(v11154)
  t880 = extract<31:24>(v11153)
  t881 = extract<23:16>(v11153)
  t882 = extract<15:8>(v11153)
  t883 = extract<63:56>(v11167)
  t884 = extract<55:48>(v11167)
  t885 = extract<47:40>(v11167)
  t886 = extract<39:32>(v11167)
  t887 = extract<31:24>(v11167)
  t888 = extract<23:16>(v11167)
  t889 = extract<15:8>(v11167)
  t890 = extract<31:0>(v11582)
  t891 = ((((~(v8477) & ~(v8481)) == 1) ? 0x1 : 0x0) & v8958)
  t892 = zext<?>(v11594)
  t893 = extract<63:56>(v11596)
  t894 = extract<55:48>(v11596)
  t895 = extract<47:40>(v11596)
  t896 = extract<39:32>(v11596)
  t897 = extract<31:24>(v11595)
  t898 = extract<23:16>(v11595)
  t899 = extract<15:8>(v11595)
  t900 = extract<63:56>(v11866)
  t901 = extract<55:48>(v11866)
  t902 = extract<47:40>(v11866)
  t903 = extract<39:32>(v11866)
  t904 = extract<31:24>(v11866)
  t905 = extract<23:16>(v11866)
  t906 = extract<15:8>(v11866)
  t907 = extract<63:56>(v11088)
  t908 = extract<55:48>(v11088)
  t909 = extract<47:40>(v11088)
  t910 = extract<39:32>(v11088)
  t911 = extract<31:24>(v11088)
  t912 = extract<23:16>(v11088)
  t913 = extract<15:8>(v11088)
  t914 = extract<63:56>(v12553)
  t915 = extract<55:48>(v12553)
  t916 = extract<47:40>(v12553)
  t917 = extract<39:32>(v12553)
  t918 = extract<31:24>(v12553)
  t919 = extract<23:16>(v12553)
  t920 = extract<15:8>(v12553)
  t921 = extract<63:56>(v12543)
  t922 = extract<55:48>(v12543)
  t923 = extract<47:40>(v12543)
  t924 = extract<39:32>(v12543)
  t925 = extract<31:24>(v12543)
  t926 = extract<23:16>(v12543)
  t927 = extract<15:8>(v12543)
  t928 = extract<63:56>(v12532)
  t929 = extract<55:48>(v12532)
  t930 = extract<47:40>(v12532)
  t931 = extract<39:32>(v12532)
  t932 = extract<63:56>(v12698)
  t933 = extract<55:48>(v12698)
  t934 = extract<47:40>(v12698)
  t935 = extract<39:32>(v12698)
  t936 = extract<31:24>(v12698)
  t937 = extract<23:16>(v12698)
  t938 = extract<15:8>(v12698)
  t939 = extract<63:56>(v13065)
  t940 = extract<55:48>(v13065)
  t941 = extract<47:40>(v13065)
  t942 = extract<39:32>(v13065)
  t943 = extract<31:24>(v13065)
  t944 = extract<23:16>(v13065)
  t945 = extract<15:8>(v13065)
  t946 = extract<63:56>(v13244)
  t947 = extract<55:48>(v13244)
  t948 = extract<47:40>(v13244)
  t949 = extract<39:32>(v13244)
  t950 = extract<31:24>(v13244)
  t951 = extract<23:16>(v13244)
  t952 = extract<15:8>(v13244)
  t953 = extract<63:56>(v13279)
  t954 = extract<55:48>(v13279)
  t955 = extract<47:40>(v13279)
  t956 = extract<39:32>(v13279)
  t957 = extract<31:24>(v13279)
  t958 = extract<23:16>(v13279)
  t959 = extract<15:8>(v13279)
  t960 = extract<63:56>(v13375)
  t961 = extract<55:48>(v13375)
  t962 = extract<47:40>(v13375)
  t963 = extract<39:32>(v13375)
  t964 = extract<31:24>(v13375)
  t965 = extract<23:16>(v13375)
  t966 = extract<15:8>(v13375)
  t967 = extract<63:56>(v13582)
  t968 = extract<55:48>(v13582)
  t969 = extract<47:40>(v13582)
  t970 = extract<39:32>(v13582)
  t971 = extract<31:24>(v13582)
  t972 = extract<23:16>(v13582)
  t973 = extract<15:8>(v13582)
  t974 = extract<63:56>(v13586)
  t975 = extract<55:48>(v13586)
  t976 = extract<47:40>(v13586)
  t977 = extract<39:32>(v13586)
  t978 = extract<31:24>(v13586)
  t979 = extract<23:16>(v13586)
  t980 = extract<15:8>(v13586)
  t981 = extract<63:56>(v13606)
  t982 = extract<55:48>(v13606)
  t983 = extract<47:40>(v13606)
  t984 = extract<39:32>(v13606)
  t985 = extract<31:24>(v13606)
  t986 = extract<23:16>(v13606)
  t987 = extract<15:8>(v13606)
  t988 = extract<63:56>(v13596)
  t989 = extract<55:48>(v13596)
  t990 = extract<47:40>(v13596)
  t991 = extract<39:32>(v13596)
  t992 = extract<31:24>(v13596)
  t993 = extract<23:16>(v13596)
  t994 = extract<15:8>(v13596)
  t995 = extract<63:56>(v13602)
  t996 = extract<55:48>(v13602)
  t997 = extract<47:40>(v13602)
  t998 = extract<39:32>(v13602)
  t999 = extract<31:24>(v13602)
  t1000 = extract<23:16>(v13602)
  t1001 = extract<15:8>(v13602)
  t1002 = extract<63:56>(v13560)
  t1003 = extract<55:48>(v13560)
  t1004 = extract<47:40>(v13560)
  t1005 = extract<39:32>(v13560)
  t1006 = extract<31:24>(v13560)
  t1007 = extract<23:16>(v13560)
  t1008 = extract<15:8>(v13560)
  t1009 = extract<63:56>(v13616)
  t1010 = extract<55:48>(v13616)
  t1011 = extract<47:40>(v13616)
  t1012 = extract<39:32>(v13616)
  t1013 = extract<31:24>(v13616)
  t1014 = extract<23:16>(v13616)
  t1015 = extract<15:8>(v13616)
  t1016 = extract<63:56>(v13594)
  t1017 = extract<55:48>(v13594)
  t1018 = extract<47:40>(v13594)
  t1019 = extract<39:32>(v13594)
  t1020 = extract<31:24>(v13594)
  t1021 = extract<23:16>(v13594)
  t1022 = extract<15:8>(v13594)
  t1023 = extract<63:56>(v13742)
  t1024 = extract<55:48>(v13742)
  t1025 = extract<47:40>(v13742)
  t1026 = extract<39:32>(v13742)
  t1027 = extract<31:24>(v13742)
  t1028 = extract<23:16>(v13742)
  t1029 = extract<15:8>(v13742)
  t1030 = extract<63:56>(v13744)
  t1031 = extract<55:48>(v13744)
  t1032 = extract<47:40>(v13744)
  t1033 = extract<39:32>(v13744)
  t1034 = extract<31:24>(v13744)
  t1035 = extract<23:16>(v13744)
  t1036 = extract<15:8>(v13744)
  t1037 = extract<31:0>(v13884)
  t1038 = -(v13866)
  t1039 = extract<63:56>(v13866)
  t1040 = extract<55:48>(v13866)
  t1041 = extract<47:40>(v13866)
  t1042 = extract<39:32>(v13866)
  t1043 = extract<31:24>(v13866)
  t1044 = extract<23:16>(v13866)
  t1045 = extract<15:8>(v13866)
  t1046 = -(v13931)
  t1047 = extract<63:56>(v13588)
  t1048 = extract<55:48>(v13588)
  t1049 = extract<47:40>(v13588)
  t1050 = extract<39:32>(v13588)
  t1051 = extract<31:24>(v13588)
  t1052 = extract<23:16>(v13588)
  t1053 = extract<15:8>(v13588)
  t1054 = extract<7:0>(v14012)
  t1055 = (0x2 * extract<7:0>(v14012))
  t1056 = (0x3 * extract<7:0>(v14012))
  t1057 = (0x4 * extract<7:0>(v14012))
  t1058 = (0x5 * extract<7:0>(v14012))
  t1059 = (0x6 * extract<7:0>(v14012))
  t1060 = (0x7 * extract<7:0>(v14012))
  t1061 = (0x8 * extract<7:0>(v14012))
  t1062 = (0x9 * extract<7:0>(v14012))
  t1063 = (0xa * extract<7:0>(v14012))
  t1064 = (0xb * extract<7:0>(v14012))
  t1065 = (0xc * extract<7:0>(v14012))
  t1066 = (0xd * extract<7:0>(v14012))
  t1067 = (0xe * extract<7:0>(v14012))
  t1068 = (0xf * extract<7:0>(v14012))
  t1069 = (0x10 * extract<7:0>(v14012))
  t1070 = (0x11 * extract<7:0>(v14012))
  t1071 = (0x12 * extract<7:0>(v14012))
  t1072 = (0x13 * extract<7:0>(v14012))
  t1073 = (0x14 * extract<7:0>(v14012))
  t1074 = (0x15 * extract<7:0>(v14012))
  t1075 = (0x16 * extract<7:0>(v14012))
  t1076 = (0x17 * extract<7:0>(v14012))
  t1077 = (0x18 * extract<7:0>(v14012))
  t1078 = (0x19 * extract<7:0>(v14012))
  t1079 = (0x1a * extract<7:0>(v14012))
  t1080 = (0x1b * extract<7:0>(v14012))
  t1081 = (0x1c * extract<7:0>(v14012))
  t1082 = (0x1d * extract<7:0>(v14012))
  t1083 = (0x1e * extract<7:0>(v14012))
  t1084 = (0x1f * extract<7:0>(v14012))
  t1085 = (0x20 * extract<7:0>(v14012))
  t1086 = (0x21 * extract<7:0>(v14012))
  t1087 = (0x22 * extract<7:0>(v14012))
  t1088 = (0x23 * extract<7:0>(v14012))
  t1089 = (0x24 * extract<7:0>(v14012))
  t1090 = (0x25 * extract<7:0>(v14012))
  t1091 = (0x26 * extract<7:0>(v14012))
  t1092 = (0x27 * extract<7:0>(v14012))
  t1093 = (0x28 * extract<7:0>(v14012))
  t1094 = (0x29 * extract<7:0>(v14012))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809726a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180aa56c1: mov rbp, rsp
    rbp = v2770;

    // 0x180aa56cb: mov rsi, r12
    rsi = v2673;

    // 0x180aa56ce: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180aa56d9: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180aa56e2: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180aa56ee: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180aa56fa: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2398;

    // 0x180aa5702: mov r10, qword ptr [rsi + 0x198]
    r10 = v2731;

    // 0x180aa5739: mov rdi, rdx
    rdi = v2890;

    // 0x180aa575e: imul rdx, rdi
    rdx = v2936;

    // 0x180aa577e: imul rax, rdx
    rax = v2986;

    // 0x180aa5791: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180aa579f: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x180aa57ad: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x180aa57b8: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x180aa57c6: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x180aa57e2: mov rax, qword ptr [rsi + 0x120]
    rax = v2058;

    // 0x180aa57f0: mov rax, qword ptr [rsi + 0x138]
    rax = v2053;

    // 0x180aa57fb: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x180aa5806: mov rax, qword ptr [rsi + 0x178]
    rax = v2057;

    // 0x180aa5829: mov rdx, rsi
    rdx = v3154;

    // 0x180aa582c: xor rdx, rax
    rdx = v3156;

    // 0x180aa5833: mov rcx, rdx
    rcx = v3167;

    // 0x180aa583a: mov rdi, rdx
    rdi = v3167;

    // 0x180aa5851: mov r9, rsi
    r9 = v3154;

    // 0x180aa5854: xor r9, r8
    r9 = v3203;

    // 0x180aa585b: mov rcx, r9
    rcx = v3214;

    // 0x180aa5862: mov rdx, r9
    rdx = v3214;

    // 0x180aa5884: mov r8, rsi
    r8 = v3154;

    // 0x180aa5887: xor r8, rax
    r8 = v3265;

    // 0x180aa588e: mov rcx, r8
    rcx = v3276;

    // 0x180aa5895: mov r9, r8
    r9 = v3276;

    // 0x180aa58d0: mov rdi, rsi
    rdi = v3154;

    // 0x180aa58d3: xor rdi, rax
    rdi = v3348;

    // 0x180aa58da: mov rcx, rdi
    rcx = v3359;

    // 0x180aa58e1: mov r9, rdi
    r9 = v3359;

    // 0x180aa592c: setne bl
    rbx = t1;

    // 0x180aa592f: mov r8, rsi
    r8 = v3154;

    // 0x180aa5936: mov r11, rsi
    r11 = v3154;

    // 0x180aa59df: imul rdx, rax
    rdx = v3444;

    // 0x180aa59e3: mov r8, qword ptr [rbp - 0x30]
    r8 = v2907;

    // 0x180aa59f3: imul rdi, qword ptr [rbp - 0x18]
    rdi = v3784;

    // 0x180aa5a39: mov r14, r10
    r14 = v2848;

    // 0x180aa5a44: mov rax, r8
    rax = v3774;

    // 0x180aa5a60: imul rdi, rsi
    rdi = v3908;

    // 0x180aa5a85: mov rdx, r8
    rdx = v3774;

    // 0x180aa5a98: imul rdi, rsi
    rdi = v3972;

    // 0x180aa5ad3: imul rax, rsi
    rax = v4034;

    // 0x180aa5ae4: mov r9, rsi
    r9 = v4048;

    // 0x180aa5af9: mov r8, r10
    r8 = v3949;

    // 0x180aa5b35: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2807;

    // 0x180aa5b39: lea eax, [rsi + 8]
    rax = t2;

    // 0x180aa5b3c: and ecx, eax
    rcx = t3;

    // 0x180aa5b3e: mov rdx, rsi
    rdx = v4206;

    // 0x180aa5b41: mov r8, rsi
    r8 = v4206;

    // 0x180aa5b44: shr rdx, 0x19
    rdx = t4;

    // 0x180aa5b4d: setb sil
    rsi = t5;

    // 0x180aa5b51: add edx, esi
    rdx = t6;

    // 0x180aa5b53: mov rdi, rdx
    rdi = v4248;

    // 0x180aa5b56: shl rdi, 0x19
    rdi = t7;

    // 0x180aa5b5a: or rcx, rdi
    rcx = t8;

    // 0x180aa5b5d: mov rdi, r8
    rdi = v4221;

    // 0x180aa5b60: shr rdi, 0x32
    rdi = t9;

    // 0x180aa5b6d: sete r9b
    r9 = t10;

    // 0x180aa5b71: and r9d, esi
    r9 = t11;

    // 0x180aa5b74: add r9d, edi
    r9 = t12;

    // 0x180aa5b81: and r15, rcx
    r15 = t13;

    // 0x180aa5b84: shl r9, 0x32
    r9 = t14;

    // 0x180aa5b88: or r15, r9
    r15 = t15;

    // 0x180aa5b90: mov edx, r8d
    rdx = t16;

    // 0x180aa5b93: and edx, ecx
    rdx = t17;

    // 0x180aa5b95: and eax, ecx
    rax = t18;

    // 0x180aa5b97: mov rsi, r8
    rsi = v4221;

    // 0x180aa5b9a: shr rsi, 0x1f
    rsi = t19;

    // 0x180aa5b9e: mov edi, esi
    rdi = t20;

    // 0x180aa5ba0: and edi, ecx
    rdi = t21;

    // 0x180aa5ba4: adc esi, 0
    rsi = t22;

    // 0x180aa5ba7: and ecx, esi
    rcx = t23;

    // 0x180aa5ba9: shl rsi, 0x1f
    rsi = t24;

    // 0x180aa5bad: or rax, rsi
    rax = t25;

    // 0x180aa5bb0: mov rdx, r8
    rdx = v4221;

    // 0x180aa5bb3: shr rdx, 0x3e
    rdx = t26;

    // 0x180aa5bb9: adc dl, 0
    rdx = t27;

    // 0x180aa5bc6: and r11, rax
    r11 = t28;

    // 0x180aa5bc9: movzx eax, dl
    rax = t29;

    // 0x180aa5bcc: shl rax, 0x3e
    rax = t30;

    // 0x180aa5bd0: or r11, rax
    r11 = t31;

    // 0x180aa5be4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3048;

    // 0x180aa5be8: add rax, rcx
    rax = t32;

    // 0x180aa5beb: neg rax
    rax = t33;

    // 0x180aa5bee: add rax, rbp
    rax = t34;

    // 0x180aa5bf1: add rax, -0x128
    rax = t35;

    // 0x180aa5c01: add rcx, rax
    rcx = t36;

    // 0x180aa5c47: mov r8, qword ptr [rbp - 0x68]
    r8 = v3139;

    // 0x180aa5c4b: imul rdi, r8
    rdi = t37;

    // 0x180aa5c4f: lea rcx, [rdi + 0xfff]
    rcx = t38;

    // 0x180aa5c56: shr rcx, 0x3f
    rcx = t39;

    // 0x180aa5c5a: lea r10, [rdx + r8]
    r10 = t40;

    // 0x180aa5c5e: shr r10, 0x3f
    r10 = t41;

    // 0x180aa5c62: mov ebx, r10d
    rbx = t42;

    // 0x180aa5c65: and bl, cl
    rbx = t43;

    // 0x180aa5c67: xor bl, cl
    rbx = t44;

    // 0x180aa5c73: mov r14, r8
    r14 = v4604;

    // 0x180aa5c76: xor r14, r9
    r14 = t45;

    // 0x180aa5c79: imul r14, r9
    r14 = t46;

    // 0x180aa5c7d: mov rcx, r14
    rcx = v4656;

    // 0x180aa5c80: shr rcx, 0x3c
    rcx = t47;

    // 0x180aa5c84: mov rsi, r14
    rsi = v4656;

    // 0x180aa5c87: shr rsi, 0x20
    rsi = t48;

    // 0x180aa5c8b: shr rsi, cl
    rsi = t49;

    // 0x180aa5c98: mov rdx, r8
    rdx = v4604;

    // 0x180aa5c9b: xor rdx, r13
    rdx = t50;

    // 0x180aa5c9e: imul rdx, r13
    rdx = t51;

    // 0x180aa5ca2: mov rcx, rdx
    rcx = v4696;

    // 0x180aa5ca5: shr rcx, 0x3c
    rcx = t52;

    // 0x180aa5ca9: mov rax, rdx
    rax = v4696;

    // 0x180aa5cac: shr rax, 0x20
    rax = t53;

    // 0x180aa5cb0: shr rax, cl
    rax = t54;

    // 0x180aa5cb3: xor rsi, r14
    rsi = t55;

    // 0x180aa5cb6: imul rsi, r9
    rsi = t56;

    // 0x180aa5cba: xor rax, rdx
    rax = t57;

    // 0x180aa5cbd: imul rax, r13
    rax = t58;

    // 0x180aa5cc1: xor rax, rsi
    rax = t59;

    // 0x180aa5cce: xor r9, rax
    r9 = t60;

    // 0x180aa5cdb: mov rdx, r8
    rdx = v4604;

    // 0x180aa5cde: xor rdx, rax
    rdx = t61;

    // 0x180aa5ce1: imul rdx, rax
    rdx = t62;

    // 0x180aa5ce5: mov rcx, rdx
    rcx = v4774;

    // 0x180aa5ce8: shr rcx, 0x3c
    rcx = t63;

    // 0x180aa5cec: mov r13, rdx
    r13 = v4774;

    // 0x180aa5cef: shr r13, 0x20
    r13 = t64;

    // 0x180aa5cf3: shr r13, cl
    r13 = t65;

    // 0x180aa5cf6: xor r13, rdx
    r13 = t66;

    // 0x180aa5cf9: imul r13, rax
    r13 = t67;

    // 0x180aa5cfd: xor r13, rsi
    r13 = t68;

    // 0x180aa5d0a: xor r14, r13
    r14 = t69;

    // 0x180aa5d17: mov rdx, r8
    rdx = v4604;

    // 0x180aa5d1a: xor rdx, rax
    rdx = t70;

    // 0x180aa5d1d: imul rdx, rax
    rdx = t71;

    // 0x180aa5d21: mov rcx, rdx
    rcx = v4841;

    // 0x180aa5d24: shr rcx, 0x3c
    rcx = t72;

    // 0x180aa5d28: mov r13, rdx
    r13 = v4841;

    // 0x180aa5d2b: shr r13, 0x20
    r13 = t73;

    // 0x180aa5d2f: shr r13, cl
    r13 = t74;

    // 0x180aa5d32: or r14, r9
    r14 = t75;

    // 0x180aa5d35: xor r13, rdx
    r13 = t76;

    // 0x180aa5d38: imul r13, rax
    r13 = t77;

    // 0x180aa5d3c: xor r13, rsi
    r13 = t78;

    // 0x180aa5d49: xor rax, r13
    rax = t79;

    // 0x180aa5d4c: sub r11, r15
    r11 = t80;

    // 0x180aa5d4f: imul r11, qword ptr [rbp - 0x18]
    r11 = v4904;

    // 0x180aa5d54: or rax, r14
    rax = t81;

    // 0x180aa5d57: not bl
    rbx = t82;

    // 0x180aa5d59: setne r9b
    r9 = t83;

    // 0x180aa5d5d: and r9b, bl
    r9 = t84;

    // 0x180aa5d67: xor al, r9b
    rax = t85;

    // 0x180aa5d6a: and al, r10b
    rax = t86;

    // 0x180aa5d6d: mov ebx, eax
    rbx = t87;

    // 0x180aa5d8a: add r14, rdi
    r14 = t88;

    // 0x180aa5d8d: shr r14, 0x3f
    r14 = t89;

    // 0x180aa5d91: mov rdx, r8
    rdx = v4604;

    // 0x180aa5d94: shr rdx, 0x3f
    rdx = t90;

    // 0x180aa5da2: mov r10, r8
    r10 = v4604;

    // 0x180aa5da5: xor r8, rsi
    r8 = t91;

    // 0x180aa5da8: imul r8, rsi
    r8 = t92;

    // 0x180aa5dac: mov rcx, r8
    rcx = v5009;

    // 0x180aa5daf: shr rcx, 0x3c
    rcx = t93;

    // 0x180aa5db3: mov rax, r8
    rax = v5009;

    // 0x180aa5db6: shr rax, 0x20
    rax = t94;

    // 0x180aa5dba: shr rax, cl
    rax = t95;

    // 0x180aa5dbd: mov edi, edx
    rdi = t96;

    // 0x180aa5dbf: and dil, r14b
    rdi = t97;

    // 0x180aa5dc2: xor dil, r14b
    rdi = t98;

    // 0x180aa5dc5: xor rax, r8
    rax = t99;

    // 0x180aa5dc8: imul rax, rsi
    rax = t100;

    // 0x180aa5dd6: mov r8, r10
    r8 = v5000;

    // 0x180aa5dd9: xor r8, rsi
    r8 = t101;

    // 0x180aa5ddc: imul r8, rsi
    r8 = t102;

    // 0x180aa5de0: mov rcx, r8
    rcx = v5077;

    // 0x180aa5de3: shr rcx, 0x3c
    rcx = t103;

    // 0x180aa5de7: mov r14, r8
    r14 = v5077;

    // 0x180aa5dea: shr r14, 0x20
    r14 = t104;

    // 0x180aa5dee: shr r14, cl
    r14 = t105;

    // 0x180aa5df1: xor r14, r8
    r14 = t106;

    // 0x180aa5df4: imul r14, rsi
    r14 = t107;

    // 0x180aa5df8: xor r14, rax
    r14 = t108;

    // 0x180aa5e05: mov r8, r10
    r8 = v5000;

    // 0x180aa5e08: xor r8, rsi
    r8 = t109;

    // 0x180aa5e0b: imul r8, rsi
    r8 = t110;

    // 0x180aa5e0f: mov rcx, r8
    rcx = v5135;

    // 0x180aa5e12: shr rcx, 0x3c
    rcx = t111;

    // 0x180aa5e16: mov r13, r8
    r13 = v5135;

    // 0x180aa5e19: shr r13, 0x20
    r13 = t112;

    // 0x180aa5e1d: shr r13, cl
    r13 = t113;

    // 0x180aa5e2a: xor rcx, r14
    rcx = t114;

    // 0x180aa5e2d: xor r13, r8
    r13 = t115;

    // 0x180aa5e30: imul r13, rsi
    r13 = t116;

    // 0x180aa5e34: xor r13, rax
    r13 = t117;

    // 0x180aa5e41: xor r14, r13
    r14 = t118;

    // 0x180aa5e44: or r14, rcx
    r14 = t119;

    // 0x180aa5e51: mov r8, r10
    r8 = v5000;

    // 0x180aa5e54: xor r8, rsi
    r8 = t120;

    // 0x180aa5e57: imul r8, rsi
    r8 = t121;

    // 0x180aa5e5b: mov rcx, r8
    rcx = v5218;

    // 0x180aa5e5e: shr rcx, 0x3c
    rcx = t122;

    // 0x180aa5e62: mov r13, r8
    r13 = v5218;

    // 0x180aa5e65: shr r13, 0x20
    r13 = t123;

    // 0x180aa5e69: shr r13, cl
    r13 = t124;

    // 0x180aa5e6c: xor r13, r8
    r13 = t125;

    // 0x180aa5e6f: imul r13, rsi
    r13 = t126;

    // 0x180aa5e73: xor r13, rax
    r13 = t127;

    // 0x180aa5e80: xor rax, r13
    rax = t128;

    // 0x180aa5e83: xor bl, r9b
    rbx = t129;

    // 0x180aa5e89: or rax, r14
    rax = t130;

    // 0x180aa5e8c: not dil
    rdi = t131;

    // 0x180aa5e8f: setne al
    rax = t132;

    // 0x180aa5e92: and al, dil
    rax = t133;

    // 0x180aa5e95: xor r12b, al
    r12 = t134;

    // 0x180aa5e98: and r12b, dl
    r12 = t135;

    // 0x180aa5e9b: xor r12b, al
    r12 = t136;

    // 0x180aa5ea2: or r12b, bl
    r12 = t137;

    // 0x180aa5ea5: movzx eax, r12b
    rax = t138;

    // 0x180aa5ea9: imul rax, qword ptr [rbp - 0x48]
    rax = t139;

    // 0x180aa5eae: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3048;

    // 0x180aa5eb2: sub rcx, r15
    rcx = t140;

    // 0x180aa5eb5: add rcx, qword ptr [rbp - 8]
    rcx = t141;

    // 0x180aa5eb9: lea rdx, [r11 + r15]
    rdx = t142;

    // 0x180aa5ebd: sub rcx, r11
    rcx = t143;

    // 0x180aa5eca: add rsi, rcx
    rsi = t144;

    // 0x180aa5ecd: add rsi, rax
    rsi = t145;

    // 0x180aa5ed0: mov r10, qword ptr [rbp - 0x38]
    r10 = v3883;

    // 0x180aa5ed4: imul rsi, r10
    rsi = v5381;

    // 0x180aa5ee6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3881;

    // 0x180aa5f0a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2890;

    // 0x180aa5f0e: imul rdx, rbx
    rdx = v5427;

    // 0x180aa5f12: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2907;

    // 0x180aa5f3d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3126;

    // 0x180aa5f41: mov r8, r9
    r8 = v5487;

    // 0x180aa5f44: xor r8, rdi
    r8 = v5485;

    // 0x180aa5f4b: mov rcx, r8
    rcx = v5498;

    // 0x180aa5f52: mov rdx, r8
    rdx = v5498;

    // 0x180aa5f5c: imul rsi, r10
    rsi = v5461;

    // 0x180aa5f74: mov r8, r9
    r8 = v5487;

    // 0x180aa5f77: mov r11, r9
    r11 = v5487;

    // 0x180aa5f7a: xor r8, rdi
    r8 = v5550;

    // 0x180aa5f81: mov rcx, r8
    rcx = v5563;

    // 0x180aa5f88: mov rsi, r8
    rsi = v5563;

    // 0x180aa5f9c: mov r10, r11
    r10 = v5554;

    // 0x180aa5f9f: mov r15, r11
    r15 = v5554;

    // 0x180aa5fa2: xor r10, r9
    r10 = v5592;

    // 0x180aa5fa9: mov rcx, r10
    rcx = v5605;

    // 0x180aa5fb0: mov r11, r10
    r11 = v5605;

    // 0x180aa5fe2: mov r9, r15
    r9 = v5596;

    // 0x180aa5fe5: mov r13, r15
    r13 = v5596;

    // 0x180aa5fe8: xor r9, rdi
    r9 = v5672;

    // 0x180aa5fef: mov rcx, r9
    rcx = v5685;

    // 0x180aa5ff6: mov r11, r9
    r11 = v5685;

    // 0x180aa6007: mov r15, qword ptr [rbp - 0x60]
    r15 = v3113;

    // 0x180aa600b: sub r15, r12
    r15 = v5725;

    // 0x180aa600e: imul r15, rbx
    r15 = v5727;

    // 0x180aa6012: add r15, r12
    r15 = v5735;

    // 0x180aa604b: mov r14, r13
    r14 = v5676;

    // 0x180aa604e: xor r14, r11
    r14 = v5800;

    // 0x180aa6055: mov rcx, r14
    rcx = v5811;

    // 0x180aa605c: mov r13, r14
    r13 = v5811;

    // 0x180aa608a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3757;

    // 0x180aa609e: mov r13, qword ptr [rbp - 0x58]
    r13 = v3949;

    // 0x180aa60a2: mov r14, r13
    r14 = v5905;

    // 0x180aa60a5: xor r14, r11
    r14 = v5903;

    // 0x180aa60ac: mov rcx, r14
    rcx = v5916;

    // 0x180aa60b3: mov r8, r14
    r8 = v5916;

    // 0x180aa60c1: imul r10, rdi
    r10 = v5756;

    // 0x180aa60d9: mov rdi, r13
    rdi = v5905;

    // 0x180aa60dc: mov r14, r13
    r14 = v5905;

    // 0x180aa60df: xor rdi, rdx
    rdi = v5970;

    // 0x180aa60e6: mov rcx, rdi
    rcx = v5983;

    // 0x180aa60ed: mov rsi, rdi
    rsi = v5983;

    // 0x180aa610b: mov rdi, r13
    rdi = v5905;

    // 0x180aa610e: xor rdi, rdx
    rdi = v6030;

    // 0x180aa6115: mov rcx, rdi
    rcx = v6041;

    // 0x180aa611c: mov r11, rdi
    r11 = v6041;

    // 0x180aa6157: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6108;

    // 0x180aa616d: mov r8, r13
    r8 = v5905;

    // 0x180aa6170: xor r8, rdi
    r8 = v6129;

    // 0x180aa6177: mov rcx, r8
    rcx = v6140;

    // 0x180aa617e: mov r13, r8
    r13 = v6140;

    // 0x180aa61c1: mov rdi, r14
    rdi = v5974;

    // 0x180aa61c4: xor rdi, rax
    rdi = v6226;

    // 0x180aa61cb: mov rcx, rdi
    rcx = v6237;

    // 0x180aa61d2: mov r8, rdi
    r8 = v6237;

    // 0x180aa61f1: mov rsi, r8
    rsi = v6286;

    // 0x180aa6204: mov r15, r12
    r15 = v5395;

    // 0x180aa6207: xor r15, r11
    r15 = v6322;

    // 0x180aa620e: mov rcx, r15
    rcx = v6333;

    // 0x180aa6215: mov rax, r15
    rax = v6333;

    // 0x180aa623d: mov r15, r12
    r15 = v5395;

    // 0x180aa6240: xor r15, r11
    r15 = v6383;

    // 0x180aa6247: mov rcx, r15
    rcx = v6394;

    // 0x180aa624e: mov rsi, r15
    rsi = v6394;

    // 0x180aa626c: mov r15, r12
    r15 = v5395;

    // 0x180aa626f: xor r15, r11
    r15 = v6441;

    // 0x180aa6276: mov rcx, r15
    rcx = v6452;

    // 0x180aa627d: mov r13, r15
    r13 = v6452;

    // 0x180aa62ae: mov rdi, rsi
    rdi = v6517;

    // 0x180aa62bf: mov r11, r12
    r11 = v5395;

    // 0x180aa62c2: xor r11, rsi
    r11 = v6537;

    // 0x180aa62c9: mov rcx, r11
    rcx = v6548;

    // 0x180aa62d0: mov r15, r11
    r15 = v6548;

    // 0x180aa6306: mov rax, qword ptr [rbp - 0x38]
    rax = v3883;

    // 0x180aa630c: mov cl, byte ptr [rbp - 0x50]
    rcx = t146;

    // 0x180aa630f: and cl, al
    rcx = t147;

    // 0x180aa6311: mov sil, byte ptr [rbp - 0x10]
    rsi = t148;

    // 0x180aa6315: and sil, al
    rsi = t149;

    // 0x180aa6318: movzx eax, cl
    rax = t150;

    // 0x180aa631b: mov rdi, rbx
    rdi = v6646;

    // 0x180aa631e: or rdi, rax
    rdi = t151;

    // 0x180aa6321: mov r14, rax
    r14 = v6673;

    // 0x180aa6330: add rax, r8
    rax = v6708;

    // 0x180aa6340: imul rcx, rdi
    rcx = t152;

    // 0x180aa6344: add rax, rcx
    rax = t153;

    // 0x180aa6351: sub r11, rax
    r11 = t154;

    // 0x180aa635e: add r10, r8
    r10 = v6758;

    // 0x180aa6361: add r10, rcx
    r10 = t155;

    // 0x180aa636e: add rax, r10
    rax = t156;

    // 0x180aa6371: movzx ecx, sil
    rcx = t157;

    // 0x180aa6379: imul r11, rcx
    r11 = t158;

    // 0x180aa637d: add rax, r11
    rax = t159;

    // 0x180aa6380: mov r13, rax
    r13 = v6811;

    // 0x180aa6387: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2807;

    // 0x180aa638b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3035;

    // 0x180aa6392: sub rcx, rax
    rcx = t160;

    // 0x180aa6395: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6836;

    // 0x180aa639a: add rcx, rax
    rcx = t161;

    // 0x180aa639d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2820;

    // 0x180aa63a4: sub rsi, rcx
    rsi = t162;

    // 0x180aa63a7: mov rdx, r9
    rdx = v6268;

    // 0x180aa63b1: mov r8, r12
    r8 = v5395;

    // 0x180aa63be: mov r11, rax
    r11 = v6872;

    // 0x180aa63c1: or r11, r10
    r11 = v6887;

    // 0x180aa63c4: add r10, rax
    r10 = v6887;

    // 0x180aa63ca: add r11, rax
    r11 = v6906;

    // 0x180aa63f6: sub rax, rcx
    rax = t163;

    // 0x180aa63f9: add rax, r15
    rax = v6979;

    // 0x180aa63fc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3881;

    // 0x180aa6411: mov r11, qword ptr [rbp - 0x40]
    r11 = v3048;

    // 0x180aa6415: and r11d, r10d
    r11 = t164;

    // 0x180aa6418: sub rax, rdx
    rax = v6987;

    // 0x180aa641b: imul rax, rbx
    rax = v7024;

    // 0x180aa641f: sub r11, rcx
    r11 = t165;

    // 0x180aa6422: sub r11, rdx
    r11 = v7036;

    // 0x180aa6425: add rdx, rax
    rdx = v7032;

    // 0x180aa6428: sub r11, rax
    r11 = t166;

    // 0x180aa642b: lea rax, [rdx + rcx]
    rax = t167;

    // 0x180aa642f: mov rcx, rsi
    rcx = v6858;

    // 0x180aa6432: sub rcx, rdx
    rcx = t168;

    // 0x180aa6435: imul r11, r14
    r11 = t169;

    // 0x180aa6439: add rax, r11
    rax = t170;

    // 0x180aa643c: sub rcx, r11
    rcx = t171;

    // 0x180aa643f: mov r14, qword ptr [rbp - 0x10]
    r14 = v6794;

    // 0x180aa6443: imul rcx, r14
    rcx = t172;

    // 0x180aa6447: add rcx, rax
    rcx = t173;

    // 0x180aa644a: mov r12, qword ptr [rbp - 0x70]
    r12 = v2792;

    // 0x180aa648b: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3100;

    // 0x180aa6492: xor r11, r13
    r11 = t174;

    // 0x180aa6495: mov r15, r11
    r15 = v7178;

    // 0x180aa6498: neg r15
    r15 = t175;

    // 0x180aa649b: mov rax, r8
    rax = v6874;

    // 0x180aa649e: sub rax, r11
    rax = t176;

    // 0x180aa64a1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2973;

    // 0x180aa64a5: imul rax, rdx
    rax = v7197;

    // 0x180aa64a9: mov rcx, r15
    rcx = v7187;

    // 0x180aa64ac: sub rcx, rax
    rcx = t177;

    // 0x180aa64af: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2833;

    // 0x180aa64b6: add rsi, rcx
    rsi = t178;

    // 0x180aa64b9: xor r13, r10
    r13 = t179;

    // 0x180aa64bc: add r13, rcx
    r13 = t180;

    // 0x180aa64bf: add rax, r11
    rax = t181;

    // 0x180aa64c2: mov r8, r9
    r8 = v6268;

    // 0x180aa64c5: mov rcx, r9
    rcx = v6268;

    // 0x180aa64cc: add rax, rcx
    rax = v7246;

    // 0x180aa64cf: sub r13, rcx
    r13 = v7238;

    // 0x180aa64d2: sub rsi, rcx
    rsi = v7223;

    // 0x180aa64d5: mov rcx, rsi
    rcx = v7278;

    // 0x180aa64d8: imul r13, qword ptr [rbp - 0x18]
    r13 = t182;

    // 0x180aa64dd: add rax, r13
    rax = t183;

    // 0x180aa64e0: sub rcx, r13
    rcx = t184;

    // 0x180aa64e3: imul rcx, r14
    rcx = t185;

    // 0x180aa64e7: add rcx, rax
    rcx = t186;

    // 0x180aa64ef: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2846;

    // 0x180aa64f6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3812;

    // 0x180aa64fd: sub rcx, rsi
    rcx = v7331;

    // 0x180aa6500: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3731;

    // 0x180aa6514: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5787;

    // 0x180aa651e: or r9, qword ptr [rbp - 0x90]
    r9 = v3757;

    // 0x180aa6525: imul r9, rdi
    r9 = v7345;

    // 0x180aa6529: mov rax, rcx
    rax = v7335;

    // 0x180aa6536: imul rax, rdx
    rax = v7400;

    // 0x180aa653d: mov r13, qword ptr [rbp - 0x100]
    r13 = v3022;

    // 0x180aa6544: sub r13, rax
    r13 = t187;

    // 0x180aa6547: mov rdx, rax
    rdx = v7412;

    // 0x180aa654a: sub r13, rsi
    r13 = v7422;

    // 0x180aa654d: mov r9, qword ptr [rbp - 0x68]
    r9 = v3139;

    // 0x180aa6551: sub r9, rsi
    r9 = v7440;

    // 0x180aa6554: lea rcx, [rax + rsi]
    rcx = v7412;

    // 0x180aa6566: mov rax, rdi
    rax = v7454;

    // 0x180aa656c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4585;

    // 0x180aa6576: add rax, r9
    rax = t188;

    // 0x180aa6579: add rsi, r9
    rsi = t189;

    // 0x180aa657c: mov r9, r13
    r9 = v7432;

    // 0x180aa657f: mov rdx, r8
    rdx = v7254;

    // 0x180aa658d: sub rax, r9
    rax = v7481;

    // 0x180aa659a: add rax, r8
    rax = t190;

    // 0x180aa659d: imul rax, rbx
    rax = v7526;

    // 0x180aa65a1: sub rsi, r9
    rsi = v7489;

    // 0x180aa65a4: add r9, rax
    r9 = v7534;

    // 0x180aa65a7: sub rsi, rax
    rsi = t191;

    // 0x180aa65aa: add rcx, r9
    rcx = t192;

    // 0x180aa65ad: mov rax, r13
    rax = v7432;

    // 0x180aa65b0: sub rax, r9
    rax = t193;

    // 0x180aa65b3: mov r14, qword ptr [rbp - 0x50]
    r14 = v6673;

    // 0x180aa65b7: imul rsi, r14
    rsi = t194;

    // 0x180aa65bb: add rcx, rsi
    rcx = t195;

    // 0x180aa65be: sub rax, rsi
    rax = t196;

    // 0x180aa65c1: mov r12, qword ptr [rbp - 0x10]
    r12 = v6794;

    // 0x180aa65c5: imul rax, r12
    rax = t197;

    // 0x180aa65c9: add rax, rcx
    rax = t198;

    // 0x180aa65cc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2792;

    // 0x180aa65d7: mov r8, qword ptr [rbp - 0x40]
    r8 = v3048;

    // 0x180aa65db: mov rax, r8
    rax = v7629;

    // 0x180aa65de: sub rax, r11
    rax = t199;

    // 0x180aa65e1: mov r9, rdx
    r9 = v7499;

    // 0x180aa65e4: or r9, qword ptr [rbp - 0x28]
    r9 = v2973;

    // 0x180aa65e8: imul r9, rax
    r9 = v7633;

    // 0x180aa65ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3881;

    // 0x180aa65f8: mov r13, qword ptr [rbp - 8]
    r13 = v5395;

    // 0x180aa6601: sub r15, r9
    r15 = t200;

    // 0x180aa6604: lea rdx, [r15 + r13]
    rdx = v7682;

    // 0x180aa6608: imul rdx, rbx
    rdx = v7690;

    // 0x180aa660c: add r9, rdx
    r9 = t201;

    // 0x180aa660f: shr r8, cl
    r8 = t202;

    // 0x180aa6612: add r15, r8
    r15 = t203;

    // 0x180aa6615: sub r15, rdx
    r15 = t204;

    // 0x180aa6618: add r11, r9
    r11 = t205;

    // 0x180aa661b: sub rax, r9
    rax = t206;

    // 0x180aa661e: mov rsi, r14
    rsi = v7580;

    // 0x180aa6621: imul r15, r14
    r15 = t207;

    // 0x180aa6625: add r11, r15
    r11 = t208;

    // 0x180aa6628: sub rax, r15
    rax = t209;

    // 0x180aa662b: mov r15, r12
    r15 = v7602;

    // 0x180aa662e: imul rax, r12
    rax = t210;

    // 0x180aa6632: add rax, r11
    rax = t211;

    // 0x180aa6635: mov r12, qword ptr [rbp - 0x70]
    r12 = v2792;

    // 0x180aa6641: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3074;

    // 0x180aa6648: mov rax, qword ptr [rbp - 0x78]
    rax = v2807;

    // 0x180aa664c: sub rcx, rax
    rcx = t212;

    // 0x180aa664f: mov r11, qword ptr [rbp - 0x28]
    r11 = v2973;

    // 0x180aa6653: imul rcx, r11
    rcx = v7796;

    // 0x180aa6657: add rcx, rax
    rcx = t213;

    // 0x180aa665a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3061;

    // 0x180aa6661: sub rdx, rcx
    rdx = t214;

    // 0x180aa6664: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7254;

    // 0x180aa666b: mov rax, r14
    rax = v7828;

    // 0x180aa6672: sub r13, rcx
    r13 = t215;

    // 0x180aa6675: sub r13, rax
    r13 = v7836;

    // 0x180aa6678: imul r13, rbx
    r13 = v7844;

    // 0x180aa667c: sub r8, rcx
    r8 = t216;

    // 0x180aa667f: sub r8, rax
    r8 = v7856;

    // 0x180aa6682: add rax, r13
    rax = v7852;

    // 0x180aa6685: sub r8, r13
    r8 = t217;

    // 0x180aa6688: add rcx, rax
    rcx = t218;

    // 0x180aa668b: sub rdx, rax
    rdx = t219;

    // 0x180aa668e: imul r8, rsi
    r8 = t220;

    // 0x180aa6692: add rcx, r8
    rcx = t221;

    // 0x180aa6695: sub rdx, r8
    rdx = t222;

    // 0x180aa6698: imul rdx, r15
    rdx = t223;

    // 0x180aa669c: add rdx, rcx
    rdx = t224;

    // 0x180aa66a7: mov rax, qword ptr [rbp - 0x118]
    rax = v3087;

    // 0x180aa66b1: or rsi, r15
    rsi = t225;

    // 0x180aa66b4: or rbx, rsi
    rbx = t226;

    // 0x180aa66b7: imul r10, rbx
    r10 = t227;

    // 0x180aa66bb: add r10, rax
    r10 = t228;

    // 0x180aa66c6: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4179;

    // 0x180aa66cd: mov rax, qword ptr [rbp - 8]
    rax = v5395;

    // 0x180aa66d1: sub rdx, rax
    rdx = v7994;

    // 0x180aa66d4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3126;

    // 0x180aa66d8: sub rcx, rax
    rcx = v8006;

    // 0x180aa66df: add rax, rdx
    rax = v8016;

    // 0x180aa66e2: sub rcx, rdx
    rcx = v8008;

    // 0x180aa66e5: or rbx, r14
    rbx = v7964;

    // 0x180aa66ec: add rbx, rax
    rbx = v8020;

    // 0x180aa670e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6615;

    // 0x180aa6714: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3851;

    // 0x180aa671b: or rcx, rsi
    rcx = v7957;

    // 0x180aa671e: or rcx, rdx
    rcx = v8104;

    // 0x180aa6721: imul rcx, rax
    rcx = t229;

    // 0x180aa6725: add rdi, qword ptr [rbp - 0x68]
    rdi = t230;

    // 0x180aa6733: add rdi, rax
    rdi = t231;

    // 0x180aa6736: add rdi, rcx
    rdi = t232;

    // 0x180aa674b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x180aa6755: imul rax, r15
    rax = t233;

    // 0x180aa6763: add rcx, rax
    rcx = t234;

    // 0x180aa6791: imul rax, r11
    rax = v8225;

    // 0x180aa67a6: sub rax, rcx
    rax = v8227;

    // 0x180aa67b6: imul rdx, qword ptr [rbp - 0x18]
    rdx = t235;

    // 0x180aa67bb: sub rax, rdx
    rax = t236;

    // 0x180aa67c8: add rsi, rax
    rsi = t237;

    // 0x180aa67cb: imul rsi, r15
    rsi = t238;

    // 0x180aa67cf: add rcx, qword ptr [rbp - 0x120]
    rcx = v3003;

    // 0x180aa67d6: add rcx, rdx
    rcx = t239;

    // 0x180aa67d9: add rcx, rsi
    rcx = t240;

    // 0x180aa67e6: add rax, rcx
    rax = t241;

    // 0x180aa67e9: add rax, qword ptr [rbp - 0x38]
    rax = t242;

    // 0x180aa67f4: pop rbp
    rbp = v2057;

    // 0x180c24141: mov rbp, rsp
    rbp = v8344;

    // 0x180c2414b: mov rax, qword ptr [r12]
    rax = v6819;

    // 0x180c24153: mov r10, qword ptr [r12 + 0x198]
    r10 = v8177;

    // 0x180c24165: xor rcx, r10
    rcx = t243;

    // 0x180c24177: seta dl
    rdx = t244;

    // 0x180c2417a: mov rdi, rdx
    rdi = v8407;

    // 0x180c24181: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c24194: xor rdx, r10
    rdx = t245;

    // 0x180c24197: sub rdx, rcx
    rdx = t246;

    // 0x180c241a4: add rax, rdx
    rax = t247;

    // 0x180c241a7: imul rax, rdi
    rax = t248;

    // 0x180c241ba: seta sil
    rsi = t249;

    // 0x180c241be: mov r9, rsi
    r9 = v8483;

    // 0x180c241c5: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180c241db: mov rdx, rsi
    rdx = v8502;

    // 0x180c241de: sub rdx, rcx
    rdx = t250;

    // 0x180c241e1: sub rdx, rax
    rdx = t251;

    // 0x180c241ee: add rsi, rdx
    rsi = t252;

    // 0x180c241f1: mov rdx, qword ptr [r12 + 0x38]
    rdx = v7106;

    // 0x180c241fa: add rcx, rdi
    rcx = t253;

    // 0x180c241fd: mov r8, rdi
    r8 = v8498;

    // 0x180c24204: add rcx, rax
    rcx = t254;

    // 0x180c24207: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c24213: imul rsi, r9
    rsi = t255;

    // 0x180c24217: add rcx, rsi
    rcx = t256;

    // 0x180c2421a: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180c24222: xor rax, qword ptr [r12 + 0xf8]
    rax = t257;

    // 0x180c24231: mov rax, qword ptr [r12 + 0x78]
    rax = v7312;

    // 0x180c2423d: mov rax, qword ptr [r12 + 0x80]
    rax = v7608;

    // 0x180c2424c: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180c2425b: mov rax, qword ptr [r12 + 0xb8]
    rax = v7771;

    // 0x180c2426a: mov rax, qword ptr [r12 + 0xc8]
    rax = v7928;

    // 0x180c24279: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c24288: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180c24297: mov rax, qword ptr [r12 + 0x170]
    rax = v8047;

    // 0x180c242bb: mov rdx, r11
    rdx = v8742;

    // 0x180c242be: xor rdx, rax
    rdx = v8744;

    // 0x180c242c5: mov rcx, rdx
    rcx = v8755;

    // 0x180c242cc: mov rsi, rdx
    rsi = v8755;

    // 0x180c242dd: mov rdi, rsi
    rdi = v8791;

    // 0x180c242ea: mov rdx, r11
    rdx = v8742;

    // 0x180c242ed: xor rdx, rax
    rdx = v8797;

    // 0x180c242f4: mov rcx, rdx
    rcx = v8808;

    // 0x180c242fb: mov rsi, rdx
    rsi = v8808;

    // 0x180c2430f: mov r9, rdi
    r9 = v8795;

    // 0x180c24329: mov rdx, r11
    rdx = v8742;

    // 0x180c2432c: xor rdx, rax
    rdx = v8866;

    // 0x180c24333: mov rcx, rdx
    rcx = v8877;

    // 0x180c2433a: mov rsi, rdx
    rsi = v8877;

    // 0x180c2434e: mov r14, r9
    r14 = v8855;

    // 0x180c2436c: mov rsi, r10
    rsi = v8379;

    // 0x180c24373: xor r9, r10
    r9 = t258;

    // 0x180c2438a: sub r10, r9
    r10 = t259;

    // 0x180c2438f: or rcx, rdi
    rcx = v8859;

    // 0x180c2439f: mov rdi, r11
    rdi = v8742;

    // 0x180c243a2: xor rdi, rdx
    rdi = v9004;

    // 0x180c243a9: mov rcx, rdi
    rcx = v9015;

    // 0x180c243b0: mov r8, rdi
    r8 = v9015;

    // 0x180c243e9: xor rdx, rsi
    rdx = t260;

    // 0x180c243f7: lea rsi, [r10 + rax]
    rsi = t261;

    // 0x180c243fb: sub rax, rdx
    rax = t262;

    // 0x180c24408: add r14, rax
    r14 = t263;

    // 0x180c2440b: imul rsi, rcx
    rsi = v9125;

    // 0x180c24413: mov r12, r11
    r12 = v8742;

    // 0x180c24416: mov r8, r11
    r8 = v8742;

    // 0x180c2441d: mov rax, r11
    rax = v8742;

    // 0x180c24444: sub rax, r11
    rax = v9215;

    // 0x180c24471: mov rdx, r12
    rdx = v9160;

    // 0x180c24474: xor rdx, rbx
    rdx = v9286;

    // 0x180c2447b: mov rcx, rdx
    rcx = v9297;

    // 0x180c24482: mov rax, rdx
    rax = v9297;

    // 0x180c24489: shr rax, cl
    rax = v9312;

    // 0x180c244a0: mov r13, r12
    r13 = v9160;

    // 0x180c244a3: xor r13, rbx
    r13 = v9344;

    // 0x180c244aa: mov rcx, r13
    rcx = v9355;

    // 0x180c244b1: mov rsi, r13
    rsi = v9355;

    // 0x180c244dc: mov rdx, r12
    rdx = v9160;

    // 0x180c244df: xor rdx, r13
    rdx = v9411;

    // 0x180c244e6: mov rcx, rdx
    rcx = v9422;

    // 0x180c244ed: mov rax, rdx
    rax = v9422;

    // 0x180c2450b: mov rdx, r12
    rdx = v9160;

    // 0x180c2450e: xor rdx, rdi
    rdx = v9469;

    // 0x180c24515: mov rcx, rdx
    rcx = v9480;

    // 0x180c2451c: mov r13, rdx
    r13 = v9480;

    // 0x180c2455a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8379;

    // 0x180c2455e: mov r15d, ecx
    r15 = t264;

    // 0x180c24561: xor r15b, 1
    r15 = t265;

    // 0x180c24565: mov ecx, r15d
    rcx = t266;

    // 0x180c24568: xor cl, al
    rcx = t267;

    // 0x180c2456a: and cl, r11b
    rcx = t268;

    // 0x180c2456d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9145;

    // 0x180c24571: add r9, rdi
    r9 = t269;

    // 0x180c24574: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9096;

    // 0x180c24578: sub rdx, r9
    rdx = t270;

    // 0x180c24585: add rsi, rdx
    rsi = t271;

    // 0x180c24588: xor cl, al
    rcx = t272;

    // 0x180c24591: imul r14, rax
    r14 = v9137;

    // 0x180c24595: add rsi, r14
    rsi = t273;

    // 0x180c24598: add r10, qword ptr [rbp - 0x18]
    r10 = t274;

    // 0x180c2459c: sub r10, rdi
    r10 = t275;

    // 0x180c2459f: imul rsi, qword ptr [rbp - 8]
    rsi = t276;

    // 0x180c245a4: sub r10, rsi
    r10 = t277;

    // 0x180c245a7: mov rax, qword ptr [rbp - 0x58]
    rax = v8498;

    // 0x180c245ab: add r9, rax
    r9 = t278;

    // 0x180c245ae: add r9, rsi
    r9 = t279;

    // 0x180c245b1: imul r10, qword ptr [rbp - 0x10]
    r10 = t280;

    // 0x180c245b6: add r9, r10
    r9 = t281;

    // 0x180c245d1: lea rcx, [r12 + rax]
    rcx = v9728;

    // 0x180c245fc: mov rcx, rdx
    rcx = v9726;

    // 0x180c24603: mov r10, rdx
    r10 = v9785;

    // 0x180c24606: mov rdx, rcx
    rdx = v9783;

    // 0x180c2460c: mov rsi, rcx
    rsi = v9783;

    // 0x180c24615: mov rdi, r12
    rdi = v9160;

    // 0x180c24618: sub rdi, rcx
    rdi = v9820;

    // 0x180c2461b: mov r9, rcx
    r9 = v9783;

    // 0x180c24625: mov rcx, rdi
    rcx = v9822;

    // 0x180c24642: add rdi, rsi
    rdi = v9892;

    // 0x180c2465a: mov rsi, r9
    rsi = v9830;

    // 0x180c2465d: sub rsi, r12
    rsi = v9941;

    // 0x180c24667: mov r9, r12
    r9 = v9160;

    // 0x180c24694: or r8, rcx
    r8 = v9845;

    // 0x180c246b1: mov rbx, r8
    rbx = v10047;

    // 0x180c246b4: xor rbx, r10
    rbx = v10083;

    // 0x180c246bb: mov rcx, rbx
    rcx = v10094;

    // 0x180c246c2: mov rdi, rbx
    rdi = v10094;

    // 0x180c246e5: mov r14, r8
    r14 = v10047;

    // 0x180c246e8: xor r14, rbx
    r14 = v10150;

    // 0x180c246ef: mov rcx, r14
    rcx = v10161;

    // 0x180c246f6: mov r10, r14
    r10 = v10161;

    // 0x180c24714: mov r12, r8
    r12 = v10047;

    // 0x180c24717: xor r12, r14
    r12 = v10208;

    // 0x180c2471e: mov rcx, r12
    rcx = v10219;

    // 0x180c24725: mov rbx, r12
    rbx = v10219;

    // 0x180c24750: xor r8, r10
    r8 = v10275;

    // 0x180c24757: mov rcx, r8
    rcx = v10284;

    // 0x180c2475e: mov r14, r8
    r14 = v10284;

    // 0x180c2479b: xor r15b, cl
    r15 = t282;

    // 0x180c2479e: and r15b, dl
    r15 = t283;

    // 0x180c247a1: xor r15b, cl
    r15 = t284;

    // 0x180c247af: or rcx, qword ptr [rbp - 0x30]
    rcx = v10395;

    // 0x180c247b3: imul rcx, r11
    rcx = v9775;

    // 0x180c247b7: mov r8, qword ptr [rbp - 0x60]
    r8 = v8422;

    // 0x180c247bb: mov rsi, r8
    rsi = v10419;

    // 0x180c247c8: and rsi, rdi
    rsi = t285;

    // 0x180c247cb: lea rdx, [r8 + 8]
    rdx = t286;

    // 0x180c247cf: and rdx, rdi
    rdx = t287;

    // 0x180c247d2: mov rdi, r8
    rdi = v10419;

    // 0x180c247d5: shr rdi, 0x23
    rdi = t288;

    // 0x180c247dc: adc edi, 0
    rdi = t289;

    // 0x180c247e2: shl rdi, 0x23
    rdi = t290;

    // 0x180c247e6: sub rdx, rcx
    rdx = t291;

    // 0x180c247e9: add rdx, rdi
    rdx = t292;

    // 0x180c247ec: mov r11, qword ptr [rbp - 8]
    r11 = v8407;

    // 0x180c247f0: imul rdx, r11
    rdx = t293;

    // 0x180c247f4: lea eax, [r8 + 8]
    rax = t294;

    // 0x180c247f8: and eax, 0x1fffffff
    rax = t295;

    // 0x180c247fd: mov rdi, r8
    rdi = v10419;

    // 0x180c24800: mov r10, r8
    r10 = v10419;

    // 0x180c24803: shr rdi, 0x1d
    rdi = t296;

    // 0x180c2480c: setb sil
    rsi = t297;

    // 0x180c24810: add edi, esi
    rdi = t298;

    // 0x180c24812: mov r8, rdi
    r8 = v10544;

    // 0x180c24815: shl r8, 0x1d
    r8 = t299;

    // 0x180c24819: or rax, r8
    rax = t300;

    // 0x180c2481c: mov r8, r10
    r8 = v10517;

    // 0x180c2481f: shr r8, 0x3a
    r8 = t301;

    // 0x180c24829: sete bl
    rbx = t302;

    // 0x180c2482c: and sil, bl
    rsi = t303;

    // 0x180c2482f: add sil, r8b
    rsi = t304;

    // 0x180c2483c: and rdi, rax
    rdi = t305;

    // 0x180c2483f: movzx eax, sil
    rax = t306;

    // 0x180c24843: shl rax, 0x3a
    rax = t307;

    // 0x180c24847: sub rdi, rcx
    rdi = t308;

    // 0x180c2484a: add rdi, rax
    rdi = t309;

    // 0x180c2484d: sub rdi, rdx
    rdi = t310;

    // 0x180c24850: add rdx, rcx
    rdx = t311;

    // 0x180c24853: mov r12, qword ptr [rbp - 0x10]
    r12 = v8483;

    // 0x180c24857: imul rdi, r12
    rdi = t312;

    // 0x180c24863: mov rax, qword ptr [rbp - 0x58]
    rax = v8498;

    // 0x180c2487b: mov r15, qword ptr [rbp - 0x38]
    r15 = v8379;

    // 0x180c2487f: xor rcx, r15
    rcx = t313;

    // 0x180c24882: add rcx, rax
    rcx = t314;

    // 0x180c2488f: add rdx, rcx
    rdx = t315;

    // 0x180c2489c: xor rcx, r15
    rcx = t316;

    // 0x180c2489f: add rcx, rax
    rcx = t317;

    // 0x180c248a2: imul rdx, r11
    rdx = t318;

    // 0x180c248a6: add rdi, rdx
    rdi = t319;

    // 0x180c248b0: sub rcx, rdx
    rcx = t320;

    // 0x180c248bd: add rbx, rcx
    rbx = t321;

    // 0x180c248ca: xor rax, r15
    rax = t322;

    // 0x180c248d7: mov rsi, r9
    rsi = v9962;

    // 0x180c248da: xor rsi, rdx
    rsi = v10780;

    // 0x180c248e1: mov rcx, rsi
    rcx = v10791;

    // 0x180c248e8: mov rdi, rsi
    rdi = v10791;

    // 0x180c248fc: add r13, rax
    r13 = t323;

    // 0x180c24917: mov r9, qword ptr [rbp - 0x70]
    r9 = v8727;

    // 0x180c2491b: mov rsi, r9
    rsi = v10854;

    // 0x180c2491e: xor rsi, rax
    rsi = v10852;

    // 0x180c24925: mov rcx, rsi
    rcx = v10865;

    // 0x180c2492c: mov rdx, rsi
    rdx = v10865;

    // 0x180c2493a: mov r11, rdi
    r11 = v10894;

    // 0x180c24955: mov rdi, r9
    rdi = v10854;

    // 0x180c24958: xor rdi, rsi
    rdi = v10925;

    // 0x180c2495f: mov rcx, rdi
    rcx = v10936;

    // 0x180c24966: mov rax, rdi
    rax = v10936;

    // 0x180c24991: mov rdi, r9
    rdi = v10854;

    // 0x180c24994: xor rdi, rdx
    rdi = v10992;

    // 0x180c2499b: mov rcx, rdi
    rcx = v11003;

    // 0x180c249a2: mov r8, rdi
    r8 = v11003;

    // 0x180c249a9: shr r8, cl
    r8 = v11018;

    // 0x180c249c3: imul rbx, r12
    rbx = t324;

    // 0x180c249ce: mov r14, qword ptr [rbp - 0x18]
    r14 = v10659;

    // 0x180c249d2: sub r13, r14
    r13 = v10822;

    // 0x180c249d5: imul r13, r12
    r13 = t325;

    // 0x180c249d9: add r13, r14
    r13 = v11084;

    // 0x180c249e9: imul rsi, qword ptr [rbp - 0x30]
    rsi = v11098;

    // 0x180c249fb: mov rdx, qword ptr [rbp - 8]
    rdx = v8407;

    // 0x180c249ff: and r15d, edx
    r15 = t326;

    // 0x180c24a09: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9641;

    // 0x180c24a0d: and dil, dl
    rdi = t327;

    // 0x180c24a10: mov r8, rdx
    r8 = v11120;

    // 0x180c24a13: movzx edx, dil
    rdx = t328;

    // 0x180c24a1e: or rdx, r15
    rdx = t329;

    // 0x180c24a25: imul r11, rdx
    r11 = t330;

    // 0x180c24a2c: sete bl
    rbx = t331;

    // 0x180c24a39: mov rdi, r9
    rdi = v10854;

    // 0x180c24a3c: xor rdi, rdx
    rdi = v11198;

    // 0x180c24a43: mov rcx, rdi
    rcx = v11209;

    // 0x180c24a4a: mov r10, rdi
    r10 = v11209;

    // 0x180c24a54: and bl, r8b
    rbx = t331;

    // 0x180c24a7b: mov r8, rdx
    r8 = v11279;

    // 0x180c24a8c: xor r9, rdx
    r9 = v11299;

    // 0x180c24a93: mov rcx, r9
    rcx = v11308;

    // 0x180c24a9a: mov rbx, r9
    rbx = v11308;

    // 0x180c24aae: lea r15, [rsi + r11]
    r15 = t332;

    // 0x180c24ab2: sub rbx, r15
    rbx = t333;

    // 0x180c24abf: add r10, rbx
    r10 = t334;

    // 0x180c24ad0: mov r12, r14
    r12 = v11074;

    // 0x180c24ad3: xor r12, rbx
    r12 = v11379;

    // 0x180c24ada: mov rcx, r12
    rcx = v11390;

    // 0x180c24ae1: mov rdx, r12
    rdx = v11390;

    // 0x180c24af5: sub r8, r15
    r8 = t335;

    // 0x180c24af8: sub r8, r10
    r8 = v11421;

    // 0x180c24b0c: mov rax, r14
    rax = v11074;

    // 0x180c24b0f: xor rax, r12
    rax = v11448;

    // 0x180c24b16: mov rcx, rax
    rcx = v11459;

    // 0x180c24b1d: mov rbx, rax
    rbx = v11459;

    // 0x180c24b3b: mov rax, r14
    rax = v11074;

    // 0x180c24b3e: xor rax, rdi
    rax = v11506;

    // 0x180c24b45: mov rcx, rax
    rcx = v11517;

    // 0x180c24b4c: mov r12, rax
    r12 = v11517;

    // 0x180c24b7a: mov r9, qword ptr [rbp - 0x10]
    r9 = v8483;

    // 0x180c24b7e: mov ebx, r9d
    rbx = t336;

    // 0x180c24b81: and bl, byte ptr [rbp - 0x38]
    rbx = t337;

    // 0x180c24b84: movzx edi, bl
    rdi = t338;

    // 0x180c24b8b: imul r8, rdi
    r8 = t339;

    // 0x180c24b92: sete bl
    rbx = t340;

    // 0x180c24b9f: mov rdi, r14
    rdi = v11074;

    // 0x180c24ba2: xor rdi, rax
    rdi = v11622;

    // 0x180c24ba9: mov rcx, rdi
    rcx = v11633;

    // 0x180c24bb0: mov r12, rdi
    r12 = v11633;

    // 0x180c24bba: and bl, r9b
    rbx = t340;

    // 0x180c24be5: mov rdi, r14
    rdi = v11074;

    // 0x180c24be8: xor rdi, rax
    rdi = v11706;

    // 0x180c24bef: mov rcx, rdi
    rcx = v11717;

    // 0x180c24bf6: mov r12, rdi
    r12 = v11717;

    // 0x180c24c10: sub r12, r15
    r12 = t341;

    // 0x180c24c13: sub r12, r10
    r12 = v11773;

    // 0x180c24c16: sub r12, r8
    r12 = t342;

    // 0x180c24c23: add rax, r12
    rax = t343;

    // 0x180c24c26: add rsi, qword ptr [rbp - 0x80]
    rsi = t344;

    // 0x180c24c2a: add rsi, r11
    rsi = t345;

    // 0x180c24c2d: add rsi, r10
    rsi = v11815;

    // 0x180c24c30: add rsi, r8
    rsi = t346;

    // 0x180c24c3d: add rcx, rsi
    rcx = t347;

    // 0x180c24c44: mov r12, r9
    r12 = v11748;

    // 0x180c24c4e: add rcx, rax
    rcx = v11841;

    // 0x180c24c5d: mov rdx, rcx
    rdx = v11885;

    // 0x180c24c60: or rdx, rax
    rdx = v11887;

    // 0x180c24c66: lea rsi, [rcx + rax]
    rsi = v11887;

    // 0x180c24c73: add rdx, rcx
    rdx = v11898;

    // 0x180c24c94: or rdx, rdi
    rdx = v11957;

    // 0x180c24c9a: mov rsi, rcx
    rsi = v11980;

    // 0x180c24c9d: or rsi, rax
    rsi = v11887;

    // 0x180c24ca0: add rax, rcx
    rax = v11887;

    // 0x180c24caf: add rsi, rcx
    rsi = v11999;

    // 0x180c24cc6: or rsi, rdi
    rsi = v12056;

    // 0x180c24cd3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9783;

    // 0x180c24cda: mov r10, rbx
    r10 = v12079;

    // 0x180c24cdd: xor r10, r8
    r10 = v12077;

    // 0x180c24ce4: mov rcx, r10
    rcx = v12090;

    // 0x180c24ceb: mov rdi, r10
    rdi = v12090;

    // 0x180c24cff: mov r11, rbx
    r11 = v12079;

    // 0x180c24d02: xor r11, r9
    r11 = v12119;

    // 0x180c24d09: mov rcx, r11
    rcx = v12130;

    // 0x180c24d10: mov rax, r11
    rax = v12130;

    // 0x180c24d42: mov r9, rbx
    r9 = v12079;

    // 0x180c24d45: xor r9, rdi
    r9 = v12197;

    // 0x180c24d4c: mov rcx, r9
    rcx = v12208;

    // 0x180c24d53: mov r10, r9
    r10 = v12208;

    // 0x180c24d74: sub rsi, rdx
    rsi = v12070;

    // 0x180c24d8a: mov r9, rbx
    r9 = v12079;

    // 0x180c24d8d: xor r9, r8
    r9 = v12288;

    // 0x180c24d94: mov rcx, r9
    rcx = v12299;

    // 0x180c24d9b: mov r10, r9
    r10 = v12299;

    // 0x180c24da5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10734;

    // 0x180c24dac: mov r11, qword ptr [rbp - 0x90]
    r11 = v11059;

    // 0x180c24dd5: or rax, qword ptr [rbp - 0xb0]
    rax = v10395;

    // 0x180c24de4: mov r8, qword ptr [rbp - 0x50]
    r8 = v8549;

    // 0x180c24de8: sub r8, rdi
    r8 = v12400;

    // 0x180c24deb: mov rcx, r8
    rcx = v12402;

    // 0x180c24dee: mov r10, r8
    r10 = v12402;

    // 0x180c24df1: mov r9, qword ptr [rbp - 0x30]
    r9 = v9076;

    // 0x180c24df5: imul rcx, r9
    rcx = v12410;

    // 0x180c24df9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v8662;

    // 0x180c24e00: sub r11, rdi
    r11 = v12420;

    // 0x180c24e03: sub r11, rcx
    r11 = t348;

    // 0x180c24e06: mov r13, qword ptr [rbp - 0x28]
    r13 = v11167;

    // 0x180c24e0a: imul r11, r13
    r11 = t349;

    // 0x180c24e0e: sub r10, rcx
    r10 = t350;

    // 0x180c24e11: sub r10, r11
    r10 = t351;

    // 0x180c24e14: mov r8, qword ptr [rbp - 0x60]
    r8 = v8422;

    // 0x180c24e18: sub r8, rdi
    r8 = v12460;

    // 0x180c24e1b: sub r8, rcx
    r8 = t352;

    // 0x180c24e1e: add rcx, rdx
    rcx = v12416;

    // 0x180c24e21: add rcx, rsi
    rcx = v12478;

    // 0x180c24e24: mov r15, qword ptr [rbp - 0x20]
    r15 = v11279;

    // 0x180c24e2c: sub r8, r10
    r8 = v12470;

    // 0x180c24e2f: sub r8, r11
    r8 = t353;

    // 0x180c24e32: add rcx, r11
    rcx = t354;

    // 0x180c24e35: add rcx, r10
    rcx = v12516;

    // 0x180c24e38: or r12, qword ptr [rbp - 8]
    r12 = v11596;

    // 0x180c24e3c: imul r8, r12
    r8 = t355;

    // 0x180c24e40: add rcx, r8
    rcx = t356;

    // 0x180c24e43: mov r14, qword ptr [rbp - 0xe8]
    r14 = v7779;

    // 0x180c24e4a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11866;

    // 0x180c24e55: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8618;

    // 0x180c24e5c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8636;

    // 0x180c24e63: sub rdi, rdx
    rdi = t357;

    // 0x180c24e66: mov rcx, r9
    rcx = v12414;

    // 0x180c24e69: mov r11, r9
    r11 = v12414;

    // 0x180c24e6c: imul rcx, rdi
    rcx = v12581;

    // 0x180c24e70: add rdx, rcx
    rdx = t358;

    // 0x180c24e73: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8675;

    // 0x180c24e7a: sub rsi, rdx
    rsi = t359;

    // 0x180c24e7d: imul rsi, r13
    rsi = t360;

    // 0x180c24e81: add rcx, rsi
    rcx = t361;

    // 0x180c24e84: sub rdi, rcx
    rdi = t362;

    // 0x180c24e8b: mov r9, qword ptr [rbp - 0x18]
    r9 = v10659;

    // 0x180c24e8f: mov rcx, r9
    rcx = v12639;

    // 0x180c24e92: sub rcx, rdx
    rcx = t363;

    // 0x180c24e95: sub rcx, rdi
    rcx = v12643;

    // 0x180c24e98: sub rcx, rsi
    rcx = t364;

    // 0x180c24e9b: add rsi, rdx
    rsi = t365;

    // 0x180c24e9e: add rsi, rdi
    rsi = v12667;

    // 0x180c24ea1: imul rcx, r12
    rcx = t366;

    // 0x180c24ea9: add rsi, rcx
    rsi = t367;

    // 0x180c24eb0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9943;

    // 0x180c24ecc: mov rdx, rcx
    rdx = v12729;

    // 0x180c24ecf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10021;

    // 0x180c24ee0: or rcx, rdx
    rcx = v12744;

    // 0x180c24ee3: mov r10, qword ptr [rbp - 0x40]
    r10 = v10054;

    // 0x180c24eeb: add r10, qword ptr [rbp - 0x48]
    r10 = v9975;

    // 0x180c24ef2: imul r10, rax
    r10 = v12787;

    // 0x180c24ef9: mov r8, qword ptr [rbp - 0x110]
    r8 = v8649;

    // 0x180c24f00: sub r8, r10
    r8 = v12807;

    // 0x180c24f03: mov rdx, r8
    rdx = v12809;

    // 0x180c24f06: imul rdx, r11
    rdx = v12817;

    // 0x180c24f0a: mov r11, rbx
    r11 = v12079;

    // 0x180c24f0d: sub r11, r10
    r11 = v12823;

    // 0x180c24f10: sub r11, rdx
    r11 = t368;

    // 0x180c24f13: imul r11, qword ptr [rbp - 0x98]
    r11 = t369;

    // 0x180c24f1b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8498;

    // 0x180c24f1f: sub rcx, r10
    rcx = v12845;

    // 0x180c24f22: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9096;

    // 0x180c24f26: add rsi, rcx
    rsi = t370;

    // 0x180c24f29: mov rdi, rcx
    rdi = v12847;

    // 0x180c24f2c: sub rsi, rdx
    rsi = t371;

    // 0x180c24f2f: sub rsi, r11
    rsi = t372;

    // 0x180c24f3c: add rcx, rsi
    rcx = t373;

    // 0x180c24f3f: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t374;

    // 0x180c24f51: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8379;

    // 0x180c24f55: xor rsi, rbx
    rsi = t375;

    // 0x180c24f58: add rsi, rdi
    rsi = t376;

    // 0x180c24f5b: sub rsi, rdx
    rsi = t377;

    // 0x180c24f5e: lea rdi, [rdx + r11]
    rdi = t378;

    // 0x180c24f62: sub rsi, r11
    rsi = t379;

    // 0x180c24f65: mov rdx, r8
    rdx = v12809;

    // 0x180c24f68: sub rdx, rdi
    rdx = t380;

    // 0x180c24f6b: sub rdx, rcx
    rdx = t381;

    // 0x180c24f72: sub rsi, rcx
    rsi = t382;

    // 0x180c24f75: sub rsi, rdx
    rsi = v12956;

    // 0x180c24f78: mov r8, rdx
    r8 = v12952;

    // 0x180c24f85: add rdx, rsi
    rdx = t383;

    // 0x180c24f88: add r10, rdi
    r10 = v12924;

    // 0x180c24f8b: add r10, rcx
    r10 = t384;

    // 0x180c24f8e: add r10, r8
    r10 = v12992;

    // 0x180c24f91: imul rdx, r12
    rdx = t385;

    // 0x180c24f95: mov rcx, rbx
    rcx = v12899;

    // 0x180c24f98: xor cl, 0x9f
    rcx = t386;

    // 0x180c24f9b: add cl, 0xa1
    rcx = t387;

    // 0x180c24fa8: mov r13, qword ptr [rbp - 0x70]
    r13 = v8727;

    // 0x180c24fac: mov rdi, r13
    rdi = v13031;

    // 0x180c24fb3: add rdi, r9
    rdi = v12639;

    // 0x180c24fb6: mov r8, r9
    r8 = v12639;

    // 0x180c24fbc: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9160;

    // 0x180c24fc3: add r10, rdx
    r10 = t388;

    // 0x180c24fcd: sub rbx, r8
    rbx = v13058;

    // 0x180c24fd8: mov r12, qword ptr [rbp - 0x118]
    r12 = v8688;

    // 0x180c24fdf: sub r12, rdx
    r12 = v13098;

    // 0x180c24fec: mov r9, qword ptr [rbp - 0x30]
    r9 = v9076;

    // 0x180c24ff0: imul rax, r9
    rax = v13108;

    // 0x180c24ffe: imul rcx, r9
    rcx = v13116;

    // 0x180c25002: imul r9, r12
    r9 = v13100;

    // 0x180c25006: mov r11, qword ptr [rbp - 0x60]
    r11 = v8422;

    // 0x180c2500a: sub r11, rdx
    r11 = v13126;

    // 0x180c2500d: sub r11, r9
    r11 = t389;

    // 0x180c25010: mov r15, qword ptr [rbp - 0x28]
    r15 = v11167;

    // 0x180c25014: imul r11, r15
    r11 = t390;

    // 0x180c25018: sub r12, r9
    r12 = t391;

    // 0x180c2501b: sub r12, r11
    r12 = t392;

    // 0x180c2501e: mov r10, qword ptr [rbp - 0x120]
    r10 = v8701;

    // 0x180c25025: sub r10, rdx
    r10 = v13166;

    // 0x180c25028: sub r10, r9
    r10 = t393;

    // 0x180c2502b: add r9, r8
    r9 = v13122;

    // 0x180c2502e: add r9, rbx
    r9 = v13184;

    // 0x180c25031: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11279;

    // 0x180c25039: sub r10, r12
    r10 = v13176;

    // 0x180c2503c: sub r10, r11
    r10 = t394;

    // 0x180c2503f: add r9, r11
    r9 = t395;

    // 0x180c25042: add r9, r12
    r9 = v13222;

    // 0x180c25045: mov r11, qword ptr [rbp - 0x50]
    r11 = v12532;

    // 0x180c25049: imul r10, r11
    r10 = t396;

    // 0x180c2504d: add r9, r10
    r9 = t397;

    // 0x180c25057: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8714;

    // 0x180c2505e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10822;

    // 0x180c25065: sub r8, rdx
    r8 = t398;

    // 0x180c25068: imul r8, r11
    r8 = t399;

    // 0x180c2506c: add r8, rdx
    r8 = t400;

    // 0x180c2508f: add rdx, rdi
    rdx = v13315;

    // 0x180c25092: sub rsi, rdi
    rsi = v13311;

    // 0x180c25095: or r11, rbx
    r11 = v13238;

    // 0x180c2509c: add rsi, rdx
    rsi = v13319;

    // 0x180c250b0: add rdx, qword ptr [rbp - 0x80]
    rdx = t401;

    // 0x180c250b4: add rdx, qword ptr [rbp - 0xc8]
    rdx = t402;

    // 0x180c250d6: imul rdx, r15
    rdx = t403;

    // 0x180c250da: sub rcx, rdx
    rcx = t404;

    // 0x180c250e7: add rsi, rcx
    rsi = t405;

    // 0x180c250ee: sub rcx, rsi
    rcx = v13416;

    // 0x180c250fb: add rdi, rcx
    rdi = t406;

    // 0x180c250fe: imul rdi, qword ptr [rbp - 8]
    rdi = t407;

    // 0x180c25103: sub rcx, rdi
    rcx = t408;

    // 0x180c25110: add r8, rcx
    r8 = t409;

    // 0x180c2511b: add rdx, rax
    rdx = t410;

    // 0x180c2511e: add rdx, rsi
    rdx = v13482;

    // 0x180c25121: add rdx, rdi
    rdx = t411;

    // 0x180c25124: add rdx, r8
    rdx = v13498;

    // 0x180c25127: add rdx, qword ptr [rbp - 0x10]
    rdx = t412;

    // 0x180c25135: add rax, rdx
    rax = t413;

    // 0x180c25138: mov r12, r14
    r12 = v12551;

    // 0x180c25142: pop rbp
    rbp = v8339;

    // 0x18039607b: mov rsp, r12
    rsp = v13532;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12543;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12698;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13065;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7771;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13244;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7975;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13279;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13346;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8140;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v13566;

    // 0x180019c53: mov rbp, rdx
    rbp = v13576;

    // 0x180019c56: mov rsi, rcx
    rsi = v13574;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v11088;

    // 0x180019c6b: mov rdi, r9
    rdi = v13588;

    // 0x180019c6e: imul rdi, rdx
    rdi = t414;

    // 0x180019c72: mov r8, rdi
    r8 = v13754;

    // 0x180019c75: shr r8, 0x20
    r8 = t415;

    // 0x180019c79: mov rcx, rdi
    rcx = v13754;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t416;

    // 0x180019c80: shr r8, cl
    r8 = t417;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v13793;

    // 0x180019c97: sub rcx, r12
    rcx = v13795;

    // 0x180019ca3: xor rdi, r8
    rdi = t418;

    // 0x180019ca6: imul rdi, rdx
    rdi = t419;

    // 0x180019caa: xor rdi, r9
    rdi = t420;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v13791;

    // 0x180019cb8: sub rcx, r13
    rcx = v13845;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v13748;

    // 0x180019cc4: sub rax, r13
    rax = v13793;

    // 0x180019cd1: imul rcx, rdi
    rcx = t421;

    // 0x180019cdf: xor r15, rcx
    r15 = t422;

    // 0x180019ce7: mov rbp, rax
    rbp = v13868;

    // 0x180019cea: mov ecx, r15d
    rcx = t423;

    // 0x180019cfa: imul rcx, rdi
    rcx = t424;

    // 0x180019d08: xor rdx, rcx
    rdx = t425;

    // 0x180019d0b: mov rcx, rdx
    rcx = v13922;

    // 0x180019d0e: xor rcx, rbp
    rcx = v13929;

    // 0x180019d11: add rbp, rax
    rbp = v13868;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t426;

    // 0x180019d23: cmova rbp, rdx
    rbp = t427;

    // 0x180019d31: imul rax, rdi
    rax = t428;

    // 0x180019d44: xor rcx, r9
    rcx = t429;

    // 0x180019d47: xor rcx, rax
    rcx = t430;

    // 0x180019d54: imul rax, rdi
    rax = t431;

    // 0x180019d5f: sub r8, rax
    r8 = t432;

    // 0x180019d62: mov rdx, rbp
    rdx = v13975;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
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
    *(uint8_t*)0x7fff001fee7f = t440;
    *(uint8_t*)0x7fff001fee7e = t441;
    *(uint8_t*)0x7fff001fee7d = t442;
    *(uint8_t*)0x7fff001fee7c = t443;
    *(uint8_t*)0x7fff001fee7b = t444;
    *(uint8_t*)0x7fff001fee7a = t445;
    *(uint8_t*)0x7fff001fee79 = t446;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t447;
    *(uint8_t*)0x7fff001fee26 = t448;
    *(uint8_t*)0x7fff001fee25 = t449;
    *(uint8_t*)0x7fff001fee24 = t450;
    *(uint8_t*)0x7fff001fee23 = t451;
    *(uint8_t*)0x7fff001fee22 = t452;
    *(uint8_t*)0x7fff001fee21 = t453;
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
    *(uint8_t*)0x7fff001feebf = t454;
    *(uint8_t*)0x7fff001feebe = t455;
    *(uint8_t*)0x7fff001feebd = t456;
    *(uint8_t*)0x7fff001feebc = t457;
    *(uint8_t*)0x7fff001feebb = t458;
    *(uint8_t*)0x7fff001feeba = t459;
    *(uint8_t*)0x7fff001feeb9 = t460;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t461;
    *(uint8_t*)0x7fff001feec6 = t462;
    *(uint8_t*)0x7fff001feec5 = t463;
    *(uint8_t*)0x7fff001feec4 = t464;
    *(uint8_t*)0x7fff001feec3 = t465;
    *(uint8_t*)0x7fff001feec2 = t466;
    *(uint8_t*)0x7fff001feec1 = t467;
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
    *(uint8_t*)0x7fff001feee7 = t468;
    *(uint8_t*)0x7fff001feee6 = t469;
    *(uint8_t*)0x7fff001feee5 = t470;
    *(uint8_t*)0x7fff001feee4 = t471;
    *(uint8_t*)0x7fff001feee3 = t472;
    *(uint8_t*)0x7fff001feee2 = t473;
    *(uint8_t*)0x7fff001feee1 = t474;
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
    *(uint8_t*)0x7fff001feeff = t475;
    *(uint8_t*)0x7fff001feefe = t476;
    *(uint8_t*)0x7fff001feefd = t477;
    *(uint8_t*)0x7fff001feefc = t478;
    *(uint8_t*)0x7fff001feefb = t479;
    *(uint8_t*)0x7fff001feefa = t480;
    *(uint8_t*)0x7fff001feef9 = t481;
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
    *(uint8_t*)0x7fff001fef0f = t482;
    *(uint8_t*)0x7fff001fef0e = t483;
    *(uint8_t*)0x7fff001fef0d = t484;
    *(uint8_t*)0x7fff001fef0c = t485;
    *(uint8_t*)0x7fff001fef0b = t486;
    *(uint8_t*)0x7fff001fef0a = t487;
    *(uint8_t*)0x7fff001fef09 = t488;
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
    *(uint8_t*)0x7fff001fef37 = t489;
    *(uint8_t*)0x7fff001fef36 = t490;
    *(uint8_t*)0x7fff001fef35 = t491;
    *(uint8_t*)0x7fff001fef34 = t492;
    *(uint8_t*)0x7fff001fef33 = t493;
    *(uint8_t*)0x7fff001fef32 = t494;
    *(uint8_t*)0x7fff001fef31 = t495;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t496;
    *(uint8_t*)0x7fff001fef66 = t497;
    *(uint8_t*)0x7fff001fef65 = t498;
    *(uint8_t*)0x7fff001fef64 = t499;
    *(uint8_t*)0x7fff001fef63 = t500;
    *(uint8_t*)0x7fff001fef62 = t501;
    *(uint8_t*)0x7fff001fef61 = t502;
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
    *(uint8_t*)0x7fff001fef7f = t503;
    *(uint8_t*)0x7fff001fef7e = t504;
    *(uint8_t*)0x7fff001fef7d = t505;
    *(uint8_t*)0x7fff001fef7c = t506;
    *(uint8_t*)0x7fff001fef7b = t507;
    *(uint8_t*)0x7fff001fef7a = t508;
    *(uint8_t*)0x7fff001fef79 = t509;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t510;
    *(uint8_t*)0x7fff001fefbe = t511;
    *(uint8_t*)0x7fff001fefbd = t512;
    *(uint8_t*)0x7fff001fefbc = t513;
    *(uint8_t*)0x7fff001fefbb = t514;
    *(uint8_t*)0x7fff001fefba = t515;
    *(uint8_t*)0x7fff001fefb9 = t516;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dc1b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809726ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809726cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180aa56c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t510;
    *(uint8_t*)0x7fff001fee36 = t511;
    *(uint8_t*)0x7fff001fee35 = t512;
    *(uint8_t*)0x7fff001fee34 = t513;
    *(uint8_t*)0x7fff001fee33 = t514;
    *(uint8_t*)0x7fff001fee32 = t515;
    *(uint8_t*)0x7fff001fee31 = t516;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180aa56d2: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x180aa56de: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t517;
    *(uint8_t*)0x7fff001fedbe = t518;
    *(uint8_t*)0x7fff001fedbd = t519;
    *(uint8_t*)0x7fff001fedbc = t520;
    *(uint8_t*)0x7fff001fedbb = t521;
    *(uint8_t*)0x7fff001fedba = t522;
    *(uint8_t*)0x7fff001fedb9 = t523;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x180aa56e7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t524;
    *(uint8_t*)0x7fff001fed56 = t525;
    *(uint8_t*)0x7fff001fed55 = t526;
    *(uint8_t*)0x7fff001fed54 = t527;
    *(uint8_t*)0x7fff001fed53 = t528;
    *(uint8_t*)0x7fff001fed52 = t529;
    *(uint8_t*)0x7fff001fed51 = t530;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x180aa56f3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t531;
    *(uint8_t*)0x7fff001fed3e = t532;
    *(uint8_t*)0x7fff001fed3d = t533;
    *(uint8_t*)0x7fff001fed3c = t534;
    *(uint8_t*)0x7fff001fed3b = t535;
    *(uint8_t*)0x7fff001fed3a = t536;
    *(uint8_t*)0x7fff001fed39 = t537;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x180aa5720: cmp r10, rax
    *(bytes<0>*)<sym> = 0x76b7ea7049e279c9;

    // 0x180aa5733: cmp r10, rax
    *(bytes<0>*)<sym> = 0x76b7ea7049e279ca;

    // 0x180aa573c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2890;

    // 0x180aa574a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2907;

    // 0x180aa5770: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2973;

    // 0x180aa5782: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x180aa578a: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3003;

    // 0x180aa5798: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t538;
    *(uint8_t*)0x7fff001fed36 = t539;
    *(uint8_t*)0x7fff001fed35 = t540;
    *(uint8_t*)0x7fff001fed34 = t541;
    *(uint8_t*)0x7fff001fed33 = t542;
    *(uint8_t*)0x7fff001fed32 = t543;
    *(uint8_t*)0x7fff001fed31 = t544;
    *(uint64_t*)0x7fff001fed30 = v3022;

    // 0x180aa57a6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t545;
    *(uint8_t*)0x7fff001fed66 = t546;
    *(uint8_t*)0x7fff001fed65 = t547;
    *(uint8_t*)0x7fff001fed64 = t548;
    *(uint8_t*)0x7fff001fed63 = t549;
    *(uint8_t*)0x7fff001fed62 = t550;
    *(uint8_t*)0x7fff001fed61 = t551;
    *(uint64_t*)0x7fff001fed60 = v3035;

    // 0x180aa57b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t552;
    *(uint8_t*)0x7fff001fedf6 = t553;
    *(uint8_t*)0x7fff001fedf5 = t554;
    *(uint8_t*)0x7fff001fedf4 = t555;
    *(uint8_t*)0x7fff001fedf3 = t556;
    *(uint8_t*)0x7fff001fedf2 = t557;
    *(uint8_t*)0x7fff001fedf1 = t558;
    *(uint64_t*)0x7fff001fedf0 = v3048;

    // 0x180aa57bf: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t559;
    *(uint8_t*)0x7fff001fed26 = t560;
    *(uint8_t*)0x7fff001fed25 = t561;
    *(uint8_t*)0x7fff001fed24 = t562;
    *(uint8_t*)0x7fff001fed23 = t563;
    *(uint8_t*)0x7fff001fed22 = t564;
    *(uint8_t*)0x7fff001fed21 = t565;
    *(uint64_t*)0x7fff001fed20 = v3061;

    // 0x180aa57cd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t566;
    *(uint8_t*)0x7fff001fed2e = t567;
    *(uint8_t*)0x7fff001fed2d = t568;
    *(uint8_t*)0x7fff001fed2c = t569;
    *(uint8_t*)0x7fff001fed2b = t570;
    *(uint8_t*)0x7fff001fed2a = t571;
    *(uint8_t*)0x7fff001fed29 = t572;
    *(uint64_t*)0x7fff001fed28 = v3074;

    // 0x180aa57db: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3087;

    // 0x180aa57e9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t573;
    *(uint8_t*)0x7fff001fed4e = t574;
    *(uint8_t*)0x7fff001fed4d = t575;
    *(uint8_t*)0x7fff001fed4c = t576;
    *(uint8_t*)0x7fff001fed4b = t577;
    *(uint8_t*)0x7fff001fed4a = t578;
    *(uint8_t*)0x7fff001fed49 = t579;
    *(uint64_t*)0x7fff001fed48 = v3100;

    // 0x180aa57f7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t580;
    *(uint8_t*)0x7fff001fedd6 = t581;
    *(uint8_t*)0x7fff001fedd5 = t582;
    *(uint8_t*)0x7fff001fedd4 = t583;
    *(uint8_t*)0x7fff001fedd3 = t584;
    *(uint8_t*)0x7fff001fedd2 = t585;
    *(uint8_t*)0x7fff001fedd1 = t586;
    *(uint64_t*)0x7fff001fedd0 = v3113;

    // 0x180aa5802: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3126;

    // 0x180aa580d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t587;
    *(uint8_t*)0x7fff001fedce = t588;
    *(uint8_t*)0x7fff001fedcd = t589;
    *(uint8_t*)0x7fff001fedcc = t590;
    *(uint8_t*)0x7fff001fedcb = t591;
    *(uint8_t*)0x7fff001fedca = t592;
    *(uint8_t*)0x7fff001fedc9 = t593;
    *(uint64_t*)0x7fff001fedc8 = v3139;

    // 0x180aa5968: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x10;

    // 0x180aa597b: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa598e: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa59cc: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3731;

    // 0x180aa59d8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3757;

    // 0x180aa59fc: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3812;

    // 0x180aa5a1c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5434258c2ebc48a9;

    // 0x180aa5a23: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3851;

    // 0x180aa5a36: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5434258c2ebc48aa;

    // 0x180aa5a40: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3883;

    // 0x180aa5a9f: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x180aa5ae7: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4048;

    // 0x180aa5afc: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3949;

    // 0x180aa5b0c: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180aa5b15: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa5b26: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v4179;

    // 0x180aa5b31: mov dword ptr [rax + rdx], r8d
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x180aa5b39: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t594;

    // 0x180aa5b3c: and ecx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x180aa5b4a: cmp ecx, 8
    *(bytes<0>*)<sym> = t596;

    // 0x180aa5b51: add edx, esi
    *(bytes<0>*)<sym> = t597;

    // 0x180aa5b67: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t598;

    // 0x180aa5b71: and r9d, esi
    *(bytes<0>*)<sym> = t599;

    // 0x180aa5b74: add r9d, edi
    *(bytes<0>*)<sym> = t600;

    // 0x180aa5b90: mov edx, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x180aa5b93: and edx, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x180aa5b95: and eax, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x180aa5b9e: mov edi, esi
    *(bytes<0>*)<sym> = t604;

    // 0x180aa5ba0: and edi, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x180aa5ba2: cmp eax, edx
    *(bytes<0>*)<sym> = t606;

    // 0x180aa5ba4: adc esi, 0
    *(bytes<0>*)<sym> = t607;

    // 0x180aa5ba7: and ecx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x180aa5bb7: cmp ecx, edi
    *(bytes<0>*)<sym> = t609;

    // 0x180aa5bc9: movzx eax, dl
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x180aa5be0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4471;

    // 0x180aa5c04: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t612;
    *(uint8_t*)0x7fff001fedee = t613;
    *(uint8_t*)0x7fff001feded = t614;
    *(uint8_t*)0x7fff001fedec = t615;
    *(uint8_t*)0x7fff001fedeb = t616;
    *(uint8_t*)0x7fff001fedea = t617;
    *(uint8_t*)0x7fff001fede9 = t618;
    *(uint64_t*)0x7fff001fede8 = v4525;

    // 0x180aa5c15: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3881;

    // 0x180aa5c40: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4585;

    // 0x180aa5c62: mov ebx, r10d
    *(bytes<0>*)<sym> = t619;

    // 0x180aa5d6d: mov ebx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x180aa5dbd: mov edi, edx
    *(bytes<0>*)<sym> = t621;

    // 0x180aa5ea5: movzx eax, r12b
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x180aa603a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5787;

    // 0x180aa6080: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5867;

    // 0x180aa6192: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed07 = t624;
    *(uint8_t*)0x7fff001fed06 = t625;
    *(uint8_t*)0x7fff001fed05 = t626;
    *(uint8_t*)0x7fff001fed04 = t627;
    *(uint8_t*)0x7fff001fed03 = t628;
    *(uint8_t*)0x7fff001fed02 = t629;
    *(uint8_t*)0x7fff001fed01 = t630;
    *(uint64_t*)0x7fff001fed00 = v5739;

    // 0x180aa61b0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x626aa56d66a88161;

    // 0x180aa61ed: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6286;

    // 0x180aa62b1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6517;

    // 0x180aa62fa: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6615;

    // 0x180aa6318: movzx eax, cl
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x180aa6324: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t633;
    *(uint8_t*)0x7fff001fede6 = t634;
    *(uint8_t*)0x7fff001fede5 = t635;
    *(uint8_t*)0x7fff001fede4 = t636;
    *(uint8_t*)0x7fff001fede3 = t637;
    *(uint8_t*)0x7fff001fede2 = t638;
    *(uint8_t*)0x7fff001fede1 = t639;
    *(uint64_t*)0x7fff001fede0 = v6673;

    // 0x180aa6328: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t640;
    *(uint8_t*)0x7fff001fee1e = t641;
    *(uint8_t*)0x7fff001fee1d = t642;
    *(uint8_t*)0x7fff001fee1c = t643;
    *(uint8_t*)0x7fff001fee1b = t644;
    *(uint8_t*)0x7fff001fee1a = t645;
    *(uint8_t*)0x7fff001fee19 = t646;
    *(uint64_t*)0x7fff001fee18 = v6677;

    // 0x180aa6371: movzx ecx, sil
    *(bytes<0>*)<sym> = t647;
    *(bytes<0>*)<sym> = t648;

    // 0x180aa6375: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t649;
    *(uint8_t*)0x7fff001fee26 = t650;
    *(uint8_t*)0x7fff001fee25 = t651;
    *(uint8_t*)0x7fff001fee24 = t652;
    *(uint8_t*)0x7fff001fee23 = t653;
    *(uint8_t*)0x7fff001fee22 = t654;
    *(uint8_t*)0x7fff001fee21 = t655;
    *(uint64_t*)0x7fff001fee20 = v6794;

    // 0x180aa6383: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t656;
    *(uint8_t*)0x7fff001fedfe = t657;
    *(uint8_t*)0x7fff001fedfd = t658;
    *(uint8_t*)0x7fff001fedfc = t659;
    *(uint8_t*)0x7fff001fedfb = t660;
    *(uint8_t*)0x7fff001fedfa = t661;
    *(uint8_t*)0x7fff001fedf9 = t662;
    *(uint64_t*)0x7fff001fedf8 = v6811;

    // 0x180aa63b4: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v5395;

    // 0x180aa63d7: cmp rax, r10
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180aa63de: cmp r10, r11
    *(bytes<0>*)<sym> = v6898;

    // 0x180aa6415: and r11d, r10d
    *(bytes<0>*)<sym> = t663;

    // 0x180aa644e: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t664;
    *(uint8_t*)0x7fff001fee46 = t665;
    *(uint8_t*)0x7fff001fee45 = t666;
    *(uint8_t*)0x7fff001fee44 = t667;
    *(uint8_t*)0x7fff001fee43 = t668;
    *(uint8_t*)0x7fff001fee42 = t669;
    *(uint8_t*)0x7fff001fee41 = t670;
    *(uint64_t*)0x7fff001fee40 = v6819;

    // 0x180aa6452: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t671;
    *(uint8_t*)0x7fff001fee7e = t672;
    *(uint8_t*)0x7fff001fee7d = t673;
    *(uint8_t*)0x7fff001fee7c = t674;
    *(uint8_t*)0x7fff001fee7b = t675;
    *(uint8_t*)0x7fff001fee7a = t676;
    *(uint8_t*)0x7fff001fee79 = t677;
    *(uint64_t*)0x7fff001fee78 = v7106;

    // 0x180aa64ea: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t678;
    *(uint8_t*)0x7fff001feebe = t679;
    *(uint8_t*)0x7fff001feebd = t680;
    *(uint8_t*)0x7fff001feebc = t681;
    *(uint8_t*)0x7fff001feebb = t682;
    *(uint8_t*)0x7fff001feeba = t683;
    *(uint8_t*)0x7fff001feeb9 = t684;
    *(uint64_t*)0x7fff001feeb8 = v7312;

    // 0x180aa650c: cmp qword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = v5867;

    // 0x180aa6582: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v7254;

    // 0x180aa65d0: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t685;
    *(uint8_t*)0x7fff001feec6 = t686;
    *(uint8_t*)0x7fff001feec5 = t687;
    *(uint8_t*)0x7fff001feec4 = t688;
    *(uint8_t*)0x7fff001feec3 = t689;
    *(uint8_t*)0x7fff001feec2 = t690;
    *(uint8_t*)0x7fff001feec1 = t691;
    *(uint64_t*)0x7fff001feec0 = v7608;

    // 0x180aa6639: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t692;
    *(uint8_t*)0x7fff001feefe = t693;
    *(uint8_t*)0x7fff001feefd = t694;
    *(uint8_t*)0x7fff001feefc = t695;
    *(uint8_t*)0x7fff001feefb = t696;
    *(uint8_t*)0x7fff001feefa = t697;
    *(uint8_t*)0x7fff001feef9 = t698;
    *(uint64_t*)0x7fff001feef8 = v7771;

    // 0x180aa669f: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t699;
    *(uint8_t*)0x7fff001fef0e = t700;
    *(uint8_t*)0x7fff001fef0d = t701;
    *(uint8_t*)0x7fff001fef0c = t702;
    *(uint8_t*)0x7fff001fef0b = t703;
    *(uint8_t*)0x7fff001fef0a = t704;
    *(uint8_t*)0x7fff001fef09 = t705;
    *(uint64_t*)0x7fff001fef08 = v7928;

    // 0x180aa66be: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t706;
    *(uint8_t*)0x7fff001fef3e = t707;
    *(uint8_t*)0x7fff001fef3d = t708;
    *(uint8_t*)0x7fff001fef3c = t709;
    *(uint8_t*)0x7fff001fef3b = t710;
    *(uint8_t*)0x7fff001fef3a = t711;
    *(uint8_t*)0x7fff001fef39 = t712;
    *(uint64_t*)0x7fff001fef38 = v7975;

    // 0x180aa66ef: mov qword ptr [r12 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v8047;

    // 0x180aa6706: cmp qword ptr [rbp - 0x48], 0
    *(bytes<0>*)<sym> = v6517;

    // 0x180aa6739: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t713;
    *(uint8_t*)0x7fff001fefbe = t714;
    *(uint8_t*)0x7fff001fefbd = t715;
    *(uint8_t*)0x7fff001fefbc = t716;
    *(uint8_t*)0x7fff001fefbb = t717;
    *(uint8_t*)0x7fff001fefba = t718;
    *(uint8_t*)0x7fff001fefb9 = t719;
    *(uint64_t*)0x7fff001fefb8 = v8140;

    // 0x180aa6766: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t720;
    *(uint8_t*)0x7fff001fefde = t721;
    *(uint8_t*)0x7fff001fefdd = t722;
    *(uint8_t*)0x7fff001fefdc = t723;
    *(uint8_t*)0x7fff001fefdb = t724;
    *(uint8_t*)0x7fff001fefda = t725;
    *(uint8_t*)0x7fff001fefd9 = t726;
    *(uint64_t*)0x7fff001fefd8 = v8177;

    // 0x180aa677f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8206;

    // 0x180c24140: push rbp
    *(uint8_t*)0x7fff001fee37 = t727;
    *(uint8_t*)0x7fff001fee36 = t728;
    *(uint8_t*)0x7fff001fee35 = t729;
    *(uint8_t*)0x7fff001fee34 = t730;
    *(uint8_t*)0x7fff001fee33 = t731;
    *(uint8_t*)0x7fff001fee32 = t732;
    *(uint8_t*)0x7fff001fee31 = t733;
    *(uint64_t*)0x7fff001fee30 = v8339;

    // 0x180c2414f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t734;
    *(uint8_t*)0x7fff001fedb6 = t735;
    *(uint8_t*)0x7fff001fedb5 = t736;
    *(uint8_t*)0x7fff001fedb4 = t737;
    *(uint8_t*)0x7fff001fedb3 = t738;
    *(uint8_t*)0x7fff001fedb2 = t739;
    *(uint8_t*)0x7fff001fedb1 = t740;
    *(uint64_t*)0x7fff001fedb0 = v8366;

    // 0x180c24174: cmp r10, rax
    *(bytes<0>*)<sym> = t741;

    // 0x180c2417d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8407;

    // 0x180c24186: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t742;
    *(uint8_t*)0x7fff001fedd6 = t743;
    *(uint8_t*)0x7fff001fedd5 = t744;
    *(uint8_t*)0x7fff001fedd4 = t745;
    *(uint8_t*)0x7fff001fedd3 = t746;
    *(uint8_t*)0x7fff001fedd2 = t747;
    *(uint8_t*)0x7fff001fedd1 = t748;
    *(uint64_t*)0x7fff001fedd0 = v8422;

    // 0x180c241b7: cmp r10, rdx
    *(bytes<0>*)<sym> = t749;

    // 0x180c241c1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8483;

    // 0x180c241d7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8502;

    // 0x180c241f6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t750;
    *(uint8_t*)0x7fff001fede6 = t751;
    *(uint8_t*)0x7fff001fede5 = t752;
    *(uint8_t*)0x7fff001fede4 = t753;
    *(uint8_t*)0x7fff001fede3 = t754;
    *(uint8_t*)0x7fff001fede2 = t755;
    *(uint8_t*)0x7fff001fede1 = t756;
    *(uint64_t*)0x7fff001fede0 = v8549;

    // 0x180c24200: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v8498;

    // 0x180c2420c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v8591;

    // 0x180c2422a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t757;
    *(uint8_t*)0x7fff001fed36 = t758;
    *(uint8_t*)0x7fff001fed35 = t759;
    *(uint8_t*)0x7fff001fed34 = t760;
    *(uint8_t*)0x7fff001fed33 = t761;
    *(uint8_t*)0x7fff001fed32 = t762;
    *(uint8_t*)0x7fff001fed31 = t763;
    *(uint64_t*)0x7fff001fed30 = v8618;

    // 0x180c24236: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t764;
    *(uint8_t*)0x7fff001fed3e = t765;
    *(uint8_t*)0x7fff001fed3d = t766;
    *(uint8_t*)0x7fff001fed3c = t767;
    *(uint8_t*)0x7fff001fed3b = t768;
    *(uint8_t*)0x7fff001fed3a = t769;
    *(uint8_t*)0x7fff001fed39 = t770;
    *(uint64_t*)0x7fff001fed38 = v8636;

    // 0x180c24245: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t771;
    *(uint8_t*)0x7fff001fed26 = t772;
    *(uint8_t*)0x7fff001fed25 = t773;
    *(uint8_t*)0x7fff001fed24 = t774;
    *(uint8_t*)0x7fff001fed23 = t775;
    *(uint8_t*)0x7fff001fed22 = t776;
    *(uint8_t*)0x7fff001fed21 = t777;
    *(uint64_t*)0x7fff001fed20 = v8649;

    // 0x180c24254: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t778;
    *(uint8_t*)0x7fff001fed46 = t779;
    *(uint8_t*)0x7fff001fed45 = t780;
    *(uint8_t*)0x7fff001fed44 = t781;
    *(uint8_t*)0x7fff001fed43 = t782;
    *(uint8_t*)0x7fff001fed42 = t783;
    *(uint8_t*)0x7fff001fed41 = t784;
    *(uint64_t*)0x7fff001fed40 = v8662;

    // 0x180c24263: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t785;
    *(uint8_t*)0x7fff001fed2e = t786;
    *(uint8_t*)0x7fff001fed2d = t787;
    *(uint8_t*)0x7fff001fed2c = t788;
    *(uint8_t*)0x7fff001fed2b = t789;
    *(uint8_t*)0x7fff001fed2a = t790;
    *(uint8_t*)0x7fff001fed29 = t791;
    *(uint64_t*)0x7fff001fed28 = v8675;

    // 0x180c24272: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t792;
    *(uint8_t*)0x7fff001fed1e = t793;
    *(uint8_t*)0x7fff001fed1d = t794;
    *(uint8_t*)0x7fff001fed1c = t795;
    *(uint8_t*)0x7fff001fed1b = t796;
    *(uint8_t*)0x7fff001fed1a = t797;
    *(uint8_t*)0x7fff001fed19 = t798;
    *(uint64_t*)0x7fff001fed18 = v8688;

    // 0x180c24281: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t799;
    *(uint8_t*)0x7fff001fed16 = t800;
    *(uint8_t*)0x7fff001fed15 = t801;
    *(uint8_t*)0x7fff001fed14 = t802;
    *(uint8_t*)0x7fff001fed13 = t803;
    *(uint8_t*)0x7fff001fed12 = t804;
    *(uint8_t*)0x7fff001fed11 = t805;
    *(uint64_t*)0x7fff001fed10 = v8701;

    // 0x180c24290: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t806;
    *(uint8_t*)0x7fff001fed0e = t807;
    *(uint8_t*)0x7fff001fed0d = t808;
    *(uint8_t*)0x7fff001fed0c = t809;
    *(uint8_t*)0x7fff001fed0b = t810;
    *(uint8_t*)0x7fff001fed0a = t811;
    *(uint8_t*)0x7fff001fed09 = t812;
    *(uint64_t*)0x7fff001fed08 = v8714;

    // 0x180c2429f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8727;

    // 0x180c24351: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v8855;

    // 0x180c2436f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t813;
    *(uint8_t*)0x7fff001fedfe = t814;
    *(uint8_t*)0x7fff001fedfd = t815;
    *(uint8_t*)0x7fff001fedfc = t816;
    *(uint8_t*)0x7fff001fedfb = t817;
    *(uint8_t*)0x7fff001fedfa = t818;
    *(uint8_t*)0x7fff001fedf9 = t819;
    *(uint64_t*)0x7fff001fedf8 = v8379;

    // 0x180c243ce: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c243db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9076;

    // 0x180c243ec: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t820;
    *(uint8_t*)0x7fff001fedbe = t821;
    *(uint8_t*)0x7fff001fedbd = t822;
    *(uint8_t*)0x7fff001fedbc = t823;
    *(uint8_t*)0x7fff001fedbb = t824;
    *(uint8_t*)0x7fff001fedba = t825;
    *(uint8_t*)0x7fff001fedb9 = t826;
    *(uint64_t*)0x7fff001fedb8 = v9096;

    // 0x180c243f0: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v7779;

    // 0x180c2440f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t827;
    *(uint8_t*)0x7fff001fedee = t828;
    *(uint8_t*)0x7fff001feded = t829;
    *(uint8_t*)0x7fff001fedec = t830;
    *(uint8_t*)0x7fff001fedeb = t831;
    *(uint8_t*)0x7fff001fedea = t832;
    *(uint8_t*)0x7fff001fede9 = t833;
    *(uint64_t*)0x7fff001fede8 = v9145;

    // 0x180c24430: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c2443b: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180c2444a: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2455e: mov r15d, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x180c24565: mov ecx, r15d
    *(bytes<0>*)<sym> = t835;

    // 0x180c2458d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9641;

    // 0x180c245e2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2461e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9783;

    // 0x180c2462b: cmp rcx, rsi
    *(bytes<0>*)<sym> = v9845;

    // 0x180c24632: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c24648: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c24660: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9943;

    // 0x180c2466a: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9160;

    // 0x180c24671: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9975;

    // 0x180c24677: cmp rdx, rsi
    *(bytes<0>*)<sym> = v9796;

    // 0x180c2467e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10008;

    // 0x180c24689: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10021;

    // 0x180c2469b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10054;

    // 0x180c247a8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10395;

    // 0x180c247d9: cmp rdx, rsi
    *(bytes<0>*)<sym> = t836;

    // 0x180c247dc: adc edi, 0
    *(bytes<0>*)<sym> = t837;

    // 0x180c247f4: lea eax, [r8 + 8]
    *(bytes<0>*)<sym> = t838;

    // 0x180c247f8: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t839;

    // 0x180c24809: cmp eax, 8
    *(bytes<0>*)<sym> = t840;

    // 0x180c24810: add edi, esi
    *(bytes<0>*)<sym> = t841;

    // 0x180c24823: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t842;

    // 0x180c2483f: movzx eax, sil
    *(bytes<0>*)<sym> = t843;
    *(bytes<0>*)<sym> = t844;

    // 0x180c2485f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10659;

    // 0x180c248a9: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t845;
    *(uint8_t*)0x7fff001fed96 = t846;
    *(uint8_t*)0x7fff001fed95 = t847;
    *(uint8_t*)0x7fff001fed94 = t848;
    *(uint8_t*)0x7fff001fed93 = t849;
    *(uint8_t*)0x7fff001fed92 = t850;
    *(uint8_t*)0x7fff001fed91 = t851;
    *(uint64_t*)0x7fff001fed90 = v10734;

    // 0x180c248ff: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t852;
    *(uint8_t*)0x7fff001fed76 = t853;
    *(uint8_t*)0x7fff001fed75 = t854;
    *(uint8_t*)0x7fff001fed74 = t855;
    *(uint8_t*)0x7fff001fed73 = t856;
    *(uint8_t*)0x7fff001fed72 = t857;
    *(uint8_t*)0x7fff001fed71 = t858;
    *(uint64_t*)0x7fff001fed70 = v10822;

    // 0x180c2493d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x7d;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0x45;
    *(uint8_t*)0x7fff001fed6b = 0x76;
    *(uint8_t*)0x7fff001fed6a = 0xd6;
    *(uint8_t*)0x7fff001fed69 = 0xf8;
    *(uint64_t*)0x7fff001fed68 = v10894;

    // 0x180c249c7: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t859;
    *(uint8_t*)0x7fff001feda6 = t860;
    *(uint8_t*)0x7fff001feda5 = t861;
    *(uint8_t*)0x7fff001feda4 = t862;
    *(uint8_t*)0x7fff001feda3 = t863;
    *(uint8_t*)0x7fff001feda2 = t864;
    *(uint8_t*)0x7fff001feda1 = t865;
    *(uint64_t*)0x7fff001feda0 = v11059;

    // 0x180c249ff: and r15d, edx
    *(bytes<0>*)<sym> = t866;

    // 0x180c24a02: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t867;
    *(uint8_t*)0x7fff001fed9e = t868;
    *(uint8_t*)0x7fff001fed9d = t869;
    *(uint8_t*)0x7fff001fed9c = t870;
    *(uint8_t*)0x7fff001fed9b = t871;
    *(uint8_t*)0x7fff001fed9a = t872;
    *(uint8_t*)0x7fff001fed99 = t873;
    *(uint64_t*)0x7fff001fed98 = v11123;

    // 0x180c24a13: movzx edx, dil
    *(bytes<0>*)<sym> = t874;
    *(bytes<0>*)<sym> = t875;

    // 0x180c24a17: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t876;
    *(uint8_t*)0x7fff001fed8e = t877;
    *(uint8_t*)0x7fff001fed8d = t878;
    *(uint8_t*)0x7fff001fed8c = t879;
    *(uint8_t*)0x7fff001fed8b = t880;
    *(uint8_t*)0x7fff001fed8a = t881;
    *(uint8_t*)0x7fff001fed89 = t882;
    *(uint64_t*)0x7fff001fed88 = v11154;

    // 0x180c24a21: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t883;
    *(uint8_t*)0x7fff001fee0e = t884;
    *(uint8_t*)0x7fff001fee0d = t885;
    *(uint8_t*)0x7fff001fee0c = t886;
    *(uint8_t*)0x7fff001fee0b = t887;
    *(uint8_t*)0x7fff001fee0a = t888;
    *(uint8_t*)0x7fff001fee09 = t889;
    *(uint64_t*)0x7fff001fee08 = v11167;

    // 0x180c24a6b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3455129be86b5470;

    // 0x180c24a7e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11279;

    // 0x180c24b7e: mov ebx, r9d
    *(bytes<0>*)<sym> = t890;

    // 0x180c24b84: movzx edi, bl
    *(bytes<0>*)<sym> = t891;
    *(bytes<0>*)<sym> = t892;

    // 0x180c24b87: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t893;
    *(uint8_t*)0x7fff001fee2e = t894;
    *(uint8_t*)0x7fff001fee2d = t895;
    *(uint8_t*)0x7fff001fee2c = t896;
    *(uint8_t*)0x7fff001fee2b = t897;
    *(uint8_t*)0x7fff001fee2a = t898;
    *(uint8_t*)0x7fff001fee29 = t899;
    *(uint64_t*)0x7fff001fee28 = v11596;

    // 0x180c24bd4: cmp r12, rax
    *(bytes<0>*)<sym> = 0xec7f9ab4b80caece;

    // 0x180c24c47: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11748;

    // 0x180c24c51: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t900;
    *(uint8_t*)0x7fff001fee26 = t901;
    *(uint8_t*)0x7fff001fee25 = t902;
    *(uint8_t*)0x7fff001fee24 = t903;
    *(uint8_t*)0x7fff001fee23 = t904;
    *(uint8_t*)0x7fff001fee22 = t905;
    *(uint8_t*)0x7fff001fee21 = t906;
    *(uint64_t*)0x7fff001fee20 = v11866;

    // 0x180c24c6c: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c24c7d: cmp rsi, rdx
    *(bytes<0>*)<sym> = v11906;

    // 0x180c24ca8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c24cb9: cmp rax, rsi
    *(bytes<0>*)<sym> = v11991;

    // 0x180c24db3: mov qword ptr [r11 + rcx], r13
    *(uint8_t*)0x7fff001ff027 = t907;
    *(uint8_t*)0x7fff001ff026 = t908;
    *(uint8_t*)0x7fff001ff025 = t909;
    *(uint8_t*)0x7fff001ff024 = t910;
    *(uint8_t*)0x7fff001ff023 = t911;
    *(uint8_t*)0x7fff001ff022 = t912;
    *(uint8_t*)0x7fff001ff021 = t913;
    *(uint64_t*)0x7fff001ff020 = v11088;

    // 0x180c24dcd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xae40c5b5593b88ee;

    // 0x180c24e4e: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t914;
    *(uint8_t*)0x7fff001fee46 = t915;
    *(uint8_t*)0x7fff001fee45 = t916;
    *(uint8_t*)0x7fff001fee44 = t917;
    *(uint8_t*)0x7fff001fee43 = t918;
    *(uint8_t*)0x7fff001fee42 = t919;
    *(uint8_t*)0x7fff001fee41 = t920;
    *(uint64_t*)0x7fff001fee40 = v12553;

    // 0x180c24e51: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t921;
    *(uint8_t*)0x7fff001fee7e = t922;
    *(uint8_t*)0x7fff001fee7d = t923;
    *(uint8_t*)0x7fff001fee7c = t924;
    *(uint8_t*)0x7fff001fee7b = t925;
    *(uint8_t*)0x7fff001fee7a = t926;
    *(uint8_t*)0x7fff001fee79 = t927;
    *(uint64_t*)0x7fff001fee78 = v12543;

    // 0x180c24ea5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t928;
    *(uint8_t*)0x7fff001fede6 = t929;
    *(uint8_t*)0x7fff001fede5 = t930;
    *(uint8_t*)0x7fff001fede4 = t931;
    *(uint8_t*)0x7fff001fede3 = t897;
    *(uint8_t*)0x7fff001fede2 = t898;
    *(uint8_t*)0x7fff001fede1 = t899;
    *(uint64_t*)0x7fff001fede0 = v12532;

    // 0x180c24eac: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t932;
    *(uint8_t*)0x7fff001feebe = t933;
    *(uint8_t*)0x7fff001feebd = t934;
    *(uint8_t*)0x7fff001feebc = t935;
    *(uint8_t*)0x7fff001feebb = t936;
    *(uint8_t*)0x7fff001feeba = t937;
    *(uint8_t*)0x7fff001feeb9 = t938;
    *(uint64_t*)0x7fff001feeb8 = v12698;

    // 0x180c24ec8: cmp rcx, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c24fc6: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t939;
    *(uint8_t*)0x7fff001feec6 = t940;
    *(uint8_t*)0x7fff001feec5 = t941;
    *(uint8_t*)0x7fff001feec4 = t942;
    *(uint8_t*)0x7fff001feec3 = t943;
    *(uint8_t*)0x7fff001feec2 = t944;
    *(uint8_t*)0x7fff001feec1 = t945;
    *(uint64_t*)0x7fff001feec0 = v13065;

    // 0x180c25050: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t946;
    *(uint8_t*)0x7fff001fef0e = t947;
    *(uint8_t*)0x7fff001fef0d = t948;
    *(uint8_t*)0x7fff001fef0c = t949;
    *(uint8_t*)0x7fff001fef0b = t950;
    *(uint8_t*)0x7fff001fef0a = t951;
    *(uint8_t*)0x7fff001fef09 = t952;
    *(uint64_t*)0x7fff001fef08 = v13244;

    // 0x180c2506f: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t953;
    *(uint8_t*)0x7fff001fef7e = t954;
    *(uint8_t*)0x7fff001fef7d = t955;
    *(uint8_t*)0x7fff001fef7c = t956;
    *(uint8_t*)0x7fff001fef7b = t957;
    *(uint8_t*)0x7fff001fef7a = t958;
    *(uint8_t*)0x7fff001fef79 = t959;
    *(uint64_t*)0x7fff001fef78 = v13279;

    // 0x180c2509f: mov qword ptr [r14 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v13346;

    // 0x180c250bb: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t960;
    *(uint8_t*)0x7fff001fefde = t961;
    *(uint8_t*)0x7fff001fefdd = t962;
    *(uint8_t*)0x7fff001fefdc = t963;
    *(uint8_t*)0x7fff001fefdb = t964;
    *(uint8_t*)0x7fff001fefda = t965;
    *(uint8_t*)0x7fff001fefd9 = t966;
    *(uint64_t*)0x7fff001fefd8 = v13375;

    // 0x18039607e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x180396083;

    // 0x18039608b: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x180396090;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t967;
    *(uint8_t*)0x7fff001feff6 = t968;
    *(uint8_t*)0x7fff001feff5 = t969;
    *(uint8_t*)0x7fff001feff4 = t970;
    *(uint8_t*)0x7fff001feff3 = t971;
    *(uint8_t*)0x7fff001feff2 = t972;
    *(uint8_t*)0x7fff001feff1 = t973;
    *(uint64_t*)0x7fff001feff0 = v13582;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t974;
    *(uint8_t*)0x7fff001fefee = t975;
    *(uint8_t*)0x7fff001fefed = t976;
    *(uint8_t*)0x7fff001fefec = t977;
    *(uint8_t*)0x7fff001fefeb = t978;
    *(uint8_t*)0x7fff001fefea = t979;
    *(uint8_t*)0x7fff001fefe9 = t980;
    *(uint64_t*)0x7fff001fefe8 = v13586;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t981;
    *(uint8_t*)0x7fff001fefe6 = t982;
    *(uint8_t*)0x7fff001fefe5 = t983;
    *(uint8_t*)0x7fff001fefe4 = t984;
    *(uint8_t*)0x7fff001fefe3 = t985;
    *(uint8_t*)0x7fff001fefe2 = t986;
    *(uint8_t*)0x7fff001fefe1 = t987;
    *(uint64_t*)0x7fff001fefe0 = v13606;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t988;
    *(uint8_t*)0x7fff001fefde = t989;
    *(uint8_t*)0x7fff001fefdd = t990;
    *(uint8_t*)0x7fff001fefdc = t991;
    *(uint8_t*)0x7fff001fefdb = t992;
    *(uint8_t*)0x7fff001fefda = t993;
    *(uint8_t*)0x7fff001fefd9 = t994;
    *(uint64_t*)0x7fff001fefd8 = v13596;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t995;
    *(uint8_t*)0x7fff001fefd6 = t996;
    *(uint8_t*)0x7fff001fefd5 = t997;
    *(uint8_t*)0x7fff001fefd4 = t998;
    *(uint8_t*)0x7fff001fefd3 = t999;
    *(uint8_t*)0x7fff001fefd2 = t1000;
    *(uint8_t*)0x7fff001fefd1 = t1001;
    *(uint64_t*)0x7fff001fefd0 = v13602;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1002;
    *(uint8_t*)0x7fff001fefce = t1003;
    *(uint8_t*)0x7fff001fefcd = t1004;
    *(uint8_t*)0x7fff001fefcc = t1005;
    *(uint8_t*)0x7fff001fefcb = t1006;
    *(uint8_t*)0x7fff001fefca = t1007;
    *(uint8_t*)0x7fff001fefc9 = t1008;
    *(uint64_t*)0x7fff001fefc8 = v13560;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1009;
    *(uint8_t*)0x7fff001fefc6 = t1010;
    *(uint8_t*)0x7fff001fefc5 = t1011;
    *(uint8_t*)0x7fff001fefc4 = t1012;
    *(uint8_t*)0x7fff001fefc3 = t1013;
    *(uint8_t*)0x7fff001fefc2 = t1014;
    *(uint8_t*)0x7fff001fefc1 = t1015;
    *(uint64_t*)0x7fff001fefc0 = v13616;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1016;
    *(uint8_t*)0x7fff001fefbe = t1017;
    *(uint8_t*)0x7fff001fefbd = t1018;
    *(uint8_t*)0x7fff001fefbc = t1019;
    *(uint8_t*)0x7fff001fefbb = t1020;
    *(uint8_t*)0x7fff001fefba = t1021;
    *(uint8_t*)0x7fff001fefb9 = t1022;
    *(uint64_t*)0x7fff001fefb8 = v13594;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v13748;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v13748;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1023;
    *(uint8_t*)0x7fff001fefb6 = t1024;
    *(uint8_t*)0x7fff001fefb5 = t1025;
    *(uint8_t*)0x7fff001fefb4 = t1026;
    *(uint8_t*)0x7fff001fefb3 = t1027;
    *(uint8_t*)0x7fff001fefb2 = t1028;
    *(uint8_t*)0x7fff001fefb1 = t1029;
    *(uint64_t*)0x7fff001fefb0 = v13742;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13847;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t1030;
    *(uint8_t*)0x7fff001fef86 = t1031;
    *(uint8_t*)0x7fff001fef85 = t1032;
    *(uint8_t*)0x7fff001fef84 = t1033;
    *(uint8_t*)0x7fff001fef83 = t1034;
    *(uint8_t*)0x7fff001fef82 = t1035;
    *(uint8_t*)0x7fff001fef81 = t1036;
    *(uint64_t*)0x7fff001fef80 = v13744;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1037;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t1038;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1039;
    *(uint8_t*)0x7fff001fefae = t1040;
    *(uint8_t*)0x7fff001fefad = t1041;
    *(uint8_t*)0x7fff001fefac = t1042;
    *(uint8_t*)0x7fff001fefab = t1043;
    *(uint8_t*)0x7fff001fefaa = t1044;
    *(uint8_t*)0x7fff001fefa9 = t1045;
    *(uint64_t*)0x7fff001fefa8 = v13866;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1046;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1047;
    *(uint8_t*)0x7fff001fefa6 = t1048;
    *(uint8_t*)0x7fff001fefa5 = t1049;
    *(uint8_t*)0x7fff001fefa4 = t1050;
    *(uint8_t*)0x7fff001fefa3 = t1051;
    *(uint8_t*)0x7fff001fefa2 = t1052;
    *(uint8_t*)0x7fff001fefa1 = t1053;
    *(uint64_t*)0x7fff001fefa0 = v13588;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;
```
