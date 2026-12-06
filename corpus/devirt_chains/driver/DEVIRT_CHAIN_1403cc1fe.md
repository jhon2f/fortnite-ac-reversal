# Devirtualized pseudocode — chain driver_1403cc1fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cc1fe` |
| seed | `0x581a595e2dd50b8f` |
| insns_emulated | `1597` |
| expected_insns | `1452` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1406 |
| raw mem_writes | 1920 |
| stmts after lifting | 3326 |
| constant-only writes before fold | 1675 |
| constant-only writes after fold  | 1675 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 1025 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2992 - v2955)
    t2 = (v3004 + v2994)
    t3 = (v2955 + v3020)
    t4 = (v3082 - v3020)
    t5 = (v3346 + v3600)
    t6 = (v3647 - v2820)
    t7 = (v3659 + v3649)
    t8 = (v3779 - v2820)
    t9 = (v3659 + v3792)
   t10 = (v3800 - v3775)
   t11 = (v3640 + v2820)
   t12 = (v3816 + v3775)
   t13 = (v3824 + v3832)
   t14 = zext<?>(v3846)
   t15 = zext<?>(v3851)
   t16 = zext<?>(v3861)
   t17 = zext<?>(v3864)
   t18 = zext<?>(v3872)
   t19 = zext<?>(v3881)
   t20 = zext<?>(v3890)
   t21 = zext<?>(v3898)
   t22 = zext<?>(v3907)
   t23 = zext<?>(v3916)
   t24 = zext<?>(v3925)
   t25 = (v3933 >> 0x1a)
   t26 = zext<?>(v3942)
   t27 = zext<?>(v3956)
   t28 = (v3966 >> 0x19)
   t29 = zext<?>(v3986)
   t30 = zext<?>(v3989)
   t31 = concat(0x0, (((~(v4006) & ~(v4010)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4022)
   t33 = zext<?>(v4025)
   t34 = zext<?>(v4036)
   t35 = zext<?>(v4045)
   t36 = (v4046 << 0x1a)
   t37 = (v3926 | v4056)
   t38 = zext<?>(v4070)
   t39 = (v4078 >> 0x34)
   t40 = (v4100 >> 0x33)
   t41 = zext<?>(v4120)
   t42 = zext<?>(v4128)
   t43 = concat(0x0, (((~(v4145) & ~(v4149)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4160)
   t45 = concat(0x0, ((v4166 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4170)
   t47 = zext<?>(v4178)
   t48 = zext<?>(v4186)
   t49 = zext<?>(v4203)
   t50 = concat(extract<63:16>(v4204), (extract<15:0>(v4087) + zext<?>(v4197)))
   t51 = zext<?>(v4214)
   t52 = zext<?>(v4223)
   t53 = (v4224 << 0x34)
   t54 = (v4063 & v4239)
   t55 = (v4241 | v4232)
   t56 = (v4268 + v3649)
   t57 = (v4268 + v3792)
   t58 = (v4282 - v4278)
   t59 = (v4259 + v2820)
   t60 = (v4298 + v4278)
   t61 = (v4306 + v4314)
   t62 = zext<?>(v4337)
   t63 = zext<?>(v4340)
   t64 = zext<?>(v4348)
   t65 = zext<?>(v4359)
   t66 = zext<?>(v4364)
   t67 = zext<?>(v4372)
   t68 = zext<?>(v4381)
   t69 = zext<?>(v4390)
   t70 = zext<?>(v4399)
   t71 = zext<?>(v4409)
   t72 = concat(0x0, ((v4426 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, (((~(v4443) & ~(v4447)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4466)
   t75 = zext<?>(v4482)
   t76 = zext<?>(v4487)
   t77 = zext<?>(v4496)
   t78 = (v4497 << 0x1a)
   t79 = (v4400 | v4507)
   t80 = zext<?>(v4523)
   t81 = zext<?>(v4531)
   t82 = zext<?>(v4541)
   t83 = concat(0x0, ((v4561 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4565)
   t85 = concat(0x0, ((v4582 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4590)
   t87 = zext<?>(v4598)
   t88 = zext<?>(v4607)
   t89 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4632)
   t91 = concat(0x0, (((~(v4649) & ~(v4653)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4657)
   t93 = zext<?>(v4665)
   t94 = zext<?>(v4673)
   t95 = zext<?>(v4682)
   t96 = zext<?>(v4691)
   t97 = (v4692 << 0x34)
   t98 = (v4514 & v4707)
   t99 = (v4709 | v4700)
  t100 = (v3649 - v4757)
  t101 = (v4766 + v4774)
  t102 = (v4757 + v4784)
  t103 = (v4790 - v4788)
  t104 = (v4792 - v4800)
  t105 = (v4747 + v4802)
  t106 = (v3792 - v4788)
  t107 = (v4824 - v4820)
  t108 = (v4832 + v4774)
  t109 = (v4886 * v4884)
  t110 = (v4888 - v4788)
  t111 = (v4903 + v4913)
  t112 = (v4920 - v4820)
  t113 = (v4944 + v4936)
  t114 = (v4757 + v4800)
  t115 = (v4954 + v4784)
  t116 = (v4962 + v4820)
  t117 = zext<?>(v5000)
  t118 = zext<?>(v5003)
  t119 = zext<?>(v5011)
  t120 = zext<?>(v5022)
  t121 = zext<?>(v5027)
  t122 = zext<?>(v5035)
  t123 = zext<?>(v5044)
  t124 = zext<?>(v5053)
  t125 = zext<?>(v5062)
  t126 = zext<?>(v5072)
  t127 = concat(0x0, ((v5089 == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, (((~(v5106) & ~(v5110)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5116)
  t130 = zext<?>(v5121)
  t131 = zext<?>(v5126)
  t132 = zext<?>(v5135)
  t133 = (v5136 << 0x1a)
  t134 = (v5063 | v5146)
  t135 = zext<?>(v5162)
  t136 = zext<?>(v5170)
  t137 = zext<?>(v5180)
  t138 = concat(0x0, ((v5197 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((v5217 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5221)
  t141 = zext<?>(v5229)
  t142 = concat(0x0, (((~(v5246) & ~(v5250)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v5254)
  t144 = zext<?>(v5263)
  t145 = concat(0x0, ((v5284 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5288)
  t147 = zext<?>(v5296)
  t148 = zext<?>(v5304)
  t149 = zext<?>(v5313)
  t150 = zext<?>(v5322)
  t151 = zext<?>(v5331)
  t152 = (v5332 << 0x34)
  t153 = (v5153 & v5347)
  t154 = (v5349 | v5340)
  t155 = (v5372 - v5356)
  t156 = (v5388 + v5380)
  t157 = (v5404 - v5356)
  t158 = (v5356 + v5398)
  t159 = (v5411 - v5398)
  t160 = (v5435 + v5427)
  t161 = (v5529 * v2820)
  t162 = (v5536 - v5540)
  t163 = (v5483 + v5542)
  t164 = (v5502 + v5542)
  t165 = (v5521 + v5542)
  t166 = zext<?>(v5900)
  t167 = zext<?>(v5903)
  t168 = zext<?>(v5911)
  t169 = zext<?>(v5922)
  t170 = zext<?>(v5927)
  t171 = zext<?>(v5935)
  t172 = zext<?>(v5944)
  t173 = zext<?>(v5947)
  t174 = zext<?>(v5956)
  t175 = zext<?>(v5966)
  t176 = zext<?>(v5969)
  t177 = concat(0x0, ((v5986 == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v6003) & ~(v6007)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6013)
  t180 = zext<?>(v6018)
  t181 = zext<?>(v6023)
  t182 = zext<?>(v6032)
  t183 = (v6033 << 0x1a)
  t184 = (v5957 | v6043)
  t185 = zext<?>(v6059)
  t186 = zext<?>(v6067)
  t187 = zext<?>(v6077)
  t188 = zext<?>(v6080)
  t189 = concat(0x0, ((v6097 == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, ((v6117 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6121)
  t192 = zext<?>(v6129)
  t193 = zext<?>(v6154)
  t194 = zext<?>(v6157)
  t195 = zext<?>(v6160)
  t196 = concat(0x0, (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6172)
  t198 = concat(0x0, ((v6179 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6183)
  t200 = zext<?>(v6191)
  t201 = zext<?>(v6199)
  t202 = zext<?>(v6207)
  t203 = zext<?>(v6216)
  t204 = zext<?>(v6225)
  t205 = (v6226 << 0x34)
  t206 = (v6050 & v6241)
  t207 = (v6243 | v6234)
  t208 = (v6283 * v6250)
  t209 = (v6300 + v6285)
  t210 = (v6302 + v6279)
  t211 = (v6501 ^ v6497)
  t212 = (v6503 * v6497)
  t213 = (v6514 >> 0x3c)
  t214 = (v6523 >> 0x20)
  t215 = (v6525 >> (zext<64>(extract<7:0>(v6516)) & 0x3f))
  t216 = (v6541 ^ v6539)
  t217 = (v6543 * v6539)
  t218 = (v6554 >> 0x3c)
  t219 = (v6563 >> 0x20)
  t220 = (v6565 >> (zext<64>(extract<7:0>(v6556)) & 0x3f))
  t221 = (v6532 ^ v6510)
  t222 = (v6579 * v6497)
  t223 = (v6572 ^ v6550)
  t224 = (v6590 * v6539)
  t225 = (v6586 ^ v6597)
  t226 = (v6608 ^ v6601)
  t227 = (v6619 ^ v6617)
  t228 = (v6621 * v6617)
  t229 = (v6632 >> 0x3c)
  t230 = (v6641 >> 0x20)
  t231 = (v6643 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
  t232 = (v6650 ^ v6628)
  t233 = (v6657 * v6617)
  t234 = (v6664 ^ v6597)
  t235 = (v6675 ^ v6668)
  t236 = (v6686 ^ v6684)
  t237 = (v6688 * v6684)
  t238 = (v6699 >> 0x3c)
  t239 = (v6708 >> 0x20)
  t240 = (v6710 >> (zext<64>(extract<7:0>(v6701)) & 0x3f))
  t241 = (v6677 | v6610)
  t242 = (v6717 ^ v6695)
  t243 = (v6731 * v6684)
  t244 = (v6738 ^ v6597)
  t245 = (v6749 ^ v6742)
  t246 = (v6792 - v6777)
  t247 = (v6815 + v6817)
  t248 = (v6840 + v6794)
  t249 = (v6918 + v6817)
  t250 = (v6939 + v6817)
  t251 = (v6751 | v6724)
  t252 = concat(0x0, ((v7024 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v7028)
  t254 = (v6499 ^ v7047)
  t255 = (v7049 * v7047)
  t256 = (v7060 >> 0x3c)
  t257 = (v7069 >> 0x20)
  t258 = (v7071 >> (zext<64>(extract<7:0>(v7062)) & 0x3f))
  t259 = (v7078 ^ v7056)
  t260 = (v7085 * v7047)
  t261 = (v7092 ^ v6597)
  t262 = (v7096 - v7103)
  t263 = (v7119 + v7111)
  t264 = (v7121 * v7029)
  t265 = (v7129 + v7103)
  t266 = (v7415 - v7141)
  t267 = (v7828 - v7141)
  t268 = (v7868 * v3844)
  t269 = (v7876 ^ v7874)
  t270 = (v7880 * v7874)
  t271 = (v7891 >> 0x3c)
  t272 = (v7900 >> 0x20)
  t273 = (v7902 >> (zext<64>(extract<7:0>(v7893)) & 0x3f))
  t274 = (v7916 + v7860)
  t275 = (v7909 ^ v7887)
  t276 = (v7926 * v7874)
  t277 = (v7937 ^ v7939)
  t278 = (v7941 * v7939)
  t279 = (v7952 >> 0x3c)
  t280 = (v7961 >> 0x20)
  t281 = (v7963 >> (zext<64>(extract<7:0>(v7954)) & 0x3f))
  t282 = (v7970 ^ v7948)
  t283 = (v7977 * v7939)
  t284 = (v8013 - v8005)
  t285 = (v7933 ^ v7984)
  t286 = concat(0x0, ((v8051 == 1) ? 0x1 : 0x0))
  t287 = (v8066 ^ v8070)
  t288 = (v8072 * v8070)
  t289 = (v8083 >> 0x3c)
  t290 = (v8092 >> 0x20)
  t291 = (v8094 >> (zext<64>(extract<7:0>(v8085)) & 0x3f))
  t292 = (v8101 ^ v8079)
  t293 = (v8108 * v8070)
  t294 = (v8115 ^ v7984)
  t295 = concat(0x0, ((v8134 == 1) ? 0x1 : 0x0))
  t296 = (v8142 ^ v8155)
  t297 = (v8157 * v8155)
  t298 = (v8168 >> 0x3c)
  t299 = (v8177 >> 0x20)
  t300 = (v8179 >> (zext<64>(extract<7:0>(v8170)) & 0x3f))
  t301 = (v8186 ^ v8164)
  t302 = (v8193 * v8155)
  t303 = zext<?>(v8204)
  t304 = concat(extract<63:8>(v8205), (((v8051 == 1) ? 0x1 : 0x0) & ((v8134 == 1) ? 0x1 : 0x0)))
  t305 = concat(extract<63:8>(v8205), 0x0)
  t306 = (v8200 ^ v7984)
  t307 = concat(0x0, ((v8243 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v8247)
  t309 = (v8257 ^ v8259)
  t310 = (v8261 * v8259)
  t311 = (v8272 >> 0x3c)
  t312 = (v8281 >> 0x20)
  t313 = (v8283 >> (zext<64>(extract<7:0>(v8274)) & 0x3f))
  t314 = (v8290 ^ v8268)
  t315 = (v8297 * v8259)
  t316 = (v8304 ^ v7984)
  t317 = (v8326 - v7141)
  t318 = (v8360 + v8352)
  t319 = (v8005 + v3067)
  t320 = (v8386 + v8378)
  t321 = (v8451 * v8447)
  t322 = (v8453 + v8445)
  t323 = -(v8445)
  t324 = (v8475 * v8447)
  t325 = (v8481 | v6980)
  t326 = (v8467 + v8477)
  t327 = (v8490 * v8483)
  t328 = (v8457 + v8498)
  t329 = (v8477 - v8498)
  t330 = (v8598 * v8594)
  t331 = (v8600 + v8592)
  t332 = (v8614 - v8612)
  t333 = (v8612 - v8592)
  t334 = (v8655 * v8594)
  t335 = (v8647 + v8657)
  t336 = (v8661 * v8502)
  t337 = (v8604 + v8669)
  t338 = (v8657 - v8669)
  t339 = zext<?>(v8724)
  t340 = zext<?>(v8732)
  t341 = zext<?>(v8741)
  t342 = zext<?>(v8746)
  t343 = zext<?>(v8764)
  t344 = zext<?>(v8783)
  t345 = zext<?>(v8791)
  t346 = zext<?>(v8821)
  t347 = concat(0x0, (((~(v8839) & ~(v8843)) == 1) ? 0x1 : 0x0))
  t348 = concat(0x0, (((~(v8856) & ~(v8860)) == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v8864)
  t350 = zext<?>(v8875)
  t351 = zext<?>(v8883)
  t352 = zext<?>(v8892)
  t353 = zext<?>(v8901)
  t354 = (v8893 << 0x1a)
  t355 = (v8792 | v8909)
  t356 = zext<?>(v8932)
  t357 = concat(0x0, (((~(v8956) & ~(v8960)) == 1) ? 0x1 : 0x0))
  t358 = zext<?>(v8964)
  t359 = concat(0x0, ((v8985 == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v8989)
  t361 = zext<?>(v8997)
  t362 = concat(0x0, (((~(v9014) & ~(v9018)) == 1) ? 0x1 : 0x0))
  t363 = zext<?>(v9080)
  t364 = zext<?>(v9089)
  t365 = concat(0x0, ((v9110 == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v9114)
  t367 = zext<?>(v9122)
  t368 = zext<?>(v9130)
  t369 = zext<?>(v9139)
  t370 = zext<?>(v9148)
  t371 = zext<?>(v9157)
  t372 = (v8916 & v9166)
  t373 = (v9158 << 0x34)
  t374 = (v9168 | v9175)
  t375 = (v9189 * v9182)
  t376 = (v9191 + v9205)
  t377 = (v9223 | v7029)
  t378 = (v9244 + v9205)
  t379 = (v9246 - v9217)
  t380 = (v9254 * v9237)
  t381 = (v9266 - v9217)
  t382 = (v9268 - v9262)
  t383 = (v9217 + v9197)
  t384 = (v9284 + v9262)
  t385 = zext<?>(v9314)
  t386 = extract<63:0>(v6160)
  t387 = extract<63:0>(v9314)
  t388 = (v9329 - zext<?>(v9323))
  t389 = zext<?>(v9341)
  t390 = concat(extract<63:8>(v9342), (((v8243 == 1) ? 0x1 : 0x0) & ((v8134 == 1) ? 0x1 : 0x0)))
  t391 = concat(extract<63:8>(v9342), 0x0)
  t392 = (v9446 * v6250)
  t393 = (v9448 + v6777)
  t394 = (v9460 + v3175)
  t395 = (v9462 * v9237)
  t396 = (v9452 + v9470)
  t397 = (v9482 - v9470)
  t398 = zext<?>(v9548)
  t399 = extract<63:0>(v6157)
  t400 = extract<63:0>(v9548)
  t401 = (v9563 - zext<?>(v9557))
  t402 = zext<?>(v9610)
  t403 = extract<63:0>(v6154)
  t404 = extract<63:0>(v9610)
  t405 = (v9625 - zext<?>(v9619))
  t406 = zext<?>(v9694)
  t407 = (v9762 - v9760)
  t408 = (v9237 | v9215)
  t409 = (v9802 * v9795)
  t410 = (v9808 - v9804)
  t411 = (v9804 + v9197)
  t412 = (v9878 - v9876)
  t413 = (v9911 + v3844)
  t414 = (v9913 * v9795)
  t415 = (v9925 - v9921)
  t416 = (v9921 + v9197)
  t417 = (v9998 * v9994)
  t418 = (v10004 * v9994)
  t419 = (v10000 + v9992)
  t420 = (v9855 - v9992)
  t421 = (v10018 + v10030)
  t422 = (v10045 + v10037)
  t423 = (v10047 + v10006)
  t424 = (v10055 * v8483)
  t425 = (v10010 + v10063)
  t426 = (v10006 - v10063)
  t427 = (v9024 - v9976)
  t428 = (v10142 - v10140)
  t429 = (v10158 + v10150)
  t430 = (v10247 + v8308)
  t431 = (v10324 * v7029)
  t432 = (v10314 - v10332)
  t433 = (v10344 + v10336)
  t434 = (v10366 + v10358)
  t435 = (v10388 + v10380)
  t436 = (v10410 + v10332)
  t437 = (v10442 + v9028)
  t438 = (v10458 + v10450)
  t439 = (v10769 * v10767)
  t440 = (v10775 >> 0x20)
  t441 = (v10784 >> 0x3c)
  t442 = (v10777 >> (zext<64>(extract<7:0>(v10786)) & 0x3f))
  t443 = (v10793 ^ v10771)
  t444 = (v10802 * v10767)
  t445 = (v10809 ^ v10765)
  t446 = (v10820 * v10813)
  t447 = (v10826 ^ v10822)
  t448 = concat(extract<63:8>(v10828), 0x0)
  t449 = concat(extract<63:8>(v10828), 0x8)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2050)
  t458 = extract<55:48>(v2050)
  t459 = extract<47:40>(v2050)
  t460 = extract<39:32>(v2050)
  t461 = extract<31:24>(v2050)
  t462 = extract<23:16>(v2050)
  t463 = extract<15:8>(v2050)
  t464 = extract<63:56>(v2054)
  t465 = extract<55:48>(v2054)
  t466 = extract<47:40>(v2054)
  t467 = extract<39:32>(v2054)
  t468 = extract<31:24>(v2054)
  t469 = extract<23:16>(v2054)
  t470 = extract<15:8>(v2054)
  t471 = extract<63:56>(v2058)
  t472 = extract<55:48>(v2058)
  t473 = extract<47:40>(v2058)
  t474 = extract<39:32>(v2058)
  t475 = extract<31:24>(v2058)
  t476 = extract<23:16>(v2058)
  t477 = extract<15:8>(v2058)
  t478 = extract<63:56>(v2056)
  t479 = extract<55:48>(v2056)
  t480 = extract<47:40>(v2056)
  t481 = extract<39:32>(v2056)
  t482 = extract<31:24>(v2056)
  t483 = extract<23:16>(v2056)
  t484 = extract<15:8>(v2056)
  t485 = extract<63:56>(v2051)
  t486 = extract<55:48>(v2051)
  t487 = extract<47:40>(v2051)
  t488 = extract<39:32>(v2051)
  t489 = extract<31:24>(v2051)
  t490 = extract<23:16>(v2051)
  t491 = extract<15:8>(v2051)
  t492 = extract<63:56>(v2053)
  t493 = extract<55:48>(v2053)
  t494 = extract<47:40>(v2053)
  t495 = extract<39:32>(v2053)
  t496 = extract<31:24>(v2053)
  t497 = extract<23:16>(v2053)
  t498 = extract<15:8>(v2053)
  t499 = extract<63:56>(v2055)
  t500 = extract<55:48>(v2055)
  t501 = extract<47:40>(v2055)
  t502 = extract<39:32>(v2055)
  t503 = extract<31:24>(v2055)
  t504 = extract<23:16>(v2055)
  t505 = extract<15:8>(v2055)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v2403)
  t514 = extract<55:48>(v2403)
  t515 = extract<47:40>(v2403)
  t516 = extract<39:32>(v2403)
  t517 = extract<31:24>(v2403)
  t518 = extract<23:16>(v2403)
  t519 = extract<15:8>(v2403)
  t520 = extract<63:56>(v2059)
  t521 = extract<55:48>(v2059)
  t522 = extract<47:40>(v2059)
  t523 = extract<39:32>(v2059)
  t524 = extract<31:24>(v2059)
  t525 = extract<23:16>(v2059)
  t526 = extract<15:8>(v2059)
  t527 = extract<63:56>(v2049)
  t528 = extract<55:48>(v2049)
  t529 = extract<47:40>(v2049)
  t530 = extract<39:32>(v2049)
  t531 = extract<31:24>(v2049)
  t532 = extract<23:16>(v2049)
  t533 = extract<15:8>(v2049)
  t534 = extract<63:56>(v3106)
  t535 = extract<55:48>(v3106)
  t536 = extract<47:40>(v3106)
  t537 = extract<39:32>(v3106)
  t538 = extract<31:24>(v3106)
  t539 = extract<23:16>(v3106)
  t540 = extract<15:8>(v3106)
  t541 = extract<63:56>(v3123)
  t542 = extract<55:48>(v3123)
  t543 = extract<47:40>(v3123)
  t544 = extract<39:32>(v3123)
  t545 = extract<31:24>(v3123)
  t546 = extract<23:16>(v3123)
  t547 = extract<15:8>(v3123)
  t548 = extract<63:56>(v3136)
  t549 = extract<55:48>(v3136)
  t550 = extract<47:40>(v3136)
  t551 = extract<39:32>(v3136)
  t552 = extract<31:24>(v3136)
  t553 = extract<23:16>(v3136)
  t554 = extract<15:8>(v3136)
  t555 = extract<63:56>(v3175)
  t556 = extract<55:48>(v3175)
  t557 = extract<47:40>(v3175)
  t558 = extract<39:32>(v3175)
  t559 = extract<31:24>(v3175)
  t560 = extract<23:16>(v3175)
  t561 = extract<15:8>(v3175)
  t562 = extract<63:56>(v3279)
  t563 = extract<55:48>(v3279)
  t564 = extract<47:40>(v3279)
  t565 = extract<39:32>(v3279)
  t566 = extract<31:24>(v3279)
  t567 = extract<23:16>(v3279)
  t568 = extract<15:8>(v3279)
  t569 = extract<63:56>(v3292)
  t570 = extract<55:48>(v3292)
  t571 = extract<47:40>(v3292)
  t572 = extract<39:32>(v3292)
  t573 = extract<31:24>(v3292)
  t574 = extract<23:16>(v3292)
  t575 = extract<15:8>(v3292)
  t576 = extract<63:56>(v3307)
  t577 = extract<55:48>(v3307)
  t578 = extract<47:40>(v3307)
  t579 = extract<39:32>(v3307)
  t580 = extract<31:24>(v3307)
  t581 = extract<23:16>(v3307)
  t582 = extract<15:8>(v3307)
  t583 = extract<63:56>(v3619)
  t584 = extract<55:48>(v3619)
  t585 = extract<47:40>(v3619)
  t586 = extract<39:32>(v3619)
  t587 = extract<31:24>(v3619)
  t588 = extract<23:16>(v3619)
  t589 = extract<15:8>(v3619)
  t590 = extract<63:56>(v2820)
  t591 = extract<55:48>(v2820)
  t592 = extract<47:40>(v2820)
  t593 = extract<39:32>(v2820)
  t594 = extract<31:24>(v2820)
  t595 = extract<23:16>(v2820)
  t596 = extract<15:8>(v2820)
  t597 = extract<31:0>(v3844)
  t598 = (v3846 & 0x3ffffff)
  t599 = (v3861 & 0x1976f9d)
  t600 = (v3864 + v3864)
  t601 = (0x1976f9d + extract<31:0>(v3844))
  t602 = (v3881 & 0x3ffffff)
  t603 = -(v3872)
  t604 = (v3898 + extract<31:0>(v3305))
  t605 = (v3907 + 0x1976f9d)
  t606 = (v3916 & 0x3ffffff)
  t607 = extract<31:0>(v3935)
  t608 = extract<63:56>(v3935)
  t609 = extract<55:48>(v3935)
  t610 = extract<47:40>(v3935)
  t611 = extract<39:32>(v3935)
  t612 = extract<31:24>(v3935)
  t613 = extract<23:16>(v3935)
  t614 = extract<15:8>(v3935)
  t615 = (v3942 & 0x3ffffff)
  t616 = extract<63:56>(v3968)
  t617 = extract<55:48>(v3968)
  t618 = extract<47:40>(v3968)
  t619 = extract<39:32>(v3968)
  t620 = extract<31:24>(v3968)
  t621 = extract<23:16>(v3968)
  t622 = extract<15:8>(v3968)
  t623 = extract<31:0>(v3968)
  t624 = (v3986 & 0xb60814)
  t625 = (v3925 - v3890)
  t626 = (v3890 - v3851)
  t627 = ((v4022 + 0x25b040a) + zext<?>(v4016))
  t628 = (v4025 - v3989)
  t629 = (v4036 - extract<31:0>(v4012))
  t630 = (v4045 & 0x3ffffff)
  t631 = extract<63:56>(v4080)
  t632 = extract<55:48>(v4080)
  t633 = extract<47:40>(v4080)
  t634 = extract<39:32>(v4080)
  t635 = extract<31:24>(v4080)
  t636 = extract<23:16>(v4080)
  t637 = extract<15:8>(v4080)
  t638 = extract<63:56>(v4102)
  t639 = extract<55:48>(v4102)
  t640 = extract<47:40>(v4102)
  t641 = extract<39:32>(v4102)
  t642 = extract<31:24>(v4102)
  t643 = extract<23:16>(v4102)
  t644 = extract<15:8>(v4102)
  t645 = (extract<31:0>(v4102) & 0xba7)
  t646 = (v4025 & 0x3ffffff)
  t647 = (v4070 - v4128)
  t648 = (v3989 | extract<31:0>(v4012))
  t649 = (extract<31:0>(v4168) & extract<31:0>(v4012))
  t650 = (v4170 | extract<31:0>(v4151))
  t651 = (v4178 + v4120)
  t652 = (v4128 - v3956)
  t653 = extract<31:0>(v4087)
  t654 = (extract<31:0>(v4206) - v4186)
  t655 = (v4214 + 0x5d3)
  t656 = extract<63:56>(v3844)
  t657 = extract<55:48>(v3844)
  t658 = extract<47:40>(v3844)
  t659 = extract<39:32>(v3844)
  t660 = extract<31:24>(v3844)
  t661 = extract<23:16>(v3844)
  t662 = extract<15:8>(v3844)
  t663 = (v4337 & 0x1c72f)
  t664 = (v4340 + v4340)
  t665 = extract<31:0>((v4357 + v3844))
  t666 = (v4359 & 0x3ffffff)
  t667 = -(v4348)
  t668 = (v4372 + extract<31:0>(v3844))
  t669 = (v4381 + 0x201c72f)
  t670 = (v4390 & 0x3ffffff)
  t671 = (extract<31:0>(v4407) & 0x2c64215)
  t672 = (v4364 - 0x201c72f)
  t673 = (v4399 - v4364)
  t674 = extract<63:56>(v4248)
  t675 = extract<55:48>(v4248)
  t676 = extract<47:40>(v4248)
  t677 = extract<39:32>(v4248)
  t678 = extract<31:24>(v4248)
  t679 = extract<23:16>(v4248)
  t680 = extract<15:8>(v4248)
  t681 = extract<31:0>((v4432 + v4464))
  t682 = extract<31:0>((v4467 + v4480))
  t683 = (v4482 - v4409)
  t684 = (v4487 - extract<31:0>(v4449))
  t685 = (v4482 & 0x3ffffff)
  t686 = (v4496 & 0x3ffffff)
  t687 = (extract<31:0>(v4539) & 0xb9e)
  t688 = (v4466 & 0x3ffffff)
  t689 = (extract<31:0>(v4563) & extract<31:0>(v4432))
  t690 = (v4523 - 0x163210a)
  t691 = (extract<31:0>(v4588) | v4565)
  t692 = (v4409 + extract<31:0>(v4449))
  t693 = -(v4598)
  t694 = (v4607 & 0x3ffffff)
  t695 = (extract<31:0>(v4630) & extract<31:0>(v4449))
  t696 = (v4531 - v4523)
  t697 = (extract<31:0>(v4655) | v4632)
  t698 = (v4657 | v4541)
  t699 = (v4590 + extract<31:0>(v4080))
  t700 = (v4673 - v4665)
  t701 = (v4682 + 0x5cf)
  t702 = extract<63:56>(v4716)
  t703 = extract<55:48>(v4716)
  t704 = extract<47:40>(v4716)
  t705 = extract<39:32>(v4716)
  t706 = extract<31:24>(v4716)
  t707 = extract<23:16>(v4716)
  t708 = extract<15:8>(v4716)
  t709 = extract<63:56>(v4888)
  t710 = extract<55:48>(v4888)
  t711 = extract<47:40>(v4888)
  t712 = extract<39:32>(v4888)
  t713 = extract<31:24>(v4888)
  t714 = extract<23:16>(v4888)
  t715 = extract<15:8>(v4888)
  t716 = extract<31:0>(v4998)
  t717 = (v5000 & 0x18c153d)
  t718 = (v5003 + v5003)
  t719 = extract<31:0>((v4998 + v5020))
  t720 = (v5022 & 0x3ffffff)
  t721 = -(v5011)
  t722 = (v5035 + extract<31:0>(v4998))
  t723 = (v5044 + 0x38c153d)
  t724 = (v5053 & 0x3ffffff)
  t725 = (extract<31:0>(v5070) & 0x19af447)
  t726 = (v5027 - 0x38c153d)
  t727 = (v5062 - v5027)
  t728 = extract<31:0>((v5095 + v5114))
  t729 = extract<31:0>((v5117 + v5119))
  t730 = (v5121 - v5072)
  t731 = (v5126 - extract<31:0>(v5112))
  t732 = (v5121 & 0x3ffffff)
  t733 = (v5135 & 0x3ffffff)
  t734 = (extract<31:0>(v5178) & 0xdbd)
  t735 = (v5162 - 0x2cd7a23)
  t736 = (v5116 & 0x3ffffff)
  t737 = (extract<31:0>(v5219) & extract<31:0>(v5095))
  t738 = (v5221 | extract<31:0>(v5203))
  t739 = (v5170 - v5162)
  t740 = (v5072 + extract<31:0>(v5112))
  t741 = -(v5254)
  t742 = (v5263 & 0x3ffffff)
  t743 = (extract<31:0>(v5286) & extract<31:0>(v5112))
  t744 = (v5288 | extract<31:0>(v5252))
  t745 = (v5296 + v5180)
  t746 = (v5229 + extract<31:0>(v4080))
  t747 = (v5313 - v5304)
  t748 = (v5322 + 0xede)
  t749 = extract<63:56>(v5451)
  t750 = extract<55:48>(v5451)
  t751 = extract<47:40>(v5451)
  t752 = extract<39:32>(v5451)
  t753 = extract<31:24>(v5451)
  t754 = extract<23:16>(v5451)
  t755 = extract<15:8>(v5451)
  t756 = extract<31:0>(v5898)
  t757 = (v5900 & 0xc686a9)
  t758 = (v5903 + v5903)
  t759 = extract<31:0>((v5898 + v5920))
  t760 = (v5922 & 0x3ffffff)
  t761 = -(v5911)
  t762 = extract<31:0>((v5898 + v5936))
  t763 = (v5944 + 0x2c686a9)
  t764 = (v5947 & 0x3ffffff)
  t765 = extract<31:0>(v5964)
  t766 = (v5966 & 0x27c2cd)
  t767 = (v5927 - 0x2c686a9)
  t768 = (v5956 - v5927)
  t769 = extract<31:0>((v5992 + v6011))
  t770 = extract<31:0>((v6014 + v6016))
  t771 = (v6018 - v5969)
  t772 = (v6023 - extract<31:0>(v6009))
  t773 = (v6018 & 0x3ffffff)
  t774 = (v6032 & 0x3ffffff)
  t775 = extract<31:0>(v6075)
  t776 = (v6077 & 0xaee)
  t777 = (v6059 - 0x13e166)
  t778 = (v6013 & 0x3ffffff)
  t779 = (extract<31:0>(v6119) & extract<31:0>(v5992))
  t780 = (v6121 | extract<31:0>(v6103))
  t781 = (v6067 - v6059)
  t782 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4726, v4727, v4728, v4729, v4730, v4731, v4732, v4733)
  t783 = (v5969 + extract<31:0>(v6009))
  t784 = (extract<31:0>(v6181) & extract<31:0>(v6009))
  t785 = (v6183 | extract<31:0>(v6163))
  t786 = (v6191 | v6080)
  t787 = (v6129 + extract<31:0>(v4080))
  t788 = (v6207 - v6199)
  t789 = (v6216 + 0x577)
  t790 = extract<63:56>(v6250)
  t791 = extract<55:48>(v6250)
  t792 = extract<47:40>(v6250)
  t793 = extract<39:32>(v6250)
  t794 = extract<31:24>(v6250)
  t795 = extract<23:16>(v6250)
  t796 = extract<15:8>(v6250)
  t797 = extract<63:56>(v6285)
  t798 = extract<55:48>(v6285)
  t799 = extract<47:40>(v6285)
  t800 = extract<39:32>(v6285)
  t801 = extract<31:24>(v6285)
  t802 = extract<23:16>(v6285)
  t803 = extract<15:8>(v6285)
  t804 = extract<63:56>(v6762)
  t805 = extract<55:48>(v6762)
  t806 = extract<47:40>(v6762)
  t807 = extract<39:32>(v6762)
  t808 = extract<31:24>(v6762)
  t809 = extract<23:16>(v6762)
  t810 = extract<15:8>(v6762)
  t811 = extract<63:56>(v6777)
  t812 = extract<55:48>(v6777)
  t813 = extract<47:40>(v6777)
  t814 = extract<39:32>(v6777)
  t815 = extract<31:24>(v6777)
  t816 = extract<23:16>(v6777)
  t817 = extract<15:8>(v6777)
  t818 = extract<63:56>(v6794)
  t819 = extract<55:48>(v6794)
  t820 = extract<47:40>(v6794)
  t821 = extract<39:32>(v6794)
  t822 = extract<31:24>(v6794)
  t823 = extract<23:16>(v6794)
  t824 = extract<15:8>(v6794)
  t825 = extract<63:56>(v6819)
  t826 = extract<55:48>(v6819)
  t827 = extract<47:40>(v6819)
  t828 = extract<39:32>(v6819)
  t829 = extract<31:24>(v6819)
  t830 = extract<23:16>(v6819)
  t831 = extract<15:8>(v6819)
  t832 = extract<63:56>(v6842)
  t833 = extract<55:48>(v6842)
  t834 = extract<47:40>(v6842)
  t835 = extract<39:32>(v6842)
  t836 = extract<31:24>(v6842)
  t837 = extract<23:16>(v6842)
  t838 = extract<15:8>(v6842)
  t839 = extract<63:56>(v6863)
  t840 = extract<55:48>(v6863)
  t841 = extract<47:40>(v6863)
  t842 = extract<39:32>(v6863)
  t843 = extract<31:24>(v6863)
  t844 = extract<23:16>(v6863)
  t845 = extract<15:8>(v6863)
  t846 = extract<63:56>(v6882)
  t847 = extract<55:48>(v6882)
  t848 = extract<47:40>(v6882)
  t849 = extract<39:32>(v6882)
  t850 = extract<31:24>(v6882)
  t851 = extract<23:16>(v6882)
  t852 = extract<15:8>(v6882)
  t853 = extract<63:56>(v6920)
  t854 = extract<55:48>(v6920)
  t855 = extract<47:40>(v6920)
  t856 = extract<39:32>(v6920)
  t857 = extract<31:24>(v6920)
  t858 = extract<23:16>(v6920)
  t859 = extract<15:8>(v6920)
  t860 = extract<63:56>(v6941)
  t861 = extract<55:48>(v6941)
  t862 = extract<47:40>(v6941)
  t863 = extract<39:32>(v6941)
  t864 = extract<31:24>(v6941)
  t865 = extract<23:16>(v6941)
  t866 = extract<15:8>(v6941)
  t867 = (extract<31:0>(v7026) & 0x1)
  t868 = extract<63:56>(v7029)
  t869 = extract<55:48>(v7029)
  t870 = extract<47:40>(v7029)
  t871 = extract<39:32>(v7029)
  t872 = extract<31:24>(v7028)
  t873 = extract<23:16>(v7028)
  t874 = extract<15:8>(v7028)
  t875 = extract<63:56>(v7141)
  t876 = extract<55:48>(v7141)
  t877 = extract<47:40>(v7141)
  t878 = extract<39:32>(v7141)
  t879 = extract<31:24>(v7141)
  t880 = extract<23:16>(v7141)
  t881 = extract<15:8>(v7141)
  t882 = (v8029 - v8036)
  t883 = (v8119 - v8126)
  t884 = ((v8134 == 1) ? 0x1 : 0x0)
  t885 = extract<63:56>(v8068)
  t886 = extract<55:48>(v8068)
  t887 = extract<47:40>(v8068)
  t888 = extract<39:32>(v8068)
  t889 = extract<31:24>(v8068)
  t890 = extract<23:16>(v8068)
  t891 = extract<15:8>(v8068)
  t892 = extract<31:0>(v8053)
  t893 = (v8221 - v8228)
  t894 = extract<31:0>(v8245)
  t895 = ((v8243 == 1) ? 0x1 : 0x0)
  t896 = extract<63:56>(v8308)
  t897 = extract<55:48>(v8308)
  t898 = extract<47:40>(v8308)
  t899 = extract<39:32>(v8308)
  t900 = extract<31:24>(v8308)
  t901 = extract<23:16>(v8308)
  t902 = extract<15:8>(v8308)
  t903 = extract<63:56>(v8422)
  t904 = extract<55:48>(v8422)
  t905 = extract<47:40>(v8422)
  t906 = extract<39:32>(v8422)
  t907 = extract<31:24>(v8422)
  t908 = extract<23:16>(v8422)
  t909 = extract<15:8>(v8422)
  t910 = extract<63:56>(v8483)
  t911 = extract<55:48>(v8483)
  t912 = extract<47:40>(v8483)
  t913 = extract<39:32>(v8483)
  t914 = extract<31:24>(v8483)
  t915 = extract<23:16>(v8483)
  t916 = extract<15:8>(v8483)
  t917 = (0x2a01c72f & extract<31:0>(v8722))
  t918 = (v8724 + v8724)
  t919 = extract<31:0>((v8712 + v8722))
  t920 = (v8741 - v8732)
  t921 = (0x7ac64215 & extract<31:0>(v3968))
  t922 = (v8741 & 0x3ffffff)
  t923 = (v8746 & 0x3ffffff)
  t924 = (0x3d63210a + extract<31:0>(v8819))
  t925 = (0x201c72f - v8783)
  t926 = (v8791 - v8783)
  t927 = (v8821 + extract<31:0>(v8845))
  t928 = (v8864 & 0x3ffffff)
  t929 = (v8864 - v8764)
  t930 = (v8883 - extract<31:0>(v8862))
  t931 = (0x3ffffff & v8892)
  t932 = (0xb9e & extract<31:0>(v4102))
  t933 = (0x163210a - v8875)
  t934 = (extract<31:0>(v8819) + extract<31:0>(v8845))
  t935 = (v8964 & 0x3ffffff)
  t936 = (extract<31:0>(v8987) & extract<31:0>(v8845))
  t937 = (v8989 | extract<31:0>(v8962))
  t938 = (v8901 - v8875)
  t939 = extract<63:56>(v9028)
  t940 = extract<55:48>(v9028)
  t941 = extract<47:40>(v9028)
  t942 = extract<39:32>(v9028)
  t943 = extract<31:24>(v9028)
  t944 = extract<23:16>(v9028)
  t945 = extract<15:8>(v9028)
  t946 = extract<63:56>(v8582)
  t947 = extract<55:48>(v8582)
  t948 = extract<47:40>(v8582)
  t949 = extract<39:32>(v8582)
  t950 = extract<31:24>(v8582)
  t951 = extract<23:16>(v8582)
  t952 = extract<15:8>(v8582)
  t953 = extract<63:56>(v8693)
  t954 = extract<55:48>(v8693)
  t955 = extract<47:40>(v8693)
  t956 = extract<39:32>(v8693)
  t957 = extract<31:24>(v8693)
  t958 = extract<23:16>(v8693)
  t959 = extract<15:8>(v8693)
  t960 = (v8764 + extract<31:0>(v8862))
  t961 = -(v9080)
  t962 = (v9089 & 0x3ffffff)
  t963 = (extract<31:0>(v9112) & extract<31:0>(v8862))
  t964 = (v9114 | extract<31:0>(v9063))
  t965 = (v9122 + v8932)
  t966 = (0x5cf + extract<31:0>(v4080))
  t967 = (v9139 + v8997)
  t968 = (v9148 - v9130)
  t969 = concat(extract<31:0>((v6160 >> 0x60)), extract<31:0>((v6160 >> 0x40)), extract<31:0>((v6160 >> 0x60)), extract<31:0>((v6160 >> 0x40)))
  t970 = extract<63:56>(v9306)
  t971 = extract<55:48>(v9306)
  t972 = extract<47:40>(v9306)
  t973 = extract<39:32>(v9306)
  t974 = extract<31:24>(v9306)
  t975 = extract<23:16>(v9306)
  t976 = extract<15:8>(v9306)
  t977 = extract<63:56>(v9496)
  t978 = extract<55:48>(v9496)
  t979 = extract<47:40>(v9496)
  t980 = extract<39:32>(v9496)
  t981 = extract<31:24>(v9496)
  t982 = extract<23:16>(v9496)
  t983 = extract<15:8>(v9496)
  t984 = concat(extract<31:0>((v6157 >> 0x60)), extract<31:0>((v6157 >> 0x40)), extract<31:0>((v6157 >> 0x60)), extract<31:0>((v6157 >> 0x40)))
  t985 = concat(extract<31:0>((v6154 >> 0x60)), extract<31:0>((v6154 >> 0x40)), extract<31:0>((v6154 >> 0x60)), extract<31:0>((v6154 >> 0x40)))
  t986 = extract<31:0>(v8068)
  t987 = extract<63:56>(v9776)
  t988 = extract<55:48>(v9776)
  t989 = extract<47:40>(v9776)
  t990 = extract<39:32>(v9776)
  t991 = extract<31:24>(v9776)
  t992 = extract<23:16>(v9776)
  t993 = extract<15:8>(v9776)
  t994 = extract<63:56>(v9830)
  t995 = extract<55:48>(v9830)
  t996 = extract<47:40>(v9830)
  t997 = extract<39:32>(v9830)
  t998 = extract<31:24>(v9830)
  t999 = extract<23:16>(v9830)
  t1000 = extract<15:8>(v9830)
  t1001 = extract<63:56>(v9857)
  t1002 = extract<55:48>(v9857)
  t1003 = extract<47:40>(v9857)
  t1004 = extract<39:32>(v9857)
  t1005 = extract<31:24>(v9857)
  t1006 = extract<23:16>(v9857)
  t1007 = extract<15:8>(v9857)
  t1008 = extract<63:56>(v9892)
  t1009 = extract<55:48>(v9892)
  t1010 = extract<47:40>(v9892)
  t1011 = extract<39:32>(v9892)
  t1012 = extract<31:24>(v9892)
  t1013 = extract<23:16>(v9892)
  t1014 = extract<15:8>(v9892)
  t1015 = extract<63:56>(v9947)
  t1016 = extract<55:48>(v9947)
  t1017 = extract<47:40>(v9947)
  t1018 = extract<39:32>(v9947)
  t1019 = extract<31:24>(v9947)
  t1020 = extract<23:16>(v9947)
  t1021 = extract<15:8>(v9947)
  t1022 = extract<63:56>(v10087)
  t1023 = extract<55:48>(v10087)
  t1024 = extract<47:40>(v10087)
  t1025 = extract<39:32>(v10087)
  t1026 = extract<31:24>(v10087)
  t1027 = extract<23:16>(v10087)
  t1028 = extract<15:8>(v10087)
  t1029 = extract<63:56>(v10532)
  t1030 = extract<55:48>(v10532)
  t1031 = extract<47:40>(v10532)
  t1032 = extract<39:32>(v10532)
  t1033 = extract<31:24>(v10532)
  t1034 = extract<23:16>(v10532)
  t1035 = extract<15:8>(v10532)
  t1036 = extract<63:56>(v10508)
  t1037 = extract<55:48>(v10508)
  t1038 = extract<47:40>(v10508)
  t1039 = extract<39:32>(v10508)
  t1040 = extract<31:24>(v10508)
  t1041 = extract<23:16>(v10508)
  t1042 = extract<15:8>(v10508)
  t1043 = extract<63:56>(v10530)
  t1044 = extract<55:48>(v10530)
  t1045 = extract<47:40>(v10530)
  t1046 = extract<39:32>(v10530)
  t1047 = extract<31:24>(v10530)
  t1048 = extract<23:16>(v10530)
  t1049 = extract<15:8>(v10530)
  t1050 = extract<63:56>(v10516)
  t1051 = extract<55:48>(v10516)
  t1052 = extract<47:40>(v10516)
  t1053 = extract<39:32>(v10516)
  t1054 = extract<31:24>(v10516)
  t1055 = extract<23:16>(v10516)
  t1056 = extract<15:8>(v10516)
  t1057 = extract<63:56>(v10548)
  t1058 = extract<55:48>(v10548)
  t1059 = extract<47:40>(v10548)
  t1060 = extract<39:32>(v10548)
  t1061 = extract<31:24>(v10548)
  t1062 = extract<23:16>(v10548)
  t1063 = extract<15:8>(v10548)
  t1064 = extract<63:56>(v10546)
  t1065 = extract<55:48>(v10546)
  t1066 = extract<47:40>(v10546)
  t1067 = extract<39:32>(v10546)
  t1068 = extract<31:24>(v10546)
  t1069 = extract<23:16>(v10546)
  t1070 = extract<15:8>(v10546)
  t1071 = (v10828 - 0x40)
  t1072 = (v10828 - 0x320)
  t1073 = extract<63:56>(v10763)
  t1074 = extract<55:48>(v10763)
  t1075 = extract<47:40>(v10763)
  t1076 = extract<39:32>(v10763)
  t1077 = extract<31:24>(v10763)
  t1078 = extract<23:16>(v10763)
  t1079 = extract<15:8>(v10763)
  t1080 = extract<63:56>(v10828)
  t1081 = extract<55:48>(v10828)
  t1082 = extract<47:40>(v10828)
  t1083 = extract<39:32>(v10828)
  t1084 = extract<31:24>(v10828)
  t1085 = extract<23:16>(v10828)
  t1086 = extract<15:8>(v10828)
  t1087 = extract<63:56>(v10765)
  t1088 = extract<55:48>(v10765)
  t1089 = extract<47:40>(v10765)
  t1090 = extract<39:32>(v10765)
  t1091 = extract<31:24>(v10765)
  t1092 = extract<23:16>(v10765)
  t1093 = extract<15:8>(v10765)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400127d4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a794db: mov rbp, rsp
    rbp = v2796;

    // 0x142a794ea: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x142a79500: mov rdx, rsi
    rdx = v2818;

    // 0x142a79503: mov rdi, rsi
    rdi = v2818;

    // 0x142a79525: mov rdx, rdi
    rdx = v2844;

    // 0x142a79546: or rax, rcx
    rax = v2948;

    // 0x142a79549: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2757;

    // 0x142a79572: mov rdx, r10
    rdx = v2820;

    // 0x142a79575: sub rdx, rax
    rdx = t1;

    // 0x142a79585: add rsi, rdx
    rsi = t2;

    // 0x142a79588: imul rsi, r11
    rsi = v3012;

    // 0x142a795a2: mov rdi, rdx
    rdi = v3052;

    // 0x142a795a9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a795be: add rax, rsi
    rax = t3;

    // 0x142a795c1: sub rcx, rsi
    rcx = t4;

    // 0x142a795c4: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142a795d4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142a795e0: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142a79604: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142a79613: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142a79640: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142a7966d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142a7967c: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142a7968b: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142a7969a: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x142a796a2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142a796b1: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x142a796c0: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x142a796cf: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x142a796e5: mov rsi, rax
    rsi = v3348;

    // 0x142a796e8: mov rdi, rax
    rdi = v3348;

    // 0x142a796eb: xor rsi, rdx
    rsi = v3350;

    // 0x142a796f2: mov rcx, rsi
    rcx = v3363;

    // 0x142a796f9: mov rax, rsi
    rax = v3363;

    // 0x142a79714: mov rsi, rdi
    rsi = v3354;

    // 0x142a79717: mov r14, rdi
    r14 = v3354;

    // 0x142a7971a: xor rsi, rdx
    rsi = v3403;

    // 0x142a79721: mov rcx, rsi
    rcx = v3416;

    // 0x142a79728: mov rdi, rsi
    rdi = v3416;

    // 0x142a7973c: mov rbx, rdi
    rbx = v3452;

    // 0x142a79756: mov rdx, r14
    rdx = v3407;

    // 0x142a79759: mov r13, r14
    r13 = v3407;

    // 0x142a79760: xor rdx, rax
    rdx = v3474;

    // 0x142a79767: mov rcx, rdx
    rcx = v3498;

    // 0x142a7976e: mov rsi, rdx
    rsi = v3498;

    // 0x142a79782: mov r14, rbx
    r14 = v3463;

    // 0x142a797c2: add r9, rax
    r9 = t5;

    // 0x142a797e0: sub rdx, r10
    rdx = t6;

    // 0x142a797f2: or rcx, rdi
    rcx = v3467;

    // 0x142a79802: mov r8, r13
    r8 = v3478;

    // 0x142a79805: xor r8, rdi
    r8 = v3683;

    // 0x142a7980c: mov rcx, r8
    rcx = v3694;

    // 0x142a79813: mov r9, r8
    r9 = v3694;

    // 0x142a79842: lea rdi, [rax + rdx]
    rdi = t7;

    // 0x142a79846: imul rdi, rcx
    rdi = v3773;

    // 0x142a79855: sub rcx, r10
    rcx = t8;

    // 0x142a79858: add rax, rcx
    rax = t9;

    // 0x142a7985b: sub rax, rdi
    rax = t10;

    // 0x142a7985e: add rsi, r10
    rsi = t11;

    // 0x142a79861: add rsi, rdi
    rsi = t12;

    // 0x142a79864: imul rax, r11
    rax = v3808;

    // 0x142a79868: add rsi, rax
    rsi = t13;

    // 0x142a7986b: mov r13, r15
    r13 = v3305;

    // 0x142a7986e: mov r8d, r13d
    r8 = t14;

    // 0x142a79876: and r8d, ebx
    r8 = t15;

    // 0x142a7987f: mov eax, r13d
    rax = t16;

    // 0x142a79882: and eax, r10d
    rax = t17;

    // 0x142a79885: add eax, eax
    rax = t18;

    // 0x142a79887: add r10d, r13d
    r10 = t19;

    // 0x142a7988a: and r10d, ebx
    r10 = t20;

    // 0x142a7988d: neg eax
    rax = t21;

    // 0x142a7988f: add eax, r15d
    rax = t22;

    // 0x142a79892: add eax, 0x1976f9d
    rax = t23;

    // 0x142a79897: and eax, ebx
    rax = t24;

    // 0x142a79899: mov r11, r15
    r11 = v3305;

    // 0x142a7989c: shr r11, 0x1a
    r11 = t25;

    // 0x142a798a0: mov edi, r11d
    rdi = t26;

    // 0x142a798a7: and edi, ebx
    rdi = t27;

    // 0x142a798af: mov rbx, r13
    rbx = v3844;

    // 0x142a798b2: shr rbx, 0x19
    rbx = t28;

    // 0x142a798ba: mov r9d, ebx
    r9 = t29;

    // 0x142a798bd: and r9d, 0xb60814
    r9 = t30;

    // 0x142a798c9: seta bl
    rbx = t31;

    // 0x142a798cf: mov r8d, r11d
    r8 = t32;

    // 0x142a798d2: adc r8d, 0x25b040a
    r8 = t33;

    // 0x142a798d9: mov r10d, r8d
    r10 = t33;

    // 0x142a798dc: sub r10d, r9d
    r10 = t34;

    // 0x142a798df: sub r10d, ebx
    r10 = t35;

    // 0x142a798e2: mov r11d, r10d
    r11 = t35;

    // 0x142a798e5: shl r10, 0x1a
    r10 = t36;

    // 0x142a798e9: or rax, r10
    rax = t37;

    // 0x142a798ec: and r11d, r15d
    r11 = t38;

    // 0x142a798ef: mov r10, r13
    r10 = v3844;

    // 0x142a798f2: shr r10, 0x34
    r10 = t39;

    // 0x142a798f6: mov r14, r10
    r14 = v4080;

    // 0x142a798fd: mov r10, r13
    r10 = v3844;

    // 0x142a79900: shr r10, 0x33
    r10 = t40;

    // 0x142a79908: and r10d, 0xba7
    r10 = t41;

    // 0x142a7990f: and r8d, r15d
    r8 = t42;

    // 0x142a79918: seta r15b
    r15 = t43;

    // 0x142a7991f: or r9d, ebx
    r9 = t44;

    // 0x142a79922: sete r11b
    r11 = t45;

    // 0x142a79926: and r11d, ebx
    r11 = t46;

    // 0x142a79929: or r11d, r15d
    r11 = t47;

    // 0x142a7992c: add r11d, r10d
    r11 = t48;

    // 0x142a79932: mov edi, r14d
    rdi = t49;

    // 0x142a79935: adc di, 0
    rdi = t50;

    // 0x142a79939: sub edi, r11d
    rdi = t51;

    // 0x142a7993c: add edi, 0x5d3
    rdi = t52;

    // 0x142a79942: shl rdi, 0x34
    rdi = t53;

    // 0x142a79950: and rax, r14
    rax = t54;

    // 0x142a79953: or rax, rdi
    rax = t55;

    // 0x142a79960: mov r14, qword ptr [rbp - 0x38]
    r14 = v2962;

    // 0x142a79974: lea r9, [r8 + rdx]
    r9 = t56;

    // 0x142a79978: imul r9, qword ptr [rbp - 0x48]
    r9 = v4276;

    // 0x142a7997d: add r8, rcx
    r8 = t57;

    // 0x142a79980: sub r8, r9
    r8 = t58;

    // 0x142a79983: add rdi, qword ptr [rbp - 0x78]
    rdi = t59;

    // 0x142a79987: add rdi, r9
    rdi = t60;

    // 0x142a7998a: imul r8, qword ptr [rbp - 0x10]
    r8 = v4290;

    // 0x142a7998f: add rdi, r8
    rdi = t61;

    // 0x142a79996: mov r8d, r13d
    r8 = t62;

    // 0x142a79999: and r8d, 0x1c72f
    r8 = t63;

    // 0x142a799a0: add r8d, r8d
    r8 = t64;

    // 0x142a799a9: lea ebx, [r10 + r13]
    rbx = t65;

    // 0x142a799b3: and ebx, r9d
    rbx = t66;

    // 0x142a799b6: neg r8d
    r8 = t67;

    // 0x142a799b9: add r8d, r13d
    r8 = t68;

    // 0x142a799bc: add r8d, 0x201c72f
    r8 = t69;

    // 0x142a799c3: and r8d, r9d
    r8 = t70;

    // 0x142a799c6: mov r9, qword ptr [rbp - 0x68]
    r9 = v3968;

    // 0x142a799ca: and r9d, 0x2c64215
    r9 = t71;

    // 0x142a799d7: setb r11b
    r11 = t72;

    // 0x142a799e1: seta r10b
    r10 = t73;

    // 0x142a799f3: mov rax, qword ptr [rbp - 0x60]
    rax = v3935;

    // 0x142a799f7: lea esi, [r11 + rax]
    rsi = t74;

    // 0x142a79a08: lea r15d, [rsi + r12]
    r15 = t75;

    // 0x142a79a0c: mov eax, r15d
    rax = t75;

    // 0x142a79a0f: sub r15d, r9d
    r15 = t76;

    // 0x142a79a12: sub r15d, r10d
    r15 = t77;

    // 0x142a79a15: mov ebx, r15d
    rbx = t77;

    // 0x142a79a18: shl r15, 0x1a
    r15 = t78;

    // 0x142a79a1c: or r8, r15
    r8 = t79;

    // 0x142a79a25: and eax, r15d
    rax = t80;

    // 0x142a79a28: and ebx, r15d
    rbx = t81;

    // 0x142a79a2b: mov r15, qword ptr [rbp - 0x70]
    r15 = v4102;

    // 0x142a79a2f: and r15d, 0xb9e
    r15 = t82;

    // 0x142a79a3f: sete r13b
    r13 = t83;

    // 0x142a79a43: and r13d, r11d
    r13 = t84;

    // 0x142a79a4b: setb sil
    rsi = t85;

    // 0x142a79a4f: or esi, r13d
    rsi = t86;

    // 0x142a79a52: add r9d, r10d
    r9 = t87;

    // 0x142a79a55: neg r9d
    r9 = t88;

    // 0x142a79a62: sete r11b
    r11 = t89;

    // 0x142a79a66: and r11d, r10d
    r11 = t90;

    // 0x142a79a6e: seta r9b
    r9 = t91;

    // 0x142a79a72: or r9d, r11d
    r9 = t92;

    // 0x142a79a75: or r9d, r15d
    r9 = t93;

    // 0x142a79a78: add esi, dword ptr [rbp - 0x58]
    rsi = t94;

    // 0x142a79a7b: sub esi, r9d
    rsi = t95;

    // 0x142a79a7e: add esi, 0x5cf
    rsi = t96;

    // 0x142a79a84: shl rsi, 0x34
    rsi = t97;

    // 0x142a79a92: and r8, rax
    r8 = t98;

    // 0x142a79a95: or r8, rsi
    r8 = t99;

    // 0x142a79acd: mov r13, r14
    r13 = v4257;

    // 0x142a79ad0: sub rdx, rdi
    rdx = t100;

    // 0x142a79add: add rdx, rsi
    rdx = t101;

    // 0x142a79ae0: imul rdx, qword ptr [rbp - 0x48]
    rdx = v4776;

    // 0x142a79ae5: lea r8, [rdi + rdx]
    r8 = t102;

    // 0x142a79ae9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3188;

    // 0x142a79af0: sub r9, r8
    r9 = t103;

    // 0x142a79af3: mov r10, qword ptr [rbp - 0x78]
    r10 = v2820;

    // 0x142a79af7: sub r9, r10
    r9 = t104;

    // 0x142a79afa: add rax, r9
    rax = t105;

    // 0x142a79afd: mov r14, qword ptr [rbp - 0x10]
    r14 = v2981;

    // 0x142a79b01: imul rax, r14
    rax = v4810;

    // 0x142a79b05: sub rcx, r8
    rcx = t106;

    // 0x142a79b08: sub rcx, rax
    rcx = t107;

    // 0x142a79b0b: add rcx, rsi
    rcx = t108;

    // 0x142a79b27: mov r11, r9
    r11 = v4869;

    // 0x142a79b3b: mov r9, r10
    r9 = v4800;

    // 0x142a79b3e: imul r9, rsi
    r9 = t109;

    // 0x142a79b49: sub r9, r8
    r9 = t110;

    // 0x142a79b59: add r9, r8
    r9 = t111;

    // 0x142a79b5c: sub r9, rax
    r9 = t112;

    // 0x142a79b5f: sub r9, rcx
    r9 = v4928;

    // 0x142a79b6c: add r8, r9
    r8 = t113;

    // 0x142a79b6f: add rdi, r10
    rdi = t114;

    // 0x142a79b72: add rdi, rdx
    rdi = t115;

    // 0x142a79b75: add rdi, rax
    rdi = t116;

    // 0x142a79b78: add rdi, rcx
    rdi = v4970;

    // 0x142a79b7f: add rdi, r8
    rdi = v4978;

    // 0x142a79b82: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3844;

    // 0x142a79b86: mov eax, ecx
    rax = t117;

    // 0x142a79b88: and eax, 0x18c153d
    rax = t118;

    // 0x142a79b8d: add eax, eax
    rax = t119;

    // 0x142a79b94: lea ebx, [rcx + rdx]
    rbx = t120;

    // 0x142a79b9d: and ebx, r8d
    rbx = t121;

    // 0x142a79ba0: neg eax
    rax = t122;

    // 0x142a79ba2: add eax, ecx
    rax = t123;

    // 0x142a79ba4: add eax, 0x38c153d
    rax = t124;

    // 0x142a79ba9: and eax, r8d
    rax = t125;

    // 0x142a79bac: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3968;

    // 0x142a79bb0: and ecx, 0x19af447
    rcx = t126;

    // 0x142a79bbb: setb r8b
    r8 = t127;

    // 0x142a79bc3: seta dl
    rdx = t128;

    // 0x142a79bc6: mov r9, qword ptr [rbp - 0x60]
    r9 = v3935;

    // 0x142a79bca: lea r11d, [r8 + r9]
    r11 = t129;

    // 0x142a79bd4: lea ebx, [r11 + r9]
    rbx = t130;

    // 0x142a79bd8: mov r10d, ebx
    r10 = t130;

    // 0x142a79bdb: sub ebx, ecx
    rbx = t131;

    // 0x142a79bdd: sub ebx, edx
    rbx = t132;

    // 0x142a79bdf: mov r15d, ebx
    r15 = t132;

    // 0x142a79be2: shl rbx, 0x1a
    rbx = t133;

    // 0x142a79be6: or rax, rbx
    rax = t134;

    // 0x142a79bee: and r10d, ebx
    r10 = t135;

    // 0x142a79bf1: and r15d, ebx
    r15 = t136;

    // 0x142a79bf4: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4102;

    // 0x142a79bf8: and ebx, 0xdbd
    rbx = t137;

    // 0x142a79c04: setb r12b
    r12 = t138;

    // 0x142a79c12: sete r9b
    r9 = t139;

    // 0x142a79c16: and r9d, r8d
    r9 = t140;

    // 0x142a79c19: or r9d, r12d
    r9 = t141;

    // 0x142a79c22: seta r8b
    r8 = t142;

    // 0x142a79c26: add ecx, edx
    rcx = t143;

    // 0x142a79c28: neg ecx
    rcx = t144;

    // 0x142a79c33: sete r10b
    r10 = t145;

    // 0x142a79c37: and r10d, edx
    r10 = t146;

    // 0x142a79c3a: or r10d, r8d
    r10 = t147;

    // 0x142a79c3d: add r10d, ebx
    r10 = t148;

    // 0x142a79c40: add r9d, dword ptr [rbp - 0x58]
    r9 = t149;

    // 0x142a79c44: sub r9d, r10d
    r9 = t150;

    // 0x142a79c47: add r9d, 0xede
    r9 = t151;

    // 0x142a79c4e: shl r9, 0x34
    r9 = t152;

    // 0x142a79c5c: and rax, rcx
    rax = t153;

    // 0x142a79c5f: or rax, r9
    rax = t154;

    // 0x142a79c76: sub rcx, rax
    rcx = t155;

    // 0x142a79c83: add rdx, rcx
    rdx = t156;

    // 0x142a79c86: imul rdx, r14
    rdx = v5390;

    // 0x142a79c97: sub rcx, rax
    rcx = t157;

    // 0x142a79c9a: add rax, rdx
    rax = t158;

    // 0x142a79c9d: sub rcx, rdx
    rcx = t159;

    // 0x142a79caa: add rdx, rcx
    rdx = t160;

    // 0x142a79cad: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4869;

    // 0x142a79cb8: add rdx, rax
    rdx = v5419;

    // 0x142a79d1a: imul rsi, qword ptr [rbp - 0x78]
    rsi = t161;

    // 0x142a79d26: sub rsi, r9
    rsi = t162;

    // 0x142a79d29: add r15, rsi
    r15 = t163;

    // 0x142a79d2c: add r14, rsi
    r14 = t164;

    // 0x142a79d2f: add r10, rsi
    r10 = t165;

    // 0x142a79d3c: mov rcx, r13
    rcx = v4764;

    // 0x142a79d9a: mov r8, qword ptr [rbp - 0x50]
    r8 = v3407;

    // 0x142a79d9e: mov rdi, r8
    rdi = v5644;

    // 0x142a79da1: xor rdi, rsi
    rdi = v5642;

    // 0x142a79da8: mov rcx, rdi
    rcx = v5655;

    // 0x142a79daf: mov rax, rdi
    rax = v5655;

    // 0x142a79dd7: mov rsi, r8
    rsi = v5644;

    // 0x142a79dda: xor rsi, rdx
    rsi = v5705;

    // 0x142a79de1: mov rcx, rsi
    rcx = v5716;

    // 0x142a79de8: mov rdi, rsi
    rdi = v5716;

    // 0x142a79e03: mov rcx, r11
    rcx = v5445;

    // 0x142a79e64: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3844;

    // 0x142a79e68: mov eax, edx
    rax = t166;

    // 0x142a79e6a: and eax, 0xc686a9
    rax = t167;

    // 0x142a79e6f: add eax, eax
    rax = t168;

    // 0x142a79e76: lea edi, [rdx + rcx]
    rdi = t169;

    // 0x142a79e7e: and edi, esi
    rdi = t170;

    // 0x142a79e80: neg eax
    rax = t171;

    // 0x142a79e82: lea r9d, [rdx + rax]
    r9 = t172;

    // 0x142a79e86: add r9d, 0x2c686a9
    r9 = t173;

    // 0x142a79e8d: and r9d, esi
    r9 = t174;

    // 0x142a79e90: mov rax, qword ptr [rbp - 0x68]
    rax = v3968;

    // 0x142a79e94: mov ebx, eax
    rbx = t175;

    // 0x142a79e96: and ebx, 0x27c2cd
    rbx = t176;

    // 0x142a79ea1: setb r8b
    r8 = t177;

    // 0x142a79eab: seta r13b
    r13 = t178;

    // 0x142a79eaf: mov rax, qword ptr [rbp - 0x60]
    rax = v3935;

    // 0x142a79eb3: lea edi, [r8 + rax]
    rdi = t179;

    // 0x142a79ebc: lea r12d, [rdi + rax]
    r12 = t180;

    // 0x142a79ec0: mov edx, r12d
    rdx = t180;

    // 0x142a79ec3: sub r12d, ebx
    r12 = t181;

    // 0x142a79ec6: sub r12d, r13d
    r12 = t182;

    // 0x142a79ec9: mov esi, r12d
    rsi = t182;

    // 0x142a79ecc: shl r12, 0x1a
    r12 = t183;

    // 0x142a79ed0: or r9, r12
    r9 = t184;

    // 0x142a79ed8: and edx, ecx
    rdx = t185;

    // 0x142a79eda: and esi, ecx
    rsi = t186;

    // 0x142a79edc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4102;

    // 0x142a79ee0: mov r12d, ecx
    r12 = t187;

    // 0x142a79ee3: and r12d, 0xaee
    r12 = t188;

    // 0x142a79eee: setb cl
    rcx = t189;

    // 0x142a79ef9: sete al
    rax = t190;

    // 0x142a79efc: and eax, r8d
    rax = t191;

    // 0x142a79eff: or eax, ecx
    rax = t192;

    // 0x142a79f0c: movdqu xmm0, xmmword ptr [r15 + rdx]
    zmm0 = t193;

    // 0x142a79f12: movdqu xmm1, xmmword ptr [r14 + rdx]
    zmm1 = t194;

    // 0x142a79f18: movdqu xmm2, xmmword ptr [r10 + rdx]
    zmm2 = t195;

    // 0x142a79f1e: seta cl
    rcx = t196;

    // 0x142a79f23: add ebx, r13d
    rbx = t197;

    // 0x142a79f26: sete dl
    rdx = t198;

    // 0x142a79f29: and edx, r13d
    rdx = t199;

    // 0x142a79f2c: or edx, ecx
    rdx = t200;

    // 0x142a79f2e: or edx, r12d
    rdx = t201;

    // 0x142a79f31: add eax, dword ptr [rbp - 0x58]
    rax = t202;

    // 0x142a79f34: sub eax, edx
    rax = t203;

    // 0x142a79f36: add eax, 0x577
    rax = t204;

    // 0x142a79f3b: shl rax, 0x34
    rax = t205;

    // 0x142a79f49: and r9, rcx
    r9 = t206;

    // 0x142a79f4c: or r9, rax
    r9 = t207;

    // 0x142a79f7f: imul rax, r9
    rax = t208;

    // 0x142a79f94: add r15, rax
    r15 = t209;

    // 0x142a79f97: add r15, rcx
    r15 = t210;

    // 0x142a79fa4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2962;

    // 0x142a7a019: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3407;

    // 0x142a7a01d: xor rsi, rdx
    rsi = v6420;

    // 0x142a7a024: mov rcx, rsi
    rcx = v6431;

    // 0x142a7a02b: mov rdi, rsi
    rdi = v6431;

    // 0x142a7a054: mov r12, qword ptr [rbp - 0x108]
    r12 = v3136;

    // 0x142a7a05b: mov rdi, r12
    rdi = v6499;

    // 0x142a7a05e: xor rdi, rdx
    rdi = t211;

    // 0x142a7a061: imul rdi, rdx
    rdi = t212;

    // 0x142a7a065: mov rcx, rdi
    rcx = v6510;

    // 0x142a7a068: shr rcx, 0x3c
    rcx = t213;

    // 0x142a7a06c: mov rsi, rdi
    rsi = v6510;

    // 0x142a7a06f: shr rsi, 0x20
    rsi = t214;

    // 0x142a7a073: shr rsi, cl
    rsi = t215;

    // 0x142a7a080: mov rbx, r12
    rbx = v6499;

    // 0x142a7a083: xor rbx, r8
    rbx = t216;

    // 0x142a7a086: imul rbx, r8
    rbx = t217;

    // 0x142a7a08a: mov rcx, rbx
    rcx = v6550;

    // 0x142a7a08d: shr rcx, 0x3c
    rcx = t218;

    // 0x142a7a091: mov r11, rbx
    r11 = v6550;

    // 0x142a7a094: shr r11, 0x20
    r11 = t219;

    // 0x142a7a098: shr r11, cl
    r11 = t220;

    // 0x142a7a09b: xor rsi, rdi
    rsi = t221;

    // 0x142a7a09e: imul rsi, rdx
    rsi = t222;

    // 0x142a7a0a2: xor r11, rbx
    r11 = t223;

    // 0x142a7a0a5: imul r11, r8
    r11 = t224;

    // 0x142a7a0a9: xor rsi, r11
    rsi = t225;

    // 0x142a7a0b6: xor rdx, rsi
    rdx = t226;

    // 0x142a7a0c3: mov rdi, r12
    rdi = v6499;

    // 0x142a7a0c6: xor rdi, rsi
    rdi = t227;

    // 0x142a7a0c9: imul rdi, rsi
    rdi = t228;

    // 0x142a7a0cd: mov rcx, rdi
    rcx = v6628;

    // 0x142a7a0d0: shr rcx, 0x3c
    rcx = t229;

    // 0x142a7a0d4: mov r8, rdi
    r8 = v6628;

    // 0x142a7a0d7: shr r8, 0x20
    r8 = t230;

    // 0x142a7a0db: shr r8, cl
    r8 = t231;

    // 0x142a7a0de: xor r8, rdi
    r8 = t232;

    // 0x142a7a0e1: imul r8, rsi
    r8 = t233;

    // 0x142a7a0e5: xor r8, r11
    r8 = t234;

    // 0x142a7a0f2: xor r14, r8
    r14 = t235;

    // 0x142a7a0ff: mov rdi, r12
    rdi = v6499;

    // 0x142a7a102: xor rdi, rsi
    rdi = t236;

    // 0x142a7a105: imul rdi, rsi
    rdi = t237;

    // 0x142a7a109: mov rcx, rdi
    rcx = v6695;

    // 0x142a7a10c: shr rcx, 0x3c
    rcx = t238;

    // 0x142a7a110: mov r8, rdi
    r8 = v6695;

    // 0x142a7a113: shr r8, 0x20
    r8 = t239;

    // 0x142a7a117: shr r8, cl
    r8 = t240;

    // 0x142a7a11a: or r14, rdx
    r14 = t241;

    // 0x142a7a11d: xor r8, rdi
    r8 = t242;

    // 0x142a7a120: imul r8, rsi
    r8 = t243;

    // 0x142a7a124: xor r8, r11
    r8 = t244;

    // 0x142a7a131: xor rcx, r8
    rcx = t245;

    // 0x142a7a13b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5814;

    // 0x142a7a142: mov rdx, qword ptr [rdx + rdi]
    rdx = v4716;

    // 0x142a7a14d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3755;

    // 0x142a7a151: imul r15, rsi
    r15 = v6310;

    // 0x142a7a15c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6285;

    // 0x142a7a163: sub r8, r15
    r8 = t246;

    // 0x142a7a16d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5837;

    // 0x142a7a174: mov rbx, qword ptr [rdx + rdi]
    rbx = v4716;

    // 0x142a7a178: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3600;

    // 0x142a7a17f: add rbx, rdx
    rbx = t247;

    // 0x142a7a189: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5860;

    // 0x142a7a18d: mov rbx, qword ptr [rbx + rdi]
    rbx = v4716;

    // 0x142a7a191: add rbx, r8
    rbx = t248;

    // 0x142a7a19b: mov r8, qword ptr [rbp - 0x28]
    r8 = v5883;

    // 0x142a7a19f: mov r8, qword ptr [r8 + rdi]
    r8 = v4716;

    // 0x142a7a1a7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4869;

    // 0x142a7a1b2: mov rax, qword ptr [rax + rdi]
    rax = v4716;

    // 0x142a7a1d0: mov rax, qword ptr [r9 + rdi]
    rax = v4716;

    // 0x142a7a1d4: add rax, rdx
    rax = t249;

    // 0x142a7a1de: mov rax, qword ptr [r10 + rdi]
    rax = v4716;

    // 0x142a7a1e2: add rax, rdx
    rax = t250;

    // 0x142a7a1fd: imul rdx, rsi
    rdx = v6962;

    // 0x142a7a201: mov r13, qword ptr [rbp - 0x38]
    r13 = v2962;

    // 0x142a7a208: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2981;

    // 0x142a7a21f: imul rax, rdi
    rax = v7000;

    // 0x142a7a225: or rcx, r14
    rcx = t251;

    // 0x142a7a228: sete dil
    rdi = t252;

    // 0x142a7a22c: and edi, esi
    rdi = t253;

    // 0x142a7a23c: xor r12, rsi
    r12 = t254;

    // 0x142a7a23f: imul r12, rsi
    r12 = t255;

    // 0x142a7a243: mov rcx, r12
    rcx = v7056;

    // 0x142a7a246: shr rcx, 0x3c
    rcx = t256;

    // 0x142a7a24a: mov r9, r12
    r9 = v7056;

    // 0x142a7a24d: shr r9, 0x20
    r9 = t257;

    // 0x142a7a251: shr r9, cl
    r9 = t258;

    // 0x142a7a254: xor r9, r12
    r9 = t259;

    // 0x142a7a257: imul r9, rsi
    r9 = t260;

    // 0x142a7a25b: xor r9, r11
    r9 = t261;

    // 0x142a7a261: sub r9, rax
    r9 = t262;

    // 0x142a7a26e: add rcx, r9
    rcx = t263;

    // 0x142a7a271: imul rcx, rdi
    rcx = t264;

    // 0x142a7a275: add rcx, rax
    rcx = t265;

    // 0x142a7a278: mov r8, rcx
    r8 = v7133;

    // 0x142a7a285: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3333;

    // 0x142a7a28c: mov rsi, r14
    rsi = v7145;

    // 0x142a7a296: mov rcx, rsi
    rcx = v7156;

    // 0x142a7a29d: mov rax, rsi
    rax = v7156;

    // 0x142a7a2b1: mov r9, r14
    r9 = v7145;

    // 0x142a7a2bb: mov rcx, r9
    rcx = v7196;

    // 0x142a7a2c2: mov r10, r9
    r10 = v7196;

    // 0x142a7a2f4: mov rdi, r14
    rdi = v7145;

    // 0x142a7a2fe: mov rcx, rdi
    rcx = v7274;

    // 0x142a7a305: mov r9, rdi
    r9 = v7274;

    // 0x142a7a330: mov r9, r14
    r9 = v7145;

    // 0x142a7a33a: mov rcx, r9
    rcx = v7341;

    // 0x142a7a341: mov r10, r9
    r10 = v7341;

    // 0x142a7a368: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3052;

    // 0x142a7a379: sub r9, r8
    r9 = t266;

    // 0x142a7a387: mov r12, r9
    r12 = v7438;

    // 0x142a7a39d: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3320;

    // 0x142a7a3a4: mov rsi, r15
    rsi = v7462;

    // 0x142a7a3ae: mov rcx, rsi
    rcx = v7473;

    // 0x142a7a3b5: mov rdi, rsi
    rdi = v7473;

    // 0x142a7a3cc: mov r11, r15
    r11 = v7462;

    // 0x142a7a3d6: mov rcx, r11
    rcx = v7520;

    // 0x142a7a3dd: mov rsi, r11
    rsi = v7520;

    // 0x142a7a3ff: mov r10, r15
    r10 = v7462;

    // 0x142a7a409: mov rcx, r10
    rcx = v7582;

    // 0x142a7a410: mov r11, r10
    r11 = v7582;

    // 0x142a7a44b: mov r11, r15
    r11 = v7462;

    // 0x142a7a455: mov rcx, r11
    rcx = v7665;

    // 0x142a7a45c: mov r10, r11
    r10 = v7665;

    // 0x142a7a48b: mov rdi, rcx
    rdi = v7739;

    // 0x142a7a49c: mov rsi, r14
    rsi = v7145;

    // 0x142a7a4a6: mov rcx, rsi
    rcx = v7770;

    // 0x142a7a4ad: mov r9, rsi
    r9 = v7770;

    // 0x142a7a4c8: mov rax, r9
    rax = v7810;

    // 0x142a7a4cf: sub rax, r8
    rax = t267;

    // 0x142a7a4d9: sub rax, r12
    rax = v7841;

    // 0x142a7a4e6: imul rcx, qword ptr [rbp - 0x40]
    rcx = t268;

    // 0x142a7a4f5: mov rsi, rcx
    rsi = v7870;

    // 0x142a7a4f8: mov r9, rcx
    r9 = v7870;

    // 0x142a7a4fb: xor rsi, rdx
    rsi = t269;

    // 0x142a7a4fe: imul rsi, rdx
    rsi = t270;

    // 0x142a7a502: mov rcx, rsi
    rcx = v7887;

    // 0x142a7a505: shr rcx, 0x3c
    rcx = t271;

    // 0x142a7a509: mov r10, rsi
    r10 = v7887;

    // 0x142a7a50c: shr r10, 0x20
    r10 = t272;

    // 0x142a7a510: shr r10, cl
    r10 = t273;

    // 0x142a7a51d: add r14, rax
    r14 = t274;

    // 0x142a7a520: xor r10, rsi
    r10 = t275;

    // 0x142a7a523: imul r10, rdx
    r10 = t276;

    // 0x142a7a527: mov rdx, r9
    rdx = v7878;

    // 0x142a7a534: xor rdx, rsi
    rdx = t277;

    // 0x142a7a537: imul rdx, rsi
    rdx = t278;

    // 0x142a7a53b: mov rcx, rdx
    rcx = v7948;

    // 0x142a7a53e: shr rcx, 0x3c
    rcx = t279;

    // 0x142a7a542: mov rax, rdx
    rax = v7948;

    // 0x142a7a545: shr rax, 0x20
    rax = t280;

    // 0x142a7a549: shr rax, cl
    rax = t281;

    // 0x142a7a54c: xor rax, rdx
    rax = t282;

    // 0x142a7a54f: imul rax, rsi
    rax = t283;

    // 0x142a7a557: mov r15, rbx
    r15 = v6876;

    // 0x142a7a564: add rdx, r8
    rdx = v7141;

    // 0x142a7a571: sub rsi, rdx
    rsi = t284;

    // 0x142a7a57c: xor r10, rax
    r10 = t285;

    // 0x142a7a58f: sete r8b
    r8 = t286;

    // 0x142a7a59a: mov rdi, r9
    rdi = v7878;

    // 0x142a7a59d: mov r12, r9
    r12 = v7878;

    // 0x142a7a5aa: xor rdi, r9
    rdi = t287;

    // 0x142a7a5ad: imul rdi, r9
    rdi = t288;

    // 0x142a7a5b1: mov rcx, rdi
    rcx = v8079;

    // 0x142a7a5b4: shr rcx, 0x3c
    rcx = t289;

    // 0x142a7a5b8: mov r10, rdi
    r10 = v8079;

    // 0x142a7a5bb: shr r10, 0x20
    r10 = t290;

    // 0x142a7a5bf: shr r10, cl
    r10 = t291;

    // 0x142a7a5c2: xor r10, rdi
    r10 = t292;

    // 0x142a7a5c5: imul r10, r9
    r10 = t293;

    // 0x142a7a5c9: xor r10, rax
    r10 = t294;

    // 0x142a7a5d9: sete bl
    rbx = t295;

    // 0x142a7a5df: mov rdi, r12
    rdi = v8068;

    // 0x142a7a5f3: xor rdi, r9
    rdi = t296;

    // 0x142a7a5f6: imul rdi, r9
    rdi = t297;

    // 0x142a7a5fa: mov rcx, rdi
    rcx = v8164;

    // 0x142a7a5fd: shr rcx, 0x3c
    rcx = t298;

    // 0x142a7a601: mov r10, rdi
    r10 = v8164;

    // 0x142a7a604: shr r10, 0x20
    r10 = t299;

    // 0x142a7a608: shr r10, cl
    r10 = t300;

    // 0x142a7a60b: xor r10, rdi
    r10 = t301;

    // 0x142a7a60e: imul r10, r9
    r10 = t302;

    // 0x142a7a612: mov r13d, r8d
    r13 = t303;

    // 0x142a7a615: and r13b, bl
    r13 = t304;

    // 0x142a7a618: and r13b, r15b
    r13 = t305;

    // 0x142a7a61b: xor r10, rax
    r10 = t306;

    // 0x142a7a62d: sete dil
    rdi = t307;

    // 0x142a7a631: mov ebx, edi
    rbx = t308;

    // 0x142a7a639: mov rdi, r12
    rdi = v8068;

    // 0x142a7a646: xor rdi, r9
    rdi = t309;

    // 0x142a7a649: imul rdi, r9
    rdi = t310;

    // 0x142a7a64d: mov rcx, rdi
    rcx = v8268;

    // 0x142a7a650: shr rcx, 0x3c
    rcx = t311;

    // 0x142a7a654: mov r10, rdi
    r10 = v8268;

    // 0x142a7a657: shr r10, 0x20
    r10 = t312;

    // 0x142a7a65b: shr r10, cl
    r10 = t313;

    // 0x142a7a65e: xor r10, rdi
    r10 = t314;

    // 0x142a7a661: imul r10, r9
    r10 = t315;

    // 0x142a7a665: xor r10, rax
    r10 = t316;

    // 0x142a7a66f: mov rax, r10
    rax = v8308;

    // 0x142a7a672: sub rax, qword ptr [rbp - 0x80]
    rax = t317;

    // 0x142a7a676: sub rax, qword ptr [rbp - 0x88]
    rax = v8328;

    // 0x142a7a67d: sub rax, r14
    rax = v8336;

    // 0x142a7a680: sub rax, rsi
    rax = v8344;

    // 0x142a7a68d: add rcx, rax
    rcx = t318;

    // 0x142a7a690: add rdx, qword ptr [rbp - 0x118]
    rdx = t319;

    // 0x142a7a697: add rdx, rsi
    rdx = v8370;

    // 0x142a7a6a4: add rsi, rdx
    rsi = t320;

    // 0x142a7a6b1: mov r8, rax
    r8 = v8398;

    // 0x142a7a6bb: add rsi, rcx
    rsi = v8388;

    // 0x142a7a6c5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3755;

    // 0x142a7a6c9: mov rcx, rdi
    rcx = v8441;

    // 0x142a7a6cc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3106;

    // 0x142a7a6d3: imul rcx, rsi
    rcx = v8445;

    // 0x142a7a6e1: imul rax, rcx
    rax = t321;

    // 0x142a7a6e5: add rax, rsi
    rax = t322;

    // 0x142a7a6e8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3407;

    // 0x142a7a6ec: sub rdx, rsi
    rdx = t323;

    // 0x142a7a6f9: imul r14, rcx
    r14 = t324;

    // 0x142a7a6fd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7029;

    // 0x142a7a701: or rcx, qword ptr [rbp - 0x30]
    rcx = t325;

    // 0x142a7a705: add rdx, r14
    rdx = t326;

    // 0x142a7a708: imul rdx, rcx
    rdx = t327;

    // 0x142a7a70c: mov r10, rcx
    r10 = v8483;

    // 0x142a7a716: add rax, rdx
    rax = t328;

    // 0x142a7a719: sub r14, rdx
    r14 = t329;

    // 0x142a7a71c: or r11, r8
    r11 = v8409;

    // 0x142a7a71f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7425;

    // 0x142a7a723: or rcx, qword ptr [rbp - 0x18]
    rcx = v7739;

    // 0x142a7a727: or rcx, r11
    rcx = v8531;

    // 0x142a7a735: mov r8, rcx
    r8 = v8547;

    // 0x142a7a73c: add r14, rax
    r14 = v8515;

    // 0x142a7a73f: mov rcx, rdi
    rcx = v8441;

    // 0x142a7a742: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3123;

    // 0x142a7a749: imul rcx, rsi
    rcx = v8592;

    // 0x142a7a757: imul rax, rcx
    rax = t330;

    // 0x142a7a75b: add rax, rsi
    rax = t331;

    // 0x142a7a75e: mov rdx, qword ptr [rbp - 0x190]
    rdx = v2818;

    // 0x142a7a765: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6863;

    // 0x142a7a769: sub rdi, rdx
    rdi = t332;

    // 0x142a7a770: add rdi, rdx
    rdi = v8612;

    // 0x142a7a777: sub rdx, rsi
    rdx = t333;

    // 0x142a7a784: imul r9, rcx
    r9 = t334;

    // 0x142a7a788: add rdx, r9
    rdx = t335;

    // 0x142a7a78b: imul rdx, r10
    rdx = t336;

    // 0x142a7a78f: add rax, rdx
    rax = t337;

    // 0x142a7a792: sub r9, rdx
    r9 = t338;

    // 0x142a7a799: add r9, rax
    r9 = v8673;

    // 0x142a7a7bd: mov rax, qword ptr [rbp - 0x40]
    rax = v3844;

    // 0x142a7a7c1: and ecx, eax
    rcx = t339;

    // 0x142a7a7c3: add ecx, ecx
    rcx = t340;

    // 0x142a7a7c5: lea r15d, [r8 + rax]
    r15 = t341;

    // 0x142a7a7c9: mov eax, r15d
    rax = t341;

    // 0x142a7a7cc: sub r15d, ecx
    r15 = t342;

    // 0x142a7a7cf: mov rdx, r8
    rdx = v8712;

    // 0x142a7a7d6: and edx, dword ptr [rbp - 0x68]
    rdx = t343;

    // 0x142a7a7e3: and eax, esi
    rax = t344;

    // 0x142a7a7e5: and r15d, esi
    r15 = t345;

    // 0x142a7a7e8: mov rcx, r8
    rcx = v8712;

    // 0x142a7a7f9: mov r12, qword ptr [rbp - 0x60]
    r12 = v3935;

    // 0x142a7a7fd: add ecx, r12d
    rcx = t346;

    // 0x142a7a805: seta r13b
    r13 = t347;

    // 0x142a7a80f: seta r10b
    r10 = t348;

    // 0x142a7a813: add ecx, r13d
    rcx = t349;

    // 0x142a7a816: mov ebx, ecx
    rbx = t349;

    // 0x142a7a818: and ebx, r11d
    rbx = t350;

    // 0x142a7a81b: sub ecx, edx
    rcx = t351;

    // 0x142a7a81d: sub ecx, r10d
    rcx = t352;

    // 0x142a7a820: and r11d, ecx
    r11 = t353;

    // 0x142a7a823: shl rcx, 0x1a
    rcx = t354;

    // 0x142a7a827: or r15, rcx
    r15 = t355;

    // 0x142a7a82a: mov rsi, r8
    rsi = v8712;

    // 0x142a7a831: and r8d, dword ptr [rbp - 0x70]
    r8 = t356;

    // 0x142a7a83d: seta cl
    rcx = t357;

    // 0x142a7a840: add r12d, r13d
    r12 = t358;

    // 0x142a7a84c: sete dil
    rdi = t359;

    // 0x142a7a850: and edi, r13d
    rdi = t360;

    // 0x142a7a853: or edi, ecx
    rdi = t361;

    // 0x142a7a85a: mov rax, qword ptr [rbp - 0x140]
    rax = v6903;

    // 0x142a7a868: mov r13, qword ptr [rax + r11]
    r13 = v4716;

    // 0x142a7a86c: mov rbx, qword ptr [rbp - 0x178]
    rbx = v2673;

    // 0x142a7a873: mov rax, qword ptr [rbp - 0x120]
    rax = v8422;

    // 0x142a7a885: seta cl
    rcx = t362;

    // 0x142a7a888: mov rax, qword ptr [rbp - 0x20]
    rax = v8628;

    // 0x142a7a890: mov r14, rbx
    r14 = v9026;

    // 0x142a7a893: add edx, r10d
    rdx = t363;

    // 0x142a7a896: neg edx
    rdx = t364;

    // 0x142a7a8a0: sete bl
    rbx = t365;

    // 0x142a7a8a3: and ebx, r10d
    rbx = t366;

    // 0x142a7a8a6: or ebx, ecx
    rbx = t367;

    // 0x142a7a8a8: add ebx, r8d
    rbx = t368;

    // 0x142a7a8ab: add esi, dword ptr [rbp - 0x58]
    rsi = t369;

    // 0x142a7a8ae: add esi, edi
    rsi = t370;

    // 0x142a7a8b0: sub esi, ebx
    rsi = t371;

    // 0x142a7a8bc: and r15, rax
    r15 = t372;

    // 0x142a7a8bf: shl rsi, 0x34
    rsi = t373;

    // 0x142a7a8c3: or r15, rsi
    r15 = t374;

    // 0x142a7a8d0: imul rax, r15
    rax = t375;

    // 0x142a7a8e5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3600;

    // 0x142a7a8ec: add rax, rdx
    rax = t376;

    // 0x142a7a8ef: mov r12, qword ptr [rbp - 0x48]
    r12 = v3755;

    // 0x142a7a8f3: imul rax, r12
    rax = v9207;

    // 0x142a7a8f7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6980;

    // 0x142a7a8fb: or rbx, qword ptr [rbp - 0x28]
    rbx = v9221;

    // 0x142a7a8ff: or rbx, qword ptr [rbp - 0x10]
    rbx = t377;

    // 0x142a7a903: or rbx, qword ptr [rbp - 0x18]
    rbx = v9230;

    // 0x142a7a907: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3136;

    // 0x142a7a90e: add rcx, rdx
    rcx = t378;

    // 0x142a7a911: sub rcx, rax
    rcx = t379;

    // 0x142a7a914: imul rcx, rbx
    rcx = t380;

    // 0x142a7a918: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6920;

    // 0x142a7a91f: sub rdx, rax
    rdx = t381;

    // 0x142a7a922: sub rdx, rcx
    rdx = t382;

    // 0x142a7a925: add rax, r15
    rax = t383;

    // 0x142a7a928: add rax, rcx
    rax = t384;

    // 0x142a7a92b: mov r10, qword ptr [rbp - 0x128]
    r10 = v8531;

    // 0x142a7a936: add rax, rdx
    rax = v9292;

    // 0x142a7a939: pshufd xmm3, xmm2, 0xee
    zmm3 = t385;

    // 0x142a7a93e: movq rcx, xmm2
    rcx = t386;

    // 0x142a7a943: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3162;

    // 0x142a7a94a: sub rcx, r9
    rcx = v9317;

    // 0x142a7a94d: movq rdx, xmm3
    rdx = t387;

    // 0x142a7a952: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3149;

    // 0x142a7a959: sbb rdx, r8
    rdx = t388;

    // 0x142a7a95c: mov edi, dword ptr [rbp - 0xd4]
    rdi = t389;

    // 0x142a7a962: and dil, byte ptr [rbp - 1]
    rdi = t390;

    // 0x142a7a966: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4869;

    // 0x142a7a96d: and dil, sil
    rdi = t391;

    // 0x142a7a974: mov r11, qword ptr [rbp - 0x130]
    r11 = v8053;

    // 0x142a7a98e: mov rsi, r11
    rsi = v9380;

    // 0x142a7a991: add rcx, r9
    rcx = v9319;

    // 0x142a7a9ad: imul rax, qword ptr [rbp - 0x170]
    rax = t392;

    // 0x142a7a9b5: add rax, qword ptr [rbp - 0x150]
    rax = t393;

    // 0x142a7a9bc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6794;

    // 0x142a7a9c3: add rcx, qword ptr [rbp - 0x1b8]
    rcx = t394;

    // 0x142a7a9ca: imul rcx, rbx
    rcx = t395;

    // 0x142a7a9ce: add rax, rcx
    rax = t396;

    // 0x142a7a9d1: mov rdx, qword ptr [rbp - 0x158]
    rdx = v6842;

    // 0x142a7a9d8: sub rdx, rcx
    rdx = t397;

    // 0x142a7a9df: add rdx, rax
    rdx = v9474;

    // 0x142a7a9e9: mov rax, qword ptr [rbp - 0xd0]
    rax = v3188;

    // 0x142a7aa02: mov r11, r10
    r11 = v9300;

    // 0x142a7aa05: add rcx, rax
    rcx = v9515;

    // 0x142a7aa0f: pshufd xmm2, xmm1, 0xee
    zmm2 = t398;

    // 0x142a7aa14: movq rax, xmm1
    rax = t399;

    // 0x142a7aa19: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3214;

    // 0x142a7aa20: sub rax, rdi
    rax = v9551;

    // 0x142a7aa23: movq rcx, xmm2
    rcx = t400;

    // 0x142a7aa28: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3201;

    // 0x142a7aa2f: sbb rcx, rdx
    rcx = t401;

    // 0x142a7aa3a: add rax, rdi
    rax = v9553;

    // 0x142a7aa47: pshufd xmm1, xmm0, 0xee
    zmm1 = t402;

    // 0x142a7aa4c: movq rcx, xmm0
    rcx = t403;

    // 0x142a7aa51: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v3253;

    // 0x142a7aa58: sub rcx, r8
    rcx = v9613;

    // 0x142a7aa5b: movq rdx, xmm1
    rdx = t404;

    // 0x142a7aa60: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3240;

    // 0x142a7aa67: sbb rdx, rdi
    rdx = t405;

    // 0x142a7aa72: add rcx, r8
    rcx = v9615;

    // 0x142a7aa8d: mov eax, dword ptr [rbp - 0x138]
    rax = t406;

    // 0x142a7aa93: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3266;

    // 0x142a7aa9a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3407;

    // 0x142a7aa9e: sub rdx, rcx
    rdx = v9697;

    // 0x142a7aaa5: sub rax, rcx
    rax = v9695;

    // 0x142a7aaa8: add rcx, rdx
    rcx = v9709;

    // 0x142a7aaab: sub rax, rdx
    rax = v9713;

    // 0x142a7aab2: add rax, rcx
    rax = v9721;

    // 0x142a7aabc: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3279;

    // 0x142a7aac3: mov rcx, qword ptr [rbp - 0x160]
    rcx = v6882;

    // 0x142a7aaca: sub rcx, rax
    rcx = t407;

    // 0x142a7aad1: add rcx, rax
    rcx = v9760;

    // 0x142a7aadb: or rbx, r12
    rbx = t408;

    // 0x142a7aade: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3619;

    // 0x142a7aae5: imul rax, rbx
    rax = t409;

    // 0x142a7aae9: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6941;

    // 0x142a7aaf0: sub rcx, rax
    rcx = t410;

    // 0x142a7aaf7: add rax, r15
    rax = t411;

    // 0x142a7aafa: add rax, rcx
    rax = v9822;

    // 0x142a7ab04: mov rax, qword ptr [rbp - 0x180]
    rax = v4888;

    // 0x142a7ab0f: mov r9, qword ptr [rbp - 0x78]
    r9 = v2820;

    // 0x142a7ab13: add rax, r9
    rax = v9855;

    // 0x142a7ab1d: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3292;

    // 0x142a7ab24: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6762;

    // 0x142a7ab2b: sub rcx, rax
    rcx = t412;

    // 0x142a7ab32: add rcx, rax
    rcx = v9876;

    // 0x142a7ab3c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3600;

    // 0x142a7ab43: add rax, qword ptr [rbp - 0x40]
    rax = t413;

    // 0x142a7ab47: imul rax, rbx
    rax = t414;

    // 0x142a7ab4b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6819;

    // 0x142a7ab52: sub rcx, rax
    rcx = t415;

    // 0x142a7ab55: add rax, r15
    rax = t416;

    // 0x142a7ab5c: add rax, rcx
    rax = v9935;

    // 0x142a7ab77: imul rcx, r12
    rcx = v9968;

    // 0x142a7ab85: imul rax, r12
    rax = v9980;

    // 0x142a7ab93: imul rdx, r12
    rdx = v9986;

    // 0x142a7ab97: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v3307;

    // 0x142a7ab9e: imul r12, r10
    r12 = v9992;

    // 0x142a7abac: imul rdi, r12
    rdi = t417;

    // 0x142a7abba: imul r8, r12
    r8 = t418;

    // 0x142a7abbe: add rdi, r10
    rdi = t419;

    // 0x142a7abc1: sub r9, r10
    r9 = t420;

    // 0x142a7abce: mov r10, qword ptr [rbp - 0x38]
    r10 = v2962;

    // 0x142a7abd5: add r9, rsi
    r9 = t421;

    // 0x142a7abe2: add rsi, r9
    rsi = t422;

    // 0x142a7abe5: add rsi, r8
    rsi = t423;

    // 0x142a7abe8: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t424;

    // 0x142a7abf0: add rdi, rsi
    rdi = t425;

    // 0x142a7abf3: sub r8, rsi
    r8 = t426;

    // 0x142a7abfb: add r8, rdi
    r8 = v10067;

    // 0x142a7ac05: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7810;

    // 0x142a7ac1c: mov r9, qword ptr [rbp - 0x18]
    r9 = v7739;

    // 0x142a7ac24: sub r13, rcx
    r13 = t427;

    // 0x142a7ac27: mov r8, qword ptr [rbp - 0x118]
    r8 = v3067;

    // 0x142a7ac2e: sub r13, rsi
    r13 = v10132;

    // 0x142a7ac31: sub r13, r8
    r13 = t428;

    // 0x142a7ac3e: add rdi, r13
    rdi = t429;

    // 0x142a7ac44: add rcx, rsi
    rcx = v10168;

    // 0x142a7ac58: add rsi, rdi
    rsi = v10186;

    // 0x142a7ac8d: add rcx, qword ptr [rbp - 0xa0]
    rcx = t430;

    // 0x142a7ac9c: mov r10, qword ptr [rbp - 0x110]
    r10 = v3227;

    // 0x142a7acb3: add rsi, rcx
    rsi = v10273;

    // 0x142a7acca: imul rcx, qword ptr [rbp - 0x30]
    rcx = v10302;

    // 0x142a7acdf: imul rsi, qword ptr [rbp - 0x10]
    rsi = t431;

    // 0x142a7ace4: sub rdx, rsi
    rdx = t432;

    // 0x142a7acf1: add rdi, rdx
    rdi = t433;

    // 0x142a7acf9: sub rdx, rdi
    rdx = v10336;

    // 0x142a7ad06: add r8, rdx
    r8 = t434;

    // 0x142a7ad0d: sub rdx, r8
    rdx = v10358;

    // 0x142a7ad1a: add r9, rdx
    r9 = t435;

    // 0x142a7ad27: add rax, rsi
    rax = t436;

    // 0x142a7ad2a: add rax, rdi
    rax = v10418;

    // 0x142a7ad2d: add rax, r8
    rax = v10426;

    // 0x142a7ad30: add rax, r9
    rax = v10434;

    // 0x142a7ad33: add rax, qword ptr [r14]
    rax = t437;

    // 0x142a7ad40: add rcx, rax
    rcx = t438;

    // 0x142a7ad43: mov r12, r14
    r12 = v9078;

    // 0x142a7ad4d: pop rbp
    rbp = v2057;

    // 0x14048d47b: mov rsp, r12
    rsp = v10468;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8582;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8693;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9065;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9306;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9496;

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
    rax = v9741;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9776;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9830;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9857;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9892;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9947;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10087;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v10502;

    // 0x140043b5b: mov rdi, rdx
    rdi = v10552;

    // 0x140043b5e: mov rbx, rcx
    rbx = v10496;

    // 0x140043b6b: mov rdx, rcx
    rdx = v10496;

    // 0x140043b6e: imul rdx, rax
    rdx = t439;

    // 0x140043b72: mov r15, rdx
    r15 = v10771;

    // 0x140043b75: shr r15, 0x20
    r15 = t440;

    // 0x140043b79: mov rcx, rdx
    rcx = v10771;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t441;

    // 0x140043b80: shr r15, cl
    r15 = t442;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t443;

    // 0x140043b90: imul r15, rax
    r15 = t444;

    // 0x140043b94: xor r15, rbx
    r15 = t445;

    // 0x140043ba1: imul rax, r15
    rax = t446;

    // 0x140043baf: xor r8, rax
    r8 = t447;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v10842;

    // 0x14027c200: mov rax, rcx
    rax = v10844;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t448;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t449;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t464;
    *(uint8_t*)0x7fff001fee96 = t465;
    *(uint8_t*)0x7fff001fee95 = t466;
    *(uint8_t*)0x7fff001fee94 = t467;
    *(uint8_t*)0x7fff001fee93 = t468;
    *(uint8_t*)0x7fff001fee92 = t469;
    *(uint8_t*)0x7fff001fee91 = t470;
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
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t492;
    *(uint8_t*)0x7fff001fef3e = t493;
    *(uint8_t*)0x7fff001fef3d = t494;
    *(uint8_t*)0x7fff001fef3c = t495;
    *(uint8_t*)0x7fff001fef3b = t496;
    *(uint8_t*)0x7fff001fef3a = t497;
    *(uint8_t*)0x7fff001fef39 = t498;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t499;
    *(uint8_t*)0x7fff001fef46 = t500;
    *(uint8_t*)0x7fff001fef45 = t501;
    *(uint8_t*)0x7fff001fef44 = t502;
    *(uint8_t*)0x7fff001fef43 = t503;
    *(uint8_t*)0x7fff001fef42 = t504;
    *(uint8_t*)0x7fff001fef41 = t505;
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
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t513;
    *(uint8_t*)0x7fff001fef96 = t514;
    *(uint8_t*)0x7fff001fef95 = t515;
    *(uint8_t*)0x7fff001fef94 = t516;
    *(uint8_t*)0x7fff001fef93 = t517;
    *(uint8_t*)0x7fff001fef92 = t518;
    *(uint8_t*)0x7fff001fef91 = t519;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t520;
    *(uint8_t*)0x7fff001fef9e = t521;
    *(uint8_t*)0x7fff001fef9d = t522;
    *(uint8_t*)0x7fff001fef9c = t523;
    *(uint8_t*)0x7fff001fef9b = t524;
    *(uint8_t*)0x7fff001fef9a = t525;
    *(uint8_t*)0x7fff001fef99 = t526;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403cc215: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400127e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400127f3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140012805: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14001281a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142a794da: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a79506: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v2818;

    // 0x142a79515: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x142a7952c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a7955e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1a8ada64d07d3f46;

    // 0x142a7958c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2981;

    // 0x142a7959c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb378dcfa1db65b9a;

    // 0x142a795a5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3052;

    // 0x142a795ad: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb7;
    *(uint8_t*)0x7fff001fed1e = 0x64;
    *(uint8_t*)0x7fff001fed1d = 0x8;
    *(uint8_t*)0x7fff001fed1c = 0xf0;
    *(uint8_t*)0x7fff001fed1b = 0xae;
    *(uint8_t*)0x7fff001fed1a = 0x1;
    *(uint8_t*)0x7fff001fed19 = 0x7d;
    *(uint64_t*)0x7fff001fed18 = v3067;

    // 0x142a795c9: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t534;
    *(uint8_t*)0x7fff001fed86 = t535;
    *(uint8_t*)0x7fff001fed85 = t536;
    *(uint8_t*)0x7fff001fed84 = t537;
    *(uint8_t*)0x7fff001fed83 = t538;
    *(uint8_t*)0x7fff001fed82 = t539;
    *(uint8_t*)0x7fff001fed81 = t540;
    *(uint64_t*)0x7fff001fed80 = v3106;

    // 0x142a795d9: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t541;
    *(uint8_t*)0x7fff001fecae = t542;
    *(uint8_t*)0x7fff001fecad = t543;
    *(uint8_t*)0x7fff001fecac = t544;
    *(uint8_t*)0x7fff001fecab = t545;
    *(uint8_t*)0x7fff001fecaa = t546;
    *(uint8_t*)0x7fff001feca9 = t547;
    *(uint64_t*)0x7fff001feca8 = v3123;

    // 0x142a795e5: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t548;
    *(uint8_t*)0x7fff001fed2e = t549;
    *(uint8_t*)0x7fff001fed2d = t550;
    *(uint8_t*)0x7fff001fed2c = t551;
    *(uint8_t*)0x7fff001fed2b = t552;
    *(uint8_t*)0x7fff001fed2a = t553;
    *(uint8_t*)0x7fff001fed29 = t554;
    *(uint64_t*)0x7fff001fed28 = v3136;

    // 0x142a795f1: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3149;

    // 0x142a795fd: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3162;

    // 0x142a7960c: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t555;
    *(uint8_t*)0x7fff001fec7e = t556;
    *(uint8_t*)0x7fff001fec7d = t557;
    *(uint8_t*)0x7fff001fec7c = t558;
    *(uint8_t*)0x7fff001fec7b = t559;
    *(uint8_t*)0x7fff001fec7a = t560;
    *(uint8_t*)0x7fff001fec79 = t561;
    *(uint64_t*)0x7fff001fec78 = v3175;

    // 0x142a7961b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3188;

    // 0x142a7962a: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3201;

    // 0x142a79639: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3214;

    // 0x142a79648: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3227;

    // 0x142a79657: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3240;

    // 0x142a79666: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3253;

    // 0x142a79675: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3266;

    // 0x142a79684: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t562;
    *(uint8_t*)0x7fff001fec4e = t563;
    *(uint8_t*)0x7fff001fec4d = t564;
    *(uint8_t*)0x7fff001fec4c = t565;
    *(uint8_t*)0x7fff001fec4b = t566;
    *(uint8_t*)0x7fff001fec4a = t567;
    *(uint8_t*)0x7fff001fec49 = t568;
    *(uint64_t*)0x7fff001fec48 = v3279;

    // 0x142a79693: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t569;
    *(uint8_t*)0x7fff001fec46 = t570;
    *(uint8_t*)0x7fff001fec45 = t571;
    *(uint8_t*)0x7fff001fec44 = t572;
    *(uint8_t*)0x7fff001fec43 = t573;
    *(uint8_t*)0x7fff001fec42 = t574;
    *(uint8_t*)0x7fff001fec41 = t575;
    *(uint64_t*)0x7fff001fec40 = v3292;

    // 0x142a796aa: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t576;
    *(uint8_t*)0x7fff001fec3e = t577;
    *(uint8_t*)0x7fff001fec3d = t578;
    *(uint8_t*)0x7fff001fec3c = t579;
    *(uint8_t*)0x7fff001fec3b = t580;
    *(uint8_t*)0x7fff001fec3a = t581;
    *(uint8_t*)0x7fff001fec39 = t582;
    *(uint64_t*)0x7fff001fec38 = v3307;

    // 0x142a796b9: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3320;

    // 0x142a796c8: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3333;

    // 0x142a7975c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3407;

    // 0x142a79785: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3463;

    // 0x142a797a0: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x58;
    *(uint8_t*)0x7fff001fedfe = 0x22;
    *(uint8_t*)0x7fff001fedfd = 0xb;
    *(uint8_t*)0x7fff001fedfc = 0x48;
    *(uint8_t*)0x7fff001fedfb = 0x11;
    *(uint8_t*)0x7fff001fedfa = 0x5e;
    *(uint8_t*)0x7fff001fedf9 = 0x2c;
    *(uint64_t*)0x7fff001fedf8 = v2962;

    // 0x142a797a7: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0xf5;
    *(uint8_t*)0x7fff001fec9e = 0x91;
    *(uint8_t*)0x7fff001fec9d = 0xa6;
    *(uint8_t*)0x7fff001fec9c = 0x12;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xab;
    *(uint8_t*)0x7fff001fec99 = 0x6b;
    *(uint64_t*)0x7fff001fec98 = v3580;

    // 0x142a797bb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xc5;
    *(uint8_t*)0x7fff001fed6e = 0xc1;
    *(uint8_t*)0x7fff001fed6d = 0x8f;
    *(uint8_t*)0x7fff001fed6c = 0x32;
    *(uint8_t*)0x7fff001fed6b = 0xe0;
    *(uint8_t*)0x7fff001fed6a = 0xa3;
    *(uint8_t*)0x7fff001fed69 = 0xc8;
    *(uint64_t*)0x7fff001fed68 = v3600;

    // 0x142a797c5: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = t583;
    *(uint8_t*)0x7fff001fec86 = t584;
    *(uint8_t*)0x7fff001fec85 = t585;
    *(uint8_t*)0x7fff001fec84 = t586;
    *(uint8_t*)0x7fff001fec83 = t587;
    *(uint8_t*)0x7fff001fec82 = t588;
    *(uint8_t*)0x7fff001fec81 = t589;
    *(uint64_t*)0x7fff001fec80 = v3619;

    // 0x142a79831: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a7983e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3755;

    // 0x142a79851: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t590;
    *(uint8_t*)0x7fff001fedbe = t591;
    *(uint8_t*)0x7fff001fedbd = t592;
    *(uint8_t*)0x7fff001fedbc = t593;
    *(uint8_t*)0x7fff001fedbb = t594;
    *(uint8_t*)0x7fff001fedba = t595;
    *(uint8_t*)0x7fff001fedb9 = t596;
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x142a7986e: mov r8d, r13d
    *(bytes<0>*)<sym> = t597;

    // 0x142a79876: and r8d, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x142a7987f: mov eax, r13d
    *(bytes<0>*)<sym> = t597;

    // 0x142a79882: and eax, r10d
    *(bytes<0>*)<sym> = t599;

    // 0x142a79885: add eax, eax
    *(bytes<0>*)<sym> = t600;

    // 0x142a79887: add r10d, r13d
    *(bytes<0>*)<sym> = t601;

    // 0x142a7988a: and r10d, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x142a7988d: neg eax
    *(bytes<0>*)<sym> = t603;

    // 0x142a7988f: add eax, r15d
    *(bytes<0>*)<sym> = t604;

    // 0x142a79892: add eax, 0x1976f9d
    *(bytes<0>*)<sym> = t605;

    // 0x142a79897: and eax, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x142a798a0: mov edi, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x142a798a3: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t608;
    *(uint8_t*)0x7fff001fedd6 = t609;
    *(uint8_t*)0x7fff001fedd5 = t610;
    *(uint8_t*)0x7fff001fedd4 = t611;
    *(uint8_t*)0x7fff001fedd3 = t612;
    *(uint8_t*)0x7fff001fedd2 = t613;
    *(uint8_t*)0x7fff001fedd1 = t614;
    *(uint64_t*)0x7fff001fedd0 = v3935;

    // 0x142a798a7: and edi, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x142a798b6: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t616;
    *(uint8_t*)0x7fff001fedce = t617;
    *(uint8_t*)0x7fff001fedcd = t618;
    *(uint8_t*)0x7fff001fedcc = t619;
    *(uint8_t*)0x7fff001fedcb = t620;
    *(uint8_t*)0x7fff001fedca = t621;
    *(uint8_t*)0x7fff001fedc9 = t622;
    *(uint64_t*)0x7fff001fedc8 = v3968;

    // 0x142a798ba: mov r9d, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x142a798bd: and r9d, 0xb60814
    *(bytes<0>*)<sym> = t624;

    // 0x142a798c6: cmp eax, r10d
    *(bytes<0>*)<sym> = t625;

    // 0x142a798cc: cmp r10d, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x142a798cf: mov r8d, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x142a798d2: adc r8d, 0x25b040a
    *(bytes<0>*)<sym> = t627;

    // 0x142a798dc: sub r10d, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x142a798df: sub r10d, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x142a798ec: and r11d, r15d
    *(bytes<0>*)<sym> = t630;

    // 0x142a798f9: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t631;
    *(uint8_t*)0x7fff001fedde = t632;
    *(uint8_t*)0x7fff001feddd = t633;
    *(uint8_t*)0x7fff001feddc = t634;
    *(uint8_t*)0x7fff001feddb = t635;
    *(uint8_t*)0x7fff001fedda = t636;
    *(uint8_t*)0x7fff001fedd9 = t637;
    *(uint64_t*)0x7fff001fedd8 = v4080;

    // 0x142a79904: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t638;
    *(uint8_t*)0x7fff001fedc6 = t639;
    *(uint8_t*)0x7fff001fedc5 = t640;
    *(uint8_t*)0x7fff001fedc4 = t641;
    *(uint8_t*)0x7fff001fedc3 = t642;
    *(uint8_t*)0x7fff001fedc2 = t643;
    *(uint8_t*)0x7fff001fedc1 = t644;
    *(uint64_t*)0x7fff001fedc0 = v4102;

    // 0x142a79908: and r10d, 0xba7
    *(bytes<0>*)<sym> = t645;

    // 0x142a7990f: and r8d, r15d
    *(bytes<0>*)<sym> = t646;

    // 0x142a79915: cmp r11d, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x142a7991f: or r9d, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x142a79926: and r11d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x142a79929: or r11d, r15d
    *(bytes<0>*)<sym> = t650;

    // 0x142a7992c: add r11d, r10d
    *(bytes<0>*)<sym> = t651;

    // 0x142a7992f: cmp r8d, edi
    *(bytes<0>*)<sym> = t652;

    // 0x142a79932: mov edi, r14d
    *(bytes<0>*)<sym> = t653;

    // 0x142a79939: sub edi, r11d
    *(bytes<0>*)<sym> = t654;

    // 0x142a7993c: add edi, 0x5d3
    *(bytes<0>*)<sym> = t655;

    // 0x142a79992: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t656;
    *(uint8_t*)0x7fff001fedf6 = t657;
    *(uint8_t*)0x7fff001fedf5 = t658;
    *(uint8_t*)0x7fff001fedf4 = t659;
    *(uint8_t*)0x7fff001fedf3 = t660;
    *(uint8_t*)0x7fff001fedf2 = t661;
    *(uint8_t*)0x7fff001fedf1 = t662;
    *(uint64_t*)0x7fff001fedf0 = v3844;

    // 0x142a79996: mov r8d, r13d
    *(bytes<0>*)<sym> = t597;

    // 0x142a79999: and r8d, 0x1c72f
    *(bytes<0>*)<sym> = t663;

    // 0x142a799a0: add r8d, r8d
    *(bytes<0>*)<sym> = t664;

    // 0x142a799a9: lea ebx, [r10 + r13]
    *(bytes<0>*)<sym> = t665;

    // 0x142a799b3: and ebx, r9d
    *(bytes<0>*)<sym> = t666;

    // 0x142a799b6: neg r8d
    *(bytes<0>*)<sym> = t667;

    // 0x142a799b9: add r8d, r13d
    *(bytes<0>*)<sym> = t668;

    // 0x142a799bc: add r8d, 0x201c72f
    *(bytes<0>*)<sym> = t669;

    // 0x142a799c3: and r8d, r9d
    *(bytes<0>*)<sym> = t670;

    // 0x142a799ca: and r9d, 0x2c64215
    *(bytes<0>*)<sym> = t671;

    // 0x142a799d4: cmp ebx, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x142a799de: cmp r8d, ebx
    *(bytes<0>*)<sym> = t673;

    // 0x142a799ef: mov qword ptr [rbx + rsi], rax
    *(uint8_t*)0x7fff001fed47 = t674;
    *(uint8_t*)0x7fff001fed46 = t675;
    *(uint8_t*)0x7fff001fed45 = t676;
    *(uint8_t*)0x7fff001fed44 = t677;
    *(uint8_t*)0x7fff001fed43 = t678;
    *(uint8_t*)0x7fff001fed42 = t679;
    *(uint8_t*)0x7fff001fed41 = t680;
    *(uint64_t*)0x7fff001fed40 = v4248;

    // 0x142a799f7: lea esi, [r11 + rax]
    *(bytes<0>*)<sym> = t681;

    // 0x142a799fb: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x142a79a08: lea r15d, [rsi + r12]
    *(bytes<0>*)<sym> = t682;

    // 0x142a79a0f: sub r15d, r9d
    *(bytes<0>*)<sym> = t683;

    // 0x142a79a12: sub r15d, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x142a79a25: and eax, r15d
    *(bytes<0>*)<sym> = t685;

    // 0x142a79a28: and ebx, r15d
    *(bytes<0>*)<sym> = t686;

    // 0x142a79a2f: and r15d, 0xb9e
    *(bytes<0>*)<sym> = t687;

    // 0x142a79a39: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t688;

    // 0x142a79a43: and r13d, r11d
    *(bytes<0>*)<sym> = t689;

    // 0x142a79a48: cmp eax, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x142a79a4f: or esi, r13d
    *(bytes<0>*)<sym> = t691;

    // 0x142a79a52: add r9d, r10d
    *(bytes<0>*)<sym> = t692;

    // 0x142a79a55: neg r9d
    *(bytes<0>*)<sym> = t693;

    // 0x142a79a5b: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t694;

    // 0x142a79a66: and r11d, r10d
    *(bytes<0>*)<sym> = t695;

    // 0x142a79a6c: cmp ebx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x142a79a72: or r9d, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x142a79a75: or r9d, r15d
    *(bytes<0>*)<sym> = t698;

    // 0x142a79a78: add esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t699;

    // 0x142a79a7b: sub esi, r9d
    *(bytes<0>*)<sym> = t700;

    // 0x142a79a7e: add esi, 0x5cf
    *(bytes<0>*)<sym> = t701;

    // 0x142a79aa2: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x7fff001fed47 = t702;
    *(uint8_t*)0x7fff001fed46 = t703;
    *(uint8_t*)0x7fff001fed45 = t704;
    *(uint8_t*)0x7fff001fed44 = t705;
    *(uint8_t*)0x7fff001fed43 = t706;
    *(uint8_t*)0x7fff001fed42 = t707;
    *(uint8_t*)0x7fff001fed41 = t708;
    *(uint64_t*)0x7fff001fed40 = v4716;

    // 0x142a79b20: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x67470c87c2a4b60a;

    // 0x142a79b2a: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4869;

    // 0x142a79b42: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t709;
    *(uint8_t*)0x7fff001fecb6 = t710;
    *(uint8_t*)0x7fff001fecb5 = t711;
    *(uint8_t*)0x7fff001fecb4 = t712;
    *(uint8_t*)0x7fff001fecb3 = t713;
    *(uint8_t*)0x7fff001fecb2 = t714;
    *(uint8_t*)0x7fff001fecb1 = t715;
    *(uint64_t*)0x7fff001fecb0 = v4888;

    // 0x142a79b86: mov eax, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x142a79b88: and eax, 0x18c153d
    *(bytes<0>*)<sym> = t717;

    // 0x142a79b8d: add eax, eax
    *(bytes<0>*)<sym> = t718;

    // 0x142a79b94: lea ebx, [rcx + rdx]
    *(bytes<0>*)<sym> = t719;

    // 0x142a79b9d: and ebx, r8d
    *(bytes<0>*)<sym> = t720;

    // 0x142a79ba0: neg eax
    *(bytes<0>*)<sym> = t721;

    // 0x142a79ba2: add eax, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x142a79ba4: add eax, 0x38c153d
    *(bytes<0>*)<sym> = t723;

    // 0x142a79ba9: and eax, r8d
    *(bytes<0>*)<sym> = t724;

    // 0x142a79bb0: and ecx, 0x19af447
    *(bytes<0>*)<sym> = t725;

    // 0x142a79bb9: cmp ebx, edx
    *(bytes<0>*)<sym> = t726;

    // 0x142a79bc1: cmp eax, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x142a79bca: lea r11d, [r8 + r9]
    *(bytes<0>*)<sym> = t728;

    // 0x142a79bd4: lea ebx, [r11 + r9]
    *(bytes<0>*)<sym> = t729;

    // 0x142a79bdb: sub ebx, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x142a79bdd: sub ebx, edx
    *(bytes<0>*)<sym> = t731;

    // 0x142a79bee: and r10d, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x142a79bf1: and r15d, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x142a79bf8: and ebx, 0xdbd
    *(bytes<0>*)<sym> = t734;

    // 0x142a79c01: cmp r10d, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x142a79c0b: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t736;

    // 0x142a79c16: and r9d, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x142a79c19: or r9d, r12d
    *(bytes<0>*)<sym> = t738;

    // 0x142a79c1f: cmp r15d, r10d
    *(bytes<0>*)<sym> = t739;

    // 0x142a79c26: add ecx, edx
    *(bytes<0>*)<sym> = t740;

    // 0x142a79c28: neg ecx
    *(bytes<0>*)<sym> = t741;

    // 0x142a79c2d: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t742;

    // 0x142a79c37: and r10d, edx
    *(bytes<0>*)<sym> = t743;

    // 0x142a79c3a: or r10d, r8d
    *(bytes<0>*)<sym> = t744;

    // 0x142a79c3d: add r10d, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x142a79c40: add r9d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t746;

    // 0x142a79c44: sub r9d, r10d
    *(bytes<0>*)<sym> = t747;

    // 0x142a79c47: add r9d, 0xede
    *(bytes<0>*)<sym> = t748;

    // 0x142a79cc5: mov qword ptr [rax + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = t749;
    *(uint8_t*)0x7fff001ff00e = t750;
    *(uint8_t*)0x7fff001ff00d = t751;
    *(uint8_t*)0x7fff001ff00c = t752;
    *(uint8_t*)0x7fff001ff00b = t753;
    *(uint8_t*)0x7fff001ff00a = t754;
    *(uint8_t*)0x7fff001ff009 = t755;
    *(uint64_t*)0x7fff001ff008 = v5451;

    // 0x142a79dfc: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x75;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xa5;
    *(uint8_t*)0x7fff001fed3c = 0x33;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0xa2;
    *(uint8_t*)0x7fff001fed39 = 0x90;
    *(uint64_t*)0x7fff001fed38 = v5756;

    // 0x142a79e39: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5814;

    // 0x142a79e47: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v5837;

    // 0x142a79e55: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v5860;

    // 0x142a79e60: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5883;

    // 0x142a79e68: mov eax, edx
    *(bytes<0>*)<sym> = t756;

    // 0x142a79e6a: and eax, 0xc686a9
    *(bytes<0>*)<sym> = t757;

    // 0x142a79e6f: add eax, eax
    *(bytes<0>*)<sym> = t758;

    // 0x142a79e76: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t759;

    // 0x142a79e7e: and edi, esi
    *(bytes<0>*)<sym> = t760;

    // 0x142a79e80: neg eax
    *(bytes<0>*)<sym> = t761;

    // 0x142a79e82: lea r9d, [rdx + rax]
    *(bytes<0>*)<sym> = t762;

    // 0x142a79e86: add r9d, 0x2c686a9
    *(bytes<0>*)<sym> = t763;

    // 0x142a79e8d: and r9d, esi
    *(bytes<0>*)<sym> = t764;

    // 0x142a79e94: mov ebx, eax
    *(bytes<0>*)<sym> = t765;

    // 0x142a79e96: and ebx, 0x27c2cd
    *(bytes<0>*)<sym> = t766;

    // 0x142a79e9f: cmp edi, ecx
    *(bytes<0>*)<sym> = t767;

    // 0x142a79ea8: cmp r9d, edi
    *(bytes<0>*)<sym> = t768;

    // 0x142a79eb3: lea edi, [r8 + rax]
    *(bytes<0>*)<sym> = t769;

    // 0x142a79ebc: lea r12d, [rdi + rax]
    *(bytes<0>*)<sym> = t770;

    // 0x142a79ec3: sub r12d, ebx
    *(bytes<0>*)<sym> = t771;

    // 0x142a79ec6: sub r12d, r13d
    *(bytes<0>*)<sym> = t772;

    // 0x142a79ed8: and edx, ecx
    *(bytes<0>*)<sym> = t773;

    // 0x142a79eda: and esi, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x142a79ee0: mov r12d, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x142a79ee3: and r12d, 0xaee
    *(bytes<0>*)<sym> = t776;

    // 0x142a79eec: cmp edx, eax
    *(bytes<0>*)<sym> = t777;

    // 0x142a79ef3: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t778;

    // 0x142a79efc: and eax, r8d
    *(bytes<0>*)<sym> = t779;

    // 0x142a79eff: or eax, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x142a79f03: cmp esi, edx
    *(bytes<0>*)<sym> = t781;

    // 0x142a79f0c: movdqu xmm0, xmmword ptr [r15 + rdx]
    *(bytes<0>*)<sym> = t782;

    // 0x142a79f12: movdqu xmm1, xmmword ptr [r14 + rdx]
    *(bytes<0>*)<sym> = t782;

    // 0x142a79f18: movdqu xmm2, xmmword ptr [r10 + rdx]
    *(bytes<0>*)<sym> = t782;

    // 0x142a79f23: add ebx, r13d
    *(bytes<0>*)<sym> = t783;

    // 0x142a79f29: and edx, r13d
    *(bytes<0>*)<sym> = t784;

    // 0x142a79f2c: or edx, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x142a79f2e: or edx, r12d
    *(bytes<0>*)<sym> = t786;

    // 0x142a79f31: add eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t787;

    // 0x142a79f34: sub eax, edx
    *(bytes<0>*)<sym> = t788;

    // 0x142a79f36: add eax, 0x577
    *(bytes<0>*)<sym> = t789;

    // 0x142a79f4f: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t790;
    *(uint8_t*)0x7fff001fecc6 = t791;
    *(uint8_t*)0x7fff001fecc5 = t792;
    *(uint8_t*)0x7fff001fecc4 = t793;
    *(uint8_t*)0x7fff001fecc3 = t794;
    *(uint8_t*)0x7fff001fecc2 = t795;
    *(uint8_t*)0x7fff001fecc1 = t796;
    *(uint64_t*)0x7fff001fecc0 = v6250;

    // 0x142a79f83: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t797;
    *(uint8_t*)0x7fff001fed76 = t798;
    *(uint8_t*)0x7fff001fed75 = t799;
    *(uint8_t*)0x7fff001fed74 = t800;
    *(uint8_t*)0x7fff001fed73 = t801;
    *(uint8_t*)0x7fff001fed72 = t802;
    *(uint8_t*)0x7fff001fed71 = t803;
    *(uint64_t*)0x7fff001fed70 = v6285;

    // 0x142a7a043: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x21;
    *(uint8_t*)0x7fff001fed36 = 0x13;
    *(uint8_t*)0x7fff001fed35 = 0xa1;
    *(uint8_t*)0x7fff001fed34 = 0xab;
    *(uint8_t*)0x7fff001fed33 = 0x3c;
    *(uint8_t*)0x7fff001fed32 = 0xbb;
    *(uint8_t*)0x7fff001fed31 = 0x2e;
    *(uint64_t*)0x7fff001fed30 = v6479;

    // 0x142a7a146: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t804;
    *(uint8_t*)0x7fff001feda6 = t805;
    *(uint8_t*)0x7fff001feda5 = t806;
    *(uint8_t*)0x7fff001feda4 = t807;
    *(uint8_t*)0x7fff001feda3 = t808;
    *(uint8_t*)0x7fff001feda2 = t809;
    *(uint8_t*)0x7fff001feda1 = t810;
    *(uint64_t*)0x7fff001feda0 = v6762;

    // 0x142a7a155: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t811;
    *(uint8_t*)0x7fff001fece6 = t812;
    *(uint8_t*)0x7fff001fece5 = t813;
    *(uint8_t*)0x7fff001fece4 = t814;
    *(uint8_t*)0x7fff001fece3 = t815;
    *(uint8_t*)0x7fff001fece2 = t816;
    *(uint8_t*)0x7fff001fece1 = t817;
    *(uint64_t*)0x7fff001fece0 = v6777;

    // 0x142a7a166: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t818;
    *(uint8_t*)0x7fff001fed76 = t819;
    *(uint8_t*)0x7fff001fed75 = t820;
    *(uint8_t*)0x7fff001fed74 = t821;
    *(uint8_t*)0x7fff001fed73 = t822;
    *(uint8_t*)0x7fff001fed72 = t823;
    *(uint8_t*)0x7fff001fed71 = t824;
    *(uint64_t*)0x7fff001fed70 = v6794;

    // 0x142a7a182: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t825;
    *(uint8_t*)0x7fff001fed9e = t826;
    *(uint8_t*)0x7fff001fed9d = t827;
    *(uint8_t*)0x7fff001fed9c = t828;
    *(uint8_t*)0x7fff001fed9b = t829;
    *(uint8_t*)0x7fff001fed9a = t830;
    *(uint8_t*)0x7fff001fed99 = t831;
    *(uint64_t*)0x7fff001fed98 = v6819;

    // 0x142a7a194: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t832;
    *(uint8_t*)0x7fff001fecde = t833;
    *(uint8_t*)0x7fff001fecdd = t834;
    *(uint8_t*)0x7fff001fecdc = t835;
    *(uint8_t*)0x7fff001fecdb = t836;
    *(uint8_t*)0x7fff001fecda = t837;
    *(uint8_t*)0x7fff001fecd9 = t838;
    *(uint64_t*)0x7fff001fecd8 = v6842;

    // 0x142a7a1a3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t839;
    *(uint8_t*)0x7fff001fee16 = t840;
    *(uint8_t*)0x7fff001fee15 = t841;
    *(uint8_t*)0x7fff001fee14 = t842;
    *(uint8_t*)0x7fff001fee13 = t843;
    *(uint8_t*)0x7fff001fee12 = t844;
    *(uint8_t*)0x7fff001fee11 = t845;
    *(uint64_t*)0x7fff001fee10 = v6863;

    // 0x142a7a1b6: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t846;
    *(uint8_t*)0x7fff001fecd6 = t847;
    *(uint8_t*)0x7fff001fecd5 = t848;
    *(uint8_t*)0x7fff001fecd4 = t849;
    *(uint8_t*)0x7fff001fecd3 = t850;
    *(uint8_t*)0x7fff001fecd2 = t851;
    *(uint8_t*)0x7fff001fecd1 = t852;
    *(uint64_t*)0x7fff001fecd0 = v6882;

    // 0x142a7a1c9: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6903;

    // 0x142a7a1d7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t853;
    *(uint8_t*)0x7fff001fecee = t854;
    *(uint8_t*)0x7fff001feced = t855;
    *(uint8_t*)0x7fff001fecec = t856;
    *(uint8_t*)0x7fff001feceb = t857;
    *(uint8_t*)0x7fff001fecea = t858;
    *(uint8_t*)0x7fff001fece9 = t859;
    *(uint64_t*)0x7fff001fece8 = v6920;

    // 0x142a7a1e5: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t860;
    *(uint8_t*)0x7fff001fecce = t861;
    *(uint8_t*)0x7fff001feccd = t862;
    *(uint8_t*)0x7fff001feccc = t863;
    *(uint8_t*)0x7fff001feccb = t864;
    *(uint8_t*)0x7fff001fecca = t865;
    *(uint8_t*)0x7fff001fecc9 = t866;
    *(uint64_t*)0x7fff001fecc8 = v6941;

    // 0x142a7a20e: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6980;

    // 0x142a7a22c: and edi, esi
    *(bytes<0>*)<sym> = t867;

    // 0x142a7a22e: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t868;
    *(uint8_t*)0x7fff001fee26 = t869;
    *(uint8_t*)0x7fff001fee25 = t870;
    *(uint8_t*)0x7fff001fee24 = t871;
    *(uint8_t*)0x7fff001fee23 = t872;
    *(uint8_t*)0x7fff001fee22 = t873;
    *(uint8_t*)0x7fff001fee21 = t874;
    *(uint64_t*)0x7fff001fee20 = v7029;

    // 0x142a7a37f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7425;

    // 0x142a7a48e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7739;

    // 0x142a7a4c1: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x33;
    *(uint8_t*)0x7fff001fed8e = 0x7;
    *(uint8_t*)0x7fff001fed8d = 0x65;
    *(uint8_t*)0x7fff001fed8c = 0x70;
    *(uint8_t*)0x7fff001fed8b = 0xf3;
    *(uint8_t*)0x7fff001fed8a = 0x31;
    *(uint8_t*)0x7fff001fed89 = 0xb0;
    *(uint64_t*)0x7fff001fed88 = v7810;

    // 0x142a7a4cb: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t875;
    *(uint8_t*)0x7fff001fedb6 = t876;
    *(uint8_t*)0x7fff001fedb5 = t877;
    *(uint8_t*)0x7fff001fedb4 = t878;
    *(uint8_t*)0x7fff001fedb3 = t879;
    *(uint8_t*)0x7fff001fedb2 = t880;
    *(uint8_t*)0x7fff001fedb1 = t881;
    *(uint64_t*)0x7fff001fedb0 = v7141;

    // 0x142a7a4d2: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v7442;

    // 0x142a7a58c: cmp r10, rcx
    *(bytes<0>*)<sym> = t882;

    // 0x142a7a593: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8053;

    // 0x142a7a5d6: cmp r10, rcx
    *(bytes<0>*)<sym> = t883;

    // 0x142a7a5dc: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t884;
    *(uint8_t*)0x7fff001fee2f = t884;

    // 0x142a7a5e2: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = t885;
    *(uint8_t*)0x7fff001fecfe = t886;
    *(uint8_t*)0x7fff001fecfd = t887;
    *(uint8_t*)0x7fff001fecfc = t888;
    *(uint8_t*)0x7fff001fecfb = t889;
    *(uint8_t*)0x7fff001fecfa = t890;
    *(uint8_t*)0x7fff001fecf9 = t891;
    *(uint64_t*)0x7fff001fecf8 = v8068;

    // 0x142a7a612: mov r13d, r8d
    *(bytes<0>*)<sym> = t892;

    // 0x142a7a62a: cmp r10, rcx
    *(bytes<0>*)<sym> = t893;

    // 0x142a7a631: mov ebx, edi
    *(bytes<0>*)<sym> = t894;

    // 0x142a7a633: mov dword ptr [rbp - 0xd4], edi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t895;
    *(uint32_t*)0x7fff001fed5c = t894;

    // 0x142a7a668: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t896;
    *(uint8_t*)0x7fff001fed96 = t897;
    *(uint8_t*)0x7fff001fed95 = t898;
    *(uint8_t*)0x7fff001fed94 = t899;
    *(uint8_t*)0x7fff001fed93 = t900;
    *(uint8_t*)0x7fff001fed92 = t901;
    *(uint8_t*)0x7fff001fed91 = t902;
    *(uint64_t*)0x7fff001fed90 = v8308;

    // 0x142a7a6b4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8398;

    // 0x142a7a6be: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t903;
    *(uint8_t*)0x7fff001fed16 = t904;
    *(uint8_t*)0x7fff001fed15 = t905;
    *(uint8_t*)0x7fff001fed14 = t906;
    *(uint8_t*)0x7fff001fed13 = t907;
    *(uint8_t*)0x7fff001fed12 = t908;
    *(uint8_t*)0x7fff001fed11 = t909;
    *(uint64_t*)0x7fff001fed10 = v8422;

    // 0x142a7a70f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t910;
    *(uint8_t*)0x7fff001fed86 = t911;
    *(uint8_t*)0x7fff001fed85 = t912;
    *(uint8_t*)0x7fff001fed84 = t913;
    *(uint8_t*)0x7fff001fed83 = t914;
    *(uint8_t*)0x7fff001fed82 = t915;
    *(uint8_t*)0x7fff001fed81 = t916;
    *(uint64_t*)0x7fff001fed80 = v8483;

    // 0x142a7a72a: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8531;

    // 0x142a7a738: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8547;

    // 0x142a7a773: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8628;

    // 0x142a7a7c1: and ecx, eax
    *(bytes<0>*)<sym> = t917;

    // 0x142a7a7c3: add ecx, ecx
    *(bytes<0>*)<sym> = t918;

    // 0x142a7a7c5: lea r15d, [r8 + rax]
    *(bytes<0>*)<sym> = t919;

    // 0x142a7a7cc: sub r15d, ecx
    *(bytes<0>*)<sym> = t920;

    // 0x142a7a7d6: and edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t921;

    // 0x142a7a7e3: and eax, esi
    *(bytes<0>*)<sym> = t922;

    // 0x142a7a7e5: and r15d, esi
    *(bytes<0>*)<sym> = t923;

    // 0x142a7a7fd: add ecx, r12d
    *(bytes<0>*)<sym> = t924;

    // 0x142a7a803: cmp ebx, eax
    *(bytes<0>*)<sym> = t925;

    // 0x142a7a80c: cmp r15d, eax
    *(bytes<0>*)<sym> = t926;

    // 0x142a7a813: add ecx, r13d
    *(bytes<0>*)<sym> = t927;

    // 0x142a7a818: and ebx, r11d
    *(bytes<0>*)<sym> = t928;

    // 0x142a7a81b: sub ecx, edx
    *(bytes<0>*)<sym> = t929;

    // 0x142a7a81d: sub ecx, r10d
    *(bytes<0>*)<sym> = t930;

    // 0x142a7a820: and r11d, ecx
    *(bytes<0>*)<sym> = t931;

    // 0x142a7a831: and r8d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t932;

    // 0x142a7a83b: cmp edi, ebx
    *(bytes<0>*)<sym> = t933;

    // 0x142a7a840: add r12d, r13d
    *(bytes<0>*)<sym> = t934;

    // 0x142a7a845: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t935;

    // 0x142a7a850: and edi, r13d
    *(bytes<0>*)<sym> = t936;

    // 0x142a7a853: or edi, ecx
    *(bytes<0>*)<sym> = t937;

    // 0x142a7a857: cmp r11d, ebx
    *(bytes<0>*)<sym> = t938;

    // 0x142a7a87a: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t939;
    *(uint8_t*)0x7fff001fee46 = t940;
    *(uint8_t*)0x7fff001fee45 = t941;
    *(uint8_t*)0x7fff001fee44 = t942;
    *(uint8_t*)0x7fff001fee43 = t943;
    *(uint8_t*)0x7fff001fee42 = t944;
    *(uint8_t*)0x7fff001fee41 = t945;
    *(uint64_t*)0x7fff001fee40 = v9028;

    // 0x142a7a87d: mov qword ptr [rbx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t946;
    *(uint8_t*)0x7fff001fee4e = t947;
    *(uint8_t*)0x7fff001fee4d = t948;
    *(uint8_t*)0x7fff001fee4c = t949;
    *(uint8_t*)0x7fff001fee4b = t950;
    *(uint8_t*)0x7fff001fee4a = t951;
    *(uint8_t*)0x7fff001fee49 = t952;
    *(uint64_t*)0x7fff001fee48 = v8582;

    // 0x142a7a881: mov qword ptr [rbx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t953;
    *(uint8_t*)0x7fff001fee76 = t954;
    *(uint8_t*)0x7fff001fee75 = t955;
    *(uint8_t*)0x7fff001fee74 = t956;
    *(uint8_t*)0x7fff001fee73 = t957;
    *(uint8_t*)0x7fff001fee72 = t958;
    *(uint8_t*)0x7fff001fee71 = t959;
    *(uint64_t*)0x7fff001fee70 = v8693;

    // 0x142a7a88c: mov qword ptr [rbx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v9065;

    // 0x142a7a893: add edx, r10d
    *(bytes<0>*)<sym> = t960;

    // 0x142a7a896: neg edx
    *(bytes<0>*)<sym> = t961;

    // 0x142a7a89a: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t962;

    // 0x142a7a8a3: and ebx, r10d
    *(bytes<0>*)<sym> = t963;

    // 0x142a7a8a6: or ebx, ecx
    *(bytes<0>*)<sym> = t964;

    // 0x142a7a8a8: add ebx, r8d
    *(bytes<0>*)<sym> = t965;

    // 0x142a7a8ab: add esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t966;

    // 0x142a7a8ae: add esi, edi
    *(bytes<0>*)<sym> = t967;

    // 0x142a7a8b0: sub esi, ebx
    *(bytes<0>*)<sym> = t968;

    // 0x142a7a939: pshufd xmm3, xmm2, 0xee
    *(bytes<0>*)<sym> = t969;

    // 0x142a7a95c: mov edi, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t894;

    // 0x142a7a997: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t970;
    *(uint8_t*)0x7fff001fee96 = t971;
    *(uint8_t*)0x7fff001fee95 = t972;
    *(uint8_t*)0x7fff001fee94 = t973;
    *(uint8_t*)0x7fff001fee93 = t974;
    *(uint8_t*)0x7fff001fee92 = t975;
    *(uint8_t*)0x7fff001fee91 = t976;
    *(uint64_t*)0x7fff001fee90 = v9306;

    // 0x142a7a99b: mov qword ptr [r14 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9405;

    // 0x142a7a99f: mov qword ptr [r14 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9397;

    // 0x142a7a9e2: mov qword ptr [r14 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t977;
    *(uint8_t*)0x7fff001feece = t978;
    *(uint8_t*)0x7fff001feecd = t979;
    *(uint8_t*)0x7fff001feecc = t980;
    *(uint8_t*)0x7fff001feecb = t981;
    *(uint8_t*)0x7fff001feeca = t982;
    *(uint8_t*)0x7fff001feec9 = t983;
    *(uint64_t*)0x7fff001feec8 = v9496;

    // 0x142a7aa08: mov qword ptr [r14 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9529;

    // 0x142a7aa0f: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t984;

    // 0x142a7aa40: mov qword ptr [r14 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v9591;

    // 0x142a7aa47: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t985;

    // 0x142a7aa78: mov qword ptr [r14 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v9583;

    // 0x142a7aa7f: mov qword ptr [r14 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9653;

    // 0x142a7aa86: mov qword ptr [r14 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9645;

    // 0x142a7aa8d: mov eax, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t986;

    // 0x142a7aab5: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9741;

    // 0x142a7aad4: mov qword ptr [r14 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t987;
    *(uint8_t*)0x7fff001fef3e = t988;
    *(uint8_t*)0x7fff001fef3d = t989;
    *(uint8_t*)0x7fff001fef3c = t990;
    *(uint8_t*)0x7fff001fef3b = t991;
    *(uint8_t*)0x7fff001fef3a = t992;
    *(uint8_t*)0x7fff001fef39 = t993;
    *(uint64_t*)0x7fff001fef38 = v9776;

    // 0x142a7aafd: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t994;
    *(uint8_t*)0x7fff001fef46 = t995;
    *(uint8_t*)0x7fff001fef45 = t996;
    *(uint8_t*)0x7fff001fef44 = t997;
    *(uint8_t*)0x7fff001fef43 = t998;
    *(uint8_t*)0x7fff001fef42 = t999;
    *(uint8_t*)0x7fff001fef41 = t1000;
    *(uint64_t*)0x7fff001fef40 = v9830;

    // 0x142a7ab16: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1001;
    *(uint8_t*)0x7fff001fef66 = t1002;
    *(uint8_t*)0x7fff001fef65 = t1003;
    *(uint8_t*)0x7fff001fef64 = t1004;
    *(uint8_t*)0x7fff001fef63 = t1005;
    *(uint8_t*)0x7fff001fef62 = t1006;
    *(uint8_t*)0x7fff001fef61 = t1007;
    *(uint64_t*)0x7fff001fef60 = v9857;

    // 0x142a7ab35: mov qword ptr [r14 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1008;
    *(uint8_t*)0x7fff001fef96 = t1009;
    *(uint8_t*)0x7fff001fef95 = t1010;
    *(uint8_t*)0x7fff001fef94 = t1011;
    *(uint8_t*)0x7fff001fef93 = t1012;
    *(uint8_t*)0x7fff001fef92 = t1013;
    *(uint8_t*)0x7fff001fef91 = t1014;
    *(uint64_t*)0x7fff001fef90 = v9892;

    // 0x142a7ab5f: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1015;
    *(uint8_t*)0x7fff001fef9e = t1016;
    *(uint8_t*)0x7fff001fef9d = t1017;
    *(uint8_t*)0x7fff001fef9c = t1018;
    *(uint8_t*)0x7fff001fef9b = t1019;
    *(uint8_t*)0x7fff001fef9a = t1020;
    *(uint8_t*)0x7fff001fef99 = t1021;
    *(uint64_t*)0x7fff001fef98 = v9947;

    // 0x142a7abfe: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t1022;
    *(uint8_t*)0x7fff001fefb6 = t1023;
    *(uint8_t*)0x7fff001fefb5 = t1024;
    *(uint8_t*)0x7fff001fefb4 = t1025;
    *(uint8_t*)0x7fff001fefb3 = t1026;
    *(uint8_t*)0x7fff001fefb2 = t1027;
    *(uint8_t*)0x7fff001fefb1 = t1028;
    *(uint64_t*)0x7fff001fefb0 = v10087;

    // 0x142a7ac5b: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v10198;

    // 0x142a7ac7c: mov qword ptr [r14 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v10228;

    // 0x142a7acb6: mov qword ptr [r14 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v10281;

    // 0x14048d47e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x14048d483;

    // 0x14048d48b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x14048d48f;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t1029;
    *(uint8_t*)0x7fff001feff6 = t1030;
    *(uint8_t*)0x7fff001feff5 = t1031;
    *(uint8_t*)0x7fff001feff4 = t1032;
    *(uint8_t*)0x7fff001feff3 = t1033;
    *(uint8_t*)0x7fff001feff2 = t1034;
    *(uint8_t*)0x7fff001feff1 = t1035;
    *(uint64_t*)0x7fff001feff0 = v10532;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t1036;
    *(uint8_t*)0x7fff001fefee = t1037;
    *(uint8_t*)0x7fff001fefed = t1038;
    *(uint8_t*)0x7fff001fefec = t1039;
    *(uint8_t*)0x7fff001fefeb = t1040;
    *(uint8_t*)0x7fff001fefea = t1041;
    *(uint8_t*)0x7fff001fefe9 = t1042;
    *(uint64_t*)0x7fff001fefe8 = v10508;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t1043;
    *(uint8_t*)0x7fff001fefe6 = t1044;
    *(uint8_t*)0x7fff001fefe5 = t1045;
    *(uint8_t*)0x7fff001fefe4 = t1046;
    *(uint8_t*)0x7fff001fefe3 = t1047;
    *(uint8_t*)0x7fff001fefe2 = t1048;
    *(uint8_t*)0x7fff001fefe1 = t1049;
    *(uint64_t*)0x7fff001fefe0 = v10530;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10506;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1050;
    *(uint8_t*)0x7fff001fefd6 = t1051;
    *(uint8_t*)0x7fff001fefd5 = t1052;
    *(uint8_t*)0x7fff001fefd4 = t1053;
    *(uint8_t*)0x7fff001fefd3 = t1054;
    *(uint8_t*)0x7fff001fefd2 = t1055;
    *(uint8_t*)0x7fff001fefd1 = t1056;
    *(uint64_t*)0x7fff001fefd0 = v10516;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t1057;
    *(uint8_t*)0x7fff001fefce = t1058;
    *(uint8_t*)0x7fff001fefcd = t1059;
    *(uint8_t*)0x7fff001fefcc = t1060;
    *(uint8_t*)0x7fff001fefcb = t1061;
    *(uint8_t*)0x7fff001fefca = t1062;
    *(uint8_t*)0x7fff001fefc9 = t1063;
    *(uint64_t*)0x7fff001fefc8 = v10548;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1064;
    *(uint8_t*)0x7fff001fefc6 = t1065;
    *(uint8_t*)0x7fff001fefc5 = t1066;
    *(uint8_t*)0x7fff001fefc4 = t1067;
    *(uint8_t*)0x7fff001fefc3 = t1068;
    *(uint8_t*)0x7fff001fefc2 = t1069;
    *(uint8_t*)0x7fff001fefc1 = t1070;
    *(uint64_t*)0x7fff001fefc0 = v10546;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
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

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1071;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1072;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t1073;
    *(uint8_t*)0x7fff001fee86 = t1074;
    *(uint8_t*)0x7fff001fee85 = t1075;
    *(uint8_t*)0x7fff001fee84 = t1076;
    *(uint8_t*)0x7fff001fee83 = t1077;
    *(uint8_t*)0x7fff001fee82 = t1078;
    *(uint8_t*)0x7fff001fee81 = t1079;
    *(uint64_t*)0x7fff001fee80 = v10763;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v10869;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t1080;
    *(uint8_t*)0x7fff001fee6e = t1081;
    *(uint8_t*)0x7fff001fee6d = t1082;
    *(uint8_t*)0x7fff001fee6c = t1083;
    *(uint8_t*)0x7fff001fee6b = t1084;
    *(uint8_t*)0x7fff001fee6a = t1085;
    *(uint8_t*)0x7fff001fee69 = t1086;
    *(uint64_t*)0x7fff001fee68 = v10828;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v10871;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v10844;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v10865;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t1087;
    *(uint8_t*)0x7fff001fee16 = t1088;
    *(uint8_t*)0x7fff001fee15 = t1089;
    *(uint8_t*)0x7fff001fee14 = t1090;
    *(uint8_t*)0x7fff001fee13 = t1091;
    *(uint8_t*)0x7fff001fee12 = t1092;
    *(uint8_t*)0x7fff001fee11 = t1093;
    *(uint64_t*)0x7fff001fee10 = v10765;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
