# Devirtualized pseudocode — chain driver_1404005fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404005fc` |
| seed | `0x8d8ea55cefda3b7` |
| insns_emulated | `4000` |
| expected_insns | `1196` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b629230ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1130 |
| raw mem_writes | 6735 |
| stmts after lifting | 7865 |
| constant-only writes before fold | 6727 |
| constant-only writes after fold  | 6727 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 6110 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x1401138e7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b629230ec
```

## CSE common sub-expressions

```
    t1 = concat(v3468, v3469, v3470, v3471, v3534, v3535, v3536, v3537)
    t2 = zext<?>(v4618)
    t3 = (v4623 ^ v4621)
    t4 = (v4627 * v4621)
    t5 = (v4638 >> 0x3c)
    t6 = (v4647 >> 0x20)
    t7 = (v4649 >> (zext<64>(extract<7:0>(v4640)) & 0x3f))
    t8 = (v4665 ^ v4663)
    t9 = (v4667 * v4663)
   t10 = (v4678 >> 0x3c)
   t11 = (v4687 >> 0x20)
   t12 = (v4689 >> (zext<64>(extract<7:0>(v4680)) & 0x3f))
   t13 = (v4656 ^ v4634)
   t14 = (v4703 * v4621)
   t15 = (v4696 ^ v4674)
   t16 = (v4714 * v4663)
   t17 = (v4721 ^ v4710)
   t18 = (v4732 ^ v4725)
   t19 = (v4743 ^ v4741)
   t20 = (v4745 * v4741)
   t21 = (v4756 >> 0x3c)
   t22 = (v4765 >> 0x20)
   t23 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t24 = (v4774 ^ v4752)
   t25 = (v4781 * v4741)
   t26 = (v4788 ^ v4710)
   t27 = (v4799 ^ v4792)
   t28 = (v4801 | v4734)
   t29 = concat(0x0, ((v4824 == 1) ? 0x1 : 0x0))
   t30 = (v4830 ^ v4828)
   t31 = (v4843 * v4828)
   t32 = (v4854 >> 0x3c)
   t33 = (v4863 >> 0x20)
   t34 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t35 = (v4872 ^ v4850)
   t36 = (v4879 * v4828)
   t37 = (v4886 ^ v4710)
   t38 = concat(0x0, ((v4912 == 1) ? 0x1 : 0x0))
   t39 = (v4920 ^ v4918)
   t40 = (v4922 * v4918)
   t41 = (v4933 >> 0x3c)
   t42 = (v4942 >> 0x20)
   t43 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
   t44 = zext<?>(v4958)
   t45 = (v4951 ^ v4929)
   t46 = (v4977 * v4918)
   t47 = (v4984 ^ v4710)
   t48 = (v5016 + v5008)
   t49 = (v5018 * v4959)
   t50 = (v5232 - v5070)
   t51 = (v5449 - v5070)
   t52 = (v5451 - v5255)
   t53 = (v5467 + v5459)
   t54 = (v5521 + v5070)
   t55 = (v5542 - v5534)
   t56 = (v5585 ^ v5581)
   t57 = (v5587 * v5581)
   t58 = (v5598 >> 0x3c)
   t59 = (v5607 >> 0x20)
   t60 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
   t61 = (v5623 ^ v5625)
   t62 = (v5627 * v5625)
   t63 = (v5638 >> 0x3c)
   t64 = (v5647 >> 0x20)
   t65 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
   t66 = (v5616 ^ v5594)
   t67 = (v5663 * v5581)
   t68 = (v5656 ^ v5634)
   t69 = (v5674 * v5625)
   t70 = (v5563 - v5070)
   t71 = (v5748 - v5255)
   t72 = (v5772 + v5780)
   t73 = (v5681 ^ v5670)
   t74 = concat(0x0, ((v5816 == 1) ? 0x1 : 0x0))
   t75 = (v5820 ^ v5822)
   t76 = (v5824 * v5822)
   t77 = (v5835 >> 0x3c)
   t78 = (v5844 >> 0x20)
   t79 = (v5846 >> (zext<64>(extract<7:0>(v5837)) & 0x3f))
   t80 = (v5853 ^ v5831)
   t81 = (v5867 * v5822)
   t82 = (v5874 ^ v5670)
   t83 = concat(0x0, ((v5900 == 1) ? 0x1 : 0x0))
   t84 = (v5904 ^ v5906)
   t85 = (v5908 * v5906)
   t86 = (v5919 >> 0x3c)
   t87 = (v5928 >> 0x20)
   t88 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
   t89 = (v5937 ^ v5915)
   t90 = (v5944 * v5906)
   t91 = (v5951 ^ v5670)
   t92 = concat(0x0, ((v5977 == 1) ? 0x1 : 0x0))
   t93 = (v5981 ^ v5983)
   t94 = (v5985 * v5983)
   t95 = (v5996 >> 0x3c)
   t96 = (v6005 >> 0x20)
   t97 = (v6007 >> (zext<64>(extract<7:0>(v5998)) & 0x3f))
   t98 = zext<?>(v6021)
   t99 = (v6014 ^ v5992)
  t100 = (v6036 * v5983)
  t101 = (v6043 ^ v5670)
  t102 = (v6047 - v5070)
  t103 = (v6065 - v5255)
  t104 = (v6105 + v6097)
  t105 = (v5070 + v3309)
  t106 = (v6115 + v5521)
  t107 = (v6147 + v6139)
  t108 = (v6223 - v6215)
  t109 = (v6225 + v6233)
  t110 = (v5583 >> 0x3e)
  t111 = (v6293 - v6215)
  t112 = (v6308 + v6233)
  t113 = zext<?>(v6422)
  t114 = zext<?>(v6425)
  t115 = zext<?>(v6433)
  t116 = zext<?>(v6442)
  t117 = zext<?>(v6447)
  t118 = zext<?>(v6455)
  t119 = zext<?>(v6464)
  t120 = zext<?>(v6467)
  t121 = zext<?>(v6476)
  t122 = (v6484 >> 0x1e)
  t123 = (v6493 >> 0x1d)
  t124 = zext<?>(v6504)
  t125 = concat(0x0, ((v6521 == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, (((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6546)
  t128 = zext<?>(v6557)
  t129 = zext<?>(v6562)
  t130 = zext<?>(v6571)
  t131 = (v6572 << 0x1e)
  t132 = (v6477 | v6582)
  t133 = zext<?>(v6596)
  t134 = zext<?>(v6604)
  t135 = (v6612 >> 0x3c)
  t136 = (v6621 >> 0x3b)
  t137 = concat(extract<63:8>(v6623), (extract<7:0>(v6623) & 0x8))
  t138 = concat(extract<63:8>(v6547), ((v6642 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((v6521 == 1) ? 0x1 : 0x0) & ((v6642 == 1) ? 0x1 : 0x0)))
  t140 = concat(0x1acb1e, ((v6655 == 1) ? 0x1 : 0x0))
  t141 = concat(0x1acb1e, (((v6655 == 1) ? 0x1 : 0x0) | (((v6521 == 1) ? 0x1 : 0x0) & ((v6642 == 1) ? 0x1 : 0x0))))
  t142 = concat(extract<63:8>(v6597), (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v6680)
  t144 = zext<?>(v6688)
  t145 = concat(0x0, ((v6702 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0) & ((v6702 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0) & ((v6702 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, ((((((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0) & ((v6702 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6623) & 0x8)))
  t149 = concat(0x1acb1e, ((((v6655 == 1) ? 0x1 : 0x0) | (((v6521 == 1) ? 0x1 : 0x0) & ((v6642 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6614)))
  t150 = concat(0x1acb1e, (((((v6655 == 1) ? 0x1 : 0x0) | (((v6521 == 1) ? 0x1 : 0x0) & ((v6642 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6614)) - ((((((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0) & ((v6702 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6623) & 0x8))))
  t151 = concat(0x1acb1e, ((((((v6655 == 1) ? 0x1 : 0x0) | (((v6521 == 1) ? 0x1 : 0x0) & ((v6642 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6614)) - ((((((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0) & ((v6702 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6623) & 0x8))) + 0x4))
  t152 = zext<?>(v6752)
  t153 = (v6753 << 0x3c)
  t154 = (v6589 & v6762)
  t155 = (v6775 ^ v6771)
  t156 = (v6777 * v6771)
  t157 = (v6788 >> 0x3c)
  t158 = (v6797 >> 0x20)
  t159 = (v6799 >> (zext<64>(extract<7:0>(v6790)) & 0x3f))
  t160 = (v6764 | v6755)
  t161 = (v6773 ^ v6820)
  t162 = (v6822 * v6820)
  t163 = (v6833 >> 0x3c)
  t164 = (v6842 >> 0x20)
  t165 = (v6844 >> (zext<64>(extract<7:0>(v6835)) & 0x3f))
  t166 = (v6806 ^ v6784)
  t167 = (v6858 * v6771)
  t168 = (v6851 ^ v6829)
  t169 = (v6869 * v6820)
  t170 = (v6876 ^ v6865)
  t171 = (v6887 ^ v6880)
  t172 = (v6896 * v6889)
  t173 = (v6889 - v6495)
  t174 = (v6912 + v6904)
  t175 = (v6898 - v6928)
  t176 = (v6938 + v6930)
  t177 = (v6940 * v6948)
  t178 = (v6956 - v6928)
  t179 = (v6928 + v6950)
  t180 = (v6963 - v6950)
  t181 = -(v6979)
  t182 = (v6987 - v7014)
  t183 = (v7026 + v7018)
  t184 = (v6971 + v7014)
  t185 = (v7004 - v7014)
  t186 = (v7124 - v6813)
  t187 = (v7134 + v6813)
  t188 = zext<?>(v7224)
  t189 = zext<?>(v7234)
  t190 = (v7249 * v7242)
  t191 = (v7255 + v7251)
  t192 = (v7257 * v2803)
  t193 = (v7271 >> 0x1e)
  t194 = zext<?>(v7282)
  t195 = zext<?>(v7285)
  t196 = zext<?>(v7293)
  t197 = zext<?>(v7302)
  t198 = (v7303 << 0x1e)
  t199 = zext<?>(v7320)
  t200 = zext<?>(v7323)
  t201 = (v7324 | v7313)
  t202 = zext<?>(v7338)
  t203 = zext<?>(v7341)
  t204 = zext<?>(v7346)
  t205 = zext<?>(v7354)
  t206 = zext<?>(v7357)
  t207 = zext<?>(v7365)
  t208 = zext<?>(v7373)
  t209 = concat(0x0, (((~(v7392) & ~(v7396)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7400)
  t211 = zext<?>(v7409)
  t212 = zext<?>(v7418)
  t213 = zext<?>(v7426)
  t214 = concat(extract<63:8>(v7427), ((v7440 == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, ((((~(v7392) & ~(v7396)) == 1) ? 0x1 : 0x0) & ((v7440 == 1) ? 0x1 : 0x0)))
  t216 = concat(extract<63:8>(v7427), (((~(v7453) & ~(v7457)) == 1) ? 0x1 : 0x0))
  t217 = concat(extract<63:8>(v7427), ((((~(v7453) & ~(v7457)) == 1) ? 0x1 : 0x0) | ((((~(v7392) & ~(v7396)) == 1) ? 0x1 : 0x0) & ((v7440 == 1) ? 0x1 : 0x0))))
  t218 = concat(extract<63:8>(v7427), (((((~(v7453) & ~(v7457)) == 1) ? 0x1 : 0x0) | ((((~(v7392) & ~(v7396)) == 1) ? 0x1 : 0x0) & ((v7440 == 1) ? 0x1 : 0x0))) - zext<?>(v7487)))
  t219 = (v7331 & v7579)
  t220 = concat(extract<63:8>(v7427), -((((((~(v7453) & ~(v7457)) == 1) ? 0x1 : 0x0) | ((((~(v7392) & ~(v7396)) == 1) ? 0x1 : 0x0) & ((v7440 == 1) ? 0x1 : 0x0))) - zext<?>(v7487))))
  t221 = zext<?>(v7597)
  t222 = (v7598 << 0x3c)
  t223 = (v7581 | v7600)
  t224 = (v7614 - v7607)
  t225 = (v7626 + v7607)
  t226 = (v7667 - v7651)
  t227 = (v7748 ^ v6880)
  t228 = (v7757 * v7750)
  t229 = (v7763 - v7765)
  t230 = (v7775 + v7767)
  t231 = (v7759 - v7791)
  t232 = (v7807 + v7799)
  t233 = (v7809 * v7817)
  t234 = (v7827 - v7791)
  t235 = (v7791 + v7819)
  t236 = (v7834 - v7819)
  t237 = -(v7850)
  t238 = (v7858 - v7876)
  t239 = (v7888 + v7880)
  t240 = (v7842 + v7876)
  t241 = (v7866 - v7876)
  t242 = (v7957 - v6813)
  t243 = (v7967 + v6813)
  t244 = concat(0xb698ec70f90739, (0xa2 | extract<7:0>(v8025)))
  t245 = (v8034 & 0xffffffffffffff00)
  t246 = zext<?>(v8044)
  t247 = (v8045 | v8036)
  t248 = (v8025 - v8047)
  t249 = (v8062 + v8047)
  t250 = (v8087 - v7994)
  t251 = (v8097 + v8089)
  t252 = (v8111 | v6997)
  t253 = (v8118 * v8099)
  t254 = (v8125 + v7994)
  t255 = (v8003 - v8129)
  t256 = (v8145 + v8137)
  t257 = (v8281 - v8129)
  t258 = (v8301 + v8293)
  t259 = (v8266 - v8129)
  t260 = (v8341 + v8333)
  t261 = (v8367 + v8359)
  t262 = (v8402 - v8085)
  t263 = (v8412 - v8085)
  t264 = (v8515 + v8507)
  t265 = (v8517 * v8525)
  t266 = (v8533 - v8531)
  t267 = (v8543 + v8535)
  t268 = (v8559 - v8531)
  t269 = (v8569 + v8577)
  t270 = (v8531 + v8491)
  t271 = (v8619 - v8609)
  t272 = (v8629 + v8527)
  t273 = (v8661 + v8653)
  t274 = (v8696 - v8694)
  t275 = (v8706 + v8698)
  t276 = (v8765 * v8525)
  t277 = -(v8767)
  t278 = (v8779 + v8771)
  t279 = (v8771 - v8789)
  t280 = (v8763 + v8795)
  t281 = (v8823 + v8815)
  t282 = (v8857 + v8837)
  t283 = (v8877 + v8767)
  t284 = (v8885 + v8789)
  t285 = (v8933 + v8925)
  t286 = (v8935 + v6174)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v3322)
  t372 = extract<55:48>(v3322)
  t373 = extract<47:40>(v3322)
  t374 = extract<39:32>(v3322)
  t375 = extract<31:24>(v3322)
  t376 = extract<23:16>(v3322)
  t377 = extract<15:8>(v3322)
  t378 = extract<63:56>(v3335)
  t379 = extract<55:48>(v3335)
  t380 = extract<47:40>(v3335)
  t381 = extract<39:32>(v3335)
  t382 = extract<31:24>(v3335)
  t383 = extract<23:16>(v3335)
  t384 = extract<15:8>(v3335)
  t385 = extract<63:56>(v3361)
  t386 = extract<55:48>(v3361)
  t387 = extract<47:40>(v3361)
  t388 = extract<39:32>(v3361)
  t389 = extract<31:24>(v3361)
  t390 = extract<23:16>(v3361)
  t391 = extract<15:8>(v3361)
  t392 = extract<63:56>(v3387)
  t393 = extract<55:48>(v3387)
  t394 = extract<47:40>(v3387)
  t395 = extract<39:32>(v3387)
  t396 = extract<31:24>(v3387)
  t397 = extract<23:16>(v3387)
  t398 = extract<15:8>(v3387)
  t399 = extract<63:56>(v3400)
  t400 = extract<55:48>(v3400)
  t401 = extract<47:40>(v3400)
  t402 = extract<39:32>(v3400)
  t403 = extract<31:24>(v3400)
  t404 = extract<23:16>(v3400)
  t405 = extract<15:8>(v3400)
  t406 = extract<63:56>(v3413)
  t407 = extract<55:48>(v3413)
  t408 = extract<47:40>(v3413)
  t409 = extract<39:32>(v3413)
  t410 = extract<31:24>(v3413)
  t411 = extract<23:16>(v3413)
  t412 = extract<15:8>(v3413)
  t413 = extract<63:56>(v3426)
  t414 = extract<55:48>(v3426)
  t415 = extract<47:40>(v3426)
  t416 = extract<39:32>(v3426)
  t417 = extract<31:24>(v3426)
  t418 = extract<23:16>(v3426)
  t419 = extract<15:8>(v3426)
  t420 = extract<63:56>(v3439)
  t421 = extract<55:48>(v3439)
  t422 = extract<47:40>(v3439)
  t423 = extract<39:32>(v3439)
  t424 = extract<31:24>(v3439)
  t425 = extract<23:16>(v3439)
  t426 = extract<15:8>(v3439)
  t427 = extract<63:56>(v3452)
  t428 = extract<55:48>(v3452)
  t429 = extract<47:40>(v3452)
  t430 = extract<39:32>(v3452)
  t431 = extract<31:24>(v3452)
  t432 = extract<23:16>(v3452)
  t433 = extract<15:8>(v3452)
  t434 = zext<?>(v3449)
  t435 = extract<63:56>(v4625)
  t436 = extract<55:48>(v4625)
  t437 = extract<47:40>(v4625)
  t438 = extract<39:32>(v4625)
  t439 = extract<31:24>(v4618)
  t440 = extract<23:16>(v4618)
  t441 = extract<15:8>(v4618)
  t442 = (v4890 - v4897)
  t443 = (extract<31:0>(v4916) & extract<31:0>(v4826))
  t444 = extract<63:56>(v4959)
  t445 = extract<55:48>(v4959)
  t446 = extract<47:40>(v4959)
  t447 = extract<39:32>(v4959)
  t448 = extract<31:24>(v4958)
  t449 = extract<23:16>(v4958)
  t450 = extract<15:8>(v4958)
  t451 = extract<63:56>(v4988)
  t452 = extract<55:48>(v4988)
  t453 = extract<47:40>(v4988)
  t454 = extract<39:32>(v4988)
  t455 = extract<31:24>(v4988)
  t456 = extract<23:16>(v4988)
  t457 = extract<15:8>(v4988)
  t458 = extract<63:56>(v5521)
  t459 = extract<55:48>(v5521)
  t460 = extract<47:40>(v5521)
  t461 = extract<39:32>(v5521)
  t462 = extract<31:24>(v5521)
  t463 = extract<23:16>(v5521)
  t464 = extract<15:8>(v5521)
  t465 = (v5794 - v5801)
  t466 = (v5878 - v5885)
  t467 = (v5955 - v5962)
  t468 = (extract<31:0>(v5979) & extract<31:0>(v5902))
  t469 = extract<63:56>(v6047)
  t470 = extract<55:48>(v6047)
  t471 = extract<47:40>(v6047)
  t472 = extract<39:32>(v6047)
  t473 = extract<31:24>(v6047)
  t474 = extract<23:16>(v6047)
  t475 = extract<15:8>(v6047)
  t476 = extract<63:56>(v6174)
  t477 = extract<55:48>(v6174)
  t478 = extract<47:40>(v6174)
  t479 = extract<39:32>(v6174)
  t480 = extract<31:24>(v6174)
  t481 = extract<23:16>(v6174)
  t482 = extract<15:8>(v6174)
  t483 = extract<31:0>(v6420)
  t484 = (v6422 & 0x6048423)
  t485 = (v6425 + v6425)
  t486 = extract<31:0>((v6420 + v6418))
  t487 = (v6442 & 0x3fffffff)
  t488 = -(v6433)
  t489 = extract<31:0>((v6420 + v6456))
  t490 = (v6464 + 0x6048423)
  t491 = (v6467 & 0x3fffffff)
  t492 = (extract<31:0>(v6497) & 0x35963cd4)
  t493 = (v6447 - 0x6048423)
  t494 = (v6476 - v6447)
  t495 = (extract<31:0>(v6486) + extract<31:0>(v6527))
  t496 = extract<31:0>((v6547 + v6555))
  t497 = (v6557 - v6504)
  t498 = (v6562 - extract<31:0>(v6544))
  t499 = (v6557 & 0x3fffffff)
  t500 = (v6571 & 0x3fffffff)
  t501 = (v6546 & 0x3fffffff)
  t502 = (v6596 - 0x1acb1e6a)
  t503 = (v6604 - v6596)
  t504 = (v6504 | extract<31:0>(v6544))
  t505 = -(v6680)
  t506 = (v6688 & 0x3fffffff)
  t507 = ((((((v6655 == 1) ? 0x1 : 0x0) | (((v6521 == 1) ? 0x1 : 0x0) & ((v6642 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6614)) - ((((((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0) & ((v6702 == 1) ? 0x1 : 0x0)) | (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6623) & 0x8))) + 0x4)
  t508 = zext<?>(v6751)
  t509 = extract<63:56>(v7138)
  t510 = extract<55:48>(v7138)
  t511 = extract<47:40>(v7138)
  t512 = extract<39:32>(v7138)
  t513 = extract<31:24>(v7138)
  t514 = extract<23:16>(v7138)
  t515 = extract<15:8>(v7138)
  t516 = (v4958 | 0x1)
  t517 = (0x1 & v7224)
  t518 = extract<31:0>(v7273)
  t519 = (v7282 | 0x3ffff)
  t520 = (0x3ffff + extract<31:0>(v7273))
  t521 = (v7293 - v7285)
  t522 = extract<31:0>(v7269)
  t523 = (v7320 & 0x3fffffff)
  t524 = extract<31:0>((0xffffffffffffffff + v7269))
  t525 = (v7338 & 0x3fffffff)
  t526 = (v7354 & 0x3fffffff)
  t527 = (v7302 & 0x3fffffff)
  t528 = (v7341 & 0x3fffffff)
  t529 = (v7346 - v7373)
  t530 = (extract<31:0>(v7273) + extract<31:0>(v7398))
  t531 = (v7400 + 0x3ffff)
  t532 = (v7409 & 0x3fffffff)
  t533 = (v7285 + extract<31:0>(v7398))
  t534 = (v7426 & 0x3fffffff)
  t535 = (v7365 - v7418)
  t536 = (v7418 - v7357)
  t537 = extract<63:56>(v7495)
  t538 = extract<55:48>(v7495)
  t539 = extract<47:40>(v7495)
  t540 = extract<39:32>(v7495)
  t541 = extract<31:24>(v7495)
  t542 = extract<23:16>(v7495)
  t543 = extract<15:8>(v7495)
  t544 = extract<63:56>(v7521)
  t545 = extract<55:48>(v7521)
  t546 = extract<47:40>(v7521)
  t547 = extract<39:32>(v7521)
  t548 = extract<31:24>(v7521)
  t549 = extract<23:16>(v7521)
  t550 = extract<15:8>(v7521)
  t551 = extract<63:56>(v7080)
  t552 = extract<55:48>(v7080)
  t553 = extract<47:40>(v7080)
  t554 = extract<39:32>(v7080)
  t555 = extract<31:24>(v7080)
  t556 = extract<23:16>(v7080)
  t557 = extract<15:8>(v7080)
  t558 = extract<63:56>(v7265)
  t559 = extract<55:48>(v7265)
  t560 = extract<47:40>(v7265)
  t561 = extract<39:32>(v7265)
  t562 = extract<31:24>(v7265)
  t563 = extract<23:16>(v7265)
  t564 = extract<15:8>(v7265)
  t565 = -((((((~(v7453) & ~(v7457)) == 1) ? 0x1 : 0x0) | ((((~(v7392) & ~(v7396)) == 1) ? 0x1 : 0x0) & ((v7440 == 1) ? 0x1 : 0x0))) - zext<?>(v7487)))
  t566 = zext<?>(v7596)
  t567 = extract<63:56>(v7630)
  t568 = extract<55:48>(v7630)
  t569 = extract<47:40>(v7630)
  t570 = extract<39:32>(v7630)
  t571 = extract<31:24>(v7630)
  t572 = extract<23:16>(v7630)
  t573 = extract<15:8>(v7630)
  t574 = extract<63:56>(v7938)
  t575 = extract<55:48>(v7938)
  t576 = extract<47:40>(v7938)
  t577 = extract<39:32>(v7938)
  t578 = extract<31:24>(v7938)
  t579 = extract<23:16>(v7938)
  t580 = extract<15:8>(v7938)
  t581 = extract<63:56>(v7971)
  t582 = extract<55:48>(v7971)
  t583 = extract<47:40>(v7971)
  t584 = extract<39:32>(v7971)
  t585 = extract<31:24>(v7971)
  t586 = extract<23:16>(v7971)
  t587 = extract<15:8>(v7971)
  t588 = (0xa2 | extract<7:0>(v8025))
  t589 = zext<?>(v8043)
  t590 = extract<63:56>(v8066)
  t591 = extract<55:48>(v8066)
  t592 = extract<47:40>(v8066)
  t593 = extract<39:32>(v8066)
  t594 = extract<31:24>(v8066)
  t595 = extract<23:16>(v8066)
  t596 = extract<15:8>(v8066)
  t597 = extract<63:56>(v8383)
  t598 = extract<55:48>(v8383)
  t599 = extract<47:40>(v8383)
  t600 = extract<39:32>(v8383)
  t601 = extract<31:24>(v8383)
  t602 = extract<23:16>(v8383)
  t603 = extract<15:8>(v8383)
  t604 = extract<63:56>(v8470)
  t605 = extract<55:48>(v8470)
  t606 = extract<47:40>(v8470)
  t607 = extract<39:32>(v8470)
  t608 = extract<31:24>(v8470)
  t609 = extract<23:16>(v8470)
  t610 = extract<15:8>(v8470)
  t611 = extract<63:56>(v8675)
  t612 = extract<55:48>(v8675)
  t613 = extract<47:40>(v8675)
  t614 = extract<39:32>(v8675)
  t615 = extract<31:24>(v8675)
  t616 = extract<23:16>(v8675)
  t617 = extract<15:8>(v8675)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f2ce0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d96364: mov rbp, rsp
    rbp = v2770;

    // 0x140d96375: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140d9637d: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140d96385: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140d963d0: mov rax, rsi
    rax = v2878;

    // 0x140d963e1: mov rcx, rax
    rcx = v2882;

    // 0x140d963fe: mov rdi, r13
    rdi = v2805;

    // 0x140d96401: xor rdi, rdx
    rdi = v2932;

    // 0x140d96408: mov rcx, rdi
    rcx = v2943;

    // 0x140d9640f: mov rax, rdi
    rax = v2943;

    // 0x140d96416: shr rax, cl
    rax = v2958;

    // 0x140d96423: mov rbx, r13
    rbx = v2805;

    // 0x140d96426: xor rbx, r9
    rbx = v2972;

    // 0x140d9642d: mov rcx, rbx
    rcx = v2983;

    // 0x140d96434: mov r14, rbx
    r14 = v2983;

    // 0x140d9645c: mov rbx, rcx
    rbx = v3043;

    // 0x140d96470: mov rdi, r13
    rdi = v2805;

    // 0x140d96473: xor rdi, rdx
    rdi = v3063;

    // 0x140d9647a: mov rcx, rdi
    rcx = v3074;

    // 0x140d96481: mov r9, rdi
    r9 = v3074;

    // 0x140d964b1: mov rdx, r10
    rdx = v2803;

    // 0x140d964b9: or rcx, rbx
    rcx = v3050;

    // 0x140d964ca: mov rbx, r13
    rbx = v2805;

    // 0x140d964cd: xor rbx, r9
    rbx = v3180;

    // 0x140d964d4: mov rcx, rbx
    rcx = v3191;

    // 0x140d964db: mov r14, rbx
    r14 = v3191;

    // 0x140d9650d: mov rax, rcx
    rax = v3262;

    // 0x140d96520: imul r11, rax
    r11 = v2924;

    // 0x140d96524: mov r10, rax
    r10 = v3269;

    // 0x140d9652a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2856;

    // 0x140d96532: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140d9653d: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140d96546: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140d96558: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x140d96567: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140d96573: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140d96582: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x140d96591: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140d965a0: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140d965af: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140d965be: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140d965d8: mov rcx, r13
    rcx = v2805;

    // 0x140d965de: mov rdi, rsi
    rdi = v2878;

    // 0x140d965e1: sub rdi, r13
    rdi = v3488;

    // 0x140d965e4: imul rdi, r10
    rdi = v3490;

    // 0x140d965ef: mov r12, r9
    r12 = v3303;

    // 0x140d96615: mov rcx, rsi
    rcx = v3549;

    // 0x140d96628: mov r9, r11
    r9 = v3374;

    // 0x140d9663e: imul r8, r10
    r8 = v3569;

    // 0x140d96672: imul r8, r10
    r8 = v3636;

    // 0x140d96686: mov rax, qword ptr [rbp - 0x20]
    rax = v2882;

    // 0x140d9668a: mov r8, rax
    r8 = v3683;

    // 0x140d966ad: imul r9, r10
    r9 = v3697;

    // 0x140d966bc: mov rcx, qword ptr [rcx + r14]
    rcx = t1;

    // 0x140d966c8: mov rcx, qword ptr [rsi + r14]
    rcx = t1;

    // 0x140d9673d: imul rsi, r8
    rsi = v3847;

    // 0x140d9675b: imul rdi, r10
    rdi = v3874;

    // 0x140d96762: mov r9, rax
    r9 = v3935;

    // 0x140d96765: mov rcx, r13
    rcx = v2805;

    // 0x140d96776: mov rax, rcx
    rax = v3947;

    // 0x140d9677c: mov rsi, rax
    rsi = v3958;

    // 0x140d96799: mov rax, r13
    rax = v2805;

    // 0x140d967ac: add rax, rsi
    rax = v3963;

    // 0x140d967be: add rsi, rsi
    rsi = v4028;

    // 0x140d967cb: lea r9, [rax + rdi]
    r9 = v4043;

    // 0x140d967cf: mov r11, r9
    r11 = v4045;

    // 0x140d967d2: sub r9, rsi
    r9 = v4045;

    // 0x140d967d5: mov rsi, rax
    rsi = v4010;

    // 0x140d96820: mov r10, rdx
    r10 = v4155;

    // 0x140d96834: mov rdi, r13
    rdi = v2805;

    // 0x140d96837: xor rdi, rdx
    rdi = v4211;

    // 0x140d9683e: mov rcx, rdi
    rcx = v4222;

    // 0x140d96845: mov rsi, rdi
    rsi = v4222;

    // 0x140d9686d: mov rdx, r13
    rdx = v2805;

    // 0x140d96870: xor rdx, rax
    rdx = v4272;

    // 0x140d96877: mov rcx, rdx
    rcx = v4283;

    // 0x140d9687e: mov rdi, rdx
    rdi = v4283;

    // 0x140d9688b: mov r9, rdi
    r9 = v4312;

    // 0x140d96898: mov r11, r13
    r11 = v2805;

    // 0x140d9689b: xor r11, rdi
    r11 = v4321;

    // 0x140d968a2: mov rcx, r11
    rcx = v4332;

    // 0x140d968a9: mov rdx, r11
    rdx = v4332;

    // 0x140d968cb: mov rdi, r13
    rdi = v2805;

    // 0x140d968ce: xor rdi, rax
    rdi = v4383;

    // 0x140d968d5: mov rcx, rdi
    rcx = v4394;

    // 0x140d968dc: mov r11, rdi
    r11 = v4394;

    // 0x140d9690e: add rbx, r10
    rbx = v4198;

    // 0x140d96941: mov r11, r13
    r11 = v2805;

    // 0x140d96944: xor r11, rdi
    r11 = v4526;

    // 0x140d9694b: mov rcx, r11
    rcx = v4537;

    // 0x140d96952: mov rbx, r11
    rbx = v4537;

    // 0x140d9697d: mov r9, rcx
    r9 = v4598;

    // 0x140d96987: movzx ecx, byte ptr [rbp - 0xa8]
    rcx = t2;

    // 0x140d96998: mov rdi, rcx
    rdi = v4619;

    // 0x140d9699b: mov r10, rcx
    r10 = v4619;

    // 0x140d9699e: xor rdi, rdx
    rdi = t3;

    // 0x140d969a1: imul rdi, rdx
    rdi = t4;

    // 0x140d969a5: mov rcx, rdi
    rcx = v4634;

    // 0x140d969a8: shr rcx, 0x3c
    rcx = t5;

    // 0x140d969ac: mov rsi, rdi
    rsi = v4634;

    // 0x140d969af: shr rsi, 0x20
    rsi = t6;

    // 0x140d969b3: shr rsi, cl
    rsi = t7;

    // 0x140d969c0: mov rbx, r10
    rbx = v4625;

    // 0x140d969c3: xor rbx, r11
    rbx = t8;

    // 0x140d969c6: imul rbx, r11
    rbx = t9;

    // 0x140d969ca: mov rcx, rbx
    rcx = v4674;

    // 0x140d969cd: shr rcx, 0x3c
    rcx = t10;

    // 0x140d969d1: mov r14, rbx
    r14 = v4674;

    // 0x140d969d4: shr r14, 0x20
    r14 = t11;

    // 0x140d969d8: shr r14, cl
    r14 = t12;

    // 0x140d969db: xor rsi, rdi
    rsi = t13;

    // 0x140d969de: imul rsi, rdx
    rsi = t14;

    // 0x140d969e2: xor r14, rbx
    r14 = t15;

    // 0x140d969e5: imul r14, r11
    r14 = t16;

    // 0x140d969e9: xor r14, rsi
    r14 = t17;

    // 0x140d969f6: xor rdi, r14
    rdi = t18;

    // 0x140d96a03: mov r11, r10
    r11 = v4625;

    // 0x140d96a06: xor r11, rdx
    r11 = t19;

    // 0x140d96a09: imul r11, rdx
    r11 = t20;

    // 0x140d96a0d: mov rcx, r11
    rcx = v4752;

    // 0x140d96a10: shr rcx, 0x3c
    rcx = t21;

    // 0x140d96a14: mov rbx, r11
    rbx = v4752;

    // 0x140d96a17: shr rbx, 0x20
    rbx = t22;

    // 0x140d96a1b: shr rbx, cl
    rbx = t23;

    // 0x140d96a1e: xor rbx, r11
    rbx = t24;

    // 0x140d96a21: imul rbx, rdx
    rbx = t25;

    // 0x140d96a25: xor rbx, rsi
    rbx = t26;

    // 0x140d96a32: xor rcx, rbx
    rcx = t27;

    // 0x140d96a3b: or rcx, rdi
    rcx = t28;

    // 0x140d96a3e: sete dl
    rdx = t29;

    // 0x140d96a4b: mov r11, r10
    r11 = v4625;

    // 0x140d96a55: xor r11, rdi
    r11 = t30;

    // 0x140d96a58: imul r11, rdi
    r11 = t31;

    // 0x140d96a5c: mov rcx, r11
    rcx = v4850;

    // 0x140d96a5f: shr rcx, 0x3c
    rcx = t32;

    // 0x140d96a63: mov rbx, r11
    rbx = v4850;

    // 0x140d96a66: shr rbx, 0x20
    rbx = t33;

    // 0x140d96a6a: shr rbx, cl
    rbx = t34;

    // 0x140d96a6d: xor rbx, r11
    rbx = t35;

    // 0x140d96a70: imul rbx, rdi
    rbx = t36;

    // 0x140d96a74: xor rbx, rsi
    rbx = t37;

    // 0x140d96a86: sete dil
    rdi = t38;

    // 0x140d96a8a: mov r9, rdi
    r9 = v4914;

    // 0x140d96a97: mov r11, r10
    r11 = v4625;

    // 0x140d96a9a: xor r11, rdi
    r11 = t39;

    // 0x140d96a9d: imul r11, rdi
    r11 = t40;

    // 0x140d96aa1: mov rcx, r11
    rcx = v4929;

    // 0x140d96aa4: shr rcx, 0x3c
    rcx = t41;

    // 0x140d96aa8: mov r10, r11
    r10 = v4929;

    // 0x140d96aab: shr r10, 0x20
    r10 = t42;

    // 0x140d96aaf: shr r10, cl
    r10 = t43;

    // 0x140d96ab2: and r9d, edx
    r9 = t44;

    // 0x140d96ab9: xor r10, r11
    r10 = t45;

    // 0x140d96abc: imul r10, rdi
    r10 = t46;

    // 0x140d96ac0: xor r10, rsi
    r10 = t47;

    // 0x140d96aca: mov rcx, r10
    rcx = v4988;

    // 0x140d96acd: sub rcx, rax
    rcx = v5006;

    // 0x140d96ada: add r12, rcx
    r12 = t48;

    // 0x140d96ae7: mov rdi, r13
    rdi = v2805;

    // 0x140d96aea: xor rdi, rsi
    rdi = v5026;

    // 0x140d96af1: mov rcx, rdi
    rcx = v5037;

    // 0x140d96af8: mov rdx, rdi
    rdx = v5037;

    // 0x140d96b02: imul r12, r9
    r12 = t49;

    // 0x140d96b06: add r12, rax
    r12 = v5066;

    // 0x140d96b1a: mov rdi, r13
    rdi = v2805;

    // 0x140d96b1d: xor rdi, rsi
    rdi = v5089;

    // 0x140d96b24: mov rcx, rdi
    rcx = v5100;

    // 0x140d96b2b: mov rax, rdi
    rax = v5100;

    // 0x140d96b49: mov rdi, r13
    rdi = v2805;

    // 0x140d96b4c: xor rdi, rsi
    rdi = v5147;

    // 0x140d96b53: mov rcx, rdi
    rcx = v5158;

    // 0x140d96b5a: mov r11, rdi
    r11 = v5158;

    // 0x140d96b98: sub r14, r12
    r14 = t50;

    // 0x140d96ba5: imul r14, rsi
    r14 = v5234;

    // 0x140d96bbc: mov rdi, r13
    rdi = v2805;

    // 0x140d96bbf: xor rdi, rsi
    rdi = v5275;

    // 0x140d96bc6: mov rcx, rdi
    rcx = v5286;

    // 0x140d96bcd: mov r8, rdi
    r8 = v5286;

    // 0x140d96bfc: mov rdi, rsi
    rdi = v5349;

    // 0x140d96c0d: mov rsi, r13
    rsi = v2805;

    // 0x140d96c14: xor rsi, rdx
    rsi = v5369;

    // 0x140d96c1b: mov rcx, rsi
    rcx = v5391;

    // 0x140d96c22: mov r8, rsi
    r8 = v5391;

    // 0x140d96c3d: mov rax, r8
    rax = v5431;

    // 0x140d96c40: sub rax, r12
    rax = t51;

    // 0x140d96c43: sub rax, r14
    rax = t52;

    // 0x140d96c50: add r9, rax
    r9 = t53;

    // 0x140d96c5d: mov rdx, r13
    rdx = v2805;

    // 0x140d96c60: xor rdx, rax
    rdx = v5477;

    // 0x140d96c67: mov rcx, rdx
    rcx = v5488;

    // 0x140d96c6e: mov r11, rdx
    r11 = v5488;

    // 0x140d96c7c: lea rcx, [r14 + r9]
    rcx = v5255;

    // 0x140d96c84: add rcx, r12
    rcx = t54;

    // 0x140d96c91: sub r13, rcx
    r13 = t55;

    // 0x140d96cb0: mov r15, qword ptr [rbp - 0x80]
    r15 = v3750;

    // 0x140d96cb4: mov rdi, r15
    rdi = v5583;

    // 0x140d96cb7: xor rdi, rax
    rdi = t56;

    // 0x140d96cba: imul rdi, rax
    rdi = t57;

    // 0x140d96cbe: mov rcx, rdi
    rcx = v5594;

    // 0x140d96cc1: shr rcx, 0x3c
    rcx = t58;

    // 0x140d96cc5: mov rbx, rdi
    rbx = v5594;

    // 0x140d96cc8: shr rbx, 0x20
    rbx = t59;

    // 0x140d96ccc: shr rbx, cl
    rbx = t60;

    // 0x140d96ccf: mov r8, r15
    r8 = v5583;

    // 0x140d96cdc: xor r8, r10
    r8 = t61;

    // 0x140d96cdf: imul r8, r10
    r8 = t62;

    // 0x140d96ce3: mov rcx, r8
    rcx = v5634;

    // 0x140d96ce6: shr rcx, 0x3c
    rcx = t63;

    // 0x140d96cea: mov rdx, r8
    rdx = v5634;

    // 0x140d96ced: shr rdx, 0x20
    rdx = t64;

    // 0x140d96cf1: shr rdx, cl
    rdx = t65;

    // 0x140d96cf4: xor rbx, rdi
    rbx = t66;

    // 0x140d96cf7: imul rbx, rax
    rbx = t67;

    // 0x140d96cfb: xor rdx, r8
    rdx = t68;

    // 0x140d96cfe: imul rdx, r10
    rdx = t69;

    // 0x140d96d02: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2807;

    // 0x140d96d0d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2856;

    // 0x140d96d20: mov rax, qword ptr [rbp - 0x38]
    rax = v3293;

    // 0x140d96d2a: sub r11, r12
    r11 = t70;

    // 0x140d96d2d: sub r11, r14
    r11 = t71;

    // 0x140d96d30: sub r11, r9
    r11 = v5756;

    // 0x140d96d33: sub r11, r13
    r11 = v5764;

    // 0x140d96d40: add r11, rcx
    r11 = t72;

    // 0x140d96d47: xor rdx, rbx
    rdx = t73;

    // 0x140d96d5a: sete r10b
    r10 = t74;

    // 0x140d96d5e: mov rax, r15
    rax = v5583;

    // 0x140d96d6b: xor rax, rdi
    rax = t75;

    // 0x140d96d6e: imul rax, rdi
    rax = t76;

    // 0x140d96d72: mov rcx, rax
    rcx = v5831;

    // 0x140d96d75: shr rcx, 0x3c
    rcx = t77;

    // 0x140d96d79: mov rdx, rax
    rdx = v5831;

    // 0x140d96d7c: shr rdx, 0x20
    rdx = t78;

    // 0x140d96d80: shr rdx, cl
    rdx = t79;

    // 0x140d96d86: xor rdx, rax
    rdx = t80;

    // 0x140d96d89: imul rdx, rdi
    rdx = t81;

    // 0x140d96d8d: xor rdx, rbx
    rdx = t82;

    // 0x140d96d9f: sete sil
    rsi = t83;

    // 0x140d96da3: mov rax, r15
    rax = v5583;

    // 0x140d96db0: xor rax, rdi
    rax = t84;

    // 0x140d96db3: imul rax, rdi
    rax = t85;

    // 0x140d96db7: mov rcx, rax
    rcx = v5915;

    // 0x140d96dba: shr rcx, 0x3c
    rcx = t86;

    // 0x140d96dbe: mov rdx, rax
    rdx = v5915;

    // 0x140d96dc1: shr rdx, 0x20
    rdx = t87;

    // 0x140d96dc5: shr rdx, cl
    rdx = t88;

    // 0x140d96dc8: xor rdx, rax
    rdx = t89;

    // 0x140d96dcb: imul rdx, rdi
    rdx = t90;

    // 0x140d96dcf: xor rdx, rbx
    rdx = t91;

    // 0x140d96de1: sete dil
    rdi = t92;

    // 0x140d96de5: mov rax, r15
    rax = v5583;

    // 0x140d96df2: xor rax, r8
    rax = t93;

    // 0x140d96df5: imul rax, r8
    rax = t94;

    // 0x140d96df9: mov rcx, rax
    rcx = v5992;

    // 0x140d96dfc: shr rcx, 0x3c
    rcx = t95;

    // 0x140d96e00: mov rdx, rax
    rdx = v5992;

    // 0x140d96e03: shr rdx, 0x20
    rdx = t96;

    // 0x140d96e07: shr rdx, cl
    rdx = t97;

    // 0x140d96e0a: and edi, esi
    rdi = t98;

    // 0x140d96e0f: xor rdx, rax
    rdx = t99;

    // 0x140d96e12: imul rdx, r8
    rdx = t100;

    // 0x140d96e16: xor rdx, rbx
    rdx = t101;

    // 0x140d96e20: sub rdx, r12
    rdx = t102;

    // 0x140d96e23: sub rdx, r14
    rdx = t103;

    // 0x140d96e26: sub rdx, r9
    rdx = v6073;

    // 0x140d96e29: sub rdx, r13
    rdx = v6081;

    // 0x140d96e2c: sub rdx, r11
    rdx = v6089;

    // 0x140d96e39: add rcx, rdx
    rcx = t104;

    // 0x140d96e3c: add r12, qword ptr [rbp - 0xb0]
    r12 = t105;

    // 0x140d96e43: add r12, qword ptr [rbp - 0x30]
    r12 = t106;

    // 0x140d96e47: add r12, r13
    r12 = v6123;

    // 0x140d96e4a: add r12, r11
    r12 = v6131;

    // 0x140d96e57: add rax, r12
    rax = t107;

    // 0x140d96e5e: mov r9, rdi
    r9 = v6029;

    // 0x140d96e68: add rax, rcx
    rax = v6149;

    // 0x140d96e83: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2807;

    // 0x140d96e8e: mov r8, qword ptr [rbp - 0x28]
    r8 = v3322;

    // 0x140d96e92: sub r8, rax
    r8 = t108;

    // 0x140d96e9f: add r8, rsi
    r8 = t109;

    // 0x140d96ea8: or rdx, qword ptr [rbp - 0x20]
    rdx = v5349;

    // 0x140d96eb6: mov r12, rdi
    r12 = v6206;

    // 0x140d96ebf: shr r15, cl
    r15 = t110;

    // 0x140d96ec2: sub r15, rax
    r15 = t111;

    // 0x140d96ec5: sub r15, rdx
    r15 = v6300;

    // 0x140d96ec8: add r15, rsi
    r15 = t112;

    // 0x140d96ecb: sub r8, rdx
    r8 = v6235;

    // 0x140d96ece: add rdx, rax
    rdx = v6215;

    // 0x140d96ed6: sub r8, r15
    r8 = v6324;

    // 0x140d96ed9: add rdx, r15
    rdx = v6332;

    // 0x140d96ee9: or r9, qword ptr [rbp - 0x38]
    r9 = v5730;

    // 0x140d96ef5: add rcx, r8
    rcx = v6362;

    // 0x140d96f05: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3361;

    // 0x140d96f0c: mov ecx, edx
    rcx = t113;

    // 0x140d96f0e: and ecx, eax
    rcx = t114;

    // 0x140d96f10: add ecx, ecx
    rcx = t115;

    // 0x140d96f12: lea edi, [rdx + rax]
    rdi = t116;

    // 0x140d96f1b: and edi, r8d
    rdi = t117;

    // 0x140d96f1e: neg ecx
    rcx = t118;

    // 0x140d96f20: lea r13d, [rdx + rcx]
    r13 = t119;

    // 0x140d96f24: add r13d, 0x6048423
    r13 = t120;

    // 0x140d96f2b: and r13d, r8d
    r13 = t121;

    // 0x140d96f2e: mov r10, rdx
    r10 = v6420;

    // 0x140d96f31: shr r10, 0x1e
    r10 = t122;

    // 0x140d96f35: mov rsi, rdx
    rsi = v6420;

    // 0x140d96f38: mov r15, rdx
    r15 = v6420;

    // 0x140d96f3b: shr rsi, 0x1d
    rsi = t123;

    // 0x140d96f3f: and esi, 0x35963cd4
    rsi = t124;

    // 0x140d96f49: setb dl
    rdx = t125;

    // 0x140d96f51: seta cl
    rcx = t126;

    // 0x140d96f54: add r10d, edx
    r10 = t127;

    // 0x140d96f5c: lea edi, [r10 + rbx]
    rdi = t128;

    // 0x140d96f60: mov eax, edi
    rax = t128;

    // 0x140d96f62: sub edi, esi
    rdi = t129;

    // 0x140d96f64: sub edi, ecx
    rdi = t130;

    // 0x140d96f66: mov r9d, edi
    r9 = t130;

    // 0x140d96f69: shl rdi, 0x1e
    rdi = t131;

    // 0x140d96f6d: or r13, rdi
    r13 = t132;

    // 0x140d96f70: and eax, r8d
    rax = t133;

    // 0x140d96f73: and r9d, r8d
    r9 = t134;

    // 0x140d96f76: mov rdi, r15
    rdi = v6495;

    // 0x140d96f79: shr rdi, 0x3c
    rdi = t135;

    // 0x140d96f7d: mov r11, r15
    r11 = v6495;

    // 0x140d96f80: shr r11, 0x3b
    r11 = t136;

    // 0x140d96f84: and r11b, 8
    r11 = t137;

    // 0x140d96f8f: sete r10b
    r10 = t138;

    // 0x140d96f93: and dl, r10b
    rdx = t139;

    // 0x140d96f98: setb bl
    rbx = t140;

    // 0x140d96f9b: or bl, dl
    rbx = t141;

    // 0x140d96fa0: seta al
    rax = t142;

    // 0x140d96fa3: or esi, ecx
    rsi = t143;

    // 0x140d96fa5: neg esi
    rsi = t144;

    // 0x140d96fad: sete dl
    rdx = t145;

    // 0x140d96fb0: and cl, dl
    rcx = t146;

    // 0x140d96fb2: or cl, al
    rcx = t147;

    // 0x140d96fb4: or cl, r11b
    rcx = t148;

    // 0x140d96fb7: add bl, dil
    rbx = t149;

    // 0x140d96fba: sub bl, cl
    rbx = t150;

    // 0x140d96fbc: add bl, 4
    rbx = t151;

    // 0x140d96fbf: movzx edx, bl
    rdx = t152;

    // 0x140d96fc2: shl rdx, 0x3c
    rdx = t153;

    // 0x140d96fd0: and r13, rax
    r13 = t154;

    // 0x140d96fdd: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4625;

    // 0x140d96fe4: mov r10, rsi
    r10 = v6773;

    // 0x140d96fe7: xor r10, rax
    r10 = t155;

    // 0x140d96fea: imul r10, rax
    r10 = t156;

    // 0x140d96fee: mov rcx, r10
    rcx = v6784;

    // 0x140d96ff1: shr rcx, 0x3c
    rcx = t157;

    // 0x140d96ff5: mov rdi, r10
    rdi = v6784;

    // 0x140d96ff8: shr rdi, 0x20
    rdi = t158;

    // 0x140d96ffc: shr rdi, cl
    rdi = t159;

    // 0x140d96fff: or r13, rdx
    r13 = t160;

    // 0x140d9700c: xor rsi, rdx
    rsi = t161;

    // 0x140d9700f: imul rsi, rdx
    rsi = t162;

    // 0x140d97013: mov rcx, rsi
    rcx = v6829;

    // 0x140d97016: shr rcx, 0x3c
    rcx = t163;

    // 0x140d9701a: mov r8, rsi
    r8 = v6829;

    // 0x140d9701d: shr r8, 0x20
    r8 = t164;

    // 0x140d97021: shr r8, cl
    r8 = t165;

    // 0x140d97024: xor rdi, r10
    rdi = t166;

    // 0x140d97027: imul rdi, rax
    rdi = t167;

    // 0x140d9702b: xor r8, rsi
    r8 = t168;

    // 0x140d9702e: imul r8, rdx
    r8 = t169;

    // 0x140d97032: xor r8, rdi
    r8 = t170;

    // 0x140d9703f: xor rax, r8
    rax = t171;

    // 0x140d9704c: imul rcx, rax
    rcx = t172;

    // 0x140d97050: mov rdx, r15
    rdx = v6495;

    // 0x140d97053: sub rax, r15
    rax = t173;

    // 0x140d97060: add r15, rax
    r15 = t174;

    // 0x140d97063: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4598;

    // 0x140d9706e: lea rax, [r15 + rdx]
    rax = v6902;

    // 0x140d97072: sub rcx, rax
    rcx = t175;

    // 0x140d9707f: add rdx, rcx
    rdx = t176;

    // 0x140d97082: mov r10, qword ptr [rbp - 0x60]
    r10 = v4959;

    // 0x140d97086: imul rdx, r10
    rdx = t177;

    // 0x140d97097: sub rcx, rax
    rcx = t178;

    // 0x140d9709a: add rax, rdx
    rax = t179;

    // 0x140d9709d: add r15, rdx
    r15 = v6950;

    // 0x140d970a0: sub rcx, rdx
    rcx = t180;

    // 0x140d970a3: mov r12, qword ptr [rbp - 0x20]
    r12 = v5349;

    // 0x140d970a7: or r12, qword ptr [rbp - 0xa0]
    r12 = v5242;

    // 0x140d970ae: neg r15
    r15 = t181;

    // 0x140d970b1: mov rdx, r15
    rdx = v7004;

    // 0x140d970b4: imul rdx, r12
    rdx = v7012;

    // 0x140d970b8: sub rcx, rdx
    rcx = t182;

    // 0x140d970c5: add r9, rcx
    r9 = t183;

    // 0x140d970c8: add rax, rdx
    rax = t184;

    // 0x140d970cb: sub r15, rdx
    r15 = t185;

    // 0x140d970ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v5711;

    // 0x140d970d6: add rax, r9
    rax = v7036;

    // 0x140d970d9: sub r15, r9
    r15 = v7044;

    // 0x140d970dc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6370;

    // 0x140d970e4: add r15, rax
    r15 = v7058;

    // 0x140d970e7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3240;

    // 0x140d970ee: or rdi, qword ptr [rbp - 0x48]
    rdi = v3134;

    // 0x140d970f2: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2826;

    // 0x140d970f9: or r14, rcx
    r14 = v7097;

    // 0x140d970fc: or r14, rdx
    r14 = v7099;

    // 0x140d97103: mov rax, qword ptr [rbp - 0x68]
    rax = v3335;

    // 0x140d97107: sub rax, r13
    rax = t186;

    // 0x140d9710a: imul rax, r14
    rax = v7126;

    // 0x140d9710e: add rax, r13
    rax = t187;

    // 0x140d97115: mov rax, qword ptr [rbp - 0x58]
    rax = v2805;

    // 0x140d97119: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3348;

    // 0x140d9711d: sub rdx, rax
    rdx = v7159;

    // 0x140d97120: imul rdx, r14
    rdx = v7161;

    // 0x140d97124: add rdx, rax
    rdx = v7169;

    // 0x140d9712b: or rdi, qword ptr [rbp - 0x110]
    rdi = v3043;

    // 0x140d9713c: or eax, r10d
    rax = t44;

    // 0x140d9713f: or eax, r12d
    rax = t188;

    // 0x140d97145: and ecx, eax
    rcx = t189;

    // 0x140d97147: or ecx, dword ptr [rbp - 0x88]
    rcx = t189;

    // 0x140d97157: imul rax, rcx
    rax = t190;

    // 0x140d97165: add r10, rax
    r10 = t191;

    // 0x140d97168: imul r10, qword ptr [rbp - 0x118]
    r10 = t192;

    // 0x140d97170: mov rax, qword ptr [rbp - 0x80]
    rax = v3750;

    // 0x140d97174: mov rdx, rax
    rdx = v7269;

    // 0x140d97177: shr rdx, 0x1e
    rdx = t193;

    // 0x140d97181: mov ecx, edx
    rcx = t194;

    // 0x140d97183: or ecx, r9d
    rcx = t195;

    // 0x140d97186: add r9d, edx
    r9 = t196;

    // 0x140d97189: sub r9d, ecx
    r9 = t197;

    // 0x140d9718c: mov edi, r9d
    rdi = t197;

    // 0x140d9718f: shl r9, 0x1e
    r9 = t198;

    // 0x140d97193: mov ebx, eax
    rbx = t199;

    // 0x140d97195: and ebx, 0x3fffffff
    rbx = t200;

    // 0x140d9719b: or rbx, r9
    rbx = t201;

    // 0x140d9719e: mov r9d, eax
    r9 = t202;

    // 0x140d971a1: lea r11d, [rax - 1]
    r11 = t203;

    // 0x140d971aa: and r9d, eax
    r9 = t204;

    // 0x140d971ad: mov esi, edx
    rsi = t205;

    // 0x140d971af: and esi, eax
    rsi = t206;

    // 0x140d971b1: and edi, eax
    rdi = t207;

    // 0x140d971b3: and r11d, eax
    r11 = t208;

    // 0x140d971c1: seta al
    rax = t209;

    // 0x140d971c4: add edx, eax
    rdx = t210;

    // 0x140d971c6: add edx, 0x3ffff
    rdx = t211;

    // 0x140d971cc: and edx, r14d
    rdx = t212;

    // 0x140d971cf: add ecx, eax
    rcx = t213;

    // 0x140d971d7: sete cl
    rcx = t214;

    // 0x140d971da: and al, cl
    rax = t215;

    // 0x140d971de: seta cl
    rcx = t216;

    // 0x140d971e1: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3894;

    // 0x140d971e8: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3977;

    // 0x140d971ef: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4463;

    // 0x140d971fa: or cl, al
    rcx = t217;

    // 0x140d971fe: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x140d97205: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6174;

    // 0x140d9720c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6392;

    // 0x140d97214: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7138;

    // 0x140d9721c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7173;

    // 0x140d97232: mov r15, rax
    r15 = v7493;

    // 0x140d97235: sbb cl, 0
    rcx = t218;

    // 0x140d97242: and rbx, rax
    rbx = t219;

    // 0x140d97245: neg cl
    rcx = t220;

    // 0x140d97247: movzx eax, cl
    rax = t221;

    // 0x140d9724a: shl rax, 0x3c
    rax = t222;

    // 0x140d9724e: or rbx, rax
    rbx = t223;

    // 0x140d97251: mov rax, qword ptr [rbp - 0x120]
    rax = v3387;

    // 0x140d97258: sub rax, rbx
    rax = t224;

    // 0x140d9725b: mov r14, qword ptr [rbp - 0x48]
    r14 = v7106;

    // 0x140d9725f: imul rax, r14
    rax = v7616;

    // 0x140d97263: add rax, rbx
    rax = t225;

    // 0x140d9726d: mov rax, qword ptr [rbp - 0x58]
    rax = v2805;

    // 0x140d97271: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4155;

    // 0x140d9727b: mov rcx, rax
    rcx = v7653;

    // 0x140d97283: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3361;

    // 0x140d9728a: sub rsi, rdx
    rsi = t226;

    // 0x140d9728d: add rdx, rcx
    rdx = v7651;

    // 0x140d97290: sub rsi, rcx
    rsi = v7669;

    // 0x140d97293: sub rax, rcx
    rax = v7653;

    // 0x140d97296: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5711;

    // 0x140d9729e: add rdx, rsi
    rdx = v7677;

    // 0x140d972a1: sub rax, rsi
    rax = v7693;

    // 0x140d972a4: mov r11, qword ptr [rbp - 0x10]
    r11 = v6370;

    // 0x140d972ac: add rax, rdx
    rax = v7707;

    // 0x140d972c0: xor rax, r8
    rax = t227;

    // 0x140d972cd: imul rcx, rax
    rcx = t228;

    // 0x140d972d1: mov rdx, rax
    rdx = v7750;

    // 0x140d972d4: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3400;

    // 0x140d972db: sub rdx, rsi
    rdx = t229;

    // 0x140d972e8: add rax, rdx
    rax = t230;

    // 0x140d972eb: mov r10, qword ptr [rbp - 0x90]
    r10 = v4598;

    // 0x140d972f6: add rsi, rax
    rsi = v7765;

    // 0x140d972f9: sub rcx, rsi
    rcx = t231;

    // 0x140d97306: add rdx, rcx
    rdx = t232;

    // 0x140d97309: mov r9, qword ptr [rbp - 0x60]
    r9 = v4959;

    // 0x140d9730d: imul rdx, r9
    rdx = t233;

    // 0x140d9731b: mov r8, qword ptr [rbp - 0x50]
    r8 = v2807;

    // 0x140d97322: sub rcx, rsi
    rcx = t234;

    // 0x140d97325: add rsi, rdx
    rsi = t235;

    // 0x140d97328: add rax, rdx
    rax = v7819;

    // 0x140d9732b: sub rcx, rdx
    rcx = t236;

    // 0x140d9732e: neg rax
    rax = t237;

    // 0x140d97331: mov rdx, rax
    rdx = v7866;

    // 0x140d97334: imul rdx, r12
    rdx = v7874;

    // 0x140d97338: sub rcx, rdx
    rcx = t238;

    // 0x140d97345: add rdi, rcx
    rdi = t239;

    // 0x140d97348: add rsi, rdx
    rsi = t240;

    // 0x140d9734b: sub rax, rdx
    rax = t241;

    // 0x140d97352: add rsi, rdi
    rsi = v7898;

    // 0x140d97355: sub rax, rdi
    rax = v7906;

    // 0x140d9735c: add rax, rsi
    rax = v7918;

    // 0x140d97366: mov rax, qword ptr [rbp - 0x140]
    rax = v3413;

    // 0x140d9736d: sub rax, r13
    rax = t242;

    // 0x140d97370: imul rax, r14
    rax = v7959;

    // 0x140d97374: add rax, r13
    rax = t243;

    // 0x140d97388: mov rax, r8
    rax = v7825;

    // 0x140d9739f: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3426;

    // 0x140d973a6: or al, dil
    rax = t244;

    // 0x140d973a9: mov rsi, rdi
    rsi = v8025;

    // 0x140d973ac: and rsi, 0xffffffffffffff00
    rsi = t245;

    // 0x140d973b3: movzx eax, al
    rax = t246;

    // 0x140d973b6: or rax, rsi
    rax = t247;

    // 0x140d973b9: sub rdi, rax
    rdi = t248;

    // 0x140d973bc: imul rdi, r14
    rdi = v8054;

    // 0x140d973c0: add rdi, rax
    rdi = t249;

    // 0x140d973ca: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3439;

    // 0x140d973d1: mov rax, r11
    rax = v8085;

    // 0x140d973d4: sub rax, rdx
    rax = t250;

    // 0x140d973e1: add rsi, rax
    rsi = t251;

    // 0x140d973e4: mov rax, r10
    rax = v7785;

    // 0x140d973e7: mov r13, r10
    r13 = v7785;

    // 0x140d973ea: or rax, r9
    rax = v7817;

    // 0x140d973ed: or rax, r12
    rax = t252;

    // 0x140d973f0: imul rax, rsi
    rax = t253;

    // 0x140d973f4: add rax, rdx
    rax = t254;

    // 0x140d973f7: sub rcx, rax
    rcx = t255;

    // 0x140d97404: add rdx, rcx
    rdx = t256;

    // 0x140d97411: mov r10, qword ptr [rbp - 0x58]
    r10 = v2805;

    // 0x140d97415: mov r8, r10
    r8 = v8157;

    // 0x140d97418: xor r8, rsi
    r8 = v8155;

    // 0x140d9741f: mov rcx, r8
    rcx = v8168;

    // 0x140d97426: mov rdi, r8
    rdi = v8168;

    // 0x140d9743d: xor r10, r8
    r10 = v8204;

    // 0x140d97444: mov rcx, r10
    rcx = v8213;

    // 0x140d9744b: mov r9, r10
    r9 = v8213;

    // 0x140d97470: mov r14, rbx
    r14 = v7701;

    // 0x140d97485: sub rsi, rax
    rsi = t257;

    // 0x140d97488: sub rsi, rdx
    rsi = v8285;

    // 0x140d97495: add rdi, rsi
    rdi = t258;

    // 0x140d97498: mov r10, qword ptr [rbp - 0x38]
    r10 = v5730;

    // 0x140d974a0: sub rcx, rax
    rcx = t259;

    // 0x140d974a3: sub rcx, rdx
    rcx = v8317;

    // 0x140d974a6: sub rcx, rdi
    rcx = v8325;

    // 0x140d974b3: add rsi, rcx
    rsi = t260;

    // 0x140d974b6: add rdx, rax
    rdx = v8129;

    // 0x140d974b9: add rdx, rdi
    rdx = v8351;

    // 0x140d974c6: add rax, rdx
    rax = t261;

    // 0x140d974c9: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6029;

    // 0x140d974d4: add rax, rsi
    rax = v8369;

    // 0x140d974de: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3452;

    // 0x140d974e5: sub rcx, r11
    rcx = t262;

    // 0x140d974e8: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3767;

    // 0x140d974ef: sub rdx, r11
    rdx = t263;

    // 0x140d974f2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6252;

    // 0x140d974fa: lea rax, [rsi + r11]
    rax = v8085;

    // 0x140d974fe: sub rdx, rsi
    rdx = v8414;

    // 0x140d97501: sub rcx, rsi
    rcx = v8404;

    // 0x140d97508: add rax, rdx
    rax = v8428;

    // 0x140d9750b: sub rcx, rdx
    rcx = v8438;

    // 0x140d97513: add rcx, rax
    rcx = v8450;

    // 0x140d97527: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3309;

    // 0x140d97535: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4988;

    // 0x140d9753c: sub rdx, rax
    rdx = v8505;

    // 0x140d97549: add rcx, rdx
    rcx = t264;

    // 0x140d9754c: mov r12, qword ptr [rbp - 0x60]
    r12 = v4959;

    // 0x140d97550: imul rcx, r12
    rcx = t265;

    // 0x140d97554: lea rsi, [rax + rcx]
    rsi = v8527;

    // 0x140d97558: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5431;

    // 0x140d9755f: sub rdi, rsi
    rdi = t266;

    // 0x140d9756c: add rdx, rdi
    rdx = t267;

    // 0x140d9756f: mov r9, qword ptr [rbp - 0x20]
    r9 = v5349;

    // 0x140d97577: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5563;

    // 0x140d9757e: sub rdi, rsi
    rdi = t268;

    // 0x140d97581: sub rdi, rdx
    rdi = v8561;

    // 0x140d9758e: add rdi, r11
    rdi = t269;

    // 0x140d97595: mov r11, r10
    r11 = v8311;

    // 0x140d97598: add rsi, r8
    rsi = t270;

    // 0x140d9759b: add rsi, rdx
    rsi = v8593;

    // 0x140d9759e: add rsi, rdi
    rsi = v8601;

    // 0x140d975a1: mov r10, rdi
    r10 = v8587;

    // 0x140d975ae: sub rdi, rsi
    rdi = t271;

    // 0x140d975b1: add rax, r8
    rax = v8491;

    // 0x140d975b4: add rax, rcx
    rax = t272;

    // 0x140d975b7: add rax, rdx
    rax = v8637;

    // 0x140d975ba: add rax, r10
    rax = v8645;

    // 0x140d975c7: add rcx, rax
    rcx = t273;

    // 0x140d975ce: add rcx, rdi
    rcx = v8663;

    // 0x140d975d8: mov rax, qword ptr [rbp - 0x128]
    rax = v4482;

    // 0x140d975df: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6047;

    // 0x140d975e6: sub rdx, rax
    rdx = t274;

    // 0x140d975f3: add rcx, rdx
    rcx = t275;

    // 0x140d97618: add rdx, rcx
    rdx = v8726;

    // 0x140d9762c: lea rsi, [rax + rcx]
    rsi = v8763;

    // 0x140d97630: imul rsi, r12
    rsi = t276;

    // 0x140d97634: sub rax, rsi
    rax = t277;

    // 0x140d97641: add rdi, rax
    rdi = t278;

    // 0x140d97644: imul rdi, qword ptr [rbp - 0xa0]
    rdi = v8781;

    // 0x140d9764c: mov rdx, r13
    rdx = v8109;

    // 0x140d9764f: sub rax, rdi
    rax = t279;

    // 0x140d97652: add rcx, rax
    rcx = t280;

    // 0x140d97659: sub rax, rcx
    rax = v8795;

    // 0x140d97666: add r8, rax
    r8 = t281;

    // 0x140d9767b: sub rax, r8
    rax = v8815;

    // 0x140d9767e: mov r10, r11
    r10 = v8591;

    // 0x140d97685: sub rax, r10
    rax = v8843;

    // 0x140d97688: add rax, r9
    rax = t282;

    // 0x140d9768f: add rdx, qword ptr [rbp - 0x78]
    rdx = v3374;

    // 0x140d97693: add rdx, rsi
    rdx = t283;

    // 0x140d97696: add rdx, rdi
    rdx = t284;

    // 0x140d97699: add rdx, rcx
    rdx = v8893;

    // 0x140d9769c: add rdx, r8
    rdx = v8901;

    // 0x140d9769f: add rdx, r10
    rdx = v8909;

    // 0x140d976a2: add rdx, rax
    rdx = v8917;

    // 0x140d976af: add rax, rdx
    rax = t285;

    // 0x140d976b2: add rax, qword ptr [rbp - 0x30]
    rax = t286;

    // 0x140d976b6: mov r12, r15
    r12 = v7569;

    // 0x140d976c0: pop rbp
    rbp = v2057;

    // 0x140415e4d: mov rsp, r12
    rsp = v8951;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7508;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7521;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7534;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7080;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7630;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7729;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7938;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7971;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8066;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8383;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140415e5d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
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
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x140400613: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f2cf1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f2d02: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d96363: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d9636e: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140d96399: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe8562d56095d29a1;

    // 0x140d9639f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2826;

    // 0x140d963b2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe8562d56095d29a2;

    // 0x140d963b8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x140d963d6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2882;

    // 0x140d963da: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2803;

    // 0x140d9645f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3043;

    // 0x140d96495: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3019;

    // 0x140d964a6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3134;

    // 0x140d964fc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3240;

    // 0x140d96536: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x49;
    *(uint8_t*)0x7fff001fed86 = 0x8;
    *(uint8_t*)0x7fff001fed85 = 0x34;
    *(uint8_t*)0x7fff001fed84 = 0x2d;
    *(uint8_t*)0x7fff001fed83 = 0x56;
    *(uint8_t*)0x7fff001fed82 = 0x9d;
    *(uint8_t*)0x7fff001fed81 = 0x49;
    *(uint64_t*)0x7fff001fed80 = v3309;

    // 0x140d96542: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t371;
    *(uint8_t*)0x7fff001fee0e = t372;
    *(uint8_t*)0x7fff001fee0d = t373;
    *(uint8_t*)0x7fff001fee0c = t374;
    *(uint8_t*)0x7fff001fee0b = t375;
    *(uint8_t*)0x7fff001fee0a = t376;
    *(uint8_t*)0x7fff001fee09 = t377;
    *(uint64_t*)0x7fff001fee08 = v3322;

    // 0x140d9654b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t378;
    *(uint8_t*)0x7fff001fedce = t379;
    *(uint8_t*)0x7fff001fedcd = t380;
    *(uint8_t*)0x7fff001fedcc = t381;
    *(uint8_t*)0x7fff001fedcb = t382;
    *(uint8_t*)0x7fff001fedca = t383;
    *(uint8_t*)0x7fff001fedc9 = t384;
    *(uint64_t*)0x7fff001fedc8 = v3335;

    // 0x140d96554: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3348;

    // 0x140d96560: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t385;
    *(uint8_t*)0x7fff001fed9e = t386;
    *(uint8_t*)0x7fff001fed9d = t387;
    *(uint8_t*)0x7fff001fed9c = t388;
    *(uint8_t*)0x7fff001fed9b = t389;
    *(uint8_t*)0x7fff001fed9a = t390;
    *(uint8_t*)0x7fff001fed99 = t391;
    *(uint64_t*)0x7fff001fed98 = v3361;

    // 0x140d9656f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3374;

    // 0x140d9657b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t392;
    *(uint8_t*)0x7fff001fed16 = t393;
    *(uint8_t*)0x7fff001fed15 = t394;
    *(uint8_t*)0x7fff001fed14 = t395;
    *(uint8_t*)0x7fff001fed13 = t396;
    *(uint8_t*)0x7fff001fed12 = t397;
    *(uint8_t*)0x7fff001fed11 = t398;
    *(uint64_t*)0x7fff001fed10 = v3387;

    // 0x140d9658a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t399;
    *(uint8_t*)0x7fff001fecfe = t400;
    *(uint8_t*)0x7fff001fecfd = t401;
    *(uint8_t*)0x7fff001fecfc = t402;
    *(uint8_t*)0x7fff001fecfb = t403;
    *(uint8_t*)0x7fff001fecfa = t404;
    *(uint8_t*)0x7fff001fecf9 = t405;
    *(uint64_t*)0x7fff001fecf8 = v3400;

    // 0x140d96599: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t406;
    *(uint8_t*)0x7fff001fecf6 = t407;
    *(uint8_t*)0x7fff001fecf5 = t408;
    *(uint8_t*)0x7fff001fecf4 = t409;
    *(uint8_t*)0x7fff001fecf3 = t410;
    *(uint8_t*)0x7fff001fecf2 = t411;
    *(uint8_t*)0x7fff001fecf1 = t412;
    *(uint64_t*)0x7fff001fecf0 = v3413;

    // 0x140d965a8: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t413;
    *(uint8_t*)0x7fff001fecee = t414;
    *(uint8_t*)0x7fff001feced = t415;
    *(uint8_t*)0x7fff001fecec = t416;
    *(uint8_t*)0x7fff001feceb = t417;
    *(uint8_t*)0x7fff001fecea = t418;
    *(uint8_t*)0x7fff001fece9 = t419;
    *(uint64_t*)0x7fff001fece8 = v3426;

    // 0x140d965b7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t420;
    *(uint8_t*)0x7fff001fed8e = t421;
    *(uint8_t*)0x7fff001fed8d = t422;
    *(uint8_t*)0x7fff001fed8c = t423;
    *(uint8_t*)0x7fff001fed8b = t424;
    *(uint8_t*)0x7fff001fed8a = t425;
    *(uint8_t*)0x7fff001fed89 = t426;
    *(uint64_t*)0x7fff001fed88 = v3439;

    // 0x140d965c6: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t427;
    *(uint8_t*)0x7fff001fecde = t428;
    *(uint8_t*)0x7fff001fecdd = t429;
    *(uint8_t*)0x7fff001fecdc = t430;
    *(uint8_t*)0x7fff001fecdb = t431;
    *(uint8_t*)0x7fff001fecda = t432;
    *(uint8_t*)0x7fff001fecd9 = t433;
    *(uint64_t*)0x7fff001fecd8 = v3452;

    // 0x140d965d4: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001fecd7 = t420;
    *(uint8_t*)0x7fff001fecd6 = t421;
    *(uint8_t*)0x7fff001fecd5 = t422;
    *(uint8_t*)0x7fff001fecd4 = t423;
    *(uint8_t*)0x7fff001fecd3 = t424;
    *(uint8_t*)0x7fff001fecd2 = t425;
    *(uint8_t*)0x7fff001fecd1 = t426;
    *(uint64_t*)0x7fff001fecd0 = v3439;

    // 0x140d96601: mov dword ptr [rdi + r14], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x30670e4e;

    // 0x140d966b1: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3293;

    // 0x140d966c0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = v3468;
    *(uint8_t*)0x7fff001fedb6 = v3469;
    *(uint8_t*)0x7fff001fedb5 = v3470;
    *(uint8_t*)0x7fff001fedb4 = v3471;
    *(uint8_t*)0x7fff001fedb3 = v3534;
    *(uint8_t*)0x7fff001fedb2 = v3535;
    *(uint8_t*)0x7fff001fedb1 = v3536;
    *(uint64_t*)0x7fff001fedb0 = v3750;

    // 0x140d966cc: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = v3468;
    *(uint8_t*)0x7fff001fece6 = v3469;
    *(uint8_t*)0x7fff001fece5 = v3470;
    *(uint8_t*)0x7fff001fece4 = v3471;
    *(uint8_t*)0x7fff001fece3 = v3534;
    *(uint8_t*)0x7fff001fece2 = v3535;
    *(uint8_t*)0x7fff001fece1 = v3536;
    *(uint64_t*)0x7fff001fece0 = v3767;

    // 0x140d966d7: mov qword ptr [r8 + r14], rbx
    *(uint8_t*)0x7fff001fecd7 = t385;
    *(uint8_t*)0x7fff001fecd6 = t386;
    *(uint8_t*)0x7fff001fecd5 = t387;
    *(uint8_t*)0x7fff001fecd4 = t388;
    *(uint8_t*)0x7fff001fecd3 = t389;
    *(uint8_t*)0x7fff001fecd2 = t390;
    *(uint8_t*)0x7fff001fecd1 = t391;
    *(uint64_t*)0x7fff001fecd0 = v3361;

    // 0x140d966e5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5e1d6941adb0a3f3;

    // 0x140d966f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5e1d6941adb0a3f4;

    // 0x140d96744: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3894;

    // 0x140d96788: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3977;

    // 0x140d967ed: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d967f6: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d96815: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0xb6;
    *(uint8_t*)0x7fff001fede6 = 0x98;
    *(uint8_t*)0x7fff001fede5 = 0xec;
    *(uint8_t*)0x7fff001fede4 = 0x70;
    *(uint8_t*)0x7fff001fede3 = 0xf9;
    *(uint8_t*)0x7fff001fede2 = 0x7;
    *(uint8_t*)0x7fff001fede1 = 0x39;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x140d96823: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x46;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x54;
    *(uint8_t*)0x7fff001fed4c = 0x5b;
    *(uint8_t*)0x7fff001fed4b = 0x62;
    *(uint8_t*)0x7fff001fed4a = 0x92;
    *(uint8_t*)0x7fff001fed49 = 0x1b;
    *(uint64_t*)0x7fff001fed48 = v4155;

    // 0x140d96911: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x46;
    *(uint8_t*)0x7fff001fed5e = 0x50;
    *(uint8_t*)0x7fff001fed5d = 0x54;
    *(uint8_t*)0x7fff001fed5c = 0x5b;
    *(uint8_t*)0x7fff001fed5b = 0x62;
    *(uint8_t*)0x7fff001fed5a = 0x92;
    *(uint8_t*)0x7fff001fed59 = 0x1b;
    *(uint64_t*)0x7fff001fed58 = v4463;

    // 0x140d9691b: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0xf1;
    *(uint8_t*)0x7fff001fed0e = 0xd2;
    *(uint8_t*)0x7fff001fed0d = 0x79;
    *(uint8_t*)0x7fff001fed0c = 0xcc;
    *(uint8_t*)0x7fff001fed0b = 0x6f;
    *(uint8_t*)0x7fff001fed0a = 0x8d;
    *(uint8_t*)0x7fff001fed09 = 0x7e;
    *(uint64_t*)0x7fff001fed08 = v4482;

    // 0x140d96970: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x659048a9efed620e;

    // 0x140d96980: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4598;

    // 0x140d96987: movzx ecx, byte ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t434;

    // 0x140d96a4e: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v4625;

    // 0x140d96a83: cmp rbx, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x140d96ab2: and r9d, edx
    *(bytes<0>*)<sym> = t443;

    // 0x140d96ab5: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t444;
    *(uint8_t*)0x7fff001fedd6 = t445;
    *(uint8_t*)0x7fff001fedd5 = t446;
    *(uint8_t*)0x7fff001fedd4 = t447;
    *(uint8_t*)0x7fff001fedd3 = t448;
    *(uint8_t*)0x7fff001fedd2 = t449;
    *(uint8_t*)0x7fff001fedd1 = t450;
    *(uint64_t*)0x7fff001fedd0 = v4959;

    // 0x140d96ac3: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t451;
    *(uint8_t*)0x7fff001fed46 = t452;
    *(uint8_t*)0x7fff001fed45 = t453;
    *(uint8_t*)0x7fff001fed44 = t454;
    *(uint8_t*)0x7fff001fed43 = t455;
    *(uint8_t*)0x7fff001fed42 = t456;
    *(uint8_t*)0x7fff001fed41 = t457;
    *(uint64_t*)0x7fff001fed40 = v4988;

    // 0x140d96b9e: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5242;

    // 0x140d96beb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe0dafec6276fb316;

    // 0x140d96bff: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5349;

    // 0x140d96c10: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x140d96c36: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x45;
    *(uint8_t*)0x7fff001fed56 = 0xf2;
    *(uint8_t*)0x7fff001fed55 = 0xc8;
    *(uint8_t*)0x7fff001fed54 = 0x32;
    *(uint8_t*)0x7fff001fed53 = 0x1f;
    *(uint8_t*)0x7fff001fed52 = 0xb;
    *(uint8_t*)0x7fff001fed51 = 0xb0;
    *(uint64_t*)0x7fff001fed50 = v5431;

    // 0x140d96c80: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t458;
    *(uint8_t*)0x7fff001fee06 = t459;
    *(uint8_t*)0x7fff001fee05 = t460;
    *(uint8_t*)0x7fff001fee04 = t461;
    *(uint8_t*)0x7fff001fee03 = t462;
    *(uint8_t*)0x7fff001fee02 = t463;
    *(uint8_t*)0x7fff001fee01 = t464;
    *(uint64_t*)0x7fff001fee00 = v5521;

    // 0x140d96c9f: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xb0;
    *(uint8_t*)0x7fff001fed66 = 0x9b;
    *(uint8_t*)0x7fff001fed65 = 0x26;
    *(uint8_t*)0x7fff001fed64 = 0xf0;
    *(uint8_t*)0x7fff001fed63 = 0x3b;
    *(uint8_t*)0x7fff001fed62 = 0xcb;
    *(uint8_t*)0x7fff001fed61 = 0x6b;
    *(uint64_t*)0x7fff001fed60 = v5563;

    // 0x140d96d0a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x16;

    // 0x140d96d18: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5711;

    // 0x140d96d26: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5730;

    // 0x140d96d57: cmp rdx, rcx
    *(bytes<0>*)<sym> = t465;

    // 0x140d96d9c: cmp rdx, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x140d96dde: cmp rdx, rax
    *(bytes<0>*)<sym> = t467;

    // 0x140d96e0a: and edi, esi
    *(bytes<0>*)<sym> = t468;

    // 0x140d96e19: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t469;
    *(uint8_t*)0x7fff001fed6e = t470;
    *(uint8_t*)0x7fff001fed6d = t471;
    *(uint8_t*)0x7fff001fed6c = t472;
    *(uint8_t*)0x7fff001fed6b = t473;
    *(uint8_t*)0x7fff001fed6a = t474;
    *(uint8_t*)0x7fff001fed69 = t475;
    *(uint64_t*)0x7fff001fed68 = v6047;

    // 0x140d96e61: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6029;

    // 0x140d96e6b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t476;
    *(uint8_t*)0x7fff001fee06 = t477;
    *(uint8_t*)0x7fff001fee05 = t478;
    *(uint8_t*)0x7fff001fee04 = t479;
    *(uint8_t*)0x7fff001fee03 = t480;
    *(uint8_t*)0x7fff001fee02 = t481;
    *(uint8_t*)0x7fff001fee01 = t482;
    *(uint64_t*)0x7fff001fee00 = v6174;

    // 0x140d96eac: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6252;

    // 0x140d96eed: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6370;

    // 0x140d96ef8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x11;
    *(uint8_t*)0x7fff001fedf1 = 0x38;
    *(uint64_t*)0x7fff001fedf0 = v6392;

    // 0x140d96f0c: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x140d96f0e: and ecx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x140d96f10: add ecx, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x140d96f12: lea edi, [rdx + rax]
    *(bytes<0>*)<sym> = t486;

    // 0x140d96f1b: and edi, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x140d96f1e: neg ecx
    *(bytes<0>*)<sym> = t488;

    // 0x140d96f20: lea r13d, [rdx + rcx]
    *(bytes<0>*)<sym> = t489;

    // 0x140d96f24: add r13d, 0x6048423
    *(bytes<0>*)<sym> = t490;

    // 0x140d96f2b: and r13d, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x140d96f3f: and esi, 0x35963cd4
    *(bytes<0>*)<sym> = t492;

    // 0x140d96f47: cmp edi, eax
    *(bytes<0>*)<sym> = t493;

    // 0x140d96f4e: cmp r13d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x140d96f54: add r10d, edx
    *(bytes<0>*)<sym> = t495;

    // 0x140d96f5c: lea edi, [r10 + rbx]
    *(bytes<0>*)<sym> = t496;

    // 0x140d96f62: sub edi, esi
    *(bytes<0>*)<sym> = t497;

    // 0x140d96f64: sub edi, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x140d96f70: and eax, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x140d96f73: and r9d, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x140d96f88: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t501;

    // 0x140d96f96: cmp eax, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x140d96f9d: cmp r9d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x140d96fa3: or esi, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x140d96fa5: neg esi
    *(bytes<0>*)<sym> = t505;

    // 0x140d96fa7: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t506;

    // 0x140d96fbf: movzx edx, bl
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x140d970ff: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7106;

    // 0x140d97111: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t509;
    *(uint8_t*)0x7fff001fedce = t510;
    *(uint8_t*)0x7fff001fedcd = t511;
    *(uint8_t*)0x7fff001fedcc = t512;
    *(uint8_t*)0x7fff001fedcb = t513;
    *(uint8_t*)0x7fff001fedca = t514;
    *(uint8_t*)0x7fff001fedc9 = t515;
    *(uint64_t*)0x7fff001fedc8 = v7138;

    // 0x140d97127: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v7173;

    // 0x140d9713f: or eax, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x140d97145: and ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140d97181: mov ecx, edx
    *(bytes<0>*)<sym> = t518;

    // 0x140d97183: or ecx, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x140d97186: add r9d, edx
    *(bytes<0>*)<sym> = t520;

    // 0x140d97189: sub r9d, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x140d97193: mov ebx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x140d97195: and ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t523;

    // 0x140d9719e: mov r9d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x140d971a1: lea r11d, [rax - 1]
    *(bytes<0>*)<sym> = t524;

    // 0x140d971aa: and r9d, eax
    *(bytes<0>*)<sym> = t525;

    // 0x140d971ad: mov esi, edx
    *(bytes<0>*)<sym> = t518;

    // 0x140d971af: and esi, eax
    *(bytes<0>*)<sym> = t526;

    // 0x140d971b1: and edi, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140d971b3: and r11d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x140d971be: cmp r9d, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x140d971c4: add edx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x140d971c6: add edx, 0x3ffff
    *(bytes<0>*)<sym> = t531;

    // 0x140d971cc: and edx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x140d971cf: add ecx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x140d971d1: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t534;

    // 0x140d971dc: cmp edi, edx
    *(bytes<0>*)<sym> = t535;

    // 0x140d971f6: mov qword ptr [r9 + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v7465;

    // 0x140d971fc: cmp edx, esi
    *(bytes<0>*)<sym> = t536;

    // 0x140d97209: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v7495;

    // 0x140d97210: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x11;
    *(uint8_t*)0x7fff001fee49 = 0x38;
    *(uint64_t*)0x7fff001fee48 = v7508;

    // 0x140d97218: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t544;
    *(uint8_t*)0x7fff001fee76 = t545;
    *(uint8_t*)0x7fff001fee75 = t546;
    *(uint8_t*)0x7fff001fee74 = t547;
    *(uint8_t*)0x7fff001fee73 = t548;
    *(uint8_t*)0x7fff001fee72 = t549;
    *(uint8_t*)0x7fff001fee71 = t550;
    *(uint64_t*)0x7fff001fee70 = v7521;

    // 0x140d97220: mov qword ptr [rax + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7534;

    // 0x140d97224: mov qword ptr [rax + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t551;
    *(uint8_t*)0x7fff001feece = t552;
    *(uint8_t*)0x7fff001feecd = t553;
    *(uint8_t*)0x7fff001feecc = t554;
    *(uint8_t*)0x7fff001feecb = t555;
    *(uint8_t*)0x7fff001feeca = t556;
    *(uint8_t*)0x7fff001feec9 = t557;
    *(uint64_t*)0x7fff001feec8 = v7080;

    // 0x140d9722b: mov qword ptr [rax + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t558;
    *(uint8_t*)0x7fff001feeee = t559;
    *(uint8_t*)0x7fff001feeed = t560;
    *(uint8_t*)0x7fff001feeec = t561;
    *(uint8_t*)0x7fff001feeeb = t562;
    *(uint8_t*)0x7fff001feeea = t563;
    *(uint8_t*)0x7fff001feee9 = t564;
    *(uint64_t*)0x7fff001feee8 = v7265;

    // 0x140d97247: movzx eax, cl
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x140d97266: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t567;
    *(uint8_t*)0x7fff001fef2e = t568;
    *(uint8_t*)0x7fff001fef2d = t569;
    *(uint8_t*)0x7fff001fef2c = t570;
    *(uint8_t*)0x7fff001fef2b = t571;
    *(uint8_t*)0x7fff001fef2a = t572;
    *(uint8_t*)0x7fff001fef29 = t573;
    *(uint64_t*)0x7fff001fef28 = v7630;

    // 0x140d972af: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x46;
    *(uint8_t*)0x7fff001fef36 = 0x50;
    *(uint8_t*)0x7fff001fef35 = 0x54;
    *(uint8_t*)0x7fff001fef34 = 0x5b;
    *(uint8_t*)0x7fff001fef33 = 0x62;
    *(uint8_t*)0x7fff001fef32 = 0x92;
    *(uint8_t*)0x7fff001fef31 = 0x1b;
    *(uint64_t*)0x7fff001fef30 = v7729;

    // 0x140d9735f: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t574;
    *(uint8_t*)0x7fff001fef3e = t575;
    *(uint8_t*)0x7fff001fef3d = t576;
    *(uint8_t*)0x7fff001fef3c = t577;
    *(uint8_t*)0x7fff001fef3b = t578;
    *(uint8_t*)0x7fff001fef3a = t579;
    *(uint8_t*)0x7fff001fef39 = t580;
    *(uint64_t*)0x7fff001fef38 = v7938;

    // 0x140d97377: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t581;
    *(uint8_t*)0x7fff001fef46 = t582;
    *(uint8_t*)0x7fff001fef45 = t583;
    *(uint8_t*)0x7fff001fef44 = t584;
    *(uint8_t*)0x7fff001fef43 = t585;
    *(uint8_t*)0x7fff001fef42 = t586;
    *(uint8_t*)0x7fff001fef41 = t587;
    *(uint64_t*)0x7fff001fef40 = v7971;

    // 0x140d973b3: movzx eax, al
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x140d973c3: mov qword ptr [r15 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t590;
    *(uint8_t*)0x7fff001fef66 = t591;
    *(uint8_t*)0x7fff001fef65 = t592;
    *(uint8_t*)0x7fff001fef64 = t593;
    *(uint8_t*)0x7fff001fef63 = t594;
    *(uint8_t*)0x7fff001fef62 = t595;
    *(uint8_t*)0x7fff001fef61 = t596;
    *(uint64_t*)0x7fff001fef60 = v8066;

    // 0x140d974d7: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t597;
    *(uint8_t*)0x7fff001fef96 = t598;
    *(uint8_t*)0x7fff001fef95 = t599;
    *(uint8_t*)0x7fff001fef94 = t600;
    *(uint8_t*)0x7fff001fef93 = t601;
    *(uint8_t*)0x7fff001fef92 = t602;
    *(uint8_t*)0x7fff001fef91 = t603;
    *(uint64_t*)0x7fff001fef90 = v8383;

    // 0x140d97516: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t604;
    *(uint8_t*)0x7fff001fefb6 = t605;
    *(uint8_t*)0x7fff001fefb5 = t606;
    *(uint8_t*)0x7fff001fefb4 = t607;
    *(uint8_t*)0x7fff001fefb3 = t608;
    *(uint8_t*)0x7fff001fefb2 = t609;
    *(uint8_t*)0x7fff001fefb1 = t610;
    *(uint64_t*)0x7fff001fefb0 = v8470;

    // 0x140d975d1: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t611;
    *(uint8_t*)0x7fff001fefde = t612;
    *(uint8_t*)0x7fff001fefdd = t613;
    *(uint8_t*)0x7fff001fefdc = t614;
    *(uint8_t*)0x7fff001fefdb = t615;
    *(uint8_t*)0x7fff001fefda = t616;
    *(uint8_t*)0x7fff001fefd9 = t617;
    *(uint64_t*)0x7fff001fefd8 = v8675;

    // 0x140d9761b: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xbc;
    *(uint8_t*)0x7fff001fefe6 = 0xc1;
    *(uint8_t*)0x7fff001fefe5 = 0xb8;
    *(uint8_t*)0x7fff001fefe4 = 0xd6;
    *(uint8_t*)0x7fff001fefe3 = 0x87;
    *(uint8_t*)0x7fff001fefe2 = 0xf7;
    *(uint8_t*)0x7fff001fefe1 = 0x3a;
    *(uint64_t*)0x7fff001fefe0 = v8744;

    // 0x140415e50: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x140415e55;

    // 0x140415e5d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x140415e61;

    // 0x4650545b629230ea: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = 0x12;
```
