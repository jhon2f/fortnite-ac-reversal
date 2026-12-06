# Devirtualized pseudocode — chain driver_1403fc878

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fc878` |
| seed | `0x3b105129e494373b` |
| insns_emulated | `4000` |
| expected_insns | `1642` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb6bc8a2f05e5178c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2498 |
| raw mem_writes | 5287 |
| stmts after lifting | 5477 |
| constant-only writes before fold | 3152 |
| constant-only writes after fold  | 3152 |
| byte-stores coalesced | 292 |
| stmts killed by DCE | 2482 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xff0bdb6eaf426c04
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb6bc8a2f05e5178e
```

## CSE common sub-expressions

```
    t1 = (v4147 - v3747)
    t2 = (v3747 - v4145)
    t3 = (v4528 ^ v4524)
    t4 = (v4530 * v4524)
    t5 = (v4541 >> 0x3c)
    t6 = (v4550 >> 0x20)
    t7 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
    t8 = (v4520 + v4149)
    t9 = (v4559 ^ v4537)
   t10 = (v4582 * v4524)
   t11 = (v4595 ^ v4593)
   t12 = (v4597 * v4593)
   t13 = (v4608 >> 0x3c)
   t14 = (v4617 >> 0x20)
   t15 = (v4619 >> (zext<64>(extract<7:0>(v4610)) & 0x3f))
   t16 = (v4626 ^ v4604)
   t17 = (v4633 * v4593)
   t18 = (v4589 ^ v4640)
   t19 = (v4655 ^ v4651)
   t20 = (v4657 * v4651)
   t21 = (v4668 >> 0x3c)
   t22 = (v4677 >> 0x20)
   t23 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t24 = (v4693 + v4644)
   t25 = (v4686 ^ v4664)
   t26 = (v4703 * v4651)
   t27 = (v4710 ^ v4640)
   t28 = (v4723 ^ v4721)
   t29 = (v4725 * v4721)
   t30 = (v4736 >> 0x3c)
   t31 = (v4745 >> 0x20)
   t32 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
   t33 = (v4761 ^ v4714)
   t34 = (v4754 ^ v4732)
   t35 = (v4770 * v4721)
   t36 = (v4777 ^ v4640)
   t37 = (v4788 ^ v4781)
   t38 = (v4790 | v4763)
   t39 = concat(0x0, ((v4813 == 1) ? 0x1 : 0x0))
   t40 = (v4819 ^ v4817)
   t41 = (v4821 * v4817)
   t42 = (v4832 >> 0x3c)
   t43 = (v4841 >> 0x20)
   t44 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
   t45 = (v4850 ^ v4828)
   t46 = (v4857 * v4817)
   t47 = (v4864 ^ v4640)
   t48 = concat(0x0, ((v4883 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4889)
   t50 = (v4695 * v4897)
   t51 = (v4983 - v4979)
   t52 = (v4993 + v4985)
   t53 = (v5222 - v5049)
   t54 = (v5412 - v5049)
   t55 = (v5419 - v5232)
   t56 = (v5435 + v5427)
   t57 = (v5809 - v5049)
   t58 = (v5811 - v5232)
   t59 = (v5877 + v5827)
   t60 = (v5931 - v5049)
   t61 = (v5933 - v5232)
   t62 = (v5949 - v5914)
   t63 = (v5965 + v5957)
   t64 = (v5049 + v2792)
   t65 = (v5975 + v5232)
   t66 = (v5991 + v5914)
   t67 = (v6007 + v5999)
   t68 = (v6009 + v6017)
   t69 = zext<?>(v6053)
   t70 = zext<?>(v6056)
   t71 = zext<?>(v6064)
   t72 = (v6051 + v6073)
   t73 = (v6075 - v6065)
   t74 = (v6077 & v6087)
   t75 = (v6096 >> 0x24)
   t76 = (v6105 >> 0x23)
   t77 = zext<?>(v6114)
   t78 = (v6079 & v6087)
   t79 = concat(0x0, (((~(v6138) & ~(v6142)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6146)
   t81 = zext<?>(v6162)
   t82 = zext<?>(v6171)
   t83 = zext<?>(v6180)
   t84 = (v6181 << 0x24)
   t85 = (v6189 | v6122)
   t86 = (v6203 * v6051)
   t87 = (v6209 * v6051)
   t88 = (v6222 - v6051)
   t89 = (v6234 | v6236)
   t90 = (v6265 | v6215)
   t91 = (v6224 * v6272)
   t92 = (v6290 + v6051)
   t93 = (v6051 - v6196)
   t94 = (v6321 * v6232)
   t95 = (v6196 + v6323)
   t96 = (v6205 - v6327)
   t97 = (v6211 - v6327)
   t98 = (v6313 - v6371)
   t99 = (v6355 + v6387)
  t100 = (v6379 - v6387)
  t101 = (v6414 + v6391)
  t102 = (v6696 * v6272)
  t103 = (v6704 + v3460)
  t104 = (v6736 - v6578)
  t105 = (v6738 - v6729)
  t106 = (v6754 + v6746)
  t107 = (v6756 * v6272)
  t108 = (v6778 + v6764)
  t109 = (v7040 - v7053)
  t110 = (v7055 * v7063)
  t111 = (v7053 + v7065)
  t112 = (v7049 - v7069)
  t113 = -(v7069)
  t114 = (v7099 + v7127)
  t115 = (v7115 + v7127)
  t116 = (v7107 - v7127)
  t117 = -(v7139)
  t118 = (v7171 + v7197)
  t119 = (v7187 - v7197)
  t120 = (v7219 + v7201)
  t121 = (v7365 * v7063)
  t122 = (v7371 * v7063)
  t123 = (v7373 + v7377)
  t124 = (v7393 + v7385)
  t125 = (v7385 - v7403)
  t126 = (v7415 + v7407)
  t127 = (v7429 + v7377)
  t128 = (v7367 + v2932)
  t129 = (v7457 + v7403)
  t130 = (v7473 + v7445)
  t131 = (v7489 + v7481)
  t132 = (v7491 + v6945)
  t133 = concat(extract<63:8>(v7065), 0x1)
  t134 = (v7963 * v7950)
  t135 = (v7965 + v6993)
  t136 = (v8058 + v7937)
  t137 = zext<?>(v8239)
  t138 = concat(extract<63:8>(v8240), 0x1)
  t139 = (v8710 ^ v8706)
  t140 = (v8712 * v8706)
  t141 = (v8723 >> 0x3c)
  t142 = (v8732 >> 0x20)
  t143 = (v8734 >> (zext<64>(extract<7:0>(v8725)) & 0x3f))
  t144 = (v8750 ^ v8748)
  t145 = (v8752 * v8748)
  t146 = (v8763 >> 0x3c)
  t147 = (v8772 >> 0x20)
  t148 = (v8774 >> (zext<64>(extract<7:0>(v8765)) & 0x3f))
  t149 = (v8741 ^ v8719)
  t150 = (v8788 * v8706)
  t151 = (v8781 ^ v8759)
  t152 = (v8799 * v8748)
  t153 = (v8806 ^ v8795)
  t154 = (v8817 ^ v8810)
  t155 = (v8828 ^ v8826)
  t156 = (v8830 * v8826)
  t157 = (v8841 >> 0x3c)
  t158 = (v8850 >> 0x20)
  t159 = (v8852 >> (zext<64>(extract<7:0>(v8843)) & 0x3f))
  t160 = (v8859 ^ v8837)
  t161 = (v8866 * v8826)
  t162 = (v8873 ^ v8795)
  t163 = (v8884 ^ v8877)
  t164 = (v8886 | v8819)
  t165 = concat(0x0, ((v8905 == 1) ? 0x1 : 0x0))
  t166 = (v8911 ^ v8909)
  t167 = (v8913 * v8909)
  t168 = (v8924 >> 0x3c)
  t169 = (v8933 >> 0x20)
  t170 = (v8935 >> (zext<64>(extract<7:0>(v8926)) & 0x3f))
  t171 = (v8942 ^ v8920)
  t172 = (v8949 * v8909)
  t173 = (v8956 ^ v8795)
  t174 = concat(0x0, ((v8975 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v9058)
  t176 = (v9066 * v8060)
  t177 = (v9096 - v9081)
  t178 = (v8708 ^ v9131)
  t179 = (v9133 * v9131)
  t180 = (v9144 >> 0x3c)
  t181 = (v9153 >> 0x20)
  t182 = (v9155 >> (zext<64>(extract<7:0>(v9146)) & 0x3f))
  t183 = (v9162 ^ v9140)
  t184 = (v9169 * v9131)
  t185 = (v9216 ^ v8795)
  t186 = (v9374 + v9220)
  t187 = (v9376 * v9068)
  t188 = (v9399 - v9384)
  t189 = (v9623 - v9615)
  t190 = (v9633 + v9625)
  t191 = (v9647 - v9615)
  t192 = (v9669 ^ v9665)
  t193 = (v9671 * v9665)
  t194 = (v9682 >> 0x3c)
  t195 = (v9691 >> 0x20)
  t196 = (v9693 >> (zext<64>(extract<7:0>(v9684)) & 0x3f))
  t197 = (v9700 ^ v9678)
  t198 = (v9716 ^ v9714)
  t199 = (v9718 * v9714)
  t200 = (v9729 >> 0x3c)
  t201 = (v9738 >> 0x20)
  t202 = (v9740 >> (zext<64>(extract<7:0>(v9731)) & 0x3f))
  t203 = (v9707 * v9665)
  t204 = (v9747 ^ v9725)
  t205 = (v9758 * v9714)
  t206 = (v9765 ^ v9754)
  t207 = (v9778 ^ v9776)
  t208 = (v9780 * v9776)
  t209 = (v9791 >> 0x3c)
  t210 = (v9800 >> 0x20)
  t211 = (v9802 >> (zext<64>(extract<7:0>(v9793)) & 0x3f))
  t212 = (v9816 ^ v9769)
  t213 = (v9809 ^ v9787)
  t214 = (v9825 * v9776)
  t215 = (v9832 ^ v9754)
  t216 = (v9843 ^ v9836)
  t217 = (v9845 | v9818)
  t218 = (v9861 ^ v9859)
  t219 = (v9863 * v9859)
  t220 = (v9874 >> 0x3c)
  t221 = (v9883 >> 0x20)
  t222 = (v9885 >> (zext<64>(extract<7:0>(v9876)) & 0x3f))
  t223 = (v9892 ^ v9870)
  t224 = (v9899 * v9859)
  t225 = (v9906 ^ v9754)
  t226 = (v9917 ^ v9910)
  t227 = (v9919 | v9852)
  t228 = concat(0x0, ((v9968 == 1) ? 0x1 : 0x0))
  t229 = (v9976 ^ v9974)
  t230 = (v9978 * v9974)
  t231 = (v9989 >> 0x3c)
  t232 = (v9998 >> 0x20)
  t233 = (v10000 >> (zext<64>(extract<7:0>(v9991)) & 0x3f))
  t234 = (v10007 ^ v9985)
  t235 = (v10023 * v9974)
  t236 = (v10030 ^ v9754)
  t237 = (v10041 - v9615)
  t238 = (v10067 + v10059)
  t239 = (v9615 + v8110)
  t240 = (v10101 + v10093)
  t241 = (v10158 * v10160)
  t242 = (v10162 + v10166)
  t243 = (v10166 + v10160)
  t244 = (v10150 * v9059)
  t245 = (v10168 - v10194)
  t246 = (v10176 - v10194)
  t247 = (v10194 + v10186)
  t248 = (v9667 - v10315)
  t249 = (v10330 + v10322)
  t250 = concat(extract<63:8>(v10303), 0x1)
  t251 = (v10506 - v10508)
  t252 = (v10186 + v10508)
  t253 = (v10637 * v10639)
  t254 = (v10647 + v10641)
  t255 = (v10709 * v8020)
  t256 = (v10791 - v10784)
  t257 = (v10793 + v10801)
  t258 = (v10811 * v10707)
  t259 = (v10784 + v10813)
  t260 = -(v10817)
  t261 = (v10827 + v10801)
  t262 = (v10803 - v10813)
  t263 = (v10871 + v10863)
  t264 = (v9220 + v10927)
  t265 = -(v10929)
  t266 = (v10947 + v10939)
  t267 = (v10963 - v10929)
  t268 = (v10986 + v10978)
  t269 = (v11004 + v10996)
  t270 = (v10927 + v11046)
  t271 = (v11058 + v11048)
  t272 = (v11056 - v11039)
  t273 = (v11076 + v11068)
  t274 = (v11068 + v10034)
  t275 = (v11106 + v11098)
  t276 = (v11190 * v10707)
  t277 = (v11196 * v10707)
  t278 = (v11202 + v11198)
  t279 = (v11224 + v11216)
  t280 = (v11192 + v11046)
  t281 = (v11262 + v11254)
  t282 = (v11264 + v10115)
  t283 = concat(extract<63:8>(v11781), 0x0)
  t284 = (v13599 * v13584)
  t285 = (v13607 ^ v13605)
  t286 = (v13611 * v13605)
  t287 = (v13622 >> 0x3c)
  t288 = (v13631 >> 0x20)
  t289 = (v13633 >> (zext<64>(extract<7:0>(v13624)) & 0x3f))
  t290 = (v13649 ^ v13647)
  t291 = (v13653 * v13647)
  t292 = (v13664 >> 0x3c)
  t293 = (v13673 >> 0x20)
  t294 = (v13675 >> (zext<64>(extract<7:0>(v13666)) & 0x3f))
  t295 = (v13640 ^ v13618)
  t296 = (v13689 * v13605)
  t297 = (v13682 ^ v13660)
  t298 = (v13700 * v13647)
  t299 = (v13707 ^ v13696)
  t300 = (v13718 ^ v13711)
  t301 = (v13729 ^ v13727)
  t302 = (v13731 * v13727)
  t303 = (v13742 >> 0x3c)
  t304 = (v13751 >> 0x20)
  t305 = (v13753 >> (zext<64>(extract<7:0>(v13744)) & 0x3f))
  t306 = (v13760 ^ v13738)
  t307 = (v13767 * v13727)
  t308 = (v13774 ^ v13696)
  t309 = (v13785 ^ v13778)
  t310 = (v13787 | v13720)
  t311 = concat(extract<63:8>(v13720), ((v13837 == 1) ? 0x1 : 0x0))
  t312 = (v13843 ^ v13841)
  t313 = (v13856 * v13841)
  t314 = (v13867 >> 0x3c)
  t315 = (v13876 >> 0x20)
  t316 = (v13878 >> (zext<64>(extract<7:0>(v13869)) & 0x3f))
  t317 = concat(extract<63:8>(v13720), 0x0)
  t318 = (v13885 ^ v13863)
  t319 = (v13899 * v13841)
  t320 = (v13906 ^ v13696)
  t321 = concat(0x0, ((v13925 == 1) ? 0x1 : 0x0))
  t322 = (v13953 ^ v13951)
  t323 = (v13955 * v13951)
  t324 = (v13966 >> 0x3c)
  t325 = (v13975 >> 0x20)
  t326 = (v13977 >> (zext<64>(extract<7:0>(v13968)) & 0x3f))
  t327 = (v13984 ^ v13962)
  t328 = (v13991 * v13951)
  t329 = (v13998 ^ v13696)
  t330 = (v14020 - v13582)
  t331 = (v14062 + v14043)
  t332 = (v14076 ^ v14074)
  t333 = (v14078 * v14074)
  t334 = (v14089 >> 0x3c)
  t335 = (v14098 >> 0x20)
  t336 = (v14100 >> (zext<64>(extract<7:0>(v14091)) & 0x3f))
  t337 = (v14116 ^ v14114)
  t338 = (v14118 * v14114)
  t339 = (v14129 >> 0x3c)
  t340 = (v14138 >> 0x20)
  t341 = (v14140 >> (zext<64>(extract<7:0>(v14131)) & 0x3f))
  t342 = (v14107 ^ v14085)
  t343 = (v14154 * v14074)
  t344 = (v14147 ^ v14125)
  t345 = (v14165 * v14114)
  t346 = (v14172 ^ v14161)
  t347 = (v14183 ^ v14176)
  t348 = (v14194 ^ v14192)
  t349 = (v14196 * v14192)
  t350 = (v14207 >> 0x3c)
  t351 = (v14216 >> 0x20)
  t352 = (v14218 >> (zext<64>(extract<7:0>(v14209)) & 0x3f))
  t353 = (v14225 ^ v14203)
  t354 = (v14232 * v14192)
  t355 = (v14239 ^ v14161)
  t356 = (v14250 ^ v14243)
  t357 = (v14261 ^ v14259)
  t358 = (v14263 * v14259)
  t359 = (v14274 >> 0x3c)
  t360 = (v14283 >> 0x20)
  t361 = (v14285 >> (zext<64>(extract<7:0>(v14276)) & 0x3f))
  t362 = (v14252 | v14185)
  t363 = (v14292 ^ v14270)
  t364 = (v14306 * v14259)
  t365 = (v14313 ^ v14161)
  t366 = (v14324 ^ v14317)
  t367 = (v14326 | v14299)
  t368 = concat(0x0, ((v14392 == 1) ? 0x1 : 0x0))
  t369 = (v14543 ^ v14541)
  t370 = (v14545 * v14541)
  t371 = (v14556 >> 0x3c)
  t372 = (v14565 >> 0x20)
  t373 = (v14567 >> (zext<64>(extract<7:0>(v14558)) & 0x3f))
  t374 = (v14574 ^ v14552)
  t375 = (v14581 * v14541)
  t376 = (v14588 ^ v14161)
  t377 = (v14592 - v13582)
  t378 = (v14642 + v14634)
  t379 = (v14444 * v14834)
  t380 = (v14840 * v14834)
  t381 = (v14961 & v14072)
  t382 = (v14963 + v14963)
  t383 = (v14978 + v14072)
  t384 = (v14980 - v14970)
  t385 = (v15000 & v14998)
  t386 = (v14988 & v14998)
  t387 = (v15016 >> 0x24)
  t388 = (v15025 >> 0x23)
  t389 = zext<?>(v15034)
  t390 = zext<?>(v15050)
  t391 = (v14990 & v14998)
  t392 = zext<?>(v15074)
  t393 = zext<?>(v15083)
  t394 = (v15084 << 0x24)
  t395 = (v15092 | v15059)
  t396 = (v15106 - v15099)
  t397 = (v15122 - v15099)
  t398 = (v15145 + v15137)
  t399 = (v14072 - v15099)
  t400 = (v15501 & v15513)
  t401 = (v15490 >> 0x24)
  t402 = zext<?>(v15545)
  t403 = zext<?>(v15561)
  t404 = zext<?>(v15585)
  t405 = (v15586 << 0x24)
  t406 = -(v15618)
  t407 = (v15632 - v15618)
  t408 = (v16179 - v16181)
  t409 = (v16181 + v16191)
  t410 = (v16203 - v16195)
  t411 = (v16177 - v16016)
  t412 = (v16183 - v16703)
  t413 = (v16699 - v16217)
  t414 = (v16774 * v16776)
  t415 = (v16902 - v16900)
  t416 = (v16900 + v16912)
  t417 = (v16922 - v16914)
  t418 = (v16946 + v16944)
  t419 = (v16964 + v16956)
  t420 = (v17344 * v17342)
  t421 = (v17350 >> 0x20)
  t422 = (v17359 >> 0x3c)
  t423 = (v17352 >> (zext<64>(extract<7:0>(v17361)) & 0x3f))
  t424 = (v17368 ^ v17346)
  t425 = (v17377 * v17342)
  t426 = (v17384 ^ v17338)
  t427 = (v17409 * v17388)
  t428 = -(v17411)
  t429 = (v17427 * v17388)
  t430 = (v17433 ^ v17338)
  t431 = (v17435 ^ v17429)
  t432 = (v17449 * v17388)
  t433 = (v17455 - v17451)
  t434 = extract<63:56>(v2048)
  t435 = extract<55:48>(v2048)
  t436 = extract<47:40>(v2048)
  t437 = extract<39:32>(v2048)
  t438 = extract<31:24>(v2048)
  t439 = extract<23:16>(v2048)
  t440 = extract<15:8>(v2048)
  t441 = extract<63:56>(v2050)
  t442 = extract<55:48>(v2050)
  t443 = extract<47:40>(v2050)
  t444 = extract<39:32>(v2050)
  t445 = extract<31:24>(v2050)
  t446 = extract<23:16>(v2050)
  t447 = extract<15:8>(v2050)
  t448 = extract<63:56>(v2054)
  t449 = extract<55:48>(v2054)
  t450 = extract<47:40>(v2054)
  t451 = extract<39:32>(v2054)
  t452 = extract<31:24>(v2054)
  t453 = extract<23:16>(v2054)
  t454 = extract<15:8>(v2054)
  t455 = extract<63:56>(v2058)
  t456 = extract<55:48>(v2058)
  t457 = extract<47:40>(v2058)
  t458 = extract<39:32>(v2058)
  t459 = extract<31:24>(v2058)
  t460 = extract<23:16>(v2058)
  t461 = extract<15:8>(v2058)
  t462 = extract<63:56>(v2056)
  t463 = extract<55:48>(v2056)
  t464 = extract<47:40>(v2056)
  t465 = extract<39:32>(v2056)
  t466 = extract<31:24>(v2056)
  t467 = extract<23:16>(v2056)
  t468 = extract<15:8>(v2056)
  t469 = extract<63:56>(v2051)
  t470 = extract<55:48>(v2051)
  t471 = extract<47:40>(v2051)
  t472 = extract<39:32>(v2051)
  t473 = extract<31:24>(v2051)
  t474 = extract<23:16>(v2051)
  t475 = extract<15:8>(v2051)
  t476 = extract<63:56>(v2053)
  t477 = extract<55:48>(v2053)
  t478 = extract<47:40>(v2053)
  t479 = extract<39:32>(v2053)
  t480 = extract<31:24>(v2053)
  t481 = extract<23:16>(v2053)
  t482 = extract<15:8>(v2053)
  t483 = extract<63:56>(v2055)
  t484 = extract<55:48>(v2055)
  t485 = extract<47:40>(v2055)
  t486 = extract<39:32>(v2055)
  t487 = extract<31:24>(v2055)
  t488 = extract<23:16>(v2055)
  t489 = extract<15:8>(v2055)
  t490 = extract<63:56>(v2057)
  t491 = extract<55:48>(v2057)
  t492 = extract<47:40>(v2057)
  t493 = extract<39:32>(v2057)
  t494 = extract<31:24>(v2057)
  t495 = extract<23:16>(v2057)
  t496 = extract<15:8>(v2057)
  t497 = extract<63:56>(v2403)
  t498 = extract<55:48>(v2403)
  t499 = extract<47:40>(v2403)
  t500 = extract<39:32>(v2403)
  t501 = extract<31:24>(v2403)
  t502 = extract<23:16>(v2403)
  t503 = extract<15:8>(v2403)
  t504 = extract<63:56>(v2059)
  t505 = extract<55:48>(v2059)
  t506 = extract<47:40>(v2059)
  t507 = extract<39:32>(v2059)
  t508 = extract<31:24>(v2059)
  t509 = extract<23:16>(v2059)
  t510 = extract<15:8>(v2059)
  t511 = extract<63:56>(v2049)
  t512 = extract<55:48>(v2049)
  t513 = extract<47:40>(v2049)
  t514 = extract<39:32>(v2049)
  t515 = extract<31:24>(v2049)
  t516 = extract<23:16>(v2049)
  t517 = extract<15:8>(v2049)
  t518 = extract<63:56>(v2805)
  t519 = extract<55:48>(v2805)
  t520 = extract<47:40>(v2805)
  t521 = extract<39:32>(v2805)
  t522 = extract<31:24>(v2805)
  t523 = extract<23:16>(v2805)
  t524 = extract<15:8>(v2805)
  t525 = extract<63:56>(v2899)
  t526 = extract<55:48>(v2899)
  t527 = extract<47:40>(v2899)
  t528 = extract<39:32>(v2899)
  t529 = extract<31:24>(v2899)
  t530 = extract<23:16>(v2899)
  t531 = extract<15:8>(v2899)
  t532 = extract<63:56>(v2958)
  t533 = extract<55:48>(v2958)
  t534 = extract<47:40>(v2958)
  t535 = extract<39:32>(v2958)
  t536 = extract<31:24>(v2958)
  t537 = extract<23:16>(v2958)
  t538 = extract<15:8>(v2958)
  t539 = extract<63:56>(v2973)
  t540 = extract<55:48>(v2973)
  t541 = extract<47:40>(v2973)
  t542 = extract<39:32>(v2973)
  t543 = extract<31:24>(v2973)
  t544 = extract<23:16>(v2973)
  t545 = extract<15:8>(v2973)
  t546 = extract<63:56>(v2986)
  t547 = extract<55:48>(v2986)
  t548 = extract<47:40>(v2986)
  t549 = extract<39:32>(v2986)
  t550 = extract<31:24>(v2986)
  t551 = extract<23:16>(v2986)
  t552 = extract<15:8>(v2986)
  t553 = extract<63:56>(v2971)
  t554 = extract<55:48>(v2971)
  t555 = extract<47:40>(v2971)
  t556 = extract<39:32>(v2971)
  t557 = extract<31:24>(v2971)
  t558 = extract<23:16>(v2971)
  t559 = extract<15:8>(v2971)
  t560 = extract<63:56>(v2831)
  t561 = extract<55:48>(v2831)
  t562 = extract<47:40>(v2831)
  t563 = extract<39:32>(v2831)
  t564 = extract<31:24>(v2831)
  t565 = extract<23:16>(v2831)
  t566 = extract<15:8>(v2831)
  t567 = (v4868 - v4875)
  t568 = (extract<31:0>(v4887) & extract<31:0>(v4815))
  t569 = extract<63:56>(v4890)
  t570 = extract<55:48>(v4890)
  t571 = extract<47:40>(v4890)
  t572 = extract<39:32>(v4890)
  t573 = extract<31:24>(v4889)
  t574 = extract<23:16>(v4889)
  t575 = extract<15:8>(v4889)
  t576 = extract<63:56>(v6032)
  t577 = extract<55:48>(v6032)
  t578 = extract<47:40>(v6032)
  t579 = extract<39:32>(v6032)
  t580 = extract<31:24>(v6032)
  t581 = extract<23:16>(v6032)
  t582 = extract<15:8>(v6032)
  t583 = extract<31:0>(v6051)
  t584 = (v6053 & 0x68aee3d9)
  t585 = (v6056 + v6056)
  t586 = (extract<31:0>(v6107) & 0xe3fb0fe)
  t587 = (v6122 - v6089)
  t588 = (extract<31:0>(v6144) | v6114)
  t589 = (v6089 - v6073)
  t590 = (extract<31:0>(v6098) + zext<?>(v6156))
  t591 = (v6162 - v6146)
  t592 = (v6171 + 0x71fd87f)
  t593 = extract<63:56>(v6294)
  t594 = extract<55:48>(v6294)
  t595 = extract<47:40>(v6294)
  t596 = extract<39:32>(v6294)
  t597 = extract<31:24>(v6294)
  t598 = extract<23:16>(v6294)
  t599 = extract<15:8>(v6294)
  t600 = extract<63:56>(v6708)
  t601 = extract<55:48>(v6708)
  t602 = extract<47:40>(v6708)
  t603 = extract<39:32>(v6708)
  t604 = extract<31:24>(v6708)
  t605 = extract<23:16>(v6708)
  t606 = extract<15:8>(v6708)
  t607 = extract<63:56>(v6945)
  t608 = extract<55:48>(v6945)
  t609 = extract<47:40>(v6945)
  t610 = extract<39:32>(v6945)
  t611 = extract<31:24>(v6945)
  t612 = extract<23:16>(v6945)
  t613 = extract<15:8>(v6945)
  t614 = extract<63:56>(v6460)
  t615 = extract<55:48>(v6460)
  t616 = extract<47:40>(v6460)
  t617 = extract<39:32>(v6460)
  t618 = extract<31:24>(v6460)
  t619 = extract<23:16>(v6460)
  t620 = extract<15:8>(v6460)
  t621 = extract<63:56>(v6969)
  t622 = extract<55:48>(v6969)
  t623 = extract<47:40>(v6969)
  t624 = extract<39:32>(v6969)
  t625 = extract<31:24>(v6969)
  t626 = extract<23:16>(v6969)
  t627 = extract<15:8>(v6969)
  t628 = extract<63:56>(v6993)
  t629 = extract<55:48>(v6993)
  t630 = extract<47:40>(v6993)
  t631 = extract<39:32>(v6993)
  t632 = extract<31:24>(v6993)
  t633 = extract<23:16>(v6993)
  t634 = extract<15:8>(v6993)
  t635 = extract<63:56>(v6786)
  t636 = extract<55:48>(v6786)
  t637 = extract<47:40>(v6786)
  t638 = extract<39:32>(v6786)
  t639 = extract<31:24>(v6786)
  t640 = extract<23:16>(v6786)
  t641 = extract<15:8>(v6786)
  t642 = extract<63:56>(v7223)
  t643 = extract<55:48>(v7223)
  t644 = extract<47:40>(v7223)
  t645 = extract<39:32>(v7223)
  t646 = extract<31:24>(v7223)
  t647 = extract<23:16>(v7223)
  t648 = extract<15:8>(v7223)
  t649 = extract<63:56>(v7515)
  t650 = extract<55:48>(v7515)
  t651 = extract<47:40>(v7515)
  t652 = extract<39:32>(v7515)
  t653 = extract<31:24>(v7515)
  t654 = extract<23:16>(v7515)
  t655 = extract<15:8>(v7515)
  t656 = extract<63:56>(v7950)
  t657 = extract<55:48>(v7950)
  t658 = extract<47:40>(v7950)
  t659 = extract<39:32>(v7950)
  t660 = extract<31:24>(v7950)
  t661 = extract<23:16>(v7950)
  t662 = extract<15:8>(v7950)
  t663 = extract<63:56>(v7969)
  t664 = extract<55:48>(v7969)
  t665 = extract<47:40>(v7969)
  t666 = extract<39:32>(v7969)
  t667 = extract<31:24>(v7969)
  t668 = extract<23:16>(v7969)
  t669 = extract<15:8>(v7969)
  t670 = extract<63:56>(v8020)
  t671 = extract<55:48>(v8020)
  t672 = extract<47:40>(v8020)
  t673 = extract<39:32>(v8020)
  t674 = extract<31:24>(v8020)
  t675 = extract<23:16>(v8020)
  t676 = extract<15:8>(v8020)
  t677 = extract<63:56>(v8039)
  t678 = extract<55:48>(v8039)
  t679 = extract<47:40>(v8039)
  t680 = extract<39:32>(v8039)
  t681 = extract<31:24>(v8039)
  t682 = extract<23:16>(v8039)
  t683 = extract<15:8>(v8039)
  t684 = extract<63:56>(v8060)
  t685 = extract<55:48>(v8060)
  t686 = extract<47:40>(v8060)
  t687 = extract<39:32>(v8060)
  t688 = extract<31:24>(v8060)
  t689 = extract<23:16>(v8060)
  t690 = extract<15:8>(v8060)
  t691 = extract<63:56>(v8110)
  t692 = extract<55:48>(v8110)
  t693 = extract<47:40>(v8110)
  t694 = extract<39:32>(v8110)
  t695 = extract<31:24>(v8110)
  t696 = extract<23:16>(v8110)
  t697 = extract<15:8>(v8110)
  t698 = extract<63:56>(v8123)
  t699 = extract<55:48>(v8123)
  t700 = extract<47:40>(v8123)
  t701 = extract<39:32>(v8123)
  t702 = extract<31:24>(v8123)
  t703 = extract<23:16>(v8123)
  t704 = extract<15:8>(v8123)
  t705 = extract<63:56>(v8136)
  t706 = extract<55:48>(v8136)
  t707 = extract<47:40>(v8136)
  t708 = extract<39:32>(v8136)
  t709 = extract<31:24>(v8136)
  t710 = extract<23:16>(v8136)
  t711 = extract<15:8>(v8136)
  t712 = extract<63:56>(v8162)
  t713 = extract<55:48>(v8162)
  t714 = extract<47:40>(v8162)
  t715 = extract<39:32>(v8162)
  t716 = extract<31:24>(v8162)
  t717 = extract<23:16>(v8162)
  t718 = extract<15:8>(v8162)
  t719 = extract<63:56>(v8175)
  t720 = extract<55:48>(v8175)
  t721 = extract<47:40>(v8175)
  t722 = extract<39:32>(v8175)
  t723 = extract<31:24>(v8175)
  t724 = extract<23:16>(v8175)
  t725 = extract<15:8>(v8175)
  t726 = extract<63:56>(v8188)
  t727 = extract<55:48>(v8188)
  t728 = extract<47:40>(v8188)
  t729 = extract<39:32>(v8188)
  t730 = extract<31:24>(v8188)
  t731 = extract<23:16>(v8188)
  t732 = extract<15:8>(v8188)
  t733 = extract<31:0>(v7565)
  t734 = (v8960 - v8967)
  t735 = (extract<31:0>(v9056) & extract<31:0>(v8907))
  t736 = extract<63:56>(v9059)
  t737 = extract<55:48>(v9059)
  t738 = extract<47:40>(v9059)
  t739 = extract<39:32>(v9059)
  t740 = extract<31:24>(v9058)
  t741 = extract<23:16>(v9058)
  t742 = extract<15:8>(v9058)
  t743 = extract<63:56>(v9081)
  t744 = extract<55:48>(v9081)
  t745 = extract<47:40>(v9081)
  t746 = extract<39:32>(v9081)
  t747 = extract<31:24>(v9081)
  t748 = extract<23:16>(v9081)
  t749 = extract<15:8>(v9081)
  t750 = extract<63:56>(v9108)
  t751 = extract<55:48>(v9108)
  t752 = extract<47:40>(v9108)
  t753 = extract<39:32>(v9108)
  t754 = extract<31:24>(v9108)
  t755 = extract<23:16>(v9108)
  t756 = extract<15:8>(v9108)
  t757 = extract<63:56>(v10115)
  t758 = extract<55:48>(v10115)
  t759 = extract<47:40>(v10115)
  t760 = extract<39:32>(v10115)
  t761 = extract<31:24>(v10115)
  t762 = extract<23:16>(v10115)
  t763 = extract<15:8>(v10115)
  t764 = extract<63:56>(v10421)
  t765 = extract<55:48>(v10421)
  t766 = extract<47:40>(v10421)
  t767 = extract<39:32>(v10421)
  t768 = extract<31:24>(v10421)
  t769 = extract<23:16>(v10421)
  t770 = extract<15:8>(v10421)
  t771 = extract<63:56>(v10303)
  t772 = extract<55:48>(v10303)
  t773 = extract<47:40>(v10303)
  t774 = extract<39:32>(v10303)
  t775 = extract<31:24>(v10303)
  t776 = extract<23:16>(v10303)
  t777 = extract<15:8>(v10303)
  t778 = extract<63:56>(v10554)
  t779 = extract<55:48>(v10554)
  t780 = extract<47:40>(v10554)
  t781 = extract<39:32>(v10554)
  t782 = extract<31:24>(v10554)
  t783 = extract<23:16>(v10554)
  t784 = extract<15:8>(v10554)
  t785 = extract<63:56>(v10589)
  t786 = extract<55:48>(v10589)
  t787 = extract<47:40>(v10589)
  t788 = extract<39:32>(v10589)
  t789 = extract<31:24>(v10589)
  t790 = extract<23:16>(v10589)
  t791 = extract<15:8>(v10589)
  t792 = extract<63:56>(v10651)
  t793 = extract<55:48>(v10651)
  t794 = extract<47:40>(v10651)
  t795 = extract<39:32>(v10651)
  t796 = extract<31:24>(v10651)
  t797 = extract<23:16>(v10651)
  t798 = extract<15:8>(v10651)
  t799 = extract<63:56>(v10686)
  t800 = extract<55:48>(v10686)
  t801 = extract<47:40>(v10686)
  t802 = extract<39:32>(v10686)
  t803 = extract<31:24>(v10686)
  t804 = extract<23:16>(v10686)
  t805 = extract<15:8>(v10686)
  t806 = extract<63:56>(v10730)
  t807 = extract<55:48>(v10730)
  t808 = extract<47:40>(v10730)
  t809 = extract<39:32>(v10730)
  t810 = extract<31:24>(v10730)
  t811 = extract<23:16>(v10730)
  t812 = extract<15:8>(v10730)
  t813 = extract<63:56>(v10763)
  t814 = extract<55:48>(v10763)
  t815 = extract<47:40>(v10763)
  t816 = extract<39:32>(v10763)
  t817 = extract<31:24>(v10763)
  t818 = extract<23:16>(v10763)
  t819 = extract<15:8>(v10763)
  t820 = extract<63:56>(v10885)
  t821 = extract<55:48>(v10885)
  t822 = extract<47:40>(v10885)
  t823 = extract<39:32>(v10885)
  t824 = extract<31:24>(v10885)
  t825 = extract<23:16>(v10885)
  t826 = extract<15:8>(v10885)
  t827 = extract<63:56>(v11018)
  t828 = extract<55:48>(v11018)
  t829 = extract<47:40>(v11018)
  t830 = extract<39:32>(v11018)
  t831 = extract<31:24>(v11018)
  t832 = extract<23:16>(v11018)
  t833 = extract<15:8>(v11018)
  t834 = extract<63:56>(v11171)
  t835 = extract<55:48>(v11171)
  t836 = extract<47:40>(v11171)
  t837 = extract<39:32>(v11171)
  t838 = extract<31:24>(v11171)
  t839 = extract<23:16>(v11171)
  t840 = extract<15:8>(v11171)
  t841 = extract<63:56>(v11308)
  t842 = extract<55:48>(v11308)
  t843 = extract<47:40>(v11308)
  t844 = extract<39:32>(v11308)
  t845 = extract<31:24>(v11308)
  t846 = extract<23:16>(v11308)
  t847 = extract<15:8>(v11308)
  t848 = extract<63:56>(v11320)
  t849 = extract<55:48>(v11320)
  t850 = extract<47:40>(v11320)
  t851 = extract<39:32>(v11320)
  t852 = extract<31:24>(v11320)
  t853 = extract<23:16>(v11320)
  t854 = extract<15:8>(v11320)
  t855 = extract<63:56>(v11328)
  t856 = extract<55:48>(v11328)
  t857 = extract<47:40>(v11328)
  t858 = extract<39:32>(v11328)
  t859 = extract<31:24>(v11328)
  t860 = extract<23:16>(v11328)
  t861 = extract<15:8>(v11328)
  t862 = extract<63:56>(v11358)
  t863 = extract<55:48>(v11358)
  t864 = extract<47:40>(v11358)
  t865 = extract<39:32>(v11358)
  t866 = extract<31:24>(v11358)
  t867 = extract<23:16>(v11358)
  t868 = extract<15:8>(v11358)
  t869 = extract<63:56>(v11342)
  t870 = extract<55:48>(v11342)
  t871 = extract<47:40>(v11342)
  t872 = extract<39:32>(v11342)
  t873 = extract<31:24>(v11342)
  t874 = extract<23:16>(v11342)
  t875 = extract<15:8>(v11342)
  t876 = extract<63:56>(v11344)
  t877 = extract<55:48>(v11344)
  t878 = extract<47:40>(v11344)
  t879 = extract<39:32>(v11344)
  t880 = extract<31:24>(v11344)
  t881 = extract<23:16>(v11344)
  t882 = extract<15:8>(v11344)
  t883 = extract<63:56>(v11350)
  t884 = extract<55:48>(v11350)
  t885 = extract<47:40>(v11350)
  t886 = extract<39:32>(v11350)
  t887 = extract<31:24>(v11350)
  t888 = extract<23:16>(v11350)
  t889 = extract<15:8>(v11350)
  t890 = extract<63:56>(v11781)
  t891 = extract<55:48>(v11781)
  t892 = extract<47:40>(v11781)
  t893 = extract<39:32>(v11781)
  t894 = extract<31:24>(v11781)
  t895 = extract<23:16>(v11781)
  t896 = extract<15:8>(v11781)
  t897 = extract<63:56>(v11360)
  t898 = extract<55:48>(v11360)
  t899 = extract<47:40>(v11360)
  t900 = extract<39:32>(v11360)
  t901 = extract<31:24>(v11360)
  t902 = extract<23:16>(v11360)
  t903 = extract<15:8>(v11360)
  t904 = extract<63:56>(v13584)
  t905 = extract<55:48>(v13584)
  t906 = extract<47:40>(v13584)
  t907 = extract<39:32>(v13584)
  t908 = extract<31:24>(v13584)
  t909 = extract<23:16>(v13584)
  t910 = extract<15:8>(v13584)
  t911 = extract<63:56>(v13651)
  t912 = extract<55:48>(v13651)
  t913 = extract<47:40>(v13651)
  t914 = extract<39:32>(v13651)
  t915 = extract<31:24>(v13651)
  t916 = extract<23:16>(v13651)
  t917 = extract<15:8>(v13651)
  t918 = (v13910 - v13917)
  t919 = extract<63:56>(v14002)
  t920 = extract<55:48>(v14002)
  t921 = extract<47:40>(v14002)
  t922 = extract<39:32>(v14002)
  t923 = extract<31:24>(v14002)
  t924 = extract<23:16>(v14002)
  t925 = extract<15:8>(v14002)
  t926 = extract<63:56>(v14418)
  t927 = extract<55:48>(v14418)
  t928 = extract<47:40>(v14418)
  t929 = extract<39:32>(v14418)
  t930 = extract<31:24>(v14418)
  t931 = extract<23:16>(v14418)
  t932 = extract<15:8>(v14418)
  t933 = extract<63:56>(v14459)
  t934 = extract<55:48>(v14459)
  t935 = extract<47:40>(v14459)
  t936 = extract<39:32>(v14459)
  t937 = extract<31:24>(v14459)
  t938 = extract<23:16>(v14459)
  t939 = extract<15:8>(v14459)
  t940 = extract<63:56>(v14472)
  t941 = extract<55:48>(v14472)
  t942 = extract<47:40>(v14472)
  t943 = extract<39:32>(v14472)
  t944 = extract<31:24>(v14472)
  t945 = extract<23:16>(v14472)
  t946 = extract<15:8>(v14472)
  t947 = extract<63:56>(v14485)
  t948 = extract<55:48>(v14485)
  t949 = extract<47:40>(v14485)
  t950 = extract<39:32>(v14485)
  t951 = extract<31:24>(v14485)
  t952 = extract<23:16>(v14485)
  t953 = extract<15:8>(v14485)
  t954 = extract<63:56>(v14592)
  t955 = extract<55:48>(v14592)
  t956 = extract<47:40>(v14592)
  t957 = extract<39:32>(v14592)
  t958 = extract<31:24>(v14592)
  t959 = extract<23:16>(v14592)
  t960 = extract<15:8>(v14592)
  t961 = (extract<31:0>(v15027) & 0x658efd)
  t962 = (v15009 - v15002)
  t963 = (extract<31:0>(v15018) + zext<?>(v15044))
  t964 = (v15009 - v15059)
  t965 = (v15050 - (v15034 + zext<?>(v15068)))
  t966 = (v15074 + 0x832c77e)
  t967 = extract<63:56>(v15233)
  t968 = extract<55:48>(v15233)
  t969 = extract<47:40>(v15233)
  t970 = extract<39:32>(v15233)
  t971 = extract<31:24>(v15233)
  t972 = extract<23:16>(v15233)
  t973 = extract<15:8>(v15233)
  t974 = extract<63:56>(v15404)
  t975 = extract<55:48>(v15404)
  t976 = extract<47:40>(v15404)
  t977 = extract<39:32>(v15404)
  t978 = extract<31:24>(v15404)
  t979 = extract<23:16>(v15404)
  t980 = extract<15:8>(v15404)
  t981 = extract<31:0>(v15536)
  t982 = (extract<31:0>(v15536) + zext<?>(v15555))
  t983 = (v15561 - (v15545 + zext<?>(v15579)))
  t984 = extract<63:56>(v15706)
  t985 = extract<55:48>(v15706)
  t986 = extract<47:40>(v15706)
  t987 = extract<39:32>(v15706)
  t988 = extract<31:24>(v15706)
  t989 = extract<23:16>(v15706)
  t990 = extract<15:8>(v15706)
  t991 = extract<63:56>(v15986)
  t992 = extract<55:48>(v15986)
  t993 = extract<47:40>(v15986)
  t994 = extract<39:32>(v15986)
  t995 = extract<31:24>(v15986)
  t996 = extract<23:16>(v15986)
  t997 = extract<15:8>(v15986)
  t998 = extract<63:56>(v16225)
  t999 = extract<55:48>(v16225)
  t1000 = extract<47:40>(v16225)
  t1001 = extract<39:32>(v16225)
  t1002 = extract<31:24>(v16225)
  t1003 = extract<23:16>(v16225)
  t1004 = extract<15:8>(v16225)
  t1005 = extract<63:56>(v16600)
  t1006 = extract<55:48>(v16600)
  t1007 = extract<47:40>(v16600)
  t1008 = extract<39:32>(v16600)
  t1009 = extract<31:24>(v16600)
  t1010 = extract<23:16>(v16600)
  t1011 = extract<15:8>(v16600)
  t1012 = extract<63:56>(v16626)
  t1013 = extract<55:48>(v16626)
  t1014 = extract<47:40>(v16626)
  t1015 = extract<39:32>(v16626)
  t1016 = extract<31:24>(v16626)
  t1017 = extract<23:16>(v16626)
  t1018 = extract<15:8>(v16626)
  t1019 = extract<63:56>(v16652)
  t1020 = extract<55:48>(v16652)
  t1021 = extract<47:40>(v16652)
  t1022 = extract<39:32>(v16652)
  t1023 = extract<31:24>(v16652)
  t1024 = extract<23:16>(v16652)
  t1025 = extract<15:8>(v16652)
  t1026 = extract<63:56>(v16755)
  t1027 = extract<55:48>(v16755)
  t1028 = extract<47:40>(v16755)
  t1029 = extract<39:32>(v16755)
  t1030 = extract<31:24>(v16755)
  t1031 = extract<23:16>(v16755)
  t1032 = extract<15:8>(v16755)
  t1033 = extract<63:56>(v16786)
  t1034 = extract<55:48>(v16786)
  t1035 = extract<47:40>(v16786)
  t1036 = extract<39:32>(v16786)
  t1037 = extract<31:24>(v16786)
  t1038 = extract<23:16>(v16786)
  t1039 = extract<15:8>(v16786)
  t1040 = extract<63:56>(v16978)
  t1041 = extract<55:48>(v16978)
  t1042 = extract<47:40>(v16978)
  t1043 = extract<39:32>(v16978)
  t1044 = extract<31:24>(v16978)
  t1045 = extract<23:16>(v16978)
  t1046 = extract<15:8>(v16978)
  t1047 = extract<63:56>(v17216)
  t1048 = extract<55:48>(v17216)
  t1049 = extract<47:40>(v17216)
  t1050 = extract<39:32>(v17216)
  t1051 = extract<31:24>(v17216)
  t1052 = extract<23:16>(v17216)
  t1053 = extract<15:8>(v17216)
  t1054 = extract<63:56>(v17224)
  t1055 = extract<55:48>(v17224)
  t1056 = extract<47:40>(v17224)
  t1057 = extract<39:32>(v17224)
  t1058 = extract<31:24>(v17224)
  t1059 = extract<23:16>(v17224)
  t1060 = extract<15:8>(v17224)
  t1061 = extract<63:56>(v17256)
  t1062 = extract<55:48>(v17256)
  t1063 = extract<47:40>(v17256)
  t1064 = extract<39:32>(v17256)
  t1065 = extract<31:24>(v17256)
  t1066 = extract<23:16>(v17256)
  t1067 = extract<15:8>(v17256)
  t1068 = extract<63:56>(v17254)
  t1069 = extract<55:48>(v17254)
  t1070 = extract<47:40>(v17254)
  t1071 = extract<39:32>(v17254)
  t1072 = extract<31:24>(v17254)
  t1073 = extract<23:16>(v17254)
  t1074 = extract<15:8>(v17254)
  t1075 = extract<7:0>(v17402)
  t1076 = (0x2 * extract<7:0>(v17402))
  t1077 = (0x3 * extract<7:0>(v17402))
  t1078 = (0x4 * extract<7:0>(v17402))
  t1079 = (0x5 * extract<7:0>(v17402))
  t1080 = (0x6 * extract<7:0>(v17402))
  t1081 = (0x7 * extract<7:0>(v17402))
  t1082 = (0x8 * extract<7:0>(v17402))
  t1083 = (0x9 * extract<7:0>(v17402))
  t1084 = (0xa * extract<7:0>(v17402))
  t1085 = (0xb * extract<7:0>(v17402))
  t1086 = (0xc * extract<7:0>(v17402))
  t1087 = (0xd * extract<7:0>(v17402))
  t1088 = (0xe * extract<7:0>(v17402))
  t1089 = (0xf * extract<7:0>(v17402))
  t1090 = (0x10 * extract<7:0>(v17402))
  t1091 = (0x11 * extract<7:0>(v17402))
  t1092 = (0x12 * extract<7:0>(v17402))
  t1093 = (0x13 * extract<7:0>(v17402))
  t1094 = (0x14 * extract<7:0>(v17402))
  t1095 = (0x15 * extract<7:0>(v17402))
  t1096 = (0x16 * extract<7:0>(v17402))
  t1097 = (0x17 * extract<7:0>(v17402))
  t1098 = (0x18 * extract<7:0>(v17402))
  t1099 = (0x19 * extract<7:0>(v17402))
  t1100 = (0x1a * extract<7:0>(v17402))
  t1101 = (0x1b * extract<7:0>(v17402))
  t1102 = (0x1c * extract<7:0>(v17402))
  t1103 = (0x1d * extract<7:0>(v17402))
  t1104 = (0x1e * extract<7:0>(v17402))
  t1105 = (0x1f * extract<7:0>(v17402))
  t1106 = (0x20 * extract<7:0>(v17402))
  t1107 = (0x21 * extract<7:0>(v17402))
  t1108 = (0x22 * extract<7:0>(v17402))
  t1109 = (0x23 * extract<7:0>(v17402))
  t1110 = (0x24 * extract<7:0>(v17402))
  t1111 = (0x25 * extract<7:0>(v17402))
  t1112 = (0x26 * extract<7:0>(v17402))
  t1113 = (0x27 * extract<7:0>(v17402))
  t1114 = (0x28 * extract<7:0>(v17402))
  t1115 = (0x29 * extract<7:0>(v17402))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14283921e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14276b0ce: mov rbp, rsp
    rbp = v2770;

    // 0x14276b0d8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14276b0e3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14276b0f5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14276b0fa: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14276b102: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14276b12b: mov rcx, r8
    rcx = v2863;

    // 0x14276b135: mov rdx, r11
    rdx = v2867;

    // 0x14276b13b: mov rax, rdx
    rax = v2871;

    // 0x14276b14e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14276b15a: imul r8, rcx
    r8 = v2891;

    // 0x14276b164: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14276b170: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14276b17c: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x14276b18b: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14276b193: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x14276b1a2: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x14276b1c9: mov r8, rdx
    r8 = v2871;

    // 0x14276b1dc: imul r9, rcx
    r9 = v3033;

    // 0x14276b201: mov rdi, rdx
    rdi = v2871;

    // 0x14276b214: imul r8, rcx
    r8 = v3095;

    // 0x14276b239: mov rdi, rdx
    rdi = v2871;

    // 0x14276b23c: mov r9, rdx
    r9 = v2871;

    // 0x14276b24f: imul r8, rcx
    r8 = v3159;

    // 0x14276b263: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2818;

    // 0x14276b278: mov rsi, r9
    rsi = v3147;

    // 0x14276b28b: imul rdi, rcx
    rdi = v3223;

    // 0x14276b2b0: mov rsi, r9
    rsi = v3147;

    // 0x14276b2c3: imul rdi, rcx
    rdi = v3285;

    // 0x14276b2e8: mov rsi, r9
    rsi = v3147;

    // 0x14276b2ff: imul rdi, rcx
    rdi = v3358;

    // 0x14276b331: mov rax, rsi
    rax = v3410;

    // 0x14276b34c: mov r8, rsi
    r8 = v3452;

    // 0x14276b36d: imul rdx, rcx
    rdx = v3481;

    // 0x14276b389: mov rax, qword ptr [rbp - 0x58]
    rax = v2932;

    // 0x14276b390: mov rsi, r11
    rsi = v3520;

    // 0x14276b3a3: imul rdi, rcx
    rdi = v3540;

    // 0x14276b3df: imul rsi, rcx
    rsi = v3611;

    // 0x14276b401: mov rdi, rax
    rdi = v3641;

    // 0x14276b404: mov r11, rax
    r11 = v3641;

    // 0x14276b40e: mov rcx, rdi
    rcx = v3656;

    // 0x14276b415: mov r14, rdi
    r14 = v3656;

    // 0x14276b430: mov rdi, rax
    rdi = v3641;

    // 0x14276b43a: mov rcx, rdi
    rcx = v3707;

    // 0x14276b441: mov r10, rdi
    r10 = v3707;

    // 0x14276b459: mov rdx, r9
    rdx = v3747;

    // 0x14276b491: mov rbx, r11
    rbx = v3647;

    // 0x14276b49b: mov rcx, rbx
    rcx = v3827;

    // 0x14276b4a2: mov r15, rbx
    r15 = v3827;

    // 0x14276b4e1: mov r10, r11
    r10 = v3647;

    // 0x14276b4eb: mov rcx, r10
    rcx = v3930;

    // 0x14276b4f2: mov r15, r10
    r15 = v3930;

    // 0x14276b529: mov r8, rdx
    r8 = v3761;

    // 0x14276b530: mov rax, rcx
    rax = v4011;

    // 0x14276b537: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3147;

    // 0x14276b53b: sub rdi, r8
    rdi = v4037;

    // 0x14276b55c: mov r10, qword ptr [rbp - 0x58]
    r10 = v2932;

    // 0x14276b58e: mov rdx, qword ptr [rbp - 8]
    rdx = v2986;

    // 0x14276b592: mov r15, rdx
    r15 = v4145;

    // 0x14276b595: sub r15, r9
    r15 = t1;

    // 0x14276b5a6: mov r13, rax
    r13 = v4157;

    // 0x14276b5a9: xor r13, r10
    r13 = v4159;

    // 0x14276b5b0: mov rcx, r13
    rcx = v4170;

    // 0x14276b5b7: mov rbx, r13
    rbx = v4170;

    // 0x14276b5c1: lea rcx, [rsi + r9]
    rcx = v3747;

    // 0x14276b5c9: sub r9, rdx
    r9 = t2;

    // 0x14276b5dd: mov r13, rax
    r13 = v4157;

    // 0x14276b5e0: mov rdx, rax
    rdx = v4157;

    // 0x14276b5e3: xor r13, r10
    r13 = v4231;

    // 0x14276b5ea: mov rcx, r13
    rcx = v4244;

    // 0x14276b5f1: mov rax, r13
    rax = v4244;

    // 0x14276b605: mov r10, rax
    r10 = v4280;

    // 0x14276b619: mov r12, rdx
    r12 = v4235;

    // 0x14276b620: xor r12, rax
    r12 = v4293;

    // 0x14276b627: mov rcx, r12
    rcx = v4326;

    // 0x14276b62e: mov r13, r12
    r13 = v4326;

    // 0x14276b660: mov r11, qword ptr [rbp - 0x90]
    r11 = v2865;

    // 0x14276b667: imul rdi, r11
    rdi = v4047;

    // 0x14276b66b: add r8, qword ptr [rbp - 0x80]
    r8 = v2833;

    // 0x14276b671: or rbx, rcx
    rbx = v4357;

    // 0x14276b681: xor rdx, rbx
    rdx = v4432;

    // 0x14276b688: mov rcx, rdx
    rcx = v4441;

    // 0x14276b68f: mov r13, rdx
    r13 = v4441;

    // 0x14276b696: shr r13, cl
    r13 = v4456;

    // 0x14276b6be: imul r9, rcx
    r9 = v4212;

    // 0x14276b6cc: mov r10, qword ptr [rbp - 0x68]
    r10 = v2805;

    // 0x14276b6d0: mov r12, r10
    r12 = v4526;

    // 0x14276b6d3: xor r12, rax
    r12 = t3;

    // 0x14276b6d6: imul r12, rax
    r12 = t4;

    // 0x14276b6da: mov rcx, r12
    rcx = v4537;

    // 0x14276b6dd: shr rcx, 0x3c
    rcx = t5;

    // 0x14276b6e1: mov rbx, r12
    rbx = v4537;

    // 0x14276b6e4: shr rbx, 0x20
    rbx = t6;

    // 0x14276b6e8: shr rbx, cl
    rbx = t7;

    // 0x14276b6eb: add r9, r15
    r9 = t8;

    // 0x14276b6ee: sub r9, rsi
    r9 = v4566;

    // 0x14276b6f1: xor rbx, r12
    rbx = t9;

    // 0x14276b6f4: imul rbx, rax
    rbx = t10;

    // 0x14276b702: mov r15, r10
    r15 = v4526;

    // 0x14276b705: xor r15, rsi
    r15 = t11;

    // 0x14276b708: imul r15, rsi
    r15 = t12;

    // 0x14276b70c: mov rcx, r15
    rcx = v4604;

    // 0x14276b70f: shr rcx, 0x3c
    rcx = t13;

    // 0x14276b713: mov rax, r15
    rax = v4604;

    // 0x14276b716: shr rax, 0x20
    rax = t14;

    // 0x14276b71a: shr rax, cl
    rax = t15;

    // 0x14276b71d: xor rax, r15
    rax = t16;

    // 0x14276b720: imul rax, rsi
    rax = t17;

    // 0x14276b724: xor rbx, rax
    rbx = t18;

    // 0x14276b731: mov rdx, r10
    rdx = v4526;

    // 0x14276b734: mov r13, r10
    r13 = v4526;

    // 0x14276b737: xor r13, r12
    r13 = t19;

    // 0x14276b73a: imul r13, r12
    r13 = t20;

    // 0x14276b73e: mov rcx, r13
    rcx = v4664;

    // 0x14276b741: shr rcx, 0x3c
    rcx = t21;

    // 0x14276b745: mov r15, r13
    r15 = v4664;

    // 0x14276b748: shr r15, 0x20
    r15 = t22;

    // 0x14276b74c: shr r15, cl
    r15 = t23;

    // 0x14276b759: add r10, rbx
    r10 = t24;

    // 0x14276b75c: xor r15, r13
    r15 = t25;

    // 0x14276b75f: imul r15, r12
    r15 = t26;

    // 0x14276b763: xor r15, rax
    r15 = t27;

    // 0x14276b770: mov r12, rdx
    r12 = v4653;

    // 0x14276b773: xor r12, rbx
    r12 = t28;

    // 0x14276b776: imul r12, rbx
    r12 = t29;

    // 0x14276b77a: mov rcx, r12
    rcx = v4732;

    // 0x14276b77d: shr rcx, 0x3c
    rcx = t30;

    // 0x14276b781: mov r13, r12
    r13 = v4732;

    // 0x14276b784: shr r13, 0x20
    r13 = t31;

    // 0x14276b788: shr r13, cl
    r13 = t32;

    // 0x14276b795: xor rcx, r15
    rcx = t33;

    // 0x14276b798: xor r13, r12
    r13 = t34;

    // 0x14276b79b: imul r13, rbx
    r13 = t35;

    // 0x14276b79f: xor r13, rax
    r13 = t36;

    // 0x14276b7ac: xor r15, r13
    r15 = t37;

    // 0x14276b7af: imul r9, r11
    r9 = v4574;

    // 0x14276b7b5: or r15, rcx
    r15 = t38;

    // 0x14276b7b8: sete bl
    rbx = t39;

    // 0x14276b7c5: mov r12, rdx
    r12 = v4653;

    // 0x14276b7c8: xor r12, r15
    r12 = t40;

    // 0x14276b7cb: imul r12, r15
    r12 = t41;

    // 0x14276b7cf: mov rcx, r12
    rcx = v4828;

    // 0x14276b7d2: shr rcx, 0x3c
    rcx = t42;

    // 0x14276b7d6: mov r13, r12
    r13 = v4828;

    // 0x14276b7d9: shr r13, 0x20
    r13 = t43;

    // 0x14276b7dd: shr r13, cl
    r13 = t44;

    // 0x14276b7e0: xor r13, r12
    r13 = t45;

    // 0x14276b7e3: imul r13, r15
    r13 = t46;

    // 0x14276b7e7: xor r13, rax
    r13 = t47;

    // 0x14276b7fc: sete al
    rax = t48;

    // 0x14276b7ff: and eax, ebx
    rax = t49;

    // 0x14276b801: mov rdx, rax
    rdx = v4890;

    // 0x14276b812: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3647;

    // 0x14276b81d: mov rcx, rbx
    rcx = v4921;

    // 0x14276b824: mov rsi, rbx
    rsi = v4921;

    // 0x14276b83f: imul r10, rdx
    r10 = t50;

    // 0x14276b843: mov rcx, rsi
    rcx = v4961;

    // 0x14276b846: sub rcx, r10
    rcx = t51;

    // 0x14276b853: add rsi, rcx
    rsi = t52;

    // 0x14276b865: mov r15, qword ptr [rbp - 0x48]
    r15 = v2945;

    // 0x14276b869: mov r12, r15
    r12 = v5009;

    // 0x14276b86c: xor r12, rdx
    r12 = v5007;

    // 0x14276b873: mov rcx, r12
    rcx = v5020;

    // 0x14276b87a: mov rbx, r12
    rbx = v5020;

    // 0x14276b884: add rsi, r10
    rsi = v4979;

    // 0x14276b898: mov r12, r15
    r12 = v5009;

    // 0x14276b89b: xor r12, rax
    r12 = v5068;

    // 0x14276b8a2: mov rcx, r12
    rcx = v5079;

    // 0x14276b8a9: mov rdx, r12
    rdx = v5079;

    // 0x14276b8d4: mov rbx, r15
    rbx = v5009;

    // 0x14276b8d7: xor rbx, rax
    rbx = v5135;

    // 0x14276b8de: mov rcx, rbx
    rcx = v5146;

    // 0x14276b8e5: mov r12, rbx
    r12 = v5146;

    // 0x14276b906: mov rax, qword ptr [rbp - 0x78]
    rax = v2835;

    // 0x14276b91b: sub r10, rsi
    r10 = t53;

    // 0x14276b91e: imul r10, rax
    r10 = v5224;

    // 0x14276b932: mov rax, r15
    rax = v5009;

    // 0x14276b935: xor rax, r12
    rax = v5245;

    // 0x14276b93c: mov rcx, rax
    rcx = v5256;

    // 0x14276b943: mov r13, rax
    r13 = v5256;

    // 0x14276b94d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4087;

    // 0x14276b963: mov r14, r11
    r14 = v4402;

    // 0x14276b978: mov rax, qword ptr [rbp - 0x20]
    rax = v4199;

    // 0x14276b983: mov r9, rcx
    r9 = v5346;

    // 0x14276b990: mov rdi, r15
    rdi = v5009;

    // 0x14276b993: xor rdi, rax
    rdi = v5350;

    // 0x14276b99a: mov rcx, rdi
    rcx = v5361;

    // 0x14276b9a1: mov r8, rdi
    r8 = v5361;

    // 0x14276b9b1: mov r12, r9
    r12 = v5392;

    // 0x14276b9be: sub r8, rsi
    r8 = t54;

    // 0x14276b9c1: sub r8, r10
    r8 = t55;

    // 0x14276b9ce: add rdx, r8
    rdx = t56;

    // 0x14276b9db: mov r11, r13
    r11 = v5344;

    // 0x14276b9de: xor r11, rdi
    r11 = v5445;

    // 0x14276b9e5: mov rcx, r11
    rcx = v5456;

    // 0x14276b9ec: mov r9, r11
    r9 = v5456;

    // 0x14276ba00: mov rbx, r13
    rbx = v5344;

    // 0x14276ba03: xor rbx, rax
    rbx = v5485;

    // 0x14276ba0a: mov rcx, rbx
    rcx = v5496;

    // 0x14276ba11: mov r8, rbx
    r8 = v5496;

    // 0x14276ba43: mov r9, r13
    r9 = v5344;

    // 0x14276ba46: xor r9, rdi
    r9 = v5563;

    // 0x14276ba4d: mov rcx, r9
    rcx = v5574;

    // 0x14276ba54: mov r11, r9
    r11 = v5574;

    // 0x14276ba79: or rcx, rax
    rcx = v5556;

    // 0x14276ba89: mov rdi, r13
    rdi = v5344;

    // 0x14276ba8c: xor rdi, rax
    rdi = v5643;

    // 0x14276ba93: mov rcx, rdi
    rcx = v5654;

    // 0x14276ba9a: mov r9, rdi
    r9 = v5654;

    // 0x14276bac3: mov r9, rcx
    r9 = v5725;

    // 0x14276bad0: mov rdi, r13
    rdi = v5344;

    // 0x14276bad3: xor rdi, rax
    rdi = v5729;

    // 0x14276bada: mov rcx, rdi
    rcx = v5740;

    // 0x14276bae1: mov r11, rdi
    r11 = v5740;

    // 0x14276baf1: mov rbx, r9
    rbx = v5771;

    // 0x14276bb02: mov rax, r11
    rax = v5791;

    // 0x14276bb05: sub rax, rsi
    rax = t57;

    // 0x14276bb08: sub rax, r10
    rax = t58;

    // 0x14276bb0b: sub rax, rdx
    rax = v5819;

    // 0x14276bb18: mov r8, qword ptr [rbp - 0x30]
    r8 = v4235;

    // 0x14276bb1c: xor r8, rdi
    r8 = v5835;

    // 0x14276bb23: mov rcx, r8
    rcx = v5846;

    // 0x14276bb2a: mov r15, r8
    r15 = v5846;

    // 0x14276bb2d: mov r9, r8
    r9 = v5846;

    // 0x14276bb41: add rcx, rax
    rcx = t59;

    // 0x14276bb44: mov r8, qword ptr [rbp - 8]
    r8 = v4502;

    // 0x14276bb56: imul rcx, rbx
    rcx = v5879;

    // 0x14276bb5a: mov r11, rbx
    r11 = v5778;

    // 0x14276bb61: mov rax, r15
    rax = v5907;

    // 0x14276bb64: sub rax, rsi
    rax = t60;

    // 0x14276bb67: sub rax, r10
    rax = t61;

    // 0x14276bb6a: sub rax, rdx
    rax = v5941;

    // 0x14276bb6d: sub rax, rcx
    rax = t62;

    // 0x14276bb7a: add rdi, rax
    rdi = t63;

    // 0x14276bb7d: add rsi, qword ptr [rbp - 0x88]
    rsi = t64;

    // 0x14276bb84: add rsi, r10
    rsi = t65;

    // 0x14276bb87: add rsi, rdx
    rsi = v5983;

    // 0x14276bb8a: add rsi, rcx
    rsi = t66;

    // 0x14276bb97: add rax, rsi
    rax = t67;

    // 0x14276bb9a: imul rdi, r8
    rdi = v5967;

    // 0x14276bba2: add rax, rdi
    rax = t68;

    // 0x14276bba9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2805;

    // 0x14276bbad: mov ecx, ebx
    rcx = t69;

    // 0x14276bbaf: and ecx, 0x68aee3d9
    rcx = t70;

    // 0x14276bbb5: add ecx, ecx
    rcx = t71;

    // 0x14276bbbc: lea rax, [rbx + rdx]
    rax = t72;

    // 0x14276bbc0: mov rsi, rax
    rsi = v6075;

    // 0x14276bbc3: sub rax, rcx
    rax = t73;

    // 0x14276bbd0: and rsi, rdi
    rsi = t74;

    // 0x14276bbd3: mov r14, rbx
    r14 = v6051;

    // 0x14276bbd6: shr r14, 0x24
    r14 = t75;

    // 0x14276bbda: mov rcx, rbx
    rcx = v6051;

    // 0x14276bbdd: shr rcx, 0x23
    rcx = t76;

    // 0x14276bbe1: and ecx, 0xe3fb0fe
    rcx = t77;

    // 0x14276bbe7: and rax, rdi
    rax = t78;

    // 0x14276bbef: seta dil
    rdi = t79;

    // 0x14276bbf3: or edi, ecx
    rdi = t80;

    // 0x14276bbf8: adc r14d, 0
    r14 = t81;

    // 0x14276bbfc: sub r14d, edi
    r14 = t82;

    // 0x14276bbff: add r14d, 0x71fd87f
    r14 = t83;

    // 0x14276bc06: shl r14, 0x24
    r14 = t84;

    // 0x14276bc0a: or r14, rax
    r14 = t85;

    // 0x14276bc17: imul rax, rbx
    rax = t86;

    // 0x14276bc25: imul rcx, rbx
    rcx = t87;

    // 0x14276bc2c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2899;

    // 0x14276bc30: sub rdx, rbx
    rdx = t88;

    // 0x14276bc33: mov r8, qword ptr [rbp - 0x18]
    r8 = v4890;

    // 0x14276bc37: mov rsi, r8
    rsi = v6232;

    // 0x14276bc3a: mov r10, qword ptr [rbp - 0x60]
    r10 = v5204;

    // 0x14276bc3e: or rsi, r10
    rsi = t89;

    // 0x14276bc48: or rsi, r12
    rsi = v6238;

    // 0x14276bc4b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4011;

    // 0x14276bc4f: or rsi, rdi
    rsi = v6256;

    // 0x14276bc52: or rsi, r11
    rsi = t90;

    // 0x14276bc59: imul rdx, rsi
    rdx = t91;

    // 0x14276bc5d: add rdx, rbx
    rdx = t92;

    // 0x14276bc64: sub rbx, r14
    rbx = t93;

    // 0x14276bc67: mov rdx, rbx
    rdx = v6313;

    // 0x14276bc6a: imul rdx, r8
    rdx = t94;

    // 0x14276bc6e: add r14, rdx
    r14 = t95;

    // 0x14276bc71: sub rax, r14
    rax = t96;

    // 0x14276bc78: sub rcx, r14
    rcx = t97;

    // 0x14276bc7b: add r14, rax
    r14 = v6327;

    // 0x14276bc7e: sub rcx, rax
    rcx = v6347;

    // 0x14276bc81: add rax, rdx
    rax = v6323;

    // 0x14276bc84: sub rbx, rax
    rbx = t98;

    // 0x14276bc87: imul rcx, r10
    rcx = v6363;

    // 0x14276bc8b: add r14, rcx
    r14 = t99;

    // 0x14276bc8e: sub rbx, rcx
    rbx = t100;

    // 0x14276bc91: or r11, r12
    r11 = v6215;

    // 0x14276bc94: imul rbx, r11
    rbx = v6399;

    // 0x14276bca2: mov r8, qword ptr [rbp - 0x70]
    r8 = v3647;

    // 0x14276bca6: mov rdx, r8
    rdx = v6420;

    // 0x14276bcb0: mov rcx, rdx
    rcx = v6431;

    // 0x14276bcb7: mov rdi, rdx
    rdi = v6431;

    // 0x14276bcc1: add rbx, r14
    rbx = t101;

    // 0x14276bcd5: mov rcx, r8
    rcx = v6477;

    // 0x14276bcdc: mov rax, r8
    rax = v6477;

    // 0x14276bd11: mov r8, qword ptr [rbp - 0x80]
    r8 = v2833;

    // 0x14276bd15: mov rax, r8
    rax = v6554;

    // 0x14276bd2c: mov rdi, r8
    rdi = v6554;

    // 0x14276bd2f: mov r9, r8
    r9 = v6554;

    // 0x14276bd46: mov rax, qword ptr [rbp - 0xb8]
    rax = v3890;

    // 0x14276bd4d: or rax, r10
    rax = v6624;

    // 0x14276bd57: or rax, qword ptr [rbp - 0xc0]
    rax = v6633;

    // 0x14276bd5e: or rax, r11
    rax = v6640;

    // 0x14276bd80: imul r8, rax
    r8 = v6666;

    // 0x14276bd87: mov rax, qword ptr [rbp - 0x10]
    rax = v3410;

    // 0x14276bd8e: add rax, qword ptr [rbp - 0x48]
    rax = v6688;

    // 0x14276bd92: imul rax, rsi
    rax = t102;

    // 0x14276bd96: add rax, qword ptr [rbp - 0xc8]
    rax = t103;

    // 0x14276bdaf: mov rax, qword ptr [rbp - 0xd0]
    rax = v2958;

    // 0x14276bdb6: sub rax, r9
    rax = t104;

    // 0x14276bdb9: sub rax, rdx
    rax = t105;

    // 0x14276bdc6: add rdi, rax
    rdi = t106;

    // 0x14276bdc9: imul rdi, rsi
    rdi = t107;

    // 0x14276bddd: add rcx, rdi
    rcx = t108;

    // 0x14276bdeb: mov r12, r13
    r12 = v5344;

    // 0x14276bdee: sub r12, rdx
    r12 = v6811;

    // 0x14276bdf1: mov rdx, r13
    rdx = v5344;

    // 0x14276bdf4: mov r11, r14
    r11 = v6558;

    // 0x14276be04: add rsi, r12
    rsi = v6832;

    // 0x14276be07: mov r10, r13
    r10 = v5344;

    // 0x14276be0e: mov rdi, r13
    rdi = v5344;

    // 0x14276be25: lea rax, [r9 + r13]
    rax = v6867;

    // 0x14276be36: add r12, r9
    r12 = v6867;

    // 0x14276be52: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14276be59: mov r9, qword ptr [rbp - 0x30]
    r9 = v6032;

    // 0x14276be66: mov rax, qword ptr [rbp - 0x50]
    rax = v6294;

    // 0x14276be7a: mov rax, qword ptr [rbp - 0x10]
    rax = v6708;

    // 0x14276bead: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2973;

    // 0x14276beb4: sub r14, rdx
    r14 = t109;

    // 0x14276beb7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4890;

    // 0x14276bebb: imul r14, rbx
    r14 = t110;

    // 0x14276bebf: add rdx, r14
    rdx = t111;

    // 0x14276bec2: sub rax, rdx
    rax = t112;

    // 0x14276bec5: mov r11, qword ptr [rbp - 0x40]
    r11 = v4011;

    // 0x14276becd: sub r13, rdx
    r13 = t113;

    // 0x14276bed0: add rdx, rax
    rdx = v7069;

    // 0x14276bed3: sub r13, rax
    r13 = v7091;

    // 0x14276bed6: add rax, r14
    rax = v7065;

    // 0x14276bed9: mov rcx, r13
    rcx = v7107;

    // 0x14276bedc: mov r8, qword ptr [rbp - 0x60]
    r8 = v5204;

    // 0x14276bee0: imul rcx, r8
    rcx = v7123;

    // 0x14276bee4: add rdx, rcx
    rdx = t114;

    // 0x14276bee7: add rax, rcx
    rax = t115;

    // 0x14276beea: sub r13, rcx
    r13 = t116;

    // 0x14276beed: neg rax
    rax = t117;

    // 0x14276bef0: mov rcx, rax
    rcx = v7155;

    // 0x14276bef3: mov r10, qword ptr [rbp - 0x98]
    r10 = v5399;

    // 0x14276befe: add rdx, rcx
    rdx = v7131;

    // 0x14276bf01: sub r13, rcx
    r13 = v7147;

    // 0x14276bf04: sub rax, rcx
    rax = v7155;

    // 0x14276bf07: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5778;

    // 0x14276bf0b: imul r13, rsi
    r13 = v7179;

    // 0x14276bf0f: add rdx, r13
    rdx = t118;

    // 0x14276bf12: sub rax, r13
    rax = t119;

    // 0x14276bf15: mov rdi, qword ptr [rbp - 8]
    rdi = v5889;

    // 0x14276bf19: imul rax, rdi
    rax = v7209;

    // 0x14276bf1d: add rax, rdx
    rax = t120;

    // 0x14276bf32: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4961;

    // 0x14276bf3c: imul rax, r8
    rax = v7246;

    // 0x14276bf43: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5791;

    // 0x14276bf57: imul rcx, rsi
    rcx = v7278;

    // 0x14276bf89: add rcx, rdx
    rcx = v7338;

    // 0x14276bf9e: imul rax, rbx
    rax = t121;

    // 0x14276bfac: imul rcx, rbx
    rcx = t122;

    // 0x14276bfba: lea rsi, [rcx + rdx]
    rsi = t123;

    // 0x14276bfc2: sub rcx, rsi
    rcx = v7373;

    // 0x14276bfcf: add rdi, rcx
    rdi = t124;

    // 0x14276bfd2: imul rdi, r8
    rdi = v7395;

    // 0x14276bfd6: sub rcx, rdi
    rcx = t125;

    // 0x14276bfe3: add r8, rcx
    r8 = t126;

    // 0x14276bfea: sub rcx, r8
    rcx = v7407;

    // 0x14276bfed: add rcx, rdx
    rcx = t127;

    // 0x14276bff0: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7437;

    // 0x14276bff5: add rax, qword ptr [rbp - 0x58]
    rax = t128;

    // 0x14276bff9: add rax, rsi
    rax = v7449;

    // 0x14276bffc: add rax, rdi
    rax = t129;

    // 0x14276bfff: add rax, r8
    rax = v7465;

    // 0x14276c002: add rax, rcx
    rax = t130;

    // 0x14276c00f: add rcx, rax
    rcx = t131;

    // 0x14276c012: add rcx, r9
    rcx = t132;

    // 0x14276c01c: pop rbp
    rbp = v2057;

    // 0x1401a65e3: mov rbp, rsp
    rbp = v7520;

    // 0x1401a65ed: mov r10, qword ptr [r12 + 0xa8]
    r10 = v6678;

    // 0x1401a65f5: mov r9, qword ptr [r12 + 0x198]
    r9 = v7346;

    // 0x1401a6617: setb r14b
    r14 = t133;

    // 0x1401a6632: mov rbx, rdi
    rbx = v7588;

    // 0x1401a664d: mov rcx, rdi
    rcx = v7594;

    // 0x1401a665a: mov r13, rdi
    r13 = v7594;

    // 0x1401a665d: mov r11, rdi
    r11 = v7594;

    // 0x1401a66b1: sub rdi, rax
    rdi = v7732;

    // 0x1401a66bb: add rsi, rax
    rsi = v7748;

    // 0x1401a66c6: add rsi, rdi
    rsi = v7767;

    // 0x1401a66e3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1401a6716: add rax, r8
    rax = v7857;

    // 0x1401a6748: mov r10, r8
    r10 = v7929;

    // 0x1401a674f: mov rdi, qword ptr [r12 + 0x150]
    rdi = v7223;

    // 0x1401a6768: imul r8, rdi
    r8 = t134;

    // 0x1401a676c: add r8, qword ptr [r12 + 0xf0]
    r8 = t135;

    // 0x1401a679c: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1401a67a4: add r8, rdi
    r8 = v8018;

    // 0x1401a67ae: add rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1401a67bd: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1401a67c2: add rdi, r10
    rdi = t136;

    // 0x1401a67d2: mov r10, rdx
    r10 = v7598;

    // 0x1401a67e2: mov rdi, qword ptr [r12]
    rdi = v6945;

    // 0x1401a67ed: mov rdi, qword ptr [r12 + 8]
    rdi = v6460;

    // 0x1401a67f9: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1401a6811: mov rdx, qword ptr [r12 + 0x88]
    rdx = v6969;

    // 0x1401a681d: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v6786;

    // 0x1401a682c: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1401a6854: mov eax, r14d
    rax = t137;

    // 0x1401a6857: or al, r15b
    rax = t138;

    // 0x1401a6861: mov rsi, rdx
    rsi = v8249;

    // 0x1401a686a: imul rsi, rax
    rsi = v8253;

    // 0x1401a6879: mov r8, r10
    r8 = v8083;

    // 0x1401a6897: mov rsi, rdx
    rsi = v8249;

    // 0x1401a689a: mov r10, rdx
    r10 = v8249;

    // 0x1401a68a0: imul rsi, rax
    rsi = v8336;

    // 0x1401a68b4: mov rdx, r8
    rdx = v8280;

    // 0x1401a68c8: mov rsi, r10
    rsi = v8334;

    // 0x1401a68ce: imul rsi, rax
    rsi = v8406;

    // 0x1401a68f2: mov rsi, r10
    rsi = v8334;

    // 0x1401a68f8: imul rsi, rax
    rsi = v8474;

    // 0x1401a691d: mov rsi, r10
    rsi = v8334;

    // 0x1401a6923: imul rsi, rax
    rsi = v8542;

    // 0x1401a692b: mov rsi, r11
    rsi = v7620;

    // 0x1401a695a: mov rdx, r10
    rdx = v8334;

    // 0x1401a6960: imul rdx, rax
    rdx = v8630;

    // 0x1401a6979: imul r10, rax
    r10 = v8683;

    // 0x1401a698b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8162;

    // 0x1401a698f: mov rsi, rdi
    rsi = v8708;

    // 0x1401a6992: xor rsi, r14
    rsi = t139;

    // 0x1401a6995: imul rsi, r14
    rsi = t140;

    // 0x1401a6999: mov rcx, rsi
    rcx = v8719;

    // 0x1401a699c: shr rcx, 0x3c
    rcx = t141;

    // 0x1401a69a0: mov r8, rsi
    r8 = v8719;

    // 0x1401a69a3: shr r8, 0x20
    r8 = t142;

    // 0x1401a69a7: shr r8, cl
    r8 = t143;

    // 0x1401a69b4: mov rdx, rdi
    rdx = v8708;

    // 0x1401a69b7: xor rdx, r10
    rdx = t144;

    // 0x1401a69ba: imul rdx, r10
    rdx = t145;

    // 0x1401a69be: mov rcx, rdx
    rcx = v8759;

    // 0x1401a69c1: shr rcx, 0x3c
    rcx = t146;

    // 0x1401a69c5: mov rax, rdx
    rax = v8759;

    // 0x1401a69c8: shr rax, 0x20
    rax = t147;

    // 0x1401a69cc: shr rax, cl
    rax = t148;

    // 0x1401a69cf: xor r8, rsi
    r8 = t149;

    // 0x1401a69d2: imul r8, r14
    r8 = t150;

    // 0x1401a69d6: xor rax, rdx
    rax = t151;

    // 0x1401a69d9: imul rax, r10
    rax = t152;

    // 0x1401a69dd: xor rax, r8
    rax = t153;

    // 0x1401a69ea: xor rdx, rax
    rdx = t154;

    // 0x1401a69f7: mov rsi, rdi
    rsi = v8708;

    // 0x1401a69fa: xor rsi, rax
    rsi = t155;

    // 0x1401a69fd: imul rsi, rax
    rsi = t156;

    // 0x1401a6a01: mov rcx, rsi
    rcx = v8837;

    // 0x1401a6a04: shr rcx, 0x3c
    rcx = t157;

    // 0x1401a6a08: mov r10, rsi
    r10 = v8837;

    // 0x1401a6a0b: shr r10, 0x20
    r10 = t158;

    // 0x1401a6a0f: shr r10, cl
    r10 = t159;

    // 0x1401a6a12: xor r10, rsi
    r10 = t160;

    // 0x1401a6a15: imul r10, rax
    r10 = t161;

    // 0x1401a6a19: xor r10, r8
    r10 = t162;

    // 0x1401a6a26: xor rcx, r10
    rcx = t163;

    // 0x1401a6a2b: or rcx, rdx
    rcx = t164;

    // 0x1401a6a2e: sete al
    rax = t165;

    // 0x1401a6a3b: mov rsi, rdi
    rsi = v8708;

    // 0x1401a6a3e: xor rsi, rdx
    rsi = t166;

    // 0x1401a6a41: imul rsi, rdx
    rsi = t167;

    // 0x1401a6a45: mov rcx, rsi
    rcx = v8920;

    // 0x1401a6a48: shr rcx, 0x3c
    rcx = t168;

    // 0x1401a6a4c: mov r10, rsi
    r10 = v8920;

    // 0x1401a6a4f: shr r10, 0x20
    r10 = t169;

    // 0x1401a6a53: shr r10, cl
    r10 = t170;

    // 0x1401a6a56: xor r10, rsi
    r10 = t171;

    // 0x1401a6a59: imul r10, rdx
    r10 = t172;

    // 0x1401a6a5d: xor r10, r8
    r10 = t173;

    // 0x1401a6a6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8221;

    // 0x1401a6a71: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8263;

    // 0x1401a6a80: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8344;

    // 0x1401a6a8c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8414;

    // 0x1401a6a98: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8482;

    // 0x1401a6aa7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8550;

    // 0x1401a6ab8: sete cl
    rcx = t174;

    // 0x1401a6abb: and ecx, eax
    rcx = t175;

    // 0x1401a6abd: mov rax, rcx
    rax = v9059;

    // 0x1401a6ac0: mov r10, rcx
    r10 = v9059;

    // 0x1401a6ac7: imul rax, qword ptr [rbp - 0x78]
    rax = t176;

    // 0x1401a6ad0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7929;

    // 0x1401a6ad4: sub rcx, rax
    rcx = t177;

    // 0x1401a6ad7: mov rax, qword ptr [rbp - 0x38]
    rax = v8638;

    // 0x1401a6adb: add rcx, qword ptr [rax + r11]
    rcx = v9098;

    // 0x1401a6ae3: mov rax, qword ptr [rbp - 0x30]
    rax = v8691;

    // 0x1401a6af5: xor rdi, rax
    rdi = t178;

    // 0x1401a6af8: imul rdi, rax
    rdi = t179;

    // 0x1401a6afc: mov rcx, rdi
    rcx = v9140;

    // 0x1401a6aff: shr rcx, 0x3c
    rcx = t180;

    // 0x1401a6b03: mov r12, rdi
    r12 = v9140;

    // 0x1401a6b06: shr r12, 0x20
    r12 = t181;

    // 0x1401a6b0a: shr r12, cl
    r12 = t182;

    // 0x1401a6b0d: xor r12, rdi
    r12 = t183;

    // 0x1401a6b1a: mov r9, rdx
    r9 = v9129;

    // 0x1401a6b1d: xor r9, rsi
    r9 = v9176;

    // 0x1401a6b24: mov rcx, r9
    rcx = v9187;

    // 0x1401a6b2b: mov rdi, r9
    rdi = v9187;

    // 0x1401a6b35: imul r12, rax
    r12 = t184;

    // 0x1401a6b39: xor r12, r8
    r12 = t185;

    // 0x1401a6b4d: mov r8, rdx
    r8 = v9129;

    // 0x1401a6b50: xor r8, rsi
    r8 = v9238;

    // 0x1401a6b57: mov rcx, r8
    rcx = v9249;

    // 0x1401a6b5e: mov rax, r8
    rax = v9249;

    // 0x1401a6b7c: mov r8, rdx
    r8 = v9129;

    // 0x1401a6b7f: mov r11, rdx
    r11 = v9129;

    // 0x1401a6b82: xor r8, rsi
    r8 = v9296;

    // 0x1401a6b89: mov rcx, r8
    rcx = v9309;

    // 0x1401a6b90: mov r9, r8
    r9 = v9309;

    // 0x1401a6bc8: add rdi, r12
    rdi = t186;

    // 0x1401a6bcb: imul rdi, r10
    rdi = t187;

    // 0x1401a6bcf: mov r14, qword ptr [rbp - 0x68]
    r14 = v7544;

    // 0x1401a6bd3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7590;

    // 0x1401a6be4: sub rsi, rdi
    rsi = t188;

    // 0x1401a6c02: mov r9, r11
    r9 = v9300;

    // 0x1401a6c09: xor r9, r8
    r9 = v9433;

    // 0x1401a6c10: mov rcx, r9
    rcx = v9455;

    // 0x1401a6c17: mov r10, r9
    r10 = v9455;

    // 0x1401a6c28: mov rcx, rdx
    rcx = v9390;

    // 0x1401a6c51: mov r10, rdx
    r10 = v9537;

    // 0x1401a6c5e: mov r9, r11
    r9 = v9300;

    // 0x1401a6c61: xor r9, r8
    r9 = v9546;

    // 0x1401a6c68: mov rcx, r9
    rcx = v9557;

    // 0x1401a6c6f: mov rdx, r9
    rdx = v9557;

    // 0x1401a6c87: add rsi, rdi
    rsi = v9384;

    // 0x1401a6c8a: mov rax, rdx
    rax = v9597;

    // 0x1401a6c8d: sub rax, rsi
    rax = t189;

    // 0x1401a6c9a: add r9, rax
    r9 = t190;

    // 0x1401a6cab: sub rbx, rsi
    rbx = t191;

    // 0x1401a6cae: sub rbx, r9
    rbx = v9649;

    // 0x1401a6cbb: mov r13, qword ptr [rbp - 0xb0]
    r13 = v8136;

    // 0x1401a6cc2: mov rdi, r13
    rdi = v9667;

    // 0x1401a6cc5: xor rdi, rax
    rdi = t192;

    // 0x1401a6cc8: imul rdi, rax
    rdi = t193;

    // 0x1401a6ccc: mov rcx, rdi
    rcx = v9678;

    // 0x1401a6ccf: shr rcx, 0x3c
    rcx = t194;

    // 0x1401a6cd3: mov r8, rdi
    r8 = v9678;

    // 0x1401a6cd6: shr r8, 0x20
    r8 = t195;

    // 0x1401a6cda: shr r8, cl
    r8 = t196;

    // 0x1401a6cdd: xor r8, rdi
    r8 = t197;

    // 0x1401a6cea: mov r15, r13
    r15 = v9667;

    // 0x1401a6ced: xor r15, r11
    r15 = t198;

    // 0x1401a6cf0: imul r15, r11
    r15 = t199;

    // 0x1401a6cf4: mov rcx, r15
    rcx = v9725;

    // 0x1401a6cf7: shr rcx, 0x3c
    rcx = t200;

    // 0x1401a6cfb: mov rdi, r15
    rdi = v9725;

    // 0x1401a6cfe: shr rdi, 0x20
    rdi = t201;

    // 0x1401a6d02: shr rdi, cl
    rdi = t202;

    // 0x1401a6d05: imul r8, rax
    r8 = t203;

    // 0x1401a6d09: xor rdi, r15
    rdi = t204;

    // 0x1401a6d0c: imul rdi, r11
    rdi = t205;

    // 0x1401a6d10: xor rdi, r8
    rdi = t206;

    // 0x1401a6d1d: mov r11, r13
    r11 = v9667;

    // 0x1401a6d20: xor r11, rax
    r11 = t207;

    // 0x1401a6d23: imul r11, rax
    r11 = t208;

    // 0x1401a6d27: mov rcx, r11
    rcx = v9787;

    // 0x1401a6d2a: shr rcx, 0x3c
    rcx = t209;

    // 0x1401a6d2e: mov r15, r11
    r15 = v9787;

    // 0x1401a6d31: shr r15, 0x20
    r15 = t210;

    // 0x1401a6d35: shr r15, cl
    r15 = t211;

    // 0x1401a6d42: xor rcx, rdi
    rcx = t212;

    // 0x1401a6d45: xor r15, r11
    r15 = t213;

    // 0x1401a6d48: imul r15, rax
    r15 = t214;

    // 0x1401a6d4c: xor r15, r8
    r15 = t215;

    // 0x1401a6d59: xor rax, r15
    rax = t216;

    // 0x1401a6d5c: or rax, rcx
    rax = t217;

    // 0x1401a6d69: mov r11, r13
    r11 = v9667;

    // 0x1401a6d6c: xor r11, rdi
    r11 = t218;

    // 0x1401a6d6f: imul r11, rdi
    r11 = t219;

    // 0x1401a6d73: mov rcx, r11
    rcx = v9870;

    // 0x1401a6d76: shr rcx, 0x3c
    rcx = t220;

    // 0x1401a6d7a: mov r15, r11
    r15 = v9870;

    // 0x1401a6d7d: shr r15, 0x20
    r15 = t221;

    // 0x1401a6d81: shr r15, cl
    r15 = t222;

    // 0x1401a6d84: xor r15, r11
    r15 = t223;

    // 0x1401a6d87: imul r15, rdi
    r15 = t224;

    // 0x1401a6d8b: xor r15, r8
    r15 = t225;

    // 0x1401a6d98: xor rcx, r15
    rcx = t226;

    // 0x1401a6d9b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7544;

    // 0x1401a6da1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7720;

    // 0x1401a6db6: or rcx, rax
    rcx = t227;

    // 0x1401a6db9: sete dil
    rdi = t228;

    // 0x1401a6dbd: mov rax, rdi
    rax = v9970;

    // 0x1401a6dca: mov r15, r13
    r15 = v9667;

    // 0x1401a6dcd: xor r15, r11
    r15 = t229;

    // 0x1401a6dd0: imul r15, r11
    r15 = t230;

    // 0x1401a6dd4: mov rcx, r15
    rcx = v9985;

    // 0x1401a6dd7: shr rcx, 0x3c
    rcx = t231;

    // 0x1401a6ddb: mov rdi, r15
    rdi = v9985;

    // 0x1401a6dde: shr rdi, 0x20
    rdi = t232;

    // 0x1401a6de2: shr rdi, cl
    rdi = t233;

    // 0x1401a6de7: mov rdx, rax
    rdx = v10014;

    // 0x1401a6dea: xor rdi, r15
    rdi = t234;

    // 0x1401a6ded: imul rdi, r11
    rdi = t235;

    // 0x1401a6df1: xor rdi, r8
    rdi = t236;

    // 0x1401a6df4: mov rcx, rdi
    rcx = v10034;

    // 0x1401a6df7: sub rcx, rsi
    rcx = t237;

    // 0x1401a6dfa: sub rcx, r9
    rcx = v10043;

    // 0x1401a6dfd: sub rcx, rbx
    rcx = v10051;

    // 0x1401a6e0a: add r8, rcx
    r8 = t238;

    // 0x1401a6e0d: add rsi, qword ptr [rbp - 0x88]
    rsi = t239;

    // 0x1401a6e14: add rsi, r9
    rsi = v10077;

    // 0x1401a6e17: add rsi, rbx
    rsi = v10085;

    // 0x1401a6e24: add rax, rsi
    rax = t240;

    // 0x1401a6e2b: add rax, r8
    rax = v10103;

    // 0x1401a6e5f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8123;

    // 0x1401a6e66: imul rsi, rcx
    rsi = t241;

    // 0x1401a6e6a: mov rax, qword ptr [rbp - 0x28]
    rax = v7929;

    // 0x1401a6e6e: add rsi, rax
    rsi = t242;

    // 0x1401a6e71: add rax, rcx
    rax = t243;

    // 0x1401a6e85: imul r9, qword ptr [rbp - 0x20]
    r9 = t244;

    // 0x1401a6e8a: mov r15, r10
    r15 = v9544;

    // 0x1401a6e94: mov rcx, r10
    rcx = v9544;

    // 0x1401a6e97: or rcx, r14
    rcx = v9392;

    // 0x1401a6e9e: sub rsi, r9
    rsi = t245;

    // 0x1401a6ea5: sub rax, r9
    rax = t246;

    // 0x1401a6ea8: sub rax, rsi
    rax = v10243;

    // 0x1401a6eab: add r9, r8
    r9 = t247;

    // 0x1401a6eae: add r9, rsi
    r9 = v10259;

    // 0x1401a6eb1: mov rsi, rdx
    rsi = v10021;

    // 0x1401a6ebb: mov r10, rdx
    r10 = v10021;

    // 0x1401a6ebe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9939;

    // 0x1401a6ec2: or r10, rdx
    r10 = v10290;

    // 0x1401a6ec9: add r9, rax
    r9 = v10267;

    // 0x1401a6ed6: mov rax, qword ptr [rbp - 0x68]
    rax = v7544;

    // 0x1401a6edd: sub r13, r11
    r13 = t248;

    // 0x1401a6eea: add rbx, r13
    rbx = t249;

    // 0x1401a6efa: or r14, rdx
    r14 = v10290;

    // 0x1401a6efd: or r14, rsi
    r14 = v10275;

    // 0x1401a6f00: or r14, r15
    r14 = v10198;

    // 0x1401a6f07: add r13, rbx
    r13 = v10342;

    // 0x1401a6f0c: mov r15, rax
    r15 = v10313;

    // 0x1401a6f11: mov rax, qword ptr [rbp - 0xf0]
    rax = v8149;

    // 0x1401a6f18: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9026;

    // 0x1401a6f1f: sub rax, rdx
    rax = v10389;

    // 0x1401a6f27: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9513;

    // 0x1401a6f35: mov r11, qword ptr [rbp - 0xe0]
    r11 = v6943;

    // 0x1401a6f3c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10115;

    // 0x1401a6f4b: mov r13, r11
    r13 = v10419;

    // 0x1401a6f4e: setne r9b
    r9 = t250;

    // 0x1401a6f52: or r9b, cl
    r9 = t250;

    // 0x1401a6f55: and r9b, bl
    r9 = t250;

    // 0x1401a6f5c: or r9, r10
    r9 = v10474;

    // 0x1401a6f5f: imul rax, r9
    rax = v10393;

    // 0x1401a6f63: add rax, rdx
    rax = v10483;

    // 0x1401a6f6a: mov rax, qword ptr [rbp - 0x78]
    rax = v8060;

    // 0x1401a6f6e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9081;

    // 0x1401a6f72: sub rax, rcx
    rax = t251;

    // 0x1401a6f75: add r8, rcx
    r8 = t252;

    // 0x1401a6f78: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9108;

    // 0x1401a6f7c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10213;

    // 0x1401a6f84: sub rax, rcx
    rax = v10510;

    // 0x1401a6f87: add r8, rcx
    r8 = v10518;

    // 0x1401a6f8e: add r8, rax
    r8 = v10542;

    // 0x1401a6f95: mov rax, qword ptr [rbp - 0x70]
    rax = v8162;

    // 0x1401a6f99: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9011;

    // 0x1401a6f9d: sub rax, rcx
    rax = v10573;

    // 0x1401a6fa0: imul rax, r9
    rax = v10577;

    // 0x1401a6fa4: add rax, rcx
    rax = v10585;

    // 0x1401a6fbd: imul r8, r9
    r8 = v10610;

    // 0x1401a6fd9: mov rax, qword ptr [rbp - 0x108]
    rax = v7950;

    // 0x1401a6fe0: imul r8, rax
    r8 = t253;

    // 0x1401a6fe4: mov r11, qword ptr [rbp - 0x100]
    r11 = v7969;

    // 0x1401a6feb: imul r11, r9
    r11 = v10645;

    // 0x1401a6fef: add r11, r8
    r11 = t254;

    // 0x1401a6ff9: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8175;

    // 0x1401a7000: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9041;

    // 0x1401a7004: sub r8, rcx
    r8 = v10670;

    // 0x1401a7007: imul r8, r9
    r8 = v10674;

    // 0x1401a700b: add r8, rcx
    r8 = v10682;

    // 0x1401a7015: mov r11, r14
    r11 = v10364;

    // 0x1401a7018: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9059;

    // 0x1401a701c: or r11, rcx
    r11 = v10707;

    // 0x1401a701f: imul r11, qword ptr [rbp - 0x118]
    r11 = t255;

    // 0x1401a7038: add r11, r8
    r11 = v10716;

    // 0x1401a7042: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8981;

    // 0x1401a7049: sub rax, rdx
    rax = v10639;

    // 0x1401a704c: imul rax, r9
    rax = v10751;

    // 0x1401a7050: add rax, rdx
    rax = v10759;

    // 0x1401a7067: mov rax, qword ptr [rbp - 0x110]
    rax = v8188;

    // 0x1401a706e: sub rax, r9
    rax = t256;

    // 0x1401a707b: add rax, r11
    rax = t257;

    // 0x1401a707e: mov rbx, rax
    rbx = v10803;

    // 0x1401a7081: imul rbx, rcx
    rbx = t258;

    // 0x1401a7085: add r9, rbx
    r9 = t259;

    // 0x1401a7088: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8996;

    // 0x1401a708c: sub rdx, r9
    rdx = t260;

    // 0x1401a708f: add rdx, r11
    rdx = t261;

    // 0x1401a7092: sub rax, rbx
    rax = t262;

    // 0x1401a7099: sub rax, rdx
    rax = v10843;

    // 0x1401a709c: add rdx, r9
    rdx = v10817;

    // 0x1401a70a9: add r9, rdx
    r9 = t263;

    // 0x1401a70b0: add r9, rax
    r9 = v10873;

    // 0x1401a70c2: add r14, r8
    r14 = v10722;

    // 0x1401a70cc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8110;

    // 0x1401a70d3: add r12, r11
    r12 = t264;

    // 0x1401a70d6: mov rax, qword ptr [rbp - 0x38]
    rax = v9300;

    // 0x1401a70da: sub rax, r12
    rax = t265;

    // 0x1401a70e7: add rdx, rax
    rdx = t266;

    // 0x1401a70fb: sub r8, r12
    r8 = t267;

    // 0x1401a70fe: sub r8, rdx
    r8 = v10970;

    // 0x1401a710b: add r9, r8
    r9 = t268;

    // 0x1401a710e: add rdx, r12
    rdx = v10929;

    // 0x1401a711b: add r8, rdx
    r8 = t269;

    // 0x1401a7122: add r8, r9
    r8 = v11006;

    // 0x1401a7139: mov rbx, qword ptr [rbp - 0x130]
    rbx = v7816;

    // 0x1401a7140: add r11, rbx
    r11 = t270;

    // 0x1401a7143: mov r9, r11
    r9 = v11048;

    // 0x1401a7150: add r8, r11
    r8 = t271;

    // 0x1401a7153: sub r9, rdx
    r9 = t272;

    // 0x1401a7160: add r11, r9
    r11 = t273;

    // 0x1401a7168: add r9, rdi
    r9 = t274;

    // 0x1401a716b: sub r9, r11
    r9 = v11090;

    // 0x1401a7178: add rax, r9
    rax = t275;

    // 0x1401a7183: add r11, rdx
    r11 = v11039;

    // 0x1401a7193: add rdx, rax
    rdx = v11130;

    // 0x1401a71b3: add r8, rax
    r8 = v11060;

    // 0x1401a71c7: imul rax, rcx
    rax = t276;

    // 0x1401a71d5: imul rdx, rcx
    rdx = t277;

    // 0x1401a71e3: add rdi, rdx
    rdi = t278;

    // 0x1401a71ea: sub rdx, rdi
    rdx = v11198;

    // 0x1401a71f7: add r8, rdx
    r8 = t279;

    // 0x1401a71fe: add rax, rbx
    rax = t280;

    // 0x1401a7201: add rax, rdi
    rax = v11238;

    // 0x1401a7204: add rax, r8
    rax = v11246;

    // 0x1401a7211: add rdx, rax
    rdx = t281;

    // 0x1401a7214: add rdx, qword ptr [rbp - 0x10]
    rdx = t282;

    // 0x1401a7218: mov r12, r13
    r12 = v10456;

    // 0x1401a7222: pop rbp
    rbp = v7515;

    // 0x140421ebe: mov rsp, r12
    rsp = v11280;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10303;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10375;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10487;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10554;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10589;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10651;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10686;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10730;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10763;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10885;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10908;

    // 0x14038d0ae: pop rax
    rax = v11420;

    // 0x14038d0c9: pop rax
    rax = v11659;

    // 0x14038d18b: pop rbx
    rbx = v11358;

    // 0x14038d18c: pop rax
    rax = v11706;

    // 0x1410238f1: mov rax, qword ptr [r12]
    rax = v12055;

    // 0x142616a40: mov rbp, rsp
    rbp = v12161;

    // 0x142616a4a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v11693;

    // 0x142616a52: mov r11, qword ptr [r12 + 0xc0]
    r11 = v11768;

    // 0x142616a5a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v12122;

    // 0x142616a62: mov rdi, r12
    rdi = v12051;

    // 0x142616a79: mov r8, rcx
    r8 = v12200;

    // 0x142616a7f: mov rax, r8
    rax = v12204;

    // 0x142616ad4: setb bl
    rbx = t283;

    // 0x142616ada: or bl, sil
    rbx = t283;

    // 0x142616ae8: add r12, r9
    r12 = v12311;

    // 0x142616b13: mov rbx, r11
    rbx = v12185;

    // 0x142616b1d: add r13, r9
    r13 = v12369;

    // 0x142616b3b: mov r9, rcx
    r9 = v12200;

    // 0x142616b7d: imul rdx, r10
    rdx = v12449;

    // 0x142616b8b: mov rdx, r14
    rdx = v12183;

    // 0x142616bbe: imul r8, rax
    r8 = v12562;

    // 0x142616bd6: add r13, r8
    r13 = v12587;

    // 0x142616c13: mov rbx, rdx
    rbx = v12667;

    // 0x142616c1a: mov rcx, qword ptr [rdi + 0x48]
    rcx = v11318;

    // 0x142616c28: mov r11, rcx
    r11 = v12681;

    // 0x142616c2b: mov r14, rcx
    r14 = v12681;

    // 0x142616c35: mov rcx, r11
    rcx = v12696;

    // 0x142616c3c: mov rdx, r11
    rdx = v12696;

    // 0x142616c43: shr rdx, cl
    rdx = v12711;

    // 0x142616c46: add rbx, r8
    rbx = v12675;

    // 0x142616c61: mov r10, r14
    r10 = v12687;

    // 0x142616c6b: mov rcx, r10
    rcx = v12766;

    // 0x142616c72: mov r11, r10
    r11 = v12766;

    // 0x142616c79: shr r11, cl
    r11 = v12781;

    // 0x142616c9d: mov rbx, r14
    rbx = v12687;

    // 0x142616ca7: mov rcx, rbx
    rcx = v12834;

    // 0x142616cae: mov r8, rbx
    r8 = v12834;

    // 0x142616ccc: mov rbx, r14
    rbx = v12687;

    // 0x142616ccf: mov r12, r14
    r12 = v12687;

    // 0x142616ce0: mov rcx, rbx
    rcx = v12905;

    // 0x142616ce7: mov r14, rbx
    r14 = v12905;

    // 0x142616d47: mov r11, r12
    r11 = v12885;

    // 0x142616d51: mov rcx, r11
    rcx = v13041;

    // 0x142616d58: mov r14, r11
    r14 = v13041;

    // 0x142616d7e: mov r12, qword ptr [rdi + 0xf0]
    r12 = v11784;

    // 0x142616d8f: mov r14, r12
    r14 = v13107;

    // 0x142616d99: mov rcx, r14
    rcx = v13120;

    // 0x142616da0: mov r8, r14
    r8 = v13120;

    // 0x142616dc1: mov rbx, r12
    rbx = v13107;

    // 0x142616dcb: mov rcx, rbx
    rcx = v13182;

    // 0x142616dd2: mov r10, rbx
    r10 = v13182;

    // 0x142616dd9: shr r10, cl
    r10 = v13197;

    // 0x142616df0: mov rbx, r12
    rbx = v13107;

    // 0x142616dfa: mov rcx, rbx
    rcx = v13240;

    // 0x142616e01: mov r14, rbx
    r14 = v13240;

    // 0x142616e08: shr r14, cl
    r14 = v13255;

    // 0x142616e3b: mov r9, r15
    r9 = v12187;

    // 0x142616e58: sub r10, rdx
    r10 = v13351;

    // 0x142616e5b: imul r10, rbx
    r10 = v13353;

    // 0x142616e6f: mov r14, r12
    r14 = v13107;

    // 0x142616e80: mov rcx, r14
    rcx = v13396;

    // 0x142616e87: mov r15, r14
    r15 = v13396;

    // 0x142616eb7: mov r14, rcx
    r14 = v13466;

    // 0x142616ec8: mov r11, r12
    r11 = v13107;

    // 0x142616ed2: mov rcx, r11
    rcx = v13497;

    // 0x142616ed9: mov rbx, r11
    rbx = v13497;

    // 0x142616eed: add r10, rdx
    r10 = v13361;

    // 0x142616f04: add rax, r10
    rax = v13544;

    // 0x142616f07: mov r15, rax
    r15 = v13574;

    // 0x142616f0a: mov rcx, qword ptr [rdi + 0x100]
    rcx = v11344;

    // 0x142616f11: mov r12, rdi
    r12 = v12189;

    // 0x142616f22: imul rax, rcx
    rax = t284;

    // 0x142616f30: mov r8, rax
    r8 = v13601;

    // 0x142616f33: mov rbx, rax
    rbx = v13601;

    // 0x142616f36: xor r8, rdx
    r8 = t285;

    // 0x142616f39: imul r8, rdx
    r8 = t286;

    // 0x142616f3d: mov rcx, r8
    rcx = v13618;

    // 0x142616f40: shr rcx, 0x3c
    rcx = t287;

    // 0x142616f44: mov rax, r8
    rax = v13618;

    // 0x142616f47: shr rax, 0x20
    rax = t288;

    // 0x142616f4b: shr rax, cl
    rax = t289;

    // 0x142616f58: mov r11, rbx
    r11 = v13609;

    // 0x142616f5b: mov r14, rbx
    r14 = v13609;

    // 0x142616f5e: xor r11, r10
    r11 = t290;

    // 0x142616f61: imul r11, r10
    r11 = t291;

    // 0x142616f65: mov rcx, r11
    rcx = v13660;

    // 0x142616f68: shr rcx, 0x3c
    rcx = t292;

    // 0x142616f6c: mov rbx, r11
    rbx = v13660;

    // 0x142616f6f: shr rbx, 0x20
    rbx = t293;

    // 0x142616f73: shr rbx, cl
    rbx = t294;

    // 0x142616f76: xor rax, r8
    rax = t295;

    // 0x142616f79: imul rax, rdx
    rax = t296;

    // 0x142616f7d: xor rbx, r11
    rbx = t297;

    // 0x142616f80: imul rbx, r10
    rbx = t298;

    // 0x142616f84: xor rbx, rax
    rbx = t299;

    // 0x142616f91: xor rdx, rbx
    rdx = t300;

    // 0x142616f9e: mov r10, r14
    r10 = v13651;

    // 0x142616fa1: xor r10, r8
    r10 = t301;

    // 0x142616fa4: imul r10, r8
    r10 = t302;

    // 0x142616fa8: mov rcx, r10
    rcx = v13738;

    // 0x142616fab: shr rcx, 0x3c
    rcx = t303;

    // 0x142616faf: mov r11, r10
    r11 = v13738;

    // 0x142616fb2: shr r11, 0x20
    r11 = t304;

    // 0x142616fb6: shr r11, cl
    r11 = t305;

    // 0x142616fb9: xor r11, r10
    r11 = t306;

    // 0x142616fbc: imul r11, r8
    r11 = t307;

    // 0x142616fc0: xor r11, rax
    r11 = t308;

    // 0x142616fcd: xor rcx, r11
    rcx = t309;

    // 0x142616fef: mov rbx, rdi
    rbx = v13826;

    // 0x142616ff2: or rcx, rdx
    rcx = t310;

    // 0x142616ff5: sete dl
    rdx = t311;

    // 0x142617002: mov r10, r14
    r10 = v13651;

    // 0x14261700c: xor r10, r8
    r10 = t312;

    // 0x14261700f: imul r10, r8
    r10 = t313;

    // 0x142617013: mov rcx, r10
    rcx = v13863;

    // 0x142617016: shr rcx, 0x3c
    rcx = t314;

    // 0x14261701a: mov r11, r10
    r11 = v13863;

    // 0x14261701d: shr r11, 0x20
    r11 = t315;

    // 0x142617021: shr r11, cl
    r11 = t316;

    // 0x142617024: and dl, sil
    rdx = t317;

    // 0x142617027: xor r11, r10
    r11 = t318;

    // 0x14261702a: imul r11, r8
    r11 = t319;

    // 0x14261702e: xor r11, rax
    r11 = t320;

    // 0x142617044: sete r9b
    r9 = t321;

    // 0x14261705c: mov rsi, r14
    rsi = v13651;

    // 0x14261705f: xor rsi, rdx
    rsi = t322;

    // 0x142617062: imul rsi, rdx
    rsi = t323;

    // 0x142617066: mov rcx, rsi
    rcx = v13962;

    // 0x142617069: shr rcx, 0x3c
    rcx = t324;

    // 0x14261706d: mov r8, rsi
    r8 = v13962;

    // 0x142617070: shr r8, 0x20
    r8 = t325;

    // 0x142617074: shr r8, cl
    r8 = t326;

    // 0x142617077: xor r8, rsi
    r8 = t327;

    // 0x14261707a: imul r8, rdx
    r8 = t328;

    // 0x14261707e: xor r8, rax
    r8 = t329;

    // 0x142617088: mov rax, r8
    rax = v14002;

    // 0x14261708b: sub rax, r15
    rax = t330;

    // 0x14261708e: mov rdi, r15
    rdi = v13582;

    // 0x142617095: sub rax, rbx
    rax = v14022;

    // 0x1426170a6: add r8, rax
    r8 = t331;

    // 0x1426170a9: mov r13, qword ptr [r12 + 0x88]
    r13 = v11328;

    // 0x1426170bb: mov r10, r13
    r10 = v14072;

    // 0x1426170be: xor r10, rdx
    r10 = t332;

    // 0x1426170c1: imul r10, rdx
    r10 = t333;

    // 0x1426170c5: mov rcx, r10
    rcx = v14085;

    // 0x1426170c8: shr rcx, 0x3c
    rcx = t334;

    // 0x1426170cc: mov rsi, r10
    rsi = v14085;

    // 0x1426170cf: shr rsi, 0x20
    rsi = t335;

    // 0x1426170d3: shr rsi, cl
    rsi = t336;

    // 0x1426170e0: mov r14, r13
    r14 = v14072;

    // 0x1426170e3: xor r14, r11
    r14 = t337;

    // 0x1426170e6: imul r14, r11
    r14 = t338;

    // 0x1426170ea: mov rcx, r14
    rcx = v14125;

    // 0x1426170ed: shr rcx, 0x3c
    rcx = t339;

    // 0x1426170f1: mov r15, r14
    r15 = v14125;

    // 0x1426170f4: shr r15, 0x20
    r15 = t340;

    // 0x1426170f8: shr r15, cl
    r15 = t341;

    // 0x1426170fb: xor rsi, r10
    rsi = t342;

    // 0x1426170fe: imul rsi, rdx
    rsi = t343;

    // 0x142617102: xor r15, r14
    r15 = t344;

    // 0x142617105: imul r15, r11
    r15 = t345;

    // 0x142617109: xor r15, rsi
    r15 = t346;

    // 0x142617116: xor rdx, r15
    rdx = t347;

    // 0x142617123: mov r11, r13
    r11 = v14072;

    // 0x142617126: xor r11, r10
    r11 = t348;

    // 0x142617129: imul r11, r10
    r11 = t349;

    // 0x14261712d: mov rcx, r11
    rcx = v14203;

    // 0x142617130: shr rcx, 0x3c
    rcx = t350;

    // 0x142617134: mov r14, r11
    r14 = v14203;

    // 0x142617137: shr r14, 0x20
    r14 = t351;

    // 0x14261713b: shr r14, cl
    r14 = t352;

    // 0x14261713e: xor r14, r11
    r14 = t353;

    // 0x142617141: imul r14, r10
    r14 = t354;

    // 0x142617145: xor r14, rsi
    r14 = t355;

    // 0x142617152: xor r11, r14
    r11 = t356;

    // 0x14261715f: mov r14, r13
    r14 = v14072;

    // 0x142617162: xor r14, r10
    r14 = t357;

    // 0x142617165: imul r14, r10
    r14 = t358;

    // 0x142617169: mov rcx, r14
    rcx = v14270;

    // 0x14261716c: shr rcx, 0x3c
    rcx = t359;

    // 0x142617170: mov r15, r14
    r15 = v14270;

    // 0x142617173: shr r15, 0x20
    r15 = t360;

    // 0x142617177: shr r15, cl
    r15 = t361;

    // 0x14261717a: or r11, rdx
    r11 = t362;

    // 0x14261717d: xor r15, r14
    r15 = t363;

    // 0x142617180: imul r15, r10
    r15 = t364;

    // 0x142617184: xor r15, rsi
    r15 = t365;

    // 0x142617191: xor rcx, r15
    rcx = t366;

    // 0x142617198: mov r15, qword ptr [rbp - 0x88]
    r15 = v12187;

    // 0x1426171a2: mov r14, qword ptr [rbp - 0x28]
    r14 = v12488;

    // 0x1426171ad: add rax, rdi
    rax = v14030;

    // 0x1426171c8: or rcx, r11
    rcx = t367;

    // 0x1426171d2: mov rdx, qword ptr [r12]
    rdx = v12088;

    // 0x1426171dd: mov rcx, qword ptr [r12 + 8]
    rcx = v11308;

    // 0x1426171e6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v11314;

    // 0x1426171ef: mov r11, qword ptr [r12 + 0x50]
    r11 = v11320;

    // 0x1426171f4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v11394;

    // 0x142617200: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v11342;

    // 0x14261720f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v11781;

    // 0x14261721e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v11360;

    // 0x14261722d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v11364;

    // 0x14261723c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v12107;

    // 0x142617255: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12319;

    // 0x142617262: sete bl
    rbx = t368;

    // 0x142617272: mov r12, r13
    r12 = v14072;

    // 0x142617275: xor r12, r9
    r12 = t369;

    // 0x142617278: imul r12, r9
    r12 = t370;

    // 0x14261727c: mov rcx, r12
    rcx = v14552;

    // 0x14261727f: shr rcx, 0x3c
    rcx = t371;

    // 0x142617283: mov r14, r12
    r14 = v14552;

    // 0x142617286: shr r14, 0x20
    r14 = t372;

    // 0x14261728a: shr r14, cl
    r14 = t373;

    // 0x14261728d: xor r14, r12
    r14 = t374;

    // 0x142617290: imul r14, r9
    r14 = t375;

    // 0x142617294: xor r14, rsi
    r14 = t376;

    // 0x14261729e: sub r14, qword ptr [rbp - 0x38]
    r14 = t377;

    // 0x1426172a2: sub r14, qword ptr [rbp - 0x20]
    r14 = v14610;

    // 0x1426172a6: sub r14, r8
    r14 = v14618;

    // 0x1426172a9: sub r14, r10
    r14 = v14626;

    // 0x1426172b6: add rsi, r14
    rsi = t378;

    // 0x1426172bc: add rax, r10
    rax = v14652;

    // 0x1426172bf: mov r10, rbx
    r10 = v14534;

    // 0x1426172d7: add rax, rsi
    rax = v14687;

    // 0x1426172e7: mov rsi, rdi
    rsi = v14528;

    // 0x1426172ed: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14418;

    // 0x1426172f1: mov rcx, rdx
    rcx = v14740;

    // 0x1426172f4: sub rcx, rsi
    rcx = v14742;

    // 0x142617305: mov r14, r12
    r14 = v14763;

    // 0x142617308: or r14, qword ptr [rbp - 0x18]
    r14 = v13466;

    // 0x14261730c: mov r9, rcx
    r9 = v14744;

    // 0x142617317: add rsi, r9
    rsi = v14781;

    // 0x14261731a: mov r8, r11
    r8 = v14444;

    // 0x14261731d: sub r8, rsi
    r8 = v14804;

    // 0x142617325: add r9, r8
    r9 = v14814;

    // 0x142617328: sub rcx, r9
    rcx = v14744;

    // 0x142617335: imul r11, r9
    r11 = t379;

    // 0x142617339: mov rax, rdx
    rax = v14740;

    // 0x14261733c: imul rax, r9
    rax = t380;

    // 0x142617340: sub r11, rsi
    r11 = v14836;

    // 0x142617343: sub rax, rsi
    rax = v14842;

    // 0x142617346: add rsi, r8
    rsi = v14814;

    // 0x142617349: sub r11, r8
    r11 = v14846;

    // 0x14261734c: sub rax, r8
    rax = v14854;

    // 0x14261734f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13933;

    // 0x142617357: add rsi, r11
    rsi = v14888;

    // 0x14261735a: sub rcx, r11
    rcx = v14826;

    // 0x14261735d: sub rax, r11
    rax = v14878;

    // 0x142617360: mov rdx, qword ptr [rbp - 0x58]
    rdx = v14370;

    // 0x142617368: add rsi, rcx
    rsi = v14918;

    // 0x14261736b: sub rax, rcx
    rax = v14908;

    // 0x142617372: add rax, rsi
    rax = v14922;

    // 0x142617383: and rcx, r13
    rcx = t381;

    // 0x142617386: add rcx, rcx
    rcx = t382;

    // 0x142617393: add r8, r13
    r8 = t383;

    // 0x142617396: mov r9, r8
    r9 = v14980;

    // 0x142617399: sub r8, rcx
    r8 = t384;

    // 0x1426173a6: mov r10, r13
    r10 = v14072;

    // 0x1426173a9: and r10, rax
    r10 = t385;

    // 0x1426173ac: and r9, rax
    r9 = t386;

    // 0x1426173af: mov rsi, r13
    rsi = v14072;

    // 0x1426173b2: shr rsi, 0x24
    rsi = t387;

    // 0x1426173b6: mov r11, r13
    r11 = v14072;

    // 0x1426173b9: shr r11, 0x23
    r11 = t388;

    // 0x1426173bd: and r11d, 0x658efd
    r11 = t389;

    // 0x1426173c7: adc esi, 0
    rsi = t390;

    // 0x1426173ca: and r8, rax
    r8 = t391;

    // 0x1426173d0: sbb esi, r11d
    rsi = t392;

    // 0x1426173d3: add esi, 0x832c77e
    rsi = t393;

    // 0x1426173d9: shl rsi, 0x24
    rsi = t394;

    // 0x1426173dd: or rsi, r8
    rsi = t395;

    // 0x1426173e0: mov rax, qword ptr [rbp - 0x60]
    rax = v14431;

    // 0x1426173e4: sub rax, rsi
    rax = t396;

    // 0x1426173f8: sub r9, rsi
    r9 = t397;

    // 0x1426173fb: sub r9, r14
    r9 = v15129;

    // 0x142617408: add r10, r9
    r10 = t398;

    // 0x14261740b: sub rax, r14
    rax = v15108;

    // 0x14261740e: lea r8, [r14 + rsi]
    r8 = v15099;

    // 0x142617412: mov rcx, rbx
    rcx = v14886;

    // 0x142617415: mov r11, qword ptr [rbp - 0x70]
    r11 = v13813;

    // 0x142617419: or rcx, r11
    rcx = v15167;

    // 0x142617424: add r8, r10
    r8 = v15163;

    // 0x142617427: sub rax, r10
    rax = v15155;

    // 0x14261742a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14534;

    // 0x14261742e: mov r9, rbx
    r9 = v15207;

    // 0x142617431: or r9, rdx
    r9 = v14916;

    // 0x14261743c: add rax, r8
    rax = v15191;

    // 0x14261744d: mov r15, qword ptr [rbp - 0x100]
    r15 = v12183;

    // 0x142617458: mov r14, qword ptr [rbp - 0xd8]
    r14 = v12687;

    // 0x14261748f: add rcx, r14
    rcx = v15260;

    // 0x142617492: add r9, rax
    r9 = v15272;

    // 0x142617499: add rcx, r9
    rcx = v15296;

    // 0x14261749c: sub rax, r9
    rax = v15286;

    // 0x1426174a3: add rax, rcx
    rax = v15316;

    // 0x1426174ad: sub r13, rsi
    r13 = t399;

    // 0x1426174b0: or r12, r11
    r12 = v15167;

    // 0x1426174b3: or r12, rdx
    r12 = v14916;

    // 0x1426174b6: or r12, qword ptr [rbp - 0x18]
    r12 = v13466;

    // 0x1426174ba: or r12, rbx
    r12 = v15207;

    // 0x1426174bd: mov r9, qword ptr [rbp - 0x68]
    r9 = v13933;

    // 0x1426174c1: or r12, r9
    r12 = v15391;

    // 0x1426174c8: add r12, rsi
    r12 = v15099;

    // 0x1426174f6: add rdx, r15
    rdx = v15254;

    // 0x1426174fd: mov rsi, rdi
    rsi = v14528;

    // 0x142617500: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v14485;

    // 0x142617507: or rsi, rcx
    rsi = v15490;

    // 0x14261750a: lea rax, [rdi + rcx]
    rax = v15490;

    // 0x14261750e: mov r9, rax
    r9 = v15499;

    // 0x142617514: mov rsi, rdi
    rsi = v14528;

    // 0x142617524: and r9, rdx
    r9 = t400;

    // 0x14261752b: shr rcx, 0x24
    rcx = t401;

    // 0x142617531: or ebx, ecx
    rbx = t402;

    // 0x142617536: adc edi, ecx
    rdi = t403;

    // 0x14261753e: sbb edi, ebx
    rdi = t404;

    // 0x14261754a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12390;

    // 0x142617556: shl rdi, 0x24
    rdi = t405;

    // 0x14261755a: or rdi, rax
    rdi = v15611;

    // 0x142617564: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14446;

    // 0x142617568: sub rdx, rdi
    rdx = t406;

    // 0x14261756b: mov rax, rdx
    rax = v15638;

    // 0x14261756e: mov r11, qword ptr [rbp - 0x20]
    r11 = v14772;

    // 0x142617576: sub r8, rdi
    r8 = t407;

    // 0x142617579: lea rcx, [rax + rdi]
    rcx = v15618;

    // 0x14261757d: sub r8, rax
    r8 = v15654;

    // 0x142617580: sub rdx, rax
    rdx = v15638;

    // 0x142617583: mov r13, qword ptr [rbp - 8]
    r13 = v15169;

    // 0x14261758b: add rcx, r8
    rcx = v15662;

    // 0x14261758e: sub rdx, r8
    rdx = v15672;

    // 0x142617596: add rdx, rcx
    rdx = v15686;

    // 0x1426175a7: mov rax, qword ptr [rbp - 0xd0]
    rax = v13107;

    // 0x1426175bf: mov r15, rax
    r15 = v15727;

    // 0x1426175d0: mov rsi, rax
    rsi = v15744;

    // 0x1426175d6: mov r8, rax
    r8 = v15755;

    // 0x1426175ed: mov r12, qword ptr [rbp - 0x88]
    r12 = v12187;

    // 0x14261760c: sub r10, rdi
    r10 = v15793;

    // 0x14261760f: mov r11, r10
    r11 = v15801;

    // 0x142617626: mov rax, rcx
    rax = v15735;

    // 0x14261762c: add rax, r8
    rax = v15835;

    // 0x14261764d: mov rcx, rsi
    rcx = v15875;

    // 0x142617653: mov r8, rax
    r8 = v15840;

    // 0x14261767e: mov r8, rsi
    r8 = v15879;

    // 0x142617694: mov rcx, qword ptr [rbp - 0x128]
    rcx = v12514;

    // 0x14261769b: mov r14, qword ptr [rbp - 0xb8]
    r14 = v14459;

    // 0x1426176ac: mov r14, rdx
    r14 = v15999;

    // 0x1426176ca: add rdi, rbx
    rdi = v15778;

    // 0x1426176cd: sub rax, r9
    rax = v16029;

    // 0x1426176d0: sub r10, r9
    r10 = v16037;

    // 0x1426176d3: add rdi, r9
    rdi = v16045;

    // 0x1426176db: sub r10, rax
    r10 = v16061;

    // 0x1426176de: add rdi, rax
    rdi = v16069;

    // 0x1426176f3: add r9, r10
    r9 = v16099;

    // 0x1426176f6: mov r10, qword ptr [rbp - 0x18]
    r10 = v13466;

    // 0x1426176fa: or r10, qword ptr [rbp - 0x108]
    r10 = v13333;

    // 0x14261772d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13584;

    // 0x142617731: mov r11, rcx
    r11 = v16177;

    // 0x142617734: mov r13, qword ptr [rbp - 0xc0]
    r13 = v14511;

    // 0x14261773b: sub r11, r13
    r11 = t408;

    // 0x14261773e: imul r10, r11
    r10 = v16183;

    // 0x142617742: add r13, r10
    r13 = t409;

    // 0x142617745: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13651;

    // 0x14261774c: sub rdi, r13
    rdi = t410;

    // 0x142617754: add r13, rdi
    r13 = v16195;

    // 0x142617757: sub rcx, r14
    rcx = t411;

    // 0x142617778: mov rsi, rax
    rsi = v16274;

    // 0x142617782: mov rcx, rsi
    rcx = v16292;

    // 0x142617789: mov r8, rsi
    r8 = v16292;

    // 0x142617793: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12725;

    // 0x14261779a: mov rbx, qword ptr [rbp - 0x120]
    rbx = v12972;

    // 0x1426177a1: mov r15, qword ptr [rbp - 0x118]
    r15 = v12999;

    // 0x1426177bd: mov rbx, rax
    rbx = v16274;

    // 0x1426177c7: mov rcx, rbx
    rcx = v16360;

    // 0x1426177ce: mov rdx, rbx
    rdx = v16360;

    // 0x1426177f9: mov rbx, rax
    rbx = v16274;

    // 0x142617803: mov rcx, rbx
    rcx = v16427;

    // 0x14261780a: mov r15, rbx
    r15 = v16427;

    // 0x142617844: mov rcx, rax
    rcx = v16508;

    // 0x14261784b: mov r8, rax
    r8 = v16508;

    // 0x14261786e: mov r15, qword ptr [rbp - 0x38]
    r15 = v14695;

    // 0x142617872: mov r12, qword ptr [rbp - 0xc8]
    r12 = v13586;

    // 0x14261787d: mov rax, qword ptr [rbp - 0x78]
    rax = v14942;

    // 0x142617886: mov rax, qword ptr [rbp - 0x60]
    rax = v15233;

    // 0x14261788f: mov rax, qword ptr [rbp - 0xb0]
    rax = v15336;

    // 0x14261789b: mov rax, qword ptr [rbp - 0xa8]
    rax = v15404;

    // 0x1426178aa: mov rax, qword ptr [rbp - 0x40]
    rax = v15469;

    // 0x1426178b6: mov rax, qword ptr [rbp - 0x50]
    rax = v15706;

    // 0x1426178d4: add rcx, r14
    rcx = v16016;

    // 0x1426178e5: add rdi, r10
    rdi = v16191;

    // 0x1426178e8: sub r11, rdi
    r11 = t412;

    // 0x1426178eb: sub rax, r13
    rax = t413;

    // 0x1426178ee: mov r9, qword ptr [rbp - 0x58]
    r9 = v14370;

    // 0x1426178f6: add r13, rax
    r13 = v16217;

    // 0x1426178f9: sub r11, rax
    r11 = v16711;

    // 0x1426178fc: mov r10, qword ptr [rbp - 0x10]
    r10 = v14534;

    // 0x142617904: add r11, r13
    r11 = v16733;

    // 0x142617919: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14472;

    // 0x142617920: imul rax, rcx
    rax = t414;

    // 0x142617929: add rax, rcx
    rax = v16776;

    // 0x142617934: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v14498;

    // 0x14261793b: mov rax, qword ptr [rbp - 0x48]
    rax = v15598;

    // 0x14261793f: sub rdx, rax
    rdx = v16805;

    // 0x142617942: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14772;

    // 0x14261794a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13651;

    // 0x142617951: sub rcx, rax
    rcx = v16823;

    // 0x142617954: sub rcx, rsi
    rcx = v16825;

    // 0x14261795c: add rax, rsi
    rax = v16819;

    // 0x14261795f: sub rdx, rsi
    rdx = v16809;

    // 0x142617962: add rax, rcx
    rax = v16841;

    // 0x142617965: sub rdx, rcx
    rdx = v16853;

    // 0x14261796d: add rdx, rax
    rdx = v16861;

    // 0x142617978: mov rax, qword ptr [rbp - 0x110]
    rax = v14002;

    // 0x14261797f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v14592;

    // 0x142617986: sub rdx, rax
    rdx = t415;

    // 0x142617989: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v14405;

    // 0x142617990: add rax, rsi
    rax = t416;

    // 0x14261799d: sub rcx, rax
    rcx = t417;

    // 0x1426179a4: sub rdx, rcx
    rdx = v16904;

    // 0x1426179a7: mov rdi, rdx
    rdi = v16936;

    // 0x1426179b4: add rdx, rdi
    rdx = t418;

    // 0x1426179b7: add rcx, rax
    rcx = v16914;

    // 0x1426179c4: add rax, rcx
    rax = t419;

    // 0x1426179cb: add rax, rdx
    rax = v16966;

    // 0x1426179f5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16121;

    // 0x1426179f9: imul rax, rcx
    rax = v17018;

    // 0x142617a0e: imul r8, rcx
    r8 = v17028;

    // 0x142617a24: sub r8, rcx
    r8 = v17036;

    // 0x142617a3a: sub r8, rsi
    r8 = v17054;

    // 0x142617a55: sub r8, rdi
    r8 = v17070;

    // 0x142617a66: add rax, rcx
    rax = v17120;

    // 0x142617a69: add rax, rsi
    rax = v17128;

    // 0x142617a6c: add rax, rdi
    rax = v17136;

    // 0x142617a6f: add rax, r8
    rax = v17144;

    // 0x142617a89: pop rbp
    rbp = v11350;

    // 0x14038d904: mov rsp, r12
    rsp = v16574;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16587;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16600;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v16613;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11320;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16626;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16652;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16111;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11342;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16755;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11346;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11350;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11352;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16786;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11360;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16881;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v17210;

    // 0x14014ff7b: mov rax, rcx
    rax = v17204;

    // 0x14014ff88: mov r10, rsi
    r10 = v17338;

    // 0x14014ff8b: imul r10, r8
    r10 = t420;

    // 0x14014ff8f: mov rbx, r10
    rbx = v17346;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t421;

    // 0x14014ff96: mov rcx, r10
    rcx = v17346;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t422;

    // 0x14014ff9d: shr rbx, cl
    rbx = t423;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v17260;

    // 0x14014ffa3: xor rbx, r10
    rbx = t424;

    // 0x14014ffa6: imul rbx, r8
    rbx = t425;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t426;

    // 0x14014ffb1: or rax, r9
    rax = v17234;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t427;

    // 0x14014ffc9: neg rcx
    rcx = t428;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t429;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t430;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t431;

    // 0x14014fff8: imul rdx, rbx
    rdx = t432;

    // 0x140150003: sub r9, rdx
    r9 = t433;

    // 0x140150006: mov rdx, rax
    rdx = v17402;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t448;
    *(uint8_t*)0x7fff001fee96 = t449;
    *(uint8_t*)0x7fff001fee95 = t450;
    *(uint8_t*)0x7fff001fee94 = t451;
    *(uint8_t*)0x7fff001fee93 = t452;
    *(uint8_t*)0x7fff001fee92 = t453;
    *(uint8_t*)0x7fff001fee91 = t454;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t455;
    *(uint8_t*)0x7fff001feece = t456;
    *(uint8_t*)0x7fff001feecd = t457;
    *(uint8_t*)0x7fff001feecc = t458;
    *(uint8_t*)0x7fff001feecb = t459;
    *(uint8_t*)0x7fff001feeca = t460;
    *(uint8_t*)0x7fff001feec9 = t461;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t469;
    *(uint8_t*)0x7fff001fef2e = t470;
    *(uint8_t*)0x7fff001fef2d = t471;
    *(uint8_t*)0x7fff001fef2c = t472;
    *(uint8_t*)0x7fff001fef2b = t473;
    *(uint8_t*)0x7fff001fef2a = t474;
    *(uint8_t*)0x7fff001fef29 = t475;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t476;
    *(uint8_t*)0x7fff001fef3e = t477;
    *(uint8_t*)0x7fff001fef3d = t478;
    *(uint8_t*)0x7fff001fef3c = t479;
    *(uint8_t*)0x7fff001fef3b = t480;
    *(uint8_t*)0x7fff001fef3a = t481;
    *(uint8_t*)0x7fff001fef39 = t482;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t483;
    *(uint8_t*)0x7fff001fef46 = t484;
    *(uint8_t*)0x7fff001fef45 = t485;
    *(uint8_t*)0x7fff001fef44 = t486;
    *(uint8_t*)0x7fff001fef43 = t487;
    *(uint8_t*)0x7fff001fef42 = t488;
    *(uint8_t*)0x7fff001fef41 = t489;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t490;
    *(uint8_t*)0x7fff001fef66 = t491;
    *(uint8_t*)0x7fff001fef65 = t492;
    *(uint8_t*)0x7fff001fef64 = t493;
    *(uint8_t*)0x7fff001fef63 = t494;
    *(uint8_t*)0x7fff001fef62 = t495;
    *(uint8_t*)0x7fff001fef61 = t496;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t504;
    *(uint8_t*)0x7fff001fef9e = t505;
    *(uint8_t*)0x7fff001fef9d = t506;
    *(uint8_t*)0x7fff001fef9c = t507;
    *(uint8_t*)0x7fff001fef9b = t508;
    *(uint8_t*)0x7fff001fef9a = t509;
    *(uint8_t*)0x7fff001fef99 = t510;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403fc88f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14283922f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142839240: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14276b0cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t490;
    *(uint8_t*)0x7fff001fee36 = t491;
    *(uint8_t*)0x7fff001fee35 = t492;
    *(uint8_t*)0x7fff001fee34 = t493;
    *(uint8_t*)0x7fff001fee33 = t494;
    *(uint8_t*)0x7fff001fee32 = t495;
    *(uint8_t*)0x7fff001fee31 = t496;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14276b0dc: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x14276b0e8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t518;
    *(uint8_t*)0x7fff001fedce = t519;
    *(uint8_t*)0x7fff001fedcd = t520;
    *(uint8_t*)0x7fff001fedcc = t521;
    *(uint8_t*)0x7fff001fedcb = t522;
    *(uint8_t*)0x7fff001fedca = t523;
    *(uint8_t*)0x7fff001fedc9 = t524;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x14276b0f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x14276b124: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4f17fd60f016a73e;

    // 0x14276b156: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t525;
    *(uint8_t*)0x7fff001fede6 = t526;
    *(uint8_t*)0x7fff001fede5 = t527;
    *(uint8_t*)0x7fff001fede4 = t528;
    *(uint8_t*)0x7fff001fede3 = t529;
    *(uint8_t*)0x7fff001fede2 = t530;
    *(uint8_t*)0x7fff001fede1 = t531;
    *(uint64_t*)0x7fff001fede0 = v2899;

    // 0x14276b16c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2932;

    // 0x14276b178: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2945;

    // 0x14276b184: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t532;
    *(uint8_t*)0x7fff001fed66 = t533;
    *(uint8_t*)0x7fff001fed65 = t534;
    *(uint8_t*)0x7fff001fed64 = t535;
    *(uint8_t*)0x7fff001fed63 = t536;
    *(uint8_t*)0x7fff001fed62 = t537;
    *(uint8_t*)0x7fff001fed61 = t538;
    *(uint64_t*)0x7fff001fed60 = v2958;

    // 0x14276b19b: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t539;
    *(uint8_t*)0x7fff001fed5e = t540;
    *(uint8_t*)0x7fff001fed5d = t541;
    *(uint8_t*)0x7fff001fed5c = t542;
    *(uint8_t*)0x7fff001fed5b = t543;
    *(uint8_t*)0x7fff001fed5a = t544;
    *(uint8_t*)0x7fff001fed59 = t545;
    *(uint64_t*)0x7fff001fed58 = v2973;

    // 0x14276b1aa: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t546;
    *(uint8_t*)0x7fff001fee2e = t547;
    *(uint8_t*)0x7fff001fee2d = t548;
    *(uint8_t*)0x7fff001fee2c = t549;
    *(uint8_t*)0x7fff001fee2b = t550;
    *(uint8_t*)0x7fff001fee2a = t551;
    *(uint8_t*)0x7fff001fee29 = t552;
    *(uint64_t*)0x7fff001fee28 = v2986;

    // 0x14276b1b8: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x7fff001fed4f = t553;
    *(uint8_t*)0x7fff001fed4e = t554;
    *(uint8_t*)0x7fff001fed4d = t555;
    *(uint8_t*)0x7fff001fed4c = t556;
    *(uint8_t*)0x7fff001fed4b = t557;
    *(uint8_t*)0x7fff001fed4a = t558;
    *(uint8_t*)0x7fff001fed49 = t559;
    *(uint64_t*)0x7fff001fed48 = v2971;

    // 0x14276b1f0: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fed4f = t560;
    *(uint8_t*)0x7fff001fed4e = t561;
    *(uint8_t*)0x7fff001fed4d = t562;
    *(uint8_t*)0x7fff001fed4c = t563;
    *(uint8_t*)0x7fff001fed4b = t564;
    *(uint8_t*)0x7fff001fed4a = t565;
    *(uint8_t*)0x7fff001fed49 = t566;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x14276b228: mov qword ptr [rdi + rsi], rbx
    *(uint8_t*)0x7fff001fed4f = t532;
    *(uint8_t*)0x7fff001fed4e = t533;
    *(uint8_t*)0x7fff001fed4d = t534;
    *(uint8_t*)0x7fff001fed4c = t535;
    *(uint8_t*)0x7fff001fed4b = t536;
    *(uint8_t*)0x7fff001fed4a = t537;
    *(uint8_t*)0x7fff001fed49 = t538;
    *(uint64_t*)0x7fff001fed48 = v2958;

    // 0x14276b267: mov qword ptr [rdi + rsi], rdx
    *(uint64_t*)0x7fff001fed48 = v3189;

    // 0x14276b29f: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed4f = t525;
    *(uint8_t*)0x7fff001fed4e = t526;
    *(uint8_t*)0x7fff001fed4d = t527;
    *(uint8_t*)0x7fff001fed4c = t528;
    *(uint8_t*)0x7fff001fed4b = t529;
    *(uint8_t*)0x7fff001fed4a = t530;
    *(uint8_t*)0x7fff001fed49 = t531;
    *(uint64_t*)0x7fff001fed48 = v2899;

    // 0x14276b2d7: mov qword ptr [rsi + rdx], r14
    *(uint8_t*)0x7fff001fed4f = t546;
    *(uint8_t*)0x7fff001fed4e = t547;
    *(uint8_t*)0x7fff001fed4d = t548;
    *(uint8_t*)0x7fff001fed4c = t549;
    *(uint8_t*)0x7fff001fed4b = t550;
    *(uint8_t*)0x7fff001fed4a = t551;
    *(uint8_t*)0x7fff001fed49 = t552;
    *(uint64_t*)0x7fff001fed48 = v2986;

    // 0x14276b2eb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3147;

    // 0x14276b313: mov qword ptr [rsi + rdx], r10
    *(uint8_t*)0x7fff001fed4f = t539;
    *(uint8_t*)0x7fff001fed4e = t540;
    *(uint8_t*)0x7fff001fed4d = t541;
    *(uint8_t*)0x7fff001fed4c = t542;
    *(uint8_t*)0x7fff001fed4b = t543;
    *(uint8_t*)0x7fff001fed4a = t544;
    *(uint8_t*)0x7fff001fed49 = t545;
    *(uint64_t*)0x7fff001fed48 = v2973;

    // 0x14276b334: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3410;

    // 0x14276b345: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v2833;

    // 0x14276b371: mov qword ptr [rdx + r8], rsi
    *(uint64_t*)0x7fff001fed48 = v3473;

    // 0x14276b375: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3460;

    // 0x14276b3a7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2865;

    // 0x14276b3be: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed48 = v3460;

    // 0x14276b47c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3792;

    // 0x14276b48d: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3647;

    // 0x14276b4c8: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3890;

    // 0x14276b512: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x647f8c82bbc64080;

    // 0x14276b518: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3994;

    // 0x14276b533: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4011;

    // 0x14276b54b: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x14276b566: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4087;

    // 0x14276b5c5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4199;

    // 0x14276b612: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14276b61c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4235;

    // 0x14276b64f: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4291;

    // 0x14276b6ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276b6ba: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4502;

    // 0x14276b7f4: cmp r13, rax
    *(bytes<0>*)<sym> = t567;

    // 0x14276b7ff: and eax, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x14276b804: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t569;
    *(uint8_t*)0x7fff001fee1e = t570;
    *(uint8_t*)0x7fff001fee1d = t571;
    *(uint8_t*)0x7fff001fee1c = t572;
    *(uint8_t*)0x7fff001fee1b = t573;
    *(uint8_t*)0x7fff001fee1a = t574;
    *(uint8_t*)0x7fff001fee19 = t575;
    *(uint64_t*)0x7fff001fee18 = v4890;

    // 0x14276b838: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4961;

    // 0x14276b90d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5204;

    // 0x14276b951: mov qword ptr [rdi + r8 - 0x500], rcx
    *(uint64_t*)0x7fff001fed48 = v5285;

    // 0x14276b975: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd84401b30e892ef3;

    // 0x14276babd: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276bafe: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5791;

    // 0x14276bb5d: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5778;

    // 0x14276bb9e: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5889;

    // 0x14276bba5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t576;
    *(uint8_t*)0x7fff001fee06 = t577;
    *(uint8_t*)0x7fff001fee05 = t578;
    *(uint8_t*)0x7fff001fee04 = t579;
    *(uint8_t*)0x7fff001fee03 = t580;
    *(uint8_t*)0x7fff001fee02 = t581;
    *(uint8_t*)0x7fff001fee01 = t582;
    *(uint64_t*)0x7fff001fee00 = v6032;

    // 0x14276bbad: mov ecx, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x14276bbaf: and ecx, 0x68aee3d9
    *(bytes<0>*)<sym> = t584;

    // 0x14276bbb5: add ecx, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x14276bbe1: and ecx, 0xe3fb0fe
    *(bytes<0>*)<sym> = t586;

    // 0x14276bbec: cmp rax, rsi
    *(bytes<0>*)<sym> = t587;

    // 0x14276bbf3: or edi, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x14276bbf5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t589;

    // 0x14276bbf8: adc r14d, 0
    *(bytes<0>*)<sym> = t590;

    // 0x14276bbfc: sub r14d, edi
    *(bytes<0>*)<sym> = t591;

    // 0x14276bbff: add r14d, 0x71fd87f
    *(bytes<0>*)<sym> = t592;

    // 0x14276bc41: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v5399;

    // 0x14276bc55: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6215;

    // 0x14276bc60: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t593;
    *(uint8_t*)0x7fff001fede6 = t594;
    *(uint8_t*)0x7fff001fede5 = t595;
    *(uint8_t*)0x7fff001fede4 = t596;
    *(uint8_t*)0x7fff001fede3 = t597;
    *(uint8_t*)0x7fff001fede2 = t598;
    *(uint8_t*)0x7fff001fede1 = t599;
    *(uint64_t*)0x7fff001fede0 = v6294;

    // 0x14276bd3a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfffffffb567befb0;

    // 0x14276bd9d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v6708;

    // 0x14276be2f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfffffff7e30db6be;

    // 0x14276be49: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xfffffff81cf24942;

    // 0x14276be4f: cmp rax, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276be5d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t607;
    *(uint8_t*)0x7fff001fee46 = t608;
    *(uint8_t*)0x7fff001fee45 = t609;
    *(uint8_t*)0x7fff001fee44 = t610;
    *(uint8_t*)0x7fff001fee43 = t611;
    *(uint8_t*)0x7fff001fee42 = t612;
    *(uint8_t*)0x7fff001fee41 = t613;
    *(uint64_t*)0x7fff001fee40 = v6945;

    // 0x14276be61: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t614;
    *(uint8_t*)0x7fff001fee4e = t615;
    *(uint8_t*)0x7fff001fee4d = t616;
    *(uint8_t*)0x7fff001fee4c = t617;
    *(uint8_t*)0x7fff001fee4b = t618;
    *(uint8_t*)0x7fff001fee4a = t619;
    *(uint8_t*)0x7fff001fee49 = t620;
    *(uint64_t*)0x7fff001fee48 = v6460;

    // 0x14276be6a: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t621;
    *(uint8_t*)0x7fff001feece = t622;
    *(uint8_t*)0x7fff001feecd = t623;
    *(uint8_t*)0x7fff001feecc = t624;
    *(uint8_t*)0x7fff001feecb = t625;
    *(uint8_t*)0x7fff001feeca = t626;
    *(uint8_t*)0x7fff001feec9 = t627;
    *(uint64_t*)0x7fff001feec8 = v6969;

    // 0x14276be72: mov qword ptr [r12 + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v6678;

    // 0x14276be7e: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t628;
    *(uint8_t*)0x7fff001fef36 = t629;
    *(uint8_t*)0x7fff001fef35 = t630;
    *(uint8_t*)0x7fff001fef34 = t631;
    *(uint8_t*)0x7fff001fef33 = t632;
    *(uint8_t*)0x7fff001fef32 = t633;
    *(uint8_t*)0x7fff001fef31 = t634;
    *(uint64_t*)0x7fff001fef30 = v6993;

    // 0x14276be86: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t635;
    *(uint8_t*)0x7fff001fef3e = t636;
    *(uint8_t*)0x7fff001fef3d = t637;
    *(uint8_t*)0x7fff001fef3c = t638;
    *(uint8_t*)0x7fff001fef3b = t639;
    *(uint8_t*)0x7fff001fef3a = t640;
    *(uint8_t*)0x7fff001fef39 = t641;
    *(uint64_t*)0x7fff001fef38 = v6786;

    // 0x14276bf20: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t642;
    *(uint8_t*)0x7fff001fef96 = t643;
    *(uint8_t*)0x7fff001fef95 = t644;
    *(uint8_t*)0x7fff001fef94 = t645;
    *(uint8_t*)0x7fff001fef93 = t646;
    *(uint8_t*)0x7fff001fef92 = t647;
    *(uint8_t*)0x7fff001fef91 = t648;
    *(uint64_t*)0x7fff001fef90 = v7223;

    // 0x14276bf8c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7346;

    // 0x1401a65e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t649;
    *(uint8_t*)0x7fff001fee36 = t650;
    *(uint8_t*)0x7fff001fee35 = t651;
    *(uint8_t*)0x7fff001fee34 = t652;
    *(uint8_t*)0x7fff001fee33 = t653;
    *(uint8_t*)0x7fff001fee32 = t654;
    *(uint8_t*)0x7fff001fee31 = t655;
    *(uint64_t*)0x7fff001fee30 = v7515;

    // 0x1401a6614: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfb2471689abb8793;

    // 0x1401a662b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfb2471689abb8794;

    // 0x1401a6664: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x60;

    // 0x1401a668c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v7590;

    // 0x1401a669d: cmp r9, r8
    *(bytes<0>*)<sym> = 0x9f267a432a4e74e4;

    // 0x1401a66b7: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v7542;

    // 0x1401a66c2: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v7720;

    // 0x1401a66eb: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v7816;

    // 0x1401a6723: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v7544;

    // 0x1401a672a: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v7890;

    // 0x1401a6734: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v7908;

    // 0x1401a674b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7929;

    // 0x1401a6757: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t656;
    *(uint8_t*)0x7fff001fed2e = t657;
    *(uint8_t*)0x7fff001fed2d = t658;
    *(uint8_t*)0x7fff001fed2c = t659;
    *(uint8_t*)0x7fff001fed2b = t660;
    *(uint8_t*)0x7fff001fed2a = t661;
    *(uint8_t*)0x7fff001fed29 = t662;
    *(uint64_t*)0x7fff001fed28 = v7950;

    // 0x1401a6774: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t663;
    *(uint8_t*)0x7fff001fed36 = t664;
    *(uint8_t*)0x7fff001fed35 = t665;
    *(uint8_t*)0x7fff001fed34 = t666;
    *(uint8_t*)0x7fff001fed33 = t667;
    *(uint8_t*)0x7fff001fed32 = t668;
    *(uint8_t*)0x7fff001fed31 = t669;
    *(uint64_t*)0x7fff001fed30 = v7969;

    // 0x1401a6788: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v7990;

    // 0x1401a67a7: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t670;
    *(uint8_t*)0x7fff001fed1e = t671;
    *(uint8_t*)0x7fff001fed1d = t672;
    *(uint8_t*)0x7fff001fed1c = t673;
    *(uint8_t*)0x7fff001fed1b = t674;
    *(uint8_t*)0x7fff001fed1a = t675;
    *(uint8_t*)0x7fff001fed19 = t676;
    *(uint64_t*)0x7fff001fed18 = v8020;

    // 0x1401a67b6: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t677;
    *(uint8_t*)0x7fff001fed0e = t678;
    *(uint8_t*)0x7fff001fed0d = t679;
    *(uint8_t*)0x7fff001fed0c = t680;
    *(uint8_t*)0x7fff001fed0b = t681;
    *(uint8_t*)0x7fff001fed0a = t682;
    *(uint8_t*)0x7fff001fed09 = t683;
    *(uint64_t*)0x7fff001fed08 = v8039;

    // 0x1401a67c5: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t684;
    *(uint8_t*)0x7fff001fedbe = t685;
    *(uint8_t*)0x7fff001fedbd = t686;
    *(uint8_t*)0x7fff001fedbc = t687;
    *(uint8_t*)0x7fff001fedbb = t688;
    *(uint8_t*)0x7fff001fedba = t689;
    *(uint8_t*)0x7fff001fedb9 = t690;
    *(uint64_t*)0x7fff001fedb8 = v8060;

    // 0x1401a67d8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x10f971000;

    // 0x1401a67e6: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t691;
    *(uint8_t*)0x7fff001fedae = t692;
    *(uint8_t*)0x7fff001fedad = t693;
    *(uint8_t*)0x7fff001fedac = t694;
    *(uint8_t*)0x7fff001fedab = t695;
    *(uint8_t*)0x7fff001fedaa = t696;
    *(uint8_t*)0x7fff001feda9 = t697;
    *(uint64_t*)0x7fff001feda8 = v8110;

    // 0x1401a67f2: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t698;
    *(uint8_t*)0x7fff001fed6e = t699;
    *(uint8_t*)0x7fff001fed6d = t700;
    *(uint8_t*)0x7fff001fed6c = t701;
    *(uint8_t*)0x7fff001fed6b = t702;
    *(uint8_t*)0x7fff001fed6a = t703;
    *(uint8_t*)0x7fff001fed69 = t704;
    *(uint64_t*)0x7fff001fed68 = v8123;

    // 0x1401a67fe: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t705;
    *(uint8_t*)0x7fff001fed86 = t706;
    *(uint8_t*)0x7fff001fed85 = t707;
    *(uint8_t*)0x7fff001fed84 = t708;
    *(uint8_t*)0x7fff001fed83 = t709;
    *(uint8_t*)0x7fff001fed82 = t710;
    *(uint8_t*)0x7fff001fed81 = t711;
    *(uint64_t*)0x7fff001fed80 = v8136;

    // 0x1401a680a: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v8149;

    // 0x1401a6819: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t712;
    *(uint8_t*)0x7fff001fedc6 = t713;
    *(uint8_t*)0x7fff001fedc5 = t714;
    *(uint8_t*)0x7fff001fedc4 = t715;
    *(uint8_t*)0x7fff001fedc3 = t716;
    *(uint8_t*)0x7fff001fedc2 = t717;
    *(uint8_t*)0x7fff001fedc1 = t718;
    *(uint64_t*)0x7fff001fedc0 = v8162;

    // 0x1401a6825: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t719;
    *(uint8_t*)0x7fff001fed3e = t720;
    *(uint8_t*)0x7fff001fed3d = t721;
    *(uint8_t*)0x7fff001fed3c = t722;
    *(uint8_t*)0x7fff001fed3b = t723;
    *(uint8_t*)0x7fff001fed3a = t724;
    *(uint8_t*)0x7fff001fed39 = t725;
    *(uint64_t*)0x7fff001fed38 = v8175;

    // 0x1401a6834: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t726;
    *(uint8_t*)0x7fff001fed26 = t727;
    *(uint8_t*)0x7fff001fed25 = t728;
    *(uint8_t*)0x7fff001fed24 = t729;
    *(uint8_t*)0x7fff001fed23 = t730;
    *(uint8_t*)0x7fff001fed22 = t731;
    *(uint8_t*)0x7fff001fed21 = t732;
    *(uint64_t*)0x7fff001fed20 = v8188;

    // 0x1401a6845: mov qword ptr [rdi + rsi], rax
    *(uint64_t*)0x7fff001ff008 = v7869;

    // 0x1401a6850: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8221;

    // 0x1401a6854: mov eax, r14d
    *(bytes<0>*)<sym> = t733;

    // 0x1401a686e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v8263;

    // 0x1401a687f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4d8;

    // 0x1401a6882: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v6943;

    // 0x1401a68a4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v8344;

    // 0x1401a68b7: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x10f971000;

    // 0x1401a68d2: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8414;

    // 0x1401a68e2: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x10f971000;

    // 0x1401a68fc: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8482;

    // 0x1401a690c: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x10f971000;

    // 0x1401a6927: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8550;

    // 0x1401a692e: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v7620;

    // 0x1401a693f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f8;

    // 0x1401a6964: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8638;

    // 0x1401a6968: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x500;

    // 0x1401a697d: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v8691;

    // 0x1401a6a6a: cmp r10, rcx
    *(bytes<0>*)<sym> = t734;

    // 0x1401a6a79: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8981;

    // 0x1401a6a88: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8996;

    // 0x1401a6a94: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9011;

    // 0x1401a6aa0: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9026;

    // 0x1401a6aaf: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9041;

    // 0x1401a6abb: and ecx, eax
    *(bytes<0>*)<sym> = t735;

    // 0x1401a6ac3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t736;
    *(uint8_t*)0x7fff001fee16 = t737;
    *(uint8_t*)0x7fff001fee15 = t738;
    *(uint8_t*)0x7fff001fee14 = t739;
    *(uint8_t*)0x7fff001fee13 = t740;
    *(uint8_t*)0x7fff001fee12 = t741;
    *(uint8_t*)0x7fff001fee11 = t742;
    *(uint64_t*)0x7fff001fee10 = v9059;

    // 0x1401a6acc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t743;
    *(uint8_t*)0x7fff001fedf6 = t744;
    *(uint8_t*)0x7fff001fedf5 = t745;
    *(uint8_t*)0x7fff001fedf4 = t746;
    *(uint8_t*)0x7fff001fedf3 = t747;
    *(uint8_t*)0x7fff001fedf2 = t748;
    *(uint8_t*)0x7fff001fedf1 = t749;
    *(uint64_t*)0x7fff001fedf0 = v9081;

    // 0x1401a6adf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t750;
    *(uint8_t*)0x7fff001fedee = t751;
    *(uint8_t*)0x7fff001feded = t752;
    *(uint8_t*)0x7fff001fedec = t753;
    *(uint8_t*)0x7fff001fedeb = t754;
    *(uint8_t*)0x7fff001fedea = t755;
    *(uint8_t*)0x7fff001fede9 = t756;
    *(uint64_t*)0x7fff001fede8 = v9108;

    // 0x1401a6bee: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v9413;

    // 0x1401a6c05: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v9300;

    // 0x1401a6c3d: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v9513;

    // 0x1401a6c83: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9597;

    // 0x1401a6dac: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9939;

    // 0x1401a6e2e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t757;
    *(uint8_t*)0x7fff001fee26 = t758;
    *(uint8_t*)0x7fff001fee25 = t759;
    *(uint8_t*)0x7fff001fee24 = t760;
    *(uint8_t*)0x7fff001fee23 = t761;
    *(uint8_t*)0x7fff001fee22 = t762;
    *(uint8_t*)0x7fff001fee21 = t763;
    *(uint64_t*)0x7fff001fee20 = v10115;

    // 0x1401a6e8d: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v9544;

    // 0x1401a6e9a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10213;

    // 0x1401a6eb4: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10021;

    // 0x1401a6f40: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t764;
    *(uint8_t*)0x7fff001fee46 = t765;
    *(uint8_t*)0x7fff001fee45 = t766;
    *(uint8_t*)0x7fff001fee44 = t767;
    *(uint8_t*)0x7fff001fee43 = t768;
    *(uint8_t*)0x7fff001fee42 = t769;
    *(uint8_t*)0x7fff001fee41 = t770;
    *(uint64_t*)0x7fff001fee40 = v10421;

    // 0x1401a6f43: mov qword ptr [r11 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t771;
    *(uint8_t*)0x7fff001fee4e = t772;
    *(uint8_t*)0x7fff001fee4d = t773;
    *(uint8_t*)0x7fff001fee4c = t774;
    *(uint8_t*)0x7fff001fee4b = t775;
    *(uint8_t*)0x7fff001fee4a = t776;
    *(uint8_t*)0x7fff001fee49 = t777;
    *(uint64_t*)0x7fff001fee48 = v10303;

    // 0x1401a6f47: mov qword ptr [r11 + 0x30], r13
    *(uint64_t*)0x7fff001fee70 = v10375;

    // 0x1401a6f66: mov qword ptr [r11 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v10487;

    // 0x1401a6f91: mov qword ptr [r11 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t778;
    *(uint8_t*)0x7fff001fee96 = t779;
    *(uint8_t*)0x7fff001fee95 = t780;
    *(uint8_t*)0x7fff001fee94 = t781;
    *(uint8_t*)0x7fff001fee93 = t782;
    *(uint8_t*)0x7fff001fee92 = t783;
    *(uint8_t*)0x7fff001fee91 = t784;
    *(uint64_t*)0x7fff001fee90 = v10554;

    // 0x1401a6fa7: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t785;
    *(uint8_t*)0x7fff001feece = t786;
    *(uint8_t*)0x7fff001feecd = t787;
    *(uint8_t*)0x7fff001feecc = t788;
    *(uint8_t*)0x7fff001feecb = t789;
    *(uint8_t*)0x7fff001feeca = t790;
    *(uint8_t*)0x7fff001feec9 = t791;
    *(uint64_t*)0x7fff001feec8 = v10589;

    // 0x1401a6fc8: mov qword ptr [r11 + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v10618;

    // 0x1401a6ff2: mov qword ptr [r13 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t792;
    *(uint8_t*)0x7fff001fef36 = t793;
    *(uint8_t*)0x7fff001fef35 = t794;
    *(uint8_t*)0x7fff001fef34 = t795;
    *(uint8_t*)0x7fff001fef33 = t796;
    *(uint8_t*)0x7fff001fef32 = t797;
    *(uint8_t*)0x7fff001fef31 = t798;
    *(uint64_t*)0x7fff001fef30 = v10651;

    // 0x1401a700e: mov qword ptr [r13 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t799;
    *(uint8_t*)0x7fff001fef3e = t800;
    *(uint8_t*)0x7fff001fef3d = t801;
    *(uint8_t*)0x7fff001fef3c = t802;
    *(uint8_t*)0x7fff001fef3b = t803;
    *(uint8_t*)0x7fff001fef3a = t804;
    *(uint8_t*)0x7fff001fef39 = t805;
    *(uint64_t*)0x7fff001fef38 = v10686;

    // 0x1401a703b: mov qword ptr [r13 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t806;
    *(uint8_t*)0x7fff001fef46 = t807;
    *(uint8_t*)0x7fff001fef45 = t808;
    *(uint8_t*)0x7fff001fef44 = t809;
    *(uint8_t*)0x7fff001fef43 = t810;
    *(uint8_t*)0x7fff001fef42 = t811;
    *(uint8_t*)0x7fff001fef41 = t812;
    *(uint64_t*)0x7fff001fef40 = v10730;

    // 0x1401a7053: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t813;
    *(uint8_t*)0x7fff001fef96 = t814;
    *(uint8_t*)0x7fff001fef95 = t815;
    *(uint8_t*)0x7fff001fef94 = t816;
    *(uint8_t*)0x7fff001fef93 = t817;
    *(uint8_t*)0x7fff001fef92 = t818;
    *(uint8_t*)0x7fff001fef91 = t819;
    *(uint64_t*)0x7fff001fef90 = v10763;

    // 0x1401a70b3: mov qword ptr [r13 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t820;
    *(uint8_t*)0x7fff001fef9e = t821;
    *(uint8_t*)0x7fff001fef9d = t822;
    *(uint8_t*)0x7fff001fef9c = t823;
    *(uint8_t*)0x7fff001fef9b = t824;
    *(uint8_t*)0x7fff001fef9a = t825;
    *(uint8_t*)0x7fff001fef99 = t826;
    *(uint64_t*)0x7fff001fef98 = v10885;

    // 0x1401a70c5: mov qword ptr [r13 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v10908;

    // 0x1401a7125: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t827;
    *(uint8_t*)0x7fff001fefde = t828;
    *(uint8_t*)0x7fff001fefdd = t829;
    *(uint8_t*)0x7fff001fefdc = t830;
    *(uint8_t*)0x7fff001fefdb = t831;
    *(uint8_t*)0x7fff001fefda = t832;
    *(uint8_t*)0x7fff001fefd9 = t833;
    *(uint64_t*)0x7fff001fefd8 = v11018;

    // 0x1401a7196: mov qword ptr [r13 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11138;

    // 0x1401a71b6: mov qword ptr [r13 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = t834;
    *(uint8_t*)0x7fff001fefee = t835;
    *(uint8_t*)0x7fff001fefed = t836;
    *(uint8_t*)0x7fff001fefec = t837;
    *(uint8_t*)0x7fff001fefeb = t838;
    *(uint8_t*)0x7fff001fefea = t839;
    *(uint8_t*)0x7fff001fefe9 = t840;
    *(uint64_t*)0x7fff001fefe8 = v11171;

    // 0x14025c070: test rcx, rcx
    *(bytes<0>*)<sym> = v11308;

    // 0x14025c078: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14025c0a6: cmp r8d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14025c0ac: mov dword ptr [rcx], edx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint32_t*)0x7fff001ff034 = 0x0;

    // 0x14025c0b3: mov dword ptr [rcx + 4], r8d
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x2;
    *(uint32_t*)0x7fff001ff038 = 0x2;

    // 0x14025c0b7: mov dword ptr [rcx + 8], 0x378
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x3;
    *(uint8_t*)0x7fff001ff03c = 0x78;
    *(uint32_t*)0x7fff001ff03c = 0x378;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t841;
    *(uint8_t*)0x7fff001fee4e = t842;
    *(uint8_t*)0x7fff001fee4d = t843;
    *(uint8_t*)0x7fff001fee4c = t844;
    *(uint8_t*)0x7fff001fee4b = t845;
    *(uint8_t*)0x7fff001fee4a = t846;
    *(uint8_t*)0x7fff001fee49 = t847;
    *(uint64_t*)0x7fff001fee48 = v11308;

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
    *(uint64_t*)0x7fff001fee70 = v11314;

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
    *(uint64_t*)0x7fff001fee88 = v11318;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t848;
    *(uint8_t*)0x7fff001fee96 = t849;
    *(uint8_t*)0x7fff001fee95 = t850;
    *(uint8_t*)0x7fff001fee94 = t851;
    *(uint8_t*)0x7fff001fee93 = t852;
    *(uint8_t*)0x7fff001fee92 = t853;
    *(uint8_t*)0x7fff001fee91 = t854;
    *(uint64_t*)0x7fff001fee90 = v11320;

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
    *(uint8_t*)0x7fff001feecf = t855;
    *(uint8_t*)0x7fff001feece = t856;
    *(uint8_t*)0x7fff001feecd = t857;
    *(uint8_t*)0x7fff001feecc = t858;
    *(uint8_t*)0x7fff001feecb = t859;
    *(uint8_t*)0x7fff001feeca = t860;
    *(uint8_t*)0x7fff001feec9 = t861;
    *(uint64_t*)0x7fff001feec8 = v11328;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v11420;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v11645;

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
    *(uint64_t*)0x7fff001fee30 = v11659;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v11693;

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
    *(uint64_t*)0x7fff001fee28 = v11706;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t862;
    *(uint8_t*)0x7fff001fee26 = t863;
    *(uint8_t*)0x7fff001fee25 = t864;
    *(uint8_t*)0x7fff001fee24 = t865;
    *(uint8_t*)0x7fff001fee23 = t866;
    *(uint8_t*)0x7fff001fee22 = t867;
    *(uint8_t*)0x7fff001fee21 = t868;
    *(uint64_t*)0x7fff001fee20 = v11358;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v11768;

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
    *(uint64_t*)0x7fff001fef28 = v11394;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v11784;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t869;
    *(uint8_t*)0x7fff001fef3e = t870;
    *(uint8_t*)0x7fff001fef3d = t871;
    *(uint8_t*)0x7fff001fef3c = t872;
    *(uint8_t*)0x7fff001fef3b = t873;
    *(uint8_t*)0x7fff001fef3a = t874;
    *(uint8_t*)0x7fff001fef39 = t875;
    *(uint64_t*)0x7fff001fef38 = v11342;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t876;
    *(uint8_t*)0x7fff001fef46 = t877;
    *(uint8_t*)0x7fff001fef45 = t878;
    *(uint8_t*)0x7fff001fef44 = t879;
    *(uint8_t*)0x7fff001fef43 = t880;
    *(uint8_t*)0x7fff001fef42 = t881;
    *(uint8_t*)0x7fff001fef41 = t882;
    *(uint64_t*)0x7fff001fef40 = v11344;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11346;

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
    *(uint8_t*)0x7fff001fef67 = t883;
    *(uint8_t*)0x7fff001fef66 = t884;
    *(uint8_t*)0x7fff001fef65 = t885;
    *(uint8_t*)0x7fff001fef64 = t886;
    *(uint8_t*)0x7fff001fef63 = t887;
    *(uint8_t*)0x7fff001fef62 = t888;
    *(uint8_t*)0x7fff001fef61 = t889;
    *(uint64_t*)0x7fff001fef60 = v11350;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11352;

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
    *(uint8_t*)0x7fff001fef97 = t890;
    *(uint8_t*)0x7fff001fef96 = t891;
    *(uint8_t*)0x7fff001fef95 = t892;
    *(uint8_t*)0x7fff001fef94 = t893;
    *(uint8_t*)0x7fff001fef93 = t894;
    *(uint8_t*)0x7fff001fef92 = t895;
    *(uint8_t*)0x7fff001fef91 = t896;
    *(uint64_t*)0x7fff001fef90 = v11781;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t897;
    *(uint8_t*)0x7fff001fef9e = t898;
    *(uint8_t*)0x7fff001fef9d = t899;
    *(uint8_t*)0x7fff001fef9c = t900;
    *(uint8_t*)0x7fff001fef9b = t901;
    *(uint8_t*)0x7fff001fef9a = t902;
    *(uint8_t*)0x7fff001fef99 = t903;
    *(uint64_t*)0x7fff001fef98 = v11360;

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
    *(uint64_t*)0x7fff001fefb0 = v11364;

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

    // 0x140421ee9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v12055;

    // 0x141023902: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v12088;

    // 0x141023910: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12107;

    // 0x141023925: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v12122;

    // 0x142616a3f: push rbp
    *(uint8_t*)0x7fff001fee37 = t883;
    *(uint8_t*)0x7fff001fee36 = t884;
    *(uint8_t*)0x7fff001fee35 = t885;
    *(uint8_t*)0x7fff001fee34 = t886;
    *(uint8_t*)0x7fff001fee33 = t887;
    *(uint8_t*)0x7fff001fee32 = t888;
    *(uint8_t*)0x7fff001fee31 = t889;
    *(uint64_t*)0x7fff001fee30 = v11350;

    // 0x142616a9c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec72d91fe458e64d;

    // 0x142616aae: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec72d91fe458e64e;

    // 0x142616ac1: cmp r15, r10
    *(bytes<0>*)<sym> = 0x60d6e1a486603e6;

    // 0x142616ad1: cmp r15, r10
    *(bytes<0>*)<sym> = 0x60d6e1a486603e5;

    // 0x142616aeb: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v12319;

    // 0x142616b16: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v12185;

    // 0x142616b20: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v12390;

    // 0x142616b31: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v12183;

    // 0x142616b58: cmp r15, r9
    *(bytes<0>*)<sym> = 0x8972a844a0e49355;

    // 0x142616b6c: cmp r15, r11
    *(bytes<0>*)<sym> = 0x8972a844a0e49356;

    // 0x142616b76: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v12488;

    // 0x142616b84: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x46;
    *(uint8_t*)0x7fff001fed0e = 0x45;
    *(uint8_t*)0x7fff001fed0d = 0xd3;
    *(uint8_t*)0x7fff001fed0c = 0x21;
    *(uint8_t*)0x7fff001fed0b = 0x65;
    *(uint8_t*)0x7fff001fed0a = 0x72;
    *(uint8_t*)0x7fff001fed09 = 0xc9;
    *(uint64_t*)0x7fff001fed08 = v12514;

    // 0x142616c49: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v12725;

    // 0x142616cd2: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v12687;

    // 0x142616d20: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v12972;

    // 0x142616d2e: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12999;

    // 0x142616d78: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4cff9a2c95d4e83f;

    // 0x142616e3e: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x5b;
    *(uint8_t*)0x7fff001fedae = 0xa3;
    *(uint8_t*)0x7fff001fedad = 0x83;
    *(uint8_t*)0x7fff001fedac = 0xee;
    *(uint8_t*)0x7fff001fedab = 0xe2;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v12187;

    // 0x142616e47: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13333;

    // 0x142616e72: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x10;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13107;

    // 0x142616ea7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6fa86219df967e8d;

    // 0x142616eba: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13466;

    // 0x142616f14: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t904;
    *(uint8_t*)0x7fff001fedb6 = t905;
    *(uint8_t*)0x7fff001fedb5 = t906;
    *(uint8_t*)0x7fff001fedb4 = t907;
    *(uint8_t*)0x7fff001fedb3 = t908;
    *(uint8_t*)0x7fff001fedb2 = t909;
    *(uint8_t*)0x7fff001fedb1 = t910;
    *(uint64_t*)0x7fff001fedb0 = v13584;

    // 0x142616fe7: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13813;

    // 0x142617005: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t911;
    *(uint8_t*)0x7fff001feda6 = t912;
    *(uint8_t*)0x7fff001feda5 = t913;
    *(uint8_t*)0x7fff001feda4 = t914;
    *(uint8_t*)0x7fff001feda3 = t915;
    *(uint8_t*)0x7fff001feda2 = t916;
    *(uint8_t*)0x7fff001feda1 = t917;
    *(uint64_t*)0x7fff001feda0 = v13651;

    // 0x14261703b: cmp r11, rcx
    *(bytes<0>*)<sym> = t918;

    // 0x14261704e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13933;

    // 0x142617081: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t919;
    *(uint8_t*)0x7fff001fed26 = t920;
    *(uint8_t*)0x7fff001fed25 = t921;
    *(uint8_t*)0x7fff001fed24 = t922;
    *(uint8_t*)0x7fff001fed23 = t923;
    *(uint8_t*)0x7fff001fed22 = t924;
    *(uint8_t*)0x7fff001fed21 = t925;
    *(uint64_t*)0x7fff001fed20 = v14002;

    // 0x142617091: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v13582;

    // 0x142617098: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v13830;

    // 0x1426171c0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14370;

    // 0x1426171cb: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v13586;

    // 0x1426171d6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xd4;
    *(uint8_t*)0x7fff001fed56 = 0x9c;
    *(uint8_t*)0x7fff001fed55 = 0xf3;
    *(uint8_t*)0x7fff001fed54 = 0x9f;
    *(uint8_t*)0x7fff001fed53 = 0xf;
    *(uint8_t*)0x7fff001fed52 = 0xc;
    *(uint8_t*)0x7fff001fed51 = 0x3a;
    *(uint64_t*)0x7fff001fed50 = v14405;

    // 0x1426171e2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t926;
    *(uint8_t*)0x7fff001fedbe = t927;
    *(uint8_t*)0x7fff001fedbd = t928;
    *(uint8_t*)0x7fff001fedbc = t929;
    *(uint8_t*)0x7fff001fedbb = t930;
    *(uint8_t*)0x7fff001fedba = t931;
    *(uint8_t*)0x7fff001fedb9 = t932;
    *(uint64_t*)0x7fff001fedb8 = v14418;

    // 0x1426171eb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14431;

    // 0x1426171fc: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v14446;

    // 0x142617208: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t933;
    *(uint8_t*)0x7fff001fed7e = t934;
    *(uint8_t*)0x7fff001fed7d = t935;
    *(uint8_t*)0x7fff001fed7c = t936;
    *(uint8_t*)0x7fff001fed7b = t937;
    *(uint8_t*)0x7fff001fed7a = t938;
    *(uint8_t*)0x7fff001fed79 = t939;
    *(uint64_t*)0x7fff001fed78 = v14459;

    // 0x142617217: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t940;
    *(uint8_t*)0x7fff001fed4e = t941;
    *(uint8_t*)0x7fff001fed4d = t942;
    *(uint8_t*)0x7fff001fed4c = t943;
    *(uint8_t*)0x7fff001fed4b = t944;
    *(uint8_t*)0x7fff001fed4a = t945;
    *(uint8_t*)0x7fff001fed49 = t946;
    *(uint64_t*)0x7fff001fed48 = v14472;

    // 0x142617226: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t947;
    *(uint8_t*)0x7fff001fed96 = t948;
    *(uint8_t*)0x7fff001fed95 = t949;
    *(uint8_t*)0x7fff001fed94 = t950;
    *(uint8_t*)0x7fff001fed93 = t951;
    *(uint8_t*)0x7fff001fed92 = t952;
    *(uint8_t*)0x7fff001fed91 = t953;
    *(uint64_t*)0x7fff001fed90 = v14485;

    // 0x142617235: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14498;

    // 0x142617244: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x23;
    *(uint8_t*)0x7fff001fed76 = 0xb7;
    *(uint8_t*)0x7fff001fed75 = 0x83;
    *(uint8_t*)0x7fff001fed74 = 0x13;
    *(uint8_t*)0x7fff001fed73 = 0x6;
    *(uint8_t*)0x7fff001fed72 = 0x8a;
    *(uint8_t*)0x7fff001fed71 = 0xcc;
    *(uint64_t*)0x7fff001fed70 = v14511;

    // 0x142617297: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t954;
    *(uint8_t*)0x7fff001fed3e = t955;
    *(uint8_t*)0x7fff001fed3d = t956;
    *(uint8_t*)0x7fff001fed3c = t957;
    *(uint8_t*)0x7fff001fed3b = t958;
    *(uint8_t*)0x7fff001fed3a = t959;
    *(uint8_t*)0x7fff001fed39 = t960;
    *(uint64_t*)0x7fff001fed38 = v14592;

    // 0x1426172c2: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14534;

    // 0x1426172da: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x24;
    *(uint8_t*)0x7fff001fedfe = 0x5c;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0xe8;
    *(uint8_t*)0x7fff001fedfa = 0x19;
    *(uint8_t*)0x7fff001fedf9 = 0x8;
    *(uint64_t*)0x7fff001fedf8 = v14695;

    // 0x142617313: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14772;

    // 0x142617375: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14942;

    // 0x1426173bd: and r11d, 0x658efd
    *(bytes<0>*)<sym> = t961;

    // 0x1426173c4: cmp r9, r10
    *(bytes<0>*)<sym> = t962;

    // 0x1426173c7: adc esi, 0
    *(bytes<0>*)<sym> = t963;

    // 0x1426173cd: cmp r9, r8
    *(bytes<0>*)<sym> = t964;

    // 0x1426173d0: sbb esi, r11d
    *(bytes<0>*)<sym> = t965;

    // 0x1426173d3: add esi, 0x832c77e
    *(bytes<0>*)<sym> = t966;

    // 0x142617420: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15169;

    // 0x142617434: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15211;

    // 0x14261743f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t967;
    *(uint8_t*)0x7fff001fedd6 = t968;
    *(uint8_t*)0x7fff001fedd5 = t969;
    *(uint8_t*)0x7fff001fedd4 = t970;
    *(uint8_t*)0x7fff001fedd3 = t971;
    *(uint8_t*)0x7fff001fedd2 = t972;
    *(uint8_t*)0x7fff001fedd1 = t973;
    *(uint64_t*)0x7fff001fedd0 = v15233;

    // 0x1426174a6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v15336;

    // 0x1426174cb: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t974;
    *(uint8_t*)0x7fff001fed8e = t975;
    *(uint8_t*)0x7fff001fed8d = t976;
    *(uint8_t*)0x7fff001fed8c = t977;
    *(uint8_t*)0x7fff001fed8b = t978;
    *(uint8_t*)0x7fff001fed8a = t979;
    *(uint8_t*)0x7fff001fed89 = t980;
    *(uint64_t*)0x7fff001fed88 = v15404;

    // 0x1426174e0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15441;

    // 0x1426174f9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v15469;

    // 0x142617531: or ebx, ecx
    *(bytes<0>*)<sym> = t981;

    // 0x142617533: cmp r9, rsi
    *(bytes<0>*)<sym> = v15522;

    // 0x142617536: adc edi, ecx
    *(bytes<0>*)<sym> = t982;

    // 0x14261753b: cmp r9, rax
    *(bytes<0>*)<sym> = v15522;

    // 0x14261753e: sbb edi, ebx
    *(bytes<0>*)<sym> = t983;

    // 0x142617552: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15598;

    // 0x142617599: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t984;
    *(uint8_t*)0x7fff001fede6 = t985;
    *(uint8_t*)0x7fff001fede5 = t986;
    *(uint8_t*)0x7fff001fede4 = t987;
    *(uint8_t*)0x7fff001fede3 = t988;
    *(uint8_t*)0x7fff001fede2 = t989;
    *(uint8_t*)0x7fff001fede1 = t990;
    *(uint64_t*)0x7fff001fede0 = v15706;

    // 0x142617678: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x220300000;

    // 0x142617684: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1426176a2: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001fecff = t991;
    *(uint8_t*)0x7fff001fecfe = t992;
    *(uint8_t*)0x7fff001fecfd = t993;
    *(uint8_t*)0x7fff001fecfc = t994;
    *(uint8_t*)0x7fff001fecfb = t995;
    *(uint8_t*)0x7fff001fecfa = t996;
    *(uint8_t*)0x7fff001fecf9 = t997;
    *(uint64_t*)0x7fff001fecf8 = v15986;

    // 0x142617701: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16121;

    // 0x14261775a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t998;
    *(uint8_t*)0x7fff001fedb6 = t999;
    *(uint8_t*)0x7fff001fedb5 = t1000;
    *(uint8_t*)0x7fff001fedb4 = t1001;
    *(uint8_t*)0x7fff001fedb3 = t1002;
    *(uint8_t*)0x7fff001fedb2 = t1003;
    *(uint8_t*)0x7fff001fedb1 = t1004;
    *(uint64_t*)0x7fff001fedb0 = v16225;

    // 0x142617762: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xfffffff9a692c53d;

    // 0x1426177a8: mov qword ptr [r15 + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v16321;

    // 0x14261786b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8ade82cb0f727030;

    // 0x142617879: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x24;
    *(uint8_t*)0x7fff001fee46 = 0x5c;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0xd9;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0x8;
    *(uint64_t*)0x7fff001fee40 = v16572;

    // 0x142617881: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v16587;

    // 0x14261788a: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1005;
    *(uint8_t*)0x7fff001fee76 = t1006;
    *(uint8_t*)0x7fff001fee75 = t1007;
    *(uint8_t*)0x7fff001fee74 = t1008;
    *(uint8_t*)0x7fff001fee73 = t1009;
    *(uint8_t*)0x7fff001fee72 = t1010;
    *(uint8_t*)0x7fff001fee71 = t1011;
    *(uint64_t*)0x7fff001fee70 = v16600;

    // 0x142617896: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v16613;

    // 0x1426178a2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t1012;
    *(uint8_t*)0x7fff001feece = t1013;
    *(uint8_t*)0x7fff001feecd = t1014;
    *(uint8_t*)0x7fff001feecc = t1015;
    *(uint8_t*)0x7fff001feecb = t1016;
    *(uint8_t*)0x7fff001feeca = t1017;
    *(uint8_t*)0x7fff001feec9 = t1018;
    *(uint64_t*)0x7fff001feec8 = v16626;

    // 0x1426178ae: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v16639;

    // 0x1426178ba: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1019;
    *(uint8_t*)0x7fff001fef2e = t1020;
    *(uint8_t*)0x7fff001fef2d = t1021;
    *(uint8_t*)0x7fff001fef2c = t1022;
    *(uint8_t*)0x7fff001fef2b = t1023;
    *(uint8_t*)0x7fff001fef2a = t1024;
    *(uint8_t*)0x7fff001fef29 = t1025;
    *(uint64_t*)0x7fff001fef28 = v16652;

    // 0x1426178c2: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x83;
    *(uint8_t*)0x7fff001fef36 = 0x2c;
    *(uint8_t*)0x7fff001fef35 = 0x77;
    *(uint8_t*)0x7fff001fef34 = 0xeb;
    *(uint8_t*)0x7fff001fef33 = 0xe4;
    *(uint8_t*)0x7fff001fef32 = 0x65;
    *(uint8_t*)0x7fff001fef31 = 0xe0;
    *(uint64_t*)0x7fff001fef30 = v16111;

    // 0x142617907: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t1026;
    *(uint8_t*)0x7fff001fef46 = t1027;
    *(uint8_t*)0x7fff001fef45 = t1028;
    *(uint8_t*)0x7fff001fef44 = t1029;
    *(uint8_t*)0x7fff001fef43 = t1030;
    *(uint8_t*)0x7fff001fef42 = t1031;
    *(uint8_t*)0x7fff001fef41 = t1032;
    *(uint64_t*)0x7fff001fef40 = v16755;

    // 0x14261792c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1033;
    *(uint8_t*)0x7fff001fef96 = t1034;
    *(uint8_t*)0x7fff001fef95 = t1035;
    *(uint8_t*)0x7fff001fef94 = t1036;
    *(uint8_t*)0x7fff001fef93 = t1037;
    *(uint8_t*)0x7fff001fef92 = t1038;
    *(uint8_t*)0x7fff001fef91 = t1039;
    *(uint64_t*)0x7fff001fef90 = v16786;

    // 0x142617970: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16881;

    // 0x1426179ce: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1040;
    *(uint8_t*)0x7fff001fefde = t1041;
    *(uint8_t*)0x7fff001fefdd = t1042;
    *(uint8_t*)0x7fff001fefdc = t1043;
    *(uint8_t*)0x7fff001fefdb = t1044;
    *(uint8_t*)0x7fff001fefda = t1045;
    *(uint8_t*)0x7fff001fefd9 = t1046;
    *(uint64_t*)0x7fff001fefd8 = v16978;

    // 0x1426179e3: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v16999;

    // 0x14038d907: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x14038d90c;

    // 0x14038d914: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x14038d918;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1047;
    *(uint8_t*)0x7fff001feff6 = t1048;
    *(uint8_t*)0x7fff001feff5 = t1049;
    *(uint8_t*)0x7fff001feff4 = t1050;
    *(uint8_t*)0x7fff001feff3 = t1051;
    *(uint8_t*)0x7fff001feff2 = t1052;
    *(uint8_t*)0x7fff001feff1 = t1053;
    *(uint64_t*)0x7fff001feff0 = v17216;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1054;
    *(uint8_t*)0x7fff001fefee = t1055;
    *(uint8_t*)0x7fff001fefed = t1056;
    *(uint8_t*)0x7fff001fefec = t1057;
    *(uint8_t*)0x7fff001fefeb = t1058;
    *(uint8_t*)0x7fff001fefea = t1059;
    *(uint8_t*)0x7fff001fefe9 = t1060;
    *(uint64_t*)0x7fff001fefe8 = v17224;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1061;
    *(uint8_t*)0x7fff001fefe6 = t1062;
    *(uint8_t*)0x7fff001fefe5 = t1063;
    *(uint8_t*)0x7fff001fefe4 = t1064;
    *(uint8_t*)0x7fff001fefe3 = t1065;
    *(uint8_t*)0x7fff001fefe2 = t1066;
    *(uint8_t*)0x7fff001fefe1 = t1067;
    *(uint64_t*)0x7fff001fefe0 = v17256;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1068;
    *(uint8_t*)0x7fff001fefde = t1069;
    *(uint8_t*)0x7fff001fefdd = t1070;
    *(uint8_t*)0x7fff001fefdc = t1071;
    *(uint8_t*)0x7fff001fefdb = t1072;
    *(uint8_t*)0x7fff001fefda = t1073;
    *(uint8_t*)0x7fff001fefd9 = t1074;
    *(uint64_t*)0x7fff001fefd8 = v17254;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xb6bc8a2f05e50e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0xb6bc8a2f05e50e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0xb6bc8a2f05e50e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0xb6bc8a2f05e50e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0xb6bc8a2f05e50e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0xb6bc8a2f05e50e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0xb6bc8a2f05e50e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0xb6bc8a2f05e50e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0xb6bc8a2f05e50e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0xb6bc8a2f05e50e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0xb6bc8a2f05e50e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0xb6bc8a2f05e50e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0xb6bc8a2f05e50e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0xb6bc8a2f05e50e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0xb6bc8a2f05e50e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0xb6bc8a2f05e50e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0xb6bc8a2f05e50e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0xb6bc8a2f05e50e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0xb6bc8a2f05e50e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0xb6bc8a2f05e50e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0xb6bc8a2f05e50e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0xb6bc8a2f05e50e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0xb6bc8a2f05e50e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0xb6bc8a2f05e50e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0xb6bc8a2f05e50e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0xb6bc8a2f05e50e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0xb6bc8a2f05e50e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0xb6bc8a2f05e50e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0xb6bc8a2f05e50e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0xb6bc8a2f05e50e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0xb6bc8a2f05e50e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0xb6bc8a2f05e50e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0xb6bc8a2f05e50e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0xb6bc8a2f05e50e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0xb6bc8a2f05e50e7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0xb6bc8a2f05e50e7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0xb6bc8a2f05e50e80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0xb6bc8a2f05e50e82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0xb6bc8a2f05e50e84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0xb6bc8a2f05e50e86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0xb6bc8a2f05e50e88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;
```
