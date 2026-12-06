# Devirtualized pseudocode — chain driver_14040320f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040320f` |
| seed | `0x2a2c8067903a2281` |
| insns_emulated | `1656` |
| expected_insns | `1569` |
| halt_reason | `cpu_fault=3 (disasm='rdmsr' va=0x14000ef37)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14000ef37` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1421 |
| raw mem_writes | 1888 |
| stmts after lifting | 3309 |
| constant-only writes before fold | 1460 |
| constant-only writes after fold  | 1460 |
| byte-stores coalesced | 185 |
| stmts killed by DCE | 1037 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x4126d67861634b3c
   rcx = 0x81375994
   rdx = 0xff51afd7ed558ccd
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef80
   rip = 0x14000ef37
```

## CSE common sub-expressions

```
    t1 = (v4555 ^ v4551)
    t2 = (v4557 * v4551)
    t3 = (v4568 >> 0x3c)
    t4 = (v4577 >> 0x20)
    t5 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
    t6 = (v4586 ^ v4564)
    t7 = (v4601 * v4551)
    t8 = (v4614 ^ v4612)
    t9 = (v4616 * v4612)
   t10 = (v4627 >> 0x3c)
   t11 = (v4636 >> 0x20)
   t12 = (v4638 >> (zext<64>(extract<7:0>(v4629)) & 0x3f))
   t13 = (v4645 ^ v4623)
   t14 = (v4652 * v4612)
   t15 = (v4659 ^ v4608)
   t16 = (v4670 ^ v4663)
   t17 = (v4694 ^ v4692)
   t18 = (v4698 * v4692)
   t19 = (v4709 >> 0x3c)
   t20 = (v4718 >> 0x20)
   t21 = (v4720 >> (zext<64>(extract<7:0>(v4711)) & 0x3f))
   t22 = (v4727 ^ v4705)
   t23 = (v4734 * v4692)
   t24 = (v4741 ^ v4608)
   t25 = (v4752 ^ v4745)
   t26 = (v4808 | v4754)
   t27 = concat(extract<63:8>(v4754), ((v4815 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4754), (((v4815 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v4828 ^ v4826)
   t30 = (v4830 * v4826)
   t31 = (v4841 >> 0x3c)
   t32 = (v4850 >> 0x20)
   t33 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t34 = (v4859 ^ v4837)
   t35 = (v4866 * v4826)
   t36 = (v4873 ^ v4608)
   t37 = (v4884 ^ v4877)
   t38 = concat(0x0, ((v4891 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4909)
   t40 = zext<?>(v4912)
   t41 = (v4933 ^ v4931)
   t42 = (v4935 * v4931)
   t43 = (v4946 >> 0x3c)
   t44 = (v4955 >> 0x20)
   t45 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
   t46 = (v4964 ^ v4942)
   t47 = (v4971 * v4931)
   t48 = (v4978 ^ v4608)
   t49 = (v4593 + v4982)
   t50 = (v5000 - v4804)
   t51 = (v5010 + v5002)
   t52 = (v5012 * v4913)
   t53 = (v4804 + v5020)
   t54 = (v4543 + v5024)
   t55 = (v5034 - v5024)
   t56 = (v5048 ^ v5044)
   t57 = (v5050 * v5044)
   t58 = (v5061 >> 0x3c)
   t59 = (v5070 >> 0x20)
   t60 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t61 = (v5086 + v5036)
   t62 = (v5079 ^ v5057)
   t63 = (v5096 * v5044)
   t64 = (v5109 ^ v5107)
   t65 = (v5111 * v5107)
   t66 = (v5122 >> 0x3c)
   t67 = (v5131 >> 0x20)
   t68 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
   t69 = (v5140 ^ v5118)
   t70 = (v5147 * v5107)
   t71 = (v5154 ^ v5103)
   t72 = (v5167 ^ v5165)
   t73 = (v5169 * v5165)
   t74 = (v5180 >> 0x3c)
   t75 = (v5189 >> 0x20)
   t76 = (v5191 >> (zext<64>(extract<7:0>(v5182)) & 0x3f))
   t77 = (v5205 ^ v5158)
   t78 = (v5198 ^ v5176)
   t79 = (v5214 * v5165)
   t80 = (v5221 ^ v5103)
   t81 = (v5232 ^ v5225)
   t82 = (v5026 + v5267)
   t83 = (v5234 | v5207)
   t84 = concat(extract<63:8>(v5290), ((v5295 == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v5290), (((v5295 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v5308 ^ v5306)
   t87 = (v5310 * v5306)
   t88 = (v5321 >> 0x3c)
   t89 = (v5330 >> 0x20)
   t90 = (v5332 >> (zext<64>(extract<7:0>(v5323)) & 0x3f))
   t91 = (v5339 ^ v5317)
   t92 = (v5346 * v5306)
   t93 = (v5353 ^ v5103)
   t94 = concat(0x0, ((v5379 == 1) ? 0x1 : 0x0))
   t95 = (v5046 ^ v5400)
   t96 = (v5402 * v5400)
   t97 = (v5413 >> 0x3c)
   t98 = (v5422 >> 0x20)
   t99 = (v5424 >> (zext<64>(extract<7:0>(v5415)) & 0x3f))
  t100 = zext<?>(v5439)
  t101 = zext<?>(v5442)
  t102 = (v5431 ^ v5409)
  t103 = (v5450 * v5400)
  t104 = (v5457 ^ v5103)
  t105 = (v4593 + v5461)
  t106 = (v5468 - v4804)
  t107 = (v5476 - v5020)
  t108 = (v5484 - v5267)
  t109 = (v5500 + v5492)
  t110 = (v5502 * v5443)
  t111 = (v5510 + v5282)
  t112 = (v5568 | v5443)
  t113 = (v5601 | v5575)
  t114 = (v5615 - v3507)
  t115 = (v5608 * v5617)
  t116 = (v5559 | v5599)
  t117 = (v5714 * v5730)
  t118 = (v5706 + v5748)
  t119 = (v5722 - v5748)
  t120 = (v5768 | v5265)
  t121 = (v5760 * v5770)
  t122 = (v5777 + v5752)
  t123 = (v5789 | v4754)
  t124 = (v5625 + v5818)
  t125 = (v5818 - v5828)
  t126 = concat(extract<63:8>(v5752), 0x0)
  t127 = concat(extract<63:8>(v5599), 0x38)
  t128 = (v5791 | v4672)
  t129 = concat(extract<63:8>(v5820), ((v5854 == 0) ? 0x1 : 0x0))
  t130 = concat(extract<63:8>(v5820), (((v5854 == 0) ? 0x1 : 0x0) & 0x38))
  t131 = zext<?>(v5910)
  t132 = (v5911 | v5770)
  t133 = (v5913 * v5830)
  t134 = (v5920 + v5828)
  t135 = (v5969 * v5996)
  t136 = (v6002 - v5998)
  t137 = (v6018 + v6010)
  t138 = (v6028 + v5998)
  t139 = (v6044 + v6036)
  t140 = (v6020 * v5770)
  t141 = (v6046 + v6054)
  t142 = (v6108 + v5461)
  t143 = (v6130 - v6126)
  t144 = (v6146 + v6138)
  t145 = (v6148 * v5443)
  t146 = (v6170 + v6156)
  t147 = (v6197 + v4982)
  t148 = (v6199 * v4913)
  t149 = (v6100 + v6207)
  t150 = (v6251 * v5996)
  t151 = -(v6259)
  t152 = (v6271 + v6263)
  t153 = (v6273 * v5770)
  t154 = (v6287 + v6259)
  t155 = (v6295 + v6281)
  t156 = (v6311 + v6303)
  t157 = (v6313 + v5514)
  t158 = (v5856 + v6341)
  t159 = (v6347 + v6341)
  t160 = zext<?>(v6374)
  t161 = zext<?>(v6489)
  t162 = zext<?>(v6566)
  t163 = zext<?>(v6681)
  t164 = zext<?>(v6910)
  t165 = zext<?>(v6949)
  t166 = zext<?>(v6988)
  t167 = zext<?>(v7065)
  t168 = zext<?>(v7180)
  t169 = zext<?>(v7257)
  t170 = zext<?>(v7334)
  t171 = (v6359 & 0xfffffffffffffff0)
  t172 = (v7375 - 0x8)
  t173 = (v7394 + v7392)
  t174 = (v7428 + v7392)
  t175 = (v7396 + 0x140003dc3)
  t176 = (v7457 + v7449)
  t177 = (v7382 - 0x8)
  t178 = (v7469 - 0xc0)
  t179 = (v7547 ^ v7545)
  t180 = concat(0x0, (((~(v7567) & ~(v7571)) == 1) ? 0x1 : 0x0))
  t181 = (0xffffffffffffff80 + v7481)
  t182 = (v7579 - v7543)
  t183 = (v7591 - v7549)
  t184 = (v7603 + v7595)
  t185 = (v7605 * v7575)
  t186 = (v7549 + v7543)
  t187 = (v7621 + v7615)
  t188 = (v7704 ^ v7545)
  t189 = (v7713 - v7706)
  t190 = (v7734 + v7726)
  t191 = (v7736 * v7619)
  t192 = (v7706 + v7543)
  t193 = (v7761 + v7744)
  t194 = (v7801 ^ v7545)
  t195 = (v7810 + v7803)
  t196 = (v7820 ^ v7545)
  t197 = (v7829 - v7613)
  t198 = (v7831 - v7822)
  t199 = (v7847 + v7839)
  t200 = (v7849 * v7619)
  t201 = (v7822 + v7613)
  t202 = (v7861 + v7857)
  t203 = (v7888 ^ v7545)
  t204 = (v7897 - v7890)
  t205 = (v7890 + v7543)
  t206 = (v7899 + v7926)
  t207 = (v7928 * v7748)
  t208 = (v7940 + v7907)
  t209 = concat(0x0, (((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0))
  t210 = (v8018 ^ v7545)
  t211 = (0xffffffffffffff40 + v7481)
  t212 = (v8029 - v7613)
  t213 = (v8039 - v8020)
  t214 = (v7650 ^ v8049)
  t215 = (v8053 * v8049)
  t216 = (v8064 >> 0x3c)
  t217 = (v8073 >> 0x20)
  t218 = (v8075 >> (zext<64>(extract<7:0>(v8066)) & 0x3f))
  t219 = (v8089 + v8041)
  t220 = (v8082 ^ v8060)
  t221 = (v8099 * v8049)
  t222 = (v8112 ^ v8110)
  t223 = (v8114 * v8110)
  t224 = (v8125 >> 0x3c)
  t225 = (v8134 >> 0x20)
  t226 = (v8136 >> (zext<64>(extract<7:0>(v8127)) & 0x3f))
  t227 = (v8143 ^ v8121)
  t228 = (v8150 * v8110)
  t229 = (v8106 ^ v8157)
  t230 = (v8170 ^ v8168)
  t231 = (v8183 * v8168)
  t232 = (v8194 >> 0x3c)
  t233 = (v8214 >> 0x20)
  t234 = (v8216 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
  t235 = (v8230 ^ v8161)
  t236 = (v8223 ^ v8190)
  t237 = (v8239 * v8168)
  t238 = (v8246 ^ v8157)
  t239 = (v8268 ^ v8250)
  t240 = (v8277 - v8279)
  t241 = (v8270 | v8232)
  t242 = concat(0x0, ((v8301 == 1) ? 0x1 : 0x0))
  t243 = (v8051 ^ v8305)
  t244 = (v8307 * v8305)
  t245 = (v8318 >> 0x3c)
  t246 = (v8327 >> 0x20)
  t247 = (v8329 >> (zext<64>(extract<7:0>(v8320)) & 0x3f))
  t248 = (v8336 ^ v8314)
  t249 = (v8358 * v8305)
  t250 = (v8365 ^ v8157)
  t251 = concat(0x0, ((v8384 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v8390)
  t253 = (v8020 + v8281)
  t254 = (v8406 + v8398)
  t255 = (v8091 * v8391)
  t256 = (v8408 + v8416)
  t257 = (v8432 ^ v7545)
  t258 = (v8031 - v8434)
  t259 = (v8449 + v8441)
  t260 = (v8434 + v8281)
  t261 = (v8467 + v8459)
  t262 = (v8451 * v8420)
  t263 = (v8469 + v8477)
  t264 = (v8502 ^ v7545)
  t265 = (v8511 - v8504)
  t266 = (v8521 + v8513)
  t267 = (v8531 ^ v7545)
  t268 = (v8027 - v8540)
  t269 = (v8542 - v8533)
  t270 = (v8558 + v8550)
  t271 = (v8523 * v7619)
  t272 = (v8533 - v8504)
  t273 = (v8572 - v8568)
  t274 = (v8588 + v8580)
  t275 = (v8560 * v8481)
  t276 = (v8590 + v8598)
  t277 = (v8504 + v8540)
  t278 = (v8610 + v8568)
  t279 = (v8602 * v8626)
  t280 = (v8618 + v8628)
  t281 = (v8640 ^ v7545)
  t282 = (v8660 ^ v7545)
  t283 = (v8662 - v8653)
  t284 = (v8677 + v8669)
  t285 = (v8653 + v7613)
  t286 = (v8695 + v8687)
  t287 = (v8711 ^ v8707)
  t288 = (v8713 * v8707)
  t289 = (v8724 >> 0x3c)
  t290 = (v8733 >> 0x20)
  t291 = (v8735 >> (zext<64>(extract<7:0>(v8726)) & 0x3f))
  t292 = (v8679 * v8626)
  t293 = (v8705 + v8749)
  t294 = (v8742 ^ v8720)
  t295 = (v8774 * v8707)
  t296 = (v8787 ^ v8785)
  t297 = (v8789 * v8785)
  t298 = (v8800 >> 0x3c)
  t299 = (v8809 >> 0x20)
  t300 = (v8811 >> (zext<64>(extract<7:0>(v8802)) & 0x3f))
  t301 = (v8818 ^ v8796)
  t302 = (v8825 * v8785)
  t303 = (v8781 ^ v8832)
  t304 = (v8845 ^ v8843)
  t305 = (v8847 * v8843)
  t306 = (v8858 >> 0x3c)
  t307 = (v8867 >> 0x20)
  t308 = (v8869 >> (zext<64>(extract<7:0>(v8860)) & 0x3f))
  t309 = (v8883 + v8836)
  t310 = (v8876 ^ v8854)
  t311 = (v8893 * v8843)
  t312 = (v8900 ^ v8832)
  t313 = (v8913 ^ v8911)
  t314 = (v8915 * v8911)
  t315 = (v8926 >> 0x3c)
  t316 = (v8935 >> 0x20)
  t317 = (v8937 >> (zext<64>(extract<7:0>(v8928)) & 0x3f))
  t318 = (v8951 ^ v8904)
  t319 = (v8944 ^ v8922)
  t320 = (v8960 * v8911)
  t321 = (v8967 ^ v8832)
  t322 = (v8978 ^ v8971)
  t323 = (v8430 * v8753)
  t324 = (v8494 * v8753)
  t325 = (v8980 | v8953)
  t326 = concat(0x0, ((v9018 == 1) ? 0x1 : 0x0))
  t327 = (v9024 ^ v9022)
  t328 = (v9026 * v9022)
  t329 = (v9037 >> 0x3c)
  t330 = (v9046 >> 0x20)
  t331 = (v9048 >> (zext<64>(extract<7:0>(v9039)) & 0x3f))
  t332 = (v9055 ^ v9033)
  t333 = (v9062 * v9022)
  t334 = (v9069 ^ v8832)
  t335 = concat(0x0, ((v9088 == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v9094)
  t337 = (v9119 ^ v9115)
  t338 = (v9121 * v9115)
  t339 = (v9132 >> 0x3c)
  t340 = (v9141 >> 0x20)
  t341 = (v9143 >> (zext<64>(extract<7:0>(v9134)) & 0x3f))
  t342 = (v9159 ^ v9157)
  t343 = (v9161 * v9157)
  t344 = (v9172 >> 0x3c)
  t345 = (v9181 >> 0x20)
  t346 = (v9183 >> (zext<64>(extract<7:0>(v9174)) & 0x3f))
  t347 = (v9150 ^ v9128)
  t348 = (v9197 * v9115)
  t349 = (v9190 ^ v9168)
  t350 = (v9208 * v9157)
  t351 = (v9215 ^ v9204)
  t352 = (v9226 ^ v9219)
  t353 = (v9237 ^ v9235)
  t354 = (v9239 * v9235)
  t355 = (v9250 >> 0x3c)
  t356 = (v9259 >> 0x20)
  t357 = (v9261 >> (zext<64>(extract<7:0>(v9252)) & 0x3f))
  t358 = (v9268 ^ v9246)
  t359 = (v9275 * v9235)
  t360 = (v9282 ^ v9204)
  t361 = (v9293 ^ v9286)
  t362 = (v9304 ^ v9302)
  t363 = (v9306 * v9302)
  t364 = (v9317 >> 0x3c)
  t365 = (v9326 >> 0x20)
  t366 = (v9328 >> (zext<64>(extract<7:0>(v9319)) & 0x3f))
  t367 = (v9295 | v9228)
  t368 = (v9335 ^ v9313)
  t369 = (v9349 * v9302)
  t370 = (v9356 ^ v9204)
  t371 = (v9367 ^ v9360)
  t372 = (v8885 * v9102)
  t373 = zext<?>(v9382)
  t374 = zext<?>(v9387)
  t375 = (v9395 - v9376)
  t376 = (v9397 + 0x10cbd)
  t377 = (v9405 * v9388)
  t378 = (v9369 | v9342)
  t379 = concat(0x0, ((v9429 == 1) ? 0x1 : 0x0))
  t380 = (v9454 ^ v9452)
  t381 = (v9456 * v9452)
  t382 = (v9467 >> 0x3c)
  t383 = (v9476 >> 0x20)
  t384 = (v9478 >> (zext<64>(extract<7:0>(v9469)) & 0x3f))
  t385 = zext<?>(v9507)
  t386 = (v9485 ^ v9463)
  t387 = (v9515 * v9452)
  t388 = (v9522 ^ v9204)
  t389 = (v9413 + v9376)
  t390 = (v9526 - v9533)
  t391 = (v9551 ^ v9549)
  t392 = (v9553 * v9549)
  t393 = (v9564 >> 0x3c)
  t394 = (v9573 >> 0x20)
  t395 = (v9575 >> (zext<64>(extract<7:0>(v9566)) & 0x3f))
  t396 = (v9589 + v9541)
  t397 = (v9582 ^ v9560)
  t398 = (v9599 * v9549)
  t399 = (v9606 ^ v8157)
  t400 = (v9591 * v9508)
  t401 = (v9621 - v9533)
  t402 = (v9533 + v9617)
  t403 = (v9623 - v9617)
  t404 = zext<?>(v9645)
  t405 = concat(0x0, ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9653)))
  t406 = (v9662 - v9631)
  t407 = zext<?>(v9673)
  t408 = (v9664 * v9674)
  t409 = (v9633 - v9676)
  t410 = (v9701 + v9693)
  t411 = (v9631 + v7491)
  t412 = (v9711 + v9676)
  t413 = (v9727 + v9719)
  t414 = (v9703 * v9646)
  t415 = (v9729 + v9737)
  t416 = (v9773 & v9775)
  t417 = (v9777 + v9777)
  t418 = (v9775 + v9792)
  t419 = (v9794 - v9784)
  t420 = (v9796 & v9806)
  t421 = (v9815 >> 0x25)
  t422 = (v9824 >> 0x24)
  t423 = zext<?>(v9833)
  t424 = zext<?>(v9849)
  t425 = (v9798 & v9806)
  t426 = zext<?>(v9873)
  t427 = zext<?>(v9882)
  t428 = (v9883 << 0x25)
  t429 = (v9891 | v9858)
  t430 = (v9508 | v9388)
  t431 = (v9912 | v9095)
  t432 = (v9921 - v9898)
  t433 = (v9931 * v9923)
  t434 = zext<?>(v9937)
  t435 = concat(extract<63:8>(v9938), (extract<7:0>(v9653) ^ 0x20))
  t436 = concat(extract<63:8>(v9938), ((extract<7:0>(v9653) ^ 0x20) + 0x43))
  t437 = -(v9898)
  t438 = (v9933 + v9898)
  t439 = (v9964 - v9933)
  t440 = (v9923 - v9933)
  t441 = (v9974 * v9680)
  t442 = (v9972 + v9990)
  t443 = (v9982 - v9990)
  t444 = (v10002 * v9741)
  t445 = (v10010 + v9994)
  t446 = zext<?>(v10024)
  t447 = zext<?>(v10027)
  t448 = (v10028 + v10028)
  t449 = (v10022 + v10043)
  t450 = (v10045 & v10047)
  t451 = -(v10035)
  t452 = (v10022 + v10056)
  t453 = (v10064 + 0x2bec6757)
  t454 = (v10074 >> 0x21)
  t455 = (v10083 >> 0x20)
  t456 = zext<?>(v10094)
  t457 = (v10066 & v10047)
  t458 = concat(0x0, (((~(v10118) & ~(v10122)) == 1) ? 0x1 : 0x0))
  t459 = zext<?>(v10126)
  t460 = zext<?>(v10168)
  t461 = zext<?>(v10177)
  t462 = zext<?>(v10186)
  t463 = (v10187 << 0x21)
  t464 = (v10195 | v10102)
  t465 = zext<?>(v10211)
  t466 = concat(extract<63:8>(v10212), ~(extract<7:0>(v10209)))
  t467 = concat(extract<63:8>(v10212), (~(extract<7:0>(v10209)) | ((v7967 == 1) ? 0x1 : 0x0)))
  t468 = zext<?>(v10224)
  t469 = zext<?>(v10227)
  t470 = (v10228 | v10235)
  t471 = (v10244 - v10202)
  t472 = (v10246 * v10237)
  t473 = (v10254 + v10202)
  t474 = (v10085 - v10277)
  t475 = (v10287 * v10279)
  t476 = (v10277 + v10289)
  t477 = (v10303 - v10293)
  t478 = (v10305 * v9905)
  t479 = (v10202 - v10293)
  t480 = (v10293 + v10313)
  t481 = (v10317 - v10313)
  t482 = (v10313 + v10301)
  t483 = (v10279 - v10341)
  t484 = (v10333 * v9674)
  t485 = (v10325 + v10357)
  t486 = (v10349 - v10357)
  t487 = (v10369 * v10235)
  t488 = (v10377 + v10361)
  t489 = (v10503 * v10237)
  t490 = (v10536 - v10538)
  t491 = (v10540 + v10548)
  t492 = (v10550 * v9914)
  t493 = (v10562 ^ v10209)
  t494 = (v10564 - v10538)
  t495 = (v10571 - v10558)
  t496 = (v10587 + v10579)
  t497 = (v10599 ^ v10597)
  t498 = (v10601 * v10597)
  t499 = (v10612 >> 0x3c)
  t500 = (v10621 >> 0x20)
  t501 = (v10623 >> (zext<64>(extract<7:0>(v10614)) & 0x3f))
  t502 = (v10639 ^ v10637)
  t503 = (v10641 * v10637)
  t504 = (v10652 >> 0x3c)
  t505 = (v10661 >> 0x20)
  t506 = (v10663 >> (zext<64>(extract<7:0>(v10654)) & 0x3f))
  t507 = (v10630 ^ v10608)
  t508 = (v10677 * v10597)
  t509 = (v10670 ^ v10648)
  t510 = (v10688 * v10637)
  t511 = (v10695 ^ v10684)
  t512 = (v10706 ^ v10699)
  t513 = (v10715 * v10708)
  t514 = (v10717 - v7907)
  t515 = (v10589 * v10729)
  t516 = (v10721 - v10558)
  t517 = (v10735 - v10731)
  t518 = (v10751 + v10743)
  t519 = (v10558 + v7942)
  t520 = (v10761 + v10731)
  t521 = (v10753 * v10777)
  t522 = (v10769 + v10779)
  t523 = (v10795 | v10791)
  t524 = (v10791 + v10534)
  t525 = (v10804 - v10797)
  t526 = (v10822 & v10824)
  t527 = (v10812 & v10824)
  t528 = (v10793 >> 0x21)
  t529 = zext<?>(v10855)
  t530 = (v10814 & v10824)
  t531 = zext<?>(v10879)
  t532 = (v10880 << 0x21)
  t533 = (v10899 | v10864)
  t534 = (v10913 - v10906)
  t535 = (v10915 * v10237)
  t536 = (v10923 + v10906)
  t537 = (v10950 * v10237)
  t538 = (v10981 + v7491)
  t539 = (v10983 + v9610)
  t540 = (v11010 * v9905)
  t541 = (v9905 * v11016)
  t542 = (v11022 + v11018)
  t543 = (v11024 * v10729)
  t544 = (v11018 - v11032)
  t545 = (v11044 + v11036)
  t546 = (v11046 * v10777)
  t547 = (v11012 + v7613)
  t548 = (v11058 + v11032)
  t549 = (v11066 + v11054)
  t550 = (v11082 + v11074)
  t551 = (v11084 + v9754)
  t552 = (v7483 + 0xc0)
  t553 = (v11102 + 0x8)
  t554 = (v11114 - 0x8)
  t555 = (v11116 + 0x8)
  t556 = (0x1c0 + v11191)
  t557 = (v11192 - 0x8)
  t558 = (v11194 - 0x8)
  t559 = (v11206 - 0x18)
  t560 = (0x10 + v11218)
  t561 = (v11232 * v11230)
  t562 = (v11238 >> 0x20)
  t563 = (v11247 >> 0x3c)
  t564 = (v11240 >> (zext<64>(extract<7:0>(v11249)) & 0x3f))
  t565 = (v11256 ^ v11234)
  t566 = (v11263 * v11230)
  t567 = (v11270 ^ v11228)
  t568 = zext<?>(v11281)
  t569 = zext<?>(v11286)
  t570 = (v11301 * v11274)
  t571 = (v11307 ^ v11303)
  t572 = extract<63:56>(v2048)
  t573 = extract<55:48>(v2048)
  t574 = extract<47:40>(v2048)
  t575 = extract<39:32>(v2048)
  t576 = extract<31:24>(v2048)
  t577 = extract<23:16>(v2048)
  t578 = extract<15:8>(v2048)
  t579 = extract<63:56>(v2050)
  t580 = extract<55:48>(v2050)
  t581 = extract<47:40>(v2050)
  t582 = extract<39:32>(v2050)
  t583 = extract<31:24>(v2050)
  t584 = extract<23:16>(v2050)
  t585 = extract<15:8>(v2050)
  t586 = extract<63:56>(v2054)
  t587 = extract<55:48>(v2054)
  t588 = extract<47:40>(v2054)
  t589 = extract<39:32>(v2054)
  t590 = extract<31:24>(v2054)
  t591 = extract<23:16>(v2054)
  t592 = extract<15:8>(v2054)
  t593 = extract<63:56>(v2058)
  t594 = extract<55:48>(v2058)
  t595 = extract<47:40>(v2058)
  t596 = extract<39:32>(v2058)
  t597 = extract<31:24>(v2058)
  t598 = extract<23:16>(v2058)
  t599 = extract<15:8>(v2058)
  t600 = extract<63:56>(v2056)
  t601 = extract<55:48>(v2056)
  t602 = extract<47:40>(v2056)
  t603 = extract<39:32>(v2056)
  t604 = extract<31:24>(v2056)
  t605 = extract<23:16>(v2056)
  t606 = extract<15:8>(v2056)
  t607 = extract<63:56>(v2051)
  t608 = extract<55:48>(v2051)
  t609 = extract<47:40>(v2051)
  t610 = extract<39:32>(v2051)
  t611 = extract<31:24>(v2051)
  t612 = extract<23:16>(v2051)
  t613 = extract<15:8>(v2051)
  t614 = extract<63:56>(v2053)
  t615 = extract<55:48>(v2053)
  t616 = extract<47:40>(v2053)
  t617 = extract<39:32>(v2053)
  t618 = extract<31:24>(v2053)
  t619 = extract<23:16>(v2053)
  t620 = extract<15:8>(v2053)
  t621 = extract<63:56>(v2055)
  t622 = extract<55:48>(v2055)
  t623 = extract<47:40>(v2055)
  t624 = extract<39:32>(v2055)
  t625 = extract<31:24>(v2055)
  t626 = extract<23:16>(v2055)
  t627 = extract<15:8>(v2055)
  t628 = extract<63:56>(v2057)
  t629 = extract<55:48>(v2057)
  t630 = extract<47:40>(v2057)
  t631 = extract<39:32>(v2057)
  t632 = extract<31:24>(v2057)
  t633 = extract<23:16>(v2057)
  t634 = extract<15:8>(v2057)
  t635 = extract<63:56>(v2403)
  t636 = extract<55:48>(v2403)
  t637 = extract<47:40>(v2403)
  t638 = extract<39:32>(v2403)
  t639 = extract<31:24>(v2403)
  t640 = extract<23:16>(v2403)
  t641 = extract<15:8>(v2403)
  t642 = extract<63:56>(v2059)
  t643 = extract<55:48>(v2059)
  t644 = extract<47:40>(v2059)
  t645 = extract<39:32>(v2059)
  t646 = extract<31:24>(v2059)
  t647 = extract<23:16>(v2059)
  t648 = extract<15:8>(v2059)
  t649 = extract<63:56>(v2049)
  t650 = extract<55:48>(v2049)
  t651 = extract<47:40>(v2049)
  t652 = extract<39:32>(v2049)
  t653 = extract<31:24>(v2049)
  t654 = extract<23:16>(v2049)
  t655 = extract<15:8>(v2049)
  t656 = extract<63:56>(v3468)
  t657 = extract<55:48>(v3468)
  t658 = extract<47:40>(v3468)
  t659 = extract<39:32>(v3468)
  t660 = extract<31:24>(v3468)
  t661 = extract<23:16>(v3468)
  t662 = extract<15:8>(v3468)
  t663 = extract<63:56>(v3494)
  t664 = extract<55:48>(v3494)
  t665 = extract<47:40>(v3494)
  t666 = extract<39:32>(v3494)
  t667 = extract<31:24>(v3494)
  t668 = extract<23:16>(v3494)
  t669 = extract<15:8>(v3494)
  t670 = extract<63:56>(v3507)
  t671 = extract<55:48>(v3507)
  t672 = extract<47:40>(v3507)
  t673 = extract<39:32>(v3507)
  t674 = extract<31:24>(v3507)
  t675 = extract<23:16>(v3507)
  t676 = extract<15:8>(v3507)
  t677 = extract<63:56>(v4672)
  t678 = extract<55:48>(v4672)
  t679 = extract<47:40>(v4672)
  t680 = extract<39:32>(v4672)
  t681 = extract<31:24>(v4672)
  t682 = extract<23:16>(v4672)
  t683 = extract<15:8>(v4672)
  t684 = extract<63:56>(v4754)
  t685 = extract<55:48>(v4754)
  t686 = extract<47:40>(v4754)
  t687 = extract<39:32>(v4754)
  t688 = extract<31:24>(v4754)
  t689 = extract<23:16>(v4754)
  t690 = extract<15:8>(v4754)
  t691 = extract<63:56>(v4886)
  t692 = extract<55:48>(v4886)
  t693 = extract<47:40>(v4886)
  t694 = extract<39:32>(v4886)
  t695 = extract<31:24>(v4886)
  t696 = extract<23:16>(v4886)
  t697 = extract<15:8>(v4886)
  t698 = (((v4815 == 1) ? 0x1 : 0x0) & 0x1)
  t699 = zext<?>(v4908)
  t700 = (extract<31:0>(v4906) & v4909)
  t701 = extract<63:56>(v4913)
  t702 = extract<55:48>(v4913)
  t703 = extract<47:40>(v4913)
  t704 = extract<39:32>(v4913)
  t705 = extract<31:24>(v4912)
  t706 = extract<23:16>(v4912)
  t707 = extract<15:8>(v4912)
  t708 = extract<63:56>(v4982)
  t709 = extract<55:48>(v4982)
  t710 = extract<47:40>(v4982)
  t711 = extract<39:32>(v4982)
  t712 = extract<31:24>(v4982)
  t713 = extract<23:16>(v4982)
  t714 = extract<15:8>(v4982)
  t715 = (v5357 - v5364)
  t716 = (((v5295 == 1) ? 0x1 : 0x0) & 0x1)
  t717 = zext<?>(v5438)
  t718 = (extract<31:0>(v5398) & v5439)
  t719 = extract<63:56>(v5514)
  t720 = extract<55:48>(v5514)
  t721 = extract<47:40>(v5514)
  t722 = extract<39:32>(v5514)
  t723 = extract<31:24>(v5514)
  t724 = extract<23:16>(v5514)
  t725 = extract<15:8>(v5514)
  t726 = extract<63:56>(v5443)
  t727 = extract<55:48>(v5443)
  t728 = extract<47:40>(v5443)
  t729 = extract<39:32>(v5443)
  t730 = extract<31:24>(v5442)
  t731 = extract<23:16>(v5442)
  t732 = extract<15:8>(v5442)
  t733 = extract<63:56>(v5730)
  t734 = extract<55:48>(v5730)
  t735 = extract<47:40>(v5730)
  t736 = extract<39:32>(v5730)
  t737 = extract<31:24>(v5730)
  t738 = extract<23:16>(v5730)
  t739 = extract<15:8>(v5730)
  t740 = extract<63:56>(v5858)
  t741 = extract<55:48>(v5858)
  t742 = extract<47:40>(v5858)
  t743 = extract<39:32>(v5858)
  t744 = extract<31:24>(v5858)
  t745 = extract<23:16>(v5858)
  t746 = extract<15:8>(v5858)
  t747 = extract<63:56>(v5820)
  t748 = extract<55:48>(v5820)
  t749 = extract<47:40>(v5820)
  t750 = extract<39:32>(v5820)
  t751 = extract<31:24>(v5820)
  t752 = extract<23:16>(v5820)
  t753 = extract<15:8>(v5820)
  t754 = extract<63:56>(v5781)
  t755 = extract<55:48>(v5781)
  t756 = extract<47:40>(v5781)
  t757 = extract<39:32>(v5781)
  t758 = extract<31:24>(v5781)
  t759 = extract<23:16>(v5781)
  t760 = extract<15:8>(v5781)
  t761 = (((v5854 == 0) ? 0x1 : 0x0) & 0x38)
  t762 = zext<?>(v5909)
  t763 = extract<63:56>(v5924)
  t764 = extract<55:48>(v5924)
  t765 = extract<47:40>(v5924)
  t766 = extract<39:32>(v5924)
  t767 = extract<31:24>(v5924)
  t768 = extract<23:16>(v5924)
  t769 = extract<15:8>(v5924)
  t770 = extract<63:56>(v6058)
  t771 = extract<55:48>(v6058)
  t772 = extract<47:40>(v6058)
  t773 = extract<39:32>(v6058)
  t774 = extract<31:24>(v6058)
  t775 = extract<23:16>(v6058)
  t776 = extract<15:8>(v6058)
  t777 = extract<63:56>(v6178)
  t778 = extract<55:48>(v6178)
  t779 = extract<47:40>(v6178)
  t780 = extract<39:32>(v6178)
  t781 = extract<31:24>(v6178)
  t782 = extract<23:16>(v6178)
  t783 = extract<15:8>(v6178)
  t784 = extract<63:56>(v6211)
  t785 = extract<55:48>(v6211)
  t786 = extract<47:40>(v6211)
  t787 = extract<39:32>(v6211)
  t788 = extract<31:24>(v6211)
  t789 = extract<23:16>(v6211)
  t790 = extract<15:8>(v6211)
  t791 = concat(v5872, v5873, v5874, v5875, v5876, v5877, v5878, v5879, v5861, v5862, v5863, v5864, v5865, v5866, v5867, v5868)
  t792 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t793 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t794 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t795 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t796 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5883, v5884, v5885, v5886, v5887, v5888, v5889, v5890)
  t797 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t798 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t799 = concat(v5933, v5934, v5935, v5936, v5937, v5938, v5939, v5940, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t800 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t801 = concat(v6067, v6068, v6069, v6070, v6071, v6072, v6073, v6074, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t802 = extract<63:56>(v7396)
  t803 = extract<55:48>(v7396)
  t804 = extract<47:40>(v7396)
  t805 = extract<39:32>(v7396)
  t806 = extract<31:24>(v7396)
  t807 = extract<23:16>(v7396)
  t808 = extract<15:8>(v7396)
  t809 = extract<63:56>(v7430)
  t810 = extract<55:48>(v7430)
  t811 = extract<47:40>(v7430)
  t812 = extract<39:32>(v7430)
  t813 = extract<31:24>(v7430)
  t814 = extract<23:16>(v7430)
  t815 = extract<15:8>(v7430)
  t816 = extract<63:56>(v6337)
  t817 = extract<55:48>(v6337)
  t818 = extract<47:40>(v6337)
  t819 = extract<39:32>(v6337)
  t820 = extract<31:24>(v6337)
  t821 = extract<23:16>(v6337)
  t822 = extract<15:8>(v6337)
  t823 = extract<63:56>(v7491)
  t824 = extract<55:48>(v7491)
  t825 = extract<47:40>(v7491)
  t826 = extract<39:32>(v7491)
  t827 = extract<31:24>(v7491)
  t828 = extract<23:16>(v7491)
  t829 = extract<15:8>(v7491)
  t830 = extract<63:56>(v7504)
  t831 = extract<55:48>(v7504)
  t832 = extract<47:40>(v7504)
  t833 = extract<39:32>(v7504)
  t834 = extract<31:24>(v7504)
  t835 = extract<23:16>(v7504)
  t836 = extract<15:8>(v7504)
  t837 = extract<63:56>(v7517)
  t838 = extract<55:48>(v7517)
  t839 = extract<47:40>(v7517)
  t840 = extract<39:32>(v7517)
  t841 = extract<31:24>(v7517)
  t842 = extract<23:16>(v7517)
  t843 = extract<15:8>(v7517)
  t844 = extract<63:56>(v7530)
  t845 = extract<55:48>(v7530)
  t846 = extract<47:40>(v7530)
  t847 = extract<39:32>(v7530)
  t848 = extract<31:24>(v7530)
  t849 = extract<23:16>(v7530)
  t850 = extract<15:8>(v7530)
  t851 = (v7545 - v7556)
  t852 = extract<63:56>(v7637)
  t853 = extract<55:48>(v7637)
  t854 = extract<47:40>(v7637)
  t855 = extract<39:32>(v7637)
  t856 = extract<31:24>(v7637)
  t857 = extract<23:16>(v7637)
  t858 = extract<15:8>(v7637)
  t859 = extract<63:56>(v7652)
  t860 = extract<55:48>(v7652)
  t861 = extract<47:40>(v7652)
  t862 = extract<39:32>(v7652)
  t863 = extract<31:24>(v7652)
  t864 = extract<23:16>(v7652)
  t865 = extract<15:8>(v7652)
  t866 = extract<63:56>(v7665)
  t867 = extract<55:48>(v7665)
  t868 = extract<47:40>(v7665)
  t869 = extract<39:32>(v7665)
  t870 = extract<31:24>(v7665)
  t871 = extract<23:16>(v7665)
  t872 = extract<15:8>(v7665)
  t873 = extract<63:56>(v7593)
  t874 = extract<55:48>(v7593)
  t875 = extract<47:40>(v7593)
  t876 = extract<39:32>(v7593)
  t877 = extract<31:24>(v7593)
  t878 = extract<23:16>(v7593)
  t879 = extract<15:8>(v7593)
  t880 = extract<63:56>(v7907)
  t881 = extract<55:48>(v7907)
  t882 = extract<47:40>(v7907)
  t883 = extract<39:32>(v7907)
  t884 = extract<31:24>(v7907)
  t885 = extract<23:16>(v7907)
  t886 = extract<15:8>(v7907)
  t887 = extract<63:56>(v7942)
  t888 = extract<55:48>(v7942)
  t889 = extract<47:40>(v7942)
  t890 = extract<39:32>(v7942)
  t891 = extract<31:24>(v7942)
  t892 = extract<23:16>(v7942)
  t893 = extract<15:8>(v7942)
  t894 = (v7545 - v7963)
  t895 = ((v7967 == 1) ? 0x1 : 0x0)
  t896 = (v7545 - v7977)
  t897 = extract<63:56>(v7812)
  t898 = extract<55:48>(v7812)
  t899 = extract<47:40>(v7812)
  t900 = extract<39:32>(v7812)
  t901 = extract<31:24>(v7812)
  t902 = extract<23:16>(v7812)
  t903 = extract<15:8>(v7812)
  t904 = extract<63:56>(v8051)
  t905 = extract<55:48>(v8051)
  t906 = extract<47:40>(v8051)
  t907 = extract<39:32>(v8051)
  t908 = extract<31:24>(v8051)
  t909 = extract<23:16>(v8051)
  t910 = extract<15:8>(v8051)
  t911 = extract<63:56>(v7373)
  t912 = extract<55:48>(v7373)
  t913 = extract<47:40>(v7373)
  t914 = extract<39:32>(v7373)
  t915 = extract<31:24>(v7373)
  t916 = extract<23:16>(v7373)
  t917 = extract<15:8>(v7373)
  t918 = extract<63:56>(v8157)
  t919 = extract<55:48>(v8157)
  t920 = extract<47:40>(v8157)
  t921 = extract<39:32>(v8157)
  t922 = extract<31:24>(v8157)
  t923 = extract<23:16>(v8157)
  t924 = extract<15:8>(v8157)
  t925 = extract<63:56>(v8345)
  t926 = extract<55:48>(v8345)
  t927 = extract<47:40>(v8345)
  t928 = extract<39:32>(v8345)
  t929 = extract<31:24>(v8345)
  t930 = extract<23:16>(v8345)
  t931 = extract<15:8>(v8345)
  t932 = (v8369 - v8376)
  t933 = (extract<31:0>(v8388) & extract<31:0>(v8303))
  t934 = extract<63:56>(v8420)
  t935 = extract<55:48>(v8420)
  t936 = extract<47:40>(v8420)
  t937 = extract<39:32>(v8420)
  t938 = extract<31:24>(v8390)
  t939 = extract<23:16>(v8390)
  t940 = extract<15:8>(v8390)
  t941 = extract<63:56>(v7545)
  t942 = extract<55:48>(v7545)
  t943 = extract<47:40>(v7545)
  t944 = extract<39:32>(v7545)
  t945 = extract<31:24>(v7545)
  t946 = extract<23:16>(v7545)
  t947 = extract<15:8>(v7545)
  t948 = extract<63:56>(v8755)
  t949 = extract<55:48>(v8755)
  t950 = extract<47:40>(v8755)
  t951 = extract<39:32>(v8755)
  t952 = extract<31:24>(v8755)
  t953 = extract<23:16>(v8755)
  t954 = extract<15:8>(v8755)
  t955 = extract<63:56>(v8987)
  t956 = extract<55:48>(v8987)
  t957 = extract<47:40>(v8987)
  t958 = extract<39:32>(v8987)
  t959 = extract<31:24>(v8987)
  t960 = extract<23:16>(v8987)
  t961 = extract<15:8>(v8987)
  t962 = (v9073 - v9080)
  t963 = (extract<31:0>(v9092) & extract<31:0>(v9020))
  t964 = extract<63:56>(v9095)
  t965 = extract<55:48>(v9095)
  t966 = extract<47:40>(v9095)
  t967 = extract<39:32>(v9095)
  t968 = extract<31:24>(v9094)
  t969 = extract<23:16>(v9094)
  t970 = extract<15:8>(v9094)
  t971 = extract<31:0>(v9380)
  t972 = (v9382 & extract<31:0>(v9385))
  t973 = extract<63:56>(v9494)
  t974 = extract<55:48>(v9494)
  t975 = extract<47:40>(v9494)
  t976 = extract<39:32>(v9494)
  t977 = extract<31:24>(v9494)
  t978 = extract<23:16>(v9494)
  t979 = extract<15:8>(v9494)
  t980 = (extract<31:0>(v9450) & extract<31:0>(v9385))
  t981 = (v8390 & extract<31:0>(v9643))
  t982 = ((((~(v7988) & ~(v7992)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9653))
  t983 = zext<?>(v9672)
  t984 = extract<63:56>(v9674)
  t985 = extract<55:48>(v9674)
  t986 = extract<47:40>(v9674)
  t987 = extract<39:32>(v9674)
  t988 = extract<31:24>(v9673)
  t989 = extract<23:16>(v9673)
  t990 = extract<15:8>(v9673)
  t991 = extract<63:56>(v9646)
  t992 = extract<55:48>(v9646)
  t993 = extract<47:40>(v9646)
  t994 = extract<39:32>(v9646)
  t995 = extract<31:24>(v9645)
  t996 = extract<23:16>(v9645)
  t997 = extract<15:8>(v9645)
  t998 = extract<63:56>(v9754)
  t999 = extract<55:48>(v9754)
  t1000 = extract<47:40>(v9754)
  t1001 = extract<39:32>(v9754)
  t1002 = extract<31:24>(v9754)
  t1003 = extract<23:16>(v9754)
  t1004 = extract<15:8>(v9754)
  t1005 = (extract<31:0>(v9826) & 0x43763fb)
  t1006 = (v9808 - v9792)
  t1007 = (extract<31:0>(v9817) + zext<?>(v9843))
  t1008 = (v9808 - v9858)
  t1009 = (v9849 - (v9833 + zext<?>(v9867)))
  t1010 = (v9873 + 0x61bb1fd)
  t1011 = extract<31:0>(v9653)
  t1012 = extract<31:0>(v10022)
  t1013 = (v10024 & 0x2bec6757)
  t1014 = (extract<31:0>(v10087) & 0x2700fe52)
  t1015 = (v10102 - v10049)
  t1016 = (extract<31:0>(v10124) | v10094)
  t1017 = (v10049 - v10043)
  t1018 = extract<63:56>(v10144)
  t1019 = extract<55:48>(v10144)
  t1020 = extract<47:40>(v10144)
  t1021 = extract<39:32>(v10144)
  t1022 = extract<31:24>(v10144)
  t1023 = extract<23:16>(v10144)
  t1024 = extract<15:8>(v10144)
  t1025 = extract<63:56>(v10014)
  t1026 = extract<55:48>(v10014)
  t1027 = extract<47:40>(v10014)
  t1028 = extract<39:32>(v10014)
  t1029 = extract<31:24>(v10014)
  t1030 = extract<23:16>(v10014)
  t1031 = extract<15:8>(v10014)
  t1032 = (extract<31:0>(v10076) + zext<?>(v10136))
  t1033 = (v10168 - v10126)
  t1034 = (v10177 + 0x53807f29)
  t1035 = extract<31:0>(v10209)
  t1036 = (~(extract<7:0>(v10209)) | ((v7967 == 1) ? 0x1 : 0x0))
  t1037 = zext<?>(v10223)
  t1038 = (v10224 & 0x1)
  t1039 = extract<63:56>(v10258)
  t1040 = extract<55:48>(v10258)
  t1041 = extract<47:40>(v10258)
  t1042 = extract<39:32>(v10258)
  t1043 = extract<31:24>(v10258)
  t1044 = extract<23:16>(v10258)
  t1045 = extract<15:8>(v10258)
  t1046 = extract<63:56>(v10381)
  t1047 = extract<55:48>(v10381)
  t1048 = extract<47:40>(v10381)
  t1049 = extract<39:32>(v10381)
  t1050 = extract<31:24>(v10381)
  t1051 = extract<23:16>(v10381)
  t1052 = extract<15:8>(v10381)
  t1053 = extract<63:56>(v10515)
  t1054 = extract<55:48>(v10515)
  t1055 = extract<47:40>(v10515)
  t1056 = extract<39:32>(v10515)
  t1057 = extract<31:24>(v10515)
  t1058 = extract<23:16>(v10515)
  t1059 = extract<15:8>(v10515)
  t1060 = (v10833 - v10826)
  t1061 = (extract<31:0>(v10840) + zext<?>(v10849))
  t1062 = (v10833 - v10864)
  t1063 = (v10855 - zext<?>(v10873))
  t1064 = extract<63:56>(v10783)
  t1065 = extract<55:48>(v10783)
  t1066 = extract<47:40>(v10783)
  t1067 = extract<39:32>(v10783)
  t1068 = extract<31:24>(v10783)
  t1069 = extract<23:16>(v10783)
  t1070 = extract<15:8>(v10783)
  t1071 = extract<63:56>(v10927)
  t1072 = extract<55:48>(v10927)
  t1073 = extract<47:40>(v10927)
  t1074 = extract<39:32>(v10927)
  t1075 = extract<31:24>(v10927)
  t1076 = extract<23:16>(v10927)
  t1077 = extract<15:8>(v10927)
  t1078 = extract<63:56>(v10962)
  t1079 = extract<55:48>(v10962)
  t1080 = extract<47:40>(v10962)
  t1081 = extract<39:32>(v10962)
  t1082 = extract<31:24>(v10962)
  t1083 = extract<23:16>(v10962)
  t1084 = extract<15:8>(v10962)
  t1085 = extract<63:56>(v10991)
  t1086 = extract<55:48>(v10991)
  t1087 = extract<47:40>(v10991)
  t1088 = extract<39:32>(v10991)
  t1089 = extract<31:24>(v10991)
  t1090 = extract<23:16>(v10991)
  t1091 = extract<15:8>(v10991)
  t1092 = extract<63:56>(v11170)
  t1093 = extract<55:48>(v11170)
  t1094 = extract<47:40>(v11170)
  t1095 = extract<39:32>(v11170)
  t1096 = extract<31:24>(v11170)
  t1097 = extract<23:16>(v11170)
  t1098 = extract<15:8>(v11170)
  t1099 = (extract<31:0>(v11274) * 0x8a0c7b85)
  t1100 = (v11281 ^ 0xef3c8220)
  t1101 = extract<31:24>(v11286)
  t1102 = extract<23:16>(v11286)
  t1103 = extract<15:8>(v11286)
  t1104 = extract<7:0>(v11286)
  t1105 = extract<63:56>(v11309)
  t1106 = extract<55:48>(v11309)
  t1107 = extract<47:40>(v11309)
  t1108 = extract<39:32>(v11309)
  t1109 = extract<31:24>(v11309)
  t1110 = extract<23:16>(v11309)
  t1111 = extract<15:8>(v11309)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14145f3cf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bfd590: mov rbp, rsp
    rbp = v2770;

    // 0x141bfd59a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bfd5a6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141bfd5fc: imul r8, rax
    r8 = v2880;

    // 0x141bfd64b: imul rsi, rax
    rsi = v2974;

    // 0x141bfd666: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141bfd673: mov r9, rcx
    r9 = v3013;

    // 0x141bfd679: mov r13, rcx
    r13 = v3013;

    // 0x141bfd68a: mov r14, r15
    r14 = v3042;

    // 0x141bfd698: add r14, rbx
    r14 = v3055;

    // 0x141bfd6a6: mov rdi, r12
    rdi = v3078;

    // 0x141bfd6ad: add rdi, r14
    rdi = v3059;

    // 0x141bfd6cd: add rax, rax
    rax = v3117;

    // 0x141bfd6da: add rdi, r10
    rdi = v3132;

    // 0x141bfd6dd: mov r10, rdi
    r10 = v3134;

    // 0x141bfd6e0: sub rdi, rax
    rdi = v3134;

    // 0x141bfd6f8: mov rax, rcx
    rax = v3013;

    // 0x141bfd71d: imul rsi, r11
    rsi = v3225;

    // 0x141bfd72e: mov r12, r8
    r12 = v3108;

    // 0x141bfd78e: mov r14, qword ptr [rbp - 0x50]
    r14 = v2805;

    // 0x141bfd7ac: mov r13, qword ptr [rbp - 0x20]
    r13 = v2923;

    // 0x141bfd7b0: imul rdi, r13
    rdi = v3431;

    // 0x141bfd7b7: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x141bfd7bb: mov r15, qword ptr [rax]
    r15 = v2710;

    // 0x141bfd7c5: mov r8, qword ptr [rax + 8]
    r8 = v2048;

    // 0x141bfd7d0: mov r8, qword ptr [rax + 0xc0]
    r8 = v2390;

    // 0x141bfd7de: mov r8, qword ptr [rax + 0xe8]
    r8 = v2051;

    // 0x141bfd7e9: mov rax, qword ptr [rax + 0x158]
    rax = v2059;

    // 0x141bfd805: mov r12, r14
    r12 = v3401;

    // 0x141bfd808: mov r8, qword ptr [rbp - 0x28]
    r8 = v2792;

    // 0x141bfd80f: mov rax, rdx
    rax = v3544;

    // 0x141bfd82b: imul rsi, rax
    rsi = v3564;

    // 0x141bfd856: imul rsi, rax
    rsi = v3633;

    // 0x141bfd871: mov rdi, rcx
    rdi = v3013;

    // 0x141bfd874: mov rax, rcx
    rax = v3013;

    // 0x141bfd877: xor rax, rsi
    rax = v3672;

    // 0x141bfd87e: mov rcx, rax
    rcx = v3685;

    // 0x141bfd885: mov rdx, rax
    rdx = v3685;

    // 0x141bfd89c: mov r8, rdi
    r8 = v3674;

    // 0x141bfd89f: mov r9, rdi
    r9 = v3674;

    // 0x141bfd8a2: xor r8, rax
    r8 = v3721;

    // 0x141bfd8a9: mov rcx, r8
    rcx = v3734;

    // 0x141bfd8b0: mov rdi, r8
    rdi = v3734;

    // 0x141bfd8d2: mov r8, r9
    r8 = v3725;

    // 0x141bfd8d5: mov r11, r9
    r11 = v3725;

    // 0x141bfd8d8: xor r8, rax
    r8 = v3785;

    // 0x141bfd8df: mov rcx, r8
    rcx = v3798;

    // 0x141bfd8e6: mov r9, r8
    r9 = v3798;

    // 0x141bfd91e: mov r8, r11
    r8 = v3789;

    // 0x141bfd921: xor r8, rdi
    r8 = v3864;

    // 0x141bfd928: mov rcx, r8
    rcx = v3875;

    // 0x141bfd92f: mov r9, r8
    r9 = v3875;

    // 0x141bfd963: mov r8, r11
    r8 = v3789;

    // 0x141bfd966: xor r8, rax
    r8 = v3947;

    // 0x141bfd96d: mov rcx, r8
    rcx = v3958;

    // 0x141bfd974: mov r9, r8
    r9 = v3958;

    // 0x141bfd9aa: mov r8, r11
    r8 = v3789;

    // 0x141bfd9ad: xor r8, rdi
    r8 = v4035;

    // 0x141bfd9b4: mov rcx, r8
    rcx = v4046;

    // 0x141bfd9bb: mov rsi, r8
    rsi = v4046;

    // 0x141bfd9cf: mov r9, r11
    r9 = v3789;

    // 0x141bfd9d2: xor r9, rax
    r9 = v4075;

    // 0x141bfd9d9: mov rcx, r9
    rcx = v4086;

    // 0x141bfd9e0: mov r10, r9
    r10 = v4086;

    // 0x141bfda12: mov rdi, r11
    rdi = v3789;

    // 0x141bfda15: xor rdi, rax
    rdi = v4153;

    // 0x141bfda1c: mov rcx, rdi
    rcx = v4164;

    // 0x141bfda23: mov r9, rdi
    r9 = v4164;

    // 0x141bfda44: mov r10, qword ptr [rbp - 0x10]
    r10 = v2838;

    // 0x141bfda4e: mov rdi, rdx
    rdi = v4031;

    // 0x141bfda54: mov r14, rdi
    r14 = v4233;

    // 0x141bfda68: sub rdi, rdx
    rdi = v4254;

    // 0x141bfda7c: imul rdi, rcx
    rdi = v4264;

    // 0x141bfda90: mov r8, r11
    r8 = v3789;

    // 0x141bfda97: xor r8, rax
    r8 = v4298;

    // 0x141bfda9e: mov rcx, r8
    rcx = v4320;

    // 0x141bfdaa5: mov r9, r8
    r9 = v4320;

    // 0x141bfdace: mov r9, rcx
    r9 = v4391;

    // 0x141bfdadb: mov r8, r11
    r8 = v3789;

    // 0x141bfdade: xor r8, rax
    r8 = v4395;

    // 0x141bfdae5: mov rcx, r8
    rcx = v4406;

    // 0x141bfdaec: mov r11, r8
    r11 = v4406;

    // 0x141bfdaf9: mov r10, r9
    r10 = v4393;

    // 0x141bfdb0d: sub r11, rdx
    r11 = v4468;

    // 0x141bfdb17: mov rax, r11
    rax = v4475;

    // 0x141bfdb2a: lea rax, [rdx + r15]
    rax = v3455;

    // 0x141bfdb35: mov r9, r14
    r9 = v4241;

    // 0x141bfdb43: add r15, r8
    r15 = v4537;

    // 0x141bfdb50: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3507;

    // 0x141bfdb54: mov rdi, rsi
    rdi = v4553;

    // 0x141bfdb57: xor rdi, rdx
    rdi = t1;

    // 0x141bfdb5a: imul rdi, rdx
    rdi = t2;

    // 0x141bfdb5e: mov rcx, rdi
    rcx = v4564;

    // 0x141bfdb61: shr rcx, 0x3c
    rcx = t3;

    // 0x141bfdb65: mov rax, rdi
    rax = v4564;

    // 0x141bfdb68: shr rax, 0x20
    rax = t4;

    // 0x141bfdb6c: shr rax, cl
    rax = t5;

    // 0x141bfdb6f: sub r9, r8
    r9 = v4529;

    // 0x141bfdb72: xor rax, rdi
    rax = t6;

    // 0x141bfdb75: imul rax, rdx
    rax = t7;

    // 0x141bfdb83: mov rdi, rsi
    rdi = v4553;

    // 0x141bfdb86: xor rdi, rdx
    rdi = t8;

    // 0x141bfdb89: imul rdi, rdx
    rdi = t9;

    // 0x141bfdb8d: mov rcx, rdi
    rcx = v4623;

    // 0x141bfdb90: shr rcx, 0x3c
    rcx = t10;

    // 0x141bfdb94: mov r8, rdi
    r8 = v4623;

    // 0x141bfdb97: shr r8, 0x20
    r8 = t11;

    // 0x141bfdb9b: shr r8, cl
    r8 = t12;

    // 0x141bfdb9e: xor r8, rdi
    r8 = t13;

    // 0x141bfdba1: imul r8, rdx
    r8 = t14;

    // 0x141bfdba5: xor r8, rax
    r8 = t15;

    // 0x141bfdbb2: xor rcx, r8
    rcx = t16;

    // 0x141bfdbb5: mov r10, rcx
    r10 = v4672;

    // 0x141bfdbc6: mov rdi, rsi
    rdi = v4553;

    // 0x141bfdbc9: mov rbx, rsi
    rbx = v4553;

    // 0x141bfdbcc: xor rdi, rdx
    rdi = t17;

    // 0x141bfdbcf: imul rdi, rdx
    rdi = t18;

    // 0x141bfdbd3: mov rcx, rdi
    rcx = v4705;

    // 0x141bfdbd6: shr rcx, 0x3c
    rcx = t19;

    // 0x141bfdbda: mov r8, rdi
    r8 = v4705;

    // 0x141bfdbdd: shr r8, 0x20
    r8 = t20;

    // 0x141bfdbe1: shr r8, cl
    r8 = t21;

    // 0x141bfdbe4: xor r8, rdi
    r8 = t22;

    // 0x141bfdbe7: imul r8, rdx
    r8 = t23;

    // 0x141bfdbeb: xor r8, rax
    r8 = t24;

    // 0x141bfdbf8: xor rdx, r8
    rdx = t25;

    // 0x141bfdc19: imul r11, rcx
    r11 = v4783;

    // 0x141bfdc1d: mov rcx, r10
    rcx = v4679;

    // 0x141bfdc20: or rcx, rdx
    rcx = t26;

    // 0x141bfdc23: sete dl
    rdx = t27;

    // 0x141bfdc26: and dl, r13b
    rdx = t28;

    // 0x141bfdc33: mov r8, rsi
    r8 = v4553;

    // 0x141bfdc36: xor r8, rdi
    r8 = t29;

    // 0x141bfdc39: imul r8, rdi
    r8 = t30;

    // 0x141bfdc3d: mov rcx, r8
    rcx = v4837;

    // 0x141bfdc40: shr rcx, 0x3c
    rcx = t31;

    // 0x141bfdc44: mov r10, r8
    r10 = v4837;

    // 0x141bfdc47: shr r10, 0x20
    r10 = t32;

    // 0x141bfdc4b: shr r10, cl
    r10 = t33;

    // 0x141bfdc4e: xor r10, r8
    r10 = t34;

    // 0x141bfdc51: imul r10, rdi
    r10 = t35;

    // 0x141bfdc55: xor r10, rax
    r10 = t36;

    // 0x141bfdc62: xor rcx, r10
    rcx = t37;

    // 0x141bfdc6e: sete sil
    rsi = t38;

    // 0x141bfdc72: movzx ecx, dl
    rcx = t39;

    // 0x141bfdc75: and esi, ecx
    rsi = t40;

    // 0x141bfdc85: mov rdi, rbx
    rdi = v4696;

    // 0x141bfdc88: xor rdi, rdx
    rdi = t41;

    // 0x141bfdc8b: imul rdi, rdx
    rdi = t42;

    // 0x141bfdc8f: mov rcx, rdi
    rcx = v4942;

    // 0x141bfdc92: shr rcx, 0x3c
    rcx = t43;

    // 0x141bfdc96: mov r8, rdi
    r8 = v4942;

    // 0x141bfdc99: shr r8, 0x20
    r8 = t44;

    // 0x141bfdc9d: shr r8, cl
    r8 = t45;

    // 0x141bfdca0: xor r8, rdi
    r8 = t46;

    // 0x141bfdca3: imul r8, rdx
    r8 = t47;

    // 0x141bfdca7: xor r8, rax
    r8 = t48;

    // 0x141bfdcae: lea rax, [r9 + r8]
    rax = t49;

    // 0x141bfdcb2: sub rax, r11
    rax = t50;

    // 0x141bfdcbf: add r8, rax
    r8 = t51;

    // 0x141bfdcc2: imul r8, rsi
    r8 = t52;

    // 0x141bfdcc6: lea rax, [r11 + r8]
    rax = t53;

    // 0x141bfdcca: add r15, rax
    r15 = t54;

    // 0x141bfdccd: mov rdx, r9
    rdx = v4593;

    // 0x141bfdcd0: sub rdx, rax
    rdx = t55;

    // 0x141bfdcdd: mov r14, qword ptr [rbp - 0x30]
    r14 = v3494;

    // 0x141bfdce1: mov rbx, r14
    rbx = v5046;

    // 0x141bfdce4: xor rbx, r10
    rbx = t56;

    // 0x141bfdce7: imul rbx, r10
    rbx = t57;

    // 0x141bfdceb: mov rcx, rbx
    rcx = v5057;

    // 0x141bfdcee: shr rcx, 0x3c
    rcx = t58;

    // 0x141bfdcf2: mov rsi, rbx
    rsi = v5057;

    // 0x141bfdcf5: shr rsi, 0x20
    rsi = t59;

    // 0x141bfdcf9: shr rsi, cl
    rsi = t60;

    // 0x141bfdd06: add rdi, rdx
    rdi = t61;

    // 0x141bfdd09: xor rsi, rbx
    rsi = t62;

    // 0x141bfdd0c: imul rsi, r10
    rsi = t63;

    // 0x141bfdd1a: mov rbx, r14
    rbx = v5046;

    // 0x141bfdd1d: xor rbx, r10
    rbx = t64;

    // 0x141bfdd20: imul rbx, r10
    rbx = t65;

    // 0x141bfdd24: mov rcx, rbx
    rcx = v5118;

    // 0x141bfdd27: shr rcx, 0x3c
    rcx = t66;

    // 0x141bfdd2b: mov rdx, rbx
    rdx = v5118;

    // 0x141bfdd2e: shr rdx, 0x20
    rdx = t67;

    // 0x141bfdd32: shr rdx, cl
    rdx = t68;

    // 0x141bfdd35: xor rdx, rbx
    rdx = t69;

    // 0x141bfdd38: imul rdx, r10
    rdx = t70;

    // 0x141bfdd3c: xor rdx, rsi
    rdx = t71;

    // 0x141bfdd49: mov rbx, r14
    rbx = v5046;

    // 0x141bfdd4c: xor rbx, r10
    rbx = t72;

    // 0x141bfdd4f: imul rbx, r10
    rbx = t73;

    // 0x141bfdd53: mov rcx, rbx
    rcx = v5176;

    // 0x141bfdd56: shr rcx, 0x3c
    rcx = t74;

    // 0x141bfdd5a: mov r13, rbx
    r13 = v5176;

    // 0x141bfdd5d: shr r13, 0x20
    r13 = t75;

    // 0x141bfdd61: shr r13, cl
    r13 = t76;

    // 0x141bfdd6e: xor rcx, rdx
    rcx = t77;

    // 0x141bfdd71: xor r13, rbx
    r13 = t78;

    // 0x141bfdd74: imul r13, r10
    r13 = t79;

    // 0x141bfdd78: xor r13, rsi
    r13 = t80;

    // 0x141bfdd85: xor rdx, r13
    rdx = t81;

    // 0x141bfdd94: mov rax, qword ptr [rbp - 0x38]
    rax = v3011;

    // 0x141bfdd9f: imul rdi, r12
    rdi = v5088;

    // 0x141bfdda7: add r15, rdi
    r15 = t82;

    // 0x141bfddaa: or rdx, rcx
    rdx = t83;

    // 0x141bfddad: sete dl
    rdx = t84;

    // 0x141bfddb0: and dl, al
    rdx = t85;

    // 0x141bfddbc: mov rax, r14
    rax = v5046;

    // 0x141bfddbf: xor rax, r10
    rax = t86;

    // 0x141bfddc2: imul rax, r10
    rax = t87;

    // 0x141bfddc6: mov rcx, rax
    rcx = v5317;

    // 0x141bfddc9: shr rcx, 0x3c
    rcx = t88;

    // 0x141bfddcd: mov r13, rax
    r13 = v5317;

    // 0x141bfddd0: shr r13, 0x20
    r13 = t89;

    // 0x141bfddd4: shr r13, cl
    r13 = t90;

    // 0x141bfddd7: xor r13, rax
    r13 = t91;

    // 0x141bfddda: imul r13, r10
    r13 = t92;

    // 0x141bfddde: xor r13, rsi
    r13 = t93;

    // 0x141bfddfb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3595;

    // 0x141bfddff: mov rax, qword ptr [rax + rcx]
    rax = v3445;

    // 0x141bfde07: sete r10b
    r10 = t94;

    // 0x141bfde15: xor r14, rax
    r14 = t95;

    // 0x141bfde18: imul r14, rax
    r14 = t96;

    // 0x141bfde1c: mov rcx, r14
    rcx = v5409;

    // 0x141bfde1f: shr rcx, 0x3c
    rcx = t97;

    // 0x141bfde23: mov r13, r14
    r13 = v5409;

    // 0x141bfde26: shr r13, 0x20
    r13 = t98;

    // 0x141bfde2a: shr r13, cl
    r13 = t99;

    // 0x141bfde2d: movzx ecx, dl
    rcx = t100;

    // 0x141bfde30: and r10d, ecx
    r10 = t101;

    // 0x141bfde33: xor r13, r14
    r13 = t102;

    // 0x141bfde36: imul r13, rax
    r13 = t103;

    // 0x141bfde3a: xor r13, rsi
    r13 = t104;

    // 0x141bfde3d: add r9, r13
    r9 = t105;

    // 0x141bfde40: sub r9, r11
    r9 = t106;

    // 0x141bfde43: sub r9, r8
    r9 = t107;

    // 0x141bfde46: sub r9, rdi
    r9 = t108;

    // 0x141bfde53: add rax, r9
    rax = t109;

    // 0x141bfde56: imul rax, r10
    rax = t110;

    // 0x141bfde5a: add rax, r15
    rax = t111;

    // 0x141bfde6b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3653;

    // 0x141bfde72: mov rsi, qword ptr [rax + rcx]
    rsi = v3445;

    // 0x141bfde83: mov rdx, r14
    rdx = v5550;

    // 0x141bfde86: mov r15, qword ptr [rbp - 0x10]
    r15 = v4791;

    // 0x141bfde8a: or rdx, r15
    rdx = v5559;

    // 0x141bfde90: or rdx, r10
    rdx = t112;

    // 0x141bfde93: mov rbx, r10
    rbx = v5443;

    // 0x141bfde9a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4439;

    // 0x141bfde9e: mov rdi, rcx
    rdi = v5595;

    // 0x141bfdea1: mov r10, qword ptr [rbp - 0x20]
    r10 = v4913;

    // 0x141bfdea5: or rdi, r10
    rdi = v5599;

    // 0x141bfdea8: or rdi, rdx
    rdi = t113;

    // 0x141bfdeab: mov rax, qword ptr [rbp - 0xb8]
    rax = v3468;

    // 0x141bfdeb2: sub rax, qword ptr [rbp - 0x40]
    rax = t114;

    // 0x141bfdeb6: imul rdi, rax
    rdi = t115;

    // 0x141bfdec4: mov r11, qword ptr [rbp - 0x78]
    r11 = v3789;

    // 0x141bfdec8: mov rdx, r11
    rdx = v5631;

    // 0x141bfdecf: add rdx, qword ptr [rbp - 0xc0]
    rdx = v3392;

    // 0x141bfded6: imul rdx, qword ptr [rbp - 0x98]
    rdx = v5639;

    // 0x141bfdef3: mov r12, r11
    r12 = v5631;

    // 0x141bfdf04: add r9, rdx
    r9 = v5647;

    // 0x141bfdf0d: mov rdx, r8
    rdx = v5684;

    // 0x141bfdf14: add r9, rdx
    r9 = v5676;

    // 0x141bfdf17: sub r11, rdx
    r11 = v5692;

    // 0x141bfdf1a: sub r8, rdx
    r8 = v5684;

    // 0x141bfdf1d: or r15, r10
    r15 = t116;

    // 0x141bfdf24: imul r11, r15
    r11 = t117;

    // 0x141bfdf28: add r9, r11
    r9 = t118;

    // 0x141bfdf2b: sub r8, r11
    r8 = t119;

    // 0x141bfdf2e: mov rdx, rbx
    rdx = v5582;

    // 0x141bfdf31: or rdx, qword ptr [rbp - 0x48]
    rdx = t120;

    // 0x141bfdf35: imul r8, rdx
    r8 = t121;

    // 0x141bfdf39: add r8, r9
    r8 = t122;

    // 0x141bfdf3c: mov r12, qword ptr [rbp - 0x60]
    r12 = v4886;

    // 0x141bfdf40: or r12, qword ptr [rbp - 0x68]
    r12 = t123;

    // 0x141bfdf44: mov r11, qword ptr [rbp - 0x90]
    r11 = v3455;

    // 0x141bfdf4b: mov r15, qword ptr [rbp - 0x88]
    r15 = v4233;

    // 0x141bfdf58: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3507;

    // 0x141bfdf5c: add rdi, rcx
    rdi = t124;

    // 0x141bfdf5f: mov rax, qword ptr [rbp - 0x38]
    rax = v5385;

    // 0x141bfdf63: sub rcx, rax
    rcx = t125;

    // 0x141bfdf66: mov r9b, byte ptr [rbp - 1]
    r9 = t126;

    // 0x141bfdf6a: mov r10b, byte ptr [rbp - 2]
    r10 = t127;

    // 0x141bfdf6e: or r10b, r9b
    r10 = t127;

    // 0x141bfdf71: or r12, qword ptr [rbp - 0x70]
    r12 = t128;

    // 0x141bfdf75: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x141bfdf79: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5514;

    // 0x141bfdf8e: setne dil
    rdi = t129;

    // 0x141bfdf92: or dil, r9b
    rdi = t129;

    // 0x141bfdf95: and dil, r10b
    rdi = t130;

    // 0x141bfdf98: movzx edi, dil
    rdi = t131;

    // 0x141bfdf9c: or rdi, rdx
    rdi = t132;

    // 0x141bfdf9f: imul rdi, rcx
    rdi = t133;

    // 0x141bfdfa3: add rdi, rax
    rdi = t134;

    // 0x141bfdfbf: mov rax, qword ptr [rbp - 0x28]
    rax = v4439;

    // 0x141bfdfc7: sub rsi, rdi
    rsi = v5810;

    // 0x141bfdfe1: mov r10, qword ptr [rbp - 0x50]
    r10 = v2805;

    // 0x141bfdfeb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5730;

    // 0x141bfdfef: imul r8, rcx
    r8 = t135;

    // 0x141bfdff3: sub rsi, rdi
    rsi = v5988;

    // 0x141bfdff6: sub rsi, r8
    rsi = t136;

    // 0x141bfe003: add r9, rsi
    r9 = t137;

    // 0x141bfe006: add rdi, qword ptr [rbp - 0xa8]
    rdi = v4514;

    // 0x141bfe00d: add rdi, r8
    rdi = t138;

    // 0x141bfe01a: add rsi, rdi
    rsi = t139;

    // 0x141bfe01d: imul r9, rdx
    r9 = t140;

    // 0x141bfe021: add rsi, r9
    rsi = t141;

    // 0x141bfe039: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3481;

    // 0x141bfe040: mov r8, r11
    r8 = v5798;

    // 0x141bfe063: imul r9, qword ptr [rbp - 0x48]
    r9 = v6118;

    // 0x141bfe068: add r8, r13
    r8 = t142;

    // 0x141bfe06b: sub r8, r9
    r8 = t143;

    // 0x141bfe078: add r11, r8
    r11 = t144;

    // 0x141bfe07b: imul r11, qword ptr [rbp - 0x30]
    r11 = t145;

    // 0x141bfe090: add rsi, r11
    rsi = t146;

    // 0x141bfe0a5: add rsi, qword ptr [rbp - 0x80]
    rsi = t147;

    // 0x141bfe0a9: imul rsi, qword ptr [rbp - 0x20]
    rsi = t148;

    // 0x141bfe0ae: add rdi, rsi
    rdi = t149;

    // 0x141bfe0b9: or r14, rax
    r14 = v5953;

    // 0x141bfe0e2: add rax, rsi
    rax = v6249;

    // 0x141bfe0e5: imul rax, rcx
    rax = t150;

    // 0x141bfe0e9: sub rsi, rax
    rsi = t151;

    // 0x141bfe0f6: add rdi, rsi
    rdi = t152;

    // 0x141bfe0f9: imul rdi, rdx
    rdi = t153;

    // 0x141bfe0fd: mov rcx, r8
    rcx = v6239;

    // 0x141bfe100: add rcx, r15
    rcx = v6086;

    // 0x141bfe103: add rcx, rax
    rcx = t154;

    // 0x141bfe106: add rcx, rdi
    rcx = t155;

    // 0x141bfe113: add rax, rcx
    rax = t156;

    // 0x141bfe116: add rax, qword ptr [rbp - 0x18]
    rax = t157;

    // 0x141bfe121: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v6058;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v6178;

    // 0x14038d534: mov rsp, r12
    rsp = v5856;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t158;

    // 0x14038d554: add rsp, rax
    rsp = t159;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;

    // 0x14038d56b: mov r12, rsp
    r12 = v6359;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t171;

    // 0x14038d572: sub rsp, 8
    rsp = t172;

    // 0x141aa32b8: mov rax, qword ptr [r12]
    rax = v5858;

    // 0x141aa32c6: add rcx, rax
    rcx = t173;

    // 0x141aa32e9: add rdx, rax
    rdx = t174;

    // 0x141aa32f4: add rcx, qword ptr [r12 + 0xc0]
    rcx = t175;

    // 0x141aa3306: add rax, rcx
    rax = t176;

    // 0x141b001e4: push rbp
    rsp = t177;

    // 0x141b001e5: mov rbp, rsp
    rbp = v7469;

    // 0x141b001e8: sub rsp, 0xc0
    rsp = t178;

    // 0x141b001ef: mov rax, qword ptr [r12]
    rax = v7396;

    // 0x141b001f7: mov rax, qword ptr [r12 + 8]
    rax = v5820;

    // 0x141b00200: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b0020c: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141b00220: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v7430;

    // 0x141b00232: xor rcx, r15
    rcx = t179;

    // 0x141b00244: seta al
    rax = t180;

    // 0x141b00247: mov rdi, rax
    rdi = v7573;

    // 0x141b0024a: lea rax, [rbp - 0x80]
    rax = t181;

    // 0x141b0024e: mov r8, rax
    r8 = v7577;

    // 0x141b00251: mov r9, rax
    r9 = v7577;

    // 0x141b00254: sub r8, rbx
    r8 = t182;

    // 0x141b00257: mov rdx, r8
    rdx = v7583;

    // 0x141b0025a: mov r14, r8
    r14 = v7583;

    // 0x141b0025d: sub rdx, rcx
    rdx = t183;

    // 0x141b0026a: add rsi, rdx
    rsi = t184;

    // 0x141b00275: imul rsi, rdi
    rsi = t185;

    // 0x141b00279: mov r8, rdi
    r8 = v7575;

    // 0x141b0027c: add rcx, rbx
    rcx = t186;

    // 0x141b0027f: add rcx, rsi
    rcx = t187;

    // 0x141b00282: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141b0028e: mov r11, qword ptr [r12 + 0xf0]
    r11 = v5781;

    // 0x141b00296: mov rdi, qword ptr [r12 + 0x158]
    rdi = v5924;

    // 0x141b002a5: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141b002b4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7415;

    // 0x141b002db: xor rcx, r15
    rcx = t188;

    // 0x141b002de: mov rdx, r14
    rdx = v7593;

    // 0x141b002e5: sub rdx, rcx
    rdx = t189;

    // 0x141b002f2: add rsi, rdx
    rsi = t190;

    // 0x141b002f5: imul rsi, r8
    rsi = t191;

    // 0x141b002f9: mov r10, r8
    r10 = v7619;

    // 0x141b00300: add rcx, rbx
    rcx = t192;

    // 0x141b00307: add rcx, rsi
    rcx = t193;

    // 0x141b00322: xor rdx, r15
    rdx = t194;

    // 0x141b0032f: add rcx, rdx
    rcx = t195;

    // 0x141b0033c: xor rdx, r15
    rdx = t196;

    // 0x141b0033f: mov rsi, r9
    rsi = v7581;

    // 0x141b00342: sub rsi, rax
    rsi = t197;

    // 0x141b00345: sub rsi, rdx
    rsi = t198;

    // 0x141b00352: add rdi, rsi
    rdi = t199;

    // 0x141b00355: imul rdi, r8
    rdi = t200;

    // 0x141b00359: add rdx, rax
    rdx = t201;

    // 0x141b00360: add rdx, rdi
    rdx = t202;

    // 0x141b0036d: xor r8, r15
    r8 = t203;

    // 0x141b00370: mov rsi, r14
    rsi = v7593;

    // 0x141b00373: sub rsi, r8
    rsi = t204;

    // 0x141b00376: add r8, rbx
    r8 = t205;

    // 0x141b00387: add rsi, rdi
    rsi = t206;

    // 0x141b0038a: imul rsi, r10
    rsi = t207;

    // 0x141b00398: add rdi, r8
    rdi = t208;

    // 0x141b0039b: mov r8, rdi
    r8 = v7942;

    // 0x141b003c3: seta r9b
    r9 = t209;

    // 0x141b003d9: xor rbx, r15
    rbx = t210;

    // 0x141b003dc: lea r13, [rbp - 0xc0]
    r13 = t211;

    // 0x141b003e3: mov r10, r13
    r10 = v8027;

    // 0x141b003e6: sub r10, rax
    r10 = t212;

    // 0x141b003e9: mov r8, r10
    r8 = v8031;

    // 0x141b003ec: sub r8, rbx
    r8 = t213;

    // 0x141b003f9: mov rax, r11
    rax = v7650;

    // 0x141b003fc: xor r11, r9
    r11 = t214;

    // 0x141b003ff: imul r11, r9
    r11 = t215;

    // 0x141b00403: mov rcx, r11
    rcx = v8060;

    // 0x141b00406: shr rcx, 0x3c
    rcx = t216;

    // 0x141b0040a: mov rsi, r11
    rsi = v8060;

    // 0x141b0040d: shr rsi, 0x20
    rsi = t217;

    // 0x141b00411: shr rsi, cl
    rsi = t218;

    // 0x141b0041e: add r14, r8
    r14 = t219;

    // 0x141b00421: xor rsi, r11
    rsi = t220;

    // 0x141b00424: imul rsi, r9
    rsi = t221;

    // 0x141b00432: mov r11, rax
    r11 = v8051;

    // 0x141b00435: xor r11, r8
    r11 = t222;

    // 0x141b00438: imul r11, r8
    r11 = t223;

    // 0x141b0043c: mov rcx, r11
    rcx = v8121;

    // 0x141b0043f: shr rcx, 0x3c
    rcx = t224;

    // 0x141b00443: mov rdi, r11
    rdi = v8121;

    // 0x141b00446: shr rdi, 0x20
    rdi = t225;

    // 0x141b0044a: shr rdi, cl
    rdi = t226;

    // 0x141b0044d: xor rdi, r11
    rdi = t227;

    // 0x141b00450: imul rdi, r8
    rdi = t228;

    // 0x141b00454: xor rsi, rdi
    rsi = t229;

    // 0x141b00461: mov r11, rax
    r11 = v8051;

    // 0x141b00468: xor r11, r8
    r11 = t230;

    // 0x141b0046b: imul r11, r8
    r11 = t231;

    // 0x141b0046f: mov rcx, r11
    rcx = v8190;

    // 0x141b00472: shr rcx, 0x3c
    rcx = t232;

    // 0x141b0047d: mov r12, r11
    r12 = v8190;

    // 0x141b00480: shr r12, 0x20
    r12 = t233;

    // 0x141b00484: shr r12, cl
    r12 = t234;

    // 0x141b00491: xor rcx, rsi
    rcx = t235;

    // 0x141b00494: xor r12, r11
    r12 = t236;

    // 0x141b00497: imul r12, r8
    r12 = t237;

    // 0x141b0049b: xor r12, rdi
    r12 = t238;

    // 0x141b004af: xor r11, r12
    r11 = t239;

    // 0x141b004b2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7613;

    // 0x141b004b6: lea r8, [rbp - 0x80]
    r8 = t181;

    // 0x141b004ba: sub rsi, r8
    rsi = t240;

    // 0x141b004c0: or r11, rcx
    r11 = t241;

    // 0x141b004c3: sete r8b
    r8 = t242;

    // 0x141b004d1: xor rax, r11
    rax = t243;

    // 0x141b004d4: imul rax, r11
    rax = t244;

    // 0x141b004d8: mov rcx, rax
    rcx = v8314;

    // 0x141b004db: shr rcx, 0x3c
    rcx = t245;

    // 0x141b004df: mov r12, rax
    r12 = v8314;

    // 0x141b004e2: shr r12, 0x20
    r12 = t246;

    // 0x141b004e6: shr r12, cl
    r12 = t247;

    // 0x141b004f3: mov r9, qword ptr [rbp - 0x70]
    r9 = v7942;

    // 0x141b004fb: xor r12, rax
    r12 = t248;

    // 0x141b004fe: imul r12, r11
    r12 = t249;

    // 0x141b00502: xor r12, rdi
    r12 = t250;

    // 0x141b00517: sete al
    rax = t251;

    // 0x141b0051a: and eax, r8d
    rax = t252;

    // 0x141b0051d: add rbx, rsi
    rbx = t253;

    // 0x141b0052a: add rcx, rbx
    rcx = t254;

    // 0x141b0052d: imul r14, rax
    r14 = t255;

    // 0x141b00531: mov rdx, rax
    rdx = v8391;

    // 0x141b00534: add rcx, r14
    rcx = t256;

    // 0x141b00537: mov r12, rcx
    r12 = v8422;

    // 0x141b00544: xor rax, r15
    rax = t257;

    // 0x141b00547: sub r10, rax
    r10 = t258;

    // 0x141b00554: add rcx, r10
    rcx = t259;

    // 0x141b00557: add rax, rsi
    rax = t260;

    // 0x141b00564: add r10, rax
    r10 = t261;

    // 0x141b00567: imul rcx, rdx
    rcx = t262;

    // 0x141b0056b: mov rdi, rdx
    rdi = v8420;

    // 0x141b00572: add r10, rcx
    r10 = t263;

    // 0x141b0057f: xor r8, r15
    r8 = t264;

    // 0x141b00582: mov rax, qword ptr [rbp - 0x10]
    rax = v7593;

    // 0x141b00586: sub rax, r8
    rax = t265;

    // 0x141b00593: add rcx, rax
    rcx = t266;

    // 0x141b005a0: xor rax, r15
    rax = t267;

    // 0x141b005a3: mov r9, qword ptr [rbp - 0x28]
    r9 = v7543;

    // 0x141b005a7: sub r13, r9
    r13 = t268;

    // 0x141b005aa: sub r13, rax
    r13 = t269;

    // 0x141b005b7: add rdx, r13
    rdx = t270;

    // 0x141b005ba: imul rcx, qword ptr [rbp - 0x20]
    rcx = t271;

    // 0x141b005bf: sub rax, r8
    rax = t272;

    // 0x141b005c2: sub rax, rcx
    rax = t273;

    // 0x141b005cf: add rsi, rax
    rsi = t274;

    // 0x141b005d2: imul rdx, rdi
    rdx = t275;

    // 0x141b005d6: add rsi, rdx
    rsi = t276;

    // 0x141b005d9: add r8, r9
    r8 = t277;

    // 0x141b005dc: add r8, rcx
    r8 = t278;

    // 0x141b005df: mov r11, qword ptr [rbp - 0x18]
    r11 = v7994;

    // 0x141b005e3: imul rsi, r11
    rsi = t279;

    // 0x141b005e7: add r8, rsi
    r8 = t280;

    // 0x141b005f8: xor rax, r15
    rax = t281;

    // 0x141b00605: xor rcx, r15
    rcx = t282;

    // 0x141b00608: sub rcx, rax
    rcx = t283;

    // 0x141b00615: add rsi, rcx
    rsi = t284;

    // 0x141b00618: add rax, qword ptr [rbp - 0x38]
    rax = t285;

    // 0x141b00626: add rcx, rax
    rcx = t286;

    // 0x141b00629: mov rbx, rcx
    rbx = v8697;

    // 0x141b00636: mov r9, qword ptr [rbp - 0x50]
    r9 = v7637;

    // 0x141b0063a: mov rdi, r9
    rdi = v8709;

    // 0x141b0063d: xor rdi, rax
    rdi = t287;

    // 0x141b00640: imul rdi, rax
    rdi = t288;

    // 0x141b00644: mov rcx, rdi
    rcx = v8720;

    // 0x141b00647: shr rcx, 0x3c
    rcx = t289;

    // 0x141b0064b: mov rdx, rdi
    rdx = v8720;

    // 0x141b0064e: shr rdx, 0x20
    rdx = t290;

    // 0x141b00652: shr rdx, cl
    rdx = t291;

    // 0x141b00655: imul rsi, r11
    rsi = t292;

    // 0x141b00659: mov r15, r11
    r15 = v8626;

    // 0x141b0065c: add rbx, rsi
    rbx = t293;

    // 0x141b00666: xor rdx, rdi
    rdx = t294;

    // 0x141b00669: imul rdx, rax
    rdx = t295;

    // 0x141b00677: mov rdi, r9
    rdi = v8709;

    // 0x141b0067a: xor rdi, rsi
    rdi = t296;

    // 0x141b0067d: imul rdi, rsi
    rdi = t297;

    // 0x141b00681: mov rcx, rdi
    rcx = v8796;

    // 0x141b00684: shr rcx, 0x3c
    rcx = t298;

    // 0x141b00688: mov rax, rdi
    rax = v8796;

    // 0x141b0068b: shr rax, 0x20
    rax = t299;

    // 0x141b0068f: shr rax, cl
    rax = t300;

    // 0x141b00692: xor rax, rdi
    rax = t301;

    // 0x141b00695: imul rax, rsi
    rax = t302;

    // 0x141b00699: xor rdx, rax
    rdx = t303;

    // 0x141b006a6: mov rbx, r9
    rbx = v8709;

    // 0x141b006a9: xor rbx, r11
    rbx = t304;

    // 0x141b006ac: imul rbx, r11
    rbx = t305;

    // 0x141b006b0: mov rcx, rbx
    rcx = v8854;

    // 0x141b006b3: shr rcx, 0x3c
    rcx = t306;

    // 0x141b006b7: mov rsi, rbx
    rsi = v8854;

    // 0x141b006ba: shr rsi, 0x20
    rsi = t307;

    // 0x141b006be: shr rsi, cl
    rsi = t308;

    // 0x141b006cb: add r14, rdx
    r14 = t309;

    // 0x141b006ce: xor rsi, rbx
    rsi = t310;

    // 0x141b006d1: imul rsi, r11
    rsi = t311;

    // 0x141b006d5: xor rsi, rax
    rsi = t312;

    // 0x141b006e2: mov r11, r9
    r11 = v8709;

    // 0x141b006e5: xor r11, rdx
    r11 = t313;

    // 0x141b006e8: imul r11, rdx
    r11 = t314;

    // 0x141b006ec: mov rcx, r11
    rcx = v8922;

    // 0x141b006ef: shr rcx, 0x3c
    rcx = t315;

    // 0x141b006f3: mov rbx, r11
    rbx = v8922;

    // 0x141b006f6: shr rbx, 0x20
    rbx = t316;

    // 0x141b006fa: shr rbx, cl
    rbx = t317;

    // 0x141b00707: xor rcx, rsi
    rcx = t318;

    // 0x141b0070a: xor rbx, r11
    rbx = t319;

    // 0x141b0070d: imul rbx, rdx
    rbx = t320;

    // 0x141b00711: xor rbx, rax
    rbx = t321;

    // 0x141b0071e: xor rsi, rbx
    rsi = t322;

    // 0x141b00721: imul r12, r15
    r12 = t323;

    // 0x141b00729: imul r10, r15
    r10 = t324;

    // 0x141b0072f: or rsi, rcx
    rsi = t325;

    // 0x141b00732: sete dl
    rdx = t326;

    // 0x141b0073f: mov r11, r9
    r11 = v8709;

    // 0x141b00742: xor r11, rsi
    r11 = t327;

    // 0x141b00745: imul r11, rsi
    r11 = t328;

    // 0x141b00749: mov rcx, r11
    rcx = v9033;

    // 0x141b0074c: shr rcx, 0x3c
    rcx = t329;

    // 0x141b00750: mov rbx, r11
    rbx = v9033;

    // 0x141b00753: shr rbx, 0x20
    rbx = t330;

    // 0x141b00757: shr rbx, cl
    rbx = t331;

    // 0x141b0075a: xor rbx, r11
    rbx = t332;

    // 0x141b0075d: imul rbx, rsi
    rbx = t333;

    // 0x141b00761: xor rbx, rax
    rbx = t334;

    // 0x141b00776: sete al
    rax = t335;

    // 0x141b00779: and eax, edx
    rax = t336;

    // 0x141b0077b: mov rdi, rax
    rdi = v9095;

    // 0x141b0078c: mov r15, qword ptr [rbp - 0x48]
    r15 = v7530;

    // 0x141b00790: mov rdx, r15
    rdx = v9117;

    // 0x141b00793: xor rdx, rax
    rdx = t337;

    // 0x141b00796: imul rdx, rax
    rdx = t338;

    // 0x141b0079a: mov rcx, rdx
    rcx = v9128;

    // 0x141b0079d: shr rcx, 0x3c
    rcx = t339;

    // 0x141b007a1: mov r13, rdx
    r13 = v9128;

    // 0x141b007a4: shr r13, 0x20
    r13 = t340;

    // 0x141b007a8: shr r13, cl
    r13 = t341;

    // 0x141b007b5: mov rbx, r15
    rbx = v9117;

    // 0x141b007b8: xor rbx, rsi
    rbx = t342;

    // 0x141b007bb: imul rbx, rsi
    rbx = t343;

    // 0x141b007bf: mov rcx, rbx
    rcx = v9168;

    // 0x141b007c2: shr rcx, 0x3c
    rcx = t344;

    // 0x141b007c6: mov r12, rbx
    r12 = v9168;

    // 0x141b007c9: shr r12, 0x20
    r12 = t345;

    // 0x141b007cd: shr r12, cl
    r12 = t346;

    // 0x141b007d0: xor r13, rdx
    r13 = t347;

    // 0x141b007d3: imul r13, rax
    r13 = t348;

    // 0x141b007d7: xor r12, rbx
    r12 = t349;

    // 0x141b007da: imul r12, rsi
    r12 = t350;

    // 0x141b007de: xor r12, r13
    r12 = t351;

    // 0x141b007eb: xor rdx, r12
    rdx = t352;

    // 0x141b007f8: mov rsi, r15
    rsi = v9117;

    // 0x141b007fb: xor rsi, rax
    rsi = t353;

    // 0x141b007fe: imul rsi, rax
    rsi = t354;

    // 0x141b00802: mov rcx, rsi
    rcx = v9246;

    // 0x141b00805: shr rcx, 0x3c
    rcx = t355;

    // 0x141b00809: mov rbx, rsi
    rbx = v9246;

    // 0x141b0080c: shr rbx, 0x20
    rbx = t356;

    // 0x141b00810: shr rbx, cl
    rbx = t357;

    // 0x141b00813: xor rbx, rsi
    rbx = t358;

    // 0x141b00816: imul rbx, rax
    rbx = t359;

    // 0x141b0081a: xor rbx, r13
    rbx = t360;

    // 0x141b00827: xor rax, rbx
    rax = t361;

    // 0x141b00834: mov rbx, r15
    rbx = v9117;

    // 0x141b00837: xor rbx, rsi
    rbx = t362;

    // 0x141b0083a: imul rbx, rsi
    rbx = t363;

    // 0x141b0083e: mov rcx, rbx
    rcx = v9313;

    // 0x141b00841: shr rcx, 0x3c
    rcx = t364;

    // 0x141b00845: mov r12, rbx
    r12 = v9313;

    // 0x141b00848: shr r12, 0x20
    r12 = t365;

    // 0x141b0084c: shr r12, cl
    r12 = t366;

    // 0x141b0084f: or rax, rdx
    rax = t367;

    // 0x141b00852: xor r12, rbx
    r12 = t368;

    // 0x141b00855: imul r12, rsi
    r12 = t369;

    // 0x141b00859: xor r12, r13
    r12 = t370;

    // 0x141b00866: xor rcx, r12
    rcx = t371;

    // 0x141b00869: imul r14, rdi
    r14 = t372;

    // 0x141b0086d: mov r9, qword ptr [rbp - 0x40]
    r9 = v7545;

    // 0x141b00871: mov r11d, r9d
    r11 = t373;

    // 0x141b00874: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7619;

    // 0x141b00878: and r11d, esi
    r11 = t374;

    // 0x141b00885: sub rdx, r14
    rdx = t375;

    // 0x141b00888: add rdx, 0x10cbd
    rdx = t376;

    // 0x141b0088f: imul rdx, r11
    rdx = t377;

    // 0x141b00895: or rcx, rax
    rcx = t378;

    // 0x141b00898: lea rax, [rbp - 0x80]
    rax = t181;

    // 0x141b0089c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8987;

    // 0x141b008ac: sete bl
    rbx = t379;

    // 0x141b008b9: mov r10, r15
    r10 = v9117;

    // 0x141b008bc: xor r10, rdi
    r10 = t380;

    // 0x141b008bf: imul r10, rdi
    r10 = t381;

    // 0x141b008c3: mov rcx, r10
    rcx = v9463;

    // 0x141b008c6: shr rcx, 0x3c
    rcx = t382;

    // 0x141b008ca: mov rax, r10
    rax = v9463;

    // 0x141b008cd: shr rax, 0x20
    rax = t383;

    // 0x141b008d1: shr rax, cl
    rax = t384;

    // 0x141b008de: mov r15, qword ptr [rbp - 0x88]
    r15 = v8755;

    // 0x141b008e9: and ebx, esi
    rbx = t385;

    // 0x141b008eb: xor rax, r10
    rax = t386;

    // 0x141b008ee: imul rax, rdi
    rax = t387;

    // 0x141b008f2: xor rax, r13
    rax = t388;

    // 0x141b008f5: add rdx, r14
    rdx = t389;

    // 0x141b008f8: sub rax, rdx
    rax = t390;

    // 0x141b00905: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8051;

    // 0x141b00909: xor rdi, rsi
    rdi = t391;

    // 0x141b0090c: imul rdi, rsi
    rdi = t392;

    // 0x141b00910: mov rcx, rdi
    rcx = v9560;

    // 0x141b00913: shr rcx, 0x3c
    rcx = t393;

    // 0x141b00917: mov r13, rdi
    r13 = v9560;

    // 0x141b0091a: shr r13, 0x20
    r13 = t394;

    // 0x141b0091e: shr r13, cl
    r13 = t395;

    // 0x141b0092b: add rcx, rax
    rcx = t396;

    // 0x141b0092e: xor r13, rdi
    r13 = t397;

    // 0x141b00931: imul r13, rsi
    r13 = t398;

    // 0x141b00935: xor r13, qword ptr [rbp - 0x90]
    r13 = t399;

    // 0x141b0093c: imul rcx, rbx
    rcx = t400;

    // 0x141b00940: mov rax, r13
    rax = v9610;

    // 0x141b00943: sub rax, rdx
    rax = t401;

    // 0x141b00946: lea rsi, [rdx + rcx]
    rsi = t402;

    // 0x141b0094a: sub rax, rcx
    rax = t403;

    // 0x141b0094d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8420;

    // 0x141b00951: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7994;

    // 0x141b00955: and edi, ecx
    rdi = t404;

    // 0x141b00957: mov r10, r9
    r10 = v9380;

    // 0x141b0095a: and cl, r10b
    rcx = t405;

    // 0x141b00967: sub rdx, rsi
    rdx = t406;

    // 0x141b0096a: movzx ecx, cl
    rcx = t407;

    // 0x141b0096d: imul rdx, rcx
    rdx = t408;

    // 0x141b00971: mov r14, rcx
    r14 = v9674;

    // 0x141b00978: sub rax, rdx
    rax = t409;

    // 0x141b00985: add rcx, rax
    rcx = t410;

    // 0x141b00988: add rsi, qword ptr [rbp - 0x78]
    rsi = t411;

    // 0x141b0098c: add rsi, rdx
    rsi = t412;

    // 0x141b00999: add rax, rsi
    rax = t413;

    // 0x141b0099c: imul rcx, rdi
    rcx = t414;

    // 0x141b009a0: mov r15, rdi
    r15 = v9646;

    // 0x141b009a7: add rax, rcx
    rax = t415;

    // 0x141b009b8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7504;

    // 0x141b009bc: and rcx, rdx
    rcx = t416;

    // 0x141b009bf: add rcx, rcx
    rcx = t417;

    // 0x141b009cc: lea rax, [rdx + rsi]
    rax = t418;

    // 0x141b009d0: mov rdi, rax
    rdi = v9794;

    // 0x141b009d3: sub rax, rcx
    rax = t419;

    // 0x141b009e0: and rdi, rcx
    rdi = t420;

    // 0x141b009e3: mov r9, rdx
    r9 = v9775;

    // 0x141b009e6: shr r9, 0x25
    r9 = t421;

    // 0x141b009ea: mov r8, rdx
    r8 = v9775;

    // 0x141b009ed: shr r8, 0x24
    r8 = t422;

    // 0x141b009f1: and r8d, 0x43763fb
    r8 = t423;

    // 0x141b009fb: adc r9d, 0
    r9 = t424;

    // 0x141b009ff: and rax, rcx
    rax = t425;

    // 0x141b00a05: sbb r9d, r8d
    r9 = t426;

    // 0x141b00a08: add r9d, 0x61bb1fd
    r9 = t427;

    // 0x141b00a0f: shl r9, 0x25
    r9 = t428;

    // 0x141b00a13: or r9, rax
    r9 = t429;

    // 0x141b00a16: or rbx, r11
    rbx = t430;

    // 0x141b00a19: mov rax, rbx
    rax = v9905;

    // 0x141b00a1c: or rax, qword ptr [rbp - 0x28]
    rax = t431;

    // 0x141b00a20: mov rdi, rdx
    rdi = v9775;

    // 0x141b00a23: sub rdi, r9
    rdi = t432;

    // 0x141b00a26: mov rsi, rax
    rsi = v9914;

    // 0x141b00a29: imul rsi, rdi
    rsi = t433;

    // 0x141b00a2d: mov ecx, r10d
    rcx = t434;

    // 0x141b00a30: xor cl, 0x20
    rcx = t435;

    // 0x141b00a33: add cl, 0x43
    rcx = t436;

    // 0x141b00a36: mov r8, r12
    r8 = v9435;

    // 0x141b00a3c: sub r8, r9
    r8 = t437;

    // 0x141b00a3f: lea rcx, [rsi + r9]
    rcx = t438;

    // 0x141b00a43: sub r8, rsi
    r8 = t439;

    // 0x141b00a46: sub rdi, rsi
    rdi = t440;

    // 0x141b00a49: imul r8, r14
    r8 = t441;

    // 0x141b00a4d: add rcx, r8
    rcx = t442;

    // 0x141b00a50: sub rdi, r8
    rdi = t443;

    // 0x141b00a53: imul rdi, r15
    rdi = t444;

    // 0x141b00a57: add rdi, rcx
    rdi = t445;

    // 0x141b00a5a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7530;

    // 0x141b00a5e: mov ecx, edx
    rcx = t446;

    // 0x141b00a60: and ecx, 0x2bec6757
    rcx = t447;

    // 0x141b00a66: add rcx, rcx
    rcx = t448;

    // 0x141b00a6e: lea r10, [rdx + rsi]
    r10 = t449;

    // 0x141b00a7c: and r10, r9
    r10 = t450;

    // 0x141b00a7f: neg rcx
    rcx = t451;

    // 0x141b00a82: lea r8, [rdx + rcx]
    r8 = t452;

    // 0x141b00a86: add r8, 0x2bec6757
    r8 = t453;

    // 0x141b00a8d: mov rcx, rdx
    rcx = v10022;

    // 0x141b00a90: shr rcx, 0x21
    rcx = t454;

    // 0x141b00a94: mov r11, rdx
    r11 = v10022;

    // 0x141b00a97: mov r15, rdx
    r15 = v10022;

    // 0x141b00a9a: shr r11, 0x20
    r11 = t455;

    // 0x141b00a9e: and r11d, 0x2700fe52
    r11 = t456;

    // 0x141b00aa5: and r8, r9
    r8 = t457;

    // 0x141b00aae: seta r14b
    r14 = t458;

    // 0x141b00ab2: or r14d, r11d
    r14 = t459;

    // 0x141b00ab8: mov r9, qword ptr [rbp - 0x98]
    r9 = v7373;

    // 0x141b00abf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9754;

    // 0x141b00aca: adc ecx, 0
    rcx = t460;

    // 0x141b00acd: sub ecx, r14d
    rcx = t461;

    // 0x141b00ad0: add ecx, 0x53807f29
    rcx = t462;

    // 0x141b00ad6: shl rcx, 0x21
    rcx = t463;

    // 0x141b00ada: or rcx, r8
    rcx = t464;

    // 0x141b00add: mov r11, qword ptr [rbp - 0x40]
    r11 = v7545;

    // 0x141b00ae1: mov esi, r11d
    rsi = t465;

    // 0x141b00ae4: not sil
    rsi = t466;

    // 0x141b00ae7: or sil, byte ptr [rbp - 1]
    rsi = t467;

    // 0x141b00aeb: movzx r14d, sil
    r14 = t468;

    // 0x141b00aef: and r14d, 1
    r14 = t469;

    // 0x141b00af3: mov r8, qword ptr [rbp - 0x30]
    r8 = v9646;

    // 0x141b00af7: or r14, r8
    r14 = t470;

    // 0x141b00afa: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7517;

    // 0x141b00b01: sub rdx, rcx
    rdx = t471;

    // 0x141b00b04: imul rdx, r14
    rdx = t472;

    // 0x141b00b08: add rdx, rcx
    rdx = t473;

    // 0x141b00b0f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7504;

    // 0x141b00b13: sub r15, rdx
    r15 = t474;

    // 0x141b00b16: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9095;

    // 0x141b00b1a: imul rsi, r15
    rsi = t475;

    // 0x141b00b1e: add rdx, rsi
    rdx = t476;

    // 0x141b00b21: mov rdi, rsi
    rdi = v10289;

    // 0x141b00b24: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7678;

    // 0x141b00b2b: sub rsi, rdx
    rsi = t477;

    // 0x141b00b2e: imul rsi, rbx
    rsi = t478;

    // 0x141b00b32: sub rcx, rdx
    rcx = t479;

    // 0x141b00b35: add rdx, rsi
    rdx = t480;

    // 0x141b00b38: sub rcx, rsi
    rcx = t481;

    // 0x141b00b3b: add rsi, rdi
    rsi = t482;

    // 0x141b00b3e: sub r15, rsi
    r15 = t483;

    // 0x141b00b41: imul rcx, qword ptr [rbp - 0x18]
    rcx = t484;

    // 0x141b00b46: add rdx, rcx
    rdx = t485;

    // 0x141b00b49: sub r15, rcx
    r15 = t486;

    // 0x141b00b4c: imul r15, r8
    r15 = t487;

    // 0x141b00b50: add r15, rdx
    r15 = t488;

    // 0x141b00b5a: mov rcx, r12
    rcx = v9435;

    // 0x141b00b79: and r8, rdx
    r8 = v10422;

    // 0x141b00b99: or r10, r12
    r10 = v10456;

    // 0x141b00b9c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7637;

    // 0x141b00ba0: sub rcx, r10
    rcx = v10501;

    // 0x141b00ba3: imul rcx, r14
    rcx = t489;

    // 0x141b00ba7: add rcx, r10
    rcx = v10511;

    // 0x141b00bb1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8051;

    // 0x141b00bb5: mov rdi, rdx
    rdi = v10534;

    // 0x141b00bb8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7907;

    // 0x141b00bbc: sub rdi, rsi
    rdi = t490;

    // 0x141b00bc9: add rdi, rcx
    rdi = t491;

    // 0x141b00bcc: imul rdi, rax
    rdi = t492;

    // 0x141b00bda: xor rcx, r11
    rcx = t493;

    // 0x141b00bdd: sub rcx, rsi
    rcx = t494;

    // 0x141b00be0: sub rcx, rdi
    rcx = t495;

    // 0x141b00bed: add rax, rcx
    rax = t496;

    // 0x141b00bfa: mov r11, rdx
    r11 = v10534;

    // 0x141b00bfd: xor r11, r8
    r11 = t497;

    // 0x141b00c00: imul r11, r8
    r11 = t498;

    // 0x141b00c04: mov rcx, r11
    rcx = v10608;

    // 0x141b00c07: shr rcx, 0x3c
    rcx = t499;

    // 0x141b00c0b: mov r10, r11
    r10 = v10608;

    // 0x141b00c0e: shr r10, 0x20
    r10 = t500;

    // 0x141b00c12: shr r10, cl
    r10 = t501;

    // 0x141b00c1f: mov r15, rdx
    r15 = v10534;

    // 0x141b00c22: xor r15, rsi
    r15 = t502;

    // 0x141b00c25: imul r15, rsi
    r15 = t503;

    // 0x141b00c29: mov rcx, r15
    rcx = v10648;

    // 0x141b00c2c: shr rcx, 0x3c
    rcx = t504;

    // 0x141b00c30: mov r12, r15
    r12 = v10648;

    // 0x141b00c33: shr r12, 0x20
    r12 = t505;

    // 0x141b00c37: shr r12, cl
    r12 = t506;

    // 0x141b00c3a: xor r10, r11
    r10 = t507;

    // 0x141b00c3d: imul r10, r8
    r10 = t508;

    // 0x141b00c41: xor r12, r15
    r12 = t509;

    // 0x141b00c44: imul r12, rsi
    r12 = t510;

    // 0x141b00c48: xor r12, r10
    r12 = t511;

    // 0x141b00c55: xor rcx, r12
    rcx = t512;

    // 0x141b00c62: imul rsi, rcx
    rsi = t513;

    // 0x141b00c66: sub rsi, qword ptr [rbp - 0x68]
    rsi = t514;

    // 0x141b00c6a: mov r10, qword ptr [rbp - 0x18]
    r10 = v9674;

    // 0x141b00c6e: imul rax, r10
    rax = t515;

    // 0x141b00c72: sub rsi, rdi
    rsi = t516;

    // 0x141b00c75: sub rsi, rax
    rsi = t517;

    // 0x141b00c82: add rcx, rsi
    rcx = t518;

    // 0x141b00c85: add rdi, qword ptr [rbp - 0x70]
    rdi = t519;

    // 0x141b00c89: add rdi, rax
    rdi = t520;

    // 0x141b00c8c: mov r11, qword ptr [rbp - 0x30]
    r11 = v9646;

    // 0x141b00c90: imul rcx, r11
    rcx = t521;

    // 0x141b00c94: add rdi, rcx
    rdi = t522;

    // 0x141b00ca1: mov r8, rdx
    r8 = v10534;

    // 0x141b00ca4: mov rcx, rdx
    rcx = v10534;

    // 0x141b00ca7: or rcx, rax
    rcx = t523;

    // 0x141b00caa: add rax, rdx
    rax = t524;

    // 0x141b00cad: mov rsi, rax
    rsi = v10804;

    // 0x141b00cb0: sub rax, rcx
    rax = t525;

    // 0x141b00cb3: mov rcx, rdx
    rcx = v10534;

    // 0x141b00cc0: and rcx, rdx
    rcx = t526;

    // 0x141b00cc3: and rsi, rdx
    rsi = t527;

    // 0x141b00cc6: shr r8, 0x21
    r8 = t528;

    // 0x141b00ccd: adc r8d, 0
    r8 = t529;

    // 0x141b00cd1: and rax, rdx
    rax = t530;

    // 0x141b00cd7: sbb r8d, 0
    r8 = t531;

    // 0x141b00ce2: shl r8, 0x21
    r8 = t532;

    // 0x141b00ce6: or r8, rax
    r8 = t533;

    // 0x141b00ce9: mov rax, qword ptr [rbp - 0xb0]
    rax = v7652;

    // 0x141b00cf0: sub rax, r8
    rax = t534;

    // 0x141b00cf3: imul rax, r14
    rax = t535;

    // 0x141b00cf7: add rax, r8
    rax = t536;

    // 0x141b00d01: mov rax, qword ptr [rbp - 0xb8]
    rax = v7665;

    // 0x141b00d08: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9437;

    // 0x141b00d0c: sub rax, rcx
    rax = v10946;

    // 0x141b00d0f: imul rax, r14
    rax = t537;

    // 0x141b00d13: add rax, rcx
    rax = v10958;

    // 0x141b00d27: add rax, qword ptr [rbp - 0x78]
    rax = t538;

    // 0x141b00d2b: add rax, r13
    rax = t539;

    // 0x141b00d3f: imul rax, rbx
    rax = t540;

    // 0x141b00d4d: imul rbx, rcx
    rbx = t541;

    // 0x141b00d5b: add rcx, rbx
    rcx = t542;

    // 0x141b00d5e: imul rcx, r10
    rcx = t543;

    // 0x141b00d62: sub rbx, rcx
    rbx = t544;

    // 0x141b00d6f: add rsi, rbx
    rsi = t545;

    // 0x141b00d72: imul rsi, r11
    rsi = t546;

    // 0x141b00d76: add rax, qword ptr [rbp - 0x38]
    rax = t547;

    // 0x141b00d7a: add rax, rcx
    rax = t548;

    // 0x141b00d7d: add rax, rsi
    rax = t549;

    // 0x141b00d8a: add rcx, rax
    rcx = t550;

    // 0x141b00d8d: add rcx, qword ptr [rbp - 0x20]
    rcx = t551;

    // 0x141b00d91: mov r12, r9
    r12 = v10142;

    // 0x141b00d94: add rsp, 0xc0
    rsp = t552;

    // 0x141b00d9b: pop rbp
    rbp = v6337;
    rsp = t553;

    // 0x14045cd21: mov rsp, r12
    rsp = v11100;

    // 0x14045cd24: call 0x14038d18e
    rsp = t554;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10014;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10258;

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
    rsi = v10381;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10515;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10783;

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
    rdi = v10927;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10962;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t555;

    // 0x14045cd29: lea rsp, [rsp + 0x1c0]
    rsp = t556;

    // 0x14045cd31: call qword ptr [rsp + 8]
    rsp = t557;

    // 0x14000eec4: push rbp
    rsp = t558;

    // 0x14000eec5: sub rsp, 0x18
    rsp = t559;

    // 0x14000eec9: lea rbp, [rsp + 0x10]
    rbp = t560;

    // 0x14000eece: mov rax, rcx
    rax = v11128;

    // 0x14000eed1: movabs rdx, 0xff51afd7ed558ccd
    rdx = 0xff51afd7ed558ccd;

    // 0x14000eedb: mov r8, rcx
    r8 = v11128;

    // 0x14000eede: imul r8, rdx
    r8 = t561;

    // 0x14000eee2: mov r9, r8
    r9 = v11234;

    // 0x14000eee5: shr r9, 0x20
    r9 = t562;

    // 0x14000eee9: mov rcx, r8
    rcx = v11234;

    // 0x14000eeec: shr rcx, 0x3c
    rcx = t563;

    // 0x14000eef0: shr r9, cl
    r9 = t564;

    // 0x14000eef3: xor r9, r8
    r9 = t565;

    // 0x14000eef6: imul r9, rdx
    r9 = t566;

    // 0x14000eefa: xor r9, rax
    r9 = t567;

    // 0x14000eefd: imul eax, r9d, 0x8a0c7b85
    rax = t568;

    // 0x14000ef04: xor eax, 0xef3c8220
    rax = t569;

    // 0x14000ef16: imul rax, r9
    rax = t570;

    // 0x14000ef24: xor rcx, rax
    rcx = t571;

    // 0x14000ef34: mov ecx, dword ptr [rbp + 4]
    rcx = t569;

    // 0x140403217: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x14040321c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t572;
    *(uint8_t*)0x7fff001fee4e = t573;
    *(uint8_t*)0x7fff001fee4d = t574;
    *(uint8_t*)0x7fff001fee4c = t575;
    *(uint8_t*)0x7fff001fee4b = t576;
    *(uint8_t*)0x7fff001fee4a = t577;
    *(uint8_t*)0x7fff001fee49 = t578;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t579;
    *(uint8_t*)0x7fff001fee76 = t580;
    *(uint8_t*)0x7fff001fee75 = t581;
    *(uint8_t*)0x7fff001fee74 = t582;
    *(uint8_t*)0x7fff001fee73 = t583;
    *(uint8_t*)0x7fff001fee72 = t584;
    *(uint8_t*)0x7fff001fee71 = t585;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t586;
    *(uint8_t*)0x7fff001fee96 = t587;
    *(uint8_t*)0x7fff001fee95 = t588;
    *(uint8_t*)0x7fff001fee94 = t589;
    *(uint8_t*)0x7fff001fee93 = t590;
    *(uint8_t*)0x7fff001fee92 = t591;
    *(uint8_t*)0x7fff001fee91 = t592;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t593;
    *(uint8_t*)0x7fff001feece = t594;
    *(uint8_t*)0x7fff001feecd = t595;
    *(uint8_t*)0x7fff001feecc = t596;
    *(uint8_t*)0x7fff001feecb = t597;
    *(uint8_t*)0x7fff001feeca = t598;
    *(uint8_t*)0x7fff001feec9 = t599;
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
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t607;
    *(uint8_t*)0x7fff001fef2e = t608;
    *(uint8_t*)0x7fff001fef2d = t609;
    *(uint8_t*)0x7fff001fef2c = t610;
    *(uint8_t*)0x7fff001fef2b = t611;
    *(uint8_t*)0x7fff001fef2a = t612;
    *(uint8_t*)0x7fff001fef29 = t613;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t614;
    *(uint8_t*)0x7fff001fef3e = t615;
    *(uint8_t*)0x7fff001fef3d = t616;
    *(uint8_t*)0x7fff001fef3c = t617;
    *(uint8_t*)0x7fff001fef3b = t618;
    *(uint8_t*)0x7fff001fef3a = t619;
    *(uint8_t*)0x7fff001fef39 = t620;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t621;
    *(uint8_t*)0x7fff001fef46 = t622;
    *(uint8_t*)0x7fff001fef45 = t623;
    *(uint8_t*)0x7fff001fef44 = t624;
    *(uint8_t*)0x7fff001fef43 = t625;
    *(uint8_t*)0x7fff001fef42 = t626;
    *(uint8_t*)0x7fff001fef41 = t627;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t628;
    *(uint8_t*)0x7fff001fef66 = t629;
    *(uint8_t*)0x7fff001fef65 = t630;
    *(uint8_t*)0x7fff001fef64 = t631;
    *(uint8_t*)0x7fff001fef63 = t632;
    *(uint8_t*)0x7fff001fef62 = t633;
    *(uint8_t*)0x7fff001fef61 = t634;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t635;
    *(uint8_t*)0x7fff001fef96 = t636;
    *(uint8_t*)0x7fff001fef95 = t637;
    *(uint8_t*)0x7fff001fef94 = t638;
    *(uint8_t*)0x7fff001fef93 = t639;
    *(uint8_t*)0x7fff001fef92 = t640;
    *(uint8_t*)0x7fff001fef91 = t641;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t642;
    *(uint8_t*)0x7fff001fef9e = t643;
    *(uint8_t*)0x7fff001fef9d = t644;
    *(uint8_t*)0x7fff001fef9c = t645;
    *(uint8_t*)0x7fff001fef9b = t646;
    *(uint8_t*)0x7fff001fef9a = t647;
    *(uint8_t*)0x7fff001fef99 = t648;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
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

    // 0x140403226: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14145f3e0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14145f3f1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bfd58f: push rbp
    *(uint8_t*)0x7fff001fee37 = t628;
    *(uint8_t*)0x7fff001fee36 = t629;
    *(uint8_t*)0x7fff001fee35 = t630;
    *(uint8_t*)0x7fff001fee34 = t631;
    *(uint8_t*)0x7fff001fee33 = t632;
    *(uint8_t*)0x7fff001fee32 = t633;
    *(uint8_t*)0x7fff001fee31 = t634;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bfd5a2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141bfd5b8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb3d5c68ca250ff97;

    // 0x141bfd5cb: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xb3d5c68ca250ff98;

    // 0x141bfd5d1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x141bfd60a: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x6ab5f45ff67118a3;

    // 0x141bfd61d: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x6ab5f45ff67118a4;

    // 0x141bfd623: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2923;

    // 0x141bfd634: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x141bfd65f: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x1510abdf81646eca;

    // 0x141bfd69b: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141bfd719: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3011;

    // 0x141bfd738: cmp rbx, r14
    *(bytes<0>*)<sym> = v3055;

    // 0x141bfd73f: cmp r8, r14
    *(bytes<0>*)<sym> = v3108;

    // 0x141bfd767: cmp r10, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd770: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd798: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v3392;

    // 0x141bfd7be: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3455;

    // 0x141bfd7c9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t656;
    *(uint8_t*)0x7fff001fed7e = t657;
    *(uint8_t*)0x7fff001fed7d = t658;
    *(uint8_t*)0x7fff001fed7c = t659;
    *(uint8_t*)0x7fff001fed7b = t660;
    *(uint8_t*)0x7fff001fed7a = t661;
    *(uint8_t*)0x7fff001fed79 = t662;
    *(uint64_t*)0x7fff001fed78 = v3468;

    // 0x141bfd7d7: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3481;

    // 0x141bfd7e5: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t663;
    *(uint8_t*)0x7fff001fee06 = t664;
    *(uint8_t*)0x7fff001fee05 = t665;
    *(uint8_t*)0x7fff001fee04 = t666;
    *(uint8_t*)0x7fff001fee03 = t667;
    *(uint8_t*)0x7fff001fee02 = t668;
    *(uint8_t*)0x7fff001fee01 = t669;
    *(uint64_t*)0x7fff001fee00 = v3494;

    // 0x141bfd7f0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t670;
    *(uint8_t*)0x7fff001fedf6 = t671;
    *(uint8_t*)0x7fff001fedf5 = t672;
    *(uint8_t*)0x7fff001fedf4 = t673;
    *(uint8_t*)0x7fff001fedf3 = t674;
    *(uint8_t*)0x7fff001fedf2 = t675;
    *(uint8_t*)0x7fff001fedf1 = t676;
    *(uint64_t*)0x7fff001fedf0 = v3507;

    // 0x141bfd7f4: mov qword ptr [rsi + r9], rdi
    *(uint64_t*)0x7fff001fed60 = v3445;

    // 0x141bfd835: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3595;

    // 0x141bfd860: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3653;

    // 0x141bfd994: cmp r9, rax
    *(bytes<0>*)<sym> = 0x583bb4baf0b79b13;

    // 0x141bfda57: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4233;

    // 0x141bfda75: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4272;

    // 0x141bfda93: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3789;

    // 0x141bfdac8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd9f7efdd4dcfa4b3;

    // 0x141bfdaff: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4439;

    // 0x141bfdb10: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4475;

    // 0x141bfdb2e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4514;

    // 0x141bfdbb8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t677;
    *(uint8_t*)0x7fff001fedc6 = t678;
    *(uint8_t*)0x7fff001fedc5 = t679;
    *(uint8_t*)0x7fff001fedc4 = t680;
    *(uint8_t*)0x7fff001fedc3 = t681;
    *(uint8_t*)0x7fff001fedc2 = t682;
    *(uint8_t*)0x7fff001fedc1 = t683;
    *(uint64_t*)0x7fff001fedc0 = v4672;

    // 0x141bfdbfb: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t684;
    *(uint8_t*)0x7fff001fedce = t685;
    *(uint8_t*)0x7fff001fedcd = t686;
    *(uint8_t*)0x7fff001fedcc = t687;
    *(uint8_t*)0x7fff001fedcb = t688;
    *(uint8_t*)0x7fff001fedca = t689;
    *(uint8_t*)0x7fff001fedc9 = t690;
    *(uint64_t*)0x7fff001fedc8 = v4754;

    // 0x141bfdc15: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4791;

    // 0x141bfdc65: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t691;
    *(uint8_t*)0x7fff001fedd6 = t692;
    *(uint8_t*)0x7fff001fedd5 = t693;
    *(uint8_t*)0x7fff001fedd4 = t694;
    *(uint8_t*)0x7fff001fedd3 = t695;
    *(uint8_t*)0x7fff001fedd2 = t696;
    *(uint8_t*)0x7fff001fedd1 = t697;
    *(uint64_t*)0x7fff001fedd0 = v4886;

    // 0x141bfdc72: movzx ecx, dl
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x141bfdc75: and esi, ecx
    *(bytes<0>*)<sym> = t700;

    // 0x141bfdc77: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t701;
    *(uint8_t*)0x7fff001fee16 = t702;
    *(uint8_t*)0x7fff001fee15 = t703;
    *(uint8_t*)0x7fff001fee14 = t704;
    *(uint8_t*)0x7fff001fee13 = t705;
    *(uint8_t*)0x7fff001fee12 = t706;
    *(uint8_t*)0x7fff001fee11 = t707;
    *(uint64_t*)0x7fff001fee10 = v4913;

    // 0x141bfdcaa: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t708;
    *(uint8_t*)0x7fff001fedb6 = t709;
    *(uint8_t*)0x7fff001fedb5 = t710;
    *(uint8_t*)0x7fff001fedb4 = t711;
    *(uint8_t*)0x7fff001fedb3 = t712;
    *(uint8_t*)0x7fff001fedb2 = t713;
    *(uint8_t*)0x7fff001fedb1 = t714;
    *(uint64_t*)0x7fff001fedb0 = v4982;

    // 0x141bfdda3: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v5265;

    // 0x141bfddee: cmp r13, rax
    *(bytes<0>*)<sym> = t715;

    // 0x141bfde03: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5385;

    // 0x141bfde2d: movzx ecx, dl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x141bfde30: and r10d, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x141bfde5d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t719;
    *(uint8_t*)0x7fff001fee1e = t720;
    *(uint8_t*)0x7fff001fee1d = t721;
    *(uint8_t*)0x7fff001fee1c = t722;
    *(uint8_t*)0x7fff001fee1b = t723;
    *(uint8_t*)0x7fff001fee1a = t724;
    *(uint8_t*)0x7fff001fee19 = t725;
    *(uint64_t*)0x7fff001fee18 = v5514;

    // 0x141bfde96: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t726;
    *(uint8_t*)0x7fff001fee06 = t727;
    *(uint8_t*)0x7fff001fee05 = t728;
    *(uint8_t*)0x7fff001fee04 = t729;
    *(uint8_t*)0x7fff001fee03 = t730;
    *(uint8_t*)0x7fff001fee02 = t731;
    *(uint8_t*)0x7fff001fee01 = t732;
    *(uint64_t*)0x7fff001fee00 = v5443;

    // 0x141bfdf20: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t733;
    *(uint8_t*)0x7fff001fee26 = t734;
    *(uint8_t*)0x7fff001fee25 = t735;
    *(uint8_t*)0x7fff001fee24 = t736;
    *(uint8_t*)0x7fff001fee23 = t737;
    *(uint8_t*)0x7fff001fee22 = t738;
    *(uint8_t*)0x7fff001fee21 = t739;
    *(uint64_t*)0x7fff001fee20 = v5730;

    // 0x141bfdf7d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t740;
    *(uint8_t*)0x7fff001fee46 = t741;
    *(uint8_t*)0x7fff001fee45 = t742;
    *(uint8_t*)0x7fff001fee44 = t743;
    *(uint8_t*)0x7fff001fee43 = t744;
    *(uint8_t*)0x7fff001fee42 = t745;
    *(uint8_t*)0x7fff001fee41 = t746;
    *(uint64_t*)0x7fff001fee40 = v5858;

    // 0x141bfdf81: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t747;
    *(uint8_t*)0x7fff001fee4e = t748;
    *(uint8_t*)0x7fff001fee4d = t749;
    *(uint8_t*)0x7fff001fee4c = t750;
    *(uint8_t*)0x7fff001fee4b = t751;
    *(uint8_t*)0x7fff001fee4a = t752;
    *(uint8_t*)0x7fff001fee49 = t753;
    *(uint64_t*)0x7fff001fee48 = v5820;

    // 0x141bfdf86: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t754;
    *(uint8_t*)0x7fff001fef36 = t755;
    *(uint8_t*)0x7fff001fef35 = t756;
    *(uint8_t*)0x7fff001fef34 = t757;
    *(uint8_t*)0x7fff001fef33 = t758;
    *(uint8_t*)0x7fff001fef32 = t759;
    *(uint8_t*)0x7fff001fef31 = t760;
    *(uint64_t*)0x7fff001fef30 = v5781;

    // 0x141bfdf98: movzx edi, dil
    *(bytes<0>*)<sym> = t761;
    *(bytes<0>*)<sym> = t762;

    // 0x141bfdfa6: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t763;
    *(uint8_t*)0x7fff001fef9e = t764;
    *(uint8_t*)0x7fff001fef9d = t765;
    *(uint8_t*)0x7fff001fef9c = t766;
    *(uint8_t*)0x7fff001fef9b = t767;
    *(uint8_t*)0x7fff001fef9a = t768;
    *(uint8_t*)0x7fff001fef99 = t769;
    *(uint64_t*)0x7fff001fef98 = v5924;

    // 0x141bfe024: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t770;
    *(uint8_t*)0x7fff001fefde = t771;
    *(uint8_t*)0x7fff001fefdd = t772;
    *(uint8_t*)0x7fff001fefdc = t773;
    *(uint8_t*)0x7fff001fefdb = t774;
    *(uint8_t*)0x7fff001fefda = t775;
    *(uint8_t*)0x7fff001fefd9 = t776;
    *(uint64_t*)0x7fff001fefd8 = v6058;

    // 0x141bfe093: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t777;
    *(uint8_t*)0x7fff001fefe6 = t778;
    *(uint8_t*)0x7fff001fefe5 = t779;
    *(uint8_t*)0x7fff001fefe4 = t780;
    *(uint8_t*)0x7fff001fefe3 = t781;
    *(uint8_t*)0x7fff001fefe2 = t782;
    *(uint8_t*)0x7fff001fefe1 = t783;
    *(uint64_t*)0x7fff001fefe0 = v6178;

    // 0x141bfe0b1: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = t784;
    *(uint8_t*)0x7fff001fefee = t785;
    *(uint8_t*)0x7fff001fefed = t786;
    *(uint8_t*)0x7fff001fefec = t787;
    *(uint8_t*)0x7fff001fefeb = t788;
    *(uint8_t*)0x7fff001fefea = t789;
    *(uint8_t*)0x7fff001fefe9 = t790;
    *(uint64_t*)0x7fff001fefe8 = v6211;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v6341;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t791;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = v5872;
    *(uint8_t*)0x7fff001fedf6 = v5873;
    *(uint8_t*)0x7fff001fedf5 = v5874;
    *(uint8_t*)0x7fff001fedf4 = v5875;
    *(uint8_t*)0x7fff001fedf3 = v5876;
    *(uint8_t*)0x7fff001fedf2 = v5877;
    *(uint8_t*)0x7fff001fedf1 = v5878;
    *(uint8_t*)0x7fff001fedef = v5861;
    *(uint8_t*)0x7fff001fedee = v5862;
    *(uint8_t*)0x7fff001feded = v5863;
    *(uint8_t*)0x7fff001fedec = v5864;
    *(uint8_t*)0x7fff001fedeb = v5865;
    *(uint8_t*)0x7fff001fedea = v5866;
    *(uint8_t*)0x7fff001fede9 = v5867;
    *(uint128_t*)0x7fff001fede8 = v6374;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t792;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = v2143;
    *(uint8_t*)0x7fff001fee26 = v2144;
    *(uint8_t*)0x7fff001fee25 = v2145;
    *(uint8_t*)0x7fff001fee24 = v2146;
    *(uint8_t*)0x7fff001fee23 = v2147;
    *(uint8_t*)0x7fff001fee22 = v2148;
    *(uint8_t*)0x7fff001fee21 = v2149;
    *(uint8_t*)0x7fff001fee1f = v2124;
    *(uint8_t*)0x7fff001fee1e = v2125;
    *(uint8_t*)0x7fff001fee1d = v2126;
    *(uint8_t*)0x7fff001fee1c = v2127;
    *(uint8_t*)0x7fff001fee1b = v2128;
    *(uint8_t*)0x7fff001fee1a = v2129;
    *(uint8_t*)0x7fff001fee19 = v2130;
    *(uint128_t*)0x7fff001fee18 = v6489;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x60;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x4;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t793;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = v2184;
    *(uint8_t*)0x7fff001fee46 = v2185;
    *(uint8_t*)0x7fff001fee45 = v2186;
    *(uint8_t*)0x7fff001fee44 = v2187;
    *(uint8_t*)0x7fff001fee43 = v2188;
    *(uint8_t*)0x7fff001fee42 = v2189;
    *(uint8_t*)0x7fff001fee41 = v2190;
    *(uint8_t*)0x7fff001fee3f = v2165;
    *(uint8_t*)0x7fff001fee3e = v2166;
    *(uint8_t*)0x7fff001fee3d = v2167;
    *(uint8_t*)0x7fff001fee3c = v2168;
    *(uint8_t*)0x7fff001fee3b = v2169;
    *(uint8_t*)0x7fff001fee3a = v2170;
    *(uint8_t*)0x7fff001fee39 = v2171;
    *(uint128_t*)0x7fff001fee38 = v6566;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t794;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = v2233;
    *(uint8_t*)0x7fff001fee76 = v2234;
    *(uint8_t*)0x7fff001fee75 = v2235;
    *(uint8_t*)0x7fff001fee74 = v2236;
    *(uint8_t*)0x7fff001fee73 = v2237;
    *(uint8_t*)0x7fff001fee72 = v2238;
    *(uint8_t*)0x7fff001fee71 = v2239;
    *(uint8_t*)0x7fff001fee6f = v2214;
    *(uint8_t*)0x7fff001fee6e = v2215;
    *(uint8_t*)0x7fff001fee6d = v2216;
    *(uint8_t*)0x7fff001fee6c = v2217;
    *(uint8_t*)0x7fff001fee6b = v2218;
    *(uint8_t*)0x7fff001fee6a = v2219;
    *(uint8_t*)0x7fff001fee69 = v2220;
    *(uint128_t*)0x7fff001fee68 = v6681;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint128_t*)0x7fff001fee78 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x3d;
    *(uint128_t*)0x7fff001feea8 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t795;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = v2450;
    *(uint8_t*)0x7fff001feed6 = v2451;
    *(uint8_t*)0x7fff001feed5 = v2452;
    *(uint8_t*)0x7fff001feed4 = v2453;
    *(uint8_t*)0x7fff001feed3 = v2454;
    *(uint8_t*)0x7fff001feed2 = v2455;
    *(uint8_t*)0x7fff001feed1 = v2456;
    *(uint8_t*)0x7fff001feecf = v2431;
    *(uint8_t*)0x7fff001feece = v2432;
    *(uint8_t*)0x7fff001feecd = v2433;
    *(uint8_t*)0x7fff001feecc = v2434;
    *(uint8_t*)0x7fff001feecb = v2435;
    *(uint8_t*)0x7fff001feeca = v2436;
    *(uint8_t*)0x7fff001feec9 = v2437;
    *(uint128_t*)0x7fff001feec8 = v6910;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t796;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v2472;
    *(uint8_t*)0x7fff001feee6 = v2473;
    *(uint8_t*)0x7fff001feee5 = v2474;
    *(uint8_t*)0x7fff001feee4 = v2475;
    *(uint8_t*)0x7fff001feee3 = v2476;
    *(uint8_t*)0x7fff001feee2 = v2477;
    *(uint8_t*)0x7fff001feee1 = v2478;
    *(uint8_t*)0x7fff001feee0 = v2479;
    *(uint8_t*)0x7fff001feedf = v5883;
    *(uint8_t*)0x7fff001feede = v5884;
    *(uint8_t*)0x7fff001feedd = v5885;
    *(uint8_t*)0x7fff001feedc = v5886;
    *(uint8_t*)0x7fff001feedb = v5887;
    *(uint8_t*)0x7fff001feeda = v5888;
    *(uint8_t*)0x7fff001feed9 = v5889;
    *(uint128_t*)0x7fff001feed8 = v6949;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t797;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v2494;
    *(uint8_t*)0x7fff001feef6 = v2495;
    *(uint8_t*)0x7fff001feef5 = v2496;
    *(uint8_t*)0x7fff001feef4 = v2497;
    *(uint8_t*)0x7fff001feef3 = v2498;
    *(uint8_t*)0x7fff001feef2 = v2499;
    *(uint8_t*)0x7fff001feef1 = v2500;
    *(uint8_t*)0x7fff001feeef = v2483;
    *(uint8_t*)0x7fff001feeee = v2484;
    *(uint8_t*)0x7fff001feeed = v2485;
    *(uint8_t*)0x7fff001feeec = v2486;
    *(uint8_t*)0x7fff001feeeb = v2487;
    *(uint8_t*)0x7fff001feeea = v2488;
    *(uint8_t*)0x7fff001feee9 = v2489;
    *(uint128_t*)0x7fff001feee8 = v6988;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t798;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = v2535;
    *(uint8_t*)0x7fff001fef16 = v2536;
    *(uint8_t*)0x7fff001fef15 = v2537;
    *(uint8_t*)0x7fff001fef14 = v2538;
    *(uint8_t*)0x7fff001fef13 = v2539;
    *(uint8_t*)0x7fff001fef12 = v2540;
    *(uint8_t*)0x7fff001fef11 = v2541;
    *(uint8_t*)0x7fff001fef10 = v2542;
    *(uint8_t*)0x7fff001fef0f = v2524;
    *(uint8_t*)0x7fff001fef0e = v2525;
    *(uint8_t*)0x7fff001fef0d = v2526;
    *(uint8_t*)0x7fff001fef0c = v2527;
    *(uint8_t*)0x7fff001fef0b = v2528;
    *(uint8_t*)0x7fff001fef0a = v2529;
    *(uint8_t*)0x7fff001fef09 = v2530;
    *(uint128_t*)0x7fff001fef08 = v7065;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t799;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = v5933;
    *(uint8_t*)0x7fff001fef46 = v5934;
    *(uint8_t*)0x7fff001fef45 = v5935;
    *(uint8_t*)0x7fff001fef44 = v5936;
    *(uint8_t*)0x7fff001fef43 = v5937;
    *(uint8_t*)0x7fff001fef42 = v5938;
    *(uint8_t*)0x7fff001fef41 = v5939;
    *(uint8_t*)0x7fff001fef3f = v2584;
    *(uint8_t*)0x7fff001fef3e = v2585;
    *(uint8_t*)0x7fff001fef3d = v2586;
    *(uint8_t*)0x7fff001fef3c = v2587;
    *(uint8_t*)0x7fff001fef3b = v2588;
    *(uint8_t*)0x7fff001fef3a = v2589;
    *(uint8_t*)0x7fff001fef39 = v2590;
    *(uint128_t*)0x7fff001fef38 = v7180;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t800;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = v2644;
    *(uint8_t*)0x7fff001fef66 = v2645;
    *(uint8_t*)0x7fff001fef65 = v2646;
    *(uint8_t*)0x7fff001fef64 = v2647;
    *(uint8_t*)0x7fff001fef63 = v2648;
    *(uint8_t*)0x7fff001fef62 = v2649;
    *(uint8_t*)0x7fff001fef61 = v2650;
    *(uint8_t*)0x7fff001fef5f = v2625;
    *(uint8_t*)0x7fff001fef5e = v2626;
    *(uint8_t*)0x7fff001fef5d = v2627;
    *(uint8_t*)0x7fff001fef5c = v2628;
    *(uint8_t*)0x7fff001fef5b = v2629;
    *(uint8_t*)0x7fff001fef5a = v2630;
    *(uint8_t*)0x7fff001fef59 = v2631;
    *(uint128_t*)0x7fff001fef58 = v7257;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t801;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef87 = v6067;
    *(uint8_t*)0x7fff001fef86 = v6068;
    *(uint8_t*)0x7fff001fef85 = v6069;
    *(uint8_t*)0x7fff001fef84 = v6070;
    *(uint8_t*)0x7fff001fef83 = v6071;
    *(uint8_t*)0x7fff001fef82 = v6072;
    *(uint8_t*)0x7fff001fef81 = v6073;
    *(uint8_t*)0x7fff001fef7f = v2655;
    *(uint8_t*)0x7fff001fef7e = v2656;
    *(uint8_t*)0x7fff001fef7d = v2657;
    *(uint8_t*)0x7fff001fef7c = v2658;
    *(uint8_t*)0x7fff001fef7b = v2659;
    *(uint8_t*)0x7fff001fef7a = v2660;
    *(uint8_t*)0x7fff001fef79 = v2661;
    *(uint128_t*)0x7fff001fef78 = v7334;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa32c9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedef = t802;
    *(uint8_t*)0x7fff001fedee = t803;
    *(uint8_t*)0x7fff001feded = t804;
    *(uint8_t*)0x7fff001fedec = t805;
    *(uint8_t*)0x7fff001fedeb = t806;
    *(uint8_t*)0x7fff001fedea = t807;
    *(uint8_t*)0x7fff001fede9 = t808;
    *(uint64_t*)0x7fff001fede8 = v7396;

    // 0x141aa32d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fef80 = v7415;

    // 0x141aa32ec: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fef8f = t809;
    *(uint8_t*)0x7fff001fef8e = t810;
    *(uint8_t*)0x7fff001fef8d = t811;
    *(uint8_t*)0x7fff001fef8c = t812;
    *(uint8_t*)0x7fff001fef8b = t813;
    *(uint8_t*)0x7fff001fef8a = t814;
    *(uint8_t*)0x7fff001fef89 = t815;
    *(uint64_t*)0x7fff001fef88 = v7430;

    // 0x141b001e4: push rbp
    *(uint8_t*)0x7fff001fedd7 = t816;
    *(uint8_t*)0x7fff001fedd6 = t817;
    *(uint8_t*)0x7fff001fedd5 = t818;
    *(uint8_t*)0x7fff001fedd4 = t819;
    *(uint8_t*)0x7fff001fedd3 = t820;
    *(uint8_t*)0x7fff001fedd2 = t821;
    *(uint8_t*)0x7fff001fedd1 = t822;
    *(uint64_t*)0x7fff001fedd0 = v6337;

    // 0x141b001f3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fed5f = t823;
    *(uint8_t*)0x7fff001fed5e = t824;
    *(uint8_t*)0x7fff001fed5d = t825;
    *(uint8_t*)0x7fff001fed5c = t826;
    *(uint8_t*)0x7fff001fed5b = t827;
    *(uint8_t*)0x7fff001fed5a = t828;
    *(uint8_t*)0x7fff001fed59 = t829;
    *(uint64_t*)0x7fff001fed58 = v7491;

    // 0x141b001fc: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fed77 = t830;
    *(uint8_t*)0x7fff001fed76 = t831;
    *(uint8_t*)0x7fff001fed75 = t832;
    *(uint8_t*)0x7fff001fed74 = t833;
    *(uint8_t*)0x7fff001fed73 = t834;
    *(uint8_t*)0x7fff001fed72 = t835;
    *(uint8_t*)0x7fff001fed71 = t836;
    *(uint64_t*)0x7fff001fed70 = v7504;

    // 0x141b00205: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed2f = t837;
    *(uint8_t*)0x7fff001fed2e = t838;
    *(uint8_t*)0x7fff001fed2d = t839;
    *(uint8_t*)0x7fff001fed2c = t840;
    *(uint8_t*)0x7fff001fed2b = t841;
    *(uint8_t*)0x7fff001fed2a = t842;
    *(uint8_t*)0x7fff001fed29 = t843;
    *(uint64_t*)0x7fff001fed28 = v7517;

    // 0x141b00214: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fed8f = t844;
    *(uint8_t*)0x7fff001fed8e = t845;
    *(uint8_t*)0x7fff001fed8d = t846;
    *(uint8_t*)0x7fff001fed8c = t847;
    *(uint8_t*)0x7fff001fed8b = t848;
    *(uint8_t*)0x7fff001fed8a = t849;
    *(uint8_t*)0x7fff001fed89 = t850;
    *(uint64_t*)0x7fff001fed88 = v7530;

    // 0x141b00241: cmp r15, rdx
    *(bytes<0>*)<sym> = t851;

    // 0x141b0028a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fed87 = t852;
    *(uint8_t*)0x7fff001fed86 = t853;
    *(uint8_t*)0x7fff001fed85 = t854;
    *(uint8_t*)0x7fff001fed84 = t855;
    *(uint8_t*)0x7fff001fed83 = t856;
    *(uint8_t*)0x7fff001fed82 = t857;
    *(uint8_t*)0x7fff001fed81 = t858;
    *(uint64_t*)0x7fff001fed80 = v7637;

    // 0x141b0029e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed27 = t859;
    *(uint8_t*)0x7fff001fed26 = t860;
    *(uint8_t*)0x7fff001fed25 = t861;
    *(uint8_t*)0x7fff001fed24 = t862;
    *(uint8_t*)0x7fff001fed23 = t863;
    *(uint8_t*)0x7fff001fed22 = t864;
    *(uint8_t*)0x7fff001fed21 = t865;
    *(uint64_t*)0x7fff001fed20 = v7652;

    // 0x141b002ad: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed1f = t866;
    *(uint8_t*)0x7fff001fed1e = t867;
    *(uint8_t*)0x7fff001fed1d = t868;
    *(uint8_t*)0x7fff001fed1c = t869;
    *(uint8_t*)0x7fff001fed1b = t870;
    *(uint8_t*)0x7fff001fed1a = t871;
    *(uint8_t*)0x7fff001fed19 = t872;
    *(uint64_t*)0x7fff001fed18 = v7665;

    // 0x141b002bc: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed37 = 0xeb;
    *(uint8_t*)0x7fff001fed36 = 0x1b;
    *(uint8_t*)0x7fff001fed35 = 0x32;
    *(uint8_t*)0x7fff001fed34 = 0x90;
    *(uint8_t*)0x7fff001fed33 = 0x43;
    *(uint8_t*)0x7fff001fed32 = 0x49;
    *(uint8_t*)0x7fff001fed31 = 0x7f;
    *(uint64_t*)0x7fff001fed30 = v7678;

    // 0x141b002cd: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fefff = t844;
    *(uint8_t*)0x7fff001feffe = t845;
    *(uint8_t*)0x7fff001feffd = t846;
    *(uint8_t*)0x7fff001feffc = t847;
    *(uint8_t*)0x7fff001feffb = t848;
    *(uint8_t*)0x7fff001feffa = t849;
    *(uint8_t*)0x7fff001feff9 = t850;
    *(uint64_t*)0x7fff001feff8 = v7530;

    // 0x141b002e1: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fedc7 = t873;
    *(uint8_t*)0x7fff001fedc6 = t874;
    *(uint8_t*)0x7fff001fedc5 = t875;
    *(uint8_t*)0x7fff001fedc4 = t876;
    *(uint8_t*)0x7fff001fedc3 = t877;
    *(uint8_t*)0x7fff001fedc2 = t878;
    *(uint8_t*)0x7fff001fedc1 = t879;
    *(uint64_t*)0x7fff001fedc0 = v7593;

    // 0x141b002fc: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fedb0 = v7619;

    // 0x141b00303: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001feda8 = v7543;

    // 0x141b00314: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001feff7 = t859;
    *(uint8_t*)0x7fff001feff6 = t860;
    *(uint8_t*)0x7fff001feff5 = t861;
    *(uint8_t*)0x7fff001feff4 = t862;
    *(uint8_t*)0x7fff001feff3 = t863;
    *(uint8_t*)0x7fff001feff2 = t864;
    *(uint8_t*)0x7fff001feff1 = t865;
    *(uint64_t*)0x7fff001feff0 = v7652;

    // 0x141b0035c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v7613;

    // 0x141b00379: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fed6f = t880;
    *(uint8_t*)0x7fff001fed6e = t881;
    *(uint8_t*)0x7fff001fed6d = t882;
    *(uint8_t*)0x7fff001fed6c = t883;
    *(uint8_t*)0x7fff001fed6b = t884;
    *(uint8_t*)0x7fff001fed6a = t885;
    *(uint8_t*)0x7fff001fed69 = t886;
    *(uint64_t*)0x7fff001fed68 = v7907;

    // 0x141b0039e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fed67 = t887;
    *(uint8_t*)0x7fff001fed66 = t888;
    *(uint8_t*)0x7fff001fed65 = t889;
    *(uint8_t*)0x7fff001fed64 = t890;
    *(uint8_t*)0x7fff001fed63 = t891;
    *(uint8_t*)0x7fff001fed62 = t892;
    *(uint8_t*)0x7fff001fed61 = t893;
    *(uint64_t*)0x7fff001fed60 = v7942;

    // 0x141b003ac: cmp r15, rdi
    *(bytes<0>*)<sym> = t894;

    // 0x141b003af: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fedcf = t895;
    *(uint8_t*)0x7fff001fedcf = t895;

    // 0x141b003c0: cmp r15, rdi
    *(bytes<0>*)<sym> = t896;

    // 0x141b003c7: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fedb8 = v7994;

    // 0x141b003cb: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fefef = t897;
    *(uint8_t*)0x7fff001fefee = t898;
    *(uint8_t*)0x7fff001fefed = t899;
    *(uint8_t*)0x7fff001fefec = t900;
    *(uint8_t*)0x7fff001fefeb = t901;
    *(uint8_t*)0x7fff001fefea = t902;
    *(uint8_t*)0x7fff001fefe9 = t903;
    *(uint64_t*)0x7fff001fefe8 = v7812;

    // 0x141b00464: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fed7f = t904;
    *(uint8_t*)0x7fff001fed7e = t905;
    *(uint8_t*)0x7fff001fed7d = t906;
    *(uint8_t*)0x7fff001fed7c = t907;
    *(uint8_t*)0x7fff001fed7b = t908;
    *(uint8_t*)0x7fff001fed7a = t909;
    *(uint8_t*)0x7fff001fed79 = t910;
    *(uint64_t*)0x7fff001fed78 = v8051;

    // 0x141b00476: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed3f = t911;
    *(uint8_t*)0x7fff001fed3e = t912;
    *(uint8_t*)0x7fff001fed3d = t913;
    *(uint8_t*)0x7fff001fed3c = t914;
    *(uint8_t*)0x7fff001fed3b = t915;
    *(uint8_t*)0x7fff001fed3a = t916;
    *(uint8_t*)0x7fff001fed39 = t917;
    *(uint64_t*)0x7fff001fed38 = v7373;

    // 0x141b0049e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001fed47 = t918;
    *(uint8_t*)0x7fff001fed46 = t919;
    *(uint8_t*)0x7fff001fed45 = t920;
    *(uint8_t*)0x7fff001fed44 = t921;
    *(uint8_t*)0x7fff001fed43 = t922;
    *(uint8_t*)0x7fff001fed42 = t923;
    *(uint8_t*)0x7fff001fed41 = t924;
    *(uint64_t*)0x7fff001fed40 = v8157;

    // 0x141b004f7: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x140377d1f = t925;
    *(uint8_t*)0x140377d1e = t926;
    *(uint8_t*)0x140377d1d = t927;
    *(uint8_t*)0x140377d1c = t928;
    *(uint8_t*)0x140377d1b = t929;
    *(uint8_t*)0x140377d1a = t930;
    *(uint8_t*)0x140377d19 = t931;
    *(uint64_t*)0x140377d18 = v8345;

    // 0x141b0050f: cmp r12, rax
    *(bytes<0>*)<sym> = t932;

    // 0x141b0051a: and eax, r8d
    *(bytes<0>*)<sym> = t933;

    // 0x141b0056e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001feda7 = t934;
    *(uint8_t*)0x7fff001feda6 = t935;
    *(uint8_t*)0x7fff001feda5 = t936;
    *(uint8_t*)0x7fff001feda4 = t937;
    *(uint8_t*)0x7fff001feda3 = t938;
    *(uint8_t*)0x7fff001feda2 = t939;
    *(uint8_t*)0x7fff001feda1 = t940;
    *(uint64_t*)0x7fff001feda0 = v8420;

    // 0x141b005f4: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fed97 = t941;
    *(uint8_t*)0x7fff001fed96 = t942;
    *(uint8_t*)0x7fff001fed95 = t943;
    *(uint8_t*)0x7fff001fed94 = t944;
    *(uint8_t*)0x7fff001fed93 = t945;
    *(uint8_t*)0x7fff001fed92 = t946;
    *(uint8_t*)0x7fff001fed91 = t947;
    *(uint64_t*)0x7fff001fed90 = v7545;

    // 0x141b0065f: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fed4f = t948;
    *(uint8_t*)0x7fff001fed4e = t949;
    *(uint8_t*)0x7fff001fed4d = t950;
    *(uint8_t*)0x7fff001fed4c = t951;
    *(uint8_t*)0x7fff001fed4b = t952;
    *(uint8_t*)0x7fff001fed4a = t953;
    *(uint8_t*)0x7fff001fed49 = t954;
    *(uint64_t*)0x7fff001fed48 = v8755;

    // 0x141b00725: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fedc7 = t955;
    *(uint8_t*)0x7fff001fedc6 = t956;
    *(uint8_t*)0x7fff001fedc5 = t957;
    *(uint8_t*)0x7fff001fedc4 = t958;
    *(uint8_t*)0x7fff001fedc3 = t959;
    *(uint8_t*)0x7fff001fedc2 = t960;
    *(uint8_t*)0x7fff001fedc1 = t961;
    *(uint64_t*)0x7fff001fedc0 = v8987;

    // 0x141b0076e: cmp rbx, rax
    *(bytes<0>*)<sym> = t962;

    // 0x141b00779: and eax, edx
    *(bytes<0>*)<sym> = t963;

    // 0x141b0077e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedaf = t964;
    *(uint8_t*)0x7fff001fedae = t965;
    *(uint8_t*)0x7fff001fedad = t966;
    *(uint8_t*)0x7fff001fedac = t967;
    *(uint8_t*)0x7fff001fedab = t968;
    *(uint8_t*)0x7fff001fedaa = t969;
    *(uint8_t*)0x7fff001feda9 = t970;
    *(uint64_t*)0x7fff001feda8 = v9095;

    // 0x141b00871: mov r11d, r9d
    *(bytes<0>*)<sym> = t971;

    // 0x141b00878: and r11d, esi
    *(bytes<0>*)<sym> = t972;

    // 0x141b008a8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9437;

    // 0x141b008e5: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001fefb7 = t973;
    *(uint8_t*)0x7fff001fefb6 = t974;
    *(uint8_t*)0x7fff001fefb5 = t975;
    *(uint8_t*)0x7fff001fefb4 = t976;
    *(uint8_t*)0x7fff001fefb3 = t977;
    *(uint8_t*)0x7fff001fefb2 = t978;
    *(uint8_t*)0x7fff001fefb1 = t979;
    *(uint64_t*)0x7fff001fefb0 = v9494;

    // 0x141b008e9: and ebx, esi
    *(bytes<0>*)<sym> = t980;

    // 0x141b00955: and edi, ecx
    *(bytes<0>*)<sym> = t981;

    // 0x141b0096a: movzx ecx, cl
    *(bytes<0>*)<sym> = t982;
    *(bytes<0>*)<sym> = t983;

    // 0x141b00974: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fedbf = t984;
    *(uint8_t*)0x7fff001fedbe = t985;
    *(uint8_t*)0x7fff001fedbd = t986;
    *(uint8_t*)0x7fff001fedbc = t987;
    *(uint8_t*)0x7fff001fedbb = t988;
    *(uint8_t*)0x7fff001fedba = t989;
    *(uint8_t*)0x7fff001fedb9 = t990;
    *(uint64_t*)0x7fff001fedb8 = v9674;

    // 0x141b009a3: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001feda7 = t991;
    *(uint8_t*)0x7fff001feda6 = t992;
    *(uint8_t*)0x7fff001feda5 = t993;
    *(uint8_t*)0x7fff001feda4 = t994;
    *(uint8_t*)0x7fff001feda3 = t995;
    *(uint8_t*)0x7fff001feda2 = t996;
    *(uint8_t*)0x7fff001feda1 = t997;
    *(uint64_t*)0x7fff001feda0 = v9646;

    // 0x141b009aa: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedb7 = t998;
    *(uint8_t*)0x7fff001fedb6 = t999;
    *(uint8_t*)0x7fff001fedb5 = t1000;
    *(uint8_t*)0x7fff001fedb4 = t1001;
    *(uint8_t*)0x7fff001fedb3 = t1002;
    *(uint8_t*)0x7fff001fedb2 = t1003;
    *(uint8_t*)0x7fff001fedb1 = t1004;
    *(uint64_t*)0x7fff001fedb0 = v9754;

    // 0x141b009f1: and r8d, 0x43763fb
    *(bytes<0>*)<sym> = t1005;

    // 0x141b009f8: cmp rdi, rsi
    *(bytes<0>*)<sym> = t1006;

    // 0x141b009fb: adc r9d, 0
    *(bytes<0>*)<sym> = t1007;

    // 0x141b00a02: cmp rdi, rax
    *(bytes<0>*)<sym> = t1008;

    // 0x141b00a05: sbb r9d, r8d
    *(bytes<0>*)<sym> = t1009;

    // 0x141b00a08: add r9d, 0x61bb1fd
    *(bytes<0>*)<sym> = t1010;

    // 0x141b00a2d: mov ecx, r10d
    *(bytes<0>*)<sym> = t1011;

    // 0x141b00a5e: mov ecx, edx
    *(bytes<0>*)<sym> = t1012;

    // 0x141b00a60: and ecx, 0x2bec6757
    *(bytes<0>*)<sym> = t1013;

    // 0x141b00a9e: and r11d, 0x2700fe52
    *(bytes<0>*)<sym> = t1014;

    // 0x141b00aab: cmp r8, r10
    *(bytes<0>*)<sym> = t1015;

    // 0x141b00ab2: or r14d, r11d
    *(bytes<0>*)<sym> = t1016;

    // 0x141b00ab5: cmp r10, rsi
    *(bytes<0>*)<sym> = t1017;

    // 0x141b00ac3: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fedef = t1018;
    *(uint8_t*)0x7fff001fedee = t1019;
    *(uint8_t*)0x7fff001feded = t1020;
    *(uint8_t*)0x7fff001fedec = t1021;
    *(uint8_t*)0x7fff001fedeb = t1022;
    *(uint8_t*)0x7fff001fedea = t1023;
    *(uint8_t*)0x7fff001fede9 = t1024;
    *(uint64_t*)0x7fff001fede8 = v10144;

    // 0x141b00ac6: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fedf7 = t1025;
    *(uint8_t*)0x7fff001fedf6 = t1026;
    *(uint8_t*)0x7fff001fedf5 = t1027;
    *(uint8_t*)0x7fff001fedf4 = t1028;
    *(uint8_t*)0x7fff001fedf3 = t1029;
    *(uint8_t*)0x7fff001fedf2 = t1030;
    *(uint8_t*)0x7fff001fedf1 = t1031;
    *(uint64_t*)0x7fff001fedf0 = v10014;

    // 0x141b00aca: adc ecx, 0
    *(bytes<0>*)<sym> = t1032;

    // 0x141b00acd: sub ecx, r14d
    *(bytes<0>*)<sym> = t1033;

    // 0x141b00ad0: add ecx, 0x53807f29
    *(bytes<0>*)<sym> = t1034;

    // 0x141b00ae1: mov esi, r11d
    *(bytes<0>*)<sym> = t1035;

    // 0x141b00aeb: movzx r14d, sil
    *(bytes<0>*)<sym> = t1036;
    *(bytes<0>*)<sym> = t1037;

    // 0x141b00aef: and r14d, 1
    *(bytes<0>*)<sym> = t1038;

    // 0x141b00b0b: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee1f = t1039;
    *(uint8_t*)0x7fff001fee1e = t1040;
    *(uint8_t*)0x7fff001fee1d = t1041;
    *(uint8_t*)0x7fff001fee1c = t1042;
    *(uint8_t*)0x7fff001fee1b = t1043;
    *(uint8_t*)0x7fff001fee1a = t1044;
    *(uint8_t*)0x7fff001fee19 = t1045;
    *(uint64_t*)0x7fff001fee18 = v10258;

    // 0x141b00b53: mov qword ptr [r9 + 0x88], r15
    *(uint8_t*)0x7fff001fee77 = t1046;
    *(uint8_t*)0x7fff001fee76 = t1047;
    *(uint8_t*)0x7fff001fee75 = t1048;
    *(uint8_t*)0x7fff001fee74 = t1049;
    *(uint8_t*)0x7fff001fee73 = t1050;
    *(uint8_t*)0x7fff001fee72 = t1051;
    *(uint8_t*)0x7fff001fee71 = t1052;
    *(uint64_t*)0x7fff001fee70 = v10381;

    // 0x141b00b7f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b00b8c: cmp r8, r12
    *(bytes<0>*)<sym> = v10424;

    // 0x141b00baa: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001feed7 = t1053;
    *(uint8_t*)0x7fff001feed6 = t1054;
    *(uint8_t*)0x7fff001feed5 = t1055;
    *(uint8_t*)0x7fff001feed4 = t1056;
    *(uint8_t*)0x7fff001feed3 = t1057;
    *(uint8_t*)0x7fff001feed2 = t1058;
    *(uint8_t*)0x7fff001feed1 = t1059;
    *(uint64_t*)0x7fff001feed0 = v10515;

    // 0x141b00cca: cmp rsi, rcx
    *(bytes<0>*)<sym> = t1060;

    // 0x141b00ccd: adc r8d, 0
    *(bytes<0>*)<sym> = t1061;

    // 0x141b00cd4: cmp rsi, rax
    *(bytes<0>*)<sym> = t1062;

    // 0x141b00cd7: sbb r8d, 0
    *(bytes<0>*)<sym> = t1063;

    // 0x141b00cdb: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001feedf = t1064;
    *(uint8_t*)0x7fff001feede = t1065;
    *(uint8_t*)0x7fff001feedd = t1066;
    *(uint8_t*)0x7fff001feedc = t1067;
    *(uint8_t*)0x7fff001feedb = t1068;
    *(uint8_t*)0x7fff001feeda = t1069;
    *(uint8_t*)0x7fff001feed9 = t1070;
    *(uint64_t*)0x7fff001feed8 = v10783;

    // 0x141b00cfa: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef47 = t1071;
    *(uint8_t*)0x7fff001fef46 = t1072;
    *(uint8_t*)0x7fff001fef45 = t1073;
    *(uint8_t*)0x7fff001fef44 = t1074;
    *(uint8_t*)0x7fff001fef43 = t1075;
    *(uint8_t*)0x7fff001fef42 = t1076;
    *(uint8_t*)0x7fff001fef41 = t1077;
    *(uint64_t*)0x7fff001fef40 = v10927;

    // 0x141b00d16: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fef5f = t1078;
    *(uint8_t*)0x7fff001fef5e = t1079;
    *(uint8_t*)0x7fff001fef5d = t1080;
    *(uint8_t*)0x7fff001fef5c = t1081;
    *(uint8_t*)0x7fff001fef5b = t1082;
    *(uint8_t*)0x7fff001fef5a = t1083;
    *(uint8_t*)0x7fff001fef59 = t1084;
    *(uint64_t*)0x7fff001fef58 = v10962;

    // 0x141b00d2e: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fef87 = t1085;
    *(uint8_t*)0x7fff001fef86 = t1086;
    *(uint8_t*)0x7fff001fef85 = t1087;
    *(uint8_t*)0x7fff001fef84 = t1088;
    *(uint8_t*)0x7fff001fef83 = t1089;
    *(uint8_t*)0x7fff001fef82 = t1090;
    *(uint8_t*)0x7fff001fef81 = t1091;
    *(uint64_t*)0x7fff001fef80 = v10991;

    // 0x14045cd24: call 0x14038d18e
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x45;
    *(uint8_t*)0x7fff001fede1 = 0xcd;
    *(uint64_t*)0x7fff001fede0 = 0x14045cd29;

    // 0x14045cd31: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x1;
    *(uint8_t*)0x7fff001fefa3 = 0x40;
    *(uint8_t*)0x7fff001fefa2 = 0x45;
    *(uint8_t*)0x7fff001fefa1 = 0xcd;
    *(uint64_t*)0x7fff001fefa0 = 0x14045cd35;

    // 0x14000eec4: push rbp
    *(uint8_t*)0x7fff001fef9f = t1092;
    *(uint8_t*)0x7fff001fef9e = t1093;
    *(uint8_t*)0x7fff001fef9d = t1094;
    *(uint8_t*)0x7fff001fef9c = t1095;
    *(uint8_t*)0x7fff001fef9b = t1096;
    *(uint8_t*)0x7fff001fef9a = t1097;
    *(uint8_t*)0x7fff001fef99 = t1098;
    *(uint64_t*)0x7fff001fef98 = v11170;

    // 0x14000eefd: imul eax, r9d, 0x8a0c7b85
    *(bytes<0>*)<sym> = t1099;

    // 0x14000ef04: xor eax, 0xef3c8220
    *(bytes<0>*)<sym> = t1100;

    // 0x14000ef09: mov dword ptr [rbp + 4], eax
    *(uint8_t*)0x7fff001fef97 = t1101;
    *(uint8_t*)0x7fff001fef96 = t1102;
    *(uint8_t*)0x7fff001fef95 = t1103;
    *(uint8_t*)0x7fff001fef94 = t1104;
    *(uint32_t*)0x7fff001fef94 = v11286;

    // 0x14000ef27: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fef87 = t1105;
    *(uint8_t*)0x7fff001fef86 = t1106;
    *(uint8_t*)0x7fff001fef85 = t1107;
    *(uint8_t*)0x7fff001fef84 = t1108;
    *(uint8_t*)0x7fff001fef83 = t1109;
    *(uint8_t*)0x7fff001fef82 = t1110;
    *(uint8_t*)0x7fff001fef81 = t1111;
    *(uint64_t*)0x7fff001fef80 = v11309;

    // 0x14000ef2b: mov qword ptr [rbp - 8], 0
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = 0x0;
```
