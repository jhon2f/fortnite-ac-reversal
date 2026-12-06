# Devirtualized pseudocode — chain driver_140390195

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390195` |
| seed | `0xee275eb693b60fa6` |
| insns_emulated | `2000` |
| expected_insns | `1836` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1800 |
| raw mem_writes | 1816 |
| stmts after lifting | 3616 |
| constant-only writes before fold | 1855 |
| constant-only writes after fold  | 1855 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 1304 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v5061 ^ v5057)
    t2 = (v5063 * v5057)
    t3 = (v5074 >> 0x3c)
    t4 = (v5083 >> 0x20)
    t5 = (v5085 >> (zext<64>(extract<7:0>(v5076)) & 0x3f))
    t6 = (v5101 ^ v5099)
    t7 = (v5103 * v5099)
    t8 = (v5114 >> 0x3c)
    t9 = (v5123 >> 0x20)
   t10 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t11 = (v5092 ^ v5070)
   t12 = (v5139 * v5057)
   t13 = (v5132 ^ v5110)
   t14 = (v5150 * v5099)
   t15 = (v5157 ^ v5146)
   t16 = (v5210 ^ v5203)
   t17 = concat(0x0, ((v5224 == 0) ? 0x1 : 0x0))
   t18 = (v5241 ^ v5239)
   t19 = (v5243 * v5239)
   t20 = (v5254 >> 0x3c)
   t21 = (v5263 >> 0x20)
   t22 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t23 = (v5272 ^ v5250)
   t24 = (v5279 * v5239)
   t25 = (v5286 ^ v5146)
   t26 = (v5297 ^ v5290)
   t27 = concat(0x0, ((v5311 == 0) ? 0x1 : 0x0))
   t28 = (v5306 | v5219)
   t29 = concat(0x0, ((v5331 == 1) ? 0x1 : 0x0))
   t30 = (v5337 ^ v5335)
   t31 = (v5339 * v5335)
   t32 = (v5350 >> 0x3c)
   t33 = (v5359 >> 0x20)
   t34 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t35 = (v5368 ^ v5346)
   t36 = (v5390 * v5335)
   t37 = concat(0x0, (0x1 & ((v5331 == 1) ? 0x1 : 0x0)))
   t38 = (v5397 ^ v5146)
   t39 = concat(0x0, ((v5437 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5457)
   t42 = (v5462 ^ v5460)
   t43 = (v5464 * v5460)
   t44 = (v5475 >> 0x3c)
   t45 = (v5484 >> 0x20)
   t46 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t47 = zext<?>(v5500)
   t48 = (v5493 ^ v5471)
   t49 = (v5519 * v5460)
   t50 = (v5526 ^ v5146)
   t51 = (v5556 - v5548)
   t52 = (v5566 + v5558)
   t53 = (v5568 * v5501)
   t54 = (v5576 + v5548)
   t55 = (v5613 ^ v5609)
   t56 = (v5615 * v5609)
   t57 = (v5626 >> 0x3c)
   t58 = (v5635 >> 0x20)
   t59 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
   t60 = (v5653 ^ v5651)
   t61 = (v5655 * v5651)
   t62 = (v5666 >> 0x3c)
   t63 = (v5675 >> 0x20)
   t64 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t65 = (v5644 ^ v5622)
   t66 = (v5691 * v5609)
   t67 = (v5684 ^ v5662)
   t68 = (v5702 * v5651)
   t69 = (v5709 ^ v5698)
   t70 = (v5720 ^ v5713)
   t71 = (v5731 ^ v5729)
   t72 = (v5733 * v5729)
   t73 = (v5744 >> 0x3c)
   t74 = (v5753 >> 0x20)
   t75 = (v5755 >> (zext<64>(extract<7:0>(v5746)) & 0x3f))
   t76 = (v5762 ^ v5740)
   t77 = (v5769 * v5729)
   t78 = (v5776 ^ v5698)
   t79 = (v5787 ^ v5780)
   t80 = (v5818 - v5601)
   t81 = (v5789 | v5722)
   t82 = concat(0x0, ((v5837 == 1) ? 0x1 : 0x0))
   t83 = (v5843 ^ v5841)
   t84 = (v5845 * v5841)
   t85 = (v5856 >> 0x3c)
   t86 = (v5865 >> 0x20)
   t87 = (v5867 >> (zext<64>(extract<7:0>(v5858)) & 0x3f))
   t88 = concat(extract<63:8>(v5780), 0xf4)
   t89 = (v5874 ^ v5852)
   t90 = (v5891 * v5841)
   t91 = concat(0x0, (0x1 & ((v5837 == 1) ? 0x1 : 0x0)))
   t92 = (v5898 ^ v5698)
   t93 = concat(0x0, ((v5931 == 1) ? 0x1 : 0x0))
   t94 = (v5937 ^ v5935)
   t95 = (v5939 * v5935)
   t96 = (v5950 >> 0x3c)
   t97 = (v5959 >> 0x20)
   t98 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t99 = zext<?>(v5976)
  t100 = zext<?>(v5979)
  t101 = (v5968 ^ v5946)
  t102 = (v6000 * v5935)
  t103 = (v6007 ^ v5698)
  t104 = (v6011 - v5601)
  t105 = (v6018 - v5828)
  t106 = (v6076 + v6026)
  t107 = (v6078 * v5987)
  t108 = (v5828 + v6231)
  t109 = (v6246 + v5601)
  t110 = (v6256 - v6248)
  t111 = (v6438 - v5601)
  t112 = (v6445 - v5828)
  t113 = (v6453 - v6231)
  t114 = (v6477 + v6469)
  t115 = (v6248 + v3410)
  t116 = (v6503 + v6495)
  t117 = (v6538 * v6540)
  t118 = (v6540 - v6546)
  t119 = (v6546 + v6580)
  t120 = (v6542 - v6584)
  t121 = (v6592 * v6600)
  t122 = (v6580 + v6602)
  t123 = (v6548 - v6606)
  t124 = (v6635 - v6584)
  t125 = (v6650 - v6602)
  t126 = (v6602 + v6584)
  t127 = (v6674 | v6676)
  t128 = (v6685 * v6678)
  t129 = (v6658 - v6687)
  t130 = (v6642 - v6687)
  t131 = (v6666 + v6687)
  t132 = (v6771 - v6751)
  t133 = (v6773 + v6781)
  t134 = (v6791 | v6600)
  t135 = (v6793 | v6678)
  t136 = (v6818 * v6783)
  t137 = (v6840 - v6836)
  t138 = (v6842 - v6751)
  t139 = (v6850 + v6781)
  t140 = (v6870 - v6836)
  t141 = (v6836 + v6751)
  t142 = (v6902 + v6894)
  t143 = (v6955 | v5226)
  t144 = (v6962 | v5439)
  t145 = (v6969 | v6678)
  t146 = (v6992 * v6990)
  t147 = (v6998 + v6994)
  t148 = (v7000 * v3162)
  t149 = (v7053 * v7055)
  t150 = (v7034 + v7055)
  t151 = (v7063 | v6600)
  t152 = (v7065 * v7061)
  t153 = (v7057 + v7034)
  t154 = (v7076 - v7072)
  t155 = (v7092 + v7072)
  t156 = (v7061 - v7096)
  t157 = (v7117 * v5980)
  t158 = (v7496 - v7072)
  t159 = (v7504 - v7092)
  t160 = (v7025 + v7096)
  t161 = (v7512 - v7528)
  t162 = (v7109 - v7528)
  t163 = (v7520 + v7528)
  t164 = (v7576 + v7568)
  t165 = (v7802 - v7795)
  t166 = (v7804 + v7812)
  t167 = (v7822 * v7814)
  t168 = (v7795 + v7824)
  t169 = (v7838 - v7828)
  t170 = (v7840 + v7812)
  t171 = (v7860 - v7836)
  t172 = (v7884 + v7876)
  t173 = (v7921 + v5530)
  t174 = (v7929 * v7653)
  t175 = (v7943 - v7937)
  t176 = (v7953 + v7937)
  t177 = (v7955 + v7965)
  t178 = (v8049 * v7941)
  t179 = (v8039 - v8057)
  t180 = (v8031 + v8061)
  t181 = (v8061 - v8077)
  t182 = (v8081 + v8087)
  t183 = (v8095 * v5980)
  t184 = (v8087 - v8103)
  t185 = (v8115 + v8107)
  t186 = (v8137 + v8129)
  t187 = (v8159 + v8057)
  t188 = (v8167 + v8077)
  t189 = (v8175 + v8103)
  t190 = (v8207 + v8199)
  t191 = (v8209 + v6519)
  t192 = (v8314 - v8337)
  t193 = (v8337 - v8395)
  t194 = (v8494 - v8355)
  t195 = (v8523 + v8515)
  t196 = (v8533 + v8355)
  t197 = (v8596 - v8586)
  t198 = (v8611 + v8603)
  t199 = (v8627 - v8586)
  t200 = (v8634 - v8621)
  t201 = (v8650 + v8642)
  t202 = (v8586 + v8502)
  t203 = (v8660 + v8621)
  t204 = (v8848 ^ v8846)
  t205 = (v8850 * v8846)
  t206 = (v8861 >> 0x3c)
  t207 = (v8870 >> 0x20)
  t208 = (v8872 >> (zext<64>(extract<7:0>(v8863)) & 0x3f))
  t209 = (v8879 ^ v8857)
  t210 = (v8895 ^ v8893)
  t211 = (v8897 * v8893)
  t212 = (v8908 >> 0x3c)
  t213 = (v8917 >> 0x20)
  t214 = (v8919 >> (zext<64>(extract<7:0>(v8910)) & 0x3f))
  t215 = (v8886 * v8846)
  t216 = (v8926 ^ v8904)
  t217 = (v8937 * v8893)
  t218 = (v8933 ^ v8944)
  t219 = (v8957 ^ v8955)
  t220 = (v8961 * v8955)
  t221 = (v8972 >> 0x3c)
  t222 = (v8981 >> 0x20)
  t223 = (v8983 >> (zext<64>(extract<7:0>(v8974)) & 0x3f))
  t224 = (v8997 + v8948)
  t225 = (v8990 ^ v8968)
  t226 = (v9007 * v8955)
  t227 = (v9014 ^ v8944)
  t228 = (v9025 ^ v9018)
  t229 = (v9036 ^ v9034)
  t230 = (v9049 * v9034)
  t231 = (v9060 >> 0x3c)
  t232 = (v9069 >> 0x20)
  t233 = (v9071 >> (zext<64>(extract<7:0>(v9062)) & 0x3f))
  t234 = (v9078 ^ v9056)
  t235 = (v9085 * v9034)
  t236 = (v9092 ^ v8944)
  t237 = (v9103 ^ v9096)
  t238 = (v9105 | v9027)
  t239 = concat(0x0, ((v9124 == 1) ? 0x1 : 0x0))
  t240 = (v9130 ^ v9128)
  t241 = (v9132 * v9128)
  t242 = (v9143 >> 0x3c)
  t243 = (v9152 >> 0x20)
  t244 = (v9154 >> (zext<64>(extract<7:0>(v9145)) & 0x3f))
  t245 = (v9161 ^ v9139)
  t246 = (v9168 * v9128)
  t247 = (v9175 ^ v8944)
  t248 = concat(0x0, ((v9194 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v9200)
  t250 = (v9223 ^ v9221)
  t251 = (v9225 * v9221)
  t252 = (v9236 >> 0x3c)
  t253 = (v9245 >> 0x20)
  t254 = (v9247 >> (zext<64>(extract<7:0>(v9238)) & 0x3f))
  t255 = (v9254 ^ v9232)
  t256 = (v9270 ^ v9268)
  t257 = (v9272 * v9268)
  t258 = (v9283 >> 0x3c)
  t259 = (v9292 >> 0x20)
  t260 = (v9294 >> (zext<64>(extract<7:0>(v9285)) & 0x3f))
  t261 = (v9261 * v9221)
  t262 = (v9301 ^ v9279)
  t263 = (v9312 * v9268)
  t264 = (v9308 ^ v9319)
  t265 = (v9332 ^ v9330)
  t266 = (v9334 * v9330)
  t267 = (v9345 >> 0x3c)
  t268 = (v9354 >> 0x20)
  t269 = (v9356 >> (zext<64>(extract<7:0>(v9347)) & 0x3f))
  t270 = (v9370 ^ v9323)
  t271 = (v9363 ^ v9341)
  t272 = (v9379 * v9330)
  t273 = (v9386 ^ v9319)
  t274 = (v9397 ^ v9390)
  t275 = (v8999 * v9208)
  t276 = (v9430 - v9406)
  t277 = (v9399 | v9372)
  t278 = concat(extract<63:8>(v9390), ((v9449 == 1) ? 0x1 : 0x0))
  t279 = (v9466 ^ v9464)
  t280 = (v9479 * v9464)
  t281 = (v9490 >> 0x3c)
  t282 = (v9499 >> 0x20)
  t283 = (v9501 >> (zext<64>(extract<7:0>(v9492)) & 0x3f))
  t284 = (v9508 ^ v9486)
  t285 = (v9515 * v9464)
  t286 = concat(0x0, (0x1 & ((v9449 == 1) ? 0x1 : 0x0)))
  t287 = (v9522 ^ v9319)
  t288 = (v9540 ^ v9533)
  t289 = concat(0x0, ((v9554 == 1) ? 0x1 : 0x0))
  t290 = (v9573 ^ v9571)
  t291 = (v9575 * v9571)
  t292 = (v9586 >> 0x3c)
  t293 = (v9595 >> 0x20)
  t294 = (v9597 >> (zext<64>(extract<7:0>(v9588)) & 0x3f))
  t295 = zext<?>(v9612)
  t296 = zext<?>(v9615)
  t297 = (v9604 ^ v9582)
  t298 = (v9634 * v9571)
  t299 = (v9641 ^ v9319)
  t300 = (v9440 + v9406)
  t301 = (v9645 - v9652)
  t302 = (v9668 + v9660)
  t303 = (v9670 * v9616)
  t304 = (v9678 + v9652)
  t305 = (v9831 - v9682)
  t306 = (v10175 - v9682)
  t307 = (v10177 - v9854)
  t308 = (v10193 + v10185)
  t309 = (v10405 + v9682)
  t310 = (v10415 - v10407)
  t311 = (v10621 - v9682)
  t312 = (v10623 - v9854)
  t313 = (v10655 + v10647)
  t314 = (v10407 + v8262)
  t315 = zext<?>(v10708)
  t316 = zext<?>(v10711)
  t317 = zext<?>(v10721)
  t318 = zext<?>(v10724)
  t319 = zext<?>(v10732)
  t320 = zext<?>(v10741)
  t321 = zext<?>(v10750)
  t322 = zext<?>(v10758)
  t323 = zext<?>(v10767)
  t324 = zext<?>(v10770)
  t325 = zext<?>(v10779)
  t326 = (v10787 >> 0x1e)
  t327 = zext<?>(v10796)
  t328 = zext<?>(v10799)
  t329 = (v10807 >> 0x1d)
  t330 = zext<?>(v10818)
  t331 = concat(0x0, (((~(v10835) & ~(v10839)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v10851)
  t333 = zext<?>(v10862)
  t334 = zext<?>(v10871)
  t335 = (v10872 << 0x1e)
  t336 = (v10780 | v10882)
  t337 = zext<?>(v10896)
  t338 = zext<?>(v10904)
  t339 = (v10912 >> 0x3c)
  t340 = (v10921 >> 0x3b)
  t341 = concat(extract<63:8>(v10923), (extract<7:0>(v10923) & 0x3))
  t342 = concat(extract<63:8>(v10897), (((~(v10939) & ~(v10943)) == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v10947)
  t344 = zext<?>(v10955)
  t345 = concat(extract<63:8>(v10956), ((v10969 == 1) ? 0x1 : 0x0))
  t346 = concat(0x0, ((((~(v10835) & ~(v10839)) == 1) ? 0x1 : 0x0) & ((v10969 == 1) ? 0x1 : 0x0)))
  t347 = concat(0x0, (((((~(v10835) & ~(v10839)) == 1) ? 0x1 : 0x0) & ((v10969 == 1) ? 0x1 : 0x0)) | (((~(v10939) & ~(v10943)) == 1) ? 0x1 : 0x0)))
  t348 = concat(0x0, ((((((~(v10835) & ~(v10839)) == 1) ? 0x1 : 0x0) & ((v10969 == 1) ? 0x1 : 0x0)) | (((~(v10939) & ~(v10943)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10923) & 0x3)))
  t349 = concat(extract<63:8>(v10914), (extract<7:0>(v10914) + zext<?>(v10997)))
  t350 = concat(extract<63:8>(v10914), ((extract<7:0>(v10914) + zext<?>(v10997)) - ((((((~(v10835) & ~(v10839)) == 1) ? 0x1 : 0x0) & ((v10969 == 1) ? 0x1 : 0x0)) | (((~(v10939) & ~(v10943)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10923) & 0x3))))
  t351 = (v11036 & v10889)
  t352 = concat(extract<63:8>(v10914), (((extract<7:0>(v10914) + zext<?>(v10997)) - ((((((~(v10835) & ~(v10839)) == 1) ? 0x1 : 0x0) & ((v10969 == 1) ? 0x1 : 0x0)) | (((~(v10939) & ~(v10943)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10923) & 0x3))) + 0x9))
  t353 = zext<?>(v11054)
  t354 = (v11055 << 0x3c)
  t355 = (v11038 | v11057)
  t356 = zext<?>(v11071)
  t357 = zext<?>(v11074)
  t358 = zext<?>(v11082)
  t359 = (v11091 + v10809)
  t360 = (v11093 - v11083)
  t361 = (v11113 | v9412)
  t362 = (v11115 | v11133)
  t363 = (v11155 - v11064)
  t364 = (v11176 * v11135)
  t365 = (v11186 & v11182)
  t366 = (v11103 & v11182)
  t367 = (v11202 >> 0x22)
  t368 = (v11184 >> 0x21)
  t369 = zext<?>(v11218)
  t370 = zext<?>(v11234)
  t371 = (v11105 & v11182)
  t372 = zext<?>(v11258)
  t373 = zext<?>(v11267)
  t374 = (v11268 << 0x22)
  t375 = (v11178 + v11064)
  t376 = (v11243 - v11283)
  t377 = (v11285 + v11276)
  t378 = (v11301 * v11153)
  t379 = (v11303 - v11283)
  t380 = (v11321 - v11283)
  t381 = (v11283 + v11309)
  t382 = (v11313 - v11309)
  t383 = (v11323 - v11309)
  t384 = (v11309 + v11178)
  t385 = (v11157 - v11355)
  t386 = (v11461 - v11459)
  t387 = (v11463 - v11452)
  t388 = (v11481 + v11479)
  t389 = (v11133 | v9412)
  t390 = (v11491 | v11307)
  t391 = (v11505 | v9616)
  t392 = (v11452 + v11459)
  t393 = (v11527 + v11519)
  t394 = (v11483 * v11544)
  t395 = (v11529 + v11562)
  t396 = (v11694 * v8399)
  t397 = (v11741 | v11307)
  t398 = (v11743 * v11733)
  t399 = -(v11750)
  t400 = (v11754 - v11708)
  t401 = (v11762 + v11731)
  t402 = (v11784 - v11750)
  t403 = (v11750 + v11708)
  t404 = (v11816 + v11808)
  t405 = (v11838 - v11840)
  t406 = (v11861 | v9444)
  t407 = (0xa0746 + (v11870 + v11872))
  t408 = concat(0x7fff001fee, ((v11868 == 0) ? 0x1 : 0x0))
  t409 = concat(0x7fff001fee, (((v11868 == 0) ? 0x1 : 0x0) & 0xe6))
  t410 = zext<?>(v11970)
  t411 = (v11971 | v11973)
  t412 = (v11982 * v11842)
  t413 = (v11989 + v11840)
  t414 = (v12012 - v12014)
  t415 = (v12016 * v11544)
  t416 = (v12024 + v12014)
  t417 = (v12047 - v12049)
  t418 = (v12059 * v12051)
  t419 = (v12065 - v12049)
  t420 = (v12049 + v12061)
  t421 = (v12067 - v12061)
  t422 = (v12051 - v12061)
  t423 = (v12075 + v12099)
  t424 = (v12091 - v12099)
  t425 = (v12144 + v12142)
  t426 = (v12154 - v12146)
  t427 = (v12164 + v12146)
  t428 = (v12199 + v12142)
  t429 = (v12201 + v10603)
  t430 = (v12228 * v12230)
  t431 = (v12238 * v12230)
  t432 = (v12250 + v12246)
  t433 = (v12246 - v12260)
  t434 = (v12272 + v12264)
  t435 = (v12294 + v12286)
  t436 = (v12308 + v12316)
  t437 = (v12232 + v8397)
  t438 = (v12330 + v12260)
  t439 = (v12370 + v12362)
  t440 = (v12372 + v11874)
  t441 = (v12566 * v12564)
  t442 = (v12572 >> 0x20)
  t443 = (v12581 >> 0x3c)
  t444 = (v12590 >> (zext<64>(extract<7:0>(v12583)) & 0x3f))
  t445 = (v12592 ^ v12568)
  t446 = (v12607 * v12564)
  t447 = (v12614 ^ v12562)
  t448 = (v12574 >> (zext<64>(extract<7:0>(v12583)) & 0x3f))
  t449 = (v12625 ^ v12568)
  t450 = (v12632 * v12564)
  t451 = (v12639 ^ v12562)
  t452 = (v12650 * v12643)
  t453 = (v12656 ^ v12652)
  t454 = (v12682 * v12618)
  t455 = -(v12684)
  t456 = (v12715 * v12643)
  t457 = (v12721 ^ v12717)
  t458 = (v12730 * v12618)
  t459 = -(v12732)
  t460 = (v12658 + v12472)
  t461 = (v12767 * v12643)
  t462 = (v12773 ^ v12769)
  t463 = concat(extract<63:8>(v12782), 0x0)
  t464 = concat(extract<63:8>(v12782), 0x8)
  t465 = extract<63:56>(v2048)
  t466 = extract<55:48>(v2048)
  t467 = extract<47:40>(v2048)
  t468 = extract<39:32>(v2048)
  t469 = extract<31:24>(v2048)
  t470 = extract<23:16>(v2048)
  t471 = extract<15:8>(v2048)
  t472 = extract<63:56>(v2050)
  t473 = extract<55:48>(v2050)
  t474 = extract<47:40>(v2050)
  t475 = extract<39:32>(v2050)
  t476 = extract<31:24>(v2050)
  t477 = extract<23:16>(v2050)
  t478 = extract<15:8>(v2050)
  t479 = extract<63:56>(v2054)
  t480 = extract<55:48>(v2054)
  t481 = extract<47:40>(v2054)
  t482 = extract<39:32>(v2054)
  t483 = extract<31:24>(v2054)
  t484 = extract<23:16>(v2054)
  t485 = extract<15:8>(v2054)
  t486 = extract<63:56>(v2058)
  t487 = extract<55:48>(v2058)
  t488 = extract<47:40>(v2058)
  t489 = extract<39:32>(v2058)
  t490 = extract<31:24>(v2058)
  t491 = extract<23:16>(v2058)
  t492 = extract<15:8>(v2058)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2051)
  t501 = extract<55:48>(v2051)
  t502 = extract<47:40>(v2051)
  t503 = extract<39:32>(v2051)
  t504 = extract<31:24>(v2051)
  t505 = extract<23:16>(v2051)
  t506 = extract<15:8>(v2051)
  t507 = extract<63:56>(v2053)
  t508 = extract<55:48>(v2053)
  t509 = extract<47:40>(v2053)
  t510 = extract<39:32>(v2053)
  t511 = extract<31:24>(v2053)
  t512 = extract<23:16>(v2053)
  t513 = extract<15:8>(v2053)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2057)
  t522 = extract<55:48>(v2057)
  t523 = extract<47:40>(v2057)
  t524 = extract<39:32>(v2057)
  t525 = extract<31:24>(v2057)
  t526 = extract<23:16>(v2057)
  t527 = extract<15:8>(v2057)
  t528 = extract<63:56>(v2403)
  t529 = extract<55:48>(v2403)
  t530 = extract<47:40>(v2403)
  t531 = extract<39:32>(v2403)
  t532 = extract<31:24>(v2403)
  t533 = extract<23:16>(v2403)
  t534 = extract<15:8>(v2403)
  t535 = extract<63:56>(v2059)
  t536 = extract<55:48>(v2059)
  t537 = extract<47:40>(v2059)
  t538 = extract<39:32>(v2059)
  t539 = extract<31:24>(v2059)
  t540 = extract<23:16>(v2059)
  t541 = extract<15:8>(v2059)
  t542 = extract<63:56>(v2049)
  t543 = extract<55:48>(v2049)
  t544 = extract<47:40>(v2049)
  t545 = extract<39:32>(v2049)
  t546 = extract<31:24>(v2049)
  t547 = extract<23:16>(v2049)
  t548 = extract<15:8>(v2049)
  t549 = extract<63:56>(v3423)
  t550 = extract<55:48>(v3423)
  t551 = extract<47:40>(v3423)
  t552 = extract<39:32>(v3423)
  t553 = extract<31:24>(v3423)
  t554 = extract<23:16>(v3423)
  t555 = extract<15:8>(v3423)
  t556 = extract<63:56>(v3436)
  t557 = extract<55:48>(v3436)
  t558 = extract<47:40>(v3436)
  t559 = extract<39:32>(v3436)
  t560 = extract<31:24>(v3436)
  t561 = extract<23:16>(v3436)
  t562 = extract<15:8>(v3436)
  t563 = extract<63:56>(v3462)
  t564 = extract<55:48>(v3462)
  t565 = extract<47:40>(v3462)
  t566 = extract<39:32>(v3462)
  t567 = extract<31:24>(v3462)
  t568 = extract<23:16>(v3462)
  t569 = extract<15:8>(v3462)
  t570 = extract<63:56>(v3475)
  t571 = extract<55:48>(v3475)
  t572 = extract<47:40>(v3475)
  t573 = extract<39:32>(v3475)
  t574 = extract<31:24>(v3475)
  t575 = extract<23:16>(v3475)
  t576 = extract<15:8>(v3475)
  t577 = extract<63:56>(v3490)
  t578 = extract<55:48>(v3490)
  t579 = extract<47:40>(v3490)
  t580 = extract<39:32>(v3490)
  t581 = extract<31:24>(v3490)
  t582 = extract<23:16>(v3490)
  t583 = extract<15:8>(v3490)
  t584 = extract<63:56>(v3503)
  t585 = extract<55:48>(v3503)
  t586 = extract<47:40>(v3503)
  t587 = extract<39:32>(v3503)
  t588 = extract<31:24>(v3503)
  t589 = extract<23:16>(v3503)
  t590 = extract<15:8>(v3503)
  t591 = (v5408 - v5415)
  t592 = (0x1 & ((v5331 == 1) ? 0x1 : 0x0))
  t593 = zext<?>(v5456)
  t594 = (extract<31:0>(v5454) & v5457)
  t595 = extract<63:56>(v5501)
  t596 = extract<55:48>(v5501)
  t597 = extract<47:40>(v5501)
  t598 = extract<39:32>(v5501)
  t599 = extract<31:24>(v5500)
  t600 = extract<23:16>(v5500)
  t601 = extract<15:8>(v5500)
  t602 = extract<63:56>(v5530)
  t603 = extract<55:48>(v5530)
  t604 = extract<47:40>(v5530)
  t605 = extract<39:32>(v5530)
  t606 = extract<31:24>(v5530)
  t607 = extract<23:16>(v5530)
  t608 = extract<15:8>(v5530)
  t609 = (v5909 - v5916)
  t610 = (0x1 & ((v5837 == 1) ? 0x1 : 0x0))
  t611 = zext<?>(v5975)
  t612 = (extract<31:0>(v5933) & v5976)
  t613 = extract<63:56>(v5980)
  t614 = extract<55:48>(v5980)
  t615 = extract<47:40>(v5980)
  t616 = extract<39:32>(v5980)
  t617 = extract<31:24>(v5979)
  t618 = extract<23:16>(v5979)
  t619 = extract<15:8>(v5979)
  t620 = extract<63:56>(v6519)
  t621 = extract<55:48>(v6519)
  t622 = extract<47:40>(v6519)
  t623 = extract<39:32>(v6519)
  t624 = extract<31:24>(v6519)
  t625 = extract<23:16>(v6519)
  t626 = extract<15:8>(v6519)
  t627 = extract<63:56>(v6678)
  t628 = extract<55:48>(v6678)
  t629 = extract<47:40>(v6678)
  t630 = extract<39:32>(v6678)
  t631 = extract<31:24>(v6678)
  t632 = extract<23:16>(v6678)
  t633 = extract<15:8>(v6678)
  t634 = extract<63:56>(v6818)
  t635 = extract<55:48>(v6818)
  t636 = extract<47:40>(v6818)
  t637 = extract<39:32>(v6818)
  t638 = extract<31:24>(v6818)
  t639 = extract<23:16>(v6818)
  t640 = extract<15:8>(v6818)
  t641 = extract<63:56>(v6927)
  t642 = extract<55:48>(v6927)
  t643 = extract<47:40>(v6927)
  t644 = extract<39:32>(v6927)
  t645 = extract<31:24>(v6927)
  t646 = extract<23:16>(v6927)
  t647 = extract<15:8>(v6927)
  t648 = extract<63:56>(v7008)
  t649 = extract<55:48>(v7008)
  t650 = extract<47:40>(v7008)
  t651 = extract<39:32>(v7008)
  t652 = extract<31:24>(v7008)
  t653 = extract<23:16>(v7008)
  t654 = extract<15:8>(v7008)
  t655 = extract<63:56>(v7096)
  t656 = extract<55:48>(v7096)
  t657 = extract<47:40>(v7096)
  t658 = extract<39:32>(v7096)
  t659 = extract<31:24>(v7096)
  t660 = extract<23:16>(v7096)
  t661 = extract<15:8>(v7096)
  t662 = extract<63:56>(v7119)
  t663 = extract<55:48>(v7119)
  t664 = extract<47:40>(v7119)
  t665 = extract<39:32>(v7119)
  t666 = extract<31:24>(v7119)
  t667 = extract<23:16>(v7119)
  t668 = extract<15:8>(v7119)
  t669 = extract<63:56>(v7366)
  t670 = extract<55:48>(v7366)
  t671 = extract<47:40>(v7366)
  t672 = extract<39:32>(v7366)
  t673 = extract<31:24>(v7366)
  t674 = extract<23:16>(v7366)
  t675 = extract<15:8>(v7366)
  t676 = extract<63:56>(v6741)
  t677 = extract<55:48>(v6741)
  t678 = extract<47:40>(v6741)
  t679 = extract<39:32>(v6741)
  t680 = extract<31:24>(v6741)
  t681 = extract<23:16>(v6741)
  t682 = extract<15:8>(v6741)
  t683 = extract<63:56>(v7390)
  t684 = extract<55:48>(v7390)
  t685 = extract<47:40>(v7390)
  t686 = extract<39:32>(v7390)
  t687 = extract<31:24>(v7390)
  t688 = extract<23:16>(v7390)
  t689 = extract<15:8>(v7390)
  t690 = extract<63:56>(v7403)
  t691 = extract<55:48>(v7403)
  t692 = extract<47:40>(v7403)
  t693 = extract<39:32>(v7403)
  t694 = extract<31:24>(v7403)
  t695 = extract<23:16>(v7403)
  t696 = extract<15:8>(v7403)
  t697 = extract<63:56>(v7592)
  t698 = extract<55:48>(v7592)
  t699 = extract<47:40>(v7592)
  t700 = extract<39:32>(v7592)
  t701 = extract<31:24>(v7592)
  t702 = extract<23:16>(v7592)
  t703 = extract<15:8>(v7592)
  t704 = extract<63:56>(v7898)
  t705 = extract<55:48>(v7898)
  t706 = extract<47:40>(v7898)
  t707 = extract<39:32>(v7898)
  t708 = extract<31:24>(v7898)
  t709 = extract<23:16>(v7898)
  t710 = extract<15:8>(v7898)
  t711 = extract<63:56>(v7969)
  t712 = extract<55:48>(v7969)
  t713 = extract<47:40>(v7969)
  t714 = extract<39:32>(v7969)
  t715 = extract<31:24>(v7969)
  t716 = extract<23:16>(v7969)
  t717 = extract<15:8>(v7969)
  t718 = extract<63:56>(v8235)
  t719 = extract<55:48>(v8235)
  t720 = extract<47:40>(v8235)
  t721 = extract<39:32>(v8235)
  t722 = extract<31:24>(v8235)
  t723 = extract<23:16>(v8235)
  t724 = extract<15:8>(v8235)
  t725 = extract<63:56>(v8262)
  t726 = extract<55:48>(v8262)
  t727 = extract<47:40>(v8262)
  t728 = extract<39:32>(v8262)
  t729 = extract<31:24>(v8262)
  t730 = extract<23:16>(v8262)
  t731 = extract<15:8>(v8262)
  t732 = extract<63:56>(v8275)
  t733 = extract<55:48>(v8275)
  t734 = extract<47:40>(v8275)
  t735 = extract<39:32>(v8275)
  t736 = extract<31:24>(v8275)
  t737 = extract<23:16>(v8275)
  t738 = extract<15:8>(v8275)
  t739 = extract<63:56>(v8288)
  t740 = extract<55:48>(v8288)
  t741 = extract<47:40>(v8288)
  t742 = extract<39:32>(v8288)
  t743 = extract<31:24>(v8288)
  t744 = extract<23:16>(v8288)
  t745 = extract<15:8>(v8288)
  t746 = extract<63:56>(v8399)
  t747 = extract<55:48>(v8399)
  t748 = extract<47:40>(v8399)
  t749 = extract<39:32>(v8399)
  t750 = extract<31:24>(v8399)
  t751 = extract<23:16>(v8399)
  t752 = extract<15:8>(v8399)
  t753 = extract<63:56>(v8425)
  t754 = extract<55:48>(v8425)
  t755 = extract<47:40>(v8425)
  t756 = extract<39:32>(v8425)
  t757 = extract<31:24>(v8425)
  t758 = extract<23:16>(v8425)
  t759 = extract<15:8>(v8425)
  t760 = extract<63:56>(v8438)
  t761 = extract<55:48>(v8438)
  t762 = extract<47:40>(v8438)
  t763 = extract<39:32>(v8438)
  t764 = extract<31:24>(v8438)
  t765 = extract<23:16>(v8438)
  t766 = extract<15:8>(v8438)
  t767 = extract<63:56>(v8451)
  t768 = extract<55:48>(v8451)
  t769 = extract<47:40>(v8451)
  t770 = extract<39:32>(v8451)
  t771 = extract<31:24>(v8451)
  t772 = extract<23:16>(v8451)
  t773 = extract<15:8>(v8451)
  t774 = extract<63:56>(v8466)
  t775 = extract<55:48>(v8466)
  t776 = extract<47:40>(v8466)
  t777 = extract<39:32>(v8466)
  t778 = extract<31:24>(v8466)
  t779 = extract<23:16>(v8466)
  t780 = extract<15:8>(v8466)
  t781 = extract<63:56>(v8395)
  t782 = extract<55:48>(v8395)
  t783 = extract<47:40>(v8395)
  t784 = extract<39:32>(v8395)
  t785 = extract<31:24>(v8395)
  t786 = extract<23:16>(v8395)
  t787 = extract<15:8>(v8395)
  t788 = extract<63:56>(v8691)
  t789 = extract<55:48>(v8691)
  t790 = extract<47:40>(v8691)
  t791 = extract<39:32>(v8691)
  t792 = extract<31:24>(v8691)
  t793 = extract<23:16>(v8691)
  t794 = extract<15:8>(v8691)
  t795 = extract<63:56>(v8959)
  t796 = extract<55:48>(v8959)
  t797 = extract<47:40>(v8959)
  t798 = extract<39:32>(v8959)
  t799 = extract<31:24>(v8959)
  t800 = extract<23:16>(v8959)
  t801 = extract<15:8>(v8959)
  t802 = (v9179 - v9186)
  t803 = (extract<31:0>(v9198) & extract<31:0>(v9126))
  t804 = extract<63:56>(v9201)
  t805 = extract<55:48>(v9201)
  t806 = extract<47:40>(v9201)
  t807 = extract<39:32>(v9201)
  t808 = extract<31:24>(v9200)
  t809 = extract<23:16>(v9200)
  t810 = extract<15:8>(v9200)
  t811 = extract<63:56>(v9444)
  t812 = extract<55:48>(v9444)
  t813 = extract<47:40>(v9444)
  t814 = extract<39:32>(v9444)
  t815 = extract<31:24>(v9444)
  t816 = extract<23:16>(v9444)
  t817 = extract<15:8>(v9444)
  t818 = extract<63:56>(v8464)
  t819 = extract<55:48>(v8464)
  t820 = extract<47:40>(v8464)
  t821 = extract<39:32>(v8464)
  t822 = extract<31:24>(v8464)
  t823 = extract<23:16>(v8464)
  t824 = extract<15:8>(v8464)
  t825 = extract<63:56>(v9549)
  t826 = extract<55:48>(v9549)
  t827 = extract<47:40>(v9549)
  t828 = extract<39:32>(v9549)
  t829 = extract<31:24>(v9549)
  t830 = extract<23:16>(v9549)
  t831 = extract<15:8>(v9549)
  t832 = (0x1 & ((v9449 == 1) ? 0x1 : 0x0))
  t833 = zext<?>(v9611)
  t834 = (extract<31:0>(v9569) & v9612)
  t835 = extract<63:56>(v9616)
  t836 = extract<55:48>(v9616)
  t837 = extract<47:40>(v9616)
  t838 = extract<39:32>(v9616)
  t839 = extract<31:24>(v9615)
  t840 = extract<23:16>(v9615)
  t841 = extract<15:8>(v9615)
  t842 = extract<63:56>(v10685)
  t843 = extract<55:48>(v10685)
  t844 = extract<47:40>(v10685)
  t845 = extract<39:32>(v10685)
  t846 = extract<31:24>(v10685)
  t847 = extract<23:16>(v10685)
  t848 = extract<15:8>(v10685)
  t849 = extract<31:0>(v10706)
  t850 = (v10708 & 0x3fffffff)
  t851 = (v10721 & 0xbe2b8f1)
  t852 = (v10724 + v10724)
  t853 = (0xbe2b8f1 + extract<31:0>(v10706))
  t854 = (v10741 & 0x3fffffff)
  t855 = -(v10732)
  t856 = extract<31:0>((v10706 + v10759))
  t857 = (v10767 + 0xbe2b8f1)
  t858 = (v10770 & 0x3fffffff)
  t859 = extract<31:0>(v10789)
  t860 = (v10796 & 0x3fffffff)
  t861 = (extract<31:0>(v10811) & 0x22dfd6d6)
  t862 = (v10779 - v10750)
  t863 = (v10750 - v10711)
  t864 = ((extract<31:0>(v10789) + 0x316feb6b) + zext<?>(v10845))
  t865 = (v10851 - v10818)
  t866 = (v10862 - extract<31:0>(v10841))
  t867 = (v10871 & 0x3fffffff)
  t868 = (v10851 & 0x3fffffff)
  t869 = (v10896 - v10904)
  t870 = (v10818 | extract<31:0>(v10841))
  t871 = -(v10947)
  t872 = (v10955 & 0x3fffffff)
  t873 = (v10904 - v10799)
  t874 = (((extract<7:0>(v10914) + zext<?>(v10997)) - ((((((~(v10835) & ~(v10839)) == 1) ? 0x1 : 0x0) & ((v10969 == 1) ? 0x1 : 0x0)) | (((~(v10939) & ~(v10943)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v10923) & 0x3))) + 0x9)
  t875 = zext<?>(v11053)
  t876 = extract<31:0>(v10809)
  t877 = (v11071 & 0x2e570d44)
  t878 = (v11074 + v11074)
  t879 = extract<63:56>(v11115)
  t880 = extract<55:48>(v11115)
  t881 = extract<47:40>(v11115)
  t882 = extract<39:32>(v11115)
  t883 = extract<31:24>(v11115)
  t884 = extract<23:16>(v11115)
  t885 = extract<15:8>(v11115)
  t886 = extract<63:56>(v11135)
  t887 = extract<55:48>(v11135)
  t888 = extract<47:40>(v11135)
  t889 = extract<39:32>(v11135)
  t890 = extract<31:24>(v11135)
  t891 = extract<23:16>(v11135)
  t892 = extract<15:8>(v11135)
  t893 = extract<63:56>(v11064)
  t894 = extract<55:48>(v11064)
  t895 = extract<47:40>(v11064)
  t896 = extract<39:32>(v11064)
  t897 = extract<31:24>(v11064)
  t898 = extract<23:16>(v11064)
  t899 = extract<15:8>(v11064)
  t900 = (extract<31:0>(v11211) & 0x6366409)
  t901 = (v11195 - v11188)
  t902 = (extract<31:0>(v11204) + zext<?>(v11228))
  t903 = (v11195 - v11243)
  t904 = (v11234 - (v11218 + zext<?>(v11252)))
  t905 = (v11258 + 0x231b3204)
  t906 = extract<63:56>(v11544)
  t907 = extract<55:48>(v11544)
  t908 = extract<47:40>(v11544)
  t909 = extract<39:32>(v11544)
  t910 = extract<31:24>(v11544)
  t911 = extract<23:16>(v11544)
  t912 = extract<15:8>(v11544)
  t913 = extract<63:56>(v11874)
  t914 = extract<55:48>(v11874)
  t915 = extract<47:40>(v11874)
  t916 = extract<39:32>(v11874)
  t917 = extract<31:24>(v11874)
  t918 = extract<23:16>(v11874)
  t919 = extract<15:8>(v11874)
  t920 = extract<63:56>(v11440)
  t921 = extract<55:48>(v11440)
  t922 = extract<47:40>(v11440)
  t923 = extract<39:32>(v11440)
  t924 = extract<31:24>(v11440)
  t925 = extract<23:16>(v11440)
  t926 = extract<15:8>(v11440)
  t927 = extract<63:56>(v11566)
  t928 = extract<55:48>(v11566)
  t929 = extract<47:40>(v11566)
  t930 = extract<39:32>(v11566)
  t931 = extract<31:24>(v11566)
  t932 = extract<23:16>(v11566)
  t933 = extract<15:8>(v11566)
  t934 = extract<63:56>(v11630)
  t935 = extract<55:48>(v11630)
  t936 = extract<47:40>(v11630)
  t937 = extract<39:32>(v11630)
  t938 = extract<31:24>(v11630)
  t939 = extract<23:16>(v11630)
  t940 = extract<15:8>(v11630)
  t941 = extract<63:56>(v11702)
  t942 = extract<55:48>(v11702)
  t943 = extract<47:40>(v11702)
  t944 = extract<39:32>(v11702)
  t945 = extract<31:24>(v11702)
  t946 = extract<23:16>(v11702)
  t947 = extract<15:8>(v11702)
  t948 = extract<63:56>(v11830)
  t949 = extract<55:48>(v11830)
  t950 = extract<47:40>(v11830)
  t951 = extract<39:32>(v11830)
  t952 = extract<31:24>(v11830)
  t953 = extract<23:16>(v11830)
  t954 = extract<15:8>(v11830)
  t955 = (((v11868 == 0) ? 0x1 : 0x0) & 0xe6)
  t956 = zext<?>(v11969)
  t957 = extract<63:56>(v11993)
  t958 = extract<55:48>(v11993)
  t959 = extract<47:40>(v11993)
  t960 = extract<39:32>(v11993)
  t961 = extract<31:24>(v11993)
  t962 = extract<23:16>(v11993)
  t963 = extract<15:8>(v11993)
  t964 = extract<63:56>(v12028)
  t965 = extract<55:48>(v12028)
  t966 = extract<47:40>(v12028)
  t967 = extract<39:32>(v12028)
  t968 = extract<31:24>(v12028)
  t969 = extract<23:16>(v12028)
  t970 = extract<15:8>(v12028)
  t971 = extract<63:56>(v12123)
  t972 = extract<55:48>(v12123)
  t973 = extract<47:40>(v12123)
  t974 = extract<39:32>(v12123)
  t975 = extract<31:24>(v12123)
  t976 = extract<23:16>(v12123)
  t977 = extract<15:8>(v12123)
  t978 = extract<63:56>(v12180)
  t979 = extract<55:48>(v12180)
  t980 = extract<47:40>(v12180)
  t981 = extract<39:32>(v12180)
  t982 = extract<31:24>(v12180)
  t983 = extract<23:16>(v12180)
  t984 = extract<15:8>(v12180)
  t985 = extract<63:56>(v12209)
  t986 = extract<55:48>(v12209)
  t987 = extract<47:40>(v12209)
  t988 = extract<39:32>(v12209)
  t989 = extract<31:24>(v12209)
  t990 = extract<23:16>(v12209)
  t991 = extract<15:8>(v12209)
  t992 = extract<63:56>(v12452)
  t993 = extract<55:48>(v12452)
  t994 = extract<47:40>(v12452)
  t995 = extract<39:32>(v12452)
  t996 = extract<31:24>(v12452)
  t997 = extract<23:16>(v12452)
  t998 = extract<15:8>(v12452)
  t999 = extract<63:56>(v12428)
  t1000 = extract<55:48>(v12428)
  t1001 = extract<47:40>(v12428)
  t1002 = extract<39:32>(v12428)
  t1003 = extract<31:24>(v12428)
  t1004 = extract<23:16>(v12428)
  t1005 = extract<15:8>(v12428)
  t1006 = extract<63:56>(v12436)
  t1007 = extract<55:48>(v12436)
  t1008 = extract<47:40>(v12436)
  t1009 = extract<39:32>(v12436)
  t1010 = extract<31:24>(v12436)
  t1011 = extract<23:16>(v12436)
  t1012 = extract<15:8>(v12436)
  t1013 = extract<63:56>(v12468)
  t1014 = extract<55:48>(v12468)
  t1015 = extract<47:40>(v12468)
  t1016 = extract<39:32>(v12468)
  t1017 = extract<31:24>(v12468)
  t1018 = extract<23:16>(v12468)
  t1019 = extract<15:8>(v12468)
  t1020 = extract<63:56>(v12466)
  t1021 = extract<55:48>(v12466)
  t1022 = extract<47:40>(v12466)
  t1023 = extract<39:32>(v12466)
  t1024 = extract<31:24>(v12466)
  t1025 = extract<23:16>(v12466)
  t1026 = extract<15:8>(v12466)
  t1027 = extract<63:56>(-(v12723))
  t1028 = extract<55:48>(-(v12723))
  t1029 = extract<47:40>(-(v12723))
  t1030 = extract<39:32>(-(v12723))
  t1031 = extract<31:24>(-(v12723))
  t1032 = extract<23:16>(-(v12723))
  t1033 = extract<15:8>(-(v12723))
  t1034 = -(v12723)
  t1035 = (v12782 - 0x40)
  t1036 = (v12782 - 0x320)
  t1037 = extract<63:56>(v12763)
  t1038 = extract<55:48>(v12763)
  t1039 = extract<47:40>(v12763)
  t1040 = extract<39:32>(v12763)
  t1041 = extract<31:24>(v12763)
  t1042 = extract<23:16>(v12763)
  t1043 = extract<15:8>(v12763)
  t1044 = extract<63:56>(v12782)
  t1045 = extract<55:48>(v12782)
  t1046 = extract<47:40>(v12782)
  t1047 = extract<39:32>(v12782)
  t1048 = extract<31:24>(v12782)
  t1049 = extract<23:16>(v12782)
  t1050 = extract<15:8>(v12782)
  t1051 = extract<63:56>(v12790)
  t1052 = extract<55:48>(v12790)
  t1053 = extract<47:40>(v12790)
  t1054 = extract<39:32>(v12790)
  t1055 = extract<31:24>(v12790)
  t1056 = extract<23:16>(v12790)
  t1057 = extract<15:8>(v12790)
  t1058 = extract<63:56>(v12811)
  t1059 = extract<55:48>(v12811)
  t1060 = extract<47:40>(v12811)
  t1061 = extract<39:32>(v12811)
  t1062 = extract<31:24>(v12811)
  t1063 = extract<23:16>(v12811)
  t1064 = extract<15:8>(v12811)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d3063: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c3b982: mov rbp, rsp
    rbp = v2770;

    // 0x141c3b98c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c3b994: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141c3b9ae: mov r13, rcx
    r13 = v2813;

    // 0x141c3b9be: mov rsi, rdx
    rsi = v2792;

    // 0x141c3b9c1: mov r14, rdx
    r14 = v2792;

    // 0x141c3b9d2: mov rax, rsi
    rax = v2830;

    // 0x141c3b9d8: mov rdi, rax
    rdi = v2841;

    // 0x141c3b9ed: mov rax, rcx
    rax = v2819;

    // 0x141c3b9f3: add rax, rdi
    rax = v2846;

    // 0x141c3ba26: mov rsi, rax
    rsi = v2869;

    // 0x141c3ba32: mov r8, rax
    r8 = v2869;

    // 0x141c3ba62: mov r10, rax
    r10 = v2869;

    // 0x141c3ba9d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141c3bb0d: mov r10, r11
    r10 = v2794;

    // 0x141c3bb14: mov r9, rdi
    r9 = v3307;

    // 0x141c3bb17: mov rax, rsi
    rax = v3227;

    // 0x141c3bb1d: mov rdi, rax
    rdi = v3313;

    // 0x141c3bb30: imul r8, r9
    r8 = v3333;

    // 0x141c3bb34: mov r11, r9
    r11 = v3309;

    // 0x141c3bb61: add rdx, r9
    rdx = v3390;

    // 0x141c3bb64: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141c3bb6f: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141c3bb78: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141c3bb8a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141c3bb93: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141c3bb9f: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141c3bba7: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141c3bbb3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141c3bbfe: add rdi, r8
    rdi = v3574;

    // 0x141c3bc1c: mov rdi, r9
    rdi = v3488;

    // 0x141c3bc26: mov rdx, r9
    rdx = v3488;

    // 0x141c3bc40: mov rcx, qword ptr [rcx + rsi]
    rcx = v3586;

    // 0x141c3bc58: mov rdx, rax
    rdx = v3313;

    // 0x141c3bc7e: mov r8, r11
    r8 = v3345;

    // 0x141c3bc81: imul rsi, r11
    rsi = v3695;

    // 0x141c3bca2: add rcx, rdx
    rcx = v3768;

    // 0x141c3bcaf: mov rdi, qword ptr [rdx + rcx]
    rdi = v3586;

    // 0x141c3bcc0: mov rcx, rax
    rcx = v3313;

    // 0x141c3bcd3: imul rdx, r8
    rdx = v3813;

    // 0x141c3bd05: add r11, rsi
    r11 = v3879;

    // 0x141c3bd15: mov rcx, rax
    rcx = v3313;

    // 0x141c3bd28: imul rdx, r8
    rdx = v3920;

    // 0x141c3bd57: imul rcx, r8
    rcx = v3989;

    // 0x141c3bd89: add rsi, rdx
    rsi = v4044;

    // 0x141c3bd9a: mov rcx, r14
    rcx = v2828;

    // 0x141c3bdab: mov rax, rcx
    rax = v4099;

    // 0x141c3bdb1: mov rsi, rax
    rsi = v4110;

    // 0x141c3bdd1: add rbx, rdi
    rbx = v3790;

    // 0x141c3bddb: mov r12, r10
    r12 = v3305;

    // 0x141c3bdff: mov r8, rdx
    r8 = v4217;

    // 0x141c3be02: add rax, rsi
    rax = v4115;

    // 0x141c3be2c: mov r14, rax
    r14 = v4223;

    // 0x141c3be33: mov rsi, rax
    rsi = v4223;

    // 0x141c3be75: mov rdx, rax
    rdx = v4223;

    // 0x141c3bef3: mov r15, r12
    r15 = v4184;

    // 0x141c3bf00: mov rbx, rdx
    rbx = v4612;

    // 0x141c3bf14: mov r8, qword ptr [rbp - 0x88]
    r8 = v3790;

    // 0x141c3bf1b: mov rdi, r8
    rdi = v4661;

    // 0x141c3bf25: mov rcx, rdi
    rcx = v4672;

    // 0x141c3bf2c: mov rsi, rdi
    rsi = v4672;

    // 0x141c3bf54: mov rdi, r8
    rdi = v4661;

    // 0x141c3bf57: mov r10, r8
    r10 = v4661;

    // 0x141c3bf61: mov rcx, rdi
    rcx = v4735;

    // 0x141c3bf68: mov rdx, rdi
    rdx = v4735;

    // 0x141c3bf86: mov r9, r10
    r9 = v4726;

    // 0x141c3bf90: mov rcx, r9
    rcx = v4793;

    // 0x141c3bf97: mov rdi, r9
    rdi = v4793;

    // 0x141c3bfc2: mov r8, r10
    r8 = v4726;

    // 0x141c3bfcc: mov rcx, r8
    rcx = v4861;

    // 0x141c3bfd3: mov r9, r8
    r9 = v4861;

    // 0x141c3c006: add r14, rbx
    r14 = v4646;

    // 0x141c3c023: mov r8, r10
    r8 = v4726;

    // 0x141c3c02d: mov rcx, r8
    rcx = v4976;

    // 0x141c3c034: mov r9, r8
    r9 = v4976;

    // 0x141c3c03b: shr r9, cl
    r9 = v4991;

    // 0x141c3c05f: mov rbx, rcx
    rbx = v5037;

    // 0x141c3c070: mov r13, qword ptr [rbp - 0x38]
    r13 = v3475;

    // 0x141c3c074: mov rdi, r13
    rdi = v5059;

    // 0x141c3c077: xor rdi, rsi
    rdi = t1;

    // 0x141c3c07a: imul rdi, rsi
    rdi = t2;

    // 0x141c3c07e: mov rcx, rdi
    rcx = v5070;

    // 0x141c3c081: shr rcx, 0x3c
    rcx = t3;

    // 0x141c3c085: mov rdx, rdi
    rdx = v5070;

    // 0x141c3c088: shr rdx, 0x20
    rdx = t4;

    // 0x141c3c08c: shr rdx, cl
    rdx = t5;

    // 0x141c3c099: mov r9, r13
    r9 = v5059;

    // 0x141c3c09c: xor r9, r8
    r9 = t6;

    // 0x141c3c09f: imul r9, r8
    r9 = t7;

    // 0x141c3c0a3: mov rcx, r9
    rcx = v5110;

    // 0x141c3c0a6: shr rcx, 0x3c
    rcx = t8;

    // 0x141c3c0aa: mov r10, r9
    r10 = v5110;

    // 0x141c3c0ad: shr r10, 0x20
    r10 = t9;

    // 0x141c3c0b1: shr r10, cl
    r10 = t10;

    // 0x141c3c0b4: xor rdx, rdi
    rdx = t11;

    // 0x141c3c0b7: imul rdx, rsi
    rdx = t12;

    // 0x141c3c0bb: xor r10, r9
    r10 = t13;

    // 0x141c3c0be: imul r10, r8
    r10 = t14;

    // 0x141c3c0c6: mov r14, r15
    r14 = v4628;

    // 0x141c3c0cc: mov rax, qword ptr [rbp - 0x20]
    rax = v3728;

    // 0x141c3c0e0: sub r15, r12
    r15 = v5189;

    // 0x141c3c0e3: imul r15, rcx
    r15 = v5191;

    // 0x141c3c0e7: xor r10, rdx
    r10 = t15;

    // 0x141c3c0f6: xor rdi, r10
    rdi = t16;

    // 0x141c3c0f9: setne cl
    rcx = t17;

    // 0x141c3c10d: mov r9, r13
    r9 = v5059;

    // 0x141c3c110: xor r9, r8
    r9 = t18;

    // 0x141c3c113: imul r9, r8
    r9 = t19;

    // 0x141c3c117: mov rcx, r9
    rcx = v5250;

    // 0x141c3c11a: shr rcx, 0x3c
    rcx = t20;

    // 0x141c3c11e: mov r10, r9
    r10 = v5250;

    // 0x141c3c121: shr r10, 0x20
    r10 = t21;

    // 0x141c3c125: shr r10, cl
    r10 = t22;

    // 0x141c3c128: xor r10, r9
    r10 = t23;

    // 0x141c3c12b: imul r10, r8
    r10 = t24;

    // 0x141c3c12f: xor r10, rdx
    r10 = t25;

    // 0x141c3c13e: xor rcx, r10
    rcx = t26;

    // 0x141c3c141: setne sil
    rsi = t27;

    // 0x141c3c14c: or rcx, rdi
    rcx = t28;

    // 0x141c3c14f: sete bl
    rbx = t29;

    // 0x141c3c15c: mov r8, r13
    r8 = v5059;

    // 0x141c3c15f: xor r8, rdi
    r8 = t30;

    // 0x141c3c162: imul r8, rdi
    r8 = t31;

    // 0x141c3c166: mov rcx, r8
    rcx = v5346;

    // 0x141c3c169: shr rcx, 0x3c
    rcx = t32;

    // 0x141c3c16d: mov r9, r8
    r9 = v5346;

    // 0x141c3c170: shr r9, 0x20
    r9 = t33;

    // 0x141c3c174: shr r9, cl
    r9 = t34;

    // 0x141c3c181: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4163;

    // 0x141c3c189: xor r9, r8
    r9 = t35;

    // 0x141c3c18c: imul r9, rdi
    r9 = t36;

    // 0x141c3c190: and al, bl
    rax = t37;

    // 0x141c3c192: xor r9, rdx
    r9 = t38;

    // 0x141c3c1a7: setne r8b
    r8 = t39;

    // 0x141c3c1b2: sete dil
    rdi = t40;

    // 0x141c3c1b6: mov r10, rdi
    r10 = v5452;

    // 0x141c3c1b9: movzx edi, al
    rdi = t41;

    // 0x141c3c1c6: mov r9, r13
    r9 = v5059;

    // 0x141c3c1c9: xor r9, r8
    r9 = t42;

    // 0x141c3c1cc: imul r9, r8
    r9 = t43;

    // 0x141c3c1d0: mov rcx, r9
    rcx = v5471;

    // 0x141c3c1d3: shr rcx, 0x3c
    rcx = t44;

    // 0x141c3c1d7: mov r11, r9
    r11 = v5471;

    // 0x141c3c1da: shr r11, 0x20
    r11 = t45;

    // 0x141c3c1de: shr r11, cl
    r11 = t46;

    // 0x141c3c1e1: and r10d, edi
    r10 = t47;

    // 0x141c3c1e8: xor r11, r9
    r11 = t48;

    // 0x141c3c1eb: imul r11, r8
    r11 = t49;

    // 0x141c3c1ef: xor r11, rdx
    r11 = t50;

    // 0x141c3c1f9: add r15, r12
    r15 = v5199;

    // 0x141c3c1fc: mov rax, r11
    rax = v5530;

    // 0x141c3c1ff: sub rax, r15
    rax = t51;

    // 0x141c3c20c: add r8, rax
    r8 = t52;

    // 0x141c3c20f: imul r8, r10
    r8 = t53;

    // 0x141c3c222: mov r13, r14
    r13 = v5165;

    // 0x141c3c228: add r8, r15
    r8 = t54;

    // 0x141c3c235: mov r14, qword ptr [rbp - 0x10]
    r14 = v3462;

    // 0x141c3c239: mov r9, r14
    r9 = v5611;

    // 0x141c3c23c: xor r9, rdi
    r9 = t55;

    // 0x141c3c23f: imul r9, rdi
    r9 = t56;

    // 0x141c3c243: mov rcx, r9
    rcx = v5622;

    // 0x141c3c246: shr rcx, 0x3c
    rcx = t57;

    // 0x141c3c24a: mov rdx, r9
    rdx = v5622;

    // 0x141c3c24d: shr rdx, 0x20
    rdx = t58;

    // 0x141c3c251: shr rdx, cl
    rdx = t59;

    // 0x141c3c25e: mov r11, r14
    r11 = v5611;

    // 0x141c3c261: xor r11, r10
    r11 = t60;

    // 0x141c3c264: imul r11, r10
    r11 = t61;

    // 0x141c3c268: mov rcx, r11
    rcx = v5662;

    // 0x141c3c26b: shr rcx, 0x3c
    rcx = t62;

    // 0x141c3c26f: mov rbx, r11
    rbx = v5662;

    // 0x141c3c272: shr rbx, 0x20
    rbx = t63;

    // 0x141c3c276: shr rbx, cl
    rbx = t64;

    // 0x141c3c279: xor rdx, r9
    rdx = t65;

    // 0x141c3c27c: imul rdx, rdi
    rdx = t66;

    // 0x141c3c280: xor rbx, r11
    rbx = t67;

    // 0x141c3c283: imul rbx, r10
    rbx = t68;

    // 0x141c3c287: xor rbx, rdx
    rbx = t69;

    // 0x141c3c294: xor rdi, rbx
    rdi = t70;

    // 0x141c3c2a1: mov r10, r14
    r10 = v5611;

    // 0x141c3c2a4: xor r10, r9
    r10 = t71;

    // 0x141c3c2a7: imul r10, r9
    r10 = t72;

    // 0x141c3c2ab: mov rcx, r10
    rcx = v5740;

    // 0x141c3c2ae: shr rcx, 0x3c
    rcx = t73;

    // 0x141c3c2b2: mov r11, r10
    r11 = v5740;

    // 0x141c3c2b5: shr r11, 0x20
    r11 = t74;

    // 0x141c3c2b9: shr r11, cl
    r11 = t75;

    // 0x141c3c2bc: xor r11, r10
    r11 = t76;

    // 0x141c3c2bf: imul r11, r9
    r11 = t77;

    // 0x141c3c2c3: xor r11, rdx
    r11 = t78;

    // 0x141c3c2d0: xor rcx, r11
    rcx = t79;

    // 0x141c3c2e9: sub r12, r8
    r12 = t80;

    // 0x141c3c2ec: imul r12, rsi
    r12 = v5820;

    // 0x141c3c2f0: or rcx, rdi
    rcx = t81;

    // 0x141c3c2f3: sete bl
    rbx = t82;

    // 0x141c3c300: mov r9, r14
    r9 = v5611;

    // 0x141c3c303: xor r9, rdi
    r9 = t83;

    // 0x141c3c306: imul r9, rdi
    r9 = t84;

    // 0x141c3c30a: mov rcx, r9
    rcx = v5852;

    // 0x141c3c30d: shr rcx, 0x3c
    rcx = t85;

    // 0x141c3c311: mov r10, r9
    r10 = v5852;

    // 0x141c3c314: shr r10, 0x20
    r10 = t86;

    // 0x141c3c318: shr r10, cl
    r10 = t87;

    // 0x141c3c325: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3951;

    // 0x141c3c329: mov r11b, byte ptr [rbp - 0x40]
    r11 = t88;

    // 0x141c3c331: xor r10, r9
    r10 = t89;

    // 0x141c3c334: imul r10, rdi
    r10 = t90;

    // 0x141c3c338: and al, bl
    rax = t91;

    // 0x141c3c33a: xor r10, rdx
    r10 = t92;

    // 0x141c3c34c: sete sil
    rsi = t93;

    // 0x141c3c35a: mov r10, r14
    r10 = v5611;

    // 0x141c3c35d: xor r10, r9
    r10 = t94;

    // 0x141c3c360: imul r10, r9
    r10 = t95;

    // 0x141c3c364: mov rcx, r10
    rcx = v5946;

    // 0x141c3c367: shr rcx, 0x3c
    rcx = t96;

    // 0x141c3c36b: mov rdi, r10
    rdi = v5946;

    // 0x141c3c36e: shr rdi, 0x20
    rdi = t97;

    // 0x141c3c372: shr rdi, cl
    rdi = t98;

    // 0x141c3c375: movzx eax, al
    rax = t99;

    // 0x141c3c378: and esi, eax
    rsi = t100;

    // 0x141c3c37a: mov rax, rsi
    rax = v5980;

    // 0x141c3c381: xor rdi, r10
    rdi = t101;

    // 0x141c3c384: imul rdi, r9
    rdi = t102;

    // 0x141c3c388: xor rdi, rdx
    rdi = t103;

    // 0x141c3c38b: sub rdi, r8
    rdi = t104;

    // 0x141c3c38e: sub rdi, r12
    rdi = t105;

    // 0x141c3c39b: mov r15, qword ptr [rbp - 0x48]
    r15 = v3516;

    // 0x141c3c39f: mov r10, r15
    r10 = v6036;

    // 0x141c3c3a2: xor r10, rdx
    r10 = v6034;

    // 0x141c3c3a9: mov rcx, r10
    rcx = v6047;

    // 0x141c3c3b0: mov r9, r10
    r9 = v6047;

    // 0x141c3c3c4: add rsi, rdi
    rsi = t106;

    // 0x141c3c3d8: mov r10, r15
    r10 = v6036;

    // 0x141c3c3db: xor r10, rdi
    r10 = v6097;

    // 0x141c3c3e2: mov rcx, r10
    rcx = v6108;

    // 0x141c3c3e9: mov rdx, r10
    rdx = v6108;

    // 0x141c3c414: mov r9, r15
    r9 = v6036;

    // 0x141c3c417: xor r9, rdi
    r9 = v6164;

    // 0x141c3c41e: mov rcx, r9
    rcx = v6175;

    // 0x141c3c425: mov r11, r9
    r11 = v6175;

    // 0x141c3c446: imul rsi, rax
    rsi = t107;

    // 0x141c3c44d: mov rax, qword ptr [rbp - 8]
    rax = v2815;

    // 0x141c3c453: lea rdi, [r12 + rsi]
    rdi = t108;

    // 0x141c3c457: add rdi, r8
    rdi = t109;

    // 0x141c3c464: sub r9, rdi
    r9 = t110;

    // 0x141c3c483: mov r11, r15
    r11 = v6036;

    // 0x141c3c486: xor r11, r10
    r11 = v6292;

    // 0x141c3c48d: mov rcx, r11
    rcx = v6303;

    // 0x141c3c494: mov r14, r11
    r14 = v6303;

    // 0x141c3c4c6: mov r14, r15
    r14 = v6036;

    // 0x141c3c4c9: xor r14, r10
    r14 = v6376;

    // 0x141c3c4d0: mov rcx, r14
    rcx = v6387;

    // 0x141c3c4d7: mov r11, r14
    r11 = v6387;

    // 0x141c3c4e4: mov rbx, rax
    rbx = v6374;

    // 0x141c3c4f3: sub r11, r8
    r11 = t111;

    // 0x141c3c4f6: sub r11, r12
    r11 = t112;

    // 0x141c3c4f9: sub r11, rsi
    r11 = t113;

    // 0x141c3c4fc: sub r11, r9
    r11 = v6461;

    // 0x141c3c509: add rax, r11
    rax = t114;

    // 0x141c3c50c: add rdi, qword ptr [rbp - 0x98]
    rdi = t115;

    // 0x141c3c513: add rdi, r9
    rdi = v6487;

    // 0x141c3c520: add rcx, rdi
    rcx = t116;

    // 0x141c3c527: mov r15, rbx
    r15 = v6420;

    // 0x141c3c52a: add rcx, rax
    rcx = v6505;

    // 0x141c3c53b: mov rax, qword ptr [rbp - 0x28]
    rax = v3423;

    // 0x141c3c53f: imul r9, rax
    r9 = t117;

    // 0x141c3c543: mov r8, qword ptr [rbp - 0x38]
    r8 = v3475;

    // 0x141c3c547: sub rax, r8
    rax = t118;

    // 0x141c3c54a: mov r10, qword ptr [rbp - 0x80]
    r10 = v5037;

    // 0x141c3c54e: mov rsi, r10
    rsi = v6556;

    // 0x141c3c551: mov r11, qword ptr [rbp - 0x78]
    r11 = v5171;

    // 0x141c3c555: or rsi, r11
    rsi = v6560;

    // 0x141c3c55c: imul rsi, rax
    rsi = v6548;

    // 0x141c3c560: add r8, rsi
    r8 = t119;

    // 0x141c3c563: sub r9, r8
    r9 = t120;

    // 0x141c3c566: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5501;

    // 0x141c3c56a: imul r9, rbx
    r9 = t121;

    // 0x141c3c56e: add rsi, r9
    rsi = t122;

    // 0x141c3c571: mov rdi, r13
    rdi = v5597;

    // 0x141c3c57c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3661;

    // 0x141c3c586: sub rax, rsi
    rax = t123;

    // 0x141c3c589: sub rdx, r8
    rdx = t124;

    // 0x141c3c58c: sub rdx, r9
    rdx = t125;

    // 0x141c3c58f: add r9, r8
    r9 = t126;

    // 0x141c3c592: mov r13, qword ptr [rbp - 0x10]
    r13 = v5980;

    // 0x141c3c596: mov r14, qword ptr [rbp - 0x20]
    r14 = v5805;

    // 0x141c3c59a: or r13, r14
    r13 = t127;

    // 0x141c3c59d: mov rcx, rax
    rcx = v6642;

    // 0x141c3c5a0: imul rcx, r13
    rcx = t128;

    // 0x141c3c5a4: sub rdx, rcx
    rdx = t129;

    // 0x141c3c5a7: sub rax, rcx
    rax = t130;

    // 0x141c3c5aa: add r9, rcx
    r9 = t131;

    // 0x141c3c5ad: mov r12, qword ptr [rbp - 0x18]
    r12 = v6266;

    // 0x141c3c5b5: sub rax, rdx
    rax = v6699;

    // 0x141c3c5b8: add r9, rdx
    r9 = v6707;

    // 0x141c3c5bf: add r9, rax
    r9 = v6729;

    // 0x141c3c5cf: mov r8, rdi
    r8 = v6614;

    // 0x141c3c5d9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3436;

    // 0x141c3c5dd: sub rsi, rax
    rsi = t132;

    // 0x141c3c5ea: add rsi, rcx
    rsi = t133;

    // 0x141c3c5ed: mov rdx, r11
    rdx = v6560;

    // 0x141c3c5f0: or rdx, rbx
    rdx = t134;

    // 0x141c3c5f3: or rdx, r13
    rdx = t135;

    // 0x141c3c5fa: or rdx, r10
    rdx = v6800;

    // 0x141c3c601: imul rdx, rsi
    rdx = t136;

    // 0x141c3c605: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3449;

    // 0x141c3c609: sub rdi, rdx
    rdi = t137;

    // 0x141c3c60c: sub rdi, rax
    rdi = t138;

    // 0x141c3c60f: add rdi, rcx
    rdi = t139;

    // 0x141c3c616: sub rsi, rdi
    rsi = v6783;

    // 0x141c3c619: sub rsi, rdx
    rsi = t140;

    // 0x141c3c61c: add rdx, rax
    rdx = t141;

    // 0x141c3c61f: add rdx, rdi
    rdx = v6886;

    // 0x141c3c62c: add rax, rdx
    rax = t142;

    // 0x141c3c637: add rax, rsi
    rax = v6904;

    // 0x141c3c63e: mov rax, qword ptr [rbp - 0x70]
    rax = v3275;

    // 0x141c3c642: or rax, r12
    rax = v6715;

    // 0x141c3c645: or rax, qword ptr [rbp - 0xb8]
    rax = v5313;

    // 0x141c3c64c: or rax, qword ptr [rbp - 0xc0]
    rax = t143;

    // 0x141c3c653: or rax, qword ptr [rbp - 0xb0]
    rax = t144;

    // 0x141c3c65a: or rax, r13
    rax = t145;

    // 0x141c3c65d: or rax, r15
    rax = v6976;

    // 0x141c3c660: mov rcx, rax
    rcx = v6983;

    // 0x141c3c66d: imul rax, rcx
    rax = t146;

    // 0x141c3c67b: add rcx, rax
    rcx = t147;

    // 0x141c3c67e: imul rcx, qword ptr [rbp - 0x58]
    rcx = t148;

    // 0x141c3c6af: mov rax, qword ptr [rbp - 0x68]
    rax = v3490;

    // 0x141c3c6b3: imul r8, rax
    r8 = t149;

    // 0x141c3c6b7: lea r12, [rcx + rax]
    r12 = t150;

    // 0x141c3c6bb: mov r13, qword ptr [rbp - 0x28]
    r13 = v6562;

    // 0x141c3c6bf: or r13, rbx
    r13 = t151;

    // 0x141c3c6c2: imul r13, r12
    r13 = t152;

    // 0x141c3c6c6: add r8, rcx
    r8 = t153;

    // 0x141c3c6c9: sub r8, r13
    r8 = t154;

    // 0x141c3c6cc: imul r8, r14
    r8 = v7084;

    // 0x141c3c6d0: lea rax, [r8 + r13]
    rax = t155;

    // 0x141c3c6d8: sub r12, rax
    r12 = t156;

    // 0x141c3c6db: mov rax, r12
    rax = v7109;

    // 0x141c3c6de: imul rax, qword ptr [rbp - 0x10]
    rax = t157;

    // 0x141c3c6e7: mov r14, qword ptr [rbp - 0x90]
    r14 = v3661;

    // 0x141c3c6f8: mov rcx, r14
    rcx = v7134;

    // 0x141c3c72e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4067;

    // 0x141c3c735: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4930;

    // 0x141c3c784: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x141c3c78b: mov rdx, qword ptr [rbp - 8]
    rdx = v6519;

    // 0x141c3c796: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6927;

    // 0x141c3c79e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7008;

    // 0x141c3c7d8: add r14, rax
    r14 = v7481;

    // 0x141c3c7db: sub r14, r13
    r14 = t158;

    // 0x141c3c7de: sub r14, r8
    r14 = t159;

    // 0x141c3c7e1: add r15, qword ptr [rbp - 0x70]
    r15 = t160;

    // 0x141c3c7e5: mov rax, qword ptr [rbp - 0x68]
    rax = v7119;

    // 0x141c3c7e9: sub r14, rax
    r14 = t161;

    // 0x141c3c7ec: sub r12, rax
    r12 = t162;

    // 0x141c3c7ef: add r15, rax
    r15 = t163;

    // 0x141c3c7f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6266;

    // 0x141c3c7fa: sub r12, r14
    r12 = v7538;

    // 0x141c3c7fd: add r15, r14
    r15 = v7546;

    // 0x141c3c80a: add rax, r15
    rax = t164;

    // 0x141c3c80d: mov r11, qword ptr [rbp - 0x40]
    r11 = v6517;

    // 0x141c3c815: add rax, r12
    rax = v7578;

    // 0x141c3c829: mov rax, qword ptr [rbp - 0xf0]
    rax = v2828;

    // 0x141c3c834: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4612;

    // 0x141c3c83e: mov r8, qword ptr [rbp - 0x28]
    r8 = v6562;

    // 0x141c3c842: imul r8, rax
    r8 = v7621;

    // 0x141c3c849: sub rcx, rdx
    rcx = v7615;

    // 0x141c3c84c: mov rsi, rdx
    rsi = v7635;

    // 0x141c3c84f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5501;

    // 0x141c3c857: add r8, rcx
    r8 = v7631;

    // 0x141c3c867: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6614;

    // 0x141c3c871: sub rdx, rsi
    rdx = v7679;

    // 0x141c3c874: add rsi, rcx
    rsi = v7655;

    // 0x141c3c877: sub rdx, rcx
    rdx = v7686;

    // 0x141c3c87a: mov r8, qword ptr [rbp - 0x48]
    r8 = v6678;

    // 0x141c3c882: sub rdx, r8
    rdx = v7702;

    // 0x141c3c892: add rsi, r8
    rsi = v7712;

    // 0x141c3c895: sub rax, r8
    rax = v7667;

    // 0x141c3c89c: add rsi, rcx
    rsi = v7750;

    // 0x141c3c89f: sub rax, rcx
    rax = v7742;

    // 0x141c3c8a6: add rax, rsi
    rax = v7754;

    // 0x141c3c8bd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3503;

    // 0x141c3c8c4: sub rdx, rax
    rdx = t165;

    // 0x141c3c8d1: add rdx, rcx
    rdx = t166;

    // 0x141c3c8d4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6818;

    // 0x141c3c8d8: imul rsi, rdx
    rsi = t167;

    // 0x141c3c8dc: add rax, rsi
    rax = t168;

    // 0x141c3c8df: mov r8, rsi
    r8 = v7824;

    // 0x141c3c8e2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3790;

    // 0x141c3c8e9: sub rsi, rax
    rsi = t169;

    // 0x141c3c8ec: add rsi, rcx
    rsi = t170;

    // 0x141c3c8f3: sub rdx, rsi
    rdx = v7814;

    // 0x141c3c8f6: sub rdx, r8
    rdx = t171;

    // 0x141c3c8f9: add rsi, rax
    rsi = v7828;

    // 0x141c3c906: add rax, rsi
    rax = t172;

    // 0x141c3c90d: add rax, rdx
    rax = v7886;

    // 0x141c3c921: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3410;

    // 0x141c3c92b: add rax, qword ptr [rbp - 0xd0]
    rax = t173;

    // 0x141c3c932: imul rax, rdi
    rax = t174;

    // 0x141c3c936: mov r9, rdi
    r9 = v7653;

    // 0x141c3c943: sub rcx, rax
    rcx = t175;

    // 0x141c3c950: add rdx, rax
    rdx = t176;

    // 0x141c3c953: mov r8, qword ptr [rbp - 0x20]
    r8 = v5805;

    // 0x141c3c957: imul rcx, r8
    rcx = v7945;

    // 0x141c3c95b: add rdx, rcx
    rdx = t177;

    // 0x141c3c96f: imul rax, r8
    rax = v7988;

    // 0x141c3c994: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5037;

    // 0x141c3c9a6: lea rcx, [rdx + rax]
    rcx = v8031;

    // 0x141c3c9aa: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8033;

    // 0x141c3c9bf: imul rsi, r9
    rsi = t178;

    // 0x141c3c9c3: sub rdx, rsi
    rdx = t179;

    // 0x141c3c9c6: add rax, rdx
    rax = t180;

    // 0x141c3c9c9: imul rax, r8
    rax = v8069;

    // 0x141c3c9db: sub rdx, rax
    rdx = t181;

    // 0x141c3c9de: add r8, rdx
    r8 = t182;

    // 0x141c3c9e1: imul r8, qword ptr [rbp - 0x10]
    r8 = t183;

    // 0x141c3c9e6: sub rdx, r8
    rdx = t184;

    // 0x141c3c9f3: add r9, rdx
    r9 = t185;

    // 0x141c3c9fa: sub rdx, r9
    rdx = v8107;

    // 0x141c3ca07: add r10, rdx
    r10 = t186;

    // 0x141c3ca0e: add rdi, qword ptr [rbp - 0xa0]
    rdi = v3488;

    // 0x141c3ca18: add rdi, rsi
    rdi = t187;

    // 0x141c3ca1b: add rdi, rax
    rdi = t188;

    // 0x141c3ca1e: add rdi, r8
    rdi = t189;

    // 0x141c3ca21: add rdi, r9
    rdi = v8183;

    // 0x141c3ca24: add rdi, r10
    rdi = v8191;

    // 0x141c3ca31: add rax, rdi
    rax = t190;

    // 0x141c3ca34: add rax, qword ptr [rbp - 8]
    rax = t191;

    // 0x141c3ca38: mov r12, rbx
    r12 = v7364;

    // 0x141c3ca42: pop rbp
    rbp = v2057;

    // 0x14114e88a: mov rbp, rsp
    rbp = v8240;

    // 0x14114e894: mov rax, qword ptr [r12]
    rax = v7366;

    // 0x14114e89c: mov rax, qword ptr [r12 + 8]
    rax = v6741;

    // 0x14114e8a8: mov rax, qword ptr [r12 + 0x30]
    rax = v7390;

    // 0x14114e8bd: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14114e8c2: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v8004;

    // 0x14114e8e3: sub rcx, rsi
    rcx = t192;

    // 0x14114e8ea: mov r15, rdx
    r15 = v8335;

    // 0x14114e91b: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x14114e923: mov r9, qword ptr [r12 + 0xa8]
    r9 = v7403;

    // 0x14114e92b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14114e933: mov r8, qword ptr [r12 + 0xe8]
    r8 = v7592;

    // 0x14114e942: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7774;

    // 0x14114e951: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14114e960: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14114e96f: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14114e97b: mov r14, qword ptr [r12 + 0x170]
    r14 = v7898;

    // 0x14114e983: mov r8, qword ptr [r12 + 0x198]
    r8 = v7969;

    // 0x14114e99e: sub rsi, r9
    rsi = t193;

    // 0x14114e9a1: mov r8, r9
    r8 = v8395;

    // 0x14114e9ab: sub rsi, rax
    rsi = t194;

    // 0x14114e9b8: add r11, rsi
    r11 = t195;

    // 0x14114e9bb: imul r11, r10
    r11 = v8525;

    // 0x14114e9ed: add r11, rax
    r11 = t196;

    // 0x14114e9fd: sub rax, r11
    rax = t197;

    // 0x14114ea0a: add rcx, rax
    rcx = t198;

    // 0x14114ea0d: imul rcx, r9
    rcx = v8613;

    // 0x14114ea1e: sub rax, r11
    rax = t199;

    // 0x14114ea21: sub rax, rcx
    rax = t200;

    // 0x14114ea2e: add rsi, rax
    rsi = t201;

    // 0x14114ea31: add r11, r8
    r11 = t202;

    // 0x14114ea34: add r11, rcx
    r11 = t203;

    // 0x14114ea3f: add r11, rsi
    r11 = v8668;

    // 0x14114ea70: imul rsi, r9
    rsi = v8738;

    // 0x14114ea77: mov r8, rdi
    r8 = v8397;

    // 0x14114eaab: add rcx, rdi
    rcx = v8815;

    // 0x14114eabc: mov rsi, rbx
    rsi = v8393;

    // 0x14114eabf: xor rsi, rax
    rsi = t204;

    // 0x14114eac2: imul rsi, rax
    rsi = t205;

    // 0x14114eac6: mov rcx, rsi
    rcx = v8857;

    // 0x14114eac9: shr rcx, 0x3c
    rcx = t206;

    // 0x14114eacd: mov rdi, rsi
    rdi = v8857;

    // 0x14114ead0: shr rdi, 0x20
    rdi = t207;

    // 0x14114ead4: shr rdi, cl
    rdi = t208;

    // 0x14114ead7: xor rdi, rsi
    rdi = t209;

    // 0x14114eae4: mov r11, rbx
    r11 = v8393;

    // 0x14114eae7: xor r11, r8
    r11 = t210;

    // 0x14114eaea: imul r11, r8
    r11 = t211;

    // 0x14114eaee: mov rcx, r11
    rcx = v8904;

    // 0x14114eaf1: shr rcx, 0x3c
    rcx = t212;

    // 0x14114eaf5: mov rsi, r11
    rsi = v8904;

    // 0x14114eaf8: shr rsi, 0x20
    rsi = t213;

    // 0x14114eafc: shr rsi, cl
    rsi = t214;

    // 0x14114eaff: imul rdi, rax
    rdi = t215;

    // 0x14114eb03: xor rsi, r11
    rsi = t216;

    // 0x14114eb06: imul rsi, r8
    rsi = t217;

    // 0x14114eb0a: xor rdi, rsi
    rdi = t218;

    // 0x14114eb17: mov r11, rbx
    r11 = v8393;

    // 0x14114eb1a: mov r15, rbx
    r15 = v8393;

    // 0x14114eb1d: xor r11, r8
    r11 = t219;

    // 0x14114eb20: imul r11, r8
    r11 = t220;

    // 0x14114eb24: mov rcx, r11
    rcx = v8968;

    // 0x14114eb27: shr rcx, 0x3c
    rcx = t221;

    // 0x14114eb2b: mov rbx, r11
    rbx = v8968;

    // 0x14114eb2e: shr rbx, 0x20
    rbx = t222;

    // 0x14114eb32: shr rbx, cl
    rbx = t223;

    // 0x14114eb3f: add rax, rdi
    rax = t224;

    // 0x14114eb42: xor rbx, r11
    rbx = t225;

    // 0x14114eb45: imul rbx, r8
    rbx = t226;

    // 0x14114eb49: xor rbx, rsi
    rbx = t227;

    // 0x14114eb56: xor r8, rbx
    r8 = t228;

    // 0x14114eb63: mov r11, r15
    r11 = v8959;

    // 0x14114eb6d: xor r11, rdi
    r11 = t229;

    // 0x14114eb70: imul r11, rdi
    r11 = t230;

    // 0x14114eb74: mov rcx, r11
    rcx = v9056;

    // 0x14114eb77: shr rcx, 0x3c
    rcx = t231;

    // 0x14114eb7b: mov rbx, r11
    rbx = v9056;

    // 0x14114eb7e: shr rbx, 0x20
    rbx = t232;

    // 0x14114eb82: shr rbx, cl
    rbx = t233;

    // 0x14114eb85: xor rbx, r11
    rbx = t234;

    // 0x14114eb88: imul rbx, rdi
    rbx = t235;

    // 0x14114eb8c: xor rbx, rsi
    rbx = t236;

    // 0x14114eb99: xor rcx, rbx
    rcx = t237;

    // 0x14114eb9e: or rcx, r8
    rcx = t238;

    // 0x14114eba1: sete dil
    rdi = t239;

    // 0x14114ebaf: mov r11, r15
    r11 = v8959;

    // 0x14114ebb2: xor r11, r8
    r11 = t240;

    // 0x14114ebb5: imul r11, r8
    r11 = t241;

    // 0x14114ebb9: mov rcx, r11
    rcx = v9139;

    // 0x14114ebbc: shr rcx, 0x3c
    rcx = t242;

    // 0x14114ebc0: mov rbx, r11
    rbx = v9139;

    // 0x14114ebc3: shr rbx, 0x20
    rbx = t243;

    // 0x14114ebc7: shr rbx, cl
    rbx = t244;

    // 0x14114ebca: xor rbx, r11
    rbx = t245;

    // 0x14114ebcd: imul rbx, r8
    rbx = t246;

    // 0x14114ebd1: xor rbx, rsi
    rbx = t247;

    // 0x14114ebe6: sete cl
    rcx = t248;

    // 0x14114ebe9: and ecx, edi
    rcx = t249;

    // 0x14114ebeb: mov rdx, rcx
    rdx = v9201;

    // 0x14114ebfc: mov rsi, r14
    rsi = v8464;

    // 0x14114ebff: xor rsi, r8
    rsi = t250;

    // 0x14114ec02: imul rsi, r8
    rsi = t251;

    // 0x14114ec06: mov rcx, rsi
    rcx = v9232;

    // 0x14114ec09: shr rcx, 0x3c
    rcx = t252;

    // 0x14114ec0d: mov rdi, rsi
    rdi = v9232;

    // 0x14114ec10: shr rdi, 0x20
    rdi = t253;

    // 0x14114ec14: shr rdi, cl
    rdi = t254;

    // 0x14114ec17: xor rdi, rsi
    rdi = t255;

    // 0x14114ec24: mov rbx, r14
    rbx = v8464;

    // 0x14114ec27: xor rbx, r11
    rbx = t256;

    // 0x14114ec2a: imul rbx, r11
    rbx = t257;

    // 0x14114ec2e: mov rcx, rbx
    rcx = v9279;

    // 0x14114ec31: shr rcx, 0x3c
    rcx = t258;

    // 0x14114ec35: mov rsi, rbx
    rsi = v9279;

    // 0x14114ec38: shr rsi, 0x20
    rsi = t259;

    // 0x14114ec3c: shr rsi, cl
    rsi = t260;

    // 0x14114ec3f: imul rdi, r8
    rdi = t261;

    // 0x14114ec43: xor rsi, rbx
    rsi = t262;

    // 0x14114ec46: imul rsi, r11
    rsi = t263;

    // 0x14114ec4a: xor rdi, rsi
    rdi = t264;

    // 0x14114ec57: mov r11, r14
    r11 = v8464;

    // 0x14114ec5a: xor r11, r8
    r11 = t265;

    // 0x14114ec5d: imul r11, r8
    r11 = t266;

    // 0x14114ec61: mov rcx, r11
    rcx = v9341;

    // 0x14114ec64: shr rcx, 0x3c
    rcx = t267;

    // 0x14114ec68: mov rbx, r11
    rbx = v9341;

    // 0x14114ec6b: shr rbx, 0x20
    rbx = t268;

    // 0x14114ec6f: shr rbx, cl
    rbx = t269;

    // 0x14114ec7c: xor rcx, rdi
    rcx = t270;

    // 0x14114ec7f: xor rbx, r11
    rbx = t271;

    // 0x14114ec82: imul rbx, r8
    rbx = t272;

    // 0x14114ec86: xor rbx, rsi
    rbx = t273;

    // 0x14114ec93: xor r8, rbx
    r8 = t274;

    // 0x14114ec96: imul rax, rdx
    rax = t275;

    // 0x14114ecae: sub rdi, rax
    rdi = t276;

    // 0x14114ecb1: imul rdi, rdx
    rdi = v9432;

    // 0x14114ecb5: or r8, rcx
    r8 = t277;

    // 0x14114ecbf: sete bl
    rbx = t278;

    // 0x14114eccc: mov r11, r14
    r11 = v8464;

    // 0x14114ecd6: xor r11, r8
    r11 = t279;

    // 0x14114ecd9: imul r11, r8
    r11 = t280;

    // 0x14114ecdd: mov rcx, r11
    rcx = v9486;

    // 0x14114ece0: shr rcx, 0x3c
    rcx = t281;

    // 0x14114ece4: mov r15, r11
    r15 = v9486;

    // 0x14114ece7: shr r15, 0x20
    r15 = t282;

    // 0x14114eceb: shr r15, cl
    r15 = t283;

    // 0x14114ecee: xor r15, r11
    r15 = t284;

    // 0x14114ecf1: imul r15, r8
    r15 = t285;

    // 0x14114ecf5: and r10b, bl
    r10 = t286;

    // 0x14114ecf8: xor r15, rsi
    r15 = t287;

    // 0x14114ed08: xor rcx, r15
    rcx = t288;

    // 0x14114ed12: sete r8b
    r8 = t289;

    // 0x14114ed16: mov r15, r8
    r15 = v9567;

    // 0x14114ed23: mov r11, r14
    r11 = v8464;

    // 0x14114ed26: xor r11, r8
    r11 = t290;

    // 0x14114ed29: imul r11, r8
    r11 = t291;

    // 0x14114ed2d: mov rcx, r11
    rcx = v9582;

    // 0x14114ed30: shr rcx, 0x3c
    rcx = t292;

    // 0x14114ed34: mov rbx, r11
    rbx = v9582;

    // 0x14114ed37: shr rbx, 0x20
    rbx = t293;

    // 0x14114ed3b: shr rbx, cl
    rbx = t294;

    // 0x14114ed3e: movzx ecx, r10b
    rcx = t295;

    // 0x14114ed42: and r15d, ecx
    r15 = t296;

    // 0x14114ed49: xor rbx, r11
    rbx = t297;

    // 0x14114ed4c: imul rbx, r8
    rbx = t298;

    // 0x14114ed50: xor rbx, rsi
    rbx = t299;

    // 0x14114ed53: add rdi, rax
    rdi = t300;

    // 0x14114ed56: sub rbx, rdi
    rbx = t301;

    // 0x14114ed63: add r8, rbx
    r8 = t302;

    // 0x14114ed66: imul r8, r15
    r8 = t303;

    // 0x14114ed6a: add r8, rdi
    r8 = t304;

    // 0x14114ed77: mov r10, qword ptr [rbp - 0x58]
    r10 = v8301;

    // 0x14114ed7b: mov rax, r10
    rax = v9692;

    // 0x14114ed85: mov rcx, rax
    rcx = v9703;

    // 0x14114ed8c: mov rsi, rax
    rsi = v9703;

    // 0x14114eda3: mov r11, r10
    r11 = v9692;

    // 0x14114eda6: mov rbx, r10
    rbx = v9692;

    // 0x14114edb0: mov rcx, r11
    rcx = v9752;

    // 0x14114edb7: mov rax, r11
    rax = v9752;

    // 0x14114eddb: mov r14, r13
    r14 = v8316;

    // 0x14114edec: sub r10, r8
    r10 = t305;

    // 0x14114edf6: imul r10, rcx
    r10 = v9833;

    // 0x14114ee20: mov rdi, rbx
    rdi = v9743;

    // 0x14114ee23: mov r11, rbx
    r11 = v9743;

    // 0x14114ee2d: mov rcx, r11
    rcx = v9907;

    // 0x14114ee34: mov rbx, r11
    rbx = v9907;

    // 0x14114ee6b: mov rbx, rdi
    rbx = v9896;

    // 0x14114ee75: mov rcx, rbx
    rcx = v9994;

    // 0x14114ee7c: mov r15, rbx
    r15 = v9994;

    // 0x14114eec8: mov rsi, rdi
    rsi = v9896;

    // 0x14114eed2: mov rcx, rsi
    rcx = v10106;

    // 0x14114eee0: mov rdi, rsi
    rdi = v10106;

    // 0x14114eefb: mov rax, rdi
    rax = v10157;

    // 0x14114eefe: sub rax, r8
    rax = t306;

    // 0x14114ef01: sub rax, r10
    rax = t307;

    // 0x14114ef0e: add rdi, rax
    rdi = t308;

    // 0x14114ef1b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8479;

    // 0x14114ef1f: mov rax, rbx
    rax = v10205;

    // 0x14114ef22: xor rax, r9
    rax = v10203;

    // 0x14114ef29: mov rcx, rax
    rcx = v10216;

    // 0x14114ef30: mov rdx, rax
    rdx = v10216;

    // 0x14114ef47: mov r15, rbx
    r15 = v10205;

    // 0x14114ef4a: xor r15, r11
    r15 = v10252;

    // 0x14114ef51: mov rcx, r15
    rcx = v10263;

    // 0x14114ef58: mov rsi, r15
    rsi = v10263;

    // 0x14114ef7a: mov r11, rbx
    r11 = v10205;

    // 0x14114ef7d: xor r11, r9
    r11 = v10314;

    // 0x14114ef84: mov rcx, r11
    rcx = v10325;

    // 0x14114ef8b: mov r15, r11
    r15 = v10325;

    // 0x14114efc0: mov rax, qword ptr [rbp - 0x18]
    rax = v8351;

    // 0x14114efc7: lea r15, [r10 + rdi]
    r15 = v9854;

    // 0x14114efcb: add r15, r8
    r15 = t309;

    // 0x14114efd8: sub rdx, r15
    rdx = t310;

    // 0x14114effb: mov rax, rbx
    rax = v10205;

    // 0x14114effe: xor rax, r11
    rax = v10458;

    // 0x14114f005: mov rcx, rax
    rcx = v10469;

    // 0x14114f00c: mov r14, rax
    r14 = v10469;

    // 0x14114f03b: mov r11, rcx
    r11 = v10532;

    // 0x14114f04c: mov r9, rbx
    r9 = v10205;

    // 0x14114f04f: xor r9, rax
    r9 = v10552;

    // 0x14114f056: mov rcx, r9
    rcx = v10563;

    // 0x14114f05d: mov rbx, r9
    rbx = v10563;

    // 0x14114f075: mov rax, rbx
    rax = v10603;

    // 0x14114f078: sub rax, r8
    rax = t311;

    // 0x14114f07b: sub rax, r10
    rax = t312;

    // 0x14114f07e: sub rax, rdi
    rax = v10631;

    // 0x14114f081: sub rax, rdx
    rax = v10639;

    // 0x14114f08e: add rcx, rax
    rcx = t313;

    // 0x14114f091: add r15, qword ptr [rbp - 0x68]
    r15 = t314;

    // 0x14114f095: add r15, rdx
    r15 = v10665;

    // 0x14114f09c: add r15, rcx
    r15 = v10673;

    // 0x14114f0ab: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8451;

    // 0x14114f0af: mov r9d, edi
    r9 = t315;

    // 0x14114f0b2: and r9d, edx
    r9 = t316;

    // 0x14114f0bb: mov eax, edi
    rax = t317;

    // 0x14114f0bd: and eax, r14d
    rax = t318;

    // 0x14114f0c0: add eax, eax
    rax = t319;

    // 0x14114f0c2: add r14d, edi
    r14 = t320;

    // 0x14114f0c5: and r14d, edx
    r14 = t321;

    // 0x14114f0c8: neg eax
    rax = t322;

    // 0x14114f0ca: lea ecx, [rdi + rax]
    rcx = t323;

    // 0x14114f0cd: add ecx, 0xbe2b8f1
    rcx = t324;

    // 0x14114f0d3: and ecx, edx
    rcx = t325;

    // 0x14114f0d5: mov rax, rdi
    rax = v10706;

    // 0x14114f0d8: shr rax, 0x1e
    rax = t326;

    // 0x14114f0dc: mov esi, eax
    rsi = t327;

    // 0x14114f0de: and esi, edx
    rsi = t328;

    // 0x14114f0e0: mov r8, rdi
    r8 = v10706;

    // 0x14114f0e3: mov r11, rdi
    r11 = v10706;

    // 0x14114f0e6: shr r8, 0x1d
    r8 = t329;

    // 0x14114f0ea: and r8d, 0x22dfd6d6
    r8 = t330;

    // 0x14114f0f6: seta dil
    rdi = t331;

    // 0x14114f0fd: adc eax, 0x316feb6b
    rax = t332;

    // 0x14114f102: mov r9d, eax
    r9 = t332;

    // 0x14114f105: sub r9d, r8d
    r9 = t333;

    // 0x14114f108: sub r9d, edi
    r9 = t334;

    // 0x14114f10b: mov r10d, r9d
    r10 = t334;

    // 0x14114f10e: shl r9, 0x1e
    r9 = t335;

    // 0x14114f112: or rcx, r9
    rcx = t336;

    // 0x14114f115: and r10d, edx
    r10 = t337;

    // 0x14114f118: and eax, edx
    rax = t338;

    // 0x14114f11a: mov rdx, r11
    rdx = v10809;

    // 0x14114f11d: shr rdx, 0x3c
    rdx = t339;

    // 0x14114f121: mov r9, r11
    r9 = v10809;

    // 0x14114f124: shr r9, 0x3b
    r9 = t340;

    // 0x14114f128: and r9b, 3
    r9 = t341;

    // 0x14114f12f: seta r10b
    r10 = t342;

    // 0x14114f133: or r8d, edi
    r8 = t343;

    // 0x14114f136: neg r8d
    r8 = t344;

    // 0x14114f140: sete r8b
    r8 = t345;

    // 0x14114f144: and dil, r8b
    rdi = t346;

    // 0x14114f147: or dil, r10b
    rdi = t347;

    // 0x14114f14a: add dil, r9b
    rdi = t348;

    // 0x14114f14f: adc dl, 0
    rdx = t349;

    // 0x14114f15c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8691;

    // 0x14114f160: mov r8, qword ptr [rbp - 0x28]
    r8 = v8827;

    // 0x14114f168: sub dl, dil
    rdx = t350;

    // 0x14114f175: and r9, rcx
    r9 = t351;

    // 0x14114f178: add dl, 9
    rdx = t352;

    // 0x14114f17b: movzx eax, dl
    rax = t353;

    // 0x14114f17e: shl rax, 0x3c
    rax = t354;

    // 0x14114f182: or r9, rax
    r9 = t355;

    // 0x14114f185: mov ecx, r11d
    rcx = t356;

    // 0x14114f188: and ecx, 0x2e570d44
    rcx = t357;

    // 0x14114f18e: add ecx, ecx
    rcx = t358;

    // 0x14114f19a: add rsi, r11
    rsi = t359;

    // 0x14114f19d: mov rbx, r11
    rbx = v10809;

    // 0x14114f1a0: mov rdx, rsi
    rdx = v11093;

    // 0x14114f1a3: sub rsi, rcx
    rsi = t360;

    // 0x14114f1a6: mov r12, qword ptr [rbp - 0x50]
    r12 = v9616;

    // 0x14114f1aa: or r12, qword ptr [rbp - 0x48]
    r12 = t361;

    // 0x14114f1b2: mov r15, qword ptr [rbp - 0x30]
    r15 = v9201;

    // 0x14114f1b6: or r12, r15
    r12 = t362;

    // 0x14114f1bd: mov r11, qword ptr [rbp - 0xd8]
    r11 = v8275;

    // 0x14114f1c4: mov rdi, r11
    rdi = v11153;

    // 0x14114f1c7: sub rdi, r9
    rdi = t363;

    // 0x14114f1ce: mov rcx, rdi
    rcx = v11157;

    // 0x14114f1d1: imul rcx, r12
    rcx = t364;

    // 0x14114f1df: mov rax, rbx
    rax = v11101;

    // 0x14114f1e2: mov r8, rbx
    r8 = v11101;

    // 0x14114f1e5: and r8, r10
    r8 = t365;

    // 0x14114f1e8: and rdx, r10
    rdx = t366;

    // 0x14114f1eb: mov r14, rbx
    r14 = v11101;

    // 0x14114f1ee: shr r14, 0x22
    r14 = t367;

    // 0x14114f1f2: shr rax, 0x21
    rax = t368;

    // 0x14114f1f6: and eax, 0x6366409
    rax = t369;

    // 0x14114f1fe: adc r14d, 0
    r14 = t370;

    // 0x14114f202: and rsi, r10
    rsi = t371;

    // 0x14114f208: sbb r14d, eax
    r14 = t372;

    // 0x14114f20b: add r14d, 0x231b3204
    r14 = t373;

    // 0x14114f212: shl r14, 0x22
    r14 = t374;

    // 0x14114f216: lea rdx, [rcx + r9]
    rdx = t375;

    // 0x14114f21a: sub rsi, rdx
    rsi = t376;

    // 0x14114f21d: add rsi, r14
    rsi = t377;

    // 0x14114f22a: imul rax, r11
    rax = t378;

    // 0x14114f22e: mov r14, qword ptr [rbp - 0x40]
    r14 = v9841;

    // 0x14114f232: imul rsi, r14
    rsi = v11293;

    // 0x14114f236: sub rax, rdx
    rax = t379;

    // 0x14114f239: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8438;

    // 0x14114f240: sub r8, rdx
    r8 = t380;

    // 0x14114f243: add rdx, rsi
    rdx = t381;

    // 0x14114f246: sub rax, rsi
    rax = t382;

    // 0x14114f249: sub r8, rsi
    r8 = t383;

    // 0x14114f24c: add rsi, rcx
    rsi = t384;

    // 0x14114f24f: sub rdi, rsi
    rdi = t385;

    // 0x14114f25a: add rdx, rax
    rdx = v11331;

    // 0x14114f25d: mov rcx, r8
    rcx = v11347;

    // 0x14114f260: sub rcx, rax
    rcx = v11394;

    // 0x14114f263: sub rdi, rax
    rdi = v11363;

    // 0x14114f266: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10425;

    // 0x14114f26e: add rdx, rcx
    rdx = v11386;

    // 0x14114f271: sub rdi, rcx
    rdi = v11404;

    // 0x14114f274: mov r11, qword ptr [rbp - 0x18]
    r11 = v10532;

    // 0x14114f27c: add rdi, rdx
    rdi = v11418;

    // 0x14114f289: mov r10, qword ptr [rbp - 0x80]
    r10 = v8316;

    // 0x14114f290: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8395;

    // 0x14114f297: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8288;

    // 0x14114f29e: sub rcx, r8
    rcx = t386;

    // 0x14114f2a1: sub rcx, rax
    rcx = t387;

    // 0x14114f2a4: mov rdx, rcx
    rdx = v11471;

    // 0x14114f2b1: add rcx, rdx
    rcx = t388;

    // 0x14114f2b4: or r15, qword ptr [rbp - 0x48]
    r15 = t389;

    // 0x14114f2b8: or r15, r14
    r15 = t390;

    // 0x14114f2bb: or r15, r13
    r15 = v11498;

    // 0x14114f2be: or r15, qword ptr [rbp - 0x50]
    r15 = t391;

    // 0x14114f2c2: add rax, r8
    rax = t392;

    // 0x14114f2cf: add r12, rax
    r12 = t393;

    // 0x14114f2d2: or r11, rsi
    r11 = v11412;

    // 0x14114f2d5: or r15, r11
    r15 = v11512;

    // 0x14114f2dc: imul rcx, r15
    rcx = t394;

    // 0x14114f2e0: add r12, rcx
    r12 = t395;

    // 0x14114f2e3: mov r15, qword ptr [rbp - 0x90]
    r15 = v10057;

    // 0x14114f2ea: mov rax, r15
    rax = v11574;

    // 0x14114f2ed: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9881;

    // 0x14114f2f7: mov r13, qword ptr [rbp - 0x98]
    r13 = v9970;

    // 0x14114f2fe: mov rcx, r13
    rcx = v11587;

    // 0x14114f304: mov r9, qword ptr [rbp - 0xf0]
    r9 = v8554;

    // 0x14114f30b: or rcx, r9
    rcx = v11591;

    // 0x14114f30e: or rcx, r11
    rcx = v11600;

    // 0x14114f31b: imul rax, rcx
    rax = v11614;

    // 0x14114f32c: imul rbx, r8
    rbx = v11459;

    // 0x14114f333: mov rdx, r15
    rdx = v11634;

    // 0x14114f33d: mov rcx, r9
    rcx = v11598;

    // 0x14114f34f: or rax, r11
    rax = v11537;

    // 0x14114f36a: add r8, rcx
    r8 = v11692;

    // 0x14114f36d: imul r8, qword ptr [rbp - 0x100]
    r8 = t396;

    // 0x14114f38c: mov rax, qword ptr [rbp - 0x108]
    rax = v8412;

    // 0x14114f3a7: mov r10, qword ptr [rbp - 0x10]
    r10 = v11135;

    // 0x14114f3ab: or r10, r14
    r10 = t397;

    // 0x14114f3ae: imul r10, rax
    r10 = t398;

    // 0x14114f3b2: sub r9, r10
    r9 = t399;

    // 0x14114f3b5: sub r9, rcx
    r9 = t400;

    // 0x14114f3b8: add r9, r13
    r9 = t401;

    // 0x14114f3bb: mov r14, qword ptr [rbp - 0x70]
    r14 = v10088;

    // 0x14114f3c3: sub rax, r9
    rax = v11733;

    // 0x14114f3c6: sub rax, r10
    rax = t402;

    // 0x14114f3c9: add r10, rcx
    r10 = t403;

    // 0x14114f3cc: add r10, r9
    r10 = v11800;

    // 0x14114f3d9: add r9, r10
    r9 = t404;

    // 0x14114f3e0: add r9, rax
    r9 = v11818;

    // 0x14114f3e3: mov r10, qword ptr [rbp - 0x118]
    r10 = v8425;

    // 0x14114f3ea: mov r13, qword ptr [rbp - 0x110]
    r13 = v8466;

    // 0x14114f3f1: sub r10, r13
    r10 = t405;

    // 0x14114f3fc: mov rax, qword ptr [rbp - 0xb8]
    rax = v9549;

    // 0x14114f403: or rax, qword ptr [rbp - 0xc8]
    rax = t406;

    // 0x14114f414: mov rax, qword ptr [rbp - 0x88]
    rax = v10685;

    // 0x14114f41b: lea r15, [rsi + rax + 0xa0746]
    r15 = t407;

    // 0x14114f423: mov rax, qword ptr [rbp - 0xa8]
    rax = v8225;

    // 0x14114f44a: mov r8, rax
    r8 = v11876;

    // 0x14114f44d: setne al
    rax = t408;

    // 0x14114f450: or al, dl
    rax = t408;

    // 0x14114f452: and al, cl
    rax = t409;

    // 0x14114f454: or r11, r14
    r11 = v11778;

    // 0x14114f457: movzx eax, al
    rax = t410;

    // 0x14114f45a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9841;

    // 0x14114f45e: or rax, rdi
    rax = t411;

    // 0x14114f461: or rax, r11
    rax = v11975;

    // 0x14114f464: imul rax, r10
    rax = t412;

    // 0x14114f468: add rax, r13
    rax = t413;

    // 0x14114f472: mov rax, qword ptr [rbp - 0x60]
    rax = v8451;

    // 0x14114f476: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11064;

    // 0x14114f47a: sub rax, rcx
    rax = t414;

    // 0x14114f47d: imul rax, qword ptr [rbp - 0x30]
    rax = t415;

    // 0x14114f482: add rax, rcx
    rax = t416;

    // 0x14114f48c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8464;

    // 0x14114f493: mov rax, qword ptr [rbp - 0xe8]
    rax = v8959;

    // 0x14114f49a: sub rsi, rax
    rsi = t417;

    // 0x14114f49d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11135;

    // 0x14114f4a1: imul rcx, rsi
    rcx = t418;

    // 0x14114f4a5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8301;

    // 0x14114f4a9: sub rdx, rax
    rdx = t419;

    // 0x14114f4ac: add rax, rcx
    rax = t420;

    // 0x14114f4af: sub rdx, rcx
    rdx = t421;

    // 0x14114f4b2: sub rsi, rcx
    rsi = t422;

    // 0x14114f4b5: imul rdx, rdi
    rdx = v12083;

    // 0x14114f4b9: add rax, rdx
    rax = t423;

    // 0x14114f4bc: sub rsi, rdx
    rsi = t424;

    // 0x14114f4c3: add rsi, rax
    rsi = v12103;

    // 0x14114f4cd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8262;

    // 0x14114f4d1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10157;

    // 0x14114f4d8: add rcx, rsi
    rcx = t425;

    // 0x14114f4e5: sub rax, rcx
    rax = t426;

    // 0x14114f4f2: add rdx, rcx
    rdx = t427;

    // 0x14114f4f5: mov r9, qword ptr [rbp - 0x18]
    r9 = v10532;

    // 0x14114f4fd: add rdx, rax
    rdx = v12166;

    // 0x14114f511: add rax, rsi
    rax = t428;

    // 0x14114f514: add rax, qword ptr [rbp - 0x20]
    rax = t429;

    // 0x14114f529: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11115;

    // 0x14114f52d: imul rax, rdx
    rax = t430;

    // 0x14114f542: imul rcx, rdx
    rcx = t431;

    // 0x14114f550: add rdx, rcx
    rdx = t432;

    // 0x14114f553: imul rdx, rdi
    rdx = v12252;

    // 0x14114f557: sub rcx, rdx
    rcx = t433;

    // 0x14114f564: add rsi, rcx
    rsi = t434;

    // 0x14114f56b: sub rcx, rsi
    rcx = v12264;

    // 0x14114f578: add rdi, rcx
    rdi = t435;

    // 0x14114f580: sub rcx, rdi
    rcx = v12286;

    // 0x14114f58d: add rcx, r10
    rcx = t436;

    // 0x14114f594: add rax, qword ptr [rbp - 0x120]
    rax = t437;

    // 0x14114f59b: add rax, rdx
    rax = t438;

    // 0x14114f59e: add rax, rsi
    rax = v12338;

    // 0x14114f5a1: add rax, rdi
    rax = v12346;

    // 0x14114f5a4: add rax, rcx
    rax = v12354;

    // 0x14114f5b1: add rdx, rax
    rdx = t439;

    // 0x14114f5b4: add rdx, r15
    rdx = t440;

    // 0x14114f5b7: mov r12, r8
    r12 = v11944;

    // 0x14114f5c1: pop rbp
    rbp = v8235;

    // 0x140483b82: mov rsp, r12
    rsp = v12388;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11440;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11566;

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
    r9 = v11702;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11830;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11993;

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
    rdi = v12028;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12123;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v12416;

    // 0x1401b0df3: mov r8, rcx
    r8 = v12416;

    // 0x1401b0df6: imul r8, rax
    r8 = t441;

    // 0x1401b0dfa: mov r14, r8
    r14 = v12568;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t442;

    // 0x1401b0e01: mov rcx, r8
    rcx = v12568;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t443;

    // 0x1401b0e08: mov r15, r14
    r15 = v12574;

    // 0x1401b0e0b: shr r15, cl
    r15 = t444;

    // 0x1401b0e17: xor r15, r8
    r15 = t445;

    // 0x1401b0e1a: imul r15, rax
    r15 = t446;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t447;

    // 0x1401b0e21: shr r14, cl
    r14 = t448;

    // 0x1401b0e24: xor r14, r8
    r14 = t449;

    // 0x1401b0e27: imul r14, rax
    r14 = t450;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t451;

    // 0x1401b0e38: imul rcx, r14
    rcx = t452;

    // 0x1401b0e46: xor rax, rcx
    rax = t453;

    // 0x1401b0e51: sub r8, rcx
    r8 = v12667;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t454;

    // 0x1401b0e69: neg rcx
    rcx = t455;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t456;

    // 0x1401b0e89: xor r8, rcx
    r8 = t457;

    // 0x1401b0e96: imul rcx, r15
    rcx = t458;

    // 0x1401b0ea1: neg rcx
    rcx = t459;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t460;

    // 0x1401b0eba: imul rcx, r14
    rcx = t461;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t462;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v12775;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v12763;

    // 0x14027c200: mov rax, rcx
    rax = v12790;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t463;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t464;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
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
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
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
    *(uint8_t*)0x7fff001fee97 = t479;
    *(uint8_t*)0x7fff001fee96 = t480;
    *(uint8_t*)0x7fff001fee95 = t481;
    *(uint8_t*)0x7fff001fee94 = t482;
    *(uint8_t*)0x7fff001fee93 = t483;
    *(uint8_t*)0x7fff001fee92 = t484;
    *(uint8_t*)0x7fff001fee91 = t485;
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
    *(uint8_t*)0x7fff001feecf = t486;
    *(uint8_t*)0x7fff001feece = t487;
    *(uint8_t*)0x7fff001feecd = t488;
    *(uint8_t*)0x7fff001feecc = t489;
    *(uint8_t*)0x7fff001feecb = t490;
    *(uint8_t*)0x7fff001feeca = t491;
    *(uint8_t*)0x7fff001feec9 = t492;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t514;
    *(uint8_t*)0x7fff001fef46 = t515;
    *(uint8_t*)0x7fff001fef45 = t516;
    *(uint8_t*)0x7fff001fef44 = t517;
    *(uint8_t*)0x7fff001fef43 = t518;
    *(uint8_t*)0x7fff001fef42 = t519;
    *(uint8_t*)0x7fff001fef41 = t520;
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
    *(uint8_t*)0x7fff001fef67 = t521;
    *(uint8_t*)0x7fff001fef66 = t522;
    *(uint8_t*)0x7fff001fef65 = t523;
    *(uint8_t*)0x7fff001fef64 = t524;
    *(uint8_t*)0x7fff001fef63 = t525;
    *(uint8_t*)0x7fff001fef62 = t526;
    *(uint8_t*)0x7fff001fef61 = t527;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t528;
    *(uint8_t*)0x7fff001fef96 = t529;
    *(uint8_t*)0x7fff001fef95 = t530;
    *(uint8_t*)0x7fff001fef94 = t531;
    *(uint8_t*)0x7fff001fef93 = t532;
    *(uint8_t*)0x7fff001fef92 = t533;
    *(uint8_t*)0x7fff001fef91 = t534;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t535;
    *(uint8_t*)0x7fff001fef9e = t536;
    *(uint8_t*)0x7fff001fef9d = t537;
    *(uint8_t*)0x7fff001fef9c = t538;
    *(uint8_t*)0x7fff001fef9b = t539;
    *(uint8_t*)0x7fff001fef9a = t540;
    *(uint8_t*)0x7fff001fef99 = t541;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403901ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d3074: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d3085: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c3b981: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3b9a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf590c1983a2b80b8;

    // 0x141c3ba42: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ba48: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x2765797;

    // 0x141c3ba87: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ba97: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3baaa: cmp esi, edi
    *(bytes<0>*)<sym> = 0x646bda3;

    // 0x141c3baf3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3a66837af7dd55b1;

    // 0x141c3bafa: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3275;

    // 0x141c3bb0a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3a66837af7dd55b2;

    // 0x141c3bb68: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3410;

    // 0x141c3bb74: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t549;
    *(uint8_t*)0x7fff001fee0e = t550;
    *(uint8_t*)0x7fff001fee0d = t551;
    *(uint8_t*)0x7fff001fee0c = t552;
    *(uint8_t*)0x7fff001fee0b = t553;
    *(uint8_t*)0x7fff001fee0a = t554;
    *(uint8_t*)0x7fff001fee09 = t555;
    *(uint64_t*)0x7fff001fee08 = v3423;

    // 0x141c3bb7d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t556;
    *(uint8_t*)0x7fff001fedd6 = t557;
    *(uint8_t*)0x7fff001fedd5 = t558;
    *(uint8_t*)0x7fff001fedd4 = t559;
    *(uint8_t*)0x7fff001fedd3 = t560;
    *(uint8_t*)0x7fff001fedd2 = t561;
    *(uint8_t*)0x7fff001fedd1 = t562;
    *(uint64_t*)0x7fff001fedd0 = v3436;

    // 0x141c3bb86: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3449;

    // 0x141c3bb8f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t563;
    *(uint8_t*)0x7fff001fee26 = t564;
    *(uint8_t*)0x7fff001fee25 = t565;
    *(uint8_t*)0x7fff001fee24 = t566;
    *(uint8_t*)0x7fff001fee23 = t567;
    *(uint8_t*)0x7fff001fee22 = t568;
    *(uint8_t*)0x7fff001fee21 = t569;
    *(uint64_t*)0x7fff001fee20 = v3462;

    // 0x141c3bb9b: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t570;
    *(uint8_t*)0x7fff001fedfe = t571;
    *(uint8_t*)0x7fff001fedfd = t572;
    *(uint8_t*)0x7fff001fedfc = t573;
    *(uint8_t*)0x7fff001fedfb = t574;
    *(uint8_t*)0x7fff001fedfa = t575;
    *(uint8_t*)0x7fff001fedf9 = t576;
    *(uint64_t*)0x7fff001fedf8 = v3475;

    // 0x141c3bbaf: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t577;
    *(uint8_t*)0x7fff001fedce = t578;
    *(uint8_t*)0x7fff001fedcd = t579;
    *(uint8_t*)0x7fff001fedcc = t580;
    *(uint8_t*)0x7fff001fedcb = t581;
    *(uint8_t*)0x7fff001fedca = t582;
    *(uint8_t*)0x7fff001fedc9 = t583;
    *(uint64_t*)0x7fff001fedc8 = v3490;

    // 0x141c3bbbb: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t584;
    *(uint8_t*)0x7fff001fed3e = t585;
    *(uint8_t*)0x7fff001fed3d = t586;
    *(uint8_t*)0x7fff001fed3c = t587;
    *(uint8_t*)0x7fff001fed3b = t588;
    *(uint8_t*)0x7fff001fed3a = t589;
    *(uint8_t*)0x7fff001fed39 = t590;
    *(uint64_t*)0x7fff001fed38 = v3503;

    // 0x141c3bbc6: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3516;

    // 0x141c3bc0b: mov qword ptr [rcx + rdx], rdi
    *(uint64_t*)0x7fff001fed30 = v3586;

    // 0x141c3bc1f: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3488;

    // 0x141c3bc44: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3661;

    // 0x141c3bcd7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3728;

    // 0x141c3bd2c: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3162;

    // 0x141c3bd36: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3951;

    // 0x141c3bd81: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x141c3bd8c: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4067;

    // 0x141c3bd93: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v2828;

    // 0x141c3bdbc: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141c3bdc3: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3790;

    // 0x141c3bdd4: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4163;

    // 0x141c3be43: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be4c: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be8c: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be9c: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3bea8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3beb4: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3bf03: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4612;

    // 0x141c3c009: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v4930;

    // 0x141c3c052: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf65bd6ba550db73;

    // 0x141c3c062: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5037;

    // 0x141c3c0d2: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5171;

    // 0x141c3c0fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5226;

    // 0x141c3c145: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5313;

    // 0x141c3c185: mov qword ptr [rcx + r11], rsi
    *(uint64_t*)0x7fff001fed30 = v5377;

    // 0x141c3c1a4: cmp r9, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x141c3c1ab: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v5439;

    // 0x141c3c1b9: movzx edi, al
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x141c3c1e1: and r10d, edi
    *(bytes<0>*)<sym> = t594;

    // 0x141c3c1e4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t595;
    *(uint8_t*)0x7fff001fee06 = t596;
    *(uint8_t*)0x7fff001fee05 = t597;
    *(uint8_t*)0x7fff001fee04 = t598;
    *(uint8_t*)0x7fff001fee03 = t599;
    *(uint8_t*)0x7fff001fee02 = t600;
    *(uint8_t*)0x7fff001fee01 = t601;
    *(uint64_t*)0x7fff001fee00 = v5501;

    // 0x141c3c1f2: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t602;
    *(uint8_t*)0x7fff001fed66 = t603;
    *(uint8_t*)0x7fff001fed65 = t604;
    *(uint8_t*)0x7fff001fed64 = t605;
    *(uint8_t*)0x7fff001fed63 = t606;
    *(uint8_t*)0x7fff001fed62 = t607;
    *(uint8_t*)0x7fff001fed61 = t608;
    *(uint64_t*)0x7fff001fed60 = v5530;

    // 0x141c3c21f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4a7cab7cd2de400;

    // 0x141c3c2db: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5805;

    // 0x141c3c349: cmp r10, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x141c3c375: movzx eax, al
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x141c3c378: and esi, eax
    *(bytes<0>*)<sym> = t612;

    // 0x141c3c37d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t613;
    *(uint8_t*)0x7fff001fee26 = t614;
    *(uint8_t*)0x7fff001fee25 = t615;
    *(uint8_t*)0x7fff001fee24 = t616;
    *(uint8_t*)0x7fff001fee23 = t617;
    *(uint8_t*)0x7fff001fee22 = t618;
    *(uint8_t*)0x7fff001fee21 = t619;
    *(uint64_t*)0x7fff001fee20 = v5980;

    // 0x141c3c46b: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6266;

    // 0x141c3c4b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3641d462852cabde;

    // 0x141c3c52d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t620;
    *(uint8_t*)0x7fff001fee2e = t621;
    *(uint8_t*)0x7fff001fee2d = t622;
    *(uint8_t*)0x7fff001fee2c = t623;
    *(uint8_t*)0x7fff001fee2b = t624;
    *(uint8_t*)0x7fff001fee2a = t625;
    *(uint8_t*)0x7fff001fee29 = t626;
    *(uint64_t*)0x7fff001fee28 = v6519;

    // 0x141c3c558: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6562;

    // 0x141c3c5d2: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v6614;

    // 0x141c3c5f6: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t627;
    *(uint8_t*)0x7fff001fedee = t628;
    *(uint8_t*)0x7fff001feded = t629;
    *(uint8_t*)0x7fff001fedec = t630;
    *(uint8_t*)0x7fff001fedeb = t631;
    *(uint8_t*)0x7fff001fedea = t632;
    *(uint8_t*)0x7fff001fede9 = t633;
    *(uint64_t*)0x7fff001fede8 = v6678;

    // 0x141c3c5fd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t634;
    *(uint8_t*)0x7fff001fedfe = t635;
    *(uint8_t*)0x7fff001fedfd = t636;
    *(uint8_t*)0x7fff001fedfc = t637;
    *(uint8_t*)0x7fff001fedfb = t638;
    *(uint8_t*)0x7fff001fedfa = t639;
    *(uint8_t*)0x7fff001fedf9 = t640;
    *(uint64_t*)0x7fff001fedf8 = v6818;

    // 0x141c3c62f: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v6517;

    // 0x141c3c63a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t641;
    *(uint8_t*)0x7fff001fedd6 = t642;
    *(uint8_t*)0x7fff001fedd5 = t643;
    *(uint8_t*)0x7fff001fedd4 = t644;
    *(uint8_t*)0x7fff001fedd3 = t645;
    *(uint8_t*)0x7fff001fedd2 = t646;
    *(uint8_t*)0x7fff001fedd1 = t647;
    *(uint64_t*)0x7fff001fedd0 = v6927;

    // 0x141c3c683: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t648;
    *(uint8_t*)0x7fff001fede6 = t649;
    *(uint8_t*)0x7fff001fede5 = t650;
    *(uint8_t*)0x7fff001fede4 = t651;
    *(uint8_t*)0x7fff001fede3 = t652;
    *(uint8_t*)0x7fff001fede2 = t653;
    *(uint8_t*)0x7fff001fede1 = t654;
    *(uint64_t*)0x7fff001fede0 = v7008;

    // 0x141c3c6a1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7034;

    // 0x141c3c6d4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t655;
    *(uint8_t*)0x7fff001fedc6 = t656;
    *(uint8_t*)0x7fff001fedc5 = t657;
    *(uint8_t*)0x7fff001fedc4 = t658;
    *(uint8_t*)0x7fff001fedc3 = t659;
    *(uint8_t*)0x7fff001fedc2 = t660;
    *(uint8_t*)0x7fff001fedc1 = t661;
    *(uint64_t*)0x7fff001fedc0 = v7096;

    // 0x141c3c6e3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t662;
    *(uint8_t*)0x7fff001fedce = t663;
    *(uint8_t*)0x7fff001fedcd = t664;
    *(uint8_t*)0x7fff001fedcc = t665;
    *(uint8_t*)0x7fff001fedcb = t666;
    *(uint8_t*)0x7fff001fedca = t667;
    *(uint8_t*)0x7fff001fedc9 = t668;
    *(uint64_t*)0x7fff001fedc8 = v7119;

    // 0x141c3c710: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfbe46744;

    // 0x141c3c71e: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c3c73c: mov qword ptr [rax + rdx], rdi
    *(uint64_t*)0x7fff001fed30 = v7216;

    // 0x141c3c76b: cmp edi, eax
    *(bytes<0>*)<sym> = 0xa983fa;

    // 0x141c3c772: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0xa983fa;

    // 0x141c3c781: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xff400000;

    // 0x141c3c78f: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t669;
    *(uint8_t*)0x7fff001fee46 = t670;
    *(uint8_t*)0x7fff001fee45 = t671;
    *(uint8_t*)0x7fff001fee44 = t672;
    *(uint8_t*)0x7fff001fee43 = t673;
    *(uint8_t*)0x7fff001fee42 = t674;
    *(uint8_t*)0x7fff001fee41 = t675;
    *(uint64_t*)0x7fff001fee40 = v7366;

    // 0x141c3c792: mov qword ptr [rbx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t676;
    *(uint8_t*)0x7fff001fee4e = t677;
    *(uint8_t*)0x7fff001fee4d = t678;
    *(uint8_t*)0x7fff001fee4c = t679;
    *(uint8_t*)0x7fff001fee4b = t680;
    *(uint8_t*)0x7fff001fee4a = t681;
    *(uint8_t*)0x7fff001fee49 = t682;
    *(uint64_t*)0x7fff001fee48 = v6741;

    // 0x141c3c79a: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t683;
    *(uint8_t*)0x7fff001fee76 = t684;
    *(uint8_t*)0x7fff001fee75 = t685;
    *(uint8_t*)0x7fff001fee74 = t686;
    *(uint8_t*)0x7fff001fee73 = t687;
    *(uint8_t*)0x7fff001fee72 = t688;
    *(uint8_t*)0x7fff001fee71 = t689;
    *(uint64_t*)0x7fff001fee70 = v7390;

    // 0x141c3c7a2: mov qword ptr [rbx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t690;
    *(uint8_t*)0x7fff001feeee = t691;
    *(uint8_t*)0x7fff001feeed = t692;
    *(uint8_t*)0x7fff001feeec = t693;
    *(uint8_t*)0x7fff001feeeb = t694;
    *(uint8_t*)0x7fff001feeea = t695;
    *(uint8_t*)0x7fff001feee9 = t696;
    *(uint64_t*)0x7fff001feee8 = v7403;

    // 0x141c3c7b3: test esi, 0x7e00001
    *(bytes<0>*)<sym> = 0x7400000;

    // 0x141c3c818: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t697;
    *(uint8_t*)0x7fff001fef2e = t698;
    *(uint8_t*)0x7fff001fef2d = t699;
    *(uint8_t*)0x7fff001fef2c = t700;
    *(uint8_t*)0x7fff001fef2b = t701;
    *(uint8_t*)0x7fff001fef2a = t702;
    *(uint8_t*)0x7fff001fef29 = t703;
    *(uint64_t*)0x7fff001fef28 = v7592;

    // 0x141c3c8a9: mov qword ptr [rbx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7774;

    // 0x141c3c910: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t704;
    *(uint8_t*)0x7fff001fefb6 = t705;
    *(uint8_t*)0x7fff001fefb5 = t706;
    *(uint8_t*)0x7fff001fefb4 = t707;
    *(uint8_t*)0x7fff001fefb3 = t708;
    *(uint8_t*)0x7fff001fefb2 = t709;
    *(uint8_t*)0x7fff001fefb1 = t710;
    *(uint64_t*)0x7fff001fefb0 = v7898;

    // 0x141c3c95e: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t711;
    *(uint8_t*)0x7fff001fefde = t712;
    *(uint8_t*)0x7fff001fefdd = t713;
    *(uint8_t*)0x7fff001fefdc = t714;
    *(uint8_t*)0x7fff001fefdb = t715;
    *(uint8_t*)0x7fff001fefda = t716;
    *(uint8_t*)0x7fff001fefd9 = t717;
    *(uint64_t*)0x7fff001fefd8 = v7969;

    // 0x141c3c983: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8004;

    // 0x14114e889: push rbp
    *(uint8_t*)0x7fff001fee37 = t718;
    *(uint8_t*)0x7fff001fee36 = t719;
    *(uint8_t*)0x7fff001fee35 = t720;
    *(uint8_t*)0x7fff001fee34 = t721;
    *(uint8_t*)0x7fff001fee33 = t722;
    *(uint8_t*)0x7fff001fee32 = t723;
    *(uint8_t*)0x7fff001fee31 = t724;
    *(uint64_t*)0x7fff001fee30 = v8235;

    // 0x14114e898: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t725;
    *(uint8_t*)0x7fff001fedce = t726;
    *(uint8_t*)0x7fff001fedcd = t727;
    *(uint8_t*)0x7fff001fedcc = t728;
    *(uint8_t*)0x7fff001fedcb = t729;
    *(uint8_t*)0x7fff001fedca = t730;
    *(uint8_t*)0x7fff001fedc9 = t731;
    *(uint64_t*)0x7fff001fedc8 = v8262;

    // 0x14114e8a1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t732;
    *(uint8_t*)0x7fff001fed5e = t733;
    *(uint8_t*)0x7fff001fed5d = t734;
    *(uint8_t*)0x7fff001fed5c = t735;
    *(uint8_t*)0x7fff001fed5b = t736;
    *(uint8_t*)0x7fff001fed5a = t737;
    *(uint8_t*)0x7fff001fed59 = t738;
    *(uint64_t*)0x7fff001fed58 = v8275;

    // 0x14114e8ad: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t739;
    *(uint8_t*)0x7fff001fed3e = t740;
    *(uint8_t*)0x7fff001fed3d = t741;
    *(uint8_t*)0x7fff001fed3c = t742;
    *(uint8_t*)0x7fff001fed3b = t743;
    *(uint8_t*)0x7fff001fed3a = t744;
    *(uint8_t*)0x7fff001fed39 = t745;
    *(uint64_t*)0x7fff001fed38 = v8288;

    // 0x14114e8b9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v8301;

    // 0x14114e8d6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb5be6a17b3d48fe;

    // 0x14114e904: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x73fcab29ecb2cc05;

    // 0x14114e907: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14114e918: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x73fcab29ecb2cc06;

    // 0x14114e93b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t746;
    *(uint8_t*)0x7fff001fed36 = t747;
    *(uint8_t*)0x7fff001fed35 = t748;
    *(uint8_t*)0x7fff001fed34 = t749;
    *(uint8_t*)0x7fff001fed33 = t750;
    *(uint8_t*)0x7fff001fed32 = t751;
    *(uint8_t*)0x7fff001fed31 = t752;
    *(uint64_t*)0x7fff001fed30 = v8399;

    // 0x14114e94a: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8412;

    // 0x14114e959: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t753;
    *(uint8_t*)0x7fff001fed1e = t754;
    *(uint8_t*)0x7fff001fed1d = t755;
    *(uint8_t*)0x7fff001fed1c = t756;
    *(uint8_t*)0x7fff001fed1b = t757;
    *(uint8_t*)0x7fff001fed1a = t758;
    *(uint8_t*)0x7fff001fed19 = t759;
    *(uint64_t*)0x7fff001fed18 = v8425;

    // 0x14114e968: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t760;
    *(uint8_t*)0x7fff001fed56 = t761;
    *(uint8_t*)0x7fff001fed55 = t762;
    *(uint8_t*)0x7fff001fed54 = t763;
    *(uint8_t*)0x7fff001fed53 = t764;
    *(uint8_t*)0x7fff001fed52 = t765;
    *(uint8_t*)0x7fff001fed51 = t766;
    *(uint64_t*)0x7fff001fed50 = v8438;

    // 0x14114e977: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t767;
    *(uint8_t*)0x7fff001fedd6 = t768;
    *(uint8_t*)0x7fff001fedd5 = t769;
    *(uint8_t*)0x7fff001fedd4 = t770;
    *(uint8_t*)0x7fff001fedd3 = t771;
    *(uint8_t*)0x7fff001fedd2 = t772;
    *(uint8_t*)0x7fff001fedd1 = t773;
    *(uint64_t*)0x7fff001fedd0 = v8451;

    // 0x14114e98b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t774;
    *(uint8_t*)0x7fff001fed26 = t775;
    *(uint8_t*)0x7fff001fed25 = t776;
    *(uint8_t*)0x7fff001fed24 = t777;
    *(uint8_t*)0x7fff001fed23 = t778;
    *(uint8_t*)0x7fff001fed22 = t779;
    *(uint8_t*)0x7fff001fed21 = t780;
    *(uint64_t*)0x7fff001fed20 = v8466;

    // 0x14114e996: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8479;

    // 0x14114e9a4: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t781;
    *(uint8_t*)0x7fff001fed66 = t782;
    *(uint8_t*)0x7fff001fed65 = t783;
    *(uint8_t*)0x7fff001fed64 = t784;
    *(uint8_t*)0x7fff001fed63 = t785;
    *(uint8_t*)0x7fff001fed62 = t786;
    *(uint8_t*)0x7fff001fed61 = t787;
    *(uint64_t*)0x7fff001fed60 = v8395;

    // 0x14114e9cb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x141f2f1629dc6ddb;

    // 0x14114e9d2: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8554;

    // 0x14114e9e6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x141f2f1629dc6ddc;

    // 0x14114ea37: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v8351;

    // 0x14114ea42: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t788;
    *(uint8_t*)0x7fff001fee26 = t789;
    *(uint8_t*)0x7fff001fee25 = t790;
    *(uint8_t*)0x7fff001fee24 = t791;
    *(uint8_t*)0x7fff001fee23 = t792;
    *(uint8_t*)0x7fff001fee22 = t793;
    *(uint8_t*)0x7fff001fee21 = t794;
    *(uint64_t*)0x7fff001fee20 = v8691;

    // 0x14114ea7a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v8397;

    // 0x14114eaae: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8827;

    // 0x14114eb66: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t795;
    *(uint8_t*)0x7fff001fed4e = t796;
    *(uint8_t*)0x7fff001fed4d = t797;
    *(uint8_t*)0x7fff001fed4c = t798;
    *(uint8_t*)0x7fff001fed4b = t799;
    *(uint8_t*)0x7fff001fed4a = t800;
    *(uint8_t*)0x7fff001fed49 = t801;
    *(uint64_t*)0x7fff001fed48 = v8959;

    // 0x14114ebde: cmp rbx, rcx
    *(bytes<0>*)<sym> = t802;

    // 0x14114ebe9: and ecx, edi
    *(bytes<0>*)<sym> = t803;

    // 0x14114ebee: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t804;
    *(uint8_t*)0x7fff001fee06 = t805;
    *(uint8_t*)0x7fff001fee05 = t806;
    *(uint8_t*)0x7fff001fee04 = t807;
    *(uint8_t*)0x7fff001fee03 = t808;
    *(uint8_t*)0x7fff001fee02 = t809;
    *(uint8_t*)0x7fff001fee01 = t810;
    *(uint64_t*)0x7fff001fee00 = v9201;

    // 0x14114eca0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9412;

    // 0x14114ecb8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t811;
    *(uint8_t*)0x7fff001fed6e = t812;
    *(uint8_t*)0x7fff001fed6d = t813;
    *(uint8_t*)0x7fff001fed6c = t814;
    *(uint8_t*)0x7fff001fed6b = t815;
    *(uint8_t*)0x7fff001fed6a = t816;
    *(uint8_t*)0x7fff001fed69 = t817;
    *(uint64_t*)0x7fff001fed68 = v9444;

    // 0x14114eccf: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t818;
    *(uint8_t*)0x7fff001fed76 = t819;
    *(uint8_t*)0x7fff001fed75 = t820;
    *(uint8_t*)0x7fff001fed74 = t821;
    *(uint8_t*)0x7fff001fed73 = t822;
    *(uint8_t*)0x7fff001fed72 = t823;
    *(uint8_t*)0x7fff001fed71 = t824;
    *(uint64_t*)0x7fff001fed70 = v8464;

    // 0x14114ed0b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t825;
    *(uint8_t*)0x7fff001fed7e = t826;
    *(uint8_t*)0x7fff001fed7d = t827;
    *(uint8_t*)0x7fff001fed7c = t828;
    *(uint8_t*)0x7fff001fed7b = t829;
    *(uint8_t*)0x7fff001fed7a = t830;
    *(uint8_t*)0x7fff001fed79 = t831;
    *(uint64_t*)0x7fff001fed78 = v9549;

    // 0x14114ed3e: movzx ecx, r10b
    *(bytes<0>*)<sym> = t832;
    *(bytes<0>*)<sym> = t833;

    // 0x14114ed42: and r15d, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x14114ed45: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t835;
    *(uint8_t*)0x7fff001fede6 = t836;
    *(uint8_t*)0x7fff001fede5 = t837;
    *(uint8_t*)0x7fff001fede4 = t838;
    *(uint8_t*)0x7fff001fede3 = t839;
    *(uint8_t*)0x7fff001fede2 = t840;
    *(uint8_t*)0x7fff001fede1 = t841;
    *(uint64_t*)0x7fff001fede0 = v9616;

    // 0x14114edd2: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xe6;

    // 0x14114edde: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x84;
    *(uint8_t*)0x7fff001fedb6 = 0x83;
    *(uint8_t*)0x7fff001fedb5 = 0x30;
    *(uint8_t*)0x7fff001fedb4 = 0xb6;
    *(uint8_t*)0x7fff001fedb3 = 0xfa;
    *(uint8_t*)0x7fff001fedb2 = 0x7a;
    *(uint8_t*)0x7fff001fedb1 = 0x27;
    *(uint64_t*)0x7fff001fedb0 = v8316;

    // 0x14114edf2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9841;

    // 0x14114ee0f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9881;

    // 0x14114ee5a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9970;

    // 0x14114eea4: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10057;

    // 0x14114eed9: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v8225;

    // 0x14114eef4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xfe;
    *(uint8_t*)0x7fff001fed86 = 0xc1;
    *(uint8_t*)0x7fff001fed85 = 0xdd;
    *(uint8_t*)0x7fff001fed84 = 0xc;
    *(uint8_t*)0x7fff001fed83 = 0x10;
    *(uint8_t*)0x7fff001fed82 = 0x64;
    *(uint8_t*)0x7fff001fed81 = 0x8b;
    *(uint64_t*)0x7fff001fed80 = v10157;

    // 0x14114efdf: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10425;

    // 0x14114f02a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdbf1b6905d81530b;

    // 0x14114f03e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10532;

    // 0x14114f071: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x85;
    *(uint8_t*)0x7fff001fee16 = 0xd1;
    *(uint8_t*)0x7fff001fee15 = 0xe0;
    *(uint8_t*)0x7fff001fee14 = 0x24;
    *(uint8_t*)0x7fff001fee13 = 0x9e;
    *(uint8_t*)0x7fff001fee12 = 0x4d;
    *(uint8_t*)0x7fff001fee11 = 0x65;
    *(uint64_t*)0x7fff001fee10 = v10603;

    // 0x14114f09f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t842;
    *(uint8_t*)0x7fff001fedae = t843;
    *(uint8_t*)0x7fff001fedad = t844;
    *(uint8_t*)0x7fff001fedac = t845;
    *(uint8_t*)0x7fff001fedab = t846;
    *(uint8_t*)0x7fff001fedaa = t847;
    *(uint8_t*)0x7fff001feda9 = t848;
    *(uint64_t*)0x7fff001feda8 = v10685;

    // 0x14114f0af: mov r9d, edi
    *(bytes<0>*)<sym> = t849;

    // 0x14114f0b2: and r9d, edx
    *(bytes<0>*)<sym> = t850;

    // 0x14114f0bb: mov eax, edi
    *(bytes<0>*)<sym> = t849;

    // 0x14114f0bd: and eax, r14d
    *(bytes<0>*)<sym> = t851;

    // 0x14114f0c0: add eax, eax
    *(bytes<0>*)<sym> = t852;

    // 0x14114f0c2: add r14d, edi
    *(bytes<0>*)<sym> = t853;

    // 0x14114f0c5: and r14d, edx
    *(bytes<0>*)<sym> = t854;

    // 0x14114f0c8: neg eax
    *(bytes<0>*)<sym> = t855;

    // 0x14114f0ca: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t856;

    // 0x14114f0cd: add ecx, 0xbe2b8f1
    *(bytes<0>*)<sym> = t857;

    // 0x14114f0d3: and ecx, edx
    *(bytes<0>*)<sym> = t858;

    // 0x14114f0dc: mov esi, eax
    *(bytes<0>*)<sym> = t859;

    // 0x14114f0de: and esi, edx
    *(bytes<0>*)<sym> = t860;

    // 0x14114f0ea: and r8d, 0x22dfd6d6
    *(bytes<0>*)<sym> = t861;

    // 0x14114f0f3: cmp ecx, r14d
    *(bytes<0>*)<sym> = t862;

    // 0x14114f0fa: cmp r14d, r9d
    *(bytes<0>*)<sym> = t863;

    // 0x14114f0fd: adc eax, 0x316feb6b
    *(bytes<0>*)<sym> = t864;

    // 0x14114f105: sub r9d, r8d
    *(bytes<0>*)<sym> = t865;

    // 0x14114f108: sub r9d, edi
    *(bytes<0>*)<sym> = t866;

    // 0x14114f115: and r10d, edx
    *(bytes<0>*)<sym> = t867;

    // 0x14114f118: and eax, edx
    *(bytes<0>*)<sym> = t868;

    // 0x14114f12c: cmp r10d, eax
    *(bytes<0>*)<sym> = t869;

    // 0x14114f133: or r8d, edi
    *(bytes<0>*)<sym> = t870;

    // 0x14114f136: neg r8d
    *(bytes<0>*)<sym> = t871;

    // 0x14114f139: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t872;

    // 0x14114f14d: cmp eax, esi
    *(bytes<0>*)<sym> = t873;

    // 0x14114f164: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v11015;

    // 0x14114f17b: movzx eax, dl
    *(bytes<0>*)<sym> = t874;
    *(bytes<0>*)<sym> = t875;

    // 0x14114f185: mov ecx, r11d
    *(bytes<0>*)<sym> = t876;

    // 0x14114f188: and ecx, 0x2e570d44
    *(bytes<0>*)<sym> = t877;

    // 0x14114f18e: add ecx, ecx
    *(bytes<0>*)<sym> = t878;

    // 0x14114f1ae: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t879;
    *(uint8_t*)0x7fff001fee0e = t880;
    *(uint8_t*)0x7fff001fee0d = t881;
    *(uint8_t*)0x7fff001fee0c = t882;
    *(uint8_t*)0x7fff001fee0b = t883;
    *(uint8_t*)0x7fff001fee0a = t884;
    *(uint8_t*)0x7fff001fee09 = t885;
    *(uint64_t*)0x7fff001fee08 = v11115;

    // 0x14114f1b9: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t886;
    *(uint8_t*)0x7fff001fee26 = t887;
    *(uint8_t*)0x7fff001fee25 = t888;
    *(uint8_t*)0x7fff001fee24 = t889;
    *(uint8_t*)0x7fff001fee23 = t890;
    *(uint8_t*)0x7fff001fee22 = t891;
    *(uint8_t*)0x7fff001fee21 = t892;
    *(uint64_t*)0x7fff001fee20 = v11135;

    // 0x14114f1ca: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t893;
    *(uint8_t*)0x7fff001fedbe = t894;
    *(uint8_t*)0x7fff001fedbd = t895;
    *(uint8_t*)0x7fff001fedbc = t896;
    *(uint8_t*)0x7fff001fedbb = t897;
    *(uint8_t*)0x7fff001fedba = t898;
    *(uint8_t*)0x7fff001fedb9 = t899;
    *(uint64_t*)0x7fff001fedb8 = v11064;

    // 0x14114f1f6: and eax, 0x6366409
    *(bytes<0>*)<sym> = t900;

    // 0x14114f1fb: cmp rdx, r8
    *(bytes<0>*)<sym> = t901;

    // 0x14114f1fe: adc r14d, 0
    *(bytes<0>*)<sym> = t902;

    // 0x14114f205: cmp rdx, rsi
    *(bytes<0>*)<sym> = t903;

    // 0x14114f208: sbb r14d, eax
    *(bytes<0>*)<sym> = t904;

    // 0x14114f20b: add r14d, 0x231b3204
    *(bytes<0>*)<sym> = t905;

    // 0x14114f252: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10088;

    // 0x14114f2d8: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t906;
    *(uint8_t*)0x7fff001fee06 = t907;
    *(uint8_t*)0x7fff001fee05 = t908;
    *(uint8_t*)0x7fff001fee04 = t909;
    *(uint8_t*)0x7fff001fee03 = t910;
    *(uint8_t*)0x7fff001fee02 = t911;
    *(uint8_t*)0x7fff001fee01 = t912;
    *(uint64_t*)0x7fff001fee00 = v11544;

    // 0x14114f42a: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t913;
    *(uint8_t*)0x7fff001fee46 = t914;
    *(uint8_t*)0x7fff001fee45 = t915;
    *(uint8_t*)0x7fff001fee44 = t916;
    *(uint8_t*)0x7fff001fee43 = t917;
    *(uint8_t*)0x7fff001fee42 = t918;
    *(uint8_t*)0x7fff001fee41 = t919;
    *(uint64_t*)0x7fff001fee40 = v11874;

    // 0x14114f42d: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t920;
    *(uint8_t*)0x7fff001fee4e = t921;
    *(uint8_t*)0x7fff001fee4d = t922;
    *(uint8_t*)0x7fff001fee4c = t923;
    *(uint8_t*)0x7fff001fee4b = t924;
    *(uint8_t*)0x7fff001fee4a = t925;
    *(uint8_t*)0x7fff001fee49 = t926;
    *(uint64_t*)0x7fff001fee48 = v11440;

    // 0x14114f431: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t927;
    *(uint8_t*)0x7fff001fee76 = t928;
    *(uint8_t*)0x7fff001fee75 = t929;
    *(uint8_t*)0x7fff001fee74 = t930;
    *(uint8_t*)0x7fff001fee73 = t931;
    *(uint8_t*)0x7fff001fee72 = t932;
    *(uint8_t*)0x7fff001fee71 = t933;
    *(uint64_t*)0x7fff001fee70 = v11566;

    // 0x14114f435: mov qword ptr [rax + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t934;
    *(uint8_t*)0x7fff001feeee = t935;
    *(uint8_t*)0x7fff001feeed = t936;
    *(uint8_t*)0x7fff001feeec = t937;
    *(uint8_t*)0x7fff001feeeb = t938;
    *(uint8_t*)0x7fff001feeea = t939;
    *(uint8_t*)0x7fff001feee9 = t940;
    *(uint64_t*)0x7fff001feee8 = v11630;

    // 0x14114f43c: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t941;
    *(uint8_t*)0x7fff001fef2e = t942;
    *(uint8_t*)0x7fff001fef2d = t943;
    *(uint8_t*)0x7fff001fef2c = t944;
    *(uint8_t*)0x7fff001fef2b = t945;
    *(uint8_t*)0x7fff001fef2a = t946;
    *(uint8_t*)0x7fff001fef29 = t947;
    *(uint64_t*)0x7fff001fef28 = v11702;

    // 0x14114f443: mov qword ptr [rax + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t948;
    *(uint8_t*)0x7fff001fef36 = t949;
    *(uint8_t*)0x7fff001fef35 = t950;
    *(uint8_t*)0x7fff001fef34 = t951;
    *(uint8_t*)0x7fff001fef33 = t952;
    *(uint8_t*)0x7fff001fef32 = t953;
    *(uint8_t*)0x7fff001fef31 = t954;
    *(uint64_t*)0x7fff001fef30 = v11830;

    // 0x14114f457: movzx eax, al
    *(bytes<0>*)<sym> = t955;
    *(bytes<0>*)<sym> = t956;

    // 0x14114f46b: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t957;
    *(uint8_t*)0x7fff001fef46 = t958;
    *(uint8_t*)0x7fff001fef45 = t959;
    *(uint8_t*)0x7fff001fef44 = t960;
    *(uint8_t*)0x7fff001fef43 = t961;
    *(uint8_t*)0x7fff001fef42 = t962;
    *(uint8_t*)0x7fff001fef41 = t963;
    *(uint64_t*)0x7fff001fef40 = v11993;

    // 0x14114f485: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t964;
    *(uint8_t*)0x7fff001fef9e = t965;
    *(uint8_t*)0x7fff001fef9d = t966;
    *(uint8_t*)0x7fff001fef9c = t967;
    *(uint8_t*)0x7fff001fef9b = t968;
    *(uint8_t*)0x7fff001fef9a = t969;
    *(uint8_t*)0x7fff001fef99 = t970;
    *(uint64_t*)0x7fff001fef98 = v12028;

    // 0x14114f4c6: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t971;
    *(uint8_t*)0x7fff001fefb6 = t972;
    *(uint8_t*)0x7fff001fefb5 = t973;
    *(uint8_t*)0x7fff001fefb4 = t974;
    *(uint8_t*)0x7fff001fefb3 = t975;
    *(uint8_t*)0x7fff001fefb2 = t976;
    *(uint8_t*)0x7fff001fefb1 = t977;
    *(uint64_t*)0x7fff001fefb0 = v12123;

    // 0x14114f500: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t978;
    *(uint8_t*)0x7fff001fefde = t979;
    *(uint8_t*)0x7fff001fefdd = t980;
    *(uint8_t*)0x7fff001fefdc = t981;
    *(uint8_t*)0x7fff001fefdb = t982;
    *(uint8_t*)0x7fff001fefda = t983;
    *(uint8_t*)0x7fff001fefd9 = t984;
    *(uint64_t*)0x7fff001fefd8 = v12180;

    // 0x14114f518: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t985;
    *(uint8_t*)0x7fff001fefe6 = t986;
    *(uint8_t*)0x7fff001fefe5 = t987;
    *(uint8_t*)0x7fff001fefe4 = t988;
    *(uint8_t*)0x7fff001fefe3 = t989;
    *(uint8_t*)0x7fff001fefe2 = t990;
    *(uint8_t*)0x7fff001fefe1 = t991;
    *(uint64_t*)0x7fff001fefe0 = v12209;

    // 0x140483b85: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x140483b8a;

    // 0x140483b92: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x140483b96;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t992;
    *(uint8_t*)0x7fff001feff6 = t993;
    *(uint8_t*)0x7fff001feff5 = t994;
    *(uint8_t*)0x7fff001feff4 = t995;
    *(uint8_t*)0x7fff001feff3 = t996;
    *(uint8_t*)0x7fff001feff2 = t997;
    *(uint8_t*)0x7fff001feff1 = t998;
    *(uint64_t*)0x7fff001feff0 = v12452;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t999;
    *(uint8_t*)0x7fff001fefee = t1000;
    *(uint8_t*)0x7fff001fefed = t1001;
    *(uint8_t*)0x7fff001fefec = t1002;
    *(uint8_t*)0x7fff001fefeb = t1003;
    *(uint8_t*)0x7fff001fefea = t1004;
    *(uint8_t*)0x7fff001fefe9 = t1005;
    *(uint64_t*)0x7fff001fefe8 = v12428;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1006;
    *(uint8_t*)0x7fff001fefe6 = t1007;
    *(uint8_t*)0x7fff001fefe5 = t1008;
    *(uint8_t*)0x7fff001fefe4 = t1009;
    *(uint8_t*)0x7fff001fefe3 = t1010;
    *(uint8_t*)0x7fff001fefe2 = t1011;
    *(uint8_t*)0x7fff001fefe1 = t1012;
    *(uint64_t*)0x7fff001fefe0 = v12436;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t1013;
    *(uint8_t*)0x7fff001fefde = t1014;
    *(uint8_t*)0x7fff001fefdd = t1015;
    *(uint8_t*)0x7fff001fefdc = t1016;
    *(uint8_t*)0x7fff001fefdb = t1017;
    *(uint8_t*)0x7fff001fefda = t1018;
    *(uint8_t*)0x7fff001fefd9 = t1019;
    *(uint64_t*)0x7fff001fefd8 = v12468;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1020;
    *(uint8_t*)0x7fff001fefd6 = t1021;
    *(uint8_t*)0x7fff001fefd5 = t1022;
    *(uint8_t*)0x7fff001fefd4 = t1023;
    *(uint8_t*)0x7fff001fefd3 = t1024;
    *(uint8_t*)0x7fff001fefd2 = t1025;
    *(uint8_t*)0x7fff001fefd1 = t1026;
    *(uint64_t*)0x7fff001fefd0 = v12466;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v12472;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0xa692b95046d065f8 = 0x0;
    *(uint8_t*)0xa692b95046d065f7 = 0x0;
    *(uint8_t*)0xa692b95046d065f6 = 0x0;
    *(uint8_t*)0xa692b95046d065f5 = 0x0;
    *(uint8_t*)0xa692b95046d065f4 = 0x0;
    *(uint8_t*)0xa692b95046d065f3 = 0x0;
    *(uint8_t*)0xa692b95046d065f2 = 0x0;
    *(uint64_t*)0xa692b95046d065f1 = v12674;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xf73fdf58550b2c58 = t1027;
    *(uint8_t*)0xf73fdf58550b2c57 = t1028;
    *(uint8_t*)0xf73fdf58550b2c56 = t1029;
    *(uint8_t*)0xf73fdf58550b2c55 = t1030;
    *(uint8_t*)0xf73fdf58550b2c54 = t1031;
    *(uint8_t*)0xf73fdf58550b2c53 = t1032;
    *(uint8_t*)0xf73fdf58550b2c52 = t1033;
    *(uint64_t*)0xf73fdf58550b2c51 = t1034;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1035;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1036;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t1037;
    *(uint8_t*)0x7fff001fefa6 = t1038;
    *(uint8_t*)0x7fff001fefa5 = t1039;
    *(uint8_t*)0x7fff001fefa4 = t1040;
    *(uint8_t*)0x7fff001fefa3 = t1041;
    *(uint8_t*)0x7fff001fefa2 = t1042;
    *(uint8_t*)0x7fff001fefa1 = t1043;
    *(uint64_t*)0x7fff001fefa0 = v12763;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v12815;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t1044;
    *(uint8_t*)0x7fff001fef8e = t1045;
    *(uint8_t*)0x7fff001fef8d = t1046;
    *(uint8_t*)0x7fff001fef8c = t1047;
    *(uint8_t*)0x7fff001fef8b = t1048;
    *(uint8_t*)0x7fff001fef8a = t1049;
    *(uint8_t*)0x7fff001fef89 = t1050;
    *(uint64_t*)0x7fff001fef88 = v12782;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v12817;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t1051;
    *(uint8_t*)0x7fff001fef7e = t1052;
    *(uint8_t*)0x7fff001fef7d = t1053;
    *(uint8_t*)0x7fff001fef7c = t1054;
    *(uint8_t*)0x7fff001fef7b = t1055;
    *(uint8_t*)0x7fff001fef7a = t1056;
    *(uint8_t*)0x7fff001fef79 = t1057;
    *(uint64_t*)0x7fff001fef78 = v12790;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t1058;
    *(uint8_t*)0x7fff001fef76 = t1059;
    *(uint8_t*)0x7fff001fef75 = t1060;
    *(uint8_t*)0x7fff001fef74 = t1061;
    *(uint8_t*)0x7fff001fef73 = t1062;
    *(uint8_t*)0x7fff001fef72 = t1063;
    *(uint8_t*)0x7fff001fef71 = t1064;
    *(uint64_t*)0x7fff001fef70 = v12811;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12765;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
