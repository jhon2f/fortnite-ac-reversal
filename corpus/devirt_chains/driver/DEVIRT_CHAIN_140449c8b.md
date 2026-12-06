# Devirtualized pseudocode — chain driver_140449c8b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140449c8b` |
| seed | `0x2b53a1cf312ac34d` |
| insns_emulated | `3673` |
| expected_insns | `1448` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b0bd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1330 |
| raw mem_writes | 6038 |
| stmts after lifting | 3122 |
| constant-only writes before fold | 1552 |
| constant-only writes after fold  | 1552 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 894 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.02 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x14032be98
   rdx = 0x1
   r12 = 0x955c5befd859b899
   r13 = 0xff5484389099fd7
   rsp = 0x7fff001feff8
   rip = 0xff548438909b0bf
```

## CSE common sub-expressions

```
    t1 = (v5573 ^ v5569)
    t2 = (v5575 * v5569)
    t3 = (v5586 >> 0x3c)
    t4 = (v5595 >> 0x20)
    t5 = (v5597 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
    t6 = (v5613 ^ v5611)
    t7 = (v5615 * v5611)
    t8 = (v5626 >> 0x3c)
    t9 = (v5635 >> 0x20)
   t10 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
   t11 = (v5604 ^ v5582)
   t12 = (v5651 * v5569)
   t13 = (v5644 ^ v5622)
   t14 = (v5662 * v5611)
   t15 = (v5658 ^ v5669)
   t16 = (v5680 + v5673)
   t17 = (v5692 ^ v5690)
   t18 = (v5694 * v5690)
   t19 = (v5705 >> 0x3c)
   t20 = (v5714 >> 0x20)
   t21 = (v5716 >> (zext<64>(extract<7:0>(v5707)) & 0x3f))
   t22 = (v5723 ^ v5701)
   t23 = (v5730 * v5690)
   t24 = (v5737 ^ v5669)
   t25 = (v5748 ^ v5741)
   t26 = (v5759 ^ v5757)
   t27 = (v5761 * v5757)
   t28 = (v5772 >> 0x3c)
   t29 = (v5781 >> 0x20)
   t30 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
   t31 = (v5790 ^ v5768)
   t32 = (v5797 * v5757)
   t33 = (v5804 ^ v5669)
   t34 = (v5815 ^ v5808)
   t35 = (v5817 | v5750)
   t36 = concat(0x0, ((v5836 == 1) ? 0x1 : 0x0))
   t37 = (v5842 ^ v5840)
   t38 = (v5844 * v5840)
   t39 = (v5855 >> 0x3c)
   t40 = (v5864 >> 0x20)
   t41 = (v5866 >> (zext<64>(extract<7:0>(v5857)) & 0x3f))
   t42 = (v5873 ^ v5851)
   t43 = (v5880 * v5840)
   t44 = (v5887 ^ v5669)
   t45 = concat(0x0, ((v5913 == 1) ? 0x1 : 0x0))
   t46 = (v5921 ^ v5919)
   t47 = (v5923 * v5919)
   t48 = (v5934 >> 0x3c)
   t49 = (v5943 >> 0x20)
   t50 = (v5945 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
   t51 = zext<?>(v5982)
   t52 = (v5952 ^ v5930)
   t53 = (v6003 * v5919)
   t54 = (v6016 ^ v6014)
   t55 = (v6018 * v6014)
   t56 = (v6029 >> 0x3c)
   t57 = (v6038 >> 0x20)
   t58 = (v6040 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
   t59 = (v6047 ^ v6025)
   t60 = (v6054 * v6014)
   t61 = (v6061 ^ v6010)
   t62 = (v6074 ^ v6072)
   t63 = (v6076 * v6072)
   t64 = (v6087 >> 0x3c)
   t65 = (v6096 >> 0x20)
   t66 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
   t67 = (v6112 ^ v6065)
   t68 = (v6105 ^ v6083)
   t69 = (v6121 * v6072)
   t70 = (v6128 ^ v6010)
   t71 = (v6139 ^ v6132)
   t72 = (v6141 | v6114)
   t73 = (v6157 ^ v6155)
   t74 = (v6159 * v6155)
   t75 = (v6170 >> 0x3c)
   t76 = (v6179 >> 0x20)
   t77 = (v6181 >> (zext<64>(extract<7:0>(v6172)) & 0x3f))
   t78 = (v6188 ^ v6166)
   t79 = (v6195 * v6155)
   t80 = (v6202 ^ v6010)
   t81 = (v6213 ^ v6206)
   t82 = (v5682 * v5990)
   t83 = (v6250 - v6222)
   t84 = (v6215 | v6148)
   t85 = concat(0x0, ((v6269 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6292)
   t87 = (v6315 ^ v6313)
   t88 = (v6317 * v6313)
   t89 = (v6328 >> 0x3c)
   t90 = (v6337 >> 0x20)
   t91 = (v6339 >> (zext<64>(extract<7:0>(v6330)) & 0x3f))
   t92 = (v6346 ^ v6324)
   t93 = (v6353 * v6313)
   t94 = (v6360 ^ v6010)
   t95 = (v6260 + v6222)
   t96 = (v6390 - v6382)
   t97 = (v6400 + v6392)
   t98 = (v6414 ^ v6410)
   t99 = (v6416 * v6410)
  t100 = (v6427 >> 0x3c)
  t101 = (v6436 >> 0x20)
  t102 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
  t103 = (v6402 * v6300)
  t104 = (v6452 + v6382)
  t105 = (v6445 ^ v6423)
  t106 = (v6464 * v6410)
  t107 = (v6477 ^ v6475)
  t108 = (v6481 * v6475)
  t109 = (v6492 >> 0x3c)
  t110 = (v6501 >> 0x20)
  t111 = (v6503 >> (zext<64>(extract<7:0>(v6494)) & 0x3f))
  t112 = (v6510 ^ v6488)
  t113 = (v6517 * v6475)
  t114 = (v6539 - v6456)
  t115 = (v6524 ^ v6471)
  t116 = (v6573 ^ v6566)
  t117 = concat(extract<63:8>(v5571), ((v6580 == 1) ? 0x1 : 0x0))
  t118 = (v6601 ^ v6599)
  t119 = (v6605 * v6599)
  t120 = (v6616 >> 0x3c)
  t121 = (v6625 >> 0x20)
  t122 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
  t123 = (v6634 ^ v6612)
  t124 = (v6641 * v6599)
  t125 = (v6648 ^ v6471)
  t126 = (v6659 ^ v6652)
  t127 = concat(0x0, ((v6673 == 1) ? 0x1 : 0x0))
  t128 = (v6703 ^ v6701)
  t129 = (v6705 * v6701)
  t130 = (v6716 >> 0x3c)
  t131 = (v6725 >> 0x20)
  t132 = (v6727 >> (zext<64>(extract<7:0>(v6718)) & 0x3f))
  t133 = (v6734 ^ v6712)
  t134 = (v6775 * v6701)
  t135 = zext<?>(v6786)
  t136 = concat(extract<63:8>(v6787), (((v6580 == 1) ? 0x1 : 0x0) & ((v6673 == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v6787), ((((v6580 == 1) ? 0x1 : 0x0) & ((v6673 == 1) ? 0x1 : 0x0)) & 0x1))
  t138 = (v6782 ^ v6471)
  t139 = (v6810 ^ v6803)
  t140 = concat(0x0, ((v6824 == 1) ? 0x1 : 0x0))
  t141 = (v6603 ^ v6846)
  t142 = (v6848 * v6846)
  t143 = (v6859 >> 0x3c)
  t144 = (v6868 >> 0x20)
  t145 = (v6870 >> (zext<64>(extract<7:0>(v6861)) & 0x3f))
  t146 = (v6877 ^ v6855)
  t147 = (v6884 * v6846)
  t148 = (v6891 ^ v6471)
  t149 = (v6913 - v6456)
  t150 = (v6915 - v6562)
  t151 = (v6931 + v6923)
  t152 = (v6945 ^ v6941)
  t153 = (v6947 * v6941)
  t154 = (v6958 >> 0x3c)
  t155 = (v6967 >> 0x20)
  t156 = (v6969 >> (zext<64>(extract<7:0>(v6960)) & 0x3f))
  t157 = (v6985 ^ v6983)
  t158 = (v6987 * v6983)
  t159 = (v6998 >> 0x3c)
  t160 = (v7007 >> 0x20)
  t161 = (v7009 >> (zext<64>(extract<7:0>(v7000)) & 0x3f))
  t162 = (v6976 ^ v6954)
  t163 = (v7023 * v6941)
  t164 = (v7016 ^ v6994)
  t165 = (v7034 * v6983)
  t166 = zext<?>(v7046)
  t167 = zext<?>(v7049)
  t168 = (v6933 * v7050)
  t169 = (v7068 + v6562)
  t170 = (v7083 + v6456)
  t171 = (v7093 - v7085)
  t172 = (v7041 ^ v7030)
  t173 = (v7220 ^ v7218)
  t174 = (v7222 * v7218)
  t175 = (v7233 >> 0x3c)
  t176 = (v7242 >> 0x20)
  t177 = (v7244 >> (zext<64>(extract<7:0>(v7235)) & 0x3f))
  t178 = (v7251 ^ v7229)
  t179 = (v7273 * v7218)
  t180 = (v7280 ^ v7030)
  t181 = concat(0x0, ((v7299 == 1) ? 0x1 : 0x0))
  t182 = (v7324 ^ v7322)
  t183 = (v7326 * v7322)
  t184 = (v7337 >> 0x3c)
  t185 = (v7346 >> 0x20)
  t186 = (v7348 >> (zext<64>(extract<7:0>(v7339)) & 0x3f))
  t187 = (v7355 ^ v7333)
  t188 = (v7392 * v7322)
  t189 = (v7399 ^ v7030)
  t190 = concat(0x7fff001fed, ((v7418 == 1) ? 0x1 : 0x0))
  t191 = (v6943 ^ v7426)
  t192 = (v7428 * v7426)
  t193 = (v7439 >> 0x3c)
  t194 = (v7448 >> 0x20)
  t195 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
  t196 = (v7457 ^ v7435)
  t197 = (v7464 * v7426)
  t198 = (v7471 ^ v7030)
  t199 = (v7475 - v6456)
  t200 = (v7482 - v6562)
  t201 = (v7490 - v7068)
  t202 = (v7514 + v7506)
  t203 = (v7085 + v2792)
  t204 = concat(0x0, (((v7299 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, ((((v7299 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)) & ((v7418 == 1) ? 0x1 : 0x0)))
  t206 = zext<?>(v7557)
  t207 = (v7642 | v6232)
  t208 = zext<?>(v7666)
  t209 = zext<?>(v7669)
  t210 = zext<?>(v7679)
  t211 = zext<?>(v7682)
  t212 = zext<?>(v7690)
  t213 = zext<?>(v7699)
  t214 = zext<?>(v7708)
  t215 = zext<?>(v7716)
  t216 = zext<?>(v7725)
  t217 = zext<?>(v7728)
  t218 = zext<?>(v7737)
  t219 = (v7745 >> 0x15)
  t220 = zext<?>(v7754)
  t221 = zext<?>(v7757)
  t222 = (v7765 >> 0x14)
  t223 = zext<?>(v7774)
  t224 = concat(0x0, (((~(v7791) & ~(v7795)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v7807)
  t226 = zext<?>(v7818)
  t227 = zext<?>(v7827)
  t228 = (v7828 << 0x15)
  t229 = (v7738 | v7838)
  t230 = zext<?>(v7852)
  t231 = (v7860 >> 0x2a)
  t232 = zext<?>(v7869)
  t233 = zext<?>(v7872)
  t234 = (v7880 >> 0x29)
  t235 = zext<?>(v7889)
  t236 = zext<?>(v7897)
  t237 = zext<?>(v7905)
  t238 = zext<?>(v7913)
  t239 = concat(0x0, ((v7934 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v7938)
  t241 = zext<?>(v7941)
  t242 = concat(0x0, (((~(v7958) & ~(v7962)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v7966)
  t244 = zext<?>(v7982)
  t245 = (v7991 & v7845)
  t246 = zext<?>(v8002)
  t247 = zext<?>(v8011)
  t248 = (v8012 << 0x2a)
  t249 = (v7993 | v8022)
  t250 = (v8036 >> 0x3e)
  t251 = (v7664 >> 0x3f)
  t252 = zext<?>(v8052)
  t253 = zext<?>(v8060)
  t254 = zext<?>(v8068)
  t255 = concat(0x1fff, (((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0))
  t256 = concat(0x1fff, ((((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v8052)))
  t257 = concat(0x0, (((v7934 == 1) ? 0x1 : 0x0) & (((~(v7791) & ~(v7795)) == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, ((((~(v7958) & ~(v7962)) == 1) ? 0x1 : 0x0) | (((v7934 == 1) ? 0x1 : 0x0) & (((~(v7791) & ~(v7795)) == 1) ? 0x1 : 0x0))))
  t259 = zext<?>(v8107)
  t260 = concat(0x0, ((v8113 == 1) ? 0x1 : 0x0))
  t261 = concat(0x0, (((v8113 == 1) ? 0x1 : 0x0) & ((((~(v7958) & ~(v7962)) == 1) ? 0x1 : 0x0) | (((v7934 == 1) ? 0x1 : 0x0) & (((~(v7791) & ~(v7795)) == 1) ? 0x1 : 0x0)))))
  t262 = concat(extract<63:8>(v8061), (((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0))
  t263 = concat(extract<63:8>(v8061), ((((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0) | (((v8113 == 1) ? 0x1 : 0x0) & ((((~(v7958) & ~(v7962)) == 1) ? 0x1 : 0x0) | (((v7934 == 1) ? 0x1 : 0x0) & (((~(v7791) & ~(v7795)) == 1) ? 0x1 : 0x0))))))
  t264 = concat(extract<63:8>(v8061), (((((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0) | (((v8113 == 1) ? 0x1 : 0x0) & ((((~(v7958) & ~(v7962)) == 1) ? 0x1 : 0x0) | (((v7934 == 1) ? 0x1 : 0x0) & (((~(v7791) & ~(v7795)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v8052))))
  t265 = zext<?>(v8166)
  t266 = (v8167 << 0x3f)
  t267 = ((extract<0:0>((v8029 >> 0x3f)) == 0) ? v8029 : (v8029 & (v8029 - 0x8000000000000000)))
  t268 = (v8177 | v8169)
  t269 = (v8188 * v7644)
  t270 = (v8227 - v8200)
  t271 = (v8219 + v8229)
  t272 = (v8251 - v8200)
  t273 = (v8253 - v8245)
  t274 = (v8261 * v7050)
  t275 = (v8200 + v8245)
  t276 = (v8273 + v8269)
  t277 = zext<?>(v8305)
  t278 = zext<?>(v8308)
  t279 = zext<?>(v8316)
  t280 = zext<?>(v8319)
  t281 = zext<?>(v8327)
  t282 = zext<?>(v8336)
  t283 = zext<?>(v8339)
  t284 = zext<?>(v8347)
  t285 = zext<?>(v8356)
  t286 = zext<?>(v8359)
  t287 = zext<?>(v8368)
  t288 = (v8376 >> 0x19)
  t289 = zext<?>(v8385)
  t290 = zext<?>(v8388)
  t291 = (v8396 >> 0x18)
  t292 = zext<?>(v8405)
  t293 = concat(0x0, (((~(v8422) & ~(v8426)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v8438)
  t295 = zext<?>(v8449)
  t296 = zext<?>(v8458)
  t297 = (v8459 << 0x19)
  t298 = (v8369 | v8469)
  t299 = zext<?>(v8483)
  t300 = zext<?>(v8491)
  t301 = (v8499 >> 0x32)
  t302 = (v8508 >> 0x31)
  t303 = zext<?>(v8517)
  t304 = zext<?>(v8525)
  t305 = zext<?>(v8534)
  t306 = concat(0x0, ((v8555 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v8559)
  t308 = concat(0x0, (((~(v8576) & ~(v8580)) == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v8584)
  t310 = zext<?>(v8592)
  t311 = concat(extract<63:16>(v8501), (extract<15:0>(v8501) + zext<?>(v8603)))
  t312 = zext<?>(v8617)
  t313 = (v8626 & v8476)
  t314 = (v8628 - v8200)
  t315 = zext<?>(v8643)
  t316 = (v8644 << 0x32)
  t317 = (v8635 + v8652)
  t318 = (v8659 - v8245)
  t319 = (v8667 - v8269)
  t320 = (v8699 - v8701)
  t321 = (v8713 * v8703)
  t322 = (v8701 + v8715)
  t323 = (v8723 - v8730)
  t324 = (v8746 + v8738)
  t325 = (v8715 + v8758)
  t326 = (v8703 - v8762)
  t327 = (v8797 & 0xffffffffffffff00)
  t328 = (v8799 - v8730)
  t329 = (v8806 + v8814)
  t330 = (v8816 - v8758)
  t331 = (v8758 + v8730)
  t332 = (v8770 * v8840)
  t333 = (v8824 - v8842)
  t334 = (v8832 + v8842)
  t335 = (v8903 | v6668)
  t336 = concat(extract<63:8>(v8730), 0x0)
  t337 = (v8905 | v6575)
  t338 = concat(0x93014c2a3c3cdc, ((v8932 == 0) ? 0x1 : 0x0))
  t339 = concat(0x93014c2a3c3cdc, (((v8932 == 0) ? 0x1 : 0x0) & 0x4a))
  t340 = zext<?>(v8961)
  t341 = (v8895 * v8964)
  t342 = (v8938 + v8982)
  t343 = (v9005 + v3014)
  t344 = (v9007 - v2835)
  t345 = (v9023 | v8756)
  t346 = (v9025 | v8840)
  t347 = (v9043 * v9015)
  t348 = (v9084 - v9050)
  t349 = (v9102 + v9100)
  t350 = (v9050 + v4111)
  t351 = (v8249 - v9132)
  t352 = zext<?>(v9171)
  t353 = zext<?>(v9179)
  t354 = zext<?>(v9194)
  t355 = zext<?>(v9197)
  t356 = zext<?>(v9205)
  t357 = (v9220 >> 0x18)
  t358 = zext<?>(v9229)
  t359 = zext<?>(v9232)
  t360 = zext<?>(v9249)
  t361 = zext<?>(v9252)
  t362 = concat(0x0, (((~(v9286) & ~(v9290)) == 1) ? 0x1 : 0x0))
  t363 = zext<?>(v9304)
  t364 = zext<?>(v9320)
  t365 = zext<?>(v9329)
  t366 = (v9321 << 0x18)
  t367 = (v9169 >> 0x30)
  t368 = zext<?>(v9378)
  t369 = (0x279f6 + (v9456 + v9458))
  t370 = concat(0x0, (((~(v9450) & ~(v9454)) == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v9547)
  t372 = zext<?>(v9556)
  t373 = concat(0x0, ((v9577 == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v9581)
  t375 = zext<?>(v9589)
  t376 = zext<?>(v9597)
  t377 = zext<?>(v9606)
  t378 = zext<?>(v9623)
  t379 = (v9632 & v9344)
  t380 = (v9624 << 0x30)
  t381 = (v9634 | v9641)
  t382 = (v9661 | v9025)
  t383 = (v9675 - v9648)
  t384 = (v9677 * v9668)
  t385 = (v9685 + v9648)
  t386 = (v9806 * v9659)
  t387 = (v9798 + v9824)
  t388 = (v9816 - v9824)
  t389 = (v9878 - v9871)
  t390 = (v9888 + v9880)
  t391 = (v9890 * v8964)
  t392 = (v9904 + v9898)
  t393 = concat(0xff227ebe51b5ba, ((v7418 == 1) ? 0x1 : 0x0))
  t394 = concat(0xff227ebe51b5ba, (((v7418 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)))
  t395 = concat(0xff227ebe51b5ba, ((((v7418 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)) & ((v7299 == 1) ? 0x1 : 0x0)))
  t396 = zext<?>(v9974)
  t397 = zext<?>(v10011)
  t398 = concat(extract<63:8>(v10012), (((v6824 == 1) ? 0x1 : 0x0) & ((v6580 == 1) ? 0x1 : 0x0)))
  t399 = concat(extract<63:8>(v10012), ((((v6824 == 1) ? 0x1 : 0x0) & ((v6580 == 1) ? 0x1 : 0x0)) & 0x1))
  t400 = zext<?>(v10029)
  t401 = zext<?>(v10034)
  t402 = zext<?>(v10042)
  t403 = (v9718 * v10119)
  t404 = (v10108 - v10133)
  t405 = (v10149 + v10141)
  t406 = (v10127 + v10159)
  t407 = (v10131 - v10163)
  t408 = (v10179 - v10133)
  t409 = (v10133 + v10159)
  t410 = (v10181 - v10159)
  t411 = (v10171 * v9659)
  t412 = (v10189 + v10199)
  t413 = (v10191 - v10199)
  t414 = (v10219 + v10211)
  t415 = (v10254 - v10252)
  t416 = (v10264 + v10256)
  t417 = (v10252 + v2792)
  t418 = (v10284 + v10282)
  t419 = (v10266 * v9659)
  t420 = (v10286 + v10294)
  t421 = (v10317 * v10319)
  t422 = (v10325 * v10319)
  t423 = (v10331 + v10327)
  t424 = (v10327 - v10341)
  t425 = (v10353 + v10345)
  t426 = (v10355 * v6293)
  t427 = (v10345 - v10363)
  t428 = (v10375 + v10367)
  t429 = (v10367 - v10385)
  t430 = (v9456 + v10389)
  t431 = (v10397 * v9659)
  t432 = (v10389 - v10405)
  t433 = (v10417 + v10409)
  t434 = (v10439 + v10431)
  t435 = (v10321 + v2835)
  t436 = (v10453 + v10341)
  t437 = (v10461 + v10363)
  t438 = (v10469 + v10385)
  t439 = (v10477 + v10405)
  t440 = (v10509 + v10501)
  t441 = (v10511 + v9460)
  t442 = extract<63:56>(v2048)
  t443 = extract<55:48>(v2048)
  t444 = extract<47:40>(v2048)
  t445 = extract<39:32>(v2048)
  t446 = extract<31:24>(v2048)
  t447 = extract<23:16>(v2048)
  t448 = extract<15:8>(v2048)
  t449 = extract<63:56>(v2050)
  t450 = extract<55:48>(v2050)
  t451 = extract<47:40>(v2050)
  t452 = extract<39:32>(v2050)
  t453 = extract<31:24>(v2050)
  t454 = extract<23:16>(v2050)
  t455 = extract<15:8>(v2050)
  t456 = extract<63:56>(v2054)
  t457 = extract<55:48>(v2054)
  t458 = extract<47:40>(v2054)
  t459 = extract<39:32>(v2054)
  t460 = extract<31:24>(v2054)
  t461 = extract<23:16>(v2054)
  t462 = extract<15:8>(v2054)
  t463 = extract<63:56>(v2058)
  t464 = extract<55:48>(v2058)
  t465 = extract<47:40>(v2058)
  t466 = extract<39:32>(v2058)
  t467 = extract<31:24>(v2058)
  t468 = extract<23:16>(v2058)
  t469 = extract<15:8>(v2058)
  t470 = extract<63:56>(v2056)
  t471 = extract<55:48>(v2056)
  t472 = extract<47:40>(v2056)
  t473 = extract<39:32>(v2056)
  t474 = extract<31:24>(v2056)
  t475 = extract<23:16>(v2056)
  t476 = extract<15:8>(v2056)
  t477 = extract<63:56>(v2051)
  t478 = extract<55:48>(v2051)
  t479 = extract<47:40>(v2051)
  t480 = extract<39:32>(v2051)
  t481 = extract<31:24>(v2051)
  t482 = extract<23:16>(v2051)
  t483 = extract<15:8>(v2051)
  t484 = extract<63:56>(v2053)
  t485 = extract<55:48>(v2053)
  t486 = extract<47:40>(v2053)
  t487 = extract<39:32>(v2053)
  t488 = extract<31:24>(v2053)
  t489 = extract<23:16>(v2053)
  t490 = extract<15:8>(v2053)
  t491 = extract<63:56>(v2055)
  t492 = extract<55:48>(v2055)
  t493 = extract<47:40>(v2055)
  t494 = extract<39:32>(v2055)
  t495 = extract<31:24>(v2055)
  t496 = extract<23:16>(v2055)
  t497 = extract<15:8>(v2055)
  t498 = extract<63:56>(v2057)
  t499 = extract<55:48>(v2057)
  t500 = extract<47:40>(v2057)
  t501 = extract<39:32>(v2057)
  t502 = extract<31:24>(v2057)
  t503 = extract<23:16>(v2057)
  t504 = extract<15:8>(v2057)
  t505 = extract<63:56>(v2403)
  t506 = extract<55:48>(v2403)
  t507 = extract<47:40>(v2403)
  t508 = extract<39:32>(v2403)
  t509 = extract<31:24>(v2403)
  t510 = extract<23:16>(v2403)
  t511 = extract<15:8>(v2403)
  t512 = extract<63:56>(v2059)
  t513 = extract<55:48>(v2059)
  t514 = extract<47:40>(v2059)
  t515 = extract<39:32>(v2059)
  t516 = extract<31:24>(v2059)
  t517 = extract<23:16>(v2059)
  t518 = extract<15:8>(v2059)
  t519 = extract<63:56>(v2049)
  t520 = extract<55:48>(v2049)
  t521 = extract<47:40>(v2049)
  t522 = extract<39:32>(v2049)
  t523 = extract<31:24>(v2049)
  t524 = extract<23:16>(v2049)
  t525 = extract<15:8>(v2049)
  t526 = extract<63:56>(v2945)
  t527 = extract<55:48>(v2945)
  t528 = extract<47:40>(v2945)
  t529 = extract<39:32>(v2945)
  t530 = extract<31:24>(v2945)
  t531 = extract<23:16>(v2945)
  t532 = extract<15:8>(v2945)
  t533 = extract<63:56>(v2974)
  t534 = extract<55:48>(v2974)
  t535 = extract<47:40>(v2974)
  t536 = extract<39:32>(v2974)
  t537 = extract<31:24>(v2974)
  t538 = extract<23:16>(v2974)
  t539 = extract<15:8>(v2974)
  t540 = extract<63:56>(v3014)
  t541 = extract<55:48>(v3014)
  t542 = extract<47:40>(v3014)
  t543 = extract<39:32>(v3014)
  t544 = extract<31:24>(v3014)
  t545 = extract<23:16>(v3014)
  t546 = extract<15:8>(v3014)
  t547 = extract<63:56>(v3027)
  t548 = extract<55:48>(v3027)
  t549 = extract<47:40>(v3027)
  t550 = extract<39:32>(v3027)
  t551 = extract<31:24>(v3027)
  t552 = extract<23:16>(v3027)
  t553 = extract<15:8>(v3027)
  t554 = extract<63:56>(v3042)
  t555 = extract<55:48>(v3042)
  t556 = extract<47:40>(v3042)
  t557 = extract<39:32>(v3042)
  t558 = extract<31:24>(v3042)
  t559 = extract<23:16>(v3042)
  t560 = extract<15:8>(v3042)
  t561 = extract<63:56>(v3068)
  t562 = extract<55:48>(v3068)
  t563 = extract<47:40>(v3068)
  t564 = extract<39:32>(v3068)
  t565 = extract<31:24>(v3068)
  t566 = extract<23:16>(v3068)
  t567 = extract<15:8>(v3068)
  t568 = extract<63:56>(v3081)
  t569 = extract<55:48>(v3081)
  t570 = extract<47:40>(v3081)
  t571 = extract<39:32>(v3081)
  t572 = extract<31:24>(v3081)
  t573 = extract<23:16>(v3081)
  t574 = extract<15:8>(v3081)
  t575 = extract<63:56>(v3094)
  t576 = extract<55:48>(v3094)
  t577 = extract<47:40>(v3094)
  t578 = extract<39:32>(v3094)
  t579 = extract<31:24>(v3094)
  t580 = extract<23:16>(v3094)
  t581 = extract<15:8>(v3094)
  t582 = extract<63:56>(v3107)
  t583 = extract<55:48>(v3107)
  t584 = extract<47:40>(v3107)
  t585 = extract<39:32>(v3107)
  t586 = extract<31:24>(v3107)
  t587 = extract<23:16>(v3107)
  t588 = extract<15:8>(v3107)
  t589 = extract<63:56>(v3120)
  t590 = extract<55:48>(v3120)
  t591 = extract<47:40>(v3120)
  t592 = extract<39:32>(v3120)
  t593 = extract<31:24>(v3120)
  t594 = extract<23:16>(v3120)
  t595 = extract<15:8>(v3120)
  t596 = extract<63:56>(v3159)
  t597 = extract<55:48>(v3159)
  t598 = extract<47:40>(v3159)
  t599 = extract<39:32>(v3159)
  t600 = extract<31:24>(v3159)
  t601 = extract<23:16>(v3159)
  t602 = extract<15:8>(v3159)
  t603 = (v5891 - v5898)
  t604 = (extract<31:0>(v5917) & extract<31:0>(v5838))
  t605 = extract<63:56>(v5983)
  t606 = extract<55:48>(v5983)
  t607 = extract<47:40>(v5983)
  t608 = extract<39:32>(v5983)
  t609 = extract<31:24>(v5982)
  t610 = extract<23:16>(v5982)
  t611 = extract<15:8>(v5982)
  t612 = (extract<31:0>(v6290) & 0x1)
  t613 = extract<63:56>(v6293)
  t614 = extract<55:48>(v6293)
  t615 = extract<47:40>(v6293)
  t616 = extract<39:32>(v6293)
  t617 = extract<31:24>(v6292)
  t618 = extract<23:16>(v6292)
  t619 = extract<15:8>(v6292)
  t620 = extract<63:56>(v6364)
  t621 = extract<55:48>(v6364)
  t622 = extract<47:40>(v6364)
  t623 = extract<39:32>(v6364)
  t624 = extract<31:24>(v6364)
  t625 = extract<23:16>(v6364)
  t626 = extract<15:8>(v6364)
  t627 = extract<63:56>(v6575)
  t628 = extract<55:48>(v6575)
  t629 = extract<47:40>(v6575)
  t630 = extract<39:32>(v6575)
  t631 = extract<31:24>(v6575)
  t632 = extract<23:16>(v6575)
  t633 = extract<15:8>(v6575)
  t634 = ((v6580 == 1) ? 0x1 : 0x0)
  t635 = extract<63:56>(v6668)
  t636 = extract<55:48>(v6668)
  t637 = extract<47:40>(v6668)
  t638 = extract<39:32>(v6668)
  t639 = extract<31:24>(v6668)
  t640 = extract<23:16>(v6668)
  t641 = extract<15:8>(v6668)
  t642 = extract<63:56>(v6758)
  t643 = extract<55:48>(v6758)
  t644 = extract<47:40>(v6758)
  t645 = extract<39:32>(v6758)
  t646 = extract<31:24>(v6758)
  t647 = extract<23:16>(v6758)
  t648 = extract<15:8>(v6758)
  t649 = extract<31:0>(v6593)
  t650 = extract<63:56>(v6819)
  t651 = extract<55:48>(v6819)
  t652 = extract<47:40>(v6819)
  t653 = extract<39:32>(v6819)
  t654 = extract<31:24>(v6819)
  t655 = extract<23:16>(v6819)
  t656 = extract<15:8>(v6819)
  t657 = ((v6824 == 1) ? 0x1 : 0x0)
  t658 = extract<31:0>(v6837)
  t659 = extract<63:56>(v6895)
  t660 = extract<55:48>(v6895)
  t661 = extract<47:40>(v6895)
  t662 = extract<39:32>(v6895)
  t663 = extract<31:24>(v6895)
  t664 = extract<23:16>(v6895)
  t665 = extract<15:8>(v6895)
  t666 = ((((v6580 == 1) ? 0x1 : 0x0) & ((v6673 == 1) ? 0x1 : 0x0)) & 0x1)
  t667 = zext<?>(v7045)
  t668 = (v7046 & extract<31:0>(v6837))
  t669 = extract<63:56>(v7050)
  t670 = extract<55:48>(v7050)
  t671 = extract<47:40>(v7050)
  t672 = extract<39:32>(v7050)
  t673 = extract<31:24>(v7049)
  t674 = extract<23:16>(v7049)
  t675 = extract<15:8>(v7049)
  t676 = (v7120 - v7127)
  t677 = extract<63:56>(v7137)
  t678 = extract<55:48>(v7137)
  t679 = extract<47:40>(v7137)
  t680 = extract<39:32>(v7137)
  t681 = extract<31:24>(v7137)
  t682 = extract<23:16>(v7137)
  t683 = extract<15:8>(v7137)
  t684 = extract<63:56>(v7154)
  t685 = extract<55:48>(v7154)
  t686 = extract<47:40>(v7154)
  t687 = extract<39:32>(v7154)
  t688 = extract<31:24>(v7154)
  t689 = extract<23:16>(v7154)
  t690 = extract<15:8>(v7154)
  t691 = extract<63:56>(v7186)
  t692 = extract<55:48>(v7186)
  t693 = extract<47:40>(v7186)
  t694 = extract<39:32>(v7186)
  t695 = extract<31:24>(v7186)
  t696 = extract<23:16>(v7186)
  t697 = extract<15:8>(v7186)
  t698 = extract<63:56>(v7201)
  t699 = extract<55:48>(v7201)
  t700 = extract<47:40>(v7201)
  t701 = extract<39:32>(v7201)
  t702 = extract<31:24>(v7201)
  t703 = extract<23:16>(v7201)
  t704 = extract<15:8>(v7201)
  t705 = extract<63:56>(v7258)
  t706 = extract<55:48>(v7258)
  t707 = extract<47:40>(v7258)
  t708 = extract<39:32>(v7258)
  t709 = extract<31:24>(v7258)
  t710 = extract<23:16>(v7258)
  t711 = extract<15:8>(v7258)
  t712 = (v7284 - v7291)
  t713 = extract<63:56>(v7301)
  t714 = extract<55:48>(v7301)
  t715 = extract<47:40>(v7301)
  t716 = extract<39:32>(v7301)
  t717 = extract<31:24>(v7301)
  t718 = extract<23:16>(v7301)
  t719 = extract<15:8>(v7301)
  t720 = (v7403 - v7410)
  t721 = ((((v7299 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)) & ((v7418 == 1) ? 0x1 : 0x0))
  t722 = zext<?>(v7556)
  t723 = extract<63:56>(v7623)
  t724 = extract<55:48>(v7623)
  t725 = extract<47:40>(v7623)
  t726 = extract<39:32>(v7623)
  t727 = extract<31:24>(v7623)
  t728 = extract<23:16>(v7623)
  t729 = extract<15:8>(v7623)
  t730 = extract<63:56>(v7644)
  t731 = extract<55:48>(v7644)
  t732 = extract<47:40>(v7644)
  t733 = extract<39:32>(v7644)
  t734 = extract<31:24>(v7644)
  t735 = extract<23:16>(v7644)
  t736 = extract<15:8>(v7644)
  t737 = extract<31:0>(v7664)
  t738 = (v7666 & 0x1fffff)
  t739 = (v7679 & 0x8fd3a)
  t740 = (v7682 + v7682)
  t741 = (0x8fd3a + extract<31:0>(v7664))
  t742 = (v7699 & 0x1fffff)
  t743 = -(v7690)
  t744 = extract<31:0>((v7664 + v7717))
  t745 = (v7725 + 0x8fd3a)
  t746 = (v7728 & 0x1fffff)
  t747 = extract<31:0>(v7747)
  t748 = (v7754 & 0x1fffff)
  t749 = (extract<31:0>(v7767) & 0x1d8fbc)
  t750 = (v7737 - v7708)
  t751 = (v7708 - v7669)
  t752 = ((extract<31:0>(v7747) + 0xec7de) + zext<?>(v7801))
  t753 = (v7807 - v7774)
  t754 = (v7818 - extract<31:0>(v7797))
  t755 = (v7827 & 0x1fffff)
  t756 = extract<31:0>(v7862)
  t757 = (v7869 & 0x1fffff)
  t758 = (extract<31:0>(v7882) & 0x3052)
  t759 = (v7807 & 0x1fffff)
  t760 = (v7774 | extract<31:0>(v7797))
  t761 = -(v7905)
  t762 = (v7913 & 0x1fffff)
  t763 = extract<31:0>(v7936)
  t764 = (v7938 & extract<31:0>(v7797))
  t765 = (v7852 - v7897)
  t766 = (v7941 | extract<31:0>(v7964))
  t767 = (v7897 - v7757)
  t768 = ((extract<31:0>(v7862) + 0x101829) + zext<?>(v7976))
  t769 = (v7982 - v7889)
  t770 = (v8002 - v7966)
  t771 = (extract<31:0>(v8045) ^ extract<31:0>(v8038))
  t772 = (v8011 & 0x1fffff)
  t773 = (v7982 & 0x1fffff)
  t774 = (v7872 - v8068)
  t775 = (v7966 | v7889)
  t776 = (v8060 - v8068)
  t777 = (((((~(v8126) & ~(v8130)) == 1) ? 0x1 : 0x0) | (((v8113 == 1) ? 0x1 : 0x0) & ((((~(v7958) & ~(v7962)) == 1) ? 0x1 : 0x0) | (((v7934 == 1) ? 0x1 : 0x0) & (((~(v7791) & ~(v7795)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v8052)))
  t778 = zext<?>(v8165)
  t779 = extract<31:0>(v8249)
  t780 = (v8305 & 0x1ffffff)
  t781 = (v8316 & 0xf1c68d)
  t782 = (v8319 + v8319)
  t783 = extract<31:0>((0x1f1c68d + v8249))
  t784 = (v8336 & 0x1ffffff)
  t785 = -(v8327)
  t786 = extract<31:0>((v8348 + v8249))
  t787 = (v8356 + 0x1f1c68d)
  t788 = (v8359 & 0x1ffffff)
  t789 = extract<31:0>(v8378)
  t790 = (v8385 & 0x1ffffff)
  t791 = (extract<31:0>(v8398) & 0x183bcad)
  t792 = (v8368 - v8339)
  t793 = (v8339 - v8308)
  t794 = ((extract<31:0>(v8378) + 0x1c1de56) + zext<?>(v8432))
  t795 = (v8438 - v8405)
  t796 = (v8449 - extract<31:0>(v8428))
  t797 = (v8458 & 0x1ffffff)
  t798 = (v8438 & 0x1ffffff)
  t799 = (extract<31:0>(v8510) & 0x2a75)
  t800 = (v8405 + extract<31:0>(v8428))
  t801 = -(v8525)
  t802 = (v8534 & 0x1ffffff)
  t803 = (extract<31:0>(v8557) & extract<31:0>(v8428))
  t804 = (v8483 - v8491)
  t805 = (extract<31:0>(v8582) | v8559)
  t806 = (v8584 + v8517)
  t807 = (v8491 - v8388)
  t808 = (extract<31:0>(v8609) - v8592)
  t809 = (v8617 + 0x153a)
  t810 = (((v8932 == 0) ? 0x1 : 0x0) & 0x4a)
  t811 = zext<?>(v8960)
  t812 = extract<63:56>(v8964)
  t813 = extract<55:48>(v8964)
  t814 = extract<47:40>(v8964)
  t815 = extract<39:32>(v8964)
  t816 = extract<31:24>(v8961)
  t817 = extract<23:16>(v8961)
  t818 = extract<15:8>(v8961)
  t819 = extract<63:56>(v8986)
  t820 = extract<55:48>(v8986)
  t821 = extract<47:40>(v8986)
  t822 = extract<39:32>(v8986)
  t823 = extract<31:24>(v8986)
  t824 = extract<23:16>(v8986)
  t825 = extract<15:8>(v8986)
  t826 = extract<63:56>(v9025)
  t827 = extract<55:48>(v9025)
  t828 = extract<47:40>(v9025)
  t829 = extract<39:32>(v9025)
  t830 = extract<31:24>(v9025)
  t831 = extract<23:16>(v9025)
  t832 = extract<15:8>(v9025)
  t833 = extract<63:56>(v9146)
  t834 = extract<55:48>(v9146)
  t835 = extract<47:40>(v9146)
  t836 = extract<39:32>(v9146)
  t837 = extract<31:24>(v9146)
  t838 = extract<23:16>(v9146)
  t839 = extract<15:8>(v9146)
  t840 = extract<31:0>(v9169)
  t841 = (v9194 & 0xffffff)
  t842 = (v9179 & 0xffffff)
  t843 = extract<31:0>(v9222)
  t844 = (v9229 & 0xffffff)
  t845 = -(v9205)
  t846 = (v9249 & 0xffffff)
  t847 = -(extract<31:0>(v9292))
  t848 = (0xffffff & v9320)
  t849 = extract<63:56>(v9358)
  t850 = extract<55:48>(v9358)
  t851 = extract<47:40>(v9358)
  t852 = extract<39:32>(v9358)
  t853 = extract<31:24>(v9358)
  t854 = extract<23:16>(v9358)
  t855 = extract<15:8>(v9358)
  t856 = extract<31:0>(v9358)
  t857 = (v9329 - v9304)
  t858 = extract<63:56>(v9460)
  t859 = extract<55:48>(v9460)
  t860 = extract<47:40>(v9460)
  t861 = extract<39:32>(v9460)
  t862 = extract<31:24>(v9460)
  t863 = extract<23:16>(v9460)
  t864 = extract<15:8>(v9460)
  t865 = extract<63:56>(v8689)
  t866 = extract<55:48>(v8689)
  t867 = extract<47:40>(v8689)
  t868 = extract<39:32>(v8689)
  t869 = extract<31:24>(v8689)
  t870 = extract<23:16>(v8689)
  t871 = extract<15:8>(v8689)
  t872 = extract<63:56>(v8866)
  t873 = extract<55:48>(v8866)
  t874 = extract<47:40>(v8866)
  t875 = extract<39:32>(v8866)
  t876 = extract<31:24>(v8866)
  t877 = extract<23:16>(v8866)
  t878 = extract<15:8>(v8866)
  t879 = extract<63:56>(v9508)
  t880 = extract<55:48>(v9508)
  t881 = extract<47:40>(v9508)
  t882 = extract<39:32>(v9508)
  t883 = extract<31:24>(v9508)
  t884 = extract<23:16>(v9508)
  t885 = extract<15:8>(v9508)
  t886 = extract<63:56>(v9124)
  t887 = extract<55:48>(v9124)
  t888 = extract<47:40>(v9124)
  t889 = extract<39:32>(v9124)
  t890 = extract<31:24>(v9124)
  t891 = extract<23:16>(v9124)
  t892 = extract<15:8>(v9124)
  t893 = extract<63:56>(v9532)
  t894 = extract<55:48>(v9532)
  t895 = extract<47:40>(v9532)
  t896 = extract<39:32>(v9532)
  t897 = extract<31:24>(v9532)
  t898 = extract<23:16>(v9532)
  t899 = extract<15:8>(v9532)
  t900 = (v9252 + extract<31:0>(v9292))
  t901 = -(v9547)
  t902 = (v9556 & 0xffffff)
  t903 = (extract<31:0>(v9579) & extract<31:0>(v9292))
  t904 = (v9581 | extract<31:0>(v9545))
  t905 = (v9589 + v9378)
  t906 = (v9606 - v9597)
  t907 = extract<63:56>(v9689)
  t908 = extract<55:48>(v9689)
  t909 = extract<47:40>(v9689)
  t910 = extract<39:32>(v9689)
  t911 = extract<31:24>(v9689)
  t912 = extract<23:16>(v9689)
  t913 = extract<15:8>(v9689)
  t914 = extract<63:56>(v9848)
  t915 = extract<55:48>(v9848)
  t916 = extract<47:40>(v9848)
  t917 = extract<39:32>(v9848)
  t918 = extract<31:24>(v9848)
  t919 = extract<23:16>(v9848)
  t920 = extract<15:8>(v9848)
  t921 = extract<63:56>(v9912)
  t922 = extract<55:48>(v9912)
  t923 = extract<47:40>(v9912)
  t924 = extract<39:32>(v9912)
  t925 = extract<31:24>(v9912)
  t926 = extract<23:16>(v9912)
  t927 = extract<15:8>(v9912)
  t928 = ((((v7418 == 1) ? 0x1 : 0x0) & ((v7135 == 1) ? 0x1 : 0x0)) & ((v7299 == 1) ? 0x1 : 0x0))
  t929 = zext<?>(v9973)
  t930 = ((((v6824 == 1) ? 0x1 : 0x0) & ((v6580 == 1) ? 0x1 : 0x0)) & 0x1)
  t931 = zext<?>(v10028)
  t932 = (extract<31:0>(v10032) & v10029)
  t933 = (v10034 | 0x1)
  t934 = extract<63:56>(v10233)
  t935 = extract<55:48>(v10233)
  t936 = extract<47:40>(v10233)
  t937 = extract<39:32>(v10233)
  t938 = extract<31:24>(v10233)
  t939 = extract<23:16>(v10233)
  t940 = extract<15:8>(v10233)
  t941 = extract<63:56>(v10298)
  t942 = extract<55:48>(v10298)
  t943 = extract<47:40>(v10298)
  t944 = extract<39:32>(v10298)
  t945 = extract<31:24>(v10298)
  t946 = extract<23:16>(v10298)
  t947 = extract<15:8>(v10298)
  t948 = extract<7:0>(v10585)
  t949 = (0x2 * extract<7:0>(v10585))
  t950 = (0x3 * extract<7:0>(v10585))
  t951 = (0x4 * extract<7:0>(v10585))
  t952 = (0x5 * extract<7:0>(v10585))
  t953 = (0x6 * extract<7:0>(v10585))
  t954 = (0x7 * extract<7:0>(v10585))
  t955 = (0x8 * extract<7:0>(v10585))
  t956 = (0x9 * extract<7:0>(v10585))
  t957 = (0xa * extract<7:0>(v10585))
  t958 = (0xb * extract<7:0>(v10585))
  t959 = (0xc * extract<7:0>(v10585))
  t960 = (0xd * extract<7:0>(v10585))
  t961 = (0xe * extract<7:0>(v10585))
  t962 = (0xf * extract<7:0>(v10585))
  t963 = (0x10 * extract<7:0>(v10585))
  t964 = (0x11 * extract<7:0>(v10585))
  t965 = (0x12 * extract<7:0>(v10585))
  t966 = (0x13 * extract<7:0>(v10585))
  t967 = (0x14 * extract<7:0>(v10585))
  t968 = (0x15 * extract<7:0>(v10585))
  t969 = (0x16 * extract<7:0>(v10585))
  t970 = (0x17 * extract<7:0>(v10585))
  t971 = (0x18 * extract<7:0>(v10585))
  t972 = (0x19 * extract<7:0>(v10585))
  t973 = (0x1a * extract<7:0>(v10585))
  t974 = (0x1b * extract<7:0>(v10585))
  t975 = (0x1c * extract<7:0>(v10585))
  t976 = (0x1d * extract<7:0>(v10585))
  t977 = (0x1e * extract<7:0>(v10585))
  t978 = (0x1f * extract<7:0>(v10585))
  t979 = (0x20 * extract<7:0>(v10585))
  t980 = (0x21 * extract<7:0>(v10585))
  t981 = (0x22 * extract<7:0>(v10585))
  t982 = (0x23 * extract<7:0>(v10585))
  t983 = (0x24 * extract<7:0>(v10585))
  t984 = (0x25 * extract<7:0>(v10585))
  t985 = (0x26 * extract<7:0>(v10585))
  t986 = (0x27 * extract<7:0>(v10585))
  t987 = (0x28 * extract<7:0>(v10585))
  t988 = (0x29 * extract<7:0>(v10585))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fde2ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d2b73d: mov rbp, rsp
    rbp = v2770;

    // 0x141d2b747: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d2b752: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141d2b77b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141d2b7a0: imul rax, r15
    rax = v2856;

    // 0x141d2b7cb: mov r8, rsi
    r8 = v2899;

    // 0x141d2b7d5: mov rcx, rsi
    rcx = v2903;

    // 0x141d2b7d8: mov r14, rsi
    r14 = v2903;

    // 0x141d2b7de: mov rsi, rcx
    rsi = v2909;

    // 0x141d2b7f4: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141d2b806: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d2b812: imul rdi, r8
    rdi = v2937;

    // 0x141d2b816: mov r10, r8
    r10 = v2901;

    // 0x141d2b828: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141d2b834: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141d2b840: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141d2b848: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141d2b857: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141d2b866: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141d2b875: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141d2b881: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141d2b890: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141d2b89f: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141d2b8c9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141d2b910: imul rdi, r15
    rdi = v3204;

    // 0x141d2b914: mov rsi, rcx
    rsi = v2909;

    // 0x141d2b930: imul r8, r10
    r8 = v3236;

    // 0x141d2b96f: imul rdi, r15
    rdi = v3321;

    // 0x141d2b973: mov rsi, rcx
    rsi = v2909;

    // 0x141d2b98f: imul r8, r10
    r8 = v3353;

    // 0x141d2b9ce: imul rdi, r15
    rdi = v3421;

    // 0x141d2b9d2: mov rsi, rcx
    rsi = v2909;

    // 0x141d2b9ee: imul r8, r10
    r8 = v3453;

    // 0x141d2ba2d: imul rdi, r15
    rdi = v3538;

    // 0x141d2ba31: mov rsi, rcx
    rsi = v2909;

    // 0x141d2ba4d: imul r8, r10
    r8 = v3570;

    // 0x141d2ba51: mov r13, r10
    r13 = v2991;

    // 0x141d2ba8f: imul rsi, r15
    rsi = v3640;

    // 0x141d2ba93: mov rdx, rcx
    rdx = v2909;

    // 0x141d2baaf: imul rdi, r10
    rdi = v3672;

    // 0x141d2bad7: mov r8, rsi
    r8 = v3721;

    // 0x141d2bb11: imul rsi, r15
    rsi = v3785;

    // 0x141d2bb15: mov rdx, rcx
    rdx = v2909;

    // 0x141d2bb31: imul rdi, r13
    rdi = v3817;

    // 0x141d2bb50: mov rdx, rcx
    rdx = v2909;

    // 0x141d2bb63: imul rsi, r15
    rsi = v3896;

    // 0x141d2bbad: imul rdx, r15
    rdx = v3988;

    // 0x141d2bbbe: mov rcx, r9
    rcx = v2835;

    // 0x141d2bbcb: mov rdx, rbx
    rdx = v3749;

    // 0x141d2bbce: imul rdx, r15
    rdx = v4048;

    // 0x141d2bbd9: imul rdi, r13
    rdi = v4065;

    // 0x141d2bbf1: mov rbx, r9
    rbx = v2835;

    // 0x141d2bc4d: imul rsi, r15
    rsi = v4196;

    // 0x141d2bc54: mov r13, rsi
    r13 = v4208;

    // 0x141d2bc94: mov r8, r14
    r8 = v2907;

    // 0x141d2bdf6: imul rax, qword ptr [rbp - 0xe8]
    rax = v4668;

    // 0x141d2be15: add r13, rcx
    r13 = v4698;

    // 0x141d2be54: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3055;

    // 0x141d2be5b: mov rsi, r8
    rsi = v4787;

    // 0x141d2be6c: mov rax, rsi
    rax = v4791;

    // 0x141d2be72: mov r14, rax
    r14 = v4802;

    // 0x141d2be87: mov rdx, r8
    rdx = v4787;

    // 0x141d2be8f: mov r13, r8
    r13 = v4787;

    // 0x141d2bea2: mov rsi, rax
    rsi = v4845;

    // 0x141d2bea5: mov r8, rdx
    r8 = v4846;

    // 0x141d2beae: mov rax, qword ptr [rbp - 0x18]
    rax = v4299;

    // 0x141d2beba: mov rax, qword ptr [rbp - 0x20]
    rax = v4337;

    // 0x141d2bec6: mov rax, qword ptr [rbp - 0x10]
    rax = v4375;

    // 0x141d2bed2: mov rax, qword ptr [rbp - 0x30]
    rax = v4413;

    // 0x141d2bede: mov rax, qword ptr [rbp - 0x58]
    rax = v4451;

    // 0x141d2beea: mov rax, qword ptr [rbp - 0x50]
    rax = v4489;

    // 0x141d2bef6: mov rax, qword ptr [rbp - 0x38]
    rax = v4527;

    // 0x141d2bf2d: mov r15, r9
    r15 = v4166;

    // 0x141d2bf37: imul r11, qword ptr [rbp - 0x28]
    r11 = v4779;

    // 0x141d2bf3c: add rsi, r14
    rsi = v4807;

    // 0x141d2bf6b: mov rdi, rsi
    rdi = v5061;

    // 0x141d2bf7f: mov rbx, rsi
    rbx = v5061;

    // 0x141d2bf9d: mov r10, qword ptr [rbp - 0x68]
    r10 = v3700;

    // 0x141d2bfc7: mov rcx, rsi
    rcx = v5061;

    // 0x141d2bff3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4073;

    // 0x141d2bffa: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4130;

    // 0x141d2c021: or rdx, rax
    rdx = v5407;

    // 0x141d2c032: mov rax, qword ptr [rbp - 0x108]
    rax = v4029;

    // 0x141d2c04c: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3598;

    // 0x141d2c053: imul rcx, rbx
    rcx = v5469;

    // 0x141d2c061: mov r12, qword ptr [rbp - 0x48]
    r12 = v2805;

    // 0x141d2c096: add rax, rdx
    rax = v5538;

    // 0x141d2c0aa: mov r14, qword ptr [rbp - 0x40]
    r14 = v3027;

    // 0x141d2c0ae: mov rdi, r14
    rdi = v5571;

    // 0x141d2c0b1: xor rdi, rax
    rdi = t1;

    // 0x141d2c0b4: imul rdi, rax
    rdi = t2;

    // 0x141d2c0b8: mov rcx, rdi
    rcx = v5582;

    // 0x141d2c0bb: shr rcx, 0x3c
    rcx = t3;

    // 0x141d2c0bf: mov rsi, rdi
    rsi = v5582;

    // 0x141d2c0c2: shr rsi, 0x20
    rsi = t4;

    // 0x141d2c0c6: shr rsi, cl
    rsi = t5;

    // 0x141d2c0d3: mov r9, r14
    r9 = v5571;

    // 0x141d2c0d6: xor r9, r8
    r9 = t6;

    // 0x141d2c0d9: imul r9, r8
    r9 = t7;

    // 0x141d2c0dd: mov rcx, r9
    rcx = v5622;

    // 0x141d2c0e0: shr rcx, 0x3c
    rcx = t8;

    // 0x141d2c0e4: mov rdx, r9
    rdx = v5622;

    // 0x141d2c0e7: shr rdx, 0x20
    rdx = t9;

    // 0x141d2c0eb: shr rdx, cl
    rdx = t10;

    // 0x141d2c0ee: xor rsi, rdi
    rsi = t11;

    // 0x141d2c0f1: imul rsi, rax
    rsi = t12;

    // 0x141d2c0f5: xor rdx, r9
    rdx = t13;

    // 0x141d2c0f8: imul rdx, r8
    rdx = t14;

    // 0x141d2c0fc: xor rsi, rdx
    rsi = t15;

    // 0x141d2c109: add rax, rsi
    rax = t16;

    // 0x141d2c116: mov rdi, r14
    rdi = v5571;

    // 0x141d2c119: xor rdi, rsi
    rdi = t17;

    // 0x141d2c11c: imul rdi, rsi
    rdi = t18;

    // 0x141d2c120: mov rcx, rdi
    rcx = v5701;

    // 0x141d2c123: shr rcx, 0x3c
    rcx = t19;

    // 0x141d2c127: mov r8, rdi
    r8 = v5701;

    // 0x141d2c12a: shr r8, 0x20
    r8 = t20;

    // 0x141d2c12e: shr r8, cl
    r8 = t21;

    // 0x141d2c131: xor r8, rdi
    r8 = t22;

    // 0x141d2c134: imul r8, rsi
    r8 = t23;

    // 0x141d2c138: xor r8, rdx
    r8 = t24;

    // 0x141d2c145: xor rdi, r8
    rdi = t25;

    // 0x141d2c152: mov r8, r14
    r8 = v5571;

    // 0x141d2c155: xor r8, rsi
    r8 = t26;

    // 0x141d2c158: imul r8, rsi
    r8 = t27;

    // 0x141d2c15c: mov rcx, r8
    rcx = v5768;

    // 0x141d2c15f: shr rcx, 0x3c
    rcx = t28;

    // 0x141d2c163: mov r9, r8
    r9 = v5768;

    // 0x141d2c166: shr r9, 0x20
    r9 = t29;

    // 0x141d2c16a: shr r9, cl
    r9 = t30;

    // 0x141d2c16d: xor r9, r8
    r9 = t31;

    // 0x141d2c170: imul r9, rsi
    r9 = t32;

    // 0x141d2c174: xor r9, rdx
    r9 = t33;

    // 0x141d2c181: xor rcx, r9
    rcx = t34;

    // 0x141d2c186: or rcx, rdi
    rcx = t35;

    // 0x141d2c189: sete sil
    rsi = t36;

    // 0x141d2c197: mov r8, r14
    r8 = v5571;

    // 0x141d2c19a: xor r8, rdi
    r8 = t37;

    // 0x141d2c19d: imul r8, rdi
    r8 = t38;

    // 0x141d2c1a1: mov rcx, r8
    rcx = v5851;

    // 0x141d2c1a4: shr rcx, 0x3c
    rcx = t39;

    // 0x141d2c1a8: mov r9, r8
    r9 = v5851;

    // 0x141d2c1ab: shr r9, 0x20
    r9 = t40;

    // 0x141d2c1af: shr r9, cl
    r9 = t41;

    // 0x141d2c1b2: xor r9, r8
    r9 = t42;

    // 0x141d2c1b5: imul r9, rdi
    r9 = t43;

    // 0x141d2c1b9: xor r9, rdx
    r9 = t44;

    // 0x141d2c1cb: sete dl
    rdx = t45;

    // 0x141d2c1ce: mov r9, rdx
    r9 = v5915;

    // 0x141d2c1db: mov r8, r14
    r8 = v5571;

    // 0x141d2c1de: xor r8, rdi
    r8 = t46;

    // 0x141d2c1e1: imul r8, rdi
    r8 = t47;

    // 0x141d2c1e5: mov rcx, r8
    rcx = v5930;

    // 0x141d2c1e8: shr rcx, 0x3c
    rcx = t48;

    // 0x141d2c1ec: mov rdx, r8
    rdx = v5930;

    // 0x141d2c1ef: shr rdx, 0x20
    rdx = t49;

    // 0x141d2c1f3: shr rdx, cl
    rdx = t50;

    // 0x141d2c200: mov r10, qword ptr [rbp - 0x78]
    r10 = v3856;

    // 0x141d2c20a: and r9d, esi
    r9 = t51;

    // 0x141d2c20d: mov r10, r9
    r10 = v5983;

    // 0x141d2c217: xor rdx, r8
    rdx = t52;

    // 0x141d2c21a: imul rdx, rdi
    rdx = t53;

    // 0x141d2c228: mov r8, r14
    r8 = v5571;

    // 0x141d2c22b: xor r8, rdi
    r8 = t54;

    // 0x141d2c22e: imul r8, rdi
    r8 = t55;

    // 0x141d2c232: mov rcx, r8
    rcx = v6025;

    // 0x141d2c235: shr rcx, 0x3c
    rcx = t56;

    // 0x141d2c239: mov rsi, r8
    rsi = v6025;

    // 0x141d2c23c: shr rsi, 0x20
    rsi = t57;

    // 0x141d2c240: shr rsi, cl
    rsi = t58;

    // 0x141d2c243: xor rsi, r8
    rsi = t59;

    // 0x141d2c246: imul rsi, rdi
    rsi = t60;

    // 0x141d2c24a: xor rsi, rdx
    rsi = t61;

    // 0x141d2c257: mov r8, r14
    r8 = v5571;

    // 0x141d2c25a: xor r8, rdi
    r8 = t62;

    // 0x141d2c25d: imul r8, rdi
    r8 = t63;

    // 0x141d2c261: mov rcx, r8
    rcx = v6083;

    // 0x141d2c264: shr rcx, 0x3c
    rcx = t64;

    // 0x141d2c268: mov r9, r8
    r9 = v6083;

    // 0x141d2c26b: shr r9, 0x20
    r9 = t65;

    // 0x141d2c26f: shr r9, cl
    r9 = t66;

    // 0x141d2c27c: xor rcx, rsi
    rcx = t67;

    // 0x141d2c27f: xor r9, r8
    r9 = t68;

    // 0x141d2c282: imul r9, rdi
    r9 = t69;

    // 0x141d2c286: xor r9, rdx
    r9 = t70;

    // 0x141d2c293: xor rdi, r9
    rdi = t71;

    // 0x141d2c296: or rdi, rcx
    rdi = t72;

    // 0x141d2c2a3: mov r8, r14
    r8 = v5571;

    // 0x141d2c2a6: xor r8, rsi
    r8 = t73;

    // 0x141d2c2a9: imul r8, rsi
    r8 = t74;

    // 0x141d2c2ad: mov rcx, r8
    rcx = v6166;

    // 0x141d2c2b0: shr rcx, 0x3c
    rcx = t75;

    // 0x141d2c2b4: mov r9, r8
    r9 = v6166;

    // 0x141d2c2b7: shr r9, 0x20
    r9 = t76;

    // 0x141d2c2bb: shr r9, cl
    r9 = t77;

    // 0x141d2c2be: xor r9, r8
    r9 = t78;

    // 0x141d2c2c1: imul r9, rsi
    r9 = t79;

    // 0x141d2c2c5: xor r9, rdx
    r9 = t80;

    // 0x141d2c2d2: xor rcx, r9
    rcx = t81;

    // 0x141d2c2d5: imul rax, r10
    rax = t82;

    // 0x141d2c2d9: mov r11, r12
    r11 = v5485;

    // 0x141d2c2df: mov r9, qword ptr [rbp - 0x28]
    r9 = v2833;

    // 0x141d2c2f4: sub rsi, rax
    rsi = t83;

    // 0x141d2c2f7: imul rsi, r8
    rsi = v6252;

    // 0x141d2c2fb: or rcx, rdi
    rcx = t84;

    // 0x141d2c308: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3916;

    // 0x141d2c319: sete cl
    rcx = t85;

    // 0x141d2c31c: and ecx, r9d
    rcx = t86;

    // 0x141d2c31f: mov r9, rcx
    r9 = v6293;

    // 0x141d2c330: mov r8, r14
    r8 = v5571;

    // 0x141d2c333: xor r8, rdi
    r8 = t87;

    // 0x141d2c336: imul r8, rdi
    r8 = t88;

    // 0x141d2c33a: mov rcx, r8
    rcx = v6324;

    // 0x141d2c33d: shr rcx, 0x3c
    rcx = t89;

    // 0x141d2c341: mov r10, r8
    r10 = v6324;

    // 0x141d2c344: shr r10, 0x20
    r10 = t90;

    // 0x141d2c348: shr r10, cl
    r10 = t91;

    // 0x141d2c34b: xor r10, r8
    r10 = t92;

    // 0x141d2c34e: imul r10, rdi
    r10 = t93;

    // 0x141d2c352: xor r10, rdx
    r10 = t94;

    // 0x141d2c35c: add rsi, rax
    rsi = t95;

    // 0x141d2c35f: mov rax, r10
    rax = v6364;

    // 0x141d2c362: sub rax, rsi
    rax = t96;

    // 0x141d2c36f: add r15, rax
    r15 = t97;

    // 0x141d2c37c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3120;

    // 0x141d2c380: mov rdi, r8
    rdi = v6412;

    // 0x141d2c383: xor rdi, rdx
    rdi = t98;

    // 0x141d2c386: imul rdi, rdx
    rdi = t99;

    // 0x141d2c38a: mov rcx, rdi
    rcx = v6423;

    // 0x141d2c38d: shr rcx, 0x3c
    rcx = t100;

    // 0x141d2c391: mov rax, rdi
    rax = v6423;

    // 0x141d2c394: shr rax, 0x20
    rax = t101;

    // 0x141d2c398: shr rax, cl
    rax = t102;

    // 0x141d2c39b: imul r15, r9
    r15 = t103;

    // 0x141d2c39f: add r15, rsi
    r15 = t104;

    // 0x141d2c3a2: xor rax, rdi
    rax = t105;

    // 0x141d2c3a5: imul rax, rdx
    rax = t106;

    // 0x141d2c3b3: mov rsi, r8
    rsi = v6412;

    // 0x141d2c3b6: mov r9, r8
    r9 = v6412;

    // 0x141d2c3b9: xor rsi, rdx
    rsi = t107;

    // 0x141d2c3bc: imul rsi, rdx
    rsi = t108;

    // 0x141d2c3c0: mov rcx, rsi
    rcx = v6488;

    // 0x141d2c3c3: shr rcx, 0x3c
    rcx = t109;

    // 0x141d2c3c7: mov rdi, rsi
    rdi = v6488;

    // 0x141d2c3ca: shr rdi, 0x20
    rdi = t110;

    // 0x141d2c3ce: shr rdi, cl
    rdi = t111;

    // 0x141d2c3d1: xor rdi, rsi
    rdi = t112;

    // 0x141d2c3d4: imul rdi, rdx
    rdi = t113;

    // 0x141d2c3d8: mov r8, rbx
    r8 = v5477;

    // 0x141d2c3eb: sub r13, r15
    r13 = t114;

    // 0x141d2c3f5: imul r13, rcx
    r13 = v6541;

    // 0x141d2c3f9: xor rdi, rax
    rdi = t115;

    // 0x141d2c406: xor rcx, rdi
    rcx = t116;

    // 0x141d2c410: sete r14b
    r14 = t117;

    // 0x141d2c422: mov rsi, r9
    rsi = v6479;

    // 0x141d2c425: mov rbx, r9
    rbx = v6479;

    // 0x141d2c428: xor rsi, rdx
    rsi = t118;

    // 0x141d2c42b: imul rsi, rdx
    rsi = t119;

    // 0x141d2c42f: mov rcx, rsi
    rcx = v6612;

    // 0x141d2c432: shr rcx, 0x3c
    rcx = t120;

    // 0x141d2c436: mov rdi, rsi
    rdi = v6612;

    // 0x141d2c439: shr rdi, 0x20
    rdi = t121;

    // 0x141d2c43d: shr rdi, cl
    rdi = t122;

    // 0x141d2c440: xor rdi, rsi
    rdi = t123;

    // 0x141d2c443: imul rdi, rdx
    rdi = t124;

    // 0x141d2c447: xor rdi, rax
    rdi = t125;

    // 0x141d2c456: xor rdx, rdi
    rdx = t126;

    // 0x141d2c460: sete cl
    rcx = t127;

    // 0x141d2c463: mov r9, rcx
    r9 = v6686;

    // 0x141d2c477: mov rsi, rbx
    rsi = v6603;

    // 0x141d2c47a: xor rsi, rdx
    rsi = t128;

    // 0x141d2c47d: imul rsi, rdx
    rsi = t129;

    // 0x141d2c481: mov rcx, rsi
    rcx = v6712;

    // 0x141d2c484: shr rcx, 0x3c
    rcx = t130;

    // 0x141d2c488: mov rdi, rsi
    rdi = v6712;

    // 0x141d2c48b: shr rdi, 0x20
    rdi = t131;

    // 0x141d2c48f: shr rdi, cl
    rdi = t132;

    // 0x141d2c49c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4008;

    // 0x141d2c4ae: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3081;

    // 0x141d2c4b2: mov r10, qword ptr [rbp - 0x18]
    r10 = v4872;

    // 0x141d2c4c1: xor rdi, rsi
    rdi = t133;

    // 0x141d2c4c4: imul rdi, rdx
    rdi = t134;

    // 0x141d2c4c8: mov esi, r14d
    rsi = t135;

    // 0x141d2c4cb: and sil, r9b
    rsi = t136;

    // 0x141d2c4ce: and sil, r8b
    rsi = t137;

    // 0x141d2c4d1: xor rdi, rax
    rdi = t138;

    // 0x141d2c4e1: xor rdx, rdi
    rdx = t139;

    // 0x141d2c4eb: sete r12b
    r12 = t140;

    // 0x141d2c500: xor rbx, rdx
    rbx = t141;

    // 0x141d2c503: imul rbx, rdx
    rbx = t142;

    // 0x141d2c507: mov rcx, rbx
    rcx = v6855;

    // 0x141d2c50a: shr rcx, 0x3c
    rcx = t143;

    // 0x141d2c50e: mov r8, rbx
    r8 = v6855;

    // 0x141d2c511: shr r8, 0x20
    r8 = t144;

    // 0x141d2c515: shr r8, cl
    r8 = t145;

    // 0x141d2c518: xor r8, rbx
    r8 = t146;

    // 0x141d2c51b: imul r8, rdx
    r8 = t147;

    // 0x141d2c51f: xor r8, rax
    r8 = t148;

    // 0x141d2c529: mov rcx, r8
    rcx = v6895;

    // 0x141d2c52c: sub rcx, r15
    rcx = t149;

    // 0x141d2c52f: sub rcx, r13
    rcx = t150;

    // 0x141d2c53c: add r10, rcx
    r10 = t151;

    // 0x141d2c549: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2945;

    // 0x141d2c550: mov r8, r14
    r8 = v6943;

    // 0x141d2c553: xor r8, rdi
    r8 = t152;

    // 0x141d2c556: imul r8, rdi
    r8 = t153;

    // 0x141d2c55a: mov rcx, r8
    rcx = v6954;

    // 0x141d2c55d: shr rcx, 0x3c
    rcx = t154;

    // 0x141d2c561: mov rdx, r8
    rdx = v6954;

    // 0x141d2c564: shr rdx, 0x20
    rdx = t155;

    // 0x141d2c568: shr rdx, cl
    rdx = t156;

    // 0x141d2c575: mov r11, r14
    r11 = v6943;

    // 0x141d2c578: xor r11, r9
    r11 = t157;

    // 0x141d2c57b: imul r11, r9
    r11 = t158;

    // 0x141d2c57f: mov rcx, r11
    rcx = v6994;

    // 0x141d2c582: shr rcx, 0x3c
    rcx = t159;

    // 0x141d2c586: mov rbx, r11
    rbx = v6994;

    // 0x141d2c589: shr rbx, 0x20
    rbx = t160;

    // 0x141d2c58d: shr rbx, cl
    rbx = t161;

    // 0x141d2c590: xor rdx, r8
    rdx = t162;

    // 0x141d2c593: imul rdx, rdi
    rdx = t163;

    // 0x141d2c597: xor rbx, r11
    rbx = t164;

    // 0x141d2c59a: imul rbx, r9
    rbx = t165;

    // 0x141d2c59e: movzx eax, sil
    rax = t166;

    // 0x141d2c5a2: and eax, r12d
    rax = t167;

    // 0x141d2c5a9: imul r10, rax
    r10 = t168;

    // 0x141d2c5ad: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x141d2c5b9: lea rax, [r10 + r13]
    rax = t169;

    // 0x141d2c5bd: add rax, r15
    rax = t170;

    // 0x141d2c5ca: sub rsi, rax
    rsi = t171;

    // 0x141d2c5d8: xor rbx, rdx
    rbx = t172;

    // 0x141d2c5e8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3014;

    // 0x141d2c5f6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4889;

    // 0x141d2c5fe: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3068;

    // 0x141d2c605: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4906;

    // 0x141d2c60d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3001;

    // 0x141d2c614: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4923;

    // 0x141d2c61c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4940;

    // 0x141d2c620: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3027;

    // 0x141d2c628: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4957;

    // 0x141d2c62c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3120;

    // 0x141d2c642: mov r8, r14
    r8 = v6943;

    // 0x141d2c645: xor r8, rdi
    r8 = t173;

    // 0x141d2c648: imul r8, rdi
    r8 = t174;

    // 0x141d2c64c: mov rcx, r8
    rcx = v7229;

    // 0x141d2c64f: shr rcx, 0x3c
    rcx = t175;

    // 0x141d2c653: mov r9, r8
    r9 = v7229;

    // 0x141d2c656: shr r9, 0x20
    r9 = t176;

    // 0x141d2c65a: shr r9, cl
    r9 = t177;

    // 0x141d2c65d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3094;

    // 0x141d2c664: mov r11, qword ptr [rbp - 0x38]
    r11 = v4974;

    // 0x141d2c66c: xor r9, r8
    r9 = t178;

    // 0x141d2c66f: imul r9, rdi
    r9 = t179;

    // 0x141d2c673: xor r9, rdx
    r9 = t180;

    // 0x141d2c683: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3107;

    // 0x141d2c68a: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4989;

    // 0x141d2c695: sete r11b
    r11 = t181;

    // 0x141d2c6a7: mov r8, r14
    r8 = v6943;

    // 0x141d2c6aa: xor r8, rdi
    r8 = t182;

    // 0x141d2c6ad: imul r8, rdi
    r8 = t183;

    // 0x141d2c6b1: mov rcx, r8
    rcx = v7333;

    // 0x141d2c6b4: shr rcx, 0x3c
    rcx = t184;

    // 0x141d2c6b8: mov r9, r8
    r9 = v7333;

    // 0x141d2c6bb: shr r9, 0x20
    r9 = t185;

    // 0x141d2c6bf: shr r9, cl
    r9 = t186;

    // 0x141d2c6c2: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4612;

    // 0x141d2c6c9: mov r12, qword ptr [rbp - 0x158]
    r12 = v5014;

    // 0x141d2c6d4: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4582;

    // 0x141d2c6db: mov r12, qword ptr [rbp - 0x160]
    r12 = v5029;

    // 0x141d2c6e6: xor r9, r8
    r9 = t187;

    // 0x141d2c6e9: imul r9, rdi
    r9 = t188;

    // 0x141d2c6ed: xor r9, rdx
    r9 = t189;

    // 0x141d2c6fd: sete bl
    rbx = t190;

    // 0x141d2c70d: xor r14, rdi
    r14 = t191;

    // 0x141d2c710: imul r14, rdi
    r14 = t192;

    // 0x141d2c714: mov rcx, r14
    rcx = v7435;

    // 0x141d2c717: shr rcx, 0x3c
    rcx = t193;

    // 0x141d2c71b: mov r9, r14
    r9 = v7435;

    // 0x141d2c71e: shr r9, 0x20
    r9 = t194;

    // 0x141d2c722: shr r9, cl
    r9 = t195;

    // 0x141d2c725: xor r9, r14
    r9 = t196;

    // 0x141d2c728: imul r9, rdi
    r9 = t197;

    // 0x141d2c72c: xor r9, rdx
    r9 = t198;

    // 0x141d2c72f: sub r9, r15
    r9 = t199;

    // 0x141d2c732: sub r9, r13
    r9 = t200;

    // 0x141d2c735: sub r9, r10
    r9 = t201;

    // 0x141d2c738: sub r9, rsi
    r9 = v7498;

    // 0x141d2c745: add rdx, r9
    rdx = t202;

    // 0x141d2c748: add rax, qword ptr [rbp - 0x118]
    rax = t203;

    // 0x141d2c74f: add rax, rsi
    rax = v7524;

    // 0x141d2c752: mov rdi, rax
    rdi = v7532;

    // 0x141d2c755: and r11b, byte ptr [rbp - 0x30]
    r11 = t204;

    // 0x141d2c759: and r11b, bl
    r11 = t205;

    // 0x141d2c75c: movzx eax, r11b
    rax = t206;

    // 0x141d2c766: mov rsi, rax
    rsi = v7560;

    // 0x141d2c76d: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x141d2c779: mov rax, qword ptr [rbp - 0x70]
    rax = v6275;

    // 0x141d2c788: add rdi, rdx
    rdi = v7540;

    // 0x141d2c792: mov rax, qword ptr [rbp - 0x68]
    rax = v6293;

    // 0x141d2c796: or rax, qword ptr [rbp - 0x78]
    rax = t207;

    // 0x141d2c7a3: mov rax, qword ptr [rbp - 0x40]
    rax = v3027;

    // 0x141d2c7a7: mov edi, eax
    rdi = t208;

    // 0x141d2c7a9: and edi, edx
    rdi = t209;

    // 0x141d2c7b1: mov ecx, eax
    rcx = t210;

    // 0x141d2c7b3: and ecx, r9d
    rcx = t211;

    // 0x141d2c7b6: add ecx, ecx
    rcx = t212;

    // 0x141d2c7b8: add r9d, eax
    r9 = t213;

    // 0x141d2c7bb: and r9d, edx
    r9 = t214;

    // 0x141d2c7be: neg ecx
    rcx = t215;

    // 0x141d2c7c0: lea r8d, [rax + rcx]
    r8 = t216;

    // 0x141d2c7c4: add r8d, 0x8fd3a
    r8 = t217;

    // 0x141d2c7cb: and r8d, edx
    r8 = t218;

    // 0x141d2c7ce: mov rcx, rax
    rcx = v7664;

    // 0x141d2c7d1: shr rcx, 0x15
    rcx = t219;

    // 0x141d2c7d5: mov r11d, ecx
    r11 = t220;

    // 0x141d2c7d8: and r11d, edx
    r11 = t221;

    // 0x141d2c7db: mov rbx, rax
    rbx = v7664;

    // 0x141d2c7de: shr rbx, 0x14
    rbx = t222;

    // 0x141d2c7e2: and ebx, 0x1d8fbc
    rbx = t223;

    // 0x141d2c7ed: seta sil
    rsi = t224;

    // 0x141d2c7f4: adc ecx, 0xec7de
    rcx = t225;

    // 0x141d2c7fa: mov edi, ecx
    rdi = t225;

    // 0x141d2c7fc: sub edi, ebx
    rdi = t226;

    // 0x141d2c7fe: sub edi, esi
    rdi = t227;

    // 0x141d2c800: mov r12d, edi
    r12 = t227;

    // 0x141d2c803: shl rdi, 0x15
    rdi = t228;

    // 0x141d2c807: or r8, rdi
    r8 = t229;

    // 0x141d2c80a: and r12d, edx
    r12 = t230;

    // 0x141d2c80d: mov rdi, rax
    rdi = v7664;

    // 0x141d2c810: shr rdi, 0x2a
    rdi = t231;

    // 0x141d2c814: mov r9d, edi
    r9 = t232;

    // 0x141d2c817: and r9d, edx
    r9 = t233;

    // 0x141d2c81a: mov r10, rax
    r10 = v7664;

    // 0x141d2c81d: shr r10, 0x29
    r10 = t234;

    // 0x141d2c821: and r10d, 0x3052
    r10 = t235;

    // 0x141d2c828: and ecx, edx
    rcx = t236;

    // 0x141d2c82a: or ebx, esi
    rbx = t237;

    // 0x141d2c82c: neg ebx
    rbx = t238;

    // 0x141d2c837: sete r14b
    r14 = t239;

    // 0x141d2c83b: mov r13d, r14d
    r13 = t240;

    // 0x141d2c83e: and r13d, esi
    r13 = t241;

    // 0x141d2c847: seta r15b
    r15 = t242;

    // 0x141d2c84b: or r13d, r15d
    r13 = t243;

    // 0x141d2c851: adc edi, 0x101829
    rdi = t244;

    // 0x141d2c861: and rcx, r8
    rcx = t245;

    // 0x141d2c864: mov r8d, edi
    r8 = t244;

    // 0x141d2c867: sub r8d, r10d
    r8 = t246;

    // 0x141d2c86a: sub r8d, r13d
    r8 = t247;

    // 0x141d2c86d: mov ebx, r8d
    rbx = t247;

    // 0x141d2c870: shl r8, 0x2a
    r8 = t248;

    // 0x141d2c874: or rcx, r8
    rcx = t249;

    // 0x141d2c877: mov r8, rax
    r8 = v7664;

    // 0x141d2c87a: shr r8, 0x3e
    r8 = t250;

    // 0x141d2c87e: shr rax, 0x3f
    rax = t251;

    // 0x141d2c882: xor eax, r8d
    rax = t252;

    // 0x141d2c885: and ebx, edx
    rbx = t253;

    // 0x141d2c887: and edi, edx
    rdi = t254;

    // 0x141d2c88c: seta dl
    rdx = t255;

    // 0x141d2c88f: xor dl, al
    rdx = t256;

    // 0x141d2c891: and r14b, sil
    r14 = t257;

    // 0x141d2c894: or r15b, r14b
    r15 = t258;

    // 0x141d2c897: or r13d, r10d
    r13 = t259;

    // 0x141d2c89a: sete sil
    rsi = t260;

    // 0x141d2c89e: and sil, r15b
    rsi = t261;

    // 0x141d2c8a3: seta bl
    rbx = t262;

    // 0x141d2c8b0: mov r8, qword ptr [rbp - 0x188]
    r8 = v4710;

    // 0x141d2c8b7: mov r9, qword ptr [rbp - 0x168]
    r9 = v5550;

    // 0x141d2c8c2: or bl, sil
    rbx = t263;

    // 0x141d2c8c5: xor bl, dl
    rbx = t264;

    // 0x141d2c8c7: movzx edx, bl
    rdx = t265;

    // 0x141d2c8ca: shl rdx, 0x3f
    rdx = t266;

    // 0x141d2c8ce: btr rcx, 0x3f
    rcx = t267;

    // 0x141d2c8d3: or rcx, rdx
    rcx = t268;

    // 0x141d2c8d6: mov rax, qword ptr [rbp - 0x10]
    rax = v7601;

    // 0x141d2c8da: sub rcx, rax
    rcx = v8179;

    // 0x141d2c8dd: imul rcx, qword ptr [rbp - 0x20]
    rcx = t269;

    // 0x141d2c8e2: add rcx, rax
    rcx = v8196;

    // 0x141d2c900: mov rax, qword ptr [rbp - 0xa0]
    rax = v2835;

    // 0x141d2c907: sub rax, rcx
    rax = t270;

    // 0x141d2c90a: add rdx, rax
    rdx = t271;

    // 0x141d2c90d: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8237;

    // 0x141d2c912: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2945;

    // 0x141d2c919: mov rsi, r13
    rsi = v8249;

    // 0x141d2c91c: sub rsi, rcx
    rsi = t272;

    // 0x141d2c91f: sub rsi, rdx
    rsi = t273;

    // 0x141d2c922: imul rsi, qword ptr [rbp - 0x18]
    rsi = t274;

    // 0x141d2c927: lea rax, [rcx + rdx]
    rax = t275;

    // 0x141d2c92b: add rax, rsi
    rax = t276;

    // 0x141d2c92e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7560;

    // 0x141d2c932: or rdi, qword ptr [rbp - 0x80]
    rdi = v7103;

    // 0x141d2c940: mov ebx, r13d
    rbx = t277;

    // 0x141d2c943: and ebx, r11d
    rbx = t278;

    // 0x141d2c946: mov edi, r13d
    rdi = t279;

    // 0x141d2c949: and edi, 0xf1c68d
    rdi = t280;

    // 0x141d2c94f: add edi, edi
    rdi = t281;

    // 0x141d2c951: lea r15d, [r13 + 0x1f1c68d]
    r15 = t282;

    // 0x141d2c958: and r15d, r11d
    r15 = t283;

    // 0x141d2c95b: neg edi
    rdi = t284;

    // 0x141d2c95d: lea r8d, [rdi + r13]
    r8 = t285;

    // 0x141d2c961: add r8d, 0x1f1c68d
    r8 = t286;

    // 0x141d2c968: and r8d, r11d
    r8 = t287;

    // 0x141d2c96b: mov rdi, r13
    rdi = v8249;

    // 0x141d2c96e: shr rdi, 0x19
    rdi = t288;

    // 0x141d2c972: mov r9d, edi
    r9 = t289;

    // 0x141d2c975: and r9d, r11d
    r9 = t290;

    // 0x141d2c978: mov r10, r13
    r10 = v8249;

    // 0x141d2c97b: shr r10, 0x18
    r10 = t291;

    // 0x141d2c97f: and r10d, 0x183bcad
    r10 = t292;

    // 0x141d2c98c: seta r14b
    r14 = t293;

    // 0x141d2c993: adc edi, 0x1c1de56
    rdi = t294;

    // 0x141d2c999: mov r15d, edi
    r15 = t294;

    // 0x141d2c99c: sub r15d, r10d
    r15 = t295;

    // 0x141d2c99f: sub r15d, r14d
    r15 = t296;

    // 0x141d2c9a2: mov ebx, r15d
    rbx = t296;

    // 0x141d2c9a5: shl r15, 0x19
    r15 = t297;

    // 0x141d2c9a9: or r8, r15
    r8 = t298;

    // 0x141d2c9ac: and ebx, r11d
    rbx = t299;

    // 0x141d2c9af: and edi, r11d
    rdi = t300;

    // 0x141d2c9b2: mov r11, r13
    r11 = v8249;

    // 0x141d2c9b5: shr r11, 0x32
    r11 = t301;

    // 0x141d2c9b9: mov r15, r13
    r15 = v8249;

    // 0x141d2c9bc: shr r15, 0x31
    r15 = t302;

    // 0x141d2c9c0: and r15d, 0x2a75
    r15 = t303;

    // 0x141d2c9c7: add r10d, r14d
    r10 = t304;

    // 0x141d2c9ca: neg r10d
    r10 = t305;

    // 0x141d2c9d7: sete r12b
    r12 = t306;

    // 0x141d2c9db: and r12d, r14d
    r12 = t307;

    // 0x141d2c9e3: seta r10b
    r10 = t308;

    // 0x141d2c9e7: or r10d, r12d
    r10 = t309;

    // 0x141d2c9ea: add r10d, r15d
    r10 = t310;

    // 0x141d2c9f0: adc r11w, 0
    r11 = t311;

    // 0x141d2c9f5: sub r11d, r10d
    r11 = t312;

    // 0x141d2ca02: and r10, r8
    r10 = t313;

    // 0x141d2ca05: sub r10, rcx
    r10 = t314;

    // 0x141d2ca08: add r11d, 0x153a
    r11 = t315;

    // 0x141d2ca0f: shl r11, 0x32
    r11 = t316;

    // 0x141d2ca13: add r10, r11
    r10 = t317;

    // 0x141d2ca16: sub r10, rdx
    r10 = t318;

    // 0x141d2ca19: sub r10, rsi
    r10 = t319;

    // 0x141d2ca1c: mov r12, qword ptr [rbp - 0x10]
    r12 = v8285;

    // 0x141d2ca24: add r10, rax
    r10 = v8275;

    // 0x141d2ca27: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v2974;

    // 0x141d2ca2e: mov rax, rdi
    rax = v8697;

    // 0x141d2ca31: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3107;

    // 0x141d2ca38: sub rax, rsi
    rax = t320;

    // 0x141d2ca3b: mov r11, qword ptr [rbp - 0x20]
    r11 = v7644;

    // 0x141d2ca3f: mov rcx, r11
    rcx = v8711;

    // 0x141d2ca42: imul rcx, rax
    rcx = t321;

    // 0x141d2ca50: mov r8, qword ptr [rbp - 0x48]
    r8 = v2805;

    // 0x141d2ca57: add rsi, rcx
    rsi = t322;

    // 0x141d2ca5a: sub rdx, rsi
    rdx = t323;

    // 0x141d2ca67: add r14, rdx
    r14 = t324;

    // 0x141d2ca6a: mov r9, qword ptr [rbp - 0x28]
    r9 = v6549;

    // 0x141d2ca6e: imul r14, r9
    r14 = v8748;

    // 0x141d2ca72: add rcx, r14
    rcx = t325;

    // 0x141d2ca75: sub rax, rcx
    rax = t326;

    // 0x141d2ca7b: mov rbx, r8
    rbx = v8721;

    // 0x141d2ca84: mov rdx, rdi
    rdx = v8697;

    // 0x141d2ca87: and rdx, 0xffffffffffffff00
    rdx = t327;

    // 0x141d2ca8e: sub rdx, rsi
    rdx = t328;

    // 0x141d2ca94: add rdx, rcx
    rdx = t329;

    // 0x141d2ca97: sub rdx, r14
    rdx = t330;

    // 0x141d2ca9a: add r14, rsi
    r14 = t331;

    // 0x141d2ca9d: mov r8, qword ptr [rbp - 0x18]
    r8 = v7050;

    // 0x141d2caa1: imul rax, r8
    rax = t332;

    // 0x141d2caa5: sub rdx, rax
    rdx = t333;

    // 0x141d2caa8: add r14, rax
    r14 = t334;

    // 0x141d2caaf: add r14, rdx
    r14 = v8854;

    // 0x141d2cabf: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3001;

    // 0x141d2cad6: mov rdi, qword ptr [rbp - 0x138]
    rdi = v6819;

    // 0x141d2cadd: or rdi, qword ptr [rbp - 0x140]
    rdi = t335;

    // 0x141d2cae6: mov r15, rbx
    r15 = v8780;

    // 0x141d2caeb: mov sil, byte ptr [rbp - 0xd8]
    rsi = t336;

    // 0x141d2caf5: or rdi, qword ptr [rbp - 0x148]
    rdi = t337;

    // 0x141d2cafc: setne bl
    rbx = t338;

    // 0x141d2cb0c: or bl, sil
    rbx = t338;

    // 0x141d2cb0f: and bl, dl
    rbx = t339;

    // 0x141d2cb11: movzx ecx, bl
    rcx = t340;

    // 0x141d2cb14: or rcx, r12
    rcx = v8962;

    // 0x141d2cb1e: imul rax, rcx
    rax = t341;

    // 0x141d2cb22: add rdi, rax
    rdi = t342;

    // 0x141d2cb2c: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3948;

    // 0x141d2cb33: add rax, qword ptr [rbp - 0x98]
    rax = t343;

    // 0x141d2cb3a: sub rax, qword ptr [rbp - 0xa0]
    rax = t344;

    // 0x141d2cb41: mov rdi, r11
    rdi = v8711;

    // 0x141d2cb44: or rdi, r9
    rdi = t345;

    // 0x141d2cb4e: or rdi, r8
    rdi = t346;

    // 0x141d2cb51: imul rdi, rax
    rdi = t347;

    // 0x141d2cb55: mov rax, qword ptr [rbp - 0x108]
    rax = v4029;

    // 0x141d2cb7a: sub rax, rdi
    rax = t348;

    // 0x141d2cb7d: mov rcx, rax
    rcx = v9092;

    // 0x141d2cb8a: add rax, rcx
    rax = t349;

    // 0x141d2cb8d: add rdi, qword ptr [rbp - 0x1a8]
    rdi = t350;

    // 0x141d2cb98: add rdi, rax
    rdi = v9112;

    // 0x141d2cb9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3027;

    // 0x141d2cb9f: sub r13, rdx
    r13 = t351;

    // 0x141d2cba6: add r13, rdx
    r13 = v9132;

    // 0x141d2cbb0: mov r13, qword ptr [rbp - 0x70]
    r13 = v6275;

    // 0x141d2cbb7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3120;

    // 0x141d2cbbb: or eax, ecx
    rax = t352;

    // 0x141d2cbbd: lea r9d, [rcx + r13]
    r9 = t353;

    // 0x141d2cbc1: mov edx, r9d
    rdx = t353;

    // 0x141d2cbcd: mov r8d, ecx
    r8 = t354;

    // 0x141d2cbd0: and r8d, r15d
    r8 = t355;

    // 0x141d2cbd3: and edx, r15d
    rdx = t356;

    // 0x141d2cbd9: mov rax, rcx
    rax = v9169;

    // 0x141d2cbdc: shr rax, 0x18
    rax = t357;

    // 0x141d2cbe0: mov ebx, eax
    rbx = t358;

    // 0x141d2cbe2: and ebx, r15d
    rbx = t359;

    // 0x141d2cbe5: mov r12, r13
    r12 = v9165;

    // 0x141d2cbec: lea r11d, [r12 + rax]
    r11 = t360;

    // 0x141d2cbf0: or eax, r12d
    rax = t361;

    // 0x141d2cc02: seta r8b
    r8 = t362;

    // 0x141d2cc06: add r11d, esi
    r11 = t360;

    // 0x141d2cc09: mov edx, r11d
    rdx = t360;

    // 0x141d2cc0c: and edx, r15d
    rdx = t363;

    // 0x141d2cc12: sub r11d, r8d
    r11 = t364;

    // 0x141d2cc15: and r15d, r11d
    r15 = t365;

    // 0x141d2cc18: shl r11, 0x18
    r11 = t366;

    // 0x141d2cc1c: or r9, r11
    r9 = v9337;

    // 0x141d2cc23: shr rcx, 0x30
    rcx = t367;

    // 0x141d2cc2e: or r11d, ecx
    r11 = t368;

    // 0x141d2cc5a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7623;

    // 0x141d2cc61: lea rdx, [r15 + rdx + 0x279f6]
    rdx = t369;

    // 0x141d2cc6d: mov r12, qword ptr [rbp - 0x190]
    r12 = v2673;

    // 0x141d2cc82: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8986;

    // 0x141d2cc93: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9146;

    // 0x141d2cca2: seta cl
    rcx = t370;

    // 0x141d2cca5: add eax, r8d
    rax = t371;

    // 0x141d2cca8: neg eax
    rax = t372;

    // 0x141d2ccb1: sete dl
    rdx = t373;

    // 0x141d2ccb4: and edx, r8d
    rdx = t374;

    // 0x141d2ccb7: or edx, ecx
    rdx = t375;

    // 0x141d2ccb9: add edx, r11d
    rdx = t376;

    // 0x141d2ccbc: add r13d, dword ptr [rbp - 0x60]
    r13 = t377;

    // 0x141d2ccc0: add r13d, ebx
    r13 = t377;

    // 0x141d2ccc3: sub r13d, edx
    r13 = t378;

    // 0x141d2ccd0: and rax, r9
    rax = t379;

    // 0x141d2ccd3: shl r13, 0x30
    r13 = t380;

    // 0x141d2ccd7: or rax, r13
    rax = t381;

    // 0x141d2ccda: mov r9, qword ptr [rbp - 0x10]
    r9 = v8285;

    // 0x141d2ccde: mov rcx, r9
    rcx = v9655;

    // 0x141d2cce1: mov r10, qword ptr [rbp - 0x18]
    r10 = v7050;

    // 0x141d2cce5: or rcx, r10
    rcx = v9659;

    // 0x141d2cce8: or rcx, qword ptr [rbp - 0x88]
    rcx = t382;

    // 0x141d2ccef: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3042;

    // 0x141d2ccf6: sub rdx, rax
    rdx = t383;

    // 0x141d2ccf9: imul rdx, rcx
    rdx = t384;

    // 0x141d2ccfd: add rdx, rax
    rdx = t385;

    // 0x141d2cd16: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3055;

    // 0x141d2cd21: mov r13, qword ptr [rbp - 0x20]
    r13 = v7644;

    // 0x141d2cd25: mov rcx, r13
    rcx = v9718;

    // 0x141d2cd3e: add rax, rsi
    rax = v9714;

    // 0x141d2cd53: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5423;

    // 0x141d2cd62: add rdi, rsi
    rdi = v9752;

    // 0x141d2cd65: add rdx, rsi
    rdx = v9754;

    // 0x141d2cd68: add r8, qword ptr [rbp - 0x100]
    r8 = v4582;

    // 0x141d2cd6f: add r8, rcx
    r8 = v9776;

    // 0x141d2cd72: mov r14, qword ptr [rbp - 0x28]
    r14 = v6549;

    // 0x141d2cd76: imul rdi, r14
    rdi = v9760;

    // 0x141d2cd7a: add rax, rdi
    rax = v9794;

    // 0x141d2cd80: mov rcx, r8
    rcx = v9784;

    // 0x141d2cd86: imul rdx, r10
    rdx = t386;

    // 0x141d2cd8a: add rax, rdx
    rax = t387;

    // 0x141d2cd8d: sub rcx, rdx
    rcx = t388;

    // 0x141d2cd94: add rcx, rax
    rcx = v9828;

    // 0x141d2cda9: mov r11, qword ptr [rbp - 0x48]
    r11 = v2805;

    // 0x141d2cdb0: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3068;

    // 0x141d2cdb7: sub rdx, rax
    rdx = t389;

    // 0x141d2cdc4: add rcx, rdx
    rcx = t390;

    // 0x141d2cdc7: imul rcx, qword ptr [rbp - 0x90]
    rcx = t391;

    // 0x141d2cddc: add rdx, rcx
    rdx = t392;

    // 0x141d2cdf1: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3146;

    // 0x141d2cdf8: sub r8, rcx
    r8 = v9935;

    // 0x141d2ce00: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3133;

    // 0x141d2ce07: sbb r9, rsi
    r9 = v9947;

    // 0x141d2ce0a: mov al, byte ptr [rbp - 0x50]
    rax = t393;

    // 0x141d2ce0d: and al, byte ptr [rbp - 0x30]
    rax = t394;

    // 0x141d2ce10: and al, byte ptr [rbp - 0x58]
    rax = t395;

    // 0x141d2ce13: movzx ebx, al
    rbx = t396;

    // 0x141d2ce16: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4166;

    // 0x141d2ce1f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3598;

    // 0x141d2ce31: mov eax, dword ptr [rbp - 0xec]
    rax = t397;

    // 0x141d2ce37: and al, byte ptr [rbp - 1]
    rax = t398;

    // 0x141d2ce3a: and al, dil
    rax = t399;

    // 0x141d2ce3d: movzx edx, al
    rdx = t400;

    // 0x141d2ce40: mov rax, qword ptr [rbp - 0x178]
    rax = v6686;

    // 0x141d2ce47: and eax, edx
    rax = t401;

    // 0x141d2ce49: or eax, ebx
    rax = t402;

    // 0x141d2ce4b: mov rdi, r9
    rdi = v9949;

    // 0x141d2ce55: or rdi, rdx
    rdi = v10057;

    // 0x141d2ce58: add rax, rcx
    rax = v9933;

    // 0x141d2ce7b: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3159;

    // 0x141d2ce82: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6745;

    // 0x141d2ce89: sub rcx, rsi
    rcx = v10115;

    // 0x141d2ce8c: imul r13, rcx
    r13 = t403;

    // 0x141d2ce90: mov rdx, rcx
    rdx = v10119;

    // 0x141d2ce93: add rsi, r13
    rsi = v10127;

    // 0x141d2ce96: sub rax, rsi
    rax = t404;

    // 0x141d2cea3: add rcx, rax
    rcx = t405;

    // 0x141d2cea6: imul rcx, r14
    rcx = v10151;

    // 0x141d2ceaa: add r13, rcx
    r13 = t406;

    // 0x141d2cead: sub rdx, r13
    rdx = t407;

    // 0x141d2ceb0: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9066;

    // 0x141d2ceb7: sub rdi, rsi
    rdi = t408;

    // 0x141d2ceba: lea rax, [rsi + rcx]
    rax = t409;

    // 0x141d2cebe: sub rdi, rcx
    rdi = t410;

    // 0x141d2cec1: imul rdx, r10
    rdx = t411;

    // 0x141d2cec5: add rax, rdx
    rax = t412;

    // 0x141d2cec8: sub rdi, rdx
    rdi = t413;

    // 0x141d2ced5: add rcx, rdi
    rcx = t414;

    // 0x141d2cedd: add rcx, rax
    rcx = v10203;

    // 0x141d2cee8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6364;

    // 0x141d2ceef: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6895;

    // 0x141d2cef6: sub rdx, rcx
    rdx = t415;

    // 0x141d2cf03: add rax, rdx
    rax = t416;

    // 0x141d2cf06: add rcx, qword ptr [rbp - 0x118]
    rcx = t417;

    // 0x141d2cf0d: mov rdx, rcx
    rdx = v10274;

    // 0x141d2cf1a: add rcx, rdx
    rcx = t418;

    // 0x141d2cf1d: imul rax, r10
    rax = t419;

    // 0x141d2cf21: add rcx, rax
    rcx = t420;

    // 0x141d2cf36: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5983;

    // 0x141d2cf3d: imul rax, rcx
    rax = t421;

    // 0x141d2cf4b: imul rdx, rcx
    rdx = t422;

    // 0x141d2cf59: add rcx, rdx
    rcx = t423;

    // 0x141d2cf5c: imul rcx, qword ptr [rbp - 0x78]
    rcx = v10333;

    // 0x141d2cf61: sub rdx, rcx
    rdx = t424;

    // 0x141d2cf6e: add rsi, rdx
    rsi = t425;

    // 0x141d2cf71: imul rsi, qword ptr [rbp - 0x68]
    rsi = t426;

    // 0x141d2cf76: sub rdx, rsi
    rdx = t427;

    // 0x141d2cf83: add rdi, rdx
    rdi = t428;

    // 0x141d2cf86: imul rdi, r14
    rdi = v10377;

    // 0x141d2cf8a: sub rdx, rdi
    rdx = t429;

    // 0x141d2cf8d: add r15, rdx
    r15 = t430;

    // 0x141d2cf90: imul r15, r10
    r15 = t431;

    // 0x141d2cf94: sub rdx, r15
    rdx = t432;

    // 0x141d2cfa1: add r8, rdx
    r8 = t433;

    // 0x141d2cfa9: sub rdx, r8
    rdx = v10409;

    // 0x141d2cfb6: add r9, rdx
    r9 = t434;

    // 0x141d2cfbe: add rax, qword ptr [rbp - 0xa0]
    rax = t435;

    // 0x141d2cfc5: add rax, rcx
    rax = t436;

    // 0x141d2cfc8: add rax, rsi
    rax = t437;

    // 0x141d2cfcb: add rax, rdi
    rax = t438;

    // 0x141d2cfce: add rax, r15
    rax = t439;

    // 0x141d2cfd1: add rax, r8
    rax = v10485;

    // 0x141d2cfd4: add rax, r9
    rax = v10493;

    // 0x141d2cfe1: add rcx, rax
    rcx = t440;

    // 0x141d2cfe4: add rcx, qword ptr [rbp - 0x40]
    rcx = t441;

    // 0x141d2cfef: pop rbp
    rbp = v2057;

    // 0x14046c2a2: mov rsp, r12
    rsp = v9473;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8689;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8866;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9508;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9124;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9532;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9689;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9848;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9912;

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
    rdx = v10233;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046c2b2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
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
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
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
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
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
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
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
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t484;
    *(uint8_t*)0x7fff001fef3e = t485;
    *(uint8_t*)0x7fff001fef3d = t486;
    *(uint8_t*)0x7fff001fef3c = t487;
    *(uint8_t*)0x7fff001fef3b = t488;
    *(uint8_t*)0x7fff001fef3a = t489;
    *(uint8_t*)0x7fff001fef39 = t490;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t491;
    *(uint8_t*)0x7fff001fef46 = t492;
    *(uint8_t*)0x7fff001fef45 = t493;
    *(uint8_t*)0x7fff001fef44 = t494;
    *(uint8_t*)0x7fff001fef43 = t495;
    *(uint8_t*)0x7fff001fef42 = t496;
    *(uint8_t*)0x7fff001fef41 = t497;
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
    *(uint8_t*)0x7fff001fef67 = t498;
    *(uint8_t*)0x7fff001fef66 = t499;
    *(uint8_t*)0x7fff001fef65 = t500;
    *(uint8_t*)0x7fff001fef64 = t501;
    *(uint8_t*)0x7fff001fef63 = t502;
    *(uint8_t*)0x7fff001fef62 = t503;
    *(uint8_t*)0x7fff001fef61 = t504;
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
    *(uint8_t*)0x7fff001fef97 = t505;
    *(uint8_t*)0x7fff001fef96 = t506;
    *(uint8_t*)0x7fff001fef95 = t507;
    *(uint8_t*)0x7fff001fef94 = t508;
    *(uint8_t*)0x7fff001fef93 = t509;
    *(uint8_t*)0x7fff001fef92 = t510;
    *(uint8_t*)0x7fff001fef91 = t511;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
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

    // 0x140449ca2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fde2fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fde30c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d2b73c: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d2b74b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x98;
    *(uint8_t*)0x7fff001fed1e = 0xea;
    *(uint8_t*)0x7fff001fed1d = 0xba;
    *(uint8_t*)0x7fff001fed1c = 0xb7;
    *(uint8_t*)0x7fff001fed1b = 0x49;
    *(uint8_t*)0x7fff001fed1a = 0xb0;
    *(uint8_t*)0x7fff001fed19 = 0xb0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141d2b774: cmp r11, rax
    *(bytes<0>*)<sym> = 0x538e04003946c3c2;

    // 0x141d2b7ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3ac5a96d9f911ddd;

    // 0x141d2b7c4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3ac5a96d9f911dde;

    // 0x141d2b7f9: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t526;
    *(uint8_t*)0x7fff001fed8e = t527;
    *(uint8_t*)0x7fff001fed8d = t528;
    *(uint8_t*)0x7fff001fed8c = t529;
    *(uint8_t*)0x7fff001fed8b = t530;
    *(uint8_t*)0x7fff001fed8a = t531;
    *(uint8_t*)0x7fff001fed89 = t532;
    *(uint64_t*)0x7fff001fed88 = v2945;

    // 0x141d2b80b: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t533;
    *(uint8_t*)0x7fff001fec86 = t534;
    *(uint8_t*)0x7fff001fec85 = t535;
    *(uint8_t*)0x7fff001fec84 = t536;
    *(uint8_t*)0x7fff001fec83 = t537;
    *(uint8_t*)0x7fff001fec82 = t538;
    *(uint8_t*)0x7fff001fec81 = t539;
    *(uint64_t*)0x7fff001fec80 = v2974;

    // 0x141d2b821: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3001;

    // 0x141d2b82d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t540;
    *(uint8_t*)0x7fff001fed9e = t541;
    *(uint8_t*)0x7fff001fed9d = t542;
    *(uint8_t*)0x7fff001fed9c = t543;
    *(uint8_t*)0x7fff001fed9b = t544;
    *(uint8_t*)0x7fff001fed9a = t545;
    *(uint8_t*)0x7fff001fed99 = t546;
    *(uint64_t*)0x7fff001fed98 = v3014;

    // 0x141d2b83c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t547;
    *(uint8_t*)0x7fff001fedf6 = t548;
    *(uint8_t*)0x7fff001fedf5 = t549;
    *(uint8_t*)0x7fff001fedf4 = t550;
    *(uint8_t*)0x7fff001fedf3 = t551;
    *(uint8_t*)0x7fff001fedf2 = t552;
    *(uint8_t*)0x7fff001fedf1 = t553;
    *(uint64_t*)0x7fff001fedf0 = v3027;

    // 0x141d2b850: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t554;
    *(uint8_t*)0x7fff001fec7e = t555;
    *(uint8_t*)0x7fff001fec7d = t556;
    *(uint8_t*)0x7fff001fec7c = t557;
    *(uint8_t*)0x7fff001fec7b = t558;
    *(uint8_t*)0x7fff001fec7a = t559;
    *(uint8_t*)0x7fff001fec79 = t560;
    *(uint64_t*)0x7fff001fec78 = v3042;

    // 0x141d2b85f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3055;

    // 0x141d2b86e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t561;
    *(uint8_t*)0x7fff001fed26 = t562;
    *(uint8_t*)0x7fff001fed25 = t563;
    *(uint8_t*)0x7fff001fed24 = t564;
    *(uint8_t*)0x7fff001fed23 = t565;
    *(uint8_t*)0x7fff001fed22 = t566;
    *(uint8_t*)0x7fff001fed21 = t567;
    *(uint64_t*)0x7fff001fed20 = v3068;

    // 0x141d2b87d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t568;
    *(uint8_t*)0x7fff001fedb6 = t569;
    *(uint8_t*)0x7fff001fedb5 = t570;
    *(uint8_t*)0x7fff001fedb4 = t571;
    *(uint8_t*)0x7fff001fedb3 = t572;
    *(uint8_t*)0x7fff001fedb2 = t573;
    *(uint8_t*)0x7fff001fedb1 = t574;
    *(uint64_t*)0x7fff001fedb0 = v3081;

    // 0x141d2b889: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t575;
    *(uint8_t*)0x7fff001fed6e = t576;
    *(uint8_t*)0x7fff001fed6d = t577;
    *(uint8_t*)0x7fff001fed6c = t578;
    *(uint8_t*)0x7fff001fed6b = t579;
    *(uint8_t*)0x7fff001fed6a = t580;
    *(uint8_t*)0x7fff001fed69 = t581;
    *(uint64_t*)0x7fff001fed68 = v3094;

    // 0x141d2b898: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t582;
    *(uint8_t*)0x7fff001fedae = t583;
    *(uint8_t*)0x7fff001fedad = t584;
    *(uint8_t*)0x7fff001fedac = t585;
    *(uint8_t*)0x7fff001fedab = t586;
    *(uint8_t*)0x7fff001fedaa = t587;
    *(uint8_t*)0x7fff001feda9 = t588;
    *(uint64_t*)0x7fff001feda8 = v3107;

    // 0x141d2b8a7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t589;
    *(uint8_t*)0x7fff001fedd6 = t590;
    *(uint8_t*)0x7fff001fedd5 = t591;
    *(uint8_t*)0x7fff001fedd4 = t592;
    *(uint8_t*)0x7fff001fedd3 = t593;
    *(uint8_t*)0x7fff001fedd2 = t594;
    *(uint8_t*)0x7fff001fedd1 = t595;
    *(uint64_t*)0x7fff001fedd0 = v3120;

    // 0x141d2b8b3: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3133;

    // 0x141d2b8c2: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3146;

    // 0x141d2b8d1: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t596;
    *(uint8_t*)0x7fff001fec66 = t597;
    *(uint8_t*)0x7fff001fec65 = t598;
    *(uint8_t*)0x7fff001fec64 = t599;
    *(uint8_t*)0x7fff001fec63 = t600;
    *(uint8_t*)0x7fff001fec62 = t601;
    *(uint8_t*)0x7fff001fec61 = t602;
    *(uint64_t*)0x7fff001fec60 = v3159;

    // 0x141d2bab6: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3700;

    // 0x141d2bb35: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3598;

    // 0x141d2bb3f: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3856;

    // 0x141d2bb6d: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3916;

    // 0x141d2bb7b: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0xbc;
    *(uint8_t*)0x7fff001fec9e = 0x8c;
    *(uint8_t*)0x7fff001fec9d = 0x50;
    *(uint8_t*)0x7fff001fec9c = 0xfb;
    *(uint8_t*)0x7fff001fec9b = 0x30;
    *(uint8_t*)0x7fff001fec9a = 0x7d;
    *(uint8_t*)0x7fff001fec99 = 0xe0;
    *(uint64_t*)0x7fff001fec98 = v3745;

    // 0x141d2bb85: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x5a;
    *(uint8_t*)0x7fff001fec96 = 0xc9;
    *(uint8_t*)0x7fff001fec95 = 0xcf;
    *(uint8_t*)0x7fff001fec94 = 0xf2;
    *(uint8_t*)0x7fff001fec93 = 0x8;
    *(uint8_t*)0x7fff001fec92 = 0x99;
    *(uint8_t*)0x7fff001fec91 = 0xaf;
    *(uint64_t*)0x7fff001fec90 = v3948;

    // 0x141d2bbb7: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4008;

    // 0x141d2bbc4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xfe;
    *(uint8_t*)0x7fff001fed2b = 0xbf;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xc2;
    *(uint64_t*)0x7fff001fed28 = v4029;

    // 0x141d2bbd2: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x141d2bbdd: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v4073;

    // 0x141d2bbf4: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x141d2bbfe: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xa5;
    *(uint8_t*)0x7fff001fec8e = 0x36;
    *(uint8_t*)0x7fff001fec8d = 0x30;
    *(uint8_t*)0x7fff001fec8c = 0xf;
    *(uint8_t*)0x7fff001fec8b = 0x37;
    *(uint8_t*)0x7fff001fec8a = 0x66;
    *(uint8_t*)0x7fff001fec89 = 0x8e;
    *(uint64_t*)0x7fff001fec88 = v4111;

    // 0x141d2bc08: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4130;

    // 0x141d2bc1c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeb2cf14e8ca864c0;

    // 0x141d2bcaa: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4299;

    // 0x141d2bccb: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4337;

    // 0x141d2bcec: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4375;

    // 0x141d2bd0d: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4413;

    // 0x141d2bd2e: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4451;

    // 0x141d2bd4f: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4489;

    // 0x141d2bd70: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4527;

    // 0x141d2bda1: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0xb5;
    *(uint8_t*)0x7fff001fed36 = 0x65;
    *(uint8_t*)0x7fff001fed35 = 0xf5;
    *(uint8_t*)0x7fff001fed34 = 0x46;
    *(uint8_t*)0x7fff001fed33 = 0xad;
    *(uint8_t*)0x7fff001fed32 = 0x3a;
    *(uint8_t*)0x7fff001fed31 = 0xf8;
    *(uint64_t*)0x7fff001fed30 = v4582;

    // 0x141d2bdc2: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xd6;
    *(uint8_t*)0x7fff001fecc6 = 0x5d;
    *(uint8_t*)0x7fff001fecc5 = 0x6b;
    *(uint8_t*)0x7fff001fecc4 = 0x48;
    *(uint8_t*)0x7fff001fecc3 = 0x37;
    *(uint8_t*)0x7fff001fecc2 = 0xc5;
    *(uint8_t*)0x7fff001fecc1 = 0x54;
    *(uint64_t*)0x7fff001fecc0 = v4612;

    // 0x141d2be18: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x16;
    *(uint8_t*)0x7fff001fecae = 0x96;
    *(uint8_t*)0x7fff001fecad = 0x5b;
    *(uint8_t*)0x7fff001fecac = 0xf;
    *(uint8_t*)0x7fff001fecab = 0x55;
    *(uint8_t*)0x7fff001fecaa = 0x36;
    *(uint8_t*)0x7fff001feca9 = 0x2e;
    *(uint64_t*)0x7fff001feca8 = v4710;

    // 0x141d2be29: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x93;
    *(uint8_t*)0x7fff001fedee = 0x1;
    *(uint8_t*)0x7fff001feded = 0x4c;
    *(uint8_t*)0x7fff001fedec = 0x2a;
    *(uint8_t*)0x7fff001fedeb = 0x3c;
    *(uint8_t*)0x7fff001fedea = 0x3c;
    *(uint8_t*)0x7fff001fede9 = 0xdc;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141d2be30: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4742;

    // 0x141d2beb6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4872;

    // 0x141d2bec2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4889;

    // 0x141d2bece: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4906;

    // 0x141d2beda: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4923;

    // 0x141d2bee6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4940;

    // 0x141d2bef2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4957;

    // 0x141d2befe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4974;

    // 0x141d2bf06: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4989;

    // 0x141d2bf1b: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5014;

    // 0x141d2bf26: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5029;

    // 0x141d2bf30: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4166;

    // 0x141d2bf72: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x141d2bf8e: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2bfa7: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x9099fd7;

    // 0x141d2bfdb: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2bfe6: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2bfed: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x3fd5210e;

    // 0x141d2c024: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xf;
    *(uint8_t*)0x7fff001fed66 = 0xf5;
    *(uint8_t*)0x7fff001fed65 = 0x48;
    *(uint8_t*)0x7fff001fed64 = 0x43;
    *(uint8_t*)0x7fff001fed63 = 0x89;
    *(uint8_t*)0x7fff001fed62 = 0x9;
    *(uint8_t*)0x7fff001fed61 = 0x9f;
    *(uint64_t*)0x7fff001fed60 = v5423;

    // 0x141d2c099: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xf;
    *(uint8_t*)0x7fff001fecce = 0xf5;
    *(uint8_t*)0x7fff001feccd = 0x48;
    *(uint8_t*)0x7fff001feccc = 0x43;
    *(uint8_t*)0x7fff001feccb = 0x89;
    *(uint8_t*)0x7fff001fecca = 0x9;
    *(uint8_t*)0x7fff001fecc9 = 0x9f;
    *(uint64_t*)0x7fff001fecc8 = v5550;

    // 0x141d2c1c8: cmp r9, rcx
    *(bytes<0>*)<sym> = t603;

    // 0x141d2c204: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x141d2c20a: and r9d, esi
    *(bytes<0>*)<sym> = t604;

    // 0x141d2c210: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t605;
    *(uint8_t*)0x7fff001fed76 = t606;
    *(uint8_t*)0x7fff001fed75 = t607;
    *(uint8_t*)0x7fff001fed74 = t608;
    *(uint8_t*)0x7fff001fed73 = t609;
    *(uint8_t*)0x7fff001fed72 = t610;
    *(uint8_t*)0x7fff001fed71 = t611;
    *(uint64_t*)0x7fff001fed70 = v5983;

    // 0x141d2c2e6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6232;

    // 0x141d2c310: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6275;

    // 0x141d2c31c: and ecx, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x141d2c322: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t613;
    *(uint8_t*)0x7fff001fedce = t614;
    *(uint8_t*)0x7fff001fedcd = t615;
    *(uint8_t*)0x7fff001fedcc = t616;
    *(uint8_t*)0x7fff001fedcb = t617;
    *(uint8_t*)0x7fff001fedca = t618;
    *(uint8_t*)0x7fff001fedc9 = t619;
    *(uint64_t*)0x7fff001fedc8 = v6293;

    // 0x141d2c355: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t620;
    *(uint8_t*)0x7fff001fed7e = t621;
    *(uint8_t*)0x7fff001fed7d = t622;
    *(uint8_t*)0x7fff001fed7c = t623;
    *(uint8_t*)0x7fff001fed7b = t624;
    *(uint8_t*)0x7fff001fed7a = t625;
    *(uint8_t*)0x7fff001fed79 = t626;
    *(uint64_t*)0x7fff001fed78 = v6364;

    // 0x141d2c3f1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6549;

    // 0x141d2c409: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t627;
    *(uint8_t*)0x7fff001fecee = t628;
    *(uint8_t*)0x7fff001feced = t629;
    *(uint8_t*)0x7fff001fecec = t630;
    *(uint8_t*)0x7fff001feceb = t631;
    *(uint8_t*)0x7fff001fecea = t632;
    *(uint8_t*)0x7fff001fece9 = t633;
    *(uint64_t*)0x7fff001fece8 = v6575;

    // 0x141d2c414: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t634;
    *(uint8_t*)0x7fff001fee2f = t634;

    // 0x141d2c459: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t635;
    *(uint8_t*)0x7fff001fecf6 = t636;
    *(uint8_t*)0x7fff001fecf5 = t637;
    *(uint8_t*)0x7fff001fecf4 = t638;
    *(uint8_t*)0x7fff001fecf3 = t639;
    *(uint8_t*)0x7fff001fecf2 = t640;
    *(uint8_t*)0x7fff001fecf1 = t641;
    *(uint64_t*)0x7fff001fecf0 = v6668;

    // 0x141d2c466: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6686;

    // 0x141d2c4a7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6745;

    // 0x141d2c4bd: mov qword ptr [r10 + r11], rcx
    *(uint8_t*)0x7fff001fed07 = t642;
    *(uint8_t*)0x7fff001fed06 = t643;
    *(uint8_t*)0x7fff001fed05 = t644;
    *(uint8_t*)0x7fff001fed04 = t645;
    *(uint8_t*)0x7fff001fed03 = t646;
    *(uint8_t*)0x7fff001fed02 = t647;
    *(uint8_t*)0x7fff001fed01 = t648;
    *(uint64_t*)0x7fff001fed00 = v6758;

    // 0x141d2c4c8: mov esi, r14d
    *(bytes<0>*)<sym> = t649;

    // 0x141d2c4e4: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t650;
    *(uint8_t*)0x7fff001fecfe = t651;
    *(uint8_t*)0x7fff001fecfd = t652;
    *(uint8_t*)0x7fff001fecfc = t653;
    *(uint8_t*)0x7fff001fecfb = t654;
    *(uint8_t*)0x7fff001fecfa = t655;
    *(uint8_t*)0x7fff001fecf9 = t656;
    *(uint64_t*)0x7fff001fecf8 = v6819;

    // 0x141d2c4ef: mov dword ptr [rbp - 0xec], r12d
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t657;
    *(uint32_t*)0x7fff001fed44 = t658;

    // 0x141d2c522: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t659;
    *(uint8_t*)0x7fff001fecb6 = t660;
    *(uint8_t*)0x7fff001fecb5 = t661;
    *(uint8_t*)0x7fff001fecb4 = t662;
    *(uint8_t*)0x7fff001fecb3 = t663;
    *(uint8_t*)0x7fff001fecb2 = t664;
    *(uint8_t*)0x7fff001fecb1 = t665;
    *(uint64_t*)0x7fff001fecb0 = v6895;

    // 0x141d2c59e: movzx eax, sil
    *(bytes<0>*)<sym> = t666;
    *(bytes<0>*)<sym> = t667;

    // 0x141d2c5a2: and eax, r12d
    *(bytes<0>*)<sym> = t668;

    // 0x141d2c5a5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t669;
    *(uint8_t*)0x7fff001fee1e = t670;
    *(uint8_t*)0x7fff001fee1d = t671;
    *(uint8_t*)0x7fff001fee1c = t672;
    *(uint8_t*)0x7fff001fee1b = t673;
    *(uint8_t*)0x7fff001fee1a = t674;
    *(uint8_t*)0x7fff001fee19 = t675;
    *(uint64_t*)0x7fff001fee18 = v7050;

    // 0x141d2c5d0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7103;

    // 0x141d2c5e5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t676;

    // 0x141d2c5fa: mov qword ptr [rdi + rbx], rcx
    *(uint8_t*)0x7fff001fed07 = t677;
    *(uint8_t*)0x7fff001fed06 = t678;
    *(uint8_t*)0x7fff001fed05 = t679;
    *(uint8_t*)0x7fff001fed04 = t680;
    *(uint8_t*)0x7fff001fed03 = t681;
    *(uint8_t*)0x7fff001fed02 = t682;
    *(uint8_t*)0x7fff001fed01 = t683;
    *(uint64_t*)0x7fff001fed00 = v7137;

    // 0x141d2c609: mov qword ptr [rdi + rbx], rcx
    *(uint8_t*)0x7fff001fed07 = t684;
    *(uint8_t*)0x7fff001fed06 = t685;
    *(uint8_t*)0x7fff001fed05 = t686;
    *(uint8_t*)0x7fff001fed04 = t687;
    *(uint8_t*)0x7fff001fed03 = t688;
    *(uint8_t*)0x7fff001fed02 = t689;
    *(uint8_t*)0x7fff001fed01 = t690;
    *(uint64_t*)0x7fff001fed00 = v7154;

    // 0x141d2c618: mov qword ptr [rdi + rbx], rcx
    *(uint64_t*)0x7fff001fed00 = v7169;

    // 0x141d2c624: mov qword ptr [rcx + rbx], rdi
    *(uint8_t*)0x7fff001fed07 = t691;
    *(uint8_t*)0x7fff001fed06 = t692;
    *(uint8_t*)0x7fff001fed05 = t693;
    *(uint8_t*)0x7fff001fed04 = t694;
    *(uint8_t*)0x7fff001fed03 = t695;
    *(uint8_t*)0x7fff001fed02 = t696;
    *(uint8_t*)0x7fff001fed01 = t697;
    *(uint64_t*)0x7fff001fed00 = v7186;

    // 0x141d2c630: mov qword ptr [rcx + rbx], rdi
    *(uint8_t*)0x7fff001fed07 = t698;
    *(uint8_t*)0x7fff001fed06 = t699;
    *(uint8_t*)0x7fff001fed05 = t700;
    *(uint8_t*)0x7fff001fed04 = t701;
    *(uint8_t*)0x7fff001fed03 = t702;
    *(uint8_t*)0x7fff001fed02 = t703;
    *(uint8_t*)0x7fff001fed01 = t704;
    *(uint64_t*)0x7fff001fed00 = v7201;

    // 0x141d2c668: mov qword ptr [r11 + rbx], rcx
    *(uint8_t*)0x7fff001fed07 = t705;
    *(uint8_t*)0x7fff001fed06 = t706;
    *(uint8_t*)0x7fff001fed05 = t707;
    *(uint8_t*)0x7fff001fed04 = t708;
    *(uint8_t*)0x7fff001fed03 = t709;
    *(uint8_t*)0x7fff001fed02 = t710;
    *(uint8_t*)0x7fff001fed01 = t711;
    *(uint64_t*)0x7fff001fed00 = v7258;

    // 0x141d2c680: cmp r9, rcx
    *(bytes<0>*)<sym> = t712;

    // 0x141d2c691: mov qword ptr [rdi + rbx], rcx
    *(uint8_t*)0x7fff001fed07 = t713;
    *(uint8_t*)0x7fff001fed06 = t714;
    *(uint8_t*)0x7fff001fed05 = t715;
    *(uint8_t*)0x7fff001fed04 = t716;
    *(uint8_t*)0x7fff001fed03 = t717;
    *(uint8_t*)0x7fff001fed02 = t718;
    *(uint8_t*)0x7fff001fed01 = t719;
    *(uint64_t*)0x7fff001fed00 = v7301;

    // 0x141d2c6d0: mov qword ptr [r12 + rbx], rcx
    *(uint64_t*)0x7fff001fed00 = v7362;

    // 0x141d2c6e2: mov qword ptr [r12 + rbx], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb5;
    *(uint8_t*)0x7fff001fed06 = 0x65;
    *(uint8_t*)0x7fff001fed05 = 0xf5;
    *(uint8_t*)0x7fff001fed04 = 0x46;
    *(uint8_t*)0x7fff001fed03 = 0xad;
    *(uint8_t*)0x7fff001fed02 = 0x3a;
    *(uint8_t*)0x7fff001fed01 = 0xf8;
    *(uint64_t*)0x7fff001fed00 = v7377;

    // 0x141d2c6fa: cmp r9, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x141d2c75c: movzx eax, r11b
    *(bytes<0>*)<sym> = t721;
    *(bytes<0>*)<sym> = t722;

    // 0x141d2c769: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7560;

    // 0x141d2c780: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7601;

    // 0x141d2c78b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t723;
    *(uint8_t*)0x7fff001fed6e = t724;
    *(uint8_t*)0x7fff001fed6d = t725;
    *(uint8_t*)0x7fff001fed6c = t726;
    *(uint8_t*)0x7fff001fed6b = t727;
    *(uint8_t*)0x7fff001fed6a = t728;
    *(uint8_t*)0x7fff001fed69 = t729;
    *(uint64_t*)0x7fff001fed68 = v7623;

    // 0x141d2c79a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t730;
    *(uint8_t*)0x7fff001fee16 = t731;
    *(uint8_t*)0x7fff001fee15 = t732;
    *(uint8_t*)0x7fff001fee14 = t733;
    *(uint8_t*)0x7fff001fee13 = t734;
    *(uint8_t*)0x7fff001fee12 = t735;
    *(uint8_t*)0x7fff001fee11 = t736;
    *(uint64_t*)0x7fff001fee10 = v7644;

    // 0x141d2c7a7: mov edi, eax
    *(bytes<0>*)<sym> = t737;

    // 0x141d2c7a9: and edi, edx
    *(bytes<0>*)<sym> = t738;

    // 0x141d2c7b1: mov ecx, eax
    *(bytes<0>*)<sym> = t737;

    // 0x141d2c7b3: and ecx, r9d
    *(bytes<0>*)<sym> = t739;

    // 0x141d2c7b6: add ecx, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x141d2c7b8: add r9d, eax
    *(bytes<0>*)<sym> = t741;

    // 0x141d2c7bb: and r9d, edx
    *(bytes<0>*)<sym> = t742;

    // 0x141d2c7be: neg ecx
    *(bytes<0>*)<sym> = t743;

    // 0x141d2c7c0: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t744;

    // 0x141d2c7c4: add r8d, 0x8fd3a
    *(bytes<0>*)<sym> = t745;

    // 0x141d2c7cb: and r8d, edx
    *(bytes<0>*)<sym> = t746;

    // 0x141d2c7d5: mov r11d, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x141d2c7d8: and r11d, edx
    *(bytes<0>*)<sym> = t748;

    // 0x141d2c7e2: and ebx, 0x1d8fbc
    *(bytes<0>*)<sym> = t749;

    // 0x141d2c7ea: cmp r8d, r9d
    *(bytes<0>*)<sym> = t750;

    // 0x141d2c7f1: cmp r9d, edi
    *(bytes<0>*)<sym> = t751;

    // 0x141d2c7f4: adc ecx, 0xec7de
    *(bytes<0>*)<sym> = t752;

    // 0x141d2c7fc: sub edi, ebx
    *(bytes<0>*)<sym> = t753;

    // 0x141d2c7fe: sub edi, esi
    *(bytes<0>*)<sym> = t754;

    // 0x141d2c80a: and r12d, edx
    *(bytes<0>*)<sym> = t755;

    // 0x141d2c814: mov r9d, edi
    *(bytes<0>*)<sym> = t756;

    // 0x141d2c817: and r9d, edx
    *(bytes<0>*)<sym> = t757;

    // 0x141d2c821: and r10d, 0x3052
    *(bytes<0>*)<sym> = t758;

    // 0x141d2c828: and ecx, edx
    *(bytes<0>*)<sym> = t759;

    // 0x141d2c82a: or ebx, esi
    *(bytes<0>*)<sym> = t760;

    // 0x141d2c82c: neg ebx
    *(bytes<0>*)<sym> = t761;

    // 0x141d2c831: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t762;

    // 0x141d2c83b: mov r13d, r14d
    *(bytes<0>*)<sym> = t763;

    // 0x141d2c83e: and r13d, esi
    *(bytes<0>*)<sym> = t764;

    // 0x141d2c844: cmp r12d, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x141d2c84b: or r13d, r15d
    *(bytes<0>*)<sym> = t766;

    // 0x141d2c84e: cmp ecx, r11d
    *(bytes<0>*)<sym> = t767;

    // 0x141d2c851: adc edi, 0x101829
    *(bytes<0>*)<sym> = t768;

    // 0x141d2c867: sub r8d, r10d
    *(bytes<0>*)<sym> = t769;

    // 0x141d2c86a: sub r8d, r13d
    *(bytes<0>*)<sym> = t770;

    // 0x141d2c882: xor eax, r8d
    *(bytes<0>*)<sym> = t771;

    // 0x141d2c885: and ebx, edx
    *(bytes<0>*)<sym> = t772;

    // 0x141d2c887: and edi, edx
    *(bytes<0>*)<sym> = t773;

    // 0x141d2c889: cmp r9d, edi
    *(bytes<0>*)<sym> = t774;

    // 0x141d2c897: or r13d, r10d
    *(bytes<0>*)<sym> = t775;

    // 0x141d2c8a1: cmp ebx, edi
    *(bytes<0>*)<sym> = t776;

    // 0x141d2c8be: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0xf5;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x43;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x9f;
    *(uint64_t*)0x7fff001ff008 = v8138;

    // 0x141d2c8c7: movzx edx, bl
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x141d2c936: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8285;

    // 0x141d2c940: mov ebx, r13d
    *(bytes<0>*)<sym> = t779;

    // 0x141d2c943: and ebx, r11d
    *(bytes<0>*)<sym> = t780;

    // 0x141d2c946: mov edi, r13d
    *(bytes<0>*)<sym> = t779;

    // 0x141d2c949: and edi, 0xf1c68d
    *(bytes<0>*)<sym> = t781;

    // 0x141d2c94f: add edi, edi
    *(bytes<0>*)<sym> = t782;

    // 0x141d2c951: lea r15d, [r13 + 0x1f1c68d]
    *(bytes<0>*)<sym> = t783;

    // 0x141d2c958: and r15d, r11d
    *(bytes<0>*)<sym> = t784;

    // 0x141d2c95b: neg edi
    *(bytes<0>*)<sym> = t785;

    // 0x141d2c95d: lea r8d, [rdi + r13]
    *(bytes<0>*)<sym> = t786;

    // 0x141d2c961: add r8d, 0x1f1c68d
    *(bytes<0>*)<sym> = t787;

    // 0x141d2c968: and r8d, r11d
    *(bytes<0>*)<sym> = t788;

    // 0x141d2c972: mov r9d, edi
    *(bytes<0>*)<sym> = t789;

    // 0x141d2c975: and r9d, r11d
    *(bytes<0>*)<sym> = t790;

    // 0x141d2c97f: and r10d, 0x183bcad
    *(bytes<0>*)<sym> = t791;

    // 0x141d2c989: cmp r8d, r15d
    *(bytes<0>*)<sym> = t792;

    // 0x141d2c990: cmp r15d, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x141d2c993: adc edi, 0x1c1de56
    *(bytes<0>*)<sym> = t794;

    // 0x141d2c99c: sub r15d, r10d
    *(bytes<0>*)<sym> = t795;

    // 0x141d2c99f: sub r15d, r14d
    *(bytes<0>*)<sym> = t796;

    // 0x141d2c9ac: and ebx, r11d
    *(bytes<0>*)<sym> = t797;

    // 0x141d2c9af: and edi, r11d
    *(bytes<0>*)<sym> = t798;

    // 0x141d2c9c0: and r15d, 0x2a75
    *(bytes<0>*)<sym> = t799;

    // 0x141d2c9c7: add r10d, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x141d2c9ca: neg r10d
    *(bytes<0>*)<sym> = t801;

    // 0x141d2c9d0: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t802;

    // 0x141d2c9db: and r12d, r14d
    *(bytes<0>*)<sym> = t803;

    // 0x141d2c9e1: cmp ebx, edi
    *(bytes<0>*)<sym> = t804;

    // 0x141d2c9e7: or r10d, r12d
    *(bytes<0>*)<sym> = t805;

    // 0x141d2c9ea: add r10d, r15d
    *(bytes<0>*)<sym> = t806;

    // 0x141d2c9ed: cmp edi, r9d
    *(bytes<0>*)<sym> = t807;

    // 0x141d2c9f5: sub r11d, r10d
    *(bytes<0>*)<sym> = t808;

    // 0x141d2ca08: add r11d, 0x153a
    *(bytes<0>*)<sym> = t809;

    // 0x141d2cb11: movzx ecx, bl
    *(bytes<0>*)<sym> = t810;
    *(bytes<0>*)<sym> = t811;

    // 0x141d2cb17: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t812;
    *(uint8_t*)0x7fff001feda6 = t813;
    *(uint8_t*)0x7fff001feda5 = t814;
    *(uint8_t*)0x7fff001feda4 = t815;
    *(uint8_t*)0x7fff001feda3 = t816;
    *(uint8_t*)0x7fff001feda2 = t817;
    *(uint8_t*)0x7fff001feda1 = t818;
    *(uint64_t*)0x7fff001feda0 = v8964;

    // 0x141d2cb25: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t819;
    *(uint8_t*)0x7fff001fed5e = t820;
    *(uint8_t*)0x7fff001fed5d = t821;
    *(uint8_t*)0x7fff001fed5c = t822;
    *(uint8_t*)0x7fff001fed5b = t823;
    *(uint8_t*)0x7fff001fed5a = t824;
    *(uint8_t*)0x7fff001fed59 = t825;
    *(uint64_t*)0x7fff001fed58 = v8986;

    // 0x141d2cb47: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t826;
    *(uint8_t*)0x7fff001fedae = t827;
    *(uint8_t*)0x7fff001fedad = t828;
    *(uint8_t*)0x7fff001fedac = t829;
    *(uint8_t*)0x7fff001fedab = t830;
    *(uint8_t*)0x7fff001fedaa = t831;
    *(uint8_t*)0x7fff001feda9 = t832;
    *(uint64_t*)0x7fff001feda8 = v9025;

    // 0x141d2cb70: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x2a;
    *(uint8_t*)0x7fff001fed9e = 0x3c;
    *(uint8_t*)0x7fff001fed9d = 0x72;
    *(uint8_t*)0x7fff001fed9c = 0xae;
    *(uint8_t*)0x7fff001fed9b = 0x9b;
    *(uint8_t*)0x7fff001fed9a = 0xfe;
    *(uint8_t*)0x7fff001fed99 = 0xc9;
    *(uint64_t*)0x7fff001fed98 = v9066;

    // 0x141d2cba9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t833;
    *(uint8_t*)0x7fff001fed8e = t834;
    *(uint8_t*)0x7fff001fed8d = t835;
    *(uint8_t*)0x7fff001fed8c = t836;
    *(uint8_t*)0x7fff001fed8b = t837;
    *(uint8_t*)0x7fff001fed8a = t838;
    *(uint8_t*)0x7fff001fed89 = t839;
    *(uint64_t*)0x7fff001fed88 = v9146;

    // 0x141d2cbbb: or eax, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x141d2cbbd: lea r9d, [rcx + r13]
    *(bytes<0>*)<sym> = t840;

    // 0x141d2cbcd: mov r8d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x141d2cbd0: and r8d, r15d
    *(bytes<0>*)<sym> = t841;

    // 0x141d2cbd3: and edx, r15d
    *(bytes<0>*)<sym> = t842;

    // 0x141d2cbe0: mov ebx, eax
    *(bytes<0>*)<sym> = t843;

    // 0x141d2cbe2: and ebx, r15d
    *(bytes<0>*)<sym> = t844;

    // 0x141d2cbec: lea r11d, [r12 + rax]
    *(bytes<0>*)<sym> = t843;

    // 0x141d2cbf0: or eax, r12d
    *(bytes<0>*)<sym> = t843;

    // 0x141d2cbf5: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2cbff: cmp r9d, edx
    *(bytes<0>*)<sym> = t845;

    // 0x141d2cc0c: and edx, r15d
    *(bytes<0>*)<sym> = t846;

    // 0x141d2cc12: sub r11d, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x141d2cc15: and r15d, r11d
    *(bytes<0>*)<sym> = t848;

    // 0x141d2cc27: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t849;
    *(uint8_t*)0x7fff001fedd6 = t850;
    *(uint8_t*)0x7fff001fedd5 = t851;
    *(uint8_t*)0x7fff001fedd4 = t852;
    *(uint8_t*)0x7fff001fedd3 = t853;
    *(uint8_t*)0x7fff001fedd2 = t854;
    *(uint8_t*)0x7fff001fedd1 = t855;
    *(uint64_t*)0x7fff001fedd0 = v9358;

    // 0x141d2cc2e: or r11d, ecx
    *(bytes<0>*)<sym> = t856;

    // 0x141d2cc33: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2cc3d: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2cc4d: cmp r15d, edx
    *(bytes<0>*)<sym> = t857;

    // 0x141d2cc69: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t858;
    *(uint8_t*)0x7fff001fedf6 = t859;
    *(uint8_t*)0x7fff001fedf5 = t860;
    *(uint8_t*)0x7fff001fedf4 = t861;
    *(uint8_t*)0x7fff001fedf3 = t862;
    *(uint8_t*)0x7fff001fedf2 = t863;
    *(uint8_t*)0x7fff001fedf1 = t864;
    *(uint64_t*)0x7fff001fedf0 = v9460;

    // 0x141d2cc74: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t858;
    *(uint8_t*)0x7fff001fee46 = t859;
    *(uint8_t*)0x7fff001fee45 = t860;
    *(uint8_t*)0x7fff001fee44 = t861;
    *(uint8_t*)0x7fff001fee43 = t862;
    *(uint8_t*)0x7fff001fee42 = t863;
    *(uint8_t*)0x7fff001fee41 = t864;
    *(uint64_t*)0x7fff001fee40 = v9460;

    // 0x141d2cc78: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t865;
    *(uint8_t*)0x7fff001fee4e = t866;
    *(uint8_t*)0x7fff001fee4d = t867;
    *(uint8_t*)0x7fff001fee4c = t868;
    *(uint8_t*)0x7fff001fee4b = t869;
    *(uint8_t*)0x7fff001fee4a = t870;
    *(uint8_t*)0x7fff001fee49 = t871;
    *(uint64_t*)0x7fff001fee48 = v8689;

    // 0x141d2cc7d: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t872;
    *(uint8_t*)0x7fff001fee76 = t873;
    *(uint8_t*)0x7fff001fee75 = t874;
    *(uint8_t*)0x7fff001fee74 = t875;
    *(uint8_t*)0x7fff001fee73 = t876;
    *(uint8_t*)0x7fff001fee72 = t877;
    *(uint8_t*)0x7fff001fee71 = t878;
    *(uint64_t*)0x7fff001fee70 = v8866;

    // 0x141d2cc89: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t879;
    *(uint8_t*)0x7fff001fee8e = t880;
    *(uint8_t*)0x7fff001fee8d = t881;
    *(uint8_t*)0x7fff001fee8c = t882;
    *(uint8_t*)0x7fff001fee8b = t883;
    *(uint8_t*)0x7fff001fee8a = t884;
    *(uint8_t*)0x7fff001fee89 = t885;
    *(uint64_t*)0x7fff001fee88 = v9508;

    // 0x141d2cc8e: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t886;
    *(uint8_t*)0x7fff001fee96 = t887;
    *(uint8_t*)0x7fff001fee95 = t888;
    *(uint8_t*)0x7fff001fee94 = t889;
    *(uint8_t*)0x7fff001fee93 = t890;
    *(uint8_t*)0x7fff001fee92 = t891;
    *(uint8_t*)0x7fff001fee91 = t892;
    *(uint64_t*)0x7fff001fee90 = v9124;

    // 0x141d2cc9a: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t893;
    *(uint8_t*)0x7fff001feece = t894;
    *(uint8_t*)0x7fff001feecd = t895;
    *(uint8_t*)0x7fff001feecc = t896;
    *(uint8_t*)0x7fff001feecb = t897;
    *(uint8_t*)0x7fff001feeca = t898;
    *(uint8_t*)0x7fff001feec9 = t899;
    *(uint64_t*)0x7fff001feec8 = v9532;

    // 0x141d2cca5: add eax, r8d
    *(bytes<0>*)<sym> = t900;

    // 0x141d2cca8: neg eax
    *(bytes<0>*)<sym> = t901;

    // 0x141d2ccac: test eax, 0xffffff
    *(bytes<0>*)<sym> = t902;

    // 0x141d2ccb4: and edx, r8d
    *(bytes<0>*)<sym> = t903;

    // 0x141d2ccb7: or edx, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x141d2ccb9: add edx, r11d
    *(bytes<0>*)<sym> = t905;

    // 0x141d2ccbc: add r13d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t856;

    // 0x141d2ccc3: sub r13d, edx
    *(bytes<0>*)<sym> = t906;

    // 0x141d2cd00: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t907;
    *(uint8_t*)0x7fff001fef2e = t908;
    *(uint8_t*)0x7fff001fef2d = t909;
    *(uint8_t*)0x7fff001fef2c = t910;
    *(uint8_t*)0x7fff001fef2b = t911;
    *(uint8_t*)0x7fff001fef2a = t912;
    *(uint8_t*)0x7fff001fef29 = t913;
    *(uint64_t*)0x7fff001fef28 = v9689;

    // 0x141d2cd97: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t914;
    *(uint8_t*)0x7fff001fef36 = t915;
    *(uint8_t*)0x7fff001fef35 = t916;
    *(uint8_t*)0x7fff001fef34 = t917;
    *(uint8_t*)0x7fff001fef33 = t918;
    *(uint8_t*)0x7fff001fef32 = t919;
    *(uint8_t*)0x7fff001fef31 = t920;
    *(uint64_t*)0x7fff001fef30 = v9848;

    // 0x141d2cddf: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t921;
    *(uint8_t*)0x7fff001fef3e = t922;
    *(uint8_t*)0x7fff001fef3d = t923;
    *(uint8_t*)0x7fff001fef3c = t924;
    *(uint8_t*)0x7fff001fef3b = t925;
    *(uint8_t*)0x7fff001fef3a = t926;
    *(uint8_t*)0x7fff001fef39 = t927;
    *(uint64_t*)0x7fff001fef38 = v9912;

    // 0x141d2ce13: movzx ebx, al
    *(bytes<0>*)<sym> = t928;
    *(bytes<0>*)<sym> = t929;

    // 0x141d2ce31: mov eax, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t658;

    // 0x141d2ce3d: movzx edx, al
    *(bytes<0>*)<sym> = t930;
    *(bytes<0>*)<sym> = t931;

    // 0x141d2ce47: and eax, edx
    *(bytes<0>*)<sym> = t932;

    // 0x141d2ce49: or eax, ebx
    *(bytes<0>*)<sym> = t933;

    // 0x141d2ce5e: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10076;

    // 0x141d2ce66: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10068;

    // 0x141d2cee0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t934;
    *(uint8_t*)0x7fff001fefb6 = t935;
    *(uint8_t*)0x7fff001fefb5 = t936;
    *(uint8_t*)0x7fff001fefb4 = t937;
    *(uint8_t*)0x7fff001fefb3 = t938;
    *(uint8_t*)0x7fff001fefb2 = t939;
    *(uint8_t*)0x7fff001fefb1 = t940;
    *(uint64_t*)0x7fff001fefb0 = v10233;

    // 0x141d2cf24: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t941;
    *(uint8_t*)0x7fff001fefde = t942;
    *(uint8_t*)0x7fff001fefdd = t943;
    *(uint8_t*)0x7fff001fefdc = t944;
    *(uint8_t*)0x7fff001fefdb = t945;
    *(uint8_t*)0x7fff001fefda = t946;
    *(uint8_t*)0x7fff001fefd9 = t947;
    *(uint64_t*)0x7fff001fefd8 = v10298;

    // 0x14046c2a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x14046c2aa;

    // 0x14046c2b2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x14046c2b6;

    // 0xff5484389099fd7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t948;
    *(uint8_t*)0xff5484389099fd7 = t948;

    // 0xff5484389099fd9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t949;
    *(uint8_t*)0xff5484389099fd7 = t949;

    // 0xff5484389099fdb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t950;
    *(uint8_t*)0xff5484389099fd7 = t950;

    // 0xff5484389099fdd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t951;
    *(uint8_t*)0xff5484389099fd7 = t951;

    // 0xff5484389099fdf: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t952;
    *(uint8_t*)0xff5484389099fd7 = t952;

    // 0xff5484389099fe1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t953;
    *(uint8_t*)0xff5484389099fd7 = t953;

    // 0xff5484389099fe3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t954;
    *(uint8_t*)0xff5484389099fd7 = t954;

    // 0xff5484389099fe5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t955;
    *(uint8_t*)0xff5484389099fd7 = t955;

    // 0xff5484389099fe7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t956;
    *(uint8_t*)0xff5484389099fd7 = t956;

    // 0xff5484389099fe9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t957;
    *(uint8_t*)0xff5484389099fd7 = t957;

    // 0xff5484389099feb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t958;
    *(uint8_t*)0xff5484389099fd7 = t958;

    // 0xff5484389099fed: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t959;
    *(uint8_t*)0xff5484389099fd7 = t959;

    // 0xff5484389099fef: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t960;
    *(uint8_t*)0xff5484389099fd7 = t960;

    // 0xff5484389099ff1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t961;
    *(uint8_t*)0xff5484389099fd7 = t961;

    // 0xff5484389099ff3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t962;
    *(uint8_t*)0xff5484389099fd7 = t962;

    // 0xff5484389099ff5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t963;
    *(uint8_t*)0xff5484389099fd7 = t963;

    // 0xff5484389099ff7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t964;
    *(uint8_t*)0xff5484389099fd7 = t964;

    // 0xff5484389099ff9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t965;
    *(uint8_t*)0xff5484389099fd7 = t965;

    // 0xff5484389099ffb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t966;
    *(uint8_t*)0xff5484389099fd7 = t966;

    // 0xff5484389099ffd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t967;
    *(uint8_t*)0xff5484389099fd7 = t967;

    // 0xff5484389099fff: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t968;
    *(uint8_t*)0xff5484389099fd7 = t968;

    // 0xff548438909a001: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t969;
    *(uint8_t*)0xff5484389099fd7 = t969;

    // 0xff548438909a003: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t970;
    *(uint8_t*)0xff5484389099fd7 = t970;

    // 0xff548438909a005: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t971;
    *(uint8_t*)0xff5484389099fd7 = t971;

    // 0xff548438909a007: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t972;
    *(uint8_t*)0xff5484389099fd7 = t972;

    // 0xff548438909a009: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t973;
    *(uint8_t*)0xff5484389099fd7 = t973;

    // 0xff548438909a00b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t974;
    *(uint8_t*)0xff5484389099fd7 = t974;

    // 0xff548438909a00d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t975;
    *(uint8_t*)0xff5484389099fd7 = t975;

    // 0xff548438909a00f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t976;
    *(uint8_t*)0xff5484389099fd7 = t976;

    // 0xff548438909a011: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t977;
    *(uint8_t*)0xff5484389099fd7 = t977;

    // 0xff548438909a013: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t978;
    *(uint8_t*)0xff5484389099fd7 = t978;

    // 0xff548438909a015: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t979;
    *(uint8_t*)0xff5484389099fd7 = t979;

    // 0xff548438909a017: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t980;
    *(uint8_t*)0xff5484389099fd7 = t980;

    // 0xff548438909a019: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t981;
    *(uint8_t*)0xff5484389099fd7 = t981;

    // 0xff548438909a01b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t982;
    *(uint8_t*)0xff5484389099fd7 = t982;

    // 0xff548438909a01d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t983;
    *(uint8_t*)0xff5484389099fd7 = t983;

    // 0xff548438909a01f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t984;
    *(uint8_t*)0xff5484389099fd7 = t984;

    // 0xff548438909a021: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t985;
    *(uint8_t*)0xff5484389099fd7 = t985;

    // 0xff548438909a023: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t986;
    *(uint8_t*)0xff5484389099fd7 = t986;

    // 0xff548438909a025: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t987;
    *(uint8_t*)0xff5484389099fd7 = t987;

    // 0xff548438909a027: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t988;
    *(uint8_t*)0xff5484389099fd7 = t988;
```
