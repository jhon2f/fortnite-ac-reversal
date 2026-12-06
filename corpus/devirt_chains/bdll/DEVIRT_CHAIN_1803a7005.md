# Devirtualized pseudocode — chain bdll_1803a7005

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a7005` |
| seed | `0xb5219d38ec464e92` |
| insns_emulated | `3642` |
| expected_insns | `1086` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8e625104a15448e5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1064 |
| raw mem_writes | 6355 |
| stmts after lifting | 2661 |
| constant-only writes before fold | 1414 |
| constant-only writes after fold  | 1414 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 735 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3e63baeea790ef0b
   rdx = 0x16d5a6de80000000
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x8e625104a15448e7
```

## CSE common sub-expressions

```
    t1 = (v4781 ^ v4777)
    t2 = (v4783 * v4777)
    t3 = (v4794 >> 0x3c)
    t4 = (v4803 >> 0x20)
    t5 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
    t6 = (v4812 ^ v4790)
    t7 = (v4828 ^ v4826)
    t8 = (v4830 * v4826)
    t9 = (v4841 >> 0x3c)
   t10 = (v4850 >> 0x20)
   t11 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t12 = (v4819 * v4777)
   t13 = (v4859 ^ v4837)
   t14 = (v4870 * v4826)
   t15 = (v4877 ^ v4866)
   t16 = (v4890 ^ v4888)
   t17 = (v4894 * v4888)
   t18 = (v4905 >> 0x3c)
   t19 = (v4914 >> 0x20)
   t20 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t21 = (v4930 + v4881)
   t22 = (v4923 ^ v4901)
   t23 = (v4940 * v4888)
   t24 = (v4947 ^ v4866)
   t25 = (v4958 ^ v4951)
   t26 = (v4969 ^ v4967)
   t27 = (v4971 * v4967)
   t28 = (v4982 >> 0x3c)
   t29 = (v4991 >> 0x20)
   t30 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t31 = (v5000 ^ v4978)
   t32 = (v5007 * v4967)
   t33 = (v5014 ^ v4866)
   t34 = (v5025 ^ v5018)
   t35 = (v5027 | v4960)
   t36 = concat(0x0, ((v5108 == 1) ? 0x1 : 0x0))
   t37 = (v5114 ^ v5112)
   t38 = (v5116 * v5112)
   t39 = (v5127 >> 0x3c)
   t40 = (v5136 >> 0x20)
   t41 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
   t42 = (v5145 ^ v5123)
   t43 = (v5152 * v5112)
   t44 = (v5159 ^ v4866)
   t45 = concat(0x0, ((v5185 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5189)
   t47 = (v5190 * v4932)
   t48 = (v5618 - v5197)
   t49 = (v5632 + v5197)
   t50 = (v5197 + v5628)
   t51 = (v5661 - v5653)
   t52 = (v5675 ^ v5671)
   t53 = (v5677 * v5671)
   t54 = (v5688 >> 0x3c)
   t55 = (v5697 >> 0x20)
   t56 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
   t57 = (v5713 + v5663)
   t58 = (v5706 ^ v5684)
   t59 = (v5723 * v5671)
   t60 = (v5736 ^ v5734)
   t61 = (v5738 * v5734)
   t62 = (v5749 >> 0x3c)
   t63 = (v5758 >> 0x20)
   t64 = (v5760 >> (zext<64>(extract<7:0>(v5751)) & 0x3f))
   t65 = (v5767 ^ v5745)
   t66 = (v5774 * v5734)
   t67 = (v5730 ^ v5781)
   t68 = (v5792 ^ v5785)
   t69 = (v5803 ^ v5801)
   t70 = (v5805 * v5801)
   t71 = (v5816 >> 0x3c)
   t72 = (v5825 >> 0x20)
   t73 = (v5827 >> (zext<64>(extract<7:0>(v5818)) & 0x3f))
   t74 = (v5834 ^ v5812)
   t75 = (v5841 * v5801)
   t76 = (v5848 ^ v5781)
   t77 = (v5859 ^ v5852)
   t78 = (v5673 ^ v5868)
   t79 = (v5870 * v5868)
   t80 = (v5881 >> 0x3c)
   t81 = (v5890 >> 0x20)
   t82 = (v5892 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
   t83 = (v5861 | v5794)
   t84 = (v5899 ^ v5877)
   t85 = (v5913 * v5868)
   t86 = (v5920 ^ v5781)
   t87 = (v5931 ^ v5924)
   t88 = (v5616 - v5977)
   t89 = (v5933 | v5906)
   t90 = concat(0x0, ((v6009 == 0) ? 0x1 : 0x0))
   t91 = zext<?>(v6013)
   t92 = zext<?>(v6030)
   t93 = (v6120 - v5977)
   t94 = (v6122 - v5993)
   t95 = (v6138 + v6130)
   t96 = (v6140 * v6038)
   t97 = (v5993 + v6148)
   t98 = (v6152 + v5977)
   t99 = (v6173 - v6165)
  t100 = (v6187 ^ v6183)
  t101 = (v6189 * v6183)
  t102 = (v6200 >> 0x3c)
  t103 = (v6209 >> 0x20)
  t104 = (v6211 >> (zext<64>(extract<7:0>(v6202)) & 0x3f))
  t105 = (v6227 ^ v6225)
  t106 = (v6229 * v6225)
  t107 = (v6240 >> 0x3c)
  t108 = (v6249 >> 0x20)
  t109 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
  t110 = (v6218 ^ v6196)
  t111 = (v6265 * v6183)
  t112 = (v6258 ^ v6236)
  t113 = (v6276 * v6225)
  t114 = (v6283 ^ v6272)
  t115 = (v6349 ^ v6347)
  t116 = (v6351 * v6347)
  t117 = (v6362 >> 0x3c)
  t118 = (v6371 >> 0x20)
  t119 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
  t120 = (v6380 ^ v6358)
  t121 = (v6387 * v6347)
  t122 = (v6394 ^ v6272)
  t123 = (v6421 ^ v6419)
  t124 = (v6423 * v6419)
  t125 = (v6434 >> 0x3c)
  t126 = (v6443 >> 0x20)
  t127 = (v6445 >> (zext<64>(extract<7:0>(v6436)) & 0x3f))
  t128 = (v6452 ^ v6430)
  t129 = (v6476 * v6419)
  t130 = (v6483 ^ v6272)
  t131 = concat(0x0, ((v6502 == 1) ? 0x1 : 0x0))
  t132 = (v6512 ^ v6510)
  t133 = (v6514 * v6510)
  t134 = (v6525 >> 0x3c)
  t135 = (v6534 >> 0x20)
  t136 = (v6536 >> (zext<64>(extract<7:0>(v6527)) & 0x3f))
  t137 = (v6543 ^ v6521)
  t138 = (v6550 * v6510)
  t139 = (v6557 ^ v6272)
  t140 = (v6579 - v5977)
  t141 = (v6581 - v5993)
  t142 = (v6589 - v6148)
  t143 = (v6597 - v6322)
  t144 = (v6613 + v6605)
  t145 = (v5628 + v5634)
  t146 = (v6631 + v6152)
  t147 = (v6639 + v6322)
  t148 = (v6655 + v6647)
  t149 = concat(extract<63:8>(v6605), ((v6413 == 1) ? 0x1 : 0x0))
  t150 = concat(extract<63:8>(v6605), (((v6413 == 1) ? 0x1 : 0x0) & ((v6341 == 1) ? 0x1 : 0x0)))
  t151 = concat(extract<63:8>(v6605), ((((v6413 == 1) ? 0x1 : 0x0) & ((v6341 == 1) ? 0x1 : 0x0)) & ((v6502 == 1) ? 0x1 : 0x0)))
  t152 = zext<?>(v6682)
  t153 = zext<?>(v6685)
  t154 = (v6615 * v6686)
  t155 = (v6657 + v6693)
  t156 = (v6718 - v6720)
  t157 = (v6722 - v4302)
  t158 = (v6738 + v6730)
  t159 = (v6842 - v6826)
  t160 = (v6844 * v6833)
  t161 = (v6852 + v6826)
  t162 = (v6877 | v6879)
  t163 = (v6881 * v6899)
  t164 = (v6905 * v6901)
  t165 = (v6911 * v6901)
  t166 = (v6907 + v6899)
  t167 = (v4206 & v5034)
  t168 = (v6925 - v6899)
  t169 = (v6935 * v6899)
  t170 = (v6927 + v6913)
  t171 = (v6937 + v6913)
  t172 = (v6917 + v6959)
  t173 = (v6949 - v6959)
  t174 = (v6971 * v6840)
  t175 = (v6979 + v6963)
  t176 = -(v7012)
  t177 = (v7030 - v7012)
  t178 = (v7032 - v7024)
  t179 = (v7062 | v6983)
  t180 = (v7069 | v6875)
  t181 = (v7054 + v7012)
  t182 = -(v7054)
  t183 = (v7085 * v7076)
  t184 = (v7093 + v7083)
  t185 = (v7105 * v6833)
  t186 = (v7111 - v7012)
  t187 = (v7113 * v6833)
  t188 = (v7121 + v7012)
  t189 = (v7107 + v7158)
  t190 = (v7028 - v7179)
  t191 = (v7158 - v7179)
  t192 = (v7208 * v7179)
  t193 = (v7179 + v7196)
  t194 = -(v7214)
  t195 = (v7200 - v7224)
  t196 = (v7228 - v7196)
  t197 = (v7196 + v7224)
  t198 = (v7210 - v7244)
  t199 = (v7260 - v7224)
  t200 = (v7224 + v7214)
  t201 = (v7268 * v6031)
  t202 = (v7236 - v7284)
  t203 = (v7252 - v7284)
  t204 = (v7276 + v7284)
  t205 = (v7296 - v7314)
  t206 = (v7304 + v7314)
  t207 = (v7318 * v7334)
  t208 = (v7326 + v7336)
  t209 = (v7359 - v7352)
  t210 = (v7369 + v7361)
  t211 = concat(extract<63:8>(v7495), 0x1)
  t212 = (v7550 * v7371)
  t213 = (v7558 - v7552)
  t214 = (v7574 + v7566)
  t215 = (v7371 - v7552)
  t216 = (v7552 + v7352)
  t217 = (v7584 - v7600)
  t218 = (v7592 + v7600)
  t219 = (v7620 + v7612)
  t220 = (v7604 * v7334)
  t221 = (v7622 + v7630)
  t222 = (v7653 - v7655)
  t223 = (v7665 + v7657)
  t224 = (v7543 * v7667)
  t225 = (v7677 - v7685)
  t226 = (v7697 + v7689)
  t227 = (v7667 - v7685)
  t228 = (v7685 + v5058)
  t229 = (v7707 - v7723)
  t230 = (v7715 + v7723)
  t231 = (v7727 * v7334)
  t232 = (v7735 + v7743)
  t233 = concat(extract<63:8>(v7689), ((v6413 == 1) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v7689), (((v6413 == 1) ? 0x1 : 0x0) & ((v6502 == 1) ? 0x1 : 0x0)))
  t235 = concat(extract<63:8>(v7689), ((((v6413 == 1) ? 0x1 : 0x0) & ((v6502 == 1) ? 0x1 : 0x0)) & ((v6341 == 1) ? 0x1 : 0x0)))
  t236 = zext<?>(v7809)
  t237 = zext<?>(v7812)
  t238 = (v7873 * v7884)
  t239 = (v7892 + v7880)
  t240 = (v8030 + v6561)
  t241 = (v8122 - v8070)
  t242 = (v8148 + v8146)
  t243 = (v8150 * v7334)
  t244 = (v8192 + v8200)
  t245 = (v8227 + v5634)
  t246 = (v7189 | v7539)
  t247 = (v8261 * v8254)
  t248 = (v8269 * v8254)
  t249 = (v8281 + v8277)
  t250 = (v8277 - v8291)
  t251 = (v8305 + v8303)
  t252 = (v8307 * v7334)
  t253 = (v8263 + v8225)
  t254 = (v8319 + v8291)
  t255 = (v8327 + v8315)
  t256 = (v8343 + v8335)
  t257 = (v8345 + v6699)
  t258 = (v8581 * v8579)
  t259 = (v8587 >> 0x20)
  t260 = (v8596 >> 0x3c)
  t261 = (v8589 >> (zext<64>(extract<7:0>(v8598)) & 0x3f))
  t262 = (v8605 ^ v8583)
  t263 = (v8614 * v8579)
  t264 = (v8621 ^ v8415)
  t265 = (v8569 << 0x1b)
  t266 = (v8643 | v8403)
  t267 = (v8612 * v8636)
  t268 = (v8704 ^ v8577)
  t269 = (v8671 | v8708)
  t270 = (v8722 * v8636)
  t271 = (v8728 ^ v8724)
  t272 = (v8575 * v8636)
  t273 = (v8737 ^ v8573)
  t274 = zext<?>(v8759)
  t275 = (((~(v8798) & ~(v8802)) == 1) ? v8715 : v8788)
  t276 = (v8806 + v8741)
  t277 = zext<?>(v8810)
  t278 = (v8808 << (zext<64>(extract<7:0>(v8741)) & 0x3f))
  t279 = (v8820 * v8636)
  t280 = (v8826 ^ v8415)
  t281 = (v8828 ^ v8822)
  t282 = (v8842 * v8636)
  t283 = (v8848 - v8844)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2247)
  t341 = extract<55:48>(v2247)
  t342 = extract<47:40>(v2247)
  t343 = extract<39:32>(v2247)
  t344 = extract<31:24>(v2247)
  t345 = extract<23:16>(v2247)
  t346 = extract<15:8>(v2247)
  t347 = extract<63:56>(v2058)
  t348 = extract<55:48>(v2058)
  t349 = extract<47:40>(v2058)
  t350 = extract<39:32>(v2058)
  t351 = extract<31:24>(v2058)
  t352 = extract<23:16>(v2058)
  t353 = extract<15:8>(v2058)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v4011)
  t369 = extract<55:48>(v4011)
  t370 = extract<47:40>(v4011)
  t371 = extract<39:32>(v4011)
  t372 = extract<31:24>(v4011)
  t373 = extract<23:16>(v4011)
  t374 = extract<15:8>(v4011)
  t375 = extract<63:56>(v4024)
  t376 = extract<55:48>(v4024)
  t377 = extract<47:40>(v4024)
  t378 = extract<39:32>(v4024)
  t379 = extract<31:24>(v4024)
  t380 = extract<23:16>(v4024)
  t381 = extract<15:8>(v4024)
  t382 = extract<63:56>(v4050)
  t383 = extract<55:48>(v4050)
  t384 = extract<47:40>(v4050)
  t385 = extract<39:32>(v4050)
  t386 = extract<31:24>(v4050)
  t387 = extract<23:16>(v4050)
  t388 = extract<15:8>(v4050)
  t389 = extract<63:56>(v4063)
  t390 = extract<55:48>(v4063)
  t391 = extract<47:40>(v4063)
  t392 = extract<39:32>(v4063)
  t393 = extract<31:24>(v4063)
  t394 = extract<23:16>(v4063)
  t395 = extract<15:8>(v4063)
  t396 = extract<63:56>(v4076)
  t397 = extract<55:48>(v4076)
  t398 = extract<47:40>(v4076)
  t399 = extract<39:32>(v4076)
  t400 = extract<31:24>(v4076)
  t401 = extract<23:16>(v4076)
  t402 = extract<15:8>(v4076)
  t403 = extract<63:56>(v4089)
  t404 = extract<55:48>(v4089)
  t405 = extract<47:40>(v4089)
  t406 = extract<39:32>(v4089)
  t407 = extract<31:24>(v4089)
  t408 = extract<23:16>(v4089)
  t409 = extract<15:8>(v4089)
  t410 = extract<63:56>(v4102)
  t411 = extract<55:48>(v4102)
  t412 = extract<47:40>(v4102)
  t413 = extract<39:32>(v4102)
  t414 = extract<31:24>(v4102)
  t415 = extract<23:16>(v4102)
  t416 = extract<15:8>(v4102)
  t417 = extract<63:56>(v4115)
  t418 = extract<55:48>(v4115)
  t419 = extract<47:40>(v4115)
  t420 = extract<39:32>(v4115)
  t421 = extract<31:24>(v4115)
  t422 = extract<23:16>(v4115)
  t423 = extract<15:8>(v4115)
  t424 = extract<63:56>(v4128)
  t425 = extract<55:48>(v4128)
  t426 = extract<47:40>(v4128)
  t427 = extract<39:32>(v4128)
  t428 = extract<31:24>(v4128)
  t429 = extract<23:16>(v4128)
  t430 = extract<15:8>(v4128)
  t431 = extract<63:56>(v4141)
  t432 = extract<55:48>(v4141)
  t433 = extract<47:40>(v4141)
  t434 = extract<39:32>(v4141)
  t435 = extract<31:24>(v4141)
  t436 = extract<23:16>(v4141)
  t437 = extract<15:8>(v4141)
  t438 = extract<63:56>(v4206)
  t439 = extract<55:48>(v4206)
  t440 = extract<47:40>(v4206)
  t441 = extract<39:32>(v4206)
  t442 = extract<31:24>(v4206)
  t443 = extract<23:16>(v4206)
  t444 = extract<15:8>(v4206)
  t445 = extract<63:56>((v4206 & v5034))
  t446 = extract<55:48>((v4206 & v5034))
  t447 = extract<47:40>((v4206 & v5034))
  t448 = extract<39:32>((v4206 & v5034))
  t449 = extract<31:24>((v4206 & v5034))
  t450 = extract<23:16>((v4206 & v5034))
  t451 = extract<15:8>((v4206 & v5034))
  t452 = (v5163 - v5170)
  t453 = (extract<31:0>(v5187) & extract<31:0>(v5110))
  t454 = extract<63:56>(v5634)
  t455 = extract<55:48>(v5634)
  t456 = extract<47:40>(v5634)
  t457 = extract<39:32>(v5634)
  t458 = extract<31:24>(v5634)
  t459 = extract<23:16>(v5634)
  t460 = extract<15:8>(v5634)
  t461 = (extract<31:0>(v6011) & 0x1)
  t462 = (0x1 & v6013)
  t463 = extract<63:56>(v6031)
  t464 = extract<55:48>(v6031)
  t465 = extract<47:40>(v6031)
  t466 = extract<39:32>(v6031)
  t467 = extract<31:24>(v6030)
  t468 = extract<23:16>(v6030)
  t469 = extract<15:8>(v6030)
  t470 = extract<63:56>(v6152)
  t471 = extract<55:48>(v6152)
  t472 = extract<47:40>(v6152)
  t473 = extract<39:32>(v6152)
  t474 = extract<31:24>(v6152)
  t475 = extract<23:16>(v6152)
  t476 = extract<15:8>(v6152)
  t477 = (v6326 - v6333)
  t478 = ((v6341 == 1) ? 0x1 : 0x0)
  t479 = (v6398 - v6405)
  t480 = (v6487 - v6494)
  t481 = extract<63:56>(v6561)
  t482 = extract<55:48>(v6561)
  t483 = extract<47:40>(v6561)
  t484 = extract<39:32>(v6561)
  t485 = extract<31:24>(v6561)
  t486 = extract<23:16>(v6561)
  t487 = extract<15:8>(v6561)
  t488 = ((((v6413 == 1) ? 0x1 : 0x0) & ((v6341 == 1) ? 0x1 : 0x0)) & ((v6502 == 1) ? 0x1 : 0x0))
  t489 = zext<?>(v6681)
  t490 = (v6682 & 0x1)
  t491 = extract<63:56>(v6699)
  t492 = extract<55:48>(v6699)
  t493 = extract<47:40>(v6699)
  t494 = extract<39:32>(v6699)
  t495 = extract<31:24>(v6699)
  t496 = extract<23:16>(v6699)
  t497 = extract<15:8>(v6699)
  t498 = extract<63:56>(v6740)
  t499 = extract<55:48>(v6740)
  t500 = extract<47:40>(v6740)
  t501 = extract<39:32>(v6740)
  t502 = extract<31:24>(v6740)
  t503 = extract<23:16>(v6740)
  t504 = extract<15:8>(v6740)
  t505 = extract<63:56>(v6856)
  t506 = extract<55:48>(v6856)
  t507 = extract<47:40>(v6856)
  t508 = extract<39:32>(v6856)
  t509 = extract<31:24>(v6856)
  t510 = extract<23:16>(v6856)
  t511 = extract<15:8>(v6856)
  t512 = extract<63:56>(v6881)
  t513 = extract<55:48>(v6881)
  t514 = extract<47:40>(v6881)
  t515 = extract<39:32>(v6881)
  t516 = extract<31:24>(v6881)
  t517 = extract<23:16>(v6881)
  t518 = extract<15:8>(v6881)
  t519 = extract<63:56>(v6840)
  t520 = extract<55:48>(v6840)
  t521 = extract<47:40>(v6840)
  t522 = extract<39:32>(v6840)
  t523 = extract<31:24>(v6685)
  t524 = extract<23:16>(v6685)
  t525 = extract<15:8>(v6685)
  t526 = extract<63:56>(v7125)
  t527 = extract<55:48>(v7125)
  t528 = extract<47:40>(v7125)
  t529 = extract<39:32>(v7125)
  t530 = extract<31:24>(v7125)
  t531 = extract<23:16>(v7125)
  t532 = extract<15:8>(v7125)
  t533 = extract<63:56>(v7160)
  t534 = extract<55:48>(v7160)
  t535 = extract<47:40>(v7160)
  t536 = extract<39:32>(v7160)
  t537 = extract<31:24>(v7160)
  t538 = extract<23:16>(v7160)
  t539 = extract<15:8>(v7160)
  t540 = extract<63:56>(v7434)
  t541 = extract<55:48>(v7434)
  t542 = extract<47:40>(v7434)
  t543 = extract<39:32>(v7434)
  t544 = extract<31:24>(v7434)
  t545 = extract<23:16>(v7434)
  t546 = extract<15:8>(v7434)
  t547 = extract<63:56>(v7447)
  t548 = extract<55:48>(v7447)
  t549 = extract<47:40>(v7447)
  t550 = extract<39:32>(v7447)
  t551 = extract<31:24>(v7447)
  t552 = extract<23:16>(v7447)
  t553 = extract<15:8>(v7447)
  t554 = extract<63:56>(v7460)
  t555 = extract<55:48>(v7460)
  t556 = extract<47:40>(v7460)
  t557 = extract<39:32>(v7460)
  t558 = extract<31:24>(v7460)
  t559 = extract<23:16>(v7460)
  t560 = extract<15:8>(v7460)
  t561 = extract<63:56>(v6996)
  t562 = extract<55:48>(v6996)
  t563 = extract<47:40>(v6996)
  t564 = extract<39:32>(v6996)
  t565 = extract<31:24>(v6996)
  t566 = extract<23:16>(v6996)
  t567 = extract<15:8>(v6996)
  t568 = extract<63:56>(v7097)
  t569 = extract<55:48>(v7097)
  t570 = extract<47:40>(v7097)
  t571 = extract<39:32>(v7097)
  t572 = extract<31:24>(v7097)
  t573 = extract<23:16>(v7097)
  t574 = extract<15:8>(v7097)
  t575 = extract<63:56>(v7495)
  t576 = extract<55:48>(v7495)
  t577 = extract<47:40>(v7495)
  t578 = extract<39:32>(v7495)
  t579 = extract<31:24>(v7495)
  t580 = extract<23:16>(v7495)
  t581 = extract<15:8>(v7495)
  t582 = extract<63:56>(v7348)
  t583 = extract<55:48>(v7348)
  t584 = extract<47:40>(v7348)
  t585 = extract<39:32>(v7348)
  t586 = extract<31:24>(v7348)
  t587 = extract<23:16>(v7348)
  t588 = extract<15:8>(v7348)
  t589 = extract<63:56>(v7634)
  t590 = extract<55:48>(v7634)
  t591 = extract<47:40>(v7634)
  t592 = extract<39:32>(v7634)
  t593 = extract<31:24>(v7634)
  t594 = extract<23:16>(v7634)
  t595 = extract<15:8>(v7634)
  t596 = extract<63:56>(v7747)
  t597 = extract<55:48>(v7747)
  t598 = extract<47:40>(v7747)
  t599 = extract<39:32>(v7747)
  t600 = extract<31:24>(v7747)
  t601 = extract<23:16>(v7747)
  t602 = extract<15:8>(v7747)
  t603 = ((((v6413 == 1) ? 0x1 : 0x0) & ((v6502 == 1) ? 0x1 : 0x0)) & ((v6341 == 1) ? 0x1 : 0x0))
  t604 = zext<?>(v7808)
  t605 = (v7809 & 0x1)
  t606 = extract<63:56>(v7896)
  t607 = extract<55:48>(v7896)
  t608 = extract<47:40>(v7896)
  t609 = extract<39:32>(v7896)
  t610 = extract<31:24>(v7896)
  t611 = extract<23:16>(v7896)
  t612 = extract<15:8>(v7896)
  t613 = extract<63:56>(v8204)
  t614 = extract<55:48>(v8204)
  t615 = extract<47:40>(v8204)
  t616 = extract<39:32>(v8204)
  t617 = extract<31:24>(v8204)
  t618 = extract<23:16>(v8204)
  t619 = extract<15:8>(v8204)
  t620 = extract<63:56>(v8235)
  t621 = extract<55:48>(v8235)
  t622 = extract<47:40>(v8235)
  t623 = extract<39:32>(v8235)
  t624 = extract<31:24>(v8235)
  t625 = extract<23:16>(v8235)
  t626 = extract<15:8>(v8235)
  t627 = extract<63:56>(v8409)
  t628 = extract<55:48>(v8409)
  t629 = extract<47:40>(v8409)
  t630 = extract<39:32>(v8409)
  t631 = extract<31:24>(v8409)
  t632 = extract<23:16>(v8409)
  t633 = extract<15:8>(v8409)
  t634 = extract<63:56>(v8413)
  t635 = extract<55:48>(v8413)
  t636 = extract<47:40>(v8413)
  t637 = extract<39:32>(v8413)
  t638 = extract<31:24>(v8413)
  t639 = extract<23:16>(v8413)
  t640 = extract<15:8>(v8413)
  t641 = extract<63:56>(v8433)
  t642 = extract<55:48>(v8433)
  t643 = extract<47:40>(v8433)
  t644 = extract<39:32>(v8433)
  t645 = extract<31:24>(v8433)
  t646 = extract<23:16>(v8433)
  t647 = extract<15:8>(v8433)
  t648 = extract<63:56>(v8429)
  t649 = extract<55:48>(v8429)
  t650 = extract<47:40>(v8429)
  t651 = extract<39:32>(v8429)
  t652 = extract<31:24>(v8429)
  t653 = extract<23:16>(v8429)
  t654 = extract<15:8>(v8429)
  t655 = extract<63:56>(v8387)
  t656 = extract<55:48>(v8387)
  t657 = extract<47:40>(v8387)
  t658 = extract<39:32>(v8387)
  t659 = extract<31:24>(v8387)
  t660 = extract<23:16>(v8387)
  t661 = extract<15:8>(v8387)
  t662 = extract<63:56>(v8443)
  t663 = extract<55:48>(v8443)
  t664 = extract<47:40>(v8443)
  t665 = extract<39:32>(v8443)
  t666 = extract<31:24>(v8443)
  t667 = extract<23:16>(v8443)
  t668 = extract<15:8>(v8443)
  t669 = extract<63:56>(v8421)
  t670 = extract<55:48>(v8421)
  t671 = extract<47:40>(v8421)
  t672 = extract<39:32>(v8421)
  t673 = extract<31:24>(v8421)
  t674 = extract<23:16>(v8421)
  t675 = extract<15:8>(v8421)
  t676 = extract<63:56>(v8415)
  t677 = extract<55:48>(v8415)
  t678 = extract<47:40>(v8415)
  t679 = extract<39:32>(v8415)
  t680 = extract<31:24>(v8415)
  t681 = extract<23:16>(v8415)
  t682 = extract<15:8>(v8415)
  t683 = extract<63:56>(v8393)
  t684 = extract<55:48>(v8393)
  t685 = extract<47:40>(v8393)
  t686 = extract<39:32>(v8393)
  t687 = extract<31:24>(v8393)
  t688 = extract<23:16>(v8393)
  t689 = extract<15:8>(v8393)
  t690 = (v8715 - v8730)
  t691 = extract<31:0>(v8741)
  t692 = -(v8771)
  t693 = extract<7:0>(v8844)
  t694 = (0x2 * extract<7:0>(v8844))
  t695 = (0x3 * extract<7:0>(v8844))
  t696 = (0x4 * extract<7:0>(v8844))
  t697 = (0x5 * extract<7:0>(v8844))
  t698 = (0x6 * extract<7:0>(v8844))
  t699 = (0x7 * extract<7:0>(v8844))
  t700 = (0x8 * extract<7:0>(v8844))
  t701 = (0x9 * extract<7:0>(v8844))
  t702 = (0xa * extract<7:0>(v8844))
  t703 = (0xb * extract<7:0>(v8844))
  t704 = (0xc * extract<7:0>(v8844))
  t705 = (0xd * extract<7:0>(v8844))
  t706 = (0xe * extract<7:0>(v8844))
  t707 = (0xf * extract<7:0>(v8844))
  t708 = (0x10 * extract<7:0>(v8844))
  t709 = (0x11 * extract<7:0>(v8844))
  t710 = (0x12 * extract<7:0>(v8844))
  t711 = (0x13 * extract<7:0>(v8844))
  t712 = (0x14 * extract<7:0>(v8844))
  t713 = (0x15 * extract<7:0>(v8844))
  t714 = (0x16 * extract<7:0>(v8844))
  t715 = (0x17 * extract<7:0>(v8844))
  t716 = (0x18 * extract<7:0>(v8844))
  t717 = (0x19 * extract<7:0>(v8844))
  t718 = (0x1a * extract<7:0>(v8844))
  t719 = (0x1b * extract<7:0>(v8844))
  t720 = (0x1c * extract<7:0>(v8844))
  t721 = (0x1d * extract<7:0>(v8844))
  t722 = (0x1e * extract<7:0>(v8844))
  t723 = (0x1f * extract<7:0>(v8844))
  t724 = (0x20 * extract<7:0>(v8844))
  t725 = (0x21 * extract<7:0>(v8844))
  t726 = (0x22 * extract<7:0>(v8844))
  t727 = (0x23 * extract<7:0>(v8844))
  t728 = (0x24 * extract<7:0>(v8844))
  t729 = (0x25 * extract<7:0>(v8844))
  t730 = (0x26 * extract<7:0>(v8844))
  t731 = (0x27 * extract<7:0>(v8844))
  t732 = (0x28 * extract<7:0>(v8844))
  t733 = (0x29 * extract<7:0>(v8844))
  t734 = (0x2a * extract<7:0>(v8844))
  t735 = (0x2b * extract<7:0>(v8844))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a50bc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816fad54: mov rbp, rsp
    rbp = v2783;

    // 0x1816fad5e: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1816fad66: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1816fad95: mov r15, rcx
    r15 = v2852;

    // 0x1816fadaa: mov rsi, rdi
    rsi = v2805;

    // 0x1816fadad: mov r9, rdi
    r9 = v2805;

    // 0x1816fadc8: mov r8, r9
    r8 = v2889;

    // 0x1816fadf1: mov rcx, r9
    rcx = v2889;

    // 0x1816fae15: mov rdx, r9
    rdx = v2889;

    // 0x1816fae18: mov r11, r9
    r11 = v2889;

    // 0x1816fae22: mov rcx, rdx
    rcx = v3061;

    // 0x1816fae29: mov r8, rdx
    r8 = v3061;

    // 0x1816fae40: mov rax, r8
    rax = v3099;

    // 0x1816fae54: mov rcx, r9
    rcx = v3117;

    // 0x1816fae5b: mov r10, r9
    r10 = v3117;

    // 0x1816fae62: mov rdx, rsi
    rdx = v3090;

    // 0x1816fae86: mov r10, rcx
    r10 = v3180;

    // 0x1816faea1: mov r8, r11
    r8 = v3052;

    // 0x1816faeab: mov rcx, r8
    rcx = v3222;

    // 0x1816faeb2: mov r9, r8
    r9 = v3222;

    // 0x1816faef1: mov r9, r11
    r9 = v3052;

    // 0x1816faefb: mov rcx, r9
    rcx = v3327;

    // 0x1816faf02: mov r10, r9
    r10 = v3327;

    // 0x1816faf3f: mov rdi, r11
    rdi = v3416;

    // 0x1816faf49: add rdi, rdx
    rdi = v3148;

    // 0x1816faf4c: imul rdi, r15
    rdi = v3432;

    // 0x1816faf7a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1816faf8c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1816fafa8: mov r9, r10
    r9 = v3536;

    // 0x1816fafab: xor r9, rsi
    r9 = v3538;

    // 0x1816fafb2: mov rcx, r9
    rcx = v3549;

    // 0x1816fafb9: mov rax, r9
    rax = v3549;

    // 0x1816fafc0: shr rax, cl
    rax = v3564;

    // 0x1816fafe1: mov r9, r10
    r9 = v3536;

    // 0x1816fafe4: mov r13, r10
    r13 = v3536;

    // 0x1816fafe7: xor r9, rsi
    r9 = v3599;

    // 0x1816fafee: mov rcx, r9
    rcx = v3612;

    // 0x1816faff5: mov r15, r9
    r15 = v3612;

    // 0x1816fb006: mov r10, rdx
    r10 = v3494;

    // 0x1816fb02d: mov r15, r13
    r15 = v3603;

    // 0x1816fb030: mov rdx, r13
    rdx = v3603;

    // 0x1816fb03a: xor r15, r9
    r15 = v3688;

    // 0x1816fb041: mov rcx, r15
    rcx = v3712;

    // 0x1816fb048: mov r13, r15
    r13 = v3712;

    // 0x1816fb07e: xor rdx, rsi
    rdx = v3789;

    // 0x1816fb085: mov rcx, rdx
    rcx = v3798;

    // 0x1816fb08c: mov r13, rdx
    r13 = v3798;

    // 0x1816fb0c4: imul rcx, r12
    rcx = v3580;

    // 0x1816fb0de: mov r13, qword ptr [rbp - 0x18]
    r13 = v3461;

    // 0x1816fb0e2: imul rcx, r13
    rcx = v3919;

    // 0x1816fb11c: imul rcx, r9
    rcx = v3984;

    // 0x1816fb120: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1816fb127: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1816fb132: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816fb13b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816fb144: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1816fb150: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1816fb159: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1816fb168: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1816fb177: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1816fb186: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1816fb195: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1816fb1a4: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1816fb1b3: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1816fb1fe: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1816fb251: imul rcx, r9
    rcx = v4251;

    // 0x1816fb25a: imul rdi, r9
    rdi = v4278;

    // 0x1816fb25e: mov r15, r9
    r15 = v3972;

    // 0x1816fb292: imul r8, r9
    r8 = v4341;

    // 0x1816fb2b9: imul r9, r15
    r9 = v4385;

    // 0x1816fb305: imul rsi, r15
    rsi = v4476;

    // 0x1816fb36f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3494;

    // 0x1816fb38f: imul rax, rcx
    rax = v4618;

    // 0x1816fb3b9: imul rsi, r15
    rsi = v4668;

    // 0x1816fb3d5: mov r13, r14
    r13 = v2807;

    // 0x1816fb3eb: mov rdx, rcx
    rdx = v4730;

    // 0x1816fb40c: mov r11, qword ptr [rbp - 0x60]
    r11 = v4050;

    // 0x1816fb410: mov rdi, r11
    rdi = v4779;

    // 0x1816fb413: xor rdi, rsi
    rdi = t1;

    // 0x1816fb416: imul rdi, rsi
    rdi = t2;

    // 0x1816fb41a: mov rcx, rdi
    rcx = v4790;

    // 0x1816fb41d: shr rcx, 0x3c
    rcx = t3;

    // 0x1816fb421: mov rax, rdi
    rax = v4790;

    // 0x1816fb424: shr rax, 0x20
    rax = t4;

    // 0x1816fb428: shr rax, cl
    rax = t5;

    // 0x1816fb42b: xor rax, rdi
    rax = t6;

    // 0x1816fb438: mov r9, r11
    r9 = v4779;

    // 0x1816fb43b: xor r9, r8
    r9 = t7;

    // 0x1816fb43e: imul r9, r8
    r9 = t8;

    // 0x1816fb442: mov rcx, r9
    rcx = v4837;

    // 0x1816fb445: shr rcx, 0x3c
    rcx = t9;

    // 0x1816fb449: mov rdi, r9
    rdi = v4837;

    // 0x1816fb44c: shr rdi, 0x20
    rdi = t10;

    // 0x1816fb450: shr rdi, cl
    rdi = t11;

    // 0x1816fb453: imul rax, rsi
    rax = t12;

    // 0x1816fb457: xor rdi, r9
    rdi = t13;

    // 0x1816fb45a: imul rdi, r8
    rdi = t14;

    // 0x1816fb45e: xor rdi, rax
    rdi = t15;

    // 0x1816fb46b: mov r9, r11
    r9 = v4779;

    // 0x1816fb46e: mov r10, r11
    r10 = v4779;

    // 0x1816fb471: xor r9, r8
    r9 = t16;

    // 0x1816fb474: imul r9, r8
    r9 = t17;

    // 0x1816fb478: mov rcx, r9
    rcx = v4901;

    // 0x1816fb47b: shr rcx, 0x3c
    rcx = t18;

    // 0x1816fb47f: mov r11, r9
    r11 = v4901;

    // 0x1816fb482: shr r11, 0x20
    r11 = t19;

    // 0x1816fb486: shr r11, cl
    r11 = t20;

    // 0x1816fb493: add rsi, rdi
    rsi = t21;

    // 0x1816fb496: xor r11, r9
    r11 = t22;

    // 0x1816fb499: imul r11, r8
    r11 = t23;

    // 0x1816fb49d: xor r11, rax
    r11 = t24;

    // 0x1816fb4aa: xor rdi, r11
    rdi = t25;

    // 0x1816fb4b7: mov r9, r10
    r9 = v4892;

    // 0x1816fb4ba: xor r9, r8
    r9 = t26;

    // 0x1816fb4bd: imul r9, r8
    r9 = t27;

    // 0x1816fb4c1: mov rcx, r9
    rcx = v4978;

    // 0x1816fb4c4: shr rcx, 0x3c
    rcx = t28;

    // 0x1816fb4c8: mov r11, r9
    r11 = v4978;

    // 0x1816fb4cb: shr r11, 0x20
    r11 = t29;

    // 0x1816fb4cf: shr r11, cl
    r11 = t30;

    // 0x1816fb4d2: xor r11, r9
    r11 = t31;

    // 0x1816fb4d5: imul r11, r8
    r11 = t32;

    // 0x1816fb4d9: xor r11, rax
    r11 = t33;

    // 0x1816fb4e6: xor rcx, r11
    rcx = t34;

    // 0x1816fb4e9: mov r8, qword ptr [rbp - 0x50]
    r8 = v4570;

    // 0x1816fb4f4: imul rbx, r15
    rbx = v4769;

    // 0x1816fb516: or rcx, rdi
    rcx = t35;

    // 0x1816fb519: sete r8b
    r8 = t36;

    // 0x1816fb527: mov r9, r10
    r9 = v4892;

    // 0x1816fb52a: xor r9, rdi
    r9 = t37;

    // 0x1816fb52d: imul r9, rdi
    r9 = t38;

    // 0x1816fb531: mov rcx, r9
    rcx = v5123;

    // 0x1816fb534: shr rcx, 0x3c
    rcx = t39;

    // 0x1816fb538: mov r11, r9
    r11 = v5123;

    // 0x1816fb53b: shr r11, 0x20
    r11 = t40;

    // 0x1816fb53f: shr r11, cl
    r11 = t41;

    // 0x1816fb542: xor r11, r9
    r11 = t42;

    // 0x1816fb545: imul r11, rdi
    r11 = t43;

    // 0x1816fb549: xor r11, rax
    r11 = t44;

    // 0x1816fb55c: sete r15b
    r15 = t45;

    // 0x1816fb560: and r15d, r8d
    r15 = t46;

    // 0x1816fb563: imul r15, rsi
    r15 = t47;

    // 0x1816fb571: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3523;

    // 0x1816fb578: mov rax, rdx
    rax = v5203;

    // 0x1816fb57b: xor rax, rsi
    rax = v5201;

    // 0x1816fb582: mov rcx, rax
    rcx = v5214;

    // 0x1816fb589: mov r8, rax
    r8 = v5214;

    // 0x1816fb5a0: mov r11, rdx
    r11 = v5203;

    // 0x1816fb5a3: mov rax, rdx
    rax = v5203;

    // 0x1816fb5a6: xor r11, rdi
    r11 = v5250;

    // 0x1816fb5ad: mov rcx, r11
    rcx = v5263;

    // 0x1816fb5b4: mov rdx, r11
    rdx = v5263;

    // 0x1816fb5ee: mov r11, rax
    r11 = v5254;

    // 0x1816fb5f1: xor r11, rdi
    r11 = v5339;

    // 0x1816fb5f8: mov rcx, r11
    rcx = v5350;

    // 0x1816fb5ff: mov r8, r11
    r8 = v5350;

    // 0x1816fb61d: xor rax, rdi
    rax = v5397;

    // 0x1816fb624: mov rcx, rax
    rcx = v5406;

    // 0x1816fb62b: mov r11, rax
    r11 = v5406;

    // 0x1816fb66b: mov rax, qword ptr [rbp - 0x38]
    rax = v2852;

    // 0x1816fb671: mov rsi, rcx
    rsi = v5507;

    // 0x1816fb67b: mov r9, qword ptr [rbp - 0x68]
    r9 = v3398;

    // 0x1816fb690: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3052;

    // 0x1816fb69e: mov rcx, rdx
    rcx = v5558;

    // 0x1816fb6a5: mov rdi, rdx
    rdi = v5558;

    // 0x1816fb6cb: mov rbx, r11
    rbx = v5616;

    // 0x1816fb6ce: sub rbx, r15
    rbx = t48;

    // 0x1816fb6d1: imul rbx, rsi
    rbx = v5620;

    // 0x1816fb6d5: mov rax, qword ptr [rbp - 0xe8]
    rax = v3998;

    // 0x1816fb6dc: add rax, r15
    rax = t49;

    // 0x1816fb6e3: add r15, rbx
    r15 = t50;

    // 0x1816fb6e6: mov rax, rdi
    rax = v5598;

    // 0x1816fb6e9: sub rax, r15
    rax = t51;

    // 0x1816fb6f6: mov r10, qword ptr [rbp - 0x88]
    r10 = v4089;

    // 0x1816fb6fd: mov rsi, r10
    rsi = v5673;

    // 0x1816fb700: xor rsi, rdx
    rsi = t52;

    // 0x1816fb703: imul rsi, rdx
    rsi = t53;

    // 0x1816fb707: mov rcx, rsi
    rcx = v5684;

    // 0x1816fb70a: shr rcx, 0x3c
    rcx = t54;

    // 0x1816fb70e: mov r8, rsi
    r8 = v5684;

    // 0x1816fb711: shr r8, 0x20
    r8 = t55;

    // 0x1816fb715: shr r8, cl
    r8 = t56;

    // 0x1816fb722: add r12, rax
    r12 = t57;

    // 0x1816fb725: xor r8, rsi
    r8 = t58;

    // 0x1816fb728: imul r8, rdx
    r8 = t59;

    // 0x1816fb736: mov rsi, r10
    rsi = v5673;

    // 0x1816fb739: xor rsi, rdx
    rsi = t60;

    // 0x1816fb73c: imul rsi, rdx
    rsi = t61;

    // 0x1816fb740: mov rcx, rsi
    rcx = v5745;

    // 0x1816fb743: shr rcx, 0x3c
    rcx = t62;

    // 0x1816fb747: mov rax, rsi
    rax = v5745;

    // 0x1816fb74a: shr rax, 0x20
    rax = t63;

    // 0x1816fb74e: shr rax, cl
    rax = t64;

    // 0x1816fb751: xor rax, rsi
    rax = t65;

    // 0x1816fb754: imul rax, rdx
    rax = t66;

    // 0x1816fb758: xor r8, rax
    r8 = t67;

    // 0x1816fb765: xor rsi, r8
    rsi = t68;

    // 0x1816fb772: mov rdi, r10
    rdi = v5673;

    // 0x1816fb775: xor rdi, rdx
    rdi = t69;

    // 0x1816fb778: imul rdi, rdx
    rdi = t70;

    // 0x1816fb77c: mov rcx, rdi
    rcx = v5812;

    // 0x1816fb77f: shr rcx, 0x3c
    rcx = t71;

    // 0x1816fb783: mov r14, rdi
    r14 = v5812;

    // 0x1816fb786: shr r14, 0x20
    r14 = t72;

    // 0x1816fb78a: shr r14, cl
    r14 = t73;

    // 0x1816fb78d: xor r14, rdi
    r14 = t74;

    // 0x1816fb790: imul r14, rdx
    r14 = t75;

    // 0x1816fb794: xor r14, rax
    r14 = t76;

    // 0x1816fb7a1: xor r8, r14
    r8 = t77;

    // 0x1816fb7ae: xor r10, rdx
    r10 = t78;

    // 0x1816fb7b1: imul r10, rdx
    r10 = t79;

    // 0x1816fb7b5: mov rcx, r10
    rcx = v5877;

    // 0x1816fb7b8: shr rcx, 0x3c
    rcx = t80;

    // 0x1816fb7bc: mov rdi, r10
    rdi = v5877;

    // 0x1816fb7bf: shr rdi, 0x20
    rdi = t81;

    // 0x1816fb7c3: shr rdi, cl
    rdi = t82;

    // 0x1816fb7c6: or r8, rsi
    r8 = t83;

    // 0x1816fb7c9: xor rdi, r10
    rdi = t84;

    // 0x1816fb7cc: imul rdi, rdx
    rdi = t85;

    // 0x1816fb7d0: xor rdi, rax
    rdi = t86;

    // 0x1816fb7dd: xor rax, rdi
    rax = t87;

    // 0x1816fb7eb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3461;

    // 0x1816fb7f5: add r15, r12
    r15 = v5653;

    // 0x1816fb7f8: sub r11, r15
    r11 = t88;

    // 0x1816fb7fb: imul r11, rcx
    r11 = v5985;

    // 0x1816fb801: or rax, r8
    rax = t89;

    // 0x1816fb804: setne cl
    rcx = t90;

    // 0x1816fb807: and ecx, dword ptr [rbp - 8]
    rcx = t91;

    // 0x1816fb80a: mov rax, rdx
    rax = v5957;

    // 0x1816fb810: and eax, ecx
    rax = t92;

    // 0x1816fb812: mov rsi, rax
    rsi = v6031;

    // 0x1816fb823: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3603;

    // 0x1816fb82a: xor rdx, rax
    rdx = v6051;

    // 0x1816fb831: mov rcx, rdx
    rcx = v6062;

    // 0x1816fb838: mov rdi, rdx
    rdi = v6062;

    // 0x1816fb854: mov rax, rdi
    rax = v6102;

    // 0x1816fb857: sub rax, r15
    rax = t93;

    // 0x1816fb85a: sub rax, r11
    rax = t94;

    // 0x1816fb867: add r9, rax
    r9 = t95;

    // 0x1816fb86a: imul r9, rsi
    r9 = t96;

    // 0x1816fb86e: lea rax, [r11 + r9]
    rax = t97;

    // 0x1816fb879: add rax, r15
    rax = t98;

    // 0x1816fb886: sub r10, rax
    r10 = t99;

    // 0x1816fb893: mov r12, qword ptr [rbp - 0x40]
    r12 = v4011;

    // 0x1816fb897: mov rsi, r12
    rsi = v6185;

    // 0x1816fb89a: xor rsi, r14
    rsi = t100;

    // 0x1816fb89d: imul rsi, r14
    rsi = t101;

    // 0x1816fb8a1: mov rcx, rsi
    rcx = v6196;

    // 0x1816fb8a4: shr rcx, 0x3c
    rcx = t102;

    // 0x1816fb8a8: mov rdi, rsi
    rdi = v6196;

    // 0x1816fb8ab: shr rdi, 0x20
    rdi = t103;

    // 0x1816fb8af: shr rdi, cl
    rdi = t104;

    // 0x1816fb8bc: mov rdx, r12
    rdx = v6185;

    // 0x1816fb8bf: xor rdx, r8
    rdx = t105;

    // 0x1816fb8c2: imul rdx, r8
    rdx = t106;

    // 0x1816fb8c6: mov rcx, rdx
    rcx = v6236;

    // 0x1816fb8c9: shr rcx, 0x3c
    rcx = t107;

    // 0x1816fb8cd: mov rax, rdx
    rax = v6236;

    // 0x1816fb8d0: shr rax, 0x20
    rax = t108;

    // 0x1816fb8d4: shr rax, cl
    rax = t109;

    // 0x1816fb8d7: xor rdi, rsi
    rdi = t110;

    // 0x1816fb8da: imul rdi, r14
    rdi = t111;

    // 0x1816fb8de: xor rax, rdx
    rax = t112;

    // 0x1816fb8e1: imul rax, r8
    rax = t113;

    // 0x1816fb8e5: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4296;

    // 0x1816fb900: imul r10, rcx
    r10 = v6175;

    // 0x1816fb904: xor rax, rdi
    rax = t114;

    // 0x1816fb922: mov rdx, r12
    rdx = v6185;

    // 0x1816fb925: xor rdx, rax
    rdx = t115;

    // 0x1816fb928: imul rdx, rax
    rdx = t116;

    // 0x1816fb92c: mov rcx, rdx
    rcx = v6358;

    // 0x1816fb92f: shr rcx, 0x3c
    rcx = t117;

    // 0x1816fb933: mov rsi, rdx
    rsi = v6358;

    // 0x1816fb936: shr rsi, 0x20
    rsi = t118;

    // 0x1816fb93a: shr rsi, cl
    rsi = t119;

    // 0x1816fb93d: xor rsi, rdx
    rsi = t120;

    // 0x1816fb940: imul rsi, rax
    rsi = t121;

    // 0x1816fb944: xor rsi, rdi
    rsi = t122;

    // 0x1816fb962: mov rdx, r12
    rdx = v6185;

    // 0x1816fb965: xor rdx, rax
    rdx = t123;

    // 0x1816fb968: imul rdx, rax
    rdx = t124;

    // 0x1816fb96c: mov rcx, rdx
    rcx = v6430;

    // 0x1816fb96f: shr rcx, 0x3c
    rcx = t125;

    // 0x1816fb973: mov rsi, rdx
    rsi = v6430;

    // 0x1816fb976: shr rsi, 0x20
    rsi = t126;

    // 0x1816fb97a: shr rsi, cl
    rsi = t127;

    // 0x1816fb987: mov r13, qword ptr [rbp - 0x80]
    r13 = v4707;

    // 0x1816fb98b: mov r14, qword ptr [rbp - 0x78]
    r14 = v5077;

    // 0x1816fb993: xor rsi, rdx
    rsi = t128;

    // 0x1816fb996: imul rsi, rax
    rsi = t129;

    // 0x1816fb99a: xor rsi, rdi
    rsi = t130;

    // 0x1816fb9aa: sete r14b
    r14 = t131;

    // 0x1816fb9bc: mov rdx, r12
    rdx = v6185;

    // 0x1816fb9bf: xor rdx, rax
    rdx = t132;

    // 0x1816fb9c2: imul rdx, rax
    rdx = t133;

    // 0x1816fb9c6: mov rcx, rdx
    rcx = v6521;

    // 0x1816fb9c9: shr rcx, 0x3c
    rcx = t134;

    // 0x1816fb9cd: mov rsi, rdx
    rsi = v6521;

    // 0x1816fb9d0: shr rsi, 0x20
    rsi = t135;

    // 0x1816fb9d4: shr rsi, cl
    rsi = t136;

    // 0x1816fb9d7: xor rsi, rdx
    rsi = t137;

    // 0x1816fb9da: imul rsi, rax
    rsi = t138;

    // 0x1816fb9de: xor rsi, rdi
    rsi = t139;

    // 0x1816fb9e5: mov rax, rsi
    rax = v6561;

    // 0x1816fb9e8: sub rax, r15
    rax = t140;

    // 0x1816fb9eb: sub rax, r11
    rax = t141;

    // 0x1816fb9ee: sub rax, r9
    rax = t142;

    // 0x1816fb9f1: sub rax, r10
    rax = t143;

    // 0x1816fb9fe: add rcx, rax
    rcx = t144;

    // 0x1816fba01: add rbx, qword ptr [rbp - 0x58]
    rbx = t145;

    // 0x1816fba05: add rbx, qword ptr [rbp - 0x70]
    rbx = v6623;

    // 0x1816fba09: add rbx, qword ptr [rbp - 0xf8]
    rbx = t146;

    // 0x1816fba10: add rbx, r10
    rbx = t147;

    // 0x1816fba1d: add rdx, rbx
    rdx = t148;

    // 0x1816fba20: mov al, byte ptr [rbp - 8]
    rax = t149;

    // 0x1816fba23: and al, byte ptr [rbp - 0xc]
    rax = t150;

    // 0x1816fba26: and al, r14b
    rax = t151;

    // 0x1816fba29: movzx eax, al
    rax = t152;

    // 0x1816fba2c: and eax, r8d
    rax = t153;

    // 0x1816fba2f: imul rcx, rax
    rcx = t154;

    // 0x1816fba33: mov rdi, rax
    rdi = v6686;

    // 0x1816fba36: add rdx, rcx
    rdx = t155;

    // 0x1816fba3d: mov rax, qword ptr [rbp - 0x20]
    rax = v4024;

    // 0x1816fba41: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3494;

    // 0x1816fba45: sub rax, rcx
    rax = t156;

    // 0x1816fba48: sub rax, qword ptr [rbp - 0x110]
    rax = t157;

    // 0x1816fba59: add rdx, rax
    rdx = t158;

    // 0x1816fba67: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4728;

    // 0x1816fba87: mov rax, qword ptr [rbp - 0x50]
    rax = v4570;

    // 0x1816fba8e: or r11, rdi
    r11 = v6697;

    // 0x1816fba91: mov r10, rdi
    r10 = v6697;

    // 0x1816fba94: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4050;

    // 0x1816fba98: sub rcx, rax
    rcx = t159;

    // 0x1816fba9b: imul rcx, r11
    rcx = t160;

    // 0x1816fba9f: add rcx, rax
    rcx = t161;

    // 0x1816fbaa6: mov r15, qword ptr [rbp - 0x18]
    r15 = v6031;

    // 0x1816fbaaa: mov rax, r15
    rax = v6875;

    // 0x1816fbaad: mov r9, qword ptr [rbp - 0x38]
    r9 = v5959;

    // 0x1816fbab1: or rax, r9
    rax = t162;

    // 0x1816fbab8: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4063;

    // 0x1816fbabf: imul rax, rdx
    rax = t163;

    // 0x1816fbacd: imul rsi, rax
    rsi = t164;

    // 0x1816fbadb: imul rdi, rax
    rdi = t165;

    // 0x1816fbadf: add rsi, rdx
    rsi = t166;

    // 0x1816fbae2: mov r8, qword ptr [rbp - 0xd8]
    r8 = t167;

    // 0x1816fbae9: sub r8, rdx
    r8 = t168;

    // 0x1816fbaf6: imul rax, rdx
    rax = t169;

    // 0x1816fbafa: add r8, rdi
    r8 = t170;

    // 0x1816fbafd: add rax, rdi
    rax = t171;

    // 0x1816fbb00: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6309;

    // 0x1816fbb04: imul r8, rbx
    r8 = v6941;

    // 0x1816fbb08: add rsi, r8
    rsi = t172;

    // 0x1816fbb0b: sub rax, r8
    rax = t173;

    // 0x1816fbb0e: imul rax, r10
    rax = t174;

    // 0x1816fbb12: mov rcx, r10
    rcx = v6840;

    // 0x1816fbb19: add rax, rsi
    rax = t175;

    // 0x1816fbb26: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4219;

    // 0x1816fbb31: mov r10, qword ptr [rbp - 0x130]
    r10 = v4076;

    // 0x1816fbb38: sub rdi, r10
    rdi = t176;

    // 0x1816fbb3b: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5507;

    // 0x1816fbb42: imul rdi, r13
    rdi = v7014;

    // 0x1816fbb46: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5058;

    // 0x1816fbb4d: mov rsi, r12
    rsi = v7028;

    // 0x1816fbb50: sub rsi, r10
    rsi = t177;

    // 0x1816fbb53: sub rsi, rdi
    rsi = t178;

    // 0x1816fbb56: mov r14, qword ptr [rbp - 0x68]
    r14 = v5529;

    // 0x1816fbb5e: add rsi, rdi
    rsi = v7024;

    // 0x1816fbb61: or rbx, r9
    rbx = v6957;

    // 0x1816fbb64: or rbx, rcx
    rbx = t179;

    // 0x1816fbb67: or rbx, r15
    rbx = t180;

    // 0x1816fbb6a: lea rdi, [rsi + r10]
    rdi = t181;

    // 0x1816fbb6e: neg rsi
    rsi = t182;

    // 0x1816fbb71: imul rsi, rbx
    rsi = t183;

    // 0x1816fbb75: add rsi, rdi
    rsi = t184;

    // 0x1816fbb78: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6740;

    // 0x1816fbb7c: imul rdi, r11
    rdi = t185;

    // 0x1816fbb80: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4102;

    // 0x1816fbb87: sub rcx, r10
    rcx = t186;

    // 0x1816fbb8a: imul rcx, r11
    rcx = t187;

    // 0x1816fbb8e: add rcx, r10
    rcx = t188;

    // 0x1816fbba6: mov r10, rdx
    r10 = v7146;

    // 0x1816fbba9: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3603;

    // 0x1816fbbbb: add rdi, rdx
    rdi = t189;

    // 0x1816fbbc2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4115;

    // 0x1816fbbc9: sub r12, rcx
    r12 = t190;

    // 0x1816fbbcc: or r14, r13
    r14 = v7022;

    // 0x1816fbbcf: imul r12, r14
    r12 = v7181;

    // 0x1816fbbd3: sub rdx, rcx
    rdx = t191;

    // 0x1816fbbe0: imul rdi, rcx
    rdi = t192;

    // 0x1816fbbe4: lea r8, [rcx + r12]
    r8 = t193;

    // 0x1816fbbe8: sub r10, r8
    r10 = t194;

    // 0x1816fbbeb: imul r10, r9
    r10 = v7216;

    // 0x1816fbbef: sub rdx, r10
    rdx = t195;

    // 0x1816fbbf2: sub rdx, r12
    rdx = t196;

    // 0x1816fbbf5: add r12, r10
    r12 = t197;

    // 0x1816fbbf8: sub rdi, r12
    rdi = t198;

    // 0x1816fbbfb: sub r11, r8
    r11 = t194;

    // 0x1816fbbfe: sub r11, r10
    r11 = t199;

    // 0x1816fbc01: add r10, r8
    r10 = t200;

    // 0x1816fbc04: imul r11, qword ptr [rbp - 0x18]
    r11 = t201;

    // 0x1816fbc09: sub rdx, r11
    rdx = t202;

    // 0x1816fbc0c: sub rdi, r11
    rdi = t203;

    // 0x1816fbc0f: add r10, r11
    r10 = t204;

    // 0x1816fbc12: mov r9, qword ptr [rbp - 0x28]
    r9 = v6309;

    // 0x1816fbc16: imul rdx, r9
    rdx = v7288;

    // 0x1816fbc1a: sub rdi, rdx
    rdi = t205;

    // 0x1816fbc1d: add r10, rdx
    r10 = t206;

    // 0x1816fbc20: mov r13, qword ptr [rbp - 0x70]
    r13 = v6840;

    // 0x1816fbc24: imul rdi, r13
    rdi = t207;

    // 0x1816fbc28: add r10, rdi
    r10 = t208;

    // 0x1816fbc2b: mov rcx, r10
    rcx = v7340;

    // 0x1816fbc3f: mov r8, qword ptr [rbp - 0x150]
    r8 = v4128;

    // 0x1816fbc46: sub r8, r11
    r8 = t209;

    // 0x1816fbc53: add rdi, r8
    rdi = t210;

    // 0x1816fbc6e: mov r15, qword ptr [rbp - 0x188]
    r15 = v3376;

    // 0x1816fbc8d: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1816fbc94: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6699;

    // 0x1816fbc9c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7160;

    // 0x1816fbca5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6856;

    // 0x1816fbcbe: mov rax, qword ptr [rbp - 0x98]
    rax = v7125;

    // 0x1816fbcd5: setne al
    rax = t211;

    // 0x1816fbce3: mov r15, qword ptr [rbp - 0x50]
    r15 = v6881;

    // 0x1816fbce7: mov rdx, r15
    rdx = v7539;

    // 0x1816fbcea: or rdx, rax
    rdx = v7541;

    // 0x1816fbced: mov rsi, rdx
    rsi = v7543;

    // 0x1816fbcf0: imul rsi, rdi
    rsi = t212;

    // 0x1816fbcf4: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4418;

    // 0x1816fbcfe: sub rcx, rsi
    rcx = t213;

    // 0x1816fbd0b: add r8, rcx
    r8 = t214;

    // 0x1816fbd0e: sub rdi, rsi
    rdi = t215;

    // 0x1816fbd11: add rsi, r11
    rsi = t216;

    // 0x1816fbd14: imul r8, r9
    r8 = v7576;

    // 0x1816fbd18: sub rdi, r8
    rdi = t217;

    // 0x1816fbd1b: add rsi, r8
    rsi = t218;

    // 0x1816fbd28: add r8, rsi
    r8 = t219;

    // 0x1816fbd2b: imul rdi, r13
    rdi = t220;

    // 0x1816fbd2f: add r8, rdi
    r8 = t221;

    // 0x1816fbd3a: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4141;

    // 0x1816fbd41: mov r8, qword ptr [rbp - 0x118]
    r8 = v4730;

    // 0x1816fbd48: sub rdi, r8
    rdi = t222;

    // 0x1816fbd55: add rsi, rdi
    rsi = t223;

    // 0x1816fbd58: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4490;

    // 0x1816fbd62: imul rdx, rsi
    rdx = t224;

    // 0x1816fbd66: sub rcx, rdx
    rcx = t225;

    // 0x1816fbd73: add rdi, rcx
    rdi = t226;

    // 0x1816fbd76: sub rsi, rdx
    rsi = t227;

    // 0x1816fbd79: add rdx, qword ptr [rbp - 0xc0]
    rdx = t228;

    // 0x1816fbd80: imul rdi, r9
    rdi = v7699;

    // 0x1816fbd84: sub rsi, rdi
    rsi = t229;

    // 0x1816fbd87: add rdx, rdi
    rdx = t230;

    // 0x1816fbd8a: imul rsi, r13
    rsi = t231;

    // 0x1816fbd8e: add rdx, rsi
    rdx = t232;

    // 0x1816fbda3: mov r11, qword ptr [rbp - 0x160]
    r11 = v4167;

    // 0x1816fbdaa: sub r11, rsi
    r11 = v7770;

    // 0x1816fbdb2: mov r8, qword ptr [rbp - 0x168]
    r8 = v4154;

    // 0x1816fbdb9: sbb r8, rdi
    r8 = v7782;

    // 0x1816fbdbc: mov cl, byte ptr [rbp - 8]
    rcx = t233;

    // 0x1816fbdbf: and cl, byte ptr [rbp - 0x78]
    rcx = t234;

    // 0x1816fbdc2: and cl, byte ptr [rbp - 0xc]
    rcx = t235;

    // 0x1816fbdc5: movzx edx, cl
    rdx = t236;

    // 0x1816fbdc8: and edx, dword ptr [rbp - 0xa8]
    rdx = t237;

    // 0x1816fbdce: or rdx, qword ptr [rbp - 0x48]
    rdx = v7813;

    // 0x1816fbdda: add r11, rsi
    r11 = v7768;

    // 0x1816fbdf0: or rbx, rax
    rbx = v7076;

    // 0x1816fbdf3: mov rax, qword ptr [rbp - 0xf0]
    rax = v3052;

    // 0x1816fbdfa: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3523;

    // 0x1816fbe04: imul rbx, rsi
    rbx = t238;

    // 0x1816fbe08: add rbx, rax
    rbx = t239;

    // 0x1816fbe15: mov r8, qword ptr [rbp - 0x178]
    r8 = v4193;

    // 0x1816fbe1c: sub r8, rax
    r8 = v7908;

    // 0x1816fbe24: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4180;

    // 0x1816fbe2b: sbb rdi, rsi
    rdi = v7920;

    // 0x1816fbe3e: add r8, rax
    r8 = v7906;

    // 0x1816fbe65: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3998;

    // 0x1816fbe7c: imul rax, qword ptr [rbp - 0xb8]
    rax = v8008;

    // 0x1816fbea0: mov r8, r9
    r8 = v8030;

    // 0x1816fbea3: sub r8, rsi
    r8 = v8050;

    // 0x1816fbeb3: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8062;

    // 0x1816fbeb8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6102;

    // 0x1816fbec2: sub rcx, rsi
    rcx = v8076;

    // 0x1816fbeda: add r9, qword ptr [rbp - 0x80]
    r9 = t240;

    // 0x1816fbede: sub r9, rsi
    r9 = v8114;

    // 0x1816fbee1: sub r9, rdi
    r9 = t241;

    // 0x1816fbee4: sub r9, r8
    r9 = v8130;

    // 0x1816fbee7: mov r10, r9
    r10 = v8138;

    // 0x1816fbef4: add r9, r10
    r9 = t242;

    // 0x1816fbefa: add rax, rsi
    rax = v8158;

    // 0x1816fbf00: add rax, r8
    rax = v8174;

    // 0x1816fbf10: imul r9, r13
    r9 = t243;

    // 0x1816fbf14: add rdx, r9
    rdx = t244;

    // 0x1816fbf29: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4037;

    // 0x1816fbf33: add rax, qword ptr [rbp - 0x58]
    rax = t245;

    // 0x1816fbf3f: or r14, r15
    r14 = t246;

    // 0x1816fbf4c: imul rax, r14
    rax = t247;

    // 0x1816fbf61: imul rdx, r14
    rdx = t248;

    // 0x1816fbf6f: add rcx, rdx
    rcx = t249;

    // 0x1816fbf72: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8283;

    // 0x1816fbf77: sub rdx, rcx
    rdx = t250;

    // 0x1816fbf7a: mov rdi, rdx
    rdi = v8295;

    // 0x1816fbf87: add rdx, rdi
    rdx = t251;

    // 0x1816fbf8a: imul rdx, r13
    rdx = t252;

    // 0x1816fbf8e: add rax, rsi
    rax = t253;

    // 0x1816fbf91: add rax, rcx
    rax = t254;

    // 0x1816fbf94: add rax, rdx
    rax = t255;

    // 0x1816fbfa1: add rcx, rax
    rcx = t256;

    // 0x1816fbfa4: add rcx, qword ptr [rbp - 0x40]
    rcx = t257;

    // 0x1816fbfaf: pop rbp
    rbp = v2057;

    // 0x1803db916: mov rsp, r12
    rsp = v7432;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7447;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7460;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6996;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7097;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7495;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7348;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7634;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7747;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7896;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180011a82: mov r14, rcx
    r14 = v8401;

    // 0x180011a85: mov rbx, qword ptr [rsp + 0xb0]
    rbx = v6463;

    // 0x180011aa1: movabs r11, 0xcd4419f4915f21d5
    r11 = 0xcd4419f4915f21d5;

    // 0x180011ab5: mov r10, r9
    r10 = v8415;

    // 0x180011ab8: imul r10, rsi
    r10 = t258;

    // 0x180011abc: mov r12, r10
    r12 = v8583;

    // 0x180011abf: shr r12, 0x20
    r12 = t259;

    // 0x180011ac3: mov rcx, r10
    rcx = v8583;

    // 0x180011ac6: shr rcx, 0x3c
    rcx = t260;

    // 0x180011aca: shr r12, cl
    r12 = t261;

    // 0x180011ad7: xor r12, r10
    r12 = t262;

    // 0x180011ada: imul r12, rsi
    r12 = t263;

    // 0x180011ae3: xor r12, r9
    r12 = t264;

    // 0x180011ae6: shl r14, 0x1b
    r14 = t265;

    // 0x180011aea: or r14, rdx
    r14 = t266;

    // 0x180011aed: mov r13, qword ptr [r8 + 0x10]
    r13 = 0x0;

    // 0x180011af1: mov rbp, qword ptr [r8 + 0x18]
    rbp = 0x0;

    // 0x180011af5: mov rcx, rbp
    rcx = v8659;

    // 0x180011af8: sub rcx, r13
    rcx = v8661;

    // 0x180011afb: lea rdx, [rbx + r13]
    rdx = v8571;

    // 0x180011b12: imul rdi, r12
    rdi = t267;

    // 0x180011b16: xor rdi, r11
    rdi = t268;

    // 0x180011b19: or rdx, rdi
    rdx = t269;

    // 0x180011b26: imul rcx, r12
    rcx = t270;

    // 0x180011b34: xor rsi, rcx
    rsi = t271;

    // 0x180011b37: imul r15, r12
    r15 = t272;

    // 0x180011b3b: xor r15, rax
    r15 = t273;

    // 0x180011b43: mov rax, rbp
    rax = v8659;

    // 0x180011b46: mov ecx, r15d
    rcx = t274;

    // 0x180011b4c: mov rcx, rsi
    rcx = v8730;

    // 0x180011b4f: sub rcx, rax
    rcx = v8769;

    // 0x180011b57: add rax, rbp
    rax = v8659;

    // 0x180011b5d: cmova rax, rdx
    rax = t275;

    // 0x180011b61: mov rsi, rax
    rsi = v8804;

    // 0x180011b64: lea rdx, [rsi + r15]
    rdx = t276;

    // 0x180011b68: mov ecx, r15d
    rcx = t277;

    // 0x180011b6b: shl rdx, cl
    rdx = t278;

    // 0x180011b78: imul rax, r12
    rax = t279;

    // 0x180011b86: xor rcx, qword ptr [rsp + 0x40]
    rcx = t280;

    // 0x180011b8b: xor rcx, rax
    rcx = t281;

    // 0x180011b98: imul rax, r12
    rax = t282;

    // 0x180011ba3: sub r8, rax
    r8 = t283;

    // 0x180011ba6: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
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
    *(uint8_t*)0x7fff001fee7f = t291;
    *(uint8_t*)0x7fff001fee7e = t292;
    *(uint8_t*)0x7fff001fee7d = t293;
    *(uint8_t*)0x7fff001fee7c = t294;
    *(uint8_t*)0x7fff001fee7b = t295;
    *(uint8_t*)0x7fff001fee7a = t296;
    *(uint8_t*)0x7fff001fee79 = t297;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001feebf = t305;
    *(uint8_t*)0x7fff001feebe = t306;
    *(uint8_t*)0x7fff001feebd = t307;
    *(uint8_t*)0x7fff001feebc = t308;
    *(uint8_t*)0x7fff001feebb = t309;
    *(uint8_t*)0x7fff001feeba = t310;
    *(uint8_t*)0x7fff001feeb9 = t311;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t312;
    *(uint8_t*)0x7fff001feec6 = t313;
    *(uint8_t*)0x7fff001feec5 = t314;
    *(uint8_t*)0x7fff001feec4 = t315;
    *(uint8_t*)0x7fff001feec3 = t316;
    *(uint8_t*)0x7fff001feec2 = t317;
    *(uint8_t*)0x7fff001feec1 = t318;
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
    *(uint8_t*)0x7fff001feee7 = t319;
    *(uint8_t*)0x7fff001feee6 = t320;
    *(uint8_t*)0x7fff001feee5 = t321;
    *(uint8_t*)0x7fff001feee4 = t322;
    *(uint8_t*)0x7fff001feee3 = t323;
    *(uint8_t*)0x7fff001feee2 = t324;
    *(uint8_t*)0x7fff001feee1 = t325;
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
    *(uint8_t*)0x7fff001feeff = t326;
    *(uint8_t*)0x7fff001feefe = t327;
    *(uint8_t*)0x7fff001feefd = t328;
    *(uint8_t*)0x7fff001feefc = t329;
    *(uint8_t*)0x7fff001feefb = t330;
    *(uint8_t*)0x7fff001feefa = t331;
    *(uint8_t*)0x7fff001feef9 = t332;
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
    *(uint8_t*)0x7fff001fef0f = t333;
    *(uint8_t*)0x7fff001fef0e = t334;
    *(uint8_t*)0x7fff001fef0d = t335;
    *(uint8_t*)0x7fff001fef0c = t336;
    *(uint8_t*)0x7fff001fef0b = t337;
    *(uint8_t*)0x7fff001fef0a = t338;
    *(uint8_t*)0x7fff001fef09 = t339;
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
    *(uint8_t*)0x7fff001fef37 = t340;
    *(uint8_t*)0x7fff001fef36 = t341;
    *(uint8_t*)0x7fff001fef35 = t342;
    *(uint8_t*)0x7fff001fef34 = t343;
    *(uint8_t*)0x7fff001fef33 = t344;
    *(uint8_t*)0x7fff001fef32 = t345;
    *(uint8_t*)0x7fff001fef31 = t346;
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
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t354;
    *(uint8_t*)0x7fff001fef7e = t355;
    *(uint8_t*)0x7fff001fef7d = t356;
    *(uint8_t*)0x7fff001fef7c = t357;
    *(uint8_t*)0x7fff001fef7b = t358;
    *(uint8_t*)0x7fff001fef7a = t359;
    *(uint8_t*)0x7fff001fef79 = t360;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t361;
    *(uint8_t*)0x7fff001fefbe = t362;
    *(uint8_t*)0x7fff001fefbd = t363;
    *(uint8_t*)0x7fff001fefbc = t364;
    *(uint8_t*)0x7fff001fefbb = t365;
    *(uint8_t*)0x7fff001fefba = t366;
    *(uint8_t*)0x7fff001fefb9 = t367;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a701c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a50cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a50db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801a50f0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1816fad53: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816fad7a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb4891776653b556f;

    // 0x1816fad80: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1816fad8f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb4891776653b5570;

    // 0x1816fad98: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2852;

    // 0x1816fadb8: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x68;

    // 0x1816fadd4: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816fadf8: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816fae89: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x73;
    *(uint8_t*)0x7fff001fec9e = 0x7c;
    *(uint8_t*)0x7fff001fec9d = 0xd4;
    *(uint8_t*)0x7fff001fec9c = 0xb9;
    *(uint8_t*)0x7fff001fec9b = 0x56;
    *(uint8_t*)0x7fff001fec9a = 0x43;
    *(uint8_t*)0x7fff001fec99 = 0xc9;
    *(uint64_t*)0x7fff001fec98 = v3180;

    // 0x1816fae9a: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xe7;
    *(uint8_t*)0x7fff001fed46 = 0xa0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0xe;
    *(uint8_t*)0x7fff001fed43 = 0x38;
    *(uint8_t*)0x7fff001fed42 = 0x37;
    *(uint8_t*)0x7fff001fed41 = 0xed;
    *(uint64_t*)0x7fff001fed40 = v3052;

    // 0x1816faec6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3156;

    // 0x1816faed7: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x39;
    *(uint8_t*)0x7fff001feca6 = 0x40;
    *(uint8_t*)0x7fff001feca5 = 0xd1;
    *(uint8_t*)0x7fff001feca4 = 0x6;
    *(uint8_t*)0x7fff001feca3 = 0xa5;
    *(uint8_t*)0x7fff001feca2 = 0xe2;
    *(uint8_t*)0x7fff001feca1 = 0x98;
    *(uint64_t*)0x7fff001feca0 = v3282;

    // 0x1816faf23: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x52;
    *(uint8_t*)0x7fff001fecae = 0xa5;
    *(uint8_t*)0x7fff001fecad = 0x6d;
    *(uint8_t*)0x7fff001fecac = 0x58;
    *(uint8_t*)0x7fff001fecab = 0xa6;
    *(uint8_t*)0x7fff001fecaa = 0x71;
    *(uint8_t*)0x7fff001feca9 = 0x49;
    *(uint64_t*)0x7fff001feca8 = v3376;

    // 0x1816faf34: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3398;

    // 0x1816faf5c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x73a7e53410561a26;

    // 0x1816faf62: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3461;

    // 0x1816faf73: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1816faf85: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3494;

    // 0x1816faf94: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3523;

    // 0x1816fb01c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816fb033: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3603;

    // 0x1816fb05c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3595;

    // 0x1816fb06d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816fb099: mov dword ptr [rbp - 8], r9d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1816fb0b1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816fb0bc: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x1816fb0f3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x3825ea3eb1d0bd5d;

    // 0x1816fb0f6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816fb107: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x3825ea3eb1d0bd5e;

    // 0x1816fb12b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x7f;
    *(uint8_t*)0x7fff001fed4e = 0xcc;
    *(uint8_t*)0x7fff001fed4d = 0x54;
    *(uint8_t*)0x7fff001fed4c = 0xe5;
    *(uint8_t*)0x7fff001fed4b = 0xc2;
    *(uint8_t*)0x7fff001fed4a = 0xf;
    *(uint8_t*)0x7fff001fed49 = 0x81;
    *(uint64_t*)0x7fff001fed48 = v3998;

    // 0x1816fb137: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t368;
    *(uint8_t*)0x7fff001fedf6 = t369;
    *(uint8_t*)0x7fff001fedf5 = t370;
    *(uint8_t*)0x7fff001fedf4 = t371;
    *(uint8_t*)0x7fff001fedf3 = t372;
    *(uint8_t*)0x7fff001fedf2 = t373;
    *(uint8_t*)0x7fff001fedf1 = t374;
    *(uint64_t*)0x7fff001fedf0 = v4011;

    // 0x1816fb140: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t375;
    *(uint8_t*)0x7fff001fee16 = t376;
    *(uint8_t*)0x7fff001fee15 = t377;
    *(uint8_t*)0x7fff001fee14 = t378;
    *(uint8_t*)0x7fff001fee13 = t379;
    *(uint8_t*)0x7fff001fee12 = t380;
    *(uint8_t*)0x7fff001fee11 = t381;
    *(uint64_t*)0x7fff001fee10 = v4024;

    // 0x1816fb149: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v4037;

    // 0x1816fb155: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t382;
    *(uint8_t*)0x7fff001fedd6 = t383;
    *(uint8_t*)0x7fff001fedd5 = t384;
    *(uint8_t*)0x7fff001fedd4 = t385;
    *(uint8_t*)0x7fff001fedd3 = t386;
    *(uint8_t*)0x7fff001fedd2 = t387;
    *(uint8_t*)0x7fff001fedd1 = t388;
    *(uint64_t*)0x7fff001fedd0 = v4050;

    // 0x1816fb161: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t389;
    *(uint8_t*)0x7fff001fed16 = t390;
    *(uint8_t*)0x7fff001fed15 = t391;
    *(uint8_t*)0x7fff001fed14 = t392;
    *(uint8_t*)0x7fff001fed13 = t393;
    *(uint8_t*)0x7fff001fed12 = t394;
    *(uint8_t*)0x7fff001fed11 = t395;
    *(uint64_t*)0x7fff001fed10 = v4063;

    // 0x1816fb170: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t396;
    *(uint8_t*)0x7fff001fed06 = t397;
    *(uint8_t*)0x7fff001fed05 = t398;
    *(uint8_t*)0x7fff001fed04 = t399;
    *(uint8_t*)0x7fff001fed03 = t400;
    *(uint8_t*)0x7fff001fed02 = t401;
    *(uint8_t*)0x7fff001fed01 = t402;
    *(uint64_t*)0x7fff001fed00 = v4076;

    // 0x1816fb17f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t403;
    *(uint8_t*)0x7fff001fedae = t404;
    *(uint8_t*)0x7fff001fedad = t405;
    *(uint8_t*)0x7fff001fedac = t406;
    *(uint8_t*)0x7fff001fedab = t407;
    *(uint8_t*)0x7fff001fedaa = t408;
    *(uint8_t*)0x7fff001feda9 = t409;
    *(uint64_t*)0x7fff001feda8 = v4089;

    // 0x1816fb18e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t410;
    *(uint8_t*)0x7fff001fed9e = t411;
    *(uint8_t*)0x7fff001fed9d = t412;
    *(uint8_t*)0x7fff001fed9c = t413;
    *(uint8_t*)0x7fff001fed9b = t414;
    *(uint8_t*)0x7fff001fed9a = t415;
    *(uint8_t*)0x7fff001fed99 = t416;
    *(uint64_t*)0x7fff001fed98 = v4102;

    // 0x1816fb19d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t417;
    *(uint8_t*)0x7fff001fecfe = t418;
    *(uint8_t*)0x7fff001fecfd = t419;
    *(uint8_t*)0x7fff001fecfc = t420;
    *(uint8_t*)0x7fff001fecfb = t421;
    *(uint8_t*)0x7fff001fecfa = t422;
    *(uint8_t*)0x7fff001fecf9 = t423;
    *(uint64_t*)0x7fff001fecf8 = v4115;

    // 0x1816fb1ac: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t424;
    *(uint8_t*)0x7fff001fece6 = t425;
    *(uint8_t*)0x7fff001fece5 = t426;
    *(uint8_t*)0x7fff001fece4 = t427;
    *(uint8_t*)0x7fff001fece3 = t428;
    *(uint8_t*)0x7fff001fece2 = t429;
    *(uint8_t*)0x7fff001fece1 = t430;
    *(uint64_t*)0x7fff001fece0 = v4128;

    // 0x1816fb1bb: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t431;
    *(uint8_t*)0x7fff001fecde = t432;
    *(uint8_t*)0x7fff001fecdd = t433;
    *(uint8_t*)0x7fff001fecdc = t434;
    *(uint8_t*)0x7fff001fecdb = t435;
    *(uint8_t*)0x7fff001fecda = t436;
    *(uint8_t*)0x7fff001fecd9 = t437;
    *(uint64_t*)0x7fff001fecd8 = v4141;

    // 0x1816fb1ca: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4154;

    // 0x1816fb1d9: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4167;

    // 0x1816fb1e8: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4180;

    // 0x1816fb1f7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4193;

    // 0x1816fb206: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t438;
    *(uint8_t*)0x7fff001fed5e = t439;
    *(uint8_t*)0x7fff001fed5d = t440;
    *(uint8_t*)0x7fff001fed5c = t441;
    *(uint8_t*)0x7fff001fed5b = t442;
    *(uint8_t*)0x7fff001fed5a = t443;
    *(uint8_t*)0x7fff001fed59 = t444;
    *(uint64_t*)0x7fff001fed58 = v4206;

    // 0x1816fb210: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4219;

    // 0x1816fb273: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x86;
    *(uint8_t*)0x7fff001fed26 = 0xb8;
    *(uint8_t*)0x7fff001fed25 = 0x9;
    *(uint8_t*)0x7fff001fed24 = 0xd;
    *(uint8_t*)0x7fff001fed23 = 0xe3;
    *(uint8_t*)0x7fff001fed22 = 0x49;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v4302;

    // 0x1816fb287: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4322;

    // 0x1816fb296: movdqu xmmword ptr [r8 + rbx], xmm0
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x0;

    // 0x1816fb2bd: movdqu xmmword ptr [r9 + rbx], xmm1
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint8_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint128_t*)0x7fff001ff1b0 = 0x0;

    // 0x1816fb2d0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xdd;
    *(uint8_t*)0x7fff001fecf6 = 0xcd;
    *(uint8_t*)0x7fff001fecf5 = 0xa6;
    *(uint8_t*)0x7fff001fecf4 = 0x98;
    *(uint8_t*)0x7fff001fecf3 = 0x5d;
    *(uint8_t*)0x7fff001fecf2 = 0xbd;
    *(uint8_t*)0x7fff001fecf1 = 0x4d;
    *(uint64_t*)0x7fff001fecf0 = v4418;

    // 0x1816fb2e4: mov qword ptr [rdi + rbx], r8
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v4438;

    // 0x1816fb316: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x41;
    *(uint8_t*)0x7fff001fecee = 0x3;
    *(uint8_t*)0x7fff001feced = 0x37;
    *(uint8_t*)0x7fff001fecec = 0xfe;
    *(uint8_t*)0x7fff001feceb = 0xd7;
    *(uint8_t*)0x7fff001fecea = 0x1a;
    *(uint8_t*)0x7fff001fece9 = 0x65;
    *(uint64_t*)0x7fff001fece8 = v4490;

    // 0x1816fb32a: mov qword ptr [rsi + rbx], rdi
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v4510;

    // 0x1816fb33d: mov word ptr [rcx + rbx], si
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint16_t*)0x7fff001ff110 = 0x0;

    // 0x1816fb35e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4570;

    // 0x1816fb3bd: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4296;

    // 0x1816fb3c7: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4707;

    // 0x1816fb3ee: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x5c;
    *(uint8_t*)0x7fff001fed1e = 0x6;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0xcb;
    *(uint8_t*)0x7fff001fed1b = 0x13;
    *(uint8_t*)0x7fff001fed1a = 0xb9;
    *(uint8_t*)0x7fff001fed19 = 0x1c;
    *(uint64_t*)0x7fff001fed18 = v4730;

    // 0x1816fb4ed: and qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t445;
    *(uint8_t*)0x7fff001fed5e = t446;
    *(uint8_t*)0x7fff001fed5d = t447;
    *(uint8_t*)0x7fff001fed5c = t448;
    *(uint8_t*)0x7fff001fed5b = t449;
    *(uint8_t*)0x7fff001fed5a = t450;
    *(uint8_t*)0x7fff001fed59 = t451;
    *(uint64_t*)0x7fff001fed58 = t167;

    // 0x1816fb505: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x8b;
    *(uint8_t*)0x7fff001fed76 = 0xe7;
    *(uint8_t*)0x7fff001fed75 = 0x8c;
    *(uint8_t*)0x7fff001fed74 = 0xae;
    *(uint8_t*)0x7fff001fed73 = 0x85;
    *(uint8_t*)0x7fff001fed72 = 0xb7;
    *(uint8_t*)0x7fff001fed71 = 0xe3;
    *(uint64_t*)0x7fff001fed70 = v5058;

    // 0x1816fb50f: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5077;

    // 0x1816fb559: cmp r11, rax
    *(bytes<0>*)<sym> = t452;

    // 0x1816fb560: and r15d, r8d
    *(bytes<0>*)<sym> = t453;

    // 0x1816fb5de: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1816fb65c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0x9e;
    *(uint8_t*)0x7fff001fed33 = 0xb7;
    *(uint8_t*)0x7fff001fed32 = 0xed;
    *(uint8_t*)0x7fff001fed31 = 0x7f;
    *(uint64_t*)0x7fff001fed30 = v5471;

    // 0x1816fb674: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5507;

    // 0x1816fb682: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5529;

    // 0x1816fb6ba: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x11;
    *(uint8_t*)0x7fff001fed2e = 0xc2;
    *(uint8_t*)0x7fff001fed2d = 0x35;
    *(uint8_t*)0x7fff001fed2c = 0x23;
    *(uint8_t*)0x7fff001fed2b = 0xc4;
    *(uint8_t*)0x7fff001fed2a = 0x69;
    *(uint8_t*)0x7fff001fed29 = 0x9;
    *(uint64_t*)0x7fff001fed28 = v5598;

    // 0x1816fb6df: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t454;
    *(uint8_t*)0x7fff001fedde = t455;
    *(uint8_t*)0x7fff001feddd = t456;
    *(uint8_t*)0x7fff001feddc = t457;
    *(uint8_t*)0x7fff001feddb = t458;
    *(uint8_t*)0x7fff001fedda = t459;
    *(uint8_t*)0x7fff001fedd9 = t460;
    *(uint64_t*)0x7fff001fedd8 = v5634;

    // 0x1816fb7e4: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v5940;

    // 0x1816fb7f1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5959;

    // 0x1816fb807: and ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t461;

    // 0x1816fb810: and eax, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x1816fb815: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t463;
    *(uint8_t*)0x7fff001fee1e = t464;
    *(uint8_t*)0x7fff001fee1d = t465;
    *(uint8_t*)0x7fff001fee1c = t466;
    *(uint8_t*)0x7fff001fee1b = t467;
    *(uint8_t*)0x7fff001fee1a = t468;
    *(uint8_t*)0x7fff001fee19 = t469;
    *(uint64_t*)0x7fff001fee18 = v6031;

    // 0x1816fb84d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x76;
    *(uint8_t*)0x7fff001fedae = 0xee;
    *(uint8_t*)0x7fff001fedad = 0x97;
    *(uint8_t*)0x7fff001fedac = 0x48;
    *(uint8_t*)0x7fff001fedab = 0xc6;
    *(uint8_t*)0x7fff001fedaa = 0x82;
    *(uint8_t*)0x7fff001feda9 = 0x6c;
    *(uint64_t*)0x7fff001feda8 = v6102;

    // 0x1816fb872: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t470;
    *(uint8_t*)0x7fff001fed3e = t471;
    *(uint8_t*)0x7fff001fed3d = t472;
    *(uint8_t*)0x7fff001fed3c = t473;
    *(uint8_t*)0x7fff001fed3b = t474;
    *(uint8_t*)0x7fff001fed3a = t475;
    *(uint8_t*)0x7fff001fed39 = t476;
    *(uint64_t*)0x7fff001fed38 = v6152;

    // 0x1816fb8ef: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0xe9;
    *(uint8_t*)0x7fff001feda6 = 0xd8;
    *(uint8_t*)0x7fff001feda5 = 0xf7;
    *(uint8_t*)0x7fff001feda4 = 0x47;
    *(uint8_t*)0x7fff001feda3 = 0xa2;
    *(uint8_t*)0x7fff001feda2 = 0x88;
    *(uint8_t*)0x7fff001feda1 = 0x4d;
    *(uint64_t*)0x7fff001feda0 = v4728;

    // 0x1816fb8fc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6309;

    // 0x1816fb911: cmp rax, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x1816fb914: sete byte ptr [rbp - 0xc]
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee24 = t478;

    // 0x1816fb951: cmp rsi, rax
    *(bytes<0>*)<sym> = t479;

    // 0x1816fb98f: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6463;

    // 0x1816fb9a7: cmp rsi, rax
    *(bytes<0>*)<sym> = t480;

    // 0x1816fb9e1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t481;
    *(uint8_t*)0x7fff001fedb6 = t482;
    *(uint8_t*)0x7fff001fedb5 = t483;
    *(uint8_t*)0x7fff001fedb4 = t484;
    *(uint8_t*)0x7fff001fedb3 = t485;
    *(uint8_t*)0x7fff001fedb2 = t486;
    *(uint8_t*)0x7fff001fedb1 = t487;
    *(uint64_t*)0x7fff001fedb0 = v6561;

    // 0x1816fba29: movzx eax, al
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x1816fba2c: and eax, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x1816fba39: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t491;
    *(uint8_t*)0x7fff001fedf6 = t492;
    *(uint8_t*)0x7fff001fedf5 = t493;
    *(uint8_t*)0x7fff001fedf4 = t494;
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint64_t*)0x7fff001fedf0 = v6699;

    // 0x1816fba5c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t498;
    *(uint8_t*)0x7fff001fee16 = t499;
    *(uint8_t*)0x7fff001fee15 = t500;
    *(uint8_t*)0x7fff001fee14 = t501;
    *(uint8_t*)0x7fff001fee13 = t502;
    *(uint8_t*)0x7fff001fee12 = t503;
    *(uint8_t*)0x7fff001fee11 = t504;
    *(uint64_t*)0x7fff001fee10 = v6740;

    // 0x1816fba60: add qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf1;
    *(uint64_t*)0x7fff001fed68 = 0x7fff001ff1a0;

    // 0x1816fba7d: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6791;

    // 0x1816fbaa2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t505;
    *(uint8_t*)0x7fff001fedd6 = t506;
    *(uint8_t*)0x7fff001fedd5 = t507;
    *(uint8_t*)0x7fff001fedd4 = t508;
    *(uint8_t*)0x7fff001fedd3 = t509;
    *(uint8_t*)0x7fff001fedd2 = t510;
    *(uint8_t*)0x7fff001fedd1 = t511;
    *(uint64_t*)0x7fff001fedd0 = v6856;

    // 0x1816fbab4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t512;
    *(uint8_t*)0x7fff001fede6 = t513;
    *(uint8_t*)0x7fff001fede5 = t514;
    *(uint8_t*)0x7fff001fede4 = t515;
    *(uint8_t*)0x7fff001fede3 = t516;
    *(uint8_t*)0x7fff001fede2 = t517;
    *(uint8_t*)0x7fff001fede1 = t518;
    *(uint64_t*)0x7fff001fede0 = v6881;

    // 0x1816fbb15: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t519;
    *(uint8_t*)0x7fff001fedc6 = t520;
    *(uint8_t*)0x7fff001fedc5 = t521;
    *(uint8_t*)0x7fff001fedc4 = t522;
    *(uint8_t*)0x7fff001fedc3 = t523;
    *(uint8_t*)0x7fff001fedc2 = t524;
    *(uint8_t*)0x7fff001fedc1 = t525;
    *(uint64_t*)0x7fff001fedc0 = v6840;

    // 0x1816fbb91: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t526;
    *(uint8_t*)0x7fff001fed9e = t527;
    *(uint8_t*)0x7fff001fed9d = t528;
    *(uint8_t*)0x7fff001fed9c = t529;
    *(uint8_t*)0x7fff001fed9b = t530;
    *(uint8_t*)0x7fff001fed9a = t531;
    *(uint8_t*)0x7fff001fed99 = t532;
    *(uint64_t*)0x7fff001fed98 = v7125;

    // 0x1816fbbbe: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t533;
    *(uint8_t*)0x7fff001fee16 = t534;
    *(uint8_t*)0x7fff001fee15 = t535;
    *(uint8_t*)0x7fff001fee14 = t536;
    *(uint8_t*)0x7fff001fee13 = t537;
    *(uint8_t*)0x7fff001fee12 = t538;
    *(uint8_t*)0x7fff001fee11 = t539;
    *(uint64_t*)0x7fff001fee10 = v7160;

    // 0x1816fbc59: cmp qword ptr [rbp - 0x100], 0
    *(bytes<0>*)<sym> = v5471;

    // 0x1816fbc98: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v7434;

    // 0x1816fbca0: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t547;
    *(uint8_t*)0x7fff001fee7e = t548;
    *(uint8_t*)0x7fff001fee7d = t549;
    *(uint8_t*)0x7fff001fee7c = t550;
    *(uint8_t*)0x7fff001fee7b = t551;
    *(uint8_t*)0x7fff001fee7a = t552;
    *(uint8_t*)0x7fff001fee79 = t553;
    *(uint64_t*)0x7fff001fee78 = v7447;

    // 0x1816fbca9: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v7460;

    // 0x1816fbcae: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t561;
    *(uint8_t*)0x7fff001feec6 = t562;
    *(uint8_t*)0x7fff001feec5 = t563;
    *(uint8_t*)0x7fff001feec4 = t564;
    *(uint8_t*)0x7fff001feec3 = t565;
    *(uint8_t*)0x7fff001feec2 = t566;
    *(uint8_t*)0x7fff001feec1 = t567;
    *(uint64_t*)0x7fff001feec0 = v6996;

    // 0x1816fbcb6: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t568;
    *(uint8_t*)0x7fff001feee6 = t569;
    *(uint8_t*)0x7fff001feee5 = t570;
    *(uint8_t*)0x7fff001feee4 = t571;
    *(uint8_t*)0x7fff001feee3 = t572;
    *(uint8_t*)0x7fff001feee2 = t573;
    *(uint8_t*)0x7fff001feee1 = t574;
    *(uint64_t*)0x7fff001feee0 = v7097;

    // 0x1816fbcc5: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t575;
    *(uint8_t*)0x7fff001fef0e = t576;
    *(uint8_t*)0x7fff001fef0d = t577;
    *(uint8_t*)0x7fff001fef0c = t578;
    *(uint8_t*)0x7fff001fef0b = t579;
    *(uint8_t*)0x7fff001fef0a = t580;
    *(uint8_t*)0x7fff001fef09 = t581;
    *(uint64_t*)0x7fff001fef08 = v7495;

    // 0x1816fbccd: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t582;
    *(uint8_t*)0x7fff001fef36 = t583;
    *(uint8_t*)0x7fff001fef35 = t584;
    *(uint8_t*)0x7fff001fef34 = t585;
    *(uint8_t*)0x7fff001fef33 = t586;
    *(uint8_t*)0x7fff001fef32 = t587;
    *(uint8_t*)0x7fff001fef31 = t588;
    *(uint64_t*)0x7fff001fef30 = v7348;

    // 0x1816fbd32: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t589;
    *(uint8_t*)0x7fff001fef66 = t590;
    *(uint8_t*)0x7fff001fef65 = t591;
    *(uint8_t*)0x7fff001fef64 = t592;
    *(uint8_t*)0x7fff001fef63 = t593;
    *(uint8_t*)0x7fff001fef62 = t594;
    *(uint8_t*)0x7fff001fef61 = t595;
    *(uint64_t*)0x7fff001fef60 = v7634;

    // 0x1816fbd91: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t596;
    *(uint8_t*)0x7fff001fef7e = t597;
    *(uint8_t*)0x7fff001fef7d = t598;
    *(uint8_t*)0x7fff001fef7c = t599;
    *(uint8_t*)0x7fff001fef7b = t600;
    *(uint8_t*)0x7fff001fef7a = t601;
    *(uint8_t*)0x7fff001fef79 = t602;
    *(uint64_t*)0x7fff001fef78 = v7747;

    // 0x1816fbdc5: movzx edx, cl
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x1816fbdc8: and edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t605;

    // 0x1816fbde0: mov qword ptr [r12 + 0x148], r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7843;

    // 0x1816fbde8: mov qword ptr [r12 + 0x140], r11
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7835;

    // 0x1816fbe2e: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t606;
    *(uint8_t*)0x7fff001fefb6 = t607;
    *(uint8_t*)0x7fff001fefb5 = t608;
    *(uint8_t*)0x7fff001fefb4 = t609;
    *(uint8_t*)0x7fff001fefb3 = t610;
    *(uint8_t*)0x7fff001fefb2 = t611;
    *(uint8_t*)0x7fff001fefb1 = t612;
    *(uint64_t*)0x7fff001fefb0 = v7896;

    // 0x1816fbe44: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v7957;

    // 0x1816fbe4c: mov qword ptr [r12 + 0x180], r8
    *(uint64_t*)0x7fff001fefc0 = v7949;

    // 0x1816fbf17: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t613;
    *(uint8_t*)0x7fff001fefde = t614;
    *(uint8_t*)0x7fff001fefdd = t615;
    *(uint8_t*)0x7fff001fefdc = t616;
    *(uint8_t*)0x7fff001fefdb = t617;
    *(uint8_t*)0x7fff001fefda = t618;
    *(uint8_t*)0x7fff001fefd9 = t619;
    *(uint64_t*)0x7fff001fefd8 = v8204;

    // 0x1816fbf37: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t620;
    *(uint8_t*)0x7fff001fefe6 = t621;
    *(uint8_t*)0x7fff001fefe5 = t622;
    *(uint8_t*)0x7fff001fefe4 = t623;
    *(uint8_t*)0x7fff001fefe3 = t624;
    *(uint8_t*)0x7fff001fefe2 = t625;
    *(uint8_t*)0x7fff001fefe1 = t626;
    *(uint64_t*)0x7fff001fefe0 = v8235;

    // 0x1803db919: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1803db91e;

    // 0x1803db926: call 0x180011a72
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1803db92b;

    // 0x180011a72: push r15
    *(uint8_t*)0x7fff001feff7 = t627;
    *(uint8_t*)0x7fff001feff6 = t628;
    *(uint8_t*)0x7fff001feff5 = t629;
    *(uint8_t*)0x7fff001feff4 = t630;
    *(uint8_t*)0x7fff001feff3 = t631;
    *(uint8_t*)0x7fff001feff2 = t632;
    *(uint8_t*)0x7fff001feff1 = t633;
    *(uint64_t*)0x7fff001feff0 = v8409;

    // 0x180011a74: push r14
    *(uint8_t*)0x7fff001fefef = t634;
    *(uint8_t*)0x7fff001fefee = t635;
    *(uint8_t*)0x7fff001fefed = t636;
    *(uint8_t*)0x7fff001fefec = t637;
    *(uint8_t*)0x7fff001fefeb = t638;
    *(uint8_t*)0x7fff001fefea = t639;
    *(uint8_t*)0x7fff001fefe9 = t640;
    *(uint64_t*)0x7fff001fefe8 = v8413;

    // 0x180011a76: push r13
    *(uint8_t*)0x7fff001fefe7 = t641;
    *(uint8_t*)0x7fff001fefe6 = t642;
    *(uint8_t*)0x7fff001fefe5 = t643;
    *(uint8_t*)0x7fff001fefe4 = t644;
    *(uint8_t*)0x7fff001fefe3 = t645;
    *(uint8_t*)0x7fff001fefe2 = t646;
    *(uint8_t*)0x7fff001fefe1 = t647;
    *(uint64_t*)0x7fff001fefe0 = v8433;

    // 0x180011a78: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8423;

    // 0x180011a7a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t648;
    *(uint8_t*)0x7fff001fefd6 = t649;
    *(uint8_t*)0x7fff001fefd5 = t650;
    *(uint8_t*)0x7fff001fefd4 = t651;
    *(uint8_t*)0x7fff001fefd3 = t652;
    *(uint8_t*)0x7fff001fefd2 = t653;
    *(uint8_t*)0x7fff001fefd1 = t654;
    *(uint64_t*)0x7fff001fefd0 = v8429;

    // 0x180011a7b: push rdi
    *(uint8_t*)0x7fff001fefcf = t655;
    *(uint8_t*)0x7fff001fefce = t656;
    *(uint8_t*)0x7fff001fefcd = t657;
    *(uint8_t*)0x7fff001fefcc = t658;
    *(uint8_t*)0x7fff001fefcb = t659;
    *(uint8_t*)0x7fff001fefca = t660;
    *(uint8_t*)0x7fff001fefc9 = t661;
    *(uint64_t*)0x7fff001fefc8 = v8387;

    // 0x180011a7c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t662;
    *(uint8_t*)0x7fff001fefc6 = t663;
    *(uint8_t*)0x7fff001fefc5 = t664;
    *(uint8_t*)0x7fff001fefc4 = t665;
    *(uint8_t*)0x7fff001fefc3 = t666;
    *(uint8_t*)0x7fff001fefc2 = t667;
    *(uint8_t*)0x7fff001fefc1 = t668;
    *(uint64_t*)0x7fff001fefc0 = v8443;

    // 0x180011a7d: push rbx
    *(uint8_t*)0x7fff001fefbf = t669;
    *(uint8_t*)0x7fff001fefbe = t670;
    *(uint8_t*)0x7fff001fefbd = t671;
    *(uint8_t*)0x7fff001fefbc = t672;
    *(uint8_t*)0x7fff001fefbb = t673;
    *(uint8_t*)0x7fff001fefba = t674;
    *(uint8_t*)0x7fff001fefb9 = t675;
    *(uint64_t*)0x7fff001fefb8 = v8421;

    // 0x180011ade: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fefb7 = t676;
    *(uint8_t*)0x7fff001fefb6 = t677;
    *(uint8_t*)0x7fff001fefb5 = t678;
    *(uint8_t*)0x7fff001fefb4 = t679;
    *(uint8_t*)0x7fff001fefb3 = t680;
    *(uint8_t*)0x7fff001fefb2 = t681;
    *(uint8_t*)0x7fff001fefb1 = t682;
    *(uint64_t*)0x7fff001fefb0 = v8415;

    // 0x180011aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = v8571;

    // 0x180011b02: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefa7 = t683;
    *(uint8_t*)0x7fff001fefa6 = t684;
    *(uint8_t*)0x7fff001fefa5 = t685;
    *(uint8_t*)0x7fff001fefa4 = t686;
    *(uint8_t*)0x7fff001fefa3 = t687;
    *(uint8_t*)0x7fff001fefa2 = t688;
    *(uint8_t*)0x7fff001fefa1 = t689;
    *(uint64_t*)0x7fff001fefa0 = v8393;

    // 0x180011b07: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8671;

    // 0x180011b3e: cmp rdx, rsi
    *(bytes<0>*)<sym> = t690;

    // 0x180011b46: mov ecx, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x180011b52: cmp rbp, rcx
    *(bytes<0>*)<sym> = t692;

    // 0x180011b5a: cmp rdx, rax
    *(bytes<0>*)<sym> = v8715;

    // 0x180011b68: mov ecx, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x180011ba6: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x1;
    *(uint8_t*)0x7fff001fef69 = 0x1b;
    *(uint64_t*)0x7fff001fef68 = 0x180011ba9;

    // 0x8e625104a15435fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x8e625104a15435fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x8e625104a15435ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x8e625104a1543601: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x8e625104a1543603: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x8e625104a1543605: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x8e625104a1543607: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x8e625104a1543609: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x8e625104a154360b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x8e625104a154360d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x8e625104a154360f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x8e625104a1543611: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x8e625104a1543613: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x8e625104a1543615: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x8e625104a1543617: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x8e625104a1543619: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x8e625104a154361b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x8e625104a154361d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x8e625104a154361f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x8e625104a1543621: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x8e625104a1543623: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x8e625104a1543625: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x8e625104a1543627: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x8e625104a1543629: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x8e625104a154362b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x8e625104a154362d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x8e625104a154362f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x8e625104a1543631: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x8e625104a1543633: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x8e625104a1543635: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x8e625104a1543637: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x8e625104a1543639: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x8e625104a154363b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x8e625104a154363d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x8e625104a154363f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x8e625104a1543641: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x8e625104a1543643: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x8e625104a1543645: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x8e625104a1543647: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x8e625104a1543649: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x8e625104a154364b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x8e625104a154364d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x8e625104a154364f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;
```
