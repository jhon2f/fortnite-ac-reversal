# Devirtualized pseudocode — chain driver_1403e3ecc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e3ecc` |
| seed | `0x859b01ced8214b30` |
| insns_emulated | `4000` |
| expected_insns | `1671` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x90460cb12896cbd7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1580 |
| raw mem_writes | 6182 |
| stmts after lifting | 3368 |
| constant-only writes before fold | 1816 |
| constant-only writes after fold  | 1816 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1029 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x90460cb12896ba5d
   rcx = 0xeae625f85a037608
   rdx = 0x524516c6350c1014
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x90460cb12896cbd9
```

## CSE common sub-expressions

```
    t1 = (v2843 * v2792)
    t2 = (v2851 ^ v2849)
    t3 = (v2866 * v2849)
    t4 = (v2877 >> 0x3c)
    t5 = (v2886 >> 0x20)
    t6 = (v2888 >> (zext<64>(extract<7:0>(v2879)) & 0x3f))
    t7 = zext<?>(v2902)
    t8 = zext<?>(v2910)
    t9 = (v2853 ^ v2915)
   t10 = (v2917 * v2915)
   t11 = (v2928 >> 0x3c)
   t12 = (v2937 >> 0x20)
   t13 = (v2939 >> (zext<64>(extract<7:0>(v2930)) & 0x3f))
   t14 = zext<?>(v2955)
   t15 = (v2963 * v2828)
   t16 = zext<?>(v2969)
   t17 = zext<?>(v2974)
   t18 = concat(extract<63:8>(v2982), (extract<7:0>(v2974) ^ 0xdb))
   t19 = concat(extract<63:8>(v2982), ((extract<7:0>(v2974) ^ 0xdb) + 0xdc))
   t20 = zext<?>(v3010)
   t21 = zext<?>(v3013)
   t22 = concat(extract<63:8>(v2975), (extract<7:0>(v2974) ^ 0x39))
   t23 = concat(extract<63:8>(v2975), ((extract<7:0>(v2974) ^ 0x39) + 0x3e))
   t24 = zext<?>(v3036)
   t25 = zext<?>(v3046)
   t26 = zext<?>(v3049)
   t27 = zext<?>(v3065)
   t28 = (v3133 * v3066)
   t29 = (v4288 * v2792)
   t30 = zext<?>(v4294)
   t31 = zext<?>(v4297)
   t32 = zext<?>(v4307)
   t33 = zext<?>(v4312)
   t34 = (v4351 >> 0x1f)
   t35 = zext<?>(v4360)
   t36 = zext<?>(v4363)
   t37 = concat(0x0, (((~(v4380) & ~(v4384)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4388)
   t39 = zext<?>(v4397)
   t40 = (v4398 << 0x1f)
   t41 = (v4313 | v4402)
   t42 = zext<?>(v4416)
   t43 = (v4431 >> 0x3e)
   t44 = concat(0x0, extract<7:0>(v4433))
   t45 = concat(extract<63:8>(v4417), (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0))
   t46 = concat(extract<63:8>(v4364), ((v4463 == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, ((((~(v4380) & ~(v4384)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)))
   t48 = concat(0x0, (((((~(v4380) & ~(v4384)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, ((((((~(v4380) & ~(v4384)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4433)))
   t50 = zext<?>(v4490)
   t51 = (v4491 << 0x3e)
   t52 = (v4409 & v4500)
   t53 = (v4502 - v4265)
   t54 = (v4509 + v4493)
   t55 = (v4517 - v4284)
   t56 = zext<?>(v4644)
   t57 = zext<?>(v4647)
   t58 = concat(0x0, (((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4690)
   t60 = zext<?>(v4707)
   t61 = (v4699 << 0x1f)
   t62 = (v4648 | v4715)
   t63 = concat(0xe4, (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0))
   t64 = concat(extract<63:8>(v4715), ((v4759 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, ((((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)))
   t66 = concat(0x0, (((((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)) | (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0)))
   t67 = concat(0x0, ((((((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)) | (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4433)))
   t68 = (v4722 & v4500)
   t69 = zext<?>(v4793)
   t70 = (v4794 << 0x3e)
   t71 = (v4785 | v4796)
   t72 = (v4821 - v4803)
   t73 = zext<?>(v4852)
   t74 = zext<?>(v4860)
   t75 = zext<?>(v4867)
   t76 = zext<?>(v4876)
   t77 = zext<?>(v4896)
   t78 = zext<?>(v4904)
   t79 = zext<?>(v4941)
   t80 = zext<?>(v4946)
   t81 = zext<?>(v4954)
   t82 = zext<?>(v4965)
   t83 = concat(0x0, (((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, (((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v5007)
   t86 = zext<?>(v5018)
   t87 = zext<?>(v5026)
   t88 = zext<?>(v5035)
   t89 = zext<?>(v5044)
   t90 = zext<?>(v5052)
   t91 = zext<?>(v5060)
   t92 = zext<?>(v5084)
   t93 = zext<?>(v5087)
   t94 = zext<?>(v5095)
   t95 = concat(extract<63:8>(v4897), (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5113)
   t97 = concat(0xe4, ((v5127 == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, ((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)))
   t99 = concat(0x0, (((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0)))
  t100 = concat(extract<63:8>(v4897), (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5155)
  t102 = zext<?>(v5164)
  t103 = concat(extract<63:8>(v5019), ((v5178 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, ((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, (((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) | (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, ((((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) | (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5095)))
  t107 = concat(extract<63:8>(v5088), extract<7:0>(v5087))
  t108 = concat(extract<63:8>(v5088), (extract<7:0>(v5087) + (((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))))
  t109 = concat(extract<63:8>(v5088), ((extract<7:0>(v5087) + (((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))) - ((((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) | (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5095))))
  t110 = zext<?>(v5229)
  t111 = zext<?>(v5232)
  t112 = zext<?>(v5242)
  t113 = zext<?>(v5250)
  t114 = (v5313 ^ v5309)
  t115 = (v5315 * v5309)
  t116 = (v5326 >> 0x3c)
  t117 = (v5335 >> 0x20)
  t118 = (v5337 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
  t119 = (v5344 ^ v5322)
  t120 = (v5361 * v5309)
  t121 = (v5374 ^ v5372)
  t122 = (v5378 * v5372)
  t123 = (v5389 >> 0x3c)
  t124 = (v5398 >> 0x20)
  t125 = (v5400 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
  t126 = (v5407 ^ v5385)
  t127 = (v5414 * v5372)
  t128 = (v5421 ^ v5368)
  t129 = concat(0x0, ((v5492 == 0) ? 0x1 : 0x0))
  t130 = concat(0x0, ((v5492 == 1) ? 0x1 : 0x0))
  t131 = (v5515 ^ v5513)
  t132 = (v5519 * v5513)
  t133 = (v5530 >> 0x3c)
  t134 = (v5539 >> 0x20)
  t135 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
  t136 = (v5548 ^ v5526)
  t137 = (v5555 * v5513)
  t138 = (v5562 ^ v5368)
  t139 = concat(0x0, ((v5588 == 0) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v5376), ((v5588 == 1) ? 0x1 : 0x0))
  t141 = (v5517 ^ v5609)
  t142 = (v5611 * v5609)
  t143 = (v5622 >> 0x3c)
  t144 = (v5631 >> 0x20)
  t145 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
  t146 = (v5640 ^ v5618)
  t147 = (v5647 * v5609)
  t148 = zext<?>(v5658)
  t149 = concat(extract<63:8>(v5659), (((v5588 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0)))
  t150 = (v5654 ^ v5368)
  t151 = concat(0x0, ((v5697 == 0) ? 0x1 : 0x0))
  t152 = concat(0x0, ((v5697 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v5750)
  t154 = zext<?>(v5753)
  t155 = (v5353 * v5754)
  t156 = (v5741 + v5761)
  t157 = zext<?>(v5857)
  t158 = zext<?>(v5860)
  t159 = (v5861 + v5861)
  t160 = (v5876 + v5855)
  t161 = (v5878 - v5868)
  t162 = (v5896 & v5898)
  t163 = (v5886 & v5898)
  t164 = (v5888 & v5898)
  t165 = (v5921 >> 0x22)
  t166 = (v5930 >> 0x21)
  t167 = zext<?>(v5939)
  t168 = concat(0x0, (((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v5964)
  t170 = zext<?>(v5980)
  t171 = zext<?>(v5989)
  t172 = zext<?>(v5998)
  t173 = (v5999 << 0x22)
  t174 = (v6007 | v5914)
  t175 = (v6080 * v5765)
  t176 = (v6112 + v6120)
  t177 = (v6258 * v3285)
  t178 = (v6260 - v6275)
  t179 = (v6279 - v6277)
  t180 = (v6295 + v6287)
  t181 = -(v6021)
  t182 = concat(extract<63:8>(v6021), 0x0)
  t183 = (v7302 ^ v7300)
  t184 = (v7304 * v7300)
  t185 = (v7315 >> 0x3c)
  t186 = (v7324 >> 0x20)
  t187 = (v7326 >> (zext<64>(extract<7:0>(v7317)) & 0x3f))
  t188 = (v7333 ^ v7311)
  t189 = (v7340 * v7300)
  t190 = (v7347 ^ v5368)
  t191 = (v7351 - v7292)
  t192 = (v7429 ^ v7425)
  t193 = (v7431 * v7425)
  t194 = (v7442 >> 0x3c)
  t195 = (v7451 >> 0x20)
  t196 = (v7453 >> (zext<64>(extract<7:0>(v7444)) & 0x3f))
  t197 = (v7467 + v7417)
  t198 = (v7460 ^ v7438)
  t199 = (v7477 * v7425)
  t200 = (v7490 ^ v7488)
  t201 = (v7492 * v7488)
  t202 = (v7503 >> 0x3c)
  t203 = (v7512 >> 0x20)
  t204 = (v7514 >> (zext<64>(extract<7:0>(v7505)) & 0x3f))
  t205 = (v7521 ^ v7499)
  t206 = (v7528 * v7488)
  t207 = (v7535 ^ v7484)
  t208 = (v7548 ^ v7546)
  t209 = (v7550 * v7546)
  t210 = (v7561 >> 0x3c)
  t211 = (v7570 >> 0x20)
  t212 = (v7572 >> (zext<64>(extract<7:0>(v7563)) & 0x3f))
  t213 = (v7586 ^ v7539)
  t214 = (v7579 ^ v7557)
  t215 = (v7595 * v7546)
  t216 = (v7602 ^ v7484)
  t217 = (v7613 ^ v7606)
  t218 = (v7615 | v7588)
  t219 = (v7631 ^ v7629)
  t220 = (v7633 * v7629)
  t221 = (v7644 >> 0x3c)
  t222 = (v7653 >> 0x20)
  t223 = (v7655 >> (zext<64>(extract<7:0>(v7646)) & 0x3f))
  t224 = (v7662 ^ v7640)
  t225 = (v7669 * v7629)
  t226 = (v7676 ^ v7484)
  t227 = (v7687 ^ v7680)
  t228 = (v7689 | v7622)
  t229 = concat(0x0, ((v7782 == 1) ? 0x1 : 0x0))
  t230 = (v7788 ^ v7786)
  t231 = (v7790 * v7786)
  t232 = (v7801 >> 0x3c)
  t233 = (v7810 >> 0x20)
  t234 = (v7812 >> (zext<64>(extract<7:0>(v7803)) & 0x3f))
  t235 = (v7819 ^ v7797)
  t236 = (v7826 * v7786)
  t237 = (v7833 ^ v7484)
  t238 = (v7837 - v7292)
  t239 = (v7876 + v7868)
  t240 = (v8028 - v7992)
  t241 = (v8030 - v8136)
  t242 = (v8164 + v8156)
  t243 = zext<?>(v8266)
  t244 = zext<?>(v8269)
  t245 = zext<?>(v8277)
  t246 = zext<?>(v8280)
  t247 = zext<?>(v8288)
  t248 = zext<?>(v8297)
  t249 = zext<?>(v8300)
  t250 = zext<?>(v8308)
  t251 = zext<?>(v8317)
  t252 = zext<?>(v8326)
  t253 = zext<?>(v8335)
  t254 = (v8343 >> 0x1c)
  t255 = zext<?>(v8352)
  t256 = zext<?>(v8355)
  t257 = (v8264 >> 0x1b)
  t258 = zext<?>(v8370)
  t259 = concat(0x0, (((~(v8387) & ~(v8391)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v8416)
  t261 = zext<?>(v8427)
  t262 = zext<?>(v8436)
  t263 = (v8437 << 0x1c)
  t264 = (v8336 | v8447)
  t265 = zext<?>(v8463)
  t266 = (v8473 >> 0x38)
  t267 = (v8471 >> 0x37)
  t268 = zext<?>(v8489)
  t269 = concat(extract<63:8>(v8464), (((~(v8499) & ~(v8503)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v8507)
  t271 = concat(extract<63:8>(v8508), ((v8514 == 1) ? 0x1 : 0x0))
  t272 = concat(0x0, ((((~(v8387) & ~(v8391)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)))
  t273 = concat(0x0, (((((~(v8387) & ~(v8391)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8499) & ~(v8503)) == 1) ? 0x1 : 0x0)))
  t274 = concat(0x0, ((((((~(v8387) & ~(v8391)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8499) & ~(v8503)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8482)))
  t275 = concat(extract<63:8>(v8475), (extract<7:0>(v8475) + zext<?>(v8542)))
  t276 = concat(0x0, ~(((((((~(v8387) & ~(v8391)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8499) & ~(v8503)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8482))))
  t277 = concat(0x0, (~(((((((~(v8387) & ~(v8391)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8499) & ~(v8503)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8482))) + (extract<7:0>(v8475) + zext<?>(v8542))))
  t278 = zext<?>(v8567)
  t279 = (v8568 << 0x38)
  t280 = (v8454 & v8577)
  t281 = (v8579 - v8064)
  t282 = (v8586 + v8570)
  t283 = (v8594 - v8100)
  t284 = zext<?>(v8717)
  t285 = concat(extract<63:8>(v8718), (((v5697 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0)))
  t286 = concat(extract<63:8>(v8718), ((((v5697 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0)) & ((v5588 == 1) ? 0x1 : 0x0)))
  t287 = zext<?>(v8735)
  t288 = concat(extract<63:8>(v8718), 0x0)
  t289 = (v9023 & v3257)
  t290 = (v9032 - v9025)
  t291 = (v9333 - v9057)
  t292 = (v9057 + v9354)
  t293 = (v9342 - v9358)
  t294 = (v9057 + v9372)
  t295 = (v9388 - v9372)
  t296 = (v9807 - v9358)
  t297 = (v9814 + v9832)
  t298 = (v10126 - v10128)
  t299 = (v10144 - v10128)
  t300 = (v10128 + v10140)
  t301 = (v10146 - v10140)
  t302 = (v10130 - v10140)
  t303 = (v10308 & 0xffffffffffff0000)
  t304 = (v10317 | v10310)
  t305 = (v10306 - v10319)
  t306 = (v10355 + v10319)
  t307 = (v10378 - v9890)
  t308 = (v10380 - v10388)
  t309 = (v10390 + v10398)
  t310 = (v10473 - v10444)
  t311 = (v10528 * v3066)
  t312 = (v10534 | v5494)
  t313 = (v10543 | v4027)
  t314 = (v10545 | v10552)
  t315 = (v10559 * v3139)
  t316 = (v10566 + v10530)
  t317 = (v10600 - v10593)
  t318 = (v10610 + v10602)
  t319 = (v10626 + v10620)
  t320 = (v10727 & v10729)
  t321 = (v10731 + v10731)
  t322 = (v10746 + v10729)
  t323 = (v10748 - v10738)
  t324 = (v10766 - v10768)
  t325 = (v10782 & v10784)
  t326 = (v10756 & v10784)
  t327 = (v10800 >> 0x2a)
  t328 = (v10729 >> 0x29)
  t329 = zext<?>(v10816)
  t330 = zext<?>(v10832)
  t331 = (v10758 & v10784)
  t332 = zext<?>(v10856)
  t333 = zext<?>(v10884)
  t334 = zext<?>(v10887)
  t335 = zext<?>(v10895)
  t336 = zext<?>(v10922)
  t337 = zext<?>(v10941)
  t338 = zext<?>(v10949)
  t339 = (v10950 << 0x2a)
  t340 = zext<?>(v10984)
  t341 = (v10958 | v10841)
  t342 = zext<?>(v11007)
  t343 = zext<?>(v11017)
  t344 = zext<?>(v11042)
  t345 = zext<?>(v11050)
  t346 = (v11058 * v11051)
  t347 = (v11084 * v10992)
  t348 = (v10992 - v11064)
  t349 = (v11086 - v11064)
  t350 = (v11104 - v11100)
  t351 = (v11060 - v11064)
  t352 = (v11126 - v11100)
  t353 = (v10882 - v11064)
  t354 = (v11156 - v11100)
  t355 = (v11194 - v11100)
  t356 = (v11230 + v11228)
  t357 = (v11100 + v11164)
  t358 = (v11428 - v11406)
  t359 = (v11448 + v11446)
  t360 = (v11893 * v11891)
  t361 = (v11899 >> 0x20)
  t362 = (v11908 >> 0x3c)
  t363 = (v11901 >> (zext<64>(extract<7:0>(v11910)) & 0x3f))
  t364 = (v11917 ^ v11895)
  t365 = (v11924 * v11891)
  t366 = (v11931 ^ v11809)
  t367 = (v11955 * v11935)
  t368 = (v11961 ^ v11809)
  t369 = (v11963 ^ v11957)
  t370 = (v11935 * v11889)
  t371 = (v11981 - v11977)
  t372 = extract<63:56>(v2048)
  t373 = extract<55:48>(v2048)
  t374 = extract<47:40>(v2048)
  t375 = extract<39:32>(v2048)
  t376 = extract<31:24>(v2048)
  t377 = extract<23:16>(v2048)
  t378 = extract<15:8>(v2048)
  t379 = extract<63:56>(v2050)
  t380 = extract<55:48>(v2050)
  t381 = extract<47:40>(v2050)
  t382 = extract<39:32>(v2050)
  t383 = extract<31:24>(v2050)
  t384 = extract<23:16>(v2050)
  t385 = extract<15:8>(v2050)
  t386 = extract<63:56>(v2054)
  t387 = extract<55:48>(v2054)
  t388 = extract<47:40>(v2054)
  t389 = extract<39:32>(v2054)
  t390 = extract<31:24>(v2054)
  t391 = extract<23:16>(v2054)
  t392 = extract<15:8>(v2054)
  t393 = extract<63:56>(v2058)
  t394 = extract<55:48>(v2058)
  t395 = extract<47:40>(v2058)
  t396 = extract<39:32>(v2058)
  t397 = extract<31:24>(v2058)
  t398 = extract<23:16>(v2058)
  t399 = extract<15:8>(v2058)
  t400 = extract<63:56>(v2056)
  t401 = extract<55:48>(v2056)
  t402 = extract<47:40>(v2056)
  t403 = extract<39:32>(v2056)
  t404 = extract<31:24>(v2056)
  t405 = extract<23:16>(v2056)
  t406 = extract<15:8>(v2056)
  t407 = extract<63:56>(v2051)
  t408 = extract<55:48>(v2051)
  t409 = extract<47:40>(v2051)
  t410 = extract<39:32>(v2051)
  t411 = extract<31:24>(v2051)
  t412 = extract<23:16>(v2051)
  t413 = extract<15:8>(v2051)
  t414 = extract<63:56>(v2053)
  t415 = extract<55:48>(v2053)
  t416 = extract<47:40>(v2053)
  t417 = extract<39:32>(v2053)
  t418 = extract<31:24>(v2053)
  t419 = extract<23:16>(v2053)
  t420 = extract<15:8>(v2053)
  t421 = extract<63:56>(v2055)
  t422 = extract<55:48>(v2055)
  t423 = extract<47:40>(v2055)
  t424 = extract<39:32>(v2055)
  t425 = extract<31:24>(v2055)
  t426 = extract<23:16>(v2055)
  t427 = extract<15:8>(v2055)
  t428 = extract<63:56>(v2057)
  t429 = extract<55:48>(v2057)
  t430 = extract<47:40>(v2057)
  t431 = extract<39:32>(v2057)
  t432 = extract<31:24>(v2057)
  t433 = extract<23:16>(v2057)
  t434 = extract<15:8>(v2057)
  t435 = extract<63:56>(v2403)
  t436 = extract<55:48>(v2403)
  t437 = extract<47:40>(v2403)
  t438 = extract<39:32>(v2403)
  t439 = extract<31:24>(v2403)
  t440 = extract<23:16>(v2403)
  t441 = extract<15:8>(v2403)
  t442 = extract<63:56>(v2059)
  t443 = extract<55:48>(v2059)
  t444 = extract<47:40>(v2059)
  t445 = extract<39:32>(v2059)
  t446 = extract<31:24>(v2059)
  t447 = extract<23:16>(v2059)
  t448 = extract<15:8>(v2059)
  t449 = extract<63:56>(v2049)
  t450 = extract<55:48>(v2049)
  t451 = extract<47:40>(v2049)
  t452 = extract<39:32>(v2049)
  t453 = extract<31:24>(v2049)
  t454 = extract<23:16>(v2049)
  t455 = extract<15:8>(v2049)
  t456 = extract<63:56>(v2792)
  t457 = extract<55:48>(v2792)
  t458 = extract<47:40>(v2792)
  t459 = extract<39:32>(v2792)
  t460 = extract<31:24>(v2792)
  t461 = extract<23:16>(v2792)
  t462 = extract<15:8>(v2792)
  t463 = extract<63:56>(v2828)
  t464 = extract<55:48>(v2828)
  t465 = extract<47:40>(v2828)
  t466 = extract<39:32>(v2828)
  t467 = extract<31:24>(v2828)
  t468 = extract<23:16>(v2828)
  t469 = extract<15:8>(v2828)
  t470 = extract<63:56>(v2845)
  t471 = extract<55:48>(v2845)
  t472 = extract<47:40>(v2845)
  t473 = extract<39:32>(v2845)
  t474 = extract<31:24>(v2845)
  t475 = extract<23:16>(v2845)
  t476 = extract<15:8>(v2845)
  t477 = (extract<31:0>(v2873) ^ extract<31:0>(v2895))
  t478 = (0x44db28b9 * v2902)
  t479 = (extract<31:0>(v2924) ^ extract<31:0>(v2948))
  t480 = (0x9746232b * v2955)
  t481 = (v2969 ^ v2910)
  t482 = extract<63:56>(v2965)
  t483 = extract<55:48>(v2965)
  t484 = extract<47:40>(v2965)
  t485 = extract<39:32>(v2965)
  t486 = extract<31:24>(v2965)
  t487 = extract<23:16>(v2965)
  t488 = extract<15:8>(v2965)
  t489 = extract<31:0>(v2965)
  t490 = (v3010 << (zext<32>(((extract<7:0>(v2974) ^ 0xdb) + 0xdc)) & 0x1f))
  t491 = (v3013 ^ extract<31:0>(v2965))
  t492 = extract<31:0>(v3028)
  t493 = (v3036 >> (zext<32>(((extract<7:0>(v2974) ^ 0x39) + 0x3e)) & 0x1f))
  t494 = (v3049 ^ v3036)
  t495 = extract<63:56>(v3066)
  t496 = extract<55:48>(v3066)
  t497 = extract<47:40>(v3066)
  t498 = extract<39:32>(v3066)
  t499 = extract<31:24>(v3065)
  t500 = extract<23:16>(v3065)
  t501 = extract<15:8>(v3065)
  t502 = extract<63:56>(v3139)
  t503 = extract<55:48>(v3139)
  t504 = extract<47:40>(v3139)
  t505 = extract<39:32>(v3139)
  t506 = extract<31:24>(v3139)
  t507 = extract<23:16>(v3139)
  t508 = extract<15:8>(v3139)
  t509 = extract<63:56>(v3205)
  t510 = extract<55:48>(v3205)
  t511 = extract<47:40>(v3205)
  t512 = extract<39:32>(v3205)
  t513 = extract<31:24>(v3205)
  t514 = extract<23:16>(v3205)
  t515 = extract<15:8>(v3205)
  t516 = extract<63:56>(v3218)
  t517 = extract<55:48>(v3218)
  t518 = extract<47:40>(v3218)
  t519 = extract<39:32>(v3218)
  t520 = extract<31:24>(v3218)
  t521 = extract<23:16>(v3218)
  t522 = extract<15:8>(v3218)
  t523 = extract<63:56>(v3257)
  t524 = extract<55:48>(v3257)
  t525 = extract<47:40>(v3257)
  t526 = extract<39:32>(v3257)
  t527 = extract<31:24>(v3257)
  t528 = extract<23:16>(v3257)
  t529 = extract<15:8>(v3257)
  t530 = extract<63:56>(v3285)
  t531 = extract<55:48>(v3285)
  t532 = extract<47:40>(v3285)
  t533 = extract<39:32>(v3285)
  t534 = extract<31:24>(v3285)
  t535 = extract<23:16>(v3285)
  t536 = extract<15:8>(v3285)
  t537 = extract<63:56>(v3311)
  t538 = extract<55:48>(v3311)
  t539 = extract<47:40>(v3311)
  t540 = extract<39:32>(v3311)
  t541 = extract<31:24>(v3311)
  t542 = extract<23:16>(v3311)
  t543 = extract<15:8>(v3311)
  t544 = extract<63:56>(v3324)
  t545 = extract<55:48>(v3324)
  t546 = extract<47:40>(v3324)
  t547 = extract<39:32>(v3324)
  t548 = extract<31:24>(v3324)
  t549 = extract<23:16>(v3324)
  t550 = extract<15:8>(v3324)
  t551 = extract<63:56>(v3337)
  t552 = extract<55:48>(v3337)
  t553 = extract<47:40>(v3337)
  t554 = extract<39:32>(v3337)
  t555 = extract<31:24>(v3337)
  t556 = extract<23:16>(v3337)
  t557 = extract<15:8>(v3337)
  t558 = extract<31:0>(v4290)
  t559 = (v4294 & 0x7ffffffc)
  t560 = extract<31:0>((v4211 + v4290))
  t561 = (v4307 & 0x7fffffff)
  t562 = extract<31:0>(v4353)
  t563 = (v4360 & 0x7fffffff)
  t564 = (v4297 - v4312)
  t565 = extract<31:0>(v4386)
  t566 = extract<31:0>((v4389 + v4353))
  t567 = (v4397 & 0x7fffffff)
  t568 = (v4363 - v4416)
  t569 = (v4388 & 0x7fffffff)
  t570 = ((((((~(v4380) & ~(v4384)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4433))
  t571 = zext<?>(v4489)
  t572 = extract<31:0>((v4633 + v4290))
  t573 = (v4644 & 0x7fffffff)
  t574 = (0xe4a2 - v4647)
  t575 = (extract<31:0>(v4353) + extract<31:0>(v4688))
  t576 = (0x7fffffff & v4690)
  t577 = -(v4707)
  t578 = (v4690 & 0x7fffffff)
  t579 = ((((((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)) | (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4433))
  t580 = zext<?>(v4792)
  t581 = extract<63:56>(v4803)
  t582 = extract<55:48>(v4803)
  t583 = extract<47:40>(v4803)
  t584 = extract<39:32>(v4803)
  t585 = extract<31:24>(v4803)
  t586 = extract<23:16>(v4803)
  t587 = extract<15:8>(v4803)
  t588 = extract<63:56>(v4831)
  t589 = extract<55:48>(v4831)
  t590 = extract<47:40>(v4831)
  t591 = extract<39:32>(v4831)
  t592 = extract<31:24>(v4831)
  t593 = extract<23:16>(v4831)
  t594 = extract<15:8>(v4831)
  t595 = (0xe4a2 & extract<31:0>(v4850))
  t596 = extract<31:0>((v4569 + v4850))
  t597 = (v4860 - v4852)
  t598 = (v4867 - v4852)
  t599 = (v4860 & 0x7fff)
  t600 = (v4876 & 0x7fff)
  t601 = extract<31:0>(v4863)
  t602 = (v4941 >> 0xf)
  t603 = (0x1 + v4946)
  t604 = (v4852 >> 0xe)
  t605 = (0x64a2 - extract<15:0>(v4896))
  t606 = (extract<15:0>(v4904) - extract<15:0>(v4896))
  t607 = (v4954 + extract<31:0>(v4988))
  t608 = (v5007 & 0x7fff)
  t609 = (v5007 - v4965)
  t610 = (v5026 - extract<31:0>(v5005))
  t611 = (0x7fff & v5035)
  t612 = (v5035 << 0xf)
  t613 = (v5052 | v4904)
  t614 = extract<31:24>(v5060)
  t615 = extract<23:16>(v5060)
  t616 = extract<15:8>(v5060)
  t617 = extract<31:0>(v4944)
  t618 = (v5084 >> 0x1e)
  t619 = (v4852 >> 0x1d)
  t620 = (0x1 - extract<15:0>(v5018))
  t621 = (v4946 + extract<31:0>(v4988))
  t622 = (v5113 & 0x7fff)
  t623 = (extract<15:0>(v5044) - extract<15:0>(v5018))
  t624 = (v4965 + extract<31:0>(v5005))
  t625 = -(v5155)
  t626 = (v5164 & 0x7fff)
  t627 = ((extract<7:0>(v5087) + (((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))) - ((((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) | (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5095)))
  t628 = zext<?>(v5228)
  t629 = (v5229 << 0x1e)
  t630 = (v5060 & 0x3fffffff)
  t631 = (v5242 | v5232)
  t632 = extract<31:24>(v5250)
  t633 = extract<23:16>(v5250)
  t634 = extract<15:8>(v5250)
  t635 = (v5470 - v5477)
  t636 = ((v5492 == 1) ? 0x1 : 0x0)
  t637 = (v5566 - v5573)
  t638 = ((v5588 == 1) ? 0x1 : 0x0)
  t639 = extract<31:0>(v5603)
  t640 = (v5668 - v5675)
  t641 = ((v5697 == 1) ? 0x1 : 0x0)
  t642 = extract<31:0>(v5712)
  t643 = (((v5588 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0))
  t644 = zext<?>(v5749)
  t645 = (v5750 & extract<31:0>(v5712))
  t646 = extract<63:56>(v5754)
  t647 = extract<55:48>(v5754)
  t648 = extract<47:40>(v5754)
  t649 = extract<39:32>(v5754)
  t650 = extract<31:24>(v5753)
  t651 = extract<23:16>(v5753)
  t652 = extract<15:8>(v5753)
  t653 = extract<31:0>(v5855)
  t654 = (v5857 & 0xc1191b38)
  t655 = (extract<31:0>(v5932) & 0x39b58ba)
  t656 = (v5914 - v5907)
  t657 = (extract<31:0>(v5962) | v5939)
  t658 = (v5907 - v5900)
  t659 = (extract<31:0>(v5923) + zext<?>(v5974))
  t660 = (v5980 - v5964)
  t661 = (v5989 + 0x21cdac5d)
  t662 = extract<63:56>(v6260)
  t663 = extract<55:48>(v6260)
  t664 = extract<47:40>(v6260)
  t665 = extract<39:32>(v6260)
  t666 = extract<31:24>(v6260)
  t667 = extract<23:16>(v6260)
  t668 = extract<15:8>(v6260)
  t669 = extract<63:56>(v6021)
  t670 = extract<55:48>(v6021)
  t671 = extract<47:40>(v6021)
  t672 = extract<39:32>(v6021)
  t673 = extract<31:24>(v6021)
  t674 = extract<23:16>(v6021)
  t675 = extract<15:8>(v6021)
  t676 = extract<63:56>(v6680)
  t677 = extract<55:48>(v6680)
  t678 = extract<47:40>(v6680)
  t679 = extract<39:32>(v6680)
  t680 = extract<31:24>(v6680)
  t681 = extract<23:16>(v6680)
  t682 = extract<15:8>(v6680)
  t683 = extract<63:56>(v7351)
  t684 = extract<55:48>(v7351)
  t685 = extract<47:40>(v7351)
  t686 = extract<39:32>(v7351)
  t687 = extract<31:24>(v7351)
  t688 = extract<23:16>(v7351)
  t689 = extract<15:8>(v7351)
  t690 = extract<31:0>(v8264)
  t691 = (v8266 & 0xfffffff)
  t692 = (v8277 & 0x7f812a4)
  t693 = (v8280 + v8280)
  t694 = extract<31:0>((0xff812a4 + v8264))
  t695 = (v8297 & 0xfffffff)
  t696 = -(v8288)
  t697 = (v8308 + extract<31:0>(v8264))
  t698 = (v8317 + 0xff812a4)
  t699 = (v8326 & 0xfffffff)
  t700 = extract<31:0>(v8345)
  t701 = (v8352 & 0xfffffff)
  t702 = (extract<31:0>(v8363) & 0x1291aaf)
  t703 = (v8335 - v8300)
  t704 = (v8300 - v8269)
  t705 = ((extract<31:0>(v8345) + 0x8948d57) + zext<?>(v8410))
  t706 = (v8416 - v8370)
  t707 = (v8427 - extract<31:0>(v8393))
  t708 = (v8436 & 0xfffffff)
  t709 = (v8416 & 0xfffffff)
  t710 = (v8463 - v8489)
  t711 = (v8370 + extract<31:0>(v8393))
  t712 = (v8489 - v8355)
  t713 = (~(((((((~(v8387) & ~(v8391)) == 1) ? 0x1 : 0x0) & ((v8514 == 1) ? 0x1 : 0x0)) | (((~(v8499) & ~(v8503)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8482))) + (extract<7:0>(v8475) + zext<?>(v8542)))
  t714 = zext<?>(v8566)
  t715 = ((((v5697 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0)) & ((v5588 == 1) ? 0x1 : 0x0))
  t716 = zext<?>(v8734)
  t717 = extract<63:56>(v9034)
  t718 = extract<55:48>(v9034)
  t719 = extract<47:40>(v9034)
  t720 = extract<39:32>(v9034)
  t721 = extract<31:24>(v9034)
  t722 = extract<23:16>(v9034)
  t723 = extract<15:8>(v9034)
  t724 = extract<63:56>(v9220)
  t725 = extract<55:48>(v9220)
  t726 = extract<47:40>(v9220)
  t727 = extract<39:32>(v9220)
  t728 = extract<31:24>(v9220)
  t729 = extract<23:16>(v9220)
  t730 = extract<15:8>(v9220)
  t731 = extract<63:56>(v9869)
  t732 = extract<55:48>(v9869)
  t733 = extract<47:40>(v9869)
  t734 = extract<39:32>(v9869)
  t735 = extract<31:24>(v9869)
  t736 = extract<23:16>(v9869)
  t737 = extract<15:8>(v9869)
  t738 = extract<63:56>(v10202)
  t739 = extract<55:48>(v10202)
  t740 = extract<47:40>(v10202)
  t741 = extract<39:32>(v10202)
  t742 = extract<31:24>(v10202)
  t743 = extract<23:16>(v10202)
  t744 = extract<15:8>(v10202)
  t745 = extract<63:56>(v10359)
  t746 = extract<55:48>(v10359)
  t747 = extract<47:40>(v10359)
  t748 = extract<39:32>(v10359)
  t749 = extract<31:24>(v10359)
  t750 = extract<23:16>(v10359)
  t751 = extract<15:8>(v10359)
  t752 = extract<63:56>(v10570)
  t753 = extract<55:48>(v10570)
  t754 = extract<47:40>(v10570)
  t755 = extract<39:32>(v10570)
  t756 = extract<31:24>(v10570)
  t757 = extract<23:16>(v10570)
  t758 = extract<15:8>(v10570)
  t759 = extract<63:56>(v10634)
  t760 = extract<55:48>(v10634)
  t761 = extract<47:40>(v10634)
  t762 = extract<39:32>(v10634)
  t763 = extract<31:24>(v10634)
  t764 = extract<23:16>(v10634)
  t765 = extract<15:8>(v10634)
  t766 = (extract<31:0>(v10809) & 0x29228b)
  t767 = (v10793 - v10786)
  t768 = (extract<31:0>(v10802) + zext<?>(v10826))
  t769 = (v10793 - v10841)
  t770 = (v10832 - (v10816 + zext<?>(v10850)))
  t771 = extract<31:0>(v10882)
  t772 = (v10884 << 0x19)
  t773 = (v10887 ^ extract<31:0>(v10882))
  t774 = (v10895 >> 0x1d)
  t775 = (v10922 ^ v10895)
  t776 = (v10856 + 0x149145)
  t777 = (v10941 << 0x19)
  t778 = (v10984 ^ v10941)
  t779 = (v11007 >> 0x1e)
  t780 = (v11007 << 0xe)
  t781 = (v11042 | v11017)
  t782 = extract<63:56>(v11276)
  t783 = extract<55:48>(v11276)
  t784 = extract<47:40>(v11276)
  t785 = extract<39:32>(v11276)
  t786 = extract<31:24>(v11276)
  t787 = extract<23:16>(v11276)
  t788 = extract<15:8>(v11276)
  t789 = extract<63:56>(v11765)
  t790 = extract<55:48>(v11765)
  t791 = extract<47:40>(v11765)
  t792 = extract<39:32>(v11765)
  t793 = extract<31:24>(v11765)
  t794 = extract<23:16>(v11765)
  t795 = extract<15:8>(v11765)
  t796 = extract<63:56>(v11773)
  t797 = extract<55:48>(v11773)
  t798 = extract<47:40>(v11773)
  t799 = extract<39:32>(v11773)
  t800 = extract<31:24>(v11773)
  t801 = extract<23:16>(v11773)
  t802 = extract<15:8>(v11773)
  t803 = extract<63:56>(v11805)
  t804 = extract<55:48>(v11805)
  t805 = extract<47:40>(v11805)
  t806 = extract<39:32>(v11805)
  t807 = extract<31:24>(v11805)
  t808 = extract<23:16>(v11805)
  t809 = extract<15:8>(v11805)
  t810 = extract<63:56>(v11803)
  t811 = extract<55:48>(v11803)
  t812 = extract<47:40>(v11803)
  t813 = extract<39:32>(v11803)
  t814 = extract<31:24>(v11803)
  t815 = extract<23:16>(v11803)
  t816 = extract<15:8>(v11803)
  t817 = extract<63:56>(v11759)
  t818 = extract<55:48>(v11759)
  t819 = extract<47:40>(v11759)
  t820 = extract<39:32>(v11759)
  t821 = extract<31:24>(v11759)
  t822 = extract<23:16>(v11759)
  t823 = extract<15:8>(v11759)
  t824 = extract<7:0>(v11983)
  t825 = (0x2 * extract<7:0>(v11983))
  t826 = (0x3 * extract<7:0>(v11983))
  t827 = (0x4 * extract<7:0>(v11983))
  t828 = (0x5 * extract<7:0>(v11983))
  t829 = (0x6 * extract<7:0>(v11983))
  t830 = (0x7 * extract<7:0>(v11983))
  t831 = (0x8 * extract<7:0>(v11983))
  t832 = (0x9 * extract<7:0>(v11983))
  t833 = (0xa * extract<7:0>(v11983))
  t834 = (0xb * extract<7:0>(v11983))
  t835 = (0xc * extract<7:0>(v11983))
  t836 = (0xd * extract<7:0>(v11983))
  t837 = (0xe * extract<7:0>(v11983))
  t838 = (0xf * extract<7:0>(v11983))
  t839 = (0x10 * extract<7:0>(v11983))
  t840 = (0x11 * extract<7:0>(v11983))
  t841 = (0x12 * extract<7:0>(v11983))
  t842 = (0x13 * extract<7:0>(v11983))
  t843 = (0x14 * extract<7:0>(v11983))
  t844 = (0x15 * extract<7:0>(v11983))
  t845 = (0x16 * extract<7:0>(v11983))
  t846 = (0x17 * extract<7:0>(v11983))
  t847 = (0x18 * extract<7:0>(v11983))
  t848 = (0x19 * extract<7:0>(v11983))
  t849 = (0x1a * extract<7:0>(v11983))
  t850 = (0x1b * extract<7:0>(v11983))
  t851 = (0x1c * extract<7:0>(v11983))
  t852 = (0x1d * extract<7:0>(v11983))
  t853 = (0x1e * extract<7:0>(v11983))
  t854 = (0x1f * extract<7:0>(v11983))
  t855 = (0x20 * extract<7:0>(v11983))
  t856 = (0x21 * extract<7:0>(v11983))
  t857 = (0x22 * extract<7:0>(v11983))
  t858 = (0x23 * extract<7:0>(v11983))
  t859 = (0x24 * extract<7:0>(v11983))
  t860 = (0x25 * extract<7:0>(v11983))
  t861 = (0x26 * extract<7:0>(v11983))
  t862 = (0x27 * extract<7:0>(v11983))
  t863 = (0x28 * extract<7:0>(v11983))
  t864 = (0x29 * extract<7:0>(v11983))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014a124: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425a8c62: mov rbp, rsp
    rbp = v2770;

    // 0x1425a8c6c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1425a8c7a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1425a8c96: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1425a8cb6: imul rdx, rcx
    rdx = t1;

    // 0x1425a8cc4: mov rax, rdx
    rax = v2845;

    // 0x1425a8cc7: mov rdi, rdx
    rdi = v2845;

    // 0x1425a8cce: xor rax, rsi
    rax = t2;

    // 0x1425a8cd1: imul rax, rsi
    rax = t3;

    // 0x1425a8cd5: mov rcx, rax
    rcx = v2873;

    // 0x1425a8cd8: shr rcx, 0x3c
    rcx = t4;

    // 0x1425a8cdc: mov rdx, rax
    rdx = v2873;

    // 0x1425a8cdf: shr rdx, 0x20
    rdx = t5;

    // 0x1425a8ce3: shr rdx, cl
    rdx = t6;

    // 0x1425a8ce6: xor eax, edx
    rax = t7;

    // 0x1425a8ce8: imul esi, eax
    rsi = t8;

    // 0x1425a8cf5: xor rdi, rax
    rdi = t9;

    // 0x1425a8cf8: imul rdi, rax
    rdi = t10;

    // 0x1425a8cfc: mov rcx, rdi
    rcx = v2924;

    // 0x1425a8cff: shr rcx, 0x3c
    rcx = t11;

    // 0x1425a8d03: mov r8, rdi
    r8 = v2924;

    // 0x1425a8d06: shr r8, 0x20
    r8 = t12;

    // 0x1425a8d0a: mov rdx, r14
    rdx = v2841;

    // 0x1425a8d0d: shr r8, cl
    r8 = t13;

    // 0x1425a8d10: xor edi, r8d
    rdi = t14;

    // 0x1425a8d1d: imul r8, r9
    r8 = t15;

    // 0x1425a8d21: imul eax, edi
    rax = t16;

    // 0x1425a8d24: xor eax, esi
    rax = t17;

    // 0x1425a8d26: mov ecx, eax
    rcx = t17;

    // 0x1425a8d28: xor cl, 0xdb
    rcx = t18;

    // 0x1425a8d2b: add cl, 0xdc
    rcx = t19;

    // 0x1425a8d35: mov esi, r8d
    rsi = t20;

    // 0x1425a8d38: shl esi, cl
    rsi = t21;

    // 0x1425a8d3a: xor al, 0x39
    rax = t22;

    // 0x1425a8d3c: add al, 0x3e
    rax = t23;

    // 0x1425a8d3e: xor esi, r8d
    rsi = t24;

    // 0x1425a8d41: mov edi, esi
    rdi = t24;

    // 0x1425a8d43: mov ecx, eax
    rcx = t25;

    // 0x1425a8d45: shr edi, cl
    rdi = t26;

    // 0x1425a8d4a: xor edi, esi
    rdi = t27;

    // 0x1425a8d60: mov rax, rdx
    rax = v3057;

    // 0x1425a8d73: imul rcx, r11
    rcx = v3105;

    // 0x1425a8d87: imul rax, rdi
    rax = t28;

    // 0x1425a8d8b: add rax, qword ptr [r12 + 0x128]
    rax = v3135;

    // 0x1425a8d9a: mov rcx, r11
    rcx = v2826;

    // 0x1425a8d9d: mov r9, r11
    r9 = v2826;

    // 0x1425a8da0: imul rcx, rdx
    rcx = v3057;

    // 0x1425a8da4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425a8dc7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425a8dd3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1425a8df4: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1425a8e00: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1425a8e08: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1425a8e17: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1425a8e26: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1425a8e32: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1425a8e41: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1425a8e50: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1425a8ebd: mov rsi, rdx
    rsi = v3057;

    // 0x1425a8ed0: imul rdi, r11
    rdi = v3429;

    // 0x1425a8ef6: mov rsi, rdx
    rsi = v3057;

    // 0x1425a8f09: imul rdi, r11
    rdi = v3482;

    // 0x1425a8f2f: mov rdi, r14
    rdi = v2841;

    // 0x1425a8f32: mov r13, r14
    r13 = v2841;

    // 0x1425a8f38: mov rsi, rdi
    rsi = v3527;

    // 0x1425a8f3b: mov r11, rdi
    r11 = v3527;

    // 0x1425a8f4e: imul rdi, r9
    rdi = v3549;

    // 0x1425a8f74: mov rsi, r11
    rsi = v3537;

    // 0x1425a8f87: imul rdi, r9
    rdi = v3619;

    // 0x1425a8fad: mov rsi, r11
    rsi = v3537;

    // 0x1425a8fc0: imul rdi, r9
    rdi = v3689;

    // 0x1425a8fe6: mov rax, r11
    rax = v3537;

    // 0x1425a8ff0: mov rdi, rsi
    rdi = v3740;

    // 0x1425a9007: imul rax, r9
    rax = v3783;

    // 0x1425a9018: mov r14, r8
    r14 = v3270;

    // 0x1425a9063: imul rax, r9
    rax = v3908;

    // 0x1425a907a: mov rax, r11
    rax = v3537;

    // 0x1425a90a2: mov rdi, rsi
    rdi = v3957;

    // 0x1425a90a5: imul rdi, r9
    rdi = v3991;

    // 0x1425a90a9: mov r11, r9
    r11 = v3160;

    // 0x1425a913b: sub rsi, r9
    rsi = v4157;

    // 0x1425a913e: add rdx, r9
    rdx = v4173;

    // 0x1425a9145: add rdx, rsi
    rdx = v4189;

    // 0x1425a9160: mov rax, rdx
    rax = v4211;

    // 0x1425a9170: mov r15, rdx
    r15 = v4211;

    // 0x1425a9182: or r15, rcx
    r15 = v4226;

    // 0x1425a9185: mov r14, r13
    r14 = v3525;

    // 0x1425a918b: mov r13, r14
    r13 = v4274;

    // 0x1425a918e: imul r13, r11
    r13 = v4282;

    // 0x1425a919c: imul rdi, qword ptr [rbp - 0x30]
    rdi = t29;

    // 0x1425a91a1: mov r10d, edi
    r10 = t30;

    // 0x1425a91a4: and r10d, 0x7ffffffc
    r10 = t31;

    // 0x1425a91ab: mov rax, rdx
    rax = v4211;

    // 0x1425a91ae: lea r9d, [rdx + rdi]
    r9 = t32;

    // 0x1425a91b7: and r9d, esi
    r9 = t33;

    // 0x1425a91c1: mov r12, rdx
    r12 = v4211;

    // 0x1425a91cf: mov r8, rdi
    r8 = v4290;

    // 0x1425a91d2: shr r8, 0x1f
    r8 = t34;

    // 0x1425a91d6: mov edx, r8d
    rdx = t35;

    // 0x1425a91d9: and edx, esi
    rdx = t36;

    // 0x1425a91e1: seta r11b
    r11 = t37;

    // 0x1425a91e5: add r12d, r11d
    r12 = t38;

    // 0x1425a91e8: lea r10d, [r12 + r8]
    r10 = t39;

    // 0x1425a91ec: mov ecx, r10d
    rcx = t39;

    // 0x1425a91ef: shl r10, 0x1f
    r10 = t40;

    // 0x1425a91f3: or r9, r10
    r9 = t41;

    // 0x1425a91f6: and ecx, esi
    rcx = t42;

    // 0x1425a91fc: mov r10, rdi
    r10 = v4290;

    // 0x1425a91ff: shr r10, 0x3e
    r10 = t43;

    // 0x1425a9203: add al, r10b
    rax = t44;

    // 0x1425a9208: seta cl
    rcx = t45;

    // 0x1425a9212: sete dl
    rdx = t46;

    // 0x1425a9215: and r11b, dl
    r11 = t47;

    // 0x1425a9218: or r11b, cl
    r11 = t48;

    // 0x1425a921b: add r11b, al
    r11 = t49;

    // 0x1425a921e: movzx eax, r11b
    rax = t50;

    // 0x1425a9222: shl rax, 0x3e
    rax = t51;

    // 0x1425a9230: and r9, r11
    r9 = t52;

    // 0x1425a9233: sub r9, r15
    r9 = t53;

    // 0x1425a9236: add r9, rax
    r9 = t54;

    // 0x1425a923d: sub r9, r13
    r9 = t55;

    // 0x1425a9248: add rax, r9
    rax = v4525;

    // 0x1425a924b: sub r14, r9
    r14 = v4535;

    // 0x1425a924e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4137;

    // 0x1425a9267: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3537;

    // 0x1425a927b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4027;

    // 0x1425a9282: or r9, r12
    r9 = v4600;

    // 0x1425a9285: imul rdx, r9
    rdx = v4592;

    // 0x1425a9289: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3270;

    // 0x1425a92a6: lea r12d, [r14 + rdi]
    r12 = t56;

    // 0x1425a92aa: and r12d, esi
    r12 = t57;

    // 0x1425a92ad: mov rcx, r14
    rcx = v4633;

    // 0x1425a92bd: seta dil
    rdi = t58;

    // 0x1425a92c1: add r8d, edi
    r8 = t59;

    // 0x1425a92c4: add ecx, r8d
    rcx = t59;

    // 0x1425a92c7: and esi, ecx
    rsi = t60;

    // 0x1425a92c9: shl rcx, 0x1f
    rcx = t61;

    // 0x1425a92cd: or r12, rcx
    r12 = t62;

    // 0x1425a92d4: add r14b, r10b
    r14 = t44;

    // 0x1425a92d9: seta al
    rax = t63;

    // 0x1425a92e3: sete cl
    rcx = t64;

    // 0x1425a92e6: and dil, cl
    rdi = t65;

    // 0x1425a92e9: or dil, al
    rdi = t66;

    // 0x1425a92ec: add dil, r14b
    rdi = t67;

    // 0x1425a92ef: and r12, r11
    r12 = t68;

    // 0x1425a92f2: movzx eax, dil
    rax = t69;

    // 0x1425a92f6: shl rax, 0x3e
    rax = t70;

    // 0x1425a92fa: or r12, rax
    r12 = t71;

    // 0x1425a930b: sub rax, r12
    rax = t72;

    // 0x1425a930e: imul rax, r9
    rax = v4823;

    // 0x1425a9319: mov rsi, r15
    rsi = v4569;

    // 0x1425a931e: mov rax, qword ptr [rbp - 0xc8]
    rax = v2965;

    // 0x1425a9325: and ecx, eax
    rcx = t73;

    // 0x1425a9327: lea r14d, [r15 + rax]
    r14 = t74;

    // 0x1425a932b: mov rdi, rax
    rdi = v4850;

    // 0x1425a932e: mov eax, r14d
    rax = t74;

    // 0x1425a9331: sub r14d, ecx
    r14 = t75;

    // 0x1425a9334: sub r14d, ecx
    r14 = t76;

    // 0x1425a9342: and eax, r9d
    rax = t77;

    // 0x1425a9345: and r14d, r9d
    r14 = t78;

    // 0x1425a935c: mov r15d, edi
    r15 = t79;

    // 0x1425a935f: mov r8, rdi
    r8 = v4863;

    // 0x1425a9362: shr r15d, 0xf
    r15 = t80;

    // 0x1425a9366: add r13d, r15d
    r13 = t81;

    // 0x1425a9369: mov r11d, ecx
    r11 = t73;

    // 0x1425a936c: shr r11d, 0xe
    r11 = t82;

    // 0x1425a9375: seta dil
    rdi = t83;

    // 0x1425a9380: seta r10b
    r10 = t84;

    // 0x1425a9384: add r13d, edi
    r13 = t85;

    // 0x1425a9387: mov edx, r13d
    rdx = t85;

    // 0x1425a938a: and edx, r9d
    rdx = t86;

    // 0x1425a938d: sub r13d, r11d
    r13 = t87;

    // 0x1425a9390: sub r13d, r10d
    r13 = t88;

    // 0x1425a9393: and r9d, r13d
    r9 = t89;

    // 0x1425a9396: shl r13d, 0xf
    r13 = t90;

    // 0x1425a939a: or r13d, r14d
    r13 = t91;

    // 0x1425a93a8: mov r14d, r8d
    r14 = t92;

    // 0x1425a93ab: shr r14d, 0x1e
    r14 = t93;

    // 0x1425a93af: shr ecx, 0x1d
    rcx = t94;

    // 0x1425a93b6: seta al
    rax = t95;

    // 0x1425a93b9: add r15d, edi
    r15 = t96;

    // 0x1425a93c3: sete sil
    rsi = t97;

    // 0x1425a93c7: and dil, sil
    rdi = t98;

    // 0x1425a93ca: or dil, al
    rdi = t99;

    // 0x1425a93d1: seta al
    rax = t100;

    // 0x1425a93d4: add r11d, r10d
    r11 = t101;

    // 0x1425a93d7: neg r11d
    r11 = t102;

    // 0x1425a93e1: sete dl
    rdx = t103;

    // 0x1425a93e4: and r10b, dl
    r10 = t104;

    // 0x1425a93e7: or r10b, al
    r10 = t105;

    // 0x1425a93ea: add r10b, cl
    r10 = t106;

    // 0x1425a93ed: add r14b, r13b
    r14 = t107;

    // 0x1425a93f0: add r14b, dil
    r14 = t108;

    // 0x1425a93f3: sub r14b, r10b
    r14 = t109;

    // 0x1425a93f6: movzx eax, r14b
    rax = t110;

    // 0x1425a93fa: shl eax, 0x1e
    rax = t111;

    // 0x1425a93fd: mov ecx, dword ptr [rbp - 0x58]
    rcx = t91;

    // 0x1425a9400: and ecx, 0x3fffffff
    rcx = t112;

    // 0x1425a9406: or ecx, eax
    rcx = t113;

    // 0x1425a9412: mov r8, rbx
    r8 = v4613;

    // 0x1425a9415: mov rcx, rbx
    rcx = v4613;

    // 0x1425a9429: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2807;

    // 0x1425a943d: mov r12, qword ptr [rbp - 0x28]
    r12 = v2845;

    // 0x1425a9441: mov rsi, r12
    rsi = v5311;

    // 0x1425a9444: xor rsi, rdx
    rsi = t114;

    // 0x1425a9447: imul rsi, rdx
    rsi = t115;

    // 0x1425a944b: mov rcx, rsi
    rcx = v5322;

    // 0x1425a944e: shr rcx, 0x3c
    rcx = t116;

    // 0x1425a9452: mov r13, rsi
    r13 = v5322;

    // 0x1425a9455: shr r13, 0x20
    r13 = t117;

    // 0x1425a9459: shr r13, cl
    r13 = t118;

    // 0x1425a9469: xor r13, rsi
    r13 = t119;

    // 0x1425a946c: imul r13, rdx
    r13 = t120;

    // 0x1425a947a: mov rdx, r12
    rdx = v5311;

    // 0x1425a947d: mov rbx, r12
    rbx = v5311;

    // 0x1425a9480: xor rdx, rax
    rdx = t121;

    // 0x1425a9483: imul rdx, rax
    rdx = t122;

    // 0x1425a9487: mov rcx, rdx
    rcx = v5385;

    // 0x1425a948a: shr rcx, 0x3c
    rcx = t123;

    // 0x1425a948e: mov rsi, rdx
    rsi = v5385;

    // 0x1425a9491: shr rsi, 0x20
    rsi = t124;

    // 0x1425a9495: shr rsi, cl
    rsi = t125;

    // 0x1425a9498: xor rsi, rdx
    rsi = t126;

    // 0x1425a949b: imul rsi, rax
    rsi = t127;

    // 0x1425a94ac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3537;

    // 0x1425a94c0: mov r15, rdi
    r15 = v5446;

    // 0x1425a94c3: imul r15, qword ptr [rbp - 0x50]
    r15 = v5454;

    // 0x1425a94cb: mov r12, r8
    r12 = v5267;

    // 0x1425a94ce: xor rsi, r13
    rsi = t128;

    // 0x1425a94e0: setne cl
    rcx = t129;

    // 0x1425a94ea: sete r10b
    r10 = t130;

    // 0x1425a94fc: mov rdx, rbx
    rdx = v5376;

    // 0x1425a94ff: mov rax, rbx
    rax = v5376;

    // 0x1425a9502: xor rdx, r8
    rdx = t131;

    // 0x1425a9505: imul rdx, r8
    rdx = t132;

    // 0x1425a9509: mov rcx, rdx
    rcx = v5526;

    // 0x1425a950c: shr rcx, 0x3c
    rcx = t133;

    // 0x1425a9510: mov rsi, rdx
    rsi = v5526;

    // 0x1425a9513: shr rsi, 0x20
    rsi = t134;

    // 0x1425a9517: shr rsi, cl
    rsi = t135;

    // 0x1425a951a: xor rsi, rdx
    rsi = t136;

    // 0x1425a951d: imul rsi, r8
    rsi = t137;

    // 0x1425a9521: xor rsi, r13
    rsi = t138;

    // 0x1425a9533: setne cl
    rcx = t139;

    // 0x1425a953d: sete bl
    rbx = t140;

    // 0x1425a954d: xor rax, r8
    rax = t141;

    // 0x1425a9550: imul rax, r8
    rax = t142;

    // 0x1425a9554: mov rcx, rax
    rcx = v5618;

    // 0x1425a9557: shr rcx, 0x3c
    rcx = t143;

    // 0x1425a955b: mov rsi, rax
    rsi = v5618;

    // 0x1425a955e: shr rsi, 0x20
    rsi = t144;

    // 0x1425a9562: shr rsi, cl
    rsi = t145;

    // 0x1425a9565: xor rsi, rax
    rsi = t146;

    // 0x1425a9568: imul rsi, r8
    rsi = t147;

    // 0x1425a956c: mov eax, ebx
    rax = t148;

    // 0x1425a956e: and al, r10b
    rax = t149;

    // 0x1425a9571: xor rsi, r13
    rsi = t150;

    // 0x1425a9585: setne dl
    rdx = t151;

    // 0x1425a958f: sete bl
    rbx = t152;

    // 0x1425a9598: mov rcx, r11
    rcx = v5460;

    // 0x1425a95ae: movzx eax, al
    rax = t153;

    // 0x1425a95b1: and eax, ebx
    rax = t154;

    // 0x1425a95b3: imul r14, rax
    r14 = t155;

    // 0x1425a95b7: mov r10, rax
    r10 = v5754;

    // 0x1425a95be: add rcx, r14
    rcx = t156;

    // 0x1425a95ca: mov r15, qword ptr [rbp - 0x10]
    r15 = v4057;

    // 0x1425a95d2: sub rdi, rcx
    rdi = v5786;

    // 0x1425a95d5: add r9, rcx
    r9 = v5802;

    // 0x1425a95dd: add r9, rdi
    r9 = v5824;

    // 0x1425a95e7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3218;

    // 0x1425a95eb: mov edx, edi
    rdx = t157;

    // 0x1425a95ed: and edx, 0xc1191b38
    rdx = t158;

    // 0x1425a95f3: add rdx, rdx
    rdx = t159;

    // 0x1425a95fb: add rcx, rdi
    rcx = t160;

    // 0x1425a95fe: mov rax, rcx
    rax = v5878;

    // 0x1425a9601: sub rcx, rdx
    rcx = t161;

    // 0x1425a9604: mov rdx, rdi
    rdx = v5855;

    // 0x1425a9611: and rdx, rsi
    rdx = t162;

    // 0x1425a9614: and rax, rsi
    rax = t163;

    // 0x1425a9617: and rcx, rsi
    rcx = t164;

    // 0x1425a961a: mov r9, rdi
    r9 = v5855;

    // 0x1425a961d: shr r9, 0x22
    r9 = t165;

    // 0x1425a9621: mov rsi, rdi
    rsi = v5855;

    // 0x1425a9624: shr rsi, 0x21
    rsi = t166;

    // 0x1425a9628: and esi, 0x39b58ba
    rsi = t167;

    // 0x1425a9633: seta bl
    rbx = t168;

    // 0x1425a9636: or ebx, esi
    rbx = t169;

    // 0x1425a963b: adc r9d, 0
    r9 = t170;

    // 0x1425a963f: sub r9d, ebx
    r9 = t171;

    // 0x1425a9642: add r9d, 0x21cdac5d
    r9 = t172;

    // 0x1425a9649: shl r9, 0x22
    r9 = t173;

    // 0x1425a964d: or r9, rcx
    r9 = t174;

    // 0x1425a9650: mov rbx, r9
    rbx = v6014;

    // 0x1425a965d: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x1425a969f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3160;

    // 0x1425a96a3: imul r14, rsi
    r14 = v6053;

    // 0x1425a96ba: imul rdx, r10
    rdx = t175;

    // 0x1425a96be: add rax, rdx
    rax = t176;

    // 0x1425a96c1: mov r9, r15
    r9 = v5810;

    // 0x1425a96d8: sub rcx, rax
    rcx = v6147;

    // 0x1425a96eb: add r14, rax
    r14 = v6173;

    // 0x1425a96ee: mov r11, qword ptr [rbp - 0x18]
    r11 = v4137;

    // 0x1425a96f6: add r14, rdx
    r14 = v6181;

    // 0x1425a971a: mov r14, r8
    r14 = v6025;

    // 0x1425a972d: imul rdx, rsi
    rdx = v6244;

    // 0x1425a9731: mov r10, rsi
    r10 = v6088;

    // 0x1425a973e: imul rdi, qword ptr [rbp - 0xd8]
    rdi = t177;

    // 0x1425a9751: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3272;

    // 0x1425a9758: sub rdi, rax
    rdi = t178;

    // 0x1425a975b: sub rdi, r8
    rdi = t179;

    // 0x1425a9768: add rsi, rdi
    rsi = t180;

    // 0x1425a9778: mov r15, r14
    r15 = v6232;

    // 0x1425a9782: mov r12, r9
    r12 = v6132;

    // 0x1425a9785: sub rdi, rsi
    rdi = v6316;

    // 0x1425a979b: add rcx, rsi
    rcx = v6356;

    // 0x1425a97af: add rdx, rax
    rdx = v6374;

    // 0x1425a97c3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4211;

    // 0x1425a97ca: mov rax, rsi
    rax = v6407;

    // 0x1425a97d4: mov rcx, rax
    rcx = v6418;

    // 0x1425a97db: mov rdi, rax
    rdi = v6418;

    // 0x1425a97e8: mov r9, rdi
    r9 = v6447;

    // 0x1425a97f5: mov rdi, rsi
    rdi = v6407;

    // 0x1425a97f8: mov r8, rsi
    r8 = v6407;

    // 0x1425a9802: mov rcx, rdi
    rcx = v6469;

    // 0x1425a9809: mov rsi, rdi
    rsi = v6469;

    // 0x1425a9828: mov rdx, r8
    rdx = v6460;

    // 0x1425a982b: mov r11, r8
    r11 = v6460;

    // 0x1425a9835: mov rcx, rdx
    rcx = v6526;

    // 0x1425a983c: mov rdi, rdx
    rdi = v6526;

    // 0x1425a9867: mov rdx, r11
    rdx = v6517;

    // 0x1425a986a: mov r14, r11
    r14 = v6517;

    // 0x1425a9874: mov rcx, rdx
    rcx = v6595;

    // 0x1425a987b: mov rdi, rdx
    rdi = v6595;

    // 0x1425a98b2: sub rcx, rbx
    rcx = t181;

    // 0x1425a98b9: add rcx, rbx
    rcx = v6021;

    // 0x1425a98ed: mov rdx, r14
    rdx = v6586;

    // 0x1425a98f7: mov rcx, rdx
    rcx = v6754;

    // 0x1425a98fe: mov r8, rdx
    r8 = v6754;

    // 0x1425a9924: mov r9, rcx
    r9 = v6818;

    // 0x1425a9931: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2805;

    // 0x1425a9938: mov rdx, r8
    rdx = v6824;

    // 0x1425a9942: mov rcx, rdx
    rcx = v6835;

    // 0x1425a9949: mov rsi, rdx
    rsi = v6835;

    // 0x1425a996b: mov rdx, r8
    rdx = v6824;

    // 0x1425a9975: mov rcx, rdx
    rcx = v6904;

    // 0x1425a997c: mov rdi, rdx
    rdi = v6904;

    // 0x1425a99a1: sub r15, r11
    r15 = v6957;

    // 0x1425a99ab: imul r15, rax
    r15 = v6959;

    // 0x1425a99d1: mov rdx, r8
    rdx = v6824;

    // 0x1425a99db: mov rcx, rdx
    rcx = v7018;

    // 0x1425a99e2: mov rdi, rdx
    rdi = v7018;

    // 0x1425a9a15: mov rdx, r8
    rdx = v6824;

    // 0x1425a9a1f: mov rcx, rdx
    rcx = v7092;

    // 0x1425a9a26: mov rdi, rdx
    rdi = v7092;

    // 0x1425a9a47: sete bl
    rbx = t182;

    // 0x1425a9a57: mov rdx, r8
    rdx = v6824;

    // 0x1425a9a61: mov rcx, rdx
    rcx = v7166;

    // 0x1425a9a68: mov rdi, rdx
    rdi = v7166;

    // 0x1425a9a83: add r15, r11
    r15 = v6980;

    // 0x1425a9a86: mov rax, rdi
    rax = v7206;

    // 0x1425a9aaf: add r14, r15
    r14 = v7224;

    // 0x1425a9abc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2845;

    // 0x1425a9ac0: xor rdx, rax
    rdx = t183;

    // 0x1425a9ac3: imul rdx, rax
    rdx = t184;

    // 0x1425a9ac7: mov rcx, rdx
    rcx = v7311;

    // 0x1425a9aca: shr rcx, 0x3c
    rcx = t185;

    // 0x1425a9ace: mov rsi, rdx
    rsi = v7311;

    // 0x1425a9ad1: shr rsi, 0x20
    rsi = t186;

    // 0x1425a9ad5: shr rsi, cl
    rsi = t187;

    // 0x1425a9ad8: xor rsi, rdx
    rsi = t188;

    // 0x1425a9adb: imul rsi, rax
    rsi = t189;

    // 0x1425a9adf: xor rsi, r13
    rsi = t190;

    // 0x1425a9ae9: mov r8, qword ptr [rbp - 0x10]
    r8 = v4057;

    // 0x1425a9af0: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x1425a9b0f: sub rsi, r14
    rsi = t191;

    // 0x1425a9b12: sub rsi, r10
    rsi = v7409;

    // 0x1425a9b1f: mov r13, qword ptr [rbp - 0x48]
    r13 = v3218;

    // 0x1425a9b23: mov rdx, r13
    rdx = v7427;

    // 0x1425a9b26: xor rdx, rax
    rdx = t192;

    // 0x1425a9b29: imul rdx, rax
    rdx = t193;

    // 0x1425a9b2d: mov rcx, rdx
    rcx = v7438;

    // 0x1425a9b30: shr rcx, 0x3c
    rcx = t194;

    // 0x1425a9b34: mov r15, rdx
    r15 = v7438;

    // 0x1425a9b37: shr r15, 0x20
    r15 = t195;

    // 0x1425a9b3b: shr r15, cl
    r15 = t196;

    // 0x1425a9b48: add rbx, rsi
    rbx = t197;

    // 0x1425a9b4b: xor r15, rdx
    r15 = t198;

    // 0x1425a9b4e: imul r15, rax
    r15 = t199;

    // 0x1425a9b5c: mov rsi, r13
    rsi = v7427;

    // 0x1425a9b5f: xor rsi, rdx
    rsi = t200;

    // 0x1425a9b62: imul rsi, rdx
    rsi = t201;

    // 0x1425a9b66: mov rcx, rsi
    rcx = v7499;

    // 0x1425a9b69: shr rcx, 0x3c
    rcx = t202;

    // 0x1425a9b6d: mov rax, rsi
    rax = v7499;

    // 0x1425a9b70: shr rax, 0x20
    rax = t203;

    // 0x1425a9b74: shr rax, cl
    rax = t204;

    // 0x1425a9b77: xor rax, rsi
    rax = t205;

    // 0x1425a9b7a: imul rax, rdx
    rax = t206;

    // 0x1425a9b7e: xor rax, r15
    rax = t207;

    // 0x1425a9b8b: mov rsi, r13
    rsi = v7427;

    // 0x1425a9b8e: xor rsi, rdx
    rsi = t208;

    // 0x1425a9b91: imul rsi, rdx
    rsi = t209;

    // 0x1425a9b95: mov rcx, rsi
    rcx = v7557;

    // 0x1425a9b98: shr rcx, 0x3c
    rcx = t210;

    // 0x1425a9b9c: mov r9, rsi
    r9 = v7557;

    // 0x1425a9b9f: shr r9, 0x20
    r9 = t211;

    // 0x1425a9ba3: shr r9, cl
    r9 = t212;

    // 0x1425a9bb0: xor rcx, rax
    rcx = t213;

    // 0x1425a9bb3: xor r9, rsi
    r9 = t214;

    // 0x1425a9bb6: imul r9, rdx
    r9 = t215;

    // 0x1425a9bba: xor r9, r15
    r9 = t216;

    // 0x1425a9bc7: xor rdi, r9
    rdi = t217;

    // 0x1425a9bca: or rdi, rcx
    rdi = t218;

    // 0x1425a9bd7: mov rdx, r13
    rdx = v7427;

    // 0x1425a9bda: xor rdx, rax
    rdx = t219;

    // 0x1425a9bdd: imul rdx, rax
    rdx = t220;

    // 0x1425a9be1: mov rcx, rdx
    rcx = v7640;

    // 0x1425a9be4: shr rcx, 0x3c
    rcx = t221;

    // 0x1425a9be8: mov rsi, rdx
    rsi = v7640;

    // 0x1425a9beb: shr rsi, 0x20
    rsi = t222;

    // 0x1425a9bef: shr rsi, cl
    rsi = t223;

    // 0x1425a9bf2: xor rsi, rdx
    rsi = t224;

    // 0x1425a9bf5: imul rsi, rax
    rsi = t225;

    // 0x1425a9bf9: xor rsi, r15
    rsi = t226;

    // 0x1425a9c06: xor rax, rsi
    rax = t227;

    // 0x1425a9c09: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5754;

    // 0x1425a9c1b: mov r8, r11
    r8 = v7373;

    // 0x1425a9c1e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4137;

    // 0x1425a9c29: add r9, r14
    r9 = v7292;

    // 0x1425a9c4a: or rax, rdi
    rax = t228;

    // 0x1425a9c4d: sete r11b
    r11 = t229;

    // 0x1425a9c5b: mov rdi, r13
    rdi = v7427;

    // 0x1425a9c5e: xor rdi, rax
    rdi = t230;

    // 0x1425a9c61: imul rdi, rax
    rdi = t231;

    // 0x1425a9c65: mov rcx, rdi
    rcx = v7797;

    // 0x1425a9c68: shr rcx, 0x3c
    rcx = t232;

    // 0x1425a9c6c: mov rdx, rdi
    rdx = v7797;

    // 0x1425a9c6f: shr rdx, 0x20
    rdx = t233;

    // 0x1425a9c73: shr rdx, cl
    rdx = t234;

    // 0x1425a9c76: xor rdx, rdi
    rdx = t235;

    // 0x1425a9c79: imul rdx, rax
    rdx = t236;

    // 0x1425a9c7d: xor rdx, r15
    rdx = t237;

    // 0x1425a9c80: sub rdx, r14
    rdx = t238;

    // 0x1425a9c83: sub rdx, r10
    rdx = v7844;

    // 0x1425a9c86: sub rdx, rbx
    rdx = v7852;

    // 0x1425a9c89: sub rdx, rsi
    rdx = v7860;

    // 0x1425a9c96: add rax, rdx
    rax = t239;

    // 0x1425a9ca0: add r9, rsi
    r9 = v7886;

    // 0x1425a9cd8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3270;

    // 0x1425a9cf9: add r9, rax
    r9 = v8001;

    // 0x1425a9d00: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2792;

    // 0x1425a9d04: sub rsi, r15
    rsi = t240;

    // 0x1425a9d07: mov rax, qword ptr [rbp - 0x68]
    rax = v6864;

    // 0x1425a9d23: add r15, rax
    r15 = v7992;

    // 0x1425a9d26: mov rcx, rdx
    rcx = v7963;

    // 0x1425a9d3c: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8092;

    // 0x1425a9d62: add rax, rdi
    rax = v8100;

    // 0x1425a9d65: sub rsi, rax
    rsi = t241;

    // 0x1425a9d6d: sub rsi, r14
    rsi = v8144;

    // 0x1425a9d7a: add r13, rsi
    r13 = t242;

    // 0x1425a9d95: sub rax, r14
    rax = v8195;

    // 0x1425a9d98: sub rax, r13
    rax = v8203;

    // 0x1425a9db4: or r11, qword ptr [rbp - 0xa8]
    r11 = v7753;

    // 0x1425a9dc5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3257;

    // 0x1425a9dc9: mov edx, r9d
    rdx = t243;

    // 0x1425a9dcc: and edx, r8d
    rdx = t244;

    // 0x1425a9dcf: mov eax, r9d
    rax = t245;

    // 0x1425a9dd2: and eax, 0x7f812a4
    rax = t246;

    // 0x1425a9dd7: add eax, eax
    rax = t247;

    // 0x1425a9dd9: lea r11d, [r9 + 0xff812a4]
    r11 = t248;

    // 0x1425a9de0: and r11d, r8d
    r11 = t249;

    // 0x1425a9de3: neg eax
    rax = t250;

    // 0x1425a9de5: add eax, r9d
    rax = t251;

    // 0x1425a9de8: add eax, 0xff812a4
    rax = t252;

    // 0x1425a9ded: and eax, r8d
    rax = t253;

    // 0x1425a9df0: mov rsi, r9
    rsi = v8264;

    // 0x1425a9df3: shr rsi, 0x1c
    rsi = t254;

    // 0x1425a9df7: mov ecx, esi
    rcx = t255;

    // 0x1425a9df9: and ecx, r8d
    rcx = t256;

    // 0x1425a9dfc: shr r9, 0x1b
    r9 = t257;

    // 0x1425a9e00: and r9d, 0x1291aaf
    r9 = t258;

    // 0x1425a9e0c: seta bl
    rbx = t259;

    // 0x1425a9e0f: mov r12, qword ptr [rbp - 0x130]
    r12 = v4803;

    // 0x1425a9e16: mov r8, qword ptr [rbp - 0x128]
    r8 = v4831;

    // 0x1425a9e1d: mov r10d, dword ptr [rbp - 0x58]
    r10 = t113;

    // 0x1425a9e28: adc esi, 0x8948d57
    rsi = t260;

    // 0x1425a9e2e: mov edx, esi
    rdx = t260;

    // 0x1425a9e30: sub edx, r9d
    rdx = t261;

    // 0x1425a9e33: sub edx, ebx
    rdx = t262;

    // 0x1425a9e35: mov r11d, edx
    r11 = t262;

    // 0x1425a9e38: shl rdx, 0x1c
    rdx = t263;

    // 0x1425a9e3c: or rax, rdx
    rax = t264;

    // 0x1425a9e45: and r11d, r8d
    r11 = t265;

    // 0x1425a9e48: mov r12, qword ptr [rbp - 0x78]
    r12 = v3257;

    // 0x1425a9e4c: mov rdx, r12
    rdx = v8471;

    // 0x1425a9e4f: shr rdx, 0x38
    rdx = t266;

    // 0x1425a9e53: shr r12, 0x37
    r12 = t267;

    // 0x1425a9e57: and esi, r8d
    rsi = t268;

    // 0x1425a9e5d: seta r11b
    r11 = t269;

    // 0x1425a9e61: add r9d, ebx
    r9 = t270;

    // 0x1425a9e64: sete r9b
    r9 = t271;

    // 0x1425a9e68: and bl, r9b
    rbx = t272;

    // 0x1425a9e6b: or bl, r11b
    rbx = t273;

    // 0x1425a9e6e: add bl, r12b
    rbx = t274;

    // 0x1425a9e73: adc dl, 0
    rdx = t275;

    // 0x1425a9e76: not bl
    rbx = t276;

    // 0x1425a9e78: add bl, dl
    rbx = t277;

    // 0x1425a9e7a: movzx edx, bl
    rdx = t278;

    // 0x1425a9e7d: shl rdx, 0x38
    rdx = t279;

    // 0x1425a9e8b: and rax, rcx
    rax = t280;

    // 0x1425a9e8e: sub rax, r15
    rax = t281;

    // 0x1425a9e91: add rax, rdx
    rax = t282;

    // 0x1425a9e94: sub rax, rdi
    rax = t283;

    // 0x1425a9e9a: sub rax, r14
    rax = v8602;

    // 0x1425a9e9d: add rdi, r14
    rdi = v8610;

    // 0x1425a9ea0: sub rax, r13
    rax = v8618;

    // 0x1425a9ea3: add rdi, r13
    rdi = v8626;

    // 0x1425a9ea6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8229;

    // 0x1425a9ead: sub rax, rcx
    rax = v8634;

    // 0x1425a9eb0: add rdi, rcx
    rdi = v8642;

    // 0x1425a9eb8: add rdi, rax
    rdi = v8660;

    // 0x1425a9ec9: mov r9, qword ptr [rbp - 0x170]
    r9 = v3192;

    // 0x1425a9ed0: sub r9, rcx
    r9 = v8695;

    // 0x1425a9ed8: mov r11, qword ptr [rbp - 0x178]
    r11 = v3179;

    // 0x1425a9edf: sbb r11, rsi
    r11 = v8707;

    // 0x1425a9ee2: mov eax, dword ptr [rbp - 0x8c]
    rax = t284;

    // 0x1425a9ee8: and al, byte ptr [rbp - 4]
    rax = t285;

    // 0x1425a9eeb: and al, byte ptr [rbp - 5]
    rax = t286;

    // 0x1425a9eee: movzx r8d, al
    r8 = t287;

    // 0x1425a9ef2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4057;

    // 0x1425a9ef9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3160;

    // 0x1425a9f02: mov al, byte ptr [rbp - 1]
    rax = t288;

    // 0x1425a9f05: and al, byte ptr [rbp - 2]
    rax = t288;

    // 0x1425a9f08: and al, byte ptr [rbp - 3]
    rax = t288;

    // 0x1425a9f21: mov r12, qword ptr [rbp - 0x68]
    r12 = v6864;

    // 0x1425a9f2c: mov rdi, r11
    rdi = v8709;

    // 0x1425a9f36: add rdx, rdi
    rdx = v8840;

    // 0x1425a9f39: add rax, rcx
    rax = v8693;

    // 0x1425a9f4c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3298;

    // 0x1425a9f50: mov rsi, rcx
    rsi = v8897;

    // 0x1425a9f64: mov r8, rdi
    r8 = v8922;

    // 0x1425a9f72: add r8, r13
    r8 = v8935;

    // 0x1425a9f7c: mov rax, rdx
    rax = v8947;

    // 0x1425a9f83: add rax, r8
    rax = v8939;

    // 0x1425a9fa0: mov rbx, rax
    rbx = v8960;

    // 0x1425a9fa6: mov r11, rax
    r11 = v8960;

    // 0x1425a9fa9: add rax, r9
    rax = v8984;

    // 0x1425a9fac: add rbx, rbx
    rbx = v8988;

    // 0x1425a9faf: mov r9, rax
    r9 = v8997;

    // 0x1425a9fb2: sub rax, rbx
    rax = v8997;

    // 0x1425a9fb5: mov r14, qword ptr [rbp - 0x98]
    r14 = v7973;

    // 0x1425a9fbc: and r14, qword ptr [rbp - 0x78]
    r14 = t289;

    // 0x1425a9fc0: mov r10, qword ptr [rbp - 0x88]
    r10 = v3205;

    // 0x1425a9fc7: sub r10, r14
    r10 = t290;

    // 0x1425a9fd5: add r14, r12
    r14 = v9025;

    // 0x1425aa005: mov r10, qword ptr [rbp - 0x80]
    r10 = v3298;

    // 0x1425aa009: mov rcx, r10
    rcx = v9128;

    // 0x1425aa020: mov rcx, r15
    rcx = v8977;

    // 0x1425aa03f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5836;

    // 0x1425aa046: mov r8, qword ptr [rbp - 0x100]
    r8 = v6680;

    // 0x1425aa079: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6195;

    // 0x1425aa080: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6386;

    // 0x1425aa0a9: sub rcx, r14
    rcx = t291;

    // 0x1425aa0ac: imul rcx, qword ptr [rbp - 0x20]
    rcx = v9346;

    // 0x1425aa0b1: lea rax, [r14 + rcx]
    rax = t292;

    // 0x1425aa0b5: sub r8, rax
    r8 = t293;

    // 0x1425aa0bd: add rcx, r8
    rcx = v9354;

    // 0x1425aa0c0: add r14, rcx
    r14 = t294;

    // 0x1425aa0c3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9034;

    // 0x1425aa0ca: sub rdx, rcx
    rdx = t295;

    // 0x1425aa0cd: sub rdx, r12
    rdx = v9390;

    // 0x1425aa0d0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7698;

    // 0x1425aa0d4: mov r13, qword ptr [rbp - 0x28]
    r13 = v7392;

    // 0x1425aa0d8: or rcx, r13
    rcx = v9408;

    // 0x1425aa0df: mov rdi, rdx
    rdi = v9417;

    // 0x1425aa0e2: mov rcx, r10
    rcx = v9128;

    // 0x1425aa112: add r15, rdx
    r15 = v9434;

    // 0x1425aa115: add r14, rdi
    r14 = v9380;

    // 0x1425aa118: mov r10, rdi
    r10 = v9421;

    // 0x1425aa146: mov rdx, r15
    rdx = v9453;

    // 0x1425aa157: mov r9, r15
    r9 = v9453;

    // 0x1425aa190: mov r11, r15
    r11 = v9453;

    // 0x1425aa1b6: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x1425aa1bd: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8009;

    // 0x1425aa1c5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8672;

    // 0x1425aa1ce: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8876;

    // 0x1425aa1d7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8857;

    // 0x1425aa1f4: sub rcx, rax
    rcx = t296;

    // 0x1425aa203: add rcx, rax
    rcx = t297;

    // 0x1425aa206: sub rcx, r8
    rcx = v9839;

    // 0x1425aa209: sub rcx, r10
    rcx = v9847;

    // 0x1425aa20c: mov r8, qword ptr [rbp - 0x30]
    r8 = v8244;

    // 0x1425aa214: add rcx, r14
    rcx = v9461;

    // 0x1425aa21c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x1425aa223: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3270;

    // 0x1425aa22a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7943;

    // 0x1425aa234: mov rcx, rax
    rcx = v9902;

    // 0x1425aa244: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6967;

    // 0x1425aa248: or rcx, r13
    rcx = v9922;

    // 0x1425aa24b: mov r13, qword ptr [rbp - 0x38]
    r13 = v7270;

    // 0x1425aa24f: or rcx, r13
    rcx = v9924;

    // 0x1425aa252: mov rsi, rcx
    rsi = v9933;

    // 0x1425aa255: mov r14, qword ptr [rbp - 0x68]
    r14 = v6864;

    // 0x1425aa259: or rsi, r14
    rsi = v9940;

    // 0x1425aa25c: mov rdi, rsi
    rdi = v9944;

    // 0x1425aa25f: mov r15, qword ptr [rbp - 0x60]
    r15 = v7698;

    // 0x1425aa263: or rdi, r15
    rdi = v9951;

    // 0x1425aa266: imul rdi, rax
    rdi = v9914;

    // 0x1425aa29a: add rdi, rdx
    rdi = v10012;

    // 0x1425aa2a7: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3244;

    // 0x1425aa2ae: sub rdx, r9
    rdx = v10036;

    // 0x1425aa2b6: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3231;

    // 0x1425aa2bd: sbb r11, r10
    r11 = v10048;

    // 0x1425aa2c0: mov rax, qword ptr [rbp - 0x18]
    rax = v8820;

    // 0x1425aa2cb: add rdx, r11
    rdx = v10060;

    // 0x1425aa2ce: add rax, r9
    rax = v10034;

    // 0x1425aa2e3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3285;

    // 0x1425aa2ea: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6021;

    // 0x1425aa2f1: sub rdi, rdx
    rdi = t298;

    // 0x1425aa2f4: mov rax, rsi
    rax = v9944;

    // 0x1425aa2f7: imul rax, rdi
    rax = v10130;

    // 0x1425aa2fb: mov r9, qword ptr [rbp - 0x138]
    r9 = v6260;

    // 0x1425aa302: sub r9, rdx
    r9 = t299;

    // 0x1425aa305: add rdx, rax
    rdx = t300;

    // 0x1425aa308: sub r9, rax
    r9 = t301;

    // 0x1425aa30b: sub rdi, rax
    rdi = t302;

    // 0x1425aa312: add rdx, r9
    rdx = v10154;

    // 0x1425aa315: sub rdi, r9
    rdi = v10170;

    // 0x1425aa31c: add rdi, rdx
    rdi = v10182;

    // 0x1425aa327: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3298;

    // 0x1425aa32b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4211;

    // 0x1425aa335: imul rsi, rdx
    rsi = v10225;

    // 0x1425aa349: sub rax, rdi
    rax = v10253;

    // 0x1425aa350: add rdi, rax
    rdi = v10263;

    // 0x1425aa353: sub rdx, rax
    rdx = v10245;

    // 0x1425aa35a: add rdx, rdi
    rdx = v10267;

    // 0x1425aa365: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3311;

    // 0x1425aa36c: mov rax, rsi
    rax = v10306;

    // 0x1425aa36f: and rax, 0xffffffffffff0000
    rax = t303;

    // 0x1425aa37c: or rdx, rax
    rdx = t304;

    // 0x1425aa37f: sub rsi, rdx
    rsi = t305;

    // 0x1425aa382: or rcx, r8
    rcx = v9933;

    // 0x1425aa385: or rcx, r15
    rcx = v10334;

    // 0x1425aa388: or rcx, r14
    rcx = v10341;

    // 0x1425aa38b: imul rsi, rcx
    rsi = v10326;

    // 0x1425aa38f: add rsi, rdx
    rsi = t306;

    // 0x1425aa39a: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3324;

    // 0x1425aa3a1: sub rdi, rbx
    rdi = t307;

    // 0x1425aa3a4: mov rax, qword ptr [rbp - 0x190]
    rax = v3740;

    // 0x1425aa3ab: sub rdi, rax
    rdi = t308;

    // 0x1425aa3b8: add rdi, rdx
    rdi = t309;

    // 0x1425aa3bb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8046;

    // 0x1425aa3c5: mov rax, r14
    rax = v9942;

    // 0x1425aa3cc: sub rdx, rax
    rdx = v10410;

    // 0x1425aa3cf: mov rsi, rdx
    rsi = v10424;

    // 0x1425aa3df: imul rdx, qword ptr [rbp - 0x20]
    rdx = v10436;

    // 0x1425aa3e4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7392;

    // 0x1425aa3e8: or rsi, r13
    rsi = v9931;

    // 0x1425aa3eb: or rsi, r8
    rsi = v9863;

    // 0x1425aa3ee: or rsi, r15
    rsi = v9953;

    // 0x1425aa3f1: mov r13, r15
    r13 = v9953;

    // 0x1425aa3f4: sub rdi, rax
    rdi = v10400;

    // 0x1425aa3f7: sub rdi, rdx
    rdi = t310;

    // 0x1425aa3fe: add rax, qword ptr [rbp - 0x1a0]
    rax = v3818;

    // 0x1425aa408: add rax, rdi
    rax = v10501;

    // 0x1425aa41d: imul rax, qword ptr [rbp - 0x1c0]
    rax = t311;

    // 0x1425aa425: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5590;

    // 0x1425aa42c: or rdx, qword ptr [rbp - 0x168]
    rdx = t312;

    // 0x1425aa433: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5699;

    // 0x1425aa43a: or rsi, qword ptr [rbp - 0xd0]
    rsi = t313;

    // 0x1425aa441: or rdx, r8
    rdx = v10536;

    // 0x1425aa444: or rsi, rdx
    rsi = t314;

    // 0x1425aa447: imul rsi, qword ptr [rbp - 0x1d0]
    rsi = t315;

    // 0x1425aa44f: add rsi, rax
    rsi = t316;

    // 0x1425aa464: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x1425aa46b: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3337;

    // 0x1425aa472: sub rsi, rax
    rsi = t317;

    // 0x1425aa47f: add rdx, rsi
    rdx = t318;

    // 0x1425aa482: imul rdx, rcx
    rdx = v10612;

    // 0x1425aa493: add rcx, rdx
    rcx = t319;

    // 0x1425aa4a0: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3363;

    // 0x1425aa4a7: sub rdx, rsi
    rdx = v10646;

    // 0x1425aa4af: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v3350;

    // 0x1425aa4b6: sbb r9, rdi
    r9 = v10658;

    // 0x1425aa4c1: mov r15, qword ptr [rbp - 0x18]
    r15 = v8820;

    // 0x1425aa4c5: mov rax, r15
    rax = v10679;

    // 0x1425aa4cf: add rdx, r9
    rdx = v10688;

    // 0x1425aa4d2: add rax, rsi
    rax = v10644;

    // 0x1425aa4ea: mov r10, qword ptr [rbp - 0x78]
    r10 = v3257;

    // 0x1425aa4ee: and rcx, r10
    rcx = t320;

    // 0x1425aa4f1: add rcx, rcx
    rcx = t321;

    // 0x1425aa4fe: add rsi, r10
    rsi = t322;

    // 0x1425aa501: mov rdi, rsi
    rdi = v10748;

    // 0x1425aa504: sub rsi, rcx
    rsi = t323;

    // 0x1425aa507: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v2828;

    // 0x1425aa50e: mov r11, qword ptr [rbp - 0x188]
    r11 = v4569;

    // 0x1425aa515: sub r9, r11
    r9 = t324;

    // 0x1425aa51c: mov rcx, r10
    rcx = v10729;

    // 0x1425aa529: and rcx, rbx
    rcx = t325;

    // 0x1425aa52c: and rdi, rbx
    rdi = t326;

    // 0x1425aa52f: mov rdx, r10
    rdx = v10729;

    // 0x1425aa532: shr rdx, 0x2a
    rdx = t327;

    // 0x1425aa536: shr r10, 0x29
    r10 = t328;

    // 0x1425aa53a: and r10d, 0x29228b
    r10 = t329;

    // 0x1425aa544: adc edx, 0
    rdx = t330;

    // 0x1425aa547: and rsi, rbx
    rsi = t331;

    // 0x1425aa54d: sbb edx, r10d
    rdx = t332;

    // 0x1425aa559: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2965;

    // 0x1425aa560: mov edi, r14d
    rdi = t333;

    // 0x1425aa563: shl edi, cl
    rdi = t334;

    // 0x1425aa565: xor edi, r14d
    rdi = t335;

    // 0x1425aa571: mov ebx, edi
    rbx = t335;

    // 0x1425aa573: shr ebx, cl
    rbx = t336;

    // 0x1425aa57d: xor ebx, edi
    rbx = t337;

    // 0x1425aa57f: add edx, 0x149145
    rdx = t338;

    // 0x1425aa585: shl rdx, 0x2a
    rdx = t339;

    // 0x1425aa592: mov edi, ebx
    rdi = t337;

    // 0x1425aa594: shl edi, cl
    rdi = t340;

    // 0x1425aa596: or rdx, rsi
    rdx = t341;

    // 0x1425aa599: add r9, r11
    r9 = v10768;

    // 0x1425aa59c: xor edi, ebx
    rdi = t342;

    // 0x1425aa59e: mov eax, edi
    rax = t342;

    // 0x1425aa5a0: shr eax, 0x1e
    rax = t343;

    // 0x1425aa5a3: mov rcx, r8
    rcx = v10591;

    // 0x1425aa5ac: shl edi, cl
    rdi = t344;

    // 0x1425aa5ae: or edi, eax
    rdi = t345;

    // 0x1425aa5ba: imul rax, rdi
    rax = t346;

    // 0x1425aa5be: mov rsi, r9
    rsi = v10999;

    // 0x1425aa5c1: mov r9, qword ptr [rbp - 0x70]
    r9 = v3270;

    // 0x1425aa5d6: imul rcx, rdx
    rcx = t347;

    // 0x1425aa5da: sub rdx, rsi
    rdx = t348;

    // 0x1425aa5dd: mov r10, qword ptr [rbp - 0x20]
    r10 = v6967;

    // 0x1425aa5e1: imul rdx, r10
    rdx = v11090;

    // 0x1425aa5e5: sub rcx, rsi
    rcx = t349;

    // 0x1425aa5e8: sub rcx, rdx
    rcx = t350;

    // 0x1425aa5eb: mov r11, qword ptr [rbp - 0x38]
    r11 = v7270;

    // 0x1425aa5f3: sub rax, rsi
    rax = t351;

    // 0x1425aa5f6: sub rax, rdx
    rax = t352;

    // 0x1425aa5f9: sub rax, rcx
    rax = v11134;

    // 0x1425aa5fc: mov r8, qword ptr [rbp - 0x28]
    r8 = v7392;

    // 0x1425aa604: sub r14, rsi
    r14 = t353;

    // 0x1425aa607: mov rdi, rsi
    rdi = v11064;

    // 0x1425aa60a: sub r14, rdx
    r14 = t354;

    // 0x1425aa60d: sub r14, rcx
    r14 = v11166;

    // 0x1425aa610: sub r14, rax
    r14 = v11174;

    // 0x1425aa617: mov rsi, r9
    rsi = v11076;

    // 0x1425aa61a: sub rsi, rdx
    rsi = t355;

    // 0x1425aa61d: sub rsi, rcx
    rsi = v11196;

    // 0x1425aa620: sub rsi, rax
    rsi = v11204;

    // 0x1425aa623: sub rsi, r14
    rsi = v11212;

    // 0x1425aa626: mov r9, rsi
    r9 = v11220;

    // 0x1425aa633: add rsi, r9
    rsi = t356;

    // 0x1425aa63b: add rdx, rdi
    rdx = t357;

    // 0x1425aa63e: add rdx, rcx
    rdx = v11244;

    // 0x1425aa641: add rdx, rax
    rdx = v11252;

    // 0x1425aa644: add rdx, r14
    rdx = v11260;

    // 0x1425aa647: add rdx, rsi
    rdx = v11268;

    // 0x1425aa65c: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3389;

    // 0x1425aa663: sub rdx, rcx
    rdx = v11299;

    // 0x1425aa66b: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3376;

    // 0x1425aa672: sbb rax, rsi
    rax = v11311;

    // 0x1425aa679: mov rdi, rax
    rdi = v11321;

    // 0x1425aa67c: mov rax, r15
    rax = v10679;

    // 0x1425aa682: add rdx, rdi
    rdx = v11325;

    // 0x1425aa685: add rax, rcx
    rax = v11297;

    // 0x1425aa69b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6699;

    // 0x1425aa6a2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7206;

    // 0x1425aa6bd: add rax, rcx
    rax = v11380;

    // 0x1425aa6d1: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7351;

    // 0x1425aa6d8: sub rdx, rax
    rdx = t358;

    // 0x1425aa6db: sub rdx, rcx
    rdx = v11430;

    // 0x1425aa6de: mov rsi, rdx
    rsi = v11438;

    // 0x1425aa6eb: add rdx, rsi
    rdx = t359;

    // 0x1425aa6f5: add rax, rcx
    rax = v11458;

    // 0x1425aa709: add rcx, rdx
    rcx = v11476;

    // 0x1425aa71e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6864;

    // 0x1425aa73e: add rcx, rdx
    rcx = v11521;

    // 0x1425aa741: imul rcx, r10
    rcx = v11523;

    // 0x1425aa759: sub rdx, rsi
    rdx = v11535;

    // 0x1425aa774: sub rdx, rdi
    rdx = v11557;

    // 0x1425aa788: sub rdx, r8
    rdx = v11587;

    // 0x1425aa7a0: sub rdx, r9
    rdx = v11609;

    // 0x1425aa7b8: add rax, qword ptr [rbp - 0xc0]
    rax = v3272;

    // 0x1425aa7c2: add rax, rsi
    rax = v11661;

    // 0x1425aa7c5: add rax, rdi
    rax = v11669;

    // 0x1425aa7c8: add rax, r8
    rax = v11677;

    // 0x1425aa7cb: add rax, r9
    rax = v11685;

    // 0x1425aa7ce: add rax, r10
    rax = v11693;

    // 0x1425aa7e9: pop rbp
    rbp = v2057;

    // 0x1403df022: mov rsp, r12
    rsp = v9735;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9750;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9869;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10024;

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
    r9 = v10202;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10287;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10359;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10509;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10570;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10634;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11276;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025f99: mov rsi, rcx
    rsi = v11753;

    // 0x140025fa6: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140025fb0: mov r10, rdx
    r10 = v11809;

    // 0x140025fb3: imul r10, r9
    r10 = t360;

    // 0x140025fb7: mov rbx, r10
    rbx = v11895;

    // 0x140025fba: shr rbx, 0x20
    rbx = t361;

    // 0x140025fbe: mov rcx, r10
    rcx = v11895;

    // 0x140025fc1: shr rcx, 0x3c
    rcx = t362;

    // 0x140025fc5: shr rbx, cl
    rbx = t363;

    // 0x140025fc8: xor rbx, r10
    rbx = t364;

    // 0x140025fcb: imul rbx, r9
    rbx = t365;

    // 0x140025fcf: xor rbx, rdx
    rbx = t366;

    // 0x140025fd5: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025fe8: imul rcx, rbx
    rcx = t367;

    // 0x140025ff6: xor rdi, rdx
    rdi = t368;

    // 0x140025ff9: xor rdi, rcx
    rdi = t369;

    // 0x140025ffc: imul rbx, rax
    rbx = t370;

    // 0x140026007: sub rax, rbx
    rax = t371;

    // 0x14002600a: mov rcx, rdi
    rcx = v11970;

    // 0x14002600d: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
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
    *(uint8_t*)0x7fff001fee97 = t386;
    *(uint8_t*)0x7fff001fee96 = t387;
    *(uint8_t*)0x7fff001fee95 = t388;
    *(uint8_t*)0x7fff001fee94 = t389;
    *(uint8_t*)0x7fff001fee93 = t390;
    *(uint8_t*)0x7fff001fee92 = t391;
    *(uint8_t*)0x7fff001fee91 = t392;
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
    *(uint8_t*)0x7fff001feecf = t393;
    *(uint8_t*)0x7fff001feece = t394;
    *(uint8_t*)0x7fff001feecd = t395;
    *(uint8_t*)0x7fff001feecc = t396;
    *(uint8_t*)0x7fff001feecb = t397;
    *(uint8_t*)0x7fff001feeca = t398;
    *(uint8_t*)0x7fff001feec9 = t399;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t400;
    *(uint8_t*)0x7fff001fee26 = t401;
    *(uint8_t*)0x7fff001fee25 = t402;
    *(uint8_t*)0x7fff001fee24 = t403;
    *(uint8_t*)0x7fff001fee23 = t404;
    *(uint8_t*)0x7fff001fee22 = t405;
    *(uint8_t*)0x7fff001fee21 = t406;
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
    *(uint8_t*)0x7fff001fef2f = t407;
    *(uint8_t*)0x7fff001fef2e = t408;
    *(uint8_t*)0x7fff001fef2d = t409;
    *(uint8_t*)0x7fff001fef2c = t410;
    *(uint8_t*)0x7fff001fef2b = t411;
    *(uint8_t*)0x7fff001fef2a = t412;
    *(uint8_t*)0x7fff001fef29 = t413;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t421;
    *(uint8_t*)0x7fff001fef46 = t422;
    *(uint8_t*)0x7fff001fef45 = t423;
    *(uint8_t*)0x7fff001fef44 = t424;
    *(uint8_t*)0x7fff001fef43 = t425;
    *(uint8_t*)0x7fff001fef42 = t426;
    *(uint8_t*)0x7fff001fef41 = t427;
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
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t435;
    *(uint8_t*)0x7fff001fef96 = t436;
    *(uint8_t*)0x7fff001fef95 = t437;
    *(uint8_t*)0x7fff001fef94 = t438;
    *(uint8_t*)0x7fff001fef93 = t439;
    *(uint8_t*)0x7fff001fef92 = t440;
    *(uint8_t*)0x7fff001fef91 = t441;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t442;
    *(uint8_t*)0x7fff001fef9e = t443;
    *(uint8_t*)0x7fff001fef9d = t444;
    *(uint8_t*)0x7fff001fef9c = t445;
    *(uint8_t*)0x7fff001fef9b = t446;
    *(uint8_t*)0x7fff001fef9a = t447;
    *(uint8_t*)0x7fff001fef99 = t448;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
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

    // 0x1403e3ee3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014a135: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014a146: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425a8c61: push rbp
    *(uint8_t*)0x7fff001fee37 = t428;
    *(uint8_t*)0x7fff001fee36 = t429;
    *(uint8_t*)0x7fff001fee35 = t430;
    *(uint8_t*)0x7fff001fee34 = t431;
    *(uint8_t*)0x7fff001fee33 = t432;
    *(uint8_t*)0x7fff001fee32 = t433;
    *(uint8_t*)0x7fff001fee31 = t434;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425a8c71: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t456;
    *(uint8_t*)0x7fff001fee06 = t457;
    *(uint8_t*)0x7fff001fee05 = t458;
    *(uint8_t*)0x7fff001fee04 = t459;
    *(uint8_t*)0x7fff001fee03 = t460;
    *(uint8_t*)0x7fff001fee02 = t461;
    *(uint8_t*)0x7fff001fee01 = t462;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1425a8c8f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x14a2d50a3c663caa;

    // 0x1425a8c9e: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t463;
    *(uint8_t*)0x7fff001fec4e = t464;
    *(uint8_t*)0x7fff001fec4d = t465;
    *(uint8_t*)0x7fff001fec4c = t466;
    *(uint8_t*)0x7fff001fec4b = t467;
    *(uint8_t*)0x7fff001fec4a = t468;
    *(uint8_t*)0x7fff001fec49 = t469;
    *(uint64_t*)0x7fff001fec48 = v2828;

    // 0x1425a8cca: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t470;
    *(uint8_t*)0x7fff001fee0e = t471;
    *(uint8_t*)0x7fff001fee0d = t472;
    *(uint8_t*)0x7fff001fee0c = t473;
    *(uint8_t*)0x7fff001fee0b = t474;
    *(uint8_t*)0x7fff001fee0a = t475;
    *(uint8_t*)0x7fff001fee09 = t476;
    *(uint64_t*)0x7fff001fee08 = v2845;

    // 0x1425a8ce6: xor eax, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1425a8ce8: imul esi, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1425a8d10: xor edi, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1425a8d21: imul eax, edi
    *(bytes<0>*)<sym> = t480;

    // 0x1425a8d24: xor eax, esi
    *(bytes<0>*)<sym> = t481;

    // 0x1425a8d2e: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t482;
    *(uint8_t*)0x7fff001fed6e = t483;
    *(uint8_t*)0x7fff001fed6d = t484;
    *(uint8_t*)0x7fff001fed6c = t485;
    *(uint8_t*)0x7fff001fed6b = t486;
    *(uint8_t*)0x7fff001fed6a = t487;
    *(uint8_t*)0x7fff001fed69 = t488;
    *(uint64_t*)0x7fff001fed68 = v2965;

    // 0x1425a8d35: mov esi, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x1425a8d38: shl esi, cl
    *(bytes<0>*)<sym> = t490;

    // 0x1425a8d3e: xor esi, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x1425a8d43: mov ecx, eax
    *(bytes<0>*)<sym> = t492;

    // 0x1425a8d45: shr edi, cl
    *(bytes<0>*)<sym> = t493;

    // 0x1425a8d4a: xor edi, esi
    *(bytes<0>*)<sym> = t494;

    // 0x1425a8d4c: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t495;
    *(uint8_t*)0x7fff001fec76 = t496;
    *(uint8_t*)0x7fff001fec75 = t497;
    *(uint8_t*)0x7fff001fec74 = t498;
    *(uint8_t*)0x7fff001fec73 = t499;
    *(uint8_t*)0x7fff001fec72 = t500;
    *(uint8_t*)0x7fff001fec71 = t501;
    *(uint64_t*)0x7fff001fec70 = v3066;

    // 0x1425a8d93: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t502;
    *(uint8_t*)0x7fff001fec66 = t503;
    *(uint8_t*)0x7fff001fec65 = t504;
    *(uint8_t*)0x7fff001fec64 = t505;
    *(uint8_t*)0x7fff001fec63 = t506;
    *(uint8_t*)0x7fff001fec62 = t507;
    *(uint8_t*)0x7fff001fec61 = t508;
    *(uint64_t*)0x7fff001fec60 = v3139;

    // 0x1425a8da8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x75;
    *(uint8_t*)0x7fff001fed56 = 0x1b;
    *(uint8_t*)0x7fff001fed55 = 0x2a;
    *(uint8_t*)0x7fff001fed54 = 0x6d;
    *(uint8_t*)0x7fff001fed53 = 0x69;
    *(uint8_t*)0x7fff001fed52 = 0x7a;
    *(uint8_t*)0x7fff001fed51 = 0xe3;
    *(uint64_t*)0x7fff001fed50 = v3166;

    // 0x1425a8db4: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3179;

    // 0x1425a8dc0: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3192;

    // 0x1425a8dcc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t509;
    *(uint8_t*)0x7fff001fedae = t510;
    *(uint8_t*)0x7fff001fedad = t511;
    *(uint8_t*)0x7fff001fedac = t512;
    *(uint8_t*)0x7fff001fedab = t513;
    *(uint8_t*)0x7fff001fedaa = t514;
    *(uint8_t*)0x7fff001feda9 = t515;
    *(uint64_t*)0x7fff001feda8 = v3205;

    // 0x1425a8dd8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t516;
    *(uint8_t*)0x7fff001fedee = t517;
    *(uint8_t*)0x7fff001feded = t518;
    *(uint8_t*)0x7fff001fedec = t519;
    *(uint8_t*)0x7fff001fedeb = t520;
    *(uint8_t*)0x7fff001fedea = t521;
    *(uint8_t*)0x7fff001fede9 = t522;
    *(uint64_t*)0x7fff001fede8 = v3218;

    // 0x1425a8de1: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3231;

    // 0x1425a8ded: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3244;

    // 0x1425a8dfc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t523;
    *(uint8_t*)0x7fff001fedbe = t524;
    *(uint8_t*)0x7fff001fedbd = t525;
    *(uint8_t*)0x7fff001fedbc = t526;
    *(uint8_t*)0x7fff001fedbb = t527;
    *(uint8_t*)0x7fff001fedba = t528;
    *(uint8_t*)0x7fff001fedb9 = t529;
    *(uint64_t*)0x7fff001fedb8 = v3257;

    // 0x1425a8e10: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3272;

    // 0x1425a8e1f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t530;
    *(uint8_t*)0x7fff001fed5e = t531;
    *(uint8_t*)0x7fff001fed5d = t532;
    *(uint8_t*)0x7fff001fed5c = t533;
    *(uint8_t*)0x7fff001fed5b = t534;
    *(uint8_t*)0x7fff001fed5a = t535;
    *(uint8_t*)0x7fff001fed59 = t536;
    *(uint64_t*)0x7fff001fed58 = v3285;

    // 0x1425a8e2e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3298;

    // 0x1425a8e3a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t537;
    *(uint8_t*)0x7fff001fec86 = t538;
    *(uint8_t*)0x7fff001fec85 = t539;
    *(uint8_t*)0x7fff001fec84 = t540;
    *(uint8_t*)0x7fff001fec83 = t541;
    *(uint8_t*)0x7fff001fec82 = t542;
    *(uint8_t*)0x7fff001fec81 = t543;
    *(uint64_t*)0x7fff001fec80 = v3311;

    // 0x1425a8e49: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t544;
    *(uint8_t*)0x7fff001fec7e = t545;
    *(uint8_t*)0x7fff001fec7d = t546;
    *(uint8_t*)0x7fff001fec7c = t547;
    *(uint8_t*)0x7fff001fec7b = t548;
    *(uint8_t*)0x7fff001fec7a = t549;
    *(uint8_t*)0x7fff001fec79 = t550;
    *(uint64_t*)0x7fff001fec78 = v3324;

    // 0x1425a8e58: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t551;
    *(uint8_t*)0x7fff001fec6e = t552;
    *(uint8_t*)0x7fff001fec6d = t553;
    *(uint8_t*)0x7fff001fec6c = t554;
    *(uint8_t*)0x7fff001fec6b = t555;
    *(uint8_t*)0x7fff001fec6a = t556;
    *(uint8_t*)0x7fff001fec69 = t557;
    *(uint64_t*)0x7fff001fec68 = v3337;

    // 0x1425a8e67: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3350;

    // 0x1425a8e76: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3363;

    // 0x1425a8e85: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3376;

    // 0x1425a8e94: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3389;

    // 0x1425a8fe9: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3537;

    // 0x1425a8ff3: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0xaf;
    *(uint8_t*)0x7fff001feca6 = 0xa1;
    *(uint8_t*)0x7fff001feca5 = 0x12;
    *(uint8_t*)0x7fff001feca4 = 0x82;
    *(uint8_t*)0x7fff001feca3 = 0x4b;
    *(uint8_t*)0x7fff001feca2 = 0x9a;
    *(uint8_t*)0x7fff001feca1 = 0x4e;
    *(uint64_t*)0x7fff001feca0 = v3740;

    // 0x1425a901b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3270;

    // 0x1425a9022: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x14;
    *(uint8_t*)0x7fff001fec96 = 0xe2;
    *(uint8_t*)0x7fff001fec95 = 0x4a;
    *(uint8_t*)0x7fff001fec94 = 0xb4;
    *(uint8_t*)0x7fff001fec93 = 0xe2;
    *(uint8_t*)0x7fff001fec92 = 0xf9;
    *(uint8_t*)0x7fff001fec91 = 0xed;
    *(uint64_t*)0x7fff001fec90 = v3818;

    // 0x1425a9029: movdqu xmmword ptr [rax + rsi], xmm1
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint128_t*)0x7fff001fec20 = 0x0;

    // 0x1425a903a: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1425a909c: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x25;
    *(uint8_t*)0x7fff001feda2 = 0xe1;
    *(uint8_t*)0x7fff001feda1 = 0xe4;
    *(uint8_t*)0x7fff001feda0 = 0xa2;
    *(uint32_t*)0x7fff001feda0 = 0x25e1e4a2;

    // 0x1425a90ac: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3160;

    // 0x1425a90bd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfe3c2cea636f1ae9;

    // 0x1425a90c4: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4027;

    // 0x1425a90d8: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfe3c2cea636f1aea;

    // 0x1425a90df: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4057;

    // 0x1425a9114: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xcae861a5d6a445d4;

    // 0x1425a9117: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x2d;
    *(uint8_t*)0x7fff001fedf6 = 0xa;
    *(uint8_t*)0x7fff001fedf5 = 0xfb;
    *(uint8_t*)0x7fff001fedf4 = 0x61;
    *(uint8_t*)0x7fff001fedf3 = 0xda;
    *(uint8_t*)0x7fff001fedf2 = 0x1d;
    *(uint8_t*)0x7fff001fedf1 = 0xb3;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1425a911f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4137;

    // 0x1425a912d: mov word ptr [rax + rcx], r10w
    *(uint16_t*)0x7fff001fec20 = 0xe4a2;

    // 0x1425a9177: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x418;

    // 0x1425a91a1: mov r10d, edi
    *(bytes<0>*)<sym> = t558;

    // 0x1425a91a4: and r10d, 0x7ffffffc
    *(bytes<0>*)<sym> = t559;

    // 0x1425a91ae: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t560;

    // 0x1425a91b7: and r9d, esi
    *(bytes<0>*)<sym> = t561;

    // 0x1425a91ba: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1425a91c4: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0xe4;
    *(uint64_t*)0x7fff001fed78 = v4211;

    // 0x1425a91d6: mov edx, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x1425a91d9: and edx, esi
    *(bytes<0>*)<sym> = t563;

    // 0x1425a91de: cmp r10d, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x1425a91e5: add r12d, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x1425a91e8: lea r10d, [r12 + r8]
    *(bytes<0>*)<sym> = t566;

    // 0x1425a91f6: and ecx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x1425a9206: cmp edx, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x1425a920b: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t569;

    // 0x1425a921e: movzx eax, r11b
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x1425a92a6: lea r12d, [r14 + rdi]
    *(bytes<0>*)<sym> = t572;

    // 0x1425a92aa: and r12d, esi
    *(bytes<0>*)<sym> = t573;

    // 0x1425a92ba: cmp eax, r12d
    *(bytes<0>*)<sym> = t574;

    // 0x1425a92c1: add r8d, edi
    *(bytes<0>*)<sym> = t575;

    // 0x1425a92c7: and esi, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1425a92d7: cmp edx, esi
    *(bytes<0>*)<sym> = t577;

    // 0x1425a92dc: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t578;

    // 0x1425a92f2: movzx eax, dil
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x1425a92fd: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t581;
    *(uint8_t*)0x7fff001fed06 = t582;
    *(uint8_t*)0x7fff001fed05 = t583;
    *(uint8_t*)0x7fff001fed04 = t584;
    *(uint8_t*)0x7fff001fed03 = t585;
    *(uint8_t*)0x7fff001fed02 = t586;
    *(uint8_t*)0x7fff001fed01 = t587;
    *(uint64_t*)0x7fff001fed00 = v4803;

    // 0x1425a9312: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t588;
    *(uint8_t*)0x7fff001fed0e = t589;
    *(uint8_t*)0x7fff001fed0d = t590;
    *(uint8_t*)0x7fff001fed0c = t591;
    *(uint8_t*)0x7fff001fed0b = t592;
    *(uint8_t*)0x7fff001fed0a = t593;
    *(uint8_t*)0x7fff001fed09 = t594;
    *(uint64_t*)0x7fff001fed08 = v4831;

    // 0x1425a9325: and ecx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1425a9327: lea r14d, [r15 + rax]
    *(bytes<0>*)<sym> = t596;

    // 0x1425a9331: sub r14d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1425a9334: sub r14d, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x1425a9342: and eax, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x1425a9345: and r14d, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x1425a934b: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0xe4;
    *(uint64_t*)0x7fff001feca8 = v4569;

    // 0x1425a935c: mov r15d, edi
    *(bytes<0>*)<sym> = t601;

    // 0x1425a9362: shr r15d, 0xf
    *(bytes<0>*)<sym> = t602;

    // 0x1425a9366: add r13d, r15d
    *(bytes<0>*)<sym> = t603;

    // 0x1425a936c: shr r11d, 0xe
    *(bytes<0>*)<sym> = t604;

    // 0x1425a9372: cmp dx, ax
    *(bytes<0>*)<sym> = t605;

    // 0x1425a937c: cmp r14w, ax
    *(bytes<0>*)<sym> = t606;

    // 0x1425a9384: add r13d, edi
    *(bytes<0>*)<sym> = t607;

    // 0x1425a938a: and edx, r9d
    *(bytes<0>*)<sym> = t608;

    // 0x1425a938d: sub r13d, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x1425a9390: sub r13d, r10d
    *(bytes<0>*)<sym> = t610;

    // 0x1425a9393: and r9d, r13d
    *(bytes<0>*)<sym> = t611;

    // 0x1425a9396: shl r13d, 0xf
    *(bytes<0>*)<sym> = t612;

    // 0x1425a939a: or r13d, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x1425a939d: mov dword ptr [rbp - 0x58], r13d
    *(uint8_t*)0x7fff001feddb = t614;
    *(uint8_t*)0x7fff001fedda = t615;
    *(uint8_t*)0x7fff001fedd9 = t616;
    *(uint32_t*)0x7fff001fedd8 = v5060;

    // 0x1425a93a8: mov r14d, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x1425a93ab: shr r14d, 0x1e
    *(bytes<0>*)<sym> = t618;

    // 0x1425a93af: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t619;

    // 0x1425a93b2: cmp r12w, dx
    *(bytes<0>*)<sym> = t620;

    // 0x1425a93b9: add r15d, edi
    *(bytes<0>*)<sym> = t621;

    // 0x1425a93bc: test r15d, 0x7fff
    *(bytes<0>*)<sym> = t622;

    // 0x1425a93cd: cmp r9w, dx
    *(bytes<0>*)<sym> = t623;

    // 0x1425a93d4: add r11d, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x1425a93d7: neg r11d
    *(bytes<0>*)<sym> = t625;

    // 0x1425a93da: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t626;

    // 0x1425a93f6: movzx eax, r14b
    *(bytes<0>*)<sym> = t627;
    *(bytes<0>*)<sym> = t628;

    // 0x1425a93fa: shl eax, 0x1e
    *(bytes<0>*)<sym> = t629;

    // 0x1425a9400: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t630;

    // 0x1425a9406: or ecx, eax
    *(bytes<0>*)<sym> = t631;

    // 0x1425a9408: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t632;
    *(uint8_t*)0x7fff001fedda = t633;
    *(uint8_t*)0x7fff001fedd9 = t634;
    *(uint32_t*)0x7fff001fedd8 = v5250;

    // 0x1425a941b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5271;

    // 0x1425a94dd: cmp rsi, rax
    *(bytes<0>*)<sym> = t635;

    // 0x1425a94e3: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5494;

    // 0x1425a94ee: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t636;
    *(uint8_t*)0x7fff001fee2c = t636;

    // 0x1425a9530: cmp rsi, rdx
    *(bytes<0>*)<sym> = t637;

    // 0x1425a9536: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5590;

    // 0x1425a9540: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t638;
    *(uint8_t*)0x7fff001fee2b = t638;

    // 0x1425a956c: mov eax, ebx
    *(bytes<0>*)<sym> = t639;

    // 0x1425a9582: cmp rsi, rcx
    *(bytes<0>*)<sym> = t640;

    // 0x1425a9588: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5699;

    // 0x1425a9592: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t641;
    *(uint32_t*)0x7fff001feda4 = t642;

    // 0x1425a95ae: movzx eax, al
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x1425a95b1: and eax, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x1425a95ba: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t646;
    *(uint8_t*)0x7fff001fedd6 = t647;
    *(uint8_t*)0x7fff001fedd5 = t648;
    *(uint8_t*)0x7fff001fedd4 = t649;
    *(uint8_t*)0x7fff001fedd3 = t650;
    *(uint8_t*)0x7fff001fedd2 = t651;
    *(uint8_t*)0x7fff001fedd1 = t652;
    *(uint64_t*)0x7fff001fedd0 = v5754;

    // 0x1425a95e0: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x48;
    *(uint8_t*)0x7fff001fed16 = 0xbc;
    *(uint8_t*)0x7fff001fed15 = 0x98;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xda;
    *(uint8_t*)0x7fff001fed12 = 0x48;
    *(uint8_t*)0x7fff001fed11 = 0x91;
    *(uint64_t*)0x7fff001fed10 = v5836;

    // 0x1425a95eb: mov edx, edi
    *(bytes<0>*)<sym> = t653;

    // 0x1425a95ed: and edx, 0xc1191b38
    *(bytes<0>*)<sym> = t654;

    // 0x1425a9628: and esi, 0x39b58ba
    *(bytes<0>*)<sym> = t655;

    // 0x1425a9630: cmp rcx, rax
    *(bytes<0>*)<sym> = t656;

    // 0x1425a9636: or ebx, esi
    *(bytes<0>*)<sym> = t657;

    // 0x1425a9638: cmp rax, rdx
    *(bytes<0>*)<sym> = t658;

    // 0x1425a963b: adc r9d, 0
    *(bytes<0>*)<sym> = t659;

    // 0x1425a963f: sub r9d, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x1425a9642: add r9d, 0x21cdac5d
    *(bytes<0>*)<sym> = t661;

    // 0x1425a96f9: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x4f;
    *(uint8_t*)0x7fff001fed26 = 0xc4;
    *(uint8_t*)0x7fff001fed25 = 0x62;
    *(uint8_t*)0x7fff001fed24 = 0xe2;
    *(uint8_t*)0x7fff001fed23 = 0xa;
    *(uint8_t*)0x7fff001fed22 = 0x19;
    *(uint8_t*)0x7fff001fed21 = 0x9c;
    *(uint64_t*)0x7fff001fed20 = v6195;

    // 0x1425a9746: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t662;
    *(uint8_t*)0x7fff001fecfe = t663;
    *(uint8_t*)0x7fff001fecfd = t664;
    *(uint8_t*)0x7fff001fecfc = t665;
    *(uint8_t*)0x7fff001fecfb = t666;
    *(uint8_t*)0x7fff001fecfa = t667;
    *(uint8_t*)0x7fff001fecf9 = t668;
    *(uint64_t*)0x7fff001fecf8 = v6260;

    // 0x1425a97b2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x2;
    *(uint8_t*)0x7fff001fed29 = 0x5f;
    *(uint64_t*)0x7fff001fed28 = v6386;

    // 0x1425a98ab: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t669;
    *(uint8_t*)0x7fff001fed1e = t670;
    *(uint8_t*)0x7fff001fed1d = t671;
    *(uint8_t*)0x7fff001fed1c = t672;
    *(uint8_t*)0x7fff001fed1b = t673;
    *(uint8_t*)0x7fff001fed1a = t674;
    *(uint8_t*)0x7fff001fed19 = t675;
    *(uint64_t*)0x7fff001fed18 = v6021;

    // 0x1425a98bc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t676;
    *(uint8_t*)0x7fff001fed36 = t677;
    *(uint8_t*)0x7fff001fed35 = t678;
    *(uint8_t*)0x7fff001fed34 = t679;
    *(uint8_t*)0x7fff001fed33 = t680;
    *(uint8_t*)0x7fff001fed32 = t681;
    *(uint8_t*)0x7fff001fed31 = t682;
    *(uint64_t*)0x7fff001fed30 = v6680;

    // 0x1425a98c6: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x68;
    *(uint8_t*)0x7fff001fece6 = 0x12;
    *(uint8_t*)0x7fff001fece5 = 0x37;
    *(uint8_t*)0x7fff001fece4 = 0x74;
    *(uint8_t*)0x7fff001fece3 = 0xd5;
    *(uint8_t*)0x7fff001fece2 = 0x5f;
    *(uint8_t*)0x7fff001fece1 = 0x99;
    *(uint64_t*)0x7fff001fece0 = v6699;

    // 0x1425a991e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6a59e8125d58a6a2;

    // 0x1425a9956: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6864;

    // 0x1425a99a7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6967;

    // 0x1425a99bc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa7dc035b73a8e29e;

    // 0x1425a99c3: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1425a9a00: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9f7cd2c2331c2f6e;

    // 0x1425a9a07: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1425a9a44: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xaad457fdb7ecfaf9;

    // 0x1425a9a4a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1425a9a7c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0xe5;
    *(uint8_t*)0x7fff001fecee = 0x28;
    *(uint8_t*)0x7fff001feced = 0xdd;
    *(uint8_t*)0x7fff001fecec = 0x66;
    *(uint8_t*)0x7fff001feceb = 0x5a;
    *(uint8_t*)0x7fff001fecea = 0xa2;
    *(uint8_t*)0x7fff001fece9 = 0xec;
    *(uint64_t*)0x7fff001fece8 = v7206;

    // 0x1425a9aa7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7270;

    // 0x1425a9ae2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t683;
    *(uint8_t*)0x7fff001fecf6 = t684;
    *(uint8_t*)0x7fff001fecf5 = t685;
    *(uint8_t*)0x7fff001fecf4 = t686;
    *(uint8_t*)0x7fff001fecf3 = t687;
    *(uint8_t*)0x7fff001fecf2 = t688;
    *(uint8_t*)0x7fff001fecf1 = t689;
    *(uint64_t*)0x7fff001fecf0 = v7351;

    // 0x1425a9b07: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7392;

    // 0x1425a9c10: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7698;

    // 0x1425a9c3c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7753;

    // 0x1425a9caa: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7902;

    // 0x1425a9cc7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x10;
    *(uint8_t*)0x7fff001fed46 = 0x3a;
    *(uint8_t*)0x7fff001fed45 = 0x1c;
    *(uint8_t*)0x7fff001fed44 = 0xad;
    *(uint8_t*)0x7fff001fed43 = 0x7d;
    *(uint8_t*)0x7fff001fed42 = 0xb3;
    *(uint8_t*)0x7fff001fed41 = 0xb;
    *(uint64_t*)0x7fff001fed40 = v7943;

    // 0x1425a9ce2: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xeb;
    *(uint8_t*)0x7fff001fed9e = 0x16;
    *(uint8_t*)0x7fff001fed9d = 0x52;
    *(uint8_t*)0x7fff001fed9c = 0xc9;
    *(uint8_t*)0x7fff001fed9b = 0x1e;
    *(uint8_t*)0x7fff001fed9a = 0xe9;
    *(uint8_t*)0x7fff001fed99 = 0xe9;
    *(uint64_t*)0x7fff001fed98 = v7973;

    // 0x1425a9cfc: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x25;
    *(uint8_t*)0x7fff001fedee = 0xb8;
    *(uint8_t*)0x7fff001feded = 0x40;
    *(uint8_t*)0x7fff001fedec = 0x42;
    *(uint8_t*)0x7fff001fedeb = 0x1c;
    *(uint8_t*)0x7fff001fedea = 0x34;
    *(uint8_t*)0x7fff001fede9 = 0x77;
    *(uint64_t*)0x7fff001fede8 = v8009;

    // 0x1425a9d1c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x6;
    *(uint8_t*)0x7fff001fed3e = 0xa6;
    *(uint8_t*)0x7fff001fed3d = 0xb1;
    *(uint8_t*)0x7fff001fed3c = 0xd5;
    *(uint8_t*)0x7fff001fed3b = 0xb1;
    *(uint8_t*)0x7fff001fed3a = 0x17;
    *(uint8_t*)0x7fff001fed39 = 0xae;
    *(uint64_t*)0x7fff001fed38 = v8046;

    // 0x1425a9dad: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8229;

    // 0x1425a9dbb: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8244;

    // 0x1425a9dc9: mov edx, r9d
    *(bytes<0>*)<sym> = t690;

    // 0x1425a9dcc: and edx, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x1425a9dcf: mov eax, r9d
    *(bytes<0>*)<sym> = t690;

    // 0x1425a9dd2: and eax, 0x7f812a4
    *(bytes<0>*)<sym> = t692;

    // 0x1425a9dd7: add eax, eax
    *(bytes<0>*)<sym> = t693;

    // 0x1425a9dd9: lea r11d, [r9 + 0xff812a4]
    *(bytes<0>*)<sym> = t694;

    // 0x1425a9de0: and r11d, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x1425a9de3: neg eax
    *(bytes<0>*)<sym> = t696;

    // 0x1425a9de5: add eax, r9d
    *(bytes<0>*)<sym> = t697;

    // 0x1425a9de8: add eax, 0xff812a4
    *(bytes<0>*)<sym> = t698;

    // 0x1425a9ded: and eax, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x1425a9df7: mov ecx, esi
    *(bytes<0>*)<sym> = t700;

    // 0x1425a9df9: and ecx, r8d
    *(bytes<0>*)<sym> = t701;

    // 0x1425a9e00: and r9d, 0x1291aaf
    *(bytes<0>*)<sym> = t702;

    // 0x1425a9e09: cmp eax, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x1425a9e21: mov dword ptr [r8 + r12], r10d
    *(uint8_t*)0x7fff001fec23 = t632;
    *(uint8_t*)0x7fff001fec22 = t633;
    *(uint8_t*)0x7fff001fec21 = t634;
    *(uint32_t*)0x7fff001fec20 = v5250;

    // 0x1425a9e25: cmp r11d, edx
    *(bytes<0>*)<sym> = t704;

    // 0x1425a9e28: adc esi, 0x8948d57
    *(bytes<0>*)<sym> = t705;

    // 0x1425a9e30: sub edx, r9d
    *(bytes<0>*)<sym> = t706;

    // 0x1425a9e33: sub edx, ebx
    *(bytes<0>*)<sym> = t707;

    // 0x1425a9e45: and r11d, r8d
    *(bytes<0>*)<sym> = t708;

    // 0x1425a9e57: and esi, r8d
    *(bytes<0>*)<sym> = t709;

    // 0x1425a9e5a: cmp r11d, esi
    *(bytes<0>*)<sym> = t710;

    // 0x1425a9e61: add r9d, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x1425a9e71: cmp esi, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x1425a9e7a: movzx edx, bl
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x1425a9ebb: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v8672;

    // 0x1425a9ee2: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t642;

    // 0x1425a9eee: movzx r8d, al
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x1425a9f28: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8820;

    // 0x1425a9f3c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8857;

    // 0x1425a9f43: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8876;

    // 0x1425a9fca: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t717;
    *(uint8_t*)0x7fff001fedae = t718;
    *(uint8_t*)0x7fff001fedad = t719;
    *(uint8_t*)0x7fff001fedac = t720;
    *(uint8_t*)0x7fff001fedab = t721;
    *(uint8_t*)0x7fff001fedaa = t722;
    *(uint8_t*)0x7fff001feda9 = t723;
    *(uint64_t*)0x7fff001feda8 = v9034;

    // 0x1425a9fed: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa029: cmp r13, r8
    *(bytes<0>*)<sym> = v8935;

    // 0x1425aa030: cmp r15, r8
    *(bytes<0>*)<sym> = v8977;

    // 0x1425aa04d: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x7fff001fec27 = t724;
    *(uint8_t*)0x7fff001fec26 = t725;
    *(uint8_t*)0x7fff001fec25 = t726;
    *(uint8_t*)0x7fff001fec24 = t727;
    *(uint8_t*)0x7fff001fec23 = t728;
    *(uint8_t*)0x7fff001fec22 = t729;
    *(uint8_t*)0x7fff001fec21 = t730;
    *(uint64_t*)0x7fff001fec20 = v9220;

    // 0x1425aa06a: cmp r9, r11
    *(bytes<0>*)<sym> = v9074;

    // 0x1425aa087: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v9297;

    // 0x1425aa167: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa16e: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x7a7568d;

    // 0x1425aa19f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa1b4: cmp edx, edi
    *(bytes<0>*)<sym> = 0x19a84ba;

    // 0x1425aa1c1: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x25;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0x42;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0x34;
    *(uint8_t*)0x7fff001fee41 = 0x77;
    *(uint64_t*)0x7fff001fee40 = v9737;

    // 0x1425aa1c9: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v9750;

    // 0x1425aa1d2: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9763;

    // 0x1425aa1db: mov qword ptr [r12 + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9776;

    // 0x1425aa217: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t731;
    *(uint8_t*)0x7fff001fee76 = t732;
    *(uint8_t*)0x7fff001fee75 = t733;
    *(uint8_t*)0x7fff001fee74 = t734;
    *(uint8_t*)0x7fff001fee73 = t735;
    *(uint8_t*)0x7fff001fee72 = t736;
    *(uint8_t*)0x7fff001fee71 = t737;
    *(uint64_t*)0x7fff001fee70 = v9869;

    // 0x1425aa278: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x8;
    *(uint8_t*)0x7fff001fee26 = 0x24;
    *(uint8_t*)0x7fff001fee25 = 0x5b;
    *(uint8_t*)0x7fff001fee24 = 0xad;
    *(uint8_t*)0x7fff001fee23 = 0x1c;
    *(uint8_t*)0x7fff001fee22 = 0xa0;
    *(uint8_t*)0x7fff001fee21 = 0x79;
    *(uint64_t*)0x7fff001fee20 = v9968;

    // 0x1425aa2d4: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10024;

    // 0x1425aa2d9: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v10085;

    // 0x1425aa2de: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v10077;

    // 0x1425aa31f: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t738;
    *(uint8_t*)0x7fff001fef2e = t739;
    *(uint8_t*)0x7fff001fef2d = t740;
    *(uint8_t*)0x7fff001fef2c = t741;
    *(uint8_t*)0x7fff001fef2b = t742;
    *(uint8_t*)0x7fff001fef2a = t743;
    *(uint8_t*)0x7fff001fef29 = t744;
    *(uint64_t*)0x7fff001fef28 = v10202;

    // 0x1425aa35d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10287;

    // 0x1425aa392: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t745;
    *(uint8_t*)0x7fff001fef3e = t746;
    *(uint8_t*)0x7fff001fef3d = t747;
    *(uint8_t*)0x7fff001fef3c = t748;
    *(uint8_t*)0x7fff001fef3b = t749;
    *(uint8_t*)0x7fff001fef3a = t750;
    *(uint8_t*)0x7fff001fef39 = t751;
    *(uint64_t*)0x7fff001fef38 = v10359;

    // 0x1425aa40b: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v10509;

    // 0x1425aa452: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = t752;
    *(uint8_t*)0x7fff001fef6e = t753;
    *(uint8_t*)0x7fff001fef6d = t754;
    *(uint8_t*)0x7fff001fef6c = t755;
    *(uint8_t*)0x7fff001fef6b = t756;
    *(uint8_t*)0x7fff001fef6a = t757;
    *(uint8_t*)0x7fff001fef69 = t758;
    *(uint64_t*)0x7fff001fef68 = v10570;

    // 0x1425aa4b9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t759;
    *(uint8_t*)0x7fff001fef9e = t760;
    *(uint8_t*)0x7fff001fef9d = t761;
    *(uint8_t*)0x7fff001fef9c = t762;
    *(uint8_t*)0x7fff001fef9b = t763;
    *(uint8_t*)0x7fff001fef9a = t764;
    *(uint8_t*)0x7fff001fef99 = t765;
    *(uint64_t*)0x7fff001fef98 = v10634;

    // 0x1425aa4d8: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10708;

    // 0x1425aa53a: and r10d, 0x29228b
    *(bytes<0>*)<sym> = t766;

    // 0x1425aa541: cmp rdi, rcx
    *(bytes<0>*)<sym> = t767;

    // 0x1425aa544: adc edx, 0
    *(bytes<0>*)<sym> = t768;

    // 0x1425aa54a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t769;

    // 0x1425aa54d: sbb edx, r10d
    *(bytes<0>*)<sym> = t770;

    // 0x1425aa560: mov edi, r14d
    *(bytes<0>*)<sym> = t771;

    // 0x1425aa563: shl edi, cl
    *(bytes<0>*)<sym> = t772;

    // 0x1425aa565: xor edi, r14d
    *(bytes<0>*)<sym> = t773;

    // 0x1425aa573: shr ebx, cl
    *(bytes<0>*)<sym> = t774;

    // 0x1425aa575: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10700;

    // 0x1425aa57d: xor ebx, edi
    *(bytes<0>*)<sym> = t775;

    // 0x1425aa57f: add edx, 0x149145
    *(bytes<0>*)<sym> = t776;

    // 0x1425aa594: shl edi, cl
    *(bytes<0>*)<sym> = t777;

    // 0x1425aa59c: xor edi, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x1425aa5a0: shr eax, 0x1e
    *(bytes<0>*)<sym> = t779;

    // 0x1425aa5ac: shl edi, cl
    *(bytes<0>*)<sym> = t780;

    // 0x1425aa5ae: or edi, eax
    *(bytes<0>*)<sym> = t781;

    // 0x1425aa64a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t782;
    *(uint8_t*)0x7fff001fefb6 = t783;
    *(uint8_t*)0x7fff001fefb5 = t784;
    *(uint8_t*)0x7fff001fefb4 = t785;
    *(uint8_t*)0x7fff001fefb3 = t786;
    *(uint8_t*)0x7fff001fefb2 = t787;
    *(uint8_t*)0x7fff001fefb1 = t788;
    *(uint64_t*)0x7fff001fefb0 = v11276;

    // 0x1425aa68b: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11350;

    // 0x1425aa693: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v11342;

    // 0x1425aa70c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11488;

    // 0x1403df025: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1403df02a;

    // 0x1403df032: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1403df036;

    // 0x140025f90: push r14
    *(uint8_t*)0x7fff001feff7 = t789;
    *(uint8_t*)0x7fff001feff6 = t790;
    *(uint8_t*)0x7fff001feff5 = t791;
    *(uint8_t*)0x7fff001feff4 = t792;
    *(uint8_t*)0x7fff001feff3 = t793;
    *(uint8_t*)0x7fff001feff2 = t794;
    *(uint8_t*)0x7fff001feff1 = t795;
    *(uint64_t*)0x7fff001feff0 = v11765;

    // 0x140025f92: push rsi
    *(uint8_t*)0x7fff001fefef = t796;
    *(uint8_t*)0x7fff001fefee = t797;
    *(uint8_t*)0x7fff001fefed = t798;
    *(uint8_t*)0x7fff001fefec = t799;
    *(uint8_t*)0x7fff001fefeb = t800;
    *(uint8_t*)0x7fff001fefea = t801;
    *(uint8_t*)0x7fff001fefe9 = t802;
    *(uint64_t*)0x7fff001fefe8 = v11773;

    // 0x140025f93: push rdi
    *(uint8_t*)0x7fff001fefe7 = t803;
    *(uint8_t*)0x7fff001fefe6 = t804;
    *(uint8_t*)0x7fff001fefe5 = t805;
    *(uint8_t*)0x7fff001fefe4 = t806;
    *(uint8_t*)0x7fff001fefe3 = t807;
    *(uint8_t*)0x7fff001fefe2 = t808;
    *(uint8_t*)0x7fff001fefe1 = t809;
    *(uint64_t*)0x7fff001fefe0 = v11805;

    // 0x140025f94: push rbx
    *(uint8_t*)0x7fff001fefdf = t810;
    *(uint8_t*)0x7fff001fefde = t811;
    *(uint8_t*)0x7fff001fefdd = t812;
    *(uint8_t*)0x7fff001fefdc = t813;
    *(uint8_t*)0x7fff001fefdb = t814;
    *(uint8_t*)0x7fff001fefda = t815;
    *(uint8_t*)0x7fff001fefd9 = t816;
    *(uint64_t*)0x7fff001fefd8 = v11803;

    // 0x140025fd2: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff097 = t817;
    *(uint8_t*)0x7fff001ff096 = t818;
    *(uint8_t*)0x7fff001ff095 = t819;
    *(uint8_t*)0x7fff001ff094 = t820;
    *(uint8_t*)0x7fff001ff093 = t821;
    *(uint8_t*)0x7fff001ff092 = t822;
    *(uint8_t*)0x7fff001ff091 = t823;
    *(uint64_t*)0x7fff001ff090 = v11759;

    // 0x14002600d: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x14002600f;

    // 0x90460cb12896ba5d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t824;
    *(uint8_t*)0x90460cb12896ba5d = t824;

    // 0x90460cb12896ba5f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t825;
    *(uint8_t*)0x90460cb12896ba5d = t825;

    // 0x90460cb12896ba61: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t826;
    *(uint8_t*)0x90460cb12896ba5d = t826;

    // 0x90460cb12896ba63: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t827;
    *(uint8_t*)0x90460cb12896ba5d = t827;

    // 0x90460cb12896ba65: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t828;
    *(uint8_t*)0x90460cb12896ba5d = t828;

    // 0x90460cb12896ba67: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t829;
    *(uint8_t*)0x90460cb12896ba5d = t829;

    // 0x90460cb12896ba69: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t830;
    *(uint8_t*)0x90460cb12896ba5d = t830;

    // 0x90460cb12896ba6b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t831;
    *(uint8_t*)0x90460cb12896ba5d = t831;

    // 0x90460cb12896ba6d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t832;
    *(uint8_t*)0x90460cb12896ba5d = t832;

    // 0x90460cb12896ba6f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t833;
    *(uint8_t*)0x90460cb12896ba5d = t833;

    // 0x90460cb12896ba71: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t834;
    *(uint8_t*)0x90460cb12896ba5d = t834;

    // 0x90460cb12896ba73: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t835;
    *(uint8_t*)0x90460cb12896ba5d = t835;

    // 0x90460cb12896ba75: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t836;
    *(uint8_t*)0x90460cb12896ba5d = t836;

    // 0x90460cb12896ba77: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t837;
    *(uint8_t*)0x90460cb12896ba5d = t837;

    // 0x90460cb12896ba79: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t838;
    *(uint8_t*)0x90460cb12896ba5d = t838;

    // 0x90460cb12896ba7b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t839;
    *(uint8_t*)0x90460cb12896ba5d = t839;

    // 0x90460cb12896ba7d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t840;
    *(uint8_t*)0x90460cb12896ba5d = t840;

    // 0x90460cb12896ba7f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t841;
    *(uint8_t*)0x90460cb12896ba5d = t841;

    // 0x90460cb12896ba81: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t842;
    *(uint8_t*)0x90460cb12896ba5d = t842;

    // 0x90460cb12896ba83: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t843;
    *(uint8_t*)0x90460cb12896ba5d = t843;

    // 0x90460cb12896ba85: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t844;
    *(uint8_t*)0x90460cb12896ba5d = t844;

    // 0x90460cb12896ba87: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t845;
    *(uint8_t*)0x90460cb12896ba5d = t845;

    // 0x90460cb12896ba89: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t846;
    *(uint8_t*)0x90460cb12896ba5d = t846;

    // 0x90460cb12896ba8b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t847;
    *(uint8_t*)0x90460cb12896ba5d = t847;

    // 0x90460cb12896ba8d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t848;
    *(uint8_t*)0x90460cb12896ba5d = t848;

    // 0x90460cb12896ba8f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t849;
    *(uint8_t*)0x90460cb12896ba5d = t849;

    // 0x90460cb12896ba91: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t850;
    *(uint8_t*)0x90460cb12896ba5d = t850;

    // 0x90460cb12896ba93: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t851;
    *(uint8_t*)0x90460cb12896ba5d = t851;

    // 0x90460cb12896ba95: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t852;
    *(uint8_t*)0x90460cb12896ba5d = t852;

    // 0x90460cb12896ba97: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t853;
    *(uint8_t*)0x90460cb12896ba5d = t853;

    // 0x90460cb12896ba99: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t854;
    *(uint8_t*)0x90460cb12896ba5d = t854;

    // 0x90460cb12896ba9b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t855;
    *(uint8_t*)0x90460cb12896ba5d = t855;

    // 0x90460cb12896ba9d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t856;
    *(uint8_t*)0x90460cb12896ba5d = t856;

    // 0x90460cb12896ba9f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t857;
    *(uint8_t*)0x90460cb12896ba5d = t857;

    // 0x90460cb12896baa1: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t858;
    *(uint8_t*)0x90460cb12896ba5d = t858;

    // 0x90460cb12896baa3: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t859;
    *(uint8_t*)0x90460cb12896ba5d = t859;

    // 0x90460cb12896baa5: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t860;
    *(uint8_t*)0x90460cb12896ba5d = t860;

    // 0x90460cb12896baa7: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t861;
    *(uint8_t*)0x90460cb12896ba5d = t861;

    // 0x90460cb12896baa9: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t862;
    *(uint8_t*)0x90460cb12896ba5d = t862;

    // 0x90460cb12896baab: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t863;
    *(uint8_t*)0x90460cb12896ba5d = t863;

    // 0x90460cb12896baad: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t864;
    *(uint8_t*)0x90460cb12896ba5d = t864;
```
