# Devirtualized pseudocode — chain bdll_1803c9ae4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c9ae4` |
| seed | `0x38ce5c086b069a61` |
| insns_emulated | `4000` |
| expected_insns | `2342` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa375d6adeb357ae9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2220 |
| raw mem_writes | 4935 |
| stmts after lifting | 4115 |
| constant-only writes before fold | 2134 |
| constant-only writes after fold  | 2134 |
| byte-stores coalesced | 189 |
| stmts killed by DCE | 1555 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.15 |

## Final register state (meta.final_regs)

```
   rax = 0xf827bf9e19b2a65f
   rcx = 0xd522506e6f8408f4
   rdx = 0xf955f4bd50f64b99
   r12 = 0x360eafe3aeb92b01
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xa375d6adeb357aeb
```

## CSE common sub-expressions

```
    t1 = (v3405 ^ v3403)
    t2 = (v3407 * v3403)
    t3 = (v3418 >> 0x3c)
    t4 = (v3427 >> 0x20)
    t5 = (v3429 >> (zext<64>(extract<7:0>(v3420)) & 0x3f))
    t6 = (v3436 ^ v3414)
    t7 = (v3452 ^ v3450)
    t8 = (v3454 * v3450)
    t9 = (v3465 >> 0x3c)
   t10 = (v3474 >> 0x20)
   t11 = (v3476 >> (zext<64>(extract<7:0>(v3467)) & 0x3f))
   t12 = (v3443 * v3403)
   t13 = (v3483 ^ v3461)
   t14 = (v3494 * v3450)
   t15 = (v3501 ^ v3490)
   t16 = (v3514 ^ v3512)
   t17 = (v3516 * v3512)
   t18 = (v3527 >> 0x3c)
   t19 = (v3536 >> 0x20)
   t20 = (v3538 >> (zext<64>(extract<7:0>(v3529)) & 0x3f))
   t21 = (v3552 ^ v3505)
   t22 = (v3545 ^ v3523)
   t23 = (v3561 * v3512)
   t24 = (v3568 ^ v3490)
   t25 = (v3597 ^ v3590)
   t26 = (v3599 | v3554)
   t27 = concat(0x0, ((v3618 == 1) ? 0x1 : 0x0))
   t28 = (v3624 ^ v3622)
   t29 = (v3626 * v3622)
   t30 = (v3637 >> 0x3c)
   t31 = (v3646 >> 0x20)
   t32 = (v3648 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t33 = (v3655 ^ v3633)
   t34 = (v3662 * v3622)
   t35 = (v3669 ^ v3490)
   t36 = concat(0x0, ((v3695 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3699)
   t38 = (v4010 ^ v4008)
   t39 = (v4012 * v4008)
   t40 = (v4023 >> 0x3c)
   t41 = (v4032 >> 0x20)
   t42 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t43 = (v4050 ^ v4048)
   t44 = (v4052 * v4048)
   t45 = (v4063 >> 0x3c)
   t46 = (v4072 >> 0x20)
   t47 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
   t48 = (v4041 ^ v4019)
   t49 = (v4088 * v4008)
   t50 = (v4081 ^ v4059)
   t51 = (v4099 * v4048)
   t52 = (v4106 ^ v4095)
   t53 = (v4117 ^ v4119)
   t54 = (v4121 * v4119)
   t55 = (v4132 >> 0x3c)
   t56 = (v4141 >> 0x20)
   t57 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t58 = (v4157 ^ v4110)
   t59 = (v4150 ^ v4128)
   t60 = (v4166 * v4119)
   t61 = (v4173 ^ v4095)
   t62 = (v4195 ^ v4177)
   t63 = (v4197 | v4159)
   t64 = concat(extract<63:8>(v4219), ((v4224 == 1) ? 0x1 : 0x0))
   t65 = (v4230 ^ v4228)
   t66 = (v4232 * v4228)
   t67 = (v4243 >> 0x3c)
   t68 = (v4252 >> 0x20)
   t69 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t70 = (v4261 ^ v4239)
   t71 = (v4268 * v4228)
   t72 = concat(extract<63:8>(v4219), 0x0)
   t73 = (v4275 ^ v4095)
   t74 = concat(0x0, ((v4301 == 1) ? 0x1 : 0x0))
   t75 = (v3401 ^ v4430)
   t76 = (v4432 * v4430)
   t77 = (v4443 >> 0x3c)
   t78 = (v4452 >> 0x20)
   t79 = (v4454 >> (zext<64>(extract<7:0>(v4445)) & 0x3f))
   t80 = (v4461 ^ v4439)
   t81 = (v4468 * v4430)
   t82 = (v4475 ^ v3490)
   t83 = (v4486 + v4479)
   t84 = (v4513 * v3700)
   t85 = (v4526 + v2234)
   t86 = (v4488 * v3700)
   t87 = (v4587 ^ v4585)
   t88 = (v4589 * v4585)
   t89 = (v4600 >> 0x3c)
   t90 = (v4609 >> 0x20)
   t91 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
   t92 = (v4627 ^ v4625)
   t93 = (v4629 * v4625)
   t94 = (v4640 >> 0x3c)
   t95 = (v4649 >> 0x20)
   t96 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t97 = (v4618 ^ v4596)
   t98 = (v4665 * v4585)
   t99 = (v4658 ^ v4636)
  t100 = (v4676 * v4625)
  t101 = (v4683 ^ v4672)
  t102 = (v4694 ^ v4687)
  t103 = (v4705 ^ v4703)
  t104 = (v4707 * v4703)
  t105 = (v4718 >> 0x3c)
  t106 = (v4727 >> 0x20)
  t107 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
  t108 = (v4736 ^ v4714)
  t109 = (v4743 * v4703)
  t110 = (v4750 ^ v4672)
  t111 = (v4761 ^ v4754)
  t112 = (v4792 - v4549)
  t113 = (v4763 | v4696)
  t114 = concat(extract<63:8>(v4696), ((v4811 == 1) ? 0x1 : 0x0))
  t115 = (v4817 ^ v4815)
  t116 = (v4819 * v4815)
  t117 = (v4830 >> 0x3c)
  t118 = (v4839 >> 0x20)
  t119 = (v4841 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
  t120 = (v4848 ^ v4826)
  t121 = (v4900 * v4815)
  t122 = concat(0x0, (0x1 & ((v4811 == 1) ? 0x1 : 0x0)))
  t123 = (v4907 ^ v4672)
  t124 = concat(0x0, ((v4940 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v4945)
  t126 = zext<?>(v4948)
  t127 = (v4958 ^ v4956)
  t128 = (v4960 * v4956)
  t129 = (v4971 >> 0x3c)
  t130 = (v4980 >> 0x20)
  t131 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
  t132 = (v4989 ^ v4967)
  t133 = (v4996 * v4956)
  t134 = (v5003 ^ v4672)
  t135 = (v4802 + v4549)
  t136 = (v5022 - v5014)
  t137 = (v5032 + v5024)
  t138 = (v5034 * v4949)
  t139 = (v5042 + v5014)
  t140 = (v5065 - v5046)
  t141 = (v5184 - v5046)
  t142 = (v4006 ^ v5217)
  t143 = (v5219 * v5217)
  t144 = (v5230 >> 0x3c)
  t145 = (v5239 >> 0x20)
  t146 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
  t147 = (v5255 + v5209)
  t148 = (v5248 ^ v5226)
  t149 = (v5265 * v5217)
  t150 = (v5272 ^ v4095)
  t151 = (v5297 - v5046)
  t152 = (v4790 - v5289)
  t153 = (v5345 + v5337)
  t154 = (v5289 + v5355)
  t155 = (v5373 + v5365)
  t156 = (v4868 - v5428)
  t157 = (v5445 + v5428)
  t158 = (v5481 - v5401)
  t159 = (v5491 + v5483)
  t160 = (v5507 + v5501)
  t161 = (v5547 + v5007)
  t162 = (v5577 * v4949)
  t163 = (v5549 * v4949)
  t164 = (v5276 - v5589)
  t165 = (v5589 + v5559)
  t166 = (v5609 - v5585)
  t167 = (v5193 + v5617)
  t168 = (v5645 + v5637)
  t169 = (v5585 + v5571)
  t170 = (v5683 - v5675)
  t171 = (v5693 + v5675)
  t172 = (v5726 + v5593)
  t173 = (v5736 + v5601)
  t174 = (v5769 * v3700)
  t175 = (v5771 + v5775)
  t176 = (v5771 - v5779)
  t177 = (v5791 + v5783)
  t178 = (v5793 * v4949)
  t179 = (v5783 - v5801)
  t180 = (v5813 + v5805)
  t181 = (v5835 + v5827)
  t182 = (v5775 + v5849)
  t183 = (v5877 + v5869)
  t184 = (v5779 + v4530)
  t185 = (v5891 + v5801)
  t186 = (v5939 + v5931)
  t187 = (v5941 + v5389)
  t188 = (v6059 ^ v6057)
  t189 = concat(0x0, (((~(v6093) & ~(v6097)) == 1) ? 0x1 : 0x0))
  t190 = (v6114 ^ v6057)
  t191 = (v6116 - v6061)
  t192 = (v6131 + v6123)
  t193 = (v6133 * v6099)
  t194 = (v6061 + v6031)
  t195 = (v6171 + v6154)
  t196 = zext<?>(v6265)
  t197 = (v6279 ^ v6057)
  t198 = (v6303 + v6292)
  t199 = (v6319 + v6311)
  t200 = (v6329 ^ v6057)
  t201 = (v6141 - v6338)
  t202 = (v6331 + v6340)
  t203 = (v6356 + v6348)
  t204 = (v6321 * v6158)
  t205 = (v7386 ^ v6057)
  t206 = (v7388 + v6340)
  t207 = (v7403 + v7395)
  t208 = (v8689 ^ v8691)
  t209 = (v8708 - v8693)
  t210 = (v8710 + v8718)
  t211 = (v8875 ^ v8691)
  t212 = (v8700 - v8877)
  t213 = (v8905 + v8884)
  t214 = (v9111 - v8693)
  t215 = (v9252 + v9126)
  t216 = (v9273 ^ v8691)
  t217 = (v9282 ^ v8691)
  t218 = (v9284 - v9275)
  t219 = (v9299 + v9291)
  t220 = (v9309 + v9275)
  t221 = (v9301 * v9319)
  t222 = (v9311 + v9321)
  t223 = (v9248 + v9254)
  t224 = (v9601 - v8873)
  t225 = (v9611 * v9319)
  t226 = (v9638 + v9113)
  t227 = (v9609 + v9646)
  t228 = zext<?>(v10444)
  t229 = concat(extract<63:8>(v10445), ((((~(v6093) & ~(v6097)) == 1) ? 0x1 : 0x0) & v6289))
  t230 = zext<?>(v10480)
  t231 = (v10471 * v10481)
  t232 = (v10805 - v10494)
  t233 = (v10821 + v10813)
  t234 = (v10952 - v10494)
  t235 = (v11018 + v10970)
  t236 = (v11376 - v10494)
  t237 = (v11408 + v11400)
  t238 = (v11420 + v10494)
  t239 = (v11454 + v11452)
  t240 = (v11509 - v11507)
  t241 = concat(extract<63:8>(v11481), ((v6072 == 1) ? 0x1 : 0x0))
  t242 = concat(0x0, (0x1 | ((v6072 == 1) ? 0x1 : 0x0)))
  t243 = concat(0x0, (0x1 | (0x1 | ((v6072 == 1) ? 0x1 : 0x0))))
  t244 = zext<?>(v11556)
  t245 = zext<?>(v11560)
  t246 = zext<?>(v11563)
  t247 = zext<?>(v11666)
  t248 = zext<?>(v11674)
  t249 = (v11682 * v11511)
  t250 = (v11689 + v11507)
  t251 = (v11840 ^ v11842)
  t252 = (v11844 + v11851)
  t253 = -(v11853)
  t254 = (v11857 + v11876)
  t255 = (v11901 - v11853)
  t256 = (v11922 + v11876)
  t257 = (v12142 - v11853)
  t258 = (v12127 + v12144)
  t259 = (v12179 ^ v6057)
  t260 = (v12198 - v11844)
  t261 = (v12234 + v12226)
  t262 = (v11922 + v12134)
  t263 = (v12134 + v11857)
  t264 = (v12236 * v10481)
  t265 = (v12394 - v12388)
  t266 = (v12433 - v12388)
  t267 = (v12631 + v12144)
  t268 = (v12679 - v12388)
  t269 = (v12687 + v12388)
  t270 = (v12745 + v12737)
  t271 = (v12780 - v12782)
  t272 = (v12798 - v12796)
  t273 = (v12463 - v12796)
  t274 = (v12846 + v8877)
  t275 = (v12890 + v12882)
  t276 = zext<?>(v12986)
  t277 = zext<?>(v12994)
  t278 = zext<?>(v13003)
  t279 = zext<?>(v13017)
  t280 = (v13048 >> 0x17)
  t281 = zext<?>(v13057)
  t282 = zext<?>(v13065)
  t283 = zext<?>(v13070)
  t284 = zext<?>(v13078)
  t285 = zext<?>(v13086)
  t286 = (v13094 >> 0x18)
  t287 = zext<?>(v13112)
  t288 = zext<?>(v13115)
  t289 = concat(0x0, (((~(v13132) & ~(v13136)) == 1) ? 0x1 : 0x0))
  t290 = concat(0x0, (((~(v13149) & ~(v13153)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v13157)
  t292 = zext<?>(v13170)
  t293 = zext<?>(v13178)
  t294 = zext<?>(v13187)
  t295 = zext<?>(v13196)
  t296 = (v13188 << 0x18)
  t297 = (v13087 | v13211)
  t298 = (v13227 >> 0x2f)
  t299 = (v13225 >> 0x30)
  t300 = concat(0x0, (((~(v13277) & ~(v13281)) == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v13302)
  t302 = concat(0x0, ((v13323 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v13327)
  t304 = zext<?>(v13335)
  t305 = concat(0x0, (((~(v13352) & ~(v13356)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v13360)
  t307 = zext<?>(v13369)
  t308 = concat(0x0, ((v13390 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v13394)
  t310 = zext<?>(v13402)
  t311 = zext<?>(v13418)
  t312 = zext<?>(v13427)
  t313 = zext<?>(v13436)
  t314 = (v13218 & v13445)
  t315 = (v13437 << 0x30)
  t316 = (v13447 - v6213)
  t317 = (v13461 + v13454)
  t318 = (v13516 >> 0x1c)
  t319 = zext<?>(v13525)
  t320 = zext<?>(v13546)
  t321 = zext<?>(v13556)
  t322 = (v13586 >> 0x1d)
  t323 = zext<?>(v13597)
  t324 = concat(0x0, (((~(v13615) & ~(v13619)) == 1) ? 0x1 : 0x0))
  t325 = concat(0x0, (((~(v13634) & ~(v13638)) == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v13642)
  t327 = zext<?>(v13653)
  t328 = zext<?>(v13661)
  t329 = zext<?>(v13670)
  t330 = zext<?>(v13679)
  t331 = (v13671 << 0x1d)
  t332 = (v13557 | v13687)
  t333 = (v13588 >> 0x39)
  t334 = (v13710 >> 0x3a)
  t335 = concat(extract<63:8>(v13712), (((~(v13742) & ~(v13746)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v13750)
  t337 = concat(extract<63:8>(v13751), ((v13764 == 1) ? 0x1 : 0x0))
  t338 = concat(0x0, ((((~(v13615) & ~(v13619)) == 1) ? 0x1 : 0x0) & ((v13764 == 1) ? 0x1 : 0x0)))
  t339 = concat(0x0, (((((~(v13615) & ~(v13619)) == 1) ? 0x1 : 0x0) & ((v13764 == 1) ? 0x1 : 0x0)) | (((~(v13742) & ~(v13746)) == 1) ? 0x1 : 0x0)))
  t340 = concat(0x7fff001fee, (((~(v13784) & ~(v13788)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v13844)
  t342 = zext<?>(v13853)
  t343 = concat(extract<63:8>(v13818), ((v13867 == 1) ? 0x1 : 0x0))
  t344 = concat(0x0, ((((~(v13634) & ~(v13638)) == 1) ? 0x1 : 0x0) & ((v13867 == 1) ? 0x1 : 0x0)))
  t345 = concat(0x0, (((((~(v13634) & ~(v13638)) == 1) ? 0x1 : 0x0) & ((v13867 == 1) ? 0x1 : 0x0)) | (((~(v13784) & ~(v13788)) == 1) ? 0x1 : 0x0)))
  t346 = concat(extract<63:8>(v13893), (extract<7:0>(v13893) + (((((~(v13615) & ~(v13619)) == 1) ? 0x1 : 0x0) & ((v13764 == 1) ? 0x1 : 0x0)) | (((~(v13742) & ~(v13746)) == 1) ? 0x1 : 0x0))))
  t347 = concat(extract<63:8>(v13893), ((extract<7:0>(v13893) + (((((~(v13615) & ~(v13619)) == 1) ? 0x1 : 0x0) & ((v13764 == 1) ? 0x1 : 0x0)) | (((~(v13742) & ~(v13746)) == 1) ? 0x1 : 0x0))) - (((((~(v13634) & ~(v13638)) == 1) ? 0x1 : 0x0) & ((v13867 == 1) ? 0x1 : 0x0)) | (((~(v13784) & ~(v13788)) == 1) ? 0x1 : 0x0))))
  t348 = (v13694 & v13917)
  t349 = zext<?>(v13927)
  t350 = (v13928 << 0x3a)
  t351 = (v13919 | v13930)
  t352 = (v13957 - v6200)
  t353 = (v13959 - v8693)
  t354 = (v13967 + v13975)
  t355 = (v13944 - v14081)
  t356 = (v14083 - v14091)
  t357 = (v14101 * v14103)
  t358 = zext<?>(v14124)
  t359 = (v14236 * v14177)
  t360 = (v14270 | v7266)
  t361 = (v14277 | v8842)
  t362 = (v14091 + v14109)
  t363 = (v14081 + v14298)
  t364 = (v14291 * v13985)
  t365 = (v14318 - v14314)
  t366 = -(v14248)
  t367 = (v14353 + v14345)
  t368 = (v14377 + v14369)
  t369 = -(v14298)
  t370 = (v14093 - v14105)
  t371 = (v14463 - v14461)
  t372 = (v14475 * v14465)
  t373 = (v14482 + v14461)
  t374 = (v14505 - v14314)
  t375 = (v14314 + v9646)
  t376 = (v14645 + v5992)
  t377 = (v14647 + v9866)
  t378 = (v14680 + v14688)
  t379 = (v14718 + v14244)
  t380 = (v14750 + v11481)
  t381 = (v14766 + v14758)
  t382 = (v14972 * v14970)
  t383 = (v14978 >> 0x20)
  t384 = (v14987 >> 0x3c)
  t385 = (v14980 >> (zext<64>(extract<7:0>(v14989)) & 0x3f))
  t386 = (v14996 ^ v14974)
  t387 = (v15003 * v14970)
  t388 = (v15010 ^ v14832)
  t389 = (v15021 * v15014)
  t390 = (v15027 ^ v14832)
  t391 = (v15029 ^ v15023)
  t392 = (v15043 * v15014)
  t393 = (v15049 ^ v15045)
  t394 = (v15058 * v15014)
  t395 = (v15064 - v15060)
  t396 = extract<63:56>(v2059)
  t397 = extract<55:48>(v2059)
  t398 = extract<47:40>(v2059)
  t399 = extract<39:32>(v2059)
  t400 = extract<31:24>(v2059)
  t401 = extract<23:16>(v2059)
  t402 = extract<15:8>(v2059)
  t403 = extract<63:56>(v2050)
  t404 = extract<55:48>(v2050)
  t405 = extract<47:40>(v2050)
  t406 = extract<39:32>(v2050)
  t407 = extract<31:24>(v2050)
  t408 = extract<23:16>(v2050)
  t409 = extract<15:8>(v2050)
  t410 = extract<63:56>(v2056)
  t411 = extract<55:48>(v2056)
  t412 = extract<47:40>(v2056)
  t413 = extract<39:32>(v2056)
  t414 = extract<31:24>(v2056)
  t415 = extract<23:16>(v2056)
  t416 = extract<15:8>(v2056)
  t417 = extract<63:56>(v2048)
  t418 = extract<55:48>(v2048)
  t419 = extract<47:40>(v2048)
  t420 = extract<39:32>(v2048)
  t421 = extract<31:24>(v2048)
  t422 = extract<23:16>(v2048)
  t423 = extract<15:8>(v2048)
  t424 = extract<63:56>(v2049)
  t425 = extract<55:48>(v2049)
  t426 = extract<47:40>(v2049)
  t427 = extract<39:32>(v2049)
  t428 = extract<31:24>(v2049)
  t429 = extract<23:16>(v2049)
  t430 = extract<15:8>(v2049)
  t431 = extract<63:56>(v2055)
  t432 = extract<55:48>(v2055)
  t433 = extract<47:40>(v2055)
  t434 = extract<39:32>(v2055)
  t435 = extract<31:24>(v2055)
  t436 = extract<23:16>(v2055)
  t437 = extract<15:8>(v2055)
  t438 = extract<63:56>(v2054)
  t439 = extract<55:48>(v2054)
  t440 = extract<47:40>(v2054)
  t441 = extract<39:32>(v2054)
  t442 = extract<31:24>(v2054)
  t443 = extract<23:16>(v2054)
  t444 = extract<15:8>(v2054)
  t445 = extract<63:56>(v2051)
  t446 = extract<55:48>(v2051)
  t447 = extract<47:40>(v2051)
  t448 = extract<39:32>(v2051)
  t449 = extract<31:24>(v2051)
  t450 = extract<23:16>(v2051)
  t451 = extract<15:8>(v2051)
  t452 = extract<63:56>(v2247)
  t453 = extract<55:48>(v2247)
  t454 = extract<47:40>(v2247)
  t455 = extract<39:32>(v2247)
  t456 = extract<31:24>(v2247)
  t457 = extract<23:16>(v2247)
  t458 = extract<15:8>(v2247)
  t459 = extract<63:56>(v2058)
  t460 = extract<55:48>(v2058)
  t461 = extract<47:40>(v2058)
  t462 = extract<39:32>(v2058)
  t463 = extract<31:24>(v2058)
  t464 = extract<23:16>(v2058)
  t465 = extract<15:8>(v2058)
  t466 = extract<63:56>(v2053)
  t467 = extract<55:48>(v2053)
  t468 = extract<47:40>(v2053)
  t469 = extract<39:32>(v2053)
  t470 = extract<31:24>(v2053)
  t471 = extract<23:16>(v2053)
  t472 = extract<15:8>(v2053)
  t473 = extract<63:56>(v2057)
  t474 = extract<55:48>(v2057)
  t475 = extract<47:40>(v2057)
  t476 = extract<39:32>(v2057)
  t477 = extract<31:24>(v2057)
  t478 = extract<23:16>(v2057)
  t479 = extract<15:8>(v2057)
  t480 = (v3673 - v3680)
  t481 = (extract<31:0>(v3697) & extract<31:0>(v3620))
  t482 = extract<63:56>(v4095)
  t483 = extract<55:48>(v4095)
  t484 = extract<47:40>(v4095)
  t485 = extract<39:32>(v4095)
  t486 = extract<31:24>(v4095)
  t487 = extract<23:16>(v4095)
  t488 = extract<15:8>(v4095)
  t489 = (v4286 - v4293)
  t490 = extract<63:56>(v4498)
  t491 = extract<55:48>(v4498)
  t492 = extract<47:40>(v4498)
  t493 = extract<39:32>(v4498)
  t494 = extract<31:24>(v4498)
  t495 = extract<23:16>(v4498)
  t496 = extract<15:8>(v4498)
  t497 = extract<63:56>(v3700)
  t498 = extract<55:48>(v3700)
  t499 = extract<47:40>(v3700)
  t500 = extract<39:32>(v3700)
  t501 = extract<31:24>(v3699)
  t502 = extract<23:16>(v3699)
  t503 = extract<15:8>(v3699)
  t504 = extract<63:56>(v4530)
  t505 = extract<55:48>(v4530)
  t506 = extract<47:40>(v4530)
  t507 = extract<39:32>(v4530)
  t508 = extract<31:24>(v4530)
  t509 = extract<23:16>(v4530)
  t510 = extract<15:8>(v4530)
  t511 = extract<63:56>(v4870)
  t512 = extract<55:48>(v4870)
  t513 = extract<47:40>(v4870)
  t514 = extract<39:32>(v4870)
  t515 = extract<31:24>(v4870)
  t516 = extract<23:16>(v4870)
  t517 = extract<15:8>(v4870)
  t518 = (v4918 - v4925)
  t519 = (0x1 & ((v4811 == 1) ? 0x1 : 0x0))
  t520 = zext<?>(v4944)
  t521 = (extract<31:0>(v4942) & v4945)
  t522 = extract<63:56>(v5389)
  t523 = extract<55:48>(v5389)
  t524 = extract<47:40>(v5389)
  t525 = extract<39:32>(v5389)
  t526 = extract<31:24>(v5389)
  t527 = extract<23:16>(v5389)
  t528 = extract<15:8>(v5389)
  t529 = extract<63:56>(v5449)
  t530 = extract<55:48>(v5449)
  t531 = extract<47:40>(v5449)
  t532 = extract<39:32>(v5449)
  t533 = extract<31:24>(v5449)
  t534 = extract<23:16>(v5449)
  t535 = extract<15:8>(v5449)
  t536 = extract<63:56>(v5515)
  t537 = extract<55:48>(v5515)
  t538 = extract<47:40>(v5515)
  t539 = extract<39:32>(v5515)
  t540 = extract<31:24>(v5515)
  t541 = extract<23:16>(v5515)
  t542 = extract<15:8>(v5515)
  t543 = extract<63:56>(v5534)
  t544 = extract<55:48>(v5534)
  t545 = extract<47:40>(v5534)
  t546 = extract<39:32>(v5534)
  t547 = extract<31:24>(v5534)
  t548 = extract<23:16>(v5534)
  t549 = extract<15:8>(v5534)
  t550 = extract<63:56>(v5707)
  t551 = extract<55:48>(v5707)
  t552 = extract<47:40>(v5707)
  t553 = extract<39:32>(v5707)
  t554 = extract<31:24>(v5707)
  t555 = extract<23:16>(v5707)
  t556 = extract<15:8>(v5707)
  t557 = extract<63:56>(v5750)
  t558 = extract<55:48>(v5750)
  t559 = extract<47:40>(v5750)
  t560 = extract<39:32>(v5750)
  t561 = extract<31:24>(v5750)
  t562 = extract<23:16>(v5750)
  t563 = extract<15:8>(v5750)
  t564 = extract<63:56>(v5965)
  t565 = extract<55:48>(v5965)
  t566 = extract<47:40>(v5965)
  t567 = extract<39:32>(v5965)
  t568 = extract<31:24>(v5965)
  t569 = extract<23:16>(v5965)
  t570 = extract<15:8>(v5965)
  t571 = extract<63:56>(v5992)
  t572 = extract<55:48>(v5992)
  t573 = extract<47:40>(v5992)
  t574 = extract<39:32>(v5992)
  t575 = extract<31:24>(v5992)
  t576 = extract<23:16>(v5992)
  t577 = extract<15:8>(v5992)
  t578 = extract<63:56>(v6005)
  t579 = extract<55:48>(v6005)
  t580 = extract<47:40>(v6005)
  t581 = extract<39:32>(v6005)
  t582 = extract<31:24>(v6005)
  t583 = extract<23:16>(v6005)
  t584 = extract<15:8>(v6005)
  t585 = extract<63:56>(v6018)
  t586 = extract<55:48>(v6018)
  t587 = extract<47:40>(v6018)
  t588 = extract<39:32>(v6018)
  t589 = extract<31:24>(v6018)
  t590 = extract<23:16>(v6018)
  t591 = extract<15:8>(v6018)
  t592 = extract<63:56>(v6044)
  t593 = extract<55:48>(v6044)
  t594 = extract<47:40>(v6044)
  t595 = extract<39:32>(v6044)
  t596 = extract<31:24>(v6044)
  t597 = extract<23:16>(v6044)
  t598 = extract<15:8>(v6044)
  t599 = (v6057 - v6068)
  t600 = (v6057 - v6082)
  t601 = extract<63:56>(v6101)
  t602 = extract<55:48>(v6101)
  t603 = extract<47:40>(v6101)
  t604 = extract<39:32>(v6101)
  t605 = extract<31:24>(v6101)
  t606 = extract<23:16>(v6101)
  t607 = extract<15:8>(v6101)
  t608 = extract<63:56>(v6141)
  t609 = extract<55:48>(v6141)
  t610 = extract<47:40>(v6141)
  t611 = extract<39:32>(v6141)
  t612 = extract<31:24>(v6141)
  t613 = extract<23:16>(v6141)
  t614 = extract<15:8>(v6141)
  t615 = extract<63:56>(v6187)
  t616 = extract<55:48>(v6187)
  t617 = extract<47:40>(v6187)
  t618 = extract<39:32>(v6187)
  t619 = extract<31:24>(v6187)
  t620 = extract<23:16>(v6187)
  t621 = extract<15:8>(v6187)
  t622 = extract<63:56>(v6213)
  t623 = extract<55:48>(v6213)
  t624 = extract<47:40>(v6213)
  t625 = extract<39:32>(v6213)
  t626 = extract<31:24>(v6213)
  t627 = extract<23:16>(v6213)
  t628 = extract<15:8>(v6213)
  t629 = extract<63:56>(v6239)
  t630 = extract<55:48>(v6239)
  t631 = extract<47:40>(v6239)
  t632 = extract<39:32>(v6239)
  t633 = extract<31:24>(v6239)
  t634 = extract<23:16>(v6239)
  t635 = extract<15:8>(v6239)
  t636 = extract<31:0>(v5534)
  t637 = extract<63:56>(v6057)
  t638 = extract<55:48>(v6057)
  t639 = extract<47:40>(v6057)
  t640 = extract<39:32>(v6057)
  t641 = extract<31:24>(v6057)
  t642 = extract<23:16>(v6057)
  t643 = extract<15:8>(v6057)
  t644 = extract<63:56>(v6358)
  t645 = extract<55:48>(v6358)
  t646 = extract<47:40>(v6358)
  t647 = extract<39:32>(v6358)
  t648 = extract<31:24>(v6358)
  t649 = extract<23:16>(v6358)
  t650 = extract<15:8>(v6358)
  t651 = extract<7:0>(v5534)
  t652 = extract<63:56>(v8877)
  t653 = extract<55:48>(v8877)
  t654 = extract<47:40>(v8877)
  t655 = extract<39:32>(v8877)
  t656 = extract<31:24>(v8877)
  t657 = extract<23:16>(v8877)
  t658 = extract<15:8>(v8877)
  t659 = extract<63:56>(v8693)
  t660 = extract<55:48>(v8693)
  t661 = extract<47:40>(v8693)
  t662 = extract<39:32>(v8693)
  t663 = extract<31:24>(v8693)
  t664 = extract<23:16>(v8693)
  t665 = extract<15:8>(v8693)
  t666 = extract<63:56>(v9254)
  t667 = extract<55:48>(v9254)
  t668 = extract<47:40>(v9254)
  t669 = extract<39:32>(v9254)
  t670 = extract<31:24>(v9254)
  t671 = extract<23:16>(v9254)
  t672 = extract<15:8>(v9254)
  t673 = extract<63:56>(v9325)
  t674 = extract<55:48>(v9325)
  t675 = extract<47:40>(v9325)
  t676 = extract<39:32>(v9325)
  t677 = extract<31:24>(v9325)
  t678 = extract<23:16>(v9325)
  t679 = extract<15:8>(v9325)
  t680 = extract<63:56>(v9619)
  t681 = extract<55:48>(v9619)
  t682 = extract<47:40>(v9619)
  t683 = extract<39:32>(v9619)
  t684 = extract<31:24>(v9619)
  t685 = extract<23:16>(v9619)
  t686 = extract<15:8>(v9619)
  t687 = extract<63:56>(v9646)
  t688 = extract<55:48>(v9646)
  t689 = extract<47:40>(v9646)
  t690 = extract<39:32>(v9646)
  t691 = extract<31:24>(v9646)
  t692 = extract<23:16>(v9646)
  t693 = extract<15:8>(v9646)
  t694 = extract<63:56>(v9665)
  t695 = extract<55:48>(v9665)
  t696 = extract<47:40>(v9665)
  t697 = extract<39:32>(v9665)
  t698 = extract<31:24>(v9665)
  t699 = extract<23:16>(v9665)
  t700 = extract<15:8>(v9665)
  t701 = extract<31:0>(v10442)
  t702 = ((((~(v6093) & ~(v6097)) == 1) ? 0x1 : 0x0) & v6289)
  t703 = zext<?>(v10479)
  t704 = extract<63:56>(v10481)
  t705 = extract<55:48>(v10481)
  t706 = extract<47:40>(v10481)
  t707 = extract<39:32>(v10481)
  t708 = extract<31:24>(v10480)
  t709 = extract<23:16>(v10480)
  t710 = extract<15:8>(v10480)
  t711 = extract<63:56>(v11481)
  t712 = extract<55:48>(v11481)
  t713 = extract<47:40>(v11481)
  t714 = extract<39:32>(v11481)
  t715 = extract<31:24>(v11481)
  t716 = extract<23:16>(v11481)
  t717 = extract<15:8>(v11481)
  t718 = (0x1 | (0x1 | ((v6072 == 1) ? 0x1 : 0x0)))
  t719 = zext<?>(v11555)
  t720 = (0x1 | ((v6072 == 1) ? 0x1 : 0x0))
  t721 = zext<?>(v11559)
  t722 = (v11560 & v11556)
  t723 = extract<63:56>(v11564)
  t724 = extract<55:48>(v11564)
  t725 = extract<47:40>(v11564)
  t726 = extract<39:32>(v11564)
  t727 = extract<31:24>(v11563)
  t728 = extract<23:16>(v11563)
  t729 = extract<15:8>(v11563)
  t730 = extract<63:56>(v11586)
  t731 = extract<55:48>(v11586)
  t732 = extract<47:40>(v11586)
  t733 = extract<39:32>(v11586)
  t734 = (v10480 | 0x1)
  t735 = (v11666 & v11563)
  t736 = extract<63:56>(v11693)
  t737 = extract<55:48>(v11693)
  t738 = extract<47:40>(v11693)
  t739 = extract<39:32>(v11693)
  t740 = extract<31:24>(v11693)
  t741 = extract<23:16>(v11693)
  t742 = extract<15:8>(v11693)
  t743 = extract<63:56>(v11857)
  t744 = extract<55:48>(v11857)
  t745 = extract<47:40>(v11857)
  t746 = extract<39:32>(v11857)
  t747 = extract<31:24>(v11857)
  t748 = extract<23:16>(v11857)
  t749 = extract<15:8>(v11857)
  t750 = extract<63:56>(v11853)
  t751 = extract<55:48>(v11853)
  t752 = extract<47:40>(v11853)
  t753 = extract<39:32>(v11853)
  t754 = extract<31:24>(v11853)
  t755 = extract<23:16>(v11853)
  t756 = extract<15:8>(v11853)
  t757 = extract<63:56>(v12144)
  t758 = extract<55:48>(v12144)
  t759 = extract<47:40>(v12144)
  t760 = extract<39:32>(v12144)
  t761 = extract<31:24>(v12144)
  t762 = extract<23:16>(v12144)
  t763 = extract<15:8>(v12144)
  t764 = extract<63:56>(v12761)
  t765 = extract<55:48>(v12761)
  t766 = extract<47:40>(v12761)
  t767 = extract<39:32>(v12761)
  t768 = extract<31:24>(v12761)
  t769 = extract<23:16>(v12761)
  t770 = extract<15:8>(v12761)
  t771 = (0x400 & extract<31:0>(v12984))
  t772 = (v12986 + v12986)
  t773 = extract<31:0>((v12980 + v12984))
  t774 = extract<31:24>((v12980 + v12984))
  t775 = extract<23:16>((v12980 + v12984))
  t776 = extract<15:8>((v12980 + v12984))
  t777 = (v13003 - v12994)
  t778 = extract<63:56>(v13018)
  t779 = extract<55:48>(v13018)
  t780 = extract<47:40>(v13018)
  t781 = extract<39:32>(v13018)
  t782 = extract<31:24>(v13017)
  t783 = extract<23:16>(v13017)
  t784 = extract<15:8>(v13017)
  t785 = (0xc00000 & extract<31:0>(v13050))
  t786 = extract<31:0>(v12984)
  t787 = (v13065 & 0xffffff)
  t788 = (v13003 & 0xffffff)
  t789 = (v13017 & 0xffffff)
  t790 = extract<31:0>((v13105 + v13096))
  t791 = (extract<31:0>(v13096) & 0xffffff)
  t792 = (v13070 - v13078)
  t793 = (v13086 - v13078)
  t794 = (v13112 + extract<31:0>(v13138))
  t795 = (v13157 & 0xffffff)
  t796 = (v13157 - v13057)
  t797 = (v13178 - extract<31:0>(v13155))
  t798 = (0xffffff & v13187)
  t799 = extract<31:24>(v13196)
  t800 = extract<23:16>(v13196)
  t801 = extract<15:8>(v13196)
  t802 = (v13115 - v13170)
  t803 = extract<63:56>(v13285)
  t804 = extract<55:48>(v13285)
  t805 = extract<47:40>(v13285)
  t806 = extract<39:32>(v13285)
  t807 = extract<31:24>(v13285)
  t808 = extract<23:16>(v13285)
  t809 = extract<15:8>(v13285)
  t810 = (0x600000 + extract<31:0>(v13138))
  t811 = (v13302 & 0xffffff)
  t812 = (extract<31:0>(v13325) & extract<31:0>(v13138))
  t813 = (v13327 | extract<31:0>(v13283))
  t814 = (v13196 - v13170)
  t815 = (v13057 + extract<31:0>(v13155))
  t816 = -(v13360)
  t817 = (v13369 & 0xffffff)
  t818 = (extract<31:0>(v13392) & extract<31:0>(v13155))
  t819 = (v13394 | extract<31:0>(v13358))
  t820 = extract<31:0>(v13252)
  t821 = (v13418 + v13335)
  t822 = (v13427 - v13402)
  t823 = extract<63:56>(v13488)
  t824 = extract<55:48>(v13488)
  t825 = extract<47:40>(v13488)
  t826 = extract<39:32>(v13488)
  t827 = extract<31:24>(v13488)
  t828 = extract<23:16>(v13488)
  t829 = extract<15:8>(v13488)
  t830 = (0x60000 & extract<31:0>(v13518))
  t831 = (v13003 & 0x1fffffff)
  t832 = (v13017 & 0x1fffffff)
  t833 = (0x30000 + extract<31:0>(v13590))
  t834 = (0x400 - v13546)
  t835 = (v13556 - v13546)
  t836 = (v13597 + extract<31:0>(v13623))
  t837 = (v13642 & 0x1fffffff)
  t838 = (v13642 - v13525)
  t839 = (v13661 - extract<31:0>(v13640))
  t840 = (0x1fffffff & v13670)
  t841 = (0x30000 - v13653)
  t842 = (extract<31:0>(v13590) + extract<31:0>(v13623))
  t843 = (v13750 & 0x1fffffff)
  t844 = (v13679 - v13653)
  t845 = extract<63:56>(v13792)
  t846 = extract<55:48>(v13792)
  t847 = extract<47:40>(v13792)
  t848 = extract<39:32>(v13792)
  t849 = extract<31:24>(v13792)
  t850 = extract<23:16>(v13792)
  t851 = extract<15:8>(v13792)
  t852 = extract<63:56>(v13805)
  t853 = extract<55:48>(v13805)
  t854 = extract<47:40>(v13805)
  t855 = extract<39:32>(v13805)
  t856 = extract<31:24>(v13805)
  t857 = extract<23:16>(v13805)
  t858 = extract<15:8>(v13805)
  t859 = extract<63:56>(v13818)
  t860 = extract<55:48>(v13818)
  t861 = extract<47:40>(v13818)
  t862 = extract<39:32>(v13818)
  t863 = extract<31:24>(v13818)
  t864 = extract<23:16>(v13818)
  t865 = extract<15:8>(v13818)
  t866 = extract<63:56>(v12972)
  t867 = extract<55:48>(v12972)
  t868 = extract<47:40>(v12972)
  t869 = extract<39:32>(v12972)
  t870 = extract<31:24>(v12972)
  t871 = extract<23:16>(v12972)
  t872 = extract<15:8>(v12972)
  t873 = (v13525 + extract<31:0>(v13640))
  t874 = -(v13844)
  t875 = (v13853 & 0x1fffffff)
  t876 = ((extract<7:0>(v13893) + (((((~(v13615) & ~(v13619)) == 1) ? 0x1 : 0x0) & ((v13764 == 1) ? 0x1 : 0x0)) | (((~(v13742) & ~(v13746)) == 1) ? 0x1 : 0x0))) - (((((~(v13634) & ~(v13638)) == 1) ? 0x1 : 0x0) & ((v13867 == 1) ? 0x1 : 0x0)) | (((~(v13784) & ~(v13788)) == 1) ? 0x1 : 0x0)))
  t877 = zext<?>(v13926)
  t878 = extract<63:56>(v13937)
  t879 = extract<55:48>(v13937)
  t880 = extract<47:40>(v13937)
  t881 = extract<39:32>(v13937)
  t882 = extract<31:24>(v13937)
  t883 = extract<23:16>(v13937)
  t884 = extract<15:8>(v13937)
  t885 = extract<63:56>(v13977)
  t886 = extract<55:48>(v13977)
  t887 = extract<47:40>(v13977)
  t888 = extract<39:32>(v13977)
  t889 = extract<31:24>(v13977)
  t890 = extract<23:16>(v13977)
  t891 = extract<15:8>(v13977)
  t892 = extract<63:56>(v14105)
  t893 = extract<55:48>(v14105)
  t894 = extract<47:40>(v14105)
  t895 = extract<39:32>(v14105)
  t896 = extract<31:24>(v14105)
  t897 = extract<23:16>(v14105)
  t898 = extract<15:8>(v14105)
  t899 = (v11563 & v10480)
  t900 = extract<63:56>(v14125)
  t901 = extract<55:48>(v14125)
  t902 = extract<47:40>(v14125)
  t903 = extract<39:32>(v14125)
  t904 = extract<31:24>(v14124)
  t905 = extract<23:16>(v14124)
  t906 = extract<15:8>(v14124)
  t907 = extract<63:56>(v14244)
  t908 = extract<55:48>(v14244)
  t909 = extract<47:40>(v14244)
  t910 = extract<39:32>(v14244)
  t911 = extract<31:24>(v14244)
  t912 = extract<23:16>(v14244)
  t913 = extract<15:8>(v14244)
  t914 = extract<63:56>(v14440)
  t915 = extract<55:48>(v14440)
  t916 = extract<47:40>(v14440)
  t917 = extract<39:32>(v14440)
  t918 = extract<31:24>(v14440)
  t919 = extract<23:16>(v14440)
  t920 = extract<15:8>(v14440)
  t921 = extract<63:56>(v14486)
  t922 = extract<55:48>(v14486)
  t923 = extract<47:40>(v14486)
  t924 = extract<39:32>(v14486)
  t925 = extract<31:24>(v14486)
  t926 = extract<23:16>(v14486)
  t927 = extract<15:8>(v14486)
  t928 = extract<63:56>(v14543)
  t929 = extract<55:48>(v14543)
  t930 = extract<47:40>(v14543)
  t931 = extract<39:32>(v14543)
  t932 = extract<31:24>(v14543)
  t933 = extract<23:16>(v14543)
  t934 = extract<15:8>(v14543)
  t935 = extract<63:56>(v14655)
  t936 = extract<55:48>(v14655)
  t937 = extract<47:40>(v14655)
  t938 = extract<39:32>(v14655)
  t939 = extract<31:24>(v14655)
  t940 = extract<23:16>(v14655)
  t941 = extract<15:8>(v14655)
  t942 = extract<63:56>(v14826)
  t943 = extract<55:48>(v14826)
  t944 = extract<47:40>(v14826)
  t945 = extract<39:32>(v14826)
  t946 = extract<31:24>(v14826)
  t947 = extract<23:16>(v14826)
  t948 = extract<15:8>(v14826)
  t949 = extract<63:56>(v14830)
  t950 = extract<55:48>(v14830)
  t951 = extract<47:40>(v14830)
  t952 = extract<39:32>(v14830)
  t953 = extract<31:24>(v14830)
  t954 = extract<23:16>(v14830)
  t955 = extract<15:8>(v14830)
  t956 = extract<63:56>(v14840)
  t957 = extract<55:48>(v14840)
  t958 = extract<47:40>(v14840)
  t959 = extract<39:32>(v14840)
  t960 = extract<31:24>(v14840)
  t961 = extract<23:16>(v14840)
  t962 = extract<15:8>(v14840)
  t963 = extract<63:56>(v14846)
  t964 = extract<55:48>(v14846)
  t965 = extract<47:40>(v14846)
  t966 = extract<39:32>(v14846)
  t967 = extract<31:24>(v14846)
  t968 = extract<23:16>(v14846)
  t969 = extract<15:8>(v14846)
  t970 = extract<63:56>(v14804)
  t971 = extract<55:48>(v14804)
  t972 = extract<47:40>(v14804)
  t973 = extract<39:32>(v14804)
  t974 = extract<31:24>(v14804)
  t975 = extract<23:16>(v14804)
  t976 = extract<15:8>(v14804)
  t977 = extract<63:56>(v14838)
  t978 = extract<55:48>(v14838)
  t979 = extract<47:40>(v14838)
  t980 = extract<39:32>(v14838)
  t981 = extract<31:24>(v14838)
  t982 = extract<23:16>(v14838)
  t983 = extract<15:8>(v14838)
  t984 = extract<7:0>(v15060)
  t985 = (0x2 * extract<7:0>(v15060))
  t986 = (0x3 * extract<7:0>(v15060))
  t987 = (0x4 * extract<7:0>(v15060))
  t988 = (0x5 * extract<7:0>(v15060))
  t989 = (0x6 * extract<7:0>(v15060))
  t990 = (0x7 * extract<7:0>(v15060))
  t991 = (0x8 * extract<7:0>(v15060))
  t992 = (0x9 * extract<7:0>(v15060))
  t993 = (0xa * extract<7:0>(v15060))
  t994 = (0xb * extract<7:0>(v15060))
  t995 = (0xc * extract<7:0>(v15060))
  t996 = (0xd * extract<7:0>(v15060))
  t997 = (0xe * extract<7:0>(v15060))
  t998 = (0xf * extract<7:0>(v15060))
  t999 = (0x10 * extract<7:0>(v15060))
  t1000 = (0x11 * extract<7:0>(v15060))
  t1001 = (0x12 * extract<7:0>(v15060))
  t1002 = (0x13 * extract<7:0>(v15060))
  t1003 = (0x14 * extract<7:0>(v15060))
  t1004 = (0x15 * extract<7:0>(v15060))
  t1005 = (0x16 * extract<7:0>(v15060))
  t1006 = (0x17 * extract<7:0>(v15060))
  t1007 = (0x18 * extract<7:0>(v15060))
  t1008 = (0x19 * extract<7:0>(v15060))
  t1009 = (0x1a * extract<7:0>(v15060))
  t1010 = (0x1b * extract<7:0>(v15060))
  t1011 = (0x1c * extract<7:0>(v15060))
  t1012 = (0x1d * extract<7:0>(v15060))
  t1013 = (0x1e * extract<7:0>(v15060))
  t1014 = (0x1f * extract<7:0>(v15060))
  t1015 = (0x20 * extract<7:0>(v15060))
  t1016 = (0x21 * extract<7:0>(v15060))
  t1017 = (0x22 * extract<7:0>(v15060))
  t1018 = (0x23 * extract<7:0>(v15060))
  t1019 = (0x24 * extract<7:0>(v15060))
  t1020 = (0x25 * extract<7:0>(v15060))
  t1021 = (0x26 * extract<7:0>(v15060))
  t1022 = (0x27 * extract<7:0>(v15060))
  t1023 = (0x28 * extract<7:0>(v15060))
  t1024 = (0x29 * extract<7:0>(v15060))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18166a2e0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807b8637: mov rbp, rsp
    rbp = v2770;

    // 0x1807b8641: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1807b864d: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1807b8655: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1807b868e: mov rsi, rcx
    rsi = v2838;

    // 0x1807b8691: mov r9, rcx
    r9 = v2838;

    // 0x1807b8694: xor rsi, r10
    rsi = v2840;

    // 0x1807b869b: mov rcx, rsi
    rcx = v2853;

    // 0x1807b86a2: mov r8, rsi
    r8 = v2853;

    // 0x1807b86b6: mov r10, r8
    r10 = v2897;

    // 0x1807b86c3: mov r8, r9
    r8 = v2844;

    // 0x1807b86c6: mov r11, r9
    r11 = v2844;

    // 0x1807b86c9: xor r8, rsi
    r8 = v2903;

    // 0x1807b86d0: mov rcx, r8
    rcx = v2916;

    // 0x1807b86d7: mov r9, r8
    r9 = v2916;

    // 0x1807b86eb: mov r13, r10
    r13 = v2901;

    // 0x1807b8714: mov r8, r11
    r8 = v2907;

    // 0x1807b871e: xor r8, rsi
    r8 = v3004;

    // 0x1807b8725: mov rcx, r8
    rcx = v3026;

    // 0x1807b872c: mov r10, r8
    r10 = v3026;

    // 0x1807b8777: mov r8, r11
    r8 = v2907;

    // 0x1807b877a: xor r8, rsi
    r8 = v3134;

    // 0x1807b8781: mov rcx, r8
    rcx = v3145;

    // 0x1807b8788: mov r10, r8
    r10 = v3145;

    // 0x1807b87c3: imul rcx, rdi
    rcx = v2882;

    // 0x1807b881b: imul rdx, rsi
    rdx = v3329;

    // 0x1807b883a: mov rsi, r14
    rsi = v2807;

    // 0x1807b884a: mov rdx, rcx
    rdx = v3391;

    // 0x1807b884d: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1807b885c: mov rax, r9
    rax = v3401;

    // 0x1807b885f: xor rax, r8
    rax = t1;

    // 0x1807b8862: imul rax, r8
    rax = t2;

    // 0x1807b8866: mov rcx, rax
    rcx = v3414;

    // 0x1807b8869: shr rcx, 0x3c
    rcx = t3;

    // 0x1807b886d: mov rdi, rax
    rdi = v3414;

    // 0x1807b8870: shr rdi, 0x20
    rdi = t4;

    // 0x1807b8874: shr rdi, cl
    rdi = t5;

    // 0x1807b8877: xor rdi, rax
    rdi = t6;

    // 0x1807b8884: mov rbx, r9
    rbx = v3401;

    // 0x1807b8887: xor rbx, rax
    rbx = t7;

    // 0x1807b888a: imul rbx, rax
    rbx = t8;

    // 0x1807b888e: mov rcx, rbx
    rcx = v3461;

    // 0x1807b8891: shr rcx, 0x3c
    rcx = t9;

    // 0x1807b8895: mov r10, rbx
    r10 = v3461;

    // 0x1807b8898: shr r10, 0x20
    r10 = t10;

    // 0x1807b889c: shr r10, cl
    r10 = t11;

    // 0x1807b889f: imul rdi, r8
    rdi = t12;

    // 0x1807b88a3: xor r10, rbx
    r10 = t13;

    // 0x1807b88a6: imul r10, rax
    r10 = t14;

    // 0x1807b88aa: xor r10, rdi
    r10 = t15;

    // 0x1807b88b7: mov r8, r9
    r8 = v3401;

    // 0x1807b88ba: xor r8, rax
    r8 = t16;

    // 0x1807b88bd: imul r8, rax
    r8 = t17;

    // 0x1807b88c1: mov rcx, r8
    rcx = v3523;

    // 0x1807b88c4: shr rcx, 0x3c
    rcx = t18;

    // 0x1807b88c8: mov rbx, r8
    rbx = v3523;

    // 0x1807b88cb: shr rbx, 0x20
    rbx = t19;

    // 0x1807b88cf: shr rbx, cl
    rbx = t20;

    // 0x1807b88dc: xor rcx, r10
    rcx = t21;

    // 0x1807b88df: xor rbx, r8
    rbx = t22;

    // 0x1807b88e2: imul rbx, rax
    rbx = t23;

    // 0x1807b88f2: xor rbx, rdi
    rbx = t24;

    // 0x1807b88ff: xor rax, rbx
    rax = t25;

    // 0x1807b8904: or rax, rcx
    rax = t26;

    // 0x1807b8907: sete bl
    rbx = t27;

    // 0x1807b8914: mov r8, r9
    r8 = v3401;

    // 0x1807b8917: xor r8, rax
    r8 = t28;

    // 0x1807b891a: imul r8, rax
    r8 = t29;

    // 0x1807b891e: mov rcx, r8
    rcx = v3633;

    // 0x1807b8921: shr rcx, 0x3c
    rcx = t30;

    // 0x1807b8925: mov r10, r8
    r10 = v3633;

    // 0x1807b8928: shr r10, 0x20
    r10 = t31;

    // 0x1807b892c: shr r10, cl
    r10 = t32;

    // 0x1807b892f: xor r10, r8
    r10 = t33;

    // 0x1807b8932: imul r10, rax
    r10 = t34;

    // 0x1807b8936: xor r10, rdi
    r10 = t35;

    // 0x1807b8949: sete r11b
    r11 = t36;

    // 0x1807b894d: and r11d, ebx
    r11 = t37;

    // 0x1807b895a: mov rax, r15
    rax = v2805;

    // 0x1807b895d: xor rax, r10
    rax = v3707;

    // 0x1807b8964: mov rcx, rax
    rcx = v3718;

    // 0x1807b896b: mov r8, rax
    r8 = v3718;

    // 0x1807b897f: mov r14, r15
    r14 = v2805;

    // 0x1807b8982: xor r14, rbx
    r14 = v3747;

    // 0x1807b8989: mov rcx, r14
    rcx = v3758;

    // 0x1807b8990: mov r13, r14
    r13 = v3758;

    // 0x1807b89c2: mov rbx, r15
    rbx = v2805;

    // 0x1807b89c5: xor rbx, r10
    rbx = v3825;

    // 0x1807b89cc: mov rcx, rbx
    rcx = v3836;

    // 0x1807b89d3: mov r14, rbx
    r14 = v3836;

    // 0x1807b8a05: xor r15, rax
    r15 = v3910;

    // 0x1807b8a0c: mov rcx, r15
    rcx = v3919;

    // 0x1807b8a13: mov r10, r15
    r10 = v3919;

    // 0x1807b8a43: mov r12, qword ptr [r12 + 0xb8]
    r12 = v2054;

    // 0x1807b8a55: mov r13, r12
    r13 = v4006;

    // 0x1807b8a58: xor r13, r10
    r13 = t38;

    // 0x1807b8a5b: imul r13, r10
    r13 = t39;

    // 0x1807b8a5f: mov rcx, r13
    rcx = v4019;

    // 0x1807b8a62: shr rcx, 0x3c
    rcx = t40;

    // 0x1807b8a66: mov r14, r13
    r14 = v4019;

    // 0x1807b8a69: shr r14, 0x20
    r14 = t41;

    // 0x1807b8a6d: shr r14, cl
    r14 = t42;

    // 0x1807b8a7a: mov r15, r12
    r15 = v4006;

    // 0x1807b8a7d: xor r15, rdx
    r15 = t43;

    // 0x1807b8a80: imul r15, rdx
    r15 = t44;

    // 0x1807b8a84: mov rcx, r15
    rcx = v4059;

    // 0x1807b8a87: shr rcx, 0x3c
    rcx = t45;

    // 0x1807b8a8b: mov rax, r15
    rax = v4059;

    // 0x1807b8a8e: shr rax, 0x20
    rax = t46;

    // 0x1807b8a92: shr rax, cl
    rax = t47;

    // 0x1807b8a95: xor r14, r13
    r14 = t48;

    // 0x1807b8a98: imul r14, r10
    r14 = t49;

    // 0x1807b8a9c: xor rax, r15
    rax = t50;

    // 0x1807b8a9f: imul rax, rdx
    rax = t51;

    // 0x1807b8aa3: xor rax, r14
    rax = t52;

    // 0x1807b8aa6: mov rdx, r12
    rdx = v4006;

    // 0x1807b8ab3: xor rdx, rbx
    rdx = t53;

    // 0x1807b8ab6: imul rdx, rbx
    rdx = t54;

    // 0x1807b8aba: mov rcx, rdx
    rcx = v4128;

    // 0x1807b8abd: shr rcx, 0x3c
    rcx = t55;

    // 0x1807b8ac1: mov r10, rdx
    r10 = v4128;

    // 0x1807b8ac4: shr r10, 0x20
    r10 = t56;

    // 0x1807b8ac8: shr r10, cl
    r10 = t57;

    // 0x1807b8ad5: xor rcx, rax
    rcx = t58;

    // 0x1807b8ad8: xor r10, rdx
    r10 = t59;

    // 0x1807b8adb: imul r10, rbx
    r10 = t60;

    // 0x1807b8adf: xor r10, r14
    r10 = t61;

    // 0x1807b8af3: xor rax, r10
    rax = t62;

    // 0x1807b8af6: mov r13, rsi
    r13 = v3387;

    // 0x1807b8b03: or rax, rcx
    rax = t63;

    // 0x1807b8b06: sete al
    rax = t64;

    // 0x1807b8b13: mov r10, r12
    r10 = v4006;

    // 0x1807b8b16: xor r10, rdx
    r10 = t65;

    // 0x1807b8b19: imul r10, rdx
    r10 = t66;

    // 0x1807b8b1d: mov rcx, r10
    rcx = v4239;

    // 0x1807b8b20: shr rcx, 0x3c
    rcx = t67;

    // 0x1807b8b24: mov r15, r10
    r15 = v4239;

    // 0x1807b8b27: shr r15, 0x20
    r15 = t68;

    // 0x1807b8b2b: shr r15, cl
    r15 = t69;

    // 0x1807b8b2e: xor r15, r10
    r15 = t70;

    // 0x1807b8b31: imul r15, rdx
    r15 = t71;

    // 0x1807b8b35: and al, bl
    rax = t72;

    // 0x1807b8b37: xor r15, r14
    r15 = t73;

    // 0x1807b8b4c: sete cl
    rcx = t74;

    // 0x1807b8b6b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3101;

    // 0x1807b8b6f: or rsi, r8
    rsi = v4353;

    // 0x1807b8b72: mov rax, qword ptr [rbp - 0x40]
    rax = v2989;

    // 0x1807b8b76: or rax, qword ptr [rbp - 0x30]
    rax = v3209;

    // 0x1807b8b7d: or rdx, rcx
    rdx = v4378;

    // 0x1807b8b84: or rsi, rdx
    rsi = v4380;

    // 0x1807b8b87: or rsi, rax
    rsi = v4398;

    // 0x1807b8b94: imul rax, rsi
    rax = v4412;

    // 0x1807b8ba5: mov r8, rcx
    r8 = v4420;

    // 0x1807b8bb2: xor r9, rax
    r9 = t75;

    // 0x1807b8bb5: imul r9, rax
    r9 = t76;

    // 0x1807b8bb9: mov rcx, r9
    rcx = v4439;

    // 0x1807b8bbc: shr rcx, 0x3c
    rcx = t77;

    // 0x1807b8bc0: mov rdx, r9
    rdx = v4439;

    // 0x1807b8bc3: shr rdx, 0x20
    rdx = t78;

    // 0x1807b8bc7: shr rdx, cl
    rdx = t79;

    // 0x1807b8bca: xor rdx, r9
    rdx = t80;

    // 0x1807b8bcd: imul rdx, rax
    rdx = t81;

    // 0x1807b8bd1: xor rdx, rdi
    rdx = t82;

    // 0x1807b8bde: add rax, rdx
    rax = t83;

    // 0x1807b8be1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x1807b8be5: imul r8, qword ptr [rbx + 0x178]
    r8 = v2057;

    // 0x1807b8c02: imul rcx, r11
    rcx = t84;

    // 0x1807b8c06: add rcx, qword ptr [rbx + 0x50]
    rcx = t85;

    // 0x1807b8c0e: imul rax, r11
    rax = t86;

    // 0x1807b8c1e: mov r11, r13
    r11 = v4204;

    // 0x1807b8c35: mov r8, r12
    r8 = v4006;

    // 0x1807b8c38: xor r8, rdi
    r8 = t87;

    // 0x1807b8c3b: imul r8, rdi
    r8 = t88;

    // 0x1807b8c3f: mov rcx, r8
    rcx = v4596;

    // 0x1807b8c42: shr rcx, 0x3c
    rcx = t89;

    // 0x1807b8c46: mov rsi, r8
    rsi = v4596;

    // 0x1807b8c49: shr rsi, 0x20
    rsi = t90;

    // 0x1807b8c4d: shr rsi, cl
    rsi = t91;

    // 0x1807b8c5a: mov r10, r12
    r10 = v4006;

    // 0x1807b8c5d: xor r10, r9
    r10 = t92;

    // 0x1807b8c60: imul r10, r9
    r10 = t93;

    // 0x1807b8c64: mov rcx, r10
    rcx = v4636;

    // 0x1807b8c67: shr rcx, 0x3c
    rcx = t94;

    // 0x1807b8c6b: mov r15, r10
    r15 = v4636;

    // 0x1807b8c6e: shr r15, 0x20
    r15 = t95;

    // 0x1807b8c72: shr r15, cl
    r15 = t96;

    // 0x1807b8c75: xor rsi, r8
    rsi = t97;

    // 0x1807b8c78: imul rsi, rdi
    rsi = t98;

    // 0x1807b8c7c: xor r15, r10
    r15 = t99;

    // 0x1807b8c7f: imul r15, r9
    r15 = t100;

    // 0x1807b8c83: xor r15, rsi
    r15 = t101;

    // 0x1807b8c90: xor rdi, r15
    rdi = t102;

    // 0x1807b8c9d: mov r9, r12
    r9 = v4006;

    // 0x1807b8ca0: xor r9, r8
    r9 = t103;

    // 0x1807b8ca3: imul r9, r8
    r9 = t104;

    // 0x1807b8ca7: mov rcx, r9
    rcx = v4714;

    // 0x1807b8caa: shr rcx, 0x3c
    rcx = t105;

    // 0x1807b8cae: mov r10, r9
    r10 = v4714;

    // 0x1807b8cb1: shr r10, 0x20
    r10 = t106;

    // 0x1807b8cb5: shr r10, cl
    r10 = t107;

    // 0x1807b8cb8: xor r10, r9
    r10 = t108;

    // 0x1807b8cbb: imul r10, r8
    r10 = t109;

    // 0x1807b8cbf: xor r10, rsi
    r10 = t110;

    // 0x1807b8ccc: xor rcx, r10
    rcx = t111;

    // 0x1807b8ce3: mov r9, r10
    r9 = v4790;

    // 0x1807b8ce6: sub r9, rax
    r9 = t112;

    // 0x1807b8ce9: imul r9, r8
    r9 = v4794;

    // 0x1807b8ced: or rcx, rdi
    rcx = t113;

    // 0x1807b8cf0: sete dil
    rdi = t114;

    // 0x1807b8cfe: mov r14, r12
    r14 = v4006;

    // 0x1807b8d01: xor r14, r15
    r14 = t115;

    // 0x1807b8d04: imul r14, r15
    r14 = t116;

    // 0x1807b8d08: mov rcx, r14
    rcx = v4826;

    // 0x1807b8d0b: shr rcx, 0x3c
    rcx = t117;

    // 0x1807b8d0f: mov r13, r14
    r13 = v4826;

    // 0x1807b8d12: shr r13, 0x20
    r13 = t118;

    // 0x1807b8d16: shr r13, cl
    r13 = t119;

    // 0x1807b8d19: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x1807b8d20: mov r8, qword ptr [rbx + 0x78]
    r8 = v2048;

    // 0x1807b8d24: mov r11, qword ptr [rbx + 0x80]
    r11 = v2049;

    // 0x1807b8d39: mov r11, qword ptr [rbp - 0x10]
    r11 = v3572;

    // 0x1807b8d3d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3359;

    // 0x1807b8d45: xor r13, r14
    r13 = t120;

    // 0x1807b8d48: imul r13, r15
    r13 = t121;

    // 0x1807b8d4c: and dl, dil
    rdx = t122;

    // 0x1807b8d4f: xor r13, rsi
    r13 = t123;

    // 0x1807b8d62: sete r14b
    r14 = t124;

    // 0x1807b8d66: movzx ecx, dl
    rcx = t125;

    // 0x1807b8d69: and r14d, ecx
    r14 = t126;

    // 0x1807b8d76: mov r11, r12
    r11 = v4006;

    // 0x1807b8d79: xor r11, rdx
    r11 = t127;

    // 0x1807b8d7c: imul r11, rdx
    r11 = t128;

    // 0x1807b8d80: mov rcx, r11
    rcx = v4967;

    // 0x1807b8d83: shr rcx, 0x3c
    rcx = t129;

    // 0x1807b8d87: mov rdi, r11
    rdi = v4967;

    // 0x1807b8d8a: shr rdi, 0x20
    rdi = t130;

    // 0x1807b8d8e: shr rdi, cl
    rdi = t131;

    // 0x1807b8d91: xor rdi, r11
    rdi = t132;

    // 0x1807b8d94: imul rdi, rdx
    rdi = t133;

    // 0x1807b8d98: xor rdi, rsi
    rdi = t134;

    // 0x1807b8d9b: add r9, rax
    r9 = t135;

    // 0x1807b8d9e: mov rax, rdi
    rax = v5007;

    // 0x1807b8da1: sub rax, r9
    rax = t136;

    // 0x1807b8dae: add rdx, rax
    rdx = t137;

    // 0x1807b8db1: imul rdx, r14
    rdx = t138;

    // 0x1807b8db5: add rdx, r9
    rdx = t139;

    // 0x1807b8db8: mov rax, qword ptr [rbp - 0x60]
    rax = v4204;

    // 0x1807b8dcb: sub rsi, rdx
    rsi = t140;

    // 0x1807b8ddc: mov rax, qword ptr [rbp - 0x80]
    rax = v3975;

    // 0x1807b8dfd: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2907;

    // 0x1807b8e04: xor r11, rax
    r11 = v5133;

    // 0x1807b8e0b: mov rcx, r11
    rcx = v5144;

    // 0x1807b8e12: mov rbx, r11
    rbx = v5144;

    // 0x1807b8e37: sub rbx, rdx
    rbx = t141;

    // 0x1807b8e3a: sub rbx, rsi
    rbx = v5201;

    // 0x1807b8e47: xor r12, r15
    r12 = t142;

    // 0x1807b8e4a: imul r12, r15
    r12 = t143;

    // 0x1807b8e4e: mov rcx, r12
    rcx = v5226;

    // 0x1807b8e51: shr rcx, 0x3c
    rcx = t144;

    // 0x1807b8e55: mov r11, r12
    r11 = v5226;

    // 0x1807b8e58: shr r11, 0x20
    r11 = t145;

    // 0x1807b8e5c: shr r11, cl
    r11 = t146;

    // 0x1807b8e69: add rcx, rbx
    rcx = t147;

    // 0x1807b8e6c: xor r11, r12
    r11 = t148;

    // 0x1807b8e6f: imul r11, r15
    r11 = t149;

    // 0x1807b8e73: xor r11, qword ptr [rbp - 0x88]
    r11 = t150;

    // 0x1807b8e82: add rbx, rdx
    rbx = v5046;

    // 0x1807b8e85: mov r15, r11
    r15 = v5276;

    // 0x1807b8e88: sub r15, rdx
    r15 = t151;

    // 0x1807b8e8b: sub r15, rsi
    r15 = v5299;

    // 0x1807b8e8e: sub r15, rcx
    r15 = v5307;

    // 0x1807b8e91: sub r10, rbx
    r10 = t152;

    // 0x1807b8e9c: sub r15, r10
    r15 = v5315;

    // 0x1807b8ea9: add rsi, r15
    rsi = t153;

    // 0x1807b8eac: mov r13, qword ptr [rbp - 0x70]
    r13 = v4855;

    // 0x1807b8eb0: add rbx, r13
    rbx = t154;

    // 0x1807b8eb3: add rbx, r10
    rbx = v5357;

    // 0x1807b8ec0: add rdx, rbx
    rdx = t155;

    // 0x1807b8ec3: mov r15, qword ptr [rbp - 0x28]
    r15 = v4309;

    // 0x1807b8ecb: add rdx, rsi
    rdx = v5375;

    // 0x1807b8ed8: mov r10, qword ptr [rbp - 0x60]
    r10 = v4204;

    // 0x1807b8eec: or r10, qword ptr [rbp - 0x30]
    r10 = v4380;

    // 0x1807b8ef0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3572;

    // 0x1807b8ef4: sub r8, rbx
    r8 = t156;

    // 0x1807b8ef7: or r10, r9
    r10 = v5421;

    // 0x1807b8efa: imul r8, r10
    r8 = v5430;

    // 0x1807b8efe: add r8, rbx
    r8 = t157;

    // 0x1807b8f01: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1807b8f0e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4870;

    // 0x1807b8f12: sub rbx, rsi
    rbx = t158;

    // 0x1807b8f1f: add r8, rbx
    r8 = t159;

    // 0x1807b8f22: imul r8, r10
    r8 = v5493;

    // 0x1807b8f33: add r10, r8
    r10 = t160;

    // 0x1807b8f3e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4498;

    // 0x1807b8f54: add rsi, rdi
    rsi = t161;

    // 0x1807b8f61: mov r10, r13
    r10 = v5355;

    // 0x1807b8f67: mov r13, qword ptr [rbp - 0x18]
    r13 = v4772;

    // 0x1807b8f6b: imul r8, r13
    r8 = v5561;

    // 0x1807b8f7c: imul rdi, r14
    rdi = t162;

    // 0x1807b8f80: imul rsi, r14
    rsi = t163;

    // 0x1807b8f84: sub r11, rsi
    r11 = t164;

    // 0x1807b8f87: add rsi, r10
    rsi = t165;

    // 0x1807b8f8d: sub r10, rdi
    r10 = t166;

    // 0x1807b8f90: add rax, r10
    rax = t167;

    // 0x1807b8f97: sub r10, rax
    r10 = v5617;

    // 0x1807b8fa4: add rbx, r10
    rbx = t168;

    // 0x1807b8fa7: add rdi, r8
    rdi = t169;

    // 0x1807b8faa: add rdi, rax
    rdi = v5655;

    // 0x1807b8fb1: add rdi, rbx
    rdi = v5663;

    // 0x1807b8fbe: sub rax, rdi
    rax = t170;

    // 0x1807b8fcb: add r8, rdi
    r8 = t171;

    // 0x1807b8fd2: add r8, rax
    r8 = v5695;

    // 0x1807b8fe7: add rax, r11
    rax = t172;

    // 0x1807b8ff4: add rdi, rsi
    rdi = t173;

    // 0x1807b8ffb: add rdi, rax
    rdi = v5738;

    // 0x1807b9010: imul rdi, qword ptr [rbp - 0x90]
    rdi = t174;

    // 0x1807b9022: lea rax, [rdi + rsi]
    rax = t175;

    // 0x1807b9026: imul rax, r13
    rax = v5777;

    // 0x1807b902a: sub rdi, rax
    rdi = t176;

    // 0x1807b9037: add r8, rdi
    r8 = t177;

    // 0x1807b903a: imul r8, r14
    r8 = t178;

    // 0x1807b903e: sub rdi, r8
    rdi = t179;

    // 0x1807b904b: add r10, rdi
    r10 = t180;

    // 0x1807b9053: sub rdi, r10
    rdi = v5805;

    // 0x1807b9060: add r11, rdi
    r11 = t181;

    // 0x1807b9067: sub rdi, r11
    rdi = v5827;

    // 0x1807b906a: add rsi, rdi
    rsi = t182;

    // 0x1807b9071: sub rdi, rsi
    rdi = v5849;

    // 0x1807b907e: add rcx, rdi
    rcx = t183;

    // 0x1807b9085: add rax, qword ptr [rbp - 0x40]
    rax = t184;

    // 0x1807b9089: add rax, r8
    rax = t185;

    // 0x1807b908c: add rax, r10
    rax = v5899;

    // 0x1807b908f: add rax, r11
    rax = v5907;

    // 0x1807b9092: add rax, rsi
    rax = v5915;

    // 0x1807b9095: add rax, rcx
    rax = v5923;

    // 0x1807b90a2: add rcx, rax
    rcx = t186;

    // 0x1807b90a5: add rcx, rdx
    rcx = t187;

    // 0x1807b90af: pop rbp
    rbp = v2057;

    // 0x180d8228a: mov rbp, rsp
    rbp = v5970;

    // 0x180d82294: mov rax, qword ptr [r12]
    rax = v5389;

    // 0x180d8229f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d822ab: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d822b4: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180d822c0: mov rax, qword ptr [r12 + 0x78]
    rax = v5449;

    // 0x180d822c9: mov r8, qword ptr [r12 + 0x198]
    r8 = v5707;

    // 0x180d822db: xor rax, r8
    rax = t188;

    // 0x180d82301: seta dil
    rdi = t189;

    // 0x180d82305: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5515;

    // 0x180d8231e: xor rcx, r8
    rcx = t190;

    // 0x180d82321: sub rcx, rax
    rcx = t191;

    // 0x180d8232e: add rdx, rcx
    rdx = t192;

    // 0x180d82331: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180d82340: imul rdx, rdi
    rdx = t193;

    // 0x180d82344: mov r15, rdi
    r15 = v6099;

    // 0x180d8234b: add rax, rsi
    rax = t194;

    // 0x180d8234e: add rax, rdx
    rax = t195;

    // 0x180d82351: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180d82360: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180d8236c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d8238a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180d82399: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180d823a8: mov ecx, dword ptr [r12 + 0x178]
    rcx = t196;

    // 0x180d823cf: xor rax, r8
    rax = t197;

    // 0x180d823d9: mov rcx, rdx
    rcx = v6200;

    // 0x180d823df: add rcx, rax
    rcx = t198;

    // 0x180d823ec: add r11, rcx
    r11 = t199;

    // 0x180d823f9: xor rax, r8
    rax = t200;

    // 0x180d82403: sub r13, rcx
    r13 = t201;

    // 0x180d82406: add rax, r13
    rax = t202;

    // 0x180d82413: add rcx, rax
    rcx = t203;

    // 0x180d82424: mov r9, rsi
    r9 = v6277;

    // 0x180d82427: mov rax, rsi
    rax = v6277;

    // 0x180d8242a: xor rax, r10
    rax = v6377;

    // 0x180d82431: mov rcx, rax
    rcx = v6390;

    // 0x180d82438: mov r8, rax
    r8 = v6390;

    // 0x180d8244f: mov r14, rsi
    r14 = v6277;

    // 0x180d82452: xor r14, rbx
    r14 = v6426;

    // 0x180d82459: mov rcx, r14
    rcx = v6437;

    // 0x180d82460: mov rax, r14
    rax = v6437;

    // 0x180d82475: imul r11, r15
    r11 = t204;

    // 0x180d82499: mov r10, rsi
    r10 = v6277;

    // 0x180d8249c: xor r10, r8
    r10 = v6508;

    // 0x180d824a3: mov rcx, r10
    rcx = v6519;

    // 0x180d824aa: mov rbx, r10
    rbx = v6519;

    // 0x180d824dd: mov r10, r9
    r10 = v6379;

    // 0x180d824e0: xor r10, r8
    r10 = v6582;

    // 0x180d824e7: mov rcx, r10
    rcx = v6593;

    // 0x180d824ee: mov rbx, r10
    rbx = v6593;

    // 0x180d82526: mov rbx, rcx
    rbx = v6665;

    // 0x180d82529: mov rsi, rcx
    rsi = v6665;

    // 0x180d8252c: xor rbx, r10
    rbx = v6667;

    // 0x180d82533: mov rcx, rbx
    rcx = v6680;

    // 0x180d8253a: mov r8, rbx
    r8 = v6680;

    // 0x180d82551: mov r14, rsi
    r14 = v6671;

    // 0x180d82554: xor r14, rbx
    r14 = v6716;

    // 0x180d8255b: mov rcx, r14
    rcx = v6727;

    // 0x180d82562: mov r15, r14
    r15 = v6727;

    // 0x180d82596: mov r14, rsi
    r14 = v6671;

    // 0x180d82599: xor r14, r10
    r14 = v6797;

    // 0x180d825a0: mov rcx, r14
    rcx = v6808;

    // 0x180d825a7: mov r15, r14
    r15 = v6808;

    // 0x180d825d6: mov r15, rsi
    r15 = v6671;

    // 0x180d825d9: xor r15, r14
    r15 = v6867;

    // 0x180d825e0: mov rcx, r15
    rcx = v6878;

    // 0x180d825ee: mov r12, r15
    r12 = v6878;

    // 0x180d82648: mov r10, rcx
    r10 = v7046;

    // 0x180d8264b: mov rdx, rcx
    rdx = v7046;

    // 0x180d8264e: xor r10, rax
    r10 = v7048;

    // 0x180d82655: mov rcx, r10
    rcx = v7061;

    // 0x180d8265c: mov rbx, r10
    rbx = v7061;

    // 0x180d82673: mov r15, rdx
    r15 = v7052;

    // 0x180d82676: xor r15, r10
    r15 = v7097;

    // 0x180d8267d: mov rcx, r15
    rcx = v7108;

    // 0x180d82684: mov r14, r15
    r14 = v7108;

    // 0x180d826a6: mov r15, rdx
    r15 = v7052;

    // 0x180d826ad: xor r15, rax
    r15 = v7159;

    // 0x180d826b4: mov rcx, r15
    rcx = v7181;

    // 0x180d826bb: mov r12, r15
    r12 = v7181;

    // 0x180d826d2: mov rdi, rcx
    rdi = v7212;

    // 0x180d8270e: mov r15, rdx
    r15 = v7052;

    // 0x180d82711: xor r15, r14
    r15 = v7295;

    // 0x180d82718: mov rcx, r15
    rcx = v7306;

    // 0x180d8271f: mov r12, r15
    r12 = v7306;

    // 0x180d8274a: mov rdi, rcx
    rdi = v7366;

    // 0x180d8275b: xor rax, qword ptr [rbp - 0x18]
    rax = t205;

    // 0x180d8275f: add rax, r13
    rax = t206;

    // 0x180d8276c: add r13, rax
    r13 = t207;

    // 0x180d82779: mov rdx, rsi
    rdx = v6671;

    // 0x180d8277c: mov rax, rsi
    rax = v6671;

    // 0x180d8277f: xor rax, r12
    rax = v7413;

    // 0x180d82786: mov rcx, rax
    rcx = v7426;

    // 0x180d8278d: mov r15, rax
    r15 = v7426;

    // 0x180d827a4: mov rax, rdx
    rax = v7415;

    // 0x180d827a7: mov r14, rdx
    r14 = v7415;

    // 0x180d827aa: xor rax, rsi
    rax = v7462;

    // 0x180d827b1: mov rcx, rax
    rcx = v7475;

    // 0x180d827b8: mov rdx, rax
    rdx = v7475;

    // 0x180d827cd: mov rax, qword ptr [rbp - 0x10]
    rax = v6358;

    // 0x180d827f7: mov rsi, r14
    rsi = v7466;

    // 0x180d827fe: xor rsi, rax
    rsi = v7555;

    // 0x180d82805: mov rcx, rsi
    rcx = v7577;

    // 0x180d8280c: mov r15, rsi
    r15 = v7577;

    // 0x180d8283b: mov rax, r14
    rax = v7466;

    // 0x180d8283e: xor rax, rdi
    rax = v7636;

    // 0x180d82845: mov rcx, rax
    rcx = v7647;

    // 0x180d8284c: mov rsi, rax
    rsi = v7647;

    // 0x180d8287e: mov rsi, r9
    rsi = v6379;

    // 0x180d82881: xor rsi, rdx
    rsi = v7713;

    // 0x180d82888: mov rcx, rsi
    rcx = v7724;

    // 0x180d8288f: mov rax, rsi
    rax = v7724;

    // 0x180d82899: mov ecx, dword ptr [rbp - 0x30]
    rcx = t196;

    // 0x180d828b8: mov rsi, r9
    rsi = v6379;

    // 0x180d828bb: mov r8, r9
    r8 = v6379;

    // 0x180d828be: xor rsi, rdx
    rsi = v7775;

    // 0x180d828c5: mov rcx, rsi
    rcx = v7788;

    // 0x180d828cc: mov rdi, rsi
    rdi = v7788;

    // 0x180d828fe: mov rsi, r8
    rsi = v7779;

    // 0x180d82901: xor rsi, rdx
    rsi = v7844;

    // 0x180d82908: mov rcx, rsi
    rcx = v7866;

    // 0x180d8290f: mov r11, rsi
    r11 = v7866;

    // 0x180d8292d: mov rsi, r8
    rsi = v7779;

    // 0x180d82930: xor rsi, rdx
    rsi = v7913;

    // 0x180d82937: mov rcx, rsi
    rcx = v7924;

    // 0x180d8293e: mov rdi, rsi
    rdi = v7924;

    // 0x180d82955: or rcx, r9
    rcx = v7837;

    // 0x180d82974: or rax, rcx
    rax = v7962;

    // 0x180d829bb: mov r15, rcx
    r15 = v8108;

    // 0x180d829be: mov rdi, rcx
    rdi = v8108;

    // 0x180d829c1: xor r15, rax
    r15 = v8110;

    // 0x180d829c8: mov rcx, r15
    rcx = v8123;

    // 0x180d829cf: mov r9, r15
    r9 = v8123;

    // 0x180d829e3: mov rsi, rdi
    rsi = v8114;

    // 0x180d829e6: xor rsi, rdx
    rsi = v8152;

    // 0x180d829ed: mov rcx, rsi
    rcx = v8163;

    // 0x180d829f4: mov r8, rsi
    r8 = v8163;

    // 0x180d82a0f: mov r11, r8
    r11 = v8210;

    // 0x180d82a29: mov r8, rdi
    r8 = v8114;

    // 0x180d82a33: mov rsi, rdi
    rsi = v8114;

    // 0x180d82a36: xor rsi, rdx
    rsi = v8232;

    // 0x180d82a3d: mov rcx, rsi
    rcx = v8256;

    // 0x180d82a44: mov rdi, rsi
    rdi = v8256;

    // 0x180d82a76: mov rsi, r8
    rsi = v8234;

    // 0x180d82a79: xor rsi, rdx
    rsi = v8323;

    // 0x180d82a80: mov rcx, rsi
    rcx = v8334;

    // 0x180d82a87: mov rdi, rsi
    rdi = v8334;

    // 0x180d82ad2: mov rax, qword ptr [rbp - 0x10]
    rax = v7521;

    // 0x180d82ad6: sub r13, rax
    r13 = v8474;

    // 0x180d82ae0: add rax, r11
    rax = v8488;

    // 0x180d82af8: mov rdx, r8
    rdx = v8502;

    // 0x180d82afb: xor rdx, rax
    rdx = v8504;

    // 0x180d82b02: mov rcx, rdx
    rcx = v8515;

    // 0x180d82b09: mov rdi, rdx
    rdi = v8515;

    // 0x180d82b24: mov rdx, r8
    rdx = v8502;

    // 0x180d82b27: xor rdx, rax
    rdx = v8555;

    // 0x180d82b2e: mov rcx, rdx
    rcx = v8566;

    // 0x180d82b35: mov rsi, rdx
    rsi = v8566;

    // 0x180d82b60: mov rdx, r8
    rdx = v8502;

    // 0x180d82b63: xor rdx, rax
    rdx = v8622;

    // 0x180d82b6a: mov rcx, rdx
    rcx = v8633;

    // 0x180d82b71: mov rsi, rdx
    rsi = v8633;

    // 0x180d82b9c: mov r13, qword ptr [rbp - 0x18]
    r13 = v6057;

    // 0x180d82ba0: xor r14, r13
    r14 = t208;

    // 0x180d82ba7: mov rax, r11
    rax = v8700;

    // 0x180d82baa: sub rax, r14
    rax = t209;

    // 0x180d82bb7: add rax, rdx
    rax = t210;

    // 0x180d82bbd: or rcx, r9
    rcx = v8615;

    // 0x180d82bce: mov rsi, r8
    rsi = v8502;

    // 0x180d82bd1: xor rsi, rdx
    rsi = v8744;

    // 0x180d82bd8: mov rcx, rsi
    rcx = v8755;

    // 0x180d82bdf: mov r9, rsi
    r9 = v8755;

    // 0x180d82c18: or rcx, qword ptr [rbp - 0xd8]
    rcx = v8842;

    // 0x180d82c22: imul rcx, rax
    rcx = v8720;

    // 0x180d82c26: mov r12, rcx
    r12 = v8869;

    // 0x180d82c33: xor rax, r13
    rax = t211;

    // 0x180d82c36: sub r11, rax
    r11 = t212;

    // 0x180d82c39: mov r15, rax
    r15 = v8877;

    // 0x180d82c4d: add rdi, r11
    rdi = t213;

    // 0x180d82c5a: mov rdx, r8
    rdx = v8502;

    // 0x180d82c5d: xor rdx, rax
    rdx = v8915;

    // 0x180d82c64: mov rcx, rdx
    rcx = v8926;

    // 0x180d82c6b: mov rsi, rdx
    rsi = v8926;

    // 0x180d82c82: mov r10, r8
    r10 = v8502;

    // 0x180d82c85: xor r10, rdx
    r10 = v8962;

    // 0x180d82c8c: mov rcx, r10
    rcx = v8973;

    // 0x180d82c93: mov r9, r10
    r9 = v8973;

    // 0x180d82cb5: mov rdx, r8
    rdx = v8502;

    // 0x180d82cbc: xor rdx, rax
    rdx = v9024;

    // 0x180d82cc3: mov rcx, rdx
    rcx = v9046;

    // 0x180d82cca: mov r10, rdx
    r10 = v9046;

    // 0x180d82cf8: mov rax, r15
    rax = v8892;

    // 0x180d82cfb: mov r15, r14
    r15 = v8693;

    // 0x180d82d05: sub rax, r14
    rax = t214;

    // 0x180d82d0b: or rdx, rcx
    rdx = v9077;

    // 0x180d82d1c: xor r8, rdx
    r8 = v9150;

    // 0x180d82d23: mov rcx, r8
    rcx = v9159;

    // 0x180d82d2a: mov r14, r8
    r14 = v9159;

    // 0x180d82d53: mov r10, qword ptr [rbp - 0x40]
    r10 = v8443;

    // 0x180d82d5b: or r10, rdx
    r10 = v9234;

    // 0x180d82d5e: imul r10, rdi
    r10 = v8907;

    // 0x180d82d6c: add r11, rax
    r11 = t215;

    // 0x180d82d80: xor rax, r13
    rax = t216;

    // 0x180d82d8d: xor rcx, r13
    rcx = t217;

    // 0x180d82d90: sub rcx, rax
    rcx = t218;

    // 0x180d82d9d: add rdx, rcx
    rdx = t219;

    // 0x180d82daa: add rcx, rax
    rcx = t220;

    // 0x180d82dad: mov r14, qword ptr [rbp - 0x38]
    r14 = v6099;

    // 0x180d82db1: imul rdx, r14
    rdx = t221;

    // 0x180d82db5: add rcx, rdx
    rcx = t222;

    // 0x180d82dc9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7052;

    // 0x180d82dcd: xor rdx, rax
    rdx = v9344;

    // 0x180d82dd4: mov rcx, rdx
    rcx = v9355;

    // 0x180d82ddb: mov rsi, rdx
    rsi = v9355;

    // 0x180d82de2: shr rsi, cl
    rsi = v9370;

    // 0x180d82df9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7779;

    // 0x180d82e00: mov rdi, r13
    rdi = v9404;

    // 0x180d82e03: xor rdi, rdx
    rdi = v9402;

    // 0x180d82e0a: mov rcx, rdi
    rcx = v9415;

    // 0x180d82e11: mov r8, rdi
    r8 = v9415;

    // 0x180d82e39: mov rdi, r13
    rdi = v9404;

    // 0x180d82e3c: xor rdi, rdx
    rdi = v9465;

    // 0x180d82e43: mov rcx, rdi
    rcx = v9476;

    // 0x180d82e4a: mov rsi, rdi
    rsi = v9476;

    // 0x180d82e75: mov r8, r13
    r8 = v9404;

    // 0x180d82e78: xor r8, rdx
    r8 = v9532;

    // 0x180d82e7f: mov rcx, r8
    rcx = v9543;

    // 0x180d82e86: mov r9, r8
    r9 = v9543;

    // 0x180d82ea7: mov r9, rcx
    r9 = v9592;

    // 0x180d82eaa: add r10, r11
    r10 = t223;

    // 0x180d82ead: mov rdx, r12
    rdx = v8873;

    // 0x180d82eb0: sub r10, r12
    r10 = t224;

    // 0x180d82eb3: imul r10, r14
    r10 = t225;

    // 0x180d82ebe: mov r12, r14
    r12 = v9319;

    // 0x180d82ecf: add rcx, r15
    rcx = t226;

    // 0x180d82ed9: add rdx, rcx
    rdx = t227;

    // 0x180d82f01: mov rdi, r13
    rdi = v9404;

    // 0x180d82f04: xor rdi, rdx
    rdi = v9715;

    // 0x180d82f0b: mov rcx, rdi
    rcx = v9726;

    // 0x180d82f12: mov r8, rdi
    r8 = v9726;

    // 0x180d82f44: mov r11, rcx
    r11 = v9797;

    // 0x180d82f55: xor r13, rdx
    r13 = v9817;

    // 0x180d82f5c: mov rcx, r13
    rcx = v9826;

    // 0x180d82f63: mov rdi, r13
    rdi = v9826;

    // 0x180d82f7e: mov rcx, rdi
    rcx = v9866;

    // 0x180d82f81: sub rcx, rax
    rcx = v9884;

    // 0x180d82fbc: mov r10, rdx
    r10 = v9948;

    // 0x180d82fbf: xor r10, r9
    r10 = v9955;

    // 0x180d82fc6: mov rcx, r10
    rcx = v9966;

    // 0x180d82fcd: mov r8, r10
    r8 = v9966;

    // 0x180d82fe1: mov r14, rdx
    r14 = v9948;

    // 0x180d82fe4: xor r14, rbx
    r14 = v9995;

    // 0x180d82feb: mov rcx, r14
    rcx = v10006;

    // 0x180d82ff2: mov rsi, r14
    rsi = v10006;

    // 0x180d83024: mov r10, rdx
    r10 = v9948;

    // 0x180d83027: xor r10, r8
    r10 = v10073;

    // 0x180d8302e: mov rcx, r10
    rcx = v10084;

    // 0x180d83035: mov rbx, r10
    rbx = v10084;

    // 0x180d8303c: shr rbx, cl
    rbx = v10099;

    // 0x180d8306c: mov r9, rdx
    r9 = v9948;

    // 0x180d8306f: xor r9, r8
    r9 = v10160;

    // 0x180d83076: mov rcx, r9
    rcx = v10171;

    // 0x180d8307d: mov r10, r9
    r10 = v10171;

    // 0x180d830a8: mov rdi, rcx
    rdi = v10232;

    // 0x180d830b9: xor rdx, r9
    rdx = v10252;

    // 0x180d830c0: mov rcx, rdx
    rcx = v10261;

    // 0x180d830c7: mov r8, rdx
    r8 = v10261;

    // 0x180d830db: add r15, rax
    r15 = v9684;

    // 0x180d830de: sub r8, r15
    r8 = v10301;

    // 0x180d830eb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6252;

    // 0x180d830f2: mov rdx, rsi
    rdx = v10326;

    // 0x180d830f5: xor rdx, rax
    rdx = v10324;

    // 0x180d830fc: mov rcx, rdx
    rcx = v10337;

    // 0x180d83103: mov r9, rdx
    r9 = v10337;

    // 0x180d8312b: mov rdx, rsi
    rdx = v10326;

    // 0x180d8312e: xor rdx, rax
    rdx = v10387;

    // 0x180d83135: mov rcx, rdx
    rcx = v10398;

    // 0x180d8313c: mov r10, rdx
    r10 = v10398;

    // 0x180d83143: shr r10, cl
    r10 = v10413;

    // 0x180d83151: mov rax, r12
    rax = v9634;

    // 0x180d83154: mov ecx, eax
    rcx = t228;

    // 0x180d83156: and cl, byte ptr [rbp - 0x18]
    rcx = t229;

    // 0x180d83164: mov r12, r11
    r12 = v10438;

    // 0x180d83171: sub r13, rdx
    r13 = v10469;

    // 0x180d83174: movzx ecx, cl
    rcx = t230;

    // 0x180d8317b: imul r13, rcx
    r13 = t231;

    // 0x180d831a7: mov rbx, rsi
    rbx = v10326;

    // 0x180d831aa: xor rbx, r9
    rbx = v10534;

    // 0x180d831b1: mov rcx, rbx
    rcx = v10545;

    // 0x180d831b8: mov r14, rbx
    r14 = v10545;

    // 0x180d831cc: mov rbx, rax
    rbx = v10442;

    // 0x180d831f7: mov rdx, rsi
    rdx = v10326;

    // 0x180d831fa: xor rdx, r14
    rdx = v10630;

    // 0x180d83201: mov rcx, rdx
    rcx = v10641;

    // 0x180d83208: mov rax, rdx
    rax = v10641;

    // 0x180d83237: mov r11, rax
    r11 = v10708;

    // 0x180d83248: mov rdx, rsi
    rdx = v10326;

    // 0x180d8324b: xor rdx, rax
    rdx = v10728;

    // 0x180d83252: mov rcx, rdx
    rcx = v10739;

    // 0x180d83259: mov r8, rdx
    r8 = v10739;

    // 0x180d83274: sub r8, r15
    r8 = v10779;

    // 0x180d83277: sub r8, r12
    r8 = v10797;

    // 0x180d8327a: sub r8, r13
    r8 = t232;

    // 0x180d83287: add r10, r8
    r10 = t233;

    // 0x180d83294: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8114;

    // 0x180d8329b: xor rdx, rax
    rdx = v10831;

    // 0x180d832a2: mov rcx, rdx
    rcx = v10842;

    // 0x180d832a9: mov r9, rdx
    r9 = v10842;

    // 0x180d832ec: sub r9, r15
    r9 = v10882;

    // 0x180d832ef: sub r9, r12
    r9 = v10944;

    // 0x180d832f2: mov rdi, r12
    rdi = v10467;

    // 0x180d832f5: sub r9, r13
    r9 = t234;

    // 0x180d832f8: sub r9, r10
    r9 = v10962;

    // 0x180d83305: mov rdx, rsi
    rdx = v10933;

    // 0x180d83308: xor rdx, rax
    rdx = v10978;

    // 0x180d8330f: mov rcx, rdx
    rcx = v10989;

    // 0x180d83316: mov r12, rdx
    r12 = v10989;

    // 0x180d8332a: add r11, r9
    r11 = t235;

    // 0x180d8333e: mov rdx, rsi
    rdx = v10933;

    // 0x180d83341: xor rdx, rax
    rdx = v11039;

    // 0x180d83348: mov rcx, rdx
    rcx = v11050;

    // 0x180d8334f: mov r15, rdx
    r15 = v11050;

    // 0x180d83360: mov rax, qword ptr [rbp - 0x30]
    rax = v8456;

    // 0x180d8338f: mov r12, rsi
    r12 = v10933;

    // 0x180d83392: xor r12, rax
    r12 = v11140;

    // 0x180d83399: mov rcx, r12
    rcx = v11151;

    // 0x180d833a0: mov rdx, r12
    rdx = v11151;

    // 0x180d833d5: mov r8, rsi
    r8 = v10933;

    // 0x180d833d8: xor r8, rax
    r8 = v11224;

    // 0x180d833df: mov rcx, r8
    rcx = v11235;

    // 0x180d833e6: mov rdx, r8
    rdx = v11235;

    // 0x180d83415: mov r8, rax
    r8 = v11303;

    // 0x180d83422: xor rsi, rax
    rsi = v11312;

    // 0x180d83429: mov rcx, rsi
    rcx = v11321;

    // 0x180d83430: mov rdx, rsi
    rdx = v11321;

    // 0x180d83444: sub rdx, qword ptr [rbp - 0x120]
    rdx = v11361;

    // 0x180d8344b: sub rdx, rdi
    rdx = v11368;

    // 0x180d8344e: sub rdx, r13
    rdx = t236;

    // 0x180d83451: sub rdx, r10
    rdx = v11384;

    // 0x180d83454: sub rdx, r11
    rdx = v11392;

    // 0x180d83461: add rax, rdx
    rax = t237;

    // 0x180d83464: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10454;

    // 0x180d8346b: add rcx, qword ptr [rbp - 0x118]
    rcx = v5992;

    // 0x180d83472: add rcx, r13
    rcx = t238;

    // 0x180d83475: add rcx, r10
    rcx = v11428;

    // 0x180d83478: add rcx, r11
    rcx = v11436;

    // 0x180d8347b: mov rdx, rcx
    rdx = v11444;

    // 0x180d83488: add rcx, rdx
    rcx = t239;

    // 0x180d8348b: mov r9, r8
    r9 = v11310;

    // 0x180d83499: add rcx, rax
    rcx = v11456;

    // 0x180d834aa: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6018;

    // 0x180d834ae: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6141;

    // 0x180d834b5: sub rsi, rdx
    rsi = t240;

    // 0x180d834c2: mov cl, byte ptr [rbp - 0xb8]
    rcx = t241;

    // 0x180d834c8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8405;

    // 0x180d834cc: or dil, cl
    rdi = t242;

    // 0x180d834cf: mov r8, qword ptr [rbp - 0x40]
    r8 = v8443;

    // 0x180d834d3: or r8b, dil
    r8 = t243;

    // 0x180d834d6: or al, cl
    rax = t242;

    // 0x180d834d8: movzx ecx, r8b
    rcx = t244;

    // 0x180d834dc: movzx eax, al
    rax = t245;

    // 0x180d834df: and eax, ecx
    rax = t246;

    // 0x180d834e1: mov rcx, rax
    rcx = v11564;

    // 0x180d834e8: mov rax, qword ptr [rbp - 0x58]
    rax = v10232;

    // 0x180d834ec: or rax, qword ptr [rbp - 0x68]
    rax = v10481;

    // 0x180d834f0: mov r10, rax
    r10 = v11586;

    // 0x180d834fc: mov rax, qword ptr [rbp - 0x148]
    rax = v9775;

    // 0x180d83512: mov rax, qword ptr [rbp - 0xf8]
    rax = v8842;

    // 0x180d8352a: mov eax, r10d
    rax = t230;

    // 0x180d8352d: or eax, r8d
    rax = t247;

    // 0x180d83530: and eax, ecx
    rax = t248;

    // 0x180d83532: or eax, r9d
    rax = t248;

    // 0x180d83535: imul rax, rsi
    rax = t249;

    // 0x180d83539: add rax, rdx
    rax = t250;

    // 0x180d8354d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8502;

    // 0x180d83551: mov rsi, rdi
    rsi = v11714;

    // 0x180d83554: xor rsi, rax
    rsi = v11712;

    // 0x180d8355b: mov rcx, rsi
    rcx = v11725;

    // 0x180d83562: mov rdx, rsi
    rdx = v11725;

    // 0x180d83579: xor rdi, rsi
    rdi = v11761;

    // 0x180d83580: mov rcx, rdi
    rcx = v11770;

    // 0x180d83587: mov r8, rdi
    r8 = v11770;

    // 0x180d835c3: mov r8, qword ptr [rbp - 0x18]
    r8 = v6057;

    // 0x180d835c7: xor rcx, r8
    rcx = t251;

    // 0x180d835ca: mov r13, qword ptr [rbp - 0x50]
    r13 = v6200;

    // 0x180d835ce: lea r8, [rcx + r13]
    r8 = t252;

    // 0x180d835d2: mov rax, qword ptr [rbp - 0x20]
    rax = v7466;

    // 0x180d835d6: sub rax, r8
    rax = t253;

    // 0x180d835e7: add rax, rdi
    rax = t254;

    // 0x180d835f3: mov r12, qword ptr [rbp - 0x28]
    r12 = v6044;

    // 0x180d835f7: sub r12, r8
    r12 = t255;

    // 0x180d83601: sub r12, rax
    r12 = v11903;

    // 0x180d83604: lea r11, [r12 + rdi]
    r11 = t256;

    // 0x180d8361e: mov rax, r13
    rax = v11851;

    // 0x180d83625: mov r15, rdx
    r15 = v11832;

    // 0x180d8364c: mov r15, r13
    r15 = v11851;

    // 0x180d8368d: sub rdi, r11
    rdi = v11876;

    // 0x180d83690: mov rax, rdi
    rax = v12134;

    // 0x180d83693: sub rax, r8
    rax = t257;

    // 0x180d8369d: add rsi, rax
    rsi = t258;

    // 0x180d836a0: add rsi, r10
    rsi = v12163;

    // 0x180d836ad: xor rax, qword ptr [rbp - 0x18]
    rax = t259;

    // 0x180d836b1: mov r8, qword ptr [rbp - 0x80]
    r8 = v11886;

    // 0x180d836b5: add r11, r8
    r11 = v12188;

    // 0x180d836b8: sub rax, r11
    rax = v12181;

    // 0x180d836bb: sub rax, rcx
    rax = t260;

    // 0x180d836be: sub rsi, r8
    rsi = v12171;

    // 0x180d836c6: sub rax, rsi
    rax = v12206;

    // 0x180d836d3: add r9, rax
    r9 = t261;

    // 0x180d836e0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8502;

    // 0x180d836e4: mov r14, rdx
    r14 = v12246;

    // 0x180d836e7: xor r14, r10
    r14 = v12244;

    // 0x180d836ee: mov rcx, r14
    rcx = v12257;

    // 0x180d836f5: mov rax, r14
    rax = v12257;

    // 0x180d836ff: add r12, rdi
    r12 = t262;

    // 0x180d83702: add rdi, qword ptr [rbp - 0x20]
    rdi = t263;

    // 0x180d83717: xor rdx, r10
    rdx = v12313;

    // 0x180d8371e: mov rcx, rdx
    rcx = v12322;

    // 0x180d83725: mov r14, rdx
    r14 = v12322;

    // 0x180d83753: imul r9, qword ptr [rbp - 0x68]
    r9 = t264;

    // 0x180d83758: mov rax, r12
    rax = v12286;

    // 0x180d8375b: sub rax, rsi
    rax = v12392;

    // 0x180d8375e: sub rax, r9
    rax = t265;

    // 0x180d8376a: sub rdi, r8
    rdi = v12294;

    // 0x180d8376d: sub rdi, rsi
    rdi = v12425;

    // 0x180d83770: sub rdi, r9
    rdi = t266;

    // 0x180d83773: sub rdi, rax
    rdi = v12441;

    // 0x180d83780: mov r12, r13
    r12 = v11851;

    // 0x180d8378c: mov rax, r12
    rax = v12463;

    // 0x180d83799: mov r15, rdx
    r15 = v12380;

    // 0x180d837ba: mov rax, r12
    rax = v12463;

    // 0x180d837f1: add rcx, qword ptr [rbp - 0x98]
    rcx = t267;

    // 0x180d83800: add rcx, rax
    rcx = v12638;

    // 0x180d83803: sub rcx, qword ptr [rbp - 0x80]
    rcx = v12655;

    // 0x180d83807: add r11, qword ptr [rbp - 0xa0]
    r11 = v11853;

    // 0x180d8380e: sub rcx, rsi
    rcx = v12663;

    // 0x180d83811: add r11, rsi
    r11 = v12671;

    // 0x180d83814: sub rcx, r9
    rcx = t268;

    // 0x180d83817: add r11, r9
    r11 = t269;

    // 0x180d8381a: mov rax, qword ptr [rbp - 0x28]
    rax = v12410;

    // 0x180d8381e: sub rcx, rax
    rcx = v12695;

    // 0x180d83821: add r11, rax
    r11 = v12703;

    // 0x180d83824: sub rcx, rdi
    rcx = v12713;

    // 0x180d83827: add r11, rdi
    r11 = v12721;

    // 0x180d83834: add rax, r11
    rax = t270;

    // 0x180d83837: mov r9, qword ptr [rbp - 0x88]
    r9 = v11310;

    // 0x180d83842: add rax, rcx
    rax = v12747;

    // 0x180d83849: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9646;

    // 0x180d83850: mov r8, qword ptr [rbp - 0x180]
    r8 = v6187;

    // 0x180d83857: sub rcx, r8
    rcx = t271;

    // 0x180d8385f: lea rdx, [r8 + rcx]
    rdx = v12782;

    // 0x180d83863: mov rdi, qword ptr [rbp - 0x188]
    rdi = v6101;

    // 0x180d8386a: sub rdi, rdx
    rdi = t272;

    // 0x180d8386d: mov r15, qword ptr [rbp - 0x70]
    r15 = v9797;

    // 0x180d8387c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v11586;

    // 0x180d83887: sub rdi, r15
    rdi = v12800;

    // 0x180d8388a: sub rdi, r10
    rdi = v12830;

    // 0x180d8388d: sub r12, rdx
    r12 = t273;

    // 0x180d83890: add r12, qword ptr [rbp - 0x160]
    r12 = t274;

    // 0x180d8389c: sub r12, r15
    r12 = v12854;

    // 0x180d8389f: sub r12, rdi
    r12 = v12866;

    // 0x180d838a2: sub r12, r10
    r12 = v12874;

    // 0x180d838af: add rdx, r12
    rdx = t275;

    // 0x180d838b2: sub rax, r10
    rax = v12816;

    // 0x180d838b5: sub rax, rdi
    rax = v12900;

    // 0x180d838b8: add r15, r8
    r15 = v12782;

    // 0x180d838bb: add r15, rcx
    r15 = v12916;

    // 0x180d838be: add r15, r10
    r15 = v12924;

    // 0x180d838c1: add r15, rdi
    r15 = v12932;

    // 0x180d838c9: sub rax, rdx
    rax = v12908;

    // 0x180d838cc: add r15, rdx
    r15 = v12940;

    // 0x180d838d3: add r15, rax
    r15 = v12960;

    // 0x180d838d6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6226;

    // 0x180d838df: mov r13, qword ptr [rbp - 0x108]
    r13 = v6005;

    // 0x180d838e6: and eax, r13d
    rax = t276;

    // 0x180d838e9: add eax, eax
    rax = t277;

    // 0x180d838eb: lea edx, [rcx + r13]
    rdx = t278;

    // 0x180d838ef: mov r12, rcx
    r12 = v12980;

    // 0x180d838f2: mov ecx, edx
    rcx = t278;

    // 0x180d838f7: sub ecx, eax
    rcx = t279;

    // 0x180d838f9: mov r8, rcx
    r8 = v13018;

    // 0x180d83900: mov r9, r12
    r9 = v13006;

    // 0x180d83907: mov rax, r13
    rax = v12984;

    // 0x180d8390a: shr rax, 0x17
    rax = t280;

    // 0x180d8390e: and r9d, eax
    r9 = t281;

    // 0x180d83911: mov eax, r13d
    rax = t282;

    // 0x180d83919: and eax, esi
    rax = t283;

    // 0x180d8391b: and edx, esi
    rdx = t284;

    // 0x180d8391d: and r8d, esi
    r8 = t285;

    // 0x180d83920: mov rcx, r13
    rcx = v12984;

    // 0x180d83923: shr rcx, 0x18
    rcx = t286;

    // 0x180d83927: mov r11, r12
    r11 = v13006;

    // 0x180d8392e: lea r10d, [r11 + rcx]
    r10 = t287;

    // 0x180d83932: and ecx, esi
    rcx = t288;

    // 0x180d83938: seta dil
    rdi = t289;

    // 0x180d83942: seta r14b
    r14 = t290;

    // 0x180d83946: add r10d, edi
    r10 = t291;

    // 0x180d83949: mov ebx, r10d
    rbx = t291;

    // 0x180d83951: and ebx, eax
    rbx = t292;

    // 0x180d83953: sub r10d, r9d
    r10 = t293;

    // 0x180d83956: sub r10d, r14d
    r10 = t294;

    // 0x180d83959: and eax, r10d
    rax = t295;

    // 0x180d8395f: shl r10, 0x18
    r10 = t296;

    // 0x180d83963: or r8, r10
    r8 = t297;

    // 0x180d83966: mov r10, r13
    r10 = v12984;

    // 0x180d83969: mov rax, r13
    rax = v12984;

    // 0x180d8396c: shr rax, 0x2f
    rax = t298;

    // 0x180d83970: mov rsi, r12
    rsi = v13006;

    // 0x180d83979: shr r10, 0x30
    r10 = t299;

    // 0x180d8397d: mov rax, r12
    rax = v13006;

    // 0x180d83988: seta dl
    rdx = t300;

    // 0x180d8398b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9325;

    // 0x180d83992: mov r12, qword ptr [rbp - 0x158]
    r12 = v9619;

    // 0x180d83999: mov r13, qword ptr [rbp - 0x150]
    r13 = v9665;

    // 0x180d839a4: add r11d, edi
    r11 = t301;

    // 0x180d839b0: sete cl
    rcx = t302;

    // 0x180d839b3: and ecx, edi
    rcx = t303;

    // 0x180d839b5: or ecx, edx
    rcx = t304;

    // 0x180d839bc: seta dl
    rdx = t305;

    // 0x180d839bf: add r9d, r14d
    r9 = t306;

    // 0x180d839c2: neg r9d
    r9 = t307;

    // 0x180d839ce: sete dil
    rdi = t308;

    // 0x180d839d2: and edi, r14d
    rdi = t309;

    // 0x180d839d5: or edi, edx
    rdi = t310;

    // 0x180d839d7: add edi, esi
    rdi = t310;

    // 0x180d839d9: add eax, r10d
    rax = t311;

    // 0x180d839dc: add eax, ecx
    rax = t312;

    // 0x180d839de: sub eax, edi
    rax = t313;

    // 0x180d839ea: and r8, rcx
    r8 = t314;

    // 0x180d839ed: shl rax, 0x30
    rax = t315;

    // 0x180d839f1: sub r8, qword ptr [rbp - 0x110]
    r8 = t316;

    // 0x180d839f8: add r8, rax
    r8 = t317;

    // 0x180d839fb: mov r13, qword ptr [rbp - 0x58]
    r13 = v10232;

    // 0x180d839ff: mov rax, qword ptr [rbp - 0x38]
    rax = v11646;

    // 0x180d83a06: imul rax, r8
    rax = v13469;

    // 0x180d83a0e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6226;

    // 0x180d83a15: mov r8, rcx
    r8 = v13503;

    // 0x180d83a1c: mov r10, qword ptr [rbp - 0x108]
    r10 = v6005;

    // 0x180d83a23: mov rax, r10
    rax = v13514;

    // 0x180d83a26: shr rax, 0x1c
    rax = t318;

    // 0x180d83a2a: and r8d, eax
    r8 = t319;

    // 0x180d83a36: mov r9d, dword ptr [rbp - 0x28]
    r9 = t278;

    // 0x180d83a3a: and r9d, esi
    r9 = t320;

    // 0x180d83a3d: mov r11, qword ptr [rbp - 0x18]
    r11 = v13018;

    // 0x180d83a41: and r11d, esi
    r11 = t321;

    // 0x180d83a44: mov rax, rcx
    rax = v13503;

    // 0x180d83a47: mov rdi, rcx
    rdi = v13503;

    // 0x180d83a5a: mov rsi, r10
    rsi = v13514;

    // 0x180d83a5d: mov rcx, r10
    rcx = v13514;

    // 0x180d83a60: shr rsi, 0x1d
    rsi = t322;

    // 0x180d83a64: add eax, esi
    rax = t323;

    // 0x180d83a6b: mov edx, r9d
    rdx = t320;

    // 0x180d83a6e: seta bl
    rbx = t324;

    // 0x180d83a77: seta r9b
    r9 = t325;

    // 0x180d83a7b: add eax, ebx
    rax = t326;

    // 0x180d83a7d: mov edx, eax
    rdx = t326;

    // 0x180d83a7f: and edx, r12d
    rdx = t327;

    // 0x180d83a82: sub eax, r8d
    rax = t328;

    // 0x180d83a85: sub eax, r9d
    rax = t329;

    // 0x180d83a88: and r12d, eax
    r12 = t330;

    // 0x180d83a8b: shl rax, 0x1d
    rax = t331;

    // 0x180d83a8f: or r11, rax
    r11 = t332;

    // 0x180d83a92: mov r10, rdi
    r10 = v13566;

    // 0x180d83a99: mov rax, rcx
    rax = v13588;

    // 0x180d83a9c: shr rcx, 0x39
    rcx = t333;

    // 0x180d83aa6: shr rax, 0x3a
    rax = t334;

    // 0x180d83aad: seta cl
    rcx = t335;

    // 0x180d83ab0: add esi, ebx
    rsi = t336;

    // 0x180d83ab8: sete sil
    rsi = t337;

    // 0x180d83abc: and bl, sil
    rbx = t338;

    // 0x180d83abf: or bl, cl
    rbx = t339;

    // 0x180d83ac4: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5457;

    // 0x180d83acb: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11481;

    // 0x180d83ad5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11693;

    // 0x180d83ae0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12761;

    // 0x180d83aef: seta cl
    rcx = t340;

    // 0x180d83af2: add r8d, r9d
    r8 = t341;

    // 0x180d83af5: neg r8d
    r8 = t342;

    // 0x180d83aff: sete dl
    rdx = t343;

    // 0x180d83b02: and r9b, dl
    r9 = t344;

    // 0x180d83b05: or r9b, cl
    r9 = t345;

    // 0x180d83b08: add r9b, dil
    r9 = t345;

    // 0x180d83b0b: add al, r10b
    rax = v13733;

    // 0x180d83b0e: add al, bl
    rax = t346;

    // 0x180d83b10: sub al, r9b
    rax = t347;

    // 0x180d83b1d: and r11, rdx
    r11 = t348;

    // 0x180d83b20: movzx eax, al
    rax = t349;

    // 0x180d83b23: shl rax, 0x3a
    rax = t350;

    // 0x180d83b27: or r11, rax
    r11 = t351;

    // 0x180d83b2a: mov rdi, r11
    rdi = v13937;

    // 0x180d83b31: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6239;

    // 0x180d83b38: sub r8, qword ptr [rbp - 0x50]
    r8 = t352;

    // 0x180d83b3c: sub r8, qword ptr [rbp - 0x170]
    r8 = t353;

    // 0x180d83b4d: add r8, rax
    r8 = t354;

    // 0x180d83b50: mov r11, r8
    r11 = v13977;

    // 0x180d83b65: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6252;

    // 0x180d83b6c: mov rax, rcx
    rax = v14016;

    // 0x180d83b75: sub rax, rcx
    rax = v14020;

    // 0x180d83b7b: add rcx, rax
    rcx = v14027;

    // 0x180d83b7e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11622;

    // 0x180d83b82: or rdx, r13
    rdx = v14045;

    // 0x180d83b89: mov r8, rdx
    r8 = v14054;

    // 0x180d83b90: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8017;

    // 0x180d83b97: add rcx, rax
    rcx = v14027;

    // 0x180d83b9a: mov rbx, qword ptr [rbp - 0x110]
    rbx = v6213;

    // 0x180d83ba1: sub rdi, rbx
    rdi = t355;

    // 0x180d83ba4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13488;

    // 0x180d83ba8: sub rdi, rsi
    rdi = t356;

    // 0x180d83bab: mov rax, rdi
    rax = v14093;

    // 0x180d83bae: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10481;

    // 0x180d83bb2: imul rax, rdx
    rax = t357;

    // 0x180d83bb6: mov r15, rax
    r15 = v14105;

    // 0x180d83bbd: mov rax, qword ptr [rbp - 0x48]
    rax = v11564;

    // 0x180d83bc1: and eax, edx
    rax = t358;

    // 0x180d83bc7: sub rcx, r8
    rcx = v14073;

    // 0x180d83bd9: mov rcx, rdx
    rcx = v14103;

    // 0x180d83bf5: add r9, rdx
    r9 = v14185;

    // 0x180d83bf8: mov r8, qword ptr [rbp - 0x70]
    r8 = v9797;

    // 0x180d83c00: sub rdx, r9
    rdx = v14181;

    // 0x180d83c03: mov rax, rdx
    rax = v14201;

    // 0x180d83c0e: sub rdx, rax
    rdx = v14201;

    // 0x180d83c1b: add rax, rdx
    rax = v14234;

    // 0x180d83c1e: imul rax, rcx
    rax = t359;

    // 0x180d83c22: mov r12, rax
    r12 = v14244;

    // 0x180d83c29: mov r14, qword ptr [rbp - 0x60]
    r14 = v10708;

    // 0x180d83c2d: or rcx, r14
    rcx = v14177;

    // 0x180d83c30: or rcx, r8
    rcx = v14263;

    // 0x180d83c33: or rcx, qword ptr [rbp - 0xd8]
    rcx = t360;

    // 0x180d83c3a: or rcx, qword ptr [rbp - 0xf8]
    rcx = t361;

    // 0x180d83c41: or rcx, r13
    rcx = v14284;

    // 0x180d83c44: add rsi, r15
    rsi = t362;

    // 0x180d83c47: add rbx, rsi
    rbx = t363;

    // 0x180d83c4a: imul rcx, r11
    rcx = t364;

    // 0x180d83c4e: mov r13, qword ptr [rbp - 0x178]
    r13 = v9254;

    // 0x180d83c55: sub r13, rcx
    r13 = t365;

    // 0x180d83c58: mov rax, qword ptr [rbp - 0x30]
    rax = v11092;

    // 0x180d83c60: mov r15, qword ptr [rbp - 0x88]
    r15 = v11310;

    // 0x180d83c67: mov r8, r15
    r8 = v14334;

    // 0x180d83c6a: or r8, rax
    r8 = v14328;

    // 0x180d83c6d: sub rdx, r12
    rdx = t366;

    // 0x180d83c7a: add r10, rdx
    r10 = t367;

    // 0x180d83c81: mov r11, r14
    r11 = v14261;

    // 0x180d83c84: sub rdx, r10
    rdx = v14345;

    // 0x180d83c91: add r12, rdx
    r12 = t368;

    // 0x180d83c98: or rax, r14
    rax = v14261;

    // 0x180d83c9b: neg rsi
    rsi = t369;

    // 0x180d83ca2: sub rdi, qword ptr [rbp - 0x20]
    rdi = t370;

    // 0x180d83ca6: mov rax, rbx
    rax = v14306;

    // 0x180d83ca9: add rax, rsi
    rax = v14418;

    // 0x180d83cac: sub rdi, rsi
    rdi = v14410;

    // 0x180d83cb3: add rdi, rax
    rdi = v14420;

    // 0x180d83cb6: mov r14, qword ptr [rbp - 0x100]
    r14 = v5457;

    // 0x180d83cc4: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6226;

    // 0x180d83ccb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13937;

    // 0x180d83ccf: sub rdi, rsi
    rdi = t371;

    // 0x180d83cd2: mov rax, qword ptr [rbp - 0x48]
    rax = v14125;

    // 0x180d83cd6: or eax, r15d
    rax = t358;

    // 0x180d83cd9: imul rax, rdi
    rax = t372;

    // 0x180d83cdd: add rax, rsi
    rax = t373;

    // 0x180d83ce7: mov rax, qword ptr [rbp - 0xe0]
    rax = v13977;

    // 0x180d83cee: sub rax, rcx
    rax = t374;

    // 0x180d83cf1: add rcx, qword ptr [rbp - 0xf0]
    rcx = t375;

    // 0x180d83cf8: sub rax, r13
    rax = v14507;

    // 0x180d83cfb: add rcx, r13
    rcx = v14515;

    // 0x180d83d02: add rcx, rax
    rcx = v14531;

    // 0x180d83d0c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v14054;

    // 0x180d83d10: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14162;

    // 0x180d83d14: add rsi, rdi
    rsi = v14564;

    // 0x180d83d17: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6252;

    // 0x180d83d1e: add rcx, rsi
    rcx = v14566;

    // 0x180d83d28: mov rax, qword ptr [rbp - 0xc8]
    rax = v14143;

    // 0x180d83d2f: sub rax, rdi
    rax = v14596;

    // 0x180d83d32: add rcx, rsi
    rcx = v14592;

    // 0x180d83d35: sub rax, rsi
    rax = v14598;

    // 0x180d83d3c: add rax, rcx
    rax = v14606;

    // 0x180d83d50: add rax, qword ptr [rbp - 0x118]
    rax = t376;

    // 0x180d83d57: add rax, qword ptr [rbp - 0xa8]
    rax = t377;

    // 0x180d83d74: sub rdx, r12
    rdx = v14369;

    // 0x180d83d81: add rdx, rcx
    rdx = t378;

    // 0x180d83d88: add rax, qword ptr [rbp - 0x190]
    rax = v6031;

    // 0x180d83d8f: add rax, r9
    rax = v14702;

    // 0x180d83d92: add rax, qword ptr [rbp - 0x10]
    rax = v14710;

    // 0x180d83d96: add rax, qword ptr [rbp - 0x28]
    rax = t379;

    // 0x180d83d9a: add rax, r10
    rax = v14726;

    // 0x180d83d9d: add rax, r12
    rax = v14734;

    // 0x180d83da0: add rax, rdx
    rax = v14742;

    // 0x180d83da3: add rax, qword ptr [rbp - 0x90]
    rax = t380;

    // 0x180d83db4: add rcx, rax
    rcx = t381;

    // 0x180d83db7: mov r12, r14
    r12 = v14448;

    // 0x180d83dc1: pop rbp
    rbp = v5965;

    // 0x1803c90df: mov rsp, r12
    rsp = v14776;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13805;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13818;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12972;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14440;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14486;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14543;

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
    rax = v14626;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5534;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800cb36b: mov r14, r9
    r14 = v14832;

    // 0x1800cb36e: mov rbx, r8
    rbx = v14810;

    // 0x1800cb371: mov rdi, rdx
    rdi = v14820;

    // 0x1800cb374: mov rsi, rcx
    rsi = v14818;

    // 0x1800cb381: mov rdx, r9
    rdx = v14832;

    // 0x1800cb384: imul rdx, rax
    rdx = t382;

    // 0x1800cb388: mov r12, rdx
    r12 = v14974;

    // 0x1800cb38b: shr r12, 0x20
    r12 = t383;

    // 0x1800cb38f: mov rcx, rdx
    rcx = v14974;

    // 0x1800cb392: shr rcx, 0x3c
    rcx = t384;

    // 0x1800cb396: shr r12, cl
    r12 = t385;

    // 0x1800cb399: xor r12, rdx
    r12 = t386;

    // 0x1800cb39c: imul r12, rax
    r12 = t387;

    // 0x1800cb3a0: xor r12, r9
    r12 = t388;

    // 0x1800cb3ad: imul rax, r12
    rax = t389;

    // 0x1800cb3bb: xor rcx, r9
    rcx = t390;

    // 0x1800cb3be: xor rcx, rax
    rcx = t391;

    // 0x1800cb3cb: imul rax, r12
    rax = t392;

    // 0x1800cb3d9: xor rdx, rax
    rdx = t393;

    // 0x1800cb3e6: imul rax, r12
    rax = t394;

    // 0x1800cb3f1: sub r8, rax
    r8 = t395;

    // 0x1800cb3f4: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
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
    *(uint8_t*)0x7fff001fee7f = t403;
    *(uint8_t*)0x7fff001fee7e = t404;
    *(uint8_t*)0x7fff001fee7d = t405;
    *(uint8_t*)0x7fff001fee7c = t406;
    *(uint8_t*)0x7fff001fee7b = t407;
    *(uint8_t*)0x7fff001fee7a = t408;
    *(uint8_t*)0x7fff001fee79 = t409;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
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
    *(uint8_t*)0x7fff001feebf = t417;
    *(uint8_t*)0x7fff001feebe = t418;
    *(uint8_t*)0x7fff001feebd = t419;
    *(uint8_t*)0x7fff001feebc = t420;
    *(uint8_t*)0x7fff001feebb = t421;
    *(uint8_t*)0x7fff001feeba = t422;
    *(uint8_t*)0x7fff001feeb9 = t423;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t424;
    *(uint8_t*)0x7fff001feec6 = t425;
    *(uint8_t*)0x7fff001feec5 = t426;
    *(uint8_t*)0x7fff001feec4 = t427;
    *(uint8_t*)0x7fff001feec3 = t428;
    *(uint8_t*)0x7fff001feec2 = t429;
    *(uint8_t*)0x7fff001feec1 = t430;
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
    *(uint8_t*)0x7fff001feee7 = t431;
    *(uint8_t*)0x7fff001feee6 = t432;
    *(uint8_t*)0x7fff001feee5 = t433;
    *(uint8_t*)0x7fff001feee4 = t434;
    *(uint8_t*)0x7fff001feee3 = t435;
    *(uint8_t*)0x7fff001feee2 = t436;
    *(uint8_t*)0x7fff001feee1 = t437;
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
    *(uint8_t*)0x7fff001feeff = t438;
    *(uint8_t*)0x7fff001feefe = t439;
    *(uint8_t*)0x7fff001feefd = t440;
    *(uint8_t*)0x7fff001feefc = t441;
    *(uint8_t*)0x7fff001feefb = t442;
    *(uint8_t*)0x7fff001feefa = t443;
    *(uint8_t*)0x7fff001feef9 = t444;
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
    *(uint8_t*)0x7fff001fef0f = t445;
    *(uint8_t*)0x7fff001fef0e = t446;
    *(uint8_t*)0x7fff001fef0d = t447;
    *(uint8_t*)0x7fff001fef0c = t448;
    *(uint8_t*)0x7fff001fef0b = t449;
    *(uint8_t*)0x7fff001fef0a = t450;
    *(uint8_t*)0x7fff001fef09 = t451;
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
    *(uint8_t*)0x7fff001fef37 = t452;
    *(uint8_t*)0x7fff001fef36 = t453;
    *(uint8_t*)0x7fff001fef35 = t454;
    *(uint8_t*)0x7fff001fef34 = t455;
    *(uint8_t*)0x7fff001fef33 = t456;
    *(uint8_t*)0x7fff001fef32 = t457;
    *(uint8_t*)0x7fff001fef31 = t458;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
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
    *(uint8_t*)0x7fff001fef7f = t466;
    *(uint8_t*)0x7fff001fef7e = t467;
    *(uint8_t*)0x7fff001fef7d = t468;
    *(uint8_t*)0x7fff001fef7c = t469;
    *(uint8_t*)0x7fff001fef7b = t470;
    *(uint8_t*)0x7fff001fef7a = t471;
    *(uint8_t*)0x7fff001fef79 = t472;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t473;
    *(uint8_t*)0x7fff001fefbe = t474;
    *(uint8_t*)0x7fff001fefbd = t475;
    *(uint8_t*)0x7fff001fefbc = t476;
    *(uint8_t*)0x7fff001fefbb = t477;
    *(uint8_t*)0x7fff001fefba = t478;
    *(uint8_t*)0x7fff001fefb9 = t479;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c9afb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18166a2f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18166a302: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807b8636: push rbp
    *(uint8_t*)0x7fff001fee37 = t473;
    *(uint8_t*)0x7fff001fee36 = t474;
    *(uint8_t*)0x7fff001fee35 = t475;
    *(uint8_t*)0x7fff001fee34 = t476;
    *(uint8_t*)0x7fff001fee33 = t477;
    *(uint8_t*)0x7fff001fee32 = t478;
    *(uint8_t*)0x7fff001fee31 = t479;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807b8649: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1807b86fc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b8703: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2989;

    // 0x1807b8717: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v2907;

    // 0x1807b873d: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v2963;

    // 0x1807b8753: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b875a: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3101;

    // 0x1807b876a: mov dword ptr [rbp - 0x4c], ecx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1807b87a8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b87af: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3209;

    // 0x1807b87bc: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1807b87d1: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xa5b398b7e63bfd10;

    // 0x1807b87e8: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xc5df3dacc9feea0c;

    // 0x1807b87ef: mov dword ptr [rbp - 0x44], edi
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1807b87fc: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xc5df3dacc9feea0b;

    // 0x1807b8829: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3359;

    // 0x1807b88ee: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3572;

    // 0x1807b8946: cmp r10, rax
    *(bytes<0>*)<sym> = t480;

    // 0x1807b894d: and r11d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1807b89f7: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3892;

    // 0x1807b8a37: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3975;

    // 0x1807b8a3f: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1807b8ae2: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t482;
    *(uint8_t*)0x7fff001fedae = t483;
    *(uint8_t*)0x7fff001fedad = t484;
    *(uint8_t*)0x7fff001fedac = t485;
    *(uint8_t*)0x7fff001fedab = t486;
    *(uint8_t*)0x7fff001fedaa = t487;
    *(uint8_t*)0x7fff001feda9 = t488;
    *(uint64_t*)0x7fff001feda8 = v4095;

    // 0x1807b8b44: cmp r15, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x1807b8b54: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4309;

    // 0x1807b8b60: cmp qword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = v3892;

    // 0x1807b8b80: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4380;

    // 0x1807b8bed: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t490;
    *(uint8_t*)0x7fff001fee16 = t491;
    *(uint8_t*)0x7fff001fee15 = t492;
    *(uint8_t*)0x7fff001fee14 = t493;
    *(uint8_t*)0x7fff001fee13 = t494;
    *(uint8_t*)0x7fff001fee12 = t495;
    *(uint8_t*)0x7fff001fee11 = t496;
    *(uint64_t*)0x7fff001fee10 = v4498;

    // 0x1807b8bfb: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t497;
    *(uint8_t*)0x7fff001feda6 = t498;
    *(uint8_t*)0x7fff001feda5 = t499;
    *(uint8_t*)0x7fff001feda4 = t500;
    *(uint8_t*)0x7fff001feda3 = t501;
    *(uint8_t*)0x7fff001feda2 = t502;
    *(uint8_t*)0x7fff001feda1 = t503;
    *(uint64_t*)0x7fff001feda0 = v3700;

    // 0x1807b8c0a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t504;
    *(uint8_t*)0x7fff001fedf6 = t505;
    *(uint8_t*)0x7fff001fedf5 = t506;
    *(uint8_t*)0x7fff001fedf4 = t507;
    *(uint8_t*)0x7fff001fedf3 = t508;
    *(uint8_t*)0x7fff001fedf2 = t509;
    *(uint8_t*)0x7fff001fedf1 = t510;
    *(uint64_t*)0x7fff001fedf0 = v4530;

    // 0x1807b8c21: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v4204;

    // 0x1807b8c25: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x35449e9ef6a498;

    // 0x1807b8cd5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4772;

    // 0x1807b8d1c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4855;

    // 0x1807b8d2b: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v4870;

    // 0x1807b8d41: mov qword ptr [rcx + rbx], r11
    *(uint64_t*)0x7fff001fed80 = v4885;

    // 0x1807b8d5f: cmp r13, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x1807b8d66: movzx ecx, dl
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x1807b8d69: and r14d, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x1807b8dd1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5075;

    // 0x1807b8f05: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t522;
    *(uint8_t*)0x7fff001fee46 = t523;
    *(uint8_t*)0x7fff001fee45 = t524;
    *(uint8_t*)0x7fff001fee44 = t525;
    *(uint8_t*)0x7fff001fee43 = t526;
    *(uint8_t*)0x7fff001fee42 = t527;
    *(uint8_t*)0x7fff001fee41 = t528;
    *(uint64_t*)0x7fff001fee40 = v5389;

    // 0x1807b8f09: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v5449;

    // 0x1807b8f36: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t536;
    *(uint8_t*)0x7fff001feec6 = t537;
    *(uint8_t*)0x7fff001feec5 = t538;
    *(uint8_t*)0x7fff001feec4 = t539;
    *(uint8_t*)0x7fff001feec3 = t540;
    *(uint8_t*)0x7fff001feec2 = t541;
    *(uint8_t*)0x7fff001feec1 = t542;
    *(uint64_t*)0x7fff001feec0 = v5515;

    // 0x1807b8f42: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t543;
    *(uint8_t*)0x7fff001fefbe = t544;
    *(uint8_t*)0x7fff001fefbd = t545;
    *(uint8_t*)0x7fff001fefbc = t546;
    *(uint8_t*)0x7fff001fefbb = t547;
    *(uint8_t*)0x7fff001fefba = t548;
    *(uint8_t*)0x7fff001fefb9 = t549;
    *(uint64_t*)0x7fff001fefb8 = v5534;

    // 0x1807b8fd5: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v5707;

    // 0x1807b8ffe: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v5750;

    // 0x180d82289: push rbp
    *(uint8_t*)0x7fff001fee37 = t564;
    *(uint8_t*)0x7fff001fee36 = t565;
    *(uint8_t*)0x7fff001fee35 = t566;
    *(uint8_t*)0x7fff001fee34 = t567;
    *(uint8_t*)0x7fff001fee33 = t568;
    *(uint8_t*)0x7fff001fee32 = t569;
    *(uint8_t*)0x7fff001fee31 = t570;
    *(uint64_t*)0x7fff001fee30 = v5965;

    // 0x180d82298: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t571;
    *(uint8_t*)0x7fff001fed1e = t572;
    *(uint8_t*)0x7fff001fed1d = t573;
    *(uint8_t*)0x7fff001fed1c = t574;
    *(uint8_t*)0x7fff001fed1b = t575;
    *(uint8_t*)0x7fff001fed1a = t576;
    *(uint8_t*)0x7fff001fed19 = t577;
    *(uint64_t*)0x7fff001fed18 = v5992;

    // 0x180d822a4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t578;
    *(uint8_t*)0x7fff001fed2e = t579;
    *(uint8_t*)0x7fff001fed2d = t580;
    *(uint8_t*)0x7fff001fed2c = t581;
    *(uint8_t*)0x7fff001fed2b = t582;
    *(uint8_t*)0x7fff001fed2a = t583;
    *(uint8_t*)0x7fff001fed29 = t584;
    *(uint64_t*)0x7fff001fed28 = v6005;

    // 0x180d822b0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t585;
    *(uint8_t*)0x7fff001fedb6 = t586;
    *(uint8_t*)0x7fff001fedb5 = t587;
    *(uint8_t*)0x7fff001fedb4 = t588;
    *(uint8_t*)0x7fff001fedb3 = t589;
    *(uint8_t*)0x7fff001fedb2 = t590;
    *(uint8_t*)0x7fff001fedb1 = t591;
    *(uint64_t*)0x7fff001fedb0 = v6018;

    // 0x180d822b9: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v6031;

    // 0x180d822c5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t592;
    *(uint8_t*)0x7fff001fee0e = t593;
    *(uint8_t*)0x7fff001fee0d = t594;
    *(uint8_t*)0x7fff001fee0c = t595;
    *(uint8_t*)0x7fff001fee0b = t596;
    *(uint8_t*)0x7fff001fee0a = t597;
    *(uint8_t*)0x7fff001fee09 = t598;
    *(uint64_t*)0x7fff001fee08 = v6044;

    // 0x180d822e8: cmp r8, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x180d822fe: cmp r8, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x180d8230d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t601;
    *(uint8_t*)0x7fff001fecae = t602;
    *(uint8_t*)0x7fff001fecad = t603;
    *(uint8_t*)0x7fff001fecac = t604;
    *(uint8_t*)0x7fff001fecab = t605;
    *(uint8_t*)0x7fff001fecaa = t606;
    *(uint8_t*)0x7fff001feca9 = t607;
    *(uint64_t*)0x7fff001feca8 = v6101;

    // 0x180d82339: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t608;
    *(uint8_t*)0x7fff001fed86 = t609;
    *(uint8_t*)0x7fff001fed85 = t610;
    *(uint8_t*)0x7fff001fed84 = t611;
    *(uint8_t*)0x7fff001fed83 = t612;
    *(uint8_t*)0x7fff001fed82 = t613;
    *(uint8_t*)0x7fff001fed81 = t614;
    *(uint64_t*)0x7fff001fed80 = v6141;

    // 0x180d82347: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6099;

    // 0x180d82359: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t615;
    *(uint8_t*)0x7fff001fecb6 = t616;
    *(uint8_t*)0x7fff001fecb5 = t617;
    *(uint8_t*)0x7fff001fecb4 = t618;
    *(uint8_t*)0x7fff001fecb3 = t619;
    *(uint8_t*)0x7fff001fecb2 = t620;
    *(uint8_t*)0x7fff001fecb1 = t621;
    *(uint64_t*)0x7fff001fecb0 = v6187;

    // 0x180d82368: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6200;

    // 0x180d82374: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t622;
    *(uint8_t*)0x7fff001fed26 = t623;
    *(uint8_t*)0x7fff001fed25 = t624;
    *(uint8_t*)0x7fff001fed24 = t625;
    *(uint8_t*)0x7fff001fed23 = t626;
    *(uint8_t*)0x7fff001fed22 = t627;
    *(uint8_t*)0x7fff001fed21 = t628;
    *(uint64_t*)0x7fff001fed20 = v6213;

    // 0x180d82383: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v6226;

    // 0x180d82392: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t629;
    *(uint8_t*)0x7fff001fed56 = t630;
    *(uint8_t*)0x7fff001fed55 = t631;
    *(uint8_t*)0x7fff001fed54 = t632;
    *(uint8_t*)0x7fff001fed53 = t633;
    *(uint8_t*)0x7fff001fed52 = t634;
    *(uint8_t*)0x7fff001fed51 = t635;
    *(uint64_t*)0x7fff001fed50 = v6239;

    // 0x180d823a1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6252;

    // 0x180d823a8: mov ecx, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t636;

    // 0x180d823b0: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t547;
    *(uint8_t*)0x7fff001fee02 = t548;
    *(uint8_t*)0x7fff001fee01 = t549;
    *(uint32_t*)0x7fff001fee00 = v6265;

    // 0x180d823cb: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t637;
    *(uint8_t*)0x7fff001fee1e = t638;
    *(uint8_t*)0x7fff001fee1d = t639;
    *(uint8_t*)0x7fff001fee1c = t640;
    *(uint8_t*)0x7fff001fee1b = t641;
    *(uint8_t*)0x7fff001fee1a = t642;
    *(uint8_t*)0x7fff001fee19 = t643;
    *(uint64_t*)0x7fff001fee18 = v6057;

    // 0x180d82416: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t644;
    *(uint8_t*)0x7fff001fee26 = t645;
    *(uint8_t*)0x7fff001fee25 = t646;
    *(uint8_t*)0x7fff001fee24 = t647;
    *(uint8_t*)0x7fff001fee23 = t648;
    *(uint8_t*)0x7fff001fee22 = t649;
    *(uint8_t*)0x7fff001fee21 = t650;
    *(uint64_t*)0x7fff001fee20 = v6358;

    // 0x180d82486: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8248c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180d824c8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d824cf: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180d82510: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82516: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d82586: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d825c5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d825e7: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v5457;

    // 0x180d8260f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82625: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8262a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d826a9: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v7052;

    // 0x180d826d5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7212;

    // 0x180d826f5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7266;

    // 0x180d8274d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7366;

    // 0x180d827d5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7521;

    // 0x180d827e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d827fa: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7466;

    // 0x180d8282a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8286d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d828a3: mov dword ptr [r11 + rdi], ecx
    *(uint8_t*)0x7fff001fed4f = t547;
    *(uint8_t*)0x7fff001fed4e = t548;
    *(uint8_t*)0x7fff001fed4d = t549;
    *(uint8_t*)0x7fff001fed4c = t651;
    *(uint32_t*)0x7fff001fed4c = v6265;

    // 0x180d828f7: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v7779;

    // 0x180d8297a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v8017;

    // 0x180d82994: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8299a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82a2c: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v8114;

    // 0x180d82a58: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x67;
    *(uint8_t*)0x7fff001fecfe = 0x6d;
    *(uint8_t*)0x7fff001fecfd = 0x3;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x53;
    *(uint8_t*)0x7fff001fecfa = 0x10;
    *(uint8_t*)0x7fff001fecf9 = 0x6f;
    *(uint64_t*)0x7fff001fecf8 = v8221;

    // 0x180d82aa9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9b61488a6be3ff90;

    // 0x180d82aaf: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8405;

    // 0x180d82ac4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8443;

    // 0x180d82aca: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8456;

    // 0x180d82bff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82c11: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8842;

    // 0x180d82c3c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t652;
    *(uint8_t*)0x7fff001fecd6 = t653;
    *(uint8_t*)0x7fff001fecd5 = t654;
    *(uint8_t*)0x7fff001fecd4 = t655;
    *(uint8_t*)0x7fff001fecd3 = t656;
    *(uint8_t*)0x7fff001fecd2 = t657;
    *(uint8_t*)0x7fff001fecd1 = t658;
    *(uint64_t*)0x7fff001fecd0 = v8877;

    // 0x180d82cb8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8502;

    // 0x180d82cfe: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t659;
    *(uint8_t*)0x7fff001fecc6 = t660;
    *(uint8_t*)0x7fff001fecc5 = t661;
    *(uint8_t*)0x7fff001fecc4 = t662;
    *(uint8_t*)0x7fff001fecc3 = t663;
    *(uint8_t*)0x7fff001fecc2 = t664;
    *(uint8_t*)0x7fff001fecc1 = t665;
    *(uint64_t*)0x7fff001fecc0 = v8693;

    // 0x180d82d4a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82d6f: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t666;
    *(uint8_t*)0x7fff001fecbe = t667;
    *(uint8_t*)0x7fff001fecbd = t668;
    *(uint8_t*)0x7fff001fecbc = t669;
    *(uint8_t*)0x7fff001fecbb = t670;
    *(uint8_t*)0x7fff001fecba = t671;
    *(uint8_t*)0x7fff001fecb9 = t672;
    *(uint64_t*)0x7fff001fecb8 = v9254;

    // 0x180d82db8: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t673;
    *(uint8_t*)0x7fff001fecce = t674;
    *(uint8_t*)0x7fff001feccd = t675;
    *(uint8_t*)0x7fff001feccc = t676;
    *(uint8_t*)0x7fff001feccb = t677;
    *(uint8_t*)0x7fff001fecca = t678;
    *(uint8_t*)0x7fff001fecc9 = t679;
    *(uint64_t*)0x7fff001fecc8 = v9325;

    // 0x180d82eb7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t680;
    *(uint8_t*)0x7fff001fecde = t681;
    *(uint8_t*)0x7fff001fecdd = t682;
    *(uint8_t*)0x7fff001fecdc = t683;
    *(uint8_t*)0x7fff001fecdb = t684;
    *(uint8_t*)0x7fff001fecda = t685;
    *(uint8_t*)0x7fff001fecd9 = t686;
    *(uint64_t*)0x7fff001fecd8 = v9619;

    // 0x180d82ed2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t687;
    *(uint8_t*)0x7fff001fed46 = t688;
    *(uint8_t*)0x7fff001fed45 = t689;
    *(uint8_t*)0x7fff001fed44 = t690;
    *(uint8_t*)0x7fff001fed43 = t691;
    *(uint8_t*)0x7fff001fed42 = t692;
    *(uint8_t*)0x7fff001fed41 = t693;
    *(uint64_t*)0x7fff001fed40 = v9646;

    // 0x180d82edc: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t694;
    *(uint8_t*)0x7fff001fece6 = t695;
    *(uint8_t*)0x7fff001fece5 = t696;
    *(uint8_t*)0x7fff001fece4 = t697;
    *(uint8_t*)0x7fff001fece3 = t698;
    *(uint8_t*)0x7fff001fece2 = t699;
    *(uint8_t*)0x7fff001fece1 = t700;
    *(uint64_t*)0x7fff001fece0 = v9665;

    // 0x180d82eed: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v9695;

    // 0x180d82f33: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x11;
    *(uint8_t*)0x7fff001fecee = 0x33;
    *(uint8_t*)0x7fff001feced = 0x35;
    *(uint8_t*)0x7fff001fecec = 0x11;
    *(uint8_t*)0x7fff001feceb = 0x3f;
    *(uint8_t*)0x7fff001fecea = 0xb5;
    *(uint8_t*)0x7fff001fece9 = 0xc6;
    *(uint64_t*)0x7fff001fece8 = v9775;

    // 0x180d82f47: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9797;

    // 0x180d82f77: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0x86;
    *(uint8_t*)0x7fff001fed8d = 0x26;
    *(uint8_t*)0x7fff001fed8c = 0x2b;
    *(uint8_t*)0x7fff001fed8b = 0xb4;
    *(uint8_t*)0x7fff001fed8a = 0x2b;
    *(uint8_t*)0x7fff001fed89 = 0xf9;
    *(uint64_t*)0x7fff001fed88 = v9866;

    // 0x180d8309b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b0c575b79daa050;

    // 0x180d830ab: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10232;

    // 0x180d83154: mov ecx, eax
    *(bytes<0>*)<sym> = t701;

    // 0x180d8315d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10454;

    // 0x180d83174: movzx ecx, cl
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x180d83177: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t704;
    *(uint8_t*)0x7fff001fedce = t705;
    *(uint8_t*)0x7fff001fedcd = t706;
    *(uint8_t*)0x7fff001fedcc = t707;
    *(uint8_t*)0x7fff001fedcb = t708;
    *(uint8_t*)0x7fff001fedca = t709;
    *(uint8_t*)0x7fff001fedc9 = t710;
    *(uint64_t*)0x7fff001fedc8 = v10481;

    // 0x180d83192: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xbf;
    *(uint8_t*)0x7fff001fecf6 = 0x2;
    *(uint8_t*)0x7fff001fecf5 = 0x24;
    *(uint8_t*)0x7fff001fecf4 = 0xb3;
    *(uint8_t*)0x7fff001fecf3 = 0x43;
    *(uint8_t*)0x7fff001fecf2 = 0xaf;
    *(uint8_t*)0x7fff001fecf1 = 0x32;
    *(uint64_t*)0x7fff001fecf0 = v10514;

    // 0x180d831e2: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x34;
    *(uint8_t*)0x7fff001fed0e = 0x5f;
    *(uint8_t*)0x7fff001fed0d = 0x4d;
    *(uint8_t*)0x7fff001fed0c = 0x9a;
    *(uint8_t*)0x7fff001fed0b = 0x4c;
    *(uint8_t*)0x7fff001fed0a = 0x6a;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v10610;

    // 0x180d8323a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10708;

    // 0x180d8326d: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10308;

    // 0x180d83366: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11092;

    // 0x180d8337e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcf9a1f019759dbea;

    // 0x180d833c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x47fc9d8a79ad0d98;

    // 0x180d83404: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xccdf70db7b55f708;

    // 0x180d8348e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11310;

    // 0x180d8349c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t711;
    *(uint8_t*)0x7fff001feda6 = t712;
    *(uint8_t*)0x7fff001feda5 = t713;
    *(uint8_t*)0x7fff001feda4 = t714;
    *(uint8_t*)0x7fff001feda3 = t715;
    *(uint8_t*)0x7fff001feda2 = t716;
    *(uint8_t*)0x7fff001feda1 = t717;
    *(uint64_t*)0x7fff001feda0 = v11481;

    // 0x180d834d8: movzx ecx, r8b
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x180d834dc: movzx eax, al
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x180d834df: and eax, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x180d834e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t723;
    *(uint8_t*)0x7fff001fedee = t724;
    *(uint8_t*)0x7fff001feded = t725;
    *(uint8_t*)0x7fff001fedec = t726;
    *(uint8_t*)0x7fff001fedeb = t727;
    *(uint8_t*)0x7fff001fedea = t728;
    *(uint8_t*)0x7fff001fede9 = t729;
    *(uint64_t*)0x7fff001fede8 = v11564;

    // 0x180d834f3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t730;
    *(uint8_t*)0x7fff001fed86 = t731;
    *(uint8_t*)0x7fff001fed85 = t732;
    *(uint8_t*)0x7fff001fed84 = t733;
    *(uint8_t*)0x7fff001fed83 = t708;
    *(uint8_t*)0x7fff001fed82 = t709;
    *(uint8_t*)0x7fff001fed81 = t710;
    *(uint64_t*)0x7fff001fed80 = v11586;

    // 0x180d8350e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11622;

    // 0x180d83526: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v11646;

    // 0x180d8352d: or eax, r8d
    *(bytes<0>*)<sym> = t734;

    // 0x180d83530: and eax, ecx
    *(bytes<0>*)<sym> = t735;

    // 0x180d8353c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t736;
    *(uint8_t*)0x7fff001fed7e = t737;
    *(uint8_t*)0x7fff001fed7d = t738;
    *(uint8_t*)0x7fff001fed7c = t739;
    *(uint8_t*)0x7fff001fed7b = t740;
    *(uint8_t*)0x7fff001fed7a = t741;
    *(uint8_t*)0x7fff001fed79 = t742;
    *(uint64_t*)0x7fff001fed78 = v11693;

    // 0x180d835d9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t743;
    *(uint8_t*)0x7fff001fee16 = t744;
    *(uint8_t*)0x7fff001fee15 = t745;
    *(uint8_t*)0x7fff001fee14 = t746;
    *(uint8_t*)0x7fff001fee13 = t747;
    *(uint8_t*)0x7fff001fee12 = t748;
    *(uint8_t*)0x7fff001fee11 = t749;
    *(uint64_t*)0x7fff001fee10 = v11857;

    // 0x180d835ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11886;

    // 0x180d835fa: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t750;
    *(uint8_t*)0x7fff001fed96 = t751;
    *(uint8_t*)0x7fff001fed95 = t752;
    *(uint8_t*)0x7fff001fed94 = t753;
    *(uint8_t*)0x7fff001fed93 = t754;
    *(uint8_t*)0x7fff001fed92 = t755;
    *(uint8_t*)0x7fff001fed91 = t756;
    *(uint64_t*)0x7fff001fed90 = v11853;

    // 0x180d83635: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180d83660: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xff800100;

    // 0x180d8366a: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x180d83696: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t757;
    *(uint8_t*)0x7fff001fed9e = t758;
    *(uint8_t*)0x7fff001fed9d = t759;
    *(uint8_t*)0x7fff001fed9c = t760;
    *(uint8_t*)0x7fff001fed9b = t761;
    *(uint8_t*)0x7fff001fed9a = t762;
    *(uint8_t*)0x7fff001fed99 = t763;
    *(uint64_t*)0x7fff001fed98 = v12144;

    // 0x180d83766: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12410;

    // 0x180d837a3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x180d837ca: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d837d0: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d83845: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t764;
    *(uint8_t*)0x7fff001fee26 = t765;
    *(uint8_t*)0x7fff001fee25 = t766;
    *(uint8_t*)0x7fff001fee24 = t767;
    *(uint8_t*)0x7fff001fee23 = t768;
    *(uint8_t*)0x7fff001fee22 = t769;
    *(uint8_t*)0x7fff001fee21 = t770;
    *(uint64_t*)0x7fff001fee20 = v12761;

    // 0x180d838e6: and eax, r13d
    *(bytes<0>*)<sym> = t771;

    // 0x180d838e9: add eax, eax
    *(bytes<0>*)<sym> = t772;

    // 0x180d838eb: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t773;

    // 0x180d838f4: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = t774;
    *(uint8_t*)0x7fff001fee0a = t775;
    *(uint8_t*)0x7fff001fee09 = t776;
    *(uint32_t*)0x7fff001fee08 = v13003;

    // 0x180d838f7: sub ecx, eax
    *(bytes<0>*)<sym> = t777;

    // 0x180d838fc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t778;
    *(uint8_t*)0x7fff001fee1e = t779;
    *(uint8_t*)0x7fff001fee1d = t780;
    *(uint8_t*)0x7fff001fee1c = t781;
    *(uint8_t*)0x7fff001fee1b = t782;
    *(uint8_t*)0x7fff001fee1a = t783;
    *(uint8_t*)0x7fff001fee19 = t784;
    *(uint64_t*)0x7fff001fee18 = v13018;

    // 0x180d8390e: and r9d, eax
    *(bytes<0>*)<sym> = t785;

    // 0x180d83911: mov eax, r13d
    *(bytes<0>*)<sym> = t786;

    // 0x180d83919: and eax, esi
    *(bytes<0>*)<sym> = t787;

    // 0x180d8391b: and edx, esi
    *(bytes<0>*)<sym> = t788;

    // 0x180d8391d: and r8d, esi
    *(bytes<0>*)<sym> = t789;

    // 0x180d8392e: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t790;

    // 0x180d83932: and ecx, esi
    *(bytes<0>*)<sym> = t791;

    // 0x180d83936: cmp eax, edx
    *(bytes<0>*)<sym> = t792;

    // 0x180d8393f: cmp r8d, edx
    *(bytes<0>*)<sym> = t793;

    // 0x180d83946: add r10d, edi
    *(bytes<0>*)<sym> = t794;

    // 0x180d83951: and ebx, eax
    *(bytes<0>*)<sym> = t795;

    // 0x180d83953: sub r10d, r9d
    *(bytes<0>*)<sym> = t796;

    // 0x180d83956: sub r10d, r14d
    *(bytes<0>*)<sym> = t797;

    // 0x180d83959: and eax, r10d
    *(bytes<0>*)<sym> = t798;

    // 0x180d8395c: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t799;
    *(uint8_t*)0x7fff001fee12 = t800;
    *(uint8_t*)0x7fff001fee11 = t801;
    *(uint32_t*)0x7fff001fee10 = v13196;

    // 0x180d83986: cmp ecx, ebx
    *(bytes<0>*)<sym> = t802;

    // 0x180d839a0: mov qword ptr [r12 + r13], rcx
    *(uint8_t*)0x7fff001fec9f = t803;
    *(uint8_t*)0x7fff001fec9e = t804;
    *(uint8_t*)0x7fff001fec9d = t805;
    *(uint8_t*)0x7fff001fec9c = t806;
    *(uint8_t*)0x7fff001fec9b = t807;
    *(uint8_t*)0x7fff001fec9a = t808;
    *(uint8_t*)0x7fff001fec99 = t809;
    *(uint64_t*)0x7fff001fec98 = v13285;

    // 0x180d839a4: add r11d, edi
    *(bytes<0>*)<sym> = t810;

    // 0x180d839a9: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t811;

    // 0x180d839b3: and ecx, edi
    *(bytes<0>*)<sym> = t812;

    // 0x180d839b5: or ecx, edx
    *(bytes<0>*)<sym> = t813;

    // 0x180d839b9: cmp dword ptr [rbp - 0x20], ebx
    *(bytes<0>*)<sym> = t814;

    // 0x180d839bf: add r9d, r14d
    *(bytes<0>*)<sym> = t815;

    // 0x180d839c2: neg r9d
    *(bytes<0>*)<sym> = t816;

    // 0x180d839c7: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t817;

    // 0x180d839d2: and edi, r14d
    *(bytes<0>*)<sym> = t818;

    // 0x180d839d5: or edi, edx
    *(bytes<0>*)<sym> = t819;

    // 0x180d839d9: add eax, r10d
    *(bytes<0>*)<sym> = t820;

    // 0x180d839dc: add eax, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x180d839de: sub eax, edi
    *(bytes<0>*)<sym> = t822;

    // 0x180d83a0a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t823;
    *(uint8_t*)0x7fff001fedfe = t824;
    *(uint8_t*)0x7fff001fedfd = t825;
    *(uint8_t*)0x7fff001fedfc = t826;
    *(uint8_t*)0x7fff001fedfb = t827;
    *(uint8_t*)0x7fff001fedfa = t828;
    *(uint8_t*)0x7fff001fedf9 = t829;
    *(uint64_t*)0x7fff001fedf8 = v13488;

    // 0x180d83a2a: and r8d, eax
    *(bytes<0>*)<sym> = t830;

    // 0x180d83a3a: and r9d, esi
    *(bytes<0>*)<sym> = t831;

    // 0x180d83a41: and r11d, esi
    *(bytes<0>*)<sym> = t832;

    // 0x180d83a64: add eax, esi
    *(bytes<0>*)<sym> = t833;

    // 0x180d83a68: cmp edx, r9d
    *(bytes<0>*)<sym> = t834;

    // 0x180d83a74: cmp r11d, edx
    *(bytes<0>*)<sym> = t835;

    // 0x180d83a7b: add eax, ebx
    *(bytes<0>*)<sym> = t836;

    // 0x180d83a7f: and edx, r12d
    *(bytes<0>*)<sym> = t837;

    // 0x180d83a82: sub eax, r8d
    *(bytes<0>*)<sym> = t838;

    // 0x180d83a85: sub eax, r9d
    *(bytes<0>*)<sym> = t839;

    // 0x180d83a88: and r12d, eax
    *(bytes<0>*)<sym> = t840;

    // 0x180d83aaa: cmp r14d, edx
    *(bytes<0>*)<sym> = t841;

    // 0x180d83ab0: add esi, ebx
    *(bytes<0>*)<sym> = t842;

    // 0x180d83ab2: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t843;

    // 0x180d83ac1: cmp r12d, edx
    *(bytes<0>*)<sym> = t844;

    // 0x180d83ad2: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t845;
    *(uint8_t*)0x7fff001fee46 = t846;
    *(uint8_t*)0x7fff001fee45 = t847;
    *(uint8_t*)0x7fff001fee44 = t848;
    *(uint8_t*)0x7fff001fee43 = t849;
    *(uint8_t*)0x7fff001fee42 = t850;
    *(uint8_t*)0x7fff001fee41 = t851;
    *(uint64_t*)0x7fff001fee40 = v13792;

    // 0x180d83adc: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t852;
    *(uint8_t*)0x7fff001fee7e = t853;
    *(uint8_t*)0x7fff001fee7d = t854;
    *(uint8_t*)0x7fff001fee7c = t855;
    *(uint8_t*)0x7fff001fee7b = t856;
    *(uint8_t*)0x7fff001fee7a = t857;
    *(uint8_t*)0x7fff001fee79 = t858;
    *(uint64_t*)0x7fff001fee78 = v13805;

    // 0x180d83ae4: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t859;
    *(uint8_t*)0x7fff001feebe = t860;
    *(uint8_t*)0x7fff001feebd = t861;
    *(uint8_t*)0x7fff001feebc = t862;
    *(uint8_t*)0x7fff001feebb = t863;
    *(uint8_t*)0x7fff001feeba = t864;
    *(uint8_t*)0x7fff001feeb9 = t865;
    *(uint64_t*)0x7fff001feeb8 = v13818;

    // 0x180d83ae8: mov qword ptr [rcx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t866;
    *(uint8_t*)0x7fff001feec6 = t867;
    *(uint8_t*)0x7fff001feec5 = t868;
    *(uint8_t*)0x7fff001feec4 = t869;
    *(uint8_t*)0x7fff001feec3 = t870;
    *(uint8_t*)0x7fff001feec2 = t871;
    *(uint8_t*)0x7fff001feec1 = t872;
    *(uint64_t*)0x7fff001feec0 = v12972;

    // 0x180d83af2: add r8d, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x180d83af5: neg r8d
    *(bytes<0>*)<sym> = t874;

    // 0x180d83af8: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t875;

    // 0x180d83b20: movzx eax, al
    *(bytes<0>*)<sym> = t876;
    *(bytes<0>*)<sym> = t877;

    // 0x180d83b2d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t878;
    *(uint8_t*)0x7fff001fee1e = t879;
    *(uint8_t*)0x7fff001fee1d = t880;
    *(uint8_t*)0x7fff001fee1c = t881;
    *(uint8_t*)0x7fff001fee1b = t882;
    *(uint8_t*)0x7fff001fee1a = t883;
    *(uint8_t*)0x7fff001fee19 = t884;
    *(uint64_t*)0x7fff001fee18 = v13937;

    // 0x180d83b53: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t885;
    *(uint8_t*)0x7fff001fed56 = t886;
    *(uint8_t*)0x7fff001fed55 = t887;
    *(uint8_t*)0x7fff001fed54 = t888;
    *(uint8_t*)0x7fff001fed53 = t889;
    *(uint8_t*)0x7fff001fed52 = t890;
    *(uint8_t*)0x7fff001fed51 = t891;
    *(uint64_t*)0x7fff001fed50 = v13977;

    // 0x180d83b8c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14054;

    // 0x180d83bb9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t892;
    *(uint8_t*)0x7fff001fee16 = t893;
    *(uint8_t*)0x7fff001fee15 = t894;
    *(uint8_t*)0x7fff001fee14 = t895;
    *(uint8_t*)0x7fff001fee13 = t896;
    *(uint8_t*)0x7fff001fee12 = t897;
    *(uint8_t*)0x7fff001fee11 = t898;
    *(uint64_t*)0x7fff001fee10 = v14105;

    // 0x180d83bc1: and eax, edx
    *(bytes<0>*)<sym> = t899;

    // 0x180d83bc3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t900;
    *(uint8_t*)0x7fff001fedee = t901;
    *(uint8_t*)0x7fff001feded = t902;
    *(uint8_t*)0x7fff001fedec = t903;
    *(uint8_t*)0x7fff001fedeb = t904;
    *(uint8_t*)0x7fff001fedea = t905;
    *(uint8_t*)0x7fff001fede9 = t906;
    *(uint64_t*)0x7fff001fede8 = v14125;

    // 0x180d83bca: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14143;

    // 0x180d83bd5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14162;

    // 0x180d83c0a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14211;

    // 0x180d83c25: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t907;
    *(uint8_t*)0x7fff001fee0e = t908;
    *(uint8_t*)0x7fff001fee0d = t909;
    *(uint8_t*)0x7fff001fee0c = t910;
    *(uint8_t*)0x7fff001fee0b = t911;
    *(uint8_t*)0x7fff001fee0a = t912;
    *(uint8_t*)0x7fff001fee09 = t913;
    *(uint64_t*)0x7fff001fee08 = v14244;

    // 0x180d83cbd: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t914;
    *(uint8_t*)0x7fff001fef0e = t915;
    *(uint8_t*)0x7fff001fef0d = t916;
    *(uint8_t*)0x7fff001fef0c = t917;
    *(uint8_t*)0x7fff001fef0b = t918;
    *(uint8_t*)0x7fff001fef0a = t919;
    *(uint8_t*)0x7fff001fef09 = t920;
    *(uint64_t*)0x7fff001fef08 = v14440;

    // 0x180d83ce0: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t921;
    *(uint8_t*)0x7fff001fef3e = t922;
    *(uint8_t*)0x7fff001fef3d = t923;
    *(uint8_t*)0x7fff001fef3c = t924;
    *(uint8_t*)0x7fff001fef3b = t925;
    *(uint8_t*)0x7fff001fef3a = t926;
    *(uint8_t*)0x7fff001fef39 = t927;
    *(uint64_t*)0x7fff001fef38 = v14486;

    // 0x180d83d05: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t928;
    *(uint8_t*)0x7fff001fef66 = t929;
    *(uint8_t*)0x7fff001fef65 = t930;
    *(uint8_t*)0x7fff001fef64 = t931;
    *(uint8_t*)0x7fff001fef63 = t932;
    *(uint8_t*)0x7fff001fef62 = t933;
    *(uint8_t*)0x7fff001fef61 = t934;
    *(uint64_t*)0x7fff001fef60 = v14543;

    // 0x180d83d3f: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14626;

    // 0x180d83d5e: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t935;
    *(uint8_t*)0x7fff001fefde = t936;
    *(uint8_t*)0x7fff001fefdd = t937;
    *(uint8_t*)0x7fff001fefdc = t938;
    *(uint8_t*)0x7fff001fefdb = t939;
    *(uint8_t*)0x7fff001fefda = t940;
    *(uint8_t*)0x7fff001fefd9 = t941;
    *(uint64_t*)0x7fff001fefd8 = v14655;

    // 0x1803c90e2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1803c90e7;

    // 0x1803c90ef: call 0x1800cb35e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1803c90f4;

    // 0x1800cb35e: push r15
    *(uint8_t*)0x7fff001feff7 = t942;
    *(uint8_t*)0x7fff001feff6 = t943;
    *(uint8_t*)0x7fff001feff5 = t944;
    *(uint8_t*)0x7fff001feff4 = t945;
    *(uint8_t*)0x7fff001feff3 = t946;
    *(uint8_t*)0x7fff001feff2 = t947;
    *(uint8_t*)0x7fff001feff1 = t948;
    *(uint64_t*)0x7fff001feff0 = v14826;

    // 0x1800cb360: push r14
    *(uint8_t*)0x7fff001fefef = t949;
    *(uint8_t*)0x7fff001fefee = t950;
    *(uint8_t*)0x7fff001fefed = t951;
    *(uint8_t*)0x7fff001fefec = t952;
    *(uint8_t*)0x7fff001fefeb = t953;
    *(uint8_t*)0x7fff001fefea = t954;
    *(uint8_t*)0x7fff001fefe9 = t955;
    *(uint64_t*)0x7fff001fefe8 = v14830;

    // 0x1800cb362: push r12
    *(uint8_t*)0x7fff001fefe7 = t956;
    *(uint8_t*)0x7fff001fefe6 = t957;
    *(uint8_t*)0x7fff001fefe5 = t958;
    *(uint8_t*)0x7fff001fefe4 = t959;
    *(uint8_t*)0x7fff001fefe3 = t960;
    *(uint8_t*)0x7fff001fefe2 = t961;
    *(uint8_t*)0x7fff001fefe1 = t962;
    *(uint64_t*)0x7fff001fefe0 = v14840;

    // 0x1800cb364: push rsi
    *(uint8_t*)0x7fff001fefdf = t963;
    *(uint8_t*)0x7fff001fefde = t964;
    *(uint8_t*)0x7fff001fefdd = t965;
    *(uint8_t*)0x7fff001fefdc = t966;
    *(uint8_t*)0x7fff001fefdb = t967;
    *(uint8_t*)0x7fff001fefda = t968;
    *(uint8_t*)0x7fff001fefd9 = t969;
    *(uint64_t*)0x7fff001fefd8 = v14846;

    // 0x1800cb365: push rdi
    *(uint8_t*)0x7fff001fefd7 = t970;
    *(uint8_t*)0x7fff001fefd6 = t971;
    *(uint8_t*)0x7fff001fefd5 = t972;
    *(uint8_t*)0x7fff001fefd4 = t973;
    *(uint8_t*)0x7fff001fefd3 = t974;
    *(uint8_t*)0x7fff001fefd2 = t975;
    *(uint8_t*)0x7fff001fefd1 = t976;
    *(uint64_t*)0x7fff001fefd0 = v14804;

    // 0x1800cb366: push rbx
    *(uint8_t*)0x7fff001fefcf = t977;
    *(uint8_t*)0x7fff001fefce = t978;
    *(uint8_t*)0x7fff001fefcd = t979;
    *(uint8_t*)0x7fff001fefcc = t980;
    *(uint8_t*)0x7fff001fefcb = t981;
    *(uint8_t*)0x7fff001fefca = t982;
    *(uint8_t*)0x7fff001fefc9 = t983;
    *(uint64_t*)0x7fff001fefc8 = v14838;

    // 0x1800cb3f4: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xb3;
    *(uint64_t*)0x7fff001fef88 = 0x1800cb3f7;

    // 0xa375d6adeb356eb9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t984;
    *(uint8_t*)0xf827bf9e19b2a65f = t984;

    // 0xa375d6adeb356ebb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t985;
    *(uint8_t*)0xf827bf9e19b2a65f = t985;

    // 0xa375d6adeb356ebd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t986;
    *(uint8_t*)0xf827bf9e19b2a65f = t986;

    // 0xa375d6adeb356ebf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t987;
    *(uint8_t*)0xf827bf9e19b2a65f = t987;

    // 0xa375d6adeb356ec1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t988;
    *(uint8_t*)0xf827bf9e19b2a65f = t988;

    // 0xa375d6adeb356ec3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t989;
    *(uint8_t*)0xf827bf9e19b2a65f = t989;

    // 0xa375d6adeb356ec5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t990;
    *(uint8_t*)0xf827bf9e19b2a65f = t990;

    // 0xa375d6adeb356ec7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t991;
    *(uint8_t*)0xf827bf9e19b2a65f = t991;

    // 0xa375d6adeb356ec9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t992;
    *(uint8_t*)0xf827bf9e19b2a65f = t992;

    // 0xa375d6adeb356ecb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t993;
    *(uint8_t*)0xf827bf9e19b2a65f = t993;

    // 0xa375d6adeb356ecd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t994;
    *(uint8_t*)0xf827bf9e19b2a65f = t994;

    // 0xa375d6adeb356ecf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t995;
    *(uint8_t*)0xf827bf9e19b2a65f = t995;

    // 0xa375d6adeb356ed1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t996;
    *(uint8_t*)0xf827bf9e19b2a65f = t996;

    // 0xa375d6adeb356ed3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t997;
    *(uint8_t*)0xf827bf9e19b2a65f = t997;

    // 0xa375d6adeb356ed5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t998;
    *(uint8_t*)0xf827bf9e19b2a65f = t998;

    // 0xa375d6adeb356ed7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t999;
    *(uint8_t*)0xf827bf9e19b2a65f = t999;

    // 0xa375d6adeb356ed9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1000;
    *(uint8_t*)0xf827bf9e19b2a65f = t1000;

    // 0xa375d6adeb356edb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1001;
    *(uint8_t*)0xf827bf9e19b2a65f = t1001;

    // 0xa375d6adeb356edd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1002;
    *(uint8_t*)0xf827bf9e19b2a65f = t1002;

    // 0xa375d6adeb356edf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1003;
    *(uint8_t*)0xf827bf9e19b2a65f = t1003;

    // 0xa375d6adeb356ee1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1004;
    *(uint8_t*)0xf827bf9e19b2a65f = t1004;

    // 0xa375d6adeb356ee3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1005;
    *(uint8_t*)0xf827bf9e19b2a65f = t1005;

    // 0xa375d6adeb356ee5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1006;
    *(uint8_t*)0xf827bf9e19b2a65f = t1006;

    // 0xa375d6adeb356ee7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1007;
    *(uint8_t*)0xf827bf9e19b2a65f = t1007;

    // 0xa375d6adeb356ee9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1008;
    *(uint8_t*)0xf827bf9e19b2a65f = t1008;

    // 0xa375d6adeb356eeb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1009;
    *(uint8_t*)0xf827bf9e19b2a65f = t1009;

    // 0xa375d6adeb356eed: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1010;
    *(uint8_t*)0xf827bf9e19b2a65f = t1010;

    // 0xa375d6adeb356eef: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1011;
    *(uint8_t*)0xf827bf9e19b2a65f = t1011;

    // 0xa375d6adeb356ef1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1012;
    *(uint8_t*)0xf827bf9e19b2a65f = t1012;

    // 0xa375d6adeb356ef3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1013;
    *(uint8_t*)0xf827bf9e19b2a65f = t1013;

    // 0xa375d6adeb356ef5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1014;
    *(uint8_t*)0xf827bf9e19b2a65f = t1014;

    // 0xa375d6adeb356ef7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1015;
    *(uint8_t*)0xf827bf9e19b2a65f = t1015;

    // 0xa375d6adeb356ef9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1016;
    *(uint8_t*)0xf827bf9e19b2a65f = t1016;

    // 0xa375d6adeb356efb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1017;
    *(uint8_t*)0xf827bf9e19b2a65f = t1017;

    // 0xa375d6adeb356efd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1018;
    *(uint8_t*)0xf827bf9e19b2a65f = t1018;

    // 0xa375d6adeb356eff: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1019;
    *(uint8_t*)0xf827bf9e19b2a65f = t1019;

    // 0xa375d6adeb356f01: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1020;
    *(uint8_t*)0xf827bf9e19b2a65f = t1020;

    // 0xa375d6adeb356f03: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1021;
    *(uint8_t*)0xf827bf9e19b2a65f = t1021;

    // 0xa375d6adeb356f05: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1022;
    *(uint8_t*)0xf827bf9e19b2a65f = t1022;

    // 0xa375d6adeb356f07: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1023;
    *(uint8_t*)0xf827bf9e19b2a65f = t1023;

    // 0xa375d6adeb356f09: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1024;
    *(uint8_t*)0xf827bf9e19b2a65f = t1024;
```
