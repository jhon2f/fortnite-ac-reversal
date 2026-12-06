# Devirtualized pseudocode — chain driver_1403b404f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b404f` |
| seed | `0x2f09804e64e64c58` |
| insns_emulated | `1405` |
| expected_insns | `1344` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403e40b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1230 |
| raw mem_writes | 1593 |
| stmts after lifting | 2823 |
| constant-only writes before fold | 1336 |
| constant-only writes after fold  | 1336 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 906 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3976 ^ v3974)
    t2 = (v3978 * v3974)
    t3 = (v3989 >> 0x3c)
    t4 = (v3998 >> 0x20)
    t5 = (v4000 >> (zext<64>(extract<7:0>(v3991)) & 0x3f))
    t6 = (v4016 ^ v4014)
    t7 = (v4018 * v4014)
    t8 = (v4029 >> 0x3c)
    t9 = (v4038 >> 0x20)
   t10 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t11 = (v4007 ^ v3985)
   t12 = (v4054 * v3974)
   t13 = (v4047 ^ v4025)
   t14 = (v4065 * v4014)
   t15 = (v4061 ^ v4072)
   t16 = (v4083 + v4076)
   t17 = (v4095 ^ v4093)
   t18 = (v4097 * v4093)
   t19 = (v4108 >> 0x3c)
   t20 = (v4117 >> 0x20)
   t21 = (v4119 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t22 = (v4126 ^ v4104)
   t23 = (v4133 * v4093)
   t24 = (v4140 ^ v4072)
   t25 = (v4151 ^ v4144)
   t26 = (v4162 ^ v4160)
   t27 = (v4164 * v4160)
   t28 = (v4175 >> 0x3c)
   t29 = (v4184 >> 0x20)
   t30 = (v4186 >> (zext<64>(extract<7:0>(v4177)) & 0x3f))
   t31 = (v4193 ^ v4171)
   t32 = (v4200 * v4160)
   t33 = (v4207 ^ v4072)
   t34 = (v4218 ^ v4211)
   t35 = (v4220 | v4153)
   t36 = concat(0x0, ((v4254 == 1) ? 0x1 : 0x0))
   t37 = (v2833 ^ v4258)
   t38 = (v4260 * v4258)
   t39 = (v4271 >> 0x3c)
   t40 = (v4280 >> 0x20)
   t41 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t42 = (v4289 ^ v4267)
   t43 = (v4296 * v4258)
   t44 = (v4303 ^ v4072)
   t45 = concat(0x0, ((v4329 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4333)
   t47 = (v4334 * v4085)
   t48 = (v4370 ^ v4366)
   t49 = (v4372 * v4366)
   t50 = (v4383 >> 0x3c)
   t51 = (v4392 >> 0x20)
   t52 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t53 = (v4401 ^ v4379)
   t54 = (v4408 * v4366)
   t55 = (v4421 ^ v4419)
   t56 = (v4423 * v4419)
   t57 = (v4434 >> 0x3c)
   t58 = (v4443 >> 0x20)
   t59 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t60 = (v4452 ^ v4430)
   t61 = (v4459 * v4419)
   t62 = (v4466 ^ v4415)
   t63 = (v4479 ^ v4477)
   t64 = (v4481 * v4477)
   t65 = (v4492 >> 0x3c)
   t66 = (v4501 >> 0x20)
   t67 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t68 = (v4517 ^ v4470)
   t69 = (v4510 ^ v4488)
   t70 = (v4526 * v4477)
   t71 = (v4533 ^ v4415)
   t72 = (v4544 ^ v4537)
   t73 = (v4575 - v4341)
   t74 = (v4546 | v4519)
   t75 = concat(extract<63:8>(v4589), ((v4594 == 1) ? 0x1 : 0x0))
   t76 = (v4600 ^ v4598)
   t77 = (v4602 * v4598)
   t78 = (v4613 >> 0x3c)
   t79 = (v4622 >> 0x20)
   t80 = (v4624 >> (zext<64>(extract<7:0>(v4615)) & 0x3f))
   t81 = (v4631 ^ v4609)
   t82 = (v4638 * v4598)
   t83 = concat(0x0, (0x1 & ((v4594 == 1) ? 0x1 : 0x0)))
   t84 = (v4645 ^ v4415)
   t85 = concat(0x0, ((v4671 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4678)
   t87 = zext<?>(v4681)
   t88 = (v4704 ^ v4702)
   t89 = (v4706 * v4702)
   t90 = (v4717 >> 0x3c)
   t91 = (v4726 >> 0x20)
   t92 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
   t93 = (v4735 ^ v4713)
   t94 = (v4742 * v4702)
   t95 = (v4749 ^ v4415)
   t96 = (v4771 + v4341)
   t97 = (v4341 + v4585)
   t98 = (v4800 - v4792)
   t99 = (v4810 + v4802)
  t100 = (v4812 * v4689)
  t101 = (v4824 - v4792)
  t102 = (v4826 - v4820)
  t103 = (v4891 - v4792)
  t104 = (v4926 - v4820)
  t105 = (v4950 + v4942)
  t106 = (v4964 ^ v4960)
  t107 = (v4966 * v4960)
  t108 = (v4977 >> 0x3c)
  t109 = (v4986 >> 0x20)
  t110 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
  t111 = (v5004 ^ v5002)
  t112 = (v5006 * v5002)
  t113 = (v5017 >> 0x3c)
  t114 = (v5026 >> 0x20)
  t115 = (v5028 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
  t116 = (v4995 ^ v4973)
  t117 = (v5042 * v4960)
  t118 = (v5035 ^ v5013)
  t119 = (v5053 * v5002)
  t120 = (v5049 ^ v5060)
  t121 = (v5071 ^ v5064)
  t122 = (v5082 ^ v5080)
  t123 = (v5084 * v5080)
  t124 = (v5095 >> 0x3c)
  t125 = (v5104 >> 0x20)
  t126 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
  t127 = (v5113 ^ v5091)
  t128 = (v5120 * v5080)
  t129 = (v5127 ^ v5060)
  t130 = (v5138 ^ v5131)
  t131 = (v5140 | v5073)
  t132 = concat(0x0, ((v5176 == 1) ? 0x1 : 0x0))
  t133 = (v5182 ^ v5180)
  t134 = (v5184 * v5180)
  t135 = (v5195 >> 0x3c)
  t136 = (v5204 >> 0x20)
  t137 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
  t138 = (v5213 ^ v5191)
  t139 = (v5227 * v5180)
  t140 = (v5234 ^ v5060)
  t141 = concat(0x0, ((v5260 == 1) ? 0x1 : 0x0))
  t142 = (v5268 ^ v5266)
  t143 = (v5270 * v5266)
  t144 = (v5281 >> 0x3c)
  t145 = (v5290 >> 0x20)
  t146 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
  t147 = (v5299 ^ v5277)
  t148 = (v5315 * v5266)
  t149 = (v5322 ^ v5060)
  t150 = (v5326 - v4792)
  t151 = (v5333 - v4820)
  t152 = (v5365 + v5357)
  t153 = (v4585 + v4773)
  t154 = (v5375 + v4820)
  t155 = (v5407 + v5399)
  t156 = zext<?>(v5457)
  t157 = zext<?>(v5460)
  t158 = zext<?>(v5468)
  t159 = zext<?>(v5479)
  t160 = zext<?>(v5484)
  t161 = zext<?>(v5492)
  t162 = zext<?>(v5501)
  t163 = zext<?>(v5510)
  t164 = zext<?>(v5519)
  t165 = (v5529 >> 0x1b)
  t166 = (v5538 >> 0x1a)
  t167 = zext<?>(v5547)
  t168 = concat(0x0, ((v5564 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((~(v5581) & ~(v5585)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5589)
  t171 = zext<?>(v5600)
  t172 = zext<?>(v5605)
  t173 = zext<?>(v5613)
  t174 = zext<?>(v5622)
  t175 = zext<?>(v5631)
  t176 = (v5623 << 0x1b)
  t177 = (v5520 | v5639)
  t178 = (v5653 >> 0x36)
  t179 = (v5662 >> 0x35)
  t180 = zext<?>(v5671)
  t181 = concat(0x0, ((v5691 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5695)
  t183 = concat(0x0, ((v5712 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5720)
  t185 = concat(0x0, (((~(v5737) & ~(v5741)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v5769)
  t187 = concat(0x0, ((v5776 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v5780)
  t189 = zext<?>(v5788)
  t190 = zext<?>(v5796)
  t191 = zext<?>(v5804)
  t192 = zext<?>(v5813)
  t193 = (v5646 & v5822)
  t194 = zext<?>(v5831)
  t195 = (v5832 << 0x36)
  t196 = (v5824 | v5840)
  t197 = (v5888 - v5847)
  t198 = (v5898 + v5847)
  t199 = (v5986 + v4753)
  t200 = (v5994 * v6002)
  t201 = (v6002 | v5970)
  t202 = (v6015 * v6017)
  t203 = (v6023 * v6019)
  t204 = (v6019 * v6029)
  t205 = (v6031 + v6017)
  t206 = (v6041 + v6025)
  t207 = (v5976 - v6004)
  t208 = (v6290 + v6298)
  t209 = (v6308 + v6004)
  t210 = (v6324 + v6316)
  t211 = (v6361 + v4773)
  t212 = (v6395 * v6388)
  t213 = (v6403 * v6388)
  t214 = (v6417 + v6415)
  t215 = (v6397 + v6359)
  t216 = (v6447 + v6439)
  t217 = (v6449 + v5434)
  t218 = (v6506 * v6502)
  t219 = (v6536 ^ v6504)
  t220 = concat(0x0, (((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0))
  t221 = (v6566 * v6564)
  t222 = (v6568 + v6490)
  t223 = (v6572 + 0xffffffffffffffd8)
  t224 = (v6580 - v6538)
  t225 = (v6596 + v6588)
  t226 = (v6598 * v6562)
  t227 = (v6538 + v6523)
  t228 = (v6610 + v6606)
  t229 = (v6626 ^ v6504)
  t230 = (v6648 ^ v6646)
  t231 = (v6650 * v6646)
  t232 = (v6661 >> 0x3c)
  t233 = (v6670 >> 0x20)
  t234 = (v6672 >> (zext<64>(extract<7:0>(v6663)) & 0x3f))
  t235 = (v6679 + v6628)
  t236 = (v6681 ^ v6657)
  t237 = (v6707 * v6646)
  t238 = (v6720 ^ v6718)
  t239 = (v6722 * v6718)
  t240 = (v6733 >> 0x3c)
  t241 = (v6742 >> 0x20)
  t242 = (v6744 >> (zext<64>(extract<7:0>(v6735)) & 0x3f))
  t243 = (v6751 ^ v6729)
  t244 = (v6758 * v6718)
  t245 = (v6765 ^ v6714)
  t246 = (v6776 + v6769)
  t247 = (v6788 ^ v6786)
  t248 = (v6790 * v6786)
  t249 = (v6801 >> 0x3c)
  t250 = (v6810 >> 0x20)
  t251 = (v6812 >> (zext<64>(extract<7:0>(v6803)) & 0x3f))
  t252 = (v6819 ^ v6797)
  t253 = (v6826 * v6786)
  t254 = (v6833 ^ v6714)
  t255 = (v6846 ^ v6844)
  t256 = (v6848 * v6844)
  t257 = (v6859 >> 0x3c)
  t258 = (v6868 >> 0x20)
  t259 = (v6870 >> (zext<64>(extract<7:0>(v6861)) & 0x3f))
  t260 = (v6884 ^ v6837)
  t261 = (v6877 ^ v6855)
  t262 = (v6893 * v6844)
  t263 = (v6900 ^ v6714)
  t264 = (v6911 ^ v6904)
  t265 = (v6913 | v6886)
  t266 = concat(0x0, ((v6932 == 1) ? 0x1 : 0x0))
  t267 = (v6500 ^ v6936)
  t268 = (v6938 * v6936)
  t269 = (v6949 >> 0x3c)
  t270 = (v6958 >> 0x20)
  t271 = (v6960 >> (zext<64>(extract<7:0>(v6951)) & 0x3f))
  t272 = (v6967 ^ v6945)
  t273 = (v6974 * v6936)
  t274 = (v6981 ^ v6714)
  t275 = concat(0x0, ((v7007 == 1) ? 0x1 : 0x0))
  t276 = (v7015 ^ v7013)
  t277 = (v7017 * v7013)
  t278 = (v7028 >> 0x3c)
  t279 = (v7037 >> 0x20)
  t280 = (v7039 >> (zext<64>(extract<7:0>(v7030)) & 0x3f))
  t281 = zext<?>(v7053)
  t282 = (v7054 * v6778)
  t283 = (v7046 ^ v7024)
  t284 = (v7065 * v7013)
  t285 = (v7078 ^ v7076)
  t286 = (v7080 * v7076)
  t287 = (v7091 >> 0x3c)
  t288 = (v7100 >> 0x20)
  t289 = (v7102 >> (zext<64>(extract<7:0>(v7093)) & 0x3f))
  t290 = (v7109 ^ v7087)
  t291 = (v7116 * v7076)
  t292 = (v7072 ^ v7123)
  t293 = (v7136 ^ v7134)
  t294 = (v7138 * v7134)
  t295 = (v7149 >> 0x3c)
  t296 = (v7158 >> 0x20)
  t297 = (v7160 >> (zext<64>(extract<7:0>(v7151)) & 0x3f))
  t298 = (v7174 ^ v7127)
  t299 = (v7167 ^ v7145)
  t300 = (v7183 * v7134)
  t301 = (v7190 ^ v7123)
  t302 = (v7201 ^ v7194)
  t303 = (v7210 + v7061)
  t304 = zext<?>(v7220)
  t305 = zext<?>(v7223)
  t306 = (v7203 | v7176)
  t307 = concat(extract<63:8>(v7231), ((v7236 == 1) ? 0x1 : 0x0))
  t308 = (v7242 ^ v7240)
  t309 = (v7244 * v7240)
  t310 = (v7255 >> 0x3c)
  t311 = (v7264 >> 0x20)
  t312 = (v7266 >> (zext<64>(extract<7:0>(v7257)) & 0x3f))
  t313 = (v7273 ^ v7251)
  t314 = (v7280 * v7240)
  t315 = concat(0x0, ((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v7236 == 1) ? 0x1 : 0x0)))
  t316 = (v7287 ^ v7123)
  t317 = concat(0x0, ((v7320 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v7325)
  t319 = zext<?>(v7328)
  t320 = (v7336 | v7224)
  t321 = (v7345 * v7338)
  t322 = (v7351 + v7347)
  t323 = (v7382 - v7061)
  t324 = (v7009 ^ v7392)
  t325 = (v7394 * v7392)
  t326 = (v7405 >> 0x3c)
  t327 = (v7414 >> 0x20)
  t328 = (v7416 >> (zext<64>(extract<7:0>(v7407)) & 0x3f))
  t329 = (v7384 * v7224)
  t330 = (v7423 ^ v7401)
  t331 = (v7434 * v7392)
  t332 = (v7441 ^ v7123)
  t333 = (v7445 - v7061)
  t334 = (v7452 - v7430)
  t335 = (v7468 + v7460)
  t336 = (v7470 * v7329)
  t337 = (v7430 + v7212)
  t338 = (v7490 + v7482)
  t339 = (v7492 + v7478)
  t340 = (v7510 * v6502)
  t341 = (v7517 * v7338)
  t342 = (v7521 + v6508)
  t343 = (v7566 ^ v6504)
  t344 = (v7575 + v7568)
  t345 = (v7598 + v7212)
  t346 = (v7625 * v7338)
  t347 = (v7627 + v7365)
  t348 = (v7639 + v7631)
  t349 = (v7641 + v7500)
  t350 = (v6288 + v7669)
  t351 = zext<?>(v7695)
  t352 = zext<?>(v7756)
  t353 = zext<?>(v7817)
  t354 = zext<?>(v7908)
  t355 = zext<?>(v7969)
  t356 = zext<?>(v8000)
  t357 = zext<?>(v8031)
  t358 = zext<?>(v8152)
  t359 = zext<?>(v8213)
  t360 = zext<?>(v8304)
  t361 = zext<?>(v8365)
  t362 = zext<?>(v8456)
  t363 = (v7675 + v7669)
  t364 = (v8479 & 0xfffffffffffffff0)
  t365 = (v8490 - 0x8)
  t366 = (v8509 + v8507)
  t367 = (v8530 + v8507)
  t368 = (v8511 + 0x140003dc3)
  t369 = (v8559 + v8551)
  t370 = (v8497 - 0x8)
  t371 = (v8571 - 0x28)
  t372 = (v8599 * v8595)
  t373 = (v8629 ^ v8597)
  t374 = concat(0x0, (((~(v8649) & ~(v8653)) == 1) ? 0x1 : 0x0))
  t375 = (v8659 * v8657)
  t376 = (v8661 + v8583)
  t377 = (v8665 + 0xffffffffffffffd8)
  t378 = (v8673 - v8631)
  t379 = (v8689 + v8681)
  t380 = (v8691 * v8655)
  t381 = (v8631 + v8616)
  t382 = (v8703 + v8699)
  t383 = (v8719 ^ v8597)
  t384 = (v8741 ^ v8739)
  t385 = (v8743 * v8739)
  t386 = (v8754 >> 0x3c)
  t387 = (v8763 >> 0x20)
  t388 = (v8765 >> (zext<64>(extract<7:0>(v8756)) & 0x3f))
  t389 = (v8772 + v8721)
  t390 = (v8774 ^ v8750)
  t391 = (v8800 * v8739)
  t392 = (v8813 ^ v8811)
  t393 = (v8815 * v8811)
  t394 = (v8826 >> 0x3c)
  t395 = (v8835 >> 0x20)
  t396 = (v8837 >> (zext<64>(extract<7:0>(v8828)) & 0x3f))
  t397 = (v8844 ^ v8822)
  t398 = (v8851 * v8811)
  t399 = (v8858 ^ v8807)
  t400 = (v8869 + v8862)
  t401 = (v8881 ^ v8879)
  t402 = (v8883 * v8879)
  t403 = (v8894 >> 0x3c)
  t404 = (v8903 >> 0x20)
  t405 = (v8905 >> (zext<64>(extract<7:0>(v8896)) & 0x3f))
  t406 = (v8912 ^ v8890)
  t407 = (v8919 * v8879)
  t408 = (v8926 ^ v8807)
  t409 = (v8939 ^ v8937)
  t410 = (v8941 * v8937)
  t411 = (v8952 >> 0x3c)
  t412 = (v8961 >> 0x20)
  t413 = (v8963 >> (zext<64>(extract<7:0>(v8954)) & 0x3f))
  t414 = (v8977 ^ v8930)
  t415 = (v8970 ^ v8948)
  t416 = (v8986 * v8937)
  t417 = (v8993 ^ v8807)
  t418 = (v9004 ^ v8997)
  t419 = (v9006 | v8979)
  t420 = concat(0x0, ((v9025 == 1) ? 0x1 : 0x0))
  t421 = (v8593 ^ v9029)
  t422 = (v9031 * v9029)
  t423 = (v9042 >> 0x3c)
  t424 = (v9051 >> 0x20)
  t425 = (v9053 >> (zext<64>(extract<7:0>(v9044)) & 0x3f))
  t426 = (v9060 ^ v9038)
  t427 = (v9067 * v9029)
  t428 = (v9074 ^ v8807)
  t429 = concat(0x0, ((v9100 == 1) ? 0x1 : 0x0))
  t430 = (v9108 ^ v9106)
  t431 = (v9110 * v9106)
  t432 = (v9121 >> 0x3c)
  t433 = (v9130 >> 0x20)
  t434 = (v9132 >> (zext<64>(extract<7:0>(v9123)) & 0x3f))
  t435 = zext<?>(v9146)
  t436 = (v9147 * v8871)
  t437 = (v9139 ^ v9117)
  t438 = (v9158 * v9106)
  t439 = (v9171 ^ v9169)
  t440 = (v9173 * v9169)
  t441 = (v9184 >> 0x3c)
  t442 = (v9193 >> 0x20)
  t443 = (v9195 >> (zext<64>(extract<7:0>(v9186)) & 0x3f))
  t444 = (v9202 ^ v9180)
  t445 = (v9209 * v9169)
  t446 = (v9165 ^ v9216)
  t447 = (v9229 ^ v9227)
  t448 = (v9231 * v9227)
  t449 = (v9242 >> 0x3c)
  t450 = (v9251 >> 0x20)
  t451 = (v9253 >> (zext<64>(extract<7:0>(v9244)) & 0x3f))
  t452 = (v9267 ^ v9220)
  t453 = (v9260 ^ v9238)
  t454 = (v9276 * v9227)
  t455 = (v9283 ^ v9216)
  t456 = (v9294 ^ v9287)
  t457 = (v9303 + v9154)
  t458 = zext<?>(v9313)
  t459 = zext<?>(v9316)
  t460 = (v9296 | v9269)
  t461 = concat(extract<63:8>(v9324), ((v9329 == 1) ? 0x1 : 0x0))
  t462 = (v9335 ^ v9333)
  t463 = (v9337 * v9333)
  t464 = (v9348 >> 0x3c)
  t465 = (v9357 >> 0x20)
  t466 = (v9359 >> (zext<64>(extract<7:0>(v9350)) & 0x3f))
  t467 = (v9366 ^ v9344)
  t468 = (v9373 * v9333)
  t469 = concat(0x0, ((((~(v8649) & ~(v8653)) == 1) ? 0x1 : 0x0) & ((v9329 == 1) ? 0x1 : 0x0)))
  t470 = (v9380 ^ v9216)
  t471 = concat(0x0, ((v9413 == 1) ? 0x1 : 0x0))
  t472 = zext<?>(v9418)
  t473 = zext<?>(v9421)
  t474 = (v9429 | v9317)
  t475 = (v9438 * v9431)
  t476 = (v9444 + v9440)
  t477 = (v9475 - v9154)
  t478 = (v9102 ^ v9485)
  t479 = (v9487 * v9485)
  t480 = (v9498 >> 0x3c)
  t481 = (v9507 >> 0x20)
  t482 = (v9509 >> (zext<64>(extract<7:0>(v9500)) & 0x3f))
  t483 = (v9477 * v9317)
  t484 = (v9516 ^ v9494)
  t485 = (v9527 * v9485)
  t486 = (v9534 ^ v9216)
  t487 = (v9538 - v9154)
  t488 = (v9545 - v9523)
  t489 = (v9561 + v9553)
  t490 = (v9563 * v9422)
  t491 = (v9523 + v9305)
  t492 = (v9583 + v9575)
  t493 = (v9585 + v9571)
  t494 = (v9603 * v8595)
  t495 = (v9610 * v9431)
  t496 = (v9614 + v8601)
  t497 = (v9659 ^ v8597)
  t498 = (v9668 + v9661)
  t499 = (v9691 + v9305)
  t500 = (v9718 * v9431)
  t501 = (v9720 + v9458)
  t502 = (v9732 + v9724)
  t503 = (v9734 + v9593)
  t504 = (v8585 + 0x28)
  t505 = (v9750 + 0x8)
  t506 = (v9762 - 0x8)
  t507 = (v9764 + 0x8)
  t508 = (0x1c0 + v9839)
  t509 = (v9840 + 0x8)
  t510 = extract<63:56>(v2048)
  t511 = extract<55:48>(v2048)
  t512 = extract<47:40>(v2048)
  t513 = extract<39:32>(v2048)
  t514 = extract<31:24>(v2048)
  t515 = extract<23:16>(v2048)
  t516 = extract<15:8>(v2048)
  t517 = extract<63:56>(v2050)
  t518 = extract<55:48>(v2050)
  t519 = extract<47:40>(v2050)
  t520 = extract<39:32>(v2050)
  t521 = extract<31:24>(v2050)
  t522 = extract<23:16>(v2050)
  t523 = extract<15:8>(v2050)
  t524 = extract<63:56>(v2054)
  t525 = extract<55:48>(v2054)
  t526 = extract<47:40>(v2054)
  t527 = extract<39:32>(v2054)
  t528 = extract<31:24>(v2054)
  t529 = extract<23:16>(v2054)
  t530 = extract<15:8>(v2054)
  t531 = extract<63:56>(v2058)
  t532 = extract<55:48>(v2058)
  t533 = extract<47:40>(v2058)
  t534 = extract<39:32>(v2058)
  t535 = extract<31:24>(v2058)
  t536 = extract<23:16>(v2058)
  t537 = extract<15:8>(v2058)
  t538 = extract<63:56>(v2056)
  t539 = extract<55:48>(v2056)
  t540 = extract<47:40>(v2056)
  t541 = extract<39:32>(v2056)
  t542 = extract<31:24>(v2056)
  t543 = extract<23:16>(v2056)
  t544 = extract<15:8>(v2056)
  t545 = extract<63:56>(v2051)
  t546 = extract<55:48>(v2051)
  t547 = extract<47:40>(v2051)
  t548 = extract<39:32>(v2051)
  t549 = extract<31:24>(v2051)
  t550 = extract<23:16>(v2051)
  t551 = extract<15:8>(v2051)
  t552 = extract<63:56>(v2053)
  t553 = extract<55:48>(v2053)
  t554 = extract<47:40>(v2053)
  t555 = extract<39:32>(v2053)
  t556 = extract<31:24>(v2053)
  t557 = extract<23:16>(v2053)
  t558 = extract<15:8>(v2053)
  t559 = extract<63:56>(v2055)
  t560 = extract<55:48>(v2055)
  t561 = extract<47:40>(v2055)
  t562 = extract<39:32>(v2055)
  t563 = extract<31:24>(v2055)
  t564 = extract<23:16>(v2055)
  t565 = extract<15:8>(v2055)
  t566 = extract<63:56>(v2057)
  t567 = extract<55:48>(v2057)
  t568 = extract<47:40>(v2057)
  t569 = extract<39:32>(v2057)
  t570 = extract<31:24>(v2057)
  t571 = extract<23:16>(v2057)
  t572 = extract<15:8>(v2057)
  t573 = extract<63:56>(v2403)
  t574 = extract<55:48>(v2403)
  t575 = extract<47:40>(v2403)
  t576 = extract<39:32>(v2403)
  t577 = extract<31:24>(v2403)
  t578 = extract<23:16>(v2403)
  t579 = extract<15:8>(v2403)
  t580 = extract<63:56>(v2059)
  t581 = extract<55:48>(v2059)
  t582 = extract<47:40>(v2059)
  t583 = extract<39:32>(v2059)
  t584 = extract<31:24>(v2059)
  t585 = extract<23:16>(v2059)
  t586 = extract<15:8>(v2059)
  t587 = extract<63:56>(v2049)
  t588 = extract<55:48>(v2049)
  t589 = extract<47:40>(v2049)
  t590 = extract<39:32>(v2049)
  t591 = extract<31:24>(v2049)
  t592 = extract<23:16>(v2049)
  t593 = extract<15:8>(v2049)
  t594 = extract<63:56>(v2805)
  t595 = extract<55:48>(v2805)
  t596 = extract<47:40>(v2805)
  t597 = extract<39:32>(v2805)
  t598 = extract<31:24>(v2805)
  t599 = extract<23:16>(v2805)
  t600 = extract<15:8>(v2805)
  t601 = extract<63:56>(v2974)
  t602 = extract<55:48>(v2974)
  t603 = extract<47:40>(v2974)
  t604 = extract<39:32>(v2974)
  t605 = extract<31:24>(v2974)
  t606 = extract<23:16>(v2974)
  t607 = extract<15:8>(v2974)
  t608 = (v4307 - v4314)
  t609 = (extract<31:0>(v4331) & extract<31:0>(v4256))
  t610 = (v4656 - v4663)
  t611 = (0x1 & ((v4594 == 1) ? 0x1 : 0x0))
  t612 = zext<?>(v4677)
  t613 = (extract<31:0>(v4675) & v4678)
  t614 = extract<63:56>(v4682)
  t615 = extract<55:48>(v4682)
  t616 = extract<47:40>(v4682)
  t617 = extract<39:32>(v4682)
  t618 = extract<31:24>(v4681)
  t619 = extract<23:16>(v4681)
  t620 = extract<15:8>(v4681)
  t621 = extract<63:56>(v4753)
  t622 = extract<55:48>(v4753)
  t623 = extract<47:40>(v4753)
  t624 = extract<39:32>(v4753)
  t625 = extract<31:24>(v4753)
  t626 = extract<23:16>(v4753)
  t627 = extract<15:8>(v4753)
  t628 = extract<63:56>(v4773)
  t629 = extract<55:48>(v4773)
  t630 = extract<47:40>(v4773)
  t631 = extract<39:32>(v4773)
  t632 = extract<31:24>(v4773)
  t633 = extract<23:16>(v4773)
  t634 = extract<15:8>(v4773)
  t635 = (v5238 - v5245)
  t636 = extract<63:56>(v5434)
  t637 = extract<55:48>(v5434)
  t638 = extract<47:40>(v5434)
  t639 = extract<39:32>(v5434)
  t640 = extract<31:24>(v5434)
  t641 = extract<23:16>(v5434)
  t642 = extract<15:8>(v5434)
  t643 = extract<31:0>(v5455)
  t644 = (v5457 & 0x84507b)
  t645 = (v5460 + v5460)
  t646 = extract<31:0>((v4962 + v5477))
  t647 = (v5479 & 0x7ffffff)
  t648 = -(v5468)
  t649 = (v5492 + extract<31:0>(v4962))
  t650 = (v5501 + 0x484507b)
  t651 = (v5510 & 0x7ffffff)
  t652 = (extract<31:0>(v5540) & 0x15120c1)
  t653 = (v5484 - 0x484507b)
  t654 = (v5519 - v5484)
  t655 = (extract<31:0>(v5531) + extract<31:0>(v5570))
  t656 = extract<31:0>((v5590 + v5598))
  t657 = (v5600 & 0x7ffffff)
  t658 = (v5600 - v5547)
  t659 = (v5613 - extract<31:0>(v5587))
  t660 = (0x7ffffff & v5622)
  t661 = (extract<31:0>(v5664) & 0x16c)
  t662 = (v5589 & 0x7ffffff)
  t663 = (extract<31:0>(v5693) & extract<31:0>(v5570))
  t664 = (v5605 - 0xa89060)
  t665 = (extract<31:0>(v5718) | v5695)
  t666 = (v5631 - v5605)
  t667 = (v5547 + extract<31:0>(v5587))
  t668 = (extract<31:0>(v5778) & extract<31:0>(v5587))
  t669 = (v5780 | extract<31:0>(v5743))
  t670 = (v5788 | v5671)
  t671 = (v5720 + extract<31:0>(v5655))
  t672 = (v5804 - v5796)
  t673 = (v5813 + 0x2b6)
  t674 = extract<63:56>(v5442)
  t675 = extract<55:48>(v5442)
  t676 = extract<47:40>(v5442)
  t677 = extract<39:32>(v5442)
  t678 = extract<31:24>(v5442)
  t679 = extract<23:16>(v5442)
  t680 = extract<15:8>(v5442)
  t681 = extract<63:56>(v5902)
  t682 = extract<55:48>(v5902)
  t683 = extract<47:40>(v5902)
  t684 = extract<39:32>(v5902)
  t685 = extract<31:24>(v5902)
  t686 = extract<23:16>(v5902)
  t687 = extract<15:8>(v5902)
  t688 = extract<63:56>(v6204)
  t689 = extract<55:48>(v6204)
  t690 = extract<47:40>(v6204)
  t691 = extract<39:32>(v6204)
  t692 = extract<31:24>(v6204)
  t693 = extract<23:16>(v6204)
  t694 = extract<15:8>(v6204)
  t695 = extract<63:56>(v6338)
  t696 = extract<55:48>(v6338)
  t697 = extract<47:40>(v6338)
  t698 = extract<39:32>(v6338)
  t699 = extract<31:24>(v6338)
  t700 = extract<23:16>(v6338)
  t701 = extract<15:8>(v6338)
  t702 = extract<63:56>(v6369)
  t703 = extract<55:48>(v6369)
  t704 = extract<47:40>(v6369)
  t705 = extract<39:32>(v6369)
  t706 = extract<31:24>(v6369)
  t707 = extract<23:16>(v6369)
  t708 = extract<15:8>(v6369)
  t709 = extract<63:56>(v6473)
  t710 = extract<55:48>(v6473)
  t711 = extract<47:40>(v6473)
  t712 = extract<39:32>(v6473)
  t713 = extract<31:24>(v6473)
  t714 = extract<23:16>(v6473)
  t715 = extract<15:8>(v6473)
  t716 = extract<63:56>(v6502)
  t717 = extract<55:48>(v6502)
  t718 = extract<47:40>(v6502)
  t719 = extract<39:32>(v6502)
  t720 = extract<31:24>(v6502)
  t721 = extract<23:16>(v6502)
  t722 = extract<15:8>(v6502)
  t723 = extract<63:56>(v6508)
  t724 = extract<55:48>(v6508)
  t725 = extract<47:40>(v6508)
  t726 = extract<39:32>(v6508)
  t727 = extract<31:24>(v6508)
  t728 = extract<23:16>(v6508)
  t729 = extract<15:8>(v6508)
  t730 = (v6504 - v6545)
  t731 = extract<63:56>(v6504)
  t732 = extract<55:48>(v6504)
  t733 = extract<47:40>(v6504)
  t734 = extract<39:32>(v6504)
  t735 = extract<31:24>(v6504)
  t736 = extract<23:16>(v6504)
  t737 = extract<15:8>(v6504)
  t738 = extract<63:56>(v6688)
  t739 = extract<55:48>(v6688)
  t740 = extract<47:40>(v6688)
  t741 = extract<39:32>(v6688)
  t742 = extract<31:24>(v6688)
  t743 = extract<23:16>(v6688)
  t744 = extract<15:8>(v6688)
  t745 = (v6985 - v6992)
  t746 = (extract<31:0>(v7011) & extract<31:0>(v6934))
  t747 = extract<31:0>(v6504)
  t748 = (v7220 & extract<31:0>(v6562))
  t749 = (v7298 - v7305)
  t750 = ((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v7236 == 1) ? 0x1 : 0x0))
  t751 = zext<?>(v7324)
  t752 = (extract<31:0>(v7322) & v7325)
  t753 = extract<63:56>(v7369)
  t754 = extract<55:48>(v7369)
  t755 = extract<47:40>(v7369)
  t756 = extract<39:32>(v7369)
  t757 = extract<31:24>(v7369)
  t758 = extract<23:16>(v7369)
  t759 = extract<15:8>(v7369)
  t760 = extract<63:56>(v7500)
  t761 = extract<55:48>(v7500)
  t762 = extract<47:40>(v7500)
  t763 = extract<39:32>(v7500)
  t764 = extract<31:24>(v7500)
  t765 = extract<23:16>(v7500)
  t766 = extract<15:8>(v7500)
  t767 = extract<63:56>(v7525)
  t768 = extract<55:48>(v7525)
  t769 = extract<47:40>(v7525)
  t770 = extract<39:32>(v7525)
  t771 = extract<31:24>(v7525)
  t772 = extract<23:16>(v7525)
  t773 = extract<15:8>(v7525)
  t774 = extract<63:56>(v7577)
  t775 = extract<55:48>(v7577)
  t776 = extract<47:40>(v7577)
  t777 = extract<39:32>(v7577)
  t778 = extract<31:24>(v7577)
  t779 = extract<23:16>(v7577)
  t780 = extract<15:8>(v7577)
  t781 = extract<63:56>(v7606)
  t782 = extract<55:48>(v7606)
  t783 = extract<47:40>(v7606)
  t784 = extract<39:32>(v7606)
  t785 = extract<31:24>(v7606)
  t786 = extract<23:16>(v7606)
  t787 = extract<15:8>(v7606)
  t788 = concat(v7586, v7587, v7588, v7589, v7590, v7591, v7592, v7593, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t789 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t790 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t791 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t792 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t793 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7556, v7557, v7558, v7559, v7560, v7561, v7562, v7563)
  t794 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t795 = concat(v7545, v7546, v7547, v7548, v7549, v7550, v7551, v7552, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t796 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t797 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t798 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t799 = concat(v5924, v5925, v5926, v5927, v5928, v5929, v5930, v5931, v7534, v7535, v7536, v7537, v7538, v7539, v7540, v7541)
  t800 = extract<63:56>(v8511)
  t801 = extract<55:48>(v8511)
  t802 = extract<47:40>(v8511)
  t803 = extract<39:32>(v8511)
  t804 = extract<31:24>(v8511)
  t805 = extract<23:16>(v8511)
  t806 = extract<15:8>(v8511)
  t807 = extract<63:56>(v8532)
  t808 = extract<55:48>(v8532)
  t809 = extract<47:40>(v8532)
  t810 = extract<39:32>(v8532)
  t811 = extract<31:24>(v8532)
  t812 = extract<23:16>(v8532)
  t813 = extract<15:8>(v8532)
  t814 = extract<63:56>(v7665)
  t815 = extract<55:48>(v7665)
  t816 = extract<47:40>(v7665)
  t817 = extract<39:32>(v7665)
  t818 = extract<31:24>(v7665)
  t819 = extract<23:16>(v7665)
  t820 = extract<15:8>(v7665)
  t821 = extract<63:56>(v8595)
  t822 = extract<55:48>(v8595)
  t823 = extract<47:40>(v8595)
  t824 = extract<39:32>(v8595)
  t825 = extract<31:24>(v8595)
  t826 = extract<23:16>(v8595)
  t827 = extract<15:8>(v8595)
  t828 = extract<63:56>(v8601)
  t829 = extract<55:48>(v8601)
  t830 = extract<47:40>(v8601)
  t831 = extract<39:32>(v8601)
  t832 = extract<31:24>(v8601)
  t833 = extract<23:16>(v8601)
  t834 = extract<15:8>(v8601)
  t835 = (v8597 - v8638)
  t836 = extract<63:56>(v8597)
  t837 = extract<55:48>(v8597)
  t838 = extract<47:40>(v8597)
  t839 = extract<39:32>(v8597)
  t840 = extract<31:24>(v8597)
  t841 = extract<23:16>(v8597)
  t842 = extract<15:8>(v8597)
  t843 = extract<63:56>(v8781)
  t844 = extract<55:48>(v8781)
  t845 = extract<47:40>(v8781)
  t846 = extract<39:32>(v8781)
  t847 = extract<31:24>(v8781)
  t848 = extract<23:16>(v8781)
  t849 = extract<15:8>(v8781)
  t850 = (v9078 - v9085)
  t851 = (extract<31:0>(v9104) & extract<31:0>(v9027))
  t852 = extract<31:0>(v8597)
  t853 = (v9313 & extract<31:0>(v8655))
  t854 = (v9391 - v9398)
  t855 = ((((~(v8649) & ~(v8653)) == 1) ? 0x1 : 0x0) & ((v9329 == 1) ? 0x1 : 0x0))
  t856 = zext<?>(v9417)
  t857 = (extract<31:0>(v9415) & v9418)
  t858 = extract<63:56>(v9462)
  t859 = extract<55:48>(v9462)
  t860 = extract<47:40>(v9462)
  t861 = extract<39:32>(v9462)
  t862 = extract<31:24>(v9462)
  t863 = extract<23:16>(v9462)
  t864 = extract<15:8>(v9462)
  t865 = extract<63:56>(v9593)
  t866 = extract<55:48>(v9593)
  t867 = extract<47:40>(v9593)
  t868 = extract<39:32>(v9593)
  t869 = extract<31:24>(v9593)
  t870 = extract<23:16>(v9593)
  t871 = extract<15:8>(v9593)
  t872 = extract<63:56>(v9618)
  t873 = extract<55:48>(v9618)
  t874 = extract<47:40>(v9618)
  t875 = extract<39:32>(v9618)
  t876 = extract<31:24>(v9618)
  t877 = extract<23:16>(v9618)
  t878 = extract<15:8>(v9618)
  t879 = extract<63:56>(v9670)
  t880 = extract<55:48>(v9670)
  t881 = extract<47:40>(v9670)
  t882 = extract<39:32>(v9670)
  t883 = extract<31:24>(v9670)
  t884 = extract<23:16>(v9670)
  t885 = extract<15:8>(v9670)
  t886 = extract<63:56>(v9699)
  t887 = extract<55:48>(v9699)
  t888 = extract<47:40>(v9699)
  t889 = extract<39:32>(v9699)
  t890 = extract<31:24>(v9699)
  t891 = extract<23:16>(v9699)
  t892 = extract<15:8>(v9699)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429fdb3b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14247d29e: mov rbp, rsp
    rbp = v2770;

    // 0x14247d2a8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14247d2b0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14247d2b9: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14247d2c1: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14247d2cd: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x14247d2d5: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14247d305: mov r11, rcx
    r11 = v2884;

    // 0x14247d34a: mov rcx, rax
    rcx = v2918;

    // 0x14247d354: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14247d363: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14247d373: mov rcx, rsi
    rcx = v2820;

    // 0x14247d3c8: mov r11, r10
    r11 = v2926;

    // 0x14247d3d5: mov rsi, r15
    rsi = v3092;

    // 0x14247d3df: mov rcx, rsi
    rcx = v3107;

    // 0x14247d3e6: mov rax, rsi
    rax = v3107;

    // 0x14247d3fa: mov r10, r15
    r10 = v3092;

    // 0x14247d404: mov rcx, r10
    rcx = v3147;

    // 0x14247d40f: mov r12, r10
    r12 = v3147;

    // 0x14247d45b: mov r10, r15
    r10 = v3092;

    // 0x14247d465: mov rcx, r10
    rcx = v3277;

    // 0x14247d46c: mov r11, r10
    r11 = v3277;

    // 0x14247d4ab: mov rdx, r15
    rdx = v3092;

    // 0x14247d4b5: mov rcx, rdx
    rcx = v3380;

    // 0x14247d4bc: mov r10, rdx
    r10 = v3380;

    // 0x14247d4fa: mov r10, r15
    r10 = v3092;

    // 0x14247d504: mov rcx, r10
    rcx = v3477;

    // 0x14247d50b: mov rax, r10
    rax = v3477;

    // 0x14247d52d: mov r10, r15
    r10 = v3092;

    // 0x14247d537: mov rcx, r10
    rcx = v3546;

    // 0x14247d53e: mov r11, r10
    r11 = v3546;

    // 0x14247d572: mov rsi, r14
    rsi = v2818;

    // 0x14247d58b: mov rax, r14
    rax = v2818;

    // 0x14247d58e: mov r10, r14
    r10 = v2818;

    // 0x14247d5a7: mov r13, rcx
    r13 = v3604;

    // 0x14247d5cc: mov r14, rax
    r14 = v3752;

    // 0x14247d5d6: mov r14, r10
    r14 = v3653;

    // 0x14247d637: add rdi, qword ptr [rbp - 0x18]
    rdi = v3211;

    // 0x14247d63b: mov r9, rdi
    r9 = v3924;

    // 0x14247d648: mov r10, qword ptr [rbp - 0x30]
    r10 = v2835;

    // 0x14247d66e: mov rdi, r8
    rdi = v2833;

    // 0x14247d671: xor rdi, rdx
    rdi = t1;

    // 0x14247d674: imul rdi, rdx
    rdi = t2;

    // 0x14247d678: mov rcx, rdi
    rcx = v3985;

    // 0x14247d67b: shr rcx, 0x3c
    rcx = t3;

    // 0x14247d67f: mov rax, rdi
    rax = v3985;

    // 0x14247d682: shr rax, 0x20
    rax = t4;

    // 0x14247d686: shr rax, cl
    rax = t5;

    // 0x14247d693: mov rbx, r8
    rbx = v2833;

    // 0x14247d696: xor rbx, r11
    rbx = t6;

    // 0x14247d699: imul rbx, r11
    rbx = t7;

    // 0x14247d69d: mov rcx, rbx
    rcx = v4025;

    // 0x14247d6a0: shr rcx, 0x3c
    rcx = t8;

    // 0x14247d6a4: mov rsi, rbx
    rsi = v4025;

    // 0x14247d6a7: shr rsi, 0x20
    rsi = t9;

    // 0x14247d6ab: shr rsi, cl
    rsi = t10;

    // 0x14247d6ae: xor rax, rdi
    rax = t11;

    // 0x14247d6b1: imul rax, rdx
    rax = t12;

    // 0x14247d6b5: xor rsi, rbx
    rsi = t13;

    // 0x14247d6b8: imul rsi, r11
    rsi = t14;

    // 0x14247d6bc: xor rax, rsi
    rax = t15;

    // 0x14247d6c9: add r14, rax
    r14 = t16;

    // 0x14247d6d6: mov rdx, r8
    rdx = v2833;

    // 0x14247d6d9: xor rdx, rax
    rdx = t17;

    // 0x14247d6dc: imul rdx, rax
    rdx = t18;

    // 0x14247d6e0: mov rcx, rdx
    rcx = v4104;

    // 0x14247d6e3: shr rcx, 0x3c
    rcx = t19;

    // 0x14247d6e7: mov rdi, rdx
    rdi = v4104;

    // 0x14247d6ea: shr rdi, 0x20
    rdi = t20;

    // 0x14247d6ee: shr rdi, cl
    rdi = t21;

    // 0x14247d6f1: xor rdi, rdx
    rdi = t22;

    // 0x14247d6f4: imul rdi, rax
    rdi = t23;

    // 0x14247d6f8: xor rdi, rsi
    rdi = t24;

    // 0x14247d705: xor rdx, rdi
    rdx = t25;

    // 0x14247d712: mov rdi, r8
    rdi = v2833;

    // 0x14247d715: xor rdi, rax
    rdi = t26;

    // 0x14247d718: imul rdi, rax
    rdi = t27;

    // 0x14247d71c: mov rcx, rdi
    rcx = v4171;

    // 0x14247d71f: shr rcx, 0x3c
    rcx = t28;

    // 0x14247d723: mov r11, rdi
    r11 = v4171;

    // 0x14247d726: shr r11, 0x20
    r11 = t29;

    // 0x14247d72a: shr r11, cl
    r11 = t30;

    // 0x14247d72d: xor r11, rdi
    r11 = t31;

    // 0x14247d730: imul r11, rax
    r11 = t32;

    // 0x14247d734: xor r11, rsi
    r11 = t33;

    // 0x14247d741: xor rcx, r11
    rcx = t34;

    // 0x14247d74f: or rcx, rdx
    rcx = t35;

    // 0x14247d752: sete al
    rax = t36;

    // 0x14247d75f: xor r8, rdx
    r8 = t37;

    // 0x14247d762: imul r8, rdx
    r8 = t38;

    // 0x14247d766: mov rcx, r8
    rcx = v4267;

    // 0x14247d769: shr rcx, 0x3c
    rcx = t39;

    // 0x14247d76d: mov r11, r8
    r11 = v4267;

    // 0x14247d770: shr r11, 0x20
    r11 = t40;

    // 0x14247d774: shr r11, cl
    r11 = t41;

    // 0x14247d777: xor r11, r8
    r11 = t42;

    // 0x14247d77a: imul r11, rdx
    r11 = t43;

    // 0x14247d77e: xor r11, rsi
    r11 = t44;

    // 0x14247d791: sete r9b
    r9 = t45;

    // 0x14247d795: and r9d, eax
    r9 = t46;

    // 0x14247d798: imul r9, r14
    r9 = t47;

    // 0x14247d7a9: mov r14, r10
    r14 = v3936;

    // 0x14247d7bd: mov r10, qword ptr [rbp - 8]
    r10 = v2974;

    // 0x14247d7c1: mov rdx, r10
    rdx = v4368;

    // 0x14247d7c4: xor rdx, rax
    rdx = t48;

    // 0x14247d7c7: imul rdx, rax
    rdx = t49;

    // 0x14247d7cb: mov rcx, rdx
    rcx = v4379;

    // 0x14247d7ce: shr rcx, 0x3c
    rcx = t50;

    // 0x14247d7d2: mov rsi, rdx
    rsi = v4379;

    // 0x14247d7d5: shr rsi, 0x20
    rsi = t51;

    // 0x14247d7d9: shr rsi, cl
    rsi = t52;

    // 0x14247d7dc: xor rsi, rdx
    rsi = t53;

    // 0x14247d7df: imul rsi, rax
    rsi = t54;

    // 0x14247d7ed: mov r11, r10
    r11 = v4368;

    // 0x14247d7f0: xor r11, rdx
    r11 = t55;

    // 0x14247d7f3: imul r11, rdx
    r11 = t56;

    // 0x14247d7f7: mov rcx, r11
    rcx = v4430;

    // 0x14247d7fa: shr rcx, 0x3c
    rcx = t57;

    // 0x14247d7fe: mov rax, r11
    rax = v4430;

    // 0x14247d801: shr rax, 0x20
    rax = t58;

    // 0x14247d805: shr rax, cl
    rax = t59;

    // 0x14247d808: xor rax, r11
    rax = t60;

    // 0x14247d80b: imul rax, rdx
    rax = t61;

    // 0x14247d80f: xor rax, rsi
    rax = t62;

    // 0x14247d81c: mov r11, r10
    r11 = v4368;

    // 0x14247d81f: xor r11, rdx
    r11 = t63;

    // 0x14247d822: imul r11, rdx
    r11 = t64;

    // 0x14247d826: mov rcx, r11
    rcx = v4488;

    // 0x14247d829: shr rcx, 0x3c
    rcx = t65;

    // 0x14247d82d: mov rbx, r11
    rbx = v4488;

    // 0x14247d830: shr rbx, 0x20
    rbx = t66;

    // 0x14247d834: shr rbx, cl
    rbx = t67;

    // 0x14247d841: xor rcx, rax
    rcx = t68;

    // 0x14247d844: xor rbx, r11
    rbx = t69;

    // 0x14247d847: imul rbx, rdx
    rbx = t70;

    // 0x14247d84b: xor rbx, rsi
    rbx = t71;

    // 0x14247d858: xor rax, rbx
    rax = t72;

    // 0x14247d872: sub r13, r9
    r13 = t73;

    // 0x14247d875: imul r13, rdx
    r13 = v4577;

    // 0x14247d879: or rax, rcx
    rax = t74;

    // 0x14247d87c: sete al
    rax = t75;

    // 0x14247d889: mov r11, r10
    r11 = v4368;

    // 0x14247d88c: xor r11, rdx
    r11 = t76;

    // 0x14247d88f: imul r11, rdx
    r11 = t77;

    // 0x14247d893: mov rcx, r11
    rcx = v4609;

    // 0x14247d896: shr rcx, 0x3c
    rcx = t78;

    // 0x14247d89a: mov rbx, r11
    rbx = v4609;

    // 0x14247d89d: shr rbx, 0x20
    rbx = t79;

    // 0x14247d8a1: shr rbx, cl
    rbx = t80;

    // 0x14247d8a4: xor rbx, r11
    rbx = t81;

    // 0x14247d8a7: imul rbx, rdx
    rbx = t82;

    // 0x14247d8ab: and r8b, al
    r8 = t83;

    // 0x14247d8ae: xor rbx, rsi
    rbx = t84;

    // 0x14247d8c3: sete cl
    rcx = t85;

    // 0x14247d8c6: movzx eax, r8b
    rax = t86;

    // 0x14247d8ca: and ecx, eax
    rcx = t87;

    // 0x14247d8cc: mov r8, rcx
    r8 = v4682;

    // 0x14247d8dd: mov rdx, r10
    rdx = v4368;

    // 0x14247d8e0: xor rdx, rax
    rdx = t88;

    // 0x14247d8e3: imul rdx, rax
    rdx = t89;

    // 0x14247d8e7: mov rcx, rdx
    rcx = v4713;

    // 0x14247d8ea: shr rcx, 0x3c
    rcx = t90;

    // 0x14247d8ee: mov rdi, rdx
    rdi = v4713;

    // 0x14247d8f1: shr rdi, 0x20
    rdi = t91;

    // 0x14247d8f5: shr rdi, cl
    rdi = t92;

    // 0x14247d8f8: xor rdi, rdx
    rdi = t93;

    // 0x14247d8fb: imul rdi, rax
    rdi = t94;

    // 0x14247d8ff: xor rdi, rsi
    rdi = t95;

    // 0x14247d906: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x14247d90a: add rax, r9
    rax = t96;

    // 0x14247d911: add r9, r13
    r9 = t97;

    // 0x14247d914: mov rax, rdi
    rax = v4753;

    // 0x14247d917: sub rax, r9
    rax = t98;

    // 0x14247d924: add rdi, rax
    rdi = t99;

    // 0x14247d927: imul rdi, r8
    rdi = t100;

    // 0x14247d935: sub r10, r9
    r10 = t101;

    // 0x14247d938: sub r10, rdi
    r10 = t102;

    // 0x14247d94c: mov rcx, r15
    rcx = v4851;

    // 0x14247d953: mov rdx, r15
    rdx = v4851;

    // 0x14247d96a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2886;

    // 0x14247d97c: sub rdx, r9
    rdx = t103;

    // 0x14247d97f: sub rdx, rdi
    rdx = t104;

    // 0x14247d982: sub rdx, r10
    rdx = v4934;

    // 0x14247d98f: add r8, rdx
    r8 = t105;

    // 0x14247d99c: mov r11, qword ptr [rbp - 0x80]
    r11 = v2805;

    // 0x14247d9a0: mov r15, r11
    r15 = v4962;

    // 0x14247d9a3: xor r15, rbx
    r15 = t106;

    // 0x14247d9a6: imul r15, rbx
    r15 = t107;

    // 0x14247d9aa: mov rcx, r15
    rcx = v4973;

    // 0x14247d9ad: shr rcx, 0x3c
    rcx = t108;

    // 0x14247d9b1: mov rdx, r15
    rdx = v4973;

    // 0x14247d9b4: shr rdx, 0x20
    rdx = t109;

    // 0x14247d9b8: shr rdx, cl
    rdx = t110;

    // 0x14247d9c5: mov rax, r11
    rax = v4962;

    // 0x14247d9c8: xor rax, r12
    rax = t111;

    // 0x14247d9cb: imul rax, r12
    rax = t112;

    // 0x14247d9cf: mov rcx, rax
    rcx = v5013;

    // 0x14247d9d2: shr rcx, 0x3c
    rcx = t113;

    // 0x14247d9d6: mov rsi, rax
    rsi = v5013;

    // 0x14247d9d9: shr rsi, 0x20
    rsi = t114;

    // 0x14247d9dd: shr rsi, cl
    rsi = t115;

    // 0x14247d9e0: xor rdx, r15
    rdx = t116;

    // 0x14247d9e3: imul rdx, rbx
    rdx = t117;

    // 0x14247d9e7: xor rsi, rax
    rsi = t118;

    // 0x14247d9ea: imul rsi, r12
    rsi = t119;

    // 0x14247d9ee: xor rdx, rsi
    rdx = t120;

    // 0x14247d9fb: xor rax, rdx
    rax = t121;

    // 0x14247da08: mov rbx, r11
    rbx = v4962;

    // 0x14247da0b: xor rbx, rdx
    rbx = t122;

    // 0x14247da0e: imul rbx, rdx
    rbx = t123;

    // 0x14247da12: mov rcx, rbx
    rcx = v5091;

    // 0x14247da15: shr rcx, 0x3c
    rcx = t124;

    // 0x14247da19: mov r15, rbx
    r15 = v5091;

    // 0x14247da1c: shr r15, 0x20
    r15 = t125;

    // 0x14247da20: shr r15, cl
    r15 = t126;

    // 0x14247da23: xor r15, rbx
    r15 = t127;

    // 0x14247da26: imul r15, rdx
    r15 = t128;

    // 0x14247da2a: xor r15, rsi
    r15 = t129;

    // 0x14247da37: xor rcx, r15
    rcx = t130;

    // 0x14247da3a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3506;

    // 0x14247da49: or rcx, rax
    rcx = t131;

    // 0x14247da4c: sete dl
    rdx = t132;

    // 0x14247da59: mov rbx, r11
    rbx = v4962;

    // 0x14247da5c: xor rbx, rax
    rbx = t133;

    // 0x14247da5f: imul rbx, rax
    rbx = t134;

    // 0x14247da63: mov rcx, rbx
    rcx = v5191;

    // 0x14247da66: shr rcx, 0x3c
    rcx = t135;

    // 0x14247da6a: mov r12, rbx
    r12 = v5191;

    // 0x14247da6d: shr r12, 0x20
    r12 = t136;

    // 0x14247da71: shr r12, cl
    r12 = t137;

    // 0x14247da77: xor r12, rbx
    r12 = t138;

    // 0x14247da7a: imul r12, rax
    r12 = t139;

    // 0x14247da7e: xor r12, rsi
    r12 = t140;

    // 0x14247da90: sete cl
    rcx = t141;

    // 0x14247da93: mov r14, rcx
    r14 = v5262;

    // 0x14247daa0: mov rbx, r11
    rbx = v4962;

    // 0x14247daa3: xor rbx, rax
    rbx = t142;

    // 0x14247daa6: imul rbx, rax
    rbx = t143;

    // 0x14247daaa: mov rcx, rbx
    rcx = v5277;

    // 0x14247daad: shr rcx, 0x3c
    rcx = t144;

    // 0x14247dab1: mov r12, rbx
    r12 = v5277;

    // 0x14247dab4: shr r12, 0x20
    r12 = t145;

    // 0x14247dab8: shr r12, cl
    r12 = t146;

    // 0x14247dac1: xor r12, rbx
    r12 = t147;

    // 0x14247dac4: imul r12, rax
    r12 = t148;

    // 0x14247dac8: xor r12, rsi
    r12 = t149;

    // 0x14247dacb: sub r12, r9
    r12 = t150;

    // 0x14247dace: sub r12, rdi
    r12 = t151;

    // 0x14247dad1: sub r12, r10
    r12 = v5341;

    // 0x14247dad4: sub r12, r8
    r12 = v5349;

    // 0x14247dae1: add rax, r12
    rax = t152;

    // 0x14247dae4: add r13, qword ptr [rbp - 8]
    r13 = t153;

    // 0x14247dae8: add r13, rdi
    r13 = t154;

    // 0x14247daeb: add r13, r10
    r13 = v5383;

    // 0x14247daee: add r13, r8
    r13 = v5391;

    // 0x14247dafb: add rcx, r13
    rcx = t155;

    // 0x14247db02: mov r15, r14
    r15 = v5308;

    // 0x14247db09: add rcx, rax
    rcx = v5409;

    // 0x14247db0c: mov r14, rcx
    r14 = v5434;

    // 0x14247db13: mov rbx, r11
    rbx = v4962;

    // 0x14247db16: mov eax, ebx
    rax = t156;

    // 0x14247db18: and eax, 0x84507b
    rax = t157;

    // 0x14247db1d: add eax, eax
    rax = t158;

    // 0x14247db24: lea r9d, [r11 + rcx]
    r9 = t159;

    // 0x14247db2d: and r9d, edx
    r9 = t160;

    // 0x14247db30: neg eax
    rax = t161;

    // 0x14247db32: add eax, r11d
    rax = t162;

    // 0x14247db35: add eax, 0x484507b
    rax = t163;

    // 0x14247db3a: and eax, edx
    rax = t164;

    // 0x14247db42: mov rdi, rbx
    rdi = v5455;

    // 0x14247db45: shr rdi, 0x1b
    rdi = t165;

    // 0x14247db49: mov rdx, rbx
    rdx = v5455;

    // 0x14247db4c: shr rdx, 0x1a
    rdx = t166;

    // 0x14247db50: and edx, 0x15120c1
    rdx = t167;

    // 0x14247db5c: setb r8b
    r8 = t168;

    // 0x14247db65: seta sil
    rsi = t169;

    // 0x14247db69: add edi, r8d
    rdi = t170;

    // 0x14247db71: lea r9d, [rdi + rcx]
    r9 = t171;

    // 0x14247db75: mov r12d, r9d
    r12 = t171;

    // 0x14247db78: and r12d, r11d
    r12 = t172;

    // 0x14247db7b: sub r9d, edx
    r9 = t173;

    // 0x14247db7e: sub r9d, esi
    r9 = t174;

    // 0x14247db81: and r11d, r9d
    r11 = t175;

    // 0x14247db84: shl r9, 0x1b
    r9 = t176;

    // 0x14247db88: or rax, r9
    rax = t177;

    // 0x14247db8b: mov r9, rbx
    r9 = v5455;

    // 0x14247db8e: shr r9, 0x36
    r9 = t178;

    // 0x14247db92: mov r13, rbx
    r13 = v5455;

    // 0x14247db95: shr r13, 0x35
    r13 = t179;

    // 0x14247db99: and r13d, 0x16c
    r13 = t180;

    // 0x14247dba9: sete r10b
    r10 = t181;

    // 0x14247dbad: and r10d, r8d
    r10 = t182;

    // 0x14247dbb5: setb dil
    rdi = t183;

    // 0x14247dbb9: or edi, r10d
    rdi = t184;

    // 0x14247dbc1: seta cl
    rcx = t185;

    // 0x14247dbcb: mov r10, qword ptr [rbp - 0x18]
    r10 = v3955;

    // 0x14247dbcf: mov r11, qword ptr [rbp - 0x70]
    r11 = v4227;

    // 0x14247dbda: add edx, esi
    rdx = t186;

    // 0x14247dbdc: sete r8b
    r8 = t187;

    // 0x14247dbe0: and r8d, esi
    r8 = t188;

    // 0x14247dbe3: or r8d, ecx
    r8 = t189;

    // 0x14247dbe6: or r8d, r13d
    r8 = t190;

    // 0x14247dbe9: add edi, r9d
    rdi = t191;

    // 0x14247dbec: sub edi, r8d
    rdi = t192;

    // 0x14247dbf9: and rax, rcx
    rax = t193;

    // 0x14247dbfc: add edi, 0x2b6
    rdi = t194;

    // 0x14247dc02: shl rdi, 0x36
    rdi = t195;

    // 0x14247dc06: or rax, rdi
    rax = t196;

    // 0x14247dc09: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3253;

    // 0x14247dc17: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2854;

    // 0x14247dc1b: or rcx, r15
    rcx = v5863;

    // 0x14247dc25: or rcx, rdx
    rcx = v5872;

    // 0x14247dc28: mov rdx, rcx
    rdx = v5879;

    // 0x14247dc2b: mov rcx, rbx
    rcx = v5455;

    // 0x14247dc2e: sub rcx, rax
    rcx = t197;

    // 0x14247dc31: imul rcx, rdx
    rcx = v5890;

    // 0x14247dc35: add rcx, rax
    rcx = t198;

    // 0x14247dc38: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x14247dc4d: mov r13, qword ptr [rbp - 0x30]
    r13 = v2835;

    // 0x14247dc58: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x14247dc6d: mov rax, qword ptr [rbp - 0x78]
    rax = v4562;

    // 0x14247dc71: imul rdx, rax
    rdx = v5968;

    // 0x14247dc85: add rdi, qword ptr [rbp - 0x68]
    rdi = t199;

    // 0x14247dc89: mov r14, qword ptr [rbp - 0x60]
    r14 = v4682;

    // 0x14247dc8d: imul rdi, r14
    rdi = t200;

    // 0x14247dc91: or r14, rax
    r14 = t201;

    // 0x14247dc94: mov r10, r14
    r10 = v6008;

    // 0x14247dc97: mov r12, qword ptr [rbp - 0x90]
    r12 = v2818;

    // 0x14247dc9e: imul r10, r12
    r10 = t202;

    // 0x14247dcac: imul r9, r10
    r9 = t203;

    // 0x14247dcba: imul r10, rcx
    r10 = t204;

    // 0x14247dccf: add r10, r12
    r10 = t205;

    // 0x14247dcd2: add r8, r9
    r8 = t206;

    // 0x14247dcd5: mov r15, qword ptr [rbp - 0x58]
    r15 = v4909;

    // 0x14247dcdd: add r10, r8
    r10 = v6049;

    // 0x14247dce0: sub r9, r8
    r9 = v6025;

    // 0x14247dce3: mov r11, r14
    r11 = v6008;

    // 0x14247dce6: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2961;

    // 0x14247dd2e: mov r13, rcx
    r13 = v6097;

    // 0x14247dd31: sub r13, rbx
    r13 = v6137;

    // 0x14247dd34: add r12, r13
    r12 = v6120;

    // 0x14247dd37: add r8, r13
    r8 = v6130;

    // 0x14247dd3e: sub r8, r12
    r8 = v6155;

    // 0x14247dd4e: mov r8, qword ptr [rbp - 0x28]
    r8 = v5149;

    // 0x14247dd56: mov rax, qword ptr [rbp - 0x50]
    rax = v5308;

    // 0x14247dd5a: or r8, rax
    r8 = v6191;

    // 0x14247dd61: add r9, r10
    r9 = v6071;

    // 0x14247dd64: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x14247dd6f: sub rcx, r12
    rcx = v6097;

    // 0x14247dd72: sub rcx, r13
    rcx = v6225;

    // 0x14247dd79: add r11, rbx
    r11 = v6089;

    // 0x14247dd7c: add r11, r12
    r11 = v6163;

    // 0x14247dd7f: add r11, r13
    r11 = v6187;

    // 0x14247dd82: add r11, rcx
    r11 = v6241;

    // 0x14247dd8c: mov r12, r10
    r12 = v6212;

    // 0x14247dd8f: sub rsi, rdi
    rsi = t207;

    // 0x14247dd9c: add rsi, rax
    rsi = t208;

    // 0x14247dda3: add rdx, rdi
    rdx = t209;

    // 0x14247ddb0: add rax, rdx
    rax = t210;

    // 0x14247ddb7: add rax, rsi
    rax = v6326;

    // 0x14247ddcb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2820;

    // 0x14247ddd2: add rax, qword ptr [rbp - 8]
    rax = t211;

    // 0x14247dddd: or r14, r15
    r14 = v6008;

    // 0x14247ddea: imul rax, r14
    rax = t212;

    // 0x14247ddff: imul rcx, r14
    rcx = t213;

    // 0x14247de03: mov rsi, rcx
    rsi = v6411;

    // 0x14247de10: add rcx, rsi
    rcx = t214;

    // 0x14247de17: add rax, rdx
    rax = t215;

    // 0x14247de1a: add rax, rcx
    rax = v6431;

    // 0x14247de27: add rcx, rax
    rcx = t216;

    // 0x14247de2a: add rcx, qword ptr [rbp - 0x10]
    rcx = t217;

    // 0x14247de35: pop rbp
    rbp = v2057;

    // 0x14003e6ab: mov rbp, rsp
    rbp = v6478;

    // 0x14003e6b2: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x14003e6b7: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v6204;

    // 0x14003e6bf: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6338;

    // 0x14003e6d1: imul rax, rdi
    rax = t218;

    // 0x14003e6d9: mov rsi, rax
    rsi = v6508;

    // 0x14003e6ea: xor r8, rdx
    r8 = t219;

    // 0x14003e6fd: seta r10b
    r10 = t220;

    // 0x14003e70b: mov rax, rdi
    rax = v6502;

    // 0x14003e70e: imul rax, rcx
    rax = t221;

    // 0x14003e712: add rax, rbp
    rax = t222;

    // 0x14003e715: add rax, -0x28
    rax = t223;

    // 0x14003e719: sub rax, r8
    rax = t224;

    // 0x14003e726: add rcx, rax
    rcx = t225;

    // 0x14003e729: imul rcx, r10
    rcx = t226;

    // 0x14003e72d: add r8, rsi
    r8 = t227;

    // 0x14003e730: add r8, rcx
    r8 = t228;

    // 0x14003e73d: xor rax, rdx
    rax = t229;

    // 0x14003e74e: mov r9, r11
    r9 = v6500;

    // 0x14003e751: xor r9, rsi
    r9 = t230;

    // 0x14003e754: imul r9, rsi
    r9 = t231;

    // 0x14003e758: mov rcx, r9
    rcx = v6657;

    // 0x14003e75b: shr rcx, 0x3c
    rcx = t232;

    // 0x14003e75f: mov rbx, r9
    rbx = v6657;

    // 0x14003e762: shr rbx, 0x20
    rbx = t233;

    // 0x14003e770: shr rbx, cl
    rbx = t234;

    // 0x14003e773: add rdi, rax
    rdi = t235;

    // 0x14003e77a: xor rbx, r9
    rbx = t236;

    // 0x14003e77d: imul rbx, rsi
    rbx = t237;

    // 0x14003e78b: mov rsi, r11
    rsi = v6500;

    // 0x14003e78e: xor rsi, rax
    rsi = t238;

    // 0x14003e791: imul rsi, rax
    rsi = t239;

    // 0x14003e795: mov rcx, rsi
    rcx = v6729;

    // 0x14003e798: shr rcx, 0x3c
    rcx = t240;

    // 0x14003e79c: mov r9, rsi
    r9 = v6729;

    // 0x14003e79f: shr r9, 0x20
    r9 = t241;

    // 0x14003e7a3: shr r9, cl
    r9 = t242;

    // 0x14003e7a6: xor r9, rsi
    r9 = t243;

    // 0x14003e7a9: imul r9, rax
    r9 = t244;

    // 0x14003e7ad: xor r9, rbx
    r9 = t245;

    // 0x14003e7ba: add r14, r9
    r14 = t246;

    // 0x14003e7c7: mov r9, r11
    r9 = v6500;

    // 0x14003e7ca: xor r9, rsi
    r9 = t247;

    // 0x14003e7cd: imul r9, rsi
    r9 = t248;

    // 0x14003e7d1: mov rcx, r9
    rcx = v6797;

    // 0x14003e7d4: shr rcx, 0x3c
    rcx = t249;

    // 0x14003e7d8: mov rax, r9
    rax = v6797;

    // 0x14003e7db: shr rax, 0x20
    rax = t250;

    // 0x14003e7df: shr rax, cl
    rax = t251;

    // 0x14003e7e2: xor rax, r9
    rax = t252;

    // 0x14003e7e5: imul rax, rsi
    rax = t253;

    // 0x14003e7e9: xor rax, rbx
    rax = t254;

    // 0x14003e7f6: mov r9, r11
    r9 = v6500;

    // 0x14003e7f9: xor r9, rsi
    r9 = t255;

    // 0x14003e7fc: imul r9, rsi
    r9 = t256;

    // 0x14003e800: mov rcx, r9
    rcx = v6855;

    // 0x14003e803: shr rcx, 0x3c
    rcx = t257;

    // 0x14003e807: mov r15, r9
    r15 = v6855;

    // 0x14003e80a: shr r15, 0x20
    r15 = t258;

    // 0x14003e80e: shr r15, cl
    r15 = t259;

    // 0x14003e81b: xor rcx, rax
    rcx = t260;

    // 0x14003e81e: xor r15, r9
    r15 = t261;

    // 0x14003e821: imul r15, rsi
    r15 = t262;

    // 0x14003e825: xor r15, rbx
    r15 = t263;

    // 0x14003e832: xor rsi, r15
    rsi = t264;

    // 0x14003e837: or rsi, rcx
    rsi = t265;

    // 0x14003e83a: sete al
    rax = t266;

    // 0x14003e847: xor r11, rsi
    r11 = t267;

    // 0x14003e84a: imul r11, rsi
    r11 = t268;

    // 0x14003e84e: mov rcx, r11
    rcx = v6945;

    // 0x14003e851: shr rcx, 0x3c
    rcx = t269;

    // 0x14003e855: mov r9, r11
    r9 = v6945;

    // 0x14003e858: shr r9, 0x20
    r9 = t270;

    // 0x14003e85c: shr r9, cl
    r9 = t271;

    // 0x14003e85f: xor r9, r11
    r9 = t272;

    // 0x14003e862: imul r9, rsi
    r9 = t273;

    // 0x14003e866: xor r9, rbx
    r9 = t274;

    // 0x14003e879: mov rdi, qword ptr [r12 + 8]
    rdi = v5902;

    // 0x14003e87e: sete r11b
    r11 = t275;

    // 0x14003e88c: mov r15, rdi
    r15 = v7009;

    // 0x14003e88f: xor r15, r9
    r15 = t276;

    // 0x14003e892: imul r15, r9
    r15 = t277;

    // 0x14003e896: mov rcx, r15
    rcx = v7024;

    // 0x14003e899: shr rcx, 0x3c
    rcx = t278;

    // 0x14003e89d: mov rsi, r15
    rsi = v7024;

    // 0x14003e8a0: shr rsi, 0x20
    rsi = t279;

    // 0x14003e8a4: shr rsi, cl
    rsi = t280;

    // 0x14003e8a7: and r11d, eax
    r11 = t281;

    // 0x14003e8aa: imul r11, r14
    r11 = t282;

    // 0x14003e8ae: xor rsi, r15
    rsi = t283;

    // 0x14003e8b1: imul rsi, r9
    rsi = t284;

    // 0x14003e8bf: mov r9, rdi
    r9 = v7009;

    // 0x14003e8c2: xor r9, rax
    r9 = t285;

    // 0x14003e8c5: imul r9, rax
    r9 = t286;

    // 0x14003e8c9: mov rcx, r9
    rcx = v7087;

    // 0x14003e8cc: shr rcx, 0x3c
    rcx = t287;

    // 0x14003e8d0: mov r15, r9
    r15 = v7087;

    // 0x14003e8d3: shr r15, 0x20
    r15 = t288;

    // 0x14003e8d7: shr r15, cl
    r15 = t289;

    // 0x14003e8da: xor r15, r9
    r15 = t290;

    // 0x14003e8dd: imul r15, rax
    r15 = t291;

    // 0x14003e8e1: xor rsi, r15
    rsi = t292;

    // 0x14003e8ee: mov r9, rdi
    r9 = v7009;

    // 0x14003e8f1: xor r9, rax
    r9 = t293;

    // 0x14003e8f4: imul r9, rax
    r9 = t294;

    // 0x14003e8f8: mov rcx, r9
    rcx = v7145;

    // 0x14003e8fb: shr rcx, 0x3c
    rcx = t295;

    // 0x14003e8ff: mov r14, r9
    r14 = v7145;

    // 0x14003e902: shr r14, 0x20
    r14 = t296;

    // 0x14003e906: shr r14, cl
    r14 = t297;

    // 0x14003e913: xor rcx, rsi
    rcx = t298;

    // 0x14003e916: xor r14, r9
    r14 = t299;

    // 0x14003e919: imul r14, rax
    r14 = t300;

    // 0x14003e91d: xor r14, r15
    r14 = t301;

    // 0x14003e92a: xor rax, r14
    rax = t302;

    // 0x14003e92d: mov r14, qword ptr [r12]
    r14 = v5442;

    // 0x14003e931: add r14, r11
    r14 = t303;

    // 0x14003e934: mov esi, edx
    rsi = t304;

    // 0x14003e936: and esi, r10d
    rsi = t305;

    // 0x14003e939: or rax, rcx
    rax = t306;

    // 0x14003e93c: sete al
    rax = t307;

    // 0x14003e949: mov rbx, rdi
    rbx = v7009;

    // 0x14003e94c: xor rbx, r9
    rbx = t308;

    // 0x14003e94f: imul rbx, r9
    rbx = t309;

    // 0x14003e953: mov rcx, rbx
    rcx = v7251;

    // 0x14003e956: shr rcx, 0x3c
    rcx = t310;

    // 0x14003e95a: mov r13, rbx
    r13 = v7251;

    // 0x14003e95d: shr r13, 0x20
    r13 = t311;

    // 0x14003e961: shr r13, cl
    r13 = t312;

    // 0x14003e964: xor r13, rbx
    r13 = t313;

    // 0x14003e967: imul r13, r9
    r13 = t314;

    // 0x14003e96b: and r10b, al
    r10 = t315;

    // 0x14003e96e: xor r13, r15
    r13 = t316;

    // 0x14003e981: sete r9b
    r9 = t317;

    // 0x14003e985: movzx eax, r10b
    rax = t318;

    // 0x14003e989: and r9d, eax
    r9 = t319;

    // 0x14003e98c: mov rbx, r9
    rbx = v7329;

    // 0x14003e98f: or rbx, rsi
    rbx = t320;

    // 0x14003e99c: imul rcx, rbx
    rcx = t321;

    // 0x14003e9aa: add rax, rcx
    rax = t322;

    // 0x14003e9b6: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14003e9c8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6688;

    // 0x14003e9da: sub r8, r11
    r8 = t323;

    // 0x14003e9e7: xor rdi, r10
    rdi = t324;

    // 0x14003e9ea: imul rdi, r10
    rdi = t325;

    // 0x14003e9ee: mov rcx, rdi
    rcx = v7401;

    // 0x14003e9f1: shr rcx, 0x3c
    rcx = t326;

    // 0x14003e9f5: mov rdx, rdi
    rdx = v7401;

    // 0x14003e9f8: shr rdx, 0x20
    rdx = t327;

    // 0x14003e9fc: shr rdx, cl
    rdx = t328;

    // 0x14003e9ff: imul r8, rsi
    r8 = t329;

    // 0x14003ea03: xor rdx, rdi
    rdx = t330;

    // 0x14003ea06: imul rdx, r10
    rdx = t331;

    // 0x14003ea0a: xor rdx, r15
    rdx = t332;

    // 0x14003ea0d: sub rdx, r11
    rdx = t333;

    // 0x14003ea10: sub rdx, r8
    rdx = t334;

    // 0x14003ea1d: add rsi, rdx
    rsi = t335;

    // 0x14003ea20: imul rsi, r9
    rsi = t336;

    // 0x14003ea24: add r8, r14
    r8 = t337;

    // 0x14003ea31: add rcx, r8
    rcx = t338;

    // 0x14003ea34: add rcx, rsi
    rcx = t339;

    // 0x14003ea44: imul rdx, qword ptr [rbp - 0x20]
    rdx = t340;

    // 0x14003ea49: imul rdx, rbx
    rdx = t341;

    // 0x14003ea4d: add rdx, qword ptr [rbp - 0x18]
    rdx = t342;

    // 0x14003ea6f: xor rax, qword ptr [rbp - 8]
    rax = t343;

    // 0x14003ea7d: add rdx, rax
    rdx = t344;

    // 0x14003ea95: add rax, r14
    rax = t345;

    // 0x14003eaaa: imul rax, rbx
    rax = t346;

    // 0x14003eaae: add rax, r13
    rax = t347;

    // 0x14003eabb: add rdx, rax
    rdx = t348;

    // 0x14003eabe: add rdx, rcx
    rdx = t349;

    // 0x14003eac5: pop rbp
    rbp = v6473;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v7577;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v7606;

    // 0x14038d534: mov rsp, r12
    rsp = v6288;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t350;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t351;
    zmm0 = t352;
    zmm0 = t353;
    zmm0 = t354;
    zmm0 = t355;
    zmm0 = t356;
    zmm0 = t357;
    zmm0 = t358;
    zmm0 = t359;
    zmm0 = t360;
    zmm0 = t361;
    zmm0 = t362;

    // 0x14038d54f: add rsp, rax
    rsp = t363;

    // 0x14038d56b: mov r12, rsp
    r12 = v8479;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t364;

    // 0x14038d572: sub rsp, 8
    rsp = t365;

    // 0x141d3dde7: mov rax, qword ptr [r12]
    rax = v7500;

    // 0x141d3ddf5: add rcx, rax
    rcx = t366;

    // 0x141d3de06: add rdx, rax
    rdx = t367;

    // 0x141d3de11: add rcx, qword ptr [r12 + 0xc0]
    rcx = t368;

    // 0x141d3de23: add rax, rcx
    rax = t369;

    // 0x14003e6aa: push rbp
    rsp = t370;

    // 0x14003e6ab: mov rbp, rsp
    rbp = v8571;

    // 0x14003e6ae: sub rsp, 0x28
    rsp = t371;

    // 0x14003e6b2: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x14003e6b7: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v7525;

    // 0x14003e6bf: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8532;

    // 0x14003e6d1: imul rax, rdi
    rax = t372;

    // 0x14003e6d9: mov rsi, rax
    rsi = v8601;

    // 0x14003e6ea: xor r8, rdx
    r8 = t373;

    // 0x14003e6fd: seta r10b
    r10 = t374;

    // 0x14003e70b: mov rax, rdi
    rax = v8595;

    // 0x14003e70e: imul rax, rcx
    rax = t375;

    // 0x14003e712: add rax, rbp
    rax = t376;

    // 0x14003e715: add rax, -0x28
    rax = t377;

    // 0x14003e719: sub rax, r8
    rax = t378;

    // 0x14003e726: add rcx, rax
    rcx = t379;

    // 0x14003e729: imul rcx, r10
    rcx = t380;

    // 0x14003e72d: add r8, rsi
    r8 = t381;

    // 0x14003e730: add r8, rcx
    r8 = t382;

    // 0x14003e73d: xor rax, rdx
    rax = t383;

    // 0x14003e74e: mov r9, r11
    r9 = v8593;

    // 0x14003e751: xor r9, rsi
    r9 = t384;

    // 0x14003e754: imul r9, rsi
    r9 = t385;

    // 0x14003e758: mov rcx, r9
    rcx = v8750;

    // 0x14003e75b: shr rcx, 0x3c
    rcx = t386;

    // 0x14003e75f: mov rbx, r9
    rbx = v8750;

    // 0x14003e762: shr rbx, 0x20
    rbx = t387;

    // 0x14003e770: shr rbx, cl
    rbx = t388;

    // 0x14003e773: add rdi, rax
    rdi = t389;

    // 0x14003e77a: xor rbx, r9
    rbx = t390;

    // 0x14003e77d: imul rbx, rsi
    rbx = t391;

    // 0x14003e78b: mov rsi, r11
    rsi = v8593;

    // 0x14003e78e: xor rsi, rax
    rsi = t392;

    // 0x14003e791: imul rsi, rax
    rsi = t393;

    // 0x14003e795: mov rcx, rsi
    rcx = v8822;

    // 0x14003e798: shr rcx, 0x3c
    rcx = t394;

    // 0x14003e79c: mov r9, rsi
    r9 = v8822;

    // 0x14003e79f: shr r9, 0x20
    r9 = t395;

    // 0x14003e7a3: shr r9, cl
    r9 = t396;

    // 0x14003e7a6: xor r9, rsi
    r9 = t397;

    // 0x14003e7a9: imul r9, rax
    r9 = t398;

    // 0x14003e7ad: xor r9, rbx
    r9 = t399;

    // 0x14003e7ba: add r14, r9
    r14 = t400;

    // 0x14003e7c7: mov r9, r11
    r9 = v8593;

    // 0x14003e7ca: xor r9, rsi
    r9 = t401;

    // 0x14003e7cd: imul r9, rsi
    r9 = t402;

    // 0x14003e7d1: mov rcx, r9
    rcx = v8890;

    // 0x14003e7d4: shr rcx, 0x3c
    rcx = t403;

    // 0x14003e7d8: mov rax, r9
    rax = v8890;

    // 0x14003e7db: shr rax, 0x20
    rax = t404;

    // 0x14003e7df: shr rax, cl
    rax = t405;

    // 0x14003e7e2: xor rax, r9
    rax = t406;

    // 0x14003e7e5: imul rax, rsi
    rax = t407;

    // 0x14003e7e9: xor rax, rbx
    rax = t408;

    // 0x14003e7f6: mov r9, r11
    r9 = v8593;

    // 0x14003e7f9: xor r9, rsi
    r9 = t409;

    // 0x14003e7fc: imul r9, rsi
    r9 = t410;

    // 0x14003e800: mov rcx, r9
    rcx = v8948;

    // 0x14003e803: shr rcx, 0x3c
    rcx = t411;

    // 0x14003e807: mov r15, r9
    r15 = v8948;

    // 0x14003e80a: shr r15, 0x20
    r15 = t412;

    // 0x14003e80e: shr r15, cl
    r15 = t413;

    // 0x14003e81b: xor rcx, rax
    rcx = t414;

    // 0x14003e81e: xor r15, r9
    r15 = t415;

    // 0x14003e821: imul r15, rsi
    r15 = t416;

    // 0x14003e825: xor r15, rbx
    r15 = t417;

    // 0x14003e832: xor rsi, r15
    rsi = t418;

    // 0x14003e837: or rsi, rcx
    rsi = t419;

    // 0x14003e83a: sete al
    rax = t420;

    // 0x14003e847: xor r11, rsi
    r11 = t421;

    // 0x14003e84a: imul r11, rsi
    r11 = t422;

    // 0x14003e84e: mov rcx, r11
    rcx = v9038;

    // 0x14003e851: shr rcx, 0x3c
    rcx = t423;

    // 0x14003e855: mov r9, r11
    r9 = v9038;

    // 0x14003e858: shr r9, 0x20
    r9 = t424;

    // 0x14003e85c: shr r9, cl
    r9 = t425;

    // 0x14003e85f: xor r9, r11
    r9 = t426;

    // 0x14003e862: imul r9, rsi
    r9 = t427;

    // 0x14003e866: xor r9, rbx
    r9 = t428;

    // 0x14003e879: mov rdi, qword ptr [r12 + 8]
    rdi = v5902;

    // 0x14003e87e: sete r11b
    r11 = t429;

    // 0x14003e88c: mov r15, rdi
    r15 = v9102;

    // 0x14003e88f: xor r15, r9
    r15 = t430;

    // 0x14003e892: imul r15, r9
    r15 = t431;

    // 0x14003e896: mov rcx, r15
    rcx = v9117;

    // 0x14003e899: shr rcx, 0x3c
    rcx = t432;

    // 0x14003e89d: mov rsi, r15
    rsi = v9117;

    // 0x14003e8a0: shr rsi, 0x20
    rsi = t433;

    // 0x14003e8a4: shr rsi, cl
    rsi = t434;

    // 0x14003e8a7: and r11d, eax
    r11 = t435;

    // 0x14003e8aa: imul r11, r14
    r11 = t436;

    // 0x14003e8ae: xor rsi, r15
    rsi = t437;

    // 0x14003e8b1: imul rsi, r9
    rsi = t438;

    // 0x14003e8bf: mov r9, rdi
    r9 = v9102;

    // 0x14003e8c2: xor r9, rax
    r9 = t439;

    // 0x14003e8c5: imul r9, rax
    r9 = t440;

    // 0x14003e8c9: mov rcx, r9
    rcx = v9180;

    // 0x14003e8cc: shr rcx, 0x3c
    rcx = t441;

    // 0x14003e8d0: mov r15, r9
    r15 = v9180;

    // 0x14003e8d3: shr r15, 0x20
    r15 = t442;

    // 0x14003e8d7: shr r15, cl
    r15 = t443;

    // 0x14003e8da: xor r15, r9
    r15 = t444;

    // 0x14003e8dd: imul r15, rax
    r15 = t445;

    // 0x14003e8e1: xor rsi, r15
    rsi = t446;

    // 0x14003e8ee: mov r9, rdi
    r9 = v9102;

    // 0x14003e8f1: xor r9, rax
    r9 = t447;

    // 0x14003e8f4: imul r9, rax
    r9 = t448;

    // 0x14003e8f8: mov rcx, r9
    rcx = v9238;

    // 0x14003e8fb: shr rcx, 0x3c
    rcx = t449;

    // 0x14003e8ff: mov r14, r9
    r14 = v9238;

    // 0x14003e902: shr r14, 0x20
    r14 = t450;

    // 0x14003e906: shr r14, cl
    r14 = t451;

    // 0x14003e913: xor rcx, rsi
    rcx = t452;

    // 0x14003e916: xor r14, r9
    r14 = t453;

    // 0x14003e919: imul r14, rax
    r14 = t454;

    // 0x14003e91d: xor r14, r15
    r14 = t455;

    // 0x14003e92a: xor rax, r14
    rax = t456;

    // 0x14003e92d: mov r14, qword ptr [r12]
    r14 = v8511;

    // 0x14003e931: add r14, r11
    r14 = t457;

    // 0x14003e934: mov esi, edx
    rsi = t458;

    // 0x14003e936: and esi, r10d
    rsi = t459;

    // 0x14003e939: or rax, rcx
    rax = t460;

    // 0x14003e93c: sete al
    rax = t461;

    // 0x14003e949: mov rbx, rdi
    rbx = v9102;

    // 0x14003e94c: xor rbx, r9
    rbx = t462;

    // 0x14003e94f: imul rbx, r9
    rbx = t463;

    // 0x14003e953: mov rcx, rbx
    rcx = v9344;

    // 0x14003e956: shr rcx, 0x3c
    rcx = t464;

    // 0x14003e95a: mov r13, rbx
    r13 = v9344;

    // 0x14003e95d: shr r13, 0x20
    r13 = t465;

    // 0x14003e961: shr r13, cl
    r13 = t466;

    // 0x14003e964: xor r13, rbx
    r13 = t467;

    // 0x14003e967: imul r13, r9
    r13 = t468;

    // 0x14003e96b: and r10b, al
    r10 = t469;

    // 0x14003e96e: xor r13, r15
    r13 = t470;

    // 0x14003e981: sete r9b
    r9 = t471;

    // 0x14003e985: movzx eax, r10b
    rax = t472;

    // 0x14003e989: and r9d, eax
    r9 = t473;

    // 0x14003e98c: mov rbx, r9
    rbx = v9422;

    // 0x14003e98f: or rbx, rsi
    rbx = t474;

    // 0x14003e99c: imul rcx, rbx
    rcx = t475;

    // 0x14003e9aa: add rax, rcx
    rax = t476;

    // 0x14003e9c8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8781;

    // 0x14003e9da: sub r8, r11
    r8 = t477;

    // 0x14003e9e7: xor rdi, r10
    rdi = t478;

    // 0x14003e9ea: imul rdi, r10
    rdi = t479;

    // 0x14003e9ee: mov rcx, rdi
    rcx = v9494;

    // 0x14003e9f1: shr rcx, 0x3c
    rcx = t480;

    // 0x14003e9f5: mov rdx, rdi
    rdx = v9494;

    // 0x14003e9f8: shr rdx, 0x20
    rdx = t481;

    // 0x14003e9fc: shr rdx, cl
    rdx = t482;

    // 0x14003e9ff: imul r8, rsi
    r8 = t483;

    // 0x14003ea03: xor rdx, rdi
    rdx = t484;

    // 0x14003ea06: imul rdx, r10
    rdx = t485;

    // 0x14003ea0a: xor rdx, r15
    rdx = t486;

    // 0x14003ea0d: sub rdx, r11
    rdx = t487;

    // 0x14003ea10: sub rdx, r8
    rdx = t488;

    // 0x14003ea1d: add rsi, rdx
    rsi = t489;

    // 0x14003ea20: imul rsi, r9
    rsi = t490;

    // 0x14003ea24: add r8, r14
    r8 = t491;

    // 0x14003ea31: add rcx, r8
    rcx = t492;

    // 0x14003ea34: add rcx, rsi
    rcx = t493;

    // 0x14003ea44: imul rdx, qword ptr [rbp - 0x20]
    rdx = t494;

    // 0x14003ea49: imul rdx, rbx
    rdx = t495;

    // 0x14003ea4d: add rdx, qword ptr [rbp - 0x18]
    rdx = t496;

    // 0x14003ea6f: xor rax, qword ptr [rbp - 8]
    rax = t497;

    // 0x14003ea7d: add rdx, rax
    rdx = t498;

    // 0x14003ea95: add rax, r14
    rax = t499;

    // 0x14003eaaa: imul rax, rbx
    rax = t500;

    // 0x14003eaae: add rax, r13
    rax = t501;

    // 0x14003eabb: add rdx, rax
    rdx = t502;

    // 0x14003eabe: add rdx, rcx
    rdx = t503;

    // 0x14003eac1: add rsp, 0x28
    rsp = t504;

    // 0x14003eac5: pop rbp
    rbp = v7665;
    rsp = t505;

    // 0x1403e40a2: mov rsp, r12
    rsp = v8488;

    // 0x1403e40a5: call 0x14038d18e
    rsp = t506;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5902;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v2058;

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
    rax = v9454;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t507;

    // 0x1403e40aa: lea rsp, [rsp + 0x1c0]
    rsp = t508;

    // 0x1403e40b2: ret
    rsp = t509;

    // 0x1403b4057: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1403b405c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t524;
    *(uint8_t*)0x7fff001fee96 = t525;
    *(uint8_t*)0x7fff001fee95 = t526;
    *(uint8_t*)0x7fff001fee94 = t527;
    *(uint8_t*)0x7fff001fee93 = t528;
    *(uint8_t*)0x7fff001fee92 = t529;
    *(uint8_t*)0x7fff001fee91 = t530;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t531;
    *(uint8_t*)0x7fff001feece = t532;
    *(uint8_t*)0x7fff001feecd = t533;
    *(uint8_t*)0x7fff001feecc = t534;
    *(uint8_t*)0x7fff001feecb = t535;
    *(uint8_t*)0x7fff001feeca = t536;
    *(uint8_t*)0x7fff001feec9 = t537;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t545;
    *(uint8_t*)0x7fff001fef2e = t546;
    *(uint8_t*)0x7fff001fef2d = t547;
    *(uint8_t*)0x7fff001fef2c = t548;
    *(uint8_t*)0x7fff001fef2b = t549;
    *(uint8_t*)0x7fff001fef2a = t550;
    *(uint8_t*)0x7fff001fef29 = t551;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t552;
    *(uint8_t*)0x7fff001fef3e = t553;
    *(uint8_t*)0x7fff001fef3d = t554;
    *(uint8_t*)0x7fff001fef3c = t555;
    *(uint8_t*)0x7fff001fef3b = t556;
    *(uint8_t*)0x7fff001fef3a = t557;
    *(uint8_t*)0x7fff001fef39 = t558;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t559;
    *(uint8_t*)0x7fff001fef46 = t560;
    *(uint8_t*)0x7fff001fef45 = t561;
    *(uint8_t*)0x7fff001fef44 = t562;
    *(uint8_t*)0x7fff001fef43 = t563;
    *(uint8_t*)0x7fff001fef42 = t564;
    *(uint8_t*)0x7fff001fef41 = t565;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t566;
    *(uint8_t*)0x7fff001fef66 = t567;
    *(uint8_t*)0x7fff001fef65 = t568;
    *(uint8_t*)0x7fff001fef64 = t569;
    *(uint8_t*)0x7fff001fef63 = t570;
    *(uint8_t*)0x7fff001fef62 = t571;
    *(uint8_t*)0x7fff001fef61 = t572;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t573;
    *(uint8_t*)0x7fff001fef96 = t574;
    *(uint8_t*)0x7fff001fef95 = t575;
    *(uint8_t*)0x7fff001fef94 = t576;
    *(uint8_t*)0x7fff001fef93 = t577;
    *(uint8_t*)0x7fff001fef92 = t578;
    *(uint8_t*)0x7fff001fef91 = t579;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t580;
    *(uint8_t*)0x7fff001fef9e = t581;
    *(uint8_t*)0x7fff001fef9d = t582;
    *(uint8_t*)0x7fff001fef9c = t583;
    *(uint8_t*)0x7fff001fef9b = t584;
    *(uint8_t*)0x7fff001fef9a = t585;
    *(uint8_t*)0x7fff001fef99 = t586;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t587;
    *(uint8_t*)0x7fff001fefb6 = t588;
    *(uint8_t*)0x7fff001fefb5 = t589;
    *(uint8_t*)0x7fff001fefb4 = t590;
    *(uint8_t*)0x7fff001fefb3 = t591;
    *(uint8_t*)0x7fff001fefb2 = t592;
    *(uint8_t*)0x7fff001fefb1 = t593;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403b4066: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429fdb4c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429fdb5d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14247d29d: push rbp
    *(uint8_t*)0x7fff001fee37 = t566;
    *(uint8_t*)0x7fff001fee36 = t567;
    *(uint8_t*)0x7fff001fee35 = t568;
    *(uint8_t*)0x7fff001fee34 = t569;
    *(uint8_t*)0x7fff001fee33 = t570;
    *(uint8_t*)0x7fff001fee32 = t571;
    *(uint8_t*)0x7fff001fee31 = t572;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14247d2ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x6f;
    *(uint8_t*)0x7fff001fedee = 0x2a;
    *(uint8_t*)0x7fff001feded = 0xce;
    *(uint8_t*)0x7fff001fedec = 0x2e;
    *(uint8_t*)0x7fff001fedeb = 0x94;
    *(uint8_t*)0x7fff001fedea = 0xd4;
    *(uint8_t*)0x7fff001fede9 = 0x3e;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14247d2b5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t594;
    *(uint8_t*)0x7fff001fedb6 = t595;
    *(uint8_t*)0x7fff001fedb5 = t596;
    *(uint8_t*)0x7fff001fedb4 = t597;
    *(uint8_t*)0x7fff001fedb3 = t598;
    *(uint8_t*)0x7fff001fedb2 = t599;
    *(uint8_t*)0x7fff001fedb1 = t600;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x14247d2c9: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x14247d2e9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcf6bcf9efbbefc4f;

    // 0x14247d2ef: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x14247d2ff: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcf6bcf9efbbefc50;

    // 0x14247d315: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x72;
    *(uint8_t*)0x7fff001fee06 = 0xdb;
    *(uint8_t*)0x7fff001fee05 = 0x9d;
    *(uint8_t*)0x7fff001fee04 = 0xce;
    *(uint8_t*)0x7fff001fee03 = 0xc5;
    *(uint8_t*)0x7fff001fee02 = 0x6b;
    *(uint8_t*)0x7fff001fee01 = 0xd5;
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x14247d35c: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2961;

    // 0x14247d36b: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t601;
    *(uint8_t*)0x7fff001fee2e = t602;
    *(uint8_t*)0x7fff001fee2d = t603;
    *(uint8_t*)0x7fff001fee2c = t604;
    *(uint8_t*)0x7fff001fee2b = t605;
    *(uint8_t*)0x7fff001fee2a = t606;
    *(uint8_t*)0x7fff001fee29 = t607;
    *(uint64_t*)0x7fff001fee28 = v2974;

    // 0x14247d36f: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed78 = v2939;

    // 0x14247d396: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2886;

    // 0x14247d39e: mov qword ptr [rsi + r10], rax
    *(uint64_t*)0x7fff001fed78 = v2918;

    // 0x14247d40b: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x14247d431: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3211;

    // 0x14247d44a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3253;

    // 0x14247d492: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3340;

    // 0x14247d4df: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe836415a42e56944;

    // 0x14247d4e5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3451;

    // 0x14247d518: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3506;

    // 0x14247d591: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x14247d5b1: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xf902ba53;

    // 0x14247d5c4: cmp edi, 8
    *(bytes<0>*)<sym> = 0x71d35ad;

    // 0x14247d5e7: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffe284be;

    // 0x14247d5ef: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1d7b42;

    // 0x14247d603: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x2d7b22;

    // 0x14247d660: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3955;

    // 0x14247d749: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4227;

    // 0x14247d78e: cmp r11, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x14247d795: and r9d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x14247d7ac: cmp r10, rax
    *(bytes<0>*)<sym> = 0x95c94e45b62d440;

    // 0x14247d864: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4562;

    // 0x14247d8bb: cmp rbx, rax
    *(bytes<0>*)<sym> = t610;

    // 0x14247d8c6: movzx eax, r8b
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x14247d8ca: and ecx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x14247d8cf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t614;
    *(uint8_t*)0x7fff001fedd6 = t615;
    *(uint8_t*)0x7fff001fedd5 = t616;
    *(uint8_t*)0x7fff001fedd4 = t617;
    *(uint8_t*)0x7fff001fedd3 = t618;
    *(uint8_t*)0x7fff001fedd2 = t619;
    *(uint8_t*)0x7fff001fedd1 = t620;
    *(uint64_t*)0x7fff001fedd0 = v4682;

    // 0x14247d902: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t621;
    *(uint8_t*)0x7fff001fedce = t622;
    *(uint8_t*)0x7fff001fedcd = t623;
    *(uint8_t*)0x7fff001fedcc = t624;
    *(uint8_t*)0x7fff001fedcb = t625;
    *(uint8_t*)0x7fff001fedca = t626;
    *(uint8_t*)0x7fff001fedc9 = t627;
    *(uint64_t*)0x7fff001fedc8 = v4753;

    // 0x14247d90d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t628;
    *(uint8_t*)0x7fff001fee2e = t629;
    *(uint8_t*)0x7fff001fee2d = t630;
    *(uint8_t*)0x7fff001fee2c = t631;
    *(uint8_t*)0x7fff001fee2b = t632;
    *(uint8_t*)0x7fff001fee2a = t633;
    *(uint8_t*)0x7fff001fee29 = t634;
    *(uint64_t*)0x7fff001fee28 = v4773;

    // 0x14247d974: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4909;

    // 0x14247da41: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5149;

    // 0x14247da8d: cmp r12, rax
    *(bytes<0>*)<sym> = t635;

    // 0x14247db05: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5308;

    // 0x14247db0f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t636;
    *(uint8_t*)0x7fff001fee26 = t637;
    *(uint8_t*)0x7fff001fee25 = t638;
    *(uint8_t*)0x7fff001fee24 = t639;
    *(uint8_t*)0x7fff001fee23 = t640;
    *(uint8_t*)0x7fff001fee22 = t641;
    *(uint8_t*)0x7fff001fee21 = t642;
    *(uint64_t*)0x7fff001fee20 = v5434;

    // 0x14247db16: mov eax, ebx
    *(bytes<0>*)<sym> = t643;

    // 0x14247db18: and eax, 0x84507b
    *(bytes<0>*)<sym> = t644;

    // 0x14247db1d: add eax, eax
    *(bytes<0>*)<sym> = t645;

    // 0x14247db24: lea r9d, [r11 + rcx]
    *(bytes<0>*)<sym> = t646;

    // 0x14247db2d: and r9d, edx
    *(bytes<0>*)<sym> = t647;

    // 0x14247db30: neg eax
    *(bytes<0>*)<sym> = t648;

    // 0x14247db32: add eax, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x14247db35: add eax, 0x484507b
    *(bytes<0>*)<sym> = t650;

    // 0x14247db3a: and eax, edx
    *(bytes<0>*)<sym> = t651;

    // 0x14247db50: and edx, 0x15120c1
    *(bytes<0>*)<sym> = t652;

    // 0x14247db59: cmp r9d, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x14247db62: cmp eax, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x14247db69: add edi, r8d
    *(bytes<0>*)<sym> = t655;

    // 0x14247db71: lea r9d, [rdi + rcx]
    *(bytes<0>*)<sym> = t656;

    // 0x14247db78: and r12d, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x14247db7b: sub r9d, edx
    *(bytes<0>*)<sym> = t658;

    // 0x14247db7e: sub r9d, esi
    *(bytes<0>*)<sym> = t659;

    // 0x14247db81: and r11d, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x14247db99: and r13d, 0x16c
    *(bytes<0>*)<sym> = t661;

    // 0x14247dba3: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t662;

    // 0x14247dbad: and r10d, r8d
    *(bytes<0>*)<sym> = t663;

    // 0x14247dbb2: cmp r12d, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x14247dbb9: or edi, r10d
    *(bytes<0>*)<sym> = t665;

    // 0x14247dbbe: cmp r11d, r12d
    *(bytes<0>*)<sym> = t666;

    // 0x14247dbd3: mov qword ptr [r11 + r8], r10
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0xef;
    *(uint8_t*)0x7fff001fed7d = 0x80;
    *(uint8_t*)0x7fff001fed7c = 0x61;
    *(uint8_t*)0x7fff001fed7b = 0xf0;
    *(uint8_t*)0x7fff001fed7a = 0x64;
    *(uint8_t*)0x7fff001fed79 = 0xb4;
    *(uint64_t*)0x7fff001fed78 = v5747;

    // 0x14247dbda: add edx, esi
    *(bytes<0>*)<sym> = t667;

    // 0x14247dbe0: and r8d, esi
    *(bytes<0>*)<sym> = t668;

    // 0x14247dbe3: or r8d, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x14247dbe6: or r8d, r13d
    *(bytes<0>*)<sym> = t670;

    // 0x14247dbe9: add edi, r9d
    *(bytes<0>*)<sym> = t671;

    // 0x14247dbec: sub edi, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x14247dbfc: add edi, 0x2b6
    *(bytes<0>*)<sym> = t673;

    // 0x14247dc3c: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v5442;

    // 0x14247dc3f: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v5902;

    // 0x14247dc54: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5938;

    // 0x14247dd68: mov qword ptr [r10 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t688;
    *(uint8_t*)0x7fff001feeee = t689;
    *(uint8_t*)0x7fff001feeed = t690;
    *(uint8_t*)0x7fff001feeec = t691;
    *(uint8_t*)0x7fff001feeeb = t692;
    *(uint8_t*)0x7fff001feeea = t693;
    *(uint8_t*)0x7fff001feee9 = t694;
    *(uint64_t*)0x7fff001feee8 = v6204;

    // 0x14247dd85: mov qword ptr [r10 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v6269;

    // 0x14247ddba: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t695;
    *(uint8_t*)0x7fff001fefde = t696;
    *(uint8_t*)0x7fff001fefdd = t697;
    *(uint8_t*)0x7fff001fefdc = t698;
    *(uint8_t*)0x7fff001fefdb = t699;
    *(uint8_t*)0x7fff001fefda = t700;
    *(uint8_t*)0x7fff001fefd9 = t701;
    *(uint64_t*)0x7fff001fefd8 = v6338;

    // 0x14247ddd6: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t702;
    *(uint8_t*)0x7fff001fefe6 = t703;
    *(uint8_t*)0x7fff001fefe5 = t704;
    *(uint8_t*)0x7fff001fefe4 = t705;
    *(uint8_t*)0x7fff001fefe3 = t706;
    *(uint8_t*)0x7fff001fefe2 = t707;
    *(uint8_t*)0x7fff001fefe1 = t708;
    *(uint64_t*)0x7fff001fefe0 = v6369;

    // 0x14003e6aa: push rbp
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
    *(uint64_t*)0x7fff001fee30 = v6473;

    // 0x14003e6d5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t716;
    *(uint8_t*)0x7fff001fee16 = t717;
    *(uint8_t*)0x7fff001fee15 = t718;
    *(uint8_t*)0x7fff001fee14 = t719;
    *(uint8_t*)0x7fff001fee13 = t720;
    *(uint8_t*)0x7fff001fee12 = t721;
    *(uint8_t*)0x7fff001fee11 = t722;
    *(uint64_t*)0x7fff001fee10 = v6502;

    // 0x14003e6dc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t723;
    *(uint8_t*)0x7fff001fee1e = t724;
    *(uint8_t*)0x7fff001fee1d = t725;
    *(uint8_t*)0x7fff001fee1c = t726;
    *(uint8_t*)0x7fff001fee1b = t727;
    *(uint8_t*)0x7fff001fee1a = t728;
    *(uint8_t*)0x7fff001fee19 = t729;
    *(uint64_t*)0x7fff001fee18 = v6508;

    // 0x14003e6fa: cmp rdx, rax
    *(bytes<0>*)<sym> = t730;

    // 0x14003e740: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t731;
    *(uint8_t*)0x7fff001fee2e = t732;
    *(uint8_t*)0x7fff001fee2d = t733;
    *(uint8_t*)0x7fff001fee2c = t734;
    *(uint8_t*)0x7fff001fee2b = t735;
    *(uint8_t*)0x7fff001fee2a = t736;
    *(uint8_t*)0x7fff001fee29 = t737;
    *(uint64_t*)0x7fff001fee28 = v6504;

    // 0x14003e776: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t738;
    *(uint8_t*)0x7fff001fee26 = t739;
    *(uint8_t*)0x7fff001fee25 = t740;
    *(uint8_t*)0x7fff001fee24 = t741;
    *(uint8_t*)0x7fff001fee23 = t742;
    *(uint8_t*)0x7fff001fee22 = t743;
    *(uint8_t*)0x7fff001fee21 = t744;
    *(uint64_t*)0x7fff001fee20 = v6688;

    // 0x14003e876: cmp r9, rcx
    *(bytes<0>*)<sym> = t745;

    // 0x14003e8a7: and r11d, eax
    *(bytes<0>*)<sym> = t746;

    // 0x14003e934: mov esi, edx
    *(bytes<0>*)<sym> = t747;

    // 0x14003e936: and esi, r10d
    *(bytes<0>*)<sym> = t748;

    // 0x14003e97e: cmp r13, rax
    *(bytes<0>*)<sym> = t749;

    // 0x14003e985: movzx eax, r10b
    *(bytes<0>*)<sym> = t750;
    *(bytes<0>*)<sym> = t751;

    // 0x14003e989: and r9d, eax
    *(bytes<0>*)<sym> = t752;

    // 0x14003e9cc: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff047 = t753;
    *(uint8_t*)0x7fff001ff046 = t754;
    *(uint8_t*)0x7fff001ff045 = t755;
    *(uint8_t*)0x7fff001ff044 = t756;
    *(uint8_t*)0x7fff001ff043 = t757;
    *(uint8_t*)0x7fff001ff042 = t758;
    *(uint8_t*)0x7fff001ff041 = t759;
    *(uint64_t*)0x7fff001ff040 = v7369;

    // 0x14003ea51: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t760;
    *(uint8_t*)0x7fff001fee46 = t761;
    *(uint8_t*)0x7fff001fee45 = t762;
    *(uint8_t*)0x7fff001fee44 = t763;
    *(uint8_t*)0x7fff001fee43 = t764;
    *(uint8_t*)0x7fff001fee42 = t765;
    *(uint8_t*)0x7fff001fee41 = t766;
    *(uint64_t*)0x7fff001fee40 = v7500;

    // 0x14003ea55: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t767;
    *(uint8_t*)0x7fff001feeee = t768;
    *(uint8_t*)0x7fff001feeed = t769;
    *(uint8_t*)0x7fff001feeec = t770;
    *(uint8_t*)0x7fff001feeeb = t771;
    *(uint8_t*)0x7fff001feeea = t772;
    *(uint8_t*)0x7fff001feee9 = t773;
    *(uint64_t*)0x7fff001feee8 = v7525;

    // 0x14003ea5d: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7361;

    // 0x14003ea80: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t774;
    *(uint8_t*)0x7fff001fefde = t775;
    *(uint8_t*)0x7fff001fefdd = t776;
    *(uint8_t*)0x7fff001fefdc = t777;
    *(uint8_t*)0x7fff001fefdb = t778;
    *(uint8_t*)0x7fff001fefda = t779;
    *(uint8_t*)0x7fff001fefd9 = t780;
    *(uint64_t*)0x7fff001fefd8 = v7577;

    // 0x14003ea98: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t781;
    *(uint8_t*)0x7fff001fefe6 = t782;
    *(uint8_t*)0x7fff001fefe5 = t783;
    *(uint8_t*)0x7fff001fefe4 = t784;
    *(uint8_t*)0x7fff001fefe3 = t785;
    *(uint8_t*)0x7fff001fefe2 = t786;
    *(uint8_t*)0x7fff001fefe1 = t787;
    *(uint64_t*)0x7fff001fefe0 = v7606;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v7669;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t788;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v7586;
    *(uint8_t*)0x7fff001ff026 = v7587;
    *(uint8_t*)0x7fff001ff025 = v7588;
    *(uint8_t*)0x7fff001ff024 = v7589;
    *(uint8_t*)0x7fff001ff023 = v7590;
    *(uint8_t*)0x7fff001ff022 = v7591;
    *(uint8_t*)0x7fff001ff021 = v7592;
    *(uint8_t*)0x7fff001ff01f = v2655;
    *(uint8_t*)0x7fff001ff01e = v2656;
    *(uint8_t*)0x7fff001ff01d = v2657;
    *(uint8_t*)0x7fff001ff01c = v2658;
    *(uint8_t*)0x7fff001ff01b = v2659;
    *(uint8_t*)0x7fff001ff01a = v2660;
    *(uint8_t*)0x7fff001ff019 = v2661;
    *(uint128_t*)0x7fff001ff018 = v7695;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t789;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2644;
    *(uint8_t*)0x7fff001ff006 = v2645;
    *(uint8_t*)0x7fff001ff005 = v2646;
    *(uint8_t*)0x7fff001ff004 = v2647;
    *(uint8_t*)0x7fff001ff003 = v2648;
    *(uint8_t*)0x7fff001ff002 = v2649;
    *(uint8_t*)0x7fff001ff001 = v2650;
    *(uint8_t*)0x7fff001ff000 = v2651;
    *(uint8_t*)0x7fff001fefff = v2625;
    *(uint8_t*)0x7fff001feffe = v2626;
    *(uint8_t*)0x7fff001feffd = v2627;
    *(uint8_t*)0x7fff001feffc = v2628;
    *(uint8_t*)0x7fff001feffb = v2629;
    *(uint8_t*)0x7fff001feffa = v2630;
    *(uint8_t*)0x7fff001feff9 = v2631;
    *(uint128_t*)0x7fff001feff8 = v7756;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t790;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2595;
    *(uint8_t*)0x7fff001fefe6 = v2596;
    *(uint8_t*)0x7fff001fefe5 = v2597;
    *(uint8_t*)0x7fff001fefe4 = v2598;
    *(uint8_t*)0x7fff001fefe3 = v2599;
    *(uint8_t*)0x7fff001fefe2 = v2600;
    *(uint8_t*)0x7fff001fefe1 = v2601;
    *(uint8_t*)0x7fff001fefdf = v2584;
    *(uint8_t*)0x7fff001fefde = v2585;
    *(uint8_t*)0x7fff001fefdd = v2586;
    *(uint8_t*)0x7fff001fefdc = v2587;
    *(uint8_t*)0x7fff001fefdb = v2588;
    *(uint8_t*)0x7fff001fefda = v2589;
    *(uint8_t*)0x7fff001fefd9 = v2590;
    *(uint128_t*)0x7fff001fefd8 = v7817;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t791;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2535;
    *(uint8_t*)0x7fff001fefb6 = v2536;
    *(uint8_t*)0x7fff001fefb5 = v2537;
    *(uint8_t*)0x7fff001fefb4 = v2538;
    *(uint8_t*)0x7fff001fefb3 = v2539;
    *(uint8_t*)0x7fff001fefb2 = v2540;
    *(uint8_t*)0x7fff001fefb1 = v2541;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v7908;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t792;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2494;
    *(uint8_t*)0x7fff001fef96 = v2495;
    *(uint8_t*)0x7fff001fef95 = v2496;
    *(uint8_t*)0x7fff001fef94 = v2497;
    *(uint8_t*)0x7fff001fef93 = v2498;
    *(uint8_t*)0x7fff001fef92 = v2499;
    *(uint8_t*)0x7fff001fef91 = v2500;
    *(uint8_t*)0x7fff001fef8f = v2483;
    *(uint8_t*)0x7fff001fef8e = v2484;
    *(uint8_t*)0x7fff001fef8d = v2485;
    *(uint8_t*)0x7fff001fef8c = v2486;
    *(uint8_t*)0x7fff001fef8b = v2487;
    *(uint8_t*)0x7fff001fef8a = v2488;
    *(uint8_t*)0x7fff001fef89 = v2489;
    *(uint128_t*)0x7fff001fef88 = v7969;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t793;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2472;
    *(uint8_t*)0x7fff001fef86 = v2473;
    *(uint8_t*)0x7fff001fef85 = v2474;
    *(uint8_t*)0x7fff001fef84 = v2475;
    *(uint8_t*)0x7fff001fef83 = v2476;
    *(uint8_t*)0x7fff001fef82 = v2477;
    *(uint8_t*)0x7fff001fef81 = v2478;
    *(uint8_t*)0x7fff001fef7f = v7556;
    *(uint8_t*)0x7fff001fef7e = v7557;
    *(uint8_t*)0x7fff001fef7d = v7558;
    *(uint8_t*)0x7fff001fef7c = v7559;
    *(uint8_t*)0x7fff001fef7b = v7560;
    *(uint8_t*)0x7fff001fef7a = v7561;
    *(uint8_t*)0x7fff001fef79 = v7562;
    *(uint128_t*)0x7fff001fef78 = v8000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t794;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2450;
    *(uint8_t*)0x7fff001fef76 = v2451;
    *(uint8_t*)0x7fff001fef75 = v2452;
    *(uint8_t*)0x7fff001fef74 = v2453;
    *(uint8_t*)0x7fff001fef73 = v2454;
    *(uint8_t*)0x7fff001fef72 = v2455;
    *(uint8_t*)0x7fff001fef71 = v2456;
    *(uint8_t*)0x7fff001fef6f = v2431;
    *(uint8_t*)0x7fff001fef6e = v2432;
    *(uint8_t*)0x7fff001fef6d = v2433;
    *(uint8_t*)0x7fff001fef6c = v2434;
    *(uint8_t*)0x7fff001fef6b = v2435;
    *(uint8_t*)0x7fff001fef6a = v2436;
    *(uint8_t*)0x7fff001fef69 = v2437;
    *(uint128_t*)0x7fff001fef68 = v8031;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x3d;
    *(uint128_t*)0x7fff001fef48 = 0x140003dc3;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t795;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v7545;
    *(uint8_t*)0x7fff001fef36 = v7546;
    *(uint8_t*)0x7fff001fef35 = v7547;
    *(uint8_t*)0x7fff001fef34 = v7548;
    *(uint8_t*)0x7fff001fef33 = v7549;
    *(uint8_t*)0x7fff001fef32 = v7550;
    *(uint8_t*)0x7fff001fef31 = v7551;
    *(uint8_t*)0x7fff001fef2f = v2285;
    *(uint8_t*)0x7fff001fef2e = v2286;
    *(uint8_t*)0x7fff001fef2d = v2287;
    *(uint8_t*)0x7fff001fef2c = v2288;
    *(uint8_t*)0x7fff001fef2b = v2289;
    *(uint8_t*)0x7fff001fef2a = v2290;
    *(uint8_t*)0x7fff001fef29 = v2291;
    *(uint128_t*)0x7fff001fef28 = v8152;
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
    *(uint128_t*)0x7fff001fef18 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t796;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2233;
    *(uint8_t*)0x7fff001fef16 = v2234;
    *(uint8_t*)0x7fff001fef15 = v2235;
    *(uint8_t*)0x7fff001fef14 = v2236;
    *(uint8_t*)0x7fff001fef13 = v2237;
    *(uint8_t*)0x7fff001fef12 = v2238;
    *(uint8_t*)0x7fff001fef11 = v2239;
    *(uint8_t*)0x7fff001fef10 = v2240;
    *(uint8_t*)0x7fff001fef0f = v2214;
    *(uint8_t*)0x7fff001fef0e = v2215;
    *(uint8_t*)0x7fff001fef0d = v2216;
    *(uint8_t*)0x7fff001fef0c = v2217;
    *(uint8_t*)0x7fff001fef0b = v2218;
    *(uint8_t*)0x7fff001fef0a = v2219;
    *(uint8_t*)0x7fff001fef09 = v2220;
    *(uint128_t*)0x7fff001fef08 = v8213;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t797;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2184;
    *(uint8_t*)0x7fff001feee6 = v2185;
    *(uint8_t*)0x7fff001feee5 = v2186;
    *(uint8_t*)0x7fff001feee4 = v2187;
    *(uint8_t*)0x7fff001feee3 = v2188;
    *(uint8_t*)0x7fff001feee2 = v2189;
    *(uint8_t*)0x7fff001feee1 = v2190;
    *(uint8_t*)0x7fff001feee0 = v2191;
    *(uint8_t*)0x7fff001feedf = v2165;
    *(uint8_t*)0x7fff001feede = v2166;
    *(uint8_t*)0x7fff001feedd = v2167;
    *(uint8_t*)0x7fff001feedc = v2168;
    *(uint8_t*)0x7fff001feedb = v2169;
    *(uint8_t*)0x7fff001feeda = v2170;
    *(uint8_t*)0x7fff001feed9 = v2171;
    *(uint128_t*)0x7fff001feed8 = v8304;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x60;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x4;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t798;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2143;
    *(uint8_t*)0x7fff001feec6 = v2144;
    *(uint8_t*)0x7fff001feec5 = v2145;
    *(uint8_t*)0x7fff001feec4 = v2146;
    *(uint8_t*)0x7fff001feec3 = v2147;
    *(uint8_t*)0x7fff001feec2 = v2148;
    *(uint8_t*)0x7fff001feec1 = v2149;
    *(uint8_t*)0x7fff001feec0 = v2150;
    *(uint8_t*)0x7fff001feebf = v2124;
    *(uint8_t*)0x7fff001feebe = v2125;
    *(uint8_t*)0x7fff001feebd = v2126;
    *(uint8_t*)0x7fff001feebc = v2127;
    *(uint8_t*)0x7fff001feebb = v2128;
    *(uint8_t*)0x7fff001feeba = v2129;
    *(uint8_t*)0x7fff001feeb9 = v2130;
    *(uint128_t*)0x7fff001feeb8 = v8365;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t799;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v5924;
    *(uint8_t*)0x7fff001fee96 = v5925;
    *(uint8_t*)0x7fff001fee95 = v5926;
    *(uint8_t*)0x7fff001fee94 = v5927;
    *(uint8_t*)0x7fff001fee93 = v5928;
    *(uint8_t*)0x7fff001fee92 = v5929;
    *(uint8_t*)0x7fff001fee91 = v5930;
    *(uint8_t*)0x7fff001fee8f = v7534;
    *(uint8_t*)0x7fff001fee8e = v7535;
    *(uint8_t*)0x7fff001fee8d = v7536;
    *(uint8_t*)0x7fff001fee8c = v7537;
    *(uint8_t*)0x7fff001fee8b = v7538;
    *(uint8_t*)0x7fff001fee8a = v7539;
    *(uint8_t*)0x7fff001fee89 = v7540;
    *(uint128_t*)0x7fff001fee88 = v8456;

    // 0x141d3ddf8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t800;
    *(uint8_t*)0x7fff001fee8e = t801;
    *(uint8_t*)0x7fff001fee8d = t802;
    *(uint8_t*)0x7fff001fee8c = t803;
    *(uint8_t*)0x7fff001fee8b = t804;
    *(uint8_t*)0x7fff001fee8a = t805;
    *(uint8_t*)0x7fff001fee89 = t806;
    *(uint64_t*)0x7fff001fee88 = v8511;

    // 0x141d3de09: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t807;
    *(uint8_t*)0x7fff001ff026 = t808;
    *(uint8_t*)0x7fff001ff025 = t809;
    *(uint8_t*)0x7fff001ff024 = t810;
    *(uint8_t*)0x7fff001ff023 = t811;
    *(uint8_t*)0x7fff001ff022 = t812;
    *(uint8_t*)0x7fff001ff021 = t813;
    *(uint64_t*)0x7fff001ff020 = v8532;

    // 0x14003e6aa: push rbp
    *(uint8_t*)0x7fff001fee77 = t814;
    *(uint8_t*)0x7fff001fee76 = t815;
    *(uint8_t*)0x7fff001fee75 = t816;
    *(uint8_t*)0x7fff001fee74 = t817;
    *(uint8_t*)0x7fff001fee73 = t818;
    *(uint8_t*)0x7fff001fee72 = t819;
    *(uint8_t*)0x7fff001fee71 = t820;
    *(uint64_t*)0x7fff001fee70 = v7665;

    // 0x14003e6d5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee57 = t821;
    *(uint8_t*)0x7fff001fee56 = t822;
    *(uint8_t*)0x7fff001fee55 = t823;
    *(uint8_t*)0x7fff001fee54 = t824;
    *(uint8_t*)0x7fff001fee53 = t825;
    *(uint8_t*)0x7fff001fee52 = t826;
    *(uint8_t*)0x7fff001fee51 = t827;
    *(uint64_t*)0x7fff001fee50 = v8595;

    // 0x14003e6dc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t828;
    *(uint8_t*)0x7fff001fee5e = t829;
    *(uint8_t*)0x7fff001fee5d = t830;
    *(uint8_t*)0x7fff001fee5c = t831;
    *(uint8_t*)0x7fff001fee5b = t832;
    *(uint8_t*)0x7fff001fee5a = t833;
    *(uint8_t*)0x7fff001fee59 = t834;
    *(uint64_t*)0x7fff001fee58 = v8601;

    // 0x14003e6fa: cmp rdx, rax
    *(bytes<0>*)<sym> = t835;

    // 0x14003e740: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee6f = t836;
    *(uint8_t*)0x7fff001fee6e = t837;
    *(uint8_t*)0x7fff001fee6d = t838;
    *(uint8_t*)0x7fff001fee6c = t839;
    *(uint8_t*)0x7fff001fee6b = t840;
    *(uint8_t*)0x7fff001fee6a = t841;
    *(uint8_t*)0x7fff001fee69 = t842;
    *(uint64_t*)0x7fff001fee68 = v8597;

    // 0x14003e776: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee67 = t843;
    *(uint8_t*)0x7fff001fee66 = t844;
    *(uint8_t*)0x7fff001fee65 = t845;
    *(uint8_t*)0x7fff001fee64 = t846;
    *(uint8_t*)0x7fff001fee63 = t847;
    *(uint8_t*)0x7fff001fee62 = t848;
    *(uint8_t*)0x7fff001fee61 = t849;
    *(uint64_t*)0x7fff001fee60 = v8781;

    // 0x14003e876: cmp r9, rcx
    *(bytes<0>*)<sym> = t850;

    // 0x14003e8a7: and r11d, eax
    *(bytes<0>*)<sym> = t851;

    // 0x14003e934: mov esi, edx
    *(bytes<0>*)<sym> = t852;

    // 0x14003e936: and esi, r10d
    *(bytes<0>*)<sym> = t853;

    // 0x14003e97e: cmp r13, rax
    *(bytes<0>*)<sym> = t854;

    // 0x14003e985: movzx eax, r10b
    *(bytes<0>*)<sym> = t855;
    *(bytes<0>*)<sym> = t856;

    // 0x14003e989: and r9d, eax
    *(bytes<0>*)<sym> = t857;

    // 0x14003e9cc: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001fee4f = t858;
    *(uint8_t*)0x7fff001fee4e = t859;
    *(uint8_t*)0x7fff001fee4d = t860;
    *(uint8_t*)0x7fff001fee4c = t861;
    *(uint8_t*)0x7fff001fee4b = t862;
    *(uint8_t*)0x7fff001fee4a = t863;
    *(uint8_t*)0x7fff001fee49 = t864;
    *(uint64_t*)0x7fff001fee48 = v9462;

    // 0x14003ea51: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t865;
    *(uint8_t*)0x7fff001fee8e = t866;
    *(uint8_t*)0x7fff001fee8d = t867;
    *(uint8_t*)0x7fff001fee8c = t868;
    *(uint8_t*)0x7fff001fee8b = t869;
    *(uint8_t*)0x7fff001fee8a = t870;
    *(uint8_t*)0x7fff001fee89 = t871;
    *(uint64_t*)0x7fff001fee88 = v9593;

    // 0x14003ea55: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001fef37 = t872;
    *(uint8_t*)0x7fff001fef36 = t873;
    *(uint8_t*)0x7fff001fef35 = t874;
    *(uint8_t*)0x7fff001fef34 = t875;
    *(uint8_t*)0x7fff001fef33 = t876;
    *(uint8_t*)0x7fff001fef32 = t877;
    *(uint8_t*)0x7fff001fef31 = t878;
    *(uint64_t*)0x7fff001fef30 = v9618;

    // 0x14003ea5d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v9454;

    // 0x14003ea80: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t879;
    *(uint8_t*)0x7fff001ff026 = t880;
    *(uint8_t*)0x7fff001ff025 = t881;
    *(uint8_t*)0x7fff001ff024 = t882;
    *(uint8_t*)0x7fff001ff023 = t883;
    *(uint8_t*)0x7fff001ff022 = t884;
    *(uint8_t*)0x7fff001ff021 = t885;
    *(uint64_t*)0x7fff001ff020 = v9670;

    // 0x14003ea98: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff02f = t886;
    *(uint8_t*)0x7fff001ff02e = t887;
    *(uint8_t*)0x7fff001ff02d = t888;
    *(uint8_t*)0x7fff001ff02c = t889;
    *(uint8_t*)0x7fff001ff02b = t890;
    *(uint8_t*)0x7fff001ff02a = t891;
    *(uint8_t*)0x7fff001ff029 = t892;
    *(uint64_t*)0x7fff001ff028 = v9699;

    // 0x1403e40a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x3e;
    *(uint8_t*)0x7fff001fee81 = 0x40;
    *(uint64_t*)0x7fff001fee80 = 0x1403e40aa;
```
