# Devirtualized pseudocode — chain driver_14044ec94

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044ec94` |
| seed | `0x76fca22029935ff1` |
| insns_emulated | `4000` |
| expected_insns | `1671` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801ab45c9e3ccfb8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1581 |
| raw mem_writes | 6185 |
| stmts after lifting | 3374 |
| constant-only writes before fold | 1629 |
| constant-only writes after fold  | 1629 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 969 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.04 |

## Final register state (meta.final_regs)

```
   rax = 0x801ab45c9e3cbe40
   rcx = 0xf38590e8aa055b4b
   rdx = 0x93ac86566e213664
   r12 = 0x7fff001ff090
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x801ab45c9e3ccfba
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
   t56 = (v4525 + v4543)
   t57 = -(v4543)
   t58 = zext<?>(v4644)
   t59 = zext<?>(v4647)
   t60 = concat(0x0, (((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4690)
   t62 = zext<?>(v4707)
   t63 = (v4699 << 0x1f)
   t64 = (v4648 | v4715)
   t65 = concat(0xa3, (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v4715), ((v4759 == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, ((((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, (((((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)) | (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0)))
   t69 = concat(0x0, ((((((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)) | (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4433)))
   t70 = (v4722 & v4500)
   t71 = zext<?>(v4793)
   t72 = (v4794 << 0x3e)
   t73 = (v4785 | v4796)
   t74 = (v4821 - v4803)
   t75 = zext<?>(v4852)
   t76 = zext<?>(v4860)
   t77 = zext<?>(v4867)
   t78 = zext<?>(v4876)
   t79 = zext<?>(v4896)
   t80 = zext<?>(v4904)
   t81 = zext<?>(v4941)
   t82 = zext<?>(v4946)
   t83 = zext<?>(v4954)
   t84 = zext<?>(v4965)
   t85 = concat(0x0, (((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, (((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5007)
   t88 = zext<?>(v5018)
   t89 = zext<?>(v5026)
   t90 = zext<?>(v5035)
   t91 = zext<?>(v5044)
   t92 = zext<?>(v5052)
   t93 = zext<?>(v5060)
   t94 = zext<?>(v5084)
   t95 = zext<?>(v5087)
   t96 = zext<?>(v5095)
   t97 = concat(extract<63:8>(v4897), (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5113)
   t99 = concat(0xa3, ((v5127 == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, ((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, (((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0)))
  t102 = concat(extract<63:8>(v4897), (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5155)
  t104 = zext<?>(v5164)
  t105 = concat(extract<63:8>(v5019), ((v5178 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, ((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, (((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) | (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0)))
  t108 = concat(0x0, ((((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) | (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5095)))
  t109 = concat(extract<63:8>(v5088), extract<7:0>(v5087))
  t110 = concat(extract<63:8>(v5088), (extract<7:0>(v5087) + (((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))))
  t111 = concat(extract<63:8>(v5088), ((extract<7:0>(v5087) + (((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))) - ((((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) | (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5095))))
  t112 = zext<?>(v5229)
  t113 = zext<?>(v5232)
  t114 = zext<?>(v5242)
  t115 = zext<?>(v5250)
  t116 = (v5313 ^ v5309)
  t117 = (v5315 * v5309)
  t118 = (v5326 >> 0x3c)
  t119 = (v5335 >> 0x20)
  t120 = (v5337 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
  t121 = (v5344 ^ v5322)
  t122 = (v5361 * v5309)
  t123 = (v5374 ^ v5372)
  t124 = (v5378 * v5372)
  t125 = (v5389 >> 0x3c)
  t126 = (v5398 >> 0x20)
  t127 = (v5400 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
  t128 = (v5407 ^ v5385)
  t129 = (v5414 * v5372)
  t130 = (v5421 ^ v5368)
  t131 = concat(0x0, ((v5492 == 0) ? 0x1 : 0x0))
  t132 = concat(0x0, ((v5492 == 1) ? 0x1 : 0x0))
  t133 = (v5515 ^ v5513)
  t134 = (v5519 * v5513)
  t135 = (v5530 >> 0x3c)
  t136 = (v5539 >> 0x20)
  t137 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
  t138 = (v5548 ^ v5526)
  t139 = (v5555 * v5513)
  t140 = (v5562 ^ v5368)
  t141 = concat(0x0, ((v5588 == 0) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v5376), ((v5588 == 1) ? 0x1 : 0x0))
  t143 = (v5517 ^ v5609)
  t144 = (v5611 * v5609)
  t145 = (v5622 >> 0x3c)
  t146 = (v5631 >> 0x20)
  t147 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
  t148 = (v5640 ^ v5618)
  t149 = (v5647 * v5609)
  t150 = zext<?>(v5658)
  t151 = concat(extract<63:8>(v5659), (((v5588 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0)))
  t152 = (v5654 ^ v5368)
  t153 = concat(0x0, ((v5697 == 0) ? 0x1 : 0x0))
  t154 = concat(0x0, ((v5697 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5750)
  t156 = zext<?>(v5753)
  t157 = (v5353 * v5754)
  t158 = (v5741 + v5761)
  t159 = -(v5812)
  t160 = (v5802 + v5812)
  t161 = (v5824 + v5832)
  t162 = zext<?>(v5857)
  t163 = zext<?>(v5860)
  t164 = (v5861 + v5861)
  t165 = (v5876 + v5855)
  t166 = (v5878 - v5868)
  t167 = (v5896 & v5898)
  t168 = (v5886 & v5898)
  t169 = (v5888 & v5898)
  t170 = (v5921 >> 0x22)
  t171 = (v5930 >> 0x21)
  t172 = zext<?>(v5939)
  t173 = concat(0x0, (((~(v5956) & ~(v5960)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v5964)
  t175 = zext<?>(v5980)
  t176 = zext<?>(v5989)
  t177 = zext<?>(v5998)
  t178 = (v5999 << 0x22)
  t179 = (v6007 | v5914)
  t180 = (v6080 * v5765)
  t181 = (v6112 + v6120)
  t182 = (v6147 - v6134)
  t183 = (v6163 + v6155)
  t184 = (v6173 + v6134)
  t185 = (v6181 + v6191)
  t186 = (v6258 * v3285)
  t187 = (v6260 - v6275)
  t188 = (v6279 - v6277)
  t189 = (v6295 + v6287)
  t190 = (v6316 - v6324)
  t191 = (v6338 + v6330)
  t192 = (v6356 + v6324)
  t193 = (v6372 + v6364)
  t194 = (v6374 + v6382)
  t195 = -(v6021)
  t196 = (v6676 + v6021)
  t197 = concat(extract<63:8>(v6021), 0x0)
  t198 = (v7302 ^ v7300)
  t199 = (v7304 * v7300)
  t200 = (v7315 >> 0x3c)
  t201 = (v7324 >> 0x20)
  t202 = (v7326 >> (zext<64>(extract<7:0>(v7317)) & 0x3f))
  t203 = (v7333 ^ v7311)
  t204 = (v7340 * v7300)
  t205 = (v7347 ^ v5368)
  t206 = (v7351 - v7292)
  t207 = (v7409 - v7405)
  t208 = (v7429 ^ v7425)
  t209 = (v7431 * v7425)
  t210 = (v7442 >> 0x3c)
  t211 = (v7451 >> 0x20)
  t212 = (v7453 >> (zext<64>(extract<7:0>(v7444)) & 0x3f))
  t213 = (v7467 + v7417)
  t214 = (v7460 ^ v7438)
  t215 = (v7477 * v7425)
  t216 = (v7490 ^ v7488)
  t217 = (v7492 * v7488)
  t218 = (v7503 >> 0x3c)
  t219 = (v7512 >> 0x20)
  t220 = (v7514 >> (zext<64>(extract<7:0>(v7505)) & 0x3f))
  t221 = (v7521 ^ v7499)
  t222 = (v7528 * v7488)
  t223 = (v7535 ^ v7484)
  t224 = (v7548 ^ v7546)
  t225 = (v7550 * v7546)
  t226 = (v7561 >> 0x3c)
  t227 = (v7570 >> 0x20)
  t228 = (v7572 >> (zext<64>(extract<7:0>(v7563)) & 0x3f))
  t229 = (v7586 ^ v7539)
  t230 = (v7579 ^ v7557)
  t231 = (v7595 * v7546)
  t232 = (v7602 ^ v7484)
  t233 = (v7613 ^ v7606)
  t234 = (v7615 | v7588)
  t235 = (v7631 ^ v7629)
  t236 = (v7633 * v7629)
  t237 = (v7644 >> 0x3c)
  t238 = (v7653 >> 0x20)
  t239 = (v7655 >> (zext<64>(extract<7:0>(v7646)) & 0x3f))
  t240 = (v7662 ^ v7640)
  t241 = (v7669 * v7629)
  t242 = (v7676 ^ v7484)
  t243 = (v7687 ^ v7680)
  t244 = zext<?>(v7698)
  t245 = (v7469 * v7699)
  t246 = (v7405 + v7717)
  t247 = (v7734 + v7292)
  t248 = (v7744 - v7736)
  t249 = (v7689 | v7622)
  t250 = concat(0x0, ((v7783 == 1) ? 0x1 : 0x0))
  t251 = (v7789 ^ v7787)
  t252 = (v7791 * v7787)
  t253 = (v7802 >> 0x3c)
  t254 = (v7811 >> 0x20)
  t255 = (v7813 >> (zext<64>(extract<7:0>(v7804)) & 0x3f))
  t256 = (v7820 ^ v7798)
  t257 = (v7827 * v7787)
  t258 = (v7834 ^ v7484)
  t259 = (v7838 - v7292)
  t260 = (v7845 - v7405)
  t261 = (v7853 - v7717)
  t262 = (v7861 - v7767)
  t263 = (v7877 + v7869)
  t264 = (v7736 + v3166)
  t265 = (v7887 + v7767)
  t266 = zext<?>(v7903)
  t267 = (v7879 * v7904)
  t268 = (v7895 + v8001)
  t269 = (v8003 + v7911)
  t270 = (v8030 - v7994)
  t271 = (v8032 - v8138)
  t272 = (v8166 + v8158)
  t273 = (v8205 - v8176)
  t274 = (v8221 + v8213)
  t275 = (v8223 * v7699)
  t276 = (v7904 | v7754)
  t277 = zext<?>(v8268)
  t278 = zext<?>(v8271)
  t279 = zext<?>(v8279)
  t280 = zext<?>(v8282)
  t281 = zext<?>(v8290)
  t282 = zext<?>(v8299)
  t283 = zext<?>(v8302)
  t284 = zext<?>(v8310)
  t285 = zext<?>(v8319)
  t286 = zext<?>(v8328)
  t287 = zext<?>(v8337)
  t288 = (v8345 >> 0x1c)
  t289 = zext<?>(v8354)
  t290 = zext<?>(v8357)
  t291 = (v8266 >> 0x1b)
  t292 = zext<?>(v8372)
  t293 = concat(0x0, (((~(v8389) & ~(v8393)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v8418)
  t295 = zext<?>(v8429)
  t296 = zext<?>(v8438)
  t297 = (v8439 << 0x1c)
  t298 = (v8338 | v8449)
  t299 = zext<?>(v8465)
  t300 = (v8475 >> 0x38)
  t301 = (v8473 >> 0x37)
  t302 = zext<?>(v8491)
  t303 = concat(extract<63:8>(v8466), (((~(v8501) & ~(v8505)) == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v8509)
  t305 = concat(extract<63:8>(v8510), ((v8516 == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, ((((~(v8389) & ~(v8393)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)))
  t307 = concat(0x0, (((((~(v8389) & ~(v8393)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8501) & ~(v8505)) == 1) ? 0x1 : 0x0)))
  t308 = concat(0x0, ((((((~(v8389) & ~(v8393)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8501) & ~(v8505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8484)))
  t309 = concat(extract<63:8>(v8477), (extract<7:0>(v8477) + zext<?>(v8544)))
  t310 = concat(0x0, ~(((((((~(v8389) & ~(v8393)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8501) & ~(v8505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8484))))
  t311 = concat(0x0, (~(((((((~(v8389) & ~(v8393)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8501) & ~(v8505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8484))) + (extract<7:0>(v8477) + zext<?>(v8544))))
  t312 = zext<?>(v8569)
  t313 = (v8570 << 0x38)
  t314 = (v8456 & v8579)
  t315 = (v8581 - v8066)
  t316 = (v8588 + v8572)
  t317 = (v8596 - v8102)
  t318 = (v8620 - v8176)
  t319 = (v8628 + v8176)
  t320 = (v8636 - v8652)
  t321 = (v8644 + v8652)
  t322 = (v8654 * v8246)
  t323 = (v8662 + v8670)
  t324 = zext<?>(v8719)
  t325 = concat(extract<63:8>(v8720), (((v5697 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0)))
  t326 = concat(extract<63:8>(v8720), ((((v5697 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0)) & ((v5588 == 1) ? 0x1 : 0x0)))
  t327 = zext<?>(v8737)
  t328 = zext<?>(v8742)
  t329 = concat(extract<63:8>(v8720), 0x0)
  t330 = zext<?>(v8800)
  t331 = zext<?>(v8815)
  t332 = (v9028 & v3257)
  t333 = (v9037 - v9030)
  t334 = (v9338 - v9062)
  t335 = (v9062 + v9359)
  t336 = (v9347 - v9363)
  t337 = (v9062 + v9377)
  t338 = (v9393 - v9377)
  t339 = (v9411 | v9413)
  t340 = (v9403 * v9415)
  t341 = (v9385 + v9426)
  t342 = (v9812 - v9363)
  t343 = (v9819 + v9837)
  t344 = (v9852 - v9474)
  t345 = (v9860 * v9868)
  t346 = (v9870 + v9466)
  t347 = (v9956 | v9958)
  t348 = (v9960 * v9919)
  t349 = (v9991 - v9967)
  t350 = (v10007 + v9999)
  t351 = (v9967 + v7975)
  t352 = (v10009 * v9868)
  t353 = (v10017 + v10025)
  t354 = (v10131 - v10133)
  t355 = (v10149 - v10133)
  t356 = (v10133 + v10145)
  t357 = (v10151 - v10145)
  t358 = (v10135 - v10145)
  t359 = (v10167 * v9958)
  t360 = (v10159 + v10183)
  t361 = (v10175 - v10183)
  t362 = (v10195 * v9868)
  t363 = (v10203 + v10187)
  t364 = (v10260 * v9958)
  t365 = -(v10268)
  t366 = (v10280 * v9868)
  t367 = (v10288 + v10272)
  t368 = (v10313 & 0xffffffffffff0000)
  t369 = (v10322 | v10315)
  t370 = (v10311 - v10324)
  t371 = (v9938 | v9868)
  t372 = (v10339 | v9958)
  t373 = (v10331 * v10353)
  t374 = (v10360 + v10324)
  t375 = (v10383 - v9895)
  t376 = (v10385 - v10393)
  t377 = (v10395 + v10403)
  t378 = (v10455 | v9868)
  t379 = (v10462 | v9958)
  t380 = (v10478 - v10449)
  t381 = (v10486 * v10469)
  t382 = (v10506 + v10494)
  t383 = (v10533 * v3066)
  t384 = (v10539 | v5494)
  t385 = (v10541 | v9868)
  t386 = (v10550 | v10557)
  t387 = (v10564 * v3139)
  t388 = (v10571 + v10535)
  t389 = (v10605 - v10598)
  t390 = (v10615 + v10607)
  t391 = (v10617 * v10353)
  t392 = (v10631 + v10625)
  t393 = (v10732 & v10734)
  t394 = (v10736 + v10736)
  t395 = (v10751 + v10734)
  t396 = (v10753 - v10743)
  t397 = (v10771 - v10773)
  t398 = (v10787 & v10789)
  t399 = (v10761 & v10789)
  t400 = (v10805 >> 0x2a)
  t401 = (v10734 >> 0x29)
  t402 = zext<?>(v10821)
  t403 = zext<?>(v10837)
  t404 = (v10763 & v10789)
  t405 = zext<?>(v10861)
  t406 = zext<?>(v10889)
  t407 = zext<?>(v10892)
  t408 = zext<?>(v10900)
  t409 = zext<?>(v10927)
  t410 = zext<?>(v10946)
  t411 = zext<?>(v10954)
  t412 = (v10955 << 0x2a)
  t413 = zext<?>(v10989)
  t414 = (v10963 | v10846)
  t415 = zext<?>(v11012)
  t416 = zext<?>(v11022)
  t417 = zext<?>(v11047)
  t418 = zext<?>(v11055)
  t419 = (v11063 * v11056)
  t420 = (v11089 * v10997)
  t421 = (v10997 - v11069)
  t422 = (v11091 - v11069)
  t423 = (v11109 - v11105)
  t424 = (v11065 - v11069)
  t425 = (v11131 - v11105)
  t426 = (v10887 - v11069)
  t427 = (v11161 - v11105)
  t428 = (v11179 - v11157)
  t429 = (v11187 * v10476)
  t430 = (v11199 - v11105)
  t431 = (v11209 - v11157)
  t432 = (v11217 - v11195)
  t433 = (v11235 + v11233)
  t434 = (v11237 * v8246)
  t435 = (v11105 + v11169)
  t436 = (v11257 + v11157)
  t437 = (v11265 + v11195)
  t438 = (v11273 + v11245)
  t439 = (v11433 - v11411)
  t440 = (v11435 - v11429)
  t441 = (v11453 + v11451)
  t442 = (v11455 * v10476)
  t443 = (v11481 + v11489)
  t444 = (v11602 * v10476)
  t445 = (v11592 - v11610)
  t446 = (v11622 + v11614)
  t447 = (v11614 - v11632)
  t448 = (v11644 + v11636)
  t449 = (v11646 * v7904)
  t450 = (v11682 + v11610)
  t451 = (v11690 + v11632)
  t452 = (v11698 + v11654)
  t453 = (v11714 + v11706)
  t454 = (v11716 + v8011)
  t455 = (v11900 * v11898)
  t456 = (v11906 >> 0x20)
  t457 = (v11915 >> 0x3c)
  t458 = (v11908 >> (zext<64>(extract<7:0>(v11917)) & 0x3f))
  t459 = (v11924 ^ v11902)
  t460 = (v11931 * v11898)
  t461 = (v11938 ^ v11894)
  t462 = (v11962 * v11942)
  t463 = (v11968 ^ v11894)
  t464 = (v11970 ^ v11964)
  t465 = (v11942 * v11896)
  t466 = (v11988 - v11984)
  t467 = extract<63:56>(v2048)
  t468 = extract<55:48>(v2048)
  t469 = extract<47:40>(v2048)
  t470 = extract<39:32>(v2048)
  t471 = extract<31:24>(v2048)
  t472 = extract<23:16>(v2048)
  t473 = extract<15:8>(v2048)
  t474 = extract<63:56>(v2050)
  t475 = extract<55:48>(v2050)
  t476 = extract<47:40>(v2050)
  t477 = extract<39:32>(v2050)
  t478 = extract<31:24>(v2050)
  t479 = extract<23:16>(v2050)
  t480 = extract<15:8>(v2050)
  t481 = extract<63:56>(v2054)
  t482 = extract<55:48>(v2054)
  t483 = extract<47:40>(v2054)
  t484 = extract<39:32>(v2054)
  t485 = extract<31:24>(v2054)
  t486 = extract<23:16>(v2054)
  t487 = extract<15:8>(v2054)
  t488 = extract<63:56>(v2058)
  t489 = extract<55:48>(v2058)
  t490 = extract<47:40>(v2058)
  t491 = extract<39:32>(v2058)
  t492 = extract<31:24>(v2058)
  t493 = extract<23:16>(v2058)
  t494 = extract<15:8>(v2058)
  t495 = extract<63:56>(v2056)
  t496 = extract<55:48>(v2056)
  t497 = extract<47:40>(v2056)
  t498 = extract<39:32>(v2056)
  t499 = extract<31:24>(v2056)
  t500 = extract<23:16>(v2056)
  t501 = extract<15:8>(v2056)
  t502 = extract<63:56>(v2051)
  t503 = extract<55:48>(v2051)
  t504 = extract<47:40>(v2051)
  t505 = extract<39:32>(v2051)
  t506 = extract<31:24>(v2051)
  t507 = extract<23:16>(v2051)
  t508 = extract<15:8>(v2051)
  t509 = extract<63:56>(v2053)
  t510 = extract<55:48>(v2053)
  t511 = extract<47:40>(v2053)
  t512 = extract<39:32>(v2053)
  t513 = extract<31:24>(v2053)
  t514 = extract<23:16>(v2053)
  t515 = extract<15:8>(v2053)
  t516 = extract<63:56>(v2055)
  t517 = extract<55:48>(v2055)
  t518 = extract<47:40>(v2055)
  t519 = extract<39:32>(v2055)
  t520 = extract<31:24>(v2055)
  t521 = extract<23:16>(v2055)
  t522 = extract<15:8>(v2055)
  t523 = extract<63:56>(v2057)
  t524 = extract<55:48>(v2057)
  t525 = extract<47:40>(v2057)
  t526 = extract<39:32>(v2057)
  t527 = extract<31:24>(v2057)
  t528 = extract<23:16>(v2057)
  t529 = extract<15:8>(v2057)
  t530 = extract<63:56>(v2403)
  t531 = extract<55:48>(v2403)
  t532 = extract<47:40>(v2403)
  t533 = extract<39:32>(v2403)
  t534 = extract<31:24>(v2403)
  t535 = extract<23:16>(v2403)
  t536 = extract<15:8>(v2403)
  t537 = extract<63:56>(v2059)
  t538 = extract<55:48>(v2059)
  t539 = extract<47:40>(v2059)
  t540 = extract<39:32>(v2059)
  t541 = extract<31:24>(v2059)
  t542 = extract<23:16>(v2059)
  t543 = extract<15:8>(v2059)
  t544 = extract<63:56>(v2049)
  t545 = extract<55:48>(v2049)
  t546 = extract<47:40>(v2049)
  t547 = extract<39:32>(v2049)
  t548 = extract<31:24>(v2049)
  t549 = extract<23:16>(v2049)
  t550 = extract<15:8>(v2049)
  t551 = extract<63:56>(v2792)
  t552 = extract<55:48>(v2792)
  t553 = extract<47:40>(v2792)
  t554 = extract<39:32>(v2792)
  t555 = extract<31:24>(v2792)
  t556 = extract<23:16>(v2792)
  t557 = extract<15:8>(v2792)
  t558 = extract<63:56>(v2828)
  t559 = extract<55:48>(v2828)
  t560 = extract<47:40>(v2828)
  t561 = extract<39:32>(v2828)
  t562 = extract<31:24>(v2828)
  t563 = extract<23:16>(v2828)
  t564 = extract<15:8>(v2828)
  t565 = extract<63:56>(v2845)
  t566 = extract<55:48>(v2845)
  t567 = extract<47:40>(v2845)
  t568 = extract<39:32>(v2845)
  t569 = extract<31:24>(v2845)
  t570 = extract<23:16>(v2845)
  t571 = extract<15:8>(v2845)
  t572 = (extract<31:0>(v2873) ^ extract<31:0>(v2895))
  t573 = (0x44db28b9 * v2902)
  t574 = (extract<31:0>(v2924) ^ extract<31:0>(v2948))
  t575 = (0x9746232b * v2955)
  t576 = (v2969 ^ v2910)
  t577 = extract<63:56>(v2965)
  t578 = extract<55:48>(v2965)
  t579 = extract<47:40>(v2965)
  t580 = extract<39:32>(v2965)
  t581 = extract<31:24>(v2965)
  t582 = extract<23:16>(v2965)
  t583 = extract<15:8>(v2965)
  t584 = extract<31:0>(v2965)
  t585 = (v3010 << (zext<32>(((extract<7:0>(v2974) ^ 0xdb) + 0xdc)) & 0x1f))
  t586 = (v3013 ^ extract<31:0>(v2965))
  t587 = extract<31:0>(v3028)
  t588 = (v3036 >> (zext<32>(((extract<7:0>(v2974) ^ 0x39) + 0x3e)) & 0x1f))
  t589 = (v3049 ^ v3036)
  t590 = extract<63:56>(v3066)
  t591 = extract<55:48>(v3066)
  t592 = extract<47:40>(v3066)
  t593 = extract<39:32>(v3066)
  t594 = extract<31:24>(v3065)
  t595 = extract<23:16>(v3065)
  t596 = extract<15:8>(v3065)
  t597 = extract<63:56>(v3139)
  t598 = extract<55:48>(v3139)
  t599 = extract<47:40>(v3139)
  t600 = extract<39:32>(v3139)
  t601 = extract<31:24>(v3139)
  t602 = extract<23:16>(v3139)
  t603 = extract<15:8>(v3139)
  t604 = extract<63:56>(v3205)
  t605 = extract<55:48>(v3205)
  t606 = extract<47:40>(v3205)
  t607 = extract<39:32>(v3205)
  t608 = extract<31:24>(v3205)
  t609 = extract<23:16>(v3205)
  t610 = extract<15:8>(v3205)
  t611 = extract<63:56>(v3218)
  t612 = extract<55:48>(v3218)
  t613 = extract<47:40>(v3218)
  t614 = extract<39:32>(v3218)
  t615 = extract<31:24>(v3218)
  t616 = extract<23:16>(v3218)
  t617 = extract<15:8>(v3218)
  t618 = extract<63:56>(v3257)
  t619 = extract<55:48>(v3257)
  t620 = extract<47:40>(v3257)
  t621 = extract<39:32>(v3257)
  t622 = extract<31:24>(v3257)
  t623 = extract<23:16>(v3257)
  t624 = extract<15:8>(v3257)
  t625 = extract<63:56>(v3285)
  t626 = extract<55:48>(v3285)
  t627 = extract<47:40>(v3285)
  t628 = extract<39:32>(v3285)
  t629 = extract<31:24>(v3285)
  t630 = extract<23:16>(v3285)
  t631 = extract<15:8>(v3285)
  t632 = extract<63:56>(v3311)
  t633 = extract<55:48>(v3311)
  t634 = extract<47:40>(v3311)
  t635 = extract<39:32>(v3311)
  t636 = extract<31:24>(v3311)
  t637 = extract<23:16>(v3311)
  t638 = extract<15:8>(v3311)
  t639 = extract<63:56>(v3324)
  t640 = extract<55:48>(v3324)
  t641 = extract<47:40>(v3324)
  t642 = extract<39:32>(v3324)
  t643 = extract<31:24>(v3324)
  t644 = extract<23:16>(v3324)
  t645 = extract<15:8>(v3324)
  t646 = extract<63:56>(v3337)
  t647 = extract<55:48>(v3337)
  t648 = extract<47:40>(v3337)
  t649 = extract<39:32>(v3337)
  t650 = extract<31:24>(v3337)
  t651 = extract<23:16>(v3337)
  t652 = extract<15:8>(v3337)
  t653 = extract<31:0>(v4290)
  t654 = (v4294 & 0x7ffffffc)
  t655 = extract<31:0>((v4211 + v4290))
  t656 = (v4307 & 0x7fffffff)
  t657 = extract<31:0>(v4353)
  t658 = (v4360 & 0x7fffffff)
  t659 = (v4297 - v4312)
  t660 = extract<31:0>(v4386)
  t661 = extract<31:0>((v4389 + v4353))
  t662 = (v4397 & 0x7fffffff)
  t663 = (v4363 - v4416)
  t664 = (v4388 & 0x7fffffff)
  t665 = ((((((~(v4380) & ~(v4384)) == 1) ? 0x1 : 0x0) & ((v4463 == 1) ? 0x1 : 0x0)) | (((~(v4450) & ~(v4454)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4433))
  t666 = zext<?>(v4489)
  t667 = extract<31:0>((v4633 + v4290))
  t668 = (v4644 & 0x7fffffff)
  t669 = (0xa3f6 - v4647)
  t670 = (extract<31:0>(v4353) + extract<31:0>(v4688))
  t671 = (0x7fffffff & v4690)
  t672 = -(v4707)
  t673 = (v4690 & 0x7fffffff)
  t674 = ((((((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)) | (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4433))
  t675 = zext<?>(v4792)
  t676 = extract<63:56>(v4803)
  t677 = extract<55:48>(v4803)
  t678 = extract<47:40>(v4803)
  t679 = extract<39:32>(v4803)
  t680 = extract<31:24>(v4803)
  t681 = extract<23:16>(v4803)
  t682 = extract<15:8>(v4803)
  t683 = extract<63:56>(v4831)
  t684 = extract<55:48>(v4831)
  t685 = extract<47:40>(v4831)
  t686 = extract<39:32>(v4831)
  t687 = extract<31:24>(v4831)
  t688 = extract<23:16>(v4831)
  t689 = extract<15:8>(v4831)
  t690 = (0xa3f6 & extract<31:0>(v4850))
  t691 = extract<31:0>((v4569 + v4850))
  t692 = (v4860 - v4852)
  t693 = (v4867 - v4852)
  t694 = (v4860 & 0x7fff)
  t695 = (v4876 & 0x7fff)
  t696 = extract<31:0>(v4863)
  t697 = (v4941 >> 0xf)
  t698 = (0x1 + v4946)
  t699 = (v4852 >> 0xe)
  t700 = (0x23f6 - extract<15:0>(v4896))
  t701 = (extract<15:0>(v4904) - extract<15:0>(v4896))
  t702 = (v4954 + extract<31:0>(v4988))
  t703 = (v5007 & 0x7fff)
  t704 = (v5007 - v4965)
  t705 = (v5026 - extract<31:0>(v5005))
  t706 = (0x7fff & v5035)
  t707 = (v5035 << 0xf)
  t708 = (v5052 | v4904)
  t709 = extract<31:24>(v5060)
  t710 = extract<23:16>(v5060)
  t711 = extract<15:8>(v5060)
  t712 = extract<31:0>(v4944)
  t713 = (v5084 >> 0x1e)
  t714 = (v4852 >> 0x1d)
  t715 = (0x1 - extract<15:0>(v5018))
  t716 = (v4946 + extract<31:0>(v4988))
  t717 = (v5113 & 0x7fff)
  t718 = (extract<15:0>(v5044) - extract<15:0>(v5018))
  t719 = (v4965 + extract<31:0>(v5005))
  t720 = -(v5155)
  t721 = (v5164 & 0x7fff)
  t722 = ((extract<7:0>(v5087) + (((((~(v4982) & ~(v4986)) == 1) ? 0x1 : 0x0) & ((v5127 == 1) ? 0x1 : 0x0)) | (((~(v5105) & ~(v5109)) == 1) ? 0x1 : 0x0))) - ((((((~(v4999) & ~(v5003)) == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) | (((~(v5147) & ~(v5151)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5095)))
  t723 = zext<?>(v5228)
  t724 = (v5229 << 0x1e)
  t725 = (v5060 & 0x3fffffff)
  t726 = (v5242 | v5232)
  t727 = extract<31:24>(v5250)
  t728 = extract<23:16>(v5250)
  t729 = extract<15:8>(v5250)
  t730 = (v5470 - v5477)
  t731 = ((v5492 == 1) ? 0x1 : 0x0)
  t732 = (v5566 - v5573)
  t733 = ((v5588 == 1) ? 0x1 : 0x0)
  t734 = extract<31:0>(v5603)
  t735 = (v5668 - v5675)
  t736 = ((v5697 == 1) ? 0x1 : 0x0)
  t737 = extract<31:0>(v5712)
  t738 = (((v5588 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0))
  t739 = zext<?>(v5749)
  t740 = (v5750 & extract<31:0>(v5712))
  t741 = extract<63:56>(v5754)
  t742 = extract<55:48>(v5754)
  t743 = extract<47:40>(v5754)
  t744 = extract<39:32>(v5754)
  t745 = extract<31:24>(v5753)
  t746 = extract<23:16>(v5753)
  t747 = extract<15:8>(v5753)
  t748 = extract<63:56>(v5836)
  t749 = extract<55:48>(v5836)
  t750 = extract<47:40>(v5836)
  t751 = extract<39:32>(v5836)
  t752 = extract<31:24>(v5836)
  t753 = extract<23:16>(v5836)
  t754 = extract<15:8>(v5836)
  t755 = extract<31:0>(v5855)
  t756 = (v5857 & 0xc1191b38)
  t757 = (extract<31:0>(v5932) & 0x39b58ba)
  t758 = (v5914 - v5907)
  t759 = (extract<31:0>(v5962) | v5939)
  t760 = (v5907 - v5900)
  t761 = (extract<31:0>(v5923) + zext<?>(v5974))
  t762 = (v5980 - v5964)
  t763 = (v5989 + 0x21cdac5d)
  t764 = extract<63:56>(v6195)
  t765 = extract<55:48>(v6195)
  t766 = extract<47:40>(v6195)
  t767 = extract<39:32>(v6195)
  t768 = extract<31:24>(v6195)
  t769 = extract<23:16>(v6195)
  t770 = extract<15:8>(v6195)
  t771 = extract<63:56>(v6260)
  t772 = extract<55:48>(v6260)
  t773 = extract<47:40>(v6260)
  t774 = extract<39:32>(v6260)
  t775 = extract<31:24>(v6260)
  t776 = extract<23:16>(v6260)
  t777 = extract<15:8>(v6260)
  t778 = extract<63:56>(v6386)
  t779 = extract<55:48>(v6386)
  t780 = extract<47:40>(v6386)
  t781 = extract<39:32>(v6386)
  t782 = extract<31:24>(v6386)
  t783 = extract<23:16>(v6386)
  t784 = extract<15:8>(v6386)
  t785 = extract<63:56>(v6021)
  t786 = extract<55:48>(v6021)
  t787 = extract<47:40>(v6021)
  t788 = extract<39:32>(v6021)
  t789 = extract<31:24>(v6021)
  t790 = extract<23:16>(v6021)
  t791 = extract<15:8>(v6021)
  t792 = extract<63:56>(v6680)
  t793 = extract<55:48>(v6680)
  t794 = extract<47:40>(v6680)
  t795 = extract<39:32>(v6680)
  t796 = extract<31:24>(v6680)
  t797 = extract<23:16>(v6680)
  t798 = extract<15:8>(v6680)
  t799 = extract<63:56>(v7351)
  t800 = extract<55:48>(v7351)
  t801 = extract<47:40>(v7351)
  t802 = extract<39:32>(v7351)
  t803 = extract<31:24>(v7351)
  t804 = extract<23:16>(v7351)
  t805 = extract<15:8>(v7351)
  t806 = (v5753 & 0x1)
  t807 = extract<63:56>(v7699)
  t808 = extract<55:48>(v7699)
  t809 = extract<47:40>(v7699)
  t810 = extract<39:32>(v7699)
  t811 = extract<31:24>(v7698)
  t812 = extract<23:16>(v7698)
  t813 = extract<15:8>(v7698)
  t814 = (extract<31:0>(v7785) & 0x1)
  t815 = extract<63:56>(v7904)
  t816 = extract<55:48>(v7904)
  t817 = extract<47:40>(v7904)
  t818 = extract<39:32>(v7904)
  t819 = extract<31:24>(v7903)
  t820 = extract<23:16>(v7903)
  t821 = extract<15:8>(v7903)
  t822 = extract<63:56>(v8011)
  t823 = extract<55:48>(v8011)
  t824 = extract<47:40>(v8011)
  t825 = extract<39:32>(v8011)
  t826 = extract<31:24>(v8011)
  t827 = extract<23:16>(v8011)
  t828 = extract<15:8>(v8011)
  t829 = extract<63:56>(v8231)
  t830 = extract<55:48>(v8231)
  t831 = extract<47:40>(v8231)
  t832 = extract<39:32>(v8231)
  t833 = extract<31:24>(v8231)
  t834 = extract<23:16>(v8231)
  t835 = extract<15:8>(v8231)
  t836 = extract<63:56>(v8246)
  t837 = extract<55:48>(v8246)
  t838 = extract<47:40>(v8246)
  t839 = extract<39:32>(v8246)
  t840 = extract<31:24>(v8246)
  t841 = extract<23:16>(v8246)
  t842 = extract<15:8>(v8246)
  t843 = extract<31:0>(v8266)
  t844 = (v8268 & 0xfffffff)
  t845 = (v8279 & 0x7f812a4)
  t846 = (v8282 + v8282)
  t847 = extract<31:0>((0xff812a4 + v8266))
  t848 = (v8299 & 0xfffffff)
  t849 = -(v8290)
  t850 = (v8310 + extract<31:0>(v8266))
  t851 = (v8319 + 0xff812a4)
  t852 = (v8328 & 0xfffffff)
  t853 = extract<31:0>(v8347)
  t854 = (v8354 & 0xfffffff)
  t855 = (extract<31:0>(v8365) & 0x1291aaf)
  t856 = (v8337 - v8302)
  t857 = (v8302 - v8271)
  t858 = ((extract<31:0>(v8347) + 0x8948d57) + zext<?>(v8412))
  t859 = (v8418 - v8372)
  t860 = (v8429 - extract<31:0>(v8395))
  t861 = (v8438 & 0xfffffff)
  t862 = (v8418 & 0xfffffff)
  t863 = (v8465 - v8491)
  t864 = (v8372 + extract<31:0>(v8395))
  t865 = (v8491 - v8357)
  t866 = (~(((((((~(v8389) & ~(v8393)) == 1) ? 0x1 : 0x0) & ((v8516 == 1) ? 0x1 : 0x0)) | (((~(v8501) & ~(v8505)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8484))) + (extract<7:0>(v8477) + zext<?>(v8544)))
  t867 = zext<?>(v8568)
  t868 = extract<63:56>(v8674)
  t869 = extract<55:48>(v8674)
  t870 = extract<47:40>(v8674)
  t871 = extract<39:32>(v8674)
  t872 = extract<31:24>(v8674)
  t873 = extract<23:16>(v8674)
  t874 = extract<15:8>(v8674)
  t875 = ((((v5697 == 1) ? 0x1 : 0x0) & ((v5492 == 1) ? 0x1 : 0x0)) & ((v5588 == 1) ? 0x1 : 0x0))
  t876 = zext<?>(v8736)
  t877 = (v8737 & 0x1)
  t878 = (0x1 | v7903)
  t879 = (v8800 | v8742)
  t880 = extract<63:56>(v8825)
  t881 = extract<55:48>(v8825)
  t882 = extract<47:40>(v8825)
  t883 = extract<39:32>(v8825)
  t884 = extract<31:24>(v8815)
  t885 = extract<23:16>(v8815)
  t886 = extract<15:8>(v8815)
  t887 = extract<63:56>(v9039)
  t888 = extract<55:48>(v9039)
  t889 = extract<47:40>(v9039)
  t890 = extract<39:32>(v9039)
  t891 = extract<31:24>(v9039)
  t892 = extract<23:16>(v9039)
  t893 = extract<15:8>(v9039)
  t894 = extract<63:56>(v9225)
  t895 = extract<55:48>(v9225)
  t896 = extract<47:40>(v9225)
  t897 = extract<39:32>(v9225)
  t898 = extract<31:24>(v9225)
  t899 = extract<23:16>(v9225)
  t900 = extract<15:8>(v9225)
  t901 = extract<63:56>(v9302)
  t902 = extract<55:48>(v9302)
  t903 = extract<47:40>(v9302)
  t904 = extract<39:32>(v9302)
  t905 = extract<31:24>(v9302)
  t906 = extract<23:16>(v9302)
  t907 = extract<15:8>(v9302)
  t908 = extract<63:56>(v9742)
  t909 = extract<55:48>(v9742)
  t910 = extract<47:40>(v9742)
  t911 = extract<39:32>(v9742)
  t912 = extract<31:24>(v9742)
  t913 = extract<23:16>(v9742)
  t914 = extract<15:8>(v9742)
  t915 = extract<63:56>(v9755)
  t916 = extract<55:48>(v9755)
  t917 = extract<47:40>(v9755)
  t918 = extract<39:32>(v9755)
  t919 = extract<31:24>(v9755)
  t920 = extract<23:16>(v9755)
  t921 = extract<15:8>(v9755)
  t922 = extract<63:56>(v9874)
  t923 = extract<55:48>(v9874)
  t924 = extract<47:40>(v9874)
  t925 = extract<39:32>(v9874)
  t926 = extract<31:24>(v9874)
  t927 = extract<23:16>(v9874)
  t928 = extract<15:8>(v9874)
  t929 = extract<63:56>(v10029)
  t930 = extract<55:48>(v10029)
  t931 = extract<47:40>(v10029)
  t932 = extract<39:32>(v10029)
  t933 = extract<31:24>(v10029)
  t934 = extract<23:16>(v10029)
  t935 = extract<15:8>(v10029)
  t936 = extract<63:56>(v10207)
  t937 = extract<55:48>(v10207)
  t938 = extract<47:40>(v10207)
  t939 = extract<39:32>(v10207)
  t940 = extract<31:24>(v10207)
  t941 = extract<23:16>(v10207)
  t942 = extract<15:8>(v10207)
  t943 = extract<63:56>(v10292)
  t944 = extract<55:48>(v10292)
  t945 = extract<47:40>(v10292)
  t946 = extract<39:32>(v10292)
  t947 = extract<31:24>(v10292)
  t948 = extract<23:16>(v10292)
  t949 = extract<15:8>(v10292)
  t950 = extract<63:56>(v10364)
  t951 = extract<55:48>(v10364)
  t952 = extract<47:40>(v10364)
  t953 = extract<39:32>(v10364)
  t954 = extract<31:24>(v10364)
  t955 = extract<23:16>(v10364)
  t956 = extract<15:8>(v10364)
  t957 = extract<63:56>(v10514)
  t958 = extract<55:48>(v10514)
  t959 = extract<47:40>(v10514)
  t960 = extract<39:32>(v10514)
  t961 = extract<31:24>(v10514)
  t962 = extract<23:16>(v10514)
  t963 = extract<15:8>(v10514)
  t964 = extract<63:56>(v10575)
  t965 = extract<55:48>(v10575)
  t966 = extract<47:40>(v10575)
  t967 = extract<39:32>(v10575)
  t968 = extract<31:24>(v10575)
  t969 = extract<23:16>(v10575)
  t970 = extract<15:8>(v10575)
  t971 = extract<63:56>(v10639)
  t972 = extract<55:48>(v10639)
  t973 = extract<47:40>(v10639)
  t974 = extract<39:32>(v10639)
  t975 = extract<31:24>(v10639)
  t976 = extract<23:16>(v10639)
  t977 = extract<15:8>(v10639)
  t978 = (extract<31:0>(v10814) & 0x29228b)
  t979 = (v10798 - v10791)
  t980 = (extract<31:0>(v10807) + zext<?>(v10831))
  t981 = (v10798 - v10846)
  t982 = (v10837 - (v10821 + zext<?>(v10855)))
  t983 = extract<31:0>(v10887)
  t984 = (v10889 << 0x15)
  t985 = (v10892 ^ extract<31:0>(v10887))
  t986 = (v10900 >> 0x9)
  t987 = (v10927 ^ v10900)
  t988 = (v10861 + 0x149145)
  t989 = (v10946 << 0xd)
  t990 = (v10989 ^ v10946)
  t991 = (v11012 >> 0x1e)
  t992 = (v11012 << 0x1a)
  t993 = (v11047 | v11022)
  t994 = extract<63:56>(v11281)
  t995 = extract<55:48>(v11281)
  t996 = extract<47:40>(v11281)
  t997 = extract<39:32>(v11281)
  t998 = extract<31:24>(v11281)
  t999 = extract<23:16>(v11281)
  t1000 = extract<15:8>(v11281)
  t1001 = extract<63:56>(v11493)
  t1002 = extract<55:48>(v11493)
  t1003 = extract<47:40>(v11493)
  t1004 = extract<39:32>(v11493)
  t1005 = extract<31:24>(v11493)
  t1006 = extract<23:16>(v11493)
  t1007 = extract<15:8>(v11493)
  t1008 = extract<63:56>(v11770)
  t1009 = extract<55:48>(v11770)
  t1010 = extract<47:40>(v11770)
  t1011 = extract<39:32>(v11770)
  t1012 = extract<31:24>(v11770)
  t1013 = extract<23:16>(v11770)
  t1014 = extract<15:8>(v11770)
  t1015 = extract<63:56>(v11778)
  t1016 = extract<55:48>(v11778)
  t1017 = extract<47:40>(v11778)
  t1018 = extract<39:32>(v11778)
  t1019 = extract<31:24>(v11778)
  t1020 = extract<23:16>(v11778)
  t1021 = extract<15:8>(v11778)
  t1022 = extract<63:56>(v11810)
  t1023 = extract<55:48>(v11810)
  t1024 = extract<47:40>(v11810)
  t1025 = extract<39:32>(v11810)
  t1026 = extract<31:24>(v11810)
  t1027 = extract<23:16>(v11810)
  t1028 = extract<15:8>(v11810)
  t1029 = extract<63:56>(v11808)
  t1030 = extract<55:48>(v11808)
  t1031 = extract<47:40>(v11808)
  t1032 = extract<39:32>(v11808)
  t1033 = extract<31:24>(v11808)
  t1034 = extract<23:16>(v11808)
  t1035 = extract<15:8>(v11808)
  t1036 = extract<63:56>(v11764)
  t1037 = extract<55:48>(v11764)
  t1038 = extract<47:40>(v11764)
  t1039 = extract<39:32>(v11764)
  t1040 = extract<31:24>(v11764)
  t1041 = extract<23:16>(v11764)
  t1042 = extract<15:8>(v11764)
  t1043 = extract<7:0>(v11990)
  t1044 = (0x2 * extract<7:0>(v11990))
  t1045 = (0x3 * extract<7:0>(v11990))
  t1046 = (0x4 * extract<7:0>(v11990))
  t1047 = (0x5 * extract<7:0>(v11990))
  t1048 = (0x6 * extract<7:0>(v11990))
  t1049 = (0x7 * extract<7:0>(v11990))
  t1050 = (0x8 * extract<7:0>(v11990))
  t1051 = (0x9 * extract<7:0>(v11990))
  t1052 = (0xa * extract<7:0>(v11990))
  t1053 = (0xb * extract<7:0>(v11990))
  t1054 = (0xc * extract<7:0>(v11990))
  t1055 = (0xd * extract<7:0>(v11990))
  t1056 = (0xe * extract<7:0>(v11990))
  t1057 = (0xf * extract<7:0>(v11990))
  t1058 = (0x10 * extract<7:0>(v11990))
  t1059 = (0x11 * extract<7:0>(v11990))
  t1060 = (0x12 * extract<7:0>(v11990))
  t1061 = (0x13 * extract<7:0>(v11990))
  t1062 = (0x14 * extract<7:0>(v11990))
  t1063 = (0x15 * extract<7:0>(v11990))
  t1064 = (0x16 * extract<7:0>(v11990))
  t1065 = (0x17 * extract<7:0>(v11990))
  t1066 = (0x18 * extract<7:0>(v11990))
  t1067 = (0x19 * extract<7:0>(v11990))
  t1068 = (0x1a * extract<7:0>(v11990))
  t1069 = (0x1b * extract<7:0>(v11990))
  t1070 = (0x1c * extract<7:0>(v11990))
  t1071 = (0x1d * extract<7:0>(v11990))
  t1072 = (0x1e * extract<7:0>(v11990))
  t1073 = (0x1f * extract<7:0>(v11990))
  t1074 = (0x20 * extract<7:0>(v11990))
  t1075 = (0x21 * extract<7:0>(v11990))
  t1076 = (0x22 * extract<7:0>(v11990))
  t1077 = (0x23 * extract<7:0>(v11990))
  t1078 = (0x24 * extract<7:0>(v11990))
  t1079 = (0x25 * extract<7:0>(v11990))
  t1080 = (0x26 * extract<7:0>(v11990))
  t1081 = (0x27 * extract<7:0>(v11990))
  t1082 = (0x28 * extract<7:0>(v11990))
  t1083 = (0x29 * extract<7:0>(v11990))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401462fc: mov rax, qword ptr [r12]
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

    // 0x1425a9103: imul r9, r8
    r9 = v4097;

    // 0x1425a9141: imul rsi, r8
    rsi = v4181;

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

    // 0x1425a9243: imul r9, qword ptr [rbp - 0x10]
    r9 = v4527;

    // 0x1425a9248: add rax, r9
    rax = t56;

    // 0x1425a924b: sub r14, r9
    r14 = t57;

    // 0x1425a924e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4137;

    // 0x1425a9252: imul r14, r12
    r14 = v4555;

    // 0x1425a9267: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3537;

    // 0x1425a927b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4027;

    // 0x1425a9282: or r9, r12
    r9 = v4563;

    // 0x1425a9285: imul rdx, r9
    rdx = v4592;

    // 0x1425a9289: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3270;

    // 0x1425a92a6: lea r12d, [r14 + rdi]
    r12 = t58;

    // 0x1425a92aa: and r12d, esi
    r12 = t59;

    // 0x1425a92ad: mov rcx, r14
    rcx = v4633;

    // 0x1425a92bd: seta dil
    rdi = t60;

    // 0x1425a92c1: add r8d, edi
    r8 = t61;

    // 0x1425a92c4: add ecx, r8d
    rcx = t61;

    // 0x1425a92c7: and esi, ecx
    rsi = t62;

    // 0x1425a92c9: shl rcx, 0x1f
    rcx = t63;

    // 0x1425a92cd: or r12, rcx
    r12 = t64;

    // 0x1425a92d4: add r14b, r10b
    r14 = t44;

    // 0x1425a92d9: seta al
    rax = t65;

    // 0x1425a92e3: sete cl
    rcx = t66;

    // 0x1425a92e6: and dil, cl
    rdi = t67;

    // 0x1425a92e9: or dil, al
    rdi = t68;

    // 0x1425a92ec: add dil, r14b
    rdi = t69;

    // 0x1425a92ef: and r12, r11
    r12 = t70;

    // 0x1425a92f2: movzx eax, dil
    rax = t71;

    // 0x1425a92f6: shl rax, 0x3e
    rax = t72;

    // 0x1425a92fa: or r12, rax
    r12 = t73;

    // 0x1425a930b: sub rax, r12
    rax = t74;

    // 0x1425a930e: imul rax, r9
    rax = v4823;

    // 0x1425a9319: mov rsi, r15
    rsi = v4569;

    // 0x1425a931e: mov rax, qword ptr [rbp - 0xc8]
    rax = v2965;

    // 0x1425a9325: and ecx, eax
    rcx = t75;

    // 0x1425a9327: lea r14d, [r15 + rax]
    r14 = t76;

    // 0x1425a932b: mov rdi, rax
    rdi = v4850;

    // 0x1425a932e: mov eax, r14d
    rax = t76;

    // 0x1425a9331: sub r14d, ecx
    r14 = t77;

    // 0x1425a9334: sub r14d, ecx
    r14 = t78;

    // 0x1425a9342: and eax, r9d
    rax = t79;

    // 0x1425a9345: and r14d, r9d
    r14 = t80;

    // 0x1425a935c: mov r15d, edi
    r15 = t81;

    // 0x1425a935f: mov r8, rdi
    r8 = v4863;

    // 0x1425a9362: shr r15d, 0xf
    r15 = t82;

    // 0x1425a9366: add r13d, r15d
    r13 = t83;

    // 0x1425a9369: mov r11d, ecx
    r11 = t75;

    // 0x1425a936c: shr r11d, 0xe
    r11 = t84;

    // 0x1425a9375: seta dil
    rdi = t85;

    // 0x1425a9380: seta r10b
    r10 = t86;

    // 0x1425a9384: add r13d, edi
    r13 = t87;

    // 0x1425a9387: mov edx, r13d
    rdx = t87;

    // 0x1425a938a: and edx, r9d
    rdx = t88;

    // 0x1425a938d: sub r13d, r11d
    r13 = t89;

    // 0x1425a9390: sub r13d, r10d
    r13 = t90;

    // 0x1425a9393: and r9d, r13d
    r9 = t91;

    // 0x1425a9396: shl r13d, 0xf
    r13 = t92;

    // 0x1425a939a: or r13d, r14d
    r13 = t93;

    // 0x1425a93a8: mov r14d, r8d
    r14 = t94;

    // 0x1425a93ab: shr r14d, 0x1e
    r14 = t95;

    // 0x1425a93af: shr ecx, 0x1d
    rcx = t96;

    // 0x1425a93b6: seta al
    rax = t97;

    // 0x1425a93b9: add r15d, edi
    r15 = t98;

    // 0x1425a93c3: sete sil
    rsi = t99;

    // 0x1425a93c7: and dil, sil
    rdi = t100;

    // 0x1425a93ca: or dil, al
    rdi = t101;

    // 0x1425a93d1: seta al
    rax = t102;

    // 0x1425a93d4: add r11d, r10d
    r11 = t103;

    // 0x1425a93d7: neg r11d
    r11 = t104;

    // 0x1425a93e1: sete dl
    rdx = t105;

    // 0x1425a93e4: and r10b, dl
    r10 = t106;

    // 0x1425a93e7: or r10b, al
    r10 = t107;

    // 0x1425a93ea: add r10b, cl
    r10 = t108;

    // 0x1425a93ed: add r14b, r13b
    r14 = t109;

    // 0x1425a93f0: add r14b, dil
    r14 = t110;

    // 0x1425a93f3: sub r14b, r10b
    r14 = t111;

    // 0x1425a93f6: movzx eax, r14b
    rax = t112;

    // 0x1425a93fa: shl eax, 0x1e
    rax = t113;

    // 0x1425a93fd: mov ecx, dword ptr [rbp - 0x58]
    rcx = t93;

    // 0x1425a9400: and ecx, 0x3fffffff
    rcx = t114;

    // 0x1425a9406: or ecx, eax
    rcx = t115;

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
    rsi = t116;

    // 0x1425a9447: imul rsi, rdx
    rsi = t117;

    // 0x1425a944b: mov rcx, rsi
    rcx = v5322;

    // 0x1425a944e: shr rcx, 0x3c
    rcx = t118;

    // 0x1425a9452: mov r13, rsi
    r13 = v5322;

    // 0x1425a9455: shr r13, 0x20
    r13 = t119;

    // 0x1425a9459: shr r13, cl
    r13 = t120;

    // 0x1425a9469: xor r13, rsi
    r13 = t121;

    // 0x1425a946c: imul r13, rdx
    r13 = t122;

    // 0x1425a947a: mov rdx, r12
    rdx = v5311;

    // 0x1425a947d: mov rbx, r12
    rbx = v5311;

    // 0x1425a9480: xor rdx, rax
    rdx = t123;

    // 0x1425a9483: imul rdx, rax
    rdx = t124;

    // 0x1425a9487: mov rcx, rdx
    rcx = v5385;

    // 0x1425a948a: shr rcx, 0x3c
    rcx = t125;

    // 0x1425a948e: mov rsi, rdx
    rsi = v5385;

    // 0x1425a9491: shr rsi, 0x20
    rsi = t126;

    // 0x1425a9495: shr rsi, cl
    rsi = t127;

    // 0x1425a9498: xor rsi, rdx
    rsi = t128;

    // 0x1425a949b: imul rsi, rax
    rsi = t129;

    // 0x1425a94ac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3537;

    // 0x1425a94c0: mov r15, rdi
    r15 = v5446;

    // 0x1425a94c3: imul r15, qword ptr [rbp - 0x50]
    r15 = v5454;

    // 0x1425a94cb: mov r12, r8
    r12 = v5267;

    // 0x1425a94ce: xor rsi, r13
    rsi = t130;

    // 0x1425a94e0: setne cl
    rcx = t131;

    // 0x1425a94ea: sete r10b
    r10 = t132;

    // 0x1425a94fc: mov rdx, rbx
    rdx = v5376;

    // 0x1425a94ff: mov rax, rbx
    rax = v5376;

    // 0x1425a9502: xor rdx, r8
    rdx = t133;

    // 0x1425a9505: imul rdx, r8
    rdx = t134;

    // 0x1425a9509: mov rcx, rdx
    rcx = v5526;

    // 0x1425a950c: shr rcx, 0x3c
    rcx = t135;

    // 0x1425a9510: mov rsi, rdx
    rsi = v5526;

    // 0x1425a9513: shr rsi, 0x20
    rsi = t136;

    // 0x1425a9517: shr rsi, cl
    rsi = t137;

    // 0x1425a951a: xor rsi, rdx
    rsi = t138;

    // 0x1425a951d: imul rsi, r8
    rsi = t139;

    // 0x1425a9521: xor rsi, r13
    rsi = t140;

    // 0x1425a9533: setne cl
    rcx = t141;

    // 0x1425a953d: sete bl
    rbx = t142;

    // 0x1425a954d: xor rax, r8
    rax = t143;

    // 0x1425a9550: imul rax, r8
    rax = t144;

    // 0x1425a9554: mov rcx, rax
    rcx = v5618;

    // 0x1425a9557: shr rcx, 0x3c
    rcx = t145;

    // 0x1425a955b: mov rsi, rax
    rsi = v5618;

    // 0x1425a955e: shr rsi, 0x20
    rsi = t146;

    // 0x1425a9562: shr rsi, cl
    rsi = t147;

    // 0x1425a9565: xor rsi, rax
    rsi = t148;

    // 0x1425a9568: imul rsi, r8
    rsi = t149;

    // 0x1425a956c: mov eax, ebx
    rax = t150;

    // 0x1425a956e: and al, r10b
    rax = t151;

    // 0x1425a9571: xor rsi, r13
    rsi = t152;

    // 0x1425a9585: setne dl
    rdx = t153;

    // 0x1425a958f: sete bl
    rbx = t154;

    // 0x1425a9598: mov rcx, r11
    rcx = v5460;

    // 0x1425a95ae: movzx eax, al
    rax = t155;

    // 0x1425a95b1: and eax, ebx
    rax = t156;

    // 0x1425a95b3: imul r14, rax
    r14 = t157;

    // 0x1425a95b7: mov r10, rax
    r10 = v5754;

    // 0x1425a95be: add rcx, r14
    rcx = t158;

    // 0x1425a95ca: mov r15, qword ptr [rbp - 0x10]
    r15 = v4057;

    // 0x1425a95ce: imul rcx, r15
    rcx = v5778;

    // 0x1425a95d2: sub rdi, rcx
    rdi = t159;

    // 0x1425a95d5: add r9, rcx
    r9 = t160;

    // 0x1425a95d8: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5816;

    // 0x1425a95dd: add r9, rdi
    r9 = t161;

    // 0x1425a95e7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3218;

    // 0x1425a95eb: mov edx, edi
    rdx = t162;

    // 0x1425a95ed: and edx, 0xc1191b38
    rdx = t163;

    // 0x1425a95f3: add rdx, rdx
    rdx = t164;

    // 0x1425a95fb: add rcx, rdi
    rcx = t165;

    // 0x1425a95fe: mov rax, rcx
    rax = v5878;

    // 0x1425a9601: sub rcx, rdx
    rcx = t166;

    // 0x1425a9604: mov rdx, rdi
    rdx = v5855;

    // 0x1425a9611: and rdx, rsi
    rdx = t167;

    // 0x1425a9614: and rax, rsi
    rax = t168;

    // 0x1425a9617: and rcx, rsi
    rcx = t169;

    // 0x1425a961a: mov r9, rdi
    r9 = v5855;

    // 0x1425a961d: shr r9, 0x22
    r9 = t170;

    // 0x1425a9621: mov rsi, rdi
    rsi = v5855;

    // 0x1425a9624: shr rsi, 0x21
    rsi = t171;

    // 0x1425a9628: and esi, 0x39b58ba
    rsi = t172;

    // 0x1425a9633: seta bl
    rbx = t173;

    // 0x1425a9636: or ebx, esi
    rbx = t174;

    // 0x1425a963b: adc r9d, 0
    r9 = t175;

    // 0x1425a963f: sub r9d, ebx
    r9 = t176;

    // 0x1425a9642: add r9d, 0x21cdac5d
    r9 = t177;

    // 0x1425a9649: shl r9, 0x22
    r9 = t178;

    // 0x1425a964d: or r9, rcx
    r9 = t179;

    // 0x1425a9650: mov rbx, r9
    rbx = v6014;

    // 0x1425a965d: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x1425a969f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3160;

    // 0x1425a96a3: imul r14, rsi
    r14 = v6053;

    // 0x1425a96ba: imul rdx, r10
    rdx = t180;

    // 0x1425a96be: add rax, rdx
    rax = t181;

    // 0x1425a96c1: mov r9, r15
    r9 = v5810;

    // 0x1425a96c4: imul rax, r15
    rax = v6124;

    // 0x1425a96d8: sub rcx, rax
    rcx = t182;

    // 0x1425a96e5: add rdx, rcx
    rdx = t183;

    // 0x1425a96eb: add r14, rax
    r14 = t184;

    // 0x1425a96ee: mov r11, qword ptr [rbp - 0x18]
    r11 = v4137;

    // 0x1425a96f2: imul rdx, r11
    rdx = v6165;

    // 0x1425a96f6: add r14, rdx
    r14 = t185;

    // 0x1425a971a: mov r14, r8
    r14 = v6025;

    // 0x1425a972d: imul rdx, rsi
    rdx = v6244;

    // 0x1425a9731: mov r10, rsi
    r10 = v6088;

    // 0x1425a973e: imul rdi, qword ptr [rbp - 0xd8]
    rdi = t186;

    // 0x1425a9751: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3272;

    // 0x1425a9758: sub rdi, rax
    rdi = t187;

    // 0x1425a975b: sub rdi, r8
    rdi = t188;

    // 0x1425a9768: add rsi, rdi
    rsi = t189;

    // 0x1425a9778: mov r15, r14
    r15 = v6232;

    // 0x1425a977e: imul rsi, r9
    rsi = v6297;

    // 0x1425a9782: mov r12, r9
    r12 = v6132;

    // 0x1425a9785: sub rdi, rsi
    rdi = t190;

    // 0x1425a9792: add rax, rdi
    rax = t191;

    // 0x1425a979b: add rcx, rsi
    rcx = t192;

    // 0x1425a97a8: add rdx, rcx
    rdx = t193;

    // 0x1425a97ab: imul rax, r11
    rax = v6340;

    // 0x1425a97af: add rdx, rax
    rdx = t194;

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
    rcx = t195;

    // 0x1425a98b5: imul rcx, r12
    rcx = v6668;

    // 0x1425a98b9: add rcx, rbx
    rcx = t196;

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
    rbx = t197;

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
    rdx = t198;

    // 0x1425a9ac3: imul rdx, rax
    rdx = t199;

    // 0x1425a9ac7: mov rcx, rdx
    rcx = v7311;

    // 0x1425a9aca: shr rcx, 0x3c
    rcx = t200;

    // 0x1425a9ace: mov rsi, rdx
    rsi = v7311;

    // 0x1425a9ad1: shr rsi, 0x20
    rsi = t201;

    // 0x1425a9ad5: shr rsi, cl
    rsi = t202;

    // 0x1425a9ad8: xor rsi, rdx
    rsi = t203;

    // 0x1425a9adb: imul rsi, rax
    rsi = t204;

    // 0x1425a9adf: xor rsi, r13
    rsi = t205;

    // 0x1425a9ae9: mov r8, qword ptr [rbp - 0x10]
    r8 = v4057;

    // 0x1425a9af0: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x1425a9b0b: imul r10, rax
    r10 = v7384;

    // 0x1425a9b0f: sub rsi, r14
    rsi = t206;

    // 0x1425a9b12: sub rsi, r10
    rsi = t207;

    // 0x1425a9b1f: mov r13, qword ptr [rbp - 0x48]
    r13 = v3218;

    // 0x1425a9b23: mov rdx, r13
    rdx = v7427;

    // 0x1425a9b26: xor rdx, rax
    rdx = t208;

    // 0x1425a9b29: imul rdx, rax
    rdx = t209;

    // 0x1425a9b2d: mov rcx, rdx
    rcx = v7438;

    // 0x1425a9b30: shr rcx, 0x3c
    rcx = t210;

    // 0x1425a9b34: mov r15, rdx
    r15 = v7438;

    // 0x1425a9b37: shr r15, 0x20
    r15 = t211;

    // 0x1425a9b3b: shr r15, cl
    r15 = t212;

    // 0x1425a9b48: add rbx, rsi
    rbx = t213;

    // 0x1425a9b4b: xor r15, rdx
    r15 = t214;

    // 0x1425a9b4e: imul r15, rax
    r15 = t215;

    // 0x1425a9b5c: mov rsi, r13
    rsi = v7427;

    // 0x1425a9b5f: xor rsi, rdx
    rsi = t216;

    // 0x1425a9b62: imul rsi, rdx
    rsi = t217;

    // 0x1425a9b66: mov rcx, rsi
    rcx = v7499;

    // 0x1425a9b69: shr rcx, 0x3c
    rcx = t218;

    // 0x1425a9b6d: mov rax, rsi
    rax = v7499;

    // 0x1425a9b70: shr rax, 0x20
    rax = t219;

    // 0x1425a9b74: shr rax, cl
    rax = t220;

    // 0x1425a9b77: xor rax, rsi
    rax = t221;

    // 0x1425a9b7a: imul rax, rdx
    rax = t222;

    // 0x1425a9b7e: xor rax, r15
    rax = t223;

    // 0x1425a9b8b: mov rsi, r13
    rsi = v7427;

    // 0x1425a9b8e: xor rsi, rdx
    rsi = t224;

    // 0x1425a9b91: imul rsi, rdx
    rsi = t225;

    // 0x1425a9b95: mov rcx, rsi
    rcx = v7557;

    // 0x1425a9b98: shr rcx, 0x3c
    rcx = t226;

    // 0x1425a9b9c: mov r9, rsi
    r9 = v7557;

    // 0x1425a9b9f: shr r9, 0x20
    r9 = t227;

    // 0x1425a9ba3: shr r9, cl
    r9 = t228;

    // 0x1425a9bb0: xor rcx, rax
    rcx = t229;

    // 0x1425a9bb3: xor r9, rsi
    r9 = t230;

    // 0x1425a9bb6: imul r9, rdx
    r9 = t231;

    // 0x1425a9bba: xor r9, r15
    r9 = t232;

    // 0x1425a9bc7: xor rdi, r9
    rdi = t233;

    // 0x1425a9bca: or rdi, rcx
    rdi = t234;

    // 0x1425a9bd7: mov rdx, r13
    rdx = v7427;

    // 0x1425a9bda: xor rdx, rax
    rdx = t235;

    // 0x1425a9bdd: imul rdx, rax
    rdx = t236;

    // 0x1425a9be1: mov rcx, rdx
    rcx = v7640;

    // 0x1425a9be4: shr rcx, 0x3c
    rcx = t237;

    // 0x1425a9be8: mov rsi, rdx
    rsi = v7640;

    // 0x1425a9beb: shr rsi, 0x20
    rsi = t238;

    // 0x1425a9bef: shr rsi, cl
    rsi = t239;

    // 0x1425a9bf2: xor rsi, rdx
    rsi = t240;

    // 0x1425a9bf5: imul rsi, rax
    rsi = t241;

    // 0x1425a9bf9: xor rsi, r15
    rsi = t242;

    // 0x1425a9c06: xor rax, rsi
    rax = t243;

    // 0x1425a9c09: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5754;

    // 0x1425a9c0d: and ecx, r8d
    rcx = t244;

    // 0x1425a9c14: imul rbx, rcx
    rbx = t245;

    // 0x1425a9c1b: mov r8, r11
    r8 = v7373;

    // 0x1425a9c1e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4137;

    // 0x1425a9c25: lea r9, [r10 + rbx]
    r9 = t246;

    // 0x1425a9c29: add r9, r14
    r9 = t247;

    // 0x1425a9c36: sub rsi, r9
    rsi = t248;

    // 0x1425a9c43: imul rsi, rcx
    rsi = v7746;

    // 0x1425a9c4a: or rax, rdi
    rax = t249;

    // 0x1425a9c4d: sete r11b
    r11 = t250;

    // 0x1425a9c5b: mov rdi, r13
    rdi = v7427;

    // 0x1425a9c5e: xor rdi, rax
    rdi = t251;

    // 0x1425a9c61: imul rdi, rax
    rdi = t252;

    // 0x1425a9c65: mov rcx, rdi
    rcx = v7798;

    // 0x1425a9c68: shr rcx, 0x3c
    rcx = t253;

    // 0x1425a9c6c: mov rdx, rdi
    rdx = v7798;

    // 0x1425a9c6f: shr rdx, 0x20
    rdx = t254;

    // 0x1425a9c73: shr rdx, cl
    rdx = t255;

    // 0x1425a9c76: xor rdx, rdi
    rdx = t256;

    // 0x1425a9c79: imul rdx, rax
    rdx = t257;

    // 0x1425a9c7d: xor rdx, r15
    rdx = t258;

    // 0x1425a9c80: sub rdx, r14
    rdx = t259;

    // 0x1425a9c83: sub rdx, r10
    rdx = t260;

    // 0x1425a9c86: sub rdx, rbx
    rdx = t261;

    // 0x1425a9c89: sub rdx, rsi
    rdx = t262;

    // 0x1425a9c96: add rax, rdx
    rax = t263;

    // 0x1425a9c99: add r9, qword ptr [rbp - 0xe0]
    r9 = t264;

    // 0x1425a9ca0: add r9, rsi
    r9 = t265;

    // 0x1425a9ca3: and r11d, r12d
    r11 = t266;

    // 0x1425a9ca6: imul rax, r11
    rax = t267;

    // 0x1425a9cd8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3270;

    // 0x1425a9cf6: add r9, rcx
    r9 = t268;

    // 0x1425a9cf9: add r9, rax
    r9 = t269;

    // 0x1425a9d00: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2792;

    // 0x1425a9d04: sub rsi, r15
    rsi = t270;

    // 0x1425a9d07: mov rax, qword ptr [rbp - 0x68]
    rax = v6864;

    // 0x1425a9d23: add r15, rax
    r15 = v7994;

    // 0x1425a9d26: mov rcx, rdx
    rcx = v7965;

    // 0x1425a9d3c: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8094;

    // 0x1425a9d62: add rax, rdi
    rax = v8102;

    // 0x1425a9d65: sub rsi, rax
    rsi = t271;

    // 0x1425a9d6d: sub rsi, r14
    rsi = v8146;

    // 0x1425a9d7a: add r13, rsi
    r13 = t272;

    // 0x1425a9d7d: imul r13, qword ptr [rbp - 0x28]
    r13 = v8168;

    // 0x1425a9d95: sub rax, r14
    rax = v8197;

    // 0x1425a9d98: sub rax, r13
    rax = t273;

    // 0x1425a9da5: add rcx, rax
    rcx = t274;

    // 0x1425a9da8: imul rcx, qword ptr [rbp - 0x60]
    rcx = t275;

    // 0x1425a9db4: or r11, qword ptr [rbp - 0xa8]
    r11 = t276;

    // 0x1425a9dc5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3257;

    // 0x1425a9dc9: mov edx, r9d
    rdx = t277;

    // 0x1425a9dcc: and edx, r8d
    rdx = t278;

    // 0x1425a9dcf: mov eax, r9d
    rax = t279;

    // 0x1425a9dd2: and eax, 0x7f812a4
    rax = t280;

    // 0x1425a9dd7: add eax, eax
    rax = t281;

    // 0x1425a9dd9: lea r11d, [r9 + 0xff812a4]
    r11 = t282;

    // 0x1425a9de0: and r11d, r8d
    r11 = t283;

    // 0x1425a9de3: neg eax
    rax = t284;

    // 0x1425a9de5: add eax, r9d
    rax = t285;

    // 0x1425a9de8: add eax, 0xff812a4
    rax = t286;

    // 0x1425a9ded: and eax, r8d
    rax = t287;

    // 0x1425a9df0: mov rsi, r9
    rsi = v8266;

    // 0x1425a9df3: shr rsi, 0x1c
    rsi = t288;

    // 0x1425a9df7: mov ecx, esi
    rcx = t289;

    // 0x1425a9df9: and ecx, r8d
    rcx = t290;

    // 0x1425a9dfc: shr r9, 0x1b
    r9 = t291;

    // 0x1425a9e00: and r9d, 0x1291aaf
    r9 = t292;

    // 0x1425a9e0c: seta bl
    rbx = t293;

    // 0x1425a9e0f: mov r12, qword ptr [rbp - 0x130]
    r12 = v4803;

    // 0x1425a9e16: mov r8, qword ptr [rbp - 0x128]
    r8 = v4831;

    // 0x1425a9e1d: mov r10d, dword ptr [rbp - 0x58]
    r10 = t115;

    // 0x1425a9e28: adc esi, 0x8948d57
    rsi = t294;

    // 0x1425a9e2e: mov edx, esi
    rdx = t294;

    // 0x1425a9e30: sub edx, r9d
    rdx = t295;

    // 0x1425a9e33: sub edx, ebx
    rdx = t296;

    // 0x1425a9e35: mov r11d, edx
    r11 = t296;

    // 0x1425a9e38: shl rdx, 0x1c
    rdx = t297;

    // 0x1425a9e3c: or rax, rdx
    rax = t298;

    // 0x1425a9e45: and r11d, r8d
    r11 = t299;

    // 0x1425a9e48: mov r12, qword ptr [rbp - 0x78]
    r12 = v3257;

    // 0x1425a9e4c: mov rdx, r12
    rdx = v8473;

    // 0x1425a9e4f: shr rdx, 0x38
    rdx = t300;

    // 0x1425a9e53: shr r12, 0x37
    r12 = t301;

    // 0x1425a9e57: and esi, r8d
    rsi = t302;

    // 0x1425a9e5d: seta r11b
    r11 = t303;

    // 0x1425a9e61: add r9d, ebx
    r9 = t304;

    // 0x1425a9e64: sete r9b
    r9 = t305;

    // 0x1425a9e68: and bl, r9b
    rbx = t306;

    // 0x1425a9e6b: or bl, r11b
    rbx = t307;

    // 0x1425a9e6e: add bl, r12b
    rbx = t308;

    // 0x1425a9e73: adc dl, 0
    rdx = t309;

    // 0x1425a9e76: not bl
    rbx = t310;

    // 0x1425a9e78: add bl, dl
    rbx = t311;

    // 0x1425a9e7a: movzx edx, bl
    rdx = t312;

    // 0x1425a9e7d: shl rdx, 0x38
    rdx = t313;

    // 0x1425a9e8b: and rax, rcx
    rax = t314;

    // 0x1425a9e8e: sub rax, r15
    rax = t315;

    // 0x1425a9e91: add rax, rdx
    rax = t316;

    // 0x1425a9e94: sub rax, rdi
    rax = t317;

    // 0x1425a9e9a: sub rax, r14
    rax = v8604;

    // 0x1425a9e9d: add rdi, r14
    rdi = v8612;

    // 0x1425a9ea0: sub rax, r13
    rax = t318;

    // 0x1425a9ea3: add rdi, r13
    rdi = t319;

    // 0x1425a9ea6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8231;

    // 0x1425a9ead: sub rax, rcx
    rax = t320;

    // 0x1425a9eb0: add rdi, rcx
    rdi = t321;

    // 0x1425a9eb3: imul rax, qword ptr [rbp - 0x30]
    rax = t322;

    // 0x1425a9eb8: add rdi, rax
    rdi = t323;

    // 0x1425a9ec9: mov r9, qword ptr [rbp - 0x170]
    r9 = v3192;

    // 0x1425a9ed0: sub r9, rcx
    r9 = v8697;

    // 0x1425a9ed8: mov r11, qword ptr [rbp - 0x178]
    r11 = v3179;

    // 0x1425a9edf: sbb r11, rsi
    r11 = v8709;

    // 0x1425a9ee2: mov eax, dword ptr [rbp - 0x8c]
    rax = t324;

    // 0x1425a9ee8: and al, byte ptr [rbp - 4]
    rax = t325;

    // 0x1425a9eeb: and al, byte ptr [rbp - 5]
    rax = t326;

    // 0x1425a9eee: movzx r8d, al
    r8 = t327;

    // 0x1425a9ef2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4057;

    // 0x1425a9ef6: and r8d, edx
    r8 = t328;

    // 0x1425a9ef9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3160;

    // 0x1425a9f02: mov al, byte ptr [rbp - 1]
    rax = t329;

    // 0x1425a9f05: and al, byte ptr [rbp - 2]
    rax = t329;

    // 0x1425a9f08: and al, byte ptr [rbp - 3]
    rax = t329;

    // 0x1425a9f16: or eax, dword ptr [rbp - 0xb0]
    rax = t330;

    // 0x1425a9f1c: or eax, edi
    rax = t330;

    // 0x1425a9f1e: or eax, r8d
    rax = t331;

    // 0x1425a9f21: mov r12, qword ptr [rbp - 0x68]
    r12 = v6864;

    // 0x1425a9f25: or eax, r12d
    rax = t331;

    // 0x1425a9f2c: mov rdi, r11
    rdi = v8711;

    // 0x1425a9f36: add rdx, rdi
    rdx = v8845;

    // 0x1425a9f39: add rax, rcx
    rax = v8695;

    // 0x1425a9f4c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3298;

    // 0x1425a9f50: mov rsi, rcx
    rsi = v8902;

    // 0x1425a9f64: mov r8, rdi
    r8 = v8927;

    // 0x1425a9f72: add r8, r13
    r8 = v8940;

    // 0x1425a9f7c: mov rax, rdx
    rax = v8952;

    // 0x1425a9f83: add rax, r8
    rax = v8944;

    // 0x1425a9fa0: mov rbx, rax
    rbx = v8965;

    // 0x1425a9fa6: mov r11, rax
    r11 = v8965;

    // 0x1425a9fa9: add rax, r9
    rax = v8989;

    // 0x1425a9fac: add rbx, rbx
    rbx = v8993;

    // 0x1425a9faf: mov r9, rax
    r9 = v9002;

    // 0x1425a9fb2: sub rax, rbx
    rax = v9002;

    // 0x1425a9fb5: mov r14, qword ptr [rbp - 0x98]
    r14 = v7975;

    // 0x1425a9fbc: and r14, qword ptr [rbp - 0x78]
    r14 = t332;

    // 0x1425a9fc0: mov r10, qword ptr [rbp - 0x88]
    r10 = v3205;

    // 0x1425a9fc7: sub r10, r14
    r10 = t333;

    // 0x1425a9fd5: add r14, r12
    r14 = v9030;

    // 0x1425aa005: mov r10, qword ptr [rbp - 0x80]
    r10 = v3298;

    // 0x1425aa009: mov rcx, r10
    rcx = v9133;

    // 0x1425aa020: mov rcx, r15
    rcx = v8982;

    // 0x1425aa03f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5836;

    // 0x1425aa046: mov r8, qword ptr [rbp - 0x100]
    r8 = v6680;

    // 0x1425aa079: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6195;

    // 0x1425aa080: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6386;

    // 0x1425aa0a9: sub rcx, r14
    rcx = t334;

    // 0x1425aa0ac: imul rcx, qword ptr [rbp - 0x20]
    rcx = v9351;

    // 0x1425aa0b1: lea rax, [r14 + rcx]
    rax = t335;

    // 0x1425aa0b5: sub r8, rax
    r8 = t336;

    // 0x1425aa0bd: add rcx, r8
    rcx = v9359;

    // 0x1425aa0c0: add r14, rcx
    r14 = t337;

    // 0x1425aa0c3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9039;

    // 0x1425aa0ca: sub rdx, rcx
    rdx = t338;

    // 0x1425aa0cd: sub rdx, r12
    rdx = v9395;

    // 0x1425aa0d0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7699;

    // 0x1425aa0d4: mov r13, qword ptr [rbp - 0x28]
    r13 = v7392;

    // 0x1425aa0d8: or rcx, r13
    rcx = t339;

    // 0x1425aa0db: imul rdx, rcx
    rdx = t340;

    // 0x1425aa0df: mov rdi, rdx
    rdi = v9422;

    // 0x1425aa0e2: mov rcx, r10
    rcx = v9133;

    // 0x1425aa112: add r15, rdx
    r15 = v9439;

    // 0x1425aa115: add r14, rdi
    r14 = t341;

    // 0x1425aa118: mov r10, rdi
    r10 = v9426;

    // 0x1425aa146: mov rdx, r15
    rdx = v9458;

    // 0x1425aa157: mov r9, r15
    r9 = v9458;

    // 0x1425aa190: mov r11, r15
    r11 = v9458;

    // 0x1425aa1b6: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x1425aa1bd: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8011;

    // 0x1425aa1c5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8674;

    // 0x1425aa1ce: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8881;

    // 0x1425aa1d7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8862;

    // 0x1425aa1f4: sub rcx, rax
    rcx = t342;

    // 0x1425aa203: add rcx, rax
    rcx = t343;

    // 0x1425aa206: sub rcx, r8
    rcx = v9844;

    // 0x1425aa209: sub rcx, r10
    rcx = t344;

    // 0x1425aa20c: mov r8, qword ptr [rbp - 0x30]
    r8 = v8246;

    // 0x1425aa210: imul rcx, r8
    rcx = t345;

    // 0x1425aa214: add rcx, r14
    rcx = t346;

    // 0x1425aa21c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x1425aa223: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3270;

    // 0x1425aa22a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7945;

    // 0x1425aa234: mov rcx, rax
    rcx = v9907;

    // 0x1425aa244: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6967;

    // 0x1425aa248: or rcx, r13
    rcx = v9927;

    // 0x1425aa24b: mov r13, qword ptr [rbp - 0x38]
    r13 = v7270;

    // 0x1425aa24f: or rcx, r13
    rcx = v9929;

    // 0x1425aa252: mov rsi, rcx
    rsi = v9938;

    // 0x1425aa255: mov r14, qword ptr [rbp - 0x68]
    r14 = v6864;

    // 0x1425aa259: or rsi, r14
    rsi = v9945;

    // 0x1425aa25c: mov rdi, rsi
    rdi = v9949;

    // 0x1425aa25f: mov r15, qword ptr [rbp - 0x60]
    r15 = v7699;

    // 0x1425aa263: or rdi, r15
    rdi = t347;

    // 0x1425aa266: imul rdi, rax
    rdi = t348;

    // 0x1425aa27f: sub rax, rdi
    rax = t349;

    // 0x1425aa28c: add rdx, rax
    rdx = t350;

    // 0x1425aa28f: add rdi, qword ptr [rbp - 0x98]
    rdi = t351;

    // 0x1425aa296: imul rdx, r8
    rdx = t352;

    // 0x1425aa29a: add rdi, rdx
    rdi = t353;

    // 0x1425aa2a7: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3244;

    // 0x1425aa2ae: sub rdx, r9
    rdx = v10041;

    // 0x1425aa2b6: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3231;

    // 0x1425aa2bd: sbb r11, r10
    r11 = v10053;

    // 0x1425aa2c0: mov rax, qword ptr [rbp - 0x18]
    rax = v8825;

    // 0x1425aa2cb: add rdx, r11
    rdx = v10065;

    // 0x1425aa2ce: add rax, r9
    rax = v10039;

    // 0x1425aa2e3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3285;

    // 0x1425aa2ea: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6021;

    // 0x1425aa2f1: sub rdi, rdx
    rdi = t354;

    // 0x1425aa2f4: mov rax, rsi
    rax = v9949;

    // 0x1425aa2f7: imul rax, rdi
    rax = v10135;

    // 0x1425aa2fb: mov r9, qword ptr [rbp - 0x138]
    r9 = v6260;

    // 0x1425aa302: sub r9, rdx
    r9 = t355;

    // 0x1425aa305: add rdx, rax
    rdx = t356;

    // 0x1425aa308: sub r9, rax
    r9 = t357;

    // 0x1425aa30b: sub rdi, rax
    rdi = t358;

    // 0x1425aa30e: imul r9, r15
    r9 = t359;

    // 0x1425aa312: add rdx, r9
    rdx = t360;

    // 0x1425aa315: sub rdi, r9
    rdi = t361;

    // 0x1425aa318: imul rdi, r8
    rdi = t362;

    // 0x1425aa31c: add rdi, rdx
    rdi = t363;

    // 0x1425aa327: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3298;

    // 0x1425aa32b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4211;

    // 0x1425aa335: imul rsi, rdx
    rsi = v10230;

    // 0x1425aa349: sub rax, rdi
    rax = v10258;

    // 0x1425aa34c: imul rax, r15
    rax = t364;

    // 0x1425aa350: add rdi, rax
    rdi = v10268;

    // 0x1425aa353: sub rdx, rax
    rdx = t365;

    // 0x1425aa356: imul rdx, r8
    rdx = t366;

    // 0x1425aa35a: add rdx, rdi
    rdx = t367;

    // 0x1425aa365: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3311;

    // 0x1425aa36c: mov rax, rsi
    rax = v10311;

    // 0x1425aa36f: and rax, 0xffffffffffff0000
    rax = t368;

    // 0x1425aa37c: or rdx, rax
    rdx = t369;

    // 0x1425aa37f: sub rsi, rdx
    rsi = t370;

    // 0x1425aa382: or rcx, r8
    rcx = t371;

    // 0x1425aa385: or rcx, r15
    rcx = t372;

    // 0x1425aa388: or rcx, r14
    rcx = v10346;

    // 0x1425aa38b: imul rsi, rcx
    rsi = t373;

    // 0x1425aa38f: add rsi, rdx
    rsi = t374;

    // 0x1425aa39a: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3324;

    // 0x1425aa3a1: sub rdi, rbx
    rdi = t375;

    // 0x1425aa3a4: mov rax, qword ptr [rbp - 0x190]
    rax = v3740;

    // 0x1425aa3ab: sub rdi, rax
    rdi = t376;

    // 0x1425aa3b8: add rdi, rdx
    rdi = t377;

    // 0x1425aa3bb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8048;

    // 0x1425aa3c5: mov rax, r14
    rax = v9947;

    // 0x1425aa3cc: sub rdx, rax
    rdx = v10415;

    // 0x1425aa3cf: mov rsi, rdx
    rsi = v10429;

    // 0x1425aa3df: imul rdx, qword ptr [rbp - 0x20]
    rdx = v10441;

    // 0x1425aa3e4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7392;

    // 0x1425aa3e8: or rsi, r13
    rsi = v10453;

    // 0x1425aa3eb: or rsi, r8
    rsi = t378;

    // 0x1425aa3ee: or rsi, r15
    rsi = t379;

    // 0x1425aa3f1: mov r13, r15
    r13 = v9958;

    // 0x1425aa3f4: sub rdi, rax
    rdi = v10405;

    // 0x1425aa3f7: sub rdi, rdx
    rdi = t380;

    // 0x1425aa3fa: imul rdi, rsi
    rdi = t381;

    // 0x1425aa3fe: add rax, qword ptr [rbp - 0x1a0]
    rax = v3818;

    // 0x1425aa408: add rax, rdi
    rax = t382;

    // 0x1425aa41d: imul rax, qword ptr [rbp - 0x1c0]
    rax = t383;

    // 0x1425aa425: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5590;

    // 0x1425aa42c: or rdx, qword ptr [rbp - 0x168]
    rdx = t384;

    // 0x1425aa433: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5699;

    // 0x1425aa43a: or rsi, qword ptr [rbp - 0xd0]
    rsi = v10548;

    // 0x1425aa441: or rdx, r8
    rdx = t385;

    // 0x1425aa444: or rsi, rdx
    rsi = t386;

    // 0x1425aa447: imul rsi, qword ptr [rbp - 0x1d0]
    rsi = t387;

    // 0x1425aa44f: add rsi, rax
    rsi = t388;

    // 0x1425aa464: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x1425aa46b: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3337;

    // 0x1425aa472: sub rsi, rax
    rsi = t389;

    // 0x1425aa47f: add rdx, rsi
    rdx = t390;

    // 0x1425aa482: imul rdx, rcx
    rdx = t391;

    // 0x1425aa493: add rcx, rdx
    rcx = t392;

    // 0x1425aa4a0: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3363;

    // 0x1425aa4a7: sub rdx, rsi
    rdx = v10651;

    // 0x1425aa4af: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v3350;

    // 0x1425aa4b6: sbb r9, rdi
    r9 = v10663;

    // 0x1425aa4c1: mov r15, qword ptr [rbp - 0x18]
    r15 = v8825;

    // 0x1425aa4c5: mov rax, r15
    rax = v10684;

    // 0x1425aa4cf: add rdx, r9
    rdx = v10693;

    // 0x1425aa4d2: add rax, rsi
    rax = v10649;

    // 0x1425aa4ea: mov r10, qword ptr [rbp - 0x78]
    r10 = v3257;

    // 0x1425aa4ee: and rcx, r10
    rcx = t393;

    // 0x1425aa4f1: add rcx, rcx
    rcx = t394;

    // 0x1425aa4fe: add rsi, r10
    rsi = t395;

    // 0x1425aa501: mov rdi, rsi
    rdi = v10753;

    // 0x1425aa504: sub rsi, rcx
    rsi = t396;

    // 0x1425aa507: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v2828;

    // 0x1425aa50e: mov r11, qword ptr [rbp - 0x188]
    r11 = v4569;

    // 0x1425aa515: sub r9, r11
    r9 = t397;

    // 0x1425aa51c: mov rcx, r10
    rcx = v10734;

    // 0x1425aa529: and rcx, rbx
    rcx = t398;

    // 0x1425aa52c: and rdi, rbx
    rdi = t399;

    // 0x1425aa52f: mov rdx, r10
    rdx = v10734;

    // 0x1425aa532: shr rdx, 0x2a
    rdx = t400;

    // 0x1425aa536: shr r10, 0x29
    r10 = t401;

    // 0x1425aa53a: and r10d, 0x29228b
    r10 = t402;

    // 0x1425aa544: adc edx, 0
    rdx = t403;

    // 0x1425aa547: and rsi, rbx
    rsi = t404;

    // 0x1425aa54d: sbb edx, r10d
    rdx = t405;

    // 0x1425aa559: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2965;

    // 0x1425aa560: mov edi, r14d
    rdi = t406;

    // 0x1425aa563: shl edi, cl
    rdi = t407;

    // 0x1425aa565: xor edi, r14d
    rdi = t408;

    // 0x1425aa571: mov ebx, edi
    rbx = t408;

    // 0x1425aa573: shr ebx, cl
    rbx = t409;

    // 0x1425aa57d: xor ebx, edi
    rbx = t410;

    // 0x1425aa57f: add edx, 0x149145
    rdx = t411;

    // 0x1425aa585: shl rdx, 0x2a
    rdx = t412;

    // 0x1425aa592: mov edi, ebx
    rdi = t410;

    // 0x1425aa594: shl edi, cl
    rdi = t413;

    // 0x1425aa596: or rdx, rsi
    rdx = t414;

    // 0x1425aa599: add r9, r11
    r9 = v10773;

    // 0x1425aa59c: xor edi, ebx
    rdi = t415;

    // 0x1425aa59e: mov eax, edi
    rax = t415;

    // 0x1425aa5a0: shr eax, 0x1e
    rax = t416;

    // 0x1425aa5a3: mov rcx, r8
    rcx = v10596;

    // 0x1425aa5ac: shl edi, cl
    rdi = t417;

    // 0x1425aa5ae: or edi, eax
    rdi = t418;

    // 0x1425aa5ba: imul rax, rdi
    rax = t419;

    // 0x1425aa5be: mov rsi, r9
    rsi = v11004;

    // 0x1425aa5c1: mov r9, qword ptr [rbp - 0x70]
    r9 = v3270;

    // 0x1425aa5d6: imul rcx, rdx
    rcx = t420;

    // 0x1425aa5da: sub rdx, rsi
    rdx = t421;

    // 0x1425aa5dd: mov r10, qword ptr [rbp - 0x20]
    r10 = v6967;

    // 0x1425aa5e1: imul rdx, r10
    rdx = v11095;

    // 0x1425aa5e5: sub rcx, rsi
    rcx = t422;

    // 0x1425aa5e8: sub rcx, rdx
    rcx = t423;

    // 0x1425aa5eb: mov r11, qword ptr [rbp - 0x38]
    r11 = v7270;

    // 0x1425aa5f3: sub rax, rsi
    rax = t424;

    // 0x1425aa5f6: sub rax, rdx
    rax = t425;

    // 0x1425aa5f9: sub rax, rcx
    rax = v11139;

    // 0x1425aa5fc: mov r8, qword ptr [rbp - 0x28]
    r8 = v7392;

    // 0x1425aa600: imul rax, r8
    rax = v11147;

    // 0x1425aa604: sub r14, rsi
    r14 = t426;

    // 0x1425aa607: mov rdi, rsi
    rdi = v11069;

    // 0x1425aa60a: sub r14, rdx
    r14 = t427;

    // 0x1425aa60d: sub r14, rcx
    r14 = v11171;

    // 0x1425aa610: sub r14, rax
    r14 = t428;

    // 0x1425aa613: imul r14, r13
    r14 = t429;

    // 0x1425aa617: mov rsi, r9
    rsi = v11081;

    // 0x1425aa61a: sub rsi, rdx
    rsi = t430;

    // 0x1425aa61d: sub rsi, rcx
    rsi = v11201;

    // 0x1425aa620: sub rsi, rax
    rsi = t431;

    // 0x1425aa623: sub rsi, r14
    rsi = t432;

    // 0x1425aa626: mov r9, rsi
    r9 = v11225;

    // 0x1425aa633: add rsi, r9
    rsi = t433;

    // 0x1425aa636: imul rsi, qword ptr [rbp - 0x30]
    rsi = t434;

    // 0x1425aa63b: add rdx, rdi
    rdx = t435;

    // 0x1425aa63e: add rdx, rcx
    rdx = v11249;

    // 0x1425aa641: add rdx, rax
    rdx = t436;

    // 0x1425aa644: add rdx, r14
    rdx = t437;

    // 0x1425aa647: add rdx, rsi
    rdx = t438;

    // 0x1425aa65c: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3389;

    // 0x1425aa663: sub rdx, rcx
    rdx = v11304;

    // 0x1425aa66b: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3376;

    // 0x1425aa672: sbb rax, rsi
    rax = v11316;

    // 0x1425aa679: mov rdi, rax
    rdi = v11326;

    // 0x1425aa67c: mov rax, r15
    rax = v10684;

    // 0x1425aa682: add rdx, rdi
    rdx = v11330;

    // 0x1425aa685: add rax, rcx
    rax = v11302;

    // 0x1425aa69b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6699;

    // 0x1425aa6a2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7206;

    // 0x1425aa6bd: add rax, rcx
    rax = v11385;

    // 0x1425aa6cd: imul rcx, r8
    rcx = v11421;

    // 0x1425aa6d1: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7351;

    // 0x1425aa6d8: sub rdx, rax
    rdx = t439;

    // 0x1425aa6db: sub rdx, rcx
    rdx = t440;

    // 0x1425aa6de: mov rsi, rdx
    rsi = v11443;

    // 0x1425aa6eb: add rdx, rsi
    rdx = t441;

    // 0x1425aa705: imul rdx, r13
    rdx = t442;

    // 0x1425aa709: add rcx, rdx
    rcx = t443;

    // 0x1425aa71e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6864;

    // 0x1425aa73e: add rcx, rdx
    rcx = v11526;

    // 0x1425aa741: imul rcx, r10
    rcx = v11528;

    // 0x1425aa759: sub rdx, rsi
    rdx = v11540;

    // 0x1425aa770: imul rdi, r8
    rdi = v11580;

    // 0x1425aa784: imul r8, r13
    r8 = t444;

    // 0x1425aa788: sub rdx, r8
    rdx = t445;

    // 0x1425aa795: add r9, rdx
    r9 = t446;

    // 0x1425aa798: imul r9, qword ptr [rbp - 0xa8]
    r9 = v11624;

    // 0x1425aa7a0: sub rdx, r9
    rdx = t447;

    // 0x1425aa7ad: add r10, rdx
    r10 = t448;

    // 0x1425aa7b0: imul r10, qword ptr [rbp - 0xb0]
    r10 = t449;

    // 0x1425aa7b8: add rax, qword ptr [rbp - 0xc0]
    rax = v3272;

    // 0x1425aa7c2: add rax, rsi
    rax = v11666;

    // 0x1425aa7c8: add rax, r8
    rax = t450;

    // 0x1425aa7cb: add rax, r9
    rax = t451;

    // 0x1425aa7ce: add rax, r10
    rax = t452;

    // 0x1425aa7db: add rcx, rax
    rcx = t453;

    // 0x1425aa7de: add rcx, qword ptr [rbp - 0x48]
    rcx = t454;

    // 0x1425aa7e9: pop rbp
    rbp = v2057;

    // 0x1403c27e4: mov rsp, r12
    rsp = v9740;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9755;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9874;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10029;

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
    r9 = v10207;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10292;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10364;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10514;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10575;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10639;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11281;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002569f: mov rsi, rdx
    rsi = v11814;

    // 0x1400256a2: mov rax, rcx
    rax = v11758;

    // 0x1400256a5: movabs rdx, 0x93ac86566e213664
    rdx = 0x93ac86566e213664;

    // 0x1400256af: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1400256b9: mov r10, rcx
    r10 = v11758;

    // 0x1400256bc: imul r10, r9
    r10 = t455;

    // 0x1400256c0: mov rbx, r10
    rbx = v11902;

    // 0x1400256c3: shr rbx, 0x20
    rbx = t456;

    // 0x1400256c7: mov rcx, r10
    rcx = v11902;

    // 0x1400256ca: shr rcx, 0x3c
    rcx = t457;

    // 0x1400256ce: shr rbx, cl
    rbx = t458;

    // 0x1400256d1: xor rbx, r10
    rbx = t459;

    // 0x1400256d4: imul rbx, r9
    rbx = t460;

    // 0x1400256d8: xor rbx, rax
    rbx = t461;

    // 0x1400256de: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400256f1: imul rcx, rbx
    rcx = t462;

    // 0x1400256ff: xor rdi, rax
    rdi = t463;

    // 0x140025702: xor rdi, rcx
    rdi = t464;

    // 0x140025705: imul rbx, rdx
    rbx = t465;

    // 0x140025710: sub rax, rbx
    rax = t466;

    // 0x140025713: mov rcx, rdi
    rcx = v11977;

    // 0x140025716: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t467;
    *(uint8_t*)0x7fff001fee4e = t468;
    *(uint8_t*)0x7fff001fee4d = t469;
    *(uint8_t*)0x7fff001fee4c = t470;
    *(uint8_t*)0x7fff001fee4b = t471;
    *(uint8_t*)0x7fff001fee4a = t472;
    *(uint8_t*)0x7fff001fee49 = t473;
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
    *(uint8_t*)0x7fff001fee77 = t474;
    *(uint8_t*)0x7fff001fee76 = t475;
    *(uint8_t*)0x7fff001fee75 = t476;
    *(uint8_t*)0x7fff001fee74 = t477;
    *(uint8_t*)0x7fff001fee73 = t478;
    *(uint8_t*)0x7fff001fee72 = t479;
    *(uint8_t*)0x7fff001fee71 = t480;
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
    *(uint8_t*)0x7fff001fee97 = t481;
    *(uint8_t*)0x7fff001fee96 = t482;
    *(uint8_t*)0x7fff001fee95 = t483;
    *(uint8_t*)0x7fff001fee94 = t484;
    *(uint8_t*)0x7fff001fee93 = t485;
    *(uint8_t*)0x7fff001fee92 = t486;
    *(uint8_t*)0x7fff001fee91 = t487;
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
    *(uint8_t*)0x7fff001feecf = t488;
    *(uint8_t*)0x7fff001feece = t489;
    *(uint8_t*)0x7fff001feecd = t490;
    *(uint8_t*)0x7fff001feecc = t491;
    *(uint8_t*)0x7fff001feecb = t492;
    *(uint8_t*)0x7fff001feeca = t493;
    *(uint8_t*)0x7fff001feec9 = t494;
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
    *(uint8_t*)0x7fff001fee27 = t495;
    *(uint8_t*)0x7fff001fee26 = t496;
    *(uint8_t*)0x7fff001fee25 = t497;
    *(uint8_t*)0x7fff001fee24 = t498;
    *(uint8_t*)0x7fff001fee23 = t499;
    *(uint8_t*)0x7fff001fee22 = t500;
    *(uint8_t*)0x7fff001fee21 = t501;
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
    *(uint8_t*)0x7fff001fef2f = t502;
    *(uint8_t*)0x7fff001fef2e = t503;
    *(uint8_t*)0x7fff001fef2d = t504;
    *(uint8_t*)0x7fff001fef2c = t505;
    *(uint8_t*)0x7fff001fef2b = t506;
    *(uint8_t*)0x7fff001fef2a = t507;
    *(uint8_t*)0x7fff001fef29 = t508;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t509;
    *(uint8_t*)0x7fff001fef3e = t510;
    *(uint8_t*)0x7fff001fef3d = t511;
    *(uint8_t*)0x7fff001fef3c = t512;
    *(uint8_t*)0x7fff001fef3b = t513;
    *(uint8_t*)0x7fff001fef3a = t514;
    *(uint8_t*)0x7fff001fef39 = t515;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t516;
    *(uint8_t*)0x7fff001fef46 = t517;
    *(uint8_t*)0x7fff001fef45 = t518;
    *(uint8_t*)0x7fff001fef44 = t519;
    *(uint8_t*)0x7fff001fef43 = t520;
    *(uint8_t*)0x7fff001fef42 = t521;
    *(uint8_t*)0x7fff001fef41 = t522;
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
    *(uint8_t*)0x7fff001fef67 = t523;
    *(uint8_t*)0x7fff001fef66 = t524;
    *(uint8_t*)0x7fff001fef65 = t525;
    *(uint8_t*)0x7fff001fef64 = t526;
    *(uint8_t*)0x7fff001fef63 = t527;
    *(uint8_t*)0x7fff001fef62 = t528;
    *(uint8_t*)0x7fff001fef61 = t529;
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
    *(uint8_t*)0x7fff001fef97 = t530;
    *(uint8_t*)0x7fff001fef96 = t531;
    *(uint8_t*)0x7fff001fef95 = t532;
    *(uint8_t*)0x7fff001fef94 = t533;
    *(uint8_t*)0x7fff001fef93 = t534;
    *(uint8_t*)0x7fff001fef92 = t535;
    *(uint8_t*)0x7fff001fef91 = t536;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t537;
    *(uint8_t*)0x7fff001fef9e = t538;
    *(uint8_t*)0x7fff001fef9d = t539;
    *(uint8_t*)0x7fff001fef9c = t540;
    *(uint8_t*)0x7fff001fef9b = t541;
    *(uint8_t*)0x7fff001fef9a = t542;
    *(uint8_t*)0x7fff001fef99 = t543;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t544;
    *(uint8_t*)0x7fff001fefb6 = t545;
    *(uint8_t*)0x7fff001fefb5 = t546;
    *(uint8_t*)0x7fff001fefb4 = t547;
    *(uint8_t*)0x7fff001fefb3 = t548;
    *(uint8_t*)0x7fff001fefb2 = t549;
    *(uint8_t*)0x7fff001fefb1 = t550;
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

    // 0x14044ecab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014630d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014631e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425a8c61: push rbp
    *(uint8_t*)0x7fff001fee37 = t523;
    *(uint8_t*)0x7fff001fee36 = t524;
    *(uint8_t*)0x7fff001fee35 = t525;
    *(uint8_t*)0x7fff001fee34 = t526;
    *(uint8_t*)0x7fff001fee33 = t527;
    *(uint8_t*)0x7fff001fee32 = t528;
    *(uint8_t*)0x7fff001fee31 = t529;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425a8c71: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t551;
    *(uint8_t*)0x7fff001fee06 = t552;
    *(uint8_t*)0x7fff001fee05 = t553;
    *(uint8_t*)0x7fff001fee04 = t554;
    *(uint8_t*)0x7fff001fee03 = t555;
    *(uint8_t*)0x7fff001fee02 = t556;
    *(uint8_t*)0x7fff001fee01 = t557;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1425a8c8f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xce53c870b466f9fe;

    // 0x1425a8c9e: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t558;
    *(uint8_t*)0x7fff001fec4e = t559;
    *(uint8_t*)0x7fff001fec4d = t560;
    *(uint8_t*)0x7fff001fec4c = t561;
    *(uint8_t*)0x7fff001fec4b = t562;
    *(uint8_t*)0x7fff001fec4a = t563;
    *(uint8_t*)0x7fff001fec49 = t564;
    *(uint64_t*)0x7fff001fec48 = v2828;

    // 0x1425a8cca: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v2845;

    // 0x1425a8ce6: xor eax, edx
    *(bytes<0>*)<sym> = t572;

    // 0x1425a8ce8: imul esi, eax
    *(bytes<0>*)<sym> = t573;

    // 0x1425a8d10: xor edi, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x1425a8d21: imul eax, edi
    *(bytes<0>*)<sym> = t575;

    // 0x1425a8d24: xor eax, esi
    *(bytes<0>*)<sym> = t576;

    // 0x1425a8d2e: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t577;
    *(uint8_t*)0x7fff001fed6e = t578;
    *(uint8_t*)0x7fff001fed6d = t579;
    *(uint8_t*)0x7fff001fed6c = t580;
    *(uint8_t*)0x7fff001fed6b = t581;
    *(uint8_t*)0x7fff001fed6a = t582;
    *(uint8_t*)0x7fff001fed69 = t583;
    *(uint64_t*)0x7fff001fed68 = v2965;

    // 0x1425a8d35: mov esi, r8d
    *(bytes<0>*)<sym> = t584;

    // 0x1425a8d38: shl esi, cl
    *(bytes<0>*)<sym> = t585;

    // 0x1425a8d3e: xor esi, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x1425a8d43: mov ecx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x1425a8d45: shr edi, cl
    *(bytes<0>*)<sym> = t588;

    // 0x1425a8d4a: xor edi, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1425a8d4c: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t590;
    *(uint8_t*)0x7fff001fec76 = t591;
    *(uint8_t*)0x7fff001fec75 = t592;
    *(uint8_t*)0x7fff001fec74 = t593;
    *(uint8_t*)0x7fff001fec73 = t594;
    *(uint8_t*)0x7fff001fec72 = t595;
    *(uint8_t*)0x7fff001fec71 = t596;
    *(uint64_t*)0x7fff001fec70 = v3066;

    // 0x1425a8d93: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t597;
    *(uint8_t*)0x7fff001fec66 = t598;
    *(uint8_t*)0x7fff001fec65 = t599;
    *(uint8_t*)0x7fff001fec64 = t600;
    *(uint8_t*)0x7fff001fec63 = t601;
    *(uint8_t*)0x7fff001fec62 = t602;
    *(uint8_t*)0x7fff001fec61 = t603;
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
    *(uint8_t*)0x7fff001fedaf = t604;
    *(uint8_t*)0x7fff001fedae = t605;
    *(uint8_t*)0x7fff001fedad = t606;
    *(uint8_t*)0x7fff001fedac = t607;
    *(uint8_t*)0x7fff001fedab = t608;
    *(uint8_t*)0x7fff001fedaa = t609;
    *(uint8_t*)0x7fff001feda9 = t610;
    *(uint64_t*)0x7fff001feda8 = v3205;

    // 0x1425a8dd8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t611;
    *(uint8_t*)0x7fff001fedee = t612;
    *(uint8_t*)0x7fff001feded = t613;
    *(uint8_t*)0x7fff001fedec = t614;
    *(uint8_t*)0x7fff001fedeb = t615;
    *(uint8_t*)0x7fff001fedea = t616;
    *(uint8_t*)0x7fff001fede9 = t617;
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
    *(uint8_t*)0x7fff001fedbf = t618;
    *(uint8_t*)0x7fff001fedbe = t619;
    *(uint8_t*)0x7fff001fedbd = t620;
    *(uint8_t*)0x7fff001fedbc = t621;
    *(uint8_t*)0x7fff001fedbb = t622;
    *(uint8_t*)0x7fff001fedba = t623;
    *(uint8_t*)0x7fff001fedb9 = t624;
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
    *(uint8_t*)0x7fff001fed5f = t625;
    *(uint8_t*)0x7fff001fed5e = t626;
    *(uint8_t*)0x7fff001fed5d = t627;
    *(uint8_t*)0x7fff001fed5c = t628;
    *(uint8_t*)0x7fff001fed5b = t629;
    *(uint8_t*)0x7fff001fed5a = t630;
    *(uint8_t*)0x7fff001fed59 = t631;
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
    *(uint8_t*)0x7fff001fec87 = t632;
    *(uint8_t*)0x7fff001fec86 = t633;
    *(uint8_t*)0x7fff001fec85 = t634;
    *(uint8_t*)0x7fff001fec84 = t635;
    *(uint8_t*)0x7fff001fec83 = t636;
    *(uint8_t*)0x7fff001fec82 = t637;
    *(uint8_t*)0x7fff001fec81 = t638;
    *(uint64_t*)0x7fff001fec80 = v3311;

    // 0x1425a8e49: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t639;
    *(uint8_t*)0x7fff001fec7e = t640;
    *(uint8_t*)0x7fff001fec7d = t641;
    *(uint8_t*)0x7fff001fec7c = t642;
    *(uint8_t*)0x7fff001fec7b = t643;
    *(uint8_t*)0x7fff001fec7a = t644;
    *(uint8_t*)0x7fff001fec79 = t645;
    *(uint64_t*)0x7fff001fec78 = v3324;

    // 0x1425a8e58: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t646;
    *(uint8_t*)0x7fff001fec6e = t647;
    *(uint8_t*)0x7fff001fec6d = t648;
    *(uint8_t*)0x7fff001fec6c = t649;
    *(uint8_t*)0x7fff001fec6b = t650;
    *(uint8_t*)0x7fff001fec6a = t651;
    *(uint8_t*)0x7fff001fec69 = t652;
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
    *(uint8_t*)0x7fff001feca7 = 0x64;
    *(uint8_t*)0x7fff001feca6 = 0x10;
    *(uint8_t*)0x7fff001feca5 = 0x7;
    *(uint8_t*)0x7fff001feca4 = 0x2b;
    *(uint8_t*)0x7fff001feca3 = 0xc3;
    *(uint8_t*)0x7fff001feca2 = 0x99;
    *(uint8_t*)0x7fff001feca1 = 0x8d;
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
    *(uint8_t*)0x7fff001fec97 = 0xc9;
    *(uint8_t*)0x7fff001fec96 = 0x51;
    *(uint8_t*)0x7fff001fec95 = 0x3f;
    *(uint8_t*)0x7fff001fec94 = 0x5e;
    *(uint8_t*)0x7fff001fec93 = 0x5a;
    *(uint8_t*)0x7fff001fec92 = 0xf9;
    *(uint8_t*)0x7fff001fec91 = 0x2c;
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
    *(uint8_t*)0x7fff001feda3 = 0xad;
    *(uint8_t*)0x7fff001feda2 = 0xe1;
    *(uint8_t*)0x7fff001feda1 = 0xa3;
    *(uint8_t*)0x7fff001feda0 = 0xf6;
    *(uint32_t*)0x7fff001feda0 = 0xade1a3f6;

    // 0x1425a90ac: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3160;

    // 0x1425a90bd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb7ed2050db6fd83d;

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
    *(bytes<0>*)<sym> = 0xb7ed2050db6fd83e;

    // 0x1425a90df: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4057;

    // 0x1425a9114: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8499550c4ea50328;

    // 0x1425a9117: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0xbb;
    *(uint8_t*)0x7fff001fedf5 = 0xee;
    *(uint8_t*)0x7fff001fedf4 = 0xc8;
    *(uint8_t*)0x7fff001fedf3 = 0x52;
    *(uint8_t*)0x7fff001fedf2 = 0x1e;
    *(uint8_t*)0x7fff001fedf1 = 0x70;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1425a911f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4137;

    // 0x1425a912d: mov word ptr [rax + rcx], r10w
    *(uint16_t*)0x7fff001fec20 = 0xa3f6;

    // 0x1425a9177: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x418;

    // 0x1425a91a1: mov r10d, edi
    *(bytes<0>*)<sym> = t653;

    // 0x1425a91a4: and r10d, 0x7ffffffc
    *(bytes<0>*)<sym> = t654;

    // 0x1425a91ae: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t655;

    // 0x1425a91b7: and r9d, esi
    *(bytes<0>*)<sym> = t656;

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
    *(uint8_t*)0x7fff001fed79 = 0xa3;
    *(uint64_t*)0x7fff001fed78 = v4211;

    // 0x1425a91d6: mov edx, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x1425a91d9: and edx, esi
    *(bytes<0>*)<sym> = t658;

    // 0x1425a91de: cmp r10d, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x1425a91e5: add r12d, r11d
    *(bytes<0>*)<sym> = t660;

    // 0x1425a91e8: lea r10d, [r12 + r8]
    *(bytes<0>*)<sym> = t661;

    // 0x1425a91f6: and ecx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x1425a9206: cmp edx, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x1425a920b: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t664;

    // 0x1425a921e: movzx eax, r11b
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x1425a92a6: lea r12d, [r14 + rdi]
    *(bytes<0>*)<sym> = t667;

    // 0x1425a92aa: and r12d, esi
    *(bytes<0>*)<sym> = t668;

    // 0x1425a92ba: cmp eax, r12d
    *(bytes<0>*)<sym> = t669;

    // 0x1425a92c1: add r8d, edi
    *(bytes<0>*)<sym> = t670;

    // 0x1425a92c7: and esi, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x1425a92d7: cmp edx, esi
    *(bytes<0>*)<sym> = t672;

    // 0x1425a92dc: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t673;

    // 0x1425a92f2: movzx eax, dil
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x1425a92fd: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t676;
    *(uint8_t*)0x7fff001fed06 = t677;
    *(uint8_t*)0x7fff001fed05 = t678;
    *(uint8_t*)0x7fff001fed04 = t679;
    *(uint8_t*)0x7fff001fed03 = t680;
    *(uint8_t*)0x7fff001fed02 = t681;
    *(uint8_t*)0x7fff001fed01 = t682;
    *(uint64_t*)0x7fff001fed00 = v4803;

    // 0x1425a9312: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t683;
    *(uint8_t*)0x7fff001fed0e = t684;
    *(uint8_t*)0x7fff001fed0d = t685;
    *(uint8_t*)0x7fff001fed0c = t686;
    *(uint8_t*)0x7fff001fed0b = t687;
    *(uint8_t*)0x7fff001fed0a = t688;
    *(uint8_t*)0x7fff001fed09 = t689;
    *(uint64_t*)0x7fff001fed08 = v4831;

    // 0x1425a9325: and ecx, eax
    *(bytes<0>*)<sym> = t690;

    // 0x1425a9327: lea r14d, [r15 + rax]
    *(bytes<0>*)<sym> = t691;

    // 0x1425a9331: sub r14d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x1425a9334: sub r14d, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x1425a9342: and eax, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x1425a9345: and r14d, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x1425a934b: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0xa3;
    *(uint64_t*)0x7fff001feca8 = v4569;

    // 0x1425a935c: mov r15d, edi
    *(bytes<0>*)<sym> = t696;

    // 0x1425a9362: shr r15d, 0xf
    *(bytes<0>*)<sym> = t697;

    // 0x1425a9366: add r13d, r15d
    *(bytes<0>*)<sym> = t698;

    // 0x1425a936c: shr r11d, 0xe
    *(bytes<0>*)<sym> = t699;

    // 0x1425a9372: cmp dx, ax
    *(bytes<0>*)<sym> = t700;

    // 0x1425a937c: cmp r14w, ax
    *(bytes<0>*)<sym> = t701;

    // 0x1425a9384: add r13d, edi
    *(bytes<0>*)<sym> = t702;

    // 0x1425a938a: and edx, r9d
    *(bytes<0>*)<sym> = t703;

    // 0x1425a938d: sub r13d, r11d
    *(bytes<0>*)<sym> = t704;

    // 0x1425a9390: sub r13d, r10d
    *(bytes<0>*)<sym> = t705;

    // 0x1425a9393: and r9d, r13d
    *(bytes<0>*)<sym> = t706;

    // 0x1425a9396: shl r13d, 0xf
    *(bytes<0>*)<sym> = t707;

    // 0x1425a939a: or r13d, r14d
    *(bytes<0>*)<sym> = t708;

    // 0x1425a939d: mov dword ptr [rbp - 0x58], r13d
    *(uint8_t*)0x7fff001feddb = t709;
    *(uint8_t*)0x7fff001fedda = t710;
    *(uint8_t*)0x7fff001fedd9 = t711;
    *(uint32_t*)0x7fff001fedd8 = v5060;

    // 0x1425a93a8: mov r14d, r8d
    *(bytes<0>*)<sym> = t712;

    // 0x1425a93ab: shr r14d, 0x1e
    *(bytes<0>*)<sym> = t713;

    // 0x1425a93af: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t714;

    // 0x1425a93b2: cmp r12w, dx
    *(bytes<0>*)<sym> = t715;

    // 0x1425a93b9: add r15d, edi
    *(bytes<0>*)<sym> = t716;

    // 0x1425a93bc: test r15d, 0x7fff
    *(bytes<0>*)<sym> = t717;

    // 0x1425a93cd: cmp r9w, dx
    *(bytes<0>*)<sym> = t718;

    // 0x1425a93d4: add r11d, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x1425a93d7: neg r11d
    *(bytes<0>*)<sym> = t720;

    // 0x1425a93da: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t721;

    // 0x1425a93f6: movzx eax, r14b
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x1425a93fa: shl eax, 0x1e
    *(bytes<0>*)<sym> = t724;

    // 0x1425a9400: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t725;

    // 0x1425a9406: or ecx, eax
    *(bytes<0>*)<sym> = t726;

    // 0x1425a9408: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t727;
    *(uint8_t*)0x7fff001fedda = t728;
    *(uint8_t*)0x7fff001fedd9 = t729;
    *(uint32_t*)0x7fff001fedd8 = v5250;

    // 0x1425a941b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5271;

    // 0x1425a94dd: cmp rsi, rax
    *(bytes<0>*)<sym> = t730;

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
    *(uint8_t*)0x7fff001fee2c = t731;
    *(uint8_t*)0x7fff001fee2c = t731;

    // 0x1425a9530: cmp rsi, rdx
    *(bytes<0>*)<sym> = t732;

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
    *(uint8_t*)0x7fff001fee2b = t733;
    *(uint8_t*)0x7fff001fee2b = t733;

    // 0x1425a956c: mov eax, ebx
    *(bytes<0>*)<sym> = t734;

    // 0x1425a9582: cmp rsi, rcx
    *(bytes<0>*)<sym> = t735;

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
    *(uint8_t*)0x7fff001feda4 = t736;
    *(uint32_t*)0x7fff001feda4 = t737;

    // 0x1425a95ae: movzx eax, al
    *(bytes<0>*)<sym> = t738;
    *(bytes<0>*)<sym> = t739;

    // 0x1425a95b1: and eax, ebx
    *(bytes<0>*)<sym> = t740;

    // 0x1425a95ba: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t741;
    *(uint8_t*)0x7fff001fedd6 = t742;
    *(uint8_t*)0x7fff001fedd5 = t743;
    *(uint8_t*)0x7fff001fedd4 = t744;
    *(uint8_t*)0x7fff001fedd3 = t745;
    *(uint8_t*)0x7fff001fedd2 = t746;
    *(uint8_t*)0x7fff001fedd1 = t747;
    *(uint64_t*)0x7fff001fedd0 = v5754;

    // 0x1425a95e0: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t748;
    *(uint8_t*)0x7fff001fed16 = t749;
    *(uint8_t*)0x7fff001fed15 = t750;
    *(uint8_t*)0x7fff001fed14 = t751;
    *(uint8_t*)0x7fff001fed13 = t752;
    *(uint8_t*)0x7fff001fed12 = t753;
    *(uint8_t*)0x7fff001fed11 = t754;
    *(uint64_t*)0x7fff001fed10 = v5836;

    // 0x1425a95eb: mov edx, edi
    *(bytes<0>*)<sym> = t755;

    // 0x1425a95ed: and edx, 0xc1191b38
    *(bytes<0>*)<sym> = t756;

    // 0x1425a9628: and esi, 0x39b58ba
    *(bytes<0>*)<sym> = t757;

    // 0x1425a9630: cmp rcx, rax
    *(bytes<0>*)<sym> = t758;

    // 0x1425a9636: or ebx, esi
    *(bytes<0>*)<sym> = t759;

    // 0x1425a9638: cmp rax, rdx
    *(bytes<0>*)<sym> = t760;

    // 0x1425a963b: adc r9d, 0
    *(bytes<0>*)<sym> = t761;

    // 0x1425a963f: sub r9d, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x1425a9642: add r9d, 0x21cdac5d
    *(bytes<0>*)<sym> = t763;

    // 0x1425a96f9: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t764;
    *(uint8_t*)0x7fff001fed26 = t765;
    *(uint8_t*)0x7fff001fed25 = t766;
    *(uint8_t*)0x7fff001fed24 = t767;
    *(uint8_t*)0x7fff001fed23 = t768;
    *(uint8_t*)0x7fff001fed22 = t769;
    *(uint8_t*)0x7fff001fed21 = t770;
    *(uint64_t*)0x7fff001fed20 = v6195;

    // 0x1425a9746: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t771;
    *(uint8_t*)0x7fff001fecfe = t772;
    *(uint8_t*)0x7fff001fecfd = t773;
    *(uint8_t*)0x7fff001fecfc = t774;
    *(uint8_t*)0x7fff001fecfb = t775;
    *(uint8_t*)0x7fff001fecfa = t776;
    *(uint8_t*)0x7fff001fecf9 = t777;
    *(uint64_t*)0x7fff001fecf8 = v6260;

    // 0x1425a97b2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t778;
    *(uint8_t*)0x7fff001fed2e = t779;
    *(uint8_t*)0x7fff001fed2d = t780;
    *(uint8_t*)0x7fff001fed2c = t781;
    *(uint8_t*)0x7fff001fed2b = t782;
    *(uint8_t*)0x7fff001fed2a = t783;
    *(uint8_t*)0x7fff001fed29 = t784;
    *(uint64_t*)0x7fff001fed28 = v6386;

    // 0x1425a98ab: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t785;
    *(uint8_t*)0x7fff001fed1e = t786;
    *(uint8_t*)0x7fff001fed1d = t787;
    *(uint8_t*)0x7fff001fed1c = t788;
    *(uint8_t*)0x7fff001fed1b = t789;
    *(uint8_t*)0x7fff001fed1a = t790;
    *(uint8_t*)0x7fff001fed19 = t791;
    *(uint64_t*)0x7fff001fed18 = v6021;

    // 0x1425a98bc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t792;
    *(uint8_t*)0x7fff001fed36 = t793;
    *(uint8_t*)0x7fff001fed35 = t794;
    *(uint8_t*)0x7fff001fed34 = t795;
    *(uint8_t*)0x7fff001fed33 = t796;
    *(uint8_t*)0x7fff001fed32 = t797;
    *(uint8_t*)0x7fff001fed31 = t798;
    *(uint64_t*)0x7fff001fed30 = v6680;

    // 0x1425a98c6: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x67;
    *(uint8_t*)0x7fff001fece6 = 0x46;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0xb4;
    *(uint8_t*)0x7fff001fece3 = 0x69;
    *(uint8_t*)0x7fff001fece2 = 0xf7;
    *(uint8_t*)0x7fff001fece1 = 0x59;
    *(uint64_t*)0x7fff001fece0 = v6699;

    // 0x1425a991e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe28cde0ef3a96dff;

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
    *(uint8_t*)0x7fff001fecf7 = t799;
    *(uint8_t*)0x7fff001fecf6 = t800;
    *(uint8_t*)0x7fff001fecf5 = t801;
    *(uint8_t*)0x7fff001fecf4 = t802;
    *(uint8_t*)0x7fff001fecf3 = t803;
    *(uint8_t*)0x7fff001fecf2 = t804;
    *(uint8_t*)0x7fff001fecf1 = t805;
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

    // 0x1425a9c0d: and ecx, r8d
    *(bytes<0>*)<sym> = t806;

    // 0x1425a9c10: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t807;
    *(uint8_t*)0x7fff001fedd6 = t808;
    *(uint8_t*)0x7fff001fedd5 = t809;
    *(uint8_t*)0x7fff001fedd4 = t810;
    *(uint8_t*)0x7fff001fedd3 = t811;
    *(uint8_t*)0x7fff001fedd2 = t812;
    *(uint8_t*)0x7fff001fedd1 = t813;
    *(uint64_t*)0x7fff001fedd0 = v7699;

    // 0x1425a9c3c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7754;

    // 0x1425a9ca3: and r11d, r12d
    *(bytes<0>*)<sym> = t814;

    // 0x1425a9caa: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t815;
    *(uint8_t*)0x7fff001fed86 = t816;
    *(uint8_t*)0x7fff001fed85 = t817;
    *(uint8_t*)0x7fff001fed84 = t818;
    *(uint8_t*)0x7fff001fed83 = t819;
    *(uint8_t*)0x7fff001fed82 = t820;
    *(uint8_t*)0x7fff001fed81 = t821;
    *(uint64_t*)0x7fff001fed80 = v7904;

    // 0x1425a9cc7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xdb;
    *(uint8_t*)0x7fff001fed46 = 0x8b;
    *(uint8_t*)0x7fff001fed45 = 0x9;
    *(uint8_t*)0x7fff001fed44 = 0x4;
    *(uint8_t*)0x7fff001fed43 = 0xf5;
    *(uint8_t*)0x7fff001fed42 = 0xb0;
    *(uint8_t*)0x7fff001fed41 = 0xc8;
    *(uint64_t*)0x7fff001fed40 = v7945;

    // 0x1425a9ce2: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xb6;
    *(uint8_t*)0x7fff001fed9e = 0x67;
    *(uint8_t*)0x7fff001fed9d = 0x3f;
    *(uint8_t*)0x7fff001fed9c = 0x20;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0xe7;
    *(uint8_t*)0x7fff001fed99 = 0xa6;
    *(uint64_t*)0x7fff001fed98 = v7975;

    // 0x1425a9cfc: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t822;
    *(uint8_t*)0x7fff001fedee = t823;
    *(uint8_t*)0x7fff001feded = t824;
    *(uint8_t*)0x7fff001fedec = t825;
    *(uint8_t*)0x7fff001fedeb = t826;
    *(uint8_t*)0x7fff001fedea = t827;
    *(uint8_t*)0x7fff001fede9 = t828;
    *(uint64_t*)0x7fff001fede8 = v8011;

    // 0x1425a9d1c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xcd;
    *(uint8_t*)0x7fff001fed3e = 0x17;
    *(uint8_t*)0x7fff001fed3d = 0xa4;
    *(uint8_t*)0x7fff001fed3c = 0x7c;
    *(uint8_t*)0x7fff001fed3b = 0x39;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v8048;

    // 0x1425a9dad: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t829;
    *(uint8_t*)0x7fff001fed4e = t830;
    *(uint8_t*)0x7fff001fed4d = t831;
    *(uint8_t*)0x7fff001fed4c = t832;
    *(uint8_t*)0x7fff001fed4b = t833;
    *(uint8_t*)0x7fff001fed4a = t834;
    *(uint8_t*)0x7fff001fed49 = t835;
    *(uint64_t*)0x7fff001fed48 = v8231;

    // 0x1425a9dbb: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t836;
    *(uint8_t*)0x7fff001fee06 = t837;
    *(uint8_t*)0x7fff001fee05 = t838;
    *(uint8_t*)0x7fff001fee04 = t839;
    *(uint8_t*)0x7fff001fee03 = t840;
    *(uint8_t*)0x7fff001fee02 = t841;
    *(uint8_t*)0x7fff001fee01 = t842;
    *(uint64_t*)0x7fff001fee00 = v8246;

    // 0x1425a9dc9: mov edx, r9d
    *(bytes<0>*)<sym> = t843;

    // 0x1425a9dcc: and edx, r8d
    *(bytes<0>*)<sym> = t844;

    // 0x1425a9dcf: mov eax, r9d
    *(bytes<0>*)<sym> = t843;

    // 0x1425a9dd2: and eax, 0x7f812a4
    *(bytes<0>*)<sym> = t845;

    // 0x1425a9dd7: add eax, eax
    *(bytes<0>*)<sym> = t846;

    // 0x1425a9dd9: lea r11d, [r9 + 0xff812a4]
    *(bytes<0>*)<sym> = t847;

    // 0x1425a9de0: and r11d, r8d
    *(bytes<0>*)<sym> = t848;

    // 0x1425a9de3: neg eax
    *(bytes<0>*)<sym> = t849;

    // 0x1425a9de5: add eax, r9d
    *(bytes<0>*)<sym> = t850;

    // 0x1425a9de8: add eax, 0xff812a4
    *(bytes<0>*)<sym> = t851;

    // 0x1425a9ded: and eax, r8d
    *(bytes<0>*)<sym> = t852;

    // 0x1425a9df7: mov ecx, esi
    *(bytes<0>*)<sym> = t853;

    // 0x1425a9df9: and ecx, r8d
    *(bytes<0>*)<sym> = t854;

    // 0x1425a9e00: and r9d, 0x1291aaf
    *(bytes<0>*)<sym> = t855;

    // 0x1425a9e09: cmp eax, r11d
    *(bytes<0>*)<sym> = t856;

    // 0x1425a9e21: mov dword ptr [r8 + r12], r10d
    *(uint8_t*)0x7fff001fec23 = t727;
    *(uint8_t*)0x7fff001fec22 = t728;
    *(uint8_t*)0x7fff001fec21 = t729;
    *(uint32_t*)0x7fff001fec20 = v5250;

    // 0x1425a9e25: cmp r11d, edx
    *(bytes<0>*)<sym> = t857;

    // 0x1425a9e28: adc esi, 0x8948d57
    *(bytes<0>*)<sym> = t858;

    // 0x1425a9e30: sub edx, r9d
    *(bytes<0>*)<sym> = t859;

    // 0x1425a9e33: sub edx, ebx
    *(bytes<0>*)<sym> = t860;

    // 0x1425a9e45: and r11d, r8d
    *(bytes<0>*)<sym> = t861;

    // 0x1425a9e57: and esi, r8d
    *(bytes<0>*)<sym> = t862;

    // 0x1425a9e5a: cmp r11d, esi
    *(bytes<0>*)<sym> = t863;

    // 0x1425a9e61: add r9d, ebx
    *(bytes<0>*)<sym> = t864;

    // 0x1425a9e71: cmp esi, ecx
    *(bytes<0>*)<sym> = t865;

    // 0x1425a9e7a: movzx edx, bl
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x1425a9ebb: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t868;
    *(uint8_t*)0x7fff001fedde = t869;
    *(uint8_t*)0x7fff001feddd = t870;
    *(uint8_t*)0x7fff001feddc = t871;
    *(uint8_t*)0x7fff001feddb = t872;
    *(uint8_t*)0x7fff001fedda = t873;
    *(uint8_t*)0x7fff001fedd9 = t874;
    *(uint64_t*)0x7fff001fedd8 = v8674;

    // 0x1425a9ee2: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t737;

    // 0x1425a9eee: movzx r8d, al
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x1425a9ef6: and r8d, edx
    *(bytes<0>*)<sym> = t877;

    // 0x1425a9f16: or eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t878;

    // 0x1425a9f1e: or eax, r8d
    *(bytes<0>*)<sym> = t879;

    // 0x1425a9f28: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t880;
    *(uint8_t*)0x7fff001fee1e = t881;
    *(uint8_t*)0x7fff001fee1d = t882;
    *(uint8_t*)0x7fff001fee1c = t883;
    *(uint8_t*)0x7fff001fee1b = t884;
    *(uint8_t*)0x7fff001fee1a = t885;
    *(uint8_t*)0x7fff001fee19 = t886;
    *(uint64_t*)0x7fff001fee18 = v8825;

    // 0x1425a9f3c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8862;

    // 0x1425a9f43: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8881;

    // 0x1425a9fca: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t887;
    *(uint8_t*)0x7fff001fedae = t888;
    *(uint8_t*)0x7fff001fedad = t889;
    *(uint8_t*)0x7fff001fedac = t890;
    *(uint8_t*)0x7fff001fedab = t891;
    *(uint8_t*)0x7fff001fedaa = t892;
    *(uint8_t*)0x7fff001feda9 = t893;
    *(uint64_t*)0x7fff001feda8 = v9039;

    // 0x1425a9fed: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa029: cmp r13, r8
    *(bytes<0>*)<sym> = v8940;

    // 0x1425aa030: cmp r15, r8
    *(bytes<0>*)<sym> = v8982;

    // 0x1425aa04d: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x7fff001fec27 = t894;
    *(uint8_t*)0x7fff001fec26 = t895;
    *(uint8_t*)0x7fff001fec25 = t896;
    *(uint8_t*)0x7fff001fec24 = t897;
    *(uint8_t*)0x7fff001fec23 = t898;
    *(uint8_t*)0x7fff001fec22 = t899;
    *(uint8_t*)0x7fff001fec21 = t900;
    *(uint64_t*)0x7fff001fec20 = v9225;

    // 0x1425aa06a: cmp r9, r11
    *(bytes<0>*)<sym> = v9079;

    // 0x1425aa087: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = t901;
    *(uint8_t*)0x7fff001ff00e = t902;
    *(uint8_t*)0x7fff001ff00d = t903;
    *(uint8_t*)0x7fff001ff00c = t904;
    *(uint8_t*)0x7fff001ff00b = t905;
    *(uint8_t*)0x7fff001ff00a = t906;
    *(uint8_t*)0x7fff001ff009 = t907;
    *(uint64_t*)0x7fff001ff008 = v9302;

    // 0x1425aa167: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa16e: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x7a7568d;

    // 0x1425aa19f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa1b4: cmp edx, edi
    *(bytes<0>*)<sym> = 0x19a84ba;

    // 0x1425aa1c1: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t908;
    *(uint8_t*)0x7fff001fee46 = t909;
    *(uint8_t*)0x7fff001fee45 = t910;
    *(uint8_t*)0x7fff001fee44 = t911;
    *(uint8_t*)0x7fff001fee43 = t912;
    *(uint8_t*)0x7fff001fee42 = t913;
    *(uint8_t*)0x7fff001fee41 = t914;
    *(uint64_t*)0x7fff001fee40 = v9742;

    // 0x1425aa1c9: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t915;
    *(uint8_t*)0x7fff001fee4e = t916;
    *(uint8_t*)0x7fff001fee4d = t917;
    *(uint8_t*)0x7fff001fee4c = t918;
    *(uint8_t*)0x7fff001fee4b = t919;
    *(uint8_t*)0x7fff001fee4a = t920;
    *(uint8_t*)0x7fff001fee49 = t921;
    *(uint64_t*)0x7fff001fee48 = v9755;

    // 0x1425aa1d2: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9768;

    // 0x1425aa1db: mov qword ptr [r12 + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9781;

    // 0x1425aa217: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t922;
    *(uint8_t*)0x7fff001fee76 = t923;
    *(uint8_t*)0x7fff001fee75 = t924;
    *(uint8_t*)0x7fff001fee74 = t925;
    *(uint8_t*)0x7fff001fee73 = t926;
    *(uint8_t*)0x7fff001fee72 = t927;
    *(uint8_t*)0x7fff001fee71 = t928;
    *(uint64_t*)0x7fff001fee70 = v9874;

    // 0x1425aa278: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xc3;
    *(uint8_t*)0x7fff001fee26 = 0x95;
    *(uint8_t*)0x7fff001fee25 = 0x4e;
    *(uint8_t*)0x7fff001fee24 = 0x4;
    *(uint8_t*)0x7fff001fee23 = 0x94;
    *(uint8_t*)0x7fff001fee22 = 0xa3;
    *(uint8_t*)0x7fff001fee21 = 0xba;
    *(uint64_t*)0x7fff001fee20 = v9973;

    // 0x1425aa2d4: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t929;
    *(uint8_t*)0x7fff001fee8e = t930;
    *(uint8_t*)0x7fff001fee8d = t931;
    *(uint8_t*)0x7fff001fee8c = t932;
    *(uint8_t*)0x7fff001fee8b = t933;
    *(uint8_t*)0x7fff001fee8a = t934;
    *(uint8_t*)0x7fff001fee89 = t935;
    *(uint64_t*)0x7fff001fee88 = v10029;

    // 0x1425aa2d9: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v10090;

    // 0x1425aa2de: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v10082;

    // 0x1425aa31f: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t936;
    *(uint8_t*)0x7fff001fef2e = t937;
    *(uint8_t*)0x7fff001fef2d = t938;
    *(uint8_t*)0x7fff001fef2c = t939;
    *(uint8_t*)0x7fff001fef2b = t940;
    *(uint8_t*)0x7fff001fef2a = t941;
    *(uint8_t*)0x7fff001fef29 = t942;
    *(uint64_t*)0x7fff001fef28 = v10207;

    // 0x1425aa35d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t943;
    *(uint8_t*)0x7fff001fef36 = t944;
    *(uint8_t*)0x7fff001fef35 = t945;
    *(uint8_t*)0x7fff001fef34 = t946;
    *(uint8_t*)0x7fff001fef33 = t947;
    *(uint8_t*)0x7fff001fef32 = t948;
    *(uint8_t*)0x7fff001fef31 = t949;
    *(uint64_t*)0x7fff001fef30 = v10292;

    // 0x1425aa392: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t950;
    *(uint8_t*)0x7fff001fef3e = t951;
    *(uint8_t*)0x7fff001fef3d = t952;
    *(uint8_t*)0x7fff001fef3c = t953;
    *(uint8_t*)0x7fff001fef3b = t954;
    *(uint8_t*)0x7fff001fef3a = t955;
    *(uint8_t*)0x7fff001fef39 = t956;
    *(uint64_t*)0x7fff001fef38 = v10364;

    // 0x1425aa40b: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t957;
    *(uint8_t*)0x7fff001fef46 = t958;
    *(uint8_t*)0x7fff001fef45 = t959;
    *(uint8_t*)0x7fff001fef44 = t960;
    *(uint8_t*)0x7fff001fef43 = t961;
    *(uint8_t*)0x7fff001fef42 = t962;
    *(uint8_t*)0x7fff001fef41 = t963;
    *(uint64_t*)0x7fff001fef40 = v10514;

    // 0x1425aa452: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = t964;
    *(uint8_t*)0x7fff001fef6e = t965;
    *(uint8_t*)0x7fff001fef6d = t966;
    *(uint8_t*)0x7fff001fef6c = t967;
    *(uint8_t*)0x7fff001fef6b = t968;
    *(uint8_t*)0x7fff001fef6a = t969;
    *(uint8_t*)0x7fff001fef69 = t970;
    *(uint64_t*)0x7fff001fef68 = v10575;

    // 0x1425aa4b9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t971;
    *(uint8_t*)0x7fff001fef9e = t972;
    *(uint8_t*)0x7fff001fef9d = t973;
    *(uint8_t*)0x7fff001fef9c = t974;
    *(uint8_t*)0x7fff001fef9b = t975;
    *(uint8_t*)0x7fff001fef9a = t976;
    *(uint8_t*)0x7fff001fef99 = t977;
    *(uint64_t*)0x7fff001fef98 = v10639;

    // 0x1425aa4d8: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10713;

    // 0x1425aa53a: and r10d, 0x29228b
    *(bytes<0>*)<sym> = t978;

    // 0x1425aa541: cmp rdi, rcx
    *(bytes<0>*)<sym> = t979;

    // 0x1425aa544: adc edx, 0
    *(bytes<0>*)<sym> = t980;

    // 0x1425aa54a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t981;

    // 0x1425aa54d: sbb edx, r10d
    *(bytes<0>*)<sym> = t982;

    // 0x1425aa560: mov edi, r14d
    *(bytes<0>*)<sym> = t983;

    // 0x1425aa563: shl edi, cl
    *(bytes<0>*)<sym> = t984;

    // 0x1425aa565: xor edi, r14d
    *(bytes<0>*)<sym> = t985;

    // 0x1425aa573: shr ebx, cl
    *(bytes<0>*)<sym> = t986;

    // 0x1425aa575: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10705;

    // 0x1425aa57d: xor ebx, edi
    *(bytes<0>*)<sym> = t987;

    // 0x1425aa57f: add edx, 0x149145
    *(bytes<0>*)<sym> = t988;

    // 0x1425aa594: shl edi, cl
    *(bytes<0>*)<sym> = t989;

    // 0x1425aa59c: xor edi, ebx
    *(bytes<0>*)<sym> = t990;

    // 0x1425aa5a0: shr eax, 0x1e
    *(bytes<0>*)<sym> = t991;

    // 0x1425aa5ac: shl edi, cl
    *(bytes<0>*)<sym> = t992;

    // 0x1425aa5ae: or edi, eax
    *(bytes<0>*)<sym> = t993;

    // 0x1425aa64a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t994;
    *(uint8_t*)0x7fff001fefb6 = t995;
    *(uint8_t*)0x7fff001fefb5 = t996;
    *(uint8_t*)0x7fff001fefb4 = t997;
    *(uint8_t*)0x7fff001fefb3 = t998;
    *(uint8_t*)0x7fff001fefb2 = t999;
    *(uint8_t*)0x7fff001fefb1 = t1000;
    *(uint64_t*)0x7fff001fefb0 = v11281;

    // 0x1425aa68b: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11355;

    // 0x1425aa693: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v11347;

    // 0x1425aa70c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1001;
    *(uint8_t*)0x7fff001fefde = t1002;
    *(uint8_t*)0x7fff001fefdd = t1003;
    *(uint8_t*)0x7fff001fefdc = t1004;
    *(uint8_t*)0x7fff001fefdb = t1005;
    *(uint8_t*)0x7fff001fefda = t1006;
    *(uint8_t*)0x7fff001fefd9 = t1007;
    *(uint64_t*)0x7fff001fefd8 = v11493;

    // 0x1403c27e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1403c27ec;

    // 0x1403c27f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x1403c27f8;

    // 0x140025696: push r14
    *(uint8_t*)0x7fff001feff7 = t1008;
    *(uint8_t*)0x7fff001feff6 = t1009;
    *(uint8_t*)0x7fff001feff5 = t1010;
    *(uint8_t*)0x7fff001feff4 = t1011;
    *(uint8_t*)0x7fff001feff3 = t1012;
    *(uint8_t*)0x7fff001feff2 = t1013;
    *(uint8_t*)0x7fff001feff1 = t1014;
    *(uint64_t*)0x7fff001feff0 = v11770;

    // 0x140025698: push rsi
    *(uint8_t*)0x7fff001fefef = t1015;
    *(uint8_t*)0x7fff001fefee = t1016;
    *(uint8_t*)0x7fff001fefed = t1017;
    *(uint8_t*)0x7fff001fefec = t1018;
    *(uint8_t*)0x7fff001fefeb = t1019;
    *(uint8_t*)0x7fff001fefea = t1020;
    *(uint8_t*)0x7fff001fefe9 = t1021;
    *(uint64_t*)0x7fff001fefe8 = v11778;

    // 0x140025699: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1022;
    *(uint8_t*)0x7fff001fefe6 = t1023;
    *(uint8_t*)0x7fff001fefe5 = t1024;
    *(uint8_t*)0x7fff001fefe4 = t1025;
    *(uint8_t*)0x7fff001fefe3 = t1026;
    *(uint8_t*)0x7fff001fefe2 = t1027;
    *(uint8_t*)0x7fff001fefe1 = t1028;
    *(uint64_t*)0x7fff001fefe0 = v11810;

    // 0x14002569a: push rbx
    *(uint8_t*)0x7fff001fefdf = t1029;
    *(uint8_t*)0x7fff001fefde = t1030;
    *(uint8_t*)0x7fff001fefdd = t1031;
    *(uint8_t*)0x7fff001fefdc = t1032;
    *(uint8_t*)0x7fff001fefdb = t1033;
    *(uint8_t*)0x7fff001fefda = t1034;
    *(uint8_t*)0x7fff001fefd9 = t1035;
    *(uint64_t*)0x7fff001fefd8 = v11808;

    // 0x1400256db: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff097 = t1036;
    *(uint8_t*)0x7fff001ff096 = t1037;
    *(uint8_t*)0x7fff001ff095 = t1038;
    *(uint8_t*)0x7fff001ff094 = t1039;
    *(uint8_t*)0x7fff001ff093 = t1040;
    *(uint8_t*)0x7fff001ff092 = t1041;
    *(uint8_t*)0x7fff001ff091 = t1042;
    *(uint64_t*)0x7fff001ff090 = v11764;

    // 0x140025716: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x57;
    *(uint64_t*)0x7fff001fefa8 = 0x140025718;

    // 0x801ab45c9e3cbe40: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1043;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1043;

    // 0x801ab45c9e3cbe42: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1044;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1044;

    // 0x801ab45c9e3cbe44: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1045;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1045;

    // 0x801ab45c9e3cbe46: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1046;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1046;

    // 0x801ab45c9e3cbe48: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1047;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1047;

    // 0x801ab45c9e3cbe4a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1048;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1048;

    // 0x801ab45c9e3cbe4c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1049;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1049;

    // 0x801ab45c9e3cbe4e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1050;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1050;

    // 0x801ab45c9e3cbe50: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1051;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1051;

    // 0x801ab45c9e3cbe52: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1052;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1052;

    // 0x801ab45c9e3cbe54: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1053;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1053;

    // 0x801ab45c9e3cbe56: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1054;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1054;

    // 0x801ab45c9e3cbe58: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1055;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1055;

    // 0x801ab45c9e3cbe5a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1056;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1056;

    // 0x801ab45c9e3cbe5c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1057;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1057;

    // 0x801ab45c9e3cbe5e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1058;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1058;

    // 0x801ab45c9e3cbe60: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1059;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1059;

    // 0x801ab45c9e3cbe62: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1060;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1060;

    // 0x801ab45c9e3cbe64: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1061;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1061;

    // 0x801ab45c9e3cbe66: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1062;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1062;

    // 0x801ab45c9e3cbe68: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1063;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1063;

    // 0x801ab45c9e3cbe6a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1064;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1064;

    // 0x801ab45c9e3cbe6c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1065;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1065;

    // 0x801ab45c9e3cbe6e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1066;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1066;

    // 0x801ab45c9e3cbe70: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1067;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1067;

    // 0x801ab45c9e3cbe72: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1068;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1068;

    // 0x801ab45c9e3cbe74: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1069;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1069;

    // 0x801ab45c9e3cbe76: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1070;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1070;

    // 0x801ab45c9e3cbe78: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1071;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1071;

    // 0x801ab45c9e3cbe7a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1072;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1072;

    // 0x801ab45c9e3cbe7c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1073;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1073;

    // 0x801ab45c9e3cbe7e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1074;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1074;

    // 0x801ab45c9e3cbe80: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1075;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1075;

    // 0x801ab45c9e3cbe82: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1076;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1076;

    // 0x801ab45c9e3cbe84: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1077;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1077;

    // 0x801ab45c9e3cbe86: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1078;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1078;

    // 0x801ab45c9e3cbe88: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1079;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1079;

    // 0x801ab45c9e3cbe8a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1080;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1080;

    // 0x801ab45c9e3cbe8c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1081;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1081;

    // 0x801ab45c9e3cbe8e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1082;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1082;

    // 0x801ab45c9e3cbe90: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t1083;
    *(uint8_t*)0x801ab45c9e3cbe40 = t1083;
```
