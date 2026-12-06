# Devirtualized pseudocode — chain driver_1403f7ba9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f7ba9` |
| seed | `0xf051b5b36432155` |
| insns_emulated | `4000` |
| expected_insns | `1995` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd254f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1893 |
| raw mem_writes | 5506 |
| stmts after lifting | 3667 |
| constant-only writes before fold | 1837 |
| constant-only writes after fold  | 1837 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 1312 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.77 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xaf80689b3eafcd1d
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd254f8
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v2828 - v2798)
    t3 = (v2838 + v2830)
    t4 = concat(extract<63:8>(v2050), 0x0)
    t5 = (v2798 + v2792)
    t6 = (v2993 + v2976)
    t7 = concat(extract<63:8>(v2050), 0x1)
    t8 = (v2809 - v3469)
    t9 = (v3484 + v3476)
   t10 = (v3469 + v2792)
   t11 = (v3498 + v3494)
   t12 = concat(extract<63:8>(v3494), 0x0)
   t13 = zext<?>(v3593)
   t14 = concat(extract<63:8>(v3594), 0x0)
   t15 = zext<?>(v3643)
   t16 = concat(extract<63:8>(v3644), 0x0)
   t17 = (v5640 ^ v5636)
   t18 = (v5642 * v5636)
   t19 = (v5653 >> 0x3c)
   t20 = (v5662 >> 0x20)
   t21 = (v5664 >> (zext<64>(extract<7:0>(v5655)) & 0x3f))
   t22 = (v5671 ^ v5649)
   t23 = (v5686 * v5636)
   t24 = (v5699 ^ v5697)
   t25 = (v5701 * v5697)
   t26 = (v5712 >> 0x3c)
   t27 = (v5721 >> 0x20)
   t28 = (v5723 >> (zext<64>(extract<7:0>(v5714)) & 0x3f))
   t29 = (v5730 ^ v5708)
   t30 = (v5737 * v5697)
   t31 = (v5693 ^ v5744)
   t32 = (v5755 ^ v5748)
   t33 = (v5766 ^ v5764)
   t34 = (v5768 * v5764)
   t35 = (v5779 >> 0x3c)
   t36 = (v5788 >> 0x20)
   t37 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
   t38 = (v5797 ^ v5775)
   t39 = (v5804 * v5764)
   t40 = (v5811 ^ v5744)
   t41 = (v5824 ^ v5822)
   t42 = (v5826 * v5822)
   t43 = (v5837 >> 0x3c)
   t44 = (v5846 >> 0x20)
   t45 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
   t46 = (v5862 ^ v5815)
   t47 = (v5864 | v5757)
   t48 = (v5855 ^ v5833)
   t49 = (v5878 * v5822)
   t50 = (v5885 ^ v5744)
   t51 = (v5896 ^ v5889)
   t52 = (v5898 | v5871)
   t53 = concat(0x0, ((v5953 == 1) ? 0x1 : 0x0))
   t54 = (v5959 ^ v5957)
   t55 = (v5961 * v5957)
   t56 = (v5972 >> 0x3c)
   t57 = (v5981 >> 0x20)
   t58 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
   t59 = zext<?>(v5997)
   t60 = (v5990 ^ v5968)
   t61 = (v6005 * v5957)
   t62 = (v6012 ^ v5744)
   t63 = (v6034 - v5678)
   t64 = (v6036 - v5937)
   t65 = (v6054 ^ v6052)
   t66 = (v6056 * v6052)
   t67 = (v6067 >> 0x3c)
   t68 = (v6076 >> 0x20)
   t69 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
   t70 = (v6092 + v6044)
   t71 = (v6085 ^ v6063)
   t72 = (v6102 * v6052)
   t73 = (v6115 ^ v6113)
   t74 = (v6117 * v6113)
   t75 = (v6128 >> 0x3c)
   t76 = (v6137 >> 0x20)
   t77 = (v6139 >> (zext<64>(extract<7:0>(v6130)) & 0x3f))
   t78 = (v6146 ^ v6124)
   t79 = (v6153 * v6113)
   t80 = (v6160 ^ v6109)
   t81 = (v6173 ^ v6171)
   t82 = (v6175 * v6171)
   t83 = (v6186 >> 0x3c)
   t84 = (v6195 >> 0x20)
   t85 = (v6197 >> (zext<64>(extract<7:0>(v6188)) & 0x3f))
   t86 = (v6211 ^ v6164)
   t87 = (v6204 ^ v6182)
   t88 = (v6220 * v6171)
   t89 = (v6227 ^ v6109)
   t90 = (v6238 ^ v6231)
   t91 = (v6240 | v6213)
   t92 = (v6256 ^ v6254)
   t93 = (v6258 * v6254)
   t94 = (v6269 >> 0x3c)
   t95 = (v6278 >> 0x20)
   t96 = (v6280 >> (zext<64>(extract<7:0>(v6271)) & 0x3f))
   t97 = (v6287 ^ v6265)
   t98 = (v6294 * v6254)
   t99 = (v6301 ^ v6109)
  t100 = (v6312 ^ v6305)
  t101 = (v6094 * v5998)
  t102 = (v5937 + v6321)
  t103 = (v6336 + v5678)
  t104 = (v6346 - v6338)
  t105 = (v6314 | v6247)
  t106 = concat(0x0, ((v6378 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6384)
  t108 = (v6394 ^ v6392)
  t109 = (v6396 * v6392)
  t110 = (v6407 >> 0x3c)
  t111 = (v6403 >> 0x20)
  t112 = (v6418 >> (zext<64>(extract<7:0>(v6411)) & 0x3f))
  t113 = (v6425 ^ v6409)
  t114 = (v6432 * v6392)
  t115 = (v6439 ^ v6109)
  t116 = (v6461 - v5678)
  t117 = (v6463 - v5937)
  t118 = (v6471 - v6321)
  t119 = (v6479 - v6369)
  t120 = (v6495 + v6487)
  t121 = (v6338 + v2879)
  t122 = (v6505 + v6369)
  t123 = (v6521 + v6513)
  t124 = (v6497 * v6385)
  t125 = (v6523 + v6531)
  t126 = (v6634 * v6636)
  t127 = (v6725 | v6356)
  t128 = (v6698 * v6727)
  t129 = (v6706 - v6734)
  t130 = (v6759 * v6385)
  t131 = (v6778 + v6751)
  t132 = (v6850 - v6852)
  t133 = (v6862 | v6385)
  t134 = (v6864 | v6738)
  t135 = (v6885 * v6854)
  t136 = (v6892 + v6852)
  t137 = (v6919 & v6929)
  t138 = (v6908 >> 0x23)
  t139 = zext<?>(v6963)
  t140 = zext<?>(v6979)
  t141 = zext<?>(v7003)
  t142 = (v7004 << 0x23)
  t143 = (v7028 * v7019)
  t144 = (v7026 - v7034)
  t145 = (v7030 - v7034)
  t146 = (v7050 - v7046)
  t147 = (v7034 + v7072)
  t148 = -(v7072)
  t149 = (v7088 * v6871)
  t150 = (v7096 + v7080)
  t151 = (v7156 | v6684)
  t152 = -(v7479)
  t153 = (v7508 - v7479)
  t154 = (v7515 - v7491)
  t155 = (v7531 + v7523)
  t156 = (v7618 | v7620)
  t157 = (v7622 | v7629)
  t158 = (v7631 | v6807)
  t159 = (v7647 * v7649)
  t160 = (v7638 * v7649)
  t161 = (v7661 * v7655)
  t162 = (v7663 + v7651)
  t163 = (v7659 * v7649)
  t164 = (v7677 + v7684)
  t165 = (v7655 * v7645)
  t166 = (v7700 + v7688)
  t167 = (v7710 * v7649)
  t168 = (v7702 + v7696)
  t169 = (v7712 + v7696)
  t170 = (v7667 + v7734)
  t171 = (v7724 - v7734)
  t172 = (v7746 * v7754)
  t173 = (v7756 + v7738)
  t174 = (v7611 | v7754)
  t175 = (v7781 | v7790)
  t176 = (v7792 | v5379)
  t177 = (v7808 | v7799)
  t178 = (v7824 * v7822)
  t179 = (v7830 + v7826)
  t180 = (v7832 * v3126)
  t181 = (v7585 + v7491)
  t182 = (v7865 * v7867)
  t183 = (v7867 + v7857)
  t184 = (v7869 - v7857)
  t185 = -(v7857)
  t186 = (v7889 * v7790)
  t187 = (v7873 + v7897)
  t188 = (v7881 - v7897)
  t189 = (v7909 * v7788)
  t190 = (v7917 + v7901)
  t191 = (v7942 - v7940)
  t192 = (v7952 + v7944)
  t193 = (v7954 * v7620)
  t194 = (v7962 + v7940)
  t195 = (v7974 - v7966)
  t196 = (v7988 - v7966)
  t197 = (v7990 - v7984)
  t198 = (v8008 + v8006)
  t199 = (v7966 + v2879)
  t200 = (v8018 + v7984)
  t201 = (v8034 + v8026)
  t202 = (v8010 * v7788)
  t203 = (v8036 + v8044)
  t204 = (v8083 * v7620)
  t205 = (v8073 - v8091)
  t206 = (v8103 + v8095)
  t207 = (v8095 - v8113)
  t208 = (v8125 + v8117)
  t209 = (v8127 * v7788)
  t210 = (v8163 + v8091)
  t211 = (v8171 + v8113)
  t212 = (v8179 + v8135)
  t213 = (v8195 + v8187)
  t214 = (v8197 + v6535)
  t215 = (v8254 ^ v8252)
  t216 = concat(0x0, (((~(v8274) & ~(v8278)) == 1) ? 0x1 : 0x0))
  t217 = (v8282 ^ v8252)
  t218 = (v8284 - v8256)
  t219 = (v8299 + v8291)
  t220 = (v8301 * v8280)
  t221 = concat(0x0, (((~(v8340) & ~(v8344)) == 1) ? 0x1 : 0x0))
  t222 = (v8256 + v8309)
  t223 = (v8360 - v8358)
  t224 = (v8370 + v8362)
  t225 = (v8372 * v8346)
  t226 = concat(0x0, (((~(v8397) & ~(v8401)) == 1) ? 0x1 : 0x0))
  t227 = (v8430 ^ v8252)
  t228 = (v8432 + v8422)
  t229 = (v8439 - v8256)
  t230 = (v8447 - v8309)
  t231 = (v8455 - v8380)
  t232 = (v8471 + v8463)
  t233 = (v8358 + v8250)
  t234 = (v8481 + v8380)
  t235 = (v8473 * v8405)
  t236 = (v8500 + v8508)
  t237 = (v8531 ^ v8252)
  t238 = (v8540 ^ v8252)
  t239 = (v8542 - v8533)
  t240 = (v8557 + v8549)
  t241 = (v8559 * v8313)
  t242 = (v8533 + v8567)
  t243 = (v8350 - v8571)
  t244 = (v8581 + v8573)
  t245 = (v8591 ^ v8252)
  t246 = (v8593 + v8422)
  t247 = (v8600 - v8533)
  t248 = (v8608 - v8567)
  t249 = (v8583 * v8384)
  t250 = (v8616 - v8635)
  t251 = (v8647 + v8639)
  t252 = (v8649 * v8405)
  t253 = (v8571 + v8250)
  t254 = (v8661 + v8635)
  t255 = (v8669 + v8657)
  t256 = (v8696 ^ v8252)
  t257 = (v8705 ^ v8252)
  t258 = (v8707 - v8698)
  t259 = (v8722 + v8714)
  t260 = (v8724 * v8313)
  t261 = (v8732 + v8698)
  t262 = (v8755 ^ v8252)
  t263 = (v8757 - v8747)
  t264 = (v8774 ^ v8252)
  t265 = (v8776 - v8747)
  t266 = (v8772 + v8407)
  t267 = (v8799 ^ v8252)
  t268 = (v8810 + v8801)
  t269 = (v8826 + v8818)
  t270 = (v8836 + v8764)
  t271 = (v8838 * v8384)
  t272 = (v8783 - v8846)
  t273 = (v8858 + v8850)
  t274 = (v8791 + v8846)
  t275 = (v8860 * v8405)
  t276 = (v8868 + v8887)
  t277 = (v8910 ^ v8252)
  t278 = (v8941 ^ v8252)
  t279 = (v8943 - v8923)
  t280 = (v8958 + v8950)
  t281 = (v8828 * v8405)
  t282 = (v8960 * v8313)
  t283 = zext<?>(v9499)
  t284 = zext<?>(v9555)
  t285 = (v9023 + v8923)
  t286 = (v9687 + v9679)
  t287 = (v9661 - v9689)
  t288 = (v9705 + v9697)
  t289 = (v9715 ^ v9497)
  t290 = (v9717 - v9679)
  t291 = (v9707 * v8384)
  t292 = (v9724 - v9732)
  t293 = (v9744 + v9736)
  t294 = (v9732 + v9689)
  t295 = (v9762 + v9754)
  t296 = (v9746 * v8405)
  t297 = (v9764 + v9772)
  t298 = zext<?>(v10349)
  t299 = zext<?>(v10354)
  t300 = (v10375 * v10355)
  t301 = zext<?>(v10398)
  t302 = (v10592 - v10599)
  t303 = (v10615 + v10607)
  t304 = zext<?>(v10826)
  t305 = concat(extract<63:8>(v10827), (extract<7:0>(v10347) & (((~(v8340) & ~(v8344)) == 1) ? 0x1 : 0x0)))
  t306 = (v10838 - v10629)
  t307 = zext<?>(v10849)
  t308 = (v10840 * v10850)
  t309 = (v11056 - v10629)
  t310 = (v11063 - v10863)
  t311 = (v11119 + v11071)
  t312 = zext<?>(v11280)
  t313 = concat(extract<63:8>(v11281), ((((~(v8397) & ~(v8401)) == 1) ? 0x1 : 0x0) & extract<7:0>(v11283)))
  t314 = (v11292 + v10629)
  t315 = (v11302 - v11294)
  t316 = zext<?>(v11313)
  t317 = (v11304 * v11314)
  t318 = concat(extract<63:8>(v11281), 0x0)
  t319 = (v11486 - v10629)
  t320 = (v11493 - v10863)
  t321 = (v11509 - v11327)
  t322 = (v11525 + v11517)
  t323 = (v11294 + v9516)
  t324 = (v11535 + v11327)
  t325 = (v11551 + v11543)
  t326 = zext<?>(v11578)
  t327 = concat(extract<63:8>(v11579), (extract<7:0>(v11283) ^ 0xf4))
  t328 = concat(extract<63:8>(v11579), ((extract<7:0>(v11283) ^ 0xf4) + 0x49))
  t329 = concat(extract<63:8>(v11283), (extract<7:0>(v11283) ^ 0x51))
  t330 = concat(extract<63:8>(v11283), ((extract<7:0>(v11283) ^ 0x51) + 0xce))
  t331 = zext<?>(v11626)
  t332 = (v11837 & 0xffffffffffffff00)
  t333 = (v11841 - v11848)
  t334 = (v11850 + v10399)
  t335 = (v11839 - v11848)
  t336 = (v11866 * v11874)
  t337 = (v11848 + v11892)
  t338 = (v11858 - v11892)
  t339 = (v11904 * v11796)
  t340 = (v11912 + v11896)
  t341 = zext<?>(v11941)
  t342 = zext<?>(v11949)
  t343 = zext<?>(v11982)
  t344 = (v11999 >> 0x1d)
  t345 = zext<?>(v12026)
  t346 = zext<?>(v12029)
  t347 = concat(0x0, (((~(v12046) & ~(v12050)) == 1) ? 0x1 : 0x0))
  t348 = concat(0x0, (((~(v12063) & ~(v12067)) == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v12071)
  t350 = zext<?>(v12082)
  t351 = zext<?>(v12090)
  t352 = zext<?>(v12099)
  t353 = zext<?>(v12108)
  t354 = (v12100 << 0x1d)
  t355 = (v12130 >> 0x3a)
  t356 = concat(0x0, extract<7:0>(v12132))
  t357 = concat(0x0, (((~(v12159) & ~(v12163)) == 1) ? 0x1 : 0x0))
  t358 = zext<?>(v12167)
  t359 = concat(extract<63:8>(v12168), ((v12181 == 1) ? 0x1 : 0x0))
  t360 = concat(0x0, ((((~(v12046) & ~(v12050)) == 1) ? 0x1 : 0x0) & ((v12181 == 1) ? 0x1 : 0x0)))
  t361 = concat(0x0, (((((~(v12046) & ~(v12050)) == 1) ? 0x1 : 0x0) & ((v12181 == 1) ? 0x1 : 0x0)) | (((~(v12159) & ~(v12163)) == 1) ? 0x1 : 0x0)))
  t362 = concat(extract<63:8>(v12168), (((~(v12201) & ~(v12205)) == 1) ? 0x1 : 0x0))
  t363 = zext<?>(v12209)
  t364 = zext<?>(v12218)
  t365 = concat(extract<63:8>(v12083), ((v12232 == 1) ? 0x1 : 0x0))
  t366 = concat(0x0, (extract<7:0>(v12132) + (((((~(v12046) & ~(v12050)) == 1) ? 0x1 : 0x0) & ((v12181 == 1) ? 0x1 : 0x0)) | (((~(v12159) & ~(v12163)) == 1) ? 0x1 : 0x0))))
  t367 = concat(0x0, ((((~(v12063) & ~(v12067)) == 1) ? 0x1 : 0x0) & ((v12232 == 1) ? 0x1 : 0x0)))
  t368 = concat(0x0, (((((~(v12063) & ~(v12067)) == 1) ? 0x1 : 0x0) & ((v12232 == 1) ? 0x1 : 0x0)) | (((~(v12201) & ~(v12205)) == 1) ? 0x1 : 0x0)))
  t369 = concat(0x0, ((((((~(v12063) & ~(v12067)) == 1) ? 0x1 : 0x0) & ((v12232 == 1) ? 0x1 : 0x0)) | (((~(v12201) & ~(v12205)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12132)))
  t370 = concat(0x0, ((extract<7:0>(v12132) + (((((~(v12046) & ~(v12050)) == 1) ? 0x1 : 0x0) & ((v12181 == 1) ? 0x1 : 0x0)) | (((~(v12159) & ~(v12163)) == 1) ? 0x1 : 0x0))) - ((((((~(v12063) & ~(v12067)) == 1) ? 0x1 : 0x0) & ((v12232 == 1) ? 0x1 : 0x0)) | (((~(v12201) & ~(v12205)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12132))))
  t371 = (v12282 & v12123)
  t372 = zext<?>(v12292)
  t373 = (v12293 << 0x3a)
  t374 = (v12284 | v12295)
  t375 = zext<?>(v12311)
  t376 = zext<?>(v12314)
  t377 = zext<?>(v12324)
  t378 = (v12339 >> 0x1a)
  t379 = zext<?>(v12348)
  t380 = zext<?>(v12351)
  t381 = zext<?>(v12368)
  t382 = zext<?>(v12371)
  t383 = concat(0x0, (((~(v12407) & ~(v12411)) == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v12425)
  t385 = zext<?>(v12441)
  t386 = zext<?>(v12450)
  t387 = (v12442 << 0x1a)
  t388 = (v11939 >> 0x34)
  t389 = zext<?>(v12488)
  t390 = concat(0x0, (((~(v12560) & ~(v12564)) == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v12568)
  t392 = zext<?>(v12577)
  t393 = concat(0x0, ((v12598 == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v12602)
  t395 = zext<?>(v12610)
  t396 = zext<?>(v12618)
  t397 = zext<?>(v12627)
  t398 = zext<?>(v12644)
  t399 = (v12465 & v12653)
  t400 = (v12645 << 0x34)
  t401 = (v12655 | v12662)
  t402 = (v12669 - v12302)
  t403 = (v12676 * v12684)
  t404 = (v12686 + v12302)
  t405 = (v12698 - v12690)
  t406 = (v12700 * v11874)
  t407 = (v12712 - v12690)
  t408 = (v12690 + v12708)
  t409 = (v12714 - v12708)
  t410 = (v12730 * v12738)
  t411 = (v12740 + v12722)
  t412 = (v12813 * v12829)
  t413 = -(v12831)
  t414 = (v12843 * v12857)
  t415 = (v12864 + v12835)
  t416 = concat(0x0, extract<7:0>(v11283))
  t417 = concat(0x0, ~(extract<7:0>(v11283)))
  t418 = -(v12880)
  t419 = concat(extract<63:8>(v12835), ((v8319 == 1) ? 0x1 : 0x0))
  t420 = concat(0x0, (~(extract<7:0>(v11283)) | ((v8319 == 1) ? 0x1 : 0x0)))
  t421 = concat(extract<63:8>(v12868), 0x1)
  t422 = concat(extract<63:8>(v12868), (0x1 | ((v8319 == 1) ? 0x1 : 0x0)))
  t423 = concat(extract<63:8>(v12868), ((0x1 | ((v8319 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v11283)) | ((v8319 == 1) ? 0x1 : 0x0))))
  t424 = zext<?>(v12990)
  t425 = (v12991 | v12853)
  t426 = (v12993 * v12884)
  t427 = (v13000 + v12880)
  t428 = (v13039 * v10355)
  t429 = -(v13047)
  t430 = (v13059 + v13051)
  t431 = (v13081 + v13073)
  t432 = (v13083 * v12829)
  t433 = (v13073 - v13091)
  t434 = (v13103 + v13095)
  t435 = (v13125 + v13117)
  t436 = (v13127 * v11314)
  t437 = (v13117 - v13135)
  t438 = (v13147 + v13139)
  t439 = (v13161 + v13047)
  t440 = (v13177 + v13091)
  t441 = (v13193 + v13135)
  t442 = (v13217 + v13209)
  t443 = (v13219 + v12912)
  t444 = (v13401 * v13399)
  t445 = (v13407 >> 0x20)
  t446 = (v13416 >> 0x3c)
  t447 = (v13409 >> (zext<64>(extract<7:0>(v13418)) & 0x3f))
  t448 = (v13425 ^ v13403)
  t449 = (v13434 * v13399)
  t450 = (v13441 ^ v13395)
  t451 = (v13466 * v13445)
  t452 = -(v13468)
  t453 = (v13484 * v13445)
  t454 = (v13490 ^ v13395)
  t455 = (v13492 ^ v13486)
  t456 = (v13506 * v13445)
  t457 = (v13512 - v13508)
  t458 = extract<63:56>(v2048)
  t459 = extract<55:48>(v2048)
  t460 = extract<47:40>(v2048)
  t461 = extract<39:32>(v2048)
  t462 = extract<31:24>(v2048)
  t463 = extract<23:16>(v2048)
  t464 = extract<15:8>(v2048)
  t465 = extract<63:56>(v2050)
  t466 = extract<55:48>(v2050)
  t467 = extract<47:40>(v2050)
  t468 = extract<39:32>(v2050)
  t469 = extract<31:24>(v2050)
  t470 = extract<23:16>(v2050)
  t471 = extract<15:8>(v2050)
  t472 = extract<63:56>(v2054)
  t473 = extract<55:48>(v2054)
  t474 = extract<47:40>(v2054)
  t475 = extract<39:32>(v2054)
  t476 = extract<31:24>(v2054)
  t477 = extract<23:16>(v2054)
  t478 = extract<15:8>(v2054)
  t479 = extract<63:56>(v2058)
  t480 = extract<55:48>(v2058)
  t481 = extract<47:40>(v2058)
  t482 = extract<39:32>(v2058)
  t483 = extract<31:24>(v2058)
  t484 = extract<23:16>(v2058)
  t485 = extract<15:8>(v2058)
  t486 = extract<63:56>(v2056)
  t487 = extract<55:48>(v2056)
  t488 = extract<47:40>(v2056)
  t489 = extract<39:32>(v2056)
  t490 = extract<31:24>(v2056)
  t491 = extract<23:16>(v2056)
  t492 = extract<15:8>(v2056)
  t493 = extract<63:56>(v2051)
  t494 = extract<55:48>(v2051)
  t495 = extract<47:40>(v2051)
  t496 = extract<39:32>(v2051)
  t497 = extract<31:24>(v2051)
  t498 = extract<23:16>(v2051)
  t499 = extract<15:8>(v2051)
  t500 = extract<63:56>(v2053)
  t501 = extract<55:48>(v2053)
  t502 = extract<47:40>(v2053)
  t503 = extract<39:32>(v2053)
  t504 = extract<31:24>(v2053)
  t505 = extract<23:16>(v2053)
  t506 = extract<15:8>(v2053)
  t507 = extract<63:56>(v2055)
  t508 = extract<55:48>(v2055)
  t509 = extract<47:40>(v2055)
  t510 = extract<39:32>(v2055)
  t511 = extract<31:24>(v2055)
  t512 = extract<23:16>(v2055)
  t513 = extract<15:8>(v2055)
  t514 = extract<63:56>(v2057)
  t515 = extract<55:48>(v2057)
  t516 = extract<47:40>(v2057)
  t517 = extract<39:32>(v2057)
  t518 = extract<31:24>(v2057)
  t519 = extract<23:16>(v2057)
  t520 = extract<15:8>(v2057)
  t521 = extract<63:56>(v2403)
  t522 = extract<55:48>(v2403)
  t523 = extract<47:40>(v2403)
  t524 = extract<39:32>(v2403)
  t525 = extract<31:24>(v2403)
  t526 = extract<23:16>(v2403)
  t527 = extract<15:8>(v2403)
  t528 = extract<63:56>(v2059)
  t529 = extract<55:48>(v2059)
  t530 = extract<47:40>(v2059)
  t531 = extract<39:32>(v2059)
  t532 = extract<31:24>(v2059)
  t533 = extract<23:16>(v2059)
  t534 = extract<15:8>(v2059)
  t535 = extract<63:56>(v2049)
  t536 = extract<55:48>(v2049)
  t537 = extract<47:40>(v2049)
  t538 = extract<39:32>(v2049)
  t539 = extract<31:24>(v2049)
  t540 = extract<23:16>(v2049)
  t541 = extract<15:8>(v2049)
  t542 = extract<63:56>(v2792)
  t543 = extract<55:48>(v2792)
  t544 = extract<47:40>(v2792)
  t545 = extract<39:32>(v2792)
  t546 = extract<31:24>(v2792)
  t547 = extract<23:16>(v2792)
  t548 = extract<15:8>(v2792)
  t549 = extract<63:56>(v2980)
  t550 = extract<55:48>(v2980)
  t551 = extract<47:40>(v2980)
  t552 = extract<39:32>(v2980)
  t553 = extract<31:24>(v2980)
  t554 = extract<23:16>(v2980)
  t555 = extract<15:8>(v2980)
  t556 = extract<63:56>(v3009)
  t557 = extract<55:48>(v3009)
  t558 = extract<47:40>(v3009)
  t559 = extract<39:32>(v3009)
  t560 = extract<31:24>(v3009)
  t561 = extract<23:16>(v3009)
  t562 = extract<15:8>(v3009)
  t563 = extract<63:56>(v3035)
  t564 = extract<55:48>(v3035)
  t565 = extract<47:40>(v3035)
  t566 = extract<39:32>(v3035)
  t567 = extract<31:24>(v3035)
  t568 = extract<23:16>(v3035)
  t569 = extract<15:8>(v3035)
  t570 = extract<63:56>(v3074)
  t571 = extract<55:48>(v3074)
  t572 = extract<47:40>(v3074)
  t573 = extract<39:32>(v3074)
  t574 = extract<31:24>(v3074)
  t575 = extract<23:16>(v3074)
  t576 = extract<15:8>(v3074)
  t577 = extract<63:56>(v3100)
  t578 = extract<55:48>(v3100)
  t579 = extract<47:40>(v3100)
  t580 = extract<39:32>(v3100)
  t581 = extract<31:24>(v3100)
  t582 = extract<23:16>(v3100)
  t583 = extract<15:8>(v3100)
  t584 = extract<63:56>(v3113)
  t585 = extract<55:48>(v3113)
  t586 = extract<47:40>(v3113)
  t587 = extract<39:32>(v3113)
  t588 = extract<31:24>(v3113)
  t589 = extract<23:16>(v3113)
  t590 = extract<15:8>(v3113)
  t591 = extract<63:56>(v3126)
  t592 = extract<55:48>(v3126)
  t593 = extract<47:40>(v3126)
  t594 = extract<39:32>(v3126)
  t595 = extract<31:24>(v3126)
  t596 = extract<23:16>(v3126)
  t597 = extract<15:8>(v3126)
  t598 = extract<63:56>(v3139)
  t599 = extract<55:48>(v3139)
  t600 = extract<47:40>(v3139)
  t601 = extract<39:32>(v3139)
  t602 = extract<31:24>(v3139)
  t603 = extract<23:16>(v3139)
  t604 = extract<15:8>(v3139)
  t605 = extract<63:56>(v3506)
  t606 = extract<55:48>(v3506)
  t607 = extract<47:40>(v3506)
  t608 = extract<39:32>(v3506)
  t609 = extract<31:24>(v3506)
  t610 = extract<23:16>(v3506)
  t611 = extract<15:8>(v3506)
  t612 = extract<31:0>(v3581)
  t613 = (extract<31:0>(v5955) & 0x1)
  t614 = extract<63:56>(v6016)
  t615 = extract<55:48>(v6016)
  t616 = extract<47:40>(v6016)
  t617 = extract<39:32>(v6016)
  t618 = extract<31:24>(v6016)
  t619 = extract<23:16>(v6016)
  t620 = extract<15:8>(v6016)
  t621 = (extract<31:0>(v6382) & 0x1)
  t622 = extract<63:56>(v6443)
  t623 = extract<55:48>(v6443)
  t624 = extract<47:40>(v6443)
  t625 = extract<39:32>(v6443)
  t626 = extract<31:24>(v6443)
  t627 = extract<23:16>(v6443)
  t628 = extract<15:8>(v6443)
  t629 = extract<63:56>(v6535)
  t630 = extract<55:48>(v6535)
  t631 = extract<47:40>(v6535)
  t632 = extract<39:32>(v6535)
  t633 = extract<31:24>(v6535)
  t634 = extract<23:16>(v6535)
  t635 = extract<15:8>(v6535)
  t636 = extract<63:56>(v5998)
  t637 = extract<55:48>(v5998)
  t638 = extract<47:40>(v5998)
  t639 = extract<39:32>(v5998)
  t640 = extract<31:24>(v5997)
  t641 = extract<23:16>(v5997)
  t642 = extract<15:8>(v5997)
  t643 = extract<63:56>(v6727)
  t644 = extract<55:48>(v6727)
  t645 = extract<47:40>(v6727)
  t646 = extract<39:32>(v6727)
  t647 = extract<31:24>(v6727)
  t648 = extract<23:16>(v6727)
  t649 = extract<15:8>(v6727)
  t650 = extract<63:56>(v6385)
  t651 = extract<55:48>(v6385)
  t652 = extract<47:40>(v6385)
  t653 = extract<39:32>(v6385)
  t654 = extract<31:24>(v6384)
  t655 = extract<23:16>(v6384)
  t656 = extract<15:8>(v6384)
  t657 = extract<31:0>(v6947)
  t658 = (extract<31:0>(v6947) + zext<?>(v6973))
  t659 = (v6979 - (v6963 + zext<?>(v6997)))
  t660 = extract<63:56>(v7298)
  t661 = extract<55:48>(v7298)
  t662 = extract<47:40>(v7298)
  t663 = extract<39:32>(v7298)
  t664 = extract<31:24>(v7298)
  t665 = extract<23:16>(v7298)
  t666 = extract<15:8>(v7298)
  t667 = extract<63:56>(v6782)
  t668 = extract<55:48>(v6782)
  t669 = extract<47:40>(v6782)
  t670 = extract<39:32>(v6782)
  t671 = extract<31:24>(v6782)
  t672 = extract<23:16>(v6782)
  t673 = extract<15:8>(v6782)
  t674 = extract<63:56>(v6896)
  t675 = extract<55:48>(v6896)
  t676 = extract<47:40>(v6896)
  t677 = extract<39:32>(v6896)
  t678 = extract<31:24>(v6896)
  t679 = extract<23:16>(v6896)
  t680 = extract<15:8>(v6896)
  t681 = extract<63:56>(v7100)
  t682 = extract<55:48>(v7100)
  t683 = extract<47:40>(v7100)
  t684 = extract<39:32>(v7100)
  t685 = extract<31:24>(v7100)
  t686 = extract<23:16>(v7100)
  t687 = extract<15:8>(v7100)
  t688 = extract<63:56>(v7491)
  t689 = extract<55:48>(v7491)
  t690 = extract<47:40>(v7491)
  t691 = extract<39:32>(v7491)
  t692 = extract<31:24>(v7491)
  t693 = extract<23:16>(v7491)
  t694 = extract<15:8>(v7491)
  t695 = extract<63:56>(v7760)
  t696 = extract<55:48>(v7760)
  t697 = extract<47:40>(v7760)
  t698 = extract<39:32>(v7760)
  t699 = extract<31:24>(v7760)
  t700 = extract<23:16>(v7760)
  t701 = extract<15:8>(v7760)
  t702 = extract<63:56>(v7840)
  t703 = extract<55:48>(v7840)
  t704 = extract<47:40>(v7840)
  t705 = extract<39:32>(v7840)
  t706 = extract<31:24>(v7840)
  t707 = extract<23:16>(v7840)
  t708 = extract<15:8>(v7840)
  t709 = extract<63:56>(v7921)
  t710 = extract<55:48>(v7921)
  t711 = extract<47:40>(v7921)
  t712 = extract<39:32>(v7921)
  t713 = extract<31:24>(v7921)
  t714 = extract<23:16>(v7921)
  t715 = extract<15:8>(v7921)
  t716 = extract<63:56>(v8048)
  t717 = extract<55:48>(v8048)
  t718 = extract<47:40>(v8048)
  t719 = extract<39:32>(v8048)
  t720 = extract<31:24>(v8048)
  t721 = extract<23:16>(v8048)
  t722 = extract<15:8>(v8048)
  t723 = extract<63:56>(v8223)
  t724 = extract<55:48>(v8223)
  t725 = extract<47:40>(v8223)
  t726 = extract<39:32>(v8223)
  t727 = extract<31:24>(v8223)
  t728 = extract<23:16>(v8223)
  t729 = extract<15:8>(v8223)
  t730 = (v8252 - v8263)
  t731 = (v8252 - v8315)
  t732 = ((v8319 == 1) ? 0x1 : 0x0)
  t733 = (v8252 - v8329)
  t734 = (v8252 - v8386)
  t735 = extract<63:56>(v8512)
  t736 = extract<55:48>(v8512)
  t737 = extract<47:40>(v8512)
  t738 = extract<39:32>(v8512)
  t739 = extract<31:24>(v8512)
  t740 = extract<23:16>(v8512)
  t741 = extract<15:8>(v8512)
  t742 = extract<63:56>(v8677)
  t743 = extract<55:48>(v8677)
  t744 = extract<47:40>(v8677)
  t745 = extract<39:32>(v8677)
  t746 = extract<31:24>(v8677)
  t747 = extract<23:16>(v8677)
  t748 = extract<15:8>(v8677)
  t749 = extract<63:56>(v8891)
  t750 = extract<55:48>(v8891)
  t751 = extract<47:40>(v8891)
  t752 = extract<39:32>(v8891)
  t753 = extract<31:24>(v8891)
  t754 = extract<23:16>(v8891)
  t755 = extract<15:8>(v8891)
  t756 = extract<63:56>(v8252)
  t757 = extract<55:48>(v8252)
  t758 = extract<47:40>(v8252)
  t759 = extract<39:32>(v8252)
  t760 = extract<31:24>(v8252)
  t761 = extract<23:16>(v8252)
  t762 = extract<15:8>(v8252)
  t763 = extract<63:56>(v8923)
  t764 = extract<55:48>(v8923)
  t765 = extract<47:40>(v8923)
  t766 = extract<39:32>(v8923)
  t767 = extract<31:24>(v8923)
  t768 = extract<23:16>(v8923)
  t769 = extract<15:8>(v8923)
  t770 = extract<63:56>(v9008)
  t771 = extract<55:48>(v9008)
  t772 = extract<47:40>(v9008)
  t773 = extract<39:32>(v9008)
  t774 = extract<31:24>(v9008)
  t775 = extract<23:16>(v9008)
  t776 = extract<15:8>(v9008)
  t777 = extract<31:0>((0x6 + v9497))
  t778 = extract<63:56>(v9516)
  t779 = extract<55:48>(v9516)
  t780 = extract<47:40>(v9516)
  t781 = extract<39:32>(v9516)
  t782 = extract<31:24>(v9516)
  t783 = extract<23:16>(v9516)
  t784 = extract<15:8>(v9516)
  t785 = extract<63:56>(v9529)
  t786 = extract<55:48>(v9529)
  t787 = extract<47:40>(v9529)
  t788 = extract<39:32>(v9529)
  t789 = extract<31:24>(v9529)
  t790 = extract<23:16>(v9529)
  t791 = extract<15:8>(v9529)
  t792 = extract<63:56>(v9542)
  t793 = extract<55:48>(v9542)
  t794 = extract<47:40>(v9542)
  t795 = extract<39:32>(v9542)
  t796 = extract<31:24>(v9542)
  t797 = extract<23:16>(v9542)
  t798 = extract<15:8>(v9542)
  t799 = extract<31:0>(v2054)
  t800 = extract<63:56>(v9556)
  t801 = extract<55:48>(v9556)
  t802 = extract<47:40>(v9556)
  t803 = extract<39:32>(v9556)
  t804 = extract<63:56>(v9569)
  t805 = extract<55:48>(v9569)
  t806 = extract<47:40>(v9569)
  t807 = extract<39:32>(v9569)
  t808 = extract<31:24>(v9569)
  t809 = extract<23:16>(v9569)
  t810 = extract<15:8>(v9569)
  t811 = extract<63:56>(v9582)
  t812 = extract<55:48>(v9582)
  t813 = extract<47:40>(v9582)
  t814 = extract<39:32>(v9582)
  t815 = extract<31:24>(v9582)
  t816 = extract<23:16>(v9582)
  t817 = extract<15:8>(v9582)
  t818 = extract<63:56>(v9595)
  t819 = extract<55:48>(v9595)
  t820 = extract<47:40>(v9595)
  t821 = extract<39:32>(v9595)
  t822 = extract<31:24>(v9595)
  t823 = extract<23:16>(v9595)
  t824 = extract<15:8>(v9595)
  t825 = extract<63:56>(v9608)
  t826 = extract<55:48>(v9608)
  t827 = extract<47:40>(v9608)
  t828 = extract<39:32>(v9608)
  t829 = extract<31:24>(v9608)
  t830 = extract<23:16>(v9608)
  t831 = extract<15:8>(v9608)
  t832 = extract<31:0>(v10347)
  t833 = (v10349 & extract<31:0>(v10352))
  t834 = extract<63:56>(v10355)
  t835 = extract<55:48>(v10355)
  t836 = extract<47:40>(v10355)
  t837 = extract<39:32>(v10355)
  t838 = extract<31:24>(v10354)
  t839 = extract<23:16>(v10354)
  t840 = extract<15:8>(v10354)
  t841 = zext<?>(v3149)
  t842 = extract<63:56>(v10399)
  t843 = extract<55:48>(v10399)
  t844 = extract<47:40>(v10399)
  t845 = extract<39:32>(v10399)
  t846 = extract<31:24>(v10398)
  t847 = extract<23:16>(v10398)
  t848 = extract<15:8>(v10398)
  t849 = extract<63:56>(v9776)
  t850 = extract<55:48>(v9776)
  t851 = extract<47:40>(v9776)
  t852 = extract<39:32>(v9776)
  t853 = extract<31:24>(v9776)
  t854 = extract<23:16>(v9776)
  t855 = extract<15:8>(v9776)
  t856 = (extract<7:0>(v10347) & (((~(v8340) & ~(v8344)) == 1) ? 0x1 : 0x0))
  t857 = zext<?>(v10848)
  t858 = extract<63:56>(v10850)
  t859 = extract<55:48>(v10850)
  t860 = extract<47:40>(v10850)
  t861 = extract<39:32>(v10850)
  t862 = extract<31:24>(v10849)
  t863 = extract<23:16>(v10849)
  t864 = extract<15:8>(v10849)
  t865 = extract<31:0>(v11278)
  t866 = ((((~(v8397) & ~(v8401)) == 1) ? 0x1 : 0x0) & extract<7:0>(v11283))
  t867 = zext<?>(v11312)
  t868 = extract<63:56>(v11314)
  t869 = extract<55:48>(v11314)
  t870 = extract<47:40>(v11314)
  t871 = extract<39:32>(v11314)
  t872 = extract<31:24>(v11313)
  t873 = extract<23:16>(v11313)
  t874 = extract<15:8>(v11313)
  t875 = extract<31:0>(v11283)
  t876 = extract<31:0>(v11616)
  t877 = extract<63:56>(v11636)
  t878 = extract<55:48>(v11636)
  t879 = extract<47:40>(v11636)
  t880 = extract<39:32>(v11636)
  t881 = extract<31:24>(v11636)
  t882 = extract<23:16>(v11636)
  t883 = extract<15:8>(v11636)
  t884 = extract<63:56>(v11665)
  t885 = extract<55:48>(v11665)
  t886 = extract<47:40>(v11665)
  t887 = extract<39:32>(v11665)
  t888 = extract<63:56>(v11796)
  t889 = extract<55:48>(v11796)
  t890 = extract<47:40>(v11796)
  t891 = extract<39:32>(v11796)
  t892 = extract<63:56>(v11874)
  t893 = extract<55:48>(v11874)
  t894 = extract<47:40>(v11874)
  t895 = extract<39:32>(v11874)
  t896 = extract<63:56>(v11916)
  t897 = extract<55:48>(v11916)
  t898 = extract<47:40>(v11916)
  t899 = extract<39:32>(v11916)
  t900 = extract<31:24>(v11916)
  t901 = extract<23:16>(v11916)
  t902 = extract<15:8>(v11916)
  t903 = extract<31:0>(v11939)
  t904 = extract<31:24>(v11939)
  t905 = extract<23:16>(v11939)
  t906 = extract<15:8>(v11939)
  t907 = (v11949 & 0x1fffffff)
  t908 = extract<31:0>(v12001)
  t909 = -(v11982)
  t910 = (v12026 + extract<31:0>(v12052))
  t911 = (v12071 & 0x1fffffff)
  t912 = (v12071 - v12029)
  t913 = (v12090 - extract<31:0>(v12069))
  t914 = (0x1fffffff & v12099)
  t915 = -(v12082)
  t916 = (extract<31:0>(v12001) + extract<31:0>(v12052))
  t917 = (v12167 & 0x1fffffff)
  t918 = (v12108 - v12082)
  t919 = (v12029 + extract<31:0>(v12069))
  t920 = -(v12209)
  t921 = (v12218 & 0x1fffffff)
  t922 = ((extract<7:0>(v12132) + (((((~(v12046) & ~(v12050)) == 1) ? 0x1 : 0x0) & ((v12181 == 1) ? 0x1 : 0x0)) | (((~(v12159) & ~(v12163)) == 1) ? 0x1 : 0x0))) - ((((((~(v12063) & ~(v12067)) == 1) ? 0x1 : 0x0) & ((v12232 == 1) ? 0x1 : 0x0)) | (((~(v12201) & ~(v12205)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12132)))
  t923 = zext<?>(v12291)
  t924 = (v12311 & 0x3ffffff)
  t925 = (v11949 & 0x3ffffff)
  t926 = extract<31:0>(v12341)
  t927 = (v12348 & 0x3ffffff)
  t928 = -(v12324)
  t929 = (v12368 & 0x3ffffff)
  t930 = -(extract<31:0>(v12413))
  t931 = (0x3ffffff & v12441)
  t932 = extract<31:0>(v12472)
  t933 = (v12450 - v12425)
  t934 = (v12371 + extract<31:0>(v12413))
  t935 = -(v12568)
  t936 = (v12577 & 0x3ffffff)
  t937 = (extract<31:0>(v12600) & extract<31:0>(v12413))
  t938 = (v12602 | extract<31:0>(v12566))
  t939 = (v12610 + v12488)
  t940 = (v12627 - v12618)
  t941 = extract<63:56>(v12912)
  t942 = extract<55:48>(v12912)
  t943 = extract<47:40>(v12912)
  t944 = extract<39:32>(v12912)
  t945 = extract<31:24>(v12912)
  t946 = extract<23:16>(v12912)
  t947 = extract<15:8>(v12912)
  t948 = extract<63:56>(v12938)
  t949 = extract<55:48>(v12938)
  t950 = extract<47:40>(v12938)
  t951 = extract<39:32>(v12938)
  t952 = extract<31:24>(v12938)
  t953 = extract<23:16>(v12938)
  t954 = extract<15:8>(v12938)
  t955 = extract<63:56>(v12744)
  t956 = extract<55:48>(v12744)
  t957 = extract<47:40>(v12744)
  t958 = extract<39:32>(v12744)
  t959 = extract<31:24>(v12744)
  t960 = extract<23:16>(v12744)
  t961 = extract<15:8>(v12744)
  t962 = extract<63:56>(v12868)
  t963 = extract<55:48>(v12868)
  t964 = extract<47:40>(v12868)
  t965 = extract<39:32>(v12868)
  t966 = extract<31:24>(v12868)
  t967 = extract<23:16>(v12868)
  t968 = extract<15:8>(v12868)
  t969 = ((0x1 | ((v8319 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v11283)) | ((v8319 == 1) ? 0x1 : 0x0)))
  t970 = zext<?>(v12989)
  t971 = extract<63:56>(v13004)
  t972 = extract<55:48>(v13004)
  t973 = extract<47:40>(v13004)
  t974 = extract<39:32>(v13004)
  t975 = extract<31:24>(v13004)
  t976 = extract<23:16>(v13004)
  t977 = extract<15:8>(v13004)
  t978 = extract<63:56>(v13273)
  t979 = extract<55:48>(v13273)
  t980 = extract<47:40>(v13273)
  t981 = extract<39:32>(v13273)
  t982 = extract<31:24>(v13273)
  t983 = extract<23:16>(v13273)
  t984 = extract<15:8>(v13273)
  t985 = extract<63:56>(v13281)
  t986 = extract<55:48>(v13281)
  t987 = extract<47:40>(v13281)
  t988 = extract<39:32>(v13281)
  t989 = extract<31:24>(v13281)
  t990 = extract<23:16>(v13281)
  t991 = extract<15:8>(v13281)
  t992 = extract<63:56>(v13313)
  t993 = extract<55:48>(v13313)
  t994 = extract<47:40>(v13313)
  t995 = extract<39:32>(v13313)
  t996 = extract<31:24>(v13313)
  t997 = extract<23:16>(v13313)
  t998 = extract<15:8>(v13313)
  t999 = extract<63:56>(v13311)
  t1000 = extract<55:48>(v13311)
  t1001 = extract<47:40>(v13311)
  t1002 = extract<39:32>(v13311)
  t1003 = extract<31:24>(v13311)
  t1004 = extract<23:16>(v13311)
  t1005 = extract<15:8>(v13311)
  t1006 = extract<7:0>(v13459)
  t1007 = (0x2 * extract<7:0>(v13459))
  t1008 = (0x3 * extract<7:0>(v13459))
  t1009 = (0x4 * extract<7:0>(v13459))
  t1010 = (0x5 * extract<7:0>(v13459))
  t1011 = (0x6 * extract<7:0>(v13459))
  t1012 = (0x7 * extract<7:0>(v13459))
  t1013 = (0x8 * extract<7:0>(v13459))
  t1014 = (0x9 * extract<7:0>(v13459))
  t1015 = (0xa * extract<7:0>(v13459))
  t1016 = (0xb * extract<7:0>(v13459))
  t1017 = (0xc * extract<7:0>(v13459))
  t1018 = (0xd * extract<7:0>(v13459))
  t1019 = (0xe * extract<7:0>(v13459))
  t1020 = (0xf * extract<7:0>(v13459))
  t1021 = (0x10 * extract<7:0>(v13459))
  t1022 = (0x11 * extract<7:0>(v13459))
  t1023 = (0x12 * extract<7:0>(v13459))
  t1024 = (0x13 * extract<7:0>(v13459))
  t1025 = (0x14 * extract<7:0>(v13459))
  t1026 = (0x15 * extract<7:0>(v13459))
  t1027 = (0x16 * extract<7:0>(v13459))
  t1028 = (0x17 * extract<7:0>(v13459))
  t1029 = (0x18 * extract<7:0>(v13459))
  t1030 = (0x19 * extract<7:0>(v13459))
  t1031 = (0x1a * extract<7:0>(v13459))
  t1032 = (0x1b * extract<7:0>(v13459))
  t1033 = (0x1c * extract<7:0>(v13459))
  t1034 = (0x1d * extract<7:0>(v13459))
  t1035 = (0x1e * extract<7:0>(v13459))
  t1036 = (0x1f * extract<7:0>(v13459))
  t1037 = (0x20 * extract<7:0>(v13459))
  t1038 = (0x21 * extract<7:0>(v13459))
  t1039 = (0x22 * extract<7:0>(v13459))
  t1040 = (0x23 * extract<7:0>(v13459))
  t1041 = (0x24 * extract<7:0>(v13459))
  t1042 = (0x25 * extract<7:0>(v13459))
  t1043 = (0x26 * extract<7:0>(v13459))
  t1044 = (0x27 * extract<7:0>(v13459))
  t1045 = (0x28 * extract<7:0>(v13459))
  t1046 = (0x29 * extract<7:0>(v13459))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018105b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14125f49c: mov rbp, rsp
    rbp = v2770;

    // 0x14125f4a6: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14125f4ae: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14125f4ca: mov r14, r13
    r14 = v2805;

    // 0x14125f4cd: sub r14, r10
    r14 = t1;

    // 0x14125f4d4: mov rcx, r14
    rcx = v2809;

    // 0x14125f4d7: sub rcx, rax
    rcx = t2;

    // 0x14125f4e4: add rsi, rcx
    rsi = t3;

    // 0x14125f4f4: setb r8b
    r8 = t4;

    // 0x14125f50a: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x14125f529: mov rdx, r9
    rdx = v2909;

    // 0x14125f54b: mov rdi, r9
    rdi = v2941;

    // 0x14125f54e: or rdi, rcx
    rdi = v2877;

    // 0x14125f551: mov rbx, rcx
    rbx = v2877;

    // 0x14125f558: imul rdi, rsi
    rdi = v2840;

    // 0x14125f55c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14125f565: add rax, r10
    rax = t5;

    // 0x14125f568: add rax, rdi
    rax = t6;

    // 0x14125f56b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14125f580: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14125f58c: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14125f598: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14125f5a7: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14125f5b3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14125f5bf: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14125f5ce: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14125f5dd: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14125f5ec: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14125f616: mov rdi, r9
    rdi = v3061;

    // 0x14125f62c: imul r9, rdx
    r9 = v3194;

    // 0x14125f63d: mov rsi, r11
    rsi = v3048;

    // 0x14125f656: imul r11, rbx
    r11 = v3243;

    // 0x14125f67d: imul r11, rdx
    r11 = v3292;

    // 0x14125f681: mov rax, qword ptr [r11 + r9]
    rax = v3087;

    // 0x14125f695: mov r10, rax
    r10 = v3304;

    // 0x14125f6b7: or r9, r10
    r9 = v3319;

    // 0x14125f6dc: or r9, r10
    r9 = v3428;

    // 0x14125f6df: or r8b, dl
    r8 = t7;

    // 0x14125f6e2: mov r10, r13
    r10 = v2805;

    // 0x14125f6ec: imul r10, rcx
    r10 = v3451;

    // 0x14125f702: sub r14, r8
    r14 = t8;

    // 0x14125f70f: add r9, r14
    r9 = t9;

    // 0x14125f712: imul r9, rcx
    r9 = v3486;

    // 0x14125f716: add r8, qword ptr [rbp - 0x10]
    r8 = t10;

    // 0x14125f71a: add r8, r9
    r8 = t11;

    // 0x14125f744: setb r9b
    r9 = t12;

    // 0x14125f74e: mov ebx, r9d
    rbx = t13;

    // 0x14125f751: sub bl, cl
    rbx = t14;

    // 0x14125f762: and bl, 0x7f
    rbx = t14;

    // 0x14125f76c: lea r10d, [r9 + r8]
    r10 = t15;

    // 0x14125f770: and r10b, 0x7f
    r10 = t16;

    // 0x14125f77e: seta bl
    rbx = t14;

    // 0x14125f7da: mov r9, qword ptr [rbp - 0x20]
    r9 = v2909;

    // 0x14125f7de: imul rdi, r9
    rdi = v3768;

    // 0x14125f7f2: mov r8, qword ptr [rbp - 0x18]
    r8 = v2877;

    // 0x14125f7f6: imul r10, r8
    r10 = v3809;

    // 0x14125f82b: imul rsi, r9
    rsi = v3870;

    // 0x14125f84f: imul rcx, r8
    rcx = v3909;

    // 0x14125f856: mov rdi, qword ptr [rbp - 8]
    rdi = v3048;

    // 0x14125f873: mov rcx, rdx
    rcx = v3280;

    // 0x14125f87a: imul rax, rdx
    rax = v3949;

    // 0x14125f88d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3087;

    // 0x14125f891: mov r14, rdx
    r14 = v4011;

    // 0x14125f8af: imul r10, rcx
    r10 = v4057;

    // 0x14125f8c5: mov r12, r15
    r12 = v4080;

    // 0x14125f8d7: add r12, rax
    r12 = v4104;

    // 0x14125f8e1: mov rsi, r8
    rsi = v4127;

    // 0x14125f8e8: add rsi, r12
    rsi = v4119;

    // 0x14125f8fc: mov r12, rsi
    r12 = v4140;

    // 0x14125f927: mov r11, r12
    r11 = v4170;

    // 0x14125f997: mov rax, qword ptr [rbp - 0x78]
    rax = v3087;

    // 0x14125f9b3: mov rax, qword ptr [rbp - 0x40]
    rax = v4150;

    // 0x14125f9dc: mov r8, qword ptr [rbp - 0x58]
    r8 = v3506;

    // 0x14125fa2a: mov r15, qword ptr [rbp - 0x70]
    r15 = v2794;

    // 0x14125fa3e: mov rax, qword ptr [rbp - 0xa8]
    rax = v3061;

    // 0x14125fa62: mov r11, qword ptr [rbp - 0x20]
    r11 = v2909;

    // 0x14125fa66: imul rcx, r11
    rcx = v4669;

    // 0x14125fa7a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2877;

    // 0x14125fa7e: imul rsi, rbx
    rsi = v4710;

    // 0x14125fa99: mov r14, qword ptr [rbp - 0x30]
    r14 = v3022;

    // 0x14125fa9d: mov rdi, r14
    rdi = v4753;

    // 0x14125faa7: mov rcx, rdi
    rcx = v4764;

    // 0x14125faae: mov rsi, rdi
    rsi = v4764;

    // 0x14125fac2: mov r9, r14
    r9 = v4753;

    // 0x14125facc: mov rcx, r9
    rcx = v4804;

    // 0x14125fad3: mov rax, r9
    rax = v4804;

    // 0x14125fb05: mov rdi, r14
    rdi = v4753;

    // 0x14125fb0f: mov rcx, rdi
    rcx = v4883;

    // 0x14125fb16: mov r8, rdi
    r8 = v4883;

    // 0x14125fb41: mov r8, r14
    r8 = v4753;

    // 0x14125fb4b: mov rcx, r8
    rcx = v4950;

    // 0x14125fb52: mov r9, r8
    r9 = v4950;

    // 0x14125fb86: mov r8, r14
    r8 = v4753;

    // 0x14125fb90: mov rcx, r8
    rcx = v5033;

    // 0x14125fb97: mov r9, r8
    r9 = v5033;

    // 0x14125fbba: mov rax, qword ptr [rbp - 8]
    rax = v4038;

    // 0x14125fbbe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4065;

    // 0x14125fbc9: mov r9, rcx
    r9 = v5103;

    // 0x14125fbd6: mov rdi, r10
    rdi = v5101;

    // 0x14125fbd9: xor rdi, rax
    rdi = v5107;

    // 0x14125fbe0: mov rcx, rdi
    rcx = v5118;

    // 0x14125fbe7: mov r8, rdi
    r8 = v5118;

    // 0x14125fc09: mov rsi, r10
    rsi = v5101;

    // 0x14125fc0c: xor rsi, rax
    rsi = v5176;

    // 0x14125fc13: mov rcx, rsi
    rcx = v5187;

    // 0x14125fc1a: mov rdi, rsi
    rdi = v5187;

    // 0x14125fc32: mov r14, r11
    r14 = v4694;

    // 0x14125fc46: sub rsi, rdx
    rsi = v5253;

    // 0x14125fc49: imul rsi, rax
    rsi = v5255;

    // 0x14125fc70: mov r9, r10
    r9 = v5101;

    // 0x14125fc73: mov r11, r10
    r11 = v5101;

    // 0x14125fc76: xor r9, rdi
    r9 = v5303;

    // 0x14125fc7d: mov rcx, r9
    rcx = v5316;

    // 0x14125fc84: mov r10, r9
    r10 = v5316;

    // 0x14125fcbf: mov r9, r11
    r9 = v5307;

    // 0x14125fcc6: xor r9, rdi
    r9 = v5401;

    // 0x14125fccd: mov rcx, r9
    rcx = v5423;

    // 0x14125fcd4: mov r10, r9
    r10 = v5423;

    // 0x14125fce5: mov rdi, r14
    rdi = v5233;

    // 0x14125fd12: mov r10, rcx
    r10 = v5515;

    // 0x14125fd23: mov rdi, r11
    rdi = v5307;

    // 0x14125fd26: xor rdi, rax
    rdi = v5535;

    // 0x14125fd2d: mov rcx, rdi
    rcx = v5546;

    // 0x14125fd34: mov r9, rdi
    r9 = v5546;

    // 0x14125fd4f: add rsi, rdx
    rsi = v5263;

    // 0x14125fd52: mov rax, r9
    rax = v5586;

    // 0x14125fd73: mov r12, qword ptr [rbp - 0x38]
    r12 = v3035;

    // 0x14125fd77: mov rdx, r12
    rdx = v5638;

    // 0x14125fd7a: xor rdx, rax
    rdx = t17;

    // 0x14125fd7d: imul rdx, rax
    rdx = t18;

    // 0x14125fd81: mov rcx, rdx
    rcx = v5649;

    // 0x14125fd84: shr rcx, 0x3c
    rcx = t19;

    // 0x14125fd88: mov r8, rdx
    r8 = v5649;

    // 0x14125fd8b: shr r8, 0x20
    r8 = t20;

    // 0x14125fd8f: shr r8, cl
    r8 = t21;

    // 0x14125fd92: add rdi, rsi
    rdi = v5604;

    // 0x14125fd95: xor r8, rdx
    r8 = t22;

    // 0x14125fd98: imul r8, rax
    r8 = t23;

    // 0x14125fda6: mov rsi, r12
    rsi = v5638;

    // 0x14125fda9: xor rsi, rdx
    rsi = t24;

    // 0x14125fdac: imul rsi, rdx
    rsi = t25;

    // 0x14125fdb0: mov rcx, rsi
    rcx = v5708;

    // 0x14125fdb3: shr rcx, 0x3c
    rcx = t26;

    // 0x14125fdb7: mov rax, rsi
    rax = v5708;

    // 0x14125fdba: shr rax, 0x20
    rax = t27;

    // 0x14125fdbe: shr rax, cl
    rax = t28;

    // 0x14125fdc1: xor rax, rsi
    rax = t29;

    // 0x14125fdc4: imul rax, rdx
    rax = t30;

    // 0x14125fdc8: xor r8, rax
    r8 = t31;

    // 0x14125fdd5: xor rdx, r8
    rdx = t32;

    // 0x14125fde2: mov r9, r12
    r9 = v5638;

    // 0x14125fde5: xor r9, r8
    r9 = t33;

    // 0x14125fde8: imul r9, r8
    r9 = t34;

    // 0x14125fdec: mov rcx, r9
    rcx = v5775;

    // 0x14125fdef: shr rcx, 0x3c
    rcx = t35;

    // 0x14125fdf3: mov rsi, r9
    rsi = v5775;

    // 0x14125fdf6: shr rsi, 0x20
    rsi = t36;

    // 0x14125fdfa: shr rsi, cl
    rsi = t37;

    // 0x14125fdfd: xor rsi, r9
    rsi = t38;

    // 0x14125fe00: imul rsi, r8
    rsi = t39;

    // 0x14125fe04: xor rsi, rax
    rsi = t40;

    // 0x14125fe11: mov r9, r12
    r9 = v5638;

    // 0x14125fe14: xor r9, r8
    r9 = t41;

    // 0x14125fe17: imul r9, r8
    r9 = t42;

    // 0x14125fe1b: mov rcx, r9
    rcx = v5833;

    // 0x14125fe1e: shr rcx, 0x3c
    rcx = t43;

    // 0x14125fe22: mov r10, r9
    r10 = v5833;

    // 0x14125fe25: shr r10, 0x20
    r10 = t44;

    // 0x14125fe29: shr r10, cl
    r10 = t45;

    // 0x14125fe36: xor rcx, rsi
    rcx = t46;

    // 0x14125fe39: or rcx, rdx
    rcx = t47;

    // 0x14125fe3c: xor r10, r9
    r10 = t48;

    // 0x14125fe3f: imul r10, r8
    r10 = t49;

    // 0x14125fe43: xor r10, rax
    r10 = t50;

    // 0x14125fe50: xor rdx, r10
    rdx = t51;

    // 0x14125fe53: mov r11, rbx
    r11 = v4718;

    // 0x14125fe6e: imul rsi, r8
    rsi = v5916;

    // 0x14125fe75: or rdx, rcx
    rdx = t52;

    // 0x14125fe78: sete r14b
    r14 = t53;

    // 0x14125fe86: mov r8, r12
    r8 = v5638;

    // 0x14125fe89: xor r8, rdx
    r8 = t54;

    // 0x14125fe8c: imul r8, rdx
    r8 = t55;

    // 0x14125fe90: mov rcx, r8
    rcx = v5968;

    // 0x14125fe93: shr rcx, 0x3c
    rcx = t56;

    // 0x14125fe97: mov r10, r8
    r10 = v5968;

    // 0x14125fe9a: shr r10, 0x20
    r10 = t57;

    // 0x14125fe9e: shr r10, cl
    r10 = t58;

    // 0x14125fea1: and r14d, r11d
    r14 = t59;

    // 0x14125fea4: xor r10, r8
    r10 = t60;

    // 0x14125fea7: imul r10, rdx
    r10 = t61;

    // 0x14125feab: xor r10, rax
    r10 = t62;

    // 0x14125feb5: mov r8, r10
    r8 = v6016;

    // 0x14125feb8: sub r8, rdi
    r8 = t63;

    // 0x14125febb: sub r8, rsi
    r8 = t64;

    // 0x14125fec8: mov r10, r12
    r10 = v5638;

    // 0x14125fecb: xor r10, r9
    r10 = t65;

    // 0x14125fece: imul r10, r9
    r10 = t66;

    // 0x14125fed2: mov rcx, r10
    rcx = v6063;

    // 0x14125fed5: shr rcx, 0x3c
    rcx = t67;

    // 0x14125fed9: mov rax, r10
    rax = v6063;

    // 0x14125fedc: shr rax, 0x20
    rax = t68;

    // 0x14125fee0: shr rax, cl
    rax = t69;

    // 0x14125feed: add rdx, r8
    rdx = t70;

    // 0x14125fef0: xor rax, r10
    rax = t71;

    // 0x14125fef3: imul rax, r9
    rax = t72;

    // 0x14125ff01: mov r10, r12
    r10 = v5638;

    // 0x14125ff04: xor r10, r9
    r10 = t73;

    // 0x14125ff07: imul r10, r9
    r10 = t74;

    // 0x14125ff0b: mov rcx, r10
    rcx = v6124;

    // 0x14125ff0e: shr rcx, 0x3c
    rcx = t75;

    // 0x14125ff12: mov r8, r10
    r8 = v6124;

    // 0x14125ff15: shr r8, 0x20
    r8 = t76;

    // 0x14125ff19: shr r8, cl
    r8 = t77;

    // 0x14125ff1c: xor r8, r10
    r8 = t78;

    // 0x14125ff1f: imul r8, r9
    r8 = t79;

    // 0x14125ff23: xor r8, rax
    r8 = t80;

    // 0x14125ff30: mov r10, r12
    r10 = v5638;

    // 0x14125ff33: xor r10, r9
    r10 = t81;

    // 0x14125ff36: imul r10, r9
    r10 = t82;

    // 0x14125ff3a: mov rcx, r10
    rcx = v6182;

    // 0x14125ff3d: shr rcx, 0x3c
    rcx = t83;

    // 0x14125ff41: mov r11, r10
    r11 = v6182;

    // 0x14125ff44: shr r11, 0x20
    r11 = t84;

    // 0x14125ff48: shr r11, cl
    r11 = t85;

    // 0x14125ff55: xor rcx, r8
    rcx = t86;

    // 0x14125ff58: xor r11, r10
    r11 = t87;

    // 0x14125ff5b: imul r11, r9
    r11 = t88;

    // 0x14125ff5f: xor r11, rax
    r11 = t89;

    // 0x14125ff6c: xor r8, r11
    r8 = t90;

    // 0x14125ff6f: or r8, rcx
    r8 = t91;

    // 0x14125ff7c: mov r10, r12
    r10 = v5638;

    // 0x14125ff7f: xor r10, r9
    r10 = t92;

    // 0x14125ff82: imul r10, r9
    r10 = t93;

    // 0x14125ff86: mov rcx, r10
    rcx = v6265;

    // 0x14125ff89: shr rcx, 0x3c
    rcx = t94;

    // 0x14125ff8d: mov r11, r10
    r11 = v6265;

    // 0x14125ff90: shr r11, 0x20
    r11 = t95;

    // 0x14125ff94: shr r11, cl
    r11 = t96;

    // 0x14125ff97: xor r11, r10
    r11 = t97;

    // 0x14125ff9a: imul r11, r9
    r11 = t98;

    // 0x14125ff9e: xor r11, rax
    r11 = t99;

    // 0x14125ffab: xor rcx, r11
    rcx = t100;

    // 0x14125ffae: imul rdx, r14
    rdx = t101;

    // 0x14125ffb5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3280;

    // 0x14125ffbc: lea r9, [rsi + rdx]
    r9 = t102;

    // 0x14125ffc0: add r9, rdi
    r9 = t103;

    // 0x14125ffcd: sub r10, r9
    r10 = t104;

    // 0x14125ffd8: imul r10, r11
    r10 = v6348;

    // 0x14125ffdc: or rcx, r8
    rcx = t105;

    // 0x14125ffe5: sete r13b
    r13 = t106;

    // 0x14125ffe9: and r13d, ebx
    r13 = t107;

    // 0x14125fff6: mov r8, r12
    r8 = v5638;

    // 0x14125fff9: xor r8, r11
    r8 = t108;

    // 0x14125fffc: imul r8, r11
    r8 = t109;

    // 0x141260000: mov rcx, r8
    rcx = v6403;

    // 0x141260003: mov rbx, r8
    rbx = v6403;

    // 0x141260006: shr rcx, 0x3c
    rcx = t110;

    // 0x14126000a: shr r8, 0x20
    r8 = t111;

    // 0x14126000e: shr r8, cl
    r8 = t112;

    // 0x141260011: xor r8, rbx
    r8 = t113;

    // 0x141260014: imul r8, r11
    r8 = t114;

    // 0x141260018: xor r8, rax
    r8 = t115;

    // 0x141260022: mov rax, r8
    rax = v6443;

    // 0x141260025: sub rax, rdi
    rax = t116;

    // 0x141260028: sub rax, rsi
    rax = t117;

    // 0x14126002b: sub rax, rdx
    rax = t118;

    // 0x14126002e: sub rax, r10
    rax = t119;

    // 0x14126003b: add rcx, rax
    rcx = t120;

    // 0x14126003e: add r9, qword ptr [rbp - 0xb0]
    r9 = t121;

    // 0x141260045: add r9, r10
    r9 = t122;

    // 0x141260052: add rax, r9
    rax = t123;

    // 0x141260055: imul rcx, r13
    rcx = t124;

    // 0x141260059: add rax, rcx
    rax = t125;

    // 0x141260069: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3304;

    // 0x141260070: mov rdx, r10
    rdx = v6571;

    // 0x141260084: mov rcx, rdx
    rcx = v6575;

    // 0x141260087: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3022;

    // 0x14126008e: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6592;

    // 0x141260096: sub rax, rcx
    rax = v6584;

    // 0x14126009e: mov rsi, qword ptr [rbp - 8]
    rsi = v5307;

    // 0x1412600a2: sub rsi, rcx
    rsi = v6624;

    // 0x1412600af: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2980;

    // 0x1412600b3: imul rdx, rdi
    rdx = t126;

    // 0x1412600b7: sub rdi, rcx
    rdi = v6636;

    // 0x1412600ba: sub rdx, rcx
    rdx = v6638;

    // 0x1412600c1: sub rsi, rax
    rsi = v6626;

    // 0x1412600c4: sub rdi, rax
    rdi = v6642;

    // 0x1412600c7: sub rdx, rax
    rdx = v6650;

    // 0x1412600ca: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5924;

    // 0x1412600d2: add r9, rsi
    r9 = v6686;

    // 0x1412600d5: sub rdi, rsi
    rdi = v6668;

    // 0x1412600d8: sub rdx, rsi
    rdx = v6676;

    // 0x1412600e2: mov rax, r14
    rax = v5998;

    // 0x1412600e5: or rax, qword ptr [rbp - 0x18]
    rax = t127;

    // 0x1412600e9: imul rdi, rax
    rdi = t128;

    // 0x1412600ed: mov r12, rax
    r12 = v6727;

    // 0x1412600f4: add r9, rdi
    r9 = v6734;

    // 0x1412600f7: sub rdx, rdi
    rdx = t129;

    // 0x1412600fe: imul rdx, r13
    rdx = t130;

    // 0x141260102: add rdx, r9
    rdx = t131;

    // 0x14126010a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2941;

    // 0x141260116: mov rax, qword ptr [rbp - 0x58]
    rax = v5290;

    // 0x141260130: mov rax, qword ptr [rbp - 0x110]
    rax = v3009;

    // 0x141260137: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3113;

    // 0x14126013e: sub rax, rcx
    rax = t132;

    // 0x141260141: mov rsi, rbx
    rsi = v6684;

    // 0x141260144: or rsi, r13
    rsi = t133;

    // 0x141260147: or rsi, r12
    rsi = t134;

    // 0x14126014e: or r11, rsi
    r11 = v6871;

    // 0x141260151: imul r11, rax
    r11 = t135;

    // 0x141260155: add r11, rcx
    r11 = t136;

    // 0x141260158: mov rcx, r10
    rcx = v6571;

    // 0x14126015b: mov rdi, r10
    rdi = v6571;

    // 0x14126015e: mov r12, qword ptr [rbp - 0x98]
    r12 = v3126;

    // 0x141260165: or rdi, r12
    rdi = v6908;

    // 0x141260168: lea r9, [r10 + r12]
    r9 = v6908;

    // 0x14126016c: mov r10, r9
    r10 = v6917;

    // 0x14126017c: mov r15, rcx
    r15 = v6904;

    // 0x141260182: and r10, rdi
    r10 = t137;

    // 0x141260185: shr r12, 0x23
    r12 = t138;

    // 0x14126018f: or eax, r12d
    rax = t139;

    // 0x141260195: adc ecx, r12d
    rcx = t140;

    // 0x14126019e: sbb ecx, eax
    rcx = t141;

    // 0x1412601a0: shl rcx, 0x23
    rcx = t142;

    // 0x1412601a4: or rcx, r9
    rcx = v7012;

    // 0x1412601a7: mov rax, rcx
    rax = v7019;

    // 0x1412601b4: imul rdi, rcx
    rdi = t143;

    // 0x1412601b8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3074;

    // 0x1412601bc: sub rax, rcx
    rax = t144;

    // 0x1412601bf: mov r8, qword ptr [rbp - 0x10]
    r8 = v5235;

    // 0x1412601c3: imul rax, r8
    rax = v7036;

    // 0x1412601c7: sub rdi, rcx
    rdi = t145;

    // 0x1412601ca: sub rdi, rax
    rdi = t146;

    // 0x1412601cd: mov r9, qword ptr [rbp - 0x20]
    r9 = v5515;

    // 0x1412601d5: add rdi, rax
    rdi = v7046;

    // 0x1412601d8: add rcx, rdi
    rcx = t147;

    // 0x1412601db: neg rdi
    rdi = t148;

    // 0x1412601de: imul rdi, rsi
    rdi = t149;

    // 0x1412601e2: add rdi, rcx
    rdi = t150;

    // 0x1412601e5: mov rax, r9
    rax = v7066;

    // 0x1412601e8: or rax, r8
    rax = v7044;

    // 0x1412601ef: mov r10, qword ptr [rbp - 0x78]
    r10 = v3087;

    // 0x1412601f3: mov rsi, r10
    rsi = v7128;

    // 0x1412601f6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4620;

    // 0x141260200: mov r9, rsi
    r9 = v7134;

    // 0x141260203: imul r9, rax
    r9 = v7142;

    // 0x14126020a: mov r12, r14
    r12 = v5998;

    // 0x14126020d: or r12, rbx
    r12 = t151;

    // 0x141260210: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3465;

    // 0x141260245: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3990;

    // 0x14126024c: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4732;

    // 0x14126025f: mov r14, rax
    r14 = v7231;

    // 0x141260266: or r15, r14
    r15 = v7267;

    // 0x14126026e: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x141260275: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6535;

    // 0x141260284: sbb r14, r14
    r14 = v7281;

    // 0x14126028e: mov rdx, rax
    rdx = v7296;

    // 0x1412602a2: sub r15, r8
    r15 = v7356;

    // 0x1412602a5: add r15, r14
    r15 = v7363;

    // 0x1412602ba: sub rax, r8
    rax = v7392;

    // 0x1412602bd: add r8, r15
    r8 = v7386;

    // 0x1412602c0: sub rax, r15
    rax = v7396;

    // 0x1412602c3: add r15, r9
    r15 = v7144;

    // 0x1412602ce: add r8, rax
    r8 = v7436;

    // 0x1412602d1: sub rsi, rax
    rsi = v7428;

    // 0x1412602d9: add rsi, r8
    rsi = v7440;

    // 0x1412602e3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3139;

    // 0x1412602ea: mov rdx, qword ptr [rbp - 8]
    rdx = v5307;

    // 0x1412602ee: sub rdx, rcx
    rdx = t152;

    // 0x1412602f1: imul rdx, qword ptr [rbp - 0x68]
    rdx = v7483;

    // 0x141260308: sub rax, rcx
    rax = t153;

    // 0x14126030b: sub rax, rdx
    rax = t154;

    // 0x141260318: add rdi, rax
    rdi = t155;

    // 0x141260334: add rbx, rsi
    rbx = v7547;

    // 0x141260337: imul rbx, qword ptr [rbp - 0x10]
    rbx = v7549;

    // 0x141260351: mov r11, qword ptr [rbp - 0x80]
    r11 = v5924;

    // 0x141260355: imul rdi, r11
    rdi = v7533;

    // 0x141260359: sub rsi, r9
    rsi = v7561;

    // 0x141260369: imul r10, r11
    r10 = v7599;

    // 0x14126036d: or r11, qword ptr [rbp - 0x90]
    r11 = v7583;

    // 0x141260374: mov rax, r11
    rax = v7611;

    // 0x141260377: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5998;

    // 0x14126037e: or rax, r13
    rax = t156;

    // 0x141260381: mov r8, qword ptr [rbp - 0x40]
    r8 = v5496;

    // 0x141260385: or rax, r8
    rax = t157;

    // 0x141260388: or rax, qword ptr [rbp - 0x60]
    rax = t158;

    // 0x14126039a: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3100;

    // 0x1412603a1: imul r14, rdx
    r14 = t159;

    // 0x1412603a5: imul rax, rdx
    rax = t160;

    // 0x1412603b7: imul r12, rax
    r12 = t161;

    // 0x1412603bb: add r12, r14
    r12 = t162;

    // 0x1412603cc: imul r15, rdx
    r15 = t163;

    // 0x1412603d0: add r14, r15
    r14 = t164;

    // 0x1412603d3: imul rax, rcx
    rax = t165;

    // 0x1412603e1: add rcx, r14
    rcx = t166;

    // 0x1412603ee: imul r14, rdx
    r14 = t167;

    // 0x1412603f2: add rcx, rax
    rcx = t168;

    // 0x1412603f5: add r14, rax
    r14 = t169;

    // 0x1412603f8: mov r15, qword ptr [rbp - 0x18]
    r15 = v6356;

    // 0x1412603fc: imul rcx, r15
    rcx = v7716;

    // 0x141260400: add r12, rcx
    r12 = t170;

    // 0x141260403: sub r14, rcx
    r14 = t171;

    // 0x141260406: mov rax, qword ptr [rbp - 0x28]
    rax = v6385;

    // 0x14126040a: imul r14, rax
    r14 = t172;

    // 0x14126040e: add r14, r12
    r14 = t173;

    // 0x141260411: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x14126041f: or r11, rax
    r11 = t174;

    // 0x141260422: mov r14, rax
    r14 = v7754;

    // 0x141260425: mov r12, qword ptr [rbp - 0x30]
    r12 = v6727;

    // 0x141260429: or r11, r12
    r11 = t175;

    // 0x14126042c: or r11, qword ptr [rbp - 0x50]
    r11 = t176;

    // 0x141260430: mov rax, qword ptr [rbp - 0x58]
    rax = v5290;

    // 0x141260434: or rax, r8
    rax = v7806;

    // 0x141260437: or rax, r11
    rax = t177;

    // 0x14126043a: mov rcx, rax
    rcx = v7815;

    // 0x141260447: imul rax, rcx
    rax = t178;

    // 0x141260455: add rcx, rax
    rcx = t179;

    // 0x141260458: imul rcx, qword ptr [rbp - 0x98]
    rcx = t180;

    // 0x141260467: mov r11, rdx
    r11 = v7768;

    // 0x14126046a: add rdi, qword ptr [rbp - 8]
    rdi = t181;

    // 0x141260478: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3139;

    // 0x14126047f: imul rax, rcx
    rax = t182;

    // 0x141260483: add rcx, rdi
    rcx = t183;

    // 0x141260486: sub rax, rdi
    rax = t184;

    // 0x141260489: neg rdi
    rdi = t185;

    // 0x14126048c: imul rdi, r12
    rdi = t186;

    // 0x141260490: add rcx, rdi
    rcx = t187;

    // 0x141260493: sub rax, rdi
    rax = t188;

    // 0x141260496: imul rax, r14
    rax = t189;

    // 0x14126049a: add rax, rcx
    rax = t190;

    // 0x1412604a4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5586;

    // 0x1412604ab: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6016;

    // 0x1412604b2: sub rdx, rcx
    rdx = t191;

    // 0x1412604bf: add rax, rdx
    rax = t192;

    // 0x1412604c2: imul rax, r13
    rax = t193;

    // 0x1412604c6: add rax, rcx
    rax = t194;

    // 0x1412604d3: sub rcx, rax
    rcx = t195;

    // 0x1412604d6: imul rcx, r15
    rcx = v7976;

    // 0x1412604da: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6443;

    // 0x1412604e1: sub rdx, rax
    rdx = t196;

    // 0x1412604e4: sub rdx, rcx
    rdx = t197;

    // 0x1412604e7: mov r8, rdx
    r8 = v7998;

    // 0x1412604f4: add rdx, r8
    rdx = t198;

    // 0x1412604f7: add rax, qword ptr [rbp - 0xb0]
    rax = t199;

    // 0x1412604fe: add rax, rcx
    rax = t200;

    // 0x14126050b: add rcx, rax
    rcx = t201;

    // 0x14126050e: imul rdx, r14
    rdx = t202;

    // 0x141260512: add rcx, rdx
    rcx = t203;

    // 0x14126053b: imul rcx, r13
    rcx = t204;

    // 0x14126053f: sub rsi, rcx
    rsi = t205;

    // 0x14126054c: add rdx, rsi
    rdx = t206;

    // 0x14126054f: imul rdx, r15
    rdx = v8105;

    // 0x141260553: sub rsi, rdx
    rsi = t207;

    // 0x141260560: add r8, rsi
    r8 = t208;

    // 0x141260563: imul r8, r14
    r8 = t209;

    // 0x141260567: add rax, qword ptr [rbp - 0xa8]
    rax = v3061;

    // 0x141260571: add rax, r9
    rax = v8147;

    // 0x141260577: add rax, rcx
    rax = t210;

    // 0x14126057a: add rax, rdx
    rax = t211;

    // 0x14126057d: add rax, r8
    rax = t212;

    // 0x14126058a: add rcx, rax
    rcx = t213;

    // 0x14126058d: add rcx, qword ptr [rbp - 0x38]
    rcx = t214;

    // 0x141260591: mov r12, r11
    r12 = v7855;

    // 0x14126059b: pop rbp
    rbp = v2057;

    // 0x141888bf0: mov rbp, rsp
    rbp = v8228;

    // 0x141888bfa: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141888c02: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8048;

    // 0x141888c14: xor rdx, rbx
    rdx = t215;

    // 0x141888c26: seta sil
    rsi = t216;

    // 0x141888c34: xor rax, rbx
    rax = t217;

    // 0x141888c37: sub rax, rdx
    rax = t218;

    // 0x141888c44: add rdi, rax
    rdi = t219;

    // 0x141888c47: imul rdi, rsi
    rdi = t220;

    // 0x141888c4b: mov r15, rsi
    r15 = v8280;

    // 0x141888c6e: seta sil
    rsi = t221;

    // 0x141888c7c: lea r13, [rdx + rdi]
    r13 = t222;

    // 0x141888c80: mov rax, rcx
    rax = v8350;

    // 0x141888c83: sub rax, r13
    rax = t223;

    // 0x141888c90: add r8, rax
    r8 = t224;

    // 0x141888c93: imul r8, rsi
    r8 = t225;

    // 0x141888c97: mov r14, rsi
    r14 = v8346;

    // 0x141888ca9: seta sil
    rsi = t226;

    // 0x141888cad: mov r11, rsi
    r11 = v8403;

    // 0x141888cb0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141888cbf: mov rsi, rax
    rsi = v8407;

    // 0x141888ccf: xor r9, rbx
    r9 = t227;

    // 0x141888cd2: add r9, rsi
    r9 = t228;

    // 0x141888cd5: sub r9, rdx
    r9 = t229;

    // 0x141888cd8: sub r9, rdi
    r9 = t230;

    // 0x141888cdb: sub r9, r8
    r9 = t231;

    // 0x141888ce8: add rdx, r9
    rdx = t232;

    // 0x141888ceb: add r13, r10
    r13 = t233;

    // 0x141888cf5: add r13, r8
    r13 = t234;

    // 0x141888cf8: imul rdx, r11
    rdx = t235;

    // 0x141888cfc: add r13, rdx
    r13 = t236;

    // 0x141888d0d: xor rdx, rbx
    rdx = t237;

    // 0x141888d1a: xor rdi, rbx
    rdi = t238;

    // 0x141888d1d: sub rdi, rdx
    rdi = t239;

    // 0x141888d2a: add r8, rdi
    r8 = t240;

    // 0x141888d2d: imul r8, r15
    r8 = t241;

    // 0x141888d31: lea r9, [rdx + r8]
    r9 = t242;

    // 0x141888d35: sub rcx, r9
    rcx = t243;

    // 0x141888d42: add rdi, rcx
    rdi = t244;

    // 0x141888d4f: xor rcx, rbx
    rcx = t245;

    // 0x141888d52: add rcx, rsi
    rcx = t246;

    // 0x141888d55: sub rcx, rdx
    rcx = t247;

    // 0x141888d58: sub rcx, r8
    rcx = t248;

    // 0x141888d5f: imul rdi, r14
    rdi = t249;

    // 0x141888d63: sub rcx, rdi
    rcx = t250;

    // 0x141888d70: add rdx, rcx
    rdx = t251;

    // 0x141888d73: imul rdx, r11
    rdx = t252;

    // 0x141888d77: add r9, r10
    r9 = t253;

    // 0x141888d7a: add r9, rdi
    r9 = t254;

    // 0x141888d7d: add r9, rdx
    r9 = t255;

    // 0x141888d8e: xor rcx, rbx
    rcx = t256;

    // 0x141888d9b: xor rdx, rbx
    rdx = t257;

    // 0x141888d9e: sub rdx, rcx
    rdx = t258;

    // 0x141888dab: add rsi, rdx
    rsi = t259;

    // 0x141888dae: imul rsi, r15
    rsi = t260;

    // 0x141888db6: add rsi, rcx
    rsi = t261;

    // 0x141888dc3: xor rcx, rbx
    rcx = t262;

    // 0x141888dc6: sub rcx, rsi
    rcx = t263;

    // 0x141888dc9: mov rdi, rsi
    rdi = v8747;

    // 0x141888dd6: xor rdx, rbx
    rdx = t264;

    // 0x141888dd9: sub rdx, rsi
    rdx = t265;

    // 0x141888ddc: add rdi, rax
    rdi = t266;

    // 0x141888de9: xor rsi, rbx
    rsi = t267;

    // 0x141888df6: add rax, rsi
    rax = t268;

    // 0x141888e03: add rsi, rax
    rsi = t269;

    // 0x141888e10: add rax, rcx
    rax = t270;

    // 0x141888e13: imul rax, r14
    rax = t271;

    // 0x141888e17: sub rdx, rax
    rdx = t272;

    // 0x141888e24: add rcx, rdx
    rcx = t273;

    // 0x141888e27: add rdi, rax
    rdi = t274;

    // 0x141888e2e: imul rcx, r11
    rcx = t275;

    // 0x141888e32: add rdi, rcx
    rdi = t276;

    // 0x141888e47: xor rcx, rbx
    rcx = t277;

    // 0x141888e58: xor rax, rbx
    rax = t278;

    // 0x141888e5b: sub rax, rcx
    rax = t279;

    // 0x141888e68: add r14, rax
    r14 = t280;

    // 0x141888e6b: mov r12, qword ptr [r12 + 0xf0]
    r12 = v7460;

    // 0x141888e78: mov rdi, r12
    rdi = v8968;

    // 0x141888e7e: mov rax, r12
    rax = v8968;

    // 0x141888e8f: imul rsi, r11
    rsi = t281;

    // 0x141888e97: imul r14, r15
    r14 = t282;

    // 0x141888ea2: mov r10, rsi
    r10 = v9027;

    // 0x141888eb0: add r10, r11
    r10 = v9040;

    // 0x141888eba: mov rdx, rcx
    rdx = v9052;

    // 0x141888ec1: add rdx, r10
    rdx = v9044;

    // 0x141888f1f: add rax, rdi
    rax = v9168;

    // 0x141888f26: add rcx, rax
    rcx = v9176;

    // 0x141888f38: add rdi, rsi
    rdi = v9199;

    // 0x141888f3b: add rdi, rcx
    rdi = v9191;

    // 0x141888f3e: mov rax, rdx
    rax = v9121;

    // 0x141888f5a: mov r10, rsi
    r10 = v9278;

    // 0x141888fc4: mov r12, qword ptr [rbp - 0x18]
    r12 = v8252;

    // 0x141888fc8: lea edx, [r12 + 6]
    rdx = t283;

    // 0x141888fd1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8213;

    // 0x141888fd8: mov rdx, qword ptr [rcx]
    rdx = v7298;

    // 0x141888fdf: mov rdx, qword ptr [rcx + 8]
    rdx = v6782;

    // 0x141888fe7: mov rdx, qword ptr [rcx + 0x30]
    rdx = v6896;

    // 0x141888fef: mov edx, dword ptr [rcx + 0x50]
    rdx = t284;

    // 0x141888ff9: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v7100;

    // 0x141889007: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x141889012: mov rdx, qword ptr [rcx + 0x158]
    rdx = v7840;

    // 0x141889020: mov rcx, qword ptr [rcx + 0x170]
    rcx = v7921;

    // 0x141889038: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8512;

    // 0x141889060: add r14, qword ptr [rbp - 0x68]
    r14 = t285;

    // 0x141889064: mov rax, qword ptr [rbp - 0x98]
    rax = v8250;

    // 0x14188906b: add rax, r14
    rax = t286;

    // 0x14188906e: sub rcx, rax
    rcx = t287;

    // 0x14188907b: add rsi, rcx
    rsi = t288;

    // 0x141889088: xor rcx, r12
    rcx = t289;

    // 0x14188908b: sub rcx, r14
    rcx = t290;

    // 0x14188908e: imul rsi, qword ptr [rbp - 0x10]
    rsi = t291;

    // 0x141889093: sub rcx, rsi
    rcx = t292;

    // 0x1418890a0: add rdi, rcx
    rdi = t293;

    // 0x1418890a3: add rsi, rax
    rsi = t294;

    // 0x1418890b0: add rdx, rsi
    rdx = t295;

    // 0x1418890b3: imul rdi, qword ptr [rbp - 0x30]
    rdi = t296;

    // 0x1418890b8: add rdx, rdi
    rdx = t297;

    // 0x1418890c5: mov rsi, r15
    rsi = v9625;

    // 0x1418890c8: xor rsi, rax
    rsi = v9784;

    // 0x1418890cf: mov rcx, rsi
    rcx = v9795;

    // 0x1418890d6: mov r13, rsi
    r13 = v9795;

    // 0x1418890ed: mov r8, r15
    r8 = v9625;

    // 0x1418890f0: xor r8, rdi
    r8 = v9831;

    // 0x1418890f7: mov rcx, r8
    rcx = v9842;

    // 0x1418890fe: mov rsi, r8
    rsi = v9842;

    // 0x141889120: mov r8, r15
    r8 = v9625;

    // 0x141889123: xor r8, rdi
    r8 = v9893;

    // 0x14188912a: mov rcx, r8
    rcx = v9904;

    // 0x141889131: mov r9, r8
    r9 = v9904;

    // 0x141889169: mov r8, r15
    r8 = v9625;

    // 0x14188916c: xor r8, rsi
    r8 = v9970;

    // 0x141889173: mov rcx, r8
    rcx = v9981;

    // 0x14188917a: mov r9, r8
    r9 = v9981;

    // 0x1418891ae: mov r8, r15
    r8 = v9625;

    // 0x1418891b1: xor r8, rdi
    r8 = v10053;

    // 0x1418891b8: mov rcx, r8
    rcx = v10064;

    // 0x1418891bf: mov r9, r8
    r9 = v10064;

    // 0x1418891ec: mov rax, qword ptr [rbp - 0x40]
    rax = v8677;

    // 0x1418891f8: mov r10, rdi
    r10 = v10134;

    // 0x141889205: mov r9, rax
    r9 = v10132;

    // 0x141889208: xor r9, rdi
    r9 = v10138;

    // 0x14188920f: mov rcx, r9
    rcx = v10149;

    // 0x141889216: mov r8, r9
    r8 = v10149;

    // 0x14188921d: shr r8, cl
    r8 = v10164;

    // 0x141889223: mov rbx, r10
    rbx = v10178;

    // 0x14188923b: mov rdi, rax
    rdi = v10132;

    // 0x14188923e: xor rdi, rsi
    rdi = v10209;

    // 0x141889245: mov rcx, rdi
    rcx = v10220;

    // 0x14188924c: mov r9, rdi
    r9 = v10220;

    // 0x14188926a: mov rdi, rax
    rdi = v10132;

    // 0x14188926d: xor rdi, rsi
    rdi = v10267;

    // 0x141889274: mov rcx, rdi
    rcx = v10278;

    // 0x14188927b: mov r10, rdi
    r10 = v10278;

    // 0x1418892ad: mov r14, r12
    r14 = v9497;

    // 0x1418892b0: mov edi, r14d
    rdi = t298;

    // 0x1418892b3: mov r10, qword ptr [rbp - 0x20]
    r10 = v8313;

    // 0x1418892b7: and edi, r10d
    rdi = t299;

    // 0x1418892c8: sub r13, r11
    r13 = v10373;

    // 0x1418892cb: imul r13, rdi
    r13 = t300;

    // 0x1418892d9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9008;

    // 0x1418892dd: movzx ecx, byte ptr [rsi + rcx]
    rcx = t301;

    // 0x1418892fc: mov rdi, rax
    rdi = v10132;

    // 0x1418892ff: xor rdi, rsi
    rdi = v10414;

    // 0x141889306: mov rcx, rdi
    rcx = v10436;

    // 0x14188930d: mov r8, rdi
    r8 = v10436;

    // 0x141889314: shr r8, cl
    r8 = v10451;

    // 0x141889321: mov r12, qword ptr [rbp - 0x38]
    r12 = v8891;

    // 0x141889330: mov rsi, r10
    rsi = v10352;

    // 0x141889354: mov r8, rdx
    r8 = v10523;

    // 0x141889365: xor rax, rdx
    rax = v10543;

    // 0x14188936c: mov rcx, rax
    rcx = v10552;

    // 0x141889373: mov rdi, rax
    rdi = v10552;

    // 0x141889387: add r13, r11
    r13 = v10383;

    // 0x14188938a: sub rdi, r13
    rdi = t302;

    // 0x141889397: add rdx, rdi
    rdx = t303;

    // 0x14188939e: add rdx, r13
    rdx = v10599;

    // 0x1418893ab: mov r8, qword ptr [rbp - 0x88]
    r8 = v8968;

    // 0x1418893b2: mov rdi, r8
    rdi = v10639;

    // 0x1418893b5: xor rdi, rsi
    rdi = v10637;

    // 0x1418893bc: mov rcx, rdi
    rcx = v10650;

    // 0x1418893c3: mov rax, rdi
    rax = v10650;

    // 0x1418893d7: mov r10, r8
    r10 = v10639;

    // 0x1418893da: mov r11, r8
    r11 = v10639;

    // 0x1418893dd: xor r10, r9
    r10 = v10679;

    // 0x1418893e4: mov rcx, r10
    rcx = v10692;

    // 0x1418893eb: mov r8, r10
    r8 = v10692;

    // 0x14188941d: mov rsi, r11
    rsi = v10683;

    // 0x141889420: xor rsi, rax
    rsi = v10759;

    // 0x141889427: mov rcx, rsi
    rcx = v10770;

    // 0x14188942e: mov r9, rsi
    r9 = v10770;

    // 0x14188944f: mov eax, r14d
    rax = t304;

    // 0x141889452: mov r10, qword ptr [rbp - 0x10]
    r10 = v8384;

    // 0x141889456: and al, r10b
    rax = t305;

    // 0x141889463: sub rsi, rdx
    rsi = t306;

    // 0x141889466: movzx eax, al
    rax = t307;

    // 0x14188946d: imul rsi, rax
    rsi = t308;

    // 0x141889488: mov rdi, r11
    rdi = v10683;

    // 0x14188948b: xor rdi, rax
    rdi = v10887;

    // 0x141889492: mov rcx, rdi
    rcx = v10898;

    // 0x141889499: mov r9, rdi
    r9 = v10898;

    // 0x1418894c9: mov r10, rax
    r10 = v10979;

    // 0x1418894d6: mov r9, r11
    r9 = v10683;

    // 0x1418894d9: xor r9, rdi
    r9 = v10983;

    // 0x1418894e0: mov rcx, r9
    rcx = v10994;

    // 0x1418894e7: mov rax, r9
    rax = v10994;

    // 0x1418894f7: mov r11, r10
    r11 = v11025;

    // 0x141889508: sub rax, rdx
    rax = t309;

    // 0x14188950b: sub rax, rsi
    rax = t310;

    // 0x141889518: mov r10, r15
    r10 = v9625;

    // 0x14188951b: xor r10, rdi
    r10 = v11079;

    // 0x141889522: mov rcx, r10
    rcx = v11090;

    // 0x141889529: mov r8, r10
    r8 = v11090;

    // 0x14188953d: add r9, rax
    r9 = t311;

    // 0x141889551: mov rdi, r15
    rdi = v9625;

    // 0x141889554: xor rdi, rax
    rdi = v11140;

    // 0x14188955b: mov rcx, rdi
    rcx = v11151;

    // 0x141889562: mov r13, rdi
    r13 = v11151;

    // 0x14188958d: mov r8, r15
    r8 = v9625;

    // 0x141889590: xor r8, rax
    r8 = v11207;

    // 0x141889597: mov rcx, r8
    rcx = v11218;

    // 0x14188959e: mov r10, r8
    r10 = v11218;

    // 0x1418895c3: mov r12, qword ptr [rbp - 0x30]
    r12 = v8405;

    // 0x1418895c7: mov ebx, r12d
    rbx = t312;

    // 0x1418895ca: mov r11, qword ptr [rbp - 0x18]
    r11 = v8252;

    // 0x1418895ce: and bl, r11b
    rbx = t313;

    // 0x1418895d1: lea r10, [rsi + r9]
    r10 = v10863;

    // 0x1418895d5: add r10, rdx
    r10 = t314;

    // 0x1418895e2: sub rax, r10
    rax = t315;

    // 0x1418895e5: movzx r8d, bl
    r8 = t316;

    // 0x1418895ed: imul rax, r8
    rax = t317;

    // 0x1418895f4: sete bl
    rbx = t318;

    // 0x141889601: mov r8, r15
    r8 = v9625;

    // 0x141889604: xor r8, rdi
    r8 = v11340;

    // 0x14188960b: mov rcx, r8
    rcx = v11351;

    // 0x141889612: mov r14, r8
    r14 = v11351;

    // 0x14188961c: and bl, r12b
    rbx = t318;

    // 0x14188963c: mov r12, rdi
    r12 = v11422;

    // 0x141889649: mov r8, r15
    r8 = v9625;

    // 0x14188964c: xor r8, rdi
    r8 = v11426;

    // 0x141889653: mov rcx, r8
    rcx = v11437;

    // 0x14188965a: mov r14, r8
    r14 = v11437;

    // 0x141889674: sub r14, rdx
    r14 = t319;

    // 0x141889677: sub r14, rsi
    r14 = t320;

    // 0x14188967a: sub r14, r9
    r14 = v11501;

    // 0x14188967d: sub r14, rax
    r14 = t321;

    // 0x14188968a: add rdx, r14
    rdx = t322;

    // 0x14188968d: add r10, qword ptr [rbp - 0x48]
    r10 = t323;

    // 0x141889691: add r10, rax
    r10 = t324;

    // 0x14188969e: add rax, r10
    rax = t325;

    // 0x1418896a1: mov rdi, rax
    rdi = v11553;

    // 0x1418896ac: mov ecx, r11d
    rcx = t326;

    // 0x1418896af: xor cl, 0xf4
    rcx = t327;

    // 0x1418896b2: add cl, 0x49
    rcx = t328;

    // 0x1418896b5: mov rsi, r15
    rsi = v9625;

    // 0x1418896bf: xor r11b, 0x51
    r11 = t329;

    // 0x1418896c3: add r11b, 0xce
    r11 = t330;

    // 0x1418896c7: mov rax, r15
    rax = v9625;

    // 0x1418896ca: mov ecx, r11d
    rcx = t331;

    // 0x1418896d0: add rdi, rdx
    rdi = v11561;

    // 0x1418896d7: sub rax, rsi
    rax = v11629;

    // 0x1418896da: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10523;

    // 0x1418896de: or rcx, qword ptr [rbp - 0x40]
    rcx = v10355;

    // 0x1418896ed: add rax, rsi
    rax = v11598;

    // 0x1418896f0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9278;

    // 0x1418896f8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9121;

    // 0x1418896fc: sub rdx, rax
    rdx = v11704;

    // 0x1418896ff: add rdx, rcx
    rdx = v11697;

    // 0x141889702: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10850;

    // 0x14188970a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9529;

    // 0x14188970e: sub rsi, rax
    rsi = v11728;

    // 0x141889711: sub rsi, rdx
    rsi = v11730;

    // 0x141889714: mov rcx, r15
    rcx = v9625;

    // 0x141889717: sub rcx, rax
    rcx = v11746;

    // 0x14188971a: sub rcx, rdx
    rcx = v11748;

    // 0x14188971d: add rdx, rax
    rdx = v11687;

    // 0x141889720: mov rax, rsi
    rax = v11738;

    // 0x141889723: mov r11, qword ptr [rbp - 0x28]
    r11 = v11025;

    // 0x14188972b: sub rcx, rax
    rcx = v11756;

    // 0x14188972e: add rdx, rax
    rdx = v11776;

    // 0x141889731: or r12, qword ptr [rbp - 0x10]
    r12 = v11314;

    // 0x14188973d: add rdx, rcx
    rdx = v11803;

    // 0x141889744: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9542;

    // 0x141889748: mov rax, rdx
    rax = v11837;

    // 0x14188974b: and rdx, 0xffffffffffffff00
    rdx = t332;

    // 0x141889752: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9582;

    // 0x141889756: sub rdx, rcx
    rdx = t333;

    // 0x141889759: add rdx, qword ptr [rbp - 0xb0]
    rdx = t334;

    // 0x141889760: sub rax, rcx
    rax = t335;

    // 0x141889763: or r11, rdi
    r11 = v11722;

    // 0x14188976a: imul rax, r11
    rax = t336;

    // 0x14188976e: add rcx, rax
    rcx = t337;

    // 0x141889771: sub rdx, rax
    rdx = t338;

    // 0x141889774: imul rdx, r12
    rdx = t339;

    // 0x141889778: add rdx, rcx
    rdx = t340;

    // 0x14188977f: mov r10, r15
    r10 = v9625;

    // 0x141889785: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9595;

    // 0x14188978c: or eax, r11d
    rax = t341;

    // 0x14188978f: lea edi, [r15 + r11]
    rdi = t342;

    // 0x141889796: mov r15d, edi
    r15 = t342;

    // 0x1418897a8: mov edx, edi
    rdx = t342;

    // 0x1418897aa: and edx, r14d
    rdx = t343;

    // 0x1418897b3: mov rax, r11
    rax = v11939;

    // 0x1418897b6: shr rax, 0x1d
    rax = t344;

    // 0x1418897ba: mov rbx, r10
    rbx = v11935;

    // 0x1418897c7: lea esi, [rbx + rax]
    rsi = t345;

    // 0x1418897ca: or ebx, eax
    rbx = t346;

    // 0x1418897d1: seta r12b
    r12 = t347;

    // 0x1418897db: seta r13b
    r13 = t348;

    // 0x1418897df: add esi, r12d
    rsi = t349;

    // 0x1418897e2: mov ecx, esi
    rcx = t349;

    // 0x1418897e4: and ecx, r14d
    rcx = t350;

    // 0x1418897e7: sub esi, ebx
    rsi = t351;

    // 0x1418897e9: sub esi, r13d
    rsi = t352;

    // 0x1418897ec: and r14d, esi
    r14 = t353;

    // 0x1418897ef: shl rsi, 0x1d
    rsi = t354;

    // 0x1418897f3: or r8, rsi
    r8 = v12116;

    // 0x1418897f6: mov rdx, r11
    rdx = v11939;

    // 0x1418897f9: shr rdx, 0x3a
    rdx = t355;

    // 0x1418897fd: mov rdi, r10
    rdi = v11935;

    // 0x141889806: or sil, dl
    rsi = t356;

    // 0x14188980c: seta r9b
    r9 = t357;

    // 0x141889810: add eax, r12d
    rax = t358;

    // 0x141889818: sete al
    rax = t359;

    // 0x14188981b: and r12b, al
    r12 = t360;

    // 0x14188981e: or r12b, r9b
    r12 = t361;

    // 0x141889824: seta al
    rax = t362;

    // 0x141889827: add ebx, r13d
    rbx = t363;

    // 0x14188982a: neg ebx
    rbx = t364;

    // 0x141889832: sete cl
    rcx = t365;

    // 0x141889835: add dil, dl
    rdi = t356;

    // 0x141889838: add dil, r12b
    rdi = t366;

    // 0x14188983b: and r13b, cl
    r13 = t367;

    // 0x14188983e: or r13b, al
    r13 = t368;

    // 0x141889841: add r13b, sil
    r13 = t369;

    // 0x141889844: sub dil, r13b
    rdi = t370;

    // 0x141889851: and r13, r8
    r13 = t371;

    // 0x141889854: movzx eax, dil
    rax = t372;

    // 0x141889858: shl rax, 0x3a
    rax = t373;

    // 0x14188985c: or r13, rax
    r13 = t374;

    // 0x141889865: mov edx, r11d
    rdx = t375;

    // 0x141889868: and edx, r14d
    rdx = t376;

    // 0x14188986b: mov ebx, dword ptr [rbp - 0x60]
    rbx = t342;

    // 0x14188986e: and ebx, r14d
    rbx = t377;

    // 0x141889874: mov rax, r11
    rax = v11939;

    // 0x141889877: shr rax, 0x1a
    rax = t378;

    // 0x14188987b: mov r12d, eax
    r12 = t379;

    // 0x14188987e: and r12d, r14d
    r12 = t380;

    // 0x141889881: mov rcx, r10
    rcx = v11935;

    // 0x141889888: lea esi, [rcx + rax]
    rsi = t381;

    // 0x14188988b: or eax, ecx
    rax = t382;

    // 0x141889891: mov edx, ebx
    rdx = t377;

    // 0x14188989c: seta bl
    rbx = t383;

    // 0x14188989f: add esi, edi
    rsi = t381;

    // 0x1418898a1: mov edx, esi
    rdx = t381;

    // 0x1418898a3: and edx, r14d
    rdx = t384;

    // 0x1418898a8: sub esi, ebx
    rsi = t385;

    // 0x1418898aa: and r14d, esi
    r14 = t386;

    // 0x1418898ad: shl rsi, 0x1a
    rsi = t387;

    // 0x1418898b1: or r15, rsi
    r15 = v12458;

    // 0x1418898b4: shr r11, 0x34
    r11 = t388;

    // 0x1418898bf: or r9d, r11d
    r9 = t389;

    // 0x1418898e4: seta cl
    rcx = t390;

    // 0x1418898e7: add eax, ebx
    rax = t391;

    // 0x1418898e9: neg eax
    rax = t392;

    // 0x1418898f2: sete dl
    rdx = t393;

    // 0x1418898f5: and edx, ebx
    rdx = t394;

    // 0x1418898f7: or edx, ecx
    rdx = t395;

    // 0x1418898f9: add edx, r9d
    rdx = t396;

    // 0x1418898fc: add r10d, r11d
    r10 = t397;

    // 0x1418898ff: add r10d, esi
    r10 = t397;

    // 0x141889902: sub r10d, edx
    r10 = t398;

    // 0x14188990f: and r15, rax
    r15 = t399;

    // 0x141889912: shl r10, 0x34
    r10 = t400;

    // 0x141889916: or r15, r10
    r15 = t401;

    // 0x141889919: sub r15, r13
    r15 = t402;

    // 0x14188991c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11665;

    // 0x141889923: imul r15, rdx
    r15 = t403;

    // 0x141889927: add r15, r13
    r15 = t404;

    // 0x14188992a: mov rax, qword ptr [rbp - 0xd8]
    rax = v9569;

    // 0x141889931: sub rax, r15
    rax = t405;

    // 0x141889934: imul rax, qword ptr [rbp - 0x50]
    rax = t406;

    // 0x141889939: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9556;

    // 0x141889940: sub r8, r15
    r8 = t407;

    // 0x141889943: add r15, rax
    r15 = t408;

    // 0x141889946: sub r8, rax
    r8 = t409;

    // 0x141889949: mov r9, qword ptr [rbp - 0x58]
    r9 = v11796;

    // 0x14188994d: imul r8, r9
    r8 = t410;

    // 0x141889951: add r8, r15
    r8 = t411;

    // 0x14188995e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8968;

    // 0x14188997b: mov rsi, rdx
    rsi = v12760;

    // 0x14188997e: add rcx, rax
    rcx = v12756;

    // 0x141889999: mov rsi, rdi
    rsi = v12754;

    // 0x1418899a0: add rsi, qword ptr [rbp - 0x70]
    rsi = v9661;

    // 0x1418899ab: add rsi, rdx
    rsi = v12794;

    // 0x1418899ae: add rax, rdx
    rax = v12782;

    // 0x1418899b1: mov r10, qword ptr [rbp - 0x20]
    r10 = v10850;

    // 0x1418899b5: imul rsi, r10
    rsi = t412;

    // 0x1418899b9: add rcx, rsi
    rcx = v12831;

    // 0x1418899bc: sub rax, rsi
    rax = t413;

    // 0x1418899bf: mov rdx, r9
    rdx = v12738;

    // 0x1418899c2: mov r14, r9
    r14 = v12738;

    // 0x1418899c5: mov r9, qword ptr [rbp - 0x28]
    r9 = v11025;

    // 0x1418899c9: or rdx, r9
    rdx = v12851;

    // 0x1418899cc: imul rax, rdx
    rax = t414;

    // 0x1418899d0: add rax, rcx
    rax = t415;

    // 0x1418899d3: mov bl, byte ptr [rbp - 0x48]
    rbx = t416;

    // 0x1418899d6: not bl
    rbx = t417;

    // 0x1418899d8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9608;

    // 0x1418899df: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10132;

    // 0x1418899e6: sub rsi, rdx
    rsi = t418;

    // 0x1418899e9: mov cl, byte ptr [rbp - 1]
    rcx = t419;

    // 0x1418899ec: or bl, cl
    rbx = t420;

    // 0x1418899ee: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10961;

    // 0x1418899fc: mov r12, qword ptr [rbp - 0x90]
    r12 = v8213;

    // 0x141889a03: mov r11, qword ptr [rbp - 0x18]
    r11 = v11636;

    // 0x141889a0b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11818;

    // 0x141889a14: mov rdi, qword ptr [rbp - 0x78]
    rdi = v11916;

    // 0x141889a2d: setne al
    rax = t421;

    // 0x141889a30: or al, cl
    rax = t422;

    // 0x141889a32: and al, bl
    rax = t423;

    // 0x141889a34: movzx eax, al
    rax = t424;

    // 0x141889a37: or rax, r14
    rax = t425;

    // 0x141889a3a: imul rax, rsi
    rax = t426;

    // 0x141889a3e: add rax, rdx
    rax = t427;

    // 0x141889a53: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10178;

    // 0x141889a73: add rcx, rdx
    rcx = v13037;

    // 0x141889a76: imul rcx, qword ptr [rbp - 0x40]
    rcx = t428;

    // 0x141889a7b: sub rdx, rcx
    rdx = t429;

    // 0x141889a88: add rsi, rdx
    rsi = t430;

    // 0x141889a90: sub rdx, rsi
    rdx = v13051;

    // 0x141889a9d: add rdi, rdx
    rdi = t431;

    // 0x141889aa0: imul rdi, r10
    rdi = t432;

    // 0x141889aa4: sub rdx, rdi
    rdx = t433;

    // 0x141889ab1: add r8, rdx
    r8 = t434;

    // 0x141889ab8: sub rdx, r8
    rdx = v13095;

    // 0x141889ac5: add r9, rdx
    r9 = t435;

    // 0x141889ac8: imul r9, qword ptr [rbp - 0x10]
    r9 = t436;

    // 0x141889acd: sub rdx, r9
    rdx = t437;

    // 0x141889ada: add r10, rdx
    r10 = t438;

    // 0x141889ae2: add rax, qword ptr [rbp - 0x98]
    rax = v8250;

    // 0x141889ae9: add rax, rcx
    rax = t439;

    // 0x141889aec: add rax, rsi
    rax = v13169;

    // 0x141889aef: add rax, rdi
    rax = t440;

    // 0x141889af2: add rax, r8
    rax = v13185;

    // 0x141889af5: add rax, r9
    rax = t441;

    // 0x141889af8: add rax, r10
    rax = v13201;

    // 0x141889b05: add rcx, rax
    rcx = t442;

    // 0x141889b08: add rcx, r11
    rcx = t443;

    // 0x141889b12: pop rbp
    rbp = v8223;

    // 0x1403c99ee: mov rsp, r12
    rsp = v12910;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12925;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12938;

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
    r9 = v12744;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12868;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7760;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7840;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13004;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13267;

    // 0x14014ff7b: mov rax, rcx
    rax = v13261;

    // 0x14014ff88: mov r10, rsi
    r10 = v13395;

    // 0x14014ff8b: imul r10, r8
    r10 = t444;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13403;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t445;

    // 0x14014ff96: mov rcx, r10
    rcx = v13403;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t446;

    // 0x14014ff9d: shr rbx, cl
    rbx = t447;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13317;

    // 0x14014ffa3: xor rbx, r10
    rbx = t448;

    // 0x14014ffa6: imul rbx, r8
    rbx = t449;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t450;

    // 0x14014ffb1: or rax, r9
    rax = v13291;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t451;

    // 0x14014ffc9: neg rcx
    rcx = t452;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t453;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t454;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t455;

    // 0x14014fff8: imul rdx, rbx
    rdx = t456;

    // 0x140150003: sub r9, rdx
    r9 = t457;

    // 0x140150006: mov rdx, rax
    rdx = v13459;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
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
    *(uint8_t*)0x7fff001fee77 = t465;
    *(uint8_t*)0x7fff001fee76 = t466;
    *(uint8_t*)0x7fff001fee75 = t467;
    *(uint8_t*)0x7fff001fee74 = t468;
    *(uint8_t*)0x7fff001fee73 = t469;
    *(uint8_t*)0x7fff001fee72 = t470;
    *(uint8_t*)0x7fff001fee71 = t471;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t472;
    *(uint8_t*)0x7fff001fee96 = t473;
    *(uint8_t*)0x7fff001fee95 = t474;
    *(uint8_t*)0x7fff001fee94 = t475;
    *(uint8_t*)0x7fff001fee93 = t476;
    *(uint8_t*)0x7fff001fee92 = t477;
    *(uint8_t*)0x7fff001fee91 = t478;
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
    *(uint8_t*)0x7fff001feecf = t479;
    *(uint8_t*)0x7fff001feece = t480;
    *(uint8_t*)0x7fff001feecd = t481;
    *(uint8_t*)0x7fff001feecc = t482;
    *(uint8_t*)0x7fff001feecb = t483;
    *(uint8_t*)0x7fff001feeca = t484;
    *(uint8_t*)0x7fff001feec9 = t485;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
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
    *(uint8_t*)0x7fff001fef2f = t493;
    *(uint8_t*)0x7fff001fef2e = t494;
    *(uint8_t*)0x7fff001fef2d = t495;
    *(uint8_t*)0x7fff001fef2c = t496;
    *(uint8_t*)0x7fff001fef2b = t497;
    *(uint8_t*)0x7fff001fef2a = t498;
    *(uint8_t*)0x7fff001fef29 = t499;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t500;
    *(uint8_t*)0x7fff001fef3e = t501;
    *(uint8_t*)0x7fff001fef3d = t502;
    *(uint8_t*)0x7fff001fef3c = t503;
    *(uint8_t*)0x7fff001fef3b = t504;
    *(uint8_t*)0x7fff001fef3a = t505;
    *(uint8_t*)0x7fff001fef39 = t506;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t507;
    *(uint8_t*)0x7fff001fef46 = t508;
    *(uint8_t*)0x7fff001fef45 = t509;
    *(uint8_t*)0x7fff001fef44 = t510;
    *(uint8_t*)0x7fff001fef43 = t511;
    *(uint8_t*)0x7fff001fef42 = t512;
    *(uint8_t*)0x7fff001fef41 = t513;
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
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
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
    *(uint8_t*)0x7fff001fef97 = t521;
    *(uint8_t*)0x7fff001fef96 = t522;
    *(uint8_t*)0x7fff001fef95 = t523;
    *(uint8_t*)0x7fff001fef94 = t524;
    *(uint8_t*)0x7fff001fef93 = t525;
    *(uint8_t*)0x7fff001fef92 = t526;
    *(uint8_t*)0x7fff001fef91 = t527;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t528;
    *(uint8_t*)0x7fff001fef9e = t529;
    *(uint8_t*)0x7fff001fef9d = t530;
    *(uint8_t*)0x7fff001fef9c = t531;
    *(uint8_t*)0x7fff001fef9b = t532;
    *(uint8_t*)0x7fff001fef9a = t533;
    *(uint8_t*)0x7fff001fef99 = t534;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t535;
    *(uint8_t*)0x7fff001fefb6 = t536;
    *(uint8_t*)0x7fff001fefb5 = t537;
    *(uint8_t*)0x7fff001fefb4 = t538;
    *(uint8_t*)0x7fff001fefb3 = t539;
    *(uint8_t*)0x7fff001fefb2 = t540;
    *(uint8_t*)0x7fff001fefb1 = t541;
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

    // 0x1403f7bc0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018106c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018107d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14125f49b: push rbp
    *(uint8_t*)0x7fff001fee37 = t514;
    *(uint8_t*)0x7fff001fee36 = t515;
    *(uint8_t*)0x7fff001fee35 = t516;
    *(uint8_t*)0x7fff001fee34 = t517;
    *(uint8_t*)0x7fff001fee33 = t518;
    *(uint8_t*)0x7fff001fee32 = t519;
    *(uint8_t*)0x7fff001fee31 = t520;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14125f4d0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t542;
    *(uint8_t*)0x7fff001fee26 = t543;
    *(uint8_t*)0x7fff001fee25 = t544;
    *(uint8_t*)0x7fff001fee24 = t545;
    *(uint8_t*)0x7fff001fee23 = t546;
    *(uint8_t*)0x7fff001fee22 = t547;
    *(uint8_t*)0x7fff001fee21 = t548;
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14125f4f1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8ed84a4c169458a9;

    // 0x14125f504: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x8ed84a4c169458aa;

    // 0x14125f50e: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v2879;

    // 0x14125f522: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xb67bce668d7a15b0;

    // 0x14125f52c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2909;

    // 0x14125f53d: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xb67bce668d7a15af;

    // 0x14125f544: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v2941;

    // 0x14125f554: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x14125f561: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t549;
    *(uint8_t*)0x7fff001fedd6 = t550;
    *(uint8_t*)0x7fff001fedd5 = t551;
    *(uint8_t*)0x7fff001fedd4 = t552;
    *(uint8_t*)0x7fff001fedd3 = t553;
    *(uint8_t*)0x7fff001fedd2 = t554;
    *(uint8_t*)0x7fff001fedd1 = t555;
    *(uint64_t*)0x7fff001fedd0 = v2980;

    // 0x14125f570: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t556;
    *(uint8_t*)0x7fff001fed26 = t557;
    *(uint8_t*)0x7fff001fed25 = t558;
    *(uint8_t*)0x7fff001fed24 = t559;
    *(uint8_t*)0x7fff001fed23 = t560;
    *(uint8_t*)0x7fff001fed22 = t561;
    *(uint8_t*)0x7fff001fed21 = t562;
    *(uint64_t*)0x7fff001fed20 = v3009;

    // 0x14125f57c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3022;

    // 0x14125f588: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t563;
    *(uint8_t*)0x7fff001fedfe = t564;
    *(uint8_t*)0x7fff001fedfd = t565;
    *(uint8_t*)0x7fff001fedfc = t566;
    *(uint8_t*)0x7fff001fedfb = t567;
    *(uint8_t*)0x7fff001fedfa = t568;
    *(uint8_t*)0x7fff001fedf9 = t569;
    *(uint64_t*)0x7fff001fedf8 = v3035;

    // 0x14125f594: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3048;

    // 0x14125f5a0: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3061;

    // 0x14125f5af: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t570;
    *(uint8_t*)0x7fff001fedce = t571;
    *(uint8_t*)0x7fff001fedcd = t572;
    *(uint8_t*)0x7fff001fedcc = t573;
    *(uint8_t*)0x7fff001fedcb = t574;
    *(uint8_t*)0x7fff001fedca = t575;
    *(uint8_t*)0x7fff001fedc9 = t576;
    *(uint64_t*)0x7fff001fedc8 = v3074;

    // 0x14125f5bb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3087;

    // 0x14125f5c7: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t577;
    *(uint8_t*)0x7fff001fed1e = t578;
    *(uint8_t*)0x7fff001fed1d = t579;
    *(uint8_t*)0x7fff001fed1c = t580;
    *(uint8_t*)0x7fff001fed1b = t581;
    *(uint8_t*)0x7fff001fed1a = t582;
    *(uint8_t*)0x7fff001fed19 = t583;
    *(uint64_t*)0x7fff001fed18 = v3100;

    // 0x14125f5d6: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t584;
    *(uint8_t*)0x7fff001fed2e = t585;
    *(uint8_t*)0x7fff001fed2d = t586;
    *(uint8_t*)0x7fff001fed2c = t587;
    *(uint8_t*)0x7fff001fed2b = t588;
    *(uint8_t*)0x7fff001fed2a = t589;
    *(uint8_t*)0x7fff001fed29 = t590;
    *(uint64_t*)0x7fff001fed28 = v3113;

    // 0x14125f5e5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t591;
    *(uint8_t*)0x7fff001fed9e = t592;
    *(uint8_t*)0x7fff001fed9d = t593;
    *(uint8_t*)0x7fff001fed9c = t594;
    *(uint8_t*)0x7fff001fed9b = t595;
    *(uint8_t*)0x7fff001fed9a = t596;
    *(uint8_t*)0x7fff001fed99 = t597;
    *(uint64_t*)0x7fff001fed98 = v3126;

    // 0x14125f5f4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t598;
    *(uint8_t*)0x7fff001fed96 = t599;
    *(uint8_t*)0x7fff001fed95 = t600;
    *(uint8_t*)0x7fff001fed94 = t601;
    *(uint8_t*)0x7fff001fed93 = t602;
    *(uint8_t*)0x7fff001fed92 = t603;
    *(uint8_t*)0x7fff001fed91 = t604;
    *(uint64_t*)0x7fff001fed90 = v3139;

    // 0x14125f605: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fed78 = v3087;

    // 0x14125f669: cmp r15, r9
    *(bytes<0>*)<sym> = 0xe2f529d0f444c24;

    // 0x14125f698: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3304;

    // 0x14125f6a9: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x24;

    // 0x14125f6c0: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f71d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t605;
    *(uint8_t*)0x7fff001fedde = t606;
    *(uint8_t*)0x7fff001feddd = t607;
    *(uint8_t*)0x7fff001feddc = t608;
    *(uint8_t*)0x7fff001feddb = t609;
    *(uint8_t*)0x7fff001fedda = t610;
    *(uint8_t*)0x7fff001fedd9 = t611;
    *(uint64_t*)0x7fff001fedd8 = v3506;

    // 0x14125f729: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3465;

    // 0x14125f740: cmp r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f748: cmp bl, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x14125f74e: mov ebx, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x14125f76c: lea r10d, [r9 + r8]
    *(bytes<0>*)<sym> = t612;

    // 0x14125f77b: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f787: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f7a9: mov dword ptr [rbp - 0x50], r14d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14125f817: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x14125f876: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3280;

    // 0x14125f881: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x7;
    *(uint8_t*)0x7fff001fed3e = 0x74;
    *(uint8_t*)0x7fff001fed3d = 0x32;
    *(uint8_t*)0x7fff001fed3c = 0x7d;
    *(uint8_t*)0x7fff001fed3b = 0xb2;
    *(uint8_t*)0x7fff001fed3a = 0xc1;
    *(uint8_t*)0x7fff001fed39 = 0x2f;
    *(uint64_t*)0x7fff001fed38 = v3990;

    // 0x14125f8a8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4038;

    // 0x14125f8b3: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4065;

    // 0x14125f8be: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x14125f8d3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4104;

    // 0x14125f8f8: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4150;

    // 0x14125f93a: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f942: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f96a: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f973: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f9b7: cmp qword ptr [rbp - 0x48], rax
    *(bytes<0>*)<sym> = v4104;

    // 0x14125f9be: cmp r12, rax
    *(bytes<0>*)<sym> = v4170;

    // 0x14125f9cd: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f9e3: mov word ptr [rdi + r8], bx
    *(uint16_t*)0x7fff001fed78 = 0x0;

    // 0x14125f9ef: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125fa48: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4620;

    // 0x14125fa88: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4732;

    // 0x14125fbb7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd221fb4b5d30402f;

    // 0x14125fbf4: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5147;

    // 0x14125fc38: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5235;

    // 0x14125fc62: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5290;

    // 0x14125fcab: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5379;

    // 0x14125fcc2: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5307;

    // 0x14125fcfa: cmp r10, rax
    *(bytes<0>*)<sym> = 0xff0229e9cde5581e;

    // 0x14125fd00: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5496;

    // 0x14125fd15: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5515;

    // 0x14125fd48: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v5586;

    // 0x14125fe6a: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5924;

    // 0x14125fea1: and r14d, r11d
    *(bytes<0>*)<sym> = t613;

    // 0x14125feae: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t614;
    *(uint8_t*)0x7fff001fed66 = t615;
    *(uint8_t*)0x7fff001fed65 = t616;
    *(uint8_t*)0x7fff001fed64 = t617;
    *(uint8_t*)0x7fff001fed63 = t618;
    *(uint8_t*)0x7fff001fed62 = t619;
    *(uint8_t*)0x7fff001fed61 = t620;
    *(uint64_t*)0x7fff001fed60 = v6016;

    // 0x14125ffd4: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6356;

    // 0x14125ffe9: and r13d, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x14126001b: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t622;
    *(uint8_t*)0x7fff001fed6e = t623;
    *(uint8_t*)0x7fff001fed6d = t624;
    *(uint8_t*)0x7fff001fed6c = t625;
    *(uint8_t*)0x7fff001fed6b = t626;
    *(uint8_t*)0x7fff001fed6a = t627;
    *(uint8_t*)0x7fff001fed69 = t628;
    *(uint64_t*)0x7fff001fed68 = v6443;

    // 0x14126005c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t629;
    *(uint8_t*)0x7fff001fedfe = t630;
    *(uint8_t*)0x7fff001fedfd = t631;
    *(uint8_t*)0x7fff001fedfc = t632;
    *(uint8_t*)0x7fff001fedfb = t633;
    *(uint8_t*)0x7fff001fedfa = t634;
    *(uint8_t*)0x7fff001fedf9 = t635;
    *(uint64_t*)0x7fff001fedf8 = v6535;

    // 0x1412600db: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t636;
    *(uint8_t*)0x7fff001fed76 = t637;
    *(uint8_t*)0x7fff001fed75 = t638;
    *(uint8_t*)0x7fff001fed74 = t639;
    *(uint8_t*)0x7fff001fed73 = t640;
    *(uint8_t*)0x7fff001fed72 = t641;
    *(uint8_t*)0x7fff001fed71 = t642;
    *(uint64_t*)0x7fff001fed70 = v5998;

    // 0x1412600f0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t643;
    *(uint8_t*)0x7fff001fee06 = t644;
    *(uint8_t*)0x7fff001fee05 = t645;
    *(uint8_t*)0x7fff001fee04 = t646;
    *(uint8_t*)0x7fff001fee03 = t647;
    *(uint8_t*)0x7fff001fee02 = t648;
    *(uint8_t*)0x7fff001fee01 = t649;
    *(uint64_t*)0x7fff001fee00 = v6727;

    // 0x1412600fa: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t650;
    *(uint8_t*)0x7fff001fee0e = t651;
    *(uint8_t*)0x7fff001fee0d = t652;
    *(uint8_t*)0x7fff001fee0c = t653;
    *(uint8_t*)0x7fff001fee0b = t654;
    *(uint8_t*)0x7fff001fee0a = t655;
    *(uint8_t*)0x7fff001fee09 = t656;
    *(uint64_t*)0x7fff001fee08 = v6385;

    // 0x14126011e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6807;

    // 0x14126018f: or eax, r12d
    *(bytes<0>*)<sym> = t657;

    // 0x141260192: cmp r10, r15
    *(bytes<0>*)<sym> = v6940;

    // 0x141260195: adc ecx, r12d
    *(bytes<0>*)<sym> = t658;

    // 0x14126019b: cmp r10, r9
    *(bytes<0>*)<sym> = v6940;

    // 0x14126019e: sbb ecx, eax
    *(bytes<0>*)<sym> = t659;

    // 0x1412601eb: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7110;

    // 0x14126022d: cmp eax, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141260233: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x7;

    // 0x141260253: mov qword ptr [r14 + rbx], r13
    *(uint64_t*)0x7fff001fed78 = v7243;

    // 0x14126026c: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141260279: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t660;
    *(uint8_t*)0x7fff001fee46 = t661;
    *(uint8_t*)0x7fff001fee45 = t662;
    *(uint8_t*)0x7fff001fee44 = t663;
    *(uint8_t*)0x7fff001fee43 = t664;
    *(uint8_t*)0x7fff001fee42 = t665;
    *(uint8_t*)0x7fff001fee41 = t666;
    *(uint64_t*)0x7fff001fee40 = v7298;

    // 0x14126027c: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t667;
    *(uint8_t*)0x7fff001fee4e = t668;
    *(uint8_t*)0x7fff001fee4d = t669;
    *(uint8_t*)0x7fff001fee4c = t670;
    *(uint8_t*)0x7fff001fee4b = t671;
    *(uint8_t*)0x7fff001fee4a = t672;
    *(uint8_t*)0x7fff001fee49 = t673;
    *(uint64_t*)0x7fff001fee48 = v6782;

    // 0x141260280: mov qword ptr [rax + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t674;
    *(uint8_t*)0x7fff001fee76 = t675;
    *(uint8_t*)0x7fff001fee75 = t676;
    *(uint8_t*)0x7fff001fee74 = t677;
    *(uint8_t*)0x7fff001fee73 = t678;
    *(uint8_t*)0x7fff001fee72 = t679;
    *(uint8_t*)0x7fff001fee71 = t680;
    *(uint64_t*)0x7fff001fee70 = v6896;

    // 0x141260287: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t681;
    *(uint8_t*)0x7fff001fef2e = t682;
    *(uint8_t*)0x7fff001fef2d = t683;
    *(uint8_t*)0x7fff001fef2c = t684;
    *(uint8_t*)0x7fff001fef2b = t685;
    *(uint8_t*)0x7fff001fef2a = t686;
    *(uint8_t*)0x7fff001fef29 = t687;
    *(uint64_t*)0x7fff001fef28 = v7100;

    // 0x1412602dc: mov qword ptr [rdx + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7460;

    // 0x1412602f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t688;
    *(uint8_t*)0x7fff001fee2e = t689;
    *(uint8_t*)0x7fff001fee2d = t690;
    *(uint8_t*)0x7fff001fee2c = t691;
    *(uint8_t*)0x7fff001fee2b = t692;
    *(uint8_t*)0x7fff001fee2a = t693;
    *(uint8_t*)0x7fff001fee29 = t694;
    *(uint64_t*)0x7fff001fee28 = v7491;

    // 0x141260418: mov qword ptr [rdx + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t695;
    *(uint8_t*)0x7fff001fef3e = t696;
    *(uint8_t*)0x7fff001fef3d = t697;
    *(uint8_t*)0x7fff001fef3c = t698;
    *(uint8_t*)0x7fff001fef3b = t699;
    *(uint8_t*)0x7fff001fef3a = t700;
    *(uint8_t*)0x7fff001fef39 = t701;
    *(uint64_t*)0x7fff001fef38 = v7760;

    // 0x141260460: mov qword ptr [rdx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t702;
    *(uint8_t*)0x7fff001fef9e = t703;
    *(uint8_t*)0x7fff001fef9d = t704;
    *(uint8_t*)0x7fff001fef9c = t705;
    *(uint8_t*)0x7fff001fef9b = t706;
    *(uint8_t*)0x7fff001fef9a = t707;
    *(uint8_t*)0x7fff001fef99 = t708;
    *(uint64_t*)0x7fff001fef98 = v7840;

    // 0x14126049d: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t709;
    *(uint8_t*)0x7fff001fefb6 = t710;
    *(uint8_t*)0x7fff001fefb5 = t711;
    *(uint8_t*)0x7fff001fefb4 = t712;
    *(uint8_t*)0x7fff001fefb3 = t713;
    *(uint8_t*)0x7fff001fefb2 = t714;
    *(uint8_t*)0x7fff001fefb1 = t715;
    *(uint64_t*)0x7fff001fefb0 = v7921;

    // 0x141260515: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t716;
    *(uint8_t*)0x7fff001fefde = t717;
    *(uint8_t*)0x7fff001fefdd = t718;
    *(uint8_t*)0x7fff001fefdc = t719;
    *(uint8_t*)0x7fff001fefdb = t720;
    *(uint8_t*)0x7fff001fefda = t721;
    *(uint8_t*)0x7fff001fefd9 = t722;
    *(uint64_t*)0x7fff001fefd8 = v8048;

    // 0x141888bef: push rbp
    *(uint8_t*)0x7fff001fee37 = t723;
    *(uint8_t*)0x7fff001fee36 = t724;
    *(uint8_t*)0x7fff001fee35 = t725;
    *(uint8_t*)0x7fff001fee34 = t726;
    *(uint8_t*)0x7fff001fee33 = t727;
    *(uint8_t*)0x7fff001fee32 = t728;
    *(uint8_t*)0x7fff001fee31 = t729;
    *(uint64_t*)0x7fff001fee30 = v8223;

    // 0x141888c23: cmp rbx, rax
    *(bytes<0>*)<sym> = t730;

    // 0x141888c58: cmp rbx, rax
    *(bytes<0>*)<sym> = t731;

    // 0x141888c5b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t732;
    *(uint8_t*)0x7fff001fee2f = t732;

    // 0x141888c6b: cmp rbx, rax
    *(bytes<0>*)<sym> = t733;

    // 0x141888ca6: cmp rbx, rax
    *(bytes<0>*)<sym> = t734;

    // 0x141888cb8: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v8213;

    // 0x141888cee: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v8250;

    // 0x141888cff: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t735;
    *(uint8_t*)0x7fff001fedc6 = t736;
    *(uint8_t*)0x7fff001fedc5 = t737;
    *(uint8_t*)0x7fff001fedc4 = t738;
    *(uint8_t*)0x7fff001fedc3 = t739;
    *(uint8_t*)0x7fff001fedc2 = t740;
    *(uint8_t*)0x7fff001fedc1 = t741;
    *(uint64_t*)0x7fff001fedc0 = v8512;

    // 0x141888d5b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v8384;

    // 0x141888d80: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t742;
    *(uint8_t*)0x7fff001fedf6 = t743;
    *(uint8_t*)0x7fff001fedf5 = t744;
    *(uint8_t*)0x7fff001fedf4 = t745;
    *(uint8_t*)0x7fff001fedf3 = t746;
    *(uint8_t*)0x7fff001fedf2 = t747;
    *(uint8_t*)0x7fff001fedf1 = t748;
    *(uint64_t*)0x7fff001fedf0 = v8677;

    // 0x141888db2: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v8313;

    // 0x141888e2a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v8405;

    // 0x141888e35: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t749;
    *(uint8_t*)0x7fff001fedfe = t750;
    *(uint8_t*)0x7fff001fedfd = t751;
    *(uint8_t*)0x7fff001fedfc = t752;
    *(uint8_t*)0x7fff001fedfb = t753;
    *(uint8_t*)0x7fff001fedfa = t754;
    *(uint8_t*)0x7fff001fedf9 = t755;
    *(uint64_t*)0x7fff001fedf8 = v8891;

    // 0x141888e43: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t756;
    *(uint8_t*)0x7fff001fee1e = t757;
    *(uint8_t*)0x7fff001fee1d = t758;
    *(uint8_t*)0x7fff001fee1c = t759;
    *(uint8_t*)0x7fff001fee1b = t760;
    *(uint8_t*)0x7fff001fee1a = t761;
    *(uint8_t*)0x7fff001fee19 = t762;
    *(uint64_t*)0x7fff001fee18 = v8252;

    // 0x141888e4a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t763;
    *(uint8_t*)0x7fff001fedce = t764;
    *(uint8_t*)0x7fff001fedcd = t765;
    *(uint8_t*)0x7fff001fedcc = t766;
    *(uint8_t*)0x7fff001fedcb = t767;
    *(uint8_t*)0x7fff001fedca = t768;
    *(uint8_t*)0x7fff001fedc9 = t769;
    *(uint64_t*)0x7fff001fedc8 = v8923;

    // 0x141888e81: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8968;

    // 0x141888e93: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t770;
    *(uint8_t*)0x7fff001fee0e = t771;
    *(uint8_t*)0x7fff001fee0d = t772;
    *(uint8_t*)0x7fff001fee0c = t773;
    *(uint8_t*)0x7fff001fee0b = t774;
    *(uint8_t*)0x7fff001fee0a = t775;
    *(uint8_t*)0x7fff001fee09 = t776;
    *(uint64_t*)0x7fff001fee08 = v9008;

    // 0x141888f0a: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888f47: cmp r11, r10
    *(bytes<0>*)<sym> = v9040;

    // 0x141888f4e: cmp rdx, r10
    *(bytes<0>*)<sym> = v9121;

    // 0x141888f51: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v9121;

    // 0x141888f78: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x22816fbd;

    // 0x141888f92: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9278;

    // 0x141888fad: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888fb9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888fc8: lea edx, [r12 + 6]
    *(bytes<0>*)<sym> = t777;

    // 0x141888fcf: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x10447195;

    // 0x141888fdb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t778;
    *(uint8_t*)0x7fff001fedee = t779;
    *(uint8_t*)0x7fff001feded = t780;
    *(uint8_t*)0x7fff001fedec = t781;
    *(uint8_t*)0x7fff001fedeb = t782;
    *(uint8_t*)0x7fff001fedea = t783;
    *(uint8_t*)0x7fff001fede9 = t784;
    *(uint64_t*)0x7fff001fede8 = v9516;

    // 0x141888fe3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t785;
    *(uint8_t*)0x7fff001fede6 = t786;
    *(uint8_t*)0x7fff001fede5 = t787;
    *(uint8_t*)0x7fff001fede4 = t788;
    *(uint8_t*)0x7fff001fede3 = t789;
    *(uint8_t*)0x7fff001fede2 = t790;
    *(uint8_t*)0x7fff001fede1 = t791;
    *(uint64_t*)0x7fff001fede0 = v9529;

    // 0x141888feb: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t792;
    *(uint8_t*)0x7fff001fedbe = t793;
    *(uint8_t*)0x7fff001fedbd = t794;
    *(uint8_t*)0x7fff001fedbc = t795;
    *(uint8_t*)0x7fff001fedbb = t796;
    *(uint8_t*)0x7fff001fedba = t797;
    *(uint8_t*)0x7fff001fedb9 = t798;
    *(uint64_t*)0x7fff001fedb8 = v9542;

    // 0x141888fef: mov edx, dword ptr [rcx + 0x50]
    *(bytes<0>*)<sym> = t799;

    // 0x141888ff2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t800;
    *(uint8_t*)0x7fff001fed56 = t801;
    *(uint8_t*)0x7fff001fed55 = t802;
    *(uint8_t*)0x7fff001fed54 = t803;
    *(uint8_t*)0x7fff001fed53 = t476;
    *(uint8_t*)0x7fff001fed52 = t477;
    *(uint8_t*)0x7fff001fed51 = t478;
    *(uint64_t*)0x7fff001fed50 = v9556;

    // 0x141889000: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t804;
    *(uint8_t*)0x7fff001fed5e = t805;
    *(uint8_t*)0x7fff001fed5d = t806;
    *(uint8_t*)0x7fff001fed5c = t807;
    *(uint8_t*)0x7fff001fed5b = t808;
    *(uint8_t*)0x7fff001fed5a = t809;
    *(uint8_t*)0x7fff001fed59 = t810;
    *(uint64_t*)0x7fff001fed58 = v9569;

    // 0x14188900e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t811;
    *(uint8_t*)0x7fff001fedd6 = t812;
    *(uint8_t*)0x7fff001fedd5 = t813;
    *(uint8_t*)0x7fff001fedd4 = t814;
    *(uint8_t*)0x7fff001fedd3 = t815;
    *(uint8_t*)0x7fff001fedd2 = t816;
    *(uint8_t*)0x7fff001fedd1 = t817;
    *(uint64_t*)0x7fff001fedd0 = v9582;

    // 0x141889019: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t818;
    *(uint8_t*)0x7fff001fed66 = t819;
    *(uint8_t*)0x7fff001fed65 = t820;
    *(uint8_t*)0x7fff001fed64 = t821;
    *(uint8_t*)0x7fff001fed63 = t822;
    *(uint8_t*)0x7fff001fed62 = t823;
    *(uint8_t*)0x7fff001fed61 = t824;
    *(uint64_t*)0x7fff001fed60 = v9595;

    // 0x141889027: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t825;
    *(uint8_t*)0x7fff001fed4e = t826;
    *(uint8_t*)0x7fff001fed4d = t827;
    *(uint8_t*)0x7fff001fed4c = t828;
    *(uint8_t*)0x7fff001fed4b = t829;
    *(uint8_t*)0x7fff001fed4a = t830;
    *(uint8_t*)0x7fff001fed49 = t831;
    *(uint64_t*)0x7fff001fed48 = v9608;

    // 0x14188905c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x54;
    *(uint8_t*)0x7fff001fedc6 = 0x11;
    *(uint8_t*)0x7fff001fedc5 = 0x1c;
    *(uint8_t*)0x7fff001fedc4 = 0x65;
    *(uint8_t*)0x7fff001fedc3 = 0x62;
    *(uint8_t*)0x7fff001fedc2 = 0x81;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v9661;

    // 0x1418891df: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x92284d800342119;

    // 0x141889226: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10178;

    // 0x1418892b0: mov edi, r14d
    *(bytes<0>*)<sym> = t832;

    // 0x1418892b7: and edi, r10d
    *(bytes<0>*)<sym> = t833;

    // 0x1418892ba: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t834;
    *(uint8_t*)0x7fff001fedf6 = t835;
    *(uint8_t*)0x7fff001fedf5 = t836;
    *(uint8_t*)0x7fff001fedf4 = t837;
    *(uint8_t*)0x7fff001fedf3 = t838;
    *(uint8_t*)0x7fff001fedf2 = t839;
    *(uint8_t*)0x7fff001fedf1 = t840;
    *(uint64_t*)0x7fff001fedf0 = v10355;

    // 0x1418892dd: movzx ecx, byte ptr [rsi + rcx]
    *(bytes<0>*)<sym> = t841;

    // 0x1418892e1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t842;
    *(uint8_t*)0x7fff001fed86 = t843;
    *(uint8_t*)0x7fff001fed85 = t844;
    *(uint8_t*)0x7fff001fed84 = t845;
    *(uint8_t*)0x7fff001fed83 = t846;
    *(uint8_t*)0x7fff001fed82 = t847;
    *(uint8_t*)0x7fff001fed81 = t848;
    *(uint64_t*)0x7fff001fed80 = v10399;

    // 0x1418892f5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10132;

    // 0x141889325: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = t849;
    *(uint8_t*)0x7fff001ff00e = t850;
    *(uint8_t*)0x7fff001ff00d = t851;
    *(uint8_t*)0x7fff001ff00c = t852;
    *(uint8_t*)0x7fff001ff00b = t853;
    *(uint8_t*)0x7fff001ff00a = t854;
    *(uint8_t*)0x7fff001ff009 = t855;
    *(uint64_t*)0x7fff001ff008 = v9776;

    // 0x141889343: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1c8e386c879e70ff;

    // 0x141889357: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10523;

    // 0x14188944f: mov eax, r14d
    *(bytes<0>*)<sym> = t832;

    // 0x141889466: movzx eax, al
    *(bytes<0>*)<sym> = t856;
    *(bytes<0>*)<sym> = t857;

    // 0x141889469: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t858;
    *(uint8_t*)0x7fff001fee16 = t859;
    *(uint8_t*)0x7fff001fee15 = t860;
    *(uint8_t*)0x7fff001fee14 = t861;
    *(uint8_t*)0x7fff001fee13 = t862;
    *(uint8_t*)0x7fff001fee12 = t863;
    *(uint8_t*)0x7fff001fee11 = t864;
    *(uint64_t*)0x7fff001fee10 = v10850;

    // 0x141889474: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5f;
    *(uint8_t*)0x7fff001fed76 = 0xdf;
    *(uint8_t*)0x7fff001fed75 = 0xb7;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0xbf;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v10867;

    // 0x1418894bf: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe0;
    *(uint8_t*)0x7fff001fed7e = 0x7;
    *(uint8_t*)0x7fff001fed7d = 0xe8;
    *(uint8_t*)0x7fff001fed7c = 0x9f;
    *(uint8_t*)0x7fff001fed7b = 0x90;
    *(uint8_t*)0x7fff001fed7a = 0x2f;
    *(uint8_t*)0x7fff001fed79 = 0x57;
    *(uint64_t*)0x7fff001fed78 = v10961;

    // 0x1418894fa: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11025;

    // 0x1418895c7: mov ebx, r12d
    *(bytes<0>*)<sym> = t865;

    // 0x1418895e5: movzx r8d, bl
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x1418895e9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t868;
    *(uint8_t*)0x7fff001fee26 = t869;
    *(uint8_t*)0x7fff001fee25 = t870;
    *(uint8_t*)0x7fff001fee24 = t871;
    *(uint8_t*)0x7fff001fee23 = t872;
    *(uint8_t*)0x7fff001fee22 = t873;
    *(uint8_t*)0x7fff001fee21 = t874;
    *(uint64_t*)0x7fff001fee20 = v11314;

    // 0x141889635: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdfc6ec3e3fdfcfdd;

    // 0x1418896a8: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11468;

    // 0x1418896ac: mov ecx, r11d
    *(bytes<0>*)<sym> = t875;

    // 0x1418896ca: mov ecx, r11d
    *(bytes<0>*)<sym> = t876;

    // 0x1418896d3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t877;
    *(uint8_t*)0x7fff001fee1e = t878;
    *(uint8_t*)0x7fff001fee1d = t879;
    *(uint8_t*)0x7fff001fee1c = t880;
    *(uint8_t*)0x7fff001fee1b = t881;
    *(uint8_t*)0x7fff001fee1a = t882;
    *(uint8_t*)0x7fff001fee19 = t883;
    *(uint64_t*)0x7fff001fee18 = v11636;

    // 0x1418896e2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t884;
    *(uint8_t*)0x7fff001fed8e = t885;
    *(uint8_t*)0x7fff001fed8d = t886;
    *(uint8_t*)0x7fff001fed8c = t887;
    *(uint8_t*)0x7fff001fed8b = t838;
    *(uint8_t*)0x7fff001fed8a = t839;
    *(uint8_t*)0x7fff001fed89 = t840;
    *(uint64_t*)0x7fff001fed88 = v11665;

    // 0x141889739: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t888;
    *(uint8_t*)0x7fff001fedde = t889;
    *(uint8_t*)0x7fff001feddd = t890;
    *(uint8_t*)0x7fff001feddc = t891;
    *(uint8_t*)0x7fff001feddb = t872;
    *(uint8_t*)0x7fff001fedda = t873;
    *(uint8_t*)0x7fff001fedd9 = t874;
    *(uint64_t*)0x7fff001fedd8 = v11796;

    // 0x141889740: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11818;

    // 0x141889766: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t892;
    *(uint8_t*)0x7fff001fede6 = t893;
    *(uint8_t*)0x7fff001fede5 = t894;
    *(uint8_t*)0x7fff001fede4 = t895;
    *(uint8_t*)0x7fff001fede3 = t862;
    *(uint8_t*)0x7fff001fede2 = t863;
    *(uint8_t*)0x7fff001fede1 = t864;
    *(uint64_t*)0x7fff001fede0 = v11874;

    // 0x14188977b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t896;
    *(uint8_t*)0x7fff001fedbe = t897;
    *(uint8_t*)0x7fff001fedbd = t898;
    *(uint8_t*)0x7fff001fedbc = t899;
    *(uint8_t*)0x7fff001fedbb = t900;
    *(uint8_t*)0x7fff001fedba = t901;
    *(uint8_t*)0x7fff001fedb9 = t902;
    *(uint64_t*)0x7fff001fedb8 = v11916;

    // 0x14188978c: or eax, r11d
    *(bytes<0>*)<sym> = t903;

    // 0x14188978f: lea edi, [r15 + r11]
    *(bytes<0>*)<sym> = t903;

    // 0x141889793: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = t904;
    *(uint8_t*)0x7fff001fedd2 = t905;
    *(uint8_t*)0x7fff001fedd1 = t906;
    *(uint32_t*)0x7fff001fedd0 = v11949;

    // 0x1418897aa: and edx, r14d
    *(bytes<0>*)<sym> = t907;

    // 0x1418897c7: lea esi, [rbx + rax]
    *(bytes<0>*)<sym> = t908;

    // 0x1418897ca: or ebx, eax
    *(bytes<0>*)<sym> = t908;

    // 0x1418897cf: cmp ecx, edx
    *(bytes<0>*)<sym> = t909;

    // 0x1418897d8: cmp r8d, edx
    *(bytes<0>*)<sym> = t909;

    // 0x1418897df: add esi, r12d
    *(bytes<0>*)<sym> = t910;

    // 0x1418897e4: and ecx, r14d
    *(bytes<0>*)<sym> = t911;

    // 0x1418897e7: sub esi, ebx
    *(bytes<0>*)<sym> = t912;

    // 0x1418897e9: sub esi, r13d
    *(bytes<0>*)<sym> = t913;

    // 0x1418897ec: and r14d, esi
    *(bytes<0>*)<sym> = t914;

    // 0x141889809: cmp r9d, ecx
    *(bytes<0>*)<sym> = t915;

    // 0x141889810: add eax, r12d
    *(bytes<0>*)<sym> = t916;

    // 0x141889813: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t917;

    // 0x141889821: cmp r14d, ecx
    *(bytes<0>*)<sym> = t918;

    // 0x141889827: add ebx, r13d
    *(bytes<0>*)<sym> = t919;

    // 0x14188982a: neg ebx
    *(bytes<0>*)<sym> = t920;

    // 0x14188982c: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t921;

    // 0x141889854: movzx eax, dil
    *(bytes<0>*)<sym> = t922;
    *(bytes<0>*)<sym> = t923;

    // 0x141889865: mov edx, r11d
    *(bytes<0>*)<sym> = t903;

    // 0x141889868: and edx, r14d
    *(bytes<0>*)<sym> = t924;

    // 0x14188986e: and ebx, r14d
    *(bytes<0>*)<sym> = t925;

    // 0x14188987b: mov r12d, eax
    *(bytes<0>*)<sym> = t926;

    // 0x14188987e: and r12d, r14d
    *(bytes<0>*)<sym> = t927;

    // 0x141889888: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t926;

    // 0x14188988b: or eax, ecx
    *(bytes<0>*)<sym> = t926;

    // 0x14188988f: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141889899: cmp r15d, edx
    *(bytes<0>*)<sym> = t928;

    // 0x1418898a3: and edx, r14d
    *(bytes<0>*)<sym> = t929;

    // 0x1418898a8: sub esi, ebx
    *(bytes<0>*)<sym> = t930;

    // 0x1418898aa: and r14d, esi
    *(bytes<0>*)<sym> = t931;

    // 0x1418898bf: or r9d, r11d
    *(bytes<0>*)<sym> = t932;

    // 0x1418898c5: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418898d0: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418898e1: cmp r14d, edx
    *(bytes<0>*)<sym> = t933;

    // 0x1418898e7: add eax, ebx
    *(bytes<0>*)<sym> = t934;

    // 0x1418898e9: neg eax
    *(bytes<0>*)<sym> = t935;

    // 0x1418898ed: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t936;

    // 0x1418898f5: and edx, ebx
    *(bytes<0>*)<sym> = t937;

    // 0x1418898f7: or edx, ecx
    *(bytes<0>*)<sym> = t938;

    // 0x1418898f9: add edx, r9d
    *(bytes<0>*)<sym> = t939;

    // 0x1418898fc: add r10d, r11d
    *(bytes<0>*)<sym> = t932;

    // 0x141889902: sub r10d, edx
    *(bytes<0>*)<sym> = t940;

    // 0x141889a07: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t941;
    *(uint8_t*)0x7fff001fee46 = t942;
    *(uint8_t*)0x7fff001fee45 = t943;
    *(uint8_t*)0x7fff001fee44 = t944;
    *(uint8_t*)0x7fff001fee43 = t945;
    *(uint8_t*)0x7fff001fee42 = t946;
    *(uint8_t*)0x7fff001fee41 = t947;
    *(uint64_t*)0x7fff001fee40 = v12912;

    // 0x141889a0f: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12925;

    // 0x141889a18: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t948;
    *(uint8_t*)0x7fff001fee76 = t949;
    *(uint8_t*)0x7fff001fee75 = t950;
    *(uint8_t*)0x7fff001fee74 = t951;
    *(uint8_t*)0x7fff001fee73 = t952;
    *(uint8_t*)0x7fff001fee72 = t953;
    *(uint8_t*)0x7fff001fee71 = t954;
    *(uint64_t*)0x7fff001fee70 = v12938;

    // 0x141889a1d: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t955;
    *(uint8_t*)0x7fff001fef2e = t956;
    *(uint8_t*)0x7fff001fef2d = t957;
    *(uint8_t*)0x7fff001fef2c = t958;
    *(uint8_t*)0x7fff001fef2b = t959;
    *(uint8_t*)0x7fff001fef2a = t960;
    *(uint8_t*)0x7fff001fef29 = t961;
    *(uint64_t*)0x7fff001fef28 = v12744;

    // 0x141889a25: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t962;
    *(uint8_t*)0x7fff001fef36 = t963;
    *(uint8_t*)0x7fff001fef35 = t964;
    *(uint8_t*)0x7fff001fef34 = t965;
    *(uint8_t*)0x7fff001fef33 = t966;
    *(uint8_t*)0x7fff001fef32 = t967;
    *(uint8_t*)0x7fff001fef31 = t968;
    *(uint64_t*)0x7fff001fef30 = v12868;

    // 0x141889a34: movzx eax, al
    *(bytes<0>*)<sym> = t969;
    *(bytes<0>*)<sym> = t970;

    // 0x141889a41: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t971;
    *(uint8_t*)0x7fff001fefb6 = t972;
    *(uint8_t*)0x7fff001fefb5 = t973;
    *(uint8_t*)0x7fff001fefb4 = t974;
    *(uint8_t*)0x7fff001fefb3 = t975;
    *(uint8_t*)0x7fff001fefb2 = t976;
    *(uint8_t*)0x7fff001fefb1 = t977;
    *(uint64_t*)0x7fff001fefb0 = v13004;

    // 0x1403c99f1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x1403c99f6;

    // 0x1403c99fe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c9a02;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t978;
    *(uint8_t*)0x7fff001feff6 = t979;
    *(uint8_t*)0x7fff001feff5 = t980;
    *(uint8_t*)0x7fff001feff4 = t981;
    *(uint8_t*)0x7fff001feff3 = t982;
    *(uint8_t*)0x7fff001feff2 = t983;
    *(uint8_t*)0x7fff001feff1 = t984;
    *(uint64_t*)0x7fff001feff0 = v13273;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t985;
    *(uint8_t*)0x7fff001fefee = t986;
    *(uint8_t*)0x7fff001fefed = t987;
    *(uint8_t*)0x7fff001fefec = t988;
    *(uint8_t*)0x7fff001fefeb = t989;
    *(uint8_t*)0x7fff001fefea = t990;
    *(uint8_t*)0x7fff001fefe9 = t991;
    *(uint64_t*)0x7fff001fefe8 = v13281;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t992;
    *(uint8_t*)0x7fff001fefe6 = t993;
    *(uint8_t*)0x7fff001fefe5 = t994;
    *(uint8_t*)0x7fff001fefe4 = t995;
    *(uint8_t*)0x7fff001fefe3 = t996;
    *(uint8_t*)0x7fff001fefe2 = t997;
    *(uint8_t*)0x7fff001fefe1 = t998;
    *(uint64_t*)0x7fff001fefe0 = v13313;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t999;
    *(uint8_t*)0x7fff001fefde = t1000;
    *(uint8_t*)0x7fff001fefdd = t1001;
    *(uint8_t*)0x7fff001fefdc = t1002;
    *(uint8_t*)0x7fff001fefdb = t1003;
    *(uint8_t*)0x7fff001fefda = t1004;
    *(uint8_t*)0x7fff001fefd9 = t1005;
    *(uint64_t*)0x7fff001fefd8 = v13311;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;
```
