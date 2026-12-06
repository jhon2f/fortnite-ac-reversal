# Devirtualized pseudocode — chain bdll_1803c439f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c439f` |
| seed | `0x217fa617e4f70aaa` |
| insns_emulated | `1658` |
| expected_insns | `777` |
| halt_reason | `cpu_fault=3 (disasm='loopne 0x52' va=0x50)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1472 |
| raw mem_writes | 1512 |
| stmts after lifting | 2984 |
| constant-only writes before fold | 1348 |
| constant-only writes after fold  | 1348 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 909 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x50
   rcx = 0x0
   rdx = 0x7fff001ff120
   r12 = 0x619b4c91673f2e56
   r13 = 0x7fff001ff030
   rsp = 0x7fff001feff8
   rip = 0x50
```

## CSE common sub-expressions

```
    t1 = (v2933 - v2931)
    t2 = (v2965 + v2943)
    t3 = (v3016 - v2981)
    t4 = (v3036 + v2981)
    t5 = (v3044 + v3032)
    t6 = (v4010 ^ v4008)
    t7 = (v4012 * v4008)
    t8 = (v4023 >> 0x3c)
    t9 = (v4032 >> 0x20)
   t10 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t11 = (v4041 ^ v4019)
   t12 = (v4070 * v4008)
   t13 = (v4081 ^ v4083)
   t14 = (v4085 * v4083)
   t15 = (v4096 >> 0x3c)
   t16 = (v4105 >> 0x20)
   t17 = (v4107 >> (zext<64>(extract<7:0>(v4098)) & 0x3f))
   t18 = (v4114 ^ v4092)
   t19 = (v4121 * v4083)
   t20 = (v4128 ^ v4077)
   t21 = (v4139 ^ v4141)
   t22 = (v4143 * v4141)
   t23 = (v4154 >> 0x3c)
   t24 = (v4163 >> 0x20)
   t25 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t26 = (v4179 ^ v4132)
   t27 = (v4172 ^ v4150)
   t28 = (v4188 * v4141)
   t29 = (v4195 ^ v4077)
   t30 = (v4206 ^ v4199)
   t31 = (v4208 | v4181)
   t32 = (v4222 ^ v4224)
   t33 = (v4226 * v4224)
   t34 = (v4237 >> 0x3c)
   t35 = (v4246 >> 0x20)
   t36 = (v4248 >> (zext<64>(extract<7:0>(v4239)) & 0x3f))
   t37 = (v4255 ^ v4233)
   t38 = (v4262 * v4224)
   t39 = (v4269 ^ v4077)
   t40 = (v4280 ^ v4273)
   t41 = (v4282 | v4215)
   t42 = concat(0x0, ((v4294 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4300)
   t44 = (v4376 | v4301)
   t45 = (v4398 | v4378)
   t46 = (v4423 * v4405)
   t47 = (v4429 + v4425)
   t48 = (v4431 * v2053)
   t49 = (v4903 ^ v4905)
   t50 = (v4907 * v4905)
   t51 = (v4918 >> 0x3c)
   t52 = (v4927 >> 0x20)
   t53 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t54 = (v4936 ^ v4914)
   t55 = (v4943 * v4905)
   t56 = (v4950 ^ v4077)
   t57 = (v4976 - v4754)
   t58 = (v4978 - v4812)
   t59 = (v4986 - v4863)
   t60 = (v4994 - v4972)
   t61 = (v5010 + v5002)
   t62 = (v5012 * v4301)
   t63 = (v5054 + v5062)
   t64 = (v5117 >> 0x21)
   t65 = (v5137 - v5119)
   t66 = (v5139 * v5151)
   t67 = (v5169 + v5119)
   t68 = zext<?>(v5192)
   t69 = (v5197 | v5195)
   t70 = -(v5199)
   t71 = (v5206 + v5193)
   t72 = (v5214 + 0x1ff)
   t73 = (v5193 + v5195)
   t74 = concat(0x0, ((v5247 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5263)
   t76 = (v5272 & v5222)
   t77 = (v5264 << 0x26)
   t78 = (v5274 | v5281)
   t79 = (v4496 - v5288)
   t80 = (v5426 - v5288)
   t81 = (v5433 - v5420)
   t82 = (v5449 + v5441)
   t83 = (v5420 + v5288)
   t84 = (v5412 - v5420)
   t85 = (v5459 + v5473)
   t86 = (v5461 - v5473)
   t87 = (v5451 - v5473)
   t88 = (v5477 + v5503)
   t89 = (v5493 - v5503)
   t90 = (v5515 * v5523)
   t91 = (v5525 + v5507)
   t92 = -(v5592)
   t93 = (v5602 | v5609)
   t94 = (v5609 | v5471)
   t95 = (v5618 * v5594)
   t96 = (v5625 + v5592)
   t97 = (v5655 - v5643)
   t98 = (v5673 + v5643)
   t99 = -(v5677)
  t100 = (v5633 - v5677)
  t101 = (v5713 + v5725)
  t102 = (v5705 - v5725)
  t103 = (v5697 - v5725)
  t104 = (v5729 + v5753)
  t105 = (v5745 - v5753)
  t106 = (v5765 * v5523)
  t107 = (v5773 + v5757)
  t108 = (v5809 - v5802)
  t109 = (v5819 + v5811)
  t110 = (v5802 + v5829)
  t111 = (v5835 - v5842)
  t112 = (v5858 + v5850)
  t113 = (v5874 - v5842)
  t114 = (v5881 - v5868)
  t115 = (v5897 + v5889)
  t116 = (v5821 - v5868)
  t117 = (v5907 - v5829)
  t118 = (v5868 + v5842)
  t119 = (v5915 - v5933)
  t120 = (v5899 - v5933)
  t121 = (v5923 + v5933)
  t122 = (v5945 - v5963)
  t123 = (v5953 + v5963)
  t124 = (v5983 + v5975)
  t125 = (v5967 * v4301)
  t126 = (v5985 + v5993)
  t127 = (v6018 - v6020)
  t128 = (v6022 * v5151)
  t129 = (v6030 + v6020)
  t130 = (v6304 * v6312)
  t131 = (v6314 + v6296)
  t132 = (v6440 * v6312)
  t133 = (v6432 + v6448)
  t134 = (v6483 + v6475)
  t135 = (v6485 * v6312)
  t136 = (v6503 + v6511)
  t137 = (v6566 * v6312)
  t138 = (v6610 + v6574)
  t139 = (v6626 + v6618)
  t140 = (v6628 + v5066)
  t141 = (v6689 - v6683)
  t142 = concat(0x0, ((v6721 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((~(v6751) & ~(v6755)) == 1) ? 0x1 : 0x0))
  t144 = (v6761 ^ v6759)
  t145 = (v6763 * v6759)
  t146 = (v6774 >> 0x3c)
  t147 = (v6783 >> 0x20)
  t148 = (v6785 >> (zext<64>(extract<7:0>(v6776)) & 0x3f))
  t149 = (v6691 * v6757)
  t150 = (v6792 ^ v6770)
  t151 = (v6803 * v6759)
  t152 = (v6816 ^ v6814)
  t153 = (v6818 * v6814)
  t154 = (v6829 >> 0x3c)
  t155 = (v6838 >> 0x20)
  t156 = (v6840 >> (zext<64>(extract<7:0>(v6831)) & 0x3f))
  t157 = (v6847 ^ v6825)
  t158 = (v6854 * v6814)
  t159 = (v6861 ^ v6810)
  t160 = (v6872 ^ v6865)
  t161 = (v6883 ^ v6881)
  t162 = (v6885 * v6881)
  t163 = (v6896 >> 0x3c)
  t164 = (v6905 >> 0x20)
  t165 = (v6907 >> (zext<64>(extract<7:0>(v6898)) & 0x3f))
  t166 = (v6914 ^ v6892)
  t167 = (v6921 * v6881)
  t168 = (v6928 ^ v6810)
  t169 = (v6939 ^ v6932)
  t170 = (v6941 | v6874)
  t171 = concat(0x0, ((v6960 == 1) ? 0x1 : 0x0))
  t172 = (v6966 ^ v6964)
  t173 = (v6968 * v6964)
  t174 = (v6979 >> 0x3c)
  t175 = (v6988 >> 0x20)
  t176 = (v6990 >> (zext<64>(extract<7:0>(v6981)) & 0x3f))
  t177 = (v6997 ^ v6975)
  t178 = (v7004 * v6964)
  t179 = (v7011 ^ v6810)
  t180 = concat(0x0, ((v7030 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7038)
  t182 = (v7059 ^ v6685)
  t183 = (v7078 - v7061)
  t184 = (v7088 + v7080)
  t185 = (v7090 * v6757)
  t186 = (v7061 + v7032)
  t187 = (v7102 + v7098)
  t188 = (v7118 * v7046)
  t189 = (v7120 + v2234)
  t190 = (v7277 - v7236)
  t191 = concat(0x0, (((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0))
  t192 = (v7319 | v7317)
  t193 = (v7321 * v7281)
  t194 = zext<?>(v7332)
  t195 = zext<?>(v7335)
  t196 = zext<?>(v7343)
  t197 = (v7359 ^ v6685)
  t198 = (v7368 ^ v6685)
  t199 = (v7370 - v7361)
  t200 = (v7396 + v7388)
  t201 = (v7398 * v6757)
  t202 = (v7070 - v7361)
  t203 = (v7410 - v7406)
  t204 = (v7426 + v7418)
  t205 = (v7361 + v7032)
  t206 = (v7447 + v7406)
  t207 = (v7428 * v7317)
  t208 = (v7455 + v7463)
  t209 = (v7475 ^ v6685)
  t210 = (v7477 - v6681)
  t211 = (v7492 + v7484)
  t212 = (v7502 ^ v6685)
  t213 = (v7208 - v7279)
  t214 = (v7511 + v7504)
  t215 = (v7527 + v7519)
  t216 = (v7547 ^ v6685)
  t217 = (v7539 + v7549)
  t218 = (v7529 * v6757)
  t219 = (v7556 - v7564)
  t220 = (v7576 + v7568)
  t221 = (v7578 * v7317)
  t222 = (v7586 + v7564)
  t223 = (v7494 * v6757)
  t224 = (v7598 + v6681)
  t225 = concat(0x0, (((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0))
  t226 = (v6681 ^ v7653)
  t227 = (v7655 * v7653)
  t228 = (v7666 >> 0x3c)
  t229 = (v7675 >> 0x20)
  t230 = (v7677 >> (zext<64>(extract<7:0>(v7668)) & 0x3f))
  t231 = (v7684 ^ v7662)
  t232 = (v7691 * v7653)
  t233 = (v7698 ^ v6810)
  t234 = (v7726 ^ v7722)
  t235 = (v7728 * v7722)
  t236 = (v7739 >> 0x3c)
  t237 = (v7748 >> 0x20)
  t238 = (v7750 >> (zext<64>(extract<7:0>(v7741)) & 0x3f))
  t239 = (v7757 ^ v7735)
  t240 = (v7773 ^ v7771)
  t241 = (v7775 * v7771)
  t242 = (v7786 >> 0x3c)
  t243 = (v7795 >> 0x20)
  t244 = (v7797 >> (zext<64>(extract<7:0>(v7788)) & 0x3f))
  t245 = (v7764 * v7722)
  t246 = (v7804 ^ v7782)
  t247 = (v7815 * v7771)
  t248 = (v7811 ^ v7822)
  t249 = (v7835 ^ v7833)
  t250 = (v7837 * v7833)
  t251 = (v7848 >> 0x3c)
  t252 = (v7857 >> 0x20)
  t253 = (v7859 >> (zext<64>(extract<7:0>(v7850)) & 0x3f))
  t254 = (v7873 ^ v7826)
  t255 = (v7866 ^ v7844)
  t256 = (v7882 * v7833)
  t257 = (v7889 ^ v7822)
  t258 = (v7900 ^ v7893)
  t259 = (v7902 | v7875)
  t260 = (v7918 ^ v7916)
  t261 = (v7922 * v7916)
  t262 = (v7933 >> 0x3c)
  t263 = (v7942 >> 0x20)
  t264 = (v7944 >> (zext<64>(extract<7:0>(v7935)) & 0x3f))
  t265 = (v7951 ^ v7929)
  t266 = (v7958 * v7916)
  t267 = (v7965 ^ v7822)
  t268 = (v7976 ^ v7969)
  t269 = (v7590 + v6671)
  t270 = (v7985 + 0xffffffffffffff10)
  t271 = -(v7590)
  t272 = (v7995 * v7627)
  t273 = (v8007 + v7709)
  t274 = (v8009 * v7039)
  t275 = zext<?>(v8021)
  t276 = concat(extract<63:8>(v8022), ((((~(v6751) & ~(v6755)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6685)))
  t277 = (v8031 - v8017)
  t278 = zext<?>(v8042)
  t279 = (v8033 * v8043)
  t280 = (v7978 | v7909)
  t281 = concat(0x0, ((v8065 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v8088)
  t283 = (v8111 ^ v8109)
  t284 = (v8113 * v8109)
  t285 = (v8124 >> 0x3c)
  t286 = (v8133 >> 0x20)
  t287 = (v8135 >> (zext<64>(extract<7:0>(v8126)) & 0x3f))
  t288 = (v8142 ^ v8120)
  t289 = (v8149 * v8109)
  t290 = (v8156 ^ v7822)
  t291 = (v8056 + v8017)
  t292 = (v8160 - v8167)
  t293 = (v8183 + v8175)
  t294 = (v8185 * v8096)
  t295 = (v8193 + v8167)
  t296 = zext<?>(v8392)
  t297 = concat(extract<63:8>(v8393), (extract<7:0>(v6685) & (((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0)))
  t298 = (v8402 - v8197)
  t299 = zext<?>(v8413)
  t300 = (v8404 * v8414)
  t301 = (v8603 - v8197)
  t302 = (v8610 - v8427)
  t303 = (v8668 + v8618)
  t304 = zext<?>(v8829)
  t305 = concat(extract<63:8>(v8830), (extract<7:0>(v8827) ^ 0x1))
  t306 = zext<?>(v8843)
  t307 = concat(extract<63:8>(v8844), (extract<7:0>(v8827) & (((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0)))
  t308 = (v8866 + v8197)
  t309 = (v8876 - v8868)
  t310 = zext<?>(v8887)
  t311 = (v8878 * v8888)
  t312 = concat(extract<63:8>(v8844), 0x0)
  t313 = (v9056 - v8197)
  t314 = (v9063 - v8427)
  t315 = (v9079 - v8901)
  t316 = (v9095 + v9087)
  t317 = (v8868 + v7143)
  t318 = (v9105 + v8901)
  t319 = (v9121 + v9113)
  t320 = (v9165 ^ v8827)
  t321 = (v9174 * v9176)
  t322 = (v9182 + v9167)
  t323 = (v9194 - v9184)
  t324 = (v9178 + v9196)
  t325 = (v9204 * v7039)
  t326 = (v9167 + v9212)
  t327 = (v9224 - v9216)
  t328 = (v9234 + v9226)
  t329 = (v9236 * v8043)
  t330 = (v9176 - v9184)
  t331 = (v9248 - v9212)
  t332 = (v9256 - v9244)
  t333 = (v9264 + v9192)
  t334 = (v9282 - v9212)
  t335 = (v9212 + v9184)
  t336 = (v9290 - v9244)
  t337 = (v9298 + v9244)
  t338 = (v9322 * v8089)
  t339 = (v9306 - v9324)
  t340 = (v9272 - v9324)
  t341 = (v9314 + v9324)
  t342 = (v9328 * v9354)
  t343 = (v9336 - v9372)
  t344 = (v9344 + v9372)
  t345 = (v9392 + v9384)
  t346 = (v9376 * v9402)
  t347 = (v9394 + v9420)
  t348 = zext<?>(v9436)
  t349 = zext<?>(v9439)
  t350 = zext<?>(v9447)
  t351 = zext<?>(v9456)
  t352 = zext<?>(v9461)
  t353 = zext<?>(v9469)
  t354 = zext<?>(v9478)
  t355 = zext<?>(v9481)
  t356 = zext<?>(v9490)
  t357 = (v9498 >> 0x19)
  t358 = (v9507 >> 0x18)
  t359 = zext<?>(v9516)
  t360 = concat(0x0, ((v9533 == 1) ? 0x1 : 0x0))
  t361 = concat(0x0, (((~(v9550) & ~(v9554)) == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v9558)
  t363 = zext<?>(v9569)
  t364 = zext<?>(v9574)
  t365 = zext<?>(v9582)
  t366 = zext<?>(v9591)
  t367 = zext<?>(v9602)
  t368 = (v9592 << 0x19)
  t369 = (v9610 | v9491)
  t370 = (v9624 >> 0x32)
  t371 = (v9434 >> 0x31)
  t372 = zext<?>(v9640)
  t373 = concat(0x0, ((v9657 == 1) ? 0x1 : 0x0))
  t374 = concat(0x0, ((v9677 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v9681)
  t376 = zext<?>(v9689)
  t377 = concat(0x0, (((~(v9706) & ~(v9710)) == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v9747)
  t379 = concat(0x0, ((v9753 == 1) ? 0x1 : 0x0))
  t380 = zext<?>(v9757)
  t381 = zext<?>(v9765)
  t382 = zext<?>(v9773)
  t383 = zext<?>(v9782)
  t384 = zext<?>(v9791)
  t385 = (v9800 & v9617)
  t386 = zext<?>(v9809)
  t387 = (v9810 << 0x32)
  t388 = (v9802 | v9818)
  t389 = (v9832 - v9825)
  t390 = (v9842 * v9844)
  t391 = (v9825 + v9846)
  t392 = -(v9850)
  t393 = (v9860 * v9868)
  t394 = (v9846 + v9870)
  t395 = (v9834 - v9874)
  t396 = (v9892 ^ v9894)
  t397 = (v9905 - v9850)
  t398 = (v9907 + v9896)
  t399 = (v9850 + v9882)
  t400 = (v9915 - v9882)
  t401 = (v9939 * v9941)
  t402 = (v9931 - v9943)
  t403 = (v9955 + v9947)
  t404 = (v9923 + v9943)
  t405 = (v9973 - v9943)
  t406 = (v9957 * v9983)
  t407 = (v9965 + v9985)
  t408 = (v9975 - v9985)
  t409 = (v9997 * v10005)
  t410 = (v10007 + v9989)
  t411 = (v10030 ^ v9894)
  t412 = (v10039 + v10032)
  t413 = (v10049 - v9903)
  t414 = (v10053 - v10061)
  t415 = (v10061 + v10051)
  t416 = (v10093 * v10085)
  t417 = (v10051 - v10099)
  t418 = (v10041 + v10107)
  t419 = (v10115 * v9868)
  t420 = (v10095 + v10123)
  t421 = (v10085 - v10127)
  t422 = -(v10099)
  t423 = (v10099 + v10123)
  t424 = (v10145 - v10123)
  t425 = (v10163 * v9941)
  t426 = (v10153 + v10165)
  t427 = (v10155 - v10165)
  t428 = (v10135 - v10165)
  t429 = (v10177 * v9983)
  t430 = (v10169 + v10193)
  t431 = (v10185 - v10193)
  t432 = (v10205 * v10005)
  t433 = (v10213 + v10197)
  t434 = (v10236 * v9844)
  t435 = (v10244 - v10246)
  t436 = (v10238 * v10248)
  t437 = (v10260 - v10246)
  t438 = (v10246 + v10256)
  t439 = (v10262 - v10256)
  t440 = (v10248 - v10256)
  t441 = (v10294 * v9868)
  t442 = (v10270 + v10296)
  t443 = (v10286 - v10296)
  t444 = (v10278 - v10296)
  t445 = (v10326 * v9941)
  t446 = (v10318 - v10328)
  t447 = (v10332 * v9983)
  t448 = (v10302 + v10328)
  t449 = (v10310 - v10328)
  t450 = (v10344 + v10340)
  t451 = (v10352 - v10340)
  t452 = (v10368 * v10005)
  t453 = (v10376 + v10360)
  t454 = zext<?>(v10400)
  t455 = concat(extract<63:8>(v10401), (v10399 | ((v6721 == 1) ? 0x1 : 0x0)))
  t456 = concat(extract<63:8>(v10340), ((v8065 == 0) ? 0x1 : 0x0))
  t457 = concat(extract<63:8>(v10340), (((v8065 == 0) ? 0x1 : 0x0) | ((v6721 == 1) ? 0x1 : 0x0)))
  t458 = concat(extract<63:8>(v10340), ((((v8065 == 0) ? 0x1 : 0x0) | ((v6721 == 1) ? 0x1 : 0x0)) & (v10399 | ((v6721 == 1) ? 0x1 : 0x0))))
  t459 = zext<?>(v10430)
  t460 = zext<?>(v10433)
  t461 = (v10434 | v10405)
  t462 = (v10441 | v10448)
  t463 = (v10450 | v9941)
  t464 = (v10457 | v10005)
  t465 = (v10005 | v10448)
  t466 = zext<?>(v10481)
  t467 = (v10473 | v10482)
  t468 = (v10500 * v10493)
  t469 = (v10506 + v10502)
  t470 = (v10508 * v7223)
  t471 = (v10531 + v10063)
  t472 = (v10541 * v10533)
  t473 = (v10552 + v10071)
  t474 = (v10554 + v10548)
  t475 = (v10581 - v10583)
  t476 = (v10583 + v7143)
  t477 = (v10603 + v10601)
  t478 = (v10585 * v10613)
  t479 = (v10605 + v10615)
  t480 = (v10638 + v10240)
  t481 = (v10640 * v10300)
  t482 = (v10240 - v10648)
  t483 = (v10660 + v10652)
  t484 = (v10662 * v10464)
  t485 = (v10652 - v10670)
  t486 = (v10682 + v10674)
  t487 = (v10684 * v10448)
  t488 = (v10674 - v10692)
  t489 = (v10704 + v10696)
  t490 = (v10726 + v10718)
  t491 = (v10728 * v10613)
  t492 = (v10718 - v10736)
  t493 = (v10748 + v10740)
  t494 = (v10648 + v7124)
  t495 = (v10762 + v10670)
  t496 = (v10770 + v10692)
  t497 = (v10786 + v10736)
  t498 = (v10810 + v10802)
  t499 = (v10812 + v9146)
  t500 = extract<63:56>(v2059)
  t501 = extract<55:48>(v2059)
  t502 = extract<47:40>(v2059)
  t503 = extract<39:32>(v2059)
  t504 = extract<31:24>(v2059)
  t505 = extract<23:16>(v2059)
  t506 = extract<15:8>(v2059)
  t507 = extract<63:56>(v2050)
  t508 = extract<55:48>(v2050)
  t509 = extract<47:40>(v2050)
  t510 = extract<39:32>(v2050)
  t511 = extract<31:24>(v2050)
  t512 = extract<23:16>(v2050)
  t513 = extract<15:8>(v2050)
  t514 = extract<63:56>(v2056)
  t515 = extract<55:48>(v2056)
  t516 = extract<47:40>(v2056)
  t517 = extract<39:32>(v2056)
  t518 = extract<31:24>(v2056)
  t519 = extract<23:16>(v2056)
  t520 = extract<15:8>(v2056)
  t521 = extract<63:56>(v2048)
  t522 = extract<55:48>(v2048)
  t523 = extract<47:40>(v2048)
  t524 = extract<39:32>(v2048)
  t525 = extract<31:24>(v2048)
  t526 = extract<23:16>(v2048)
  t527 = extract<15:8>(v2048)
  t528 = extract<63:56>(v2049)
  t529 = extract<55:48>(v2049)
  t530 = extract<47:40>(v2049)
  t531 = extract<39:32>(v2049)
  t532 = extract<31:24>(v2049)
  t533 = extract<23:16>(v2049)
  t534 = extract<15:8>(v2049)
  t535 = extract<63:56>(v2055)
  t536 = extract<55:48>(v2055)
  t537 = extract<47:40>(v2055)
  t538 = extract<39:32>(v2055)
  t539 = extract<31:24>(v2055)
  t540 = extract<23:16>(v2055)
  t541 = extract<15:8>(v2055)
  t542 = extract<63:56>(v2054)
  t543 = extract<55:48>(v2054)
  t544 = extract<47:40>(v2054)
  t545 = extract<39:32>(v2054)
  t546 = extract<31:24>(v2054)
  t547 = extract<23:16>(v2054)
  t548 = extract<15:8>(v2054)
  t549 = extract<63:56>(v2051)
  t550 = extract<55:48>(v2051)
  t551 = extract<47:40>(v2051)
  t552 = extract<39:32>(v2051)
  t553 = extract<31:24>(v2051)
  t554 = extract<23:16>(v2051)
  t555 = extract<15:8>(v2051)
  t556 = extract<63:56>(v2247)
  t557 = extract<55:48>(v2247)
  t558 = extract<47:40>(v2247)
  t559 = extract<39:32>(v2247)
  t560 = extract<31:24>(v2247)
  t561 = extract<23:16>(v2247)
  t562 = extract<15:8>(v2247)
  t563 = extract<63:56>(v2058)
  t564 = extract<55:48>(v2058)
  t565 = extract<47:40>(v2058)
  t566 = extract<39:32>(v2058)
  t567 = extract<31:24>(v2058)
  t568 = extract<23:16>(v2058)
  t569 = extract<15:8>(v2058)
  t570 = extract<63:56>(v2053)
  t571 = extract<55:48>(v2053)
  t572 = extract<47:40>(v2053)
  t573 = extract<39:32>(v2053)
  t574 = extract<31:24>(v2053)
  t575 = extract<23:16>(v2053)
  t576 = extract<15:8>(v2053)
  t577 = extract<63:56>(v2057)
  t578 = extract<55:48>(v2057)
  t579 = extract<47:40>(v2057)
  t580 = extract<39:32>(v2057)
  t581 = extract<31:24>(v2057)
  t582 = extract<23:16>(v2057)
  t583 = extract<15:8>(v2057)
  t584 = extract<63:56>(v2807)
  t585 = extract<55:48>(v2807)
  t586 = extract<47:40>(v2807)
  t587 = extract<39:32>(v2807)
  t588 = extract<31:24>(v2807)
  t589 = extract<23:16>(v2807)
  t590 = extract<15:8>(v2807)
  t591 = (extract<31:0>(v4298) & 0x1)
  t592 = extract<63:56>(v4301)
  t593 = extract<55:48>(v4301)
  t594 = extract<47:40>(v4301)
  t595 = extract<39:32>(v4301)
  t596 = extract<31:24>(v4300)
  t597 = extract<23:16>(v4300)
  t598 = extract<15:8>(v4300)
  t599 = extract<63:56>(v4378)
  t600 = extract<55:48>(v4378)
  t601 = extract<47:40>(v4378)
  t602 = extract<39:32>(v4378)
  t603 = extract<31:24>(v4378)
  t604 = extract<23:16>(v4378)
  t605 = extract<15:8>(v4378)
  t606 = extract<63:56>(v4405)
  t607 = extract<55:48>(v4405)
  t608 = extract<47:40>(v4405)
  t609 = extract<39:32>(v4405)
  t610 = extract<31:24>(v4405)
  t611 = extract<23:16>(v4405)
  t612 = extract<15:8>(v4405)
  t613 = extract<63:56>(v4441)
  t614 = extract<55:48>(v4441)
  t615 = extract<47:40>(v4441)
  t616 = extract<39:32>(v4441)
  t617 = extract<31:24>(v4441)
  t618 = extract<23:16>(v4441)
  t619 = extract<15:8>(v4441)
  t620 = extract<63:56>(v4498)
  t621 = extract<55:48>(v4498)
  t622 = extract<47:40>(v4498)
  t623 = extract<39:32>(v4498)
  t624 = extract<31:24>(v4498)
  t625 = extract<23:16>(v4498)
  t626 = extract<15:8>(v4498)
  t627 = extract<63:56>(v4511)
  t628 = extract<55:48>(v4511)
  t629 = extract<47:40>(v4511)
  t630 = extract<39:32>(v4511)
  t631 = extract<31:24>(v4511)
  t632 = extract<23:16>(v4511)
  t633 = extract<15:8>(v4511)
  t634 = extract<63:56>(v4524)
  t635 = extract<55:48>(v4524)
  t636 = extract<47:40>(v4524)
  t637 = extract<39:32>(v4524)
  t638 = extract<31:24>(v4524)
  t639 = extract<23:16>(v4524)
  t640 = extract<15:8>(v4524)
  t641 = extract<63:56>(v4954)
  t642 = extract<55:48>(v4954)
  t643 = extract<47:40>(v4954)
  t644 = extract<39:32>(v4954)
  t645 = extract<31:24>(v4954)
  t646 = extract<23:16>(v4954)
  t647 = extract<15:8>(v4954)
  t648 = extract<63:56>(v5066)
  t649 = extract<55:48>(v5066)
  t650 = extract<47:40>(v5066)
  t651 = extract<39:32>(v5066)
  t652 = extract<31:24>(v5066)
  t653 = extract<23:16>(v5066)
  t654 = extract<15:8>(v5066)
  t655 = extract<63:56>(v5119)
  t656 = extract<55:48>(v5119)
  t657 = extract<47:40>(v5119)
  t658 = extract<39:32>(v5119)
  t659 = extract<31:24>(v5119)
  t660 = extract<23:16>(v5119)
  t661 = extract<15:8>(v5119)
  t662 = extract<63:56>(v5151)
  t663 = extract<55:48>(v5151)
  t664 = extract<47:40>(v5151)
  t665 = extract<39:32>(v5151)
  t666 = extract<31:24>(v5151)
  t667 = extract<23:16>(v5151)
  t668 = extract<15:8>(v5151)
  t669 = extract<63:56>(v5173)
  t670 = extract<55:48>(v5173)
  t671 = extract<47:40>(v5173)
  t672 = extract<39:32>(v5173)
  t673 = extract<31:24>(v5173)
  t674 = extract<23:16>(v5173)
  t675 = extract<15:8>(v5173)
  t676 = extract<31:0>(v4006)
  t677 = (v5230 - v5195)
  t678 = (v5230 - v5222)
  t679 = (extract<31:0>(v5253) - zext<?>(v5257))
  t680 = extract<63:56>(v5529)
  t681 = extract<55:48>(v5529)
  t682 = extract<47:40>(v5529)
  t683 = extract<39:32>(v5529)
  t684 = extract<31:24>(v5529)
  t685 = extract<23:16>(v5529)
  t686 = extract<15:8>(v5529)
  t687 = extract<63:56>(v5777)
  t688 = extract<55:48>(v5777)
  t689 = extract<47:40>(v5777)
  t690 = extract<39:32>(v5777)
  t691 = extract<31:24>(v5777)
  t692 = extract<23:16>(v5777)
  t693 = extract<15:8>(v5777)
  t694 = extract<63:56>(v5997)
  t695 = extract<55:48>(v5997)
  t696 = extract<47:40>(v5997)
  t697 = extract<39:32>(v5997)
  t698 = extract<31:24>(v5997)
  t699 = extract<23:16>(v5997)
  t700 = extract<15:8>(v5997)
  t701 = extract<63:56>(v6034)
  t702 = extract<55:48>(v6034)
  t703 = extract<47:40>(v6034)
  t704 = extract<39:32>(v6034)
  t705 = extract<31:24>(v6034)
  t706 = extract<23:16>(v6034)
  t707 = extract<15:8>(v6034)
  t708 = extract<63:56>(v6318)
  t709 = extract<55:48>(v6318)
  t710 = extract<47:40>(v6318)
  t711 = extract<39:32>(v6318)
  t712 = extract<31:24>(v6318)
  t713 = extract<23:16>(v6318)
  t714 = extract<15:8>(v6318)
  t715 = extract<63:56>(v5647)
  t716 = extract<55:48>(v5647)
  t717 = extract<47:40>(v5647)
  t718 = extract<39:32>(v5647)
  t719 = extract<31:24>(v5647)
  t720 = extract<23:16>(v5647)
  t721 = extract<15:8>(v5647)
  t722 = extract<63:56>(v6350)
  t723 = extract<55:48>(v6350)
  t724 = extract<47:40>(v6350)
  t725 = extract<39:32>(v6350)
  t726 = extract<31:24>(v6350)
  t727 = extract<23:16>(v6350)
  t728 = extract<15:8>(v6350)
  t729 = extract<63:56>(v6452)
  t730 = extract<55:48>(v6452)
  t731 = extract<47:40>(v6452)
  t732 = extract<39:32>(v6452)
  t733 = extract<31:24>(v6452)
  t734 = extract<23:16>(v6452)
  t735 = extract<15:8>(v6452)
  t736 = extract<63:56>(v6515)
  t737 = extract<55:48>(v6515)
  t738 = extract<47:40>(v6515)
  t739 = extract<39:32>(v6515)
  t740 = extract<31:24>(v6515)
  t741 = extract<23:16>(v6515)
  t742 = extract<15:8>(v6515)
  t743 = extract<63:56>(v6654)
  t744 = extract<55:48>(v6654)
  t745 = extract<47:40>(v6654)
  t746 = extract<39:32>(v6654)
  t747 = extract<31:24>(v6654)
  t748 = extract<23:16>(v6654)
  t749 = extract<15:8>(v6654)
  t750 = extract<63:56>(v6683)
  t751 = extract<55:48>(v6683)
  t752 = extract<47:40>(v6683)
  t753 = extract<39:32>(v6683)
  t754 = extract<31:24>(v6683)
  t755 = extract<23:16>(v6683)
  t756 = extract<15:8>(v6683)
  t757 = (v6685 - v6710)
  t758 = (v6685 - v6740)
  t759 = (v7015 - v7022)
  t760 = (extract<31:0>(v7036) & extract<31:0>(v6962))
  t761 = extract<63:56>(v7039)
  t762 = extract<55:48>(v7039)
  t763 = extract<47:40>(v7039)
  t764 = extract<39:32>(v7039)
  t765 = extract<31:24>(v7038)
  t766 = extract<23:16>(v7038)
  t767 = extract<15:8>(v7038)
  t768 = extract<63:56>(v7124)
  t769 = extract<55:48>(v7124)
  t770 = extract<47:40>(v7124)
  t771 = extract<39:32>(v7124)
  t772 = extract<31:24>(v7124)
  t773 = extract<23:16>(v7124)
  t774 = extract<15:8>(v7124)
  t775 = extract<63:56>(v7143)
  t776 = extract<55:48>(v7143)
  t777 = extract<47:40>(v7143)
  t778 = extract<39:32>(v7143)
  t779 = extract<31:24>(v7143)
  t780 = extract<23:16>(v7143)
  t781 = extract<15:8>(v7143)
  t782 = extract<63:56>(v7156)
  t783 = extract<55:48>(v7156)
  t784 = extract<47:40>(v7156)
  t785 = extract<39:32>(v7156)
  t786 = extract<31:24>(v7156)
  t787 = extract<23:16>(v7156)
  t788 = extract<15:8>(v7156)
  t789 = extract<63:56>(v7169)
  t790 = extract<55:48>(v7169)
  t791 = extract<47:40>(v7169)
  t792 = extract<39:32>(v7169)
  t793 = extract<31:24>(v7169)
  t794 = extract<23:16>(v7169)
  t795 = extract<15:8>(v7169)
  t796 = extract<63:56>(v7182)
  t797 = extract<55:48>(v7182)
  t798 = extract<47:40>(v7182)
  t799 = extract<39:32>(v7182)
  t800 = extract<31:24>(v7182)
  t801 = extract<23:16>(v7182)
  t802 = extract<15:8>(v7182)
  t803 = extract<63:56>(v7195)
  t804 = extract<55:48>(v7195)
  t805 = extract<47:40>(v7195)
  t806 = extract<39:32>(v7195)
  t807 = extract<31:24>(v7195)
  t808 = extract<23:16>(v7195)
  t809 = extract<15:8>(v7195)
  t810 = extract<63:56>(v7210)
  t811 = extract<55:48>(v7210)
  t812 = extract<47:40>(v7210)
  t813 = extract<39:32>(v7210)
  t814 = extract<31:24>(v7210)
  t815 = extract<23:16>(v7210)
  t816 = extract<15:8>(v7210)
  t817 = extract<63:56>(v7223)
  t818 = extract<55:48>(v7223)
  t819 = extract<47:40>(v7223)
  t820 = extract<39:32>(v7223)
  t821 = extract<31:24>(v7223)
  t822 = extract<23:16>(v7223)
  t823 = extract<15:8>(v7223)
  t824 = extract<63:56>(v7251)
  t825 = extract<55:48>(v7251)
  t826 = extract<47:40>(v7251)
  t827 = extract<39:32>(v7251)
  t828 = extract<31:24>(v7251)
  t829 = extract<23:16>(v7251)
  t830 = extract<15:8>(v7251)
  t831 = extract<63:56>(v7208)
  t832 = extract<55:48>(v7208)
  t833 = extract<47:40>(v7208)
  t834 = extract<39:32>(v7208)
  t835 = extract<31:24>(v7208)
  t836 = extract<23:16>(v7208)
  t837 = extract<15:8>(v7208)
  t838 = extract<63:56>(v7236)
  t839 = extract<55:48>(v7236)
  t840 = extract<47:40>(v7236)
  t841 = extract<39:32>(v7236)
  t842 = extract<31:24>(v7236)
  t843 = extract<23:16>(v7236)
  t844 = extract<15:8>(v7236)
  t845 = (v6685 - v7300)
  t846 = extract<31:0>(v6685)
  t847 = (v7332 ^ 0x1d1ead8f)
  t848 = (v7335 + 0x606004e)
  t849 = extract<31:24>(v7343)
  t850 = extract<23:16>(v7343)
  t851 = extract<15:8>(v7343)
  t852 = extract<7:0>(v7343)
  t853 = extract<63:56>(v7370)
  t854 = extract<55:48>(v7370)
  t855 = extract<47:40>(v7370)
  t856 = extract<39:32>(v7370)
  t857 = extract<31:24>(v7370)
  t858 = extract<23:16>(v7370)
  t859 = extract<15:8>(v7370)
  t860 = (v6685 - v7610)
  t861 = extract<63:56>(v7602)
  t862 = extract<55:48>(v7602)
  t863 = extract<47:40>(v7602)
  t864 = extract<39:32>(v7602)
  t865 = extract<31:24>(v7602)
  t866 = extract<23:16>(v7602)
  t867 = extract<15:8>(v7602)
  t868 = extract<63:56>(v7702)
  t869 = extract<55:48>(v7702)
  t870 = extract<47:40>(v7702)
  t871 = extract<39:32>(v7702)
  t872 = extract<31:24>(v7702)
  t873 = extract<23:16>(v7702)
  t874 = extract<15:8>(v7702)
  t875 = extract<31:0>(v6757)
  t876 = ((((~(v6751) & ~(v6755)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6685))
  t877 = zext<?>(v8041)
  t878 = extract<63:56>(v8043)
  t879 = extract<55:48>(v8043)
  t880 = extract<47:40>(v8043)
  t881 = extract<39:32>(v8043)
  t882 = extract<31:24>(v8042)
  t883 = extract<23:16>(v8042)
  t884 = extract<15:8>(v8042)
  t885 = ((v8065 == 0) ? 0x1 : 0x0)
  t886 = (extract<31:0>(v8082) & extract<31:0>(v6757))
  t887 = extract<63:56>(v8089)
  t888 = extract<55:48>(v8089)
  t889 = extract<47:40>(v8089)
  t890 = extract<39:32>(v8089)
  t891 = extract<31:24>(v8088)
  t892 = extract<23:16>(v8088)
  t893 = extract<15:8>(v8088)
  t894 = (extract<7:0>(v6685) & (((~(v7311) & ~(v7315)) == 1) ? 0x1 : 0x0))
  t895 = zext<?>(v8412)
  t896 = extract<63:56>(v8414)
  t897 = extract<55:48>(v8414)
  t898 = extract<47:40>(v8414)
  t899 = extract<39:32>(v8414)
  t900 = extract<31:24>(v8413)
  t901 = extract<23:16>(v8413)
  t902 = extract<15:8>(v8413)
  t903 = extract<31:0>(v8827)
  t904 = (extract<7:0>(v8827) ^ 0x1)
  t905 = extract<63:56>(v6685)
  t906 = extract<55:48>(v6685)
  t907 = extract<47:40>(v6685)
  t908 = extract<39:32>(v6685)
  t909 = extract<31:24>(v6685)
  t910 = extract<23:16>(v6685)
  t911 = extract<15:8>(v6685)
  t912 = (extract<7:0>(v8827) & (((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0))
  t913 = zext<?>(v8886)
  t914 = extract<63:56>(v8888)
  t915 = extract<55:48>(v8888)
  t916 = extract<47:40>(v8888)
  t917 = extract<39:32>(v8888)
  t918 = extract<31:24>(v8887)
  t919 = extract<23:16>(v8887)
  t920 = extract<15:8>(v8887)
  t921 = extract<63:56>(v9146)
  t922 = extract<55:48>(v9146)
  t923 = extract<47:40>(v9146)
  t924 = extract<39:32>(v9146)
  t925 = extract<31:24>(v9146)
  t926 = extract<23:16>(v9146)
  t927 = extract<15:8>(v9146)
  t928 = extract<63:56>(v9354)
  t929 = extract<55:48>(v9354)
  t930 = extract<47:40>(v9354)
  t931 = extract<39:32>(v9354)
  t932 = extract<63:56>(v9402)
  t933 = extract<55:48>(v9402)
  t934 = extract<47:40>(v9402)
  t935 = extract<39:32>(v9402)
  t936 = extract<31:0>(v9434)
  t937 = (v9436 & 0x2fc5d5)
  t938 = (v9439 + v9439)
  t939 = extract<31:0>((v9434 + v9432))
  t940 = (v9456 & 0x1ffffff)
  t941 = -(v9447)
  t942 = extract<31:0>((v9434 + v9470))
  t943 = (v9478 + 0x2fc5d5)
  t944 = (v9481 & 0x1ffffff)
  t945 = (extract<31:0>(v9509) & 0x4ddf56)
  t946 = (v9461 - 0x2fc5d5)
  t947 = (v9490 - v9461)
  t948 = (extract<31:0>(v9500) + extract<31:0>(v9539))
  t949 = extract<31:0>((v9559 + v9567))
  t950 = (v9569 & 0x1ffffff)
  t951 = (v9569 - v9516)
  t952 = (v9582 - extract<31:0>(v9556))
  t953 = (v9591 & 0x1ffffff)
  t954 = (extract<31:0>(v9633) & 0x15fd)
  t955 = (v9574 - 0x126efab)
  t956 = (v9558 & 0x1ffffff)
  t957 = (extract<31:0>(v9679) & extract<31:0>(v9539))
  t958 = (v9681 | extract<31:0>(v9663))
  t959 = (v9602 - v9574)
  t960 = extract<63:56>(v9714)
  t961 = extract<55:48>(v9714)
  t962 = extract<47:40>(v9714)
  t963 = extract<39:32>(v9714)
  t964 = extract<31:24>(v9714)
  t965 = extract<23:16>(v9714)
  t966 = extract<15:8>(v9714)
  t967 = extract<63:56>(v9424)
  t968 = extract<55:48>(v9424)
  t969 = extract<47:40>(v9424)
  t970 = extract<39:32>(v9424)
  t971 = extract<31:24>(v9424)
  t972 = extract<23:16>(v9424)
  t973 = extract<15:8>(v9424)
  t974 = (v9516 | extract<31:0>(v9556))
  t975 = (extract<31:0>(v9755) & extract<31:0>(v9556))
  t976 = (v9757 | extract<31:0>(v9738))
  t977 = (v9765 + v9640)
  t978 = (v9689 + extract<31:0>(v9626))
  t979 = (v9782 - v9773)
  t980 = (v9791 + 0xafe)
  t981 = extract<63:56>(v10011)
  t982 = extract<55:48>(v10011)
  t983 = extract<47:40>(v10011)
  t984 = extract<39:32>(v10011)
  t985 = extract<31:24>(v10011)
  t986 = extract<23:16>(v10011)
  t987 = extract<15:8>(v10011)
  t988 = extract<63:56>(v10217)
  t989 = extract<55:48>(v10217)
  t990 = extract<47:40>(v10217)
  t991 = extract<39:32>(v10217)
  t992 = extract<31:24>(v10217)
  t993 = extract<23:16>(v10217)
  t994 = extract<15:8>(v10217)
  t995 = extract<63:56>(v10380)
  t996 = extract<55:48>(v10380)
  t997 = extract<47:40>(v10380)
  t998 = extract<39:32>(v10380)
  t999 = extract<31:24>(v10380)
  t1000 = extract<23:16>(v10380)
  t1001 = extract<15:8>(v10380)
  t1002 = zext<?>(v10399)
  t1003 = extract<31:0>(v10423)
  t1004 = (v10400 & 0x1)
  t1005 = ((((v8065 == 0) ? 0x1 : 0x0) | ((v6721 == 1) ? 0x1 : 0x0)) & (v10399 | ((v6721 == 1) ? 0x1 : 0x0)))
  t1006 = zext<?>(v10480)
  t1007 = extract<63:56>(v10516)
  t1008 = extract<55:48>(v10516)
  t1009 = extract<47:40>(v10516)
  t1010 = extract<39:32>(v10516)
  t1011 = extract<31:24>(v10516)
  t1012 = extract<23:16>(v10516)
  t1013 = extract<15:8>(v10516)
  t1014 = extract<63:56>(v10562)
  t1015 = extract<55:48>(v10562)
  t1016 = extract<47:40>(v10562)
  t1017 = extract<39:32>(v10562)
  t1018 = extract<31:24>(v10562)
  t1019 = extract<23:16>(v10562)
  t1020 = extract<15:8>(v10562)
  t1021 = extract<63:56>(v10619)
  t1022 = extract<55:48>(v10619)
  t1023 = extract<47:40>(v10619)
  t1024 = extract<39:32>(v10619)
  t1025 = extract<31:24>(v10619)
  t1026 = extract<23:16>(v10619)
  t1027 = extract<15:8>(v10619)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18113410f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806004c1: mov rbp, rsp
    rbp = v2783;

    // 0x1806004cb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1806004d3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1806004e2: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x18060051b: mov rdi, r12
    rdi = v2673;

    // 0x180600528: mov rcx, qword ptr [rdi + 0x198]
    rcx = v2729;

    // 0x18060052f: mov r11, rdi
    r11 = v2863;

    // 0x18060054c: mov rdi, rsi
    rdi = v2807;

    // 0x18060054f: sub rdi, rcx
    rdi = t1;

    // 0x180600552: imul rdi, rdx
    rdi = v2935;

    // 0x180600569: add rcx, rdi
    rcx = t2;

    // 0x18060056c: imul rcx, r12
    rcx = v2973;

    // 0x18060058e: mov rdx, qword ptr [r11 + 0x170]
    rdx = v2411;

    // 0x180600598: sub rsi, rcx
    rsi = t3;

    // 0x18060059b: imul rsi, r15
    rsi = v3024;

    // 0x1806005a2: add r9, rcx
    r9 = t4;

    // 0x1806005af: mov rdi, rdx
    rdi = v3014;

    // 0x1806005b2: xor rdi, rax
    rdi = v3052;

    // 0x1806005b9: mov rcx, rdi
    rcx = v3063;

    // 0x1806005c0: mov r10, rdi
    r10 = v3063;

    // 0x1806005ca: add r9, rsi
    r9 = t5;

    // 0x1806005de: mov rsi, rdx
    rsi = v3014;

    // 0x1806005e1: xor rsi, rax
    rsi = v3111;

    // 0x1806005e8: mov rcx, rsi
    rcx = v3122;

    // 0x1806005ef: mov rdi, rsi
    rdi = v3122;

    // 0x18060061a: mov rdi, rdx
    rdi = v3014;

    // 0x18060061d: xor rdi, rax
    rdi = v3178;

    // 0x180600624: mov rcx, rdi
    rcx = v3189;

    // 0x18060062b: mov r11, rdi
    r11 = v3189;

    // 0x180600662: mov rdi, rdx
    rdi = v3014;

    // 0x180600665: xor rdi, rsi
    rdi = v3272;

    // 0x18060066c: mov rcx, rdi
    rcx = v3283;

    // 0x180600673: mov r11, rdi
    r11 = v3283;

    // 0x1806006ac: mov rdi, rdx
    rdi = v3014;

    // 0x1806006af: xor rdi, rsi
    rdi = v3362;

    // 0x1806006b6: mov rcx, rdi
    rcx = v3373;

    // 0x1806006bd: mov rax, rdi
    rax = v3373;

    // 0x1806006d1: mov rbx, rdx
    rbx = v3014;

    // 0x1806006d4: xor rbx, r11
    rbx = v3402;

    // 0x1806006db: mov rcx, rbx
    rcx = v3413;

    // 0x1806006e2: mov r14, rbx
    r14 = v3413;

    // 0x180600714: mov rdi, rdx
    rdi = v3014;

    // 0x180600717: xor rdi, rax
    rdi = v3480;

    // 0x18060071e: mov rcx, rdi
    rcx = v3491;

    // 0x180600725: mov r11, rdi
    r11 = v3491;

    // 0x180600749: mov r10, r8
    r10 = v2820;

    // 0x180600767: mov rdi, rdx
    rdi = v3014;

    // 0x18060076a: xor rdi, rsi
    rdi = v3589;

    // 0x180600771: mov rcx, rdi
    rcx = v3600;

    // 0x180600778: mov r11, rdi
    r11 = v3600;

    // 0x1806007a2: mov r8, rsi
    r8 = v3671;

    // 0x1806007af: mov r11, rdx
    r11 = v3014;

    // 0x1806007b2: xor r11, rdi
    r11 = v3675;

    // 0x1806007b9: mov rcx, r11
    rcx = v3686;

    // 0x1806007c0: mov rsi, r11
    rsi = v3686;

    // 0x1806007e8: mov r11, rdx
    r11 = v3014;

    // 0x1806007eb: xor r11, rax
    r11 = v3746;

    // 0x1806007f2: mov rcx, r11
    rcx = v3757;

    // 0x1806007f9: mov rdi, r11
    rdi = v3757;

    // 0x180600800: shr rdi, cl
    rdi = v3772;

    // 0x180600817: mov r11, rdx
    r11 = v3014;

    // 0x18060081a: xor r11, rax
    r11 = v3804;

    // 0x180600821: mov rcx, r11
    rcx = v3815;

    // 0x180600828: mov rbx, r11
    rbx = v3815;

    // 0x18060085d: mov r10, r15
    r10 = v3002;

    // 0x180600867: or rax, rcx
    rax = v3846;

    // 0x180600878: mov rsi, rdx
    rsi = v3014;

    // 0x18060087b: xor rsi, rax
    rsi = v3918;

    // 0x180600882: mov rcx, rsi
    rcx = v3929;

    // 0x180600889: mov r15, rsi
    r15 = v3929;

    // 0x1806008b2: mov rsi, rcx
    rsi = v4000;

    // 0x1806008b5: mov rax, qword ptr [rbp - 0x10]
    rax = v2863;

    // 0x1806008b9: mov rbx, qword ptr [rax + 8]
    rbx = v2059;

    // 0x1806008c7: mov r13, rbx
    r13 = v4006;

    // 0x1806008ca: xor r13, r15
    r13 = t6;

    // 0x1806008cd: imul r13, r15
    r13 = t7;

    // 0x1806008d1: mov rcx, r13
    rcx = v4019;

    // 0x1806008d4: shr rcx, 0x3c
    rcx = t8;

    // 0x1806008d8: mov rax, r13
    rax = v4019;

    // 0x1806008db: shr rax, 0x20
    rax = t9;

    // 0x1806008df: shr rax, cl
    rax = t10;

    // 0x1806008e8: mov r10, rsi
    r10 = v4050;

    // 0x1806008ef: xor rax, r13
    rax = t11;

    // 0x1806008f2: imul rax, r15
    rax = t12;

    // 0x1806008f6: mov r15, rbx
    r15 = v4006;

    // 0x180600903: xor r15, r13
    r15 = t13;

    // 0x180600906: imul r15, r13
    r15 = t14;

    // 0x18060090a: mov rcx, r15
    rcx = v4092;

    // 0x18060090d: shr rcx, 0x3c
    rcx = t15;

    // 0x180600911: mov r11, r15
    r11 = v4092;

    // 0x180600914: shr r11, 0x20
    r11 = t16;

    // 0x180600918: shr r11, cl
    r11 = t17;

    // 0x18060091b: xor r11, r15
    r11 = t18;

    // 0x18060091e: imul r11, r13
    r11 = t19;

    // 0x180600922: xor r11, rax
    r11 = t20;

    // 0x180600925: mov rsi, rbx
    rsi = v4006;

    // 0x180600932: xor rsi, r13
    rsi = t21;

    // 0x180600935: imul rsi, r13
    rsi = t22;

    // 0x180600939: mov rcx, rsi
    rcx = v4150;

    // 0x18060093c: shr rcx, 0x3c
    rcx = t23;

    // 0x180600940: mov r15, rsi
    r15 = v4150;

    // 0x180600943: shr r15, 0x20
    r15 = t24;

    // 0x180600947: shr r15, cl
    r15 = t25;

    // 0x180600954: xor rcx, r11
    rcx = t26;

    // 0x180600957: xor r15, rsi
    r15 = t27;

    // 0x18060095a: imul r15, r13
    r15 = t28;

    // 0x18060095e: xor r15, rax
    r15 = t29;

    // 0x18060096b: xor r11, r15
    r11 = t30;

    // 0x18060096e: or r11, rcx
    r11 = t31;

    // 0x180600971: mov rsi, rbx
    rsi = v4006;

    // 0x18060097e: xor rsi, r15
    rsi = t32;

    // 0x180600981: imul rsi, r15
    rsi = t33;

    // 0x180600985: mov rcx, rsi
    rcx = v4233;

    // 0x180600988: shr rcx, 0x3c
    rcx = t34;

    // 0x18060098c: mov r13, rsi
    r13 = v4233;

    // 0x18060098f: shr r13, 0x20
    r13 = t35;

    // 0x180600993: shr r13, cl
    r13 = t36;

    // 0x180600996: xor r13, rsi
    r13 = t37;

    // 0x180600999: imul r13, r15
    r13 = t38;

    // 0x18060099d: xor r13, rax
    r13 = t39;

    // 0x1806009aa: xor rcx, r13
    rcx = t40;

    // 0x1806009ad: or rcx, r11
    rcx = t41;

    // 0x1806009b5: sete cl
    rcx = t42;

    // 0x1806009b8: and ecx, dword ptr [rbp - 8]
    rcx = t43;

    // 0x1806009c7: mov r12, qword ptr [rbp - 0x60]
    r12 = v3562;

    // 0x1806009cb: mov r11, r12
    r11 = v4332;

    // 0x1806009e0: mov r8, r11
    r8 = v4336;

    // 0x1806009e6: mov rsi, r10
    rsi = v4057;

    // 0x1806009e9: or rsi, rcx
    rsi = t44;

    // 0x1806009f3: mov r10, qword ptr [rbp - 0x88]
    r10 = v3717;

    // 0x1806009fa: or r8, r10
    r8 = v4369;

    // 0x1806009fd: or r8, rsi
    r8 = t45;

    // 0x180600a0e: imul rcx, r8
    rcx = t46;

    // 0x180600a1c: add rsi, rcx
    rsi = t47;

    // 0x180600a1f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2863;

    // 0x180600a23: imul rsi, qword ptr [rcx + 0x138]
    rsi = t48;

    // 0x180600a3c: mov r15, qword ptr [rbp - 0x58]
    r15 = v3344;

    // 0x180600a44: add rsi, qword ptr [rcx + 0x50]
    rsi = v2234;

    // 0x180600a4f: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x180600a56: mov r13, qword ptr [rcx + 0x38]
    r13 = v2050;

    // 0x180600a5a: mov rsi, qword ptr [rcx + 0x78]
    rsi = v2048;

    // 0x180600a65: mov rsi, qword ptr [rcx + 0x80]
    rsi = v2049;

    // 0x180600a73: mov rsi, qword ptr [rcx + 0xc8]
    rsi = v2051;

    // 0x180600aab: mov r11, rdx
    r11 = v3014;

    // 0x180600aae: mov r8, rdx
    r8 = v3014;

    // 0x180600ab1: xor r8, rsi
    r8 = v4565;

    // 0x180600ab8: mov rcx, r8
    rcx = v4578;

    // 0x180600abf: mov r9, r8
    r9 = v4578;

    // 0x180600ade: mov rsi, r11
    rsi = v4567;

    // 0x180600ae8: xor rsi, rdx
    rsi = v4625;

    // 0x180600aef: mov rcx, rsi
    rcx = v4647;

    // 0x180600af6: mov r8, rsi
    r8 = v4647;

    // 0x180600b25: sub rsi, rcx
    rsi = v4708;

    // 0x180600b28: imul rsi, r12
    rsi = v4710;

    // 0x180600b2c: add rsi, rcx
    rsi = v4718;

    // 0x180600b2f: mov rcx, r8
    rcx = v4697;

    // 0x180600b46: add rdx, rsi
    rdx = v4722;

    // 0x180600b53: mov r15, r11
    r15 = v4567;

    // 0x180600b56: xor r15, rsi
    r15 = v4762;

    // 0x180600b5d: mov rcx, r15
    rcx = v4773;

    // 0x180600b64: mov r12, r15
    r12 = v4773;

    // 0x180600b7b: imul r11, qword ptr [rbp - 0x48]
    r11 = v4804;

    // 0x180600b9e: imul r14, qword ptr [rbp - 8]
    r14 = v4826;

    // 0x180600ba3: mov rcx, r12
    rcx = v4845;

    // 0x180600bbc: mov rsi, rbx
    rsi = v4006;

    // 0x180600bc9: xor rsi, r15
    rsi = t49;

    // 0x180600bcc: imul rsi, r15
    rsi = t50;

    // 0x180600bd0: mov rcx, rsi
    rcx = v4914;

    // 0x180600bd3: shr rcx, 0x3c
    rcx = t51;

    // 0x180600bd7: mov r9, rsi
    r9 = v4914;

    // 0x180600bda: shr r9, 0x20
    r9 = t52;

    // 0x180600bde: shr r9, cl
    r9 = t53;

    // 0x180600be1: xor r9, rsi
    r9 = t54;

    // 0x180600be4: imul r9, r15
    r9 = t55;

    // 0x180600be8: xor r9, rax
    r9 = t56;

    // 0x180600bf2: imul rdi, qword ptr [rbp - 0x40]
    rdi = v4895;

    // 0x180600bf7: mov rax, r9
    rax = v4954;

    // 0x180600bfa: sub rax, rdx
    rax = t57;

    // 0x180600bfd: sub rax, r11
    rax = t58;

    // 0x180600c00: sub rax, r14
    rax = t59;

    // 0x180600c03: sub rax, rdi
    rax = t60;

    // 0x180600c10: add rcx, rax
    rcx = t61;

    // 0x180600c2d: imul rcx, qword ptr [rbp - 0x20]
    rcx = t62;

    // 0x180600c32: add rax, rcx
    rax = t63;

    // 0x180600c3c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2863;

    // 0x180600c43: mov r14, qword ptr [rbp - 0x50]
    r14 = v2820;

    // 0x180600c50: mov rsi, rbx
    rsi = v4006;

    // 0x180600c53: shr rsi, cl
    rsi = t64;

    // 0x180600c5d: mov rax, rbx
    rax = v4006;

    // 0x180600c60: sub rax, rsi
    rax = t65;

    // 0x180600c63: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4405;

    // 0x180600c67: mov r15, qword ptr [rbp - 0x58]
    r15 = v3344;

    // 0x180600c6b: or rcx, r15
    rcx = v5147;

    // 0x180600c72: imul rax, rcx
    rax = t66;

    // 0x180600c76: add rax, rsi
    rax = t67;

    // 0x180600c7d: mov eax, ebx
    rax = t68;

    // 0x180600c84: mov rdx, rax
    rdx = v5193;

    // 0x180600c87: or rdx, rcx
    rdx = t69;

    // 0x180600c8a: neg rdx
    rdx = t70;

    // 0x180600c8d: add rdx, rax
    rdx = t71;

    // 0x180600c90: add rdx, 0x1ff
    rdx = t72;

    // 0x180600c97: add rax, rcx
    rax = t73;

    // 0x180600c9f: setb sil
    rsi = t74;

    // 0x180600ca6: sbb esi, 0
    rsi = t75;

    // 0x180600cb3: and r11, rdx
    r11 = t76;

    // 0x180600cb6: shl rsi, 0x26
    rsi = t77;

    // 0x180600cba: or r11, rsi
    r11 = t78;

    // 0x180600d00: lea r12, [r8 + rcx]
    r12 = v5351;

    // 0x180600d04: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3562;

    // 0x180600d08: imul r12, rcx
    r12 = v5353;

    // 0x180600d24: mov rdi, r10
    rdi = v4396;

    // 0x180600d27: or rdi, r15
    rdi = v5149;

    // 0x180600d2a: mov rax, qword ptr [rbp - 0xa0]
    rax = v4336;

    // 0x180600d31: or rax, rdi
    rax = v5403;

    // 0x180600d34: sub r13, r11
    r13 = t79;

    // 0x180600d37: imul rax, r13
    rax = v5412;

    // 0x180600d48: sub r10, r11
    r10 = t80;

    // 0x180600d4b: sub r10, rax
    r10 = t81;

    // 0x180600d58: add r15, r10
    r15 = t82;

    // 0x180600d5b: lea r10, [rax + r11]
    r10 = t83;

    // 0x180600d5f: sub r13, rax
    r13 = t84;

    // 0x180600d62: mov r11, r15
    r11 = v5451;

    // 0x180600d65: mov rdx, qword ptr [rbp - 8]
    rdx = v4354;

    // 0x180600d69: imul r11, rdx
    r11 = v5469;

    // 0x180600d6d: add r10, r11
    r10 = t85;

    // 0x180600d70: sub r13, r11
    r13 = t86;

    // 0x180600d73: sub r15, r11
    r15 = t87;

    // 0x180600d76: mov r14, qword ptr [rbp - 0x40]
    r14 = v4050;

    // 0x180600d7a: imul r13, r14
    r13 = v5485;

    // 0x180600d7e: add r10, r13
    r10 = t88;

    // 0x180600d81: sub r15, r13
    r15 = t89;

    // 0x180600d84: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4301;

    // 0x180600d88: imul r15, rsi
    r15 = t90;

    // 0x180600d8c: add r15, r10
    r15 = t91;

    // 0x180600d93: or rdi, rcx
    rdi = v5355;

    // 0x180600da1: or rbx, qword ptr [rbp - 0xf8]
    rbx = v2848;

    // 0x180600da8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4567;

    // 0x180600daf: mov r10, rcx
    r10 = v5575;

    // 0x180600db2: mov r15, rcx
    r15 = v5575;

    // 0x180600db9: mov rax, qword ptr [rbp - 0xf0]
    rax = v2807;

    // 0x180600dc0: sub rcx, rax
    rcx = t92;

    // 0x180600dc3: or rbx, rdx
    rbx = v5471;

    // 0x180600dc6: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4378;

    // 0x180600dcd: or rbx, r13
    rbx = t93;

    // 0x180600dd0: or r13, rdx
    r13 = t94;

    // 0x180600dd3: imul r13, rcx
    r13 = t95;

    // 0x180600dd7: mov r9, qword ptr [rbp - 0x68]
    r9 = v4552;

    // 0x180600ddb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4498;

    // 0x180600de2: sub rdx, r9
    rdx = v5631;

    // 0x180600de5: mov rcx, rdi
    rcx = v5548;

    // 0x180600de8: imul rcx, rdx
    rcx = v5633;

    // 0x180600dec: add r13, rax
    r13 = t96;

    // 0x180600def: sub rax, r9
    rax = v5592;

    // 0x180600df2: sub rax, rcx
    rax = t97;

    // 0x180600df5: mov r11, qword ptr [rbp - 0x48]
    r11 = v4319;

    // 0x180600df9: imul rax, r11
    rax = v5663;

    // 0x180600dfd: add rax, rcx
    rax = t98;

    // 0x180600e00: sub r10, r9
    r10 = v5577;

    // 0x180600e07: sub r10, rax
    r10 = t99;

    // 0x180600e0a: sub rdx, rax
    rdx = t100;

    // 0x180600e0d: add rax, r9
    rax = v5677;

    // 0x180600e10: mov rcx, r10
    rcx = v5697;

    // 0x180600e13: mov r9, qword ptr [rbp - 8]
    r9 = v4354;

    // 0x180600e17: imul rcx, r9
    rcx = v5721;

    // 0x180600e1b: add rax, rcx
    rax = t101;

    // 0x180600e1e: sub rdx, rcx
    rdx = t102;

    // 0x180600e21: sub r10, rcx
    r10 = t103;

    // 0x180600e24: imul rdx, r14
    rdx = v5737;

    // 0x180600e28: add rax, rdx
    rax = t104;

    // 0x180600e2b: sub r10, rdx
    r10 = t105;

    // 0x180600e2e: imul r10, rsi
    r10 = t106;

    // 0x180600e32: add r10, rax
    r10 = t107;

    // 0x180600e35: mov rax, qword ptr [rbp - 0x10]
    rax = v2863;

    // 0x180600e47: mov r14, qword ptr [rbp - 0x50]
    r14 = v2820;

    // 0x180600e4e: mov rax, qword ptr [rbp - 0xc8]
    rax = v4511;

    // 0x180600e55: sub rax, rsi
    rax = t108;

    // 0x180600e62: add rcx, rax
    rcx = t109;

    // 0x180600e65: imul rdi, rcx
    rdi = v5821;

    // 0x180600e76: add rsi, rdi
    rsi = t110;

    // 0x180600e79: sub r10, rsi
    r10 = t111;

    // 0x180600e86: add rax, r10
    rax = t112;

    // 0x180600e89: imul rax, r11
    rax = v5860;

    // 0x180600e9a: sub r10, rsi
    r10 = t113;

    // 0x180600e9d: sub r10, rax
    r10 = t114;

    // 0x180600eaa: add rdx, r10
    rdx = t115;

    // 0x180600ead: sub rcx, rax
    rcx = t116;

    // 0x180600eb0: sub rcx, rdi
    rcx = t117;

    // 0x180600eb3: add rax, rsi
    rax = t118;

    // 0x180600eb6: mov rsi, rdx
    rsi = v5899;

    // 0x180600eb9: imul rsi, r9
    rsi = v5931;

    // 0x180600ebd: sub rcx, rsi
    rcx = t119;

    // 0x180600ec0: sub rdx, rsi
    rdx = t120;

    // 0x180600ec3: add rax, rsi
    rax = t121;

    // 0x180600ec6: mov r9, qword ptr [rbp - 0x40]
    r9 = v4050;

    // 0x180600eca: imul rcx, r9
    rcx = v5937;

    // 0x180600ece: sub rdx, rcx
    rdx = t122;

    // 0x180600ed1: add rax, rcx
    rax = t123;

    // 0x180600ede: add rcx, rax
    rcx = t124;

    // 0x180600ee1: imul rdx, qword ptr [rbp - 0x20]
    rdx = t125;

    // 0x180600ee6: add rcx, rdx
    rcx = t126;

    // 0x180600ee9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2863;

    // 0x180600ef4: mov rax, qword ptr [rbp - 0xd0]
    rax = v4524;

    // 0x180600efb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5119;

    // 0x180600f02: sub rax, rcx
    rax = t127;

    // 0x180600f05: imul rax, qword ptr [rbp - 0x38]
    rax = t128;

    // 0x180600f0a: add rax, rcx
    rax = t129;

    // 0x180600f21: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4537;

    // 0x180600f42: xor r15, rax
    r15 = v6082;

    // 0x180600f49: mov rcx, r15
    rcx = v6091;

    // 0x180600f50: mov rdx, r15
    rdx = v6091;

    // 0x180600f67: mov r11, qword ptr [rbp - 0x18]
    r11 = v5575;

    // 0x180600f6b: xor r11, rsi
    r11 = v6127;

    // 0x180600f72: mov rcx, r11
    rcx = v6138;

    // 0x180600f79: mov rdi, r11
    rdi = v6138;

    // 0x180600fac: mov r15, qword ptr [rbp - 0x78]
    r15 = v5379;

    // 0x180600fb0: sub r8, r15
    r8 = v5361;

    // 0x180600fc0: imul rcx, qword ptr [rbp - 0x48]
    rcx = v6216;

    // 0x180600fd5: mov rax, qword ptr [rbp - 8]
    rax = v4354;

    // 0x180600fd9: imul r11, rax
    r11 = v6238;

    // 0x180600fdd: imul rax, r14
    rax = v6074;

    // 0x180600ff7: mov rdx, r9
    rdx = v5961;

    // 0x180600ffa: imul rsi, r9
    rsi = v6274;

    // 0x180601004: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4301;

    // 0x180601008: imul r14, rdi
    r14 = t130;

    // 0x18060100c: add r14, r10
    r14 = t131;

    // 0x18060100f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2863;

    // 0x180601021: mov rax, qword ptr [rbp - 0xe0]
    rax = v4441;

    // 0x18060102f: add rbx, qword ptr [rbp - 0x68]
    rbx = v4552;

    // 0x18060103a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4483;

    // 0x18060103e: mov rax, qword ptr [rbp - 0x28]
    rax = v4845;

    // 0x180601045: mov r9, qword ptr [rbp - 0x80]
    r9 = v5315;

    // 0x180601049: sub rax, r9
    rax = v6386;

    // 0x18060104c: mov rsi, rax
    rsi = v6396;

    // 0x18060105c: imul rax, rdx
    rax = v6408;

    // 0x180601060: mov rsi, rdx
    rsi = v6290;

    // 0x180601063: add rax, r9
    rax = v6416;

    // 0x180601076: imul rax, rdi
    rax = t132;

    // 0x18060107a: add rdx, rax
    rdx = t133;

    // 0x180601084: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4954;

    // 0x18060108b: mov r9, qword ptr [rbp - 0x30]
    r9 = v5330;

    // 0x18060108f: sub rdx, r9
    rdx = v6471;

    // 0x18060109c: add rax, rdx
    rax = t134;

    // 0x18060109f: add r9, rbx
    r9 = v6382;

    // 0x1806010af: imul rax, rdi
    rax = t135;

    // 0x1806010b3: add rdx, rax
    rdx = t136;

    // 0x1806010cd: imul rax, rsi
    rax = v6544;

    // 0x1806010e1: imul r8, rdi
    r8 = t137;

    // 0x1806010ec: add r12, r15
    r12 = v6578;

    // 0x1806010f8: add r12, r8
    r12 = t138;

    // 0x180601105: add rax, r12
    rax = t139;

    // 0x180601108: add rax, qword ptr [rbp - 0xc0]
    rax = t140;

    // 0x18060110f: mov r12, r10
    r12 = v6326;

    // 0x180601119: pop rbp
    rbp = v2057;

    // 0x1812b3309: mov rbp, rsp
    rbp = v6659;

    // 0x1812b3313: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1812b331b: mov r11, qword ptr [r12 + 0x138]
    r11 = v6350;

    // 0x1812b3323: mov r13, qword ptr [r12 + 0x198]
    r13 = v6452;

    // 0x1812b3332: mov r8, r10
    r8 = v6687;

    // 0x1812b3335: sub r8, r11
    r8 = t141;

    // 0x1812b334e: setb cl
    rcx = t142;

    // 0x1812b3365: seta r15b
    r15 = t143;

    // 0x1812b3373: mov rdx, r14
    rdx = v6681;

    // 0x1812b3376: xor rdx, rax
    rdx = t144;

    // 0x1812b3379: imul rdx, rax
    rdx = t145;

    // 0x1812b337d: mov rcx, rdx
    rcx = v6770;

    // 0x1812b3380: shr rcx, 0x3c
    rcx = t146;

    // 0x1812b3384: mov rsi, rdx
    rsi = v6770;

    // 0x1812b3387: shr rsi, 0x20
    rsi = t147;

    // 0x1812b338b: shr rsi, cl
    rsi = t148;

    // 0x1812b338e: imul r8, r15
    r8 = t149;

    // 0x1812b3392: xor rsi, rdx
    rsi = t150;

    // 0x1812b3395: imul rsi, rax
    rsi = t151;

    // 0x1812b33a3: mov rdx, r14
    rdx = v6681;

    // 0x1812b33a6: xor rdx, rax
    rdx = t152;

    // 0x1812b33a9: imul rdx, rax
    rdx = t153;

    // 0x1812b33ad: mov rcx, rdx
    rcx = v6825;

    // 0x1812b33b0: shr rcx, 0x3c
    rcx = t154;

    // 0x1812b33b4: mov rdi, rdx
    rdi = v6825;

    // 0x1812b33b7: shr rdi, 0x20
    rdi = t155;

    // 0x1812b33bb: shr rdi, cl
    rdi = t156;

    // 0x1812b33be: xor rdi, rdx
    rdi = t157;

    // 0x1812b33c1: imul rdi, rax
    rdi = t158;

    // 0x1812b33c5: xor rdi, rsi
    rdi = t159;

    // 0x1812b33d2: xor rdx, rdi
    rdx = t160;

    // 0x1812b33df: mov rdi, r14
    rdi = v6681;

    // 0x1812b33e2: xor rdi, rax
    rdi = t161;

    // 0x1812b33e5: imul rdi, rax
    rdi = t162;

    // 0x1812b33e9: mov rcx, rdi
    rcx = v6892;

    // 0x1812b33ec: shr rcx, 0x3c
    rcx = t163;

    // 0x1812b33f0: mov r9, rdi
    r9 = v6892;

    // 0x1812b33f3: shr r9, 0x20
    r9 = t164;

    // 0x1812b33f7: shr r9, cl
    r9 = t165;

    // 0x1812b33fa: xor r9, rdi
    r9 = t166;

    // 0x1812b33fd: imul r9, rax
    r9 = t167;

    // 0x1812b3401: xor r9, rsi
    r9 = t168;

    // 0x1812b340e: xor rcx, r9
    rcx = t169;

    // 0x1812b3413: or rcx, rdx
    rcx = t170;

    // 0x1812b3416: sete al
    rax = t171;

    // 0x1812b3423: mov rdi, r14
    rdi = v6681;

    // 0x1812b3426: xor rdi, rdx
    rdi = t172;

    // 0x1812b3429: imul rdi, rdx
    rdi = t173;

    // 0x1812b342d: mov rcx, rdi
    rcx = v6975;

    // 0x1812b3430: shr rcx, 0x3c
    rcx = t174;

    // 0x1812b3434: mov r9, rdi
    r9 = v6975;

    // 0x1812b3437: shr r9, 0x20
    r9 = t175;

    // 0x1812b343b: shr r9, cl
    r9 = t176;

    // 0x1812b343e: xor r9, rdi
    r9 = t177;

    // 0x1812b3441: imul r9, rdx
    r9 = t178;

    // 0x1812b3445: xor r9, rsi
    r9 = t179;

    // 0x1812b3455: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1812b3462: sete cl
    rcx = t180;

    // 0x1812b3465: and ecx, eax
    rcx = t181;

    // 0x1812b3467: mov r9, rcx
    r9 = v7039;

    // 0x1812b3478: xor rcx, r13
    rcx = t182;

    // 0x1812b347b: mov rax, r10
    rax = v6687;

    // 0x1812b3481: mov rdx, rax
    rdx = v7070;

    // 0x1812b3484: sub rdx, rcx
    rdx = t183;

    // 0x1812b3491: add rdi, rdx
    rdi = t184;

    // 0x1812b3494: imul rdi, r15
    rdi = t185;

    // 0x1812b3498: add rcx, rbx
    rcx = t186;

    // 0x1812b349b: add rcx, rdi
    rcx = t187;

    // 0x1812b34a8: imul rdx, r9
    rdx = t188;

    // 0x1812b34ac: add rdx, qword ptr [r12 + 0x50]
    rdx = t189;

    // 0x1812b34b8: mov rdx, qword ptr [r12]
    rdx = v5066;

    // 0x1812b34c0: mov rdx, qword ptr [r12 + 8]
    rdx = v5173;

    // 0x1812b34c9: mov rdx, qword ptr [r12 + 0x38]
    rdx = v5529;

    // 0x1812b34d2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5777;

    // 0x1812b34de: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5997;

    // 0x1812b34ed: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1812b34f5: mov r9, qword ptr [r12 + 0xc8]
    r9 = v6034;

    // 0x1812b3504: mov r9, qword ptr [r12 + 0xf8]
    r9 = v6318;

    // 0x1812b3513: mov r9, qword ptr [r12 + 0x120]
    r9 = v5647;

    // 0x1812b351b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v6363;

    // 0x1812b3527: mov r8, qword ptr [r8 + r11]
    r8 = v2807;

    // 0x1812b3540: mov rcx, r10
    rcx = v6687;

    // 0x1812b3543: mov rdi, r10
    rdi = v6687;

    // 0x1812b3546: sub rcx, r9
    rcx = t190;

    // 0x1812b3560: seta r10b
    r10 = t191;

    // 0x1812b3564: mov r8, qword ptr [rbp - 0x70]
    r8 = v6727;

    // 0x1812b3568: or r8, r10
    r8 = t192;

    // 0x1812b356b: imul r8, rcx
    r8 = t193;

    // 0x1812b356f: mov ecx, r13d
    rcx = t194;

    // 0x1812b3572: xor ecx, 0x1d1ead8f
    rcx = t195;

    // 0x1812b3578: add ecx, 0x606004e
    rcx = t196;

    // 0x1812b358c: xor rcx, r13
    rcx = t197;

    // 0x1812b3599: xor r8, r13
    r8 = t198;

    // 0x1812b35a0: sub r8, rcx
    r8 = t199;

    // 0x1812b35ad: add r9, r8
    r9 = t200;

    // 0x1812b35b0: imul r9, r15
    r9 = t201;

    // 0x1812b35b4: sub rax, rcx
    rax = t202;

    // 0x1812b35b7: sub rax, r9
    rax = t203;

    // 0x1812b35c4: add r8, rax
    r8 = t204;

    // 0x1812b35cb: add rcx, rbx
    rcx = t205;

    // 0x1812b35ce: add rcx, r9
    rcx = t206;

    // 0x1812b35d1: imul r8, r10
    r8 = t207;

    // 0x1812b35d5: add rcx, r8
    rcx = t208;

    // 0x1812b35e2: xor rax, r13
    rax = t209;

    // 0x1812b35e5: sub rax, r14
    rax = t210;

    // 0x1812b35f2: add r8, rax
    r8 = t211;

    // 0x1812b35ff: xor rax, r13
    rax = t212;

    // 0x1812b3602: sub rdx, rdi
    rdx = t213;

    // 0x1812b3605: add rdx, rax
    rdx = t214;

    // 0x1812b3612: add r9, rdx
    r9 = t215;

    // 0x1812b3615: mov rdx, rbx
    rdx = v7032;

    // 0x1812b3625: xor rax, r13
    rax = t216;

    // 0x1812b3628: add rdx, rax
    rdx = t217;

    // 0x1812b362b: imul r9, r15
    r9 = t218;

    // 0x1812b362f: sub rdx, r9
    rdx = t219;

    // 0x1812b363c: add rax, rdx
    rax = t220;

    // 0x1812b363f: imul rax, r10
    rax = t221;

    // 0x1812b3643: add rax, r9
    rax = t222;

    // 0x1812b3646: imul r8, r15
    r8 = t223;

    // 0x1812b364a: add r8, r14
    r8 = t224;

    // 0x1812b365c: seta dil
    rdi = t225;

    // 0x1812b367c: xor r14, rdx
    r14 = t226;

    // 0x1812b367f: imul r14, rdx
    r14 = t227;

    // 0x1812b3683: mov rcx, r14
    rcx = v7662;

    // 0x1812b3686: shr rcx, 0x3c
    rcx = t228;

    // 0x1812b368a: mov r8, r14
    r8 = v7662;

    // 0x1812b368d: shr r8, 0x20
    r8 = t229;

    // 0x1812b3691: shr r8, cl
    r8 = t230;

    // 0x1812b3694: xor r8, r14
    r8 = t231;

    // 0x1812b3697: imul r8, rdx
    r8 = t232;

    // 0x1812b369b: xor r8, rsi
    r8 = t233;

    // 0x1812b369e: mov r11, r8
    r11 = v7702;

    // 0x1812b36b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7156;

    // 0x1812b36b6: mov r8, rbx
    r8 = v7724;

    // 0x1812b36b9: xor r8, rsi
    r8 = t234;

    // 0x1812b36bc: imul r8, rsi
    r8 = t235;

    // 0x1812b36c0: mov rcx, r8
    rcx = v7735;

    // 0x1812b36c3: shr rcx, 0x3c
    rcx = t236;

    // 0x1812b36c7: mov rdx, r8
    rdx = v7735;

    // 0x1812b36ca: shr rdx, 0x20
    rdx = t237;

    // 0x1812b36ce: shr rdx, cl
    rdx = t238;

    // 0x1812b36d1: xor rdx, r8
    rdx = t239;

    // 0x1812b36de: mov r9, rbx
    r9 = v7724;

    // 0x1812b36e1: xor r9, r8
    r9 = t240;

    // 0x1812b36e4: imul r9, r8
    r9 = t241;

    // 0x1812b36e8: mov rcx, r9
    rcx = v7782;

    // 0x1812b36eb: shr rcx, 0x3c
    rcx = t242;

    // 0x1812b36ef: mov r14, r9
    r14 = v7782;

    // 0x1812b36f2: shr r14, 0x20
    r14 = t243;

    // 0x1812b36f6: shr r14, cl
    r14 = t244;

    // 0x1812b36f9: imul rdx, rsi
    rdx = t245;

    // 0x1812b36fd: xor r14, r9
    r14 = t246;

    // 0x1812b3700: imul r14, r8
    r14 = t247;

    // 0x1812b3704: xor rdx, r14
    rdx = t248;

    // 0x1812b3711: mov r8, rbx
    r8 = v7724;

    // 0x1812b3714: xor r8, rsi
    r8 = t249;

    // 0x1812b3717: imul r8, rsi
    r8 = t250;

    // 0x1812b371b: mov rcx, r8
    rcx = v7844;

    // 0x1812b371e: shr rcx, 0x3c
    rcx = t251;

    // 0x1812b3722: mov r9, r8
    r9 = v7844;

    // 0x1812b3725: shr r9, 0x20
    r9 = t252;

    // 0x1812b3729: shr r9, cl
    r9 = t253;

    // 0x1812b3736: xor rcx, rdx
    rcx = t254;

    // 0x1812b3739: xor r9, r8
    r9 = t255;

    // 0x1812b373c: imul r9, rsi
    r9 = t256;

    // 0x1812b3740: xor r9, r14
    r9 = t257;

    // 0x1812b374d: xor rsi, r9
    rsi = t258;

    // 0x1812b3750: or rsi, rcx
    rsi = t259;

    // 0x1812b375d: mov r8, rbx
    r8 = v7724;

    // 0x1812b3760: mov rdi, rbx
    rdi = v7724;

    // 0x1812b3763: xor r8, rdx
    r8 = t260;

    // 0x1812b3766: imul r8, rdx
    r8 = t261;

    // 0x1812b376a: mov rcx, r8
    rcx = v7929;

    // 0x1812b376d: shr rcx, 0x3c
    rcx = t262;

    // 0x1812b3771: mov r9, r8
    r9 = v7929;

    // 0x1812b3774: shr r9, 0x20
    r9 = t263;

    // 0x1812b3778: shr r9, cl
    r9 = t264;

    // 0x1812b377b: xor r9, r8
    r9 = t265;

    // 0x1812b377e: imul r9, rdx
    r9 = t266;

    // 0x1812b3782: xor r9, r14
    r9 = t267;

    // 0x1812b378f: xor rcx, r9
    rcx = t268;

    // 0x1812b3792: lea r8, [rax + rbp]
    r8 = t269;

    // 0x1812b3796: add r8, -0xf0
    r8 = t270;

    // 0x1812b379d: neg rax
    rax = t271;

    // 0x1812b37a0: imul rax, qword ptr [rbp - 0x10]
    rax = t272;

    // 0x1812b37af: add r9, r11
    r9 = t273;

    // 0x1812b37b2: imul r9, qword ptr [rbp - 0x20]
    r9 = t274;

    // 0x1812b37b7: mov ebx, r15d
    rbx = t275;

    // 0x1812b37ba: and bl, r13b
    rbx = t276;

    // 0x1812b37c7: sub rdx, r9
    rdx = t277;

    // 0x1812b37ca: movzx r11d, bl
    r11 = t278;

    // 0x1812b37d2: imul rdx, r11
    rdx = t279;

    // 0x1812b37d6: or rcx, rsi
    rcx = t280;

    // 0x1812b37e9: sete al
    rax = t281;

    // 0x1812b37f0: and eax, r15d
    rax = t282;

    // 0x1812b37f3: mov r8, rax
    r8 = v8089;

    // 0x1812b3804: mov rsi, rdi
    rsi = v7920;

    // 0x1812b3807: xor rsi, rax
    rsi = t283;

    // 0x1812b380a: imul rsi, rax
    rsi = t284;

    // 0x1812b380e: mov rcx, rsi
    rcx = v8120;

    // 0x1812b3811: shr rcx, 0x3c
    rcx = t285;

    // 0x1812b3815: mov r11, rsi
    r11 = v8120;

    // 0x1812b3818: shr r11, 0x20
    r11 = t286;

    // 0x1812b381c: shr r11, cl
    r11 = t287;

    // 0x1812b381f: xor r11, rsi
    r11 = t288;

    // 0x1812b3822: imul r11, rax
    r11 = t289;

    // 0x1812b3826: xor r11, r14
    r11 = t290;

    // 0x1812b3829: add rdx, r9
    rdx = t291;

    // 0x1812b382c: sub r11, rdx
    r11 = t292;

    // 0x1812b3839: add rsi, r11
    rsi = t293;

    // 0x1812b383c: imul rsi, r8
    rsi = t294;

    // 0x1812b3840: add rsi, rdx
    rsi = t295;

    // 0x1812b384d: mov rdi, rbx
    rdi = v8078;

    // 0x1812b3850: mov rdx, rbx
    rdx = v8078;

    // 0x1812b3853: xor rdx, rax
    rdx = v8205;

    // 0x1812b385a: mov rcx, rdx
    rcx = v8218;

    // 0x1812b3861: mov r14, rdx
    r14 = v8218;

    // 0x1812b3875: mov r11, rbx
    r11 = v8078;

    // 0x1812b3878: xor r11, r9
    r11 = v8247;

    // 0x1812b387f: mov rcx, r11
    rcx = v8258;

    // 0x1812b3886: mov rbx, r11
    rbx = v8258;

    // 0x1812b388d: shr rbx, cl
    rbx = v8273;

    // 0x1812b38b8: mov r9, rdi
    r9 = v8207;

    // 0x1812b38bb: xor r9, rdx
    r9 = v8325;

    // 0x1812b38c2: mov rcx, r9
    rcx = v8336;

    // 0x1812b38c9: mov r11, r9
    r11 = v8336;

    // 0x1812b38ea: mov edx, r13d
    rdx = t296;

    // 0x1812b38ed: and dl, r10b
    rdx = t297;

    // 0x1812b38fa: sub r15, rsi
    r15 = t298;

    // 0x1812b38fd: movzx edx, dl
    rdx = t299;

    // 0x1812b3904: imul r15, rdx
    r15 = t300;

    // 0x1812b3918: mov r9, rdi
    r9 = v8207;

    // 0x1812b3922: xor r9, rdx
    r9 = v8440;

    // 0x1812b3929: mov rcx, r9
    rcx = v8462;

    // 0x1812b3930: mov r11, r9
    r11 = v8462;

    // 0x1812b3961: mov rbx, rcx
    rbx = v8532;

    // 0x1812b3972: mov r9, rdi
    r9 = v8207;

    // 0x1812b3975: xor r9, rdx
    r9 = v8552;

    // 0x1812b397c: mov rcx, r9
    rcx = v8563;

    // 0x1812b3983: mov rax, r9
    rax = v8563;

    // 0x1812b3997: sub rax, rsi
    rax = t301;

    // 0x1812b399a: sub rax, r15
    rax = t302;

    // 0x1812b39a7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7238;

    // 0x1812b39ab: mov r10, rdi
    r10 = v8628;

    // 0x1812b39ae: xor r10, r9
    r10 = v8626;

    // 0x1812b39b5: mov rcx, r10
    rcx = v8639;

    // 0x1812b39bc: mov rdx, r10
    rdx = v8639;

    // 0x1812b39d0: add r14, rax
    r14 = t303;

    // 0x1812b39e4: mov r10, rdi
    r10 = v8628;

    // 0x1812b39e7: xor r10, r9
    r10 = v8689;

    // 0x1812b39ee: mov rcx, r10
    rcx = v8700;

    // 0x1812b39f5: mov rax, r10
    rax = v8700;

    // 0x1812b3a13: mov r10, rdi
    r10 = v8628;

    // 0x1812b3a16: xor r10, r9
    r10 = v8747;

    // 0x1812b3a1d: mov rcx, r10
    rcx = v8758;

    // 0x1812b3a24: mov r11, r10
    r11 = v8758;

    // 0x1812b3a56: mov r12, r13
    r12 = v6685;

    // 0x1812b3a59: mov edx, r12d
    rdx = t304;

    // 0x1812b3a5c: xor dl, 1
    rdx = t305;

    // 0x1812b3a62: mov ebx, r12d
    rbx = t306;

    // 0x1812b3a6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v7627;

    // 0x1812b3a70: and bl, r11b
    rbx = t307;

    // 0x1812b3a73: lea rdx, [r15 + r14]
    rdx = v8427;

    // 0x1812b3a77: add rdx, rsi
    rdx = t308;

    // 0x1812b3a84: sub r10, rdx
    r10 = t309;

    // 0x1812b3a87: movzx r8d, bl
    r8 = t310;

    // 0x1812b3a8f: imul r10, r8
    r10 = t311;

    // 0x1812b3a96: sete bl
    rbx = t312;

    // 0x1812b3a99: and bl, r11b
    rbx = t312;

    // 0x1812b3aa6: mov r13, rdi
    r13 = v8628;

    // 0x1812b3aa9: xor r13, r9
    r13 = v8921;

    // 0x1812b3ab0: mov rcx, r13
    rcx = v8932;

    // 0x1812b3ab7: mov r11, r13
    r11 = v8932;

    // 0x1812b3ae9: xor rdi, r9
    rdi = v8998;

    // 0x1812b3af0: mov rcx, rdi
    rcx = v9007;

    // 0x1812b3af7: mov r13, rdi
    r13 = v9007;

    // 0x1812b3b11: sub r13, rsi
    r13 = t313;

    // 0x1812b3b14: sub r13, r15
    r13 = t314;

    // 0x1812b3b17: sub r13, r14
    r13 = v9071;

    // 0x1812b3b1a: sub r13, r10
    r13 = t315;

    // 0x1812b3b27: add rax, r13
    rax = t316;

    // 0x1812b3b2a: add rdx, qword ptr [rbp - 0x78]
    rdx = t317;

    // 0x1812b3b2e: add rdx, r10
    rdx = t318;

    // 0x1812b3b3b: add rcx, rdx
    rcx = t319;

    // 0x1812b3b49: add rcx, rax
    rcx = v9123;

    // 0x1812b3b5a: xor rsi, r12
    rsi = t320;

    // 0x1812b3b67: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7169;

    // 0x1812b3b6b: imul rcx, rdi
    rcx = t321;

    // 0x1812b3b6f: mov rax, qword ptr [rbp - 0x60]
    rax = v7032;

    // 0x1812b3b73: add rax, rsi
    rax = t322;

    // 0x1812b3b80: mov rdx, r9
    rdx = v9192;

    // 0x1812b3b83: sub rdx, rax
    rdx = t323;

    // 0x1812b3b86: add rcx, rdx
    rcx = t324;

    // 0x1812b3b89: imul rcx, qword ptr [rbp - 0x20]
    rcx = t325;

    // 0x1812b3b8e: add rsi, rcx
    rsi = t326;

    // 0x1812b3b91: mov r10, qword ptr [rbp - 0x68]
    r10 = v7370;

    // 0x1812b3b95: sub r10, rsi
    r10 = t327;

    // 0x1812b3ba2: add rsi, r10
    rsi = t328;

    // 0x1812b3ba5: imul rsi, qword ptr [rbp - 0x40]
    rsi = t329;

    // 0x1812b3baa: sub rdi, rax
    rdi = t330;

    // 0x1812b3bad: sub rdi, rcx
    rdi = t331;

    // 0x1812b3bb0: sub rdi, rsi
    rdi = t332;

    // 0x1812b3bb3: add rdi, r9
    rdi = t333;

    // 0x1812b3bb6: mov r12, qword ptr [rbp - 0x90]
    r12 = v8207;

    // 0x1812b3bbd: add rdx, r12
    rdx = v9196;

    // 0x1812b3bc0: sub rdx, rcx
    rdx = t334;

    // 0x1812b3bc3: add rcx, rax
    rcx = t335;

    // 0x1812b3bc6: sub rdx, rsi
    rdx = t336;

    // 0x1812b3bc9: add rcx, rsi
    rcx = t337;

    // 0x1812b3bcc: mov rax, rdi
    rax = v9272;

    // 0x1812b3bcf: imul rax, qword ptr [rbp - 0x38]
    rax = t338;

    // 0x1812b3bd4: sub rdx, rax
    rdx = t339;

    // 0x1812b3bd7: sub rdi, rax
    rdi = t340;

    // 0x1812b3bda: add rcx, rax
    rcx = t341;

    // 0x1812b3bdd: mov rax, qword ptr [rbp - 0x48]
    rax = v8532;

    // 0x1812b3be1: or rax, qword ptr [rbp - 0x58]
    rax = v8414;

    // 0x1812b3be9: imul rdx, rax
    rdx = t342;

    // 0x1812b3bed: sub rdi, rdx
    rdi = t343;

    // 0x1812b3bf0: add rcx, rdx
    rcx = t344;

    // 0x1812b3bfd: add r11, rcx
    r11 = t345;

    // 0x1812b3c00: or r8, qword ptr [rbp - 0x50]
    r8 = v8888;

    // 0x1812b3c08: imul rdi, r8
    rdi = t346;

    // 0x1812b3c0c: add r11, rdi
    r11 = t347;

    // 0x1812b3c14: mov r8, qword ptr [rbp - 0x28]
    r8 = v7156;

    // 0x1812b3c18: mov ecx, r8d
    rcx = t348;

    // 0x1812b3c1b: and ecx, eax
    rcx = t349;

    // 0x1812b3c1d: add ecx, ecx
    rcx = t350;

    // 0x1812b3c1f: lea esi, [r8 + rax]
    rsi = t351;

    // 0x1812b3c28: and esi, ebx
    rsi = t352;

    // 0x1812b3c2a: neg ecx
    rcx = t353;

    // 0x1812b3c2c: lea r9d, [r8 + rcx]
    r9 = t354;

    // 0x1812b3c30: add r9d, 0x2fc5d5
    r9 = t355;

    // 0x1812b3c37: and r9d, ebx
    r9 = t356;

    // 0x1812b3c3a: mov r14, r8
    r14 = v9434;

    // 0x1812b3c3d: shr r14, 0x19
    r14 = t357;

    // 0x1812b3c41: mov rdi, r8
    rdi = v9434;

    // 0x1812b3c44: shr rdi, 0x18
    rdi = t358;

    // 0x1812b3c48: and edi, 0x4ddf56
    rdi = t359;

    // 0x1812b3c53: setb r15b
    r15 = t360;

    // 0x1812b3c5d: seta r10b
    r10 = t361;

    // 0x1812b3c61: add r14d, r15d
    r14 = t362;

    // 0x1812b3c6a: lea esi, [r14 + r13]
    rsi = t363;

    // 0x1812b3c6e: mov ecx, esi
    rcx = t363;

    // 0x1812b3c70: and ecx, ebx
    rcx = t364;

    // 0x1812b3c72: sub esi, edi
    rsi = t365;

    // 0x1812b3c74: sub esi, r10d
    rsi = t366;

    // 0x1812b3c77: mov edx, esi
    rdx = t366;

    // 0x1812b3c79: and edx, ebx
    rdx = t367;

    // 0x1812b3c7b: shl rsi, 0x19
    rsi = t368;

    // 0x1812b3c7f: or rsi, r9
    rsi = t369;

    // 0x1812b3c82: mov r9, r8
    r9 = v9434;

    // 0x1812b3c85: shr r9, 0x32
    r9 = t370;

    // 0x1812b3c89: shr r8, 0x31
    r8 = t371;

    // 0x1812b3c8d: and r8d, 0x15fd
    r8 = t372;

    // 0x1812b3c99: setb al
    rax = t373;

    // 0x1812b3ca5: sete bl
    rbx = t374;

    // 0x1812b3ca8: and ebx, r15d
    rbx = t375;

    // 0x1812b3cab: or ebx, eax
    rbx = t376;

    // 0x1812b3cb1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6644;

    // 0x1812b3cb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9146;

    // 0x1812b3cc3: seta al
    rax = t377;

    // 0x1812b3cc8: or edi, r10d
    rdi = t378;

    // 0x1812b3ccb: sete cl
    rcx = t379;

    // 0x1812b3cce: and ecx, r10d
    rcx = t380;

    // 0x1812b3cd1: or ecx, eax
    rcx = t381;

    // 0x1812b3cd3: add ecx, r8d
    rcx = t382;

    // 0x1812b3cd6: add ebx, r9d
    rbx = t383;

    // 0x1812b3cd9: sub ebx, ecx
    rbx = t384;

    // 0x1812b3ce5: and rax, rsi
    rax = t385;

    // 0x1812b3ce8: add ebx, 0xafe
    rbx = t386;

    // 0x1812b3cee: shl rbx, 0x32
    rbx = t387;

    // 0x1812b3cf2: or rax, rbx
    rax = t388;

    // 0x1812b3cf5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7182;

    // 0x1812b3cfc: sub rdi, rax
    rdi = t389;

    // 0x1812b3cff: mov rcx, rdi
    rcx = v9834;

    // 0x1812b3d02: mov r8, qword ptr [rbp - 0x20]
    r8 = v7039;

    // 0x1812b3d06: imul rcx, r8
    rcx = t390;

    // 0x1812b3d0a: add rax, rcx
    rax = t391;

    // 0x1812b3d0d: mov rdx, r12
    rdx = v9280;

    // 0x1812b3d10: sub rdx, rax
    rdx = t392;

    // 0x1812b3d13: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8043;

    // 0x1812b3d17: imul rdx, rbx
    rdx = t393;

    // 0x1812b3d1b: add rcx, rdx
    rcx = t394;

    // 0x1812b3d1e: mov rsi, rdx
    rsi = v9870;

    // 0x1812b3d21: sub rdi, rcx
    rdi = t395;

    // 0x1812b3d2e: mov r10, qword ptr [rbp - 0x88]
    r10 = v6685;

    // 0x1812b3d35: xor rcx, r10
    rcx = t396;

    // 0x1812b3d38: mov r9, qword ptr [rbp - 0x60]
    r9 = v7032;

    // 0x1812b3d3c: mov rdx, r9
    rdx = v9903;

    // 0x1812b3d3f: sub rdx, rax
    rdx = t397;

    // 0x1812b3d42: add rdx, rcx
    rdx = t398;

    // 0x1812b3d45: add rax, rsi
    rax = t399;

    // 0x1812b3d48: sub rdx, rsi
    rdx = t400;

    // 0x1812b3d4b: mov rcx, rdi
    rcx = v9884;

    // 0x1812b3d4e: mov r11, qword ptr [rbp - 0x38]
    r11 = v8089;

    // 0x1812b3d52: imul rcx, r11
    rcx = t401;

    // 0x1812b3d56: sub rdx, rcx
    rdx = t402;

    // 0x1812b3d63: add rsi, rdx
    rsi = t403;

    // 0x1812b3d66: add rax, rcx
    rax = t404;

    // 0x1812b3d69: mov rdx, rdi
    rdx = v9884;

    // 0x1812b3d6c: sub rdx, rcx
    rdx = t405;

    // 0x1812b3d6f: mov r12, qword ptr [rbp - 0x18]
    r12 = v9354;

    // 0x1812b3d73: imul rsi, r12
    rsi = t406;

    // 0x1812b3d77: add rax, rsi
    rax = t407;

    // 0x1812b3d7a: sub rdx, rsi
    rdx = t408;

    // 0x1812b3d7d: mov r13, qword ptr [rbp - 0x80]
    r13 = v9402;

    // 0x1812b3d81: imul rdx, r13
    rdx = t409;

    // 0x1812b3d85: add rdx, rax
    rdx = t410;

    // 0x1812b3d96: xor rax, r10
    rax = t411;

    // 0x1812b3da3: add rdx, rax
    rdx = t412;

    // 0x1812b3da6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6683;

    // 0x1812b3dad: mov rax, r9
    rax = v9903;

    // 0x1812b3db0: sub rdi, r9
    rdi = t413;

    // 0x1812b3db3: mov r9, qword ptr [rbp - 0x68]
    r9 = v7370;

    // 0x1812b3db7: sub rdi, r9
    rdi = t414;

    // 0x1812b3dba: add r9, rax
    r9 = t415;

    // 0x1812b3dbd: mov r15, qword ptr [rbp - 0x30]
    r15 = v7238;

    // 0x1812b3dc4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7195;

    // 0x1812b3dcb: sub r10, rcx
    r10 = v10083;

    // 0x1812b3dce: mov rsi, r8
    rsi = v9844;

    // 0x1812b3dd1: imul rsi, r10
    rsi = t416;

    // 0x1812b3dd5: add rcx, rsi
    rcx = v10095;

    // 0x1812b3dd8: sub rax, rcx
    rax = t417;

    // 0x1812b3ddb: add rdx, rax
    rdx = t418;

    // 0x1812b3dde: imul rdx, rbx
    rdx = t419;

    // 0x1812b3de2: add rsi, rdx
    rsi = t420;

    // 0x1812b3de5: sub r10, rsi
    r10 = t421;

    // 0x1812b3de8: mov rsi, r15
    rsi = v10079;

    // 0x1812b3deb: sub rsi, rcx
    rsi = t422;

    // 0x1812b3dee: lea rax, [rcx + rdx]
    rax = t423;

    // 0x1812b3df2: sub rsi, rdx
    rsi = t424;

    // 0x1812b3df5: mov rcx, r10
    rcx = v10135;

    // 0x1812b3df8: imul rcx, r11
    rcx = t425;

    // 0x1812b3dfc: add rax, rcx
    rax = t426;

    // 0x1812b3dff: sub rsi, rcx
    rsi = t427;

    // 0x1812b3e02: sub r10, rcx
    r10 = t428;

    // 0x1812b3e05: imul rsi, r12
    rsi = t429;

    // 0x1812b3e09: add rax, rsi
    rax = t430;

    // 0x1812b3e0c: sub r10, rsi
    r10 = t431;

    // 0x1812b3e0f: imul r10, r13
    r10 = t432;

    // 0x1812b3e13: add r10, rax
    r10 = t433;

    // 0x1812b3e27: mov rax, r8
    rax = v9844;

    // 0x1812b3e2a: imul rdx, r8
    rdx = t434;

    // 0x1812b3e2e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7210;

    // 0x1812b3e35: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7251;

    // 0x1812b3e3c: sub rsi, rcx
    rsi = t435;

    // 0x1812b3e3f: imul rax, rsi
    rax = t436;

    // 0x1812b3e43: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7236;

    // 0x1812b3e4a: sub r8, rcx
    r8 = t437;

    // 0x1812b3e4d: add rcx, rax
    rcx = t438;

    // 0x1812b3e50: sub r8, rax
    r8 = t439;

    // 0x1812b3e53: sub rsi, rax
    rsi = t440;

    // 0x1812b3e56: mov rax, r8
    rax = v10278;

    // 0x1812b3e59: imul rax, rbx
    rax = t441;

    // 0x1812b3e5d: mov r10, rbx
    r10 = v9868;

    // 0x1812b3e60: add rcx, rax
    rcx = t442;

    // 0x1812b3e63: sub rsi, rax
    rsi = t443;

    // 0x1812b3e66: sub r8, rax
    r8 = t444;

    // 0x1812b3e69: mov rax, rsi
    rax = v10310;

    // 0x1812b3e6c: imul rax, r11
    rax = t445;

    // 0x1812b3e70: sub r8, rax
    r8 = t446;

    // 0x1812b3e73: imul r8, r12
    r8 = t447;

    // 0x1812b3e77: add rcx, rax
    rcx = t448;

    // 0x1812b3e7a: sub rsi, rax
    rsi = t449;

    // 0x1812b3e7d: add rcx, r8
    rcx = t450;

    // 0x1812b3e80: sub rsi, r8
    rsi = t451;

    // 0x1812b3e83: imul rsi, r13
    rsi = t452;

    // 0x1812b3e87: add rsi, rcx
    rsi = t453;

    // 0x1812b3e91: movzx eax, byte ptr [rbp - 1]
    rax = t454;

    // 0x1812b3e95: mov ecx, eax
    rcx = t454;

    // 0x1812b3e97: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6727;

    // 0x1812b3e9b: or al, sil
    rax = t455;

    // 0x1812b3e9e: mov r8b, byte ptr [rbp - 2]
    r8 = t456;

    // 0x1812b3ea2: or r8b, sil
    r8 = t457;

    // 0x1812b3ea5: and r8b, al
    r8 = t458;

    // 0x1812b3ea8: mov eax, r8d
    rax = t459;

    // 0x1812b3eab: and ecx, 1
    rcx = t460;

    // 0x1812b3eae: or rcx, rsi
    rcx = t461;

    // 0x1812b3eb1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8414;

    // 0x1812b3eb5: or rcx, rbx
    rcx = t462;

    // 0x1812b3eb8: or rcx, r11
    rcx = t463;

    // 0x1812b3ebb: mov r8, r11
    r8 = v9941;

    // 0x1812b3ebe: or rcx, r13
    rcx = t464;

    // 0x1812b3ec1: or r13, rbx
    r13 = t465;

    // 0x1812b3ec4: movzx eax, al
    rax = t466;

    // 0x1812b3ec7: or r13, rax
    r13 = t467;

    // 0x1812b3eca: mov r11, qword ptr [rbp - 0x48]
    r11 = v8532;

    // 0x1812b3ece: or r13, r11
    r13 = v10484;

    // 0x1812b3edb: imul rax, r13
    rax = t468;

    // 0x1812b3ee9: add rsi, rax
    rsi = t469;

    // 0x1812b3eec: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t470;

    // 0x1812b3f05: add rax, rdi
    rax = t471;

    // 0x1812b3f08: or rcx, r11
    rcx = v10466;

    // 0x1812b3f0b: imul rcx, rax
    rcx = t472;

    // 0x1812b3f19: add rax, r9
    rax = t473;

    // 0x1812b3f1c: add rax, rcx
    rax = t474;

    // 0x1812b3f30: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7702;

    // 0x1812b3f37: sub rax, rcx
    rax = t475;

    // 0x1812b3f3a: add rcx, qword ptr [rbp - 0x78]
    rcx = t476;

    // 0x1812b3f3e: mov rsi, rcx
    rsi = v10593;

    // 0x1812b3f4b: add rcx, rsi
    rcx = t477;

    // 0x1812b3f4e: mov r9, qword ptr [rbp - 0x50]
    r9 = v8888;

    // 0x1812b3f52: imul rax, r9
    rax = t478;

    // 0x1812b3f56: add rcx, rax
    rcx = t479;

    // 0x1812b3f6a: add rax, rdx
    rax = t480;

    // 0x1812b3f6d: imul rax, r10
    rax = t481;

    // 0x1812b3f71: sub rdx, rax
    rdx = t482;

    // 0x1812b3f7e: add rcx, rdx
    rcx = t483;

    // 0x1812b3f81: imul rcx, r8
    rcx = t484;

    // 0x1812b3f85: sub rdx, rcx
    rdx = t485;

    // 0x1812b3f92: add rsi, rdx
    rsi = t486;

    // 0x1812b3f95: imul rsi, rbx
    rsi = t487;

    // 0x1812b3f99: sub rdx, rsi
    rdx = t488;

    // 0x1812b3fa6: add rdi, rdx
    rdi = t489;

    // 0x1812b3fad: sub rdx, rdi
    rdx = v10696;

    // 0x1812b3fba: add r8, rdx
    r8 = t490;

    // 0x1812b3fbd: imul r8, r9
    r8 = t491;

    // 0x1812b3fc1: sub rdx, r8
    rdx = t492;

    // 0x1812b3fce: add r9, rdx
    r9 = t493;

    // 0x1812b3fd9: add rax, qword ptr [rbp - 0xe8]
    rax = t494;

    // 0x1812b3fe0: add rax, rcx
    rax = t495;

    // 0x1812b3fe3: add rax, rsi
    rax = t496;

    // 0x1812b3fe6: add rax, rdi
    rax = v10778;

    // 0x1812b3fe9: add rax, r8
    rax = t497;

    // 0x1812b3fec: add rax, r9
    rax = v10794;

    // 0x1812b3ff9: add rcx, rax
    rcx = t498;

    // 0x1812b3ffc: add rcx, qword ptr [rbp - 0x10]
    rcx = t499;

    // 0x1812b4000: mov r12, r14
    r12 = v9712;

    // 0x1812b400a: pop rbp
    rbp = v6654;

    // 0x18039c30e: mov rsp, r12
    rsp = v10828;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5173;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9424;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10011;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10217;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10380;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10516;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5647;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10562;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6363;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18039c31e: call qword ptr [rip - 0x6b50c]
    rsp = 0x7fff001feff8;

    // 0x2: add al, 0
    rax = 0x50;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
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
    *(uint8_t*)0x7fff001fee7f = t507;
    *(uint8_t*)0x7fff001fee7e = t508;
    *(uint8_t*)0x7fff001fee7d = t509;
    *(uint8_t*)0x7fff001fee7c = t510;
    *(uint8_t*)0x7fff001fee7b = t511;
    *(uint8_t*)0x7fff001fee7a = t512;
    *(uint8_t*)0x7fff001fee79 = t513;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t514;
    *(uint8_t*)0x7fff001fee26 = t515;
    *(uint8_t*)0x7fff001fee25 = t516;
    *(uint8_t*)0x7fff001fee24 = t517;
    *(uint8_t*)0x7fff001fee23 = t518;
    *(uint8_t*)0x7fff001fee22 = t519;
    *(uint8_t*)0x7fff001fee21 = t520;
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
    *(uint8_t*)0x7fff001feebf = t521;
    *(uint8_t*)0x7fff001feebe = t522;
    *(uint8_t*)0x7fff001feebd = t523;
    *(uint8_t*)0x7fff001feebc = t524;
    *(uint8_t*)0x7fff001feebb = t525;
    *(uint8_t*)0x7fff001feeba = t526;
    *(uint8_t*)0x7fff001feeb9 = t527;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t528;
    *(uint8_t*)0x7fff001feec6 = t529;
    *(uint8_t*)0x7fff001feec5 = t530;
    *(uint8_t*)0x7fff001feec4 = t531;
    *(uint8_t*)0x7fff001feec3 = t532;
    *(uint8_t*)0x7fff001feec2 = t533;
    *(uint8_t*)0x7fff001feec1 = t534;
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
    *(uint8_t*)0x7fff001feee7 = t535;
    *(uint8_t*)0x7fff001feee6 = t536;
    *(uint8_t*)0x7fff001feee5 = t537;
    *(uint8_t*)0x7fff001feee4 = t538;
    *(uint8_t*)0x7fff001feee3 = t539;
    *(uint8_t*)0x7fff001feee2 = t540;
    *(uint8_t*)0x7fff001feee1 = t541;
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
    *(uint8_t*)0x7fff001feeff = t542;
    *(uint8_t*)0x7fff001feefe = t543;
    *(uint8_t*)0x7fff001feefd = t544;
    *(uint8_t*)0x7fff001feefc = t545;
    *(uint8_t*)0x7fff001feefb = t546;
    *(uint8_t*)0x7fff001feefa = t547;
    *(uint8_t*)0x7fff001feef9 = t548;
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
    *(uint8_t*)0x7fff001fef0f = t549;
    *(uint8_t*)0x7fff001fef0e = t550;
    *(uint8_t*)0x7fff001fef0d = t551;
    *(uint8_t*)0x7fff001fef0c = t552;
    *(uint8_t*)0x7fff001fef0b = t553;
    *(uint8_t*)0x7fff001fef0a = t554;
    *(uint8_t*)0x7fff001fef09 = t555;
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
    *(uint8_t*)0x7fff001fef37 = t556;
    *(uint8_t*)0x7fff001fef36 = t557;
    *(uint8_t*)0x7fff001fef35 = t558;
    *(uint8_t*)0x7fff001fef34 = t559;
    *(uint8_t*)0x7fff001fef33 = t560;
    *(uint8_t*)0x7fff001fef32 = t561;
    *(uint8_t*)0x7fff001fef31 = t562;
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
    *(uint8_t*)0x7fff001fef67 = t563;
    *(uint8_t*)0x7fff001fef66 = t564;
    *(uint8_t*)0x7fff001fef65 = t565;
    *(uint8_t*)0x7fff001fef64 = t566;
    *(uint8_t*)0x7fff001fef63 = t567;
    *(uint8_t*)0x7fff001fef62 = t568;
    *(uint8_t*)0x7fff001fef61 = t569;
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
    *(uint8_t*)0x7fff001fef7f = t570;
    *(uint8_t*)0x7fff001fef7e = t571;
    *(uint8_t*)0x7fff001fef7d = t572;
    *(uint8_t*)0x7fff001fef7c = t573;
    *(uint8_t*)0x7fff001fef7b = t574;
    *(uint8_t*)0x7fff001fef7a = t575;
    *(uint8_t*)0x7fff001fef79 = t576;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t577;
    *(uint8_t*)0x7fff001fefbe = t578;
    *(uint8_t*)0x7fff001fefbd = t579;
    *(uint8_t*)0x7fff001fefbc = t580;
    *(uint8_t*)0x7fff001fefbb = t581;
    *(uint8_t*)0x7fff001fefba = t582;
    *(uint8_t*)0x7fff001fefb9 = t583;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1803c43b6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181134120: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18113412e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181134143: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806004c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t577;
    *(uint8_t*)0x7fff001fee36 = t578;
    *(uint8_t*)0x7fff001fee35 = t579;
    *(uint8_t*)0x7fff001fee34 = t580;
    *(uint8_t*)0x7fff001fee33 = t581;
    *(uint8_t*)0x7fff001fee32 = t582;
    *(uint8_t*)0x7fff001fee31 = t583;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806004db: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t584;
    *(uint8_t*)0x7fff001fed46 = t585;
    *(uint8_t*)0x7fff001fed45 = t586;
    *(uint8_t*)0x7fff001fed44 = t587;
    *(uint8_t*)0x7fff001fed43 = t588;
    *(uint8_t*)0x7fff001fed42 = t589;
    *(uint8_t*)0x7fff001fed41 = t590;
    *(uint64_t*)0x7fff001fed40 = v2807;

    // 0x180600503: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbb0082104c2b58ed;

    // 0x18060050a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2848;

    // 0x180600521: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbb0082104c2b58ee;

    // 0x180600532: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x180600536: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2882;

    // 0x18060053d: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x3878a5b;

    // 0x18060057d: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x5919565584393860;

    // 0x18060063f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3107;

    // 0x180600691: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe9e5c0207c470bd;

    // 0x18060069e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3344;

    // 0x18060074c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x180600753: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3562;

    // 0x18060079b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x897df2f880f53d2e;

    // 0x1806007d0: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3717;

    // 0x180600860: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3002;

    // 0x1806008ac: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806008eb: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4050;

    // 0x1806009b8: and ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t591;

    // 0x1806009bb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t592;
    *(uint8_t*)0x7fff001fee16 = t593;
    *(uint8_t*)0x7fff001fee15 = t594;
    *(uint8_t*)0x7fff001fee14 = t595;
    *(uint8_t*)0x7fff001fee13 = t596;
    *(uint8_t*)0x7fff001fee12 = t597;
    *(uint8_t*)0x7fff001fee11 = t598;
    *(uint64_t*)0x7fff001fee10 = v4301;

    // 0x1806009c3: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4319;

    // 0x1806009d1: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4336;

    // 0x1806009dc: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4354;

    // 0x1806009ec: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t599;
    *(uint8_t*)0x7fff001fed7e = t600;
    *(uint8_t*)0x7fff001fed7d = t601;
    *(uint8_t*)0x7fff001fed7c = t602;
    *(uint8_t*)0x7fff001fed7b = t603;
    *(uint8_t*)0x7fff001fed7a = t604;
    *(uint8_t*)0x7fff001fed79 = t605;
    *(uint64_t*)0x7fff001fed78 = v4378;

    // 0x180600a00: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t606;
    *(uint8_t*)0x7fff001fedfe = t607;
    *(uint8_t*)0x7fff001fedfd = t608;
    *(uint8_t*)0x7fff001fedfc = t609;
    *(uint8_t*)0x7fff001fedfb = t610;
    *(uint8_t*)0x7fff001fedfa = t611;
    *(uint8_t*)0x7fff001fedf9 = t612;
    *(uint64_t*)0x7fff001fedf8 = v4405;

    // 0x180600a2b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t613;
    *(uint8_t*)0x7fff001fed56 = t614;
    *(uint8_t*)0x7fff001fed55 = t615;
    *(uint8_t*)0x7fff001fed54 = t616;
    *(uint8_t*)0x7fff001fed53 = t617;
    *(uint8_t*)0x7fff001fed52 = t618;
    *(uint8_t*)0x7fff001fed51 = t619;
    *(uint64_t*)0x7fff001fed50 = v4441;

    // 0x180600a48: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4464;

    // 0x180600a52: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4483;

    // 0x180600a5e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t620;
    *(uint8_t*)0x7fff001fed8e = t621;
    *(uint8_t*)0x7fff001fed8d = t622;
    *(uint8_t*)0x7fff001fed8c = t623;
    *(uint8_t*)0x7fff001fed8b = t624;
    *(uint8_t*)0x7fff001fed8a = t625;
    *(uint8_t*)0x7fff001fed89 = t626;
    *(uint64_t*)0x7fff001fed88 = v4498;

    // 0x180600a6c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t627;
    *(uint8_t*)0x7fff001fed6e = t628;
    *(uint8_t*)0x7fff001fed6d = t629;
    *(uint8_t*)0x7fff001fed6c = t630;
    *(uint8_t*)0x7fff001fed6b = t631;
    *(uint8_t*)0x7fff001fed6a = t632;
    *(uint8_t*)0x7fff001fed69 = t633;
    *(uint64_t*)0x7fff001fed68 = v4511;

    // 0x180600a7a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t634;
    *(uint8_t*)0x7fff001fed66 = t635;
    *(uint8_t*)0x7fff001fed65 = t636;
    *(uint8_t*)0x7fff001fed64 = t637;
    *(uint8_t*)0x7fff001fed63 = t638;
    *(uint8_t*)0x7fff001fed62 = t639;
    *(uint8_t*)0x7fff001fed61 = t640;
    *(uint64_t*)0x7fff001fed60 = v4524;

    // 0x180600a88: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4537;

    // 0x180600a9d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4552;

    // 0x180600ae1: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4567;

    // 0x180600b9a: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v4845;

    // 0x180600beb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t641;
    *(uint8_t*)0x7fff001fed86 = t642;
    *(uint8_t*)0x7fff001fed85 = t643;
    *(uint8_t*)0x7fff001fed84 = t644;
    *(uint8_t*)0x7fff001fed83 = t645;
    *(uint8_t*)0x7fff001fed82 = t646;
    *(uint8_t*)0x7fff001fed81 = t647;
    *(uint64_t*)0x7fff001fed80 = v4954;

    // 0x180600c35: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t648;
    *(uint8_t*)0x7fff001fed76 = t649;
    *(uint8_t*)0x7fff001fed75 = t650;
    *(uint8_t*)0x7fff001fed74 = t651;
    *(uint8_t*)0x7fff001fed73 = t652;
    *(uint8_t*)0x7fff001fed72 = t653;
    *(uint8_t*)0x7fff001fed71 = t654;
    *(uint64_t*)0x7fff001fed70 = v5066;

    // 0x180600c40: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t648;
    *(uint8_t*)0x7fff001fee46 = t649;
    *(uint8_t*)0x7fff001fee45 = t650;
    *(uint8_t*)0x7fff001fee44 = t651;
    *(uint8_t*)0x7fff001fee43 = t652;
    *(uint8_t*)0x7fff001fee42 = t653;
    *(uint8_t*)0x7fff001fee41 = t654;
    *(uint64_t*)0x7fff001fee40 = v5066;

    // 0x180600c56: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t655;
    *(uint8_t*)0x7fff001feda6 = t656;
    *(uint8_t*)0x7fff001feda5 = t657;
    *(uint8_t*)0x7fff001feda4 = t658;
    *(uint8_t*)0x7fff001feda3 = t659;
    *(uint8_t*)0x7fff001feda2 = t660;
    *(uint8_t*)0x7fff001feda1 = t661;
    *(uint64_t*)0x7fff001feda0 = v5119;

    // 0x180600c6e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t662;
    *(uint8_t*)0x7fff001fedfe = t663;
    *(uint8_t*)0x7fff001fedfd = t664;
    *(uint8_t*)0x7fff001fedfc = t665;
    *(uint8_t*)0x7fff001fedfb = t666;
    *(uint8_t*)0x7fff001fedfa = t667;
    *(uint8_t*)0x7fff001fedf9 = t668;
    *(uint64_t*)0x7fff001fedf8 = v5151;

    // 0x180600c79: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t669;
    *(uint8_t*)0x7fff001fee4e = t670;
    *(uint8_t*)0x7fff001fee4d = t671;
    *(uint8_t*)0x7fff001fee4c = t672;
    *(uint8_t*)0x7fff001fee4b = t673;
    *(uint8_t*)0x7fff001fee4a = t674;
    *(uint8_t*)0x7fff001fee49 = t675;
    *(uint64_t*)0x7fff001fee48 = v5173;

    // 0x180600c7d: mov eax, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x180600c9c: cmp rax, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x180600ca3: cmp rax, rdx
    *(bytes<0>*)<sym> = t678;

    // 0x180600ca6: sbb esi, 0
    *(bytes<0>*)<sym> = t679;

    // 0x180600cdc: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5315;

    // 0x180600ce4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5330;

    // 0x180600d20: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5379;

    // 0x180600d8f: mov qword ptr [r9 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t680;
    *(uint8_t*)0x7fff001fee7e = t681;
    *(uint8_t*)0x7fff001fee7d = t682;
    *(uint8_t*)0x7fff001fee7c = t683;
    *(uint8_t*)0x7fff001fee7b = t684;
    *(uint8_t*)0x7fff001fee7a = t685;
    *(uint8_t*)0x7fff001fee79 = t686;
    *(uint64_t*)0x7fff001fee78 = v5529;

    // 0x180600db5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5575;

    // 0x180600e39: mov qword ptr [rax + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t687;
    *(uint8_t*)0x7fff001feebe = t688;
    *(uint8_t*)0x7fff001feebd = t689;
    *(uint8_t*)0x7fff001feebc = t690;
    *(uint8_t*)0x7fff001feebb = t691;
    *(uint8_t*)0x7fff001feeba = t692;
    *(uint8_t*)0x7fff001feeb9 = t693;
    *(uint64_t*)0x7fff001feeb8 = v5777;

    // 0x180600eed: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t694;
    *(uint8_t*)0x7fff001feec6 = t695;
    *(uint8_t*)0x7fff001feec5 = t696;
    *(uint8_t*)0x7fff001feec4 = t697;
    *(uint8_t*)0x7fff001feec3 = t698;
    *(uint8_t*)0x7fff001feec2 = t699;
    *(uint8_t*)0x7fff001feec1 = t700;
    *(uint64_t*)0x7fff001feec0 = v5997;

    // 0x180600f0d: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t701;
    *(uint8_t*)0x7fff001fef0e = t702;
    *(uint8_t*)0x7fff001fef0d = t703;
    *(uint8_t*)0x7fff001fef0c = t704;
    *(uint8_t*)0x7fff001fef0b = t705;
    *(uint8_t*)0x7fff001fef0a = t706;
    *(uint8_t*)0x7fff001fef09 = t707;
    *(uint64_t*)0x7fff001fef08 = v6034;

    // 0x180601013: mov qword ptr [r10 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t708;
    *(uint8_t*)0x7fff001fef3e = t709;
    *(uint8_t*)0x7fff001fef3d = t710;
    *(uint8_t*)0x7fff001fef3c = t711;
    *(uint8_t*)0x7fff001fef3b = t712;
    *(uint8_t*)0x7fff001fef3a = t713;
    *(uint8_t*)0x7fff001fef39 = t714;
    *(uint64_t*)0x7fff001fef38 = v6318;

    // 0x18060101a: mov qword ptr [r10 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t715;
    *(uint8_t*)0x7fff001fef66 = t716;
    *(uint8_t*)0x7fff001fef65 = t717;
    *(uint8_t*)0x7fff001fef64 = t718;
    *(uint8_t*)0x7fff001fef63 = t719;
    *(uint8_t*)0x7fff001fef62 = t720;
    *(uint8_t*)0x7fff001fef61 = t721;
    *(uint64_t*)0x7fff001fef60 = v5647;

    // 0x180601028: mov qword ptr [r10 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t722;
    *(uint8_t*)0x7fff001fef7e = t723;
    *(uint8_t*)0x7fff001fef7d = t724;
    *(uint8_t*)0x7fff001fef7c = t725;
    *(uint8_t*)0x7fff001fef7b = t726;
    *(uint8_t*)0x7fff001fef7a = t727;
    *(uint8_t*)0x7fff001fef79 = t728;
    *(uint64_t*)0x7fff001fef78 = v6350;

    // 0x180601033: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6363;

    // 0x18060107d: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t729;
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint8_t*)0x7fff001fefdc = t732;
    *(uint8_t*)0x7fff001fefdb = t733;
    *(uint8_t*)0x7fff001fefda = t734;
    *(uint8_t*)0x7fff001fefd9 = t735;
    *(uint64_t*)0x7fff001fefd8 = v6452;

    // 0x1806010b6: mov qword ptr [r10 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t736;
    *(uint8_t*)0x7fff001fefe6 = t737;
    *(uint8_t*)0x7fff001fefe5 = t738;
    *(uint8_t*)0x7fff001fefe4 = t739;
    *(uint8_t*)0x7fff001fefe3 = t740;
    *(uint8_t*)0x7fff001fefe2 = t741;
    *(uint8_t*)0x7fff001fefe1 = t742;
    *(uint64_t*)0x7fff001fefe0 = v6515;

    // 0x1812b3308: push rbp
    *(uint8_t*)0x7fff001fee37 = t743;
    *(uint8_t*)0x7fff001fee36 = t744;
    *(uint8_t*)0x7fff001fee35 = t745;
    *(uint8_t*)0x7fff001fee34 = t746;
    *(uint8_t*)0x7fff001fee33 = t747;
    *(uint8_t*)0x7fff001fee32 = t748;
    *(uint8_t*)0x7fff001fee31 = t749;
    *(uint64_t*)0x7fff001fee30 = v6654;

    // 0x1812b3338: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t750;
    *(uint8_t*)0x7fff001fed7e = t751;
    *(uint8_t*)0x7fff001fed7d = t752;
    *(uint8_t*)0x7fff001fed7c = t753;
    *(uint8_t*)0x7fff001fed7b = t754;
    *(uint8_t*)0x7fff001fed7a = t755;
    *(uint8_t*)0x7fff001fed79 = t756;
    *(uint64_t*)0x7fff001fed78 = v6683;

    // 0x1812b334b: cmp r13, rax
    *(bytes<0>*)<sym> = t757;

    // 0x1812b3351: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6727;

    // 0x1812b3362: cmp r13, rax
    *(bytes<0>*)<sym> = t758;

    // 0x1812b3452: cmp r9, rcx
    *(bytes<0>*)<sym> = t759;

    // 0x1812b3465: and ecx, eax
    *(bytes<0>*)<sym> = t760;

    // 0x1812b346a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t761;
    *(uint8_t*)0x7fff001fee16 = t762;
    *(uint8_t*)0x7fff001fee15 = t763;
    *(uint8_t*)0x7fff001fee14 = t764;
    *(uint8_t*)0x7fff001fee13 = t765;
    *(uint8_t*)0x7fff001fee12 = t766;
    *(uint8_t*)0x7fff001fee11 = t767;
    *(uint64_t*)0x7fff001fee10 = v7039;

    // 0x1812b34b1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t768;
    *(uint8_t*)0x7fff001fed4e = t769;
    *(uint8_t*)0x7fff001fed4d = t770;
    *(uint8_t*)0x7fff001fed4c = t771;
    *(uint8_t*)0x7fff001fed4b = t772;
    *(uint8_t*)0x7fff001fed4a = t773;
    *(uint8_t*)0x7fff001fed49 = t774;
    *(uint64_t*)0x7fff001fed48 = v7124;

    // 0x1812b34bc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t775;
    *(uint8_t*)0x7fff001fedbe = t776;
    *(uint8_t*)0x7fff001fedbd = t777;
    *(uint8_t*)0x7fff001fedbc = t778;
    *(uint8_t*)0x7fff001fedbb = t779;
    *(uint8_t*)0x7fff001fedba = t780;
    *(uint8_t*)0x7fff001fedb9 = t781;
    *(uint64_t*)0x7fff001fedb8 = v7143;

    // 0x1812b34c5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t782;
    *(uint8_t*)0x7fff001fee0e = t783;
    *(uint8_t*)0x7fff001fee0d = t784;
    *(uint8_t*)0x7fff001fee0c = t785;
    *(uint8_t*)0x7fff001fee0b = t786;
    *(uint8_t*)0x7fff001fee0a = t787;
    *(uint8_t*)0x7fff001fee09 = t788;
    *(uint64_t*)0x7fff001fee08 = v7156;

    // 0x1812b34ce: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t789;
    *(uint8_t*)0x7fff001fee1e = t790;
    *(uint8_t*)0x7fff001fee1d = t791;
    *(uint8_t*)0x7fff001fee1c = t792;
    *(uint8_t*)0x7fff001fee1b = t793;
    *(uint8_t*)0x7fff001fee1a = t794;
    *(uint8_t*)0x7fff001fee19 = t795;
    *(uint64_t*)0x7fff001fee18 = v7169;

    // 0x1812b34d7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t796;
    *(uint8_t*)0x7fff001fed8e = t797;
    *(uint8_t*)0x7fff001fed8d = t798;
    *(uint8_t*)0x7fff001fed8c = t799;
    *(uint8_t*)0x7fff001fed8b = t800;
    *(uint8_t*)0x7fff001fed8a = t801;
    *(uint8_t*)0x7fff001fed89 = t802;
    *(uint64_t*)0x7fff001fed88 = v7182;

    // 0x1812b34e6: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t803;
    *(uint8_t*)0x7fff001fed76 = t804;
    *(uint8_t*)0x7fff001fed75 = t805;
    *(uint8_t*)0x7fff001fed74 = t806;
    *(uint8_t*)0x7fff001fed73 = t807;
    *(uint8_t*)0x7fff001fed72 = t808;
    *(uint8_t*)0x7fff001fed71 = t809;
    *(uint64_t*)0x7fff001fed70 = v7195;

    // 0x1812b34fd: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t810;
    *(uint8_t*)0x7fff001fed5e = t811;
    *(uint8_t*)0x7fff001fed5d = t812;
    *(uint8_t*)0x7fff001fed5c = t813;
    *(uint8_t*)0x7fff001fed5b = t814;
    *(uint8_t*)0x7fff001fed5a = t815;
    *(uint8_t*)0x7fff001fed59 = t816;
    *(uint64_t*)0x7fff001fed58 = v7210;

    // 0x1812b350c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t817;
    *(uint8_t*)0x7fff001fed56 = t818;
    *(uint8_t*)0x7fff001fed55 = t819;
    *(uint8_t*)0x7fff001fed54 = t820;
    *(uint8_t*)0x7fff001fed53 = t821;
    *(uint8_t*)0x7fff001fed52 = t822;
    *(uint8_t*)0x7fff001fed51 = t823;
    *(uint64_t*)0x7fff001fed50 = v7223;

    // 0x1812b3523: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7238;

    // 0x1812b352b: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t824;
    *(uint8_t*)0x7fff001fed66 = t825;
    *(uint8_t*)0x7fff001fed65 = t826;
    *(uint8_t*)0x7fff001fed64 = t827;
    *(uint8_t*)0x7fff001fed63 = t828;
    *(uint8_t*)0x7fff001fed62 = t829;
    *(uint8_t*)0x7fff001fed61 = t830;
    *(uint64_t*)0x7fff001fed60 = v7251;

    // 0x1812b353c: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001fed47 = t831;
    *(uint8_t*)0x7fff001fed46 = t832;
    *(uint8_t*)0x7fff001fed45 = t833;
    *(uint8_t*)0x7fff001fed44 = t834;
    *(uint8_t*)0x7fff001fed43 = t835;
    *(uint8_t*)0x7fff001fed42 = t836;
    *(uint8_t*)0x7fff001fed41 = t837;
    *(uint64_t*)0x7fff001fed40 = v7208;

    // 0x1812b3549: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t838;
    *(uint8_t*)0x7fff001fed6e = t839;
    *(uint8_t*)0x7fff001fed6d = t840;
    *(uint8_t*)0x7fff001fed6c = t841;
    *(uint8_t*)0x7fff001fed6b = t842;
    *(uint8_t*)0x7fff001fed6a = t843;
    *(uint8_t*)0x7fff001fed69 = t844;
    *(uint64_t*)0x7fff001fed68 = v7236;

    // 0x1812b355d: cmp r13, r8
    *(bytes<0>*)<sym> = t845;

    // 0x1812b356f: mov ecx, r13d
    *(bytes<0>*)<sym> = t846;

    // 0x1812b3572: xor ecx, 0x1d1ead8f
    *(bytes<0>*)<sym> = t847;

    // 0x1812b3578: add ecx, 0x606004e
    *(bytes<0>*)<sym> = t848;

    // 0x1812b357e: mov dword ptr [r8 + r9], ecx
    *(uint8_t*)0x3 = t849;
    *(uint8_t*)0x2 = t850;
    *(uint8_t*)0x1 = t851;
    *(uint8_t*)0x0 = t852;
    *(uint32_t*)0x0 = v7343;

    // 0x1812b359c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t853;
    *(uint8_t*)0x7fff001fedce = t854;
    *(uint8_t*)0x7fff001fedcd = t855;
    *(uint8_t*)0x7fff001fedcc = t856;
    *(uint8_t*)0x7fff001fedcb = t857;
    *(uint8_t*)0x7fff001fedca = t858;
    *(uint8_t*)0x7fff001fedc9 = t859;
    *(uint64_t*)0x7fff001fedc8 = v7370;

    // 0x1812b35c7: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v7032;

    // 0x1812b3659: cmp r13, rdx
    *(bytes<0>*)<sym> = t860;

    // 0x1812b3660: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7627;

    // 0x1812b366e: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff037 = t861;
    *(uint8_t*)0x7fff001ff036 = t862;
    *(uint8_t*)0x7fff001ff035 = t863;
    *(uint8_t*)0x7fff001ff034 = t864;
    *(uint8_t*)0x7fff001ff033 = t865;
    *(uint8_t*)0x7fff001ff032 = t866;
    *(uint8_t*)0x7fff001ff031 = t867;
    *(uint64_t*)0x7fff001ff030 = v7602;

    // 0x1812b36a1: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t868;
    *(uint8_t*)0x7fff001fed86 = t869;
    *(uint8_t*)0x7fff001fed85 = t870;
    *(uint8_t*)0x7fff001fed84 = t871;
    *(uint8_t*)0x7fff001fed83 = t872;
    *(uint8_t*)0x7fff001fed82 = t873;
    *(uint8_t*)0x7fff001fed81 = t874;
    *(uint64_t*)0x7fff001fed80 = v7702;

    // 0x1812b37b7: mov ebx, r15d
    *(bytes<0>*)<sym> = t875;

    // 0x1812b37ca: movzx r11d, bl
    *(bytes<0>*)<sym> = t876;
    *(bytes<0>*)<sym> = t877;

    // 0x1812b37ce: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t878;
    *(uint8_t*)0x7fff001fedf6 = t879;
    *(uint8_t*)0x7fff001fedf5 = t880;
    *(uint8_t*)0x7fff001fedf4 = t881;
    *(uint8_t*)0x7fff001fedf3 = t882;
    *(uint8_t*)0x7fff001fedf2 = t883;
    *(uint8_t*)0x7fff001fedf1 = t884;
    *(uint64_t*)0x7fff001fedf0 = v8043;

    // 0x1812b37d9: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v6644;

    // 0x1812b37ec: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t885;
    *(uint8_t*)0x7fff001fee2e = t885;

    // 0x1812b37f0: and eax, r15d
    *(bytes<0>*)<sym> = t886;

    // 0x1812b37f6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t887;
    *(uint8_t*)0x7fff001fedfe = t888;
    *(uint8_t*)0x7fff001fedfd = t889;
    *(uint8_t*)0x7fff001fedfc = t890;
    *(uint8_t*)0x7fff001fedfb = t891;
    *(uint8_t*)0x7fff001fedfa = t892;
    *(uint8_t*)0x7fff001fedf9 = t893;
    *(uint64_t*)0x7fff001fedf8 = v8089;

    // 0x1812b38ea: mov edx, r13d
    *(bytes<0>*)<sym> = t846;

    // 0x1812b38fd: movzx edx, dl
    *(bytes<0>*)<sym> = t894;
    *(bytes<0>*)<sym> = t895;

    // 0x1812b3900: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t896;
    *(uint8_t*)0x7fff001fedde = t897;
    *(uint8_t*)0x7fff001feddd = t898;
    *(uint8_t*)0x7fff001feddc = t899;
    *(uint8_t*)0x7fff001feddb = t900;
    *(uint8_t*)0x7fff001fedda = t901;
    *(uint8_t*)0x7fff001fedd9 = t902;
    *(uint64_t*)0x7fff001fedd8 = v8414;

    // 0x1812b391b: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8207;

    // 0x1812b3951: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x749489f0c82a1817;

    // 0x1812b3964: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8532;

    // 0x1812b3a59: mov edx, r12d
    *(bytes<0>*)<sym> = t903;

    // 0x1812b3a5f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t904;
    *(uint8_t*)0x7fff001fee2f = t904;

    // 0x1812b3a62: mov ebx, r12d
    *(bytes<0>*)<sym> = t903;

    // 0x1812b3a65: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t905;
    *(uint8_t*)0x7fff001fedae = t906;
    *(uint8_t*)0x7fff001fedad = t907;
    *(uint8_t*)0x7fff001fedac = t908;
    *(uint8_t*)0x7fff001fedab = t909;
    *(uint8_t*)0x7fff001fedaa = t910;
    *(uint8_t*)0x7fff001feda9 = t911;
    *(uint64_t*)0x7fff001feda8 = v6685;

    // 0x1812b3a87: movzx r8d, bl
    *(bytes<0>*)<sym> = t912;
    *(bytes<0>*)<sym> = t913;

    // 0x1812b3a8b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t914;
    *(uint8_t*)0x7fff001fede6 = t915;
    *(uint8_t*)0x7fff001fede5 = t916;
    *(uint8_t*)0x7fff001fede4 = t917;
    *(uint8_t*)0x7fff001fede3 = t918;
    *(uint8_t*)0x7fff001fede2 = t919;
    *(uint8_t*)0x7fff001fede1 = t920;
    *(uint64_t*)0x7fff001fede0 = v8888;

    // 0x1812b3ad8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x343cf2bffb07ed49;

    // 0x1812b3b42: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9038;

    // 0x1812b3b4c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t921;
    *(uint8_t*)0x7fff001fee26 = t922;
    *(uint8_t*)0x7fff001fee25 = t923;
    *(uint8_t*)0x7fff001fee24 = t924;
    *(uint8_t*)0x7fff001fee23 = t925;
    *(uint8_t*)0x7fff001fee22 = t926;
    *(uint8_t*)0x7fff001fee21 = t927;
    *(uint64_t*)0x7fff001fee20 = v9146;

    // 0x1812b3be5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t928;
    *(uint8_t*)0x7fff001fee1e = t929;
    *(uint8_t*)0x7fff001fee1d = t930;
    *(uint8_t*)0x7fff001fee1c = t931;
    *(uint8_t*)0x7fff001fee1b = t900;
    *(uint8_t*)0x7fff001fee1a = t901;
    *(uint8_t*)0x7fff001fee19 = t902;
    *(uint64_t*)0x7fff001fee18 = v9354;

    // 0x1812b3c04: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t932;
    *(uint8_t*)0x7fff001fedb6 = t933;
    *(uint8_t*)0x7fff001fedb5 = t934;
    *(uint8_t*)0x7fff001fedb4 = t935;
    *(uint8_t*)0x7fff001fedb3 = t918;
    *(uint8_t*)0x7fff001fedb2 = t919;
    *(uint8_t*)0x7fff001fedb1 = t920;
    *(uint64_t*)0x7fff001fedb0 = v9402;

    // 0x1812b3c18: mov ecx, r8d
    *(bytes<0>*)<sym> = t936;

    // 0x1812b3c1b: and ecx, eax
    *(bytes<0>*)<sym> = t937;

    // 0x1812b3c1d: add ecx, ecx
    *(bytes<0>*)<sym> = t938;

    // 0x1812b3c1f: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t939;

    // 0x1812b3c28: and esi, ebx
    *(bytes<0>*)<sym> = t940;

    // 0x1812b3c2a: neg ecx
    *(bytes<0>*)<sym> = t941;

    // 0x1812b3c2c: lea r9d, [r8 + rcx]
    *(bytes<0>*)<sym> = t942;

    // 0x1812b3c30: add r9d, 0x2fc5d5
    *(bytes<0>*)<sym> = t943;

    // 0x1812b3c37: and r9d, ebx
    *(bytes<0>*)<sym> = t944;

    // 0x1812b3c48: and edi, 0x4ddf56
    *(bytes<0>*)<sym> = t945;

    // 0x1812b3c51: cmp esi, eax
    *(bytes<0>*)<sym> = t946;

    // 0x1812b3c5a: cmp r9d, esi
    *(bytes<0>*)<sym> = t947;

    // 0x1812b3c61: add r14d, r15d
    *(bytes<0>*)<sym> = t948;

    // 0x1812b3c6a: lea esi, [r14 + r13]
    *(bytes<0>*)<sym> = t949;

    // 0x1812b3c70: and ecx, ebx
    *(bytes<0>*)<sym> = t950;

    // 0x1812b3c72: sub esi, edi
    *(bytes<0>*)<sym> = t951;

    // 0x1812b3c74: sub esi, r10d
    *(bytes<0>*)<sym> = t952;

    // 0x1812b3c79: and edx, ebx
    *(bytes<0>*)<sym> = t953;

    // 0x1812b3c8d: and r8d, 0x15fd
    *(bytes<0>*)<sym> = t954;

    // 0x1812b3c96: cmp ecx, r13d
    *(bytes<0>*)<sym> = t955;

    // 0x1812b3c9e: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t956;

    // 0x1812b3ca8: and ebx, r15d
    *(bytes<0>*)<sym> = t957;

    // 0x1812b3cab: or ebx, eax
    *(bytes<0>*)<sym> = t958;

    // 0x1812b3caf: cmp edx, ecx
    *(bytes<0>*)<sym> = t959;

    // 0x1812b3cbc: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t960;
    *(uint8_t*)0x7fff001fee46 = t961;
    *(uint8_t*)0x7fff001fee45 = t962;
    *(uint8_t*)0x7fff001fee44 = t963;
    *(uint8_t*)0x7fff001fee43 = t964;
    *(uint8_t*)0x7fff001fee42 = t965;
    *(uint8_t*)0x7fff001fee41 = t966;
    *(uint64_t*)0x7fff001fee40 = v9714;

    // 0x1812b3cbf: mov qword ptr [r14 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t967;
    *(uint8_t*)0x7fff001fee7e = t968;
    *(uint8_t*)0x7fff001fee7d = t969;
    *(uint8_t*)0x7fff001fee7c = t970;
    *(uint8_t*)0x7fff001fee7b = t971;
    *(uint8_t*)0x7fff001fee7a = t972;
    *(uint8_t*)0x7fff001fee79 = t973;
    *(uint64_t*)0x7fff001fee78 = v9424;

    // 0x1812b3cc8: or edi, r10d
    *(bytes<0>*)<sym> = t974;

    // 0x1812b3cce: and ecx, r10d
    *(bytes<0>*)<sym> = t975;

    // 0x1812b3cd1: or ecx, eax
    *(bytes<0>*)<sym> = t976;

    // 0x1812b3cd3: add ecx, r8d
    *(bytes<0>*)<sym> = t977;

    // 0x1812b3cd6: add ebx, r9d
    *(bytes<0>*)<sym> = t978;

    // 0x1812b3cd9: sub ebx, ecx
    *(bytes<0>*)<sym> = t979;

    // 0x1812b3ce8: add ebx, 0xafe
    *(bytes<0>*)<sym> = t980;

    // 0x1812b3d88: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t981;
    *(uint8_t*)0x7fff001feebe = t982;
    *(uint8_t*)0x7fff001feebd = t983;
    *(uint8_t*)0x7fff001feebc = t984;
    *(uint8_t*)0x7fff001feebb = t985;
    *(uint8_t*)0x7fff001feeba = t986;
    *(uint8_t*)0x7fff001feeb9 = t987;
    *(uint64_t*)0x7fff001feeb8 = v10011;

    // 0x1812b3e16: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t988;
    *(uint8_t*)0x7fff001feec6 = t989;
    *(uint8_t*)0x7fff001feec5 = t990;
    *(uint8_t*)0x7fff001feec4 = t991;
    *(uint8_t*)0x7fff001feec3 = t992;
    *(uint8_t*)0x7fff001feec2 = t993;
    *(uint8_t*)0x7fff001feec1 = t994;
    *(uint64_t*)0x7fff001feec0 = v10217;

    // 0x1812b3e8a: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t995;
    *(uint8_t*)0x7fff001fef0e = t996;
    *(uint8_t*)0x7fff001fef0d = t997;
    *(uint8_t*)0x7fff001fef0c = t998;
    *(uint8_t*)0x7fff001fef0b = t999;
    *(uint8_t*)0x7fff001fef0a = t1000;
    *(uint8_t*)0x7fff001fef09 = t1001;
    *(uint64_t*)0x7fff001fef08 = v10380;

    // 0x1812b3e91: movzx eax, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t904;
    *(bytes<0>*)<sym> = t1002;

    // 0x1812b3ea8: mov eax, r8d
    *(bytes<0>*)<sym> = t1003;

    // 0x1812b3eab: and ecx, 1
    *(bytes<0>*)<sym> = t1004;

    // 0x1812b3ec4: movzx eax, al
    *(bytes<0>*)<sym> = t1005;
    *(bytes<0>*)<sym> = t1006;

    // 0x1812b3ef4: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t1007;
    *(uint8_t*)0x7fff001fef3e = t1008;
    *(uint8_t*)0x7fff001fef3d = t1009;
    *(uint8_t*)0x7fff001fef3c = t1010;
    *(uint8_t*)0x7fff001fef3b = t1011;
    *(uint8_t*)0x7fff001fef3a = t1012;
    *(uint8_t*)0x7fff001fef39 = t1013;
    *(uint64_t*)0x7fff001fef38 = v10516;

    // 0x1812b3f1f: mov qword ptr [r14 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t1014;
    *(uint8_t*)0x7fff001fef7e = t1015;
    *(uint8_t*)0x7fff001fef7d = t1016;
    *(uint8_t*)0x7fff001fef7c = t1017;
    *(uint8_t*)0x7fff001fef7b = t1018;
    *(uint8_t*)0x7fff001fef7a = t1019;
    *(uint8_t*)0x7fff001fef79 = t1020;
    *(uint64_t*)0x7fff001fef78 = v10562;

    // 0x1812b3f59: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1021;
    *(uint8_t*)0x7fff001fefde = t1022;
    *(uint8_t*)0x7fff001fefdd = t1023;
    *(uint8_t*)0x7fff001fefdc = t1024;
    *(uint8_t*)0x7fff001fefdb = t1025;
    *(uint8_t*)0x7fff001fefda = t1026;
    *(uint8_t*)0x7fff001fefd9 = t1027;
    *(uint64_t*)0x7fff001fefd8 = v10619;

    // 0x18039c311: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x18039c316;

    // 0x18039c31e: call qword ptr [rip - 0x6b50c]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = 0x18039c324;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x50 = 0xe0;
```
