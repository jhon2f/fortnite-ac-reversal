# Devirtualized pseudocode — chain bdll_1803e6357

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6357` |
| seed | `0x2a4f3082433e8f5` |
| insns_emulated | `4000` |
| expected_insns | `2284` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2092 |
| raw mem_writes | 5577 |
| stmts after lifting | 4441 |
| constant-only writes before fold | 2137 |
| constant-only writes after fold  | 2137 |
| byte-stores coalesced | 231 |
| stmts killed by DCE | 1538 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xcee
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2792)
    t2 = (v2913 * v2794)
    t3 = (v2930 + v2926)
    t4 = (v2995 * v2794)
    t5 = (v3001 + v2997)
    t6 = (v3024 & v3022)
    t7 = (0x10 + v2792)
    t8 = (v3033 & v3022)
    t9 = (v3053 + v2940)
   t10 = (v3074 + v2982)
   t11 = (v3095 + v3003)
   t12 = (v3116 >> 0x22)
   t13 = zext<?>(v3133)
   t14 = (v3134 << 0x22)
   t15 = (v3195 | v3046)
   t16 = (v2835 - v3202)
   t17 = (v4012 - v3590)
   t18 = (v4027 + v4019)
   t19 = (v4060 - v4097)
   t20 = (v4191 + v4184)
   t21 = (v4199 - v4123)
   t22 = (v4207 - v4143)
   t23 = (v4223 + v4215)
   t24 = zext<?>(v4364)
   t25 = (v4713 & 0xffffffffffffff00)
   t26 = (v4722 | v4715)
   t27 = (v4759 | v4715)
   t28 = (v4768 * v4761)
   t29 = (v4806 + v4052)
   t30 = (v4894 + v4052)
   t31 = (v5019 - v5001)
   t32 = (v5021 + v5040)
   t33 = (v5040 - v5050)
   t34 = (v5065 - v5001)
   t35 = (v5105 * v4724)
   t36 = (v5111 + v5107)
   t37 = (v5107 - v5121)
   t38 = (v4804 + v5138)
   t39 = (v4890 + v5092)
   t40 = (v4892 + v4835)
   t41 = zext<?>(v5226)
   t42 = zext<?>(v5229)
   t43 = zext<?>(v5237)
   t44 = zext<?>(v5240)
   t45 = (v5248 >> 0x18)
   t46 = zext<?>(v5259)
   t47 = zext<?>(v5262)
   t48 = zext<?>(v5278)
   t49 = zext<?>(v5287)
   t50 = (v5279 << 0x18)
   t51 = (v5241 | v5295)
   t52 = (v5309 >> 0x30)
   t53 = concat(extract<63:16>(v5311), (extract<15:0>(v5311) + zext<?>(v5320)))
   t54 = (v5334 & v5302)
   t55 = zext<?>(v5344)
   t56 = (v5345 << 0x30)
   t57 = (v5336 + v5347)
   t58 = (v5380 + v5354)
   t59 = (v5764 - v5748)
   t60 = (v6456 ^ v6452)
   t61 = (v6458 * v6452)
   t62 = (v6469 >> 0x3c)
   t63 = (v6478 >> 0x20)
   t64 = (v6480 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
   t65 = (v6487 ^ v6465)
   t66 = (v6506 * v6452)
   t67 = (v6519 ^ v6517)
   t68 = (v6521 * v6517)
   t69 = (v6532 >> 0x3c)
   t70 = (v6541 >> 0x20)
   t71 = (v6543 >> (zext<64>(extract<7:0>(v6534)) & 0x3f))
   t72 = (v6550 ^ v6528)
   t73 = (v6557 * v6517)
   t74 = (v6513 ^ v6564)
   t75 = (v6613 ^ v6606)
   t76 = concat(0x0, ((v6620 == 1) ? 0x1 : 0x0))
   t77 = (v6641 ^ v6639)
   t78 = (v6643 * v6639)
   t79 = (v6654 >> 0x3c)
   t80 = (v6663 >> 0x20)
   t81 = (v6665 >> (zext<64>(extract<7:0>(v6656)) & 0x3f))
   t82 = (v6672 ^ v6650)
   t83 = (v6679 * v6639)
   t84 = (v6686 ^ v6564)
   t85 = (v6697 ^ v6690)
   t86 = concat(0x0, ((v6711 == 1) ? 0x1 : 0x0))
   t87 = (v6741 ^ v6739)
   t88 = (v6745 * v6739)
   t89 = (v6756 >> 0x3c)
   t90 = (v6765 >> 0x20)
   t91 = (v6767 >> (zext<64>(extract<7:0>(v6758)) & 0x3f))
   t92 = (v6774 ^ v6752)
   t93 = (v6781 * v6739)
   t94 = zext<?>(v6792)
   t95 = concat(extract<63:8>(v6793), (((v6620 == 1) ? 0x1 : 0x0) & ((v6711 == 1) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v6793), 0x0)
   t97 = (v6788 ^ v6564)
   t98 = (v6816 ^ v6809)
   t99 = concat(0x0, ((v6830 == 1) ? 0x1 : 0x0))
  t100 = (v6854 ^ v6852)
  t101 = (v6856 * v6852)
  t102 = (v6867 >> 0x3c)
  t103 = (v6876 >> 0x20)
  t104 = (v6878 >> (zext<64>(extract<7:0>(v6869)) & 0x3f))
  t105 = (v6885 ^ v6863)
  t106 = (v6892 * v6852)
  t107 = (v6899 ^ v6564)
  t108 = (v6903 - v6498)
  t109 = (v6941 ^ v6937)
  t110 = (v6943 * v6937)
  t111 = (v6954 >> 0x3c)
  t112 = (v6963 >> 0x20)
  t113 = (v6965 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
  t114 = (v6979 + v6929)
  t115 = (v6972 ^ v6950)
  t116 = (v6989 * v6937)
  t117 = (v7002 ^ v7000)
  t118 = (v7004 * v7000)
  t119 = (v7015 >> 0x3c)
  t120 = (v7024 >> 0x20)
  t121 = (v7026 >> (zext<64>(extract<7:0>(v7017)) & 0x3f))
  t122 = (v7033 ^ v7011)
  t123 = (v7040 * v7000)
  t124 = (v7047 ^ v6996)
  t125 = (v7058 ^ v7051)
  t126 = (v7069 ^ v7067)
  t127 = (v7071 * v7067)
  t128 = (v7082 >> 0x3c)
  t129 = (v7091 >> 0x20)
  t130 = (v7093 >> (zext<64>(extract<7:0>(v7084)) & 0x3f))
  t131 = (v7100 ^ v7078)
  t132 = (v7107 * v7067)
  t133 = (v7114 ^ v6996)
  t134 = (v7127 ^ v7125)
  t135 = (v7129 * v7125)
  t136 = (v7140 >> 0x3c)
  t137 = (v7149 >> 0x20)
  t138 = (v7151 >> (zext<64>(extract<7:0>(v7142)) & 0x3f))
  t139 = (v7165 ^ v7118)
  t140 = (v7167 | v7060)
  t141 = (v7158 ^ v7136)
  t142 = (v7181 * v7125)
  t143 = (v7188 ^ v6996)
  t144 = (v7199 ^ v7192)
  t145 = (v7201 | v7174)
  t146 = concat(0x0, ((v7294 == 1) ? 0x1 : 0x0))
  t147 = (v7300 ^ v7298)
  t148 = (v7302 * v7298)
  t149 = (v7313 >> 0x3c)
  t150 = (v7322 >> 0x20)
  t151 = (v7324 >> (zext<64>(extract<7:0>(v7315)) & 0x3f))
  t152 = (v7331 ^ v7309)
  t153 = (v7338 * v7298)
  t154 = (v7345 ^ v6996)
  t155 = (v7367 - v6498)
  t156 = (v7401 + v7393)
  t157 = (v7457 * v3590)
  t158 = (v7459 + v5084)
  t159 = (v7471 + v5021)
  t160 = (v7481 + v5001)
  t161 = (v7473 - v7493)
  t162 = (v7505 - v7493)
  t163 = (v7483 + v7493)
  t164 = (v7591 + v7583)
  t165 = (v7642 - v7644)
  t166 = (v7646 - v7635)
  t167 = (v7664 + v7662)
  t168 = (v7674 | v6706)
  t169 = concat(extract<63:8>(v7662), 0x1)
  t170 = (v7676 | v6615)
  t171 = concat(0x7fff001fee, ((v7699 == 0) ? 0x1 : 0x0))
  t172 = concat(0x7fff001fee, (((v7699 == 0) ? 0x1 : 0x0) | 0x1))
  t173 = concat(0x7fff001fee, ((((v7699 == 0) ? 0x1 : 0x0) | 0x1) & 0x4f))
  t174 = zext<?>(v7776)
  t175 = (v7779 * v7666)
  t176 = (v7800 + v7786)
  t177 = (v7829 * v7831)
  t178 = (v7902 * v7896)
  t179 = (v7904 + v7833)
  t180 = (v7896 * v7827)
  t181 = (v7900 * v7831)
  t182 = (v7924 * v7831)
  t183 = (v7920 + v7930)
  t184 = (v7932 + v7916)
  t185 = (v7926 + v7916)
  t186 = concat(extract<63:8>(v7831), 0x4e)
  t187 = (v8016 * v8018)
  t188 = (v8073 * v8018)
  t189 = (v8081 + v8075)
  t190 = (v8097 + v8089)
  t191 = (v8107 * v8044)
  t192 = (v7930 - v8250)
  t193 = (v8375 * v4724)
  t194 = (v8381 * v8383)
  t195 = (v8385 + v8389)
  t196 = (v8389 + v8383)
  t197 = (v8403 - v8399)
  t198 = (v8377 + v5121)
  t199 = (v8433 - v8399)
  t200 = (v8425 + v8399)
  t201 = (v8490 * v8492)
  t202 = (v8525 - v8521)
  t203 = (v8521 + v8494)
  t204 = (v8543 + v8535)
  t205 = (v8583 + v8492)
  t206 = (v8583 + v8597)
  t207 = (v8599 - v8587)
  t208 = (v8615 - v8587)
  t209 = (v8587 + v8593)
  t210 = (v8655 + v8647)
  t211 = (v8694 + v8597)
  t212 = (v8696 - v8706)
  t213 = (v8706 + v8690)
  t214 = (v8726 + v8718)
  t215 = zext<?>(v8748)
  t216 = extract<63:0>(v4364)
  t217 = extract<63:0>(v8748)
  t218 = (v8767 - zext<?>(v8759))
  t219 = zext<?>(v8868)
  t220 = (v8909 * v2794)
  t221 = (v8919 - v8915)
  t222 = (v8915 + v8911)
  t223 = (v8937 + v8929)
  t224 = (v8987 - v8751)
  t225 = (v9002 - (v8765 + zext<?>(v9012)))
  t226 = (v9026 + v9010)
  t227 = ((v9036 + v9018) + zext<?>(v9030))
  t228 = (v8751 + v9063)
  t229 = ((v8765 + v9059) + zext<?>(v9069))
  t230 = -(v9063)
  t231 = -((v9059 + zext<?>(v9126)))
  t232 = -(v9067)
  t233 = -((v9075 + zext<?>(v9148)))
  t234 = (v9172 + v9168)
  t235 = ((v9184 + v9164) + zext<?>(v9178))
  t236 = zext<?>(v9194)
  t237 = concat(extract<63:8>(v9195), (((v6830 == 1) ? 0x1 : 0x0) & ((v6620 == 1) ? 0x1 : 0x0)))
  t238 = concat(extract<63:8>(v9195), 0x0)
  t239 = (v9124 - v9168)
  t240 = (v9134 - (v9164 + zext<?>(v9244)))
  t241 = (v9186 + zext<?>(v9281))
  t242 = -(v9174)
  t243 = -((v9075 + zext<?>(v9334)))
  t244 = (v9332 - v9168)
  t245 = (v9340 - (v9164 + zext<?>(v9361)))
  t246 = (v9367 - zext<?>(v9377))
  t247 = (v9287 + zext<?>(v9403))
  t248 = (v9506 + v9486)
  t249 = (v9556 + v6903)
  t250 = (v9594 + v9586)
  t251 = (v9618 - v9604)
  t252 = (v9646 + v9644)
  t253 = (v9751 + v9516)
  t254 = (v10339 * v10337)
  t255 = (v10358 ^ v10356)
  t256 = (v10362 * v10356)
  t257 = (v10373 >> 0x3c)
  t258 = (v10382 >> 0x20)
  t259 = (v10384 >> (zext<64>(extract<7:0>(v10375)) & 0x3f))
  t260 = (v10400 ^ v10398)
  t261 = (v10404 * v10398)
  t262 = (v10415 >> 0x3c)
  t263 = (v10424 >> 0x20)
  t264 = (v10426 >> (zext<64>(extract<7:0>(v10417)) & 0x3f))
  t265 = (v10391 ^ v10369)
  t266 = (v10440 * v10356)
  t267 = (v10433 ^ v10411)
  t268 = (v10451 * v10398)
  t269 = (v10447 ^ v10458)
  t270 = (v10469 ^ v10462)
  t271 = (v10493 ^ v10478)
  t272 = (v10495 * v10478)
  t273 = (v10506 >> 0x3c)
  t274 = (v10515 >> 0x20)
  t275 = (v10517 >> (zext<64>(extract<7:0>(v10508)) & 0x3f))
  t276 = (v10524 ^ v10502)
  t277 = (v10531 * v10478)
  t278 = (v10538 ^ v10458)
  t279 = (v10562 ^ v10542)
  t280 = (v10564 | v10471)
  t281 = concat(0x0, ((v10618 == 1) ? 0x1 : 0x0))
  t282 = (v10624 ^ v10622)
  t283 = (v10626 * v10622)
  t284 = (v10637 >> 0x3c)
  t285 = (v10646 >> 0x20)
  t286 = (v10648 >> (zext<64>(extract<7:0>(v10639)) & 0x3f))
  t287 = (v10655 ^ v10633)
  t288 = (v10662 * v10622)
  t289 = (v10669 ^ v10549)
  t290 = concat(0x0, ((v10688 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v10694)
  t292 = (v10713 * v10695)
  t293 = (v10715 + v2234)
  t294 = (v10859 * v10337)
  t295 = (v10865 & v10861)
  t296 = (v10874 & v10876)
  t297 = (v10907 >> 0x29)
  t298 = zext<?>(v10924)
  t299 = (v10925 << 0x29)
  t300 = (v10933 | v10878)
  t301 = (v10949 - v10940)
  t302 = (v11030 - v11009)
  t303 = (v11032 - v11026)
  t304 = (v11082 & v10876)
  t305 = zext<?>(v11112)
  t306 = (v11113 << 0x29)
  t307 = (v11121 | v11090)
  t308 = (v11135 * v10779)
  t309 = zext<?>(v11150)
  t310 = (v11173 - v11128)
  t311 = zext<?>(v11198)
  t312 = zext<?>(v11206)
  t313 = zext<?>(v11232)
  t314 = zext<?>(v11248)
  t315 = concat(0x0, (((~(v11293) & ~(v11297)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v11318)
  t317 = zext<?>(v11329)
  t318 = zext<?>(v11353)
  t319 = zext<?>(v11361)
  t320 = zext<?>(v11369)
  t321 = zext<?>(v11384)
  t322 = zext<?>(v11387)
  t323 = concat(0x0, (((~(v11404) & ~(v11408)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v11412)
  t325 = concat(extract<63:8>(v11413), ((v11426 == 1) ? 0x1 : 0x0))
  t326 = concat(0x0, ((((~(v11293) & ~(v11297)) == 1) ? 0x1 : 0x0) & ((v11426 == 1) ? 0x1 : 0x0)))
  t327 = concat(0x0, (((((~(v11293) & ~(v11297)) == 1) ? 0x1 : 0x0) & ((v11426 == 1) ? 0x1 : 0x0)) | (((~(v11404) & ~(v11408)) == 1) ? 0x1 : 0x0)))
  t328 = concat(extract<63:8>(v11388), extract<7:0>(v11387))
  t329 = concat(extract<63:8>(v11388), (extract<7:0>(v11387) + (((((~(v11293) & ~(v11297)) == 1) ? 0x1 : 0x0) & ((v11426 == 1) ? 0x1 : 0x0)) | (((~(v11404) & ~(v11408)) == 1) ? 0x1 : 0x0))))
  t330 = zext<?>(v11526)
  t331 = zext<?>(v11529)
  t332 = zext<?>(v11537)
  t333 = zext<?>(v11545)
  t334 = (v11610 * v11618)
  t335 = (v11634 - v11620)
  t336 = (v11620 + v11600)
  t337 = (v11725 * v11618)
  t338 = (v11600 + v11733)
  t339 = (v11626 - v11733)
  t340 = (v11755 ^ v11753)
  t341 = (v11757 * v11753)
  t342 = (v11768 >> 0x3c)
  t343 = (v11777 >> 0x20)
  t344 = (v11779 >> (zext<64>(extract<7:0>(v11770)) & 0x3f))
  t345 = (v11786 ^ v11764)
  t346 = (v11800 * v11753)
  t347 = (v11844 ^ v10458)
  t348 = (v12019 + v11848)
  t349 = (v12021 * v11618)
  t350 = (v12046 - v12029)
  t351 = (v12069 + v12029)
  t352 = (v12260 - v12252)
  t353 = (v12270 + v12262)
  t354 = (v12503 - v12326)
  t355 = (v12743 - v12326)
  t356 = (v12745 - v12526)
  t357 = (v12761 + v12753)
  t358 = (v12962 + v12326)
  t359 = (v12985 - v12964)
  t360 = (v12964 + v10740)
  t361 = (v13170 - v12326)
  t362 = (v13177 - v12526)
  t363 = (v13209 + v13201)
  t364 = (v13324 * v10753)
  t365 = (v13439 - v13456)
  t366 = (v13493 - v13500)
  t367 = (v13510 + v13502)
  t368 = zext<?>(v13548)
  t369 = zext<?>(v13553)
  t370 = zext<?>(v13556)
  t371 = (v13580 * v13588)
  t372 = -(v13590)
  t373 = (v13590 + v13616)
  t374 = (v13604 - v13616)
  t375 = (v13647 + v11848)
  t376 = (v13649 * v13588)
  t377 = (v13663 - v13659)
  t378 = (v13673 + v13665)
  t379 = (v13659 + v10740)
  t380 = (v13716 * v13657)
  t381 = (v13722 * v13557)
  t382 = (v13728 + v13724)
  t383 = (v13730 * v13714)
  t384 = (v13753 * v13714)
  t385 = (v13500 + v13718)
  t386 = -(v13759)
  t387 = (v13787 + v13795)
  t388 = (v13803 * v10792)
  t389 = (v13724 - v13738)
  t390 = (v13820 + v13805)
  t391 = (v13834 + v13755)
  t392 = (v13795 - v13799)
  t393 = (v13856 - v13772)
  t394 = (v13820 + v13870)
  t395 = (v13872 - v13830)
  t396 = -(v13620)
  t397 = (v13970 - v13955)
  t398 = (v13992 - v13695)
  t399 = (v13755 - v13844)
  t400 = (v14037 + v14029)
  t401 = (v14029 - v14047)
  t402 = (v14070 + v14062)
  t403 = (v13787 + v13848)
  t404 = (v13848 - v10337)
  t405 = (v14112 + v10818)
  t406 = (v14120 - v13718)
  t407 = (v13799 + v13759)
  t408 = (v14152 - v14168)
  t409 = (v14160 + v14168)
  t410 = (v14188 + v14180)
  t411 = (v14225 * v13557)
  t412 = (v14227 + v13738)
  t413 = (v14239 * v10779)
  t414 = (v14241 + v13820)
  t415 = (v14245 - v13830)
  t416 = zext<?>(v14275)
  t417 = (v14276 + v13820)
  t418 = (v14231 + v13830)
  t419 = (v14278 - v13830)
  t420 = (v14302 + v14269)
  t421 = (v14310 - v14269)
  t422 = (v14357 * v10792)
  t423 = (v14365 + v13805)
  t424 = (v14427 * v10818)
  t425 = (v14465 + v14473)
  t426 = (v14483 - v14473)
  t427 = (v14532 + v13695)
  t428 = (v14613 + v14605)
  t429 = (v13844 + v10719)
  t430 = (v14635 + v14047)
  t431 = (v14667 + v14659)
  t432 = (v14669 + v13223)
  t433 = zext<?>(v14769)
  t434 = extract<63:56>(v2059)
  t435 = extract<55:48>(v2059)
  t436 = extract<47:40>(v2059)
  t437 = extract<39:32>(v2059)
  t438 = extract<31:24>(v2059)
  t439 = extract<23:16>(v2059)
  t440 = extract<15:8>(v2059)
  t441 = extract<63:56>(v2050)
  t442 = extract<55:48>(v2050)
  t443 = extract<47:40>(v2050)
  t444 = extract<39:32>(v2050)
  t445 = extract<31:24>(v2050)
  t446 = extract<23:16>(v2050)
  t447 = extract<15:8>(v2050)
  t448 = extract<63:56>(v2056)
  t449 = extract<55:48>(v2056)
  t450 = extract<47:40>(v2056)
  t451 = extract<39:32>(v2056)
  t452 = extract<31:24>(v2056)
  t453 = extract<23:16>(v2056)
  t454 = extract<15:8>(v2056)
  t455 = extract<63:56>(v2048)
  t456 = extract<55:48>(v2048)
  t457 = extract<47:40>(v2048)
  t458 = extract<39:32>(v2048)
  t459 = extract<31:24>(v2048)
  t460 = extract<23:16>(v2048)
  t461 = extract<15:8>(v2048)
  t462 = extract<63:56>(v2049)
  t463 = extract<55:48>(v2049)
  t464 = extract<47:40>(v2049)
  t465 = extract<39:32>(v2049)
  t466 = extract<31:24>(v2049)
  t467 = extract<23:16>(v2049)
  t468 = extract<15:8>(v2049)
  t469 = extract<63:56>(v2055)
  t470 = extract<55:48>(v2055)
  t471 = extract<47:40>(v2055)
  t472 = extract<39:32>(v2055)
  t473 = extract<31:24>(v2055)
  t474 = extract<23:16>(v2055)
  t475 = extract<15:8>(v2055)
  t476 = extract<63:56>(v2054)
  t477 = extract<55:48>(v2054)
  t478 = extract<47:40>(v2054)
  t479 = extract<39:32>(v2054)
  t480 = extract<31:24>(v2054)
  t481 = extract<23:16>(v2054)
  t482 = extract<15:8>(v2054)
  t483 = extract<63:56>(v2051)
  t484 = extract<55:48>(v2051)
  t485 = extract<47:40>(v2051)
  t486 = extract<39:32>(v2051)
  t487 = extract<31:24>(v2051)
  t488 = extract<23:16>(v2051)
  t489 = extract<15:8>(v2051)
  t490 = extract<63:56>(v2247)
  t491 = extract<55:48>(v2247)
  t492 = extract<47:40>(v2247)
  t493 = extract<39:32>(v2247)
  t494 = extract<31:24>(v2247)
  t495 = extract<23:16>(v2247)
  t496 = extract<15:8>(v2247)
  t497 = extract<63:56>(v2058)
  t498 = extract<55:48>(v2058)
  t499 = extract<47:40>(v2058)
  t500 = extract<39:32>(v2058)
  t501 = extract<31:24>(v2058)
  t502 = extract<23:16>(v2058)
  t503 = extract<15:8>(v2058)
  t504 = extract<63:56>(v2053)
  t505 = extract<55:48>(v2053)
  t506 = extract<47:40>(v2053)
  t507 = extract<39:32>(v2053)
  t508 = extract<31:24>(v2053)
  t509 = extract<23:16>(v2053)
  t510 = extract<15:8>(v2053)
  t511 = extract<63:56>(v2057)
  t512 = extract<55:48>(v2057)
  t513 = extract<47:40>(v2057)
  t514 = extract<39:32>(v2057)
  t515 = extract<31:24>(v2057)
  t516 = extract<23:16>(v2057)
  t517 = extract<15:8>(v2057)
  t518 = extract<63:56>(v2845)
  t519 = extract<55:48>(v2845)
  t520 = extract<47:40>(v2845)
  t521 = extract<39:32>(v2845)
  t522 = extract<31:24>(v2845)
  t523 = extract<23:16>(v2845)
  t524 = extract<15:8>(v2845)
  t525 = extract<63:56>(v2794)
  t526 = extract<55:48>(v2794)
  t527 = extract<47:40>(v2794)
  t528 = extract<39:32>(v2794)
  t529 = extract<31:24>(v2794)
  t530 = extract<23:16>(v2794)
  t531 = extract<15:8>(v2794)
  t532 = extract<63:56>(v2932)
  t533 = extract<55:48>(v2932)
  t534 = extract<47:40>(v2932)
  t535 = extract<39:32>(v2932)
  t536 = extract<31:24>(v2932)
  t537 = extract<23:16>(v2932)
  t538 = extract<15:8>(v2932)
  t539 = extract<63:56>(v3003)
  t540 = extract<55:48>(v3003)
  t541 = extract<47:40>(v3003)
  t542 = extract<39:32>(v3003)
  t543 = extract<31:24>(v3003)
  t544 = extract<23:16>(v3003)
  t545 = extract<15:8>(v3003)
  t546 = extract<63:56>(v2792)
  t547 = extract<55:48>(v2792)
  t548 = extract<47:40>(v2792)
  t549 = extract<39:32>(v2792)
  t550 = extract<31:24>(v2792)
  t551 = extract<23:16>(v2792)
  t552 = extract<15:8>(v2792)
  t553 = extract<63:56>(v3055)
  t554 = extract<55:48>(v3055)
  t555 = extract<47:40>(v3055)
  t556 = extract<39:32>(v3055)
  t557 = extract<31:24>(v3055)
  t558 = extract<23:16>(v3055)
  t559 = extract<15:8>(v3055)
  t560 = extract<63:56>(v3076)
  t561 = extract<55:48>(v3076)
  t562 = extract<47:40>(v3076)
  t563 = extract<39:32>(v3076)
  t564 = extract<31:24>(v3076)
  t565 = extract<23:16>(v3076)
  t566 = extract<15:8>(v3076)
  t567 = extract<63:56>(v3097)
  t568 = extract<55:48>(v3097)
  t569 = extract<47:40>(v3097)
  t570 = extract<39:32>(v3097)
  t571 = extract<31:24>(v3097)
  t572 = extract<23:16>(v3097)
  t573 = extract<15:8>(v3097)
  t574 = (v3046 - v3026)
  t575 = (extract<31:0>(v3118) + zext<?>(v3127))
  t576 = extract<63:56>(v3592)
  t577 = extract<55:48>(v3592)
  t578 = extract<47:40>(v3592)
  t579 = extract<39:32>(v3592)
  t580 = extract<31:24>(v3592)
  t581 = extract<23:16>(v3592)
  t582 = extract<15:8>(v3592)
  t583 = extract<63:56>(v3618)
  t584 = extract<55:48>(v3618)
  t585 = extract<47:40>(v3618)
  t586 = extract<39:32>(v3618)
  t587 = extract<31:24>(v3618)
  t588 = extract<23:16>(v3618)
  t589 = extract<15:8>(v3618)
  t590 = extract<63:56>(v3631)
  t591 = extract<55:48>(v3631)
  t592 = extract<47:40>(v3631)
  t593 = extract<39:32>(v3631)
  t594 = extract<31:24>(v3631)
  t595 = extract<23:16>(v3631)
  t596 = extract<15:8>(v3631)
  t597 = extract<63:56>(v3644)
  t598 = extract<55:48>(v3644)
  t599 = extract<47:40>(v3644)
  t600 = extract<39:32>(v3644)
  t601 = extract<31:24>(v3644)
  t602 = extract<23:16>(v3644)
  t603 = extract<15:8>(v3644)
  t604 = extract<63:56>(v3657)
  t605 = extract<55:48>(v3657)
  t606 = extract<47:40>(v3657)
  t607 = extract<39:32>(v3657)
  t608 = extract<31:24>(v3657)
  t609 = extract<23:16>(v3657)
  t610 = extract<15:8>(v3657)
  t611 = extract<63:56>(v3670)
  t612 = extract<55:48>(v3670)
  t613 = extract<47:40>(v3670)
  t614 = extract<39:32>(v3670)
  t615 = extract<31:24>(v3670)
  t616 = extract<23:16>(v3670)
  t617 = extract<15:8>(v3670)
  t618 = extract<63:56>(v3590)
  t619 = extract<55:48>(v3590)
  t620 = extract<47:40>(v3590)
  t621 = extract<39:32>(v3590)
  t622 = extract<31:24>(v3590)
  t623 = extract<23:16>(v3590)
  t624 = extract<15:8>(v3590)
  t625 = extract<63:56>(v4052)
  t626 = extract<55:48>(v4052)
  t627 = extract<47:40>(v4052)
  t628 = extract<39:32>(v4052)
  t629 = extract<31:24>(v4052)
  t630 = extract<23:16>(v4052)
  t631 = extract<15:8>(v4052)
  t632 = concat(v3740, v3741, v3742, v3743, v3744, v3745, v3746, v3747, v4076, v4077, v4078, v4079, v4080, v4081, v4082, v4083)
  t633 = extract<63:56>(v4724)
  t634 = extract<55:48>(v4724)
  t635 = extract<47:40>(v4724)
  t636 = extract<39:32>(v4724)
  t637 = extract<31:24>(v4724)
  t638 = extract<23:16>(v4724)
  t639 = extract<15:8>(v4724)
  t640 = extract<63:56>(v4808)
  t641 = extract<55:48>(v4808)
  t642 = extract<47:40>(v4808)
  t643 = extract<39:32>(v4808)
  t644 = extract<31:24>(v4808)
  t645 = extract<23:16>(v4808)
  t646 = extract<15:8>(v4808)
  t647 = extract<63:56>(v4896)
  t648 = extract<55:48>(v4896)
  t649 = extract<47:40>(v4896)
  t650 = extract<39:32>(v4896)
  t651 = extract<31:24>(v4896)
  t652 = extract<23:16>(v4896)
  t653 = extract<15:8>(v4896)
  t654 = extract<63:56>(v4927)
  t655 = extract<55:48>(v4927)
  t656 = extract<47:40>(v4927)
  t657 = extract<39:32>(v4927)
  t658 = extract<31:24>(v4927)
  t659 = extract<23:16>(v4927)
  t660 = extract<15:8>(v4927)
  t661 = extract<63:56>(v5021)
  t662 = extract<55:48>(v5021)
  t663 = extract<47:40>(v5021)
  t664 = extract<39:32>(v5021)
  t665 = extract<31:24>(v5021)
  t666 = extract<23:16>(v5021)
  t667 = extract<15:8>(v5021)
  t668 = extract<63:56>(v5050)
  t669 = extract<55:48>(v5050)
  t670 = extract<47:40>(v5050)
  t671 = extract<39:32>(v5050)
  t672 = extract<31:24>(v5050)
  t673 = extract<23:16>(v5050)
  t674 = extract<15:8>(v5050)
  t675 = extract<63:56>(v5065)
  t676 = extract<55:48>(v5065)
  t677 = extract<47:40>(v5065)
  t678 = extract<39:32>(v5065)
  t679 = extract<31:24>(v5065)
  t680 = extract<23:16>(v5065)
  t681 = extract<15:8>(v5065)
  t682 = extract<63:56>(v5084)
  t683 = extract<55:48>(v5084)
  t684 = extract<47:40>(v5084)
  t685 = extract<39:32>(v5084)
  t686 = extract<31:24>(v5084)
  t687 = extract<23:16>(v5084)
  t688 = extract<15:8>(v5084)
  t689 = extract<63:56>(v5121)
  t690 = extract<55:48>(v5121)
  t691 = extract<47:40>(v5121)
  t692 = extract<39:32>(v5121)
  t693 = extract<31:24>(v5121)
  t694 = extract<23:16>(v5121)
  t695 = extract<15:8>(v5121)
  t696 = extract<63:56>(v5138)
  t697 = extract<55:48>(v5138)
  t698 = extract<47:40>(v5138)
  t699 = extract<39:32>(v5138)
  t700 = extract<31:24>(v5138)
  t701 = extract<23:16>(v5138)
  t702 = extract<15:8>(v5138)
  t703 = extract<63:56>(v5157)
  t704 = extract<55:48>(v5157)
  t705 = extract<47:40>(v5157)
  t706 = extract<39:32>(v5157)
  t707 = extract<31:24>(v5157)
  t708 = extract<23:16>(v5157)
  t709 = extract<15:8>(v5157)
  t710 = extract<63:56>(v5176)
  t711 = extract<55:48>(v5176)
  t712 = extract<47:40>(v5176)
  t713 = extract<39:32>(v5176)
  t714 = extract<31:24>(v5176)
  t715 = extract<23:16>(v5176)
  t716 = extract<15:8>(v5176)
  t717 = extract<63:56>(v5195)
  t718 = extract<55:48>(v5195)
  t719 = extract<47:40>(v5195)
  t720 = extract<39:32>(v5195)
  t721 = extract<31:24>(v5195)
  t722 = extract<23:16>(v5195)
  t723 = extract<15:8>(v5195)
  t724 = extract<31:0>(v5224)
  t725 = (v5226 & 0xffffff)
  t726 = extract<31:0>((0x40 + v5224))
  t727 = (v5237 & 0xffffff)
  t728 = extract<31:0>(v5252)
  t729 = (v5259 & 0xffffff)
  t730 = (v5240 - v5229)
  t731 = (extract<31:0>(v5252) + zext<?>(v5272))
  t732 = (0xffffff & v5278)
  t733 = (v5287 - v5262)
  t734 = (extract<15:0>(v5311) + zext<?>(v5320))
  t735 = zext<?>(v5343)
  t736 = extract<63:56>(v5667)
  t737 = extract<55:48>(v5667)
  t738 = extract<47:40>(v5667)
  t739 = extract<39:32>(v5667)
  t740 = extract<31:24>(v5667)
  t741 = extract<23:16>(v5667)
  t742 = extract<15:8>(v5667)
  t743 = extract<63:56>(v5764)
  t744 = extract<55:48>(v5764)
  t745 = extract<47:40>(v5764)
  t746 = extract<39:32>(v5764)
  t747 = extract<31:24>(v5764)
  t748 = extract<23:16>(v5764)
  t749 = extract<15:8>(v5764)
  t750 = extract<63:56>(v6615)
  t751 = extract<55:48>(v6615)
  t752 = extract<47:40>(v6615)
  t753 = extract<39:32>(v6615)
  t754 = extract<31:24>(v6615)
  t755 = extract<23:16>(v6615)
  t756 = extract<15:8>(v6615)
  t757 = ((v6620 == 1) ? 0x1 : 0x0)
  t758 = extract<63:56>(v6706)
  t759 = extract<55:48>(v6706)
  t760 = extract<47:40>(v6706)
  t761 = extract<39:32>(v6706)
  t762 = extract<31:24>(v6706)
  t763 = extract<23:16>(v6706)
  t764 = extract<15:8>(v6706)
  t765 = extract<31:0>(v6633)
  t766 = extract<63:56>(v6825)
  t767 = extract<55:48>(v6825)
  t768 = extract<47:40>(v6825)
  t769 = extract<39:32>(v6825)
  t770 = extract<31:24>(v6825)
  t771 = extract<23:16>(v6825)
  t772 = extract<15:8>(v6825)
  t773 = ((v6830 == 1) ? 0x1 : 0x0)
  t774 = extract<31:0>(v6843)
  t775 = extract<63:56>(v6903)
  t776 = extract<55:48>(v6903)
  t777 = extract<47:40>(v6903)
  t778 = extract<39:32>(v6903)
  t779 = extract<31:24>(v6903)
  t780 = extract<23:16>(v6903)
  t781 = extract<15:8>(v6903)
  t782 = extract<63:56>(v7349)
  t783 = extract<55:48>(v7349)
  t784 = extract<47:40>(v7349)
  t785 = extract<39:32>(v7349)
  t786 = extract<31:24>(v7349)
  t787 = extract<23:16>(v7349)
  t788 = extract<15:8>(v7349)
  t789 = extract<63:56>(v7705)
  t790 = extract<55:48>(v7705)
  t791 = extract<47:40>(v7705)
  t792 = extract<39:32>(v7705)
  t793 = extract<31:24>(v7705)
  t794 = extract<23:16>(v7705)
  t795 = extract<15:8>(v7705)
  t796 = extract<63:56>(v7625)
  t797 = extract<55:48>(v7625)
  t798 = extract<47:40>(v7625)
  t799 = extract<39:32>(v7625)
  t800 = extract<31:24>(v7625)
  t801 = extract<23:16>(v7625)
  t802 = extract<15:8>(v7625)
  t803 = ((((v7699 == 0) ? 0x1 : 0x0) | 0x1) & 0x4f)
  t804 = zext<?>(v7775)
  t805 = extract<63:56>(v7808)
  t806 = extract<55:48>(v7808)
  t807 = extract<47:40>(v7808)
  t808 = extract<39:32>(v7808)
  t809 = extract<31:24>(v7808)
  t810 = extract<23:16>(v7808)
  t811 = extract<15:8>(v7808)
  t812 = extract<63:56>(v7984)
  t813 = extract<55:48>(v7984)
  t814 = extract<47:40>(v7984)
  t815 = extract<39:32>(v7984)
  t816 = extract<31:24>(v7984)
  t817 = extract<23:16>(v7984)
  t818 = extract<15:8>(v7984)
  t819 = extract<63:56>(v8155)
  t820 = extract<55:48>(v8155)
  t821 = extract<47:40>(v8155)
  t822 = extract<39:32>(v8155)
  t823 = extract<31:24>(v8155)
  t824 = extract<23:16>(v8155)
  t825 = extract<15:8>(v8155)
  t826 = extract<63:56>(v8231)
  t827 = extract<55:48>(v8231)
  t828 = extract<47:40>(v8231)
  t829 = extract<39:32>(v8231)
  t830 = extract<31:24>(v8231)
  t831 = extract<23:16>(v8231)
  t832 = extract<15:8>(v8231)
  t833 = extract<63:56>(v8264)
  t834 = extract<55:48>(v8264)
  t835 = extract<47:40>(v8264)
  t836 = extract<39:32>(v8264)
  t837 = extract<31:24>(v8264)
  t838 = extract<23:16>(v8264)
  t839 = extract<15:8>(v8264)
  t840 = extract<63:56>(v8471)
  t841 = extract<55:48>(v8471)
  t842 = extract<47:40>(v8471)
  t843 = extract<39:32>(v8471)
  t844 = extract<31:24>(v8471)
  t845 = extract<23:16>(v8471)
  t846 = extract<15:8>(v8471)
  t847 = extract<63:56>(v8557)
  t848 = extract<55:48>(v8557)
  t849 = extract<47:40>(v8557)
  t850 = extract<39:32>(v8557)
  t851 = extract<31:24>(v8557)
  t852 = extract<23:16>(v8557)
  t853 = extract<15:8>(v8557)
  t854 = extract<63:56>(v8669)
  t855 = extract<55:48>(v8669)
  t856 = extract<47:40>(v8669)
  t857 = extract<39:32>(v8669)
  t858 = extract<31:24>(v8669)
  t859 = extract<23:16>(v8669)
  t860 = extract<15:8>(v8669)
  t861 = concat(extract<31:0>((v4364 >> 0x60)), extract<31:0>((v4364 >> 0x40)), extract<31:0>((v4364 >> 0x60)), extract<31:0>((v4364 >> 0x40)))
  t862 = extract<63:56>(v8740)
  t863 = extract<55:48>(v8740)
  t864 = extract<47:40>(v8740)
  t865 = extract<39:32>(v8740)
  t866 = extract<31:24>(v8740)
  t867 = extract<23:16>(v8740)
  t868 = extract<15:8>(v8740)
  t869 = (extract<31:0>(v3670) * 0x919bfa11)
  t870 = extract<63:56>(v8951)
  t871 = extract<55:48>(v8951)
  t872 = extract<47:40>(v8951)
  t873 = extract<39:32>(v8951)
  t874 = extract<31:24>(v8951)
  t875 = extract<23:16>(v8951)
  t876 = extract<15:8>(v8951)
  t877 = extract<63:56>(v9417)
  t878 = extract<55:48>(v9417)
  t879 = extract<47:40>(v9417)
  t880 = extract<39:32>(v9417)
  t881 = extract<31:24>(v9417)
  t882 = extract<23:16>(v9417)
  t883 = extract<15:8>(v9417)
  t884 = extract<63:56>(v9409)
  t885 = extract<55:48>(v9409)
  t886 = extract<47:40>(v9409)
  t887 = extract<39:32>(v9409)
  t888 = extract<31:24>(v9409)
  t889 = extract<23:16>(v9409)
  t890 = extract<15:8>(v9409)
  t891 = extract<63:56>(v9401)
  t892 = extract<55:48>(v9401)
  t893 = extract<47:40>(v9401)
  t894 = extract<39:32>(v9401)
  t895 = extract<31:24>(v9401)
  t896 = extract<23:16>(v9401)
  t897 = extract<15:8>(v9401)
  t898 = extract<63:56>(v9984)
  t899 = extract<55:48>(v9984)
  t900 = extract<47:40>(v9984)
  t901 = extract<39:32>(v9984)
  t902 = extract<31:24>(v9984)
  t903 = extract<23:16>(v9984)
  t904 = extract<15:8>(v9984)
  t905 = extract<63:56>(v10337)
  t906 = extract<55:48>(v10337)
  t907 = extract<47:40>(v10337)
  t908 = extract<39:32>(v10337)
  t909 = extract<31:24>(v10337)
  t910 = extract<23:16>(v10337)
  t911 = extract<15:8>(v10337)
  t912 = extract<63:56>(v10402)
  t913 = extract<55:48>(v10402)
  t914 = extract<47:40>(v10402)
  t915 = extract<39:32>(v10402)
  t916 = extract<31:24>(v10402)
  t917 = extract<23:16>(v10402)
  t918 = extract<15:8>(v10402)
  t919 = extract<63:56>(v10458)
  t920 = extract<55:48>(v10458)
  t921 = extract<47:40>(v10458)
  t922 = extract<39:32>(v10458)
  t923 = extract<31:24>(v10458)
  t924 = extract<23:16>(v10458)
  t925 = extract<15:8>(v10458)
  t926 = (v10673 - v10680)
  t927 = (extract<31:0>(v10692) & extract<31:0>(v10620))
  t928 = extract<63:56>(v10695)
  t929 = extract<55:48>(v10695)
  t930 = extract<47:40>(v10695)
  t931 = extract<39:32>(v10695)
  t932 = extract<31:24>(v10694)
  t933 = extract<23:16>(v10694)
  t934 = extract<15:8>(v10694)
  t935 = extract<63:56>(v10719)
  t936 = extract<55:48>(v10719)
  t937 = extract<47:40>(v10719)
  t938 = extract<39:32>(v10719)
  t939 = extract<31:24>(v10719)
  t940 = extract<23:16>(v10719)
  t941 = extract<15:8>(v10719)
  t942 = extract<63:56>(v10753)
  t943 = extract<55:48>(v10753)
  t944 = extract<47:40>(v10753)
  t945 = extract<39:32>(v10753)
  t946 = extract<31:24>(v10753)
  t947 = extract<23:16>(v10753)
  t948 = extract<15:8>(v10753)
  t949 = extract<63:56>(v10766)
  t950 = extract<55:48>(v10766)
  t951 = extract<47:40>(v10766)
  t952 = extract<39:32>(v10766)
  t953 = extract<31:24>(v10766)
  t954 = extract<23:16>(v10766)
  t955 = extract<15:8>(v10766)
  t956 = extract<63:56>(v10779)
  t957 = extract<55:48>(v10779)
  t958 = extract<47:40>(v10779)
  t959 = extract<39:32>(v10779)
  t960 = extract<31:24>(v10779)
  t961 = extract<23:16>(v10779)
  t962 = extract<15:8>(v10779)
  t963 = extract<63:56>(v10792)
  t964 = extract<55:48>(v10792)
  t965 = extract<47:40>(v10792)
  t966 = extract<39:32>(v10792)
  t967 = extract<31:24>(v10792)
  t968 = extract<23:16>(v10792)
  t969 = extract<15:8>(v10792)
  t970 = extract<63:56>(v10805)
  t971 = extract<55:48>(v10805)
  t972 = extract<47:40>(v10805)
  t973 = extract<39:32>(v10805)
  t974 = extract<31:24>(v10805)
  t975 = extract<23:16>(v10805)
  t976 = extract<15:8>(v10805)
  t977 = extract<63:56>(v10818)
  t978 = extract<55:48>(v10818)
  t979 = extract<47:40>(v10818)
  t980 = extract<39:32>(v10818)
  t981 = extract<31:24>(v10818)
  t982 = extract<23:16>(v10818)
  t983 = extract<15:8>(v10818)
  t984 = extract<63:56>(v10831)
  t985 = extract<55:48>(v10831)
  t986 = extract<47:40>(v10831)
  t987 = extract<39:32>(v10831)
  t988 = extract<31:24>(v10831)
  t989 = extract<23:16>(v10831)
  t990 = extract<15:8>(v10831)
  t991 = (v10878 - v10867)
  t992 = (extract<31:0>(v10909) + zext<?>(v10918))
  t993 = (extract<31:0>(v10909) + zext<?>(v11106))
  t994 = extract<31:0>(v11137)
  t995 = (v11150 & 0x1fff)
  t996 = extract<31:0>(v11153)
  t997 = extract<63:56>(v11153)
  t998 = extract<55:48>(v11153)
  t999 = extract<47:40>(v11153)
  t1000 = extract<39:32>(v11153)
  t1001 = extract<31:24>(v11153)
  t1002 = extract<23:16>(v11153)
  t1003 = extract<15:8>(v11153)
  t1004 = (v11232 >> 0xd)
  t1005 = -(extract<15:0>(v11198))
  t1006 = (v11248 + extract<31:0>(v11299))
  t1007 = (v11318 & 0x1fff)
  t1008 = (0x1fff & v11318)
  t1009 = (v11318 << 0xd)
  t1010 = (v11361 | v11206)
  t1011 = extract<31:0>(v11235)
  t1012 = (v11384 >> 0x1a)
  t1013 = -(extract<15:0>(v11329))
  t1014 = (v11412 & 0x1fff)
  t1015 = (extract<7:0>(v11387) + (((((~(v11293) & ~(v11297)) == 1) ? 0x1 : 0x0) & ((v11426 == 1) ? 0x1 : 0x0)) | (((~(v11404) & ~(v11408)) == 1) ? 0x1 : 0x0)))
  t1016 = zext<?>(v11525)
  t1017 = (v11526 << 0x1a)
  t1018 = (v11369 & 0x3ffffff)
  t1019 = (v11537 | v11529)
  t1020 = extract<31:24>(v11545)
  t1021 = extract<23:16>(v11545)
  t1022 = extract<15:8>(v11545)
  t1023 = extract<63:56>(v11848)
  t1024 = extract<55:48>(v11848)
  t1025 = extract<47:40>(v11848)
  t1026 = extract<39:32>(v11848)
  t1027 = extract<31:24>(v11848)
  t1028 = extract<23:16>(v11848)
  t1029 = extract<15:8>(v11848)
  t1030 = extract<63:56>(v12590)
  t1031 = extract<55:48>(v12590)
  t1032 = extract<47:40>(v12590)
  t1033 = extract<39:32>(v12590)
  t1034 = extract<31:24>(v12590)
  t1035 = extract<23:16>(v12590)
  t1036 = extract<15:8>(v12590)
  t1037 = extract<63:56>(v13223)
  t1038 = extract<55:48>(v13223)
  t1039 = extract<47:40>(v13223)
  t1040 = extract<39:32>(v13223)
  t1041 = extract<31:24>(v13223)
  t1042 = extract<23:16>(v13223)
  t1043 = extract<15:8>(v13223)
  t1044 = extract<63:56>(v13231)
  t1045 = extract<55:48>(v13231)
  t1046 = extract<47:40>(v13231)
  t1047 = extract<39:32>(v13231)
  t1048 = extract<31:24>(v13231)
  t1049 = extract<23:16>(v13231)
  t1050 = extract<15:8>(v13231)
  t1051 = extract<63:56>(v13332)
  t1052 = extract<55:48>(v13332)
  t1053 = extract<47:40>(v13332)
  t1054 = extract<39:32>(v13332)
  t1055 = extract<31:24>(v13332)
  t1056 = extract<23:16>(v13332)
  t1057 = extract<15:8>(v13332)
  t1058 = extract<63:56>(v13441)
  t1059 = extract<55:48>(v13441)
  t1060 = extract<47:40>(v13441)
  t1061 = extract<39:32>(v13441)
  t1062 = extract<31:24>(v13441)
  t1063 = extract<23:16>(v13441)
  t1064 = extract<15:8>(v13441)
  t1065 = extract<63:56>(v13470)
  t1066 = extract<55:48>(v13470)
  t1067 = extract<47:40>(v13470)
  t1068 = extract<39:32>(v13470)
  t1069 = extract<31:24>(v13470)
  t1070 = extract<23:16>(v13470)
  t1071 = extract<15:8>(v13470)
  t1072 = (0x635679d9 * extract<31:0>(v13546))
  t1073 = extract<31:0>((v13524 + v13549))
  t1074 = (v13553 + 0xc93f4e41)
  t1075 = extract<63:56>(v13557)
  t1076 = extract<55:48>(v13557)
  t1077 = extract<47:40>(v13557)
  t1078 = extract<39:32>(v13557)
  t1079 = extract<31:24>(v13556)
  t1080 = extract<23:16>(v13556)
  t1081 = extract<15:8>(v13556)
  t1082 = extract<63:56>(v13628)
  t1083 = extract<55:48>(v13628)
  t1084 = extract<47:40>(v13628)
  t1085 = extract<39:32>(v13628)
  t1086 = extract<31:24>(v13628)
  t1087 = extract<23:16>(v13628)
  t1088 = extract<15:8>(v13628)
  t1089 = extract<63:56>(v13695)
  t1090 = extract<55:48>(v13695)
  t1091 = extract<47:40>(v13695)
  t1092 = extract<39:32>(v13695)
  t1093 = extract<31:24>(v13695)
  t1094 = extract<23:16>(v13695)
  t1095 = extract<15:8>(v13695)
  t1096 = extract<63:56>(v13738)
  t1097 = extract<55:48>(v13738)
  t1098 = extract<47:40>(v13738)
  t1099 = extract<39:32>(v13738)
  t1100 = extract<31:24>(v13738)
  t1101 = extract<23:16>(v13738)
  t1102 = extract<15:8>(v13738)
  t1103 = extract<63:56>(v13759)
  t1104 = extract<55:48>(v13759)
  t1105 = extract<47:40>(v13759)
  t1106 = extract<39:32>(v13759)
  t1107 = extract<31:24>(v13759)
  t1108 = extract<23:16>(v13759)
  t1109 = extract<15:8>(v13759)
  t1110 = extract<63:56>(v13718)
  t1111 = extract<55:48>(v13718)
  t1112 = extract<47:40>(v13718)
  t1113 = extract<39:32>(v13718)
  t1114 = extract<31:24>(v13718)
  t1115 = extract<23:16>(v13718)
  t1116 = extract<15:8>(v13718)
  t1117 = extract<63:56>(v13805)
  t1118 = extract<55:48>(v13805)
  t1119 = extract<47:40>(v13805)
  t1120 = extract<39:32>(v13805)
  t1121 = extract<31:24>(v13805)
  t1122 = extract<23:16>(v13805)
  t1123 = extract<15:8>(v13805)
  t1124 = extract<63:56>(v13886)
  t1125 = extract<55:48>(v13886)
  t1126 = extract<47:40>(v13886)
  t1127 = extract<39:32>(v13886)
  t1128 = extract<31:24>(v13886)
  t1129 = extract<23:16>(v13886)
  t1130 = extract<15:8>(v13886)
  t1131 = extract<63:56>(v13932)
  t1132 = extract<55:48>(v13932)
  t1133 = extract<47:40>(v13932)
  t1134 = extract<39:32>(v13932)
  t1135 = extract<31:24>(v13932)
  t1136 = extract<23:16>(v13932)
  t1137 = extract<15:8>(v13932)
  t1138 = extract<63:56>(v13955)
  t1139 = extract<55:48>(v13955)
  t1140 = extract<47:40>(v13955)
  t1141 = extract<39:32>(v13955)
  t1142 = extract<31:24>(v13955)
  t1143 = extract<23:16>(v13955)
  t1144 = extract<15:8>(v13955)
  t1145 = extract<63:56>(v14047)
  t1146 = extract<55:48>(v14047)
  t1147 = extract<47:40>(v14047)
  t1148 = extract<39:32>(v14047)
  t1149 = extract<31:24>(v14047)
  t1150 = extract<23:16>(v14047)
  t1151 = extract<15:8>(v14047)
  t1152 = extract<63:56>(v14204)
  t1153 = extract<55:48>(v14204)
  t1154 = extract<47:40>(v14204)
  t1155 = extract<39:32>(v14204)
  t1156 = extract<31:24>(v14204)
  t1157 = extract<23:16>(v14204)
  t1158 = extract<15:8>(v14204)
  t1159 = extract<31:0>(v14273)
  t1160 = extract<63:56>(v14338)
  t1161 = extract<55:48>(v14338)
  t1162 = extract<47:40>(v14338)
  t1163 = extract<39:32>(v14338)
  t1164 = extract<31:24>(v14338)
  t1165 = extract<23:16>(v14338)
  t1166 = extract<15:8>(v14338)
  t1167 = extract<63:56>(v14369)
  t1168 = extract<55:48>(v14369)
  t1169 = extract<47:40>(v14369)
  t1170 = extract<39:32>(v14369)
  t1171 = extract<31:24>(v14369)
  t1172 = extract<23:16>(v14369)
  t1173 = extract<15:8>(v14369)
  t1174 = extract<63:56>(v14404)
  t1175 = extract<55:48>(v14404)
  t1176 = extract<47:40>(v14404)
  t1177 = extract<39:32>(v14404)
  t1178 = extract<31:24>(v14404)
  t1179 = extract<23:16>(v14404)
  t1180 = extract<15:8>(v14404)
  t1181 = extract<63:56>(v14435)
  t1182 = extract<55:48>(v14435)
  t1183 = extract<47:40>(v14435)
  t1184 = extract<39:32>(v14435)
  t1185 = extract<31:24>(v14435)
  t1186 = extract<23:16>(v14435)
  t1187 = extract<15:8>(v14435)
  t1188 = extract<63:56>(v14450)
  t1189 = extract<55:48>(v14450)
  t1190 = extract<47:40>(v14450)
  t1191 = extract<39:32>(v14450)
  t1192 = extract<31:24>(v14450)
  t1193 = extract<23:16>(v14450)
  t1194 = extract<15:8>(v14450)
  t1195 = extract<63:56>(v14513)
  t1196 = extract<55:48>(v14513)
  t1197 = extract<47:40>(v14513)
  t1198 = extract<39:32>(v14513)
  t1199 = extract<31:24>(v14513)
  t1200 = extract<23:16>(v14513)
  t1201 = extract<15:8>(v14513)
  t1202 = extract<63:56>(v14542)
  t1203 = extract<55:48>(v14542)
  t1204 = extract<47:40>(v14542)
  t1205 = extract<39:32>(v14542)
  t1206 = extract<31:24>(v14542)
  t1207 = extract<23:16>(v14542)
  t1208 = extract<15:8>(v14542)
  t1209 = concat(v9431, v9432, v9433, v9434, v9435, v9436, v9437, v9438, v9442, v9443, v9444, v9445, v9446, v9447, v9448, v9449)
  t1210 = extract<7:0>(v14765)
  t1211 = (0x2 * extract<7:0>(v14765))
  t1212 = (0x3 * extract<7:0>(v14765))
  t1213 = (0x4 * extract<7:0>(v14765))
  t1214 = (0x5 * extract<7:0>(v14765))
  t1215 = (0x6 * extract<7:0>(v14765))
  t1216 = (0x7 * extract<7:0>(v14765))
  t1217 = (0x8 * extract<7:0>(v14765))
  t1218 = (0x9 * extract<7:0>(v14765))
  t1219 = (0xa * extract<7:0>(v14765))
  t1220 = (0xb * extract<7:0>(v14765))
  t1221 = (0xc * extract<7:0>(v14765))
  t1222 = (0xd * extract<7:0>(v14765))
  t1223 = (0xe * extract<7:0>(v14765))
  t1224 = (0xf * extract<7:0>(v14765))
  t1225 = (0x10 * extract<7:0>(v14765))
  t1226 = (0x11 * extract<7:0>(v14765))
  t1227 = (0x12 * extract<7:0>(v14765))
  t1228 = (0x13 * extract<7:0>(v14765))
  t1229 = (0x14 * extract<7:0>(v14765))
  t1230 = (0x15 * extract<7:0>(v14765))
  t1231 = (0x16 * extract<7:0>(v14765))
  t1232 = (0x17 * extract<7:0>(v14765))
  t1233 = (0x18 * extract<7:0>(v14765))
  t1234 = (0x19 * extract<7:0>(v14765))
  t1235 = (0x1a * extract<7:0>(v14765))
  t1236 = (0x1b * extract<7:0>(v14765))
  t1237 = (0x1c * extract<7:0>(v14765))
  t1238 = (0x1d * extract<7:0>(v14765))
  t1239 = (0x1e * extract<7:0>(v14765))
  t1240 = (0x1f * extract<7:0>(v14765))
  t1241 = (0x20 * extract<7:0>(v14765))
  t1242 = (0x21 * extract<7:0>(v14765))
  t1243 = (0x22 * extract<7:0>(v14765))
  t1244 = (0x23 * extract<7:0>(v14765))
  t1245 = (0x24 * extract<7:0>(v14765))
  t1246 = (0x25 * extract<7:0>(v14765))
  t1247 = (0x26 * extract<7:0>(v14765))
  t1248 = (0x27 * extract<7:0>(v14765))
  t1249 = (0x28 * extract<7:0>(v14765))
  t1250 = (0x29 * extract<7:0>(v14765))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bca43c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f6fcc5: mov rbp, rsp
    rbp = v2770;

    // 0x180f6fccf: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x180f6fcd7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180f6fcdf: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180f6fd11: mov rsi, rax
    rsi = v2831;

    // 0x180f6fd14: mov r14, rax
    r14 = v2831;

    // 0x180f6fd17: sub rsi, r11
    rsi = t1;

    // 0x180f6fd1a: imul rsi, rcx
    rsi = v2837;

    // 0x180f6fd22: mov rsi, rcx
    rsi = v2829;

    // 0x180f6fd65: imul rcx, rdx
    rcx = t2;

    // 0x180f6fd73: add rax, rcx
    rax = t3;

    // 0x180f6fd76: mov r10, rax
    r10 = v2932;

    // 0x180f6fd80: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180f6fda7: mov r8, rax
    r8 = v2974;

    // 0x180f6fdbb: imul rcx, rdx
    rcx = t4;

    // 0x180f6fdc9: add rax, rcx
    rax = t5;

    // 0x180f6fddd: mov rdi, r11
    rdi = v2792;

    // 0x180f6fde0: and rdi, rcx
    rdi = t6;

    // 0x180f6fde3: lea rdx, [r11 + 0x10]
    rdx = t7;

    // 0x180f6fdee: and rdx, rcx
    rdx = t8;

    // 0x180f6fdf9: add rcx, r10
    rcx = t9;

    // 0x180f6fe03: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180f6fe0b: add rcx, r8
    rcx = t10;

    // 0x180f6fe15: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180f6fe1d: add rcx, rax
    rcx = t11;

    // 0x180f6fe27: mov r8, r11
    r8 = v2792;

    // 0x180f6fe2a: shr r8, 0x22
    r8 = t12;

    // 0x180f6fe31: adc r8d, 0
    r8 = t13;

    // 0x180f6fe35: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180f6fe47: mov r10, rax
    r10 = v3142;

    // 0x180f6fe4a: xor r10, rdi
    r10 = v3144;

    // 0x180f6fe51: mov rcx, r10
    rcx = v3155;

    // 0x180f6fe5f: mov r12, r10
    r12 = v3155;

    // 0x180f6fe69: shl r8, 0x22
    r8 = t14;

    // 0x180f6fe6d: or r8, rdx
    r8 = t15;

    // 0x180f6fe81: mov r10, rax
    r10 = v3142;

    // 0x180f6fe84: mov rdi, rax
    rdi = v3142;

    // 0x180f6fe87: xor r10, rdx
    r10 = v3220;

    // 0x180f6fe8e: mov rcx, r10
    rcx = v3233;

    // 0x180f6fe95: mov rax, r10
    rax = v3233;

    // 0x180f6fea6: mov rcx, rax
    rcx = v3269;

    // 0x180f6fea9: sub r14, r8
    r14 = t16;

    // 0x180f6feac: imul r14, rsi
    r14 = v3275;

    // 0x180f6fedd: mov rax, r10
    rax = v3335;

    // 0x180f6fef7: mov rsi, rcx
    rsi = v3273;

    // 0x180f6ff1d: mov rdx, rdi
    rdx = v3224;

    // 0x180f6ff24: xor rdx, r12
    rdx = v3406;

    // 0x180f6ff2b: mov rcx, rdx
    rcx = v3428;

    // 0x180f6ff32: mov rax, rdx
    rax = v3428;

    // 0x180f6ff66: or rcx, r13
    rcx = v3386;

    // 0x180f6ff85: xor rdi, rbx
    rdi = v3537;

    // 0x180f6ff8c: mov rcx, rdi
    rcx = v3546;

    // 0x180f6ff93: mov r9, rdi
    r9 = v3546;

    // 0x180f6ff9d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x180f6ffa4: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x180f6ffae: mov r13, qword ptr [rcx + 8]
    r13 = v2059;

    // 0x180f6ffb2: mov rdx, qword ptr [rcx + 0x38]
    rdx = v2050;

    // 0x180f6ffbd: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2234;

    // 0x180f6ffc5: mov rdx, qword ptr [rcx + 0x78]
    rdx = v2048;

    // 0x180f6ffd0: mov rdx, qword ptr [rcx + 0x80]
    rdx = v2049;

    // 0x180f6ffde: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v2055;

    // 0x180f6ffec: mov rdx, qword ptr [rcx + 0xc8]
    rdx = v2051;

    // 0x180f6fff7: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2247;

    // 0x180f7003d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2792;

    // 0x180f70044: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2845;

    // 0x180f70080: mov rax, qword ptr [rbp - 0x28]
    rax = v3339;

    // 0x180f70087: imul rax, rcx
    rax = v3824;

    // 0x180f7008b: mov r14, rcx
    r14 = v3815;

    // 0x180f7009c: mov rcx, r9
    rcx = v3849;

    // 0x180f7009f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2953;

    // 0x180f700b0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2829;

    // 0x180f700b7: imul r11, rsi
    r11 = v3882;

    // 0x180f700c7: mov r12, qword ptr [rbp - 0x18]
    r12 = v2796;

    // 0x180f700d1: mov r8, rdx
    r8 = v3915;

    // 0x180f700ef: mov rdx, rdi
    rdx = v3853;

    // 0x180f7010f: mov rbx, rdi
    rbx = v3853;

    // 0x180f70115: mov r11, r8
    r11 = v3917;

    // 0x180f7011c: add rax, rcx
    rax = v3988;

    // 0x180f7012c: sub rcx, r13
    rcx = t17;

    // 0x180f70139: add rdx, rcx
    rdx = t18;

    // 0x180f70144: add rdx, r13
    rdx = v3590;

    // 0x180f70147: mov r8, r13
    r8 = v3590;

    // 0x180f70166: mov rdi, r12
    rdi = v3905;

    // 0x180f70180: imul r10, r14
    r10 = v4115;

    // 0x180f7018a: imul rcx, rsi
    rcx = v4135;

    // 0x180f701b2: mov r9, rsi
    r9 = v4178;

    // 0x180f701c2: sub r8, rax
    r8 = t19;

    // 0x180f701c5: add r8, rdx
    r8 = t20;

    // 0x180f701c8: sub r8, r10
    r8 = t21;

    // 0x180f701cb: sub r8, rcx
    r8 = t22;

    // 0x180f701d8: add rsi, r8
    rsi = t23;

    // 0x180f701db: mov r13, r15
    r13 = v3936;

    // 0x180f701e1: mov r14, rbx
    r14 = v3986;

    // 0x180f701f5: mov r8, r13
    r8 = v4244;

    // 0x180f70202: mov r12, r9
    r12 = v4180;

    // 0x180f7020f: sub r8, rsi
    r8 = v4300;

    // 0x180f70225: add r10, rsi
    r10 = v4334;

    // 0x180f7022c: add r10, rdx
    r10 = v4342;

    // 0x180f70239: movdqu xmm0, xmmword ptr [rax + r10]
    zmm0 = t24;

    // 0x180f702b4: mov r10, rdi
    r10 = v4088;

    // 0x180f702c4: mov rdx, r14
    rdx = v4242;

    // 0x180f7030a: mov r11, r10
    r11 = v4452;

    // 0x180f70310: sub r12, rsi
    r12 = v4548;

    // 0x180f7031d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3224;

    // 0x180f70321: mov r13, rdx
    r13 = v4566;

    // 0x180f70324: xor r13, r10
    r13 = v4564;

    // 0x180f7032b: mov rcx, r13
    rcx = v4577;

    // 0x180f70332: mov rax, r13
    rax = v4577;

    // 0x180f7035a: mov r12, rdx
    r12 = v4566;

    // 0x180f7035d: xor r12, r10
    r12 = v4627;

    // 0x180f70364: mov rcx, r12
    rcx = v4638;

    // 0x180f7036b: mov rdx, r12
    rdx = v4638;

    // 0x180f7038d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3670;

    // 0x180f70394: and rcx, 0xffffffffffffff00
    rcx = t25;

    // 0x180f7039e: or rax, rcx
    rax = t26;

    // 0x180f703b1: or rax, rcx
    rax = t27;

    // 0x180f703be: imul r11, rax
    r11 = t28;

    // 0x180f703c2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4514;

    // 0x180f703c9: mov r10, qword ptr [rbp - 0x10]
    r10 = v3917;

    // 0x180f703df: mov rbx, qword ptr [rbx + rcx]
    rbx = v4052;

    // 0x180f703e3: mov rax, qword ptr [rbp - 0xd0]
    rax = v3003;

    // 0x180f703ea: add rax, qword ptr [r8 + rcx]
    rax = t29;

    // 0x180f7042d: mov r8, qword ptr [r9 + rcx]
    r8 = v4052;

    // 0x180f70431: mov r13, qword ptr [r15 + rcx]
    r13 = v4052;

    // 0x180f70435: mov rax, qword ptr [rbp - 0xc0]
    rax = v2932;

    // 0x180f7043c: add rax, qword ptr [rdi + rcx]
    rax = t30;

    // 0x180f70447: add rsi, rcx
    rsi = v4802;

    // 0x180f7044e: mov rax, qword ptr [r14 + rsi]
    rax = v4052;

    // 0x180f70463: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2796;

    // 0x180f70474: mov rcx, r14
    rcx = v4951;

    // 0x180f7047a: mov r15, qword ptr [rbp - 0x28]
    r15 = v3339;

    // 0x180f70482: mov r10, qword ptr [rbp - 0x88]
    r10 = v3815;

    // 0x180f70489: imul r9, r10
    r9 = v4965;

    // 0x180f7048d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3855;

    // 0x180f704ae: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3590;

    // 0x180f704b2: sub rsi, r14
    rsi = t31;

    // 0x180f704c6: add rsi, rdi
    rsi = t32;

    // 0x180f704c9: imul rsi, r10
    rsi = v5042;

    // 0x180f704d1: sub rdi, rsi
    rdi = t33;

    // 0x180f704db: sub rdi, r14
    rdi = t34;

    // 0x180f704de: mov r14, rdi
    r14 = v5084;

    // 0x180f704f2: imul rdi, qword ptr [rbp - 0xe8]
    rdi = t35;

    // 0x180f704fa: mov rsi, r11
    rsi = v4770;

    // 0x180f704fd: add rsi, rdi
    rsi = t36;

    // 0x180f70500: imul rsi, r10
    rsi = v5113;

    // 0x180f7050b: mov r11, r10
    r11 = v4967;

    // 0x180f7050e: sub rdi, rsi
    rdi = t37;

    // 0x180f70518: add rbx, rdi
    rbx = t38;

    // 0x180f70522: add r8, r14
    r8 = t39;

    // 0x180f7052c: add r13, r12
    r13 = t40;

    // 0x180f70536: mov r14, rdx
    r14 = v4991;

    // 0x180f70539: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2829;

    // 0x180f70540: imul r14, rbx
    r14 = v5214;

    // 0x180f70549: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4927;

    // 0x180f70550: mov r10d, esi
    r10 = t41;

    // 0x180f70553: and r10d, edi
    r10 = t42;

    // 0x180f70556: lea r12d, [rsi + 0x40]
    r12 = t43;

    // 0x180f7055a: and r12d, edi
    r12 = t44;

    // 0x180f7055d: mov r13, rsi
    r13 = v5224;

    // 0x180f70560: mov r8, rsi
    r8 = v5224;

    // 0x180f70563: shr r13, 0x18
    r13 = t45;

    // 0x180f70567: mov esi, r13d
    rsi = t46;

    // 0x180f7056a: and esi, edi
    rsi = t47;

    // 0x180f7056f: adc r13d, 0
    r13 = t48;

    // 0x180f70573: and edi, r13d
    rdi = t49;

    // 0x180f70576: shl r13, 0x18
    r13 = t50;

    // 0x180f7057a: or r12, r13
    r12 = t51;

    // 0x180f7057d: mov r10, r8
    r10 = v5250;

    // 0x180f70580: shr r10, 0x30
    r10 = t52;

    // 0x180f70586: adc r10w, 0
    r10 = t53;

    // 0x180f70595: and rsi, r12
    rsi = t54;

    // 0x180f70598: movzx edi, r10w
    rdi = t55;

    // 0x180f7059c: shl rdi, 0x30
    rdi = t56;

    // 0x180f705a0: add rsi, rdi
    rsi = t57;

    // 0x180f705a3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2953;

    // 0x180f705b0: add rcx, rsi
    rcx = t58;

    // 0x180f705bf: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4180;

    // 0x180f705c7: sub rdx, rcx
    rdx = v5412;

    // 0x180f705ca: add rax, rcx
    rax = v5420;

    // 0x180f705cd: mov r9, qword ptr [rbp - 0x10]
    r9 = v3917;

    // 0x180f705d5: add rax, rdx
    rax = v5442;

    // 0x180f705f1: mov r13, qword ptr [rbp - 0x18]
    r13 = v2796;

    // 0x180f70609: mov r8, r11
    r8 = v5136;

    // 0x180f7060c: imul rdx, r11
    rdx = v5506;

    // 0x180f70610: mov r11, qword ptr [rbp - 0x30]
    r11 = v3855;

    // 0x180f70620: mov r14, rbx
    r14 = v5216;

    // 0x180f70623: imul rcx, rbx
    rcx = v5524;

    // 0x180f70666: imul r15, r8
    r15 = v5607;

    // 0x180f7066a: mov rbx, r8
    rbx = v5508;

    // 0x180f70676: imul rcx, r14
    rcx = v5629;

    // 0x180f70687: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2794;

    // 0x180f706c1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4514;

    // 0x180f706c8: sub rax, rcx
    rax = v5722;

    // 0x180f706df: add rcx, r8
    rcx = v5748;

    // 0x180f706e6: mov r11, r9
    r11 = v5450;

    // 0x180f706e9: mov rcx, qword ptr [rdx + rcx]
    rcx = v5667;

    // 0x180f70704: mov rdx, r8
    rdx = v5748;

    // 0x180f70707: sub rcx, r8
    rcx = t59;

    // 0x180f7070e: add rdx, rcx
    rdx = v5794;

    // 0x180f70718: sub rax, rcx
    rax = v5786;

    // 0x180f70725: mov r9, qword ptr [rbp - 0x38]
    r9 = v3224;

    // 0x180f70729: mov rsi, r9
    rsi = v5837;

    // 0x180f7072c: xor rsi, rdx
    rsi = v5835;

    // 0x180f70733: mov rcx, rsi
    rcx = v5848;

    // 0x180f7073a: mov rdi, rsi
    rdi = v5848;

    // 0x180f70751: mov r12, rcx
    r12 = v5879;

    // 0x180f7075f: mov r10, rdi
    r10 = v5900;

    // 0x180f70773: mov rdi, r9
    rdi = v5837;

    // 0x180f70776: xor rdi, rax
    rdi = v5920;

    // 0x180f7077d: mov rcx, rdi
    rcx = v5931;

    // 0x180f70784: mov rdx, rdi
    rdx = v5931;

    // 0x180f70798: mov r8, r9
    r8 = v5837;

    // 0x180f7079b: mov r15, r9
    r15 = v5837;

    // 0x180f7079e: xor r8, rsi
    r8 = v5960;

    // 0x180f707a5: mov rcx, r8
    rcx = v5973;

    // 0x180f707ac: mov r9, r8
    r9 = v5973;

    // 0x180f707dc: imul rdi, rbx
    rdi = v6041;

    // 0x180f707e0: mov rax, r13
    rax = v5487;

    // 0x180f707ed: mov r12, r13
    r12 = v5487;

    // 0x180f70804: imul rax, rcx
    rax = v6092;

    // 0x180f70830: mov r8, r15
    r8 = v5964;

    // 0x180f70833: xor r8, rsi
    r8 = v6139;

    // 0x180f7083a: mov rcx, r8
    rcx = v6150;

    // 0x180f70841: mov r9, r8
    r9 = v6150;

    // 0x180f70848: shr r9, cl
    r9 = v6165;

    // 0x180f70868: mov r10, rsi
    r10 = v6214;

    // 0x180f7087c: mov r8, r15
    r8 = v5964;

    // 0x180f7087f: xor r8, rsi
    r8 = v6229;

    // 0x180f70886: mov rcx, r8
    rcx = v6240;

    // 0x180f7088d: mov r9, r8
    r9 = v6240;

    // 0x180f708d1: mov r8, r15
    r8 = v5964;

    // 0x180f708d4: xor r8, rsi
    r8 = v6333;

    // 0x180f708db: mov rcx, r8
    rcx = v6344;

    // 0x180f708e2: mov r9, r8
    r9 = v6344;

    // 0x180f70900: mov rcx, r9
    rcx = v6384;

    // 0x180f70919: mov rdx, rcx
    rdx = v6432;

    // 0x180f7092a: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4927;

    // 0x180f70931: mov r8, r10
    r8 = v6454;

    // 0x180f70934: xor r8, rsi
    r8 = t60;

    // 0x180f70937: imul r8, rsi
    r8 = t61;

    // 0x180f7093b: mov rcx, r8
    rcx = v6465;

    // 0x180f7093e: shr rcx, 0x3c
    rcx = t62;

    // 0x180f70942: mov rdi, r8
    rdi = v6465;

    // 0x180f70945: shr rdi, 0x20
    rdi = t63;

    // 0x180f70949: shr rdi, cl
    rdi = t64;

    // 0x180f70950: add r11, rax
    r11 = v6402;

    // 0x180f70953: xor rdi, r8
    rdi = t65;

    // 0x180f70956: imul rdi, rsi
    rdi = t66;

    // 0x180f70964: mov rsi, r10
    rsi = v6454;

    // 0x180f70967: xor rsi, rax
    rsi = t67;

    // 0x180f7096a: imul rsi, rax
    rsi = t68;

    // 0x180f7096e: mov rcx, rsi
    rcx = v6528;

    // 0x180f70971: shr rcx, 0x3c
    rcx = t69;

    // 0x180f70975: mov r8, rsi
    r8 = v6528;

    // 0x180f70978: shr r8, 0x20
    r8 = t70;

    // 0x180f7097c: shr r8, cl
    r8 = t71;

    // 0x180f7097f: xor r8, rsi
    r8 = t72;

    // 0x180f70982: imul r8, rax
    r8 = t73;

    // 0x180f70989: mov r14, qword ptr [rbp - 0x60]
    r14 = v4180;

    // 0x180f709a8: xor rdi, r8
    rdi = t74;

    // 0x180f709b5: xor rax, rdi
    rax = t75;

    // 0x180f709bf: sete bl
    rbx = t76;

    // 0x180f709cf: mov rsi, r10
    rsi = v6454;

    // 0x180f709d2: xor rsi, rax
    rsi = t77;

    // 0x180f709d5: imul rsi, rax
    rsi = t78;

    // 0x180f709d9: mov rcx, rsi
    rcx = v6650;

    // 0x180f709dc: shr rcx, 0x3c
    rcx = t79;

    // 0x180f709e0: mov rdi, rsi
    rdi = v6650;

    // 0x180f709e3: shr rdi, 0x20
    rdi = t80;

    // 0x180f709e7: shr rdi, cl
    rdi = t81;

    // 0x180f709ea: xor rdi, rsi
    rdi = t82;

    // 0x180f709ed: imul rdi, rax
    rdi = t83;

    // 0x180f709f1: xor rdi, r8
    rdi = t84;

    // 0x180f70a00: xor rcx, rdi
    rcx = t85;

    // 0x180f70a0a: sete al
    rax = t86;

    // 0x180f70a0d: mov rdx, rax
    rdx = v6724;

    // 0x180f70a21: mov rsi, r10
    rsi = v6454;

    // 0x180f70a24: mov r15, r10
    r15 = v6454;

    // 0x180f70a27: xor rsi, rax
    rsi = t87;

    // 0x180f70a2a: imul rsi, rax
    rsi = t88;

    // 0x180f70a2e: mov rcx, rsi
    rcx = v6752;

    // 0x180f70a31: shr rcx, 0x3c
    rcx = t89;

    // 0x180f70a35: mov r10, rsi
    r10 = v6752;

    // 0x180f70a38: shr r10, 0x20
    r10 = t90;

    // 0x180f70a3c: shr r10, cl
    r10 = t91;

    // 0x180f70a3f: xor r10, rsi
    r10 = t92;

    // 0x180f70a42: imul r10, rax
    r10 = t93;

    // 0x180f70a46: mov edi, ebx
    rdi = t94;

    // 0x180f70a48: and dil, dl
    rdi = t95;

    // 0x180f70a4b: and dil, r14b
    rdi = t96;

    // 0x180f70a4e: xor r10, r8
    r10 = t97;

    // 0x180f70a5d: xor rcx, r10
    rcx = t98;

    // 0x180f70a67: sete al
    rax = t99;

    // 0x180f70a77: mov r10, r15
    r10 = v6743;

    // 0x180f70a7a: xor r10, rsi
    r10 = t100;

    // 0x180f70a7d: imul r10, rsi
    r10 = t101;

    // 0x180f70a81: mov rcx, r10
    rcx = v6863;

    // 0x180f70a84: shr rcx, 0x3c
    rcx = t102;

    // 0x180f70a88: mov rbx, r10
    rbx = v6863;

    // 0x180f70a8b: shr rbx, 0x20
    rbx = t103;

    // 0x180f70a8f: shr rbx, cl
    rbx = t104;

    // 0x180f70a92: xor rbx, r10
    rbx = t105;

    // 0x180f70a95: imul rbx, rsi
    rbx = t106;

    // 0x180f70a99: xor rbx, r8
    rbx = t107;

    // 0x180f70aa3: sub rbx, r11
    rbx = t108;

    // 0x180f70aa6: sub rbx, r9
    rbx = v6921;

    // 0x180f70ab3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3657;

    // 0x180f70ab7: mov r14, rdx
    r14 = v6939;

    // 0x180f70aba: xor r14, rsi
    r14 = t109;

    // 0x180f70abd: imul r14, rsi
    r14 = t110;

    // 0x180f70ac1: mov rcx, r14
    rcx = v6950;

    // 0x180f70ac4: shr rcx, 0x3c
    rcx = t111;

    // 0x180f70ac8: mov r10, r14
    r10 = v6950;

    // 0x180f70acb: shr r10, 0x20
    r10 = t112;

    // 0x180f70acf: shr r10, cl
    r10 = t113;

    // 0x180f70adc: add r8, rbx
    r8 = t114;

    // 0x180f70adf: xor r10, r14
    r10 = t115;

    // 0x180f70ae2: imul r10, rsi
    r10 = t116;

    // 0x180f70af0: mov rbx, rdx
    rbx = v6939;

    // 0x180f70af3: xor rbx, rsi
    rbx = t117;

    // 0x180f70af6: imul rbx, rsi
    rbx = t118;

    // 0x180f70afa: mov rcx, rbx
    rcx = v7011;

    // 0x180f70afd: shr rcx, 0x3c
    rcx = t119;

    // 0x180f70b01: mov r14, rbx
    r14 = v7011;

    // 0x180f70b04: shr r14, 0x20
    r14 = t120;

    // 0x180f70b08: shr r14, cl
    r14 = t121;

    // 0x180f70b0b: xor r14, rbx
    r14 = t122;

    // 0x180f70b0e: imul r14, rsi
    r14 = t123;

    // 0x180f70b12: xor r14, r10
    r14 = t124;

    // 0x180f70b1f: xor rbx, r14
    rbx = t125;

    // 0x180f70b2c: mov r12, rdx
    r12 = v6939;

    // 0x180f70b2f: xor r12, rsi
    r12 = t126;

    // 0x180f70b32: imul r12, rsi
    r12 = t127;

    // 0x180f70b36: mov rcx, r12
    rcx = v7078;

    // 0x180f70b39: shr rcx, 0x3c
    rcx = t128;

    // 0x180f70b3d: mov r14, r12
    r14 = v7078;

    // 0x180f70b40: shr r14, 0x20
    r14 = t129;

    // 0x180f70b44: shr r14, cl
    r14 = t130;

    // 0x180f70b47: xor r14, r12
    r14 = t131;

    // 0x180f70b4a: imul r14, rsi
    r14 = t132;

    // 0x180f70b4e: xor r14, r10
    r14 = t133;

    // 0x180f70b5b: mov r12, rdx
    r12 = v6939;

    // 0x180f70b5e: xor r12, rsi
    r12 = t134;

    // 0x180f70b61: imul r12, rsi
    r12 = t135;

    // 0x180f70b65: mov rcx, r12
    rcx = v7136;

    // 0x180f70b68: shr rcx, 0x3c
    rcx = t136;

    // 0x180f70b6c: mov r13, r12
    r13 = v7136;

    // 0x180f70b6f: shr r13, 0x20
    r13 = t137;

    // 0x180f70b73: shr r13, cl
    r13 = t138;

    // 0x180f70b80: xor rcx, r14
    rcx = t139;

    // 0x180f70b83: or rcx, rbx
    rcx = t140;

    // 0x180f70b86: xor r13, r12
    r13 = t141;

    // 0x180f70b89: imul r13, rsi
    r13 = t142;

    // 0x180f70b8d: xor r13, r10
    r13 = t143;

    // 0x180f70b9a: xor rsi, r13
    rsi = t144;

    // 0x180f70bac: mov r13, qword ptr [rbp - 0x10]
    r13 = v3917;

    // 0x180f70bb3: mov r12, qword ptr [rbp - 0x18]
    r12 = v2796;

    // 0x180f70bbe: add rdi, r11
    rdi = v6498;

    // 0x180f70bdf: or rsi, rcx
    rsi = t145;

    // 0x180f70be2: sete al
    rax = t146;

    // 0x180f70bef: mov r14, rdx
    r14 = v6939;

    // 0x180f70bf2: xor r14, rsi
    r14 = t147;

    // 0x180f70bf5: imul r14, rsi
    r14 = t148;

    // 0x180f70bf9: mov rcx, r14
    rcx = v7309;

    // 0x180f70bfc: shr rcx, 0x3c
    rcx = t149;

    // 0x180f70c00: mov rdx, r14
    rdx = v7309;

    // 0x180f70c03: shr rdx, 0x20
    rdx = t150;

    // 0x180f70c07: shr rdx, cl
    rdx = t151;

    // 0x180f70c0a: xor rdx, r14
    rdx = t152;

    // 0x180f70c0d: imul rdx, rsi
    rdx = t153;

    // 0x180f70c11: xor rdx, r10
    rdx = t154;

    // 0x180f70c1b: mov rcx, rdx
    rcx = v7349;

    // 0x180f70c1e: sub rcx, r11
    rcx = t155;

    // 0x180f70c21: sub rcx, r9
    rcx = v7369;

    // 0x180f70c24: sub rcx, r8
    rcx = v7377;

    // 0x180f70c27: sub rcx, rbx
    rcx = v7385;

    // 0x180f70c34: add rdx, rcx
    rdx = t156;

    // 0x180f70c3e: add rdi, rbx
    rdi = v7411;

    // 0x180f70c4c: add rdi, rdx
    rdi = v7419;

    // 0x180f70c59: imul rcx, qword ptr [rbp - 0x48]
    rcx = t157;

    // 0x180f70c5e: add rcx, qword ptr [rbp - 0x150]
    rcx = t158;

    // 0x180f70c65: mov r8, qword ptr [rbp - 0x158]
    r8 = v5065;

    // 0x180f70c6c: add r8, qword ptr [rbp - 0x160]
    r8 = t159;

    // 0x180f70c73: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5050;

    // 0x180f70c77: add rsi, qword ptr [rbp - 0x98]
    rsi = t160;

    // 0x180f70c7e: mov r10, qword ptr [rbp - 0x20]
    r10 = v6072;

    // 0x180f70c82: imul rcx, r10
    rcx = v7463;

    // 0x180f70c86: sub r8, rcx
    r8 = t161;

    // 0x180f70c89: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5176;

    // 0x180f70c90: sub rdx, rcx
    rdx = t162;

    // 0x180f70c93: add rsi, rcx
    rsi = t163;

    // 0x180f70c96: mov rcx, rsi
    rcx = v7515;

    // 0x180f70c99: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7210;

    // 0x180f70c9d: mov r9, qword ptr [rbp - 0x28]
    r9 = v6589;

    // 0x180f70ca1: or rsi, r9
    rsi = v7527;

    // 0x180f70ca8: mov r11, rsi
    r11 = v7529;

    // 0x180f70cab: mov r14, qword ptr [rbp - 0x58]
    r14 = v6432;

    // 0x180f70caf: or r11, r14
    r11 = v7549;

    // 0x180f70cb9: mov rsi, r8
    rsi = v7497;

    // 0x180f70cc0: sub rdx, rsi
    rdx = v7507;

    // 0x180f70cc3: add rcx, rsi
    rcx = v7523;

    // 0x180f70cd0: add rsi, rcx
    rsi = t164;

    // 0x180f70cd3: or rax, r15
    rax = v7265;

    // 0x180f70cda: mov r15, rax
    r15 = v7601;

    // 0x180f70ce1: add rsi, rdx
    rsi = v7593;

    // 0x180f70cf1: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3592;

    // 0x180f70cf8: mov r12, qword ptr [rbp - 0x80]
    r12 = v2953;

    // 0x180f70cfc: sub r8, r12
    r8 = t165;

    // 0x180f70cff: sub r8, rcx
    r8 = t166;

    // 0x180f70d02: mov r11, r8
    r11 = v7654;

    // 0x180f70d0f: add r8, r11
    r8 = t167;

    // 0x180f70d12: mov rax, qword ptr [rbp - 0x128]
    rax = v6825;

    // 0x180f70d19: or rax, qword ptr [rbp - 0x130]
    rax = t168;

    // 0x180f70d23: mov r11b, byte ptr [rbp - 3]
    r11 = t169;

    // 0x180f70d2a: or rax, qword ptr [rbp - 0x138]
    rax = t170;

    // 0x180f70d31: mov rax, qword ptr [rbp - 0x148]
    rax = v5808;

    // 0x180f70d38: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6024;

    // 0x180f70d3f: mov rax, qword ptr [rdx + rax]
    rax = v5667;

    // 0x180f70d60: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x180f70d6e: mov rdx, rax
    rdx = v7733;

    // 0x180f70d71: setne al
    rax = t171;

    // 0x180f70d74: or al, r11b
    rax = t172;

    // 0x180f70d77: and al, bl
    rax = t173;

    // 0x180f70d79: movzx eax, al
    rax = t174;

    // 0x180f70d7c: or rax, r15
    rax = v7777;

    // 0x180f70d7f: imul rax, r8
    rax = t175;

    // 0x180f70d93: add rsi, rax
    rsi = t176;

    // 0x180f70da8: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v3618;

    // 0x180f70daf: imul rsi, rbx
    rsi = t177;

    // 0x180f70db3: mov r13, r14
    r13 = v7549;

    // 0x180f70db6: mov rdx, r14
    rdx = v7549;

    // 0x180f70db9: or r13, r10
    r13 = v7491;

    // 0x180f70dbc: mov r15, r10
    r15 = v7491;

    // 0x180f70dbf: or r15, r9
    r15 = v7848;

    // 0x180f70dc2: mov rdi, r14
    rdi = v7549;

    // 0x180f70dc5: or rdi, r15
    rdi = v7850;

    // 0x180f70dc8: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3798;

    // 0x180f70dcf: or rdi, r8
    rdi = v7859;

    // 0x180f70dd2: or r8, qword ptr [rbp - 0xf0]
    r8 = v3502;

    // 0x180f70dd9: or r8, qword ptr [rbp - 0xf8]
    r8 = v3393;

    // 0x180f70de0: or r8, r13
    r8 = v7841;

    // 0x180f70de3: imul r8, rbx
    r8 = v7831;

    // 0x180f70df5: imul r11, r8
    r11 = t178;

    // 0x180f70df9: add r11, rsi
    r11 = t179;

    // 0x180f70dfc: imul r8, rcx
    r8 = t180;

    // 0x180f70e00: imul r10, rbx
    r10 = t181;

    // 0x180f70e0e: imul rcx, rbx
    rcx = t182;

    // 0x180f70e12: mov r12, qword ptr [rbp - 0x178]
    r12 = v5764;

    // 0x180f70e19: add r10, r12
    r10 = t183;

    // 0x180f70e1c: add r10, r8
    r10 = t184;

    // 0x180f70e1f: add rcx, r8
    rcx = t185;

    // 0x180f70e22: mov rax, qword ptr [rbp - 0x70]
    rax = v7529;

    // 0x180f70e2a: add r11, r10
    r11 = v7908;

    // 0x180f70e2d: sub rcx, r10
    rcx = v7948;

    // 0x180f70e30: mov r9, qword ptr [rbp - 0x78]
    r9 = v7601;

    // 0x180f70e38: add rcx, r11
    rcx = v7962;

    // 0x180f70e3b: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x180f70e46: mov bl, byte ptr [rbp - 1]
    rbx = t186;

    // 0x180f70e49: or bl, byte ptr [rbp - 4]
    rbx = t186;

    // 0x180f70e5a: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v3631;

    // 0x180f70e61: imul rsi, r14
    rsi = t187;

    // 0x180f70e6d: or r8, rdx
    r8 = v7839;

    // 0x180f70e7e: mov r11, r8
    r11 = v8040;

    // 0x180f70e85: add r11, rsi
    r11 = v8020;

    // 0x180f70e9e: imul rsi, r14
    rsi = t188;

    // 0x180f70ea2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3605;

    // 0x180f70ea9: add rcx, rsi
    rcx = t189;

    // 0x180f70eb6: add rsi, rcx
    rsi = t190;

    // 0x180f70eb9: mov rcx, r14
    rcx = v8018;

    // 0x180f70ebc: imul rcx, rbx
    rcx = t191;

    // 0x180f70ec0: add rsi, r8
    rsi = v8099;

    // 0x180f70ec3: add rcx, r8
    rcx = v8109;

    // 0x180f70eca: add r11, rsi
    r11 = v8052;

    // 0x180f70ecd: sub rcx, rsi
    rcx = v8121;

    // 0x180f70ed0: mov r14, r9
    r14 = v7978;

    // 0x180f70ed7: add rcx, r11
    rcx = v8133;

    // 0x180f70ee1: mov r9, qword ptr [rbp - 0x38]
    r9 = v3224;

    // 0x180f70ee5: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3644;

    // 0x180f70eec: sub rsi, r9
    rsi = v8176;

    // 0x180f70eef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7265;

    // 0x180f70ef6: or rcx, qword ptr [rbp - 0x28]
    rcx = v6589;

    // 0x180f70efa: or rcx, qword ptr [rbp - 0x30]
    rcx = v7427;

    // 0x180f70efe: or rcx, r13
    rcx = v7841;

    // 0x180f70f01: mov r11, qword ptr [rbp - 0x88]
    r11 = v3815;

    // 0x180f70f0b: mov rax, qword ptr [rbp - 0x50]
    rax = v7210;

    // 0x180f70f0f: or rcx, rax
    rcx = v8211;

    // 0x180f70f12: imul rcx, rsi
    rcx = v8178;

    // 0x180f70f16: add rcx, r9
    rcx = v8227;

    // 0x180f70f20: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2792;

    // 0x180f70f27: sub r12, rcx
    r12 = t192;

    // 0x180f70f2e: add r12, rcx
    r12 = v8250;

    // 0x180f70f38: mov r12, r10
    r12 = v7992;

    // 0x180f70f3b: or rdi, qword ptr [rbp - 0xf0]
    rdi = v7868;

    // 0x180f70f42: or rdi, qword ptr [rbp - 0xf8]
    rdi = v8285;

    // 0x180f70f57: mov r10, qword ptr [rbp - 0x80]
    r10 = v2953;

    // 0x180f70f5f: or rdi, rax
    rdi = v8292;

    // 0x180f70f62: imul rdi, r10
    rdi = v8303;

    // 0x180f70f90: add rdi, r8
    rdi = v8326;

    // 0x180f70fa5: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t193;

    // 0x180f70fb7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3670;

    // 0x180f70fbe: imul rsi, r8
    rsi = t194;

    // 0x180f70fc2: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v5138;

    // 0x180f70fc9: add rsi, rdi
    rsi = t195;

    // 0x180f70fcc: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8391;

    // 0x180f70fd1: add rdi, r8
    rdi = t196;

    // 0x180f70fd4: sub rdi, rsi
    rdi = t197;

    // 0x180f70fdf: mov r8, rdi
    r8 = v8419;

    // 0x180f70fe2: add rcx, qword ptr [rbp - 0x1b0]
    rcx = t198;

    // 0x180f70fe9: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v5157;

    // 0x180f70ff0: sub rdi, rsi
    rdi = t199;

    // 0x180f70ff3: add rcx, rsi
    rcx = t200;

    // 0x180f70ff6: sub rdi, r8
    rdi = v8435;

    // 0x180f70ff9: add rcx, r8
    rcx = v8443;

    // 0x180f71000: add rcx, rdi
    rcx = v8459;

    // 0x180f71015: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2794;

    // 0x180f7101c: imul rcx, r8
    rcx = t201;

    // 0x180f71023: or r15, qword ptr [rbp - 0x58]
    r15 = v8498;

    // 0x180f71027: or r15, rax
    r15 = v8505;

    // 0x180f7102a: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3055;

    // 0x180f71031: imul rdi, r15
    rdi = v8519;

    // 0x180f71035: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4896;

    // 0x180f7103c: sub rsi, rdi
    rsi = t202;

    // 0x180f7103f: add rdi, rcx
    rdi = t203;

    // 0x180f7104c: add rcx, rdi
    rcx = t204;

    // 0x180f71053: add rcx, rsi
    rcx = v8545;

    // 0x180f71061: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4835;

    // 0x180f71068: lea rcx, [rsi + r8]
    rcx = t205;

    // 0x180f7106c: imul r13, rcx
    r13 = v8585;

    // 0x180f7107e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4927;

    // 0x180f71085: add rsi, rdx
    rsi = t206;

    // 0x180f71088: sub rsi, r13
    rsi = t207;

    // 0x180f7108b: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v5195;

    // 0x180f71092: sub rdi, r13
    rdi = t208;

    // 0x180f71095: add r13, rcx
    r13 = t209;

    // 0x180f71098: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7529;

    // 0x180f710a0: sub rdi, rsi
    rdi = v8617;

    // 0x180f710a3: add r13, rsi
    r13 = v8625;

    // 0x180f710b0: add rcx, r13
    rcx = t210;

    // 0x180f710b7: add rcx, rdi
    rcx = v8657;

    // 0x180f710d0: mov rcx, qword ptr [rbp - 0x218]
    rcx = v2974;

    // 0x180f710d7: add rcx, rdx
    rcx = t211;

    // 0x180f710da: mov rsi, qword ptr [rbp - 0x220]
    rsi = v3076;

    // 0x180f710e1: imul rsi, r15
    rsi = v8704;

    // 0x180f710e5: sub rcx, rsi
    rcx = t212;

    // 0x180f710e8: add rsi, rax
    rsi = t213;

    // 0x180f710f5: add rax, rsi
    rax = t214;

    // 0x180f710fc: add rax, rcx
    rax = v8728;

    // 0x180f710ff: pshufd xmm1, xmm0, 0xee
    zmm1 = t215;

    // 0x180f71104: movq r8, xmm0
    r8 = t216;

    // 0x180f71109: mov r9, r8
    r9 = v8751;

    // 0x180f7110c: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v3696;

    // 0x180f71113: sub r9, r13
    r9 = v8753;

    // 0x180f71116: movq r10, xmm1
    r10 = t217;

    // 0x180f7111b: mov r11, r10
    r11 = v8765;

    // 0x180f7111e: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3683;

    // 0x180f71125: sbb r11, rdi
    r11 = t218;

    // 0x180f71128: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2796;

    // 0x180f71131: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3917;

    // 0x180f71146: add r9, r13
    r9 = v8755;

    // 0x180f71154: mov rax, qword ptr [rbp - 0x48]
    rax = v7705;

    // 0x180f71158: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3224;

    // 0x180f7115c: sub rax, rcx
    rax = v8852;

    // 0x180f71163: imul edi, dword ptr [rbp - 0xb8], 0x919bfa11
    rdi = t219;

    // 0x180f7116d: sub rdi, rcx
    rdi = v8869;

    // 0x180f71170: add rcx, rax
    rcx = v8864;

    // 0x180f71173: sub rdi, rax
    rdi = v8873;

    // 0x180f7117a: add rdi, rcx
    rdi = v8881;

    // 0x180f71187: imul rax, qword ptr [rbp - 0xc8]
    rax = t220;

    // 0x180f7118f: imul r15, qword ptr [rbp - 0x228]
    r15 = v3097;

    // 0x180f71197: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4808;

    // 0x180f7119e: sub rcx, r15
    rcx = t221;

    // 0x180f711a1: add r15, rax
    r15 = t222;

    // 0x180f711ae: add rax, r15
    rax = t223;

    // 0x180f711b5: add rax, rcx
    rax = v8939;

    // 0x180f711f8: sub rax, r8
    rax = t224;

    // 0x180f711fb: sbb r13, r10
    r13 = t225;

    // 0x180f71208: add r15, rax
    r15 = t226;

    // 0x180f71215: adc rax, r13
    rax = t227;

    // 0x180f71220: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3815;

    // 0x180f71227: imul rax, rcx
    rax = v9038;

    // 0x180f7122b: imul r15, rcx
    r15 = v9028;

    // 0x180f7122f: add r8, r15
    r8 = t228;

    // 0x180f71232: adc r10, rax
    r10 = t229;

    // 0x180f71235: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2829;

    // 0x180f71246: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6214;

    // 0x180f71257: neg r15
    r15 = t230;

    // 0x180f71260: sbb r14, rax
    r14 = t231;

    // 0x180f71263: mov rdx, qword ptr [rbp - 0x210]
    rdx = v3722;

    // 0x180f7126a: mov rsi, rdx
    rsi = v9142;

    // 0x180f7126d: sub rsi, r8
    rsi = t232;

    // 0x180f71270: mov r13, qword ptr [rbp - 0x108]
    r13 = v3709;

    // 0x180f71277: sbb r13, r10
    r13 = t233;

    // 0x180f7127a: imul r13, rcx
    r13 = v9156;

    // 0x180f7127e: imul rsi, rcx
    rsi = v9146;

    // 0x180f71282: mov rbx, r8
    rbx = v9067;

    // 0x180f71285: mov r12, r8
    r12 = v9067;

    // 0x180f71288: add rbx, rsi
    rbx = t234;

    // 0x180f7128b: mov r11, r10
    r11 = v9075;

    // 0x180f7128e: adc r11, r13
    r11 = t235;

    // 0x180f71291: mov eax, dword ptr [rbp - 0x64]
    rax = t236;

    // 0x180f71294: and al, byte ptr [rbp - 2]
    rax = t237;

    // 0x180f71297: mov r8, qword ptr [rbp - 0x60]
    r8 = v4180;

    // 0x180f7129b: and al, r8b
    rax = t238;

    // 0x180f712a1: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6724;

    // 0x180f712b2: mov rax, rcx
    rax = v9233;

    // 0x180f712b5: sub r15, rsi
    r15 = t239;

    // 0x180f712b8: sbb r14, r13
    r14 = t240;

    // 0x180f712bb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x180f712d1: add rbx, r15
    rbx = v9176;

    // 0x180f712d4: adc r11, r14
    r11 = t241;

    // 0x180f712e1: mov rax, rdx
    rax = v9142;

    // 0x180f712f5: add rdx, r9
    rdx = v9299;

    // 0x180f712f8: mov r9, qword ptr [rbp - 0x108]
    r9 = v3709;

    // 0x180f71303: add r9, rdx
    r9 = v9310;

    // 0x180f71306: sub rax, r12
    rax = t242;

    // 0x180f71309: sbb r9, r10
    r9 = t243;

    // 0x180f71313: sub rax, rsi
    rax = t244;

    // 0x180f71316: sbb r9, r13
    r9 = t245;

    // 0x180f71319: sub rax, r15
    rax = v9359;

    // 0x180f7131c: sbb r9, r14
    r9 = t246;

    // 0x180f7131f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8799;

    // 0x180f7132b: add rax, rbx
    rax = v9279;

    // 0x180f7132e: adc r9, r11
    r9 = t247;

    // 0x180f71331: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8951;

    // 0x180f7134a: mov r12, rcx
    r12 = v9258;

    // 0x180f71357: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3577;

    // 0x180f71383: mov r9, qword ptr [rbp - 0x40]
    r9 = v3605;

    // 0x180f71392: mov r13, qword ptr [rbp - 0x88]
    r13 = v3815;

    // 0x180f71399: imul rax, r13
    rax = v9466;

    // 0x180f7139d: mov r11, qword ptr [rbp - 0x170]
    r11 = v7349;

    // 0x180f713a4: add r11, r9
    r11 = t248;

    // 0x180f713a7: sub r11, rdx
    r11 = v9508;

    // 0x180f713aa: add rdx, rsi
    rdx = v9456;

    // 0x180f713bd: mov r10, qword ptr [rbp - 0x20]
    r10 = v6072;

    // 0x180f713c1: imul rdi, r10
    rdi = v9542;

    // 0x180f713cb: add rsi, qword ptr [rbp - 0x188]
    rsi = t249;

    // 0x180f713d2: mov r14, qword ptr [rbp - 0x58]
    r14 = v6432;

    // 0x180f713da: sub rsi, rcx
    rsi = v9572;

    // 0x180f713e7: add r8, rsi
    r8 = t250;

    // 0x180f713ed: mov r15, qword ptr [rbp - 0x50]
    r15 = v7210;

    // 0x180f713f5: mov rax, qword ptr [rbp - 0x48]
    rax = v7705;

    // 0x180f713f9: sub rax, rdi
    rax = t251;

    // 0x180f713fc: sub rax, rcx
    rax = v9620;

    // 0x180f713ff: sub rax, r8
    rax = v9628;

    // 0x180f71402: mov rsi, rax
    rsi = v9636;

    // 0x180f7140f: add rax, rsi
    rax = t252;

    // 0x180f71412: add rdi, rcx
    rdi = v9604;

    // 0x180f71415: add rdi, r8
    rdi = v9656;

    // 0x180f71425: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7601;

    // 0x180f7142d: add rcx, rax
    rcx = v9674;

    // 0x180f71461: add rax, rcx
    rax = v9730;

    // 0x180f71476: add rax, r11
    rax = t253;

    // 0x180f7148b: add rcx, rax
    rcx = v9767;

    // 0x180f714a0: imul r11, r13
    r11 = v9794;

    // 0x180f714ae: imul rcx, r13
    rcx = v9800;

    // 0x180f714bf: imul rax, r10
    rax = v9808;

    // 0x180f714d7: sub rcx, rdx
    rcx = v9820;

    // 0x180f714ec: sub rcx, rsi
    rcx = v9842;

    // 0x180f71500: sub rcx, rdi
    rcx = v9864;

    // 0x180f71514: mov rcx, r11
    rcx = v9796;

    // 0x180f7151d: add rcx, rdx
    rcx = v9918;

    // 0x180f71520: add rcx, rsi
    rcx = v9926;

    // 0x180f71523: add rcx, rdi
    rcx = v9934;

    // 0x180f71526: add rcx, r8
    rcx = v9942;

    // 0x180f71544: pop rbp
    rbp = v2057;

    // 0x1809d8d96: mov rbp, rsp
    rbp = v9989;

    // 0x1809d8da0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v8356;

    // 0x1809d8da8: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9688;

    // 0x1809d8dba: mov rax, rcx
    rax = v10011;

    // 0x1809d8dc8: mov r15, rcx
    r15 = v10011;

    // 0x1809d8dcb: mov rsi, rcx
    rsi = v10011;

    // 0x1809d8e17: mov r8, rcx
    r8 = v10156;

    // 0x1809d8e2b: mov rdi, rdx
    rdi = v10013;

    // 0x1809d8e2e: mov rcx, rsi
    rcx = v10041;

    // 0x1809d8e44: imul rdx, r8
    rdx = v10202;

    // 0x1809d8e9a: imul r14, rsi
    r14 = v10304;

    // 0x1809d8eb0: mov r10, rcx
    r10 = v10333;

    // 0x1809d8eb3: mov r13, qword ptr [r12 + 0x78]
    r13 = v7984;

    // 0x1809d8ec2: imul rcx, r13
    rcx = t254;

    // 0x1809d8ed7: mov rsi, rcx
    rsi = v10341;

    // 0x1809d8eda: mov r8, rcx
    r8 = v10341;

    // 0x1809d8edd: xor rsi, rdx
    rsi = t255;

    // 0x1809d8ee0: imul rsi, rdx
    rsi = t256;

    // 0x1809d8ee4: mov rcx, rsi
    rcx = v10369;

    // 0x1809d8ee7: shr rcx, 0x3c
    rcx = t257;

    // 0x1809d8eeb: mov rax, rsi
    rax = v10369;

    // 0x1809d8eee: shr rax, 0x20
    rax = t258;

    // 0x1809d8ef2: shr rax, cl
    rax = t259;

    // 0x1809d8eff: mov r9, r8
    r9 = v10360;

    // 0x1809d8f02: mov r11, r8
    r11 = v10360;

    // 0x1809d8f05: xor r9, rdi
    r9 = t260;

    // 0x1809d8f08: imul r9, rdi
    r9 = t261;

    // 0x1809d8f0c: mov rcx, r9
    rcx = v10411;

    // 0x1809d8f0f: shr rcx, 0x3c
    rcx = t262;

    // 0x1809d8f13: mov r8, r9
    r8 = v10411;

    // 0x1809d8f16: shr r8, 0x20
    r8 = t263;

    // 0x1809d8f1a: shr r8, cl
    r8 = t264;

    // 0x1809d8f1d: xor rax, rsi
    rax = t265;

    // 0x1809d8f20: imul rax, rdx
    rax = t266;

    // 0x1809d8f24: xor r8, r9
    r8 = t267;

    // 0x1809d8f27: imul r8, rdi
    r8 = t268;

    // 0x1809d8f2b: xor rax, r8
    rax = t269;

    // 0x1809d8f38: xor rdx, rax
    rdx = t270;

    // 0x1809d8f45: mov r9, r11
    r9 = v10402;

    // 0x1809d8f4c: mov rsi, r11
    rsi = v10402;

    // 0x1809d8f4f: xor rsi, rax
    rsi = t271;

    // 0x1809d8f52: imul rsi, rax
    rsi = t272;

    // 0x1809d8f56: mov rcx, rsi
    rcx = v10502;

    // 0x1809d8f59: shr rcx, 0x3c
    rcx = t273;

    // 0x1809d8f5d: mov rdi, rsi
    rdi = v10502;

    // 0x1809d8f60: shr rdi, 0x20
    rdi = t274;

    // 0x1809d8f64: shr rdi, cl
    rdi = t275;

    // 0x1809d8f67: xor rdi, rsi
    rdi = t276;

    // 0x1809d8f6a: imul rdi, rax
    rdi = t277;

    // 0x1809d8f6e: xor rdi, r8
    rdi = t278;

    // 0x1809d8f71: mov r11, r8
    r11 = v10458;

    // 0x1809d8f82: xor rcx, rdi
    rcx = t279;

    // 0x1809d8f96: mov r8, r10
    r8 = v10335;

    // 0x1809d8f9f: or rcx, rdx
    rcx = t280;

    // 0x1809d8fa2: sete sil
    rsi = t281;

    // 0x1809d8fb0: mov rdi, r9
    rdi = v10480;

    // 0x1809d8fb3: xor rdi, rdx
    rdi = t282;

    // 0x1809d8fb6: imul rdi, rdx
    rdi = t283;

    // 0x1809d8fba: mov rcx, rdi
    rcx = v10633;

    // 0x1809d8fbd: shr rcx, 0x3c
    rcx = t284;

    // 0x1809d8fc1: mov r9, rdi
    r9 = v10633;

    // 0x1809d8fc4: shr r9, 0x20
    r9 = t285;

    // 0x1809d8fc8: shr r9, cl
    r9 = t286;

    // 0x1809d8fcb: xor r9, rdi
    r9 = t287;

    // 0x1809d8fce: imul r9, rdx
    r9 = t288;

    // 0x1809d8fd2: xor r9, r11
    r9 = t289;

    // 0x1809d8fe7: sete dl
    rdx = t290;

    // 0x1809d8fea: and edx, esi
    rdx = t291;

    // 0x1809d8ffa: imul rcx, rdx
    rcx = t292;

    // 0x1809d8ffe: add rcx, qword ptr [r12 + 0x50]
    rcx = t293;

    // 0x1809d900e: mov rdx, qword ptr [r12]
    rdx = v7720;

    // 0x1809d9019: mov rdx, qword ptr [r12 + 8]
    rdx = v7625;

    // 0x1809d9022: mov rdx, qword ptr [r12 + 0x38]
    rdx = v7808;

    // 0x1809d902e: mov rbx, qword ptr [r12 + 0x80]
    rbx = v8155;

    // 0x1809d903d: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v8231;

    // 0x1809d904c: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v8264;

    // 0x1809d905b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v8471;

    // 0x1809d906a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v8557;

    // 0x1809d9079: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8901;

    // 0x1809d9093: imul r11, r13
    r11 = t294;

    // 0x1809d90a1: and rcx, r11
    rcx = t295;

    // 0x1809d90a4: lea rdx, [rax + r11]
    rdx = v10861;

    // 0x1809d90b2: and rdx, r13
    rdx = t296;

    // 0x1809d90b5: mov rsi, rax
    rsi = v10857;

    // 0x1809d90b8: mov r14, rax
    r14 = v10857;

    // 0x1809d90c3: mov rax, r11
    rax = v10861;

    // 0x1809d90c6: shr rax, 0x29
    rax = t297;

    // 0x1809d90cd: adc esi, eax
    rsi = t298;

    // 0x1809d90cf: shl rsi, 0x29
    rsi = t299;

    // 0x1809d90d3: or rsi, rdx
    rsi = t300;

    // 0x1809d90dd: mov rcx, r15
    rcx = v10947;

    // 0x1809d90e0: sub rcx, rsi
    rcx = t301;

    // 0x1809d90e3: mov r9, qword ptr [rbp - 0x40]
    r9 = v10156;

    // 0x1809d90e7: imul rcx, r9
    rcx = v10951;

    // 0x1809d90ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10011;

    // 0x1809d90fe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10054;

    // 0x1809d910c: mov rcx, r14
    rcx = v10887;

    // 0x1809d9112: imul rcx, r9
    rcx = v11018;

    // 0x1809d9116: mov rsi, rdi
    rsi = v10818;

    // 0x1809d9119: sub rsi, rdx
    rsi = t302;

    // 0x1809d911f: sub rsi, rcx
    rsi = t303;

    // 0x1809d912e: mov rcx, r8
    rcx = v11060;

    // 0x1809d9134: add r11, r8
    r11 = v10861;

    // 0x1809d9137: and r11, r13
    r11 = t304;

    // 0x1809d9141: adc r8d, eax
    r8 = t305;

    // 0x1809d9144: shl r8, 0x29
    r8 = t306;

    // 0x1809d9148: or r8, r11
    r8 = t307;

    // 0x1809d9155: imul rax, rbx
    rax = t308;

    // 0x1809d915f: lea edx, [r10 + rax]
    rdx = t309;

    // 0x1809d9163: mov rcx, rax
    rcx = v11137;

    // 0x1809d9166: mov edi, edx
    rdi = t309;

    // 0x1809d9168: sub edx, r14d
    rdx = t309;

    // 0x1809d916b: sub edx, r14d
    rdx = t309;

    // 0x1809d916e: mov r11, r15
    r11 = v10947;

    // 0x1809d9171: sub r11, r8
    r11 = t310;

    // 0x1809d9174: imul r11, r9
    r11 = v11175;

    // 0x1809d9184: and edi, r13d
    rdi = t311;

    // 0x1809d9187: and edx, r13d
    rdx = t312;

    // 0x1809d9197: mov esi, ecx
    rsi = t313;

    // 0x1809d9199: mov r9, rcx
    r9 = v11153;

    // 0x1809d91a3: shr esi, 0xd
    rsi = t314;

    // 0x1809d91a6: add r15d, esi
    r15 = t314;

    // 0x1809d91bc: seta r12b
    r12 = t315;

    // 0x1809d91c8: add r15d, r12d
    r15 = t316;

    // 0x1809d91cb: mov edi, r15d
    rdi = t316;

    // 0x1809d91ce: and edi, r13d
    rdi = t317;

    // 0x1809d91d1: sub r15d, ecx
    r15 = t316;

    // 0x1809d91d4: sub r15d, eax
    r15 = t316;

    // 0x1809d91d7: and r13d, r15d
    r13 = t318;

    // 0x1809d91da: shl r15d, 0xd
    r15 = t319;

    // 0x1809d91de: or r15d, edx
    r15 = t320;

    // 0x1809d91e5: mov edx, r9d
    rdx = t321;

    // 0x1809d91e8: shr edx, 0x1a
    rdx = t322;

    // 0x1809d91f2: seta bl
    rbx = t323;

    // 0x1809d91f5: add esi, r12d
    rsi = t324;

    // 0x1809d91fe: sete sil
    rsi = t325;

    // 0x1809d9202: and r12b, sil
    r12 = t326;

    // 0x1809d9205: or r12b, bl
    r12 = t327;

    // 0x1809d9223: add dl, r10b
    rdx = t328;

    // 0x1809d9226: add dl, r12b
    rdx = t329;

    // 0x1809d9229: sub dl, al
    rdx = t329;

    // 0x1809d922b: movzx eax, dl
    rax = t330;

    // 0x1809d922e: shl eax, 0x1a
    rax = t331;

    // 0x1809d9231: and r15d, 0x3ffffff
    r15 = t332;

    // 0x1809d9238: or r15d, eax
    r15 = t333;

    // 0x1809d923f: mov r8, qword ptr [rbp - 0x18]
    r8 = v10011;

    // 0x1809d9258: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10054;

    // 0x1809d9272: mov r10, qword ptr [rbp - 0x50]
    r10 = v10695;

    // 0x1809d9276: imul rax, r10
    rax = t334;

    // 0x1809d9284: mov rcx, r12
    rcx = v11626;

    // 0x1809d9287: sub rcx, rax
    rcx = t335;

    // 0x1809d928a: add rax, r15
    rax = t336;

    // 0x1809d928d: mov r11, qword ptr [rbp - 0x40]
    r11 = v10156;

    // 0x1809d9291: imul rcx, r11
    rcx = v11636;

    // 0x1809d92a8: mov rax, r8
    rax = v11560;

    // 0x1809d92b6: mov rcx, rdi
    rcx = v11581;

    // 0x1809d92c6: imul rax, r10
    rax = t337;

    // 0x1809d92ca: add r15, rax
    r15 = t338;

    // 0x1809d92cd: sub r12, rax
    r12 = t339;

    // 0x1809d92da: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10402;

    // 0x1809d92de: xor rsi, rax
    rsi = t340;

    // 0x1809d92e1: imul rsi, rax
    rsi = t341;

    // 0x1809d92e5: mov rcx, rsi
    rcx = v11764;

    // 0x1809d92e8: shr rcx, 0x3c
    rcx = t342;

    // 0x1809d92ec: mov rdx, rsi
    rdx = v11764;

    // 0x1809d92ef: shr rdx, 0x20
    rdx = t343;

    // 0x1809d92f3: shr rdx, cl
    rdx = t344;

    // 0x1809d92f6: xor rdx, rsi
    rdx = t345;

    // 0x1809d92f9: mov r8, rdx
    r8 = v11793;

    // 0x1809d9306: mov r9, qword ptr [rbp - 0x10]
    r9 = v11060;

    // 0x1809d930a: mov rdi, r9
    rdi = v11804;

    // 0x1809d930d: xor rdi, rdx
    rdi = v11802;

    // 0x1809d9314: mov rcx, rdi
    rcx = v11815;

    // 0x1809d931b: mov rsi, rdi
    rsi = v11815;

    // 0x1809d9325: imul r8, rax
    r8 = t346;

    // 0x1809d9329: xor r8, qword ptr [rbp - 0x38]
    r8 = t347;

    // 0x1809d9342: mov rdi, r9
    rdi = v11804;

    // 0x1809d9345: mov r14, r9
    r14 = v11804;

    // 0x1809d9348: xor rdi, rdx
    rdi = v11877;

    // 0x1809d934f: mov rcx, rdi
    rcx = v11890;

    // 0x1809d9356: mov rax, rdi
    rax = v11890;

    // 0x1809d9374: mov rdi, r9
    rdi = v11804;

    // 0x1809d9377: xor rdi, rdx
    rdi = v11937;

    // 0x1809d937e: mov rcx, rdi
    rcx = v11948;

    // 0x1809d9385: mov r9, rdi
    r9 = v11948;

    // 0x1809d93b3: mov rdi, r11
    rdi = v11652;

    // 0x1809d93b6: imul r12, r11
    r12 = v11745;

    // 0x1809d93c4: add rax, r8
    rax = t348;

    // 0x1809d93c7: imul rax, r10
    rax = t349;

    // 0x1809d93cd: mov r8, r11
    r8 = v11652;

    // 0x1809d93d0: mov r13, qword ptr [rbp - 0x28]
    r13 = v10180;

    // 0x1809d93e1: sub r11, rax
    r11 = t350;

    // 0x1809d93eb: imul r11, rdi
    r11 = v12048;

    // 0x1809d9402: mov r9, r14
    r9 = v11881;

    // 0x1809d9405: xor r9, rdi
    r9 = v12089;

    // 0x1809d940c: mov rcx, r9
    rcx = v12100;

    // 0x1809d9413: mov r10, r9
    r10 = v12100;

    // 0x1809d9442: mov r8, rdi
    r8 = v12163;

    // 0x1809d9453: mov r9, r14
    r9 = v11881;

    // 0x1809d9456: xor r9, rdx
    r9 = v12183;

    // 0x1809d945d: mov rcx, r9
    rcx = v12194;

    // 0x1809d9464: mov rdi, r9
    rdi = v12194;

    // 0x1809d947c: add r11, rax
    r11 = t351;

    // 0x1809d947f: mov rax, rdi
    rax = v12234;

    // 0x1809d9482: sub rax, r11
    rax = t352;

    // 0x1809d948f: add r10, rax
    r10 = t353;

    // 0x1809d949c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10857;

    // 0x1809d94a0: mov rsi, rdi
    rsi = v12282;

    // 0x1809d94a3: xor rsi, rdx
    rsi = v12280;

    // 0x1809d94aa: mov rcx, rsi
    rcx = v12293;

    // 0x1809d94b1: mov rax, rsi
    rax = v12293;

    // 0x1809d94bf: add r10, r11
    r10 = v12252;

    // 0x1809d94d3: mov r9, rdi
    r9 = v12282;

    // 0x1809d94d6: xor r9, rsi
    r9 = v12345;

    // 0x1809d94dd: mov rcx, r9
    rcx = v12356;

    // 0x1809d94e4: mov rdx, r9
    rdx = v12356;

    // 0x1809d9502: mov r9, rdi
    r9 = v12282;

    // 0x1809d9505: xor r9, rsi
    r9 = v12403;

    // 0x1809d950c: mov rcx, r9
    rcx = v12414;

    // 0x1809d9513: mov rbx, r9
    rbx = v12414;

    // 0x1809d954d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10253;

    // 0x1809d955e: sub r8, r10
    r8 = t354;

    // 0x1809d9568: imul r8, rdx
    r8 = v12505;

    // 0x1809d9580: mov rbx, rdi
    rbx = v12282;

    // 0x1809d9583: xor rbx, r9
    rbx = v12550;

    // 0x1809d958a: mov rcx, rbx
    rcx = v12561;

    // 0x1809d9591: mov r14, rbx
    r14 = v12561;

    // 0x1809d959b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10792;

    // 0x1809d95d5: mov r13, rsi
    r13 = v12654;

    // 0x1809d95e6: mov r9, rdi
    r9 = v12282;

    // 0x1809d95e9: xor r9, rdx
    r9 = v12674;

    // 0x1809d95f0: mov rcx, r9
    rcx = v12685;

    // 0x1809d95f7: mov rsi, r9
    rsi = v12685;

    // 0x1809d960f: mov rax, rsi
    rax = v12725;

    // 0x1809d9612: sub rax, r10
    rax = t355;

    // 0x1809d9615: sub rax, r8
    rax = t356;

    // 0x1809d9622: add rdi, rax
    rdi = t357;

    // 0x1809d962f: mov r11, qword ptr [rbp - 0x58]
    r11 = v10844;

    // 0x1809d9633: mov rbx, r11
    rbx = v12773;

    // 0x1809d9636: xor rbx, r9
    rbx = v12771;

    // 0x1809d963d: mov rcx, rbx
    rcx = v12784;

    // 0x1809d9644: mov rdx, rbx
    rdx = v12784;

    // 0x1809d965b: mov r15, r11
    r15 = v12773;

    // 0x1809d965e: xor r15, r14
    r15 = v12820;

    // 0x1809d9665: mov rcx, r15
    rcx = v12831;

    // 0x1809d966c: mov rbx, r15
    rbx = v12831;

    // 0x1809d968e: mov r14, r11
    r14 = v12773;

    // 0x1809d9691: xor r14, r9
    r14 = v12882;

    // 0x1809d9698: mov rcx, r14
    rcx = v12893;

    // 0x1809d969f: mov r15, r14
    r15 = v12893;

    // 0x1809d96d1: lea r9, [r8 + rdi]
    r9 = v12526;

    // 0x1809d96d5: add r9, r10
    r9 = t358;

    // 0x1809d96d8: mov rax, qword ptr [rbp - 0x28]
    rax = v10180;

    // 0x1809d96de: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10335;

    // 0x1809d96ef: sub r14, r9
    r14 = t359;

    // 0x1809d96f2: add r9, qword ptr [rbp - 0xb8]
    r9 = t360;

    // 0x1809d9700: add r9, r14
    r9 = v12995;

    // 0x1809d9714: mov rax, r11
    rax = v12773;

    // 0x1809d9717: xor rax, r12
    rax = v13026;

    // 0x1809d971e: mov rcx, rax
    rcx = v13037;

    // 0x1809d9725: mov r13, rax
    r13 = v13037;

    // 0x1809d9759: mov r12, r11
    r12 = v12773;

    // 0x1809d975c: xor r12, rax
    r12 = v13110;

    // 0x1809d9763: mov rcx, r12
    rcx = v13121;

    // 0x1809d976a: mov r13, r12
    r13 = v13121;

    // 0x1809d9784: sub r13, r10
    r13 = t361;

    // 0x1809d9787: sub r13, r8
    r13 = t362;

    // 0x1809d978a: sub r13, rdi
    r13 = v13185;

    // 0x1809d978d: sub r13, r14
    r13 = v13193;

    // 0x1809d979a: add rax, r13
    rax = t363;

    // 0x1809d97a1: add rax, r9
    rax = v13009;

    // 0x1809d97a4: mov rdi, rax
    rdi = v13223;

    // 0x1809d97ab: or rsi, rbx
    rsi = v13003;

    // 0x1809d97bf: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v12630;

    // 0x1809d97d4: or rdx, rsi
    rdx = v13244;

    // 0x1809d97f6: add rdx, rcx
    rdx = v13322;

    // 0x1809d97f9: imul rdx, qword ptr [rbp - 0x80]
    rdx = t364;

    // 0x1809d97fe: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9452;

    // 0x1809d980c: mov rdx, rcx
    rdx = v13336;

    // 0x1809d980f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10126;

    // 0x1809d9816: or rcx, rax
    rcx = v13255;

    // 0x1809d9819: or rcx, qword ptr [rbp - 0x18]
    rcx = v12513;

    // 0x1809d9824: or rcx, rsi
    rcx = v13371;

    // 0x1809d9827: or rcx, qword ptr [rbp - 0x40]
    rcx = v13389;

    // 0x1809d982b: mov r12, qword ptr [rbp - 0x20]
    r12 = v12163;

    // 0x1809d982f: or rcx, r12
    rcx = v13396;

    // 0x1809d9843: imul rax, rcx
    rax = v13423;

    // 0x1809d9854: mov rax, qword ptr [rbp - 0x90]
    rax = v10831;

    // 0x1809d985b: imul rcx, rax
    rcx = v13439;

    // 0x1809d9863: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10766;

    // 0x1809d986a: sub rax, rcx
    rax = t365;

    // 0x1809d9871: add rax, rcx
    rax = v13456;

    // 0x1809d9882: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10180;

    // 0x1809d9889: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10337;

    // 0x1809d9890: sub rax, rcx
    rax = t366;

    // 0x1809d989d: add rsi, rax
    rsi = t367;

    // 0x1809d98a0: mov rbx, rsi
    rbx = v13512;

    // 0x1809d98b6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11153;

    // 0x1809d98bd: imul edx, esi
    rdx = t368;

    // 0x1809d98c0: lea r8d, [rax + rdx]
    r8 = t369;

    // 0x1809d98c4: add r8d, 0xc93f4e41
    r8 = t370;

    // 0x1809d98dc: mov r15, r11
    r15 = v12773;

    // 0x1809d98df: sub r10, r11
    r10 = v13576;

    // 0x1809d98e2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10695;

    // 0x1809d98e6: imul r10, rdi
    r10 = t371;

    // 0x1809d98ea: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11060;

    // 0x1809d98ee: sub rdx, r11
    rdx = v13594;

    // 0x1809d98f1: sub rdx, r10
    rdx = t372;

    // 0x1809d98f4: mov rax, rdx
    rax = v13604;

    // 0x1809d98f7: mov r9, qword ptr [rbp - 0x30]
    r9 = v12056;

    // 0x1809d98fb: imul rax, r9
    rax = v13612;

    // 0x1809d98ff: add r10, rax
    r10 = t373;

    // 0x1809d9902: sub rdx, rax
    rdx = t374;

    // 0x1809d9913: add r11, qword ptr [rbp - 0x38]
    r11 = t375;

    // 0x1809d9917: mov rdx, rdi
    rdx = v13588;

    // 0x1809d991a: imul r11, rdi
    r11 = t376;

    // 0x1809d991e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12234;

    // 0x1809d9922: sub rdi, r11
    rdi = t377;

    // 0x1809d992f: add rax, rdi
    rax = t378;

    // 0x1809d9936: add r11, qword ptr [rbp - 0xb8]
    r11 = t379;

    // 0x1809d993d: add r11, rax
    r11 = v13687;

    // 0x1809d9944: mov rax, rdx
    rax = v13657;

    // 0x1809d9947: mov rdi, rbx
    rdi = v13520;

    // 0x1809d994a: imul rdi, rdx
    rdi = t380;

    // 0x1809d9958: imul rbx, r8
    rbx = t381;

    // 0x1809d995c: mov rdx, rsi
    rdx = v13546;

    // 0x1809d995f: add rdx, rbx
    rdx = t382;

    // 0x1809d9962: imul rdx, rax
    rdx = t383;

    // 0x1809d9977: imul r8, rax
    r8 = t384;

    // 0x1809d997b: lea rax, [rcx + rdi]
    rax = t385;

    // 0x1809d9983: mov r13, rdi
    r13 = v13718;

    // 0x1809d998a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10857;

    // 0x1809d998e: sub rsi, rax
    rsi = t386;

    // 0x1809d999b: lea rcx, [rsi + rax]
    rcx = t387;

    // 0x1809d999f: imul rcx, r9
    rcx = v13797;

    // 0x1809d99ad: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t388;

    // 0x1809d99b9: sub rbx, rdx
    rbx = t389;

    // 0x1809d99bc: lea r14, [rbx + rdi]
    r14 = t390;

    // 0x1809d99c0: imul r14, r9
    r14 = v13828;

    // 0x1809d99ce: add rdi, r8
    rdi = t391;

    // 0x1809d99d1: imul rdi, r9
    rdi = v13836;

    // 0x1809d99d5: sub rax, rcx
    rax = t392;

    // 0x1809d99d8: mov rdx, rax
    rdx = v13848;

    // 0x1809d99db: sub rdx, r13
    rdx = t393;

    // 0x1809d99e2: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10779;

    // 0x1809d99e9: lea r11, [rbx + r9]
    r11 = t394;

    // 0x1809d99ed: sub r11, r14
    r11 = t395;

    // 0x1809d99f4: add r15, r10
    r15 = v13620;

    // 0x1809d99fb: neg r10
    r10 = t396;

    // 0x1809d99fe: mov r15, r12
    r15 = v13403;

    // 0x1809d9a0c: mov r9, qword ptr [rbp - 0x10]
    r9 = v13628;

    // 0x1809d9a10: sub r9, r15
    r9 = v13930;

    // 0x1809d9a17: mov r13, r9
    r13 = v13932;

    // 0x1809d9a1a: mov r9, qword ptr [rbp - 0x18]
    r9 = v12513;

    // 0x1809d9a1e: imul r13, r9
    r13 = v13951;

    // 0x1809d9a26: sub r10, r15
    r10 = v13905;

    // 0x1809d9a29: sub r10, r13
    r10 = t397;

    // 0x1809d9a2c: mov r15, qword ptr [rbp - 0x40]
    r15 = v12654;

    // 0x1809d9a3e: sub r13, qword ptr [rbp - 0x28]
    r13 = t398;

    // 0x1809d9a46: sub r8, rdi
    r8 = t399;

    // 0x1809d9a51: sub r8, r12
    r8 = v14006;

    // 0x1809d9a5e: add r12, r8
    r12 = t400;

    // 0x1809d9a61: imul r12, r9
    r12 = v14039;

    // 0x1809d9a69: sub r8, r12
    r8 = t401;

    // 0x1809d9a76: add r9, r8
    r9 = t402;

    // 0x1809d9a81: mov r9, r15
    r9 = v13986;

    // 0x1809d9a84: or r9, qword ptr [rbp - 0x18]
    r9 = v12513;

    // 0x1809d9a88: add rsi, rax
    rsi = t403;

    // 0x1809d9a8b: sub rax, qword ptr [rbp - 0xc8]
    rax = t404;

    // 0x1809d9a92: add rax, qword ptr [rbp - 0xd8]
    rax = t405;

    // 0x1809d9a99: sub rax, qword ptr [rbp - 0x60]
    rax = t406;

    // 0x1809d9a9d: add rcx, qword ptr [rbp - 0x70]
    rcx = t407;

    // 0x1809d9aa1: sub rsi, rdx
    rsi = v14104;

    // 0x1809d9aa4: sub rax, rdx
    rax = v14128;

    // 0x1809d9aa7: add rcx, rdx
    rcx = v14136;

    // 0x1809d9aaa: imul rsi, r9
    rsi = v14144;

    // 0x1809d9aae: sub rax, rsi
    rax = t408;

    // 0x1809d9ab1: add rcx, rsi
    rcx = t409;

    // 0x1809d9abe: add rdx, rcx
    rdx = t410;

    // 0x1809d9ac1: mov r15, qword ptr [rbp - 0xe8]
    r15 = v13244;

    // 0x1809d9acc: add rdx, rax
    rdx = v14190;

    // 0x1809d9acf: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9452;

    // 0x1809d9ae5: imul rax, qword ptr [rbp - 0x98]
    rax = t411;

    // 0x1809d9aed: add rax, qword ptr [rbp - 0xa0]
    rax = t412;

    // 0x1809d9afe: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t413;

    // 0x1809d9b06: add rcx, rbx
    rcx = t414;

    // 0x1809d9b09: sub rcx, r14
    rcx = t415;

    // 0x1809d9b0c: sub rcx, r11
    rcx = v14253;

    // 0x1809d9b0f: imul rcx, r9
    rcx = v14261;

    // 0x1809d9b13: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10805;

    // 0x1809d9b1a: mov edx, esi
    rdx = t416;

    // 0x1809d9b1c: add rdx, rbx
    rdx = t417;

    // 0x1809d9b1f: add rax, r14
    rax = t418;

    // 0x1809d9b22: sub rdx, r14
    rdx = t419;

    // 0x1809d9b25: add rax, r11
    rax = v14286;

    // 0x1809d9b28: sub rdx, r11
    rdx = v14294;

    // 0x1809d9b2b: add rax, rcx
    rax = t420;

    // 0x1809d9b2e: sub rdx, rcx
    rdx = t421;

    // 0x1809d9b35: add rdx, rax
    rdx = v14318;

    // 0x1809d9b4a: imul rax, qword ptr [rbp - 0xb0]
    rax = t422;

    // 0x1809d9b52: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13405;

    // 0x1809d9b59: imul rax, rcx
    rax = v14359;

    // 0x1809d9b5d: add rax, qword ptr [rbp - 0x48]
    rax = t423;

    // 0x1809d9b73: imul rax, rcx
    rax = v14388;

    // 0x1809d9b84: imul rcx, rsi
    rcx = v14273;

    // 0x1809d9bac: add rcx, rax
    rcx = v14425;

    // 0x1809d9baf: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t424;

    // 0x1809d9bbf: mov rax, qword ptr [rbp - 0x80]
    rax = v13441;

    // 0x1809d9bcb: mov rax, qword ptr [rbp - 0x58]
    rax = v13886;

    // 0x1809d9bcf: add rax, qword ptr [rbp - 0x90]
    rax = v14463;

    // 0x1809d9bd6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13955;

    // 0x1809d9bda: add rax, rdx
    rax = t425;

    // 0x1809d9bdd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13932;

    // 0x1809d9be1: sub rcx, rdx
    rcx = t426;

    // 0x1809d9be4: add rax, r10
    rax = v14475;

    // 0x1809d9be7: sub rcx, r10
    rcx = v14485;

    // 0x1809d9bee: add rcx, rax
    rcx = v14493;

    // 0x1809d9c03: add rax, qword ptr [rbp - 0x28]
    rax = t427;

    // 0x1809d9c07: add rax, r13
    rax = v14534;

    // 0x1809d9c41: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14080;

    // 0x1809d9c45: sub r8, rdx
    r8 = v14062;

    // 0x1809d9c52: add rax, r8
    rax = t428;

    // 0x1809d9c59: add rdi, qword ptr [rbp - 0x100]
    rdi = t429;

    // 0x1809d9c60: add rdi, qword ptr [rbp - 0x20]
    rdi = v14627;

    // 0x1809d9c64: add rdi, qword ptr [rbp - 0x50]
    rdi = t430;

    // 0x1809d9c68: add rdi, rdx
    rdi = v14643;

    // 0x1809d9c6b: add rdi, rax
    rdi = v14651;

    // 0x1809d9c78: add rax, rdi
    rax = t431;

    // 0x1809d9c7b: add rax, qword ptr [rbp - 0x68]
    rax = t432;

    // 0x1809d9c86: pop rbp
    rbp = v9984;

    // 0x1803fcb96: mov rsp, r12
    rsp = v14212;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13332;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13470;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14204;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14338;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14369;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14404;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14435;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14450;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8669;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8740;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14513;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9417;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t433;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803fcba6: call qword ptr [rax + 0x10]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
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
    *(uint8_t*)0x7fff001fee7f = t441;
    *(uint8_t*)0x7fff001fee7e = t442;
    *(uint8_t*)0x7fff001fee7d = t443;
    *(uint8_t*)0x7fff001fee7c = t444;
    *(uint8_t*)0x7fff001fee7b = t445;
    *(uint8_t*)0x7fff001fee7a = t446;
    *(uint8_t*)0x7fff001fee79 = t447;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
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
    *(uint8_t*)0x7fff001feebf = t455;
    *(uint8_t*)0x7fff001feebe = t456;
    *(uint8_t*)0x7fff001feebd = t457;
    *(uint8_t*)0x7fff001feebc = t458;
    *(uint8_t*)0x7fff001feebb = t459;
    *(uint8_t*)0x7fff001feeba = t460;
    *(uint8_t*)0x7fff001feeb9 = t461;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t462;
    *(uint8_t*)0x7fff001feec6 = t463;
    *(uint8_t*)0x7fff001feec5 = t464;
    *(uint8_t*)0x7fff001feec4 = t465;
    *(uint8_t*)0x7fff001feec3 = t466;
    *(uint8_t*)0x7fff001feec2 = t467;
    *(uint8_t*)0x7fff001feec1 = t468;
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
    *(uint8_t*)0x7fff001feee7 = t469;
    *(uint8_t*)0x7fff001feee6 = t470;
    *(uint8_t*)0x7fff001feee5 = t471;
    *(uint8_t*)0x7fff001feee4 = t472;
    *(uint8_t*)0x7fff001feee3 = t473;
    *(uint8_t*)0x7fff001feee2 = t474;
    *(uint8_t*)0x7fff001feee1 = t475;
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
    *(uint8_t*)0x7fff001feeff = t476;
    *(uint8_t*)0x7fff001feefe = t477;
    *(uint8_t*)0x7fff001feefd = t478;
    *(uint8_t*)0x7fff001feefc = t479;
    *(uint8_t*)0x7fff001feefb = t480;
    *(uint8_t*)0x7fff001feefa = t481;
    *(uint8_t*)0x7fff001feef9 = t482;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t483;
    *(uint8_t*)0x7fff001fef0e = t484;
    *(uint8_t*)0x7fff001fef0d = t485;
    *(uint8_t*)0x7fff001fef0c = t486;
    *(uint8_t*)0x7fff001fef0b = t487;
    *(uint8_t*)0x7fff001fef0a = t488;
    *(uint8_t*)0x7fff001fef09 = t489;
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
    *(uint8_t*)0x7fff001fef37 = t490;
    *(uint8_t*)0x7fff001fef36 = t491;
    *(uint8_t*)0x7fff001fef35 = t492;
    *(uint8_t*)0x7fff001fef34 = t493;
    *(uint8_t*)0x7fff001fef33 = t494;
    *(uint8_t*)0x7fff001fef32 = t495;
    *(uint8_t*)0x7fff001fef31 = t496;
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
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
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
    *(uint8_t*)0x7fff001fef7f = t504;
    *(uint8_t*)0x7fff001fef7e = t505;
    *(uint8_t*)0x7fff001fef7d = t506;
    *(uint8_t*)0x7fff001fef7c = t507;
    *(uint8_t*)0x7fff001fef7b = t508;
    *(uint8_t*)0x7fff001fef7a = t509;
    *(uint8_t*)0x7fff001fef79 = t510;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t511;
    *(uint8_t*)0x7fff001fefbe = t512;
    *(uint8_t*)0x7fff001fefbd = t513;
    *(uint8_t*)0x7fff001fefbc = t514;
    *(uint8_t*)0x7fff001fefbb = t515;
    *(uint8_t*)0x7fff001fefba = t516;
    *(uint8_t*)0x7fff001fefb9 = t517;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e636e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bca44d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bca45e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f6fcc4: push rbp
    *(uint8_t*)0x7fff001fee37 = t511;
    *(uint8_t*)0x7fff001fee36 = t512;
    *(uint8_t*)0x7fff001fee35 = t513;
    *(uint8_t*)0x7fff001fee34 = t514;
    *(uint8_t*)0x7fff001fee33 = t515;
    *(uint8_t*)0x7fff001fee32 = t516;
    *(uint8_t*)0x7fff001fee31 = t517;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f6fcf1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1452a530aace6d27;

    // 0x180f6fcf4: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180f6fd04: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1452a530aace6d28;

    // 0x180f6fd1e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t518;
    *(uint8_t*)0x7fff001fee26 = t519;
    *(uint8_t*)0x7fff001fee25 = t520;
    *(uint8_t*)0x7fff001fee24 = t521;
    *(uint8_t*)0x7fff001fee23 = t522;
    *(uint8_t*)0x7fff001fee22 = t523;
    *(uint8_t*)0x7fff001fee21 = t524;
    *(uint64_t*)0x7fff001fee20 = v2845;

    // 0x180f6fd25: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2829;

    // 0x180f6fd46: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2884;

    // 0x180f6fd5e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t525;
    *(uint8_t*)0x7fff001fed6e = t526;
    *(uint8_t*)0x7fff001fed6d = t527;
    *(uint8_t*)0x7fff001fed6c = t528;
    *(uint8_t*)0x7fff001fed6b = t529;
    *(uint8_t*)0x7fff001fed6a = t530;
    *(uint8_t*)0x7fff001fed69 = t531;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x180f6fd79: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t532;
    *(uint8_t*)0x7fff001fed76 = t533;
    *(uint8_t*)0x7fff001fed75 = t534;
    *(uint8_t*)0x7fff001fed74 = t535;
    *(uint8_t*)0x7fff001fed73 = t536;
    *(uint8_t*)0x7fff001fed72 = t537;
    *(uint8_t*)0x7fff001fed71 = t538;
    *(uint64_t*)0x7fff001fed70 = v2932;

    // 0x180f6fd96: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2953;

    // 0x180f6fdaa: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x55;
    *(uint8_t*)0x7fff001fec1e = 0x38;
    *(uint8_t*)0x7fff001fec1d = 0x24;
    *(uint8_t*)0x7fff001fec1c = 0xb4;
    *(uint8_t*)0x7fff001fec1b = 0xa5;
    *(uint8_t*)0x7fff001fec1a = 0x4f;
    *(uint8_t*)0x7fff001fec19 = 0xc8;
    *(uint64_t*)0x7fff001fec18 = v2974;

    // 0x180f6fdcc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t539;
    *(uint8_t*)0x7fff001fed66 = t540;
    *(uint8_t*)0x7fff001fed65 = t541;
    *(uint8_t*)0x7fff001fed64 = t542;
    *(uint8_t*)0x7fff001fed63 = t543;
    *(uint8_t*)0x7fff001fed62 = t544;
    *(uint8_t*)0x7fff001fed61 = t545;
    *(uint64_t*)0x7fff001fed60 = v3003;

    // 0x180f6fde7: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t546;
    *(uint8_t*)0x7fff001fed36 = t547;
    *(uint8_t*)0x7fff001fed35 = t548;
    *(uint8_t*)0x7fff001fed34 = t549;
    *(uint8_t*)0x7fff001fed33 = t550;
    *(uint8_t*)0x7fff001fed32 = t551;
    *(uint8_t*)0x7fff001fed31 = t552;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x180f6fdfc: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t553;
    *(uint8_t*)0x7fff001fec2e = t554;
    *(uint8_t*)0x7fff001fec2d = t555;
    *(uint8_t*)0x7fff001fec2c = t556;
    *(uint8_t*)0x7fff001fec2b = t557;
    *(uint8_t*)0x7fff001fec2a = t558;
    *(uint8_t*)0x7fff001fec29 = t559;
    *(uint64_t*)0x7fff001fec28 = v3055;

    // 0x180f6fe0e: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t560;
    *(uint8_t*)0x7fff001fec16 = t561;
    *(uint8_t*)0x7fff001fec15 = t562;
    *(uint8_t*)0x7fff001fec14 = t563;
    *(uint8_t*)0x7fff001fec13 = t564;
    *(uint8_t*)0x7fff001fec12 = t565;
    *(uint8_t*)0x7fff001fec11 = t566;
    *(uint64_t*)0x7fff001fec10 = v3076;

    // 0x180f6fe20: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t567;
    *(uint8_t*)0x7fff001fec0e = t568;
    *(uint8_t*)0x7fff001fec0d = t569;
    *(uint8_t*)0x7fff001fec0c = t570;
    *(uint8_t*)0x7fff001fec0b = t571;
    *(uint8_t*)0x7fff001fec0a = t572;
    *(uint8_t*)0x7fff001fec09 = t573;
    *(uint64_t*)0x7fff001fec08 = v3097;

    // 0x180f6fe2e: cmp rdx, rdi
    *(bytes<0>*)<sym> = t574;

    // 0x180f6fe31: adc r8d, 0
    *(bytes<0>*)<sym> = t575;

    // 0x180f6fe58: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x180f6feb0: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x180f6fed2: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3317;

    // 0x180f6fee3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3339;

    // 0x180f6ff0c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3393;

    // 0x180f6ff20: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3224;

    // 0x180f6ff46: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3375;

    // 0x180f6ff5c: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3502;

    // 0x180f6ffa7: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x11;
    *(uint8_t*)0x7fff001fed26 = 0xa4;
    *(uint8_t*)0x7fff001fed25 = 0x50;
    *(uint8_t*)0x7fff001fed24 = 0x96;
    *(uint8_t*)0x7fff001fed23 = 0x7c;
    *(uint8_t*)0x7fff001fed22 = 0x68;
    *(uint8_t*)0x7fff001fed21 = 0xc9;
    *(uint64_t*)0x7fff001fed20 = v3577;

    // 0x180f6ffb6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t576;
    *(uint8_t*)0x7fff001fed96 = t577;
    *(uint8_t*)0x7fff001fed95 = t578;
    *(uint8_t*)0x7fff001fed94 = t579;
    *(uint8_t*)0x7fff001fed93 = t580;
    *(uint8_t*)0x7fff001fed92 = t581;
    *(uint8_t*)0x7fff001fed91 = t582;
    *(uint64_t*)0x7fff001fed90 = v3592;

    // 0x180f6ffc1: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3605;

    // 0x180f6ffc9: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t583;
    *(uint8_t*)0x7fff001fec66 = t584;
    *(uint8_t*)0x7fff001fec65 = t585;
    *(uint8_t*)0x7fff001fec64 = t586;
    *(uint8_t*)0x7fff001fec63 = t587;
    *(uint8_t*)0x7fff001fec62 = t588;
    *(uint8_t*)0x7fff001fec61 = t589;
    *(uint64_t*)0x7fff001fec60 = v3618;

    // 0x180f6ffd7: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t590;
    *(uint8_t*)0x7fff001fec4e = t591;
    *(uint8_t*)0x7fff001fec4d = t592;
    *(uint8_t*)0x7fff001fec4c = t593;
    *(uint8_t*)0x7fff001fec4b = t594;
    *(uint8_t*)0x7fff001fec4a = t595;
    *(uint8_t*)0x7fff001fec49 = t596;
    *(uint64_t*)0x7fff001fec48 = v3631;

    // 0x180f6ffe5: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t597;
    *(uint8_t*)0x7fff001fec46 = t598;
    *(uint8_t*)0x7fff001fec45 = t599;
    *(uint8_t*)0x7fff001fec44 = t600;
    *(uint8_t*)0x7fff001fec43 = t601;
    *(uint8_t*)0x7fff001fec42 = t602;
    *(uint8_t*)0x7fff001fec41 = t603;
    *(uint64_t*)0x7fff001fec40 = v3644;

    // 0x180f6fff3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t604;
    *(uint8_t*)0x7fff001fedbe = t605;
    *(uint8_t*)0x7fff001fedbd = t606;
    *(uint8_t*)0x7fff001fedbc = t607;
    *(uint8_t*)0x7fff001fedbb = t608;
    *(uint8_t*)0x7fff001fedba = t609;
    *(uint8_t*)0x7fff001fedb9 = t610;
    *(uint64_t*)0x7fff001fedb8 = v3657;

    // 0x180f6fffe: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t611;
    *(uint8_t*)0x7fff001fed7e = t612;
    *(uint8_t*)0x7fff001fed7d = t613;
    *(uint8_t*)0x7fff001fed7c = t614;
    *(uint8_t*)0x7fff001fed7b = t615;
    *(uint8_t*)0x7fff001fed7a = t616;
    *(uint8_t*)0x7fff001fed79 = t617;
    *(uint64_t*)0x7fff001fed78 = v3670;

    // 0x180f7000c: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3683;

    // 0x180f7001a: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3696;

    // 0x180f70028: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3709;

    // 0x180f70036: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3722;

    // 0x180f7004d: mov word ptr [r14 + r8], r15w
    *(uint16_t*)0x7fff001fed10 = 0x2864;

    // 0x180f70068: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f7006e: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3798;

    // 0x180f7008e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3815;

    // 0x180f700a6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3855;

    // 0x180f700cb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe9f7f255aaa08c28;

    // 0x180f70140: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3917;

    // 0x180f7014a: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t618;
    *(uint8_t*)0x7fff001fedee = t619;
    *(uint8_t*)0x7fff001feded = t620;
    *(uint8_t*)0x7fff001fedec = t621;
    *(uint8_t*)0x7fff001fedeb = t622;
    *(uint8_t*)0x7fff001fedea = t623;
    *(uint8_t*)0x7fff001fede9 = t624;
    *(uint64_t*)0x7fff001fede8 = v3590;

    // 0x180f70158: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed17 = t625;
    *(uint8_t*)0x7fff001fed16 = t626;
    *(uint8_t*)0x7fff001fed15 = t627;
    *(uint8_t*)0x7fff001fed14 = t628;
    *(uint8_t*)0x7fff001fed13 = t629;
    *(uint8_t*)0x7fff001fed12 = t630;
    *(uint8_t*)0x7fff001fed11 = t631;
    *(uint64_t*)0x7fff001fed10 = v4052;

    // 0x180f70198: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xeb7a29f6ffb77657;

    // 0x180f7019b: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180f701ab: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xeb7a29f6ffb77658;

    // 0x180f70205: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4180;

    // 0x180f70239: movdqu xmm0, xmmword ptr [rax + r10]
    *(bytes<0>*)<sym> = t632;

    // 0x180f702d1: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4468;

    // 0x180f702f5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4514;

    // 0x180f7037f: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0xe;
    *(uint8_t*)0x7fff001fec5e = 0x7d;
    *(uint8_t*)0x7fff001fec5d = 0xc9;
    *(uint8_t*)0x7fff001fec5c = 0xdf;
    *(uint8_t*)0x7fff001fec5b = 0xc6;
    *(uint8_t*)0x7fff001fec5a = 0x44;
    *(uint8_t*)0x7fff001fec59 = 0x5;
    *(uint64_t*)0x7fff001fec58 = v4678;

    // 0x180f703a1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t633;
    *(uint8_t*)0x7fff001fed4e = t634;
    *(uint8_t*)0x7fff001fed4d = t635;
    *(uint8_t*)0x7fff001fed4c = t636;
    *(uint8_t*)0x7fff001fed4b = t637;
    *(uint8_t*)0x7fff001fed4a = t638;
    *(uint8_t*)0x7fff001fed49 = t639;
    *(uint64_t*)0x7fff001fed48 = v4724;

    // 0x180f703ee: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t640;
    *(uint8_t*)0x7fff001fed66 = t641;
    *(uint8_t*)0x7fff001fed65 = t642;
    *(uint8_t*)0x7fff001fed64 = t643;
    *(uint8_t*)0x7fff001fed63 = t644;
    *(uint8_t*)0x7fff001fed62 = t645;
    *(uint8_t*)0x7fff001fed61 = t646;
    *(uint64_t*)0x7fff001fed60 = v4808;

    // 0x180f70411: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0xf0;
    *(uint8_t*)0x7fff001fec7e = 0x82;
    *(uint8_t*)0x7fff001fec7d = 0xed;
    *(uint8_t*)0x7fff001fec7c = 0x3e;
    *(uint8_t*)0x7fff001fec7b = 0x7;
    *(uint8_t*)0x7fff001fec7a = 0xa4;
    *(uint8_t*)0x7fff001fec79 = 0x90;
    *(uint64_t*)0x7fff001fec78 = v4835;

    // 0x180f70440: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t647;
    *(uint8_t*)0x7fff001fed76 = t648;
    *(uint8_t*)0x7fff001fed75 = t649;
    *(uint8_t*)0x7fff001fed74 = t650;
    *(uint8_t*)0x7fff001fed73 = t651;
    *(uint8_t*)0x7fff001fed72 = t652;
    *(uint8_t*)0x7fff001fed71 = t653;
    *(uint64_t*)0x7fff001fed70 = v4896;

    // 0x180f70452: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t654;
    *(uint8_t*)0x7fff001fed8e = t655;
    *(uint8_t*)0x7fff001fed8d = t656;
    *(uint8_t*)0x7fff001fed8c = t657;
    *(uint8_t*)0x7fff001fed8b = t658;
    *(uint8_t*)0x7fff001fed8a = t659;
    *(uint8_t*)0x7fff001fed89 = t660;
    *(uint64_t*)0x7fff001fed88 = v4927;

    // 0x180f704a7: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v5001;

    // 0x180f704b5: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t661;
    *(uint8_t*)0x7fff001fecd6 = t662;
    *(uint8_t*)0x7fff001fecd5 = t663;
    *(uint8_t*)0x7fff001fecd4 = t664;
    *(uint8_t*)0x7fff001fecd3 = t665;
    *(uint8_t*)0x7fff001fecd2 = t666;
    *(uint8_t*)0x7fff001fecd1 = t667;
    *(uint64_t*)0x7fff001fecd0 = v5021;

    // 0x180f704cd: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t668;
    *(uint8_t*)0x7fff001fedc6 = t669;
    *(uint8_t*)0x7fff001fedc5 = t670;
    *(uint8_t*)0x7fff001fedc4 = t671;
    *(uint8_t*)0x7fff001fedc3 = t672;
    *(uint8_t*)0x7fff001fedc2 = t673;
    *(uint8_t*)0x7fff001fedc1 = t674;
    *(uint64_t*)0x7fff001fedc0 = v5050;

    // 0x180f704d4: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t675;
    *(uint8_t*)0x7fff001fecde = t676;
    *(uint8_t*)0x7fff001fecdd = t677;
    *(uint8_t*)0x7fff001fecdc = t678;
    *(uint8_t*)0x7fff001fecdb = t679;
    *(uint8_t*)0x7fff001fecda = t680;
    *(uint8_t*)0x7fff001fecd9 = t681;
    *(uint64_t*)0x7fff001fecd8 = v5065;

    // 0x180f704e1: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t682;
    *(uint8_t*)0x7fff001fece6 = t683;
    *(uint8_t*)0x7fff001fece5 = t684;
    *(uint8_t*)0x7fff001fece4 = t685;
    *(uint8_t*)0x7fff001fece3 = t686;
    *(uint8_t*)0x7fff001fece2 = t687;
    *(uint8_t*)0x7fff001fece1 = t688;
    *(uint64_t*)0x7fff001fece0 = v5084;

    // 0x180f70504: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t689;
    *(uint8_t*)0x7fff001fec86 = t690;
    *(uint8_t*)0x7fff001fec85 = t691;
    *(uint8_t*)0x7fff001fec84 = t692;
    *(uint8_t*)0x7fff001fec83 = t693;
    *(uint8_t*)0x7fff001fec82 = t694;
    *(uint8_t*)0x7fff001fec81 = t695;
    *(uint64_t*)0x7fff001fec80 = v5121;

    // 0x180f70511: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t696;
    *(uint8_t*)0x7fff001fec96 = t697;
    *(uint8_t*)0x7fff001fec95 = t698;
    *(uint8_t*)0x7fff001fec94 = t699;
    *(uint8_t*)0x7fff001fec93 = t700;
    *(uint8_t*)0x7fff001fec92 = t701;
    *(uint8_t*)0x7fff001fec91 = t702;
    *(uint64_t*)0x7fff001fec90 = v5138;

    // 0x180f7051b: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t703;
    *(uint8_t*)0x7fff001fec8e = t704;
    *(uint8_t*)0x7fff001fec8d = t705;
    *(uint8_t*)0x7fff001fec8c = t706;
    *(uint8_t*)0x7fff001fec8b = t707;
    *(uint8_t*)0x7fff001fec8a = t708;
    *(uint8_t*)0x7fff001fec89 = t709;
    *(uint64_t*)0x7fff001fec88 = v5157;

    // 0x180f70525: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t710;
    *(uint8_t*)0x7fff001fecce = t711;
    *(uint8_t*)0x7fff001feccd = t712;
    *(uint8_t*)0x7fff001feccc = t713;
    *(uint8_t*)0x7fff001feccb = t714;
    *(uint8_t*)0x7fff001fecca = t715;
    *(uint8_t*)0x7fff001fecc9 = t716;
    *(uint64_t*)0x7fff001fecc8 = v5176;

    // 0x180f7052f: mov qword ptr [rbp - 0x1c8], r13
    *(uint8_t*)0x7fff001fec6f = t717;
    *(uint8_t*)0x7fff001fec6e = t718;
    *(uint8_t*)0x7fff001fec6d = t719;
    *(uint8_t*)0x7fff001fec6c = t720;
    *(uint8_t*)0x7fff001fec6b = t721;
    *(uint8_t*)0x7fff001fec6a = t722;
    *(uint8_t*)0x7fff001fec69 = t723;
    *(uint64_t*)0x7fff001fec68 = v5195;

    // 0x180f70550: mov r10d, esi
    *(bytes<0>*)<sym> = t724;

    // 0x180f70553: and r10d, edi
    *(bytes<0>*)<sym> = t725;

    // 0x180f70556: lea r12d, [rsi + 0x40]
    *(bytes<0>*)<sym> = t726;

    // 0x180f7055a: and r12d, edi
    *(bytes<0>*)<sym> = t727;

    // 0x180f70567: mov esi, r13d
    *(bytes<0>*)<sym> = t728;

    // 0x180f7056a: and esi, edi
    *(bytes<0>*)<sym> = t729;

    // 0x180f7056c: cmp r12d, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x180f7056f: adc r13d, 0
    *(bytes<0>*)<sym> = t731;

    // 0x180f70573: and edi, r13d
    *(bytes<0>*)<sym> = t732;

    // 0x180f70584: cmp edi, esi
    *(bytes<0>*)<sym> = t733;

    // 0x180f70598: movzx edi, r10w
    *(bytes<0>*)<sym> = t734;
    *(bytes<0>*)<sym> = t735;

    // 0x180f705e2: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed1f = v3740;
    *(uint8_t*)0x7fff001fed1e = v3741;
    *(uint8_t*)0x7fff001fed1d = v3742;
    *(uint8_t*)0x7fff001fed1c = v3743;
    *(uint8_t*)0x7fff001fed1b = v3744;
    *(uint8_t*)0x7fff001fed1a = v3745;
    *(uint8_t*)0x7fff001fed19 = v3746;
    *(uint8_t*)0x7fff001fed18 = v3747;
    *(uint8_t*)0x7fff001fed17 = v4076;
    *(uint8_t*)0x7fff001fed16 = v4077;
    *(uint8_t*)0x7fff001fed15 = v4078;
    *(uint8_t*)0x7fff001fed14 = v4079;
    *(uint8_t*)0x7fff001fed13 = v4080;
    *(uint8_t*)0x7fff001fed12 = v4081;
    *(uint8_t*)0x7fff001fed11 = v4082;
    *(uint128_t*)0x7fff001fed10 = v4364;

    // 0x180f70643: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed10 = 0x8f0fb75c;

    // 0x180f7068e: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed17 = t736;
    *(uint8_t*)0x7fff001fed16 = t737;
    *(uint8_t*)0x7fff001fed15 = t738;
    *(uint8_t*)0x7fff001fed14 = t739;
    *(uint8_t*)0x7fff001fed13 = t740;
    *(uint8_t*)0x7fff001fed12 = t741;
    *(uint8_t*)0x7fff001fed11 = t742;
    *(uint64_t*)0x7fff001fed10 = v5667;

    // 0x180f706ed: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t743;
    *(uint8_t*)0x7fff001fecbe = t744;
    *(uint8_t*)0x7fff001fecbd = t745;
    *(uint8_t*)0x7fff001fecbc = t746;
    *(uint8_t*)0x7fff001fecbb = t747;
    *(uint8_t*)0x7fff001fecba = t748;
    *(uint8_t*)0x7fff001fecb9 = t749;
    *(uint64_t*)0x7fff001fecb8 = v5764;

    // 0x180f70711: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xed;
    *(uint64_t*)0x7fff001fece8 = v5808;

    // 0x180f70762: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x3c;
    *(uint8_t*)0x7fff001fec76 = 0xee;
    *(uint8_t*)0x7fff001fec75 = 0x6a;
    *(uint8_t*)0x7fff001fec74 = 0xac;
    *(uint8_t*)0x7fff001fec73 = 0xab;
    *(uint8_t*)0x7fff001fec72 = 0x95;
    *(uint8_t*)0x7fff001fec71 = 0x41;
    *(uint64_t*)0x7fff001fec70 = v5900;

    // 0x180f707c8: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6024;

    // 0x180f707f3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6072;

    // 0x180f70817: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x688028ff71130e2f;

    // 0x180f70820: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180f70861: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x21cb97157861e137;

    // 0x180f7086b: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6214;

    // 0x180f708b7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x187811cdc0c78f10;

    // 0x180f708c1: mov dword ptr [rbp - 0xd4], esi
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180f708f6: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x53;
    *(uint8_t*)0x7fff001fec9e = 0x70;
    *(uint8_t*)0x7fff001fec9d = 0x9d;
    *(uint8_t*)0x7fff001fec9c = 0x84;
    *(uint8_t*)0x7fff001fec9b = 0x86;
    *(uint8_t*)0x7fff001fec9a = 0xc4;
    *(uint8_t*)0x7fff001fec99 = 0xf5;
    *(uint64_t*)0x7fff001fec98 = v6384;

    // 0x180f7091c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6432;

    // 0x180f709a0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6589;

    // 0x180f709b8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t750;
    *(uint8_t*)0x7fff001fecfe = t751;
    *(uint8_t*)0x7fff001fecfd = t752;
    *(uint8_t*)0x7fff001fecfc = t753;
    *(uint8_t*)0x7fff001fecfb = t754;
    *(uint8_t*)0x7fff001fecfa = t755;
    *(uint8_t*)0x7fff001fecf9 = t756;
    *(uint64_t*)0x7fff001fecf8 = v6615;

    // 0x180f709c2: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t757;
    *(uint8_t*)0x7fff001fee2e = t757;

    // 0x180f70a03: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t758;
    *(uint8_t*)0x7fff001fed06 = t759;
    *(uint8_t*)0x7fff001fed05 = t760;
    *(uint8_t*)0x7fff001fed04 = t761;
    *(uint8_t*)0x7fff001fed03 = t762;
    *(uint8_t*)0x7fff001fed02 = t763;
    *(uint8_t*)0x7fff001fed01 = t764;
    *(uint64_t*)0x7fff001fed00 = v6706;

    // 0x180f70a10: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6724;

    // 0x180f70a46: mov edi, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x180f70a60: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t766;
    *(uint8_t*)0x7fff001fed0e = t767;
    *(uint8_t*)0x7fff001fed0d = t768;
    *(uint8_t*)0x7fff001fed0c = t769;
    *(uint8_t*)0x7fff001fed0b = t770;
    *(uint8_t*)0x7fff001fed0a = t771;
    *(uint8_t*)0x7fff001fed09 = t772;
    *(uint64_t*)0x7fff001fed08 = v6825;

    // 0x180f70a6a: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcc = t773;
    *(uint32_t*)0x7fff001fedcc = t774;

    // 0x180f70a9c: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = t775;
    *(uint8_t*)0x7fff001fecae = t776;
    *(uint8_t*)0x7fff001fecad = t777;
    *(uint8_t*)0x7fff001fecac = t778;
    *(uint8_t*)0x7fff001fecab = t779;
    *(uint8_t*)0x7fff001fecaa = t780;
    *(uint8_t*)0x7fff001feca9 = t781;
    *(uint64_t*)0x7fff001feca8 = v6903;

    // 0x180f70ba4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7210;

    // 0x180f70bd6: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v7265;

    // 0x180f70c14: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t782;
    *(uint8_t*)0x7fff001fecc6 = t783;
    *(uint8_t*)0x7fff001fecc5 = t784;
    *(uint8_t*)0x7fff001fecc4 = t785;
    *(uint8_t*)0x7fff001fecc3 = t786;
    *(uint8_t*)0x7fff001fecc2 = t787;
    *(uint8_t*)0x7fff001fecc1 = t788;
    *(uint64_t*)0x7fff001fecc0 = v7349;

    // 0x180f70c48: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7427;

    // 0x180f70ca4: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7529;

    // 0x180f70cb2: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v7551;

    // 0x180f70cdd: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7601;

    // 0x180f70d43: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t789;
    *(uint8_t*)0x7fff001fedee = t790;
    *(uint8_t*)0x7fff001feded = t791;
    *(uint8_t*)0x7fff001fedec = t792;
    *(uint8_t*)0x7fff001fedeb = t793;
    *(uint8_t*)0x7fff001fedea = t794;
    *(uint8_t*)0x7fff001fede9 = t795;
    *(uint64_t*)0x7fff001fede8 = v7705;

    // 0x180f70d59: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7720;

    // 0x180f70d67: mov qword ptr [rax], rdx
    *(uint64_t*)0x7fff001fee40 = v7720;

    // 0x180f70d6a: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t796;
    *(uint8_t*)0x7fff001fee4e = t797;
    *(uint8_t*)0x7fff001fee4d = t798;
    *(uint8_t*)0x7fff001fee4c = t799;
    *(uint8_t*)0x7fff001fee4b = t800;
    *(uint8_t*)0x7fff001fee4a = t801;
    *(uint8_t*)0x7fff001fee49 = t802;
    *(uint64_t*)0x7fff001fee48 = v7625;

    // 0x180f70d79: movzx eax, al
    *(bytes<0>*)<sym> = t803;
    *(bytes<0>*)<sym> = t804;

    // 0x180f70d96: mov qword ptr [rdx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t805;
    *(uint8_t*)0x7fff001fee7e = t806;
    *(uint8_t*)0x7fff001fee7d = t807;
    *(uint8_t*)0x7fff001fee7c = t808;
    *(uint8_t*)0x7fff001fee7b = t809;
    *(uint8_t*)0x7fff001fee7a = t810;
    *(uint8_t*)0x7fff001fee79 = t811;
    *(uint64_t*)0x7fff001fee78 = v7808;

    // 0x180f70e42: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t812;
    *(uint8_t*)0x7fff001feebe = t813;
    *(uint8_t*)0x7fff001feebd = t814;
    *(uint8_t*)0x7fff001feebc = t815;
    *(uint8_t*)0x7fff001feebb = t816;
    *(uint8_t*)0x7fff001feeba = t817;
    *(uint8_t*)0x7fff001feeb9 = t818;
    *(uint64_t*)0x7fff001feeb8 = v7984;

    // 0x180f70eda: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t819;
    *(uint8_t*)0x7fff001feec6 = t820;
    *(uint8_t*)0x7fff001feec5 = t821;
    *(uint8_t*)0x7fff001feec4 = t822;
    *(uint8_t*)0x7fff001feec3 = t823;
    *(uint8_t*)0x7fff001feec2 = t824;
    *(uint8_t*)0x7fff001feec1 = t825;
    *(uint64_t*)0x7fff001feec0 = v8155;

    // 0x180f70f19: mov qword ptr [r10 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t826;
    *(uint8_t*)0x7fff001feee6 = t827;
    *(uint8_t*)0x7fff001feee5 = t828;
    *(uint8_t*)0x7fff001feee4 = t829;
    *(uint8_t*)0x7fff001feee3 = t830;
    *(uint8_t*)0x7fff001feee2 = t831;
    *(uint8_t*)0x7fff001feee1 = t832;
    *(uint64_t*)0x7fff001feee0 = v8231;

    // 0x180f70f31: mov qword ptr [r10 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t833;
    *(uint8_t*)0x7fff001feefe = t834;
    *(uint8_t*)0x7fff001feefd = t835;
    *(uint8_t*)0x7fff001feefc = t836;
    *(uint8_t*)0x7fff001feefb = t837;
    *(uint8_t*)0x7fff001feefa = t838;
    *(uint8_t*)0x7fff001feef9 = t839;
    *(uint64_t*)0x7fff001feef8 = v8264;

    // 0x180f70f93: mov qword ptr [r12 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8356;

    // 0x180f71003: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t840;
    *(uint8_t*)0x7fff001fef36 = t841;
    *(uint8_t*)0x7fff001fef35 = t842;
    *(uint8_t*)0x7fff001fef34 = t843;
    *(uint8_t*)0x7fff001fef33 = t844;
    *(uint8_t*)0x7fff001fef32 = t845;
    *(uint8_t*)0x7fff001fef31 = t846;
    *(uint64_t*)0x7fff001fef30 = v8471;

    // 0x180f71056: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t847;
    *(uint8_t*)0x7fff001fef3e = t848;
    *(uint8_t*)0x7fff001fef3d = t849;
    *(uint8_t*)0x7fff001fef3c = t850;
    *(uint8_t*)0x7fff001fef3b = t851;
    *(uint8_t*)0x7fff001fef3a = t852;
    *(uint8_t*)0x7fff001fef39 = t853;
    *(uint64_t*)0x7fff001fef38 = v8557;

    // 0x180f710ba: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t854;
    *(uint8_t*)0x7fff001fef66 = t855;
    *(uint8_t*)0x7fff001fef65 = t856;
    *(uint8_t*)0x7fff001fef64 = t857;
    *(uint8_t*)0x7fff001fef63 = t858;
    *(uint8_t*)0x7fff001fef62 = t859;
    *(uint8_t*)0x7fff001fef61 = t860;
    *(uint64_t*)0x7fff001fef60 = v8669;

    // 0x180f710ff: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t861;

    // 0x180f7113a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8799;

    // 0x180f7114c: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t862;
    *(uint8_t*)0x7fff001fef7e = t863;
    *(uint8_t*)0x7fff001fef7d = t864;
    *(uint8_t*)0x7fff001fef7c = t865;
    *(uint8_t*)0x7fff001fef7b = t866;
    *(uint8_t*)0x7fff001fef7a = t867;
    *(uint8_t*)0x7fff001fef79 = t868;
    *(uint64_t*)0x7fff001fef78 = v8740;

    // 0x180f71163: imul edi, dword ptr [rbp - 0xb8], 0x919bfa11
    *(bytes<0>*)<sym> = t869;

    // 0x180f711b8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t870;
    *(uint8_t*)0x7fff001fedfe = t871;
    *(uint8_t*)0x7fff001fedfd = t872;
    *(uint8_t*)0x7fff001fedfc = t873;
    *(uint8_t*)0x7fff001fedfb = t874;
    *(uint8_t*)0x7fff001fedfa = t875;
    *(uint8_t*)0x7fff001fedf9 = t876;
    *(uint64_t*)0x7fff001fedf8 = v8951;

    // 0x180f71218: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8833;

    // 0x180f71291: mov eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t774;

    // 0x180f712c2: mov qword ptr [rcx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8825;

    // 0x180f7130c: mov qword ptr [rcx + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v8901;

    // 0x180f71335: mov qword ptr [rcx + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t877;
    *(uint8_t*)0x7fff001fefbe = t878;
    *(uint8_t*)0x7fff001fefbd = t879;
    *(uint8_t*)0x7fff001fefbc = t880;
    *(uint8_t*)0x7fff001fefbb = t881;
    *(uint8_t*)0x7fff001fefba = t882;
    *(uint8_t*)0x7fff001fefb9 = t883;
    *(uint64_t*)0x7fff001fefb8 = v9417;

    // 0x180f7133c: mov qword ptr [rcx + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = t884;
    *(uint8_t*)0x7fff001fefce = t885;
    *(uint8_t*)0x7fff001fefcd = t886;
    *(uint8_t*)0x7fff001fefcc = t887;
    *(uint8_t*)0x7fff001fefcb = t888;
    *(uint8_t*)0x7fff001fefca = t889;
    *(uint8_t*)0x7fff001fefc9 = t890;
    *(uint64_t*)0x7fff001fefc8 = v9409;

    // 0x180f71343: mov qword ptr [rcx + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t891;
    *(uint8_t*)0x7fff001fefc6 = t892;
    *(uint8_t*)0x7fff001fefc5 = t893;
    *(uint8_t*)0x7fff001fefc4 = t894;
    *(uint8_t*)0x7fff001fefc3 = t895;
    *(uint8_t*)0x7fff001fefc2 = t896;
    *(uint8_t*)0x7fff001fefc1 = t897;
    *(uint64_t*)0x7fff001fefc0 = v9401;

    // 0x180f71430: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9688;

    // 0x180f71464: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9732;

    // 0x180f7148e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9775;

    // 0x1809d8d95: push rbp
    *(uint8_t*)0x7fff001fee37 = t898;
    *(uint8_t*)0x7fff001fee36 = t899;
    *(uint8_t*)0x7fff001fee35 = t900;
    *(uint8_t*)0x7fff001fee34 = t901;
    *(uint8_t*)0x7fff001fee33 = t902;
    *(uint8_t*)0x7fff001fee32 = t903;
    *(uint8_t*)0x7fff001fee31 = t904;
    *(uint64_t*)0x7fff001fee30 = v9984;

    // 0x1809d8dc0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10019;

    // 0x1809d8dce: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10011;

    // 0x1809d8dd6: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v10054;

    // 0x1809d8ddd: cmp rax, 0x78
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d8df8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf29a96541c0d331;

    // 0x1809d8dfe: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10126;

    // 0x1809d8e11: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf29a96541c0d332;

    // 0x1809d8e1a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10156;

    // 0x1809d8e55: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x13646828def5169;

    // 0x1809d8e6b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x13646828def516a;

    // 0x1809d8e72: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v10253;

    // 0x1809d8e83: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10180;

    // 0x1809d8eaa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfd10af824588b7f6;

    // 0x1809d8ec6: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t905;
    *(uint8_t*)0x7fff001fed6e = t906;
    *(uint8_t*)0x7fff001fed6d = t907;
    *(uint8_t*)0x7fff001fed6c = t908;
    *(uint8_t*)0x7fff001fed6b = t909;
    *(uint8_t*)0x7fff001fed6a = t910;
    *(uint8_t*)0x7fff001fed69 = t911;
    *(uint64_t*)0x7fff001fed68 = v10337;

    // 0x1809d8f48: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t912;
    *(uint8_t*)0x7fff001fee06 = t913;
    *(uint8_t*)0x7fff001fee05 = t914;
    *(uint8_t*)0x7fff001fee04 = t915;
    *(uint8_t*)0x7fff001fee03 = t916;
    *(uint8_t*)0x7fff001fee02 = t917;
    *(uint8_t*)0x7fff001fee01 = t918;
    *(uint64_t*)0x7fff001fee00 = v10402;

    // 0x1809d8f74: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t919;
    *(uint8_t*)0x7fff001fedfe = t920;
    *(uint8_t*)0x7fff001fedfd = t921;
    *(uint8_t*)0x7fff001fedfc = t922;
    *(uint8_t*)0x7fff001fedfb = t923;
    *(uint8_t*)0x7fff001fedfa = t924;
    *(uint8_t*)0x7fff001fedf9 = t925;
    *(uint64_t*)0x7fff001fedf8 = v10458;

    // 0x1809d8f99: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v10335;

    // 0x1809d8fdf: cmp r9, rcx
    *(bytes<0>*)<sym> = t926;

    // 0x1809d8fea: and edx, esi
    *(bytes<0>*)<sym> = t927;

    // 0x1809d8fec: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t928;
    *(uint8_t*)0x7fff001fede6 = t929;
    *(uint8_t*)0x7fff001fede5 = t930;
    *(uint8_t*)0x7fff001fede4 = t931;
    *(uint8_t*)0x7fff001fede3 = t932;
    *(uint8_t*)0x7fff001fede2 = t933;
    *(uint8_t*)0x7fff001fede1 = t934;
    *(uint64_t*)0x7fff001fede0 = v10695;

    // 0x1809d9003: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t935;
    *(uint8_t*)0x7fff001fed36 = t936;
    *(uint8_t*)0x7fff001fed35 = t937;
    *(uint8_t*)0x7fff001fed34 = t938;
    *(uint8_t*)0x7fff001fed33 = t939;
    *(uint8_t*)0x7fff001fed32 = t940;
    *(uint8_t*)0x7fff001fed31 = t941;
    *(uint64_t*)0x7fff001fed30 = v10719;

    // 0x1809d9012: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x86;
    *(uint8_t*)0x7fff001fed7e = 0xb9;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0x46;
    *(uint64_t*)0x7fff001fed78 = v10740;

    // 0x1809d901e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t942;
    *(uint8_t*)0x7fff001fedb6 = t943;
    *(uint8_t*)0x7fff001fedb5 = t944;
    *(uint8_t*)0x7fff001fedb4 = t945;
    *(uint8_t*)0x7fff001fedb3 = t946;
    *(uint8_t*)0x7fff001fedb2 = t947;
    *(uint8_t*)0x7fff001fedb1 = t948;
    *(uint64_t*)0x7fff001fedb0 = v10753;

    // 0x1809d9027: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t949;
    *(uint8_t*)0x7fff001fed9e = t950;
    *(uint8_t*)0x7fff001fed9d = t951;
    *(uint8_t*)0x7fff001fed9c = t952;
    *(uint8_t*)0x7fff001fed9b = t953;
    *(uint8_t*)0x7fff001fed9a = t954;
    *(uint8_t*)0x7fff001fed99 = t955;
    *(uint64_t*)0x7fff001fed98 = v10766;

    // 0x1809d9036: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t956;
    *(uint8_t*)0x7fff001fed66 = t957;
    *(uint8_t*)0x7fff001fed65 = t958;
    *(uint8_t*)0x7fff001fed64 = t959;
    *(uint8_t*)0x7fff001fed63 = t960;
    *(uint8_t*)0x7fff001fed62 = t961;
    *(uint8_t*)0x7fff001fed61 = t962;
    *(uint64_t*)0x7fff001fed60 = v10779;

    // 0x1809d9045: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t963;
    *(uint8_t*)0x7fff001fed86 = t964;
    *(uint8_t*)0x7fff001fed85 = t965;
    *(uint8_t*)0x7fff001fed84 = t966;
    *(uint8_t*)0x7fff001fed83 = t967;
    *(uint8_t*)0x7fff001fed82 = t968;
    *(uint8_t*)0x7fff001fed81 = t969;
    *(uint64_t*)0x7fff001fed80 = v10792;

    // 0x1809d9054: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t970;
    *(uint8_t*)0x7fff001fed3e = t971;
    *(uint8_t*)0x7fff001fed3d = t972;
    *(uint8_t*)0x7fff001fed3c = t973;
    *(uint8_t*)0x7fff001fed3b = t974;
    *(uint8_t*)0x7fff001fed3a = t975;
    *(uint8_t*)0x7fff001fed39 = t976;
    *(uint64_t*)0x7fff001fed38 = v10805;

    // 0x1809d9063: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t977;
    *(uint8_t*)0x7fff001fed5e = t978;
    *(uint8_t*)0x7fff001fed5d = t979;
    *(uint8_t*)0x7fff001fed5c = t980;
    *(uint8_t*)0x7fff001fed5b = t981;
    *(uint8_t*)0x7fff001fed5a = t982;
    *(uint8_t*)0x7fff001fed59 = t983;
    *(uint64_t*)0x7fff001fed58 = v10818;

    // 0x1809d9072: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t984;
    *(uint8_t*)0x7fff001feda6 = t985;
    *(uint8_t*)0x7fff001feda5 = t986;
    *(uint8_t*)0x7fff001feda4 = t987;
    *(uint8_t*)0x7fff001feda3 = t988;
    *(uint8_t*)0x7fff001feda2 = t989;
    *(uint8_t*)0x7fff001feda1 = t990;
    *(uint64_t*)0x7fff001feda0 = v10831;

    // 0x1809d9081: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10844;

    // 0x1809d90bb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10857;

    // 0x1809d90ca: cmp rdx, rcx
    *(bytes<0>*)<sym> = t991;

    // 0x1809d90cd: adc esi, eax
    *(bytes<0>*)<sym> = t992;

    // 0x1809d90fa: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x58;

    // 0x1809d912a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11060;

    // 0x1809d913e: cmp r11, rcx
    *(bytes<0>*)<sym> = v11090;

    // 0x1809d9141: adc r8d, eax
    *(bytes<0>*)<sym> = t993;

    // 0x1809d915f: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t994;

    // 0x1809d9184: and edi, r13d
    *(bytes<0>*)<sym> = t995;

    // 0x1809d9187: and edx, r13d
    *(bytes<0>*)<sym> = t995;

    // 0x1809d9197: mov esi, ecx
    *(bytes<0>*)<sym> = t996;

    // 0x1809d919c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t997;
    *(uint8_t*)0x7fff001fed96 = t998;
    *(uint8_t*)0x7fff001fed95 = t999;
    *(uint8_t*)0x7fff001fed94 = t1000;
    *(uint8_t*)0x7fff001fed93 = t1001;
    *(uint8_t*)0x7fff001fed92 = t1002;
    *(uint8_t*)0x7fff001fed91 = t1003;
    *(uint64_t*)0x7fff001fed90 = v11153;

    // 0x1809d91a3: shr esi, 0xd
    *(bytes<0>*)<sym> = t1004;

    // 0x1809d91af: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v9452;

    // 0x1809d91b9: cmp ax, di
    *(bytes<0>*)<sym> = t1005;

    // 0x1809d91c2: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d91c8: add r15d, r12d
    *(bytes<0>*)<sym> = t1006;

    // 0x1809d91ce: and edi, r13d
    *(bytes<0>*)<sym> = t1007;

    // 0x1809d91d7: and r13d, r15d
    *(bytes<0>*)<sym> = t1008;

    // 0x1809d91da: shl r15d, 0xd
    *(bytes<0>*)<sym> = t1009;

    // 0x1809d91de: or r15d, edx
    *(bytes<0>*)<sym> = t1010;

    // 0x1809d91e5: mov edx, r9d
    *(bytes<0>*)<sym> = t1011;

    // 0x1809d91e8: shr edx, 0x1a
    *(bytes<0>*)<sym> = t1012;

    // 0x1809d91ef: cmp bx, di
    *(bytes<0>*)<sym> = t1013;

    // 0x1809d91f5: add esi, r12d
    *(bytes<0>*)<sym> = t1006;

    // 0x1809d91f8: test esi, 0x1fff
    *(bytes<0>*)<sym> = t1014;

    // 0x1809d9208: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d9213: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d922b: movzx eax, dl
    *(bytes<0>*)<sym> = t1015;
    *(bytes<0>*)<sym> = t1016;

    // 0x1809d922e: shl eax, 0x1a
    *(bytes<0>*)<sym> = t1017;

    // 0x1809d9231: and r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t1018;

    // 0x1809d9238: or r15d, eax
    *(bytes<0>*)<sym> = t1019;

    // 0x1809d923b: mov dword ptr [r11 + r8], r15d
    *(uint8_t*)0x7fff001fed53 = t1020;
    *(uint8_t*)0x7fff001fed52 = t1021;
    *(uint8_t*)0x7fff001fed51 = t1022;
    *(uint32_t*)0x7fff001fed50 = v11545;

    // 0x1809d9254: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d92a4: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed50 = v11660;

    // 0x1809d92b2: cmp rax, 0x68
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d932d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t1023;
    *(uint8_t*)0x7fff001fedfe = t1024;
    *(uint8_t*)0x7fff001fedfd = t1025;
    *(uint8_t*)0x7fff001fedfc = t1026;
    *(uint8_t*)0x7fff001fedfb = t1027;
    *(uint8_t*)0x7fff001fedfa = t1028;
    *(uint8_t*)0x7fff001fedf9 = t1029;
    *(uint64_t*)0x7fff001fedf8 = v11848;

    // 0x1809d93e7: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v12056;

    // 0x1809d9431: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7f5751c698740cfd;

    // 0x1809d9445: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v12163;

    // 0x1809d9478: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v12234;

    // 0x1809d9547: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x1809d9564: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12513;

    // 0x1809d956f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v12530;

    // 0x1809d95a2: mov qword ptr [r12 + r15], rcx
    *(uint8_t*)0x7fff001fed57 = t1030;
    *(uint8_t*)0x7fff001fed56 = t1031;
    *(uint8_t*)0x7fff001fed55 = t1032;
    *(uint8_t*)0x7fff001fed54 = t1033;
    *(uint8_t*)0x7fff001fed53 = t1034;
    *(uint8_t*)0x7fff001fed52 = t1035;
    *(uint8_t*)0x7fff001fed51 = t1036;
    *(uint64_t*)0x7fff001fed50 = v12590;

    // 0x1809d95c0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x98;
    *(uint8_t*)0x7fff001fed46 = 0x80;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0xd0;
    *(uint8_t*)0x7fff001fed43 = 0x59;
    *(uint8_t*)0x7fff001fed42 = 0xcf;
    *(uint8_t*)0x7fff001fed41 = 0x7b;
    *(uint64_t*)0x7fff001fed40 = v12630;

    // 0x1809d95d8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12654;

    // 0x1809d960b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xfe;
    *(uint8_t*)0x7fff001fedbe = 0xad;
    *(uint8_t*)0x7fff001fedbd = 0xb0;
    *(uint8_t*)0x7fff001fedbc = 0xf3;
    *(uint8_t*)0x7fff001fedbb = 0x3;
    *(uint8_t*)0x7fff001fedba = 0x7;
    *(uint8_t*)0x7fff001fedb9 = 0xdb;
    *(uint64_t*)0x7fff001fedb8 = v12725;

    // 0x1809d9748: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb9f9f1e5d0c0532a;

    // 0x1809d97a7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1037;
    *(uint8_t*)0x7fff001fedce = t1038;
    *(uint8_t*)0x7fff001fedcd = t1039;
    *(uint8_t*)0x7fff001fedcc = t1040;
    *(uint8_t*)0x7fff001fedcb = t1041;
    *(uint8_t*)0x7fff001fedca = t1042;
    *(uint8_t*)0x7fff001fedc9 = t1043;
    *(uint64_t*)0x7fff001fedc8 = v13223;

    // 0x1809d97d7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13298;

    // 0x1809d9805: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t1044;
    *(uint8_t*)0x7fff001fee46 = t1045;
    *(uint8_t*)0x7fff001fee45 = t1046;
    *(uint8_t*)0x7fff001fee44 = t1047;
    *(uint8_t*)0x7fff001fee43 = t1048;
    *(uint8_t*)0x7fff001fee42 = t1049;
    *(uint8_t*)0x7fff001fee41 = t1050;
    *(uint64_t*)0x7fff001fee40 = v13231;

    // 0x1809d9808: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t1051;
    *(uint8_t*)0x7fff001fee4e = t1052;
    *(uint8_t*)0x7fff001fee4d = t1053;
    *(uint8_t*)0x7fff001fee4c = t1054;
    *(uint8_t*)0x7fff001fee4b = t1055;
    *(uint8_t*)0x7fff001fee4a = t1056;
    *(uint8_t*)0x7fff001fee49 = t1057;
    *(uint64_t*)0x7fff001fee48 = v13332;

    // 0x1809d981d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13244;

    // 0x1809d9832: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13405;

    // 0x1809d985f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1058;
    *(uint8_t*)0x7fff001fedb6 = t1059;
    *(uint8_t*)0x7fff001fedb5 = t1060;
    *(uint8_t*)0x7fff001fedb4 = t1061;
    *(uint8_t*)0x7fff001fedb3 = t1062;
    *(uint8_t*)0x7fff001fedb2 = t1063;
    *(uint8_t*)0x7fff001fedb1 = t1064;
    *(uint64_t*)0x7fff001fedb0 = v13441;

    // 0x1809d9874: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t1065;
    *(uint8_t*)0x7fff001fee7e = t1066;
    *(uint8_t*)0x7fff001fee7d = t1067;
    *(uint8_t*)0x7fff001fee7c = t1068;
    *(uint8_t*)0x7fff001fee7b = t1069;
    *(uint8_t*)0x7fff001fee7a = t1070;
    *(uint8_t*)0x7fff001fee79 = t1071;
    *(uint64_t*)0x7fff001fee78 = v13470;

    // 0x1809d98bd: imul edx, esi
    *(bytes<0>*)<sym> = t1072;

    // 0x1809d98c0: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t1073;

    // 0x1809d98c4: add r8d, 0xc93f4e41
    *(bytes<0>*)<sym> = t1074;

    // 0x1809d98cb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t1075;
    *(uint8_t*)0x7fff001fed9e = t1076;
    *(uint8_t*)0x7fff001fed9d = t1077;
    *(uint8_t*)0x7fff001fed9c = t1078;
    *(uint8_t*)0x7fff001fed9b = t1079;
    *(uint8_t*)0x7fff001fed9a = t1080;
    *(uint8_t*)0x7fff001fed99 = t1081;
    *(uint64_t*)0x7fff001fed98 = v13557;

    // 0x1809d9905: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1082;
    *(uint8_t*)0x7fff001fee26 = t1083;
    *(uint8_t*)0x7fff001fee25 = t1084;
    *(uint8_t*)0x7fff001fee24 = t1085;
    *(uint8_t*)0x7fff001fee23 = t1086;
    *(uint8_t*)0x7fff001fee22 = t1087;
    *(uint8_t*)0x7fff001fee21 = t1088;
    *(uint64_t*)0x7fff001fee20 = v13628;

    // 0x1809d9940: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t1089;
    *(uint8_t*)0x7fff001fee0e = t1090;
    *(uint8_t*)0x7fff001fee0d = t1091;
    *(uint8_t*)0x7fff001fee0c = t1092;
    *(uint8_t*)0x7fff001fee0b = t1093;
    *(uint8_t*)0x7fff001fee0a = t1094;
    *(uint8_t*)0x7fff001fee09 = t1095;
    *(uint64_t*)0x7fff001fee08 = v13695;

    // 0x1809d9966: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t1096;
    *(uint8_t*)0x7fff001fed96 = t1097;
    *(uint8_t*)0x7fff001fed95 = t1098;
    *(uint8_t*)0x7fff001fed94 = t1099;
    *(uint8_t*)0x7fff001fed93 = t1100;
    *(uint8_t*)0x7fff001fed92 = t1101;
    *(uint8_t*)0x7fff001fed91 = t1102;
    *(uint64_t*)0x7fff001fed90 = v13738;

    // 0x1809d997f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t1103;
    *(uint8_t*)0x7fff001fedc6 = t1104;
    *(uint8_t*)0x7fff001fedc5 = t1105;
    *(uint8_t*)0x7fff001fedc4 = t1106;
    *(uint8_t*)0x7fff001fedc3 = t1107;
    *(uint8_t*)0x7fff001fedc2 = t1108;
    *(uint8_t*)0x7fff001fedc1 = t1109;
    *(uint64_t*)0x7fff001fedc0 = v13759;

    // 0x1809d9986: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t1110;
    *(uint8_t*)0x7fff001fedd6 = t1111;
    *(uint8_t*)0x7fff001fedd5 = t1112;
    *(uint8_t*)0x7fff001fedd4 = t1113;
    *(uint8_t*)0x7fff001fedd3 = t1114;
    *(uint8_t*)0x7fff001fedd2 = t1115;
    *(uint8_t*)0x7fff001fedd1 = t1116;
    *(uint64_t*)0x7fff001fedd0 = v13718;

    // 0x1809d99b5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t1117;
    *(uint8_t*)0x7fff001fedee = t1118;
    *(uint8_t*)0x7fff001feded = t1119;
    *(uint8_t*)0x7fff001fedec = t1120;
    *(uint8_t*)0x7fff001fedeb = t1121;
    *(uint8_t*)0x7fff001fedea = t1122;
    *(uint8_t*)0x7fff001fede9 = t1123;
    *(uint64_t*)0x7fff001fede8 = v13805;

    // 0x1809d99f7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t1124;
    *(uint8_t*)0x7fff001fedde = t1125;
    *(uint8_t*)0x7fff001feddd = t1126;
    *(uint8_t*)0x7fff001feddc = t1127;
    *(uint8_t*)0x7fff001feddb = t1128;
    *(uint8_t*)0x7fff001fedda = t1129;
    *(uint8_t*)0x7fff001fedd9 = t1130;
    *(uint64_t*)0x7fff001fedd8 = v13886;

    // 0x1809d9a05: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13915;

    // 0x1809d9a13: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t1131;
    *(uint8_t*)0x7fff001fee26 = t1132;
    *(uint8_t*)0x7fff001fee25 = t1133;
    *(uint8_t*)0x7fff001fee24 = t1134;
    *(uint8_t*)0x7fff001fee23 = t1135;
    *(uint8_t*)0x7fff001fee22 = t1136;
    *(uint8_t*)0x7fff001fee21 = t1137;
    *(uint64_t*)0x7fff001fee20 = v13932;

    // 0x1809d9a22: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t1138;
    *(uint8_t*)0x7fff001fedfe = t1139;
    *(uint8_t*)0x7fff001fedfd = t1140;
    *(uint8_t*)0x7fff001fedfc = t1141;
    *(uint8_t*)0x7fff001fedfb = t1142;
    *(uint8_t*)0x7fff001fedfa = t1143;
    *(uint8_t*)0x7fff001fedf9 = t1144;
    *(uint64_t*)0x7fff001fedf8 = v13955;

    // 0x1809d9a4d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14014;

    // 0x1809d9a65: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t1145;
    *(uint8_t*)0x7fff001fede6 = t1146;
    *(uint8_t*)0x7fff001fede5 = t1147;
    *(uint8_t*)0x7fff001fede4 = t1148;
    *(uint8_t*)0x7fff001fede3 = t1149;
    *(uint8_t*)0x7fff001fede2 = t1150;
    *(uint8_t*)0x7fff001fede1 = t1151;
    *(uint64_t*)0x7fff001fede0 = v14047;

    // 0x1809d9a7d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14080;

    // 0x1809d9ad6: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t1152;
    *(uint8_t*)0x7fff001feebe = t1153;
    *(uint8_t*)0x7fff001feebd = t1154;
    *(uint8_t*)0x7fff001feebc = t1155;
    *(uint8_t*)0x7fff001feebb = t1156;
    *(uint8_t*)0x7fff001feeba = t1157;
    *(uint8_t*)0x7fff001feeb9 = t1158;
    *(uint64_t*)0x7fff001feeb8 = v14204;

    // 0x1809d9b1a: mov edx, esi
    *(bytes<0>*)<sym> = t1159;

    // 0x1809d9b38: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t1160;
    *(uint8_t*)0x7fff001feec6 = t1161;
    *(uint8_t*)0x7fff001feec5 = t1162;
    *(uint8_t*)0x7fff001feec4 = t1163;
    *(uint8_t*)0x7fff001feec3 = t1164;
    *(uint8_t*)0x7fff001feec2 = t1165;
    *(uint8_t*)0x7fff001feec1 = t1166;
    *(uint64_t*)0x7fff001feec0 = v14338;

    // 0x1809d9b61: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1167;
    *(uint8_t*)0x7fff001feee6 = t1168;
    *(uint8_t*)0x7fff001feee5 = t1169;
    *(uint8_t*)0x7fff001feee4 = t1170;
    *(uint8_t*)0x7fff001feee3 = t1171;
    *(uint8_t*)0x7fff001feee2 = t1172;
    *(uint8_t*)0x7fff001feee1 = t1173;
    *(uint64_t*)0x7fff001feee0 = v14369;

    // 0x1809d9b88: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1174;
    *(uint8_t*)0x7fff001feefe = t1175;
    *(uint8_t*)0x7fff001feefd = t1176;
    *(uint8_t*)0x7fff001feefc = t1177;
    *(uint8_t*)0x7fff001feefb = t1178;
    *(uint8_t*)0x7fff001feefa = t1179;
    *(uint8_t*)0x7fff001feef9 = t1180;
    *(uint64_t*)0x7fff001feef8 = v14404;

    // 0x1809d9bb7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1181;
    *(uint8_t*)0x7fff001fef36 = t1182;
    *(uint8_t*)0x7fff001fef35 = t1183;
    *(uint8_t*)0x7fff001fef34 = t1184;
    *(uint8_t*)0x7fff001fef33 = t1185;
    *(uint8_t*)0x7fff001fef32 = t1186;
    *(uint8_t*)0x7fff001fef31 = t1187;
    *(uint64_t*)0x7fff001fef30 = v14435;

    // 0x1809d9bc3: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1188;
    *(uint8_t*)0x7fff001fef3e = t1189;
    *(uint8_t*)0x7fff001fef3d = t1190;
    *(uint8_t*)0x7fff001fef3c = t1191;
    *(uint8_t*)0x7fff001fef3b = t1192;
    *(uint8_t*)0x7fff001fef3a = t1193;
    *(uint8_t*)0x7fff001fef39 = t1194;
    *(uint64_t*)0x7fff001fef38 = v14450;

    // 0x1809d9bf1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1195;
    *(uint8_t*)0x7fff001fefb6 = t1196;
    *(uint8_t*)0x7fff001fefb5 = t1197;
    *(uint8_t*)0x7fff001fefb4 = t1198;
    *(uint8_t*)0x7fff001fefb3 = t1199;
    *(uint8_t*)0x7fff001fefb2 = t1200;
    *(uint8_t*)0x7fff001fefb1 = t1201;
    *(uint64_t*)0x7fff001fefb0 = v14513;

    // 0x1809d9c0a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1202;
    *(uint8_t*)0x7fff001fefde = t1203;
    *(uint8_t*)0x7fff001fefdd = t1204;
    *(uint8_t*)0x7fff001fefdc = t1205;
    *(uint8_t*)0x7fff001fefdb = t1206;
    *(uint8_t*)0x7fff001fefda = t1207;
    *(uint8_t*)0x7fff001fefd9 = t1208;
    *(uint64_t*)0x7fff001fefd8 = v14542;

    // 0x1809d9c1c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0xdc;
    *(uint8_t*)0x7fff001fefe5 = 0x22;
    *(uint8_t*)0x7fff001fefe4 = 0x62;
    *(uint8_t*)0x7fff001fefe3 = 0x37;
    *(uint8_t*)0x7fff001fefe2 = 0xed;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v14561;

    // 0x1809d9c39: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xe5;
    *(uint8_t*)0x7fff001fefee = 0x56;
    *(uint8_t*)0x7fff001fefed = 0x85;
    *(uint8_t*)0x7fff001fefec = 0xa2;
    *(uint8_t*)0x7fff001fefeb = 0xe9;
    *(uint8_t*)0x7fff001fefea = 0x4c;
    *(uint8_t*)0x7fff001fefe9 = 0x5d;
    *(uint64_t*)0x7fff001fefe8 = v14584;

    // 0x1803fcb99: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1803fcb9e;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t1209;

    // 0x1803fcba6: call qword ptr [rax + 0x10]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1803fcba9;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1210;
    *(uint8_t*)0x0 = t1210;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1211;
    *(uint8_t*)0x0 = t1211;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1212;
    *(uint8_t*)0x0 = t1212;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1213;
    *(uint8_t*)0x0 = t1213;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1214;
    *(uint8_t*)0x0 = t1214;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1215;
    *(uint8_t*)0x0 = t1215;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1216;
    *(uint8_t*)0x0 = t1216;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1217;
    *(uint8_t*)0x0 = t1217;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1218;
    *(uint8_t*)0x0 = t1218;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1219;
    *(uint8_t*)0x0 = t1219;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1220;
    *(uint8_t*)0x0 = t1220;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1221;
    *(uint8_t*)0x0 = t1221;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1222;
    *(uint8_t*)0x0 = t1222;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1223;
    *(uint8_t*)0x0 = t1223;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1224;
    *(uint8_t*)0x0 = t1224;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1225;
    *(uint8_t*)0x0 = t1225;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1226;
    *(uint8_t*)0x0 = t1226;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1227;
    *(uint8_t*)0x0 = t1227;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1228;
    *(uint8_t*)0x0 = t1228;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1229;
    *(uint8_t*)0x0 = t1229;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1230;
    *(uint8_t*)0x0 = t1230;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1231;
    *(uint8_t*)0x0 = t1231;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1232;
    *(uint8_t*)0x0 = t1232;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1233;
    *(uint8_t*)0x0 = t1233;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1234;
    *(uint8_t*)0x0 = t1234;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1235;
    *(uint8_t*)0x0 = t1235;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1236;
    *(uint8_t*)0x0 = t1236;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1237;
    *(uint8_t*)0x0 = t1237;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1238;
    *(uint8_t*)0x0 = t1238;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1239;
    *(uint8_t*)0x0 = t1239;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1240;
    *(uint8_t*)0x0 = t1240;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1241;
    *(uint8_t*)0x0 = t1241;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1242;
    *(uint8_t*)0x0 = t1242;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1243;
    *(uint8_t*)0x0 = t1243;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1244;
    *(uint8_t*)0x0 = t1244;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1245;
    *(uint8_t*)0x0 = t1245;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1246;
    *(uint8_t*)0x0 = t1246;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1247;
    *(uint8_t*)0x0 = t1247;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1248;
    *(uint8_t*)0x0 = t1248;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1249;
    *(uint8_t*)0x0 = t1249;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1250;
    *(uint8_t*)0x0 = t1250;
```
