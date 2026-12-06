# Devirtualized pseudocode — chain driver_1404572f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404572f0` |
| seed | `0x89a9cb62b8d6a54c` |
| insns_emulated | `4000` |
| expected_insns | `959` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1406efb23` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3492 |
| raw mem_writes | 3316 |
| stmts after lifting | 6808 |
| constant-only writes before fold | 4790 |
| constant-only writes after fold  | 4790 |
| byte-stores coalesced | 341 |
| stmts killed by DCE | 3755 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x277
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001febc8
   rip = 0x1406efb27
```

## CSE common sub-expressions

```
    t1 = (v4984 ^ v4980)
    t2 = (v4986 * v4980)
    t3 = (v4997 >> 0x3c)
    t4 = (v5006 >> 0x20)
    t5 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
    t6 = (v5015 ^ v4993)
    t7 = (v5041 * v4980)
    t8 = (v5056 ^ v5054)
    t9 = (v5058 * v5054)
   t10 = (v5069 >> 0x3c)
   t11 = (v5078 >> 0x20)
   t12 = (v5080 >> (zext<64>(extract<7:0>(v5071)) & 0x3f))
   t13 = (v5087 ^ v5065)
   t14 = (v4982 ^ v5101)
   t15 = (v5105 * v5101)
   t16 = (v5116 >> 0x3c)
   t17 = (v5125 >> 0x20)
   t18 = (v5127 >> (zext<64>(extract<7:0>(v5118)) & 0x3f))
   t19 = (v5094 * v5054)
   t20 = (v5134 ^ v5112)
   t21 = (v5145 * v5101)
   t22 = (v5052 ^ v5141)
   t23 = (v5191 + v5173)
   t24 = (v5152 ^ v5141)
   t25 = (v5208 ^ v5201)
   t26 = concat(0x0, ((v5222 == 0) ? 0x1 : 0x0))
   t27 = (v5239 ^ v5237)
   t28 = (v5243 * v5237)
   t29 = (v5254 >> 0x3c)
   t30 = (v5263 >> 0x20)
   t31 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t32 = (v5272 ^ v5250)
   t33 = (v5279 * v5237)
   t34 = (v5286 ^ v5141)
   t35 = (v5297 ^ v5290)
   t36 = concat(0x0, ((v5311 == 0) ? 0x1 : 0x0))
   t37 = (v5306 | v5217)
   t38 = concat(0x0, ((v5338 == 1) ? 0x1 : 0x0))
   t39 = (v5344 ^ v5342)
   t40 = (v5346 * v5342)
   t41 = (v5357 >> 0x3c)
   t42 = (v5366 >> 0x20)
   t43 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
   t44 = (v5375 ^ v5353)
   t45 = (v5410 * v5342)
   t46 = (v5417 ^ v5141)
   t47 = concat(0x0, ((v5443 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v5443 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5462)
   t50 = (v5193 * v5470)
   t51 = (v5569 - v5543)
   t52 = (v5579 + v5543)
   t53 = (v5536 - v5583)
   t54 = (v5610 + v5591)
   t55 = (v5624 ^ v5620)
   t56 = (v5626 * v5620)
   t57 = (v5637 >> 0x3c)
   t58 = (v5646 >> 0x20)
   t59 = (v5648 >> (zext<64>(extract<7:0>(v5639)) & 0x3f))
   t60 = (v5664 ^ v5662)
   t61 = (v5666 * v5662)
   t62 = (v5677 >> 0x3c)
   t63 = (v5686 >> 0x20)
   t64 = (v5688 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
   t65 = (v5655 ^ v5633)
   t66 = (v5702 * v5620)
   t67 = (v5695 ^ v5673)
   t68 = (v5713 * v5662)
   t69 = (v5720 ^ v5709)
   t70 = (v5731 ^ v5724)
   t71 = (v5742 ^ v5740)
   t72 = (v5744 * v5740)
   t73 = (v5755 >> 0x3c)
   t74 = (v5764 >> 0x20)
   t75 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
   t76 = (v5773 ^ v5751)
   t77 = (v5780 * v5740)
   t78 = (v5787 ^ v5709)
   t79 = (v5798 ^ v5791)
   t80 = (v5800 | v5733)
   t81 = (v5622 ^ v5814)
   t82 = (v5816 * v5814)
   t83 = (v5827 >> 0x3c)
   t84 = (v5836 >> 0x20)
   t85 = (v5838 >> (zext<64>(extract<7:0>(v5829)) & 0x3f))
   t86 = (v5845 ^ v5823)
   t87 = (v5852 * v5814)
   t88 = (v5859 ^ v5709)
   t89 = (v5870 ^ v5863)
   t90 = (v5872 | v5807)
   t91 = concat(0x0, ((v5917 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5921)
   t93 = (v5980 - v5583)
   t94 = (v6059 + v5995)
   t95 = zext<?>(v6131)
   t96 = (v6061 * v6132)
   t97 = (v6410 - v5583)
   t98 = (v6425 - v6139)
   t99 = (v6441 + v6433)
  t100 = (v5583 + v2792)
  t101 = (v6459 + v6139)
  t102 = (v6475 + v6467)
  t103 = zext<?>(v6512)
  t104 = zext<?>(v6517)
  t105 = (v6525 >> 0x1d)
  t106 = concat(0x0, ((v6545 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6553)
  t108 = (v6562 << 0x1d)
  t109 = (v6518 | v6564)
  t110 = (v6527 >> 0x3a)
  t111 = concat(extract<63:8>(v6564), ((v6590 == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, (((v6545 == 1) ? 0x1 : 0x0) & ((v6590 == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, ((((v6545 == 1) ? 0x1 : 0x0) & ((v6590 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6578)))
  t114 = (v6609 & v6571)
  t115 = zext<?>(v6619)
  t116 = (v6620 << 0x3a)
  t117 = (v6611 | v6622)
  t118 = (v6638 - v6636)
  t119 = (v6640 + v6648)
  t120 = (v6658 + v6650)
  t121 = (v6650 + v4723)
  t122 = (v6678 | v5313)
  t123 = (v6687 | v6680)
  t124 = (v6738 + v6740)
  t125 = (v6761 | v6700)
  t126 = (v6689 | v6700)
  t127 = (v6795 - v6797)
  t128 = -(v6797)
  t129 = (v6824 - v6807)
  t130 = (v6799 - v6807)
  t131 = (v6918 * v6132)
  t132 = (v6941 - v6926)
  t133 = (v6979 - v6636)
  t134 = (v6981 - v6721)
  t135 = (v7011 + v7009)
  t136 = (v7013 * v6972)
  t137 = (v6770 | v6972)
  t138 = (v6791 | v6972)
  t139 = (v6972 | v6702)
  t140 = (v7057 + v5173)
  t141 = (v7059 * v7067)
  t142 = (v7073 * v7067)
  t143 = (v7079 * v7067)
  t144 = (v7067 * v7085)
  t145 = (v7091 * v7087)
  t146 = (v7093 - v7085)
  t147 = (v7097 + v6629)
  t148 = (v6629 - v7113)
  t149 = (v7115 * v7050)
  t150 = (v7123 + v7113)
  t151 = (v6989 + v7161)
  t152 = (v7021 + v7165)
  t153 = (v7206 + v7202)
  t154 = (v7025 * v7208)
  t155 = (v7222 + v7216)
  t156 = (v7249 * v7251)
  t157 = (v7257 + v7253)
  t158 = (v7259 * v3027)
  t159 = (v7317 * v7251)
  t160 = (v7323 + v7319)
  t161 = (v7348 * v7087)
  t162 = (v7350 + v3066)
  t163 = (v7105 * v7050)
  t164 = (v7362 + v7354)
  t165 = (v7385 * v7251)
  t166 = (v7391 + v7387)
  t167 = (v7416 + v7418)
  t168 = (v7444 + v6926)
  t169 = (v7483 + v7069)
  t170 = (v7510 + v7081)
  t171 = (v7512 * v7050)
  t172 = (v7075 + v3014)
  t173 = (v7524 + v7520)
  t174 = (v7540 + v7532)
  t175 = (v7542 + v6489)
  t176 = zext<?>(v7879)
  t177 = (v8573 ^ v8571)
  t178 = (v8575 * v8571)
  t179 = (v8586 >> 0x3c)
  t180 = (v8595 >> 0x20)
  t181 = (v8597 >> (zext<64>(extract<7:0>(v8588)) & 0x3f))
  t182 = (v8604 ^ v8582)
  t183 = (v8634 * v8571)
  t184 = (v8647 ^ v8645)
  t185 = (v8649 * v8645)
  t186 = (v8660 >> 0x3c)
  t187 = (v8669 >> 0x20)
  t188 = (v8671 >> (zext<64>(extract<7:0>(v8662)) & 0x3f))
  t189 = (v8678 ^ v8656)
  t190 = (v8685 * v8645)
  t191 = (v8641 ^ v8692)
  t192 = (v8707 ^ v8705)
  t193 = (v8720 * v8705)
  t194 = (v8731 >> 0x3c)
  t195 = (v8740 >> 0x20)
  t196 = (v8742 >> (zext<64>(extract<7:0>(v8733)) & 0x3f))
  t197 = (v8756 ^ v8696)
  t198 = (v8749 ^ v8727)
  t199 = (v8765 * v8705)
  t200 = (v8772 ^ v8703)
  t201 = (v8796 ^ v8776)
  t202 = (v8798 | v8758)
  t203 = concat(0x0, ((v8837 == 1) ? 0x1 : 0x0))
  t204 = (v8416 ^ v8841)
  t205 = (v8843 * v8841)
  t206 = (v8854 >> 0x3c)
  t207 = (v8863 >> 0x20)
  t208 = (v8865 >> (zext<64>(extract<7:0>(v8856)) & 0x3f))
  t209 = (v8872 ^ v8850)
  t210 = (v8879 * v8841)
  t211 = (v8886 ^ v8783)
  t212 = concat(0x0, ((v8905 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v9095)
  t214 = (v9153 * v8621)
  t215 = (v9166 + v9113)
  t216 = (v9145 * v9548)
  t217 = (v9540 + v9566)
  t218 = (v11949 & v11951)
  t219 = (0x209 + v11947)
  t220 = (v11960 & v11951)
  t221 = (v11947 >> 0x26)
  t222 = zext<?>(v11984)
  t223 = (v11985 << 0x26)
  t224 = (v11993 | v11962)
  t225 = (v12022 & v12018)
  t226 = (v12033 & v12018)
  t227 = (v12042 - v12044)
  t228 = (v12056 - v12000)
  t229 = (v12058 * v12066)
  t230 = (v12046 + v12068)
  t231 = (v12104 >> 0x2a)
  t232 = zext<?>(v12121)
  t233 = (v12122 << 0x2a)
  t234 = (v12130 | v12035)
  t235 = (v12148 & v11951)
  t236 = (v12144 >> 0x26)
  t237 = zext<?>(v12172)
  t238 = (v12173 << 0x26)
  t239 = (v12181 | v12150)
  t240 = (v12195 - v12188)
  t241 = (v12188 - v12137)
  t242 = (v12197 * v12066)
  t243 = (v12213 + v12205)
  t244 = (v12819 - v12811)
  t245 = (v12829 + v12821)
  t246 = (v12831 + v12068)
  t247 = (v13470 * v13472)
  t248 = (v13474 + v9105)
  t249 = (v13674 * v13472)
  t250 = (v13686 + v13682)
  t251 = (v13725 + v13717)
  t252 = (v13847 ^ v13843)
  t253 = (v13849 * v13843)
  t254 = (v13860 >> 0x3c)
  t255 = (v13869 >> 0x20)
  t256 = (v13871 >> (zext<64>(extract<7:0>(v13862)) & 0x3f))
  t257 = (v13878 ^ v13856)
  t258 = (v13896 ^ v13894)
  t259 = (v13898 * v13894)
  t260 = (v13909 >> 0x3c)
  t261 = (v13918 >> 0x20)
  t262 = (v13920 >> (zext<64>(extract<7:0>(v13911)) & 0x3f))
  t263 = (v13892 * v13843)
  t264 = (v13927 ^ v13905)
  t265 = (v13938 * v13894)
  t266 = (v13951 ^ v13949)
  t267 = (v13953 * v13949)
  t268 = (v13964 >> 0x3c)
  t269 = (v13973 >> 0x20)
  t270 = (v13975 >> (zext<64>(extract<7:0>(v13966)) & 0x3f))
  t271 = (v13982 ^ v13960)
  t272 = (v13989 * v13949)
  t273 = (v13996 ^ v13945)
  t274 = (v14007 ^ v14000)
  t275 = (v14018 ^ v14016)
  t276 = (v14020 * v14016)
  t277 = (v14031 >> 0x3c)
  t278 = (v14040 >> 0x20)
  t279 = (v14042 >> (zext<64>(extract<7:0>(v14033)) & 0x3f))
  t280 = (v14049 ^ v14027)
  t281 = (v14056 * v14016)
  t282 = (v14063 ^ v13945)
  t283 = (v14074 ^ v14067)
  t284 = (v13934 ^ v13945)
  t285 = (v14122 + v14104)
  t286 = (v14076 | v14009)
  t287 = concat(0x0, ((v14144 == 1) ? 0x1 : 0x0))
  t288 = (v14150 ^ v14148)
  t289 = (v14152 * v14148)
  t290 = (v14163 >> 0x3c)
  t291 = (v14172 >> 0x20)
  t292 = (v14174 >> (zext<64>(extract<7:0>(v14165)) & 0x3f))
  t293 = (v14181 ^ v14159)
  t294 = (v14188 * v14148)
  t295 = (v14195 ^ v13945)
  t296 = concat(0x0, ((v14214 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v14222)
  t298 = (v14124 * v14230)
  t299 = (v14294 - v14301)
  t300 = (v14313 + v14305)
  t301 = (v14457 - v14367)
  t302 = (v14754 - v14367)
  t303 = (v14774 ^ v14772)
  t304 = (v14776 * v14772)
  t305 = (v14787 >> 0x3c)
  t306 = (v14796 >> 0x20)
  t307 = (v14798 >> (zext<64>(extract<7:0>(v14789)) & 0x3f))
  t308 = (v14812 + v14764)
  t309 = (v14805 ^ v14783)
  t310 = (v14822 * v14772)
  t311 = (v14829 ^ v8703)
  t312 = (v14833 - v14367)
  t313 = (v14936 ^ v14932)
  t314 = (v14938 * v14932)
  t315 = (v14949 >> 0x3c)
  t316 = (v14958 >> 0x20)
  t317 = (v14960 >> (zext<64>(extract<7:0>(v14951)) & 0x3f))
  t318 = (v14974 + v14924)
  t319 = (v14967 ^ v14945)
  t320 = (v14984 * v14932)
  t321 = (v14997 ^ v14995)
  t322 = (v14999 * v14995)
  t323 = (v15010 >> 0x3c)
  t324 = (v15019 >> 0x20)
  t325 = (v15021 >> (zext<64>(extract<7:0>(v15012)) & 0x3f))
  t326 = (v15028 ^ v15006)
  t327 = (v15035 * v14995)
  t328 = (v15042 ^ v14991)
  t329 = concat(0x0, ((v15092 == 1) ? 0x1 : 0x0))
  t330 = (v15098 ^ v15096)
  t331 = (v15100 * v15096)
  t332 = (v15111 >> 0x3c)
  t333 = (v15120 >> 0x20)
  t334 = (v15122 >> (zext<64>(extract<7:0>(v15113)) & 0x3f))
  t335 = (v15129 ^ v15107)
  t336 = (v15143 * v15096)
  t337 = (v15150 ^ v14991)
  t338 = concat(0x0, ((v15176 == 1) ? 0x1 : 0x0))
  t339 = (v15182 ^ v15180)
  t340 = (v15184 * v15180)
  t341 = (v15195 >> 0x3c)
  t342 = (v15204 >> 0x20)
  t343 = (v15206 >> (zext<64>(extract<7:0>(v15197)) & 0x3f))
  t344 = (v15213 ^ v15191)
  t345 = (v15220 * v15180)
  t346 = (v15227 ^ v14991)
  t347 = concat(0x0, ((v15246 == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v15252)
  t349 = (v14934 ^ v15269)
  t350 = (v15271 * v15269)
  t351 = (v15282 >> 0x3c)
  t352 = (v15291 >> 0x20)
  t353 = (v15293 >> (zext<64>(extract<7:0>(v15284)) & 0x3f))
  t354 = (v15300 ^ v15278)
  t355 = (v15307 * v15269)
  t356 = (v15314 ^ v14991)
  t357 = (v15336 - v14367)
  t358 = (v15378 + v15370)
  t359 = (v14367 + v8907)
  t360 = (v15420 + v15412)
  t361 = (v15466 * v15468)
  t362 = (v15474 * v15468)
  t363 = (v15482 * v15480)
  t364 = (v15484 + v15470)
  t365 = (v15476 * v15464)
  t366 = (v15500 * v15468)
  t367 = (v15468 * v15480)
  t368 = (v15502 + v15496)
  t369 = (v15506 + v15496)
  t370 = (v15745 - v15752)
  t371 = (v15754 + v15762)
  t372 = (v15801 - v15805)
  t373 = (v15815 + v15807)
  t374 = (v15847 ^ v15845)
  t375 = (v15849 * v15845)
  t376 = (v15860 >> 0x3c)
  t377 = (v15869 >> 0x20)
  t378 = (v15871 >> (zext<64>(extract<7:0>(v15862)) & 0x3f))
  t379 = (v15837 + v15762)
  t380 = (v15895 ^ v15893)
  t381 = (v15897 * v15893)
  t382 = (v15908 >> 0x3c)
  t383 = (v15917 >> 0x20)
  t384 = (v15919 >> (zext<64>(extract<7:0>(v15910)) & 0x3f))
  t385 = (v15878 ^ v15856)
  t386 = (v15933 * v15845)
  t387 = (v15926 ^ v15904)
  t388 = (v15944 * v15893)
  t389 = (v15951 ^ v15940)
  t390 = (v15962 ^ v15955)
  t391 = (v15964 * v15971)
  t392 = (v15973 - v15805)
  t393 = (v16009 + v16001)
  t394 = (v16099 * v16092)
  t395 = (v16105 + v16101)
  t396 = (v16107 * v8933)
  t397 = -(v16195)
  t398 = concat(extract<63:8>(v15955), 0x0)
  t399 = concat(extract<63:8>(v22895), 0x0)
  t400 = (v23357 + v16243)
  t401 = (v23369 * v23371)
  t402 = (v23377 * v23371)
  t403 = (v23383 * v23371)
  t404 = (v23551 * v14223)
  t405 = -(v23553)
  t406 = (v23526 - v23553)
  t407 = (v23793 * v23775)
  t408 = (v23787 * v23775)
  t409 = (v23861 * v23775)
  t410 = extract<63:56>(v2048)
  t411 = extract<55:48>(v2048)
  t412 = extract<47:40>(v2048)
  t413 = extract<39:32>(v2048)
  t414 = extract<31:24>(v2048)
  t415 = extract<23:16>(v2048)
  t416 = extract<15:8>(v2048)
  t417 = extract<63:56>(v2050)
  t418 = extract<55:48>(v2050)
  t419 = extract<47:40>(v2050)
  t420 = extract<39:32>(v2050)
  t421 = extract<31:24>(v2050)
  t422 = extract<23:16>(v2050)
  t423 = extract<15:8>(v2050)
  t424 = extract<63:56>(v2054)
  t425 = extract<55:48>(v2054)
  t426 = extract<47:40>(v2054)
  t427 = extract<39:32>(v2054)
  t428 = extract<31:24>(v2054)
  t429 = extract<23:16>(v2054)
  t430 = extract<15:8>(v2054)
  t431 = extract<63:56>(v2058)
  t432 = extract<55:48>(v2058)
  t433 = extract<47:40>(v2058)
  t434 = extract<39:32>(v2058)
  t435 = extract<31:24>(v2058)
  t436 = extract<23:16>(v2058)
  t437 = extract<15:8>(v2058)
  t438 = extract<63:56>(v2056)
  t439 = extract<55:48>(v2056)
  t440 = extract<47:40>(v2056)
  t441 = extract<39:32>(v2056)
  t442 = extract<31:24>(v2056)
  t443 = extract<23:16>(v2056)
  t444 = extract<15:8>(v2056)
  t445 = extract<63:56>(v2051)
  t446 = extract<55:48>(v2051)
  t447 = extract<47:40>(v2051)
  t448 = extract<39:32>(v2051)
  t449 = extract<31:24>(v2051)
  t450 = extract<23:16>(v2051)
  t451 = extract<15:8>(v2051)
  t452 = extract<63:56>(v2053)
  t453 = extract<55:48>(v2053)
  t454 = extract<47:40>(v2053)
  t455 = extract<39:32>(v2053)
  t456 = extract<31:24>(v2053)
  t457 = extract<23:16>(v2053)
  t458 = extract<15:8>(v2053)
  t459 = extract<63:56>(v2055)
  t460 = extract<55:48>(v2055)
  t461 = extract<47:40>(v2055)
  t462 = extract<39:32>(v2055)
  t463 = extract<31:24>(v2055)
  t464 = extract<23:16>(v2055)
  t465 = extract<15:8>(v2055)
  t466 = extract<63:56>(v2057)
  t467 = extract<55:48>(v2057)
  t468 = extract<47:40>(v2057)
  t469 = extract<39:32>(v2057)
  t470 = extract<31:24>(v2057)
  t471 = extract<23:16>(v2057)
  t472 = extract<15:8>(v2057)
  t473 = extract<63:56>(v2403)
  t474 = extract<55:48>(v2403)
  t475 = extract<47:40>(v2403)
  t476 = extract<39:32>(v2403)
  t477 = extract<31:24>(v2403)
  t478 = extract<23:16>(v2403)
  t479 = extract<15:8>(v2403)
  t480 = extract<63:56>(v2059)
  t481 = extract<55:48>(v2059)
  t482 = extract<47:40>(v2059)
  t483 = extract<39:32>(v2059)
  t484 = extract<31:24>(v2059)
  t485 = extract<23:16>(v2059)
  t486 = extract<15:8>(v2059)
  t487 = extract<63:56>(v2049)
  t488 = extract<55:48>(v2049)
  t489 = extract<47:40>(v2049)
  t490 = extract<39:32>(v2049)
  t491 = extract<31:24>(v2049)
  t492 = extract<23:16>(v2049)
  t493 = extract<15:8>(v2049)
  t494 = extract<63:56>(v2805)
  t495 = extract<55:48>(v2805)
  t496 = extract<47:40>(v2805)
  t497 = extract<39:32>(v2805)
  t498 = extract<31:24>(v2805)
  t499 = extract<23:16>(v2805)
  t500 = extract<15:8>(v2805)
  t501 = extract<63:56>(v2818)
  t502 = extract<55:48>(v2818)
  t503 = extract<47:40>(v2818)
  t504 = extract<39:32>(v2818)
  t505 = extract<31:24>(v2818)
  t506 = extract<23:16>(v2818)
  t507 = extract<15:8>(v2818)
  t508 = extract<63:56>(v2984)
  t509 = extract<55:48>(v2984)
  t510 = extract<47:40>(v2984)
  t511 = extract<39:32>(v2984)
  t512 = extract<31:24>(v2984)
  t513 = extract<23:16>(v2984)
  t514 = extract<15:8>(v2984)
  t515 = extract<63:56>(v3001)
  t516 = extract<55:48>(v3001)
  t517 = extract<47:40>(v3001)
  t518 = extract<39:32>(v3001)
  t519 = extract<31:24>(v3001)
  t520 = extract<23:16>(v3001)
  t521 = extract<15:8>(v3001)
  t522 = extract<63:56>(v3027)
  t523 = extract<55:48>(v3027)
  t524 = extract<47:40>(v3027)
  t525 = extract<39:32>(v3027)
  t526 = extract<31:24>(v3027)
  t527 = extract<23:16>(v3027)
  t528 = extract<15:8>(v3027)
  t529 = extract<63:56>(v3066)
  t530 = extract<55:48>(v3066)
  t531 = extract<47:40>(v3066)
  t532 = extract<39:32>(v3066)
  t533 = extract<31:24>(v3066)
  t534 = extract<23:16>(v3066)
  t535 = extract<15:8>(v3066)
  t536 = extract<63:56>(v3092)
  t537 = extract<55:48>(v3092)
  t538 = extract<47:40>(v3092)
  t539 = extract<39:32>(v3092)
  t540 = extract<31:24>(v3092)
  t541 = extract<23:16>(v3092)
  t542 = extract<15:8>(v3092)
  t543 = extract<63:56>(v3105)
  t544 = extract<55:48>(v3105)
  t545 = extract<47:40>(v3105)
  t546 = extract<39:32>(v3105)
  t547 = extract<31:24>(v3105)
  t548 = extract<23:16>(v3105)
  t549 = extract<15:8>(v3105)
  t550 = extract<63:56>(v5173)
  t551 = extract<55:48>(v5173)
  t552 = extract<47:40>(v5173)
  t553 = extract<39:32>(v5173)
  t554 = extract<31:24>(v5173)
  t555 = extract<23:16>(v5173)
  t556 = extract<15:8>(v5173)
  t557 = (v5421 - v5428)
  t558 = (extract<31:0>(v5460) & extract<31:0>(v5340))
  t559 = extract<63:56>(v5463)
  t560 = extract<55:48>(v5463)
  t561 = extract<47:40>(v5463)
  t562 = extract<39:32>(v5463)
  t563 = extract<31:24>(v5462)
  t564 = extract<23:16>(v5462)
  t565 = extract<15:8>(v5462)
  t566 = extract<31:0>(v5919)
  t567 = (v5921 & 0x1)
  t568 = extract<63:56>(v6489)
  t569 = extract<55:48>(v6489)
  t570 = extract<47:40>(v6489)
  t571 = extract<39:32>(v6489)
  t572 = extract<31:24>(v6489)
  t573 = extract<23:16>(v6489)
  t574 = extract<15:8>(v6489)
  t575 = extract<31:0>((v6510 + v6508))
  t576 = (v6512 & 0x1fffffff)
  t577 = (v6517 - 0x277)
  t578 = (extract<31:0>(v6529) + extract<31:0>(v6551))
  t579 = (v6553 & 0x1fffffff)
  t580 = ((((v6545 == 1) ? 0x1 : 0x0) & ((v6590 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6578))
  t581 = zext<?>(v6618)
  t582 = extract<63:56>(v6742)
  t583 = extract<55:48>(v6742)
  t584 = extract<47:40>(v6742)
  t585 = extract<39:32>(v6742)
  t586 = extract<31:24>(v6742)
  t587 = extract<23:16>(v6742)
  t588 = extract<15:8>(v6742)
  t589 = extract<63:56>(v6807)
  t590 = extract<55:48>(v6807)
  t591 = extract<47:40>(v6807)
  t592 = extract<39:32>(v6807)
  t593 = extract<31:24>(v6807)
  t594 = extract<23:16>(v6807)
  t595 = extract<15:8>(v6807)
  t596 = extract<63:56>(v6926)
  t597 = extract<55:48>(v6926)
  t598 = extract<47:40>(v6926)
  t599 = extract<39:32>(v6926)
  t600 = extract<31:24>(v6926)
  t601 = extract<23:16>(v6926)
  t602 = extract<15:8>(v6926)
  t603 = extract<63:56>(v7032)
  t604 = extract<55:48>(v7032)
  t605 = extract<47:40>(v7032)
  t606 = extract<39:32>(v7032)
  t607 = extract<31:24>(v7032)
  t608 = extract<23:16>(v7032)
  t609 = extract<15:8>(v7032)
  t610 = extract<63:56>(v7137)
  t611 = extract<55:48>(v7137)
  t612 = extract<47:40>(v7137)
  t613 = extract<39:32>(v7137)
  t614 = extract<31:24>(v7137)
  t615 = extract<23:16>(v7137)
  t616 = extract<15:8>(v7137)
  t617 = extract<63:56>(v7127)
  t618 = extract<55:48>(v7127)
  t619 = extract<47:40>(v7127)
  t620 = extract<39:32>(v7127)
  t621 = extract<31:24>(v7127)
  t622 = extract<23:16>(v7127)
  t623 = extract<15:8>(v7127)
  t624 = extract<63:56>(v7173)
  t625 = extract<55:48>(v7173)
  t626 = extract<47:40>(v7173)
  t627 = extract<39:32>(v7173)
  t628 = extract<31:24>(v7173)
  t629 = extract<23:16>(v7173)
  t630 = extract<15:8>(v7173)
  t631 = extract<63:56>(v7230)
  t632 = extract<55:48>(v7230)
  t633 = extract<47:40>(v7230)
  t634 = extract<39:32>(v7230)
  t635 = extract<31:24>(v7230)
  t636 = extract<23:16>(v7230)
  t637 = extract<15:8>(v7230)
  t638 = extract<63:56>(v7267)
  t639 = extract<55:48>(v7267)
  t640 = extract<47:40>(v7267)
  t641 = extract<39:32>(v7267)
  t642 = extract<31:24>(v7267)
  t643 = extract<23:16>(v7267)
  t644 = extract<15:8>(v7267)
  t645 = extract<63:56>(v7366)
  t646 = extract<55:48>(v7366)
  t647 = extract<47:40>(v7366)
  t648 = extract<39:32>(v7366)
  t649 = extract<31:24>(v7366)
  t650 = extract<23:16>(v7366)
  t651 = extract<15:8>(v7366)
  t652 = extract<63:56>(v7462)
  t653 = extract<55:48>(v7462)
  t654 = extract<47:40>(v7462)
  t655 = extract<39:32>(v7462)
  t656 = extract<31:24>(v7462)
  t657 = extract<23:16>(v7462)
  t658 = extract<15:8>(v7462)
  t659 = extract<63:56>(v7491)
  t660 = extract<55:48>(v7491)
  t661 = extract<47:40>(v7491)
  t662 = extract<39:32>(v7491)
  t663 = extract<31:24>(v7491)
  t664 = extract<23:16>(v7491)
  t665 = extract<15:8>(v7491)
  t666 = (v7590 - 0x8)
  t667 = extract<63:56>(v7584)
  t668 = extract<55:48>(v7584)
  t669 = extract<47:40>(v7584)
  t670 = extract<39:32>(v7584)
  t671 = extract<31:24>(v7584)
  t672 = extract<23:16>(v7584)
  t673 = extract<15:8>(v7584)
  t674 = extract<63:56>(v7590)
  t675 = extract<55:48>(v7590)
  t676 = extract<47:40>(v7590)
  t677 = extract<39:32>(v7590)
  t678 = extract<31:24>(v7590)
  t679 = extract<23:16>(v7590)
  t680 = extract<15:8>(v7590)
  t681 = extract<63:56>(v7596)
  t682 = extract<55:48>(v7596)
  t683 = extract<47:40>(v7596)
  t684 = extract<39:32>(v7596)
  t685 = extract<31:24>(v7596)
  t686 = extract<23:16>(v7596)
  t687 = extract<15:8>(v7596)
  t688 = extract<63:56>(v7604)
  t689 = extract<55:48>(v7604)
  t690 = extract<47:40>(v7604)
  t691 = extract<39:32>(v7604)
  t692 = extract<31:24>(v7604)
  t693 = extract<23:16>(v7604)
  t694 = extract<15:8>(v7604)
  t695 = extract<63:56>(v7662)
  t696 = extract<55:48>(v7662)
  t697 = extract<47:40>(v7662)
  t698 = extract<39:32>(v7662)
  t699 = extract<31:24>(v7662)
  t700 = extract<23:16>(v7662)
  t701 = extract<15:8>(v7662)
  t702 = extract<63:56>(zext<?>(v7879))
  t703 = extract<55:48>(zext<?>(v7879))
  t704 = extract<47:40>(zext<?>(v7879))
  t705 = extract<39:32>(zext<?>(v7879))
  t706 = extract<31:24>(zext<?>(v7879))
  t707 = extract<23:16>(zext<?>(v7879))
  t708 = extract<15:8>(v7879)
  t709 = extract<63:56>(v7891)
  t710 = extract<55:48>(v7891)
  t711 = extract<47:40>(v7891)
  t712 = extract<39:32>(v7891)
  t713 = extract<31:24>(v7891)
  t714 = extract<23:16>(v7891)
  t715 = extract<63:56>(v7905)
  t716 = extract<55:48>(v7905)
  t717 = extract<47:40>(v7905)
  t718 = extract<39:32>(v7905)
  t719 = extract<31:24>(v7905)
  t720 = extract<23:16>(v7905)
  t721 = extract<15:8>(v7905)
  t722 = extract<63:56>(v7952)
  t723 = extract<55:48>(v7952)
  t724 = extract<47:40>(v7952)
  t725 = extract<39:32>(v7952)
  t726 = extract<31:24>(v7952)
  t727 = extract<23:16>(v7952)
  t728 = extract<15:8>(v7952)
  t729 = extract<63:56>(v7634)
  t730 = extract<55:48>(v7634)
  t731 = extract<47:40>(v7634)
  t732 = extract<39:32>(v7634)
  t733 = extract<31:24>(v7634)
  t734 = extract<23:16>(v7634)
  t735 = extract<15:8>(v7634)
  t736 = extract<63:56>(v7614)
  t737 = extract<55:48>(v7614)
  t738 = extract<47:40>(v7614)
  t739 = extract<39:32>(v7614)
  t740 = extract<31:24>(v7614)
  t741 = extract<23:16>(v7614)
  t742 = extract<15:8>(v7614)
  t743 = extract<63:56>(v8030)
  t744 = extract<55:48>(v8030)
  t745 = extract<47:40>(v8030)
  t746 = extract<39:32>(v8030)
  t747 = extract<31:24>(v8030)
  t748 = extract<23:16>(v8030)
  t749 = extract<15:8>(v8030)
  t750 = extract<63:56>(v7618)
  t751 = extract<55:48>(v7618)
  t752 = extract<47:40>(v7618)
  t753 = extract<39:32>(v7618)
  t754 = extract<31:24>(v7618)
  t755 = extract<23:16>(v7618)
  t756 = extract<15:8>(v7618)
  t757 = extract<63:56>(v7620)
  t758 = extract<55:48>(v7620)
  t759 = extract<47:40>(v7620)
  t760 = extract<39:32>(v7620)
  t761 = extract<31:24>(v7620)
  t762 = extract<23:16>(v7620)
  t763 = extract<15:8>(v7620)
  t764 = extract<63:56>(v7626)
  t765 = extract<55:48>(v7626)
  t766 = extract<47:40>(v7626)
  t767 = extract<39:32>(v7626)
  t768 = extract<31:24>(v7626)
  t769 = extract<23:16>(v7626)
  t770 = extract<15:8>(v7626)
  t771 = extract<63:56>(v8027)
  t772 = extract<55:48>(v8027)
  t773 = extract<47:40>(v8027)
  t774 = extract<39:32>(v8027)
  t775 = extract<31:24>(v8027)
  t776 = extract<23:16>(v8027)
  t777 = extract<15:8>(v8027)
  t778 = extract<63:56>(v7636)
  t779 = extract<55:48>(v7636)
  t780 = extract<47:40>(v7636)
  t781 = extract<39:32>(v7636)
  t782 = extract<31:24>(v7636)
  t783 = extract<23:16>(v7636)
  t784 = extract<15:8>(v7636)
  t785 = extract<63:56>(v7640)
  t786 = extract<55:48>(v7640)
  t787 = extract<47:40>(v7640)
  t788 = extract<39:32>(v7640)
  t789 = extract<31:24>(v7640)
  t790 = extract<23:16>(v7640)
  t791 = extract<15:8>(v7640)
  t792 = extract<63:56>(v8416)
  t793 = extract<55:48>(v8416)
  t794 = extract<47:40>(v8416)
  t795 = extract<39:32>(v8416)
  t796 = extract<31:24>(v8416)
  t797 = extract<23:16>(v8416)
  t798 = extract<15:8>(v8416)
  t799 = extract<63:56>(v8703)
  t800 = extract<55:48>(v8703)
  t801 = extract<47:40>(v8703)
  t802 = extract<39:32>(v8703)
  t803 = extract<31:24>(v8703)
  t804 = extract<23:16>(v8703)
  t805 = extract<15:8>(v8703)
  t806 = (v8890 - v8897)
  t807 = extract<63:56>(v8920)
  t808 = extract<55:48>(v8920)
  t809 = extract<47:40>(v8920)
  t810 = extract<39:32>(v8920)
  t811 = extract<31:24>(v8920)
  t812 = extract<23:16>(v8920)
  t813 = extract<15:8>(v8920)
  t814 = extract<63:56>(v8933)
  t815 = extract<55:48>(v8933)
  t816 = extract<47:40>(v8933)
  t817 = extract<39:32>(v8933)
  t818 = extract<31:24>(v8933)
  t819 = extract<23:16>(v8933)
  t820 = extract<15:8>(v8933)
  t821 = extract<63:56>(v8946)
  t822 = extract<55:48>(v8946)
  t823 = extract<47:40>(v8946)
  t824 = extract<39:32>(v8946)
  t825 = extract<31:24>(v8946)
  t826 = extract<23:16>(v8946)
  t827 = extract<15:8>(v8946)
  t828 = extract<63:56>(v8972)
  t829 = extract<55:48>(v8972)
  t830 = extract<47:40>(v8972)
  t831 = extract<39:32>(v8972)
  t832 = extract<31:24>(v8972)
  t833 = extract<23:16>(v8972)
  t834 = extract<15:8>(v8972)
  t835 = extract<63:56>(v8985)
  t836 = extract<55:48>(v8985)
  t837 = extract<47:40>(v8985)
  t838 = extract<39:32>(v8985)
  t839 = extract<31:24>(v8985)
  t840 = extract<23:16>(v8985)
  t841 = extract<15:8>(v8985)
  t842 = extract<63:56>(v8998)
  t843 = extract<55:48>(v8998)
  t844 = extract<47:40>(v8998)
  t845 = extract<39:32>(v8998)
  t846 = extract<31:24>(v8998)
  t847 = extract<23:16>(v8998)
  t848 = extract<15:8>(v8998)
  t849 = extract<63:56>(v9024)
  t850 = extract<55:48>(v9024)
  t851 = extract<47:40>(v9024)
  t852 = extract<39:32>(v9024)
  t853 = extract<31:24>(v9024)
  t854 = extract<23:16>(v9024)
  t855 = extract<15:8>(v9024)
  t856 = extract<63:56>(v9050)
  t857 = extract<55:48>(v9050)
  t858 = extract<47:40>(v9050)
  t859 = extract<39:32>(v9050)
  t860 = extract<31:24>(v9050)
  t861 = extract<23:16>(v9050)
  t862 = extract<15:8>(v9050)
  t863 = extract<63:56>(v9063)
  t864 = extract<55:48>(v9063)
  t865 = extract<47:40>(v9063)
  t866 = extract<39:32>(v9063)
  t867 = extract<31:24>(v9063)
  t868 = extract<23:16>(v9063)
  t869 = extract<15:8>(v9063)
  t870 = (extract<31:0>(v9093) & extract<31:0>(v8839))
  t871 = extract<63:56>(v9096)
  t872 = extract<55:48>(v9096)
  t873 = extract<47:40>(v9096)
  t874 = extract<39:32>(v9096)
  t875 = extract<31:24>(v9095)
  t876 = extract<23:16>(v9095)
  t877 = extract<15:8>(v9095)
  t878 = extract<63:56>(v9548)
  t879 = extract<55:48>(v9548)
  t880 = extract<47:40>(v9548)
  t881 = extract<39:32>(v9548)
  t882 = (v11962 - v11953)
  t883 = (extract<31:0>(v11969) + zext<?>(v11978))
  t884 = extract<63:56>(v12000)
  t885 = extract<55:48>(v12000)
  t886 = extract<47:40>(v12000)
  t887 = extract<39:32>(v12000)
  t888 = extract<31:24>(v12000)
  t889 = extract<23:16>(v12000)
  t890 = extract<15:8>(v12000)
  t891 = extract<63:56>(v12068)
  t892 = extract<55:48>(v12068)
  t893 = extract<47:40>(v12068)
  t894 = extract<39:32>(v12068)
  t895 = extract<31:24>(v12068)
  t896 = extract<23:16>(v12068)
  t897 = extract<15:8>(v12068)
  t898 = extract<31:0>(v12106)
  t899 = (extract<31:0>(v12157) + zext<?>(v12166))
  t900 = extract<63:56>(v14104)
  t901 = extract<55:48>(v14104)
  t902 = extract<47:40>(v14104)
  t903 = extract<39:32>(v14104)
  t904 = extract<31:24>(v14104)
  t905 = extract<23:16>(v14104)
  t906 = extract<15:8>(v14104)
  t907 = (v14199 - v14206)
  t908 = (extract<31:0>(v14220) & extract<31:0>(v14146))
  t909 = extract<63:56>(v14223)
  t910 = extract<55:48>(v14223)
  t911 = extract<47:40>(v14223)
  t912 = extract<39:32>(v14223)
  t913 = extract<31:24>(v14222)
  t914 = extract<23:16>(v14222)
  t915 = extract<15:8>(v14222)
  t916 = extract<63:56>(v14833)
  t917 = extract<55:48>(v14833)
  t918 = extract<47:40>(v14833)
  t919 = extract<39:32>(v14833)
  t920 = extract<31:24>(v14833)
  t921 = extract<23:16>(v14833)
  t922 = extract<15:8>(v14833)
  t923 = (v15070 - v15077)
  t924 = (v15154 - v15161)
  t925 = (v15231 - v15238)
  t926 = (extract<31:0>(v15250) & extract<31:0>(v15178))
  t927 = extract<63:56>(v15318)
  t928 = extract<55:48>(v15318)
  t929 = extract<47:40>(v15318)
  t930 = extract<39:32>(v15318)
  t931 = extract<31:24>(v15318)
  t932 = extract<23:16>(v15318)
  t933 = extract<15:8>(v15318)
  t934 = extract<63:56>(v15445)
  t935 = extract<55:48>(v15445)
  t936 = extract<47:40>(v15445)
  t937 = extract<39:32>(v15445)
  t938 = extract<31:24>(v15445)
  t939 = extract<23:16>(v15445)
  t940 = extract<15:8>(v15445)
  t941 = extract<63:56>(v15651)
  t942 = extract<55:48>(v15651)
  t943 = extract<47:40>(v15651)
  t944 = extract<39:32>(v15651)
  t945 = extract<31:24>(v15651)
  t946 = extract<23:16>(v15651)
  t947 = extract<15:8>(v15651)
  t948 = extract<63:56>(v16059)
  t949 = extract<55:48>(v16059)
  t950 = extract<47:40>(v16059)
  t951 = extract<39:32>(v16059)
  t952 = extract<31:24>(v16059)
  t953 = extract<23:16>(v16059)
  t954 = extract<15:8>(v16059)
  t955 = extract<63:56>(v16115)
  t956 = extract<55:48>(v16115)
  t957 = extract<47:40>(v16115)
  t958 = extract<39:32>(v16115)
  t959 = extract<31:24>(v16115)
  t960 = extract<23:16>(v16115)
  t961 = extract<15:8>(v16115)
  t962 = extract<63:56>(v16224)
  t963 = extract<55:48>(v16224)
  t964 = extract<47:40>(v16224)
  t965 = extract<39:32>(v16224)
  t966 = extract<31:24>(v16224)
  t967 = extract<23:16>(v16224)
  t968 = extract<15:8>(v16224)
  t969 = extract<63:56>(v16243)
  t970 = extract<55:48>(v16243)
  t971 = extract<47:40>(v16243)
  t972 = extract<39:32>(v16243)
  t973 = extract<31:24>(v16243)
  t974 = extract<23:16>(v16243)
  t975 = extract<15:8>(v16243)
  t976 = extract<63:56>(v22856)
  t977 = extract<55:48>(v22856)
  t978 = extract<47:40>(v22856)
  t979 = extract<39:32>(v22856)
  t980 = extract<31:24>(v22856)
  t981 = extract<23:16>(v22856)
  t982 = extract<15:8>(v22856)
  t983 = extract<63:56>(v22869)
  t984 = extract<55:48>(v22869)
  t985 = extract<47:40>(v22869)
  t986 = extract<39:32>(v22869)
  t987 = extract<31:24>(v22869)
  t988 = extract<23:16>(v22869)
  t989 = extract<15:8>(v22869)
  t990 = extract<63:56>(v22882)
  t991 = extract<55:48>(v22882)
  t992 = extract<47:40>(v22882)
  t993 = extract<39:32>(v22882)
  t994 = extract<31:24>(v22882)
  t995 = extract<23:16>(v22882)
  t996 = extract<15:8>(v22882)
  t997 = extract<63:56>(v22895)
  t998 = extract<55:48>(v22895)
  t999 = extract<47:40>(v22895)
  t1000 = extract<39:32>(v22895)
  t1001 = extract<31:24>(v22895)
  t1002 = extract<23:16>(v22895)
  t1003 = extract<15:8>(v22895)
  t1004 = extract<63:56>(v23495)
  t1005 = extract<55:48>(v23495)
  t1006 = extract<47:40>(v23495)
  t1007 = extract<39:32>(v23495)
  t1008 = extract<31:24>(v23495)
  t1009 = extract<23:16>(v23495)
  t1010 = extract<15:8>(v23495)
  t1011 = extract<63:56>(v23605)
  t1012 = extract<55:48>(v23605)
  t1013 = extract<47:40>(v23605)
  t1014 = extract<39:32>(v23605)
  t1015 = extract<31:24>(v23605)
  t1016 = extract<23:16>(v23605)
  t1017 = extract<15:8>(v23605)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142389a99: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141feb29a: mov rbp, rsp
    rbp = v2770;

    // 0x141feb2a4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141feb2af: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141feb2bb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141feb2c4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141feb2d3: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141feb2ed: mov r9, rdx
    r9 = v2863;

    // 0x141feb309: mov rcx, rsi
    rcx = v2831;

    // 0x141feb34e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141feb357: imul rcx, r9
    rcx = v2931;

    // 0x141feb35b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141feb36a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141feb379: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141feb388: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141feb3a6: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141feb3c1: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141feb3cd: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141feb3e8: mov r8, rax
    r8 = v3118;

    // 0x141feb3eb: xor r8, r9
    r8 = v3120;

    // 0x141feb3f2: mov rcx, r8
    rcx = v3131;

    // 0x141feb3f9: mov rdi, r8
    rdi = v3131;

    // 0x141feb410: mov r11, rax
    r11 = v3118;

    // 0x141feb413: xor r11, r10
    r11 = v3167;

    // 0x141feb41a: mov rcx, r11
    rcx = v3178;

    // 0x141feb421: mov r8, r11
    r8 = v3178;

    // 0x141feb439: mov rbx, r8
    rbx = v3218;

    // 0x141feb45a: mov r9, rax
    r9 = v3118;

    // 0x141feb45d: xor r9, rdi
    r9 = v3249;

    // 0x141feb464: mov rcx, r9
    rcx = v3260;

    // 0x141feb46b: mov r11, r9
    r11 = v3260;

    // 0x141feb49a: mov r11, rax
    r11 = v3118;

    // 0x141feb49d: xor r11, r9
    r11 = v3327;

    // 0x141feb4a4: mov rcx, r11
    rcx = v3338;

    // 0x141feb4ab: mov r14, r11
    r14 = v3338;

    // 0x141feb4e3: mov r14, rax
    r14 = v3118;

    // 0x141feb4e6: xor r14, r11
    r14 = v3417;

    // 0x141feb4ed: mov rcx, r14
    rcx = v3428;

    // 0x141feb4f4: mov r10, r14
    r10 = v3428;

    // 0x141feb50f: mov r15, rax
    r15 = v3118;

    // 0x141feb512: xor r15, r14
    r15 = v3468;

    // 0x141feb519: mov rcx, r15
    rcx = v3479;

    // 0x141feb520: mov r11, r15
    r11 = v3479;

    // 0x141feb54b: mov r15, rax
    r15 = v3118;

    // 0x141feb54e: xor r15, r10
    r15 = v3535;

    // 0x141feb555: mov rcx, r15
    rcx = v3546;

    // 0x141feb55c: mov r13, r15
    r13 = v3546;

    // 0x141feb598: mov r15, rax
    r15 = v3118;

    // 0x141feb59b: xor r15, r14
    r15 = v3629;

    // 0x141feb5a2: mov rcx, r15
    rcx = v3640;

    // 0x141feb5a9: mov r13, r15
    r13 = v3640;

    // 0x141feb5d9: or r9, rcx
    r9 = v3415;

    // 0x141feb5dc: imul r9, rsi
    r9 = v2976;

    // 0x141feb5e0: mov r14, qword ptr [rbp - 0x20]
    r14 = v2902;

    // 0x141feb601: mov r11, qword ptr [rbp - 8]
    r11 = v2844;

    // 0x141feb60f: mov r10, qword ptr [rbp - 0x88]
    r10 = v2831;

    // 0x141feb629: mov r10, qword ptr [rbp - 0x28]
    r10 = v2863;

    // 0x141feb62d: imul rcx, r10
    rcx = v3750;

    // 0x141feb64b: add r9, rsi
    r9 = v3807;

    // 0x141feb658: mov rdi, r11
    rdi = v3760;

    // 0x141feb661: mov r11, r14
    r11 = v3730;

    // 0x141feb671: imul r9, r10
    r9 = v3853;

    // 0x141feb675: imul rsi, r10
    rsi = v3884;

    // 0x141feb6a3: add r10, rdx
    r10 = v3933;

    // 0x141feb720: mov r15, rsi
    r15 = v4145;

    // 0x141feb723: xor r15, r14
    r15 = v4147;

    // 0x141feb72a: mov rcx, r15
    rcx = v4158;

    // 0x141feb731: mov rdi, r15
    rdi = v4158;

    // 0x141feb73e: imul rax, r10
    rax = v3954;

    // 0x141feb753: mov r14, rsi
    r14 = v4145;

    // 0x141feb756: xor r14, rbx
    r14 = v4204;

    // 0x141feb75d: mov rcx, r14
    rcx = v4215;

    // 0x141feb764: mov r10, r14
    r10 = v4215;

    // 0x141feb76b: shr r10, cl
    r10 = v4230;

    // 0x141feb782: mov r14, rsi
    r14 = v4145;

    // 0x141feb785: xor r14, rbx
    r14 = v4262;

    // 0x141feb78c: mov rcx, r14
    rcx = v4273;

    // 0x141feb793: mov r15, r14
    r15 = v4273;

    // 0x141feb7ce: mov r14, rsi
    r14 = v4145;

    // 0x141feb7d1: xor r14, rbx
    r14 = v4345;

    // 0x141feb7d8: mov rcx, r14
    rcx = v4356;

    // 0x141feb7df: mov r15, r14
    r15 = v4356;

    // 0x141feb800: add rdx, rsi
    rdx = v3933;

    // 0x141feb809: mov rdi, rsi
    rdi = v4145;

    // 0x141feb810: mov r10, rsi
    r10 = v4145;

    // 0x141feb8a1: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3118;

    // 0x141feb8a5: mov r10, rbx
    r10 = v4683;

    // 0x141feb8a8: xor r10, rdi
    r10 = v4681;

    // 0x141feb8af: mov rcx, r10
    rcx = v4694;

    // 0x141feb8b6: mov rsi, r10
    rsi = v4694;

    // 0x141feb8c0: imul r8, rdx
    r8 = v4412;

    // 0x141feb8dc: mov rdi, rbx
    rdi = v4683;

    // 0x141feb8df: mov r13, rbx
    r13 = v4683;

    // 0x141feb8e2: xor rdi, rdx
    rdi = v4749;

    // 0x141feb8e9: mov rcx, rdi
    rcx = v4762;

    // 0x141feb8f0: mov r10, rdi
    r10 = v4762;

    // 0x141feb918: mov rsi, r8
    rsi = v4723;

    // 0x141feb92a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3913;

    // 0x141feb934: sub rcx, rsi
    rcx = v4864;

    // 0x141feb944: add rsi, rax
    rsi = v4189;

    // 0x141feb95c: add rsi, rdx
    rsi = v4906;

    // 0x141feb969: mov rdx, qword ptr [rbp - 8]
    rdx = v2844;

    // 0x141feb980: mov r11, rax
    r11 = v4949;

    // 0x141feb9a1: mov r8, rcx
    r8 = v4970;

    // 0x141feb9ae: mov r10, qword ptr [rbp - 0x40]
    r10 = v2984;

    // 0x141feb9b2: mov rdi, r10
    rdi = v4982;

    // 0x141feb9b5: xor rdi, rdx
    rdi = t1;

    // 0x141feb9b8: imul rdi, rdx
    rdi = t2;

    // 0x141feb9bc: mov rcx, rdi
    rcx = v4993;

    // 0x141feb9bf: shr rcx, 0x3c
    rcx = t3;

    // 0x141feb9c3: mov rbx, rdi
    rbx = v4993;

    // 0x141feb9c6: shr rbx, 0x20
    rbx = t4;

    // 0x141feb9ca: shr rbx, cl
    rbx = t5;

    // 0x141feb9d7: xor rbx, rdi
    rbx = t6;

    // 0x141feb9da: imul rbx, rdx
    rbx = t7;

    // 0x141feb9de: mov r15, rbx
    r15 = v5048;

    // 0x141feb9eb: mov rdi, r10
    rdi = v4982;

    // 0x141feb9ee: xor rdi, rdx
    rdi = t8;

    // 0x141feb9f1: imul rdi, rdx
    rdi = t9;

    // 0x141feb9f5: mov rcx, rdi
    rcx = v5065;

    // 0x141feb9f8: shr rcx, 0x3c
    rcx = t10;

    // 0x141feb9fc: mov rax, rdi
    rax = v5065;

    // 0x141feb9ff: shr rax, 0x20
    rax = t11;

    // 0x141feba03: shr rax, cl
    rax = t12;

    // 0x141feba06: xor rax, rdi
    rax = t13;

    // 0x141feba13: mov r14, r10
    r14 = v4982;

    // 0x141feba16: xor r10, rdi
    r10 = t14;

    // 0x141feba19: imul r10, rdi
    r10 = t15;

    // 0x141feba1d: mov rcx, r10
    rcx = v5112;

    // 0x141feba20: shr rcx, 0x3c
    rcx = t16;

    // 0x141feba24: mov rbx, r10
    rbx = v5112;

    // 0x141feba27: shr rbx, 0x20
    rbx = t17;

    // 0x141feba2b: shr rbx, cl
    rbx = t18;

    // 0x141feba2e: imul rax, rdx
    rax = t19;

    // 0x141feba32: xor rbx, r10
    rbx = t20;

    // 0x141feba35: imul rbx, rdi
    rbx = t21;

    // 0x141feba39: mov r8, qword ptr [rbp - 0x28]
    r8 = v2863;

    // 0x141feba3d: imul r11, r8
    r11 = v4957;

    // 0x141feba48: xor r15, rax
    r15 = t22;

    // 0x141feba5c: add rdx, r15
    rdx = t23;

    // 0x141feba5f: xor rbx, rax
    rbx = t24;

    // 0x141feba6e: xor r10, rbx
    r10 = t25;

    // 0x141feba71: setne cl
    rcx = t26;

    // 0x141feba82: mov rbx, r14
    rbx = v5103;

    // 0x141feba85: mov r15, r14
    r15 = v5103;

    // 0x141feba88: xor rbx, rdi
    rbx = t27;

    // 0x141feba8b: imul rbx, rdi
    rbx = t28;

    // 0x141feba8f: mov rcx, rbx
    rcx = v5250;

    // 0x141feba92: shr rcx, 0x3c
    rcx = t29;

    // 0x141feba96: mov r14, rbx
    r14 = v5250;

    // 0x141feba99: shr r14, 0x20
    r14 = t30;

    // 0x141feba9d: shr r14, cl
    r14 = t31;

    // 0x141febaa0: xor r14, rbx
    r14 = t32;

    // 0x141febaa3: imul r14, rdi
    r14 = t33;

    // 0x141febaa7: xor r14, rax
    r14 = t34;

    // 0x141febab6: xor rcx, r14
    rcx = t35;

    // 0x141febab9: setne dil
    rdi = t36;

    // 0x141febac6: or rcx, r10
    rcx = t37;

    // 0x141febac9: sete dil
    rdi = t38;

    // 0x141febad7: mov rbx, r15
    rbx = v5241;

    // 0x141febada: xor rbx, r10
    rbx = t39;

    // 0x141febadd: imul rbx, r10
    rbx = t40;

    // 0x141febae1: mov rcx, rbx
    rcx = v5353;

    // 0x141febae4: shr rcx, 0x3c
    rcx = t41;

    // 0x141febae8: mov r15, rbx
    r15 = v5353;

    // 0x141febaeb: shr r15, 0x20
    r15 = t42;

    // 0x141febaef: shr r15, cl
    r15 = t43;

    // 0x141febafe: mov r9, qword ptr [rbp - 0x30]
    r9 = v3896;

    // 0x141febb06: xor r15, rbx
    r15 = t44;

    // 0x141febb09: imul r15, r10
    r15 = t45;

    // 0x141febb0d: xor r15, rax
    r15 = t46;

    // 0x141febb1f: setne cl
    rcx = t47;

    // 0x141febb2e: sete al
    rax = t48;

    // 0x141febb31: and eax, edi
    rax = t49;

    // 0x141febb33: mov r9, rax
    r9 = v5463;

    // 0x141febb44: mov r11, r13
    r11 = v4753;

    // 0x141febb47: mov rsi, r13
    rsi = v4753;

    // 0x141febb4a: xor rsi, rax
    rsi = v5483;

    // 0x141febb51: mov rcx, rsi
    rcx = v5496;

    // 0x141febb58: mov rdi, rsi
    rdi = v5496;

    // 0x141febb6d: imul rdx, r9
    rdx = t50;

    // 0x141febb71: mov rax, qword ptr [rbp - 8]
    rax = v2844;

    // 0x141febb75: mov r15, r8
    r15 = v5156;

    // 0x141febb89: sub rsi, rdx
    rsi = t51;

    // 0x141febb8c: imul rsi, rax
    rsi = v5571;

    // 0x141febb90: add rsi, rdx
    rsi = t52;

    // 0x141febb93: sub rdi, rsi
    rdi = t53;

    // 0x141febba4: add r12, rdi
    r12 = t54;

    // 0x141febbb1: mov rax, qword ptr [rbp - 0xe8]
    rax = v3001;

    // 0x141febbb8: mov r8, rax
    r8 = v5622;

    // 0x141febbbb: xor r8, rdi
    r8 = t55;

    // 0x141febbbe: imul r8, rdi
    r8 = t56;

    // 0x141febbc2: mov rcx, r8
    rcx = v5633;

    // 0x141febbc5: shr rcx, 0x3c
    rcx = t57;

    // 0x141febbc9: mov rdx, r8
    rdx = v5633;

    // 0x141febbcc: shr rdx, 0x20
    rdx = t58;

    // 0x141febbd0: shr rdx, cl
    rdx = t59;

    // 0x141febbdd: mov r10, rax
    r10 = v5622;

    // 0x141febbe0: xor r10, r9
    r10 = t60;

    // 0x141febbe3: imul r10, r9
    r10 = t61;

    // 0x141febbe7: mov rcx, r10
    rcx = v5673;

    // 0x141febbea: shr rcx, 0x3c
    rcx = t62;

    // 0x141febbee: mov rbx, r10
    rbx = v5673;

    // 0x141febbf1: shr rbx, 0x20
    rbx = t63;

    // 0x141febbf5: shr rbx, cl
    rbx = t64;

    // 0x141febbf8: xor rdx, r8
    rdx = t65;

    // 0x141febbfb: imul rdx, rdi
    rdx = t66;

    // 0x141febbff: xor rbx, r10
    rbx = t67;

    // 0x141febc02: imul rbx, r9
    rbx = t68;

    // 0x141febc06: xor rbx, rdx
    rbx = t69;

    // 0x141febc13: xor r8, rbx
    r8 = t70;

    // 0x141febc20: mov r9, rax
    r9 = v5622;

    // 0x141febc23: xor r9, rdi
    r9 = t71;

    // 0x141febc26: imul r9, rdi
    r9 = t72;

    // 0x141febc2a: mov rcx, r9
    rcx = v5751;

    // 0x141febc2d: shr rcx, 0x3c
    rcx = t73;

    // 0x141febc31: mov r10, r9
    r10 = v5751;

    // 0x141febc34: shr r10, 0x20
    r10 = t74;

    // 0x141febc38: shr r10, cl
    r10 = t75;

    // 0x141febc3b: xor r10, r9
    r10 = t76;

    // 0x141febc3e: imul r10, rdi
    r10 = t77;

    // 0x141febc42: xor r10, rdx
    r10 = t78;

    // 0x141febc4f: xor rdi, r10
    rdi = t79;

    // 0x141febc52: or rdi, r8
    rdi = t80;

    // 0x141febc5f: xor rax, r8
    rax = t81;

    // 0x141febc62: imul rax, r8
    rax = t82;

    // 0x141febc66: mov rcx, rax
    rcx = v5823;

    // 0x141febc69: shr rcx, 0x3c
    rcx = t83;

    // 0x141febc6d: mov r9, rax
    r9 = v5823;

    // 0x141febc70: shr r9, 0x20
    r9 = t84;

    // 0x141febc74: shr r9, cl
    r9 = t85;

    // 0x141febc77: xor r9, rax
    r9 = t86;

    // 0x141febc7a: imul r9, r8
    r9 = t87;

    // 0x141febc7e: xor r9, rdx
    r9 = t88;

    // 0x141febc8b: xor rcx, r9
    rcx = t89;

    // 0x141febc8e: mov rax, qword ptr [rbp - 0x10]
    rax = v3831;

    // 0x141febc99: mov r10, r15
    r10 = v5549;

    // 0x141febca3: or rcx, rdi
    rcx = t90;

    // 0x141febca6: sete r13b
    r13 = t91;

    // 0x141febcaa: or r13d, dword ptr [rbp - 0x18]
    r13 = t92;

    // 0x141febcb8: mov r8, r11
    r8 = v5485;

    // 0x141febcbb: xor r8, rdi
    r8 = v5929;

    // 0x141febcc2: mov rcx, r8
    rcx = v5940;

    // 0x141febcc9: mov rdx, r8
    rdx = v5940;

    // 0x141febce1: sub rdx, rsi
    rdx = t93;

    // 0x141febce4: sub rdx, r12
    rdx = v5987;

    // 0x141febcfa: mov r11, rax
    r11 = v6012;

    // 0x141febcfd: xor r11, r8
    r11 = v6019;

    // 0x141febd04: mov rcx, r11
    rcx = v6030;

    // 0x141febd0b: mov rdi, r11
    rdi = v6030;

    // 0x141febd1f: add r9, rdx
    r9 = t94;

    // 0x141febd33: mov r11, rax
    r11 = v6012;

    // 0x141febd36: xor r11, r8
    r11 = v6080;

    // 0x141febd3d: mov rcx, r11
    rcx = v6091;

    // 0x141febd44: mov rdx, r11
    rdx = v6091;

    // 0x141febd55: and r13d, r10d
    r13 = t95;

    // 0x141febd58: imul r9, r13
    r9 = t96;

    // 0x141febd7d: mov r11, rax
    r11 = v6012;

    // 0x141febd80: xor r11, rdi
    r11 = v6169;

    // 0x141febd87: mov rcx, r11
    rcx = v6180;

    // 0x141febd8e: mov r15, r11
    r15 = v6180;

    // 0x141febdc2: mov r10, rax
    r10 = v6012;

    // 0x141febdc5: xor r10, r11
    r10 = v6253;

    // 0x141febdcc: mov rcx, r10
    rcx = v6264;

    // 0x141febdd3: mov r15, r10
    r15 = v6264;

    // 0x141febdda: shr r15, cl
    r15 = v6279;

    // 0x141febddd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5022;

    // 0x141febde4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5158;

    // 0x141febe1e: xor rax, rdi
    rax = v6354;

    // 0x141febe25: mov rcx, rax
    rcx = v6363;

    // 0x141febe2c: mov r10, rax
    r10 = v6363;

    // 0x141febe43: sub r10, rsi
    r10 = t97;

    // 0x141febe46: sub r10, r12
    r10 = v6417;

    // 0x141febe49: sub r10, r9
    r10 = t98;

    // 0x141febe56: add rax, r10
    rax = t99;

    // 0x141febe59: add rsi, qword ptr [rbp - 0x98]
    rsi = t100;

    // 0x141febe60: add rsi, r12
    rsi = v6451;

    // 0x141febe63: add rsi, r9
    rsi = t101;

    // 0x141febe70: add rcx, rsi
    rcx = t102;

    // 0x141febe77: add rcx, rax
    rcx = v6477;

    // 0x141febe83: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3092;

    // 0x141febe87: lea eax, [rcx + rdx]
    rax = t103;

    // 0x141febe8f: and eax, esi
    rax = t104;

    // 0x141febe91: mov rsi, rcx
    rsi = v6510;

    // 0x141febe94: mov rdi, rcx
    rdi = v6510;

    // 0x141febe97: shr rsi, 0x1d
    rsi = t105;

    // 0x141febe9f: setb cl
    rcx = t106;

    // 0x141febea2: add esi, ecx
    rsi = t107;

    // 0x141febea4: mov rdx, rsi
    rdx = v6554;

    // 0x141febea7: shl rdx, 0x1d
    rdx = t108;

    // 0x141febeab: or rax, rdx
    rax = t109;

    // 0x141febeae: shr rdi, 0x3a
    rdi = t110;

    // 0x141febeb8: sete dl
    rdx = t111;

    // 0x141febebb: and cl, dl
    rcx = t112;

    // 0x141febebd: add cl, dil
    rcx = t113;

    // 0x141febeca: and r15, rax
    r15 = t114;

    // 0x141febecd: movzx eax, cl
    rax = t115;

    // 0x141febed0: shl rax, 0x3a
    rax = t116;

    // 0x141febed4: or r15, rax
    r15 = t117;

    // 0x141febed7: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x141febedb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3913;

    // 0x141febedf: sub rcx, rax
    rcx = t118;

    // 0x141febeec: add rcx, rdx
    rcx = t119;

    // 0x141febeef: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4189;

    // 0x141febef6: add rdx, rcx
    rdx = t120;

    // 0x141febef9: add rcx, qword ptr [rbp - 0xd8]
    rcx = t121;

    // 0x141febf00: mov rsi, rcx
    rsi = v6668;

    // 0x141febf03: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5445;

    // 0x141febf0a: or rcx, qword ptr [rbp - 0xc0]
    rcx = t122;

    // 0x141febf11: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5224;

    // 0x141febf15: or rdi, rcx
    rdi = t123;

    // 0x141febf18: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5881;

    // 0x141febf1c: mov r10, rcx
    r10 = v6696;

    // 0x141febf1f: mov r12, qword ptr [rbp - 8]
    r12 = v5551;

    // 0x141febf23: or r10, r12
    r10 = v6700;

    // 0x141febf26: imul rdx, r10
    rdx = v6660;

    // 0x141febf2d: mov r9, rdx
    r9 = v6709;

    // 0x141febf42: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2984;

    // 0x141febf46: add rsi, rdx
    rsi = t124;

    // 0x141febf4d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5463;

    // 0x141febf51: or rsi, r12
    rsi = t125;

    // 0x141febf54: or rsi, rcx
    rsi = v6763;

    // 0x141febf57: or rdi, r12
    rdi = t126;

    // 0x141febf5a: or rdi, rcx
    rdi = v6777;

    // 0x141febf5d: mov rbx, rdi
    rbx = v6784;

    // 0x141febf60: mov r8, rcx
    r8 = v6696;

    // 0x141febf63: mov rcx, rdx
    rcx = v6740;

    // 0x141febf66: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3105;

    // 0x141febf6a: sub rcx, rdx
    rcx = t127;

    // 0x141febf6d: imul r12, rcx
    r12 = v6799;

    // 0x141febf75: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5384;

    // 0x141febf79: sub rdi, rdx
    rdi = t128;

    // 0x141febf7c: sub rdi, r12
    rdi = t129;

    // 0x141febf7f: mov rdx, r8
    rdx = v6793;

    // 0x141febf8a: sub rcx, r12
    rcx = t130;

    // 0x141febf8d: sub rcx, r8
    rcx = v6857;

    // 0x141febf90: mov r14, rcx
    r14 = v6865;

    // 0x141febf97: sub rdi, r8
    rdi = v6832;

    // 0x141febf9a: sub rdi, r14
    rdi = v6879;

    // 0x141febfa5: sub rcx, r14
    rcx = v6865;

    // 0x141febfa8: sub rcx, rdx
    rcx = v6910;

    // 0x141febfab: imul rcx, r13
    rcx = t131;

    // 0x141febfb3: sub rdi, rdx
    rdi = v6887;

    // 0x141febfb6: sub rdi, rcx
    rdi = t132;

    // 0x141febfc1: or r11, r13
    r11 = v6132;

    // 0x141febfc4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4811;

    // 0x141febfcb: sub rcx, rax
    rcx = t133;

    // 0x141febfce: mov r8, r9
    r8 = v6721;

    // 0x141febfd1: sub rcx, r9
    rcx = t134;

    // 0x141febfd4: mov r9, qword ptr [rbp - 0x38]
    r9 = v6723;

    // 0x141febfd8: sub rcx, r9
    rcx = v6991;

    // 0x141febfdb: mov rax, rcx
    rax = v7001;

    // 0x141febfe8: add rcx, rax
    rcx = t135;

    // 0x141febfeb: imul rcx, r11
    rcx = t136;

    // 0x141febfef: or rsi, r11
    rsi = t137;

    // 0x141febff2: or rbx, r11
    rbx = t138;

    // 0x141febff9: or r11, r10
    r11 = t139;

    // 0x141fec006: add rbx, qword ptr [rbp - 0xd0]
    rbx = t140;

    // 0x141fec00d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5463;

    // 0x141fec011: imul rbx, rdi
    rbx = t141;

    // 0x141fec01f: imul r10, rdi
    r10 = t142;

    // 0x141fec02d: imul r13, rdi
    r13 = t143;

    // 0x141fec031: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3066;

    // 0x141fec035: imul rdi, rdx
    rdi = t144;

    // 0x141fec043: imul rax, rdi
    rax = t145;

    // 0x141fec047: sub rax, rdx
    rax = t146;

    // 0x141fec04a: add rax, r15
    rax = t147;

    // 0x141fec04d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2805;

    // 0x141fec054: sub r15, rdx
    r15 = t148;

    // 0x141fec057: imul r15, r11
    r15 = t149;

    // 0x141fec05b: add r15, rdx
    r15 = t150;

    // 0x141fec05e: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x141fec062: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6489;

    // 0x141fec06f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x141fec073: lea r15, [r8 + rdx]
    r15 = t151;

    // 0x141fec077: add r15, r9
    r15 = v7163;

    // 0x141fec07a: add rcx, r15
    rcx = t152;

    // 0x141fec08c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2831;

    // 0x141fec0a5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6742;

    // 0x141fec0a9: add rdx, r15
    rdx = t153;

    // 0x141fec0ac: imul rsi, rdx
    rsi = t154;

    // 0x141fec0bd: add r9, rsi
    r9 = t155;

    // 0x141fec0cf: mov r9, qword ptr [rbp - 0x60]
    r9 = v7032;

    // 0x141fec0d3: imul rcx, r9
    rcx = t156;

    // 0x141fec0e1: add rsi, rcx
    rsi = t157;

    // 0x141fec0e4: imul rsi, qword ptr [rbp - 0xf0]
    rsi = t158;

    // 0x141fec0f4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3040;

    // 0x141fec0fb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3118;

    // 0x141fec0ff: sub rdx, rcx
    rdx = v7284;

    // 0x141fec106: add rdx, rcx
    rdx = v7282;

    // 0x141fec11b: imul rcx, r9
    rcx = t159;

    // 0x141fec129: add rsi, rcx
    rsi = t160;

    // 0x141fec146: imul rcx, rdi
    rcx = t161;

    // 0x141fec14a: add rcx, qword ptr [rbp - 0x80]
    rcx = t162;

    // 0x141fec14e: imul rax, r11
    rax = t163;

    // 0x141fec152: add rax, rcx
    rax = t164;

    // 0x141fec167: imul rax, r9
    rax = t165;

    // 0x141fec175: add rcx, rax
    rcx = t166;

    // 0x141fec188: mov rax, qword ptr [rbp - 0x78]
    rax = v3105;

    // 0x141fec18c: mov rcx, qword ptr [rbp - 8]
    rcx = v6807;

    // 0x141fec190: add rax, rcx
    rax = t167;

    // 0x141fec193: add rax, qword ptr [rbp - 0x58]
    rax = v7420;

    // 0x141fec197: add rax, r14
    rax = v7428;

    // 0x141fec19a: add rax, qword ptr [rbp - 0x10]
    rax = v7436;

    // 0x141fec19e: add rax, qword ptr [rbp - 0x40]
    rax = t168;

    // 0x141fec1a2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6957;

    // 0x141fec1a6: add rcx, rax
    rcx = v7452;

    // 0x141fec1c2: add rax, rbx
    rax = t169;

    // 0x141fec1d7: add rax, r13
    rax = t170;

    // 0x141fec1da: imul rax, r11
    rax = t171;

    // 0x141fec1de: add r10, qword ptr [rbp - 0x90]
    r10 = t172;

    // 0x141fec1e5: add r10, rax
    r10 = t173;

    // 0x141fec1f2: add rax, r10
    rax = t174;

    // 0x141fec1f5: add rax, qword ptr [rbp - 0x18]
    rax = t175;

    // 0x141fec200: pop rbp
    rbp = v2057;

    // 0x1403cabca: mov rsp, r12
    rsp = v7135;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7127;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7173;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7230;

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
    r9 = v7267;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7298;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7333;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7366;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7401;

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
    rdx = v7462;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027bf40: mov rax, rcx
    rax = v7584;

    // 0x14038d0a5: pop rax
    rax = t176;

    // 0x14038d0ae: pop rax
    rax = v7662;

    // 0x14038d0c9: pop rax
    rax = v7905;

    // 0x14038d18b: pop rbx
    rbx = v7634;

    // 0x14038d18c: pop rax
    rax = v7952;

    // 0x141ada144: mov rax, qword ptr [r12]
    rax = v8301;

    // 0x1406ecf2c: mov rbp, rsp
    rbp = v8394;

    // 0x1406ecf2f: sub rsp, 0x268
    rsp = 0x7fff001febc8;

    // 0x1406ecf36: mov r13, qword ptr [r12 + 0x30]
    r13 = v7590;

    // 0x1406ecf3b: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v7939;

    // 0x1406ecf43: mov r8, qword ptr [r12 + 0x198]
    r8 = v8355;

    // 0x1406ecf94: add rdx, rcx
    rdx = v8504;

    // 0x1406ecfb2: mov rdi, r14
    rdi = v8531;

    // 0x1406ecfc9: mov r9, r13
    r9 = v8416;

    // 0x1406ecfcc: xor r9, r8
    r9 = t177;

    // 0x1406ecfcf: imul r9, r8
    r9 = t178;

    // 0x1406ecfd3: mov rcx, r9
    rcx = v8582;

    // 0x1406ecfd6: shr rcx, 0x3c
    rcx = t179;

    // 0x1406ecfda: mov rax, r9
    rax = v8582;

    // 0x1406ecfdd: shr rax, 0x20
    rax = t180;

    // 0x1406ecfe1: shr rax, cl
    rax = t181;

    // 0x1406ecff1: mov r15, rcx
    r15 = v8613;

    // 0x1406ecff8: xor rax, r9
    rax = t182;

    // 0x1406ecffb: imul rax, r8
    rax = t183;

    // 0x1406ed009: mov r8, r13
    r8 = v8416;

    // 0x1406ed00c: xor r8, rdi
    r8 = t184;

    // 0x1406ed00f: imul r8, rdi
    r8 = t185;

    // 0x1406ed013: mov rcx, r8
    rcx = v8656;

    // 0x1406ed016: shr rcx, 0x3c
    rcx = t186;

    // 0x1406ed01a: mov r9, r8
    r9 = v8656;

    // 0x1406ed01d: shr r9, 0x20
    r9 = t187;

    // 0x1406ed021: shr r9, cl
    r9 = t188;

    // 0x1406ed024: xor r9, r8
    r9 = t189;

    // 0x1406ed027: imul r9, rdi
    r9 = t190;

    // 0x1406ed02b: xor rax, r9
    rax = t191;

    // 0x1406ed02e: mov r10, r9
    r10 = v8692;

    // 0x1406ed03b: mov r8, r13
    r8 = v8416;

    // 0x1406ed042: xor r8, rdi
    r8 = t192;

    // 0x1406ed045: imul r8, rdi
    r8 = t193;

    // 0x1406ed049: mov rcx, r8
    rcx = v8727;

    // 0x1406ed04c: shr rcx, 0x3c
    rcx = t194;

    // 0x1406ed050: mov r9, r8
    r9 = v8727;

    // 0x1406ed053: shr r9, 0x20
    r9 = t195;

    // 0x1406ed057: shr r9, cl
    r9 = t196;

    // 0x1406ed064: xor rcx, rax
    rcx = t197;

    // 0x1406ed067: xor r9, r8
    r9 = t198;

    // 0x1406ed06a: imul r9, rdi
    r9 = t199;

    // 0x1406ed06e: xor r9, r10
    r9 = t200;

    // 0x1406ed071: mov r11, r10
    r11 = v8703;

    // 0x1406ed085: xor r8, r9
    r8 = t201;

    // 0x1406ed088: mov rax, rbx
    rax = v8418;

    // 0x1406ed09a: or r8, rcx
    r8 = t202;

    // 0x1406ed09d: sete dil
    rdi = t203;

    // 0x1406ed0ab: xor r13, r8
    r13 = t204;

    // 0x1406ed0ae: imul r13, r8
    r13 = t205;

    // 0x1406ed0b2: mov rcx, r13
    rcx = v8850;

    // 0x1406ed0b5: shr rcx, 0x3c
    rcx = t206;

    // 0x1406ed0b9: mov r10, r13
    r10 = v8850;

    // 0x1406ed0bc: shr r10, 0x20
    r10 = t207;

    // 0x1406ed0c0: shr r10, cl
    r10 = t208;

    // 0x1406ed0c3: xor r10, r13
    r10 = t209;

    // 0x1406ed0c6: imul r10, r8
    r10 = t210;

    // 0x1406ed0ca: xor r10, r11
    r10 = t211;

    // 0x1406ed0da: mov rcx, qword ptr [r12]
    rcx = v8334;

    // 0x1406ed0e5: mov rcx, qword ptr [r12 + 8]
    rcx = v7584;

    // 0x1406ed0f1: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7596;

    // 0x1406ed0fa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v7604;

    // 0x1406ed106: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v8014;

    // 0x1406ed115: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7614;

    // 0x1406ed124: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8030;

    // 0x1406ed133: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7618;

    // 0x1406ed142: mov rcx, qword ptr [r12 + 0x108]
    rcx = v7622;

    // 0x1406ed151: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7626;

    // 0x1406ed160: mov rcx, qword ptr [r12 + 0x128]
    rcx = v7628;

    // 0x1406ed16f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v8027;

    // 0x1406ed17e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7640;

    // 0x1406ed197: mov rcx, qword ptr [rcx + rdx]
    rcx = v4920;

    // 0x1406ed1a8: sete r13b
    r13 = t212;

    // 0x1406ed1ac: and r13d, edi
    r13 = t213;

    // 0x1406ed1bc: mov r8, rcx
    r8 = v9105;

    // 0x1406ed1e1: mov rcx, r13
    rcx = v9096;

    // 0x1406ed1eb: imul rcx, r15
    rcx = t214;

    // 0x1406ed1ef: add rcx, r8
    rcx = t215;

    // 0x1406ed1f2: mov r14, qword ptr [rbp - 0x10]
    r14 = v8459;

    // 0x1406ed208: add rcx, r9
    rcx = v9186;

    // 0x1406ed221: mov r15, rdi
    r15 = v9220;

    // 0x1406ed22e: mov r8, r9
    r8 = v9184;

    // 0x1406ed231: mov r11, r9
    r11 = v9184;

    // 0x1406ed234: xor r8, rdi
    r8 = v9224;

    // 0x1406ed23b: mov rcx, r8
    rcx = v9237;

    // 0x1406ed242: mov r9, r8
    r9 = v9237;

    // 0x1406ed25d: mov r10, r11
    r10 = v9228;

    // 0x1406ed260: mov rbx, r11
    rbx = v9228;

    // 0x1406ed263: xor r10, r8
    r10 = v9277;

    // 0x1406ed26a: mov rcx, r10
    rcx = v9290;

    // 0x1406ed271: mov rdi, r10
    rdi = v9290;

    // 0x1406ed2a3: xor r11, r10
    r11 = v9346;

    // 0x1406ed2aa: mov rcx, r11
    rcx = v9366;

    // 0x1406ed2b1: mov r9, r11
    r9 = v9366;

    // 0x1406ed2cf: mov r11, rbx
    r11 = v9281;

    // 0x1406ed2d2: xor r11, r10
    r11 = v9413;

    // 0x1406ed2d9: mov rcx, r11
    rcx = v9424;

    // 0x1406ed2e0: mov rbx, r11
    rbx = v9424;

    // 0x1406ed333: or r15d, r13d
    r15 = t213;

    // 0x1406ed33d: imul rdx, r15
    rdx = t216;

    // 0x1406ed341: add rax, rdx
    rax = t217;

    // 0x1406ed398: mov r11, r8
    r11 = v9595;

    // 0x1406ed3a6: mov rdx, rax
    rdx = v9632;

    // 0x1406ed478: add r8, rdx
    r8 = v10036;

    // 0x1406ed593: mov rax, qword ptr [rbp - 8]
    rax = v10123;

    // 0x1406ed622: mov r14, r10
    r14 = v10733;

    // 0x1406ed63a: mov r9, qword ptr [rbp - 0x88]
    r9 = v10445;

    // 0x1406ed653: mov r10, qword ptr [rbp - 8]
    r10 = v10541;

    // 0x1406ed6ed: mov r10, qword ptr [rbp - 0x118]
    r10 = v10271;

    // 0x1406ed6f8: mov r11, qword ptr [rbp - 8]
    r11 = v10541;

    // 0x1406ed71a: mov r13, qword ptr [rbp - 0x150]
    r13 = v10659;

    // 0x1406ed725: mov rax, qword ptr [rbp - 0x148]
    rax = v10686;

    // 0x1406ed7ce: mov r15, qword ptr [rbp - 0xf8]
    r15 = v10733;

    // 0x1406ed836: mov rcx, r13
    rcx = v11281;

    // 0x1406ed940: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9050;

    // 0x1406ed947: mov rax, rsi
    rax = v11947;

    // 0x1406ed954: and rax, r10
    rax = t218;

    // 0x1406ed957: lea rcx, [rsi + 0x209]
    rcx = t219;

    // 0x1406ed95e: and rcx, r10
    rcx = t220;

    // 0x1406ed961: shr rsi, 0x26
    rsi = t221;

    // 0x1406ed968: adc esi, 0
    rsi = t222;

    // 0x1406ed96b: shl rsi, 0x26
    rsi = t223;

    // 0x1406ed96f: or rsi, rcx
    rsi = t224;

    // 0x1406ed983: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v9024;

    // 0x1406ed98a: mov rcx, rdx
    rcx = v12020;

    // 0x1406ed98d: and rcx, rax
    rcx = t225;

    // 0x1406ed990: mov r8, qword ptr [rbp - 0x198]
    r8 = v9078;

    // 0x1406ed997: lea rdi, [r8 + rdx]
    rdi = v12020;

    // 0x1406ed99b: and rdi, rax
    rdi = t226;

    // 0x1406ed99e: mov rax, rsi
    rax = v12000;

    // 0x1406ed9a8: sub rax, r14
    rax = t227;

    // 0x1406ed9b2: mov r11, r9
    r11 = v12054;

    // 0x1406ed9b5: sub r11, rsi
    r11 = t228;

    // 0x1406ed9b8: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v9548;

    // 0x1406ed9bf: imul r11, rbx
    r11 = t229;

    // 0x1406ed9ca: add rax, r11
    rax = t230;

    // 0x1406ed9cd: mov r11, qword ptr [rbp - 0x10]
    r11 = v8459;

    // 0x1406ed9d9: mov rsi, rdx
    rsi = v12020;

    // 0x1406ed9dc: shr rsi, 0x2a
    rsi = t231;

    // 0x1406ed9e3: adc esi, r8d
    rsi = t232;

    // 0x1406ed9e6: shl rsi, 0x2a
    rsi = t233;

    // 0x1406ed9ea: or rsi, rdi
    rsi = t234;

    // 0x1406ed9ed: mov r8, qword ptr [rbp - 0x20]
    r8 = v8416;

    // 0x1406ed9f1: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9228;

    // 0x1406ed9f8: lea rcx, [rdx + r8]
    rcx = v12144;

    // 0x1406ed9fc: and rcx, r10
    rcx = t235;

    // 0x1406ed9ff: shr r8, 0x26
    r8 = t236;

    // 0x1406eda06: adc r8d, 0
    r8 = t237;

    // 0x1406eda0a: shl r8, 0x26
    r8 = t238;

    // 0x1406eda0e: or r8, rcx
    r8 = t239;

    // 0x1406eda11: mov rdi, r9
    rdi = v12054;

    // 0x1406eda14: sub rdi, r8
    rdi = t240;

    // 0x1406eda17: sub r8, rsi
    r8 = t241;

    // 0x1406eda1a: imul rdi, rbx
    rdi = t242;

    // 0x1406eda1e: add rdi, r8
    rdi = t243;

    // 0x1406eda21: mov rcx, rdx
    rcx = v12146;

    // 0x1406eda35: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8420;

    // 0x1406eda66: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9578;

    // 0x1406edb26: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12400;

    // 0x1406edb73: mov r13, qword ptr [rbp - 0x10]
    r13 = v8459;

    // 0x1406edb8b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8420;

    // 0x1406edb92: mov r15, qword ptr [rbp - 0x78]
    r15 = v8418;

    // 0x1406edb99: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12000;

    // 0x1406edba0: sub rdx, rax
    rdx = t244;

    // 0x1406edbad: add rcx, rdx
    rcx = t245;

    // 0x1406edbb0: add rcx, qword ptr [rbp - 0x88]
    rcx = t246;

    // 0x1406edbbb: mov r14, r13
    r14 = v12772;

    // 0x1406edbbe: add rcx, rax
    rcx = v12811;

    // 0x1406edbf3: mov r9, rbx
    r9 = v12863;

    // 0x1406edbf6: xor r9, r8
    r9 = v12892;

    // 0x1406edbfd: mov rcx, r9
    rcx = v12903;

    // 0x1406edc04: mov rdi, r9
    rdi = v12903;

    // 0x1406edc0b: shr rdi, cl
    rdi = v12918;

    // 0x1406edc2c: mov r9, rbx
    r9 = v12863;

    // 0x1406edc2f: xor r9, r8
    r9 = v12953;

    // 0x1406edc36: mov rcx, r9
    rcx = v12964;

    // 0x1406edc3d: mov rax, r9
    rax = v12964;

    // 0x1406edc68: mov r9, rbx
    r9 = v12863;

    // 0x1406edc6b: xor r9, rdi
    r9 = v13020;

    // 0x1406edc72: mov rcx, r9
    rcx = v13031;

    // 0x1406edc79: mov r10, r9
    r10 = v13031;

    // 0x1406edcb4: mov r9, rbx
    r9 = v12863;

    // 0x1406edcb7: xor r9, r8
    r9 = v13114;

    // 0x1406edcbe: mov rcx, r9
    rcx = v13125;

    // 0x1406edcc5: mov r10, r9
    r10 = v13125;

    // 0x1406edcfe: mov rdi, r10
    rdi = v13197;

    // 0x1406edd04: mov rcx, rdi
    rcx = v13201;

    // 0x1406edd07: mov r11, rdi
    r11 = v13201;

    // 0x1406edd0a: sub rcx, rsi
    rcx = v13209;

    // 0x1406edd0d: add rsi, r12
    rsi = v12874;

    // 0x1406edd10: mov rax, r14
    rax = v12851;

    // 0x1406edd22: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9578;

    // 0x1406edd9e: mov r9, qword ptr [rbp - 0x58]
    r9 = v8613;

    // 0x1406edda2: mov r14, qword ptr [rbp - 0xd8]
    r14 = v9548;

    // 0x1406edda9: imul r9, r14
    r9 = t247;

    // 0x1406eddad: add r9, qword ptr [rbp - 0x40]
    r9 = t248;

    // 0x1406eddb5: mov rdx, rax
    rdx = v13229;

    // 0x1406ede0f: mov r9, qword ptr [rbp - 0x28]
    r9 = v8420;

    // 0x1406ede33: mov r8, qword ptr [rbp - 0x90]
    r8 = v8531;

    // 0x1406ede4a: imul rdi, r14
    rdi = t249;

    // 0x1406ede51: add rcx, rdi
    rcx = t250;

    // 0x1406ede5f: sub rcx, rsi
    rcx = v13694;

    // 0x1406ede6c: add rdi, rcx
    rdi = t251;

    // 0x1406ede8c: mov rcx, r12
    rcx = v12874;

    // 0x1406ede8f: add rsi, r12
    rsi = v12874;

    // 0x1406ede96: add rcx, r8
    rcx = v13762;

    // 0x1406edea0: sub r11, r8
    r11 = v13211;

    // 0x1406edea3: mov r15, r11
    r15 = v13795;

    // 0x1406eded8: mov r12, qword ptr [rbp - 0x48]
    r12 = v8946;

    // 0x1406ededc: mov r9, r12
    r9 = v13845;

    // 0x1406ededf: xor r9, r8
    r9 = t252;

    // 0x1406edee2: imul r9, r8
    r9 = t253;

    // 0x1406edee6: mov rcx, r9
    rcx = v13856;

    // 0x1406edee9: shr rcx, 0x3c
    rcx = t254;

    // 0x1406edeed: mov r10, r9
    r10 = v13856;

    // 0x1406edef0: shr r10, 0x20
    r10 = t255;

    // 0x1406edef4: shr r10, cl
    r10 = t256;

    // 0x1406edef7: xor r10, r9
    r10 = t257;

    // 0x1406edefa: mov r14, r10
    r14 = v13885;

    // 0x1406edf07: mov r11, r12
    r11 = v13845;

    // 0x1406edf0a: xor r11, r10
    r11 = t258;

    // 0x1406edf0d: imul r11, r10
    r11 = t259;

    // 0x1406edf11: mov rcx, r11
    rcx = v13905;

    // 0x1406edf14: shr rcx, 0x3c
    rcx = t260;

    // 0x1406edf18: mov r9, r11
    r9 = v13905;

    // 0x1406edf1b: shr r9, 0x20
    r9 = t261;

    // 0x1406edf1f: shr r9, cl
    r9 = t262;

    // 0x1406edf22: imul r14, r8
    r14 = t263;

    // 0x1406edf26: xor r9, r11
    r9 = t264;

    // 0x1406edf29: imul r9, r10
    r9 = t265;

    // 0x1406edf37: mov r10, r12
    r10 = v13845;

    // 0x1406edf3a: xor r10, r8
    r10 = t266;

    // 0x1406edf3d: imul r10, r8
    r10 = t267;

    // 0x1406edf41: mov rcx, r10
    rcx = v13960;

    // 0x1406edf44: shr rcx, 0x3c
    rcx = t268;

    // 0x1406edf48: mov r11, r10
    r11 = v13960;

    // 0x1406edf4b: shr r11, 0x20
    r11 = t269;

    // 0x1406edf4f: shr r11, cl
    r11 = t270;

    // 0x1406edf52: xor r11, r10
    r11 = t271;

    // 0x1406edf55: imul r11, r8
    r11 = t272;

    // 0x1406edf59: xor r11, r9
    r11 = t273;

    // 0x1406edf66: xor r10, r11
    r10 = t274;

    // 0x1406edf73: mov r11, r12
    r11 = v13845;

    // 0x1406edf76: xor r11, r8
    r11 = t275;

    // 0x1406edf79: imul r11, r8
    r11 = t276;

    // 0x1406edf7d: mov rcx, r11
    rcx = v14027;

    // 0x1406edf80: shr rcx, 0x3c
    rcx = t277;

    // 0x1406edf84: mov rbx, r11
    rbx = v14027;

    // 0x1406edf87: shr rbx, 0x20
    rbx = t278;

    // 0x1406edf8b: shr rbx, cl
    rbx = t279;

    // 0x1406edf8e: xor rbx, r11
    rbx = t280;

    // 0x1406edf91: imul rbx, r8
    rbx = t281;

    // 0x1406edf95: xor rbx, r9
    rbx = t282;

    // 0x1406edfa2: xor rcx, rbx
    rcx = t283;

    // 0x1406edfa5: mov r13, rdx
    r13 = v13490;

    // 0x1406edfb7: xor r14, r9
    r14 = t284;

    // 0x1406edfcb: add r8, r14
    r8 = t285;

    // 0x1406edfd0: or rcx, r10
    rcx = t286;

    // 0x1406edfd3: sete bl
    rbx = t287;

    // 0x1406edfe0: mov r14, r12
    r14 = v13845;

    // 0x1406edfe3: xor r14, r10
    r14 = t288;

    // 0x1406edfe6: imul r14, r10
    r14 = t289;

    // 0x1406edfea: mov rcx, r14
    rcx = v14159;

    // 0x1406edfed: shr rcx, 0x3c
    rcx = t290;

    // 0x1406edff1: mov r11, r14
    r11 = v14159;

    // 0x1406edff4: shr r11, 0x20
    r11 = t291;

    // 0x1406edff8: shr r11, cl
    r11 = t292;

    // 0x1406edffb: xor r11, r14
    r11 = t293;

    // 0x1406edffe: imul r11, r10
    r11 = t294;

    // 0x1406ee002: xor r11, r9
    r11 = t295;

    // 0x1406ee01b: sete cl
    rcx = t296;

    // 0x1406ee01e: and ecx, ebx
    rcx = t297;

    // 0x1406ee020: mov rdx, rcx
    rdx = v14223;

    // 0x1406ee034: mov rax, qword ptr [rbp - 8]
    rax = v12863;

    // 0x1406ee038: xor rax, rdi
    rax = v14243;

    // 0x1406ee03f: mov rcx, rax
    rcx = v14254;

    // 0x1406ee046: mov r9, rax
    r9 = v14254;

    // 0x1406ee05e: imul r8, rdx
    r8 = t298;

    // 0x1406ee062: sub r9, r8
    r9 = t299;

    // 0x1406ee06f: add rax, r9
    rax = t300;

    // 0x1406ee084: mov rdi, rsi
    rdi = v14216;

    // 0x1406ee087: xor rdi, rdx
    rdi = v14327;

    // 0x1406ee08e: mov rcx, rdi
    rcx = v14338;

    // 0x1406ee095: mov r10, rdi
    r10 = v14338;

    // 0x1406ee09f: add rax, r8
    rax = v14301;

    // 0x1406ee0b3: mov r8, rsi
    r8 = v14216;

    // 0x1406ee0b6: xor r8, rdx
    r8 = v14386;

    // 0x1406ee0bd: mov rcx, r8
    rcx = v14397;

    // 0x1406ee0c4: mov rdi, r8
    rdi = v14397;

    // 0x1406ee0d5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8420;

    // 0x1406ee0ed: sub r9, rax
    r9 = t301;

    // 0x1406ee0f0: mov rdx, r9
    rdx = v14459;

    // 0x1406ee116: mov r10, rsi
    r10 = v14216;

    // 0x1406ee119: xor r10, r8
    r10 = v14499;

    // 0x1406ee120: mov rcx, r10
    rcx = v14510;

    // 0x1406ee127: mov r11, r10
    r11 = v14510;

    // 0x1406ee15c: mov r11, rsi
    r11 = v14216;

    // 0x1406ee15f: xor r11, r10
    r11 = v14583;

    // 0x1406ee166: mov rcx, r11
    rcx = v14594;

    // 0x1406ee16d: mov r14, r11
    r14 = v14594;

    // 0x1406ee174: shr r14, cl
    r14 = v14609;

    // 0x1406ee19f: mov r11, rsi
    r11 = v14216;

    // 0x1406ee1a2: xor r11, r10
    r11 = v14660;

    // 0x1406ee1a9: mov rcx, r11
    rcx = v14671;

    // 0x1406ee1b0: mov r14, r11
    r14 = v14671;

    // 0x1406ee1d8: mov rdi, r14
    rdi = v14736;

    // 0x1406ee1db: sub rdi, rax
    rdi = t302;

    // 0x1406ee1de: sub rdi, rdx
    rdi = v14756;

    // 0x1406ee1eb: mov r11, qword ptr [rbp - 0x20]
    r11 = v8416;

    // 0x1406ee1ef: xor r11, r10
    r11 = t303;

    // 0x1406ee1f2: imul r11, r10
    r11 = t304;

    // 0x1406ee1f6: mov rcx, r11
    rcx = v14783;

    // 0x1406ee1f9: shr rcx, 0x3c
    rcx = t305;

    // 0x1406ee1fd: mov rbx, r11
    rbx = v14783;

    // 0x1406ee200: shr rbx, 0x20
    rbx = t306;

    // 0x1406ee204: shr rbx, cl
    rbx = t307;

    // 0x1406ee211: add r8, rdi
    r8 = t308;

    // 0x1406ee214: xor rbx, r11
    rbx = t309;

    // 0x1406ee217: imul rbx, r10
    rbx = t310;

    // 0x1406ee21b: xor rbx, qword ptr [rbp - 0x108]
    rbx = t311;

    // 0x1406ee22d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9512;

    // 0x1406ee246: sub r9, rdi
    r9 = v14459;

    // 0x1406ee24d: sub rbx, rax
    rbx = t312;

    // 0x1406ee250: sub rbx, rdx
    rbx = v14900;

    // 0x1406ee253: sub rbx, r8
    rbx = v14908;

    // 0x1406ee256: sub rbx, r9
    rbx = v14916;

    // 0x1406ee263: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8998;

    // 0x1406ee26a: mov r15, rdx
    r15 = v14934;

    // 0x1406ee26d: xor r15, r14
    r15 = t313;

    // 0x1406ee270: imul r15, r14
    r15 = t314;

    // 0x1406ee274: mov rcx, r15
    rcx = v14945;

    // 0x1406ee277: shr rcx, 0x3c
    rcx = t315;

    // 0x1406ee27b: mov r11, r15
    r11 = v14945;

    // 0x1406ee27e: shr r11, 0x20
    r11 = t316;

    // 0x1406ee282: shr r11, cl
    r11 = t317;

    // 0x1406ee28f: add r10, rbx
    r10 = t318;

    // 0x1406ee292: xor r11, r15
    r11 = t319;

    // 0x1406ee295: imul r11, r14
    r11 = t320;

    // 0x1406ee2a3: mov r14, rdx
    r14 = v14934;

    // 0x1406ee2a6: xor r14, rbx
    r14 = t321;

    // 0x1406ee2a9: imul r14, rbx
    r14 = t322;

    // 0x1406ee2ad: mov rcx, r14
    rcx = v15006;

    // 0x1406ee2b0: shr rcx, 0x3c
    rcx = t323;

    // 0x1406ee2b4: mov r15, r14
    r15 = v15006;

    // 0x1406ee2b7: shr r15, 0x20
    r15 = t324;

    // 0x1406ee2bb: shr r15, cl
    r15 = t325;

    // 0x1406ee2be: xor r15, r14
    r15 = t326;

    // 0x1406ee2c1: imul r15, rbx
    r15 = t327;

    // 0x1406ee2c5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9096;

    // 0x1406ee2da: xor r15, r11
    r15 = t328;

    // 0x1406ee2ec: sete bl
    rbx = t329;

    // 0x1406ee2f9: mov r15, rdx
    r15 = v14934;

    // 0x1406ee2fc: xor r15, r14
    r15 = t330;

    // 0x1406ee2ff: imul r15, r14
    r15 = t331;

    // 0x1406ee303: mov rcx, r15
    rcx = v15107;

    // 0x1406ee306: shr rcx, 0x3c
    rcx = t332;

    // 0x1406ee30a: mov r12, r15
    r12 = v15107;

    // 0x1406ee30d: shr r12, 0x20
    r12 = t333;

    // 0x1406ee311: shr r12, cl
    r12 = t334;

    // 0x1406ee317: xor r12, r15
    r12 = t335;

    // 0x1406ee31a: imul r12, r14
    r12 = t336;

    // 0x1406ee31e: xor r12, r11
    r12 = t337;

    // 0x1406ee331: sete r14b
    r14 = t338;

    // 0x1406ee33f: mov r12, rdx
    r12 = v14934;

    // 0x1406ee342: xor r12, r15
    r12 = t339;

    // 0x1406ee345: imul r12, r15
    r12 = t340;

    // 0x1406ee349: mov rcx, r12
    rcx = v15191;

    // 0x1406ee34c: shr rcx, 0x3c
    rcx = t341;

    // 0x1406ee350: mov r13, r12
    r13 = v15191;

    // 0x1406ee353: shr r13, 0x20
    r13 = t342;

    // 0x1406ee357: shr r13, cl
    r13 = t343;

    // 0x1406ee35a: xor r13, r12
    r13 = t344;

    // 0x1406ee35d: imul r13, r15
    r13 = t345;

    // 0x1406ee361: xor r13, r11
    r13 = t346;

    // 0x1406ee376: sete cl
    rcx = t347;

    // 0x1406ee379: and ecx, r14d
    rcx = t348;

    // 0x1406ee37e: mov r14, rcx
    r14 = v15260;

    // 0x1406ee38b: xor rdx, rbx
    rdx = t349;

    // 0x1406ee38e: imul rdx, rbx
    rdx = t350;

    // 0x1406ee392: mov rcx, rdx
    rcx = v15278;

    // 0x1406ee395: shr rcx, 0x3c
    rcx = t351;

    // 0x1406ee399: mov r15, rdx
    r15 = v15278;

    // 0x1406ee39c: shr r15, 0x20
    r15 = t352;

    // 0x1406ee3a0: shr r15, cl
    r15 = t353;

    // 0x1406ee3a3: xor r15, rdx
    r15 = t354;

    // 0x1406ee3a6: imul r15, rbx
    r15 = t355;

    // 0x1406ee3aa: xor r15, r11
    r15 = t356;

    // 0x1406ee3b4: mov rcx, r15
    rcx = v15318;

    // 0x1406ee3b7: sub rcx, rax
    rcx = t357;

    // 0x1406ee3ba: sub rcx, qword ptr [rbp - 8]
    rcx = v15338;

    // 0x1406ee3be: sub rcx, r8
    rcx = v15346;

    // 0x1406ee3c1: sub rcx, r9
    rcx = v15354;

    // 0x1406ee3c4: sub rcx, r10
    rcx = v15362;

    // 0x1406ee3d1: add r8, rcx
    r8 = t358;

    // 0x1406ee3d4: add rax, qword ptr [rbp - 0x1a8]
    rax = t359;

    // 0x1406ee3db: add rax, rdi
    rax = v15388;

    // 0x1406ee3de: add rax, r9
    rax = v15396;

    // 0x1406ee3e1: add rax, r10
    rax = v15404;

    // 0x1406ee3ee: add rcx, rax
    rcx = t360;

    // 0x1406ee3fc: add rcx, r8
    rcx = v15422;

    // 0x1406ee414: mov rbx, qword ptr [rbp - 0x160]
    rbx = v8920;

    // 0x1406ee41b: imul r8, rbx
    r8 = t361;

    // 0x1406ee41f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v14223;

    // 0x1406ee426: imul rcx, rbx
    rcx = t362;

    // 0x1406ee434: mov rax, rcx
    rax = v15476;

    // 0x1406ee437: imul rax, rdx
    rax = t363;

    // 0x1406ee43b: add rax, r8
    rax = t364;

    // 0x1406ee43e: imul rcx, rdi
    rcx = t365;

    // 0x1406ee446: imul rdi, rbx
    rdi = t366;

    // 0x1406ee44a: imul rbx, rdx
    rbx = t367;

    // 0x1406ee44e: add rdi, rcx
    rdi = t368;

    // 0x1406ee451: add rbx, rcx
    rbx = t369;

    // 0x1406ee454: add rdi, rsi
    rdi = v15510;

    // 0x1406ee45f: add rax, rdi
    rax = v15488;

    // 0x1406ee462: sub rbx, rdi
    rbx = v15518;

    // 0x1406ee465: mov r10, qword ptr [rbp - 0xd8]
    r10 = v14439;

    // 0x1406ee46c: mov r9, r10
    r9 = v15554;

    // 0x1406ee46f: or r9, r14
    r9 = v15267;

    // 0x1406ee472: or r9, qword ptr [rbp - 0x100]
    r9 = v15048;

    // 0x1406ee479: mov r13, qword ptr [rbp - 0x120]
    r13 = v14857;

    // 0x1406ee480: or r9, r13
    r9 = v15572;

    // 0x1406ee483: mov rcx, r9
    rcx = v15574;

    // 0x1406ee486: mov r12, qword ptr [rbp - 0x88]
    r12 = v14707;

    // 0x1406ee48d: or rcx, r12
    rcx = v15583;

    // 0x1406ee490: mov rdx, rcx
    rdx = v15585;

    // 0x1406ee4a4: mov r8, rsi
    r8 = v14216;

    // 0x1406ee4a7: xor r8, rdi
    r8 = v15605;

    // 0x1406ee4ae: mov rcx, r8
    rcx = v15616;

    // 0x1406ee4b5: mov r14, r8
    r14 = v15616;

    // 0x1406ee4bf: mov rcx, rbx
    rcx = v15546;

    // 0x1406ee4c6: add rcx, rax
    rcx = v15538;

    // 0x1406ee4d7: mov r8, r14
    r8 = v15677;

    // 0x1406ee4e8: xor rsi, rdi
    rsi = v15694;

    // 0x1406ee4ef: mov rcx, rsi
    rcx = v15703;

    // 0x1406ee4f6: mov r15, rsi
    r15 = v15703;

    // 0x1406ee515: mov r14, qword ptr [rbp - 0x20]
    r14 = v8416;

    // 0x1406ee519: sub rdx, r14
    rdx = t370;

    // 0x1406ee526: lea rcx, [rdx + rax]
    rcx = t371;

    // 0x1406ee52e: mov rsi, r15
    rsi = v15739;

    // 0x1406ee553: lea rdi, [rcx + r14]
    rdi = v15752;

    // 0x1406ee557: sub r10, rdi
    r10 = t372;

    // 0x1406ee564: add r8, r10
    r8 = t373;

    // 0x1406ee567: sub rdx, rcx
    rdx = v15754;

    // 0x1406ee56e: sub rdx, r8
    rdx = v15825;

    // 0x1406ee57b: mov rbx, r14
    rbx = v15752;

    // 0x1406ee57e: xor rbx, r10
    rbx = t374;

    // 0x1406ee581: imul rbx, r10
    rbx = t375;

    // 0x1406ee585: mov rcx, rbx
    rcx = v15856;

    // 0x1406ee588: shr rcx, 0x3c
    rcx = t376;

    // 0x1406ee58c: mov r11, rbx
    r11 = v15856;

    // 0x1406ee58f: shr r11, 0x20
    r11 = t377;

    // 0x1406ee593: shr r11, cl
    r11 = t378;

    // 0x1406ee596: add rdx, rax
    rdx = t379;

    // 0x1406ee5a3: mov rax, r14
    rax = v15752;

    // 0x1406ee5a6: xor rax, rsi
    rax = t380;

    // 0x1406ee5a9: imul rax, rsi
    rax = t381;

    // 0x1406ee5ad: mov rcx, rax
    rcx = v15904;

    // 0x1406ee5b0: shr rcx, 0x3c
    rcx = t382;

    // 0x1406ee5b4: mov r14, rax
    r14 = v15904;

    // 0x1406ee5b7: shr r14, 0x20
    r14 = t383;

    // 0x1406ee5bb: shr r14, cl
    r14 = t384;

    // 0x1406ee5be: xor r11, rbx
    r11 = t385;

    // 0x1406ee5c1: imul r11, r10
    r11 = t386;

    // 0x1406ee5c5: xor r14, rax
    r14 = t387;

    // 0x1406ee5c8: imul r14, rsi
    r14 = t388;

    // 0x1406ee5cc: xor r14, r11
    r14 = t389;

    // 0x1406ee5d9: xor rcx, r14
    rcx = t390;

    // 0x1406ee5e6: imul rcx, rax
    rcx = t391;

    // 0x1406ee5ea: sub rcx, rdi
    rcx = t392;

    // 0x1406ee5ed: lea rsi, [rdi + r8]
    rsi = v15805;

    // 0x1406ee5f1: sub rcx, r8
    rcx = v15977;

    // 0x1406ee5f4: mov rdi, rdx
    rdi = v15885;

    // 0x1406ee5fb: sub rcx, rdi
    rcx = v15987;

    // 0x1406ee608: add r8, rcx
    r8 = t393;

    // 0x1406ee60b: add rsi, rdi
    rsi = v15985;

    // 0x1406ee60e: sub rdx, rdi
    rdx = v15885;

    // 0x1406ee619: add rsi, r8
    rsi = v16019;

    // 0x1406ee61c: sub rdx, r8
    rdx = v16027;

    // 0x1406ee627: add rdx, rsi
    rdx = v16039;

    // 0x1406ee631: or r9, qword ptr [rbp - 0xa0]
    r9 = v14223;

    // 0x1406ee638: or r9, qword ptr [rbp - 0x98]
    r9 = v16078;

    // 0x1406ee63f: or r9, r12
    r9 = v16085;

    // 0x1406ee64c: imul rcx, r9
    rcx = t394;

    // 0x1406ee65a: add rax, rcx
    rax = t395;

    // 0x1406ee65d: imul rax, qword ptr [rbp - 0x80]
    rax = t396;

    // 0x1406ee673: mov rax, qword ptr [rbp - 0x10]
    rax = v15772;

    // 0x1406ee6a4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v14439;

    // 0x1406ee6ab: mov r8, qword ptr [rbp - 0x188]
    r8 = v8972;

    // 0x1406ee6d9: add rdi, r8
    rdi = v16195;

    // 0x1406ee6e3: sub r9, r8
    r9 = t397;

    // 0x1406ee715: seta r14b
    r14 = t398;

    // 0x1406ee79d: mov rax, qword ptr [rbp - 0x28]
    rax = v8420;

    // 0x1406ee7ac: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15772;

    // 0x1406ee7cd: mov r10, qword ptr [rbp - 8]
    r10 = v15677;

    // 0x1406ee7ee: mov r8, rdx
    r8 = v16659;

    // 0x1406ee81c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9610;

    // 0x1406ee826: mov r14, rdi
    r14 = v16718;

    // 0x1406ee854: mov rsi, r8
    rsi = v16667;

    // 0x1406ee861: mov rsi, r10
    rsi = v16641;

    // 0x1406ee885: mov rsi, r15
    rsi = v16691;

    // 0x1406ee955: mov rax, qword ptr [rbp - 0x190]
    rax = v9695;

    // 0x1406ee975: mov rax, rdx
    rax = v17258;

    // 0x1406ee991: mov r14, rax
    r14 = v17305;

    // 0x1406eea3f: mov rax, r10
    rax = v17646;

    // 0x1406eea4f: mov rcx, r15
    rcx = v16691;

    // 0x1406eea65: add r10, rcx
    r10 = v17684;

    // 0x1406eea6c: add r10, rax
    r10 = v17664;

    // 0x1406eea6f: mov rax, qword ptr [rbp - 8]
    rax = v16814;

    // 0x1406eea7e: mov rax, qword ptr [rbp - 0x28]
    rax = v8420;

    // 0x1406eebe6: mov r11, r14
    r11 = v18280;

    // 0x1406eec5e: mov r12, qword ptr [rbp - 0x20]
    r12 = v17972;

    // 0x1406eec8a: mov rax, r12
    rax = v18538;

    // 0x1406eec91: mov r12, qword ptr [rbp - 0x10]
    r12 = v15772;

    // 0x1406eecb2: mov rcx, qword ptr [rbp - 8]
    rcx = v18280;

    // 0x1406eed54: mov r8, qword ptr [rbp - 0xe0]
    r8 = v18252;

    // 0x1406eed5e: mov r11, r8
    r11 = v18855;

    // 0x1406eee04: mov r9, qword ptr [rbp - 8]
    r9 = v18614;

    // 0x1406eee32: mov r14, r9
    r14 = v19119;

    // 0x1406eee90: mov rax, qword ptr [rbp - 0x20]
    rax = v18484;

    // 0x1406eee9d: mov rdx, rax
    rdx = v19363;

    // 0x1406eeea0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15772;

    // 0x1406eeeaa: mov rax, qword ptr [rbp - 0x28]
    rax = v17775;

    // 0x1406eefce: mov rbx, r10
    rbx = v19847;

    // 0x1406eefd5: mov rax, qword ptr [rbp - 0x60]
    rax = v18538;

    // 0x1406eefdc: mov r10, qword ptr [rbp - 0x90]
    r10 = v19131;

    // 0x1406eefe7: mov r8, r12
    r8 = v19345;

    // 0x1406ef08c: mov r14, rcx
    r14 = v20117;

    // 0x1406ef0c3: mov rdi, rdx
    rdi = v20147;

    // 0x1406ef1a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v19847;

    // 0x1406ef1b0: mov r15, qword ptr [rbp - 0xe8]
    r15 = v19307;

    // 0x1406ef1bd: mov rax, qword ptr [rbp - 0x1c8]
    rax = v19345;

    // 0x1406ef1cc: mov rdi, rax
    rdi = v20611;

    // 0x1406ef1fc: mov r9, qword ptr [rbp - 0x90]
    r9 = v19131;

    // 0x1406ef342: mov r8, qword ptr [rbp - 0x130]
    r8 = v16659;

    // 0x1406ef37e: mov rax, qword ptr [rbp - 0x140]
    rax = v16772;

    // 0x1406ef39c: mov r14, rax
    r14 = v21296;

    // 0x1406ef3ac: mov r10, rax
    r10 = v21316;

    // 0x1406ef3d1: mov rdi, r10
    rdi = v21392;

    // 0x1406ef420: mov rax, qword ptr [rbp - 0x28]
    rax = v17775;

    // 0x1406ef428: mov r8, rax
    r8 = v21540;

    // 0x1406ef455: mov rdi, rdx
    rdi = v21607;

    // 0x1406ef45e: mov rcx, r8
    rcx = v21549;

    // 0x1406ef48b: mov r10, rax
    r10 = v21689;

    // 0x1406ef4c0: mov r12, rdi
    r12 = v21613;

    // 0x1406ef517: mov rcx, qword ptr [rbp - 0x38]
    rcx = v21303;

    // 0x1406ef51e: mov rax, qword ptr [rbp - 0x10]
    rax = v21392;

    // 0x1406ef59d: mov r8, qword ptr [rbp - 0x50]
    r8 = v21518;

    // 0x1406ef602: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21624;

    // 0x1406ef626: mov rax, qword ptr [rbp - 0x10]
    rax = v21987;

    // 0x1406ef6a6: mov rax, qword ptr [rbp - 0x138]
    rax = v22020;

    // 0x1406ef6da: mov rdi, qword ptr [rbp - 0x220]
    rdi = v13776;

    // 0x1406ef6e1: mov r9, qword ptr [rbp - 0x218]
    r9 = v13824;

    // 0x1406ef6e8: mov r11, qword ptr [rbp - 0x210]
    r11 = v14089;

    // 0x1406ef712: mov r11, qword ptr [rbp - 0xf0]
    r11 = v22237;

    // 0x1406ef73c: mov r9, qword ptr [rbp - 0x50]
    r9 = v21518;

    // 0x1406ef74c: mov r10, r9
    r10 = v22780;

    // 0x1406ef76c: mov rsi, qword ptr [rbp - 0x170]
    rsi = v8297;

    // 0x1406ef773: mov rdx, qword ptr [rbp - 0x110]
    rdx = v15445;

    // 0x1406ef77d: mov rdx, qword ptr [rbp - 0x160]
    rdx = v15651;

    // 0x1406ef788: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v16059;

    // 0x1406ef793: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v16115;

    // 0x1406ef79e: seta dl
    rdx = t399;

    // 0x1406ef7d5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v12344;

    // 0x1406ef808: mov r14, qword ptr [rbp - 0x118]
    r14 = v12400;

    // 0x1406ef8b3: add rax, qword ptr [rbp - 0x1f0]
    rax = t400;

    // 0x1406ef8c4: mov rdi, qword ptr [rbp - 0x188]
    rdi = v8972;

    // 0x1406ef8cb: imul rsi, rdi
    rsi = t401;

    // 0x1406ef8d9: imul rcx, rdi
    rcx = t402;

    // 0x1406ef8e7: imul rdx, rdi
    rdx = t403;

    // 0x1406ef8eb: mov r13, qword ptr [rbp - 0x88]
    r13 = v14707;

    // 0x1406ef8f6: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v16203;

    // 0x1406ef8fd: sub rdi, rax
    rdi = v23395;

    // 0x1406ef900: add rsi, rdi
    rsi = v23373;

    // 0x1406ef903: add rcx, rdi
    rcx = v23379;

    // 0x1406ef906: add rdx, rdi
    rdx = v23385;

    // 0x1406ef909: add rax, qword ptr [rbp - 0x200]
    rax = v16224;

    // 0x1406ef910: mov r14, qword ptr [rbp - 0x120]
    r14 = v14857;

    // 0x1406ef91b: sub rcx, rsi
    rcx = v23413;

    // 0x1406ef91e: sub rdx, rsi
    rdx = v23421;

    // 0x1406ef921: add rax, rsi
    rax = v23429;

    // 0x1406ef924: mov r15, qword ptr [rbp - 0x100]
    r15 = v15048;

    // 0x1406ef92f: sub rdx, rcx
    rdx = v23451;

    // 0x1406ef932: add rax, rcx
    rax = v23459;

    // 0x1406ef935: mov r12, qword ptr [rbp - 0x108]
    r12 = v15267;

    // 0x1406ef940: add rax, rdx
    rax = v23481;

    // 0x1406ef943: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8297;

    // 0x1406ef95b: mov rsi, qword ptr [rbp - 0x198]
    rsi = v9078;

    // 0x1406ef962: mov rax, rsi
    rax = v23518;

    // 0x1406ef969: add rax, qword ptr [rbp - 0x250]
    rax = v8985;

    // 0x1406ef985: mov rsi, rax
    rsi = v23526;

    // 0x1406ef988: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t404;

    // 0x1406ef990: add rdx, rsi
    rdx = v23553;

    // 0x1406ef993: sub rcx, rsi
    rcx = t405;

    // 0x1406ef996: sub rax, rsi
    rax = t406;

    // 0x1406ef9a1: add rdx, rcx
    rdx = v23557;

    // 0x1406ef9a4: sub rax, rcx
    rax = v23573;

    // 0x1406ef9af: add rax, rdx
    rax = v23585;

    // 0x1406ef9b2: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v14439;

    // 0x1406ef9b9: mov rdi, rbx
    rdi = v23613;

    // 0x1406ef9bc: mov r10, qword ptr [rbp - 0x258]
    r10 = v9011;

    // 0x1406ef9f1: add rdx, r8
    rdx = v23625;

    // 0x1406ef9f4: mov rcx, r13
    rcx = v23389;

    // 0x1406ef9ff: sub r8, rcx
    r8 = v23625;

    // 0x1406efa02: add rsi, r8
    rsi = v23659;

    // 0x1406efa09: sub rdx, rcx
    rdx = v23641;

    // 0x1406efa0c: sub rdx, rsi
    rdx = v23679;

    // 0x1406efa0f: add rdi, r10
    rdi = v23617;

    // 0x1406efa20: add r9, r8
    r9 = v23659;

    // 0x1406efa23: add rcx, rdi
    rcx = v23695;

    // 0x1406efa26: sub r9, rsi
    r9 = v23709;

    // 0x1406efa29: add rcx, rsi
    rcx = v23675;

    // 0x1406efa30: sub r9, rdx
    r9 = v23725;

    // 0x1406efa33: add rcx, rdx
    rcx = v23741;

    // 0x1406efa3a: add rcx, r9
    rcx = v23761;

    // 0x1406efa3d: mov r8, rbx
    r8 = v23613;

    // 0x1406efa40: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v9024;

    // 0x1406efa71: imul rsi, r11
    rsi = t407;

    // 0x1406efa75: add rsi, r9
    rsi = v23795;

    // 0x1406efa78: mov rdx, r13
    rdx = v23389;

    // 0x1406efa7f: imul rdi, r11
    rdi = t408;

    // 0x1406efa83: sub r9, rdx
    r9 = v23783;

    // 0x1406efa86: add rdi, r9
    rdi = v23813;

    // 0x1406efa8d: sub rsi, rdx
    rsi = v23799;

    // 0x1406efa90: sub rsi, rdi
    rsi = v23837;

    // 0x1406efa93: add r8, r11
    r8 = v23775;

    // 0x1406efaa0: imul r10, r11
    r10 = t409;

    // 0x1406efaa4: add r10, r9
    r10 = v23863;

    // 0x1406efaa7: add rdx, r8
    rdx = v23853;

    // 0x1406efaaa: sub r10, rdi
    r10 = v23867;

    // 0x1406efaad: add rdx, rdi
    rdx = v23875;

    // 0x1406efab4: sub r10, rsi
    r10 = v23883;

    // 0x1406efab7: add rdx, rsi
    rdx = v23891;

    // 0x1406efabe: mov r13, r12
    r13 = v23489;

    // 0x1406efac1: add rdx, r10
    rdx = v23911;

    // 0x1406efac4: mov r8, qword ptr [rbp - 0x240]
    r8 = v9632;

    // 0x1406efacb: mov r10, qword ptr [rbp - 0x190]
    r10 = v9695;

    // 0x1406efad2: add r8, r10
    r8 = v23935;

    // 0x1406efad5: mov rsi, r8
    rsi = v23937;

    // 0x1406efad8: sub rsi, qword ptr [rbp - 0x248]
    rsi = v23945;

    // 0x1406efae8: mov r12, qword ptr [rbp - 0x170]
    r12 = v8297;

    // 0x1406efb05: shl rdi, 0x26
    rdi = 0x0;

    // 0x1406efb09: movabs r9, 0x3fffffffff
    r9 = 0x3fffffffff;

    // 0x1406efb16: or rsi, rdi
    rsi = v24012;

    // 0x1406efb23: imul rax, rsi
    rax = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t417;
    *(uint8_t*)0x7fff001fee76 = t418;
    *(uint8_t*)0x7fff001fee75 = t419;
    *(uint8_t*)0x7fff001fee74 = t420;
    *(uint8_t*)0x7fff001fee73 = t421;
    *(uint8_t*)0x7fff001fee72 = t422;
    *(uint8_t*)0x7fff001fee71 = t423;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t424;
    *(uint8_t*)0x7fff001fee96 = t425;
    *(uint8_t*)0x7fff001fee95 = t426;
    *(uint8_t*)0x7fff001fee94 = t427;
    *(uint8_t*)0x7fff001fee93 = t428;
    *(uint8_t*)0x7fff001fee92 = t429;
    *(uint8_t*)0x7fff001fee91 = t430;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t431;
    *(uint8_t*)0x7fff001feece = t432;
    *(uint8_t*)0x7fff001feecd = t433;
    *(uint8_t*)0x7fff001feecc = t434;
    *(uint8_t*)0x7fff001feecb = t435;
    *(uint8_t*)0x7fff001feeca = t436;
    *(uint8_t*)0x7fff001feec9 = t437;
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
    *(uint8_t*)0x7fff001fee27 = t438;
    *(uint8_t*)0x7fff001fee26 = t439;
    *(uint8_t*)0x7fff001fee25 = t440;
    *(uint8_t*)0x7fff001fee24 = t441;
    *(uint8_t*)0x7fff001fee23 = t442;
    *(uint8_t*)0x7fff001fee22 = t443;
    *(uint8_t*)0x7fff001fee21 = t444;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t445;
    *(uint8_t*)0x7fff001fef2e = t446;
    *(uint8_t*)0x7fff001fef2d = t447;
    *(uint8_t*)0x7fff001fef2c = t448;
    *(uint8_t*)0x7fff001fef2b = t449;
    *(uint8_t*)0x7fff001fef2a = t450;
    *(uint8_t*)0x7fff001fef29 = t451;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t452;
    *(uint8_t*)0x7fff001fef3e = t453;
    *(uint8_t*)0x7fff001fef3d = t454;
    *(uint8_t*)0x7fff001fef3c = t455;
    *(uint8_t*)0x7fff001fef3b = t456;
    *(uint8_t*)0x7fff001fef3a = t457;
    *(uint8_t*)0x7fff001fef39 = t458;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t459;
    *(uint8_t*)0x7fff001fef46 = t460;
    *(uint8_t*)0x7fff001fef45 = t461;
    *(uint8_t*)0x7fff001fef44 = t462;
    *(uint8_t*)0x7fff001fef43 = t463;
    *(uint8_t*)0x7fff001fef42 = t464;
    *(uint8_t*)0x7fff001fef41 = t465;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t466;
    *(uint8_t*)0x7fff001fef66 = t467;
    *(uint8_t*)0x7fff001fef65 = t468;
    *(uint8_t*)0x7fff001fef64 = t469;
    *(uint8_t*)0x7fff001fef63 = t470;
    *(uint8_t*)0x7fff001fef62 = t471;
    *(uint8_t*)0x7fff001fef61 = t472;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t473;
    *(uint8_t*)0x7fff001fef96 = t474;
    *(uint8_t*)0x7fff001fef95 = t475;
    *(uint8_t*)0x7fff001fef94 = t476;
    *(uint8_t*)0x7fff001fef93 = t477;
    *(uint8_t*)0x7fff001fef92 = t478;
    *(uint8_t*)0x7fff001fef91 = t479;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t480;
    *(uint8_t*)0x7fff001fef9e = t481;
    *(uint8_t*)0x7fff001fef9d = t482;
    *(uint8_t*)0x7fff001fef9c = t483;
    *(uint8_t*)0x7fff001fef9b = t484;
    *(uint8_t*)0x7fff001fef9a = t485;
    *(uint8_t*)0x7fff001fef99 = t486;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140457307: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142389aaa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142389abb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141feb299: push rbp
    *(uint8_t*)0x7fff001fee37 = t466;
    *(uint8_t*)0x7fff001fee36 = t467;
    *(uint8_t*)0x7fff001fee35 = t468;
    *(uint8_t*)0x7fff001fee34 = t469;
    *(uint8_t*)0x7fff001fee33 = t470;
    *(uint8_t*)0x7fff001fee32 = t471;
    *(uint8_t*)0x7fff001fee31 = t472;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141feb2a8: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141feb2b4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t494;
    *(uint8_t*)0x7fff001fed26 = t495;
    *(uint8_t*)0x7fff001fed25 = t496;
    *(uint8_t*)0x7fff001fed24 = t497;
    *(uint8_t*)0x7fff001fed23 = t498;
    *(uint8_t*)0x7fff001fed22 = t499;
    *(uint8_t*)0x7fff001fed21 = t500;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x141feb2c0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t501;
    *(uint8_t*)0x7fff001fedc6 = t502;
    *(uint8_t*)0x7fff001fedc5 = t503;
    *(uint8_t*)0x7fff001fedc4 = t504;
    *(uint8_t*)0x7fff001fedc3 = t505;
    *(uint8_t*)0x7fff001fedc2 = t506;
    *(uint8_t*)0x7fff001fedc1 = t507;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141feb2cc: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x141feb2e7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x21fb1292c98a16fe;

    // 0x141feb2f0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2863;

    // 0x141feb301: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2844;

    // 0x141feb30f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2902;

    // 0x141feb353: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t508;
    *(uint8_t*)0x7fff001fedf6 = t509;
    *(uint8_t*)0x7fff001fedf5 = t510;
    *(uint8_t*)0x7fff001fedf4 = t511;
    *(uint8_t*)0x7fff001fedf3 = t512;
    *(uint8_t*)0x7fff001fedf2 = t513;
    *(uint8_t*)0x7fff001fedf1 = t514;
    *(uint64_t*)0x7fff001fedf0 = v2984;

    // 0x141feb363: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t515;
    *(uint8_t*)0x7fff001fed4e = t516;
    *(uint8_t*)0x7fff001fed4d = t517;
    *(uint8_t*)0x7fff001fed4c = t518;
    *(uint8_t*)0x7fff001fed4b = t519;
    *(uint8_t*)0x7fff001fed4a = t520;
    *(uint8_t*)0x7fff001fed49 = t521;
    *(uint64_t*)0x7fff001fed48 = v3001;

    // 0x141feb372: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3014;

    // 0x141feb381: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t522;
    *(uint8_t*)0x7fff001fed46 = t523;
    *(uint8_t*)0x7fff001fed45 = t524;
    *(uint8_t*)0x7fff001fed44 = t525;
    *(uint8_t*)0x7fff001fed43 = t526;
    *(uint8_t*)0x7fff001fed42 = t527;
    *(uint8_t*)0x7fff001fed41 = t528;
    *(uint64_t*)0x7fff001fed40 = v3027;

    // 0x141feb390: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v3040;

    // 0x141feb39f: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3053;

    // 0x141feb3ae: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t529;
    *(uint8_t*)0x7fff001fedb6 = t530;
    *(uint8_t*)0x7fff001fedb5 = t531;
    *(uint8_t*)0x7fff001fedb4 = t532;
    *(uint8_t*)0x7fff001fedb3 = t533;
    *(uint8_t*)0x7fff001fedb2 = t534;
    *(uint8_t*)0x7fff001fedb1 = t535;
    *(uint64_t*)0x7fff001fedb0 = v3066;

    // 0x141feb3ba: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3079;

    // 0x141feb3c9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t536;
    *(uint8_t*)0x7fff001fedde = t537;
    *(uint8_t*)0x7fff001feddd = t538;
    *(uint8_t*)0x7fff001feddc = t539;
    *(uint8_t*)0x7fff001feddb = t540;
    *(uint8_t*)0x7fff001fedda = t541;
    *(uint8_t*)0x7fff001fedd9 = t542;
    *(uint64_t*)0x7fff001fedd8 = v3092;

    // 0x141feb3d5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t543;
    *(uint8_t*)0x7fff001fedbe = t544;
    *(uint8_t*)0x7fff001fedbd = t545;
    *(uint8_t*)0x7fff001fedbc = t546;
    *(uint8_t*)0x7fff001fedbb = t547;
    *(uint8_t*)0x7fff001fedba = t548;
    *(uint8_t*)0x7fff001fedb9 = t549;
    *(uint64_t*)0x7fff001fedb8 = v3105;

    // 0x141feb47f: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3229;

    // 0x141feb570: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3515;

    // 0x141feb5c7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x677e636b29d86220;

    // 0x141feb5d5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3701;

    // 0x141feb643: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3831;

    // 0x141feb679: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3896;

    // 0x141feb68a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3913;

    // 0x141feb69b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3118;

    // 0x141feb6ca: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xff;

    // 0x141feb6ed: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141feb839: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141feb84b: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xff;

    // 0x141feb858: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141feb86c: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141feb8c4: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v4723;

    // 0x141feb911: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4811;

    // 0x141feb91b: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4189;

    // 0x141feb9d0: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v5022;

    // 0x141feba41: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v5158;

    // 0x141feba4b: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t550;
    *(uint8_t*)0x7fff001fed66 = t551;
    *(uint8_t*)0x7fff001fed65 = t552;
    *(uint8_t*)0x7fff001fed64 = t553;
    *(uint8_t*)0x7fff001fed63 = t554;
    *(uint8_t*)0x7fff001fed62 = t555;
    *(uint8_t*)0x7fff001fed61 = t556;
    *(uint64_t*)0x7fff001fed60 = v5173;

    // 0x141feba74: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5224;

    // 0x141febabd: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5313;

    // 0x141febafa: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5384;

    // 0x141febb02: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v4920;

    // 0x141febb1c: cmp r15, rax
    *(bytes<0>*)<sym> = t557;

    // 0x141febb22: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5445;

    // 0x141febb31: and eax, edi
    *(bytes<0>*)<sym> = t558;

    // 0x141febb36: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t559;
    *(uint8_t*)0x7fff001fee06 = t560;
    *(uint8_t*)0x7fff001fee05 = t561;
    *(uint8_t*)0x7fff001fee04 = t562;
    *(uint8_t*)0x7fff001fee03 = t563;
    *(uint8_t*)0x7fff001fee02 = t564;
    *(uint8_t*)0x7fff001fee01 = t565;
    *(uint64_t*)0x7fff001fee00 = v5463;

    // 0x141febb7b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5551;

    // 0x141febb96: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141febc95: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5881;

    // 0x141febcaa: or r13d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t566;

    // 0x141febd55: and r13d, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x141febd6c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa558327b3d921f13;

    // 0x141febdb1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2efea39b52b3ab6f;

    // 0x141febdef: mov qword ptr [r14 + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xbf;
    *(uint64_t*)0x7fff001ff008 = v6293;

    // 0x141febe0a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x737e59ca1036ed7a;

    // 0x141febe7a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t568;
    *(uint8_t*)0x7fff001fee1e = t569;
    *(uint8_t*)0x7fff001fee1d = t570;
    *(uint8_t*)0x7fff001fee1c = t571;
    *(uint8_t*)0x7fff001fee1b = t572;
    *(uint8_t*)0x7fff001fee1a = t573;
    *(uint8_t*)0x7fff001fee19 = t574;
    *(uint64_t*)0x7fff001fee18 = v6489;

    // 0x141febe87: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t575;

    // 0x141febe8f: and eax, esi
    *(bytes<0>*)<sym> = t576;

    // 0x141febe9d: cmp eax, edx
    *(bytes<0>*)<sym> = t577;

    // 0x141febea2: add esi, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x141febeb2: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t579;

    // 0x141febecd: movzx eax, cl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x141febf34: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6723;

    // 0x141febf49: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t582;
    *(uint8_t*)0x7fff001fee0e = t583;
    *(uint8_t*)0x7fff001fee0d = t584;
    *(uint8_t*)0x7fff001fee0c = t585;
    *(uint8_t*)0x7fff001fee0b = t586;
    *(uint8_t*)0x7fff001fee0a = t587;
    *(uint8_t*)0x7fff001fee09 = t588;
    *(uint64_t*)0x7fff001fee08 = v6742;

    // 0x141febf71: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t589;
    *(uint8_t*)0x7fff001fee2e = t590;
    *(uint8_t*)0x7fff001fee2d = t591;
    *(uint8_t*)0x7fff001fee2c = t592;
    *(uint8_t*)0x7fff001fee2b = t593;
    *(uint8_t*)0x7fff001fee2a = t594;
    *(uint8_t*)0x7fff001fee29 = t595;
    *(uint64_t*)0x7fff001fee28 = v6807;

    // 0x141febf86: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v6842;

    // 0x141febfa1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6895;

    // 0x141febfaf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t596;
    *(uint8_t*)0x7fff001fedf6 = t597;
    *(uint8_t*)0x7fff001fedf5 = t598;
    *(uint8_t*)0x7fff001fedf4 = t599;
    *(uint8_t*)0x7fff001fedf3 = t600;
    *(uint8_t*)0x7fff001fedf2 = t601;
    *(uint8_t*)0x7fff001fedf1 = t602;
    *(uint64_t*)0x7fff001fedf0 = v6926;

    // 0x141febfbd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6957;

    // 0x141febff5: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t603;
    *(uint8_t*)0x7fff001fedd6 = t604;
    *(uint8_t*)0x7fff001fedd5 = t605;
    *(uint8_t*)0x7fff001fedd4 = t606;
    *(uint8_t*)0x7fff001fedd3 = t607;
    *(uint8_t*)0x7fff001fedd2 = t608;
    *(uint8_t*)0x7fff001fedd1 = t609;
    *(uint64_t*)0x7fff001fedd0 = v7032;

    // 0x141fec066: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t610;
    *(uint8_t*)0x7fff001fee46 = t611;
    *(uint8_t*)0x7fff001fee45 = t612;
    *(uint8_t*)0x7fff001fee44 = t613;
    *(uint8_t*)0x7fff001fee43 = t614;
    *(uint8_t*)0x7fff001fee42 = t615;
    *(uint8_t*)0x7fff001fee41 = t616;
    *(uint64_t*)0x7fff001fee40 = v7137;

    // 0x141fec06a: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v7127;

    // 0x141fec07d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t624;
    *(uint8_t*)0x7fff001fee76 = t625;
    *(uint8_t*)0x7fff001fee75 = t626;
    *(uint8_t*)0x7fff001fee74 = t627;
    *(uint8_t*)0x7fff001fee73 = t628;
    *(uint8_t*)0x7fff001fee72 = t629;
    *(uint8_t*)0x7fff001fee71 = t630;
    *(uint64_t*)0x7fff001fee70 = v7173;

    // 0x141fec0c0: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t631;
    *(uint8_t*)0x7fff001fee96 = t632;
    *(uint8_t*)0x7fff001fee95 = t633;
    *(uint8_t*)0x7fff001fee94 = t634;
    *(uint8_t*)0x7fff001fee93 = t635;
    *(uint8_t*)0x7fff001fee92 = t636;
    *(uint8_t*)0x7fff001fee91 = t637;
    *(uint64_t*)0x7fff001fee90 = v7230;

    // 0x141fec0ec: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t638;
    *(uint8_t*)0x7fff001fef2e = t639;
    *(uint8_t*)0x7fff001fef2d = t640;
    *(uint8_t*)0x7fff001fef2c = t641;
    *(uint8_t*)0x7fff001fef2b = t642;
    *(uint8_t*)0x7fff001fef2a = t643;
    *(uint8_t*)0x7fff001fef29 = t644;
    *(uint64_t*)0x7fff001fef28 = v7267;

    // 0x141fec109: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7298;

    // 0x141fec134: mov qword ptr [r12 + 0x108], rsi
    *(uint64_t*)0x7fff001fef48 = v7333;

    // 0x141fec155: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t645;
    *(uint8_t*)0x7fff001fef66 = t646;
    *(uint8_t*)0x7fff001fef65 = t647;
    *(uint8_t*)0x7fff001fef64 = t648;
    *(uint8_t*)0x7fff001fef63 = t649;
    *(uint8_t*)0x7fff001fef62 = t650;
    *(uint8_t*)0x7fff001fef61 = t651;
    *(uint64_t*)0x7fff001fef60 = v7366;

    // 0x141fec180: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v7401;

    // 0x141fec1a9: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t652;
    *(uint8_t*)0x7fff001fefb6 = t653;
    *(uint8_t*)0x7fff001fefb5 = t654;
    *(uint8_t*)0x7fff001fefb4 = t655;
    *(uint8_t*)0x7fff001fefb3 = t656;
    *(uint8_t*)0x7fff001fefb2 = t657;
    *(uint8_t*)0x7fff001fefb1 = t658;
    *(uint64_t*)0x7fff001fefb0 = v7462;

    // 0x141fec1c5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t659;
    *(uint8_t*)0x7fff001fefde = t660;
    *(uint8_t*)0x7fff001fefdd = t661;
    *(uint8_t*)0x7fff001fefdc = t662;
    *(uint8_t*)0x7fff001fefdb = t663;
    *(uint8_t*)0x7fff001fefda = t664;
    *(uint8_t*)0x7fff001fefd9 = t665;
    *(uint64_t*)0x7fff001fefd8 = v7491;

    // 0x1403cabda: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1403cabde;

    // 0x14027bf43: cmp r8, 8
    *(bytes<0>*)<sym> = t666;

    // 0x14027bf80: test r8, r8
    *(bytes<0>*)<sym> = v7590;

    // 0x1403cabe6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403cabeb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t667;
    *(uint8_t*)0x7fff001fee4e = t668;
    *(uint8_t*)0x7fff001fee4d = t669;
    *(uint8_t*)0x7fff001fee4c = t670;
    *(uint8_t*)0x7fff001fee4b = t671;
    *(uint8_t*)0x7fff001fee4a = t672;
    *(uint8_t*)0x7fff001fee49 = t673;
    *(uint64_t*)0x7fff001fee48 = v7584;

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
    *(uint8_t*)0x7fff001fee77 = t674;
    *(uint8_t*)0x7fff001fee76 = t675;
    *(uint8_t*)0x7fff001fee75 = t676;
    *(uint8_t*)0x7fff001fee74 = t677;
    *(uint8_t*)0x7fff001fee73 = t678;
    *(uint8_t*)0x7fff001fee72 = t679;
    *(uint8_t*)0x7fff001fee71 = t680;
    *(uint64_t*)0x7fff001fee70 = v7590;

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
    *(uint64_t*)0x7fff001fee88 = v7594;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t681;
    *(uint8_t*)0x7fff001fee96 = t682;
    *(uint8_t*)0x7fff001fee95 = t683;
    *(uint8_t*)0x7fff001fee94 = t684;
    *(uint8_t*)0x7fff001fee93 = t685;
    *(uint8_t*)0x7fff001fee92 = t686;
    *(uint8_t*)0x7fff001fee91 = t687;
    *(uint64_t*)0x7fff001fee90 = v7596;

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
    *(uint8_t*)0x7fff001feecf = t688;
    *(uint8_t*)0x7fff001feece = t689;
    *(uint8_t*)0x7fff001feecd = t690;
    *(uint8_t*)0x7fff001feecc = t691;
    *(uint8_t*)0x7fff001feecb = t692;
    *(uint8_t*)0x7fff001feeca = t693;
    *(uint8_t*)0x7fff001feec9 = t694;
    *(uint64_t*)0x7fff001feec8 = v7604;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee37 = t695;
    *(uint8_t*)0x7fff001fee36 = t696;
    *(uint8_t*)0x7fff001fee35 = t697;
    *(uint8_t*)0x7fff001fee34 = t698;
    *(uint8_t*)0x7fff001fee33 = t699;
    *(uint8_t*)0x7fff001fee32 = t700;
    *(uint8_t*)0x7fff001fee31 = t701;
    *(uint64_t*)0x7fff001fee30 = v7662;

    // 0x14038d0a4: pushfq
    *(uint8_t*)0x7fff001fee2f = t702;
    *(uint8_t*)0x7fff001fee2e = t703;
    *(uint8_t*)0x7fff001fee2d = t704;
    *(uint8_t*)0x7fff001fee2c = t705;
    *(uint8_t*)0x7fff001fee2b = t706;
    *(uint8_t*)0x7fff001fee2a = t707;
    *(uint8_t*)0x7fff001fee29 = t708;
    *(uint64_t*)0x7fff001fee28 = t176;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = t709;
    *(uint8_t*)0x7fff001feed6 = t710;
    *(uint8_t*)0x7fff001feed5 = t711;
    *(uint8_t*)0x7fff001feed4 = t712;
    *(uint8_t*)0x7fff001feed3 = t713;
    *(uint8_t*)0x7fff001feed2 = t714;
    *(uint8_t*)0x7fff001feed1 = t708;
    *(uint64_t*)0x7fff001feed0 = v7891;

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
    *(uint8_t*)0x7fff001fee37 = t715;
    *(uint8_t*)0x7fff001fee36 = t716;
    *(uint8_t*)0x7fff001fee35 = t717;
    *(uint8_t*)0x7fff001fee34 = t718;
    *(uint8_t*)0x7fff001fee33 = t719;
    *(uint8_t*)0x7fff001fee32 = t720;
    *(uint8_t*)0x7fff001fee31 = t721;
    *(uint64_t*)0x7fff001fee30 = v7905;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7939;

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
    *(uint8_t*)0x7fff001fee2f = t722;
    *(uint8_t*)0x7fff001fee2e = t723;
    *(uint8_t*)0x7fff001fee2d = t724;
    *(uint8_t*)0x7fff001fee2c = t725;
    *(uint8_t*)0x7fff001fee2b = t726;
    *(uint8_t*)0x7fff001fee2a = t727;
    *(uint8_t*)0x7fff001fee29 = t728;
    *(uint64_t*)0x7fff001fee28 = v7952;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t729;
    *(uint8_t*)0x7fff001fee26 = t730;
    *(uint8_t*)0x7fff001fee25 = t731;
    *(uint8_t*)0x7fff001fee24 = t732;
    *(uint8_t*)0x7fff001fee23 = t733;
    *(uint8_t*)0x7fff001fee22 = t734;
    *(uint8_t*)0x7fff001fee21 = t735;
    *(uint64_t*)0x7fff001fee20 = v7634;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8014;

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
    *(uint8_t*)0x7fff001fef2f = t736;
    *(uint8_t*)0x7fff001fef2e = t737;
    *(uint8_t*)0x7fff001fef2d = t738;
    *(uint8_t*)0x7fff001fef2c = t739;
    *(uint8_t*)0x7fff001fef2b = t740;
    *(uint8_t*)0x7fff001fef2a = t741;
    *(uint8_t*)0x7fff001fef29 = t742;
    *(uint64_t*)0x7fff001fef28 = v7614;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t743;
    *(uint8_t*)0x7fff001fef36 = t744;
    *(uint8_t*)0x7fff001fef35 = t745;
    *(uint8_t*)0x7fff001fef34 = t746;
    *(uint8_t*)0x7fff001fef33 = t747;
    *(uint8_t*)0x7fff001fef32 = t748;
    *(uint8_t*)0x7fff001fef31 = t749;
    *(uint64_t*)0x7fff001fef30 = v8030;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t750;
    *(uint8_t*)0x7fff001fef3e = t751;
    *(uint8_t*)0x7fff001fef3d = t752;
    *(uint8_t*)0x7fff001fef3c = t753;
    *(uint8_t*)0x7fff001fef3b = t754;
    *(uint8_t*)0x7fff001fef3a = t755;
    *(uint8_t*)0x7fff001fef39 = t756;
    *(uint64_t*)0x7fff001fef38 = v7618;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t757;
    *(uint8_t*)0x7fff001fef46 = t758;
    *(uint8_t*)0x7fff001fef45 = t759;
    *(uint8_t*)0x7fff001fef44 = t760;
    *(uint8_t*)0x7fff001fef43 = t761;
    *(uint8_t*)0x7fff001fef42 = t762;
    *(uint8_t*)0x7fff001fef41 = t763;
    *(uint64_t*)0x7fff001fef40 = v7620;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7622;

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
    *(uint8_t*)0x7fff001fef67 = t764;
    *(uint8_t*)0x7fff001fef66 = t765;
    *(uint8_t*)0x7fff001fef65 = t766;
    *(uint8_t*)0x7fff001fef64 = t767;
    *(uint8_t*)0x7fff001fef63 = t768;
    *(uint8_t*)0x7fff001fef62 = t769;
    *(uint8_t*)0x7fff001fef61 = t770;
    *(uint64_t*)0x7fff001fef60 = v7626;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7628;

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
    *(uint8_t*)0x7fff001fef97 = t771;
    *(uint8_t*)0x7fff001fef96 = t772;
    *(uint8_t*)0x7fff001fef95 = t773;
    *(uint8_t*)0x7fff001fef94 = t774;
    *(uint8_t*)0x7fff001fef93 = t775;
    *(uint8_t*)0x7fff001fef92 = t776;
    *(uint8_t*)0x7fff001fef91 = t777;
    *(uint64_t*)0x7fff001fef90 = v8027;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t778;
    *(uint8_t*)0x7fff001fef9e = t779;
    *(uint8_t*)0x7fff001fef9d = t780;
    *(uint8_t*)0x7fff001fef9c = t781;
    *(uint8_t*)0x7fff001fef9b = t782;
    *(uint8_t*)0x7fff001fef9a = t783;
    *(uint8_t*)0x7fff001fef99 = t784;
    *(uint64_t*)0x7fff001fef98 = v7636;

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
    *(uint8_t*)0x7fff001fefb7 = t785;
    *(uint8_t*)0x7fff001fefb6 = t786;
    *(uint8_t*)0x7fff001fefb5 = t787;
    *(uint8_t*)0x7fff001fefb4 = t788;
    *(uint8_t*)0x7fff001fefb3 = t789;
    *(uint8_t*)0x7fff001fefb2 = t790;
    *(uint8_t*)0x7fff001fefb1 = t791;
    *(uint64_t*)0x7fff001fefb0 = v7640;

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

    // 0x1403cabf5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8301;

    // 0x141ada155: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8334;

    // 0x141ada166: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0x6c;
    *(uint8_t*)0x7fff001fefdc = 0xef;
    *(uint8_t*)0x7fff001fefdb = 0xf4;
    *(uint8_t*)0x7fff001fefda = 0x28;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8355;

    // 0x1406ecf2b: push rbp
    *(uint8_t*)0x7fff001fee37 = t764;
    *(uint8_t*)0x7fff001fee36 = t765;
    *(uint8_t*)0x7fff001fee35 = t766;
    *(uint8_t*)0x7fff001fee34 = t767;
    *(uint8_t*)0x7fff001fee33 = t768;
    *(uint8_t*)0x7fff001fee32 = t769;
    *(uint8_t*)0x7fff001fee31 = t770;
    *(uint64_t*)0x7fff001fee30 = v7626;

    // 0x1406ecf64: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe907b3eefe33322e;

    // 0x1406ecf67: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v8420;

    // 0x1406ecf6f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8459;

    // 0x1406ecfae: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v8418;

    // 0x1406ecfb5: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v8531;

    // 0x1406ecff4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8613;

    // 0x1406ed03e: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t792;
    *(uint8_t*)0x7fff001fee16 = t793;
    *(uint8_t*)0x7fff001fee15 = t794;
    *(uint8_t*)0x7fff001fee14 = t795;
    *(uint8_t*)0x7fff001fee13 = t796;
    *(uint8_t*)0x7fff001fee12 = t797;
    *(uint8_t*)0x7fff001fee11 = t798;
    *(uint64_t*)0x7fff001fee10 = v8416;

    // 0x1406ed074: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t799;
    *(uint8_t*)0x7fff001fed2e = t800;
    *(uint8_t*)0x7fff001fed2d = t801;
    *(uint8_t*)0x7fff001fed2c = t802;
    *(uint8_t*)0x7fff001fed2b = t803;
    *(uint8_t*)0x7fff001fed2a = t804;
    *(uint8_t*)0x7fff001fed29 = t805;
    *(uint64_t*)0x7fff001fed28 = v8703;

    // 0x1406ed0d7: cmp r10, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x1406ed0de: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x2;
    *(uint8_t*)0x7fff001fec8e = 0xb;
    *(uint8_t*)0x7fff001fec8d = 0xab;
    *(uint8_t*)0x7fff001fec8c = 0x1c;
    *(uint8_t*)0x7fff001fec8b = 0x7a;
    *(uint8_t*)0x7fff001fec8a = 0x3;
    *(uint8_t*)0x7fff001fec89 = 0xe0;
    *(uint64_t*)0x7fff001fec88 = v8907;

    // 0x1406ed0ea: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t807;
    *(uint8_t*)0x7fff001fecd6 = t808;
    *(uint8_t*)0x7fff001fecd5 = t809;
    *(uint8_t*)0x7fff001fecd4 = t810;
    *(uint8_t*)0x7fff001fecd3 = t811;
    *(uint8_t*)0x7fff001fecd2 = t812;
    *(uint8_t*)0x7fff001fecd1 = t813;
    *(uint64_t*)0x7fff001fecd0 = v8920;

    // 0x1406ed0f6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t814;
    *(uint8_t*)0x7fff001fedb6 = t815;
    *(uint8_t*)0x7fff001fedb5 = t816;
    *(uint8_t*)0x7fff001fedb4 = t817;
    *(uint8_t*)0x7fff001fedb3 = t818;
    *(uint8_t*)0x7fff001fedb2 = t819;
    *(uint8_t*)0x7fff001fedb1 = t820;
    *(uint64_t*)0x7fff001fedb0 = v8933;

    // 0x1406ed102: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t821;
    *(uint8_t*)0x7fff001fedee = t822;
    *(uint8_t*)0x7fff001feded = t823;
    *(uint8_t*)0x7fff001fedec = t824;
    *(uint8_t*)0x7fff001fedeb = t825;
    *(uint8_t*)0x7fff001fedea = t826;
    *(uint8_t*)0x7fff001fede9 = t827;
    *(uint64_t*)0x7fff001fede8 = v8946;

    // 0x1406ed10e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x40;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x3d;
    *(uint64_t*)0x7fff001fec80 = v8959;

    // 0x1406ed11d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t828;
    *(uint8_t*)0x7fff001fecae = t829;
    *(uint8_t*)0x7fff001fecad = t830;
    *(uint8_t*)0x7fff001fecac = t831;
    *(uint8_t*)0x7fff001fecab = t832;
    *(uint8_t*)0x7fff001fecaa = t833;
    *(uint8_t*)0x7fff001feca9 = t834;
    *(uint64_t*)0x7fff001feca8 = v8972;

    // 0x1406ed12c: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = t835;
    *(uint8_t*)0x7fff001febe6 = t836;
    *(uint8_t*)0x7fff001febe5 = t837;
    *(uint8_t*)0x7fff001febe4 = t838;
    *(uint8_t*)0x7fff001febe3 = t839;
    *(uint8_t*)0x7fff001febe2 = t840;
    *(uint8_t*)0x7fff001febe1 = t841;
    *(uint64_t*)0x7fff001febe0 = v8985;

    // 0x1406ed13b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t842;
    *(uint8_t*)0x7fff001fed26 = t843;
    *(uint8_t*)0x7fff001fed25 = t844;
    *(uint8_t*)0x7fff001fed24 = t845;
    *(uint8_t*)0x7fff001fed23 = t846;
    *(uint8_t*)0x7fff001fed22 = t847;
    *(uint8_t*)0x7fff001fed21 = t848;
    *(uint64_t*)0x7fff001fed20 = v8998;

    // 0x1406ed14a: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v9011;

    // 0x1406ed159: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t849;
    *(uint8_t*)0x7fff001fec96 = t850;
    *(uint8_t*)0x7fff001fec95 = t851;
    *(uint8_t*)0x7fff001fec94 = t852;
    *(uint8_t*)0x7fff001fec93 = t853;
    *(uint8_t*)0x7fff001fec92 = t854;
    *(uint8_t*)0x7fff001fec91 = t855;
    *(uint64_t*)0x7fff001fec90 = v9024;

    // 0x1406ed168: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9037;

    // 0x1406ed177: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t856;
    *(uint8_t*)0x7fff001fed9e = t857;
    *(uint8_t*)0x7fff001fed9d = t858;
    *(uint8_t*)0x7fff001fed9c = t859;
    *(uint8_t*)0x7fff001fed9b = t860;
    *(uint8_t*)0x7fff001fed9a = t861;
    *(uint8_t*)0x7fff001fed99 = t862;
    *(uint64_t*)0x7fff001fed98 = v9050;

    // 0x1406ed186: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t863;
    *(uint8_t*)0x7fff001febce = t864;
    *(uint8_t*)0x7fff001febcd = t865;
    *(uint8_t*)0x7fff001febcc = t866;
    *(uint8_t*)0x7fff001febcb = t867;
    *(uint8_t*)0x7fff001febca = t868;
    *(uint8_t*)0x7fff001febc9 = t869;
    *(uint64_t*)0x7fff001febc8 = v9063;

    // 0x1406ed19b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9078;

    // 0x1406ed1ac: and r13d, edi
    *(bytes<0>*)<sym> = t870;

    // 0x1406ed1bf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xb9;
    *(uint8_t*)0x7fff001fedf6 = 0xd0;
    *(uint8_t*)0x7fff001fedf5 = 0x85;
    *(uint8_t*)0x7fff001fedf4 = 0xb3;
    *(uint64_t*)0x7fff001fedf0 = v9105;

    // 0x1406ed1e4: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t871;
    *(uint8_t*)0x7fff001fed36 = t872;
    *(uint8_t*)0x7fff001fed35 = t873;
    *(uint8_t*)0x7fff001fed34 = t874;
    *(uint8_t*)0x7fff001fed33 = t875;
    *(uint8_t*)0x7fff001fed32 = t876;
    *(uint8_t*)0x7fff001fed31 = t877;
    *(uint64_t*)0x7fff001fed30 = v9096;

    // 0x1406ed21a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xffffffc000007fff;

    // 0x1406ed29c: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9228;

    // 0x1406ed31c: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v9512;

    // 0x1406ed336: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t878;
    *(uint8_t*)0x7fff001fed5e = t879;
    *(uint8_t*)0x7fff001fed5d = t880;
    *(uint8_t*)0x7fff001fed5c = t881;
    *(uint8_t*)0x7fff001fed5b = t875;
    *(uint8_t*)0x7fff001fed5a = t876;
    *(uint8_t*)0x7fff001fed59 = t877;
    *(uint64_t*)0x7fff001fed58 = v9548;

    // 0x1406ed348: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9578;

    // 0x1406ed36c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9610;

    // 0x1406ed389: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9659;

    // 0x1406ed3a9: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v9632;

    // 0x1406ed3bf: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9695;

    // 0x1406ed3d8: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed3e1: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed40b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed422: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed42d: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed4b1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10123;

    // 0x1406ed4be: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed4c4: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v8297;

    // 0x1406ed4fc: mov dword ptr [rbp - 0xc8], r11d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x41;
    *(uint32_t*)0x7fff001fed68 = 0x41f6;

    // 0x1406ed50f: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v10271;

    // 0x1406ed519: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x8b;

    // 0x1406ed52f: cmp di, r10w
    *(bytes<0>*)<sym> = 0x2000;

    // 0x1406ed539: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0x4000;

    // 0x1406ed544: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x1406ed551: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x12cf;

    // 0x1406ed563: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed56a: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed57d: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v10445;

    // 0x1406ed5ad: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10541;

    // 0x1406ed5f4: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v10659;

    // 0x1406ed606: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v10686;

    // 0x1406ed61a: cmp r9w, ax
    *(bytes<0>*)<sym> = 0xba61;

    // 0x1406ed625: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v10733;

    // 0x1406ed65a: mov dword ptr [rbp - 0xc4], r10d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x3e;
    *(uint8_t*)0x7fff001fed6d = 0x46;
    *(uint32_t*)0x7fff001fed6c = 0x3e469b;

    // 0x1406ed66a: mov dword ptr [rbp - 0x158], r10d
    *(uint32_t*)0x7fff001fecd8 = 0x469b;

    // 0x1406ed688: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x3698;

    // 0x1406ed693: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x4968;

    // 0x1406ed6a3: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x7d33;

    // 0x1406ed6b5: cmp r15w, cx
    *(bytes<0>*)<sym> = 0xfd33;

    // 0x1406ed721: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xfcea;

    // 0x1406ed74b: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x2000;

    // 0x1406ed7bd: cmp dword ptr [rbp - 0x158], 0x3e0a
    *(bytes<0>*)<sym> = 0x891;

    // 0x1406ed7db: cmp di, si
    *(bytes<0>*)<sym> = 0xf76f;

    // 0x1406ed7e8: test cx, cx
    *(bytes<0>*)<sym> = 0x22;

    // 0x1406ed7f0: cmp ax, si
    *(bytes<0>*)<sym> = 0xffde;

    // 0x1406ed813: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x5050;

    // 0x1406ed819: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed87a: cmp bx, di
    *(bytes<0>*)<sym> = 0x22bd;

    // 0x1406ed894: cmp di, si
    *(bytes<0>*)<sym> = 0x1192;

    // 0x1406ed8f1: cmp dx, cx
    *(bytes<0>*)<sym> = 0x9c00;

    // 0x1406ed902: cmp si, bx
    *(bytes<0>*)<sym> = 0x1bf;

    // 0x1406ed91f: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x12df;

    // 0x1406ed965: cmp rcx, rax
    *(bytes<0>*)<sym> = t882;

    // 0x1406ed968: adc esi, 0
    *(bytes<0>*)<sym> = t883;

    // 0x1406ed972: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t884;
    *(uint8_t*)0x7fff001fed9e = t885;
    *(uint8_t*)0x7fff001fed9d = t886;
    *(uint8_t*)0x7fff001fed9c = t887;
    *(uint8_t*)0x7fff001fed9b = t888;
    *(uint8_t*)0x7fff001fed9a = t889;
    *(uint8_t*)0x7fff001fed99 = t890;
    *(uint64_t*)0x7fff001fed98 = v12000;

    // 0x1406ed9c3: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t891;
    *(uint8_t*)0x7fff001fedae = t892;
    *(uint8_t*)0x7fff001fedad = t893;
    *(uint8_t*)0x7fff001fedac = t894;
    *(uint8_t*)0x7fff001fedab = t895;
    *(uint8_t*)0x7fff001fedaa = t896;
    *(uint8_t*)0x7fff001feda9 = t897;
    *(uint64_t*)0x7fff001feda8 = v12068;

    // 0x1406ed9e0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ed9e3: adc esi, r8d
    *(bytes<0>*)<sym> = t898;

    // 0x1406eda03: cmp rcx, rdx
    *(bytes<0>*)<sym> = v12150;

    // 0x1406eda06: adc r8d, 0
    *(bytes<0>*)<sym> = t899;

    // 0x1406eda4d: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eda55: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x3;

    // 0x1406eda9b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xed;
    *(uint8_t*)0x7fff001fed1a = 0x68;
    *(uint8_t*)0x7fff001fed19 = 0x54;
    *(uint64_t*)0x7fff001fed18 = v12400;

    // 0x1406edab7: mov byte ptr [rbp - 0xc4], bl
    *(uint8_t*)0x7fff001fed6c = 0x32;

    // 0x1406edac5: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1406edad0: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1406edaf3: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xed;
    *(uint8_t*)0x7fff001fecea = 0x68;
    *(uint8_t*)0x7fff001fece9 = 0x54;
    *(uint64_t*)0x7fff001fece8 = v12344;

    // 0x1406edb00: mov byte ptr [rbp - 0xcc], bl
    *(uint8_t*)0x7fff001fed64 = 0x3;

    // 0x1406edb1f: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1406edb31: test r13b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1406edb3f: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1406edb4b: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1406edb7e: mov byte ptr [rdi + rsi], al
    *(uint8_t*)0x277 = 0x0;

    // 0x1406edc8d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v13000;

    // 0x1406edce3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8989c3293080a42d;

    // 0x1406edd1b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13235;

    // 0x1406edd2f: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v12863;

    // 0x1406edd5b: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406edd69: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406edd7d: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406edd84: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eddcf: cmp di, 1
    *(bytes<0>*)<sym> = 0x67ca;

    // 0x1406edde7: cmp si, 1
    *(bytes<0>*)<sym> = 0x77de;

    // 0x1406eddfa: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x49;
    *(uint8_t*)0x7fff001fecda = 0x6f;
    *(uint8_t*)0x7fff001fecd9 = 0xe7;
    *(uint64_t*)0x7fff001fecd8 = v13599;

    // 0x1406ede01: mov dword ptr [r9 + r10], r8d
    *(uint8_t*)0x7fff001fed0b = 0x49;
    *(uint8_t*)0x7fff001fed0a = 0x6f;
    *(uint8_t*)0x7fff001fed09 = 0xe7;
    *(uint8_t*)0x7fff001fed08 = 0xcb;
    *(uint32_t*)0x7fff001fed08 = 0x496fe7cb;

    // 0x1406ede54: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13186;

    // 0x1406ede99: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x7f;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x1f;
    *(uint8_t*)0x7fff001fec11 = 0xec;
    *(uint64_t*)0x7fff001fec10 = v13776;

    // 0x1406edec7: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x40;
    *(uint8_t*)0x7fff001fec1a = 0x1b;
    *(uint8_t*)0x7fff001fec19 = 0xd;
    *(uint64_t*)0x7fff001fec18 = v13824;

    // 0x1406edfb0: mov qword ptr [rbp - 0x210], r15
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v14089;

    // 0x1406edfba: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t900;
    *(uint8_t*)0x7fff001fece6 = t901;
    *(uint8_t*)0x7fff001fece5 = t902;
    *(uint8_t*)0x7fff001fece4 = t903;
    *(uint8_t*)0x7fff001fece3 = t904;
    *(uint8_t*)0x7fff001fece2 = t905;
    *(uint8_t*)0x7fff001fece1 = t906;
    *(uint64_t*)0x7fff001fece0 = v14104;

    // 0x1406ee00f: cmp r11, rcx
    *(bytes<0>*)<sym> = t907;

    // 0x1406ee01e: and ecx, ebx
    *(bytes<0>*)<sym> = t908;

    // 0x1406ee023: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t909;
    *(uint8_t*)0x7fff001fed96 = t910;
    *(uint8_t*)0x7fff001fed95 = t911;
    *(uint8_t*)0x7fff001fed94 = t912;
    *(uint8_t*)0x7fff001fed93 = t913;
    *(uint8_t*)0x7fff001fed92 = t914;
    *(uint8_t*)0x7fff001fed91 = t915;
    *(uint64_t*)0x7fff001fed90 = v14223;

    // 0x1406ee0dc: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14439;

    // 0x1406ee106: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee14b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee18e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee1c0: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14707;

    // 0x1406ee1d1: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febff = 0x5a;
    *(uint8_t*)0x7fff001febfe = 0xc4;
    *(uint8_t*)0x7fff001febfd = 0x83;
    *(uint8_t*)0x7fff001febfc = 0x6;
    *(uint8_t*)0x7fff001febfb = 0xb7;
    *(uint8_t*)0x7fff001febfa = 0x9d;
    *(uint8_t*)0x7fff001febf9 = 0xf0;
    *(uint64_t*)0x7fff001febf8 = v14736;

    // 0x1406ee222: mov qword ptr [rbp - 0x230], rbx
    *(uint8_t*)0x7fff001fec07 = t916;
    *(uint8_t*)0x7fff001fec06 = t917;
    *(uint8_t*)0x7fff001fec05 = t918;
    *(uint8_t*)0x7fff001fec04 = t919;
    *(uint8_t*)0x7fff001fec03 = t920;
    *(uint8_t*)0x7fff001fec02 = t921;
    *(uint8_t*)0x7fff001fec01 = t922;
    *(uint64_t*)0x7fff001fec00 = v14833;

    // 0x1406ee237: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14857;

    // 0x1406ee23e: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v14469;

    // 0x1406ee2cf: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15048;

    // 0x1406ee2e9: cmp r15, rcx
    *(bytes<0>*)<sym> = t923;

    // 0x1406ee32e: cmp r12, rcx
    *(bytes<0>*)<sym> = t924;

    // 0x1406ee36e: cmp r13, rcx
    *(bytes<0>*)<sym> = t925;

    // 0x1406ee379: and ecx, r14d
    *(bytes<0>*)<sym> = t926;

    // 0x1406ee3ad: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = t927;
    *(uint8_t*)0x7fff001fec0e = t928;
    *(uint8_t*)0x7fff001fec0d = t929;
    *(uint8_t*)0x7fff001fec0c = t930;
    *(uint8_t*)0x7fff001fec0b = t931;
    *(uint8_t*)0x7fff001fec0a = t932;
    *(uint8_t*)0x7fff001fec09 = t933;
    *(uint64_t*)0x7fff001fec08 = v15318;

    // 0x1406ee3f1: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15267;

    // 0x1406ee3ff: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t934;
    *(uint8_t*)0x7fff001fed26 = t935;
    *(uint8_t*)0x7fff001fed25 = t936;
    *(uint8_t*)0x7fff001fed24 = t937;
    *(uint8_t*)0x7fff001fed23 = t938;
    *(uint8_t*)0x7fff001fed22 = t939;
    *(uint8_t*)0x7fff001fed21 = t940;
    *(uint64_t*)0x7fff001fed20 = v15445;

    // 0x1406ee493: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v15585;

    // 0x1406ee4c9: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t941;
    *(uint8_t*)0x7fff001fecd6 = t942;
    *(uint8_t*)0x7fff001fecd5 = t943;
    *(uint8_t*)0x7fff001fecd4 = t944;
    *(uint8_t*)0x7fff001fecd3 = t945;
    *(uint8_t*)0x7fff001fecd2 = t946;
    *(uint8_t*)0x7fff001fecd1 = t947;
    *(uint64_t*)0x7fff001fecd0 = v15651;

    // 0x1406ee4da: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v15677;

    // 0x1406ee534: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v15772;

    // 0x1406ee62a: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t948;
    *(uint8_t*)0x7fff001fec56 = t949;
    *(uint8_t*)0x7fff001fec55 = t950;
    *(uint8_t*)0x7fff001fec54 = t951;
    *(uint8_t*)0x7fff001fec53 = t952;
    *(uint8_t*)0x7fff001fec52 = t953;
    *(uint8_t*)0x7fff001fec51 = t954;
    *(uint64_t*)0x7fff001fec50 = v16059;

    // 0x1406ee662: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t955;
    *(uint8_t*)0x7fff001fec5e = t956;
    *(uint8_t*)0x7fff001fec5d = t957;
    *(uint8_t*)0x7fff001fec5c = t958;
    *(uint8_t*)0x7fff001fec5b = t959;
    *(uint8_t*)0x7fff001fec5a = t960;
    *(uint8_t*)0x7fff001fec59 = t961;
    *(uint64_t*)0x7fff001fec58 = v16115;

    // 0x1406ee6c4: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v16203;

    // 0x1406ee6dc: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = t962;
    *(uint8_t*)0x7fff001fec36 = t963;
    *(uint8_t*)0x7fff001fec35 = t964;
    *(uint8_t*)0x7fff001fec34 = t965;
    *(uint8_t*)0x7fff001fec33 = t966;
    *(uint8_t*)0x7fff001fec32 = t967;
    *(uint8_t*)0x7fff001fec31 = t968;
    *(uint64_t*)0x7fff001fec30 = v16224;

    // 0x1406ee6e6: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = t969;
    *(uint8_t*)0x7fff001fec46 = t970;
    *(uint8_t*)0x7fff001fec45 = t971;
    *(uint8_t*)0x7fff001fec44 = t972;
    *(uint8_t*)0x7fff001fec43 = t973;
    *(uint8_t*)0x7fff001fec42 = t974;
    *(uint8_t*)0x7fff001fec41 = t975;
    *(uint64_t*)0x7fff001fec40 = v16243;

    // 0x1406ee712: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee71d: cmp sil, bl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1406ee752: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee75c: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee76a: cmp r13b, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1406ee776: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1406ee797: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0xf0;
    *(uint8_t*)0x7fff001fecb6 = 0x94;
    *(uint8_t*)0x7fff001fecb5 = 0x19;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0xf0941900;

    // 0x1406ee7f1: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xf6;
    *(uint8_t*)0x7fff001fed06 = 0xa8;
    *(uint8_t*)0x7fff001fed05 = 0xe3;
    *(uint8_t*)0x7fff001fed04 = 0xc0;
    *(uint64_t*)0x7fff001fed00 = v16659;

    // 0x1406ee848: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16772;

    // 0x1406ee85a: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v16794;

    // 0x1406ee86a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v16814;

    // 0x1406ee88b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v16859;

    // 0x1406ee89f: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee8a6: cmp bl, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1406ee8ac: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee8d0: cmp dil, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1406ee8f6: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1406ee900: cmp al, r13b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1406ee90a: test r9b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1406ee918: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee928: cmp bl, r13b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1406ee92e: test r8b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1406ee964: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v17267;

    // 0x1406ee994: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v17305;

    // 0x1406ee9ad: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee9b6: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee9ef: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ee9f9: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eea09: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eea14: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eea9a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v17775;

    // 0x1406eeaa7: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x6a;

    // 0x1406eeb0f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v17972;

    // 0x1406eebba: cmp word ptr [rbp - 0x48], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eebc7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18252;

    // 0x1406eebe9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v18280;

    // 0x1406eec0e: cmp word ptr [rbp - 0x60], si
    *(bytes<0>*)<sym> = 0xf900;

    // 0x1406eec46: cmp cx, si
    *(bytes<0>*)<sym> = 0xfb80;

    // 0x1406eec65: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18484;

    // 0x1406eec8d: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18538;

    // 0x1406eeca7: cmp cx, si
    *(bytes<0>*)<sym> = 0xda61;

    // 0x1406eecb9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v18614;

    // 0x1406eecbf: cmp ax, si
    *(bytes<0>*)<sym> = 0xf5d4;

    // 0x1406eed3d: cmp word ptr [rbp - 0x68], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eed46: test dword ptr [rbp - 0xb4], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eed89: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0xf3b5;

    // 0x1406eed97: cmp r8w, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x2c00;

    // 0x1406eeda4: cmp r13w, r8w
    *(bytes<0>*)<sym> = 0xf700;

    // 0x1406eedb1: cmp cx, word ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = 0xf300;

    // 0x1406eedbc: cmp di, cx
    *(bytes<0>*)<sym> = 0xe600;

    // 0x1406eedc7: cmp r8w, di
    *(bytes<0>*)<sym> = 0x3043;

    // 0x1406eee11: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v19131;

    // 0x1406eee2b: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x41f6;

    // 0x1406eee45: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xbe0a;

    // 0x1406eee50: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfe18;

    // 0x1406eee56: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x1e8;

    // 0x1406eee75: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19307;

    // 0x1406eef2b: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x42;

    // 0x1406eefb0: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x2;
    *(uint8_t*)0x7fff001fed81 = 0x22;
    *(uint32_t*)0x7fff001fed80 = 0x22200;

    // 0x1406eefc6: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406eefd1: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v19847;

    // 0x1406eefea: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x7b;
    *(uint8_t*)0x7fff001fec69 = 0xb;
    *(uint64_t*)0x7fff001fec68 = v19345;

    // 0x1406eeffc: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x4;
    *(uint32_t*)0x7fff001fecb8 = 0x4;

    // 0x1406ef01d: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0xf6;
    *(uint32_t*)0x7fff001fed74 = 0xf6;

    // 0x1406ef02b: cmp di, dx
    *(bytes<0>*)<sym> = 0x9537;

    // 0x1406ef031: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1406ef03a: cmp si, dx
    *(bytes<0>*)<sym> = 0xea7e;

    // 0x1406ef04f: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7c;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x7c01;

    // 0x1406ef060: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7b;
    *(uint8_t*)0x7fff001fed84 = 0xfd;
    *(uint32_t*)0x7fff001fed84 = 0x7bfd;

    // 0x1406ef078: mov dword ptr [rbp - 0x174], edi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x1406ef084: cmp word ptr [rbp - 0x10], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef08f: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20117;

    // 0x1406ef0e7: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1406ef0f0: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0xe;
    *(uint8_t*)0x7fff001fed8c = 0x60;
    *(uint32_t*)0x7fff001fed8c = 0xe60;

    // 0x1406ef10c: cmp word ptr [rbp - 0xe0], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef11e: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef124: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1406ef14e: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0xa46;

    // 0x1406ef15d: cmp ax, word ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0xd800;

    // 0x1406ef164: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1406ef16e: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1406ef181: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0xe60;

    // 0x1406ef195: cmp ax, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef1d9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v20629;

    // 0x1406ef1f2: cmp word ptr [rbp - 0xbc], cx
    *(bytes<0>*)<sym> = 0x84f5;

    // 0x1406ef20d: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x7b0b;

    // 0x1406ef21e: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x1406ef231: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x7ffc;

    // 0x1406ef263: cmp dx, word ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0xe200;

    // 0x1406ef276: cmp word ptr [rbp - 0x38], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef27e: cmp r10w, word ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef28d: cmp cx, r10w
    *(bytes<0>*)<sym> = 0xe60;

    // 0x1406ef2ea: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x18d0;

    // 0x1406ef2f9: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x6730;

    // 0x1406ef309: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xb9a0;

    // 0x1406ef310: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x4660;

    // 0x1406ef3b4: cmp di, r14w
    *(bytes<0>*)<sym> = 0xdd43;

    // 0x1406ef3b8: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21303;

    // 0x1406ef3d4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v21392;

    // 0x1406ef3db: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x25;
    *(uint32_t*)0x7fff001fedd0 = 0x252d;

    // 0x1406ef3e8: cmp si, dx
    *(bytes<0>*)<sym> = 0xee6e;

    // 0x1406ef3ee: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x1192;

    // 0x1406ef401: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0xf8;

    // 0x1406ef416: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21518;

    // 0x1406ef42e: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1406ef46e: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x28;

    // 0x1406ef484: mov dword ptr [rbp - 0x6c], r14d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x6a;
    *(uint32_t*)0x7fff001fedc4 = 0x6a;

    // 0x1406ef48e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x10;
    *(uint64_t*)0x7fff001feda0 = v21689;

    // 0x1406ef497: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21624;

    // 0x1406ef4a3: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x11;

    // 0x1406ef4ab: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x27;

    // 0x1406ef4b1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x2;
    *(uint64_t*)0x7fff001fee28 = v21742;

    // 0x1406ef4c7: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21785;

    // 0x1406ef4f0: mov dword ptr [rbp - 0xf0], ecx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1406ef50e: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x8;
    *(uint8_t*)0x7fff001fed01 = 0x13;
    *(uint32_t*)0x7fff001fed00 = 0x81300;

    // 0x1406ef52d: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x5b;

    // 0x1406ef539: cmp word ptr [rbp - 0x40], r11w
    *(bytes<0>*)<sym> = 0xec00;

    // 0x1406ef542: mov dword ptr [rbp - 0xc0], r12d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1406ef54f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21987;

    // 0x1406ef560: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v22020;

    // 0x1406ef569: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef572: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1406ef5b9: mov dword ptr [rbp - 0x2c], r11d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x1a;
    *(uint8_t*)0x7fff001fee04 = 0xac;
    *(uint32_t*)0x7fff001fee04 = 0x1aac;

    // 0x1406ef5c9: mov dword ptr [rbp - 0x78], r15d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x14;
    *(uint32_t*)0x7fff001fedb8 = 0x1400;

    // 0x1406ef5da: mov dword ptr [rbp - 0x40], r8d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1406ef5e1: cmp word ptr [rbp - 0xf0], di
    *(bytes<0>*)<sym> = 0xec00;

    // 0x1406ef5ec: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22237;

    // 0x1406ef5f6: cmp r15w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef617: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0xe;
    *(uint32_t*)0x7fff001fee10 = 0xe36;

    // 0x1406ef62e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3;
    *(uint64_t*)0x7fff001fee20 = v22324;

    // 0x1406ef643: mov dword ptr [rbp - 0x28], r11d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0xd;
    *(uint32_t*)0x7fff001fee08 = 0xd56;

    // 0x1406ef652: shr dword ptr [rbp - 0x38], 7
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1406ef66e: cmp dx, r14w
    *(bytes<0>*)<sym> = 0xe400;

    // 0x1406ef6bd: cmp ax, r9w
    *(bytes<0>*)<sym> = 0xef6b;

    // 0x1406ef6c5: cmp di, word ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x1880;

    // 0x1406ef6d1: cmp r10w, di
    *(bytes<0>*)<sym> = 0x1300;

    // 0x1406ef6ef: mov qword ptr [r11 + rdi], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x1b;
    *(uint8_t*)0x7fff001fec79 = 0xd;
    *(uint64_t*)0x7fff001fec78 = v22620;

    // 0x1406ef6f9: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef702: cmp word ptr [rbp - 0x2c], r10w
    *(bytes<0>*)<sym> = 0xec95;

    // 0x1406ef74f: cmp word ptr [rbp - 0x40], si
    *(bytes<0>*)<sym> = 0xf2aa;

    // 0x1406ef75a: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0xd56;

    // 0x1406ef769: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef77a: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t976;
    *(uint8_t*)0x7fff001fee46 = t977;
    *(uint8_t*)0x7fff001fee45 = t978;
    *(uint8_t*)0x7fff001fee44 = t979;
    *(uint8_t*)0x7fff001fee43 = t980;
    *(uint8_t*)0x7fff001fee42 = t981;
    *(uint8_t*)0x7fff001fee41 = t982;
    *(uint64_t*)0x7fff001fee40 = v22856;

    // 0x1406ef784: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t983;
    *(uint8_t*)0x7fff001fee4e = t984;
    *(uint8_t*)0x7fff001fee4d = t985;
    *(uint8_t*)0x7fff001fee4c = t986;
    *(uint8_t*)0x7fff001fee4b = t987;
    *(uint8_t*)0x7fff001fee4a = t988;
    *(uint8_t*)0x7fff001fee49 = t989;
    *(uint64_t*)0x7fff001fee48 = v22869;

    // 0x1406ef78f: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t990;
    *(uint8_t*)0x7fff001fee76 = t991;
    *(uint8_t*)0x7fff001fee75 = t992;
    *(uint8_t*)0x7fff001fee74 = t993;
    *(uint8_t*)0x7fff001fee73 = t994;
    *(uint8_t*)0x7fff001fee72 = t995;
    *(uint8_t*)0x7fff001fee71 = t996;
    *(uint64_t*)0x7fff001fee70 = v22882;

    // 0x1406ef79a: mov qword ptr [rsi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t997;
    *(uint8_t*)0x7fff001fee96 = t998;
    *(uint8_t*)0x7fff001fee95 = t999;
    *(uint8_t*)0x7fff001fee94 = t1000;
    *(uint8_t*)0x7fff001fee93 = t1001;
    *(uint8_t*)0x7fff001fee92 = t1002;
    *(uint8_t*)0x7fff001fee91 = t1003;
    *(uint64_t*)0x7fff001fee90 = v22895;

    // 0x1406ef7a1: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef812: cmp dil, bl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1406ef81d: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef852: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1406ef85c: test r14b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1406ef86a: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef875: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ef94a: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1004;
    *(uint8_t*)0x7fff001fef2e = t1005;
    *(uint8_t*)0x7fff001fef2d = t1006;
    *(uint8_t*)0x7fff001fef2c = t1007;
    *(uint8_t*)0x7fff001fef2b = t1008;
    *(uint8_t*)0x7fff001fef2a = t1009;
    *(uint8_t*)0x7fff001fef29 = t1010;
    *(uint64_t*)0x7fff001fef28 = v23495;

    // 0x1406efae1: cmp r10, r8
    *(bytes<0>*)<sym> = v23935;

    // 0x1406efaef: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1011;
    *(uint8_t*)0x7fff001fef36 = t1012;
    *(uint8_t*)0x7fff001fef35 = t1013;
    *(uint8_t*)0x7fff001fef34 = t1014;
    *(uint8_t*)0x7fff001fef33 = t1015;
    *(uint8_t*)0x7fff001fef32 = t1016;
    *(uint8_t*)0x7fff001fef31 = t1017;
    *(uint64_t*)0x7fff001fef30 = v23605;

    // 0x1406efaf7: cmp r8, rsi
    *(bytes<0>*)<sym> = v23937;

    // 0x1406efafd: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v23765;
```
