# Devirtualized pseudocode — chain bdll_1803d96c6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d96c6` |
| seed | `0x3572d97c33a003b7` |
| insns_emulated | `4000` |
| expected_insns | `3130` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18151713b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3570 |
| raw mem_writes | 3197 |
| stmts after lifting | 6767 |
| constant-only writes before fold | 4234 |
| constant-only writes after fold  | 4234 |
| byte-stores coalesced | 335 |
| stmts killed by DCE | 3295 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x3ae6648cf13196f9
   rcx = 0x2f6215fd106804ef
   rdx = 0x7fff001ff1c8
   r12 = 0x1
   r13 = 0x10f94d0d93bbb2e8
   rsp = 0x7fff001fec08
   rip = 0x181517142
```

## CSE common sub-expressions

```
    t1 = (v4374 - v4376)
    t2 = (v4388 + v4378)
    t3 = (v4414 + v4395)
    t4 = (v4426 + v4378)
    t5 = (v4441 + v4433)
    t6 = (v4453 + v4378)
    t7 = (v4468 + v4460)
    t8 = (v4480 + v4378)
    t9 = (v4495 + v4487)
   t10 = (v4633 - v4585)
   t11 = (v4635 + v4645)
   t12 = (v4682 + v4674)
   t13 = (v5156 & v5152)
   t14 = (v5158 + v5158)
   t15 = (v5152 + v5154)
   t16 = (v5173 - v5165)
   t17 = (v5218 & v5216)
   t18 = (v5181 & v5216)
   t19 = (v5234 >> 0x27)
   t20 = (v5243 >> 0x26)
   t21 = zext<?>(v5252)
   t22 = (v5183 & v5216)
   t23 = concat(0x0, (((~(v5276) & ~(v5280)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v5284)
   t25 = zext<?>(v5302)
   t26 = zext<?>(v5311)
   t27 = zext<?>(v5320)
   t28 = (v5321 << 0x27)
   t29 = (v5329 | v5260)
   t30 = (v5434 + v4378)
   t31 = (v5449 + v5441)
   t32 = (v5781 ^ v5777)
   t33 = (v5783 * v5777)
   t34 = (v5794 >> 0x3c)
   t35 = (v5803 >> 0x20)
   t36 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
   t37 = (v5812 ^ v5790)
   t38 = (v5848 * v5777)
   t39 = (v5861 ^ v5859)
   t40 = (v5863 * v5859)
   t41 = (v5874 >> 0x3c)
   t42 = (v5883 >> 0x20)
   t43 = (v5885 >> (zext<64>(extract<7:0>(v5876)) & 0x3f))
   t44 = (v5892 ^ v5870)
   t45 = (v5899 * v5859)
   t46 = (v5906 ^ v5855)
   t47 = (v5919 ^ v5917)
   t48 = (v5921 * v5917)
   t49 = (v5932 >> 0x3c)
   t50 = (v5941 >> 0x20)
   t51 = (v5943 >> (zext<64>(extract<7:0>(v5934)) & 0x3f))
   t52 = (v5957 ^ v5910)
   t53 = (v5950 ^ v5928)
   t54 = (v5966 * v5917)
   t55 = (v5973 ^ v5855)
   t56 = (v5984 ^ v5977)
   t57 = (v5986 | v5959)
   t58 = (v6002 ^ v6000)
   t59 = (v6006 * v6000)
   t60 = (v6017 >> 0x3c)
   t61 = (v6026 >> 0x20)
   t62 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
   t63 = (v6035 ^ v6013)
   t64 = (v6042 * v6000)
   t65 = (v6049 ^ v5855)
   t66 = (v6060 ^ v6053)
   t67 = (v6062 | v5993)
   t68 = concat(0x0, ((v6196 == 1) ? 0x1 : 0x0))
   t69 = (v6206 ^ v6204)
   t70 = (v6208 * v6204)
   t71 = (v6219 >> 0x3c)
   t72 = (v6228 >> 0x20)
   t73 = (v6230 >> (zext<64>(extract<7:0>(v6221)) & 0x3f))
   t74 = (v6237 ^ v6215)
   t75 = (v6262 * v6204)
   t76 = (v6269 ^ v5855)
   t77 = (v6512 + v6280)
   t78 = (v7362 - v7364)
   t79 = (v7435 + v7364)
   t80 = zext<?>(v7560)
   t81 = (v7612 - v7604)
   t82 = (v7509 - v7626)
   t83 = (v7646 ^ v7644)
   t84 = (v7648 * v7644)
   t85 = (v7659 >> 0x3c)
   t86 = (v7668 >> 0x20)
   t87 = (v7670 >> (zext<64>(extract<7:0>(v7661)) & 0x3f))
   t88 = (v7677 ^ v7655)
   t89 = (v7693 ^ v7691)
   t90 = (v7695 * v7691)
   t91 = (v7706 >> 0x3c)
   t92 = (v7715 >> 0x20)
   t93 = (v7717 >> (zext<64>(extract<7:0>(v7708)) & 0x3f))
   t94 = (v7684 * v7644)
   t95 = (v7724 ^ v7702)
   t96 = (v7735 * v7691)
   t97 = (v7742 ^ v7731)
   t98 = (v7755 ^ v7753)
   t99 = (v7757 * v7753)
  t100 = (v7768 >> 0x3c)
  t101 = (v7777 >> 0x20)
  t102 = (v7779 >> (zext<64>(extract<7:0>(v7770)) & 0x3f))
  t103 = (v7793 ^ v7746)
  t104 = (v7786 ^ v7764)
  t105 = (v7802 * v7753)
  t106 = (v7809 ^ v7731)
  t107 = (v7820 ^ v7813)
  t108 = (v7822 | v7795)
  t109 = (v7838 ^ v7836)
  t110 = (v7840 * v7836)
  t111 = (v7851 >> 0x3c)
  t112 = (v7860 >> 0x20)
  t113 = (v7862 >> (zext<64>(extract<7:0>(v7853)) & 0x3f))
  t114 = (v7869 ^ v7847)
  t115 = (v7876 * v7836)
  t116 = (v7883 ^ v7731)
  t117 = (v7894 ^ v7887)
  t118 = zext<?>(v7920)
  t119 = zext<?>(v7929)
  t120 = (v7896 | v7829)
  t121 = concat(0x0, ((v7950 == 0) ? 0x1 : 0x0))
  t122 = zext<?>(v7956)
  t123 = zext<?>(v7967)
  t124 = zext<?>(v7977)
  t125 = zext<?>(v7986)
  t126 = zext<?>(v7996)
  t127 = concat(0x0, ((v8016 == 0) ? 0x1 : 0x0))
  t128 = zext<?>(v8020)
  t129 = concat(extract<63:16>(v8037), (extract<15:0>(v8020) - zext<?>(v8031)))
  t130 = zext<?>(v8047)
  t131 = concat(extract<63:16>(v8021), -(extract<15:0>(v8020)))
  t132 = concat(extract<63:8>(v7987), ((v8062 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v7887), ((v8062 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((v8016 == 0) ? 0x1 : 0x0) & ((v8062 == 1) ? 0x1 : 0x0)))
  t135 = concat(0x0, ((((v8016 == 0) ? 0x1 : 0x0) & ((v8062 == 1) ? 0x1 : 0x0)) | ((v8062 == 0) ? 0x1 : 0x0)))
  t136 = concat(0x0, (((((v8016 == 0) ? 0x1 : 0x0) & ((v8062 == 1) ? 0x1 : 0x0)) | ((v8062 == 0) ? 0x1 : 0x0)) - zext<?>(v8084)))
  t137 = concat(0x0, ((((((v8016 == 0) ? 0x1 : 0x0) & ((v8062 == 1) ? 0x1 : 0x0)) | ((v8062 == 0) ? 0x1 : 0x0)) - zext<?>(v8084)) - 0x1))
  t138 = concat(0x0, (((((((v8016 == 0) ? 0x1 : 0x0) & ((v8062 == 1) ? 0x1 : 0x0)) | ((v8062 == 0) ? 0x1 : 0x0)) - zext<?>(v8084)) - 0x1) >> 0x3))
  t139 = zext<?>(v8113)
  t140 = zext<?>(v8116)
  t141 = zext<?>(v8124)
  t142 = zext<?>(v8129)
  t143 = zext<?>(v8138)
  t144 = (v8139 - v8147)
  t145 = (v8232 - v8234)
  t146 = (v8236 + v8225)
  t147 = (v8252 + v8244)
  t148 = (v8254 + v8262)
  t149 = (v7477 - v8301)
  t150 = (v8287 + v8309)
  t151 = -(v8427)
  t152 = (v8471 - v8427)
  t153 = (v8569 - v8576)
  t154 = (v8934 - v8592)
  t155 = (v8941 + v8925)
  t156 = (v8965 - v8592)
  t157 = (v8988 + v8980)
  t158 = -(v8592)
  t159 = concat(extract<63:8>(v9066), 0x1)
  t160 = concat(0x0, ((v6196 == 0) ? 0x1 : 0x0))
  t161 = concat(0x0, (((v6196 == 0) ? 0x1 : 0x0) | 0x1))
  t162 = concat(0x0, ((((v6196 == 0) ? 0x1 : 0x0) | 0x1) & 0x1))
  t163 = zext<?>(v9136)
  t164 = zext<?>(v9159)
  t165 = (v9175 * v9143)
  t166 = -(v9182)
  t167 = (v9390 + v9397)
  t168 = (v9407 + v9399)
  t169 = (v9409 + v2907)
  t170 = (v9425 * v9397)
  t171 = (v9433 & v9335)
  t172 = (v9448 - v9381)
  t173 = (v9431 >> 0x23)
  t174 = zext<?>(v9475)
  t175 = zext<?>(v9486)
  t176 = zext<?>(v9494)
  t177 = concat(extract<63:8>(v9516), (extract<7:0>(v9494) ^ 0x1))
  t178 = (v9417 >> 0x3f)
  t179 = concat(extract<63:8>(v9525), (extract<7:0>(v9525) ^ 0x1))
  t180 = concat(extract<63:8>(v9516), ((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)))
  t181 = concat(extract<63:8>(v9516), (((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494)))
  t182 = (v9476 << 0x23)
  t183 = (v9553 | v9473)
  t184 = (v9569 ^ v9567)
  t185 = (v9571 * v9567)
  t186 = (v9582 >> 0x3c)
  t187 = (v9591 >> 0x20)
  t188 = (v9593 >> (zext<64>(extract<7:0>(v9584)) & 0x3f))
  t189 = (v9600 ^ v9578)
  t190 = (v9616 ^ v9614)
  t191 = (v9618 * v9614)
  t192 = (v9629 >> 0x3c)
  t193 = (v9638 >> 0x20)
  t194 = (v9640 >> (zext<64>(extract<7:0>(v9631)) & 0x3f))
  t195 = (v9607 * v9567)
  t196 = (v9647 ^ v9625)
  t197 = (v9658 * v9614)
  t198 = (v9665 ^ v9654)
  t199 = (v9678 ^ v9676)
  t200 = (v9680 * v9676)
  t201 = (v9691 >> 0x3c)
  t202 = (v9700 >> 0x20)
  t203 = (v9702 >> (zext<64>(extract<7:0>(v9693)) & 0x3f))
  t204 = (v9716 ^ v9669)
  t205 = (v9709 ^ v9687)
  t206 = (v9725 * v9676)
  t207 = (v9732 ^ v9654)
  t208 = (v9743 ^ v9736)
  t209 = (v9745 | v9718)
  t210 = (v9560 ^ v9759)
  t211 = (v9761 * v9759)
  t212 = (v9772 >> 0x3c)
  t213 = (v9781 >> 0x20)
  t214 = (v9783 >> (zext<64>(extract<7:0>(v9774)) & 0x3f))
  t215 = (v9790 ^ v9768)
  t216 = (v9797 * v9759)
  t217 = (v9804 ^ v9654)
  t218 = (v9815 ^ v9808)
  t219 = (v9817 | v9752)
  t220 = concat(extract<63:8>(v9516), ~((((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494))))
  t221 = concat(extract<63:8>(v9824), ((v9829 == 0) ? 0x1 : 0x0))
  t222 = concat(extract<63:8>(v9824), (((v9829 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494)))))
  t223 = concat(0x0, (0x1 ^ (((v9829 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494))))))
  t224 = concat(0x0, ((0x1 ^ (((v9829 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494))))) & (extract<7:0>(v9525) ^ 0x1)))
  t225 = concat(0x0, (((0x1 ^ (((v9829 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494))))) & (extract<7:0>(v9525) ^ 0x1)) ^ (((v9829 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494))))))
  t226 = zext<?>(v9864)
  t227 = (v9865 * v9450)
  t228 = zext<?>(v9871)
  t229 = (v9867 + v9381)
  t230 = (v9876 - v9874)
  t231 = (v9872 - v9874)
  t232 = (v9874 + v9888)
  t233 = (v9892 - v9888)
  t234 = (v9878 - v9888)
  t235 = (v9980 * v9982)
  t236 = (v10221 + v9867)
  t237 = (v10926 & 0xffffffffffffff00)
  t238 = (v10935 + v10922)
  t239 = (v11045 * v11056)
  t240 = -(v11251)
  t241 = (v11286 + v6273)
  t242 = (v11901 ^ v12507)
  t243 = (v13467 + v13454)
  t244 = (v13454 >> 0x22)
  t245 = (v13469 & v13484)
  t246 = (v13493 >> 0x3)
  t247 = zext<?>(v13510)
  t248 = (v13511 << 0x22)
  t249 = (v13519 | v13486)
  t250 = (v13673 - v13533)
  t251 = zext<?>(v14467)
  t252 = zext<?>(v14472)
  t253 = (v14480 >> 0x16)
  t254 = concat(0x0, ((v14511 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v14519)
  t256 = zext<?>(v14522)
  t257 = (v14525 << 0x16)
  t258 = (v14473 | v14527)
  t259 = (v14541 >> 0x2c)
  t260 = concat(0x0, ((v14562 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v14566)
  t262 = zext<?>(v14574)
  t263 = concat(0x0, ((v14589 == 0) ? 0x1 : 0x0))
  t264 = zext<?>(v14593)
  t265 = zext<?>(v14601)
  t266 = zext<?>(v14610)
  t267 = (v14611 << 0x2c)
  t268 = (v14534 & v14625)
  t269 = (v14627 | v14618)
  t270 = (v14634 - v13526)
  t271 = (v14780 - v14450)
  t272 = (v12161 - v14634)
  t273 = (v16458 + v14788)
  t274 = (v17259 + v17257)
  t275 = zext<?>(v17495)
  t276 = (v17500 | v17498)
  t277 = -(v17502)
  t278 = (v17496 + v17509)
  t279 = (v17517 + 0x1ff)
  t280 = (v17496 + v17498)
  t281 = concat(0x0, ((v17544 == 1) ? 0x1 : 0x0))
  t282 = (v17519 & v17552)
  t283 = zext<?>(v17569)
  t284 = (v17570 << 0x22)
  t285 = (v17578 | v17554)
  t286 = zext<?>(v17592)
  t287 = (v17595 | v17498)
  t288 = (v17498 + v17593)
  t289 = -(v17597)
  t290 = (v17593 + v17612)
  t291 = (v17620 + 0x1ff)
  t292 = concat(0x0, (((~(v17639) & ~(v17643)) == 1) ? 0x1 : 0x0))
  t293 = (v17622 & v17552)
  t294 = zext<?>(v17662)
  t295 = (v17663 << 0x22)
  t296 = (v17671 | v17647)
  t297 = (v17678 - v17585)
  t298 = (v17693 + v17585)
  t299 = (v17725 - v17697)
  t300 = zext<?>(v17743)
  t301 = zext<?>(v17746)
  t302 = zext<?>(v17754)
  t303 = zext<?>(v17759)
  t304 = zext<?>(v17767)
  t305 = zext<?>(v17776)
  t306 = zext<?>(v17779)
  t307 = zext<?>(v17788)
  t308 = concat(0x0, ((v17807 == 1) ? 0x1 : 0x0))
  t309 = concat(0x0, (((~(v17824) & ~(v17828)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v17832)
  t311 = zext<?>(v17835)
  t312 = (v17844 << 0x16)
  t313 = (v17789 | v17846)
  t314 = zext<?>(v17860)
  t315 = zext<?>(v17863)
  t316 = zext<?>(v17878)
  t317 = zext<?>(v17881)
  t318 = concat(0x0, ((v17888 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v17892)
  t320 = concat(0x0, (((~(v17909) & ~(v17913)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v17924)
  t322 = concat(0x0, ((v17931 == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v17935)
  t324 = zext<?>(v17943)
  t325 = zext<?>(v17951)
  t326 = (v17952 << 0x2c)
  t327 = (v17853 & v17967)
  t328 = (v17969 - v17697)
  t329 = (v17976 + v17960)
  t330 = (v17984 - v17737)
  t331 = zext<?>(v18006)
  t332 = zext<?>(v18009)
  t333 = zext<?>(v18017)
  t334 = zext<?>(v18020)
  t335 = zext<?>(v18028)
  t336 = zext<?>(v18037)
  t337 = zext<?>(v18040)
  t338 = zext<?>(v18049)
  t339 = concat(0x0, ((v18066 == 1) ? 0x1 : 0x0))
  t340 = concat(0x0, (((~(v18083) & ~(v18087)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v18091)
  t342 = zext<?>(v18094)
  t343 = (v18103 << 0x16)
  t344 = (v18050 | v18105)
  t345 = zext<?>(v18121)
  t346 = zext<?>(v18136)
  t347 = zext<?>(v18139)
  t348 = concat(0x0, ((v18146 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v18150)
  t350 = concat(0x0, (((~(v18167) & ~(v18171)) == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v18182)
  t352 = concat(0x0, ((v18189 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v18193)
  t354 = zext<?>(v18201)
  t355 = zext<?>(v18209)
  t356 = (v18210 << 0x2c)
  t357 = (v18112 & v17967)
  t358 = (v18225 - v17697)
  t359 = (v18232 + v18218)
  t360 = (v18240 - v17737)
  t361 = (v18248 - v18000)
  t362 = (v18000 + v17737)
  t363 = (v17727 - v18264)
  t364 = (v18264 + v17697)
  t365 = (v18272 - v18290)
  t366 = (v18280 + v18290)
  t367 = (v18302 + v18319)
  t368 = (v18331 - v18333)
  t369 = (v18351 - v18333)
  t370 = (v18333 + v18347)
  t371 = (v18353 - v18347)
  t372 = (v18335 - v18347)
  t373 = (v18361 + v18385)
  t374 = (v18377 - v18385)
  t375 = (v18405 + v18389)
  t376 = (v18531 - v18509)
  t377 = (v18729 - v18545)
  t378 = -(v18545)
  t379 = (v18749 - v18745)
  t380 = (v18745 + v18545)
  t381 = (v18543 - v18765)
  t382 = (v18765 + v18509)
  t383 = (v18773 - v18789)
  t384 = (v18781 + v18789)
  t385 = (v18801 + v18809)
  t386 = (v18851 >> 0x1b)
  t387 = (v18860 >> 0x1b)
  t388 = (v18889 - v18881)
  t389 = (v17265 >> 0x9)
  t390 = (v18944 - v18881)
  t391 = (v18951 - v18921)
  t392 = (v18973 >> 0x9)
  t393 = (v18975 - v18881)
  t394 = (v18982 - v18921)
  t395 = (v18990 - v18969)
  t396 = (v18969 + v18921)
  t397 = (v19014 - v19006)
  t398 = (v19006 + v18881)
  t399 = (v19016 - v19034)
  t400 = (v19024 + v19034)
  t401 = (v19046 + v19054)
  t402 = (v23345 ^ v23341)
  t403 = (v23347 * v23341)
  t404 = (v23358 >> 0x3c)
  t405 = (v23367 >> 0x20)
  t406 = (v23369 >> (zext<64>(extract<7:0>(v23360)) & 0x3f))
  t407 = (v23385 ^ v23383)
  t408 = (v23387 * v23383)
  t409 = (v23398 >> 0x3c)
  t410 = (v23407 >> 0x20)
  t411 = (v23409 >> (zext<64>(extract<7:0>(v23400)) & 0x3f))
  t412 = (v23376 ^ v23354)
  t413 = (v23423 * v23341)
  t414 = (v23416 ^ v23394)
  t415 = (v23434 * v23383)
  t416 = (v23441 ^ v23430)
  t417 = concat(extract<63:8>(v23394), ((v23558 == 0) ? 0x1 : 0x0))
  t418 = (v23568 ^ v23566)
  t419 = (v23570 * v23566)
  t420 = (v23581 >> 0x3c)
  t421 = (v23590 >> 0x20)
  t422 = (v23592 >> (zext<64>(extract<7:0>(v23583)) & 0x3f))
  t423 = (v23599 ^ v23577)
  t424 = (v23633 * v23566)
  t425 = (v23640 ^ v23430)
  t426 = concat(0xfffffffffffffb, ((v23659 == 0) ? 0x1 : 0x0))
  t427 = (v23669 ^ v23667)
  t428 = (v23671 * v23667)
  t429 = (v23682 >> 0x3c)
  t430 = (v23691 >> 0x20)
  t431 = (v23693 >> (zext<64>(extract<7:0>(v23684)) & 0x3f))
  t432 = (v23700 ^ v23678)
  t433 = (v23707 * v23667)
  t434 = (v23714 ^ v23430)
  t435 = zext<?>(v23725)
  t436 = concat(extract<63:8>(v23726), (((v23659 == 0) ? 0x1 : 0x0) | ((v23558 == 0) ? 0x1 : 0x0)))
  t437 = concat(0xfffffffffffffb, ((v23743 == 0) ? 0x1 : 0x0))
  t438 = (v23755 ^ v23751)
  t439 = (v23757 * v23751)
  t440 = (v23768 >> 0x3c)
  t441 = (v23777 >> 0x20)
  t442 = (v23779 >> (zext<64>(extract<7:0>(v23770)) & 0x3f))
  t443 = (v23786 ^ v23764)
  t444 = (v23818 * v23751)
  t445 = (v23831 ^ v23829)
  t446 = (v23833 * v23829)
  t447 = (v23844 >> 0x3c)
  t448 = (v23853 >> 0x20)
  t449 = (v23855 >> (zext<64>(extract<7:0>(v23846)) & 0x3f))
  t450 = (v23862 ^ v23840)
  t451 = (v23869 * v23829)
  t452 = concat(extract<63:8>(v23726), ((((v23659 == 0) ? 0x1 : 0x0) | ((v23558 == 0) ? 0x1 : 0x0)) | ((v23743 == 0) ? 0x1 : 0x0)))
  t453 = zext<?>(v23888)
  t454 = (v23876 ^ v23825)
  t455 = concat(extract<63:8>(v23394), ((v23992 == 1) ? 0x1 : 0x0))
  t456 = (v24010 ^ v24006)
  t457 = (v24012 * v24006)
  t458 = (v24023 >> 0x3c)
  t459 = (v24032 >> 0x20)
  t460 = (v24034 >> (zext<64>(extract<7:0>(v24025)) & 0x3f))
  t461 = (v24041 ^ v24019)
  t462 = (v24063 * v24006)
  t463 = (v24070 ^ v23825)
  t464 = concat(0xa719feed999193, ((v24089 == 1) ? 0x1 : 0x0))
  t465 = extract<63:56>(v2059)
  t466 = extract<55:48>(v2059)
  t467 = extract<47:40>(v2059)
  t468 = extract<39:32>(v2059)
  t469 = extract<31:24>(v2059)
  t470 = extract<23:16>(v2059)
  t471 = extract<15:8>(v2059)
  t472 = extract<63:56>(v2050)
  t473 = extract<55:48>(v2050)
  t474 = extract<47:40>(v2050)
  t475 = extract<39:32>(v2050)
  t476 = extract<31:24>(v2050)
  t477 = extract<23:16>(v2050)
  t478 = extract<15:8>(v2050)
  t479 = extract<63:56>(v2056)
  t480 = extract<55:48>(v2056)
  t481 = extract<47:40>(v2056)
  t482 = extract<39:32>(v2056)
  t483 = extract<31:24>(v2056)
  t484 = extract<23:16>(v2056)
  t485 = extract<15:8>(v2056)
  t486 = extract<63:56>(v2048)
  t487 = extract<55:48>(v2048)
  t488 = extract<47:40>(v2048)
  t489 = extract<39:32>(v2048)
  t490 = extract<31:24>(v2048)
  t491 = extract<23:16>(v2048)
  t492 = extract<15:8>(v2048)
  t493 = extract<63:56>(v2049)
  t494 = extract<55:48>(v2049)
  t495 = extract<47:40>(v2049)
  t496 = extract<39:32>(v2049)
  t497 = extract<31:24>(v2049)
  t498 = extract<23:16>(v2049)
  t499 = extract<15:8>(v2049)
  t500 = extract<63:56>(v2055)
  t501 = extract<55:48>(v2055)
  t502 = extract<47:40>(v2055)
  t503 = extract<39:32>(v2055)
  t504 = extract<31:24>(v2055)
  t505 = extract<23:16>(v2055)
  t506 = extract<15:8>(v2055)
  t507 = extract<63:56>(v2054)
  t508 = extract<55:48>(v2054)
  t509 = extract<47:40>(v2054)
  t510 = extract<39:32>(v2054)
  t511 = extract<31:24>(v2054)
  t512 = extract<23:16>(v2054)
  t513 = extract<15:8>(v2054)
  t514 = extract<63:56>(v2051)
  t515 = extract<55:48>(v2051)
  t516 = extract<47:40>(v2051)
  t517 = extract<39:32>(v2051)
  t518 = extract<31:24>(v2051)
  t519 = extract<23:16>(v2051)
  t520 = extract<15:8>(v2051)
  t521 = extract<63:56>(v2247)
  t522 = extract<55:48>(v2247)
  t523 = extract<47:40>(v2247)
  t524 = extract<39:32>(v2247)
  t525 = extract<31:24>(v2247)
  t526 = extract<23:16>(v2247)
  t527 = extract<15:8>(v2247)
  t528 = extract<63:56>(v2058)
  t529 = extract<55:48>(v2058)
  t530 = extract<47:40>(v2058)
  t531 = extract<39:32>(v2058)
  t532 = extract<31:24>(v2058)
  t533 = extract<23:16>(v2058)
  t534 = extract<15:8>(v2058)
  t535 = extract<63:56>(v2053)
  t536 = extract<55:48>(v2053)
  t537 = extract<47:40>(v2053)
  t538 = extract<39:32>(v2053)
  t539 = extract<31:24>(v2053)
  t540 = extract<23:16>(v2053)
  t541 = extract<15:8>(v2053)
  t542 = extract<63:56>(v2057)
  t543 = extract<55:48>(v2057)
  t544 = extract<47:40>(v2057)
  t545 = extract<39:32>(v2057)
  t546 = extract<31:24>(v2057)
  t547 = extract<23:16>(v2057)
  t548 = extract<15:8>(v2057)
  t549 = extract<63:56>(v3923)
  t550 = extract<55:48>(v3923)
  t551 = extract<47:40>(v3923)
  t552 = extract<39:32>(v3923)
  t553 = extract<31:24>(v3923)
  t554 = extract<23:16>(v3923)
  t555 = extract<15:8>(v3923)
  t556 = extract<63:56>(v3936)
  t557 = extract<55:48>(v3936)
  t558 = extract<47:40>(v3936)
  t559 = extract<39:32>(v3936)
  t560 = extract<31:24>(v3936)
  t561 = extract<23:16>(v3936)
  t562 = extract<15:8>(v3936)
  t563 = extract<63:56>(v3966)
  t564 = extract<55:48>(v3966)
  t565 = extract<47:40>(v3966)
  t566 = extract<39:32>(v3966)
  t567 = extract<31:24>(v3966)
  t568 = extract<23:16>(v3966)
  t569 = extract<15:8>(v3966)
  t570 = extract<63:56>(v3979)
  t571 = extract<55:48>(v3979)
  t572 = extract<47:40>(v3979)
  t573 = extract<39:32>(v3979)
  t574 = extract<31:24>(v3979)
  t575 = extract<23:16>(v3979)
  t576 = extract<15:8>(v3979)
  t577 = extract<63:56>(v3992)
  t578 = extract<55:48>(v3992)
  t579 = extract<47:40>(v3992)
  t580 = extract<39:32>(v3992)
  t581 = extract<31:24>(v3992)
  t582 = extract<23:16>(v3992)
  t583 = extract<15:8>(v3992)
  t584 = extract<63:56>(v4005)
  t585 = extract<55:48>(v4005)
  t586 = extract<47:40>(v4005)
  t587 = extract<39:32>(v4005)
  t588 = extract<31:24>(v4005)
  t589 = extract<23:16>(v4005)
  t590 = extract<15:8>(v4005)
  t591 = extract<63:56>(v4018)
  t592 = extract<55:48>(v4018)
  t593 = extract<47:40>(v4018)
  t594 = extract<39:32>(v4018)
  t595 = extract<31:24>(v4018)
  t596 = extract<23:16>(v4018)
  t597 = extract<15:8>(v4018)
  t598 = extract<63:56>(v4031)
  t599 = extract<55:48>(v4031)
  t600 = extract<47:40>(v4031)
  t601 = extract<39:32>(v4031)
  t602 = extract<31:24>(v4031)
  t603 = extract<23:16>(v4031)
  t604 = extract<15:8>(v4031)
  t605 = extract<63:56>(v4044)
  t606 = extract<55:48>(v4044)
  t607 = extract<47:40>(v4044)
  t608 = extract<39:32>(v4044)
  t609 = extract<31:24>(v4044)
  t610 = extract<23:16>(v4044)
  t611 = extract<15:8>(v4044)
  t612 = extract<63:56>(v4061)
  t613 = extract<55:48>(v4061)
  t614 = extract<47:40>(v4061)
  t615 = extract<39:32>(v4061)
  t616 = extract<31:24>(v4061)
  t617 = extract<23:16>(v4061)
  t618 = extract<15:8>(v4061)
  t619 = extract<63:56>(v4378)
  t620 = extract<55:48>(v4378)
  t621 = extract<47:40>(v4378)
  t622 = extract<39:32>(v4378)
  t623 = extract<31:24>(v4378)
  t624 = extract<23:16>(v4378)
  t625 = extract<15:8>(v4378)
  t626 = (extract<31:0>(v5245) & 0x11efd8e)
  t627 = (v5260 - v5227)
  t628 = (extract<31:0>(v5282) | v5252)
  t629 = (v5227 - v5220)
  t630 = (extract<31:0>(v5300) + zext<?>(v5294))
  t631 = (v5302 - v5284)
  t632 = (v5311 + 0x8f7ec7)
  t633 = extract<63:56>(v5336)
  t634 = extract<55:48>(v5336)
  t635 = extract<47:40>(v5336)
  t636 = extract<39:32>(v5336)
  t637 = extract<31:24>(v5336)
  t638 = extract<23:16>(v5336)
  t639 = extract<15:8>(v5336)
  t640 = extract<31:24>(v5821)
  t641 = extract<23:16>(v5821)
  t642 = extract<15:8>(v5821)
  t643 = extract<31:0>(v5821)
  t644 = ((v6196 == 0) ? 0x1 : 0x0)
  t645 = extract<63:56>(v6273)
  t646 = extract<55:48>(v6273)
  t647 = extract<47:40>(v6273)
  t648 = extract<39:32>(v6273)
  t649 = extract<31:24>(v6273)
  t650 = extract<23:16>(v6273)
  t651 = extract<15:8>(v6273)
  t652 = extract<63:56>(v7439)
  t653 = extract<55:48>(v7439)
  t654 = extract<47:40>(v7439)
  t655 = extract<39:32>(v7439)
  t656 = extract<31:24>(v7439)
  t657 = extract<23:16>(v7439)
  t658 = extract<15:8>(v7439)
  t659 = extract<15:0>(v5821)
  t660 = zext<?>(v7559)
  t661 = (v7560 - 0xa7b0e293)
  t662 = (v7920 + 0x2cf9914d)
  t663 = -(v7560)
  t664 = (v7956 & 0x3fff)
  t665 = (0x206 - v7560)
  t666 = (v7977 & 0x3fff)
  t667 = (v7560 >> 0xe)
  t668 = (v7996 + extract<31:0>(v8018))
  t669 = (extract<15:0>(v7986) - extract<15:0>(v7967))
  t670 = -(extract<31:0>(v8039))
  t671 = (extract<15:0>(v8047) - -(extract<15:0>(v8020)))
  t672 = (((((((v8016 == 0) ? 0x1 : 0x0) & ((v8062 == 1) ? 0x1 : 0x0)) | ((v8062 == 0) ? 0x1 : 0x0)) - zext<?>(v8084)) - 0x1) >> 0x3)
  t673 = zext<?>(v8112)
  t674 = (v8113 & extract<31:0>(v7952))
  t675 = (v8116 * v7929)
  t676 = (0xa7b0e293 + v8124)
  t677 = (v8129 + 0xd3066eb3)
  t678 = extract<63:56>(v8185)
  t679 = extract<55:48>(v8185)
  t680 = extract<47:40>(v8185)
  t681 = extract<39:32>(v8185)
  t682 = extract<31:24>(v8185)
  t683 = extract<23:16>(v8185)
  t684 = extract<15:8>(v8185)
  t685 = extract<63:56>(v8531)
  t686 = extract<55:48>(v8531)
  t687 = extract<47:40>(v8531)
  t688 = extract<39:32>(v8531)
  t689 = extract<31:24>(v8531)
  t690 = extract<23:16>(v8531)
  t691 = extract<15:8>(v8531)
  t692 = extract<63:56>(v9088)
  t693 = extract<55:48>(v9088)
  t694 = extract<47:40>(v9088)
  t695 = extract<39:32>(v9088)
  t696 = extract<31:24>(v9088)
  t697 = extract<23:16>(v9088)
  t698 = extract<15:8>(v9088)
  t699 = extract<31:0>(v9129)
  t700 = ((((v6196 == 0) ? 0x1 : 0x0) | 0x1) & 0x1)
  t701 = zext<?>(v9158)
  t702 = extract<63:56>(v9160)
  t703 = extract<55:48>(v9160)
  t704 = extract<47:40>(v9160)
  t705 = extract<39:32>(v9160)
  t706 = extract<31:24>(v9159)
  t707 = extract<23:16>(v9159)
  t708 = extract<15:8>(v9159)
  t709 = extract<63:56>(v9216)
  t710 = extract<55:48>(v9216)
  t711 = extract<47:40>(v9216)
  t712 = extract<39:32>(v9216)
  t713 = extract<31:24>(v9216)
  t714 = extract<23:16>(v9216)
  t715 = extract<15:8>(v9216)
  t716 = (extract<31:0>(v9458) + zext<?>(v9467))
  t717 = (v9475 >> 0x1c)
  t718 = (v9486 & 0x1)
  t719 = (((0x1 ^ (((v9829 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494))))) & (extract<7:0>(v9525) ^ 0x1)) ^ (((v9829 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v9494) ^ 0x1) & (extract<7:0>(v9525) ^ 0x1)) ^ extract<7:0>(v9494)))))
  t720 = zext<?>(v9863)
  t721 = extract<31:0>(v3979)
  t722 = extract<63:56>(v9961)
  t723 = extract<55:48>(v9961)
  t724 = extract<47:40>(v9961)
  t725 = extract<39:32>(v9961)
  t726 = extract<31:24>(v9961)
  t727 = extract<23:16>(v9961)
  t728 = extract<15:8>(v9961)
  t729 = extract<63:56>(v10807)
  t730 = extract<55:48>(v10807)
  t731 = extract<47:40>(v10807)
  t732 = extract<39:32>(v10807)
  t733 = extract<31:24>(v10807)
  t734 = extract<23:16>(v10807)
  t735 = extract<15:8>(v10807)
  t736 = extract<63:56>(v10820)
  t737 = extract<55:48>(v10820)
  t738 = extract<47:40>(v10820)
  t739 = extract<39:32>(v10820)
  t740 = extract<31:24>(v10820)
  t741 = extract<23:16>(v10820)
  t742 = extract<15:8>(v10820)
  t743 = extract<63:56>(v10833)
  t744 = extract<55:48>(v10833)
  t745 = extract<47:40>(v10833)
  t746 = extract<39:32>(v10833)
  t747 = extract<31:24>(v10833)
  t748 = extract<23:16>(v10833)
  t749 = extract<15:8>(v10833)
  t750 = extract<63:56>(v10846)
  t751 = extract<55:48>(v10846)
  t752 = extract<47:40>(v10846)
  t753 = extract<39:32>(v10846)
  t754 = extract<31:24>(v10846)
  t755 = extract<23:16>(v10846)
  t756 = extract<15:8>(v10846)
  t757 = extract<63:56>(v10859)
  t758 = extract<55:48>(v10859)
  t759 = extract<47:40>(v10859)
  t760 = extract<39:32>(v10859)
  t761 = extract<31:24>(v10859)
  t762 = extract<23:16>(v10859)
  t763 = extract<15:8>(v10859)
  t764 = extract<63:56>(v10885)
  t765 = extract<55:48>(v10885)
  t766 = extract<47:40>(v10885)
  t767 = extract<39:32>(v10885)
  t768 = extract<31:24>(v10885)
  t769 = extract<23:16>(v10885)
  t770 = extract<15:8>(v10885)
  t771 = extract<63:56>(v11068)
  t772 = extract<55:48>(v11068)
  t773 = extract<47:40>(v11068)
  t774 = extract<39:32>(v11068)
  t775 = extract<31:24>(v11068)
  t776 = extract<23:16>(v11068)
  t777 = extract<15:8>(v11068)
  t778 = extract<63:56>(v11267)
  t779 = extract<55:48>(v11267)
  t780 = extract<47:40>(v11267)
  t781 = extract<39:32>(v11267)
  t782 = extract<31:24>(v11267)
  t783 = extract<23:16>(v11267)
  t784 = extract<15:8>(v11267)
  t785 = extract<63:56>(v11641)
  t786 = extract<55:48>(v11641)
  t787 = extract<47:40>(v11641)
  t788 = extract<39:32>(v11641)
  t789 = extract<31:24>(v11641)
  t790 = extract<23:16>(v11641)
  t791 = extract<15:8>(v11641)
  t792 = extract<63:56>(v11681)
  t793 = extract<55:48>(v11681)
  t794 = extract<47:40>(v11681)
  t795 = extract<39:32>(v11681)
  t796 = extract<31:24>(v11681)
  t797 = extract<23:16>(v11681)
  t798 = extract<15:8>(v11681)
  t799 = extract<63:56>(v11707)
  t800 = extract<55:48>(v11707)
  t801 = extract<47:40>(v11707)
  t802 = extract<39:32>(v11707)
  t803 = extract<31:24>(v11707)
  t804 = extract<23:16>(v11707)
  t805 = extract<15:8>(v11707)
  t806 = extract<63:56>(v11720)
  t807 = extract<55:48>(v11720)
  t808 = extract<47:40>(v11720)
  t809 = extract<39:32>(v11720)
  t810 = extract<31:24>(v11720)
  t811 = extract<23:16>(v11720)
  t812 = extract<15:8>(v11720)
  t813 = extract<63:56>(v11836)
  t814 = extract<55:48>(v11836)
  t815 = extract<47:40>(v11836)
  t816 = extract<39:32>(v11836)
  t817 = extract<31:24>(v11836)
  t818 = extract<23:16>(v11836)
  t819 = extract<15:8>(v11836)
  t820 = extract<63:56>(v11849)
  t821 = extract<55:48>(v11849)
  t822 = extract<47:40>(v11849)
  t823 = extract<39:32>(v11849)
  t824 = extract<31:24>(v11849)
  t825 = extract<23:16>(v11849)
  t826 = extract<15:8>(v11849)
  t827 = extract<63:56>(v12526)
  t828 = extract<55:48>(v12526)
  t829 = extract<47:40>(v12526)
  t830 = extract<39:32>(v12526)
  t831 = extract<31:24>(v12526)
  t832 = extract<23:16>(v12526)
  t833 = extract<15:8>(v12526)
  t834 = extract<63:56>(v13454)
  t835 = extract<55:48>(v13454)
  t836 = extract<47:40>(v13454)
  t837 = extract<39:32>(v13454)
  t838 = extract<31:24>(v13454)
  t839 = extract<23:16>(v13454)
  t840 = extract<15:8>(v13454)
  t841 = (extract<31:0>(v13495) - 0x7fffffff)
  t842 = ((extract<31:0>(v13477) + 0xffffffff) + zext<?>(v13504))
  t843 = extract<63:56>(v13526)
  t844 = extract<55:48>(v13526)
  t845 = extract<47:40>(v13526)
  t846 = extract<39:32>(v13526)
  t847 = extract<31:24>(v13526)
  t848 = extract<23:16>(v13526)
  t849 = extract<15:8>(v13526)
  t850 = extract<63:56>(v13675)
  t851 = extract<55:48>(v13675)
  t852 = extract<47:40>(v13675)
  t853 = extract<39:32>(v13675)
  t854 = extract<31:24>(v13675)
  t855 = extract<23:16>(v13675)
  t856 = extract<15:8>(v13675)
  t857 = extract<63:56>(v14446)
  t858 = extract<55:48>(v14446)
  t859 = extract<47:40>(v14446)
  t860 = extract<39:32>(v14446)
  t861 = extract<31:24>(v14446)
  t862 = extract<23:16>(v14446)
  t863 = extract<15:8>(v14446)
  t864 = extract<31:0>((v14465 + v14463))
  t865 = (v14467 & 0x3fffff)
  t866 = extract<63:56>(v14484)
  t867 = extract<55:48>(v14484)
  t868 = extract<47:40>(v14484)
  t869 = extract<39:32>(v14484)
  t870 = extract<31:24>(v14484)
  t871 = extract<23:16>(v14484)
  t872 = extract<15:8>(v14484)
  t873 = (v14472 - 0x3ffff8)
  t874 = extract<31:0>((v14517 + v14484))
  t875 = extract<31:0>((v14520 + v14470))
  t876 = (v14519 & 0x3fffff)
  t877 = (extract<31:0>(v14564) & extract<31:0>(v14517))
  t878 = ~(v14522)
  t879 = (v14574 & 0x3fffff)
  t880 = (extract<31:0>(v14591) | v14566)
  t881 = (v14593 + extract<31:0>(v14543))
  t882 = (v14601 - 0x1)
  t883 = extract<63:56>((v12161 - v14634))
  t884 = extract<55:48>((v12161 - v14634))
  t885 = extract<47:40>((v12161 - v14634))
  t886 = extract<39:32>((v12161 - v14634))
  t887 = extract<31:24>((v12161 - v14634))
  t888 = extract<23:16>((v12161 - v14634))
  t889 = extract<15:8>((v12161 - v14634))
  t890 = extract<63:56>(v14788)
  t891 = extract<55:48>(v14788)
  t892 = extract<47:40>(v14788)
  t893 = extract<39:32>(v14788)
  t894 = extract<31:24>(v14788)
  t895 = extract<23:16>(v14788)
  t896 = extract<15:8>(v14788)
  t897 = extract<63:56>(v16663)
  t898 = extract<55:48>(v16663)
  t899 = extract<47:40>(v16663)
  t900 = extract<39:32>(v16663)
  t901 = extract<31:24>(v16663)
  t902 = extract<23:16>(v16663)
  t903 = extract<15:8>(v16663)
  t904 = extract<31:0>(v17265)
  t905 = (v17527 - v17498)
  t906 = (v17527 - v17554)
  t907 = (extract<31:0>(v17550) - zext<?>(v17563))
  t908 = extract<31:0>(v13454)
  t909 = (v17593 - v17604)
  t910 = (v17604 - v17647)
  t911 = (extract<31:0>(v17645) - zext<?>(v17656))
  t912 = (v17743 | 0x1ff)
  t913 = extract<31:0>((v17265 + v17741))
  t914 = (v17754 & 0x3fffff)
  t915 = -(v17746)
  t916 = extract<31:0>((v17265 + v17768))
  t917 = (v17776 + 0x1ff)
  t918 = (v17779 & 0x3fffff)
  t919 = (v17759 - 0x1ff)
  t920 = (v17788 - v17759)
  t921 = extract<31:0>(v17813)
  t922 = (v17832 - extract<31:0>(v17830))
  t923 = (v17860 >> 0x16)
  t924 = (v17878 + v17863)
  t925 = (extract<31:0>(v17890) & extract<31:0>(v17813))
  t926 = (v17835 - v17881)
  t927 = (v17863 + extract<31:0>(v17830))
  t928 = (extract<31:0>(v17933) & extract<31:0>(v17830))
  t929 = (v17935 | extract<31:0>(v17915))
  t930 = (v17892 - v17943)
  t931 = extract<31:0>(v18004)
  t932 = (v18006 | 0x1ff)
  t933 = extract<31:0>((v18004 + v17741))
  t934 = (v18017 & 0x3fffff)
  t935 = -(v18009)
  t936 = extract<31:0>((v18004 + v18029))
  t937 = (v18037 + 0x1ff)
  t938 = (v18040 & 0x3fffff)
  t939 = (v18020 - 0x1ff)
  t940 = (v18049 - v18020)
  t941 = extract<31:0>(v18072)
  t942 = (v18091 - extract<31:0>(v18089))
  t943 = (extract<31:0>(v18119) & 0x3ff)
  t944 = (v18136 + v18121)
  t945 = (extract<31:0>(v18148) & extract<31:0>(v18072))
  t946 = (v18094 - v18139)
  t947 = (v18121 + extract<31:0>(v18089))
  t948 = (extract<31:0>(v18191) & extract<31:0>(v18089))
  t949 = (v18193 | extract<31:0>(v18173))
  t950 = (v18150 - v18201)
  t951 = extract<63:56>(v18323)
  t952 = extract<55:48>(v18323)
  t953 = extract<47:40>(v18323)
  t954 = extract<39:32>(v18323)
  t955 = extract<31:24>(v18323)
  t956 = extract<23:16>(v18323)
  t957 = extract<15:8>(v18323)
  t958 = extract<63:56>(v18409)
  t959 = extract<55:48>(v18409)
  t960 = extract<47:40>(v18409)
  t961 = extract<39:32>(v18409)
  t962 = extract<31:24>(v18409)
  t963 = extract<23:16>(v18409)
  t964 = extract<15:8>(v18409)
  t965 = extract<63:56>(v18813)
  t966 = extract<55:48>(v18813)
  t967 = extract<47:40>(v18813)
  t968 = extract<39:32>(v18813)
  t969 = extract<31:24>(v18813)
  t970 = extract<23:16>(v18813)
  t971 = extract<15:8>(v18813)
  t972 = extract<63:56>(v19058)
  t973 = extract<55:48>(v19058)
  t974 = extract<47:40>(v19058)
  t975 = extract<39:32>(v19058)
  t976 = extract<31:24>(v19058)
  t977 = extract<23:16>(v19058)
  t978 = extract<15:8>(v19058)
  t979 = extract<63:56>(v19523)
  t980 = extract<55:48>(v19523)
  t981 = extract<47:40>(v19523)
  t982 = extract<39:32>(v19523)
  t983 = extract<31:24>(v19523)
  t984 = extract<23:16>(v19523)
  t985 = extract<15:8>(v19523)
  t986 = extract<63:56>(v20363)
  t987 = extract<55:48>(v20363)
  t988 = extract<47:40>(v20363)
  t989 = extract<39:32>(v20363)
  t990 = extract<31:24>(v20363)
  t991 = extract<23:16>(v20363)
  t992 = extract<15:8>(v20363)
  t993 = extract<63:56>(v20376)
  t994 = extract<55:48>(v20376)
  t995 = extract<47:40>(v20376)
  t996 = extract<39:32>(v20376)
  t997 = extract<31:24>(v20376)
  t998 = extract<23:16>(v20376)
  t999 = extract<15:8>(v20376)
  t1000 = extract<63:56>(v20389)
  t1001 = extract<55:48>(v20389)
  t1002 = extract<47:40>(v20389)
  t1003 = extract<39:32>(v20389)
  t1004 = extract<31:24>(v20389)
  t1005 = extract<23:16>(v20389)
  t1006 = extract<15:8>(v20389)
  t1007 = extract<63:56>(v20402)
  t1008 = extract<55:48>(v20402)
  t1009 = extract<47:40>(v20402)
  t1010 = extract<39:32>(v20402)
  t1011 = extract<31:24>(v20402)
  t1012 = extract<23:16>(v20402)
  t1013 = extract<15:8>(v20402)
  t1014 = extract<63:56>(v20415)
  t1015 = extract<55:48>(v20415)
  t1016 = extract<47:40>(v20415)
  t1017 = extract<39:32>(v20415)
  t1018 = extract<31:24>(v20415)
  t1019 = extract<23:16>(v20415)
  t1020 = extract<15:8>(v20415)
  t1021 = extract<63:56>(v20428)
  t1022 = extract<55:48>(v20428)
  t1023 = extract<47:40>(v20428)
  t1024 = extract<39:32>(v20428)
  t1025 = extract<31:24>(v20428)
  t1026 = extract<23:16>(v20428)
  t1027 = extract<15:8>(v20428)
  t1028 = extract<63:56>(v20480)
  t1029 = extract<55:48>(v20480)
  t1030 = extract<47:40>(v20480)
  t1031 = extract<39:32>(v20480)
  t1032 = extract<31:24>(v20480)
  t1033 = extract<23:16>(v20480)
  t1034 = extract<15:8>(v20480)
  t1035 = extract<63:56>(v20519)
  t1036 = extract<55:48>(v20519)
  t1037 = extract<47:40>(v20519)
  t1038 = extract<39:32>(v20519)
  t1039 = extract<31:24>(v20519)
  t1040 = extract<23:16>(v20519)
  t1041 = extract<15:8>(v20519)
  t1042 = (v23543 - v23550)
  t1043 = (v23644 - v23651)
  t1044 = extract<31:0>(v23661)
  t1045 = (v23718 - v23735)
  t1046 = ((((v23659 == 0) ? 0x1 : 0x0) | ((v23558 == 0) ? 0x1 : 0x0)) | ((v23743 == 0) ? 0x1 : 0x0))
  t1047 = zext<?>(v23887)
  t1048 = (v23977 - v23984)
  t1049 = (v24074 - v24081)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c9bd57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18171cb39: mov rbp, rsp
    rbp = v2770;

    // 0x18171cb43: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18171cb57: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x18171cb5f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18171cb93: mov rcx, rbx
    rcx = v2807;

    // 0x18171cb9a: mov rsi, rcx
    rsi = v2855;

    // 0x18171cbc5: mov r8, rdi
    r8 = v2886;

    // 0x18171cbd3: mov rdi, rax
    rdi = v2805;

    // 0x18171cbdd: mov rax, r8
    rax = v2907;

    // 0x18171cbe6: mov r10, rax
    r10 = v2944;

    // 0x18171cbfa: mov rax, rbx
    rax = v2807;

    // 0x18171cc07: mov rcx, r8
    rcx = v2907;

    // 0x18171cc0d: lea rax, [r8 + rbx]
    rax = v2907;

    // 0x18171cc25: mov r8, rax
    r8 = v3020;

    // 0x18171cc49: mov rsi, rbx
    rsi = v2807;

    // 0x18171cc70: mov r15, rax
    r15 = v3140;

    // 0x18171cc7a: mov rcx, r15
    rcx = v3158;

    // 0x18171cc81: mov r14, r15
    r14 = v3158;

    // 0x18171cc9c: mov r8, rax
    r8 = v3140;

    // 0x18171cca6: mov rcx, r8
    rcx = v3209;

    // 0x18171ccad: mov r13, r8
    r13 = v3209;

    // 0x18171ccdf: mov r15, rax
    r15 = v3140;

    // 0x18171cce9: mov rcx, r15
    rcx = v3287;

    // 0x18171ccf0: mov r12, r15
    r12 = v3287;

    // 0x18171cd25: mov rcx, rax
    rcx = v3359;

    // 0x18171cd2c: mov r15, rax
    r15 = v3359;

    // 0x18171cd68: mov r10, rax
    r10 = v3454;

    // 0x18171cd79: mov r8, qword ptr [rbp - 0x58]
    r8 = v2809;

    // 0x18171cd96: mov rsi, rcx
    rsi = v3506;

    // 0x18171cda9: sub rax, r9
    rax = v3519;

    // 0x18171cdbd: mov r14, rsi
    r14 = v3508;

    // 0x18171cdfe: sub rdx, rcx
    rdx = v3621;

    // 0x18171ce01: sub rdx, r9
    rdx = v3629;

    // 0x18171ce04: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x18171ce0b: add r11, r9
    r11 = v3647;

    // 0x18171ce0e: add r11, rcx
    r11 = v3655;

    // 0x18171ce15: add r11, rdx
    r11 = v3663;

    // 0x18171ce18: mov rcx, rax
    rcx = v3645;

    // 0x18171ce1b: mov r9, rax
    r9 = v3645;

    // 0x18171ce4d: mov rcx, rdi
    rcx = v3611;

    // 0x18171ce53: mov r10, rdx
    r10 = v3687;

    // 0x18171ce5a: sub rcx, rbx
    rcx = v3741;

    // 0x18171ce5d: mov rdi, rcx
    rdi = v3762;

    // 0x18171ce86: mov r9, rdx
    r9 = v3787;

    // 0x18171ce89: mov rdx, r10
    rdx = v3749;

    // 0x18171ce96: sub rax, rbx
    rax = v3825;

    // 0x18171ce99: sub rax, rdi
    rax = v3833;

    // 0x18171cea9: add rbx, rdx
    rbx = v3804;

    // 0x18171ceac: add rbx, rdi
    rbx = v3859;

    // 0x18171ceb3: add rbx, r10
    rbx = v3867;

    // 0x18171cec6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2673;

    // 0x18171cecd: movups xmm0, xmmword ptr [rdx + 0x150]
    zmm0 = 0x0;

    // 0x18171ced8: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x18171cee2: mov rax, qword ptr [rdx + 8]
    rax = v2059;

    // 0x18171ceea: mov rax, qword ptr [rdx + 0x38]
    rax = v2050;

    // 0x18171cef2: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x18171cf05: mov rax, qword ptr [rdx + 0x78]
    rax = v2048;

    // 0x18171cf0d: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x18171cf1b: mov rax, qword ptr [rdx + 0xb8]
    rax = v2054;

    // 0x18171cf29: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x18171cf37: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x18171cf45: mov rax, qword ptr [rdx + 0x120]
    rax = v2058;

    // 0x18171cf53: mov rax, qword ptr [rdx + 0x138]
    rax = v2053;

    // 0x18171cf6f: mov r12, qword ptr [rdx + 0x178]
    r12 = v2057;

    // 0x18171cf92: sub rcx, rdi
    rcx = v3762;

    // 0x18171cf95: sub rcx, r10
    rcx = v4089;

    // 0x18171cfa0: sub r15, rax
    r15 = v3964;

    // 0x18171cfa3: sbb r14, r9
    r14 = v3962;

    // 0x18171cfae: mov r11, rsi
    r11 = v3609;

    // 0x18171cfb8: add r15, rax
    r15 = v4057;

    // 0x18171cfbe: movq xmm1, r14
    zmm1 = 0x0;

    // 0x18171cfc8: punpcklqdq xmm2, xmm1
    zmm2 = 0x0;

    // 0x18171cfef: mov rax, qword ptr [rbp - 0x30]
    rax = v3689;

    // 0x18171cff6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3454;

    // 0x18171cffe: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3741;

    // 0x18171d002: sub rcx, rax
    rcx = v4244;

    // 0x18171d005: mov rdi, rcx
    rdi = v4246;

    // 0x18171d01e: sub r9, rax
    r9 = v4269;

    // 0x18171d021: sub r9, rdi
    r9 = v4277;

    // 0x18171d038: add rax, rdx
    rax = v4303;

    // 0x18171d03b: add rax, rdi
    rax = v4305;

    // 0x18171d03e: sub rcx, rdi
    rcx = v4246;

    // 0x18171d045: add rax, r10
    rax = v4313;

    // 0x18171d048: sub rcx, r10
    rcx = v4321;

    // 0x18171d053: mov r15, qword ptr [rbp - 0x108]
    r15 = v4044;

    // 0x18171d05a: mov rcx, r15
    rcx = v4372;

    // 0x18171d064: sub rcx, rax
    rcx = t1;

    // 0x18171d074: add rax, rcx
    rax = t2;

    // 0x18171d085: add rdx, rax
    rdx = t3;

    // 0x18171d095: add rax, rcx
    rax = t4;

    // 0x18171d0a2: add r11, rax
    r11 = t5;

    // 0x18171d0b2: add rax, rcx
    rax = t6;

    // 0x18171d0bf: add rdi, rax
    rdi = t7;

    // 0x18171d0cf: add rax, rcx
    rax = t8;

    // 0x18171d0dc: add rbx, rax
    rbx = t9;

    // 0x18171d11a: lea rcx, [r14 + r12]
    rcx = v4507;

    // 0x18171d13b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x18171d142: mov rax, qword ptr [rbp - 0x118]
    rax = v3949;

    // 0x18171d154: sub rax, r10
    rax = v4603;

    // 0x18171d164: mov rax, r15
    rax = v4372;

    // 0x18171d167: sub rax, rcx
    rax = t10;

    // 0x18171d177: add rax, rcx
    rax = t11;

    // 0x18171d17a: mov r15, qword ptr [rbp - 0x98]
    r15 = v3609;

    // 0x18171d185: sub rax, r10
    rax = v4652;

    // 0x18171d188: sub rax, r13
    rax = v4666;

    // 0x18171d195: add rcx, rax
    rcx = t12;

    // 0x18171d19b: add r14, r12
    r14 = v4692;

    // 0x18171d19e: add r14, r10
    r14 = v4700;

    // 0x18171d1a1: add r14, r13
    r14 = v4708;

    // 0x18171d1a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v3908;

    // 0x18171d1ac: add r14, rcx
    r14 = v4716;

    // 0x18171d214: mov r11, rsi
    r11 = v4583;

    // 0x18171d21e: mov rax, r11
    rax = v4829;

    // 0x18171d231: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3579;

    // 0x18171d238: or rbx, r9
    rbx = v4857;

    // 0x18171d23b: imul rcx, rbx
    rcx = v4849;

    // 0x18171d23f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3787;

    // 0x18171d255: mov rdx, r12
    rdx = v4810;

    // 0x18171d27d: mov rcx, r11
    rcx = v4829;

    // 0x18171d290: imul rdx, rbx
    rdx = v4959;

    // 0x18171d2bd: mov r14, r8
    r14 = v3475;

    // 0x18171d2ee: add r10, rcx
    r10 = v5060;

    // 0x18171d2f1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3741;

    // 0x18171d2f5: sub rsi, rcx
    rsi = v5070;

    // 0x18171d2f8: sub rax, rcx
    rax = v5048;

    // 0x18171d2fb: mov rcx, rsi
    rcx = v5072;

    // 0x18171d303: sub rax, rcx
    rax = v5080;

    // 0x18171d313: add r10, rcx
    r10 = v5062;

    // 0x18171d316: sub rsi, rcx
    rsi = v5072;

    // 0x18171d319: mov r13, r15
    r13 = v4660;

    // 0x18171d320: add r10, rdx
    r10 = v5112;

    // 0x18171d323: mov r15, r10
    r15 = v5134;

    // 0x18171d326: sub rsi, rdx
    rsi = v5120;

    // 0x18171d333: mov r8, qword ptr [rbp - 0x48]
    r8 = v3966;

    // 0x18171d337: mov rax, r8
    rax = v5154;

    // 0x18171d33a: and rax, rcx
    rax = t13;

    // 0x18171d33d: add rax, rax
    rax = t14;

    // 0x18171d340: add rcx, r8
    rcx = t15;

    // 0x18171d343: mov rdx, rcx
    rdx = v5173;

    // 0x18171d346: sub rcx, rax
    rcx = t16;

    // 0x18171d34d: mov rax, r12
    rax = v4810;

    // 0x18171d364: mov rax, r8
    rax = v5154;

    // 0x18171d367: and rax, r10
    rax = t17;

    // 0x18171d36a: and rdx, r10
    rdx = t18;

    // 0x18171d36d: mov r9, r8
    r9 = v5154;

    // 0x18171d370: shr r9, 0x27
    r9 = t19;

    // 0x18171d374: mov rdi, r8
    rdi = v5154;

    // 0x18171d377: shr rdi, 0x26
    rdi = t20;

    // 0x18171d37b: and edi, 0x11efd8e
    rdi = t21;

    // 0x18171d381: and rcx, r10
    rcx = t22;

    // 0x18171d38a: seta r8b
    r8 = t23;

    // 0x18171d38e: or r8d, edi
    r8 = t24;

    // 0x18171d394: mov rax, r9
    rax = v5236;

    // 0x18171d397: adc eax, 0
    rax = t25;

    // 0x18171d39a: sub eax, r8d
    rax = t26;

    // 0x18171d39d: add eax, 0x8f7ec7
    rax = t27;

    // 0x18171d3a2: shl rax, 0x27
    rax = t28;

    // 0x18171d3a6: or rax, rcx
    rax = t29;

    // 0x18171d3ad: sub rax, r12
    rax = v5336;

    // 0x18171d3b4: add rax, r12
    rax = v4810;

    // 0x18171d3d8: imul rcx, rbx
    rcx = v5404;

    // 0x18171d3f3: add rcx, qword ptr [rbp - 0x70]
    rcx = t30;

    // 0x18171d401: add rdx, rcx
    rdx = t31;

    // 0x18171d404: mov r11, rdx
    r11 = v5451;

    // 0x18171d411: mov r8, r12
    r8 = v4810;

    // 0x18171d414: xor r8, rdi
    r8 = v5461;

    // 0x18171d41b: mov rcx, r8
    rcx = v5472;

    // 0x18171d422: mov rdx, r8
    rdx = v5472;

    // 0x18171d429: shr rdx, cl
    rdx = v5487;

    // 0x18171d436: mov r10, r12
    r10 = v4810;

    // 0x18171d439: xor r10, r9
    r10 = v5501;

    // 0x18171d440: mov rcx, r10
    rcx = v5512;

    // 0x18171d447: mov rsi, r10
    rsi = v5512;

    // 0x18171d479: mov r8, r12
    r8 = v4810;

    // 0x18171d47c: xor r8, rdx
    r8 = v5579;

    // 0x18171d483: mov rcx, r8
    rcx = v5590;

    // 0x18171d48a: mov r9, r8
    r9 = v5590;

    // 0x18171d4cd: mov r8, r12
    r8 = v4810;

    // 0x18171d4d0: xor r8, rdi
    r8 = v5688;

    // 0x18171d4d7: mov rcx, r8
    rcx = v5699;

    // 0x18171d4de: mov r9, r8
    r9 = v5699;

    // 0x18171d50b: mov r11, rcx
    r11 = v5773;

    // 0x18171d518: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3992;

    // 0x18171d51f: mov rdi, r8
    rdi = v5779;

    // 0x18171d522: xor rdi, rsi
    rdi = t32;

    // 0x18171d525: imul rdi, rsi
    rdi = t33;

    // 0x18171d529: mov rcx, rdi
    rcx = v5790;

    // 0x18171d52c: shr rcx, 0x3c
    rcx = t34;

    // 0x18171d530: mov r9, rdi
    r9 = v5790;

    // 0x18171d533: shr r9, 0x20
    r9 = t35;

    // 0x18171d537: shr r9, cl
    r9 = t36;

    // 0x18171d544: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3979;

    // 0x18171d559: xor r9, rdi
    r9 = t37;

    // 0x18171d55c: imul r9, rsi
    r9 = t38;

    // 0x18171d56a: mov rsi, r8
    rsi = v5779;

    // 0x18171d56d: xor rsi, rdx
    rsi = t39;

    // 0x18171d570: imul rsi, rdx
    rsi = t40;

    // 0x18171d574: mov rcx, rsi
    rcx = v5870;

    // 0x18171d577: shr rcx, 0x3c
    rcx = t41;

    // 0x18171d57b: mov rax, rsi
    rax = v5870;

    // 0x18171d57e: shr rax, 0x20
    rax = t42;

    // 0x18171d582: shr rax, cl
    rax = t43;

    // 0x18171d585: xor rax, rsi
    rax = t44;

    // 0x18171d588: imul rax, rdx
    rax = t45;

    // 0x18171d58c: xor rax, r9
    rax = t46;

    // 0x18171d599: mov rsi, r8
    rsi = v5779;

    // 0x18171d59c: xor rsi, rdx
    rsi = t47;

    // 0x18171d59f: imul rsi, rdx
    rsi = t48;

    // 0x18171d5a3: mov rcx, rsi
    rcx = v5928;

    // 0x18171d5a6: shr rcx, 0x3c
    rcx = t49;

    // 0x18171d5aa: mov rdi, rsi
    rdi = v5928;

    // 0x18171d5ad: shr rdi, 0x20
    rdi = t50;

    // 0x18171d5b1: shr rdi, cl
    rdi = t51;

    // 0x18171d5be: xor rcx, rax
    rcx = t52;

    // 0x18171d5c1: xor rdi, rsi
    rdi = t53;

    // 0x18171d5c4: imul rdi, rdx
    rdi = t54;

    // 0x18171d5c8: xor rdi, r9
    rdi = t55;

    // 0x18171d5d5: xor rax, rdi
    rax = t56;

    // 0x18171d5d8: or rax, rcx
    rax = t57;

    // 0x18171d5e5: mov rsi, r8
    rsi = v5779;

    // 0x18171d5e8: mov rbx, r8
    rbx = v5779;

    // 0x18171d5eb: xor rsi, rdx
    rsi = t58;

    // 0x18171d5ee: imul rsi, rdx
    rsi = t59;

    // 0x18171d5f2: mov rcx, rsi
    rcx = v6013;

    // 0x18171d5f5: shr rcx, 0x3c
    rcx = t60;

    // 0x18171d5f9: mov rdi, rsi
    rdi = v6013;

    // 0x18171d5fc: shr rdi, 0x20
    rdi = t61;

    // 0x18171d600: shr rdi, cl
    rdi = t62;

    // 0x18171d603: xor rdi, rsi
    rdi = t63;

    // 0x18171d606: imul rdi, rdx
    rdi = t64;

    // 0x18171d60a: xor rdi, r9
    rdi = t65;

    // 0x18171d617: xor rcx, rdi
    rcx = t66;

    // 0x18171d61a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3454;

    // 0x18171d61e: or rdx, r11
    rdx = v5830;

    // 0x18171d62b: mov rdi, rdx
    rdi = v6071;

    // 0x18171d62e: mov r10, rdx
    r10 = v6071;

    // 0x18171d651: mov r15, r14
    r15 = v5019;

    // 0x18171d654: mov r11, qword ptr [rbp - 0x10]
    r11 = v3508;

    // 0x18171d680: add rdx, rdi
    rdx = v6157;

    // 0x18171d687: mov rsi, rdx
    rsi = v6167;

    // 0x18171d690: or rcx, rax
    rcx = t67;

    // 0x18171d693: sete dl
    rdx = t68;

    // 0x18171d6a4: mov r8, rbx
    r8 = v6004;

    // 0x18171d6a7: xor r8, rax
    r8 = t69;

    // 0x18171d6aa: imul r8, rax
    r8 = t70;

    // 0x18171d6ae: mov rcx, r8
    rcx = v6215;

    // 0x18171d6b1: shr rcx, 0x3c
    rcx = t71;

    // 0x18171d6b5: mov r10, r8
    r10 = v6215;

    // 0x18171d6b8: shr r10, 0x20
    r10 = t72;

    // 0x18171d6bc: shr r10, cl
    r10 = t73;

    // 0x18171d6c9: xor r10, r8
    r10 = t74;

    // 0x18171d6cc: imul r10, rax
    r10 = t75;

    // 0x18171d6d0: xor r10, r9
    r10 = t76;

    // 0x18171d6d3: mov r14, r10
    r14 = v6273;

    // 0x18171d6e7: mov r8, r12
    r8 = v4810;

    // 0x18171d6ea: xor r8, r9
    r8 = v6293;

    // 0x18171d6f1: mov rcx, r8
    rcx = v6304;

    // 0x18171d6f8: mov rax, r8
    rax = v6304;

    // 0x18171d70c: mov r11, r12
    r11 = v4810;

    // 0x18171d70f: xor r11, r10
    r11 = v6333;

    // 0x18171d716: mov rcx, r11
    rcx = v6344;

    // 0x18171d71d: mov rbx, r11
    rbx = v6344;

    // 0x18171d745: mov r10, rcx
    r10 = v6404;

    // 0x18171d759: mov r8, r12
    r8 = v4810;

    // 0x18171d75c: xor r8, rax
    r8 = v6424;

    // 0x18171d763: mov rcx, r8
    rcx = v6435;

    // 0x18171d76a: mov r9, r8
    r9 = v6435;

    // 0x18171d78b: mov rcx, rax
    rcx = v6484;

    // 0x18171d795: sub rdi, rsi
    rdi = v6153;

    // 0x18171d7a2: add r9, r14
    r9 = t77;

    // 0x18171d7a5: add r9, rdi
    r9 = v6514;

    // 0x18171d7ac: mov rsi, r15
    rsi = v6125;

    // 0x18171d7b4: sub rdi, r9
    rdi = v6504;

    // 0x18171d7c1: add r11, rdi
    r11 = v6553;

    // 0x18171d7cf: mov rax, r10
    rax = v6411;

    // 0x18171d7e5: mov r10, r12
    r10 = v4810;

    // 0x18171d7ef: xor r10, r8
    r10 = v6598;

    // 0x18171d7f6: mov rcx, r10
    rcx = v6620;

    // 0x18171d7fd: mov r14, r10
    r14 = v6620;

    // 0x18171d82a: mov rdx, rcx
    rdx = v6694;

    // 0x18171d837: mov r10, r12
    r10 = v4810;

    // 0x18171d83a: xor r10, r8
    r10 = v6698;

    // 0x18171d841: mov rcx, r10
    rcx = v6709;

    // 0x18171d848: mov r14, r10
    r14 = v6709;

    // 0x18171d86c: lea rax, [rdi + r14]
    rax = v6769;

    // 0x18171d870: sub rax, r11
    rax = v6787;

    // 0x18171d88f: mov rax, rdi
    rax = v6545;

    // 0x18171d892: sub rax, rcx
    rax = v6824;

    // 0x18171d89f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2807;

    // 0x18171d8a6: mov r15, r8
    r15 = v6836;

    // 0x18171d8a9: xor r15, r14
    r15 = v6834;

    // 0x18171d8b0: mov rcx, r15
    rcx = v6847;

    // 0x18171d8b7: mov r10, r15
    r10 = v6847;

    // 0x18171d8cb: add r13, rax
    r13 = v6876;

    // 0x18171d8df: mov r15, r8
    r15 = v6836;

    // 0x18171d8e2: xor r15, r14
    r15 = v6897;

    // 0x18171d8e9: mov rcx, r15
    rcx = v6908;

    // 0x18171d8f0: mov rdx, r15
    rdx = v6908;

    // 0x18171d90e: mov rax, r8
    rax = v6836;

    // 0x18171d911: xor rax, r14
    rax = v6955;

    // 0x18171d918: mov rcx, rax
    rcx = v6966;

    // 0x18171d91f: mov r15, rax
    r15 = v6966;

    // 0x18171d950: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3908;

    // 0x18171d977: mov r14, r8
    r14 = v6836;

    // 0x18171d97a: xor r14, rax
    r14 = v7068;

    // 0x18171d981: mov rcx, r14
    rcx = v7079;

    // 0x18171d988: mov r15, r14
    r15 = v7079;

    // 0x18171d9b1: mov r15, rcx
    r15 = v7150;

    // 0x18171d9be: mov r14, r8
    r14 = v6836;

    // 0x18171d9c1: xor r14, rax
    r14 = v7154;

    // 0x18171d9c8: mov rcx, r14
    rcx = v7165;

    // 0x18171d9cf: mov r8, r14
    r8 = v7165;

    // 0x18171d9f1: add rdi, r8
    rdi = v7214;

    // 0x18171d9f4: sub rdi, r11
    rdi = v7232;

    // 0x18171d9f7: sub rdi, rbx
    rdi = v7240;

    // 0x18171d9fa: sub rdi, r13
    rdi = v7248;

    // 0x18171da0a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6095;

    // 0x18171da11: add rcx, qword ptr [rbp - 0x128]
    rcx = v3910;

    // 0x18171da18: add rcx, qword ptr [rbp - 0x78]
    rcx = v7276;

    // 0x18171da1c: add rcx, r9
    rcx = v7284;

    // 0x18171da1f: add rcx, qword ptr [rbp - 0x158]
    rcx = v7292;

    // 0x18171da26: add rcx, r13
    rcx = v7300;

    // 0x18171da29: mov rdx, rcx
    rdx = v7308;

    // 0x18171da44: add rcx, rax
    rcx = v7320;

    // 0x18171da4e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3923;

    // 0x18171da52: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3966;

    // 0x18171da56: sub rcx, rdx
    rcx = t78;

    // 0x18171da67: or r15, r12
    r15 = v7042;

    // 0x18171da6e: or rax, qword ptr [rbp - 0xd8]
    rax = v3579;

    // 0x18171da75: or rax, r15
    rax = v7412;

    // 0x18171da78: mov r11, qword ptr [rbp - 0x20]
    r11 = v6740;

    // 0x18171da7c: or rax, r11
    rax = v7419;

    // 0x18171da7f: imul rax, rcx
    rax = v7366;

    // 0x18171da83: add rax, rdx
    rax = t79;

    // 0x18171da8d: mov r14, qword ptr [rbp - 0x58]
    r14 = v2809;

    // 0x18171da9a: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x18171da9e: mov rax, qword ptr [rbp - 0x50]
    rax = v4209;

    // 0x18171daac: mov r15, qword ptr [rbp - 0x68]
    r15 = v3936;

    // 0x18171dab0: sub r15, rax
    r15 = v7507;

    // 0x18171dab3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6244;

    // 0x18171daba: or rcx, qword ptr [rbp - 0x70]
    rcx = v6129;

    // 0x18171dabe: mov rdi, rcx
    rdi = v7519;

    // 0x18171dac7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5755;

    // 0x18171dadc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5646;

    // 0x18171dae0: movzx edx, word ptr [rsi + rdx]
    rdx = t80;

    // 0x18171dae7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3454;

    // 0x18171daf4: or rsi, rdi
    rsi = v7573;

    // 0x18171dafb: mov rcx, rsi
    rcx = v7580;

    // 0x18171dafe: imul rcx, r15
    rcx = v7509;

    // 0x18171db02: add rax, rcx
    rax = v7600;

    // 0x18171db05: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5336;

    // 0x18171db09: sub rsi, rax
    rsi = t81;

    // 0x18171db11: add rcx, rsi
    rcx = v7600;

    // 0x18171db14: mov r12, rsi
    r12 = v7622;

    // 0x18171db17: sub r15, rcx
    r15 = t82;

    // 0x18171db24: mov r8, rdx
    r8 = v7561;

    // 0x18171db27: xor r8, rdi
    r8 = t83;

    // 0x18171db2a: imul r8, rdi
    r8 = t84;

    // 0x18171db2e: mov rcx, r8
    rcx = v7655;

    // 0x18171db31: shr rcx, 0x3c
    rcx = t85;

    // 0x18171db35: mov rsi, r8
    rsi = v7655;

    // 0x18171db38: shr rsi, 0x20
    rsi = t86;

    // 0x18171db3c: shr rsi, cl
    rsi = t87;

    // 0x18171db3f: xor rsi, r8
    rsi = t88;

    // 0x18171db4c: mov r10, rdx
    r10 = v7561;

    // 0x18171db4f: xor r10, r9
    r10 = t89;

    // 0x18171db52: imul r10, r9
    r10 = t90;

    // 0x18171db56: mov rcx, r10
    rcx = v7702;

    // 0x18171db59: shr rcx, 0x3c
    rcx = t91;

    // 0x18171db5d: mov r8, r10
    r8 = v7702;

    // 0x18171db60: shr r8, 0x20
    r8 = t92;

    // 0x18171db64: shr r8, cl
    r8 = t93;

    // 0x18171db67: imul rsi, rdi
    rsi = t94;

    // 0x18171db6b: xor r8, r10
    r8 = t95;

    // 0x18171db6e: imul r8, r9
    r8 = t96;

    // 0x18171db72: xor r8, rsi
    r8 = t97;

    // 0x18171db7f: mov r9, rdx
    r9 = v7561;

    // 0x18171db82: xor r9, rdi
    r9 = t98;

    // 0x18171db85: imul r9, rdi
    r9 = t99;

    // 0x18171db89: mov rcx, r9
    rcx = v7764;

    // 0x18171db8c: shr rcx, 0x3c
    rcx = t100;

    // 0x18171db90: mov r10, r9
    r10 = v7764;

    // 0x18171db93: shr r10, 0x20
    r10 = t101;

    // 0x18171db97: shr r10, cl
    r10 = t102;

    // 0x18171dba4: xor rcx, r8
    rcx = t103;

    // 0x18171dba7: xor r10, r9
    r10 = t104;

    // 0x18171dbaa: imul r10, rdi
    r10 = t105;

    // 0x18171dbae: xor r10, rsi
    r10 = t106;

    // 0x18171dbbb: xor r8, r10
    r8 = t107;

    // 0x18171dbbe: or r8, rcx
    r8 = t108;

    // 0x18171dbcb: mov r9, rdx
    r9 = v7561;

    // 0x18171dbce: xor r9, rdi
    r9 = t109;

    // 0x18171dbd1: imul r9, rdi
    r9 = t110;

    // 0x18171dbd5: mov rcx, r9
    rcx = v7847;

    // 0x18171dbd8: shr rcx, 0x3c
    rcx = t111;

    // 0x18171dbdc: mov r10, r9
    r10 = v7847;

    // 0x18171dbdf: shr r10, 0x20
    r10 = t112;

    // 0x18171dbe3: shr r10, cl
    r10 = t113;

    // 0x18171dbe6: xor r10, r9
    r10 = t114;

    // 0x18171dbe9: imul r10, rdi
    r10 = t115;

    // 0x18171dbed: xor r10, rsi
    r10 = t116;

    // 0x18171dbfa: xor r9, r10
    r9 = t117;

    // 0x18171dc01: mov r11, r14
    r11 = v7458;

    // 0x18171dc0d: mov esi, edx
    rsi = t80;

    // 0x18171dc0f: sub esi, ecx
    rsi = t118;

    // 0x18171dc11: add esi, 0x2cf9914d
    rsi = t119;

    // 0x18171dc19: or r9, r8
    r9 = t120;

    // 0x18171dc1c: setne dil
    rdi = t121;

    // 0x18171dc20: mov ebx, edx
    rbx = t80;

    // 0x18171dc22: neg ebx
    rbx = t122;

    // 0x18171dc2a: and ebx, r8d
    rbx = t123;

    // 0x18171dc33: sub r9d, edx
    r9 = t124;

    // 0x18171dc36: and r9d, r8d
    r9 = t125;

    // 0x18171dc39: mov r8d, edx
    r8 = t80;

    // 0x18171dc3c: shr r8d, 0xe
    r8 = t126;

    // 0x18171dc44: setne dl
    rdx = t127;

    // 0x18171dc47: add r8d, edx
    r8 = t128;

    // 0x18171dc4e: mov ebx, r8d
    rbx = t128;

    // 0x18171dc51: sbb bx, 0
    rbx = t129;

    // 0x18171dc55: neg ebx
    rbx = t130;

    // 0x18171dc57: neg r8w
    r8 = t131;

    // 0x18171dc5b: setne r9b
    r9 = t132;

    // 0x18171dc5f: sete r10b
    r10 = t133;

    // 0x18171dc63: and dl, r10b
    rdx = t134;

    // 0x18171dc66: or dl, r9b
    rdx = t135;

    // 0x18171dc6d: sbb dl, 0
    rdx = t136;

    // 0x18171dc70: dec dl
    rdx = t137;

    // 0x18171dc72: shr dl, 3
    rdx = t138;

    // 0x18171dc75: movzx edx, dl
    rdx = t139;

    // 0x18171dc78: and edx, edi
    rdx = t140;

    // 0x18171dc7a: imul edx, esi
    rdx = t141;

    // 0x18171dc7d: add ecx, edx
    rcx = t142;

    // 0x18171dc7f: add ecx, 0xd3066eb3
    rcx = t143;

    // 0x18171dc85: add r12, rax
    r12 = v7604;

    // 0x18171dc88: sub rcx, r12
    rcx = t144;

    // 0x18171dc8b: sub rcx, r15
    rcx = v8155;

    // 0x18171dc8e: add r12, r15
    r12 = v8147;

    // 0x18171dc91: mov r14, qword ptr [rbp - 0x40]
    r14 = v7394;

    // 0x18171dc99: add r12, rcx
    r12 = v8171;

    // 0x18171dcc7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3992;

    // 0x18171dcce: mov r15, qword ptr [rbp - 0x48]
    r15 = v3966;

    // 0x18171dcd2: sub rsi, r15
    rsi = t145;

    // 0x18171dcd5: add rsi, rax
    rsi = t146;

    // 0x18171dce2: add rcx, rsi
    rcx = t147;

    // 0x18171dced: add rcx, rdx
    rcx = t148;

    // 0x18171dcfd: mov r12, r11
    r12 = v7907;

    // 0x18171dd0d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6071;

    // 0x18171dd15: add r15, rcx
    r15 = v8234;

    // 0x18171dd18: sub r13, r15
    r13 = t149;

    // 0x18171dd1b: add rax, r13
    rax = t150;

    // 0x18171dd23: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4810;

    // 0x18171dd2a: mov rdx, r11
    rdx = v8329;

    // 0x18171dd48: and r8, r10
    r8 = v8353;

    // 0x18171dd68: mov rdx, r15
    rdx = v8301;

    // 0x18171dd6b: add rdx, rax
    rdx = v8425;

    // 0x18171dd6e: sub r10, rdx
    r10 = t151;

    // 0x18171dd71: add r10, r9
    r10 = v8435;

    // 0x18171dd74: add rax, rcx
    rax = v8297;

    // 0x18171dd7c: add rax, r10
    rax = v8459;

    // 0x18171dd7f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4031;

    // 0x18171dd86: sub rcx, rdx
    rcx = t152;

    // 0x18171dd89: sub rcx, r10
    rcx = v8473;

    // 0x18171dd8c: add r10, rdx
    r10 = v8427;

    // 0x18171dd92: mov r15, qword ptr [rbp - 0x20]
    r15 = v6740;

    // 0x18171dd9a: sub rcx, rax
    rcx = v8481;

    // 0x18171dd9d: add r10, rax
    r10 = v8489;

    // 0x18171dda4: add r10, rcx
    r10 = v8519;

    // 0x18171ddc9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3979;

    // 0x18171ddd0: sub rax, rcx
    rax = t153;

    // 0x18171ddd7: mov rbx, rcx
    rbx = v8576;

    // 0x18171ddda: add rbx, rax
    rbx = v8590;

    // 0x18171dddd: mov rsi, r11
    rsi = v8329;

    // 0x18171de0b: mov r9, rsi
    r9 = v8600;

    // 0x18171de12: mov rdi, rsi
    rdi = v8600;

    // 0x18171de15: mov r13, rsi
    r13 = v8600;

    // 0x18171de5a: mov r11, r13
    r11 = v8674;

    // 0x18171de5d: mov rcx, r13
    rcx = v8674;

    // 0x18171dec2: sub rdx, rbx
    rdx = t154;

    // 0x18171dec5: add rdx, rsi
    rdx = t155;

    // 0x18171ded7: mov r14, qword ptr [rbp - 0x58]
    r14 = v2809;

    // 0x18171dede: sub rsi, rbx
    rsi = t156;

    // 0x18171dee1: sub rsi, rdx
    rsi = v8972;

    // 0x18171deee: add rdi, rsi
    rdi = t157;

    // 0x18171def1: sub r11, rbx
    r11 = t158;

    // 0x18171def4: lea rcx, [rbx + rdx]
    rcx = v8592;

    // 0x18171def8: add rax, rdx
    rax = v8957;

    // 0x18171defb: sub r11, rdx
    r11 = v8998;

    // 0x18171defe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6563;

    // 0x18171df06: add rcx, rdi
    rcx = v9006;

    // 0x18171df09: add rax, rdi
    rax = v9026;

    // 0x18171df0c: sub r11, rdi
    r11 = v9016;

    // 0x18171df16: add rcx, rax
    rcx = v9030;

    // 0x18171df19: sub r11, rax
    r11 = v9046;

    // 0x18171df1c: mov r9, qword ptr [rbp - 0x40]
    r9 = v7394;

    // 0x18171df24: add r11, rcx
    r11 = v9066;

    // 0x18171df2b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7374;

    // 0x18171df31: mov cl, byte ptr [rbp - 2]
    rcx = t159;

    // 0x18171df36: mov dl, byte ptr [rbp - 1]
    rdx = t160;

    // 0x18171df39: or dl, cl
    rdx = t161;

    // 0x18171df3b: and dl, al
    rdx = t162;

    // 0x18171df3d: mov eax, edx
    rax = t163;

    // 0x18171df3f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4076;

    // 0x18171df46: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3992;

    // 0x18171df4d: sub rcx, rdx
    rcx = v9141;

    // 0x18171df50: or r15, rsi
    r15 = v9024;

    // 0x18171df53: movzx esi, al
    rsi = t164;

    // 0x18171df5a: mov rax, r15
    rax = v9151;

    // 0x18171df5d: or rax, rsi
    rax = v9160;

    // 0x18171df60: imul rax, rcx
    rax = t165;

    // 0x18171df64: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4761;

    // 0x18171df6b: sub rcx, rdx
    rcx = v9186;

    // 0x18171df6e: sub rcx, rax
    rcx = t166;

    // 0x18171df71: add rax, rdx
    rax = v9182;

    // 0x18171df78: add rcx, rax
    rcx = v9204;

    // 0x18171df82: mov rax, qword ptr [rbp - 0x170]
    rax = v6676;

    // 0x18171df90: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3579;

    // 0x18171df97: mov rsi, rdi
    rsi = v9107;

    // 0x18171dfc1: or rax, r9
    rax = v9291;

    // 0x18171dfc4: mov rbx, r9
    rbx = v9082;

    // 0x18171dfc7: imul rcx, rax
    rcx = v9287;

    // 0x18171dffb: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v2944;

    // 0x18171e011: mov r10, r9
    r10 = v9364;

    // 0x18171e028: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4031;

    // 0x18171e02f: add rax, rcx
    rax = t167;

    // 0x18171e03c: add rdi, rax
    rdi = t168;

    // 0x18171e03f: add rdi, qword ptr [rbp - 0x1e0]
    rdi = t169;

    // 0x18171e046: mov rax, qword ptr [rbp - 0x1f0]
    rax = v2886;

    // 0x18171e04d: imul rax, rcx
    rax = t170;

    // 0x18171e051: mov rdx, rax
    rdx = v9427;

    // 0x18171e054: add rax, qword ptr [rbp - 0xb0]
    rax = v9427;

    // 0x18171e05b: and rax, rsi
    rax = t171;

    // 0x18171e05e: mov r11, rdi
    r11 = v9417;

    // 0x18171e061: sub r11, r10
    r11 = t172;

    // 0x18171e064: shr rdx, 0x23
    rdx = t173;

    // 0x18171e06f: mov rcx, rax
    rcx = v9441;

    // 0x18171e072: adc edx, dword ptr [rbp - 0x200]
    rdx = t174;

    // 0x18171e078: mov eax, edx
    rax = t174;

    // 0x18171e07a: shr eax, 0x1c
    rax = t175;

    // 0x18171e07d: and eax, 1
    rax = t176;

    // 0x18171e088: mov r13d, eax
    r13 = t176;

    // 0x18171e08b: xor r13b, r9b
    r13 = t177;

    // 0x18171e08e: shr rdi, 0x3f
    rdi = t178;

    // 0x18171e092: xor dil, r9b
    rdi = t179;

    // 0x18171e095: and r13b, dil
    r13 = t180;

    // 0x18171e098: xor r13b, al
    r13 = t181;

    // 0x18171e09b: shl rdx, 0x23
    rdx = t182;

    // 0x18171e09f: or rdx, rcx
    rdx = t183;

    // 0x18171e0ac: mov r14, rdx
    r14 = v9560;

    // 0x18171e0af: xor r14, rsi
    r14 = t184;

    // 0x18171e0b2: imul r14, rsi
    r14 = t185;

    // 0x18171e0b6: mov rcx, r14
    rcx = v9578;

    // 0x18171e0b9: shr rcx, 0x3c
    rcx = t186;

    // 0x18171e0bd: mov rax, r14
    rax = v9578;

    // 0x18171e0c0: shr rax, 0x20
    rax = t187;

    // 0x18171e0c4: shr rax, cl
    rax = t188;

    // 0x18171e0c7: xor rax, r14
    rax = t189;

    // 0x18171e0d4: mov r8, rdx
    r8 = v9560;

    // 0x18171e0d7: xor r8, r12
    r8 = t190;

    // 0x18171e0da: imul r8, r12
    r8 = t191;

    // 0x18171e0de: mov rcx, r8
    rcx = v9625;

    // 0x18171e0e1: shr rcx, 0x3c
    rcx = t192;

    // 0x18171e0e5: mov r14, r8
    r14 = v9625;

    // 0x18171e0e8: shr r14, 0x20
    r14 = t193;

    // 0x18171e0ec: shr r14, cl
    r14 = t194;

    // 0x18171e0ef: imul rax, rsi
    rax = t195;

    // 0x18171e0f3: xor r14, r8
    r14 = t196;

    // 0x18171e0f6: imul r14, r12
    r14 = t197;

    // 0x18171e0fa: xor r14, rax
    r14 = t198;

    // 0x18171e107: mov r8, rdx
    r8 = v9560;

    // 0x18171e10a: xor r8, rsi
    r8 = t199;

    // 0x18171e10d: imul r8, rsi
    r8 = t200;

    // 0x18171e111: mov rcx, r8
    rcx = v9687;

    // 0x18171e114: shr rcx, 0x3c
    rcx = t201;

    // 0x18171e118: mov r12, r8
    r12 = v9687;

    // 0x18171e11b: shr r12, 0x20
    r12 = t202;

    // 0x18171e11f: shr r12, cl
    r12 = t203;

    // 0x18171e12c: xor rcx, r14
    rcx = t204;

    // 0x18171e12f: xor r12, r8
    r12 = t205;

    // 0x18171e132: imul r12, rsi
    r12 = t206;

    // 0x18171e136: xor r12, rax
    r12 = t207;

    // 0x18171e143: xor rsi, r12
    rsi = t208;

    // 0x18171e146: or rsi, rcx
    rsi = t209;

    // 0x18171e153: xor rdx, r8
    rdx = t210;

    // 0x18171e156: imul rdx, r8
    rdx = t211;

    // 0x18171e15a: mov rcx, rdx
    rcx = v9768;

    // 0x18171e15d: shr rcx, 0x3c
    rcx = t212;

    // 0x18171e161: mov r14, rdx
    r14 = v9768;

    // 0x18171e164: shr r14, 0x20
    r14 = t213;

    // 0x18171e168: shr r14, cl
    r14 = t214;

    // 0x18171e16b: xor r14, rdx
    r14 = t215;

    // 0x18171e16e: imul r14, r8
    r14 = t216;

    // 0x18171e172: xor r14, rax
    r14 = t217;

    // 0x18171e17f: xor rax, r14
    rax = t218;

    // 0x18171e182: or rax, rsi
    rax = t219;

    // 0x18171e185: not r13b
    r13 = t220;

    // 0x18171e188: setne al
    rax = t221;

    // 0x18171e18b: and al, r13b
    rax = t222;

    // 0x18171e18e: xor r9b, al
    r9 = t223;

    // 0x18171e191: and r9b, dil
    r9 = t224;

    // 0x18171e194: xor r9b, al
    r9 = t225;

    // 0x18171e197: movzx ecx, r9b
    rcx = t226;

    // 0x18171e19b: imul rcx, r11
    rcx = t227;

    // 0x18171e19f: mov eax, dword ptr [rbp - 0xc8]
    rax = t228;

    // 0x18171e1a5: lea rdx, [rcx + r10]
    rdx = t229;

    // 0x18171e1a9: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4005;

    // 0x18171e1b0: sub rdi, rdx
    rdi = t230;

    // 0x18171e1b3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7580;

    // 0x18171e1b7: imul rsi, rdi
    rsi = v9878;

    // 0x18171e1bb: sub rax, rdx
    rax = t231;

    // 0x18171e1be: add rdx, rsi
    rdx = t232;

    // 0x18171e1c1: sub rax, rsi
    rax = t233;

    // 0x18171e1c4: sub rdi, rsi
    rdi = t234;

    // 0x18171e1cc: add rdx, rax
    rdx = v9900;

    // 0x18171e1cf: mov rsi, rdi
    rsi = v9916;

    // 0x18171e1d2: sub rsi, rax
    rsi = v9936;

    // 0x18171e1d5: mov r12, rbx
    r12 = v9300;

    // 0x18171e1d8: mov r8, rbx
    r8 = v9300;

    // 0x18171e1db: or r8, qword ptr [rbp - 0x20]
    r8 = v6740;

    // 0x18171e1e3: add rsi, rdx
    rsi = v9928;

    // 0x18171e1f7: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4018;

    // 0x18171e1fe: imul rdx, rax
    rdx = t235;

    // 0x18171e202: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4810;

    // 0x18171e209: sub rax, r14
    rax = v9982;

    // 0x18171e20c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6071;

    // 0x18171e210: mov rsi, rbx
    rsi = v9998;

    // 0x18171e217: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5197;

    // 0x18171e21e: sub rdi, rsi
    rdi = v10006;

    // 0x18171e221: add rdx, rdi
    rdx = v9984;

    // 0x18171e224: mov r11, qword ptr [rbp - 0x18]
    r11 = v7519;

    // 0x18171e22c: sub rax, rsi
    rax = v9990;

    // 0x18171e22f: sub rax, rdx
    rax = v10030;

    // 0x18171e232: add rdi, qword ptr [rbp - 0x1b0]
    rdi = v4795;

    // 0x18171e239: sub rdi, rdx
    rdi = v10046;

    // 0x18171e23c: add rsi, r14
    rsi = v9988;

    // 0x18171e23f: add rsi, rdx
    rsi = v10026;

    // 0x18171e246: sub rdi, rax
    rdi = v10054;

    // 0x18171e249: add rsi, rax
    rsi = v10078;

    // 0x18171e24c: mov r9, r12
    r9 = v9946;

    // 0x18171e253: add rsi, rdi
    rsi = v10100;

    // 0x18171e256: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v5830;

    // 0x18171e25d: or rdx, r11
    rdx = v10024;

    // 0x18171e260: or rdx, r15
    rdx = v9151;

    // 0x18171e263: or rdx, qword ptr [rbp - 0x60]
    rdx = v3454;

    // 0x18171e267: mov r12, qword ptr [rbp - 0x120]
    r12 = v2805;

    // 0x18171e26e: mov rax, r12
    rax = v10135;

    // 0x18171e271: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4076;

    // 0x18171e278: sub rax, r11
    rax = v10137;

    // 0x18171e27f: mov rax, qword ptr [rbp - 0xe0]
    rax = v4744;

    // 0x18171e286: sub rax, r11
    rax = v10153;

    // 0x18171e289: sub rax, rdx
    rax = v10155;

    // 0x18171e28c: add rdx, r11
    rdx = v10139;

    // 0x18171e293: add rax, rdx
    rax = v10171;

    // 0x18171e2b8: add r10, r9
    r10 = v9381;

    // 0x18171e2bb: add r10, rcx
    r10 = t236;

    // 0x18171e2de: mov rdx, r11
    rdx = v10139;

    // 0x18171e2e5: mov rax, r12
    rax = v10135;

    // 0x18171e36b: mov rbx, r13
    rbx = v10514;

    // 0x18171e375: mov rcx, rbx
    rcx = v10532;

    // 0x18171e37c: mov rax, rbx
    rax = v10532;

    // 0x18171e390: mov r12, r13
    r12 = v10514;

    // 0x18171e39a: mov rcx, r12
    rcx = v10572;

    // 0x18171e3a1: mov rdi, r12
    rdi = v10572;

    // 0x18171e3d3: mov rbx, r13
    rbx = v10514;

    // 0x18171e3dd: mov rcx, rbx
    rcx = v10650;

    // 0x18171e3e4: mov r15, rbx
    r15 = v10650;

    // 0x18171e419: mov rcx, r13
    rcx = v10722;

    // 0x18171e420: mov rbx, r13
    rbx = v10722;

    // 0x18171e446: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x18171e44d: mov r11, qword ptr [rbp - 0x90]
    r11 = v7343;

    // 0x18171e458: mov rax, qword ptr [rbp - 0x88]
    rax = v7439;

    // 0x18171e464: mov rax, qword ptr [rbp - 0x30]
    rax = v8185;

    // 0x18171e46d: mov rax, qword ptr [rbp - 0x48]
    rax = v8531;

    // 0x18171e476: mov rax, qword ptr [rbp - 0x80]
    rax = v9088;

    // 0x18171e482: mov rax, qword ptr [rbp - 0xc0]
    rax = v9216;

    // 0x18171e491: mov rax, qword ptr [rbp - 0x38]
    rax = v9306;

    // 0x18171e49d: mov rax, qword ptr [rbp - 0xe8]
    rax = v9961;

    // 0x18171e4b4: mov rax, qword ptr [rbp - 0xe0]
    rax = v10183;

    // 0x18171e4c6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4031;

    // 0x18171e4cd: mov rax, rcx
    rax = v10924;

    // 0x18171e4d0: and rax, 0xffffffffffffff00
    rax = t237;

    // 0x18171e4d6: add rax, r9
    rax = v10928;

    // 0x18171e4d9: add rax, rdx
    rax = t238;

    // 0x18171e4dc: sub rax, r10
    rax = v10943;

    // 0x18171e4e4: add r9, rcx
    r9 = v10924;

    // 0x18171e4e7: sub r9, r10
    r9 = v10963;

    // 0x18171e4ea: add r10, r14
    r10 = v10204;

    // 0x18171e4ed: sub r9, rax
    r9 = v10971;

    // 0x18171e4f0: add r10, rax
    r10 = v10979;

    // 0x18171e500: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6563;

    // 0x18171e504: or r8, rdi
    r8 = v11013;

    // 0x18171e50b: add rax, r9
    rax = v11022;

    // 0x18171e516: or r8, qword ptr [rbp - 0x50]
    r8 = v9160;

    // 0x18171e51a: mov rax, qword ptr [rbp - 0x108]
    rax = v4044;

    // 0x18171e521: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4810;

    // 0x18171e528: sub rax, rsi
    rax = v11052;

    // 0x18171e52b: imul r8, rax
    r8 = t239;

    // 0x18171e52f: add r8, rsi
    r8 = v11064;

    // 0x18171e53a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2807;

    // 0x18171e541: sub rcx, rsi
    rcx = v11087;

    // 0x18171e544: mov r10, qword ptr [rbp - 0x68]
    r10 = v7580;

    // 0x18171e54c: mov rax, qword ptr [rbp - 0x100]
    rax = v5197;

    // 0x18171e553: sub rax, r10
    rax = v11103;

    // 0x18171e556: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v4907;

    // 0x18171e55d: add rdx, rax
    rdx = v11105;

    // 0x18171e560: mov r8, rax
    r8 = v11105;

    // 0x18171e567: mov r9, rdi
    r9 = v11013;

    // 0x18171e56a: mov rdi, rdx
    rdi = v11125;

    // 0x18171e56d: sub rcx, r10
    rcx = v11089;

    // 0x18171e570: sub rcx, rdx
    rcx = v11133;

    // 0x18171e581: add rax, r8
    rax = v11151;

    // 0x18171e584: mov r14, qword ptr [rbp - 0x20]
    r14 = v6740;

    // 0x18171e58c: sub rax, rdx
    rax = v11158;

    // 0x18171e58f: sub rax, rcx
    rax = v11172;

    // 0x18171e592: mov rdx, rcx
    rdx = v11168;

    // 0x18171e5a2: mov rax, r10
    rax = v11099;

    // 0x18171e5a5: add rax, rsi
    rax = v11054;

    // 0x18171e5a8: add rax, rdi
    rax = v11131;

    // 0x18171e5ab: add rax, rdx
    rax = v11188;

    // 0x18171e5ae: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7394;

    // 0x18171e5b6: add rax, rcx
    rax = v11228;

    // 0x18171e5c1: mov rax, qword ptr [rbp - 0x210]
    rax = v4061;

    // 0x18171e5c8: mov rcx, qword ptr [rbp - 0x208]
    rcx = v4778;

    // 0x18171e5cf: sub rcx, rax
    rcx = t240;

    // 0x18171e5d6: add rcx, rax
    rcx = v11251;

    // 0x18171e5eb: add rax, qword ptr [rbp - 0x1a8]
    rax = t241;

    // 0x18171e5f2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6244;

    // 0x18171e5fd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6769;

    // 0x18171e604: sub rdx, rax
    rdx = v11302;

    // 0x18171e618: mov rdx, qword ptr [rbp - 0x190]
    rdx = v7214;

    // 0x18171e61f: sub rdx, rax
    rdx = v11326;

    // 0x18171e622: sub rdx, rcx
    rdx = v11328;

    // 0x18171e625: mov rdi, rdx
    rdi = v11336;

    // 0x18171e635: add rax, qword ptr [rbp - 0x128]
    rax = v3910;

    // 0x18171e63c: add rax, rcx
    rax = v11356;

    // 0x18171e64c: mov rbx, qword ptr [rbp - 0x188]
    rbx = v7196;

    // 0x18171e657: add rcx, rdx
    rcx = v11374;

    // 0x18171e67e: mov rax, qword ptr [rbp - 0x28]
    rax = v6071;

    // 0x18171e694: add rax, r8
    rax = v11431;

    // 0x18171e69c: sub r8, rax
    r8 = v11427;

    // 0x18171e6a9: add rcx, r8
    rcx = v11453;

    // 0x18171e6b0: sub r8, rcx
    r8 = v11445;

    // 0x18171e6bd: add rdx, r8
    rdx = v11475;

    // 0x18171e6c4: sub r8, rdx
    r8 = v11467;

    // 0x18171e6d1: add rsi, r8
    rsi = v11497;

    // 0x18171e6d8: sub r8, rsi
    r8 = v11489;

    // 0x18171e6e5: add rdi, r8
    rdi = v11519;

    // 0x18171e6f0: sub r8, rdi
    r8 = v11511;

    // 0x18171e6f3: mov r9, r8
    r9 = v11533;

    // 0x18171e700: add r8, r9
    r8 = v11543;

    // 0x18171e707: mov r9, r10
    r9 = v11423;

    // 0x18171e70a: add r9, qword ptr [rbp - 0x118]
    r9 = v3949;

    // 0x18171e711: add r9, rax
    r9 = v11559;

    // 0x18171e714: add r9, rcx
    r9 = v11567;

    // 0x18171e717: add r9, rdx
    r9 = v11575;

    // 0x18171e71a: add r9, rsi
    r9 = v11583;

    // 0x18171e71d: add r9, rdi
    r9 = v11591;

    // 0x18171e720: add r9, r8
    r9 = v11599;

    // 0x18171e73a: pop rbp
    rbp = v2057;

    // 0x1812a5968: mov rbp, rsp
    rbp = v11646;

    // 0x1812a5972: mov rax, qword ptr [r12]
    rax = v10794;

    // 0x1812a597d: mov rax, qword ptr [r12 + 0x38]
    rax = v10820;

    // 0x1812a5989: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1812a5995: mov rax, qword ptr [r12 + 0x78]
    rax = v10833;

    // 0x1812a59a1: mov rax, qword ptr [r12 + 0x80]
    rax = v10846;

    // 0x1812a59b0: mov r8, qword ptr [r12 + 0x198]
    r8 = v11388;

    // 0x1812a59d7: mov r9, rdx
    r9 = v11761;

    // 0x1812a59da: mov r10, qword ptr [r12 + 0xc0]
    r10 = v10872;

    // 0x1812a59ec: mov rsi, rax
    rsi = v11769;

    // 0x1812a59ff: imul rdi, rdx
    rdi = v11789;

    // 0x1812a5a23: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1812a5a32: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v10885;

    // 0x1812a5a41: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v10104;

    // 0x1812a5a50: mov rdx, qword ptr [r12 + 0x120]
    rdx = v11026;

    // 0x1812a5a5f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v11232;

    // 0x1812a5a6e: mov r15, qword ptr [r12 + 0x138]
    r15 = v11068;

    // 0x1812a5a91: mov rsi, rax
    rsi = v11769;

    // 0x1812a5aa4: imul rdi, r9
    rdi = v11937;

    // 0x1812a5af3: imul rsi, r9
    rsi = v12016;

    // 0x1812a5b46: imul rsi, r9
    rsi = v12107;

    // 0x1812a5b6f: mov r14, r8
    r14 = v11733;

    // 0x1812a5b80: mov rax, rdi
    rax = v12174;

    // 0x1812a5ba1: mov rax, rdx
    rax = v12148;

    // 0x1812a5ba4: xor rax, r10
    rax = v12213;

    // 0x1812a5bab: mov rcx, rax
    rcx = v12224;

    // 0x1812a5bb2: mov r8, rax
    r8 = v12224;

    // 0x1812a5bc9: mov rbx, rdx
    rbx = v12148;

    // 0x1812a5bcc: xor rbx, r11
    rbx = v12260;

    // 0x1812a5bd3: mov rcx, rbx
    rcx = v12271;

    // 0x1812a5bda: mov rax, rbx
    rax = v12271;

    // 0x1812a5bfc: mov r11, rdx
    r11 = v12148;

    // 0x1812a5bff: xor r11, r10
    r11 = v12322;

    // 0x1812a5c06: mov rcx, r11
    rcx = v12333;

    // 0x1812a5c0d: mov rbx, r11
    rbx = v12333;

    // 0x1812a5c48: mov r11, rdx
    r11 = v12148;

    // 0x1812a5c4b: xor r11, r10
    r11 = v12405;

    // 0x1812a5c52: mov rcx, r11
    rcx = v12416;

    // 0x1812a5c59: mov rbx, r11
    rbx = v12416;

    // 0x1812a5c84: mov r13, r14
    r13 = v12159;

    // 0x1812a5cac: xor r15, rcx
    r15 = t242;

    // 0x1812a5cbc: mov rsi, rdx
    rsi = v12148;

    // 0x1812a5cbf: mov rax, rdx
    rax = v12148;

    // 0x1812a5cc6: mov r10, rax
    r10 = v12557;

    // 0x1812a5cd7: mov rax, rdx
    rax = v12148;

    // 0x1812a5ce1: mov rax, rdx
    rax = v12148;

    // 0x1812a5cef: sub rcx, rdx
    rcx = v12616;

    // 0x1812a5d0e: mov r11, rdx
    r11 = v12148;

    // 0x1812a5d4c: mov r13, rdx
    r13 = v12148;

    // 0x1812a5d4f: xor r13, r12
    r13 = v12752;

    // 0x1812a5d56: mov rcx, r13
    rcx = v12763;

    // 0x1812a5d5d: mov rdi, r13
    rdi = v12763;

    // 0x1812a5d74: mov rax, rsi
    rax = v12553;

    // 0x1812a5d77: xor rax, rdx
    rax = v12799;

    // 0x1812a5d7e: mov rcx, rax
    rcx = v12810;

    // 0x1812a5d85: mov r13, rax
    r13 = v12810;

    // 0x1812a5da7: mov r12, rsi
    r12 = v12553;

    // 0x1812a5daa: xor r12, rax
    r12 = v12861;

    // 0x1812a5db1: mov rcx, r12
    rcx = v12872;

    // 0x1812a5db8: mov rdx, r12
    rdx = v12872;

    // 0x1812a5df3: mov rdx, rsi
    rdx = v12553;

    // 0x1812a5df6: xor rdx, rax
    rdx = v12944;

    // 0x1812a5dfd: mov rcx, rdx
    rcx = v12955;

    // 0x1812a5e04: mov r13, rdx
    r13 = v12955;

    // 0x1812a5e3f: mov r13, qword ptr [rbp - 0x30]
    r13 = v12194;

    // 0x1812a5e43: imul r13, rcx
    r13 = v13054;

    // 0x1812a5e4d: mov rax, rsi
    rax = v12553;

    // 0x1812a5e54: mov r10, rax
    r10 = v13071;

    // 0x1812a5e5e: mov rdx, rsi
    rdx = v12553;

    // 0x1812a5f00: imul r8, rax
    r8 = v12733;

    // 0x1812a5f26: add r9, rax
    r9 = v13432;

    // 0x1812a5f33: mov rdx, qword ptr [rax + r9]
    rdx = v4018;

    // 0x1812a5f45: add rax, rdx
    rax = t243;

    // 0x1812a5f48: shr rdx, 0x22
    rdx = t244;

    // 0x1812a5f56: and rax, rcx
    rax = t245;

    // 0x1812a5f59: mov rcx, rax
    rcx = v13486;

    // 0x1812a5f5c: shr rcx, 3
    rcx = t246;

    // 0x1812a5f66: adc edx, -1
    rdx = t247;

    // 0x1812a5f69: shl rdx, 0x22
    rdx = t248;

    // 0x1812a5f6d: or rdx, rax
    rdx = t249;

    // 0x1812a5f70: mov rcx, rdx
    rcx = v13526;

    // 0x1812a5f7a: mov rdx, rsi
    rdx = v12553;

    // 0x1812a5f8a: mov r9, rsi
    r9 = v13559;

    // 0x1812a5f91: mov r15, r9
    r15 = v13568;

    // 0x1812a5f94: sub r15, rsi
    r15 = v13575;

    // 0x1812a5f97: sub r15, rsi
    r15 = v13577;

    // 0x1812a5f9a: mov r10, qword ptr [rbp - 0x28]
    r10 = v12581;

    // 0x1812a5faf: mov r14, rbx
    r14 = v13604;

    // 0x1812a5fb2: sub r14, r10
    r14 = v13611;

    // 0x1812a5fb5: sub r14, r10
    r14 = v13613;

    // 0x1812a5fb8: sub r9, rsi
    r9 = v13568;

    // 0x1812a5fbb: mov rax, r9
    rax = v13629;

    // 0x1812a5fc2: mov rdi, r14
    rdi = v13621;

    // 0x1812a5fc9: add rdi, r15
    rdi = v13585;

    // 0x1812a5fcc: mov r11, rdi
    r11 = v13655;

    // 0x1812a5fcf: add rdi, rax
    rdi = v13639;

    // 0x1812a5fd9: sub rax, rcx
    rax = t250;

    // 0x1812a5fed: mov r12, rdi
    r12 = v13665;

    // 0x1812a5ff8: add rdi, rcx
    rdi = v13712;

    // 0x1812a5ffe: sub rbx, r10
    rbx = v13604;

    // 0x1812a6001: mov r8, rbx
    r8 = v13729;

    // 0x1812a6008: mov rax, r9
    rax = v13629;

    // 0x1812a600f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12557;

    // 0x1812a602e: add rbx, r9
    rbx = v13629;

    // 0x1812a6031: add rbx, rcx
    rbx = v13771;

    // 0x1812a6034: add rax, r8
    rax = v13739;

    // 0x1812a6037: add rax, rbx
    rax = v13800;

    // 0x1812a603a: add rax, r14
    rax = v13764;

    // 0x1812a603d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v12553;

    // 0x1812a6044: mov rcx, r14
    rcx = v13832;

    // 0x1812a6051: sub rax, rcx
    rax = v13824;

    // 0x1812a6054: mov r8, rcx
    r8 = v13843;

    // 0x1812a605a: sub rax, rcx
    rax = v13850;

    // 0x1812a6070: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12581;

    // 0x1812a608b: mov rdx, rsi
    rdx = v13559;

    // 0x1812a60ee: or rax, r12
    rax = v13705;

    // 0x1812a6108: mov r8, rax
    r8 = v14098;

    // 0x1812a610b: xor r8, rsi
    r8 = v14130;

    // 0x1812a6112: mov rcx, r8
    rcx = v14141;

    // 0x1812a6119: mov r9, r8
    r9 = v14141;

    // 0x1812a6137: mov r8, rax
    r8 = v14098;

    // 0x1812a613a: xor r8, rsi
    r8 = v14188;

    // 0x1812a6141: mov rcx, r8
    rcx = v14199;

    // 0x1812a6148: mov rdi, r8
    rdi = v14199;

    // 0x1812a6173: mov r9, rax
    r9 = v14098;

    // 0x1812a6176: xor r9, rsi
    r9 = v14255;

    // 0x1812a617d: mov rcx, r9
    rcx = v14266;

    // 0x1812a6184: mov r10, r9
    r10 = v14266;

    // 0x1812a61af: xor rax, rsi
    rax = v14322;

    // 0x1812a61b6: mov rcx, rax
    rcx = v14331;

    // 0x1812a61bd: mov r10, rax
    r10 = v14331;

    // 0x1812a61f9: or rax, qword ptr [rbp - 0xa0]
    rax = v14426;

    // 0x1812a6200: imul rax, qword ptr [rbp - 0x18]
    rax = v13675;

    // 0x1812a6205: mov r8, rax
    r8 = v14446;

    // 0x1812a6214: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13454;

    // 0x1812a6218: lea r9d, [rcx + rax]
    r9 = t251;

    // 0x1812a6221: and r9d, esi
    r9 = t252;

    // 0x1812a6224: mov rdx, rcx
    rdx = v14465;

    // 0x1812a6227: mov rdi, rcx
    rdi = v14465;

    // 0x1812a622a: shr rdx, 0x16
    rdx = t253;

    // 0x1812a623a: setb cl
    rcx = t254;

    // 0x1812a623d: lea eax, [rcx + rdx]
    rax = t255;

    // 0x1812a6240: lea edx, [rax + rsi]
    rdx = t256;

    // 0x1812a6243: mov rsi, rdx
    rsi = v14523;

    // 0x1812a6246: shl rsi, 0x16
    rsi = t257;

    // 0x1812a624a: or r9, rsi
    r9 = t258;

    // 0x1812a624d: mov rsi, rdi
    rsi = v14482;

    // 0x1812a6250: shr rsi, 0x2c
    rsi = t259;

    // 0x1812a625b: sete dil
    rdi = t260;

    // 0x1812a625f: and edi, ecx
    rdi = t261;

    // 0x1812a6261: not edx
    rdx = t262;

    // 0x1812a626b: setne al
    rax = t263;

    // 0x1812a626e: or eax, edi
    rax = t264;

    // 0x1812a6270: add eax, esi
    rax = t265;

    // 0x1812a6272: dec eax
    rax = t266;

    // 0x1812a6274: shl rax, 0x2c
    rax = t267;

    // 0x1812a6282: and r9, rcx
    r9 = t268;

    // 0x1812a6285: or r9, rax
    r9 = t269;

    // 0x1812a6288: mov rax, qword ptr [rbp - 0x30]
    rax = v13135;

    // 0x1812a628f: mov rdi, rax
    rdi = v14643;

    // 0x1812a6297: mov rsi, r14
    rsi = v13832;

    // 0x1812a62a0: mov r10, rdi
    r10 = v14650;

    // 0x1812a62ab: mov rdi, qword ptr [rbp - 8]
    rdi = v13093;

    // 0x1812a62b7: mov rax, qword ptr [rbp - 0x38]
    rax = v13115;

    // 0x1812a62d5: sub r9, qword ptr [rbp - 0x98]
    r9 = t270;

    // 0x1812a62dc: sub r9, r8
    r9 = t271;

    // 0x1812a62f2: mov r8, rcx
    r8 = v14698;

    // 0x1812a6303: mov r9, r8
    r9 = v14830;

    // 0x1812a6362: mov r14, rsi
    r14 = v15003;

    // 0x1812a63e4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v14870;

    // 0x1812a63e8: mov r11, qword ptr [rbp - 0x60]
    r11 = v14807;

    // 0x1812a6441: mov rdi, qword ptr [rbp - 8]
    rdi = v14700;

    // 0x1812a6450: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14898;

    // 0x1812a6470: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14983;

    // 0x1812a649c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v15003;

    // 0x1812a6505: mov r15, qword ptr [rbp - 0x90]
    r15 = v13071;

    // 0x1812a6519: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15366;

    // 0x1812a6546: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13135;

    // 0x1812a654d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v14720;

    // 0x1812a6557: mov rax, qword ptr [rbp - 0x28]
    rax = v14650;

    // 0x1812a655e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v14891;

    // 0x1812a6565: mov r11, rax
    r11 = v15781;

    // 0x1812a6585: mov rax, qword ptr [rbp - 0x110]
    rax = v14830;

    // 0x1812a6593: mov rbx, rdi
    rbx = v15842;

    // 0x1812a65e3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13115;

    // 0x1812a6625: or r12, r8
    r12 = v16121;

    // 0x1812a6639: or r12, r9
    r12 = v16135;

    // 0x1812a6646: mov r8, r12
    r8 = v16151;

    // 0x1812a6649: xor r8, rsi
    r8 = v16158;

    // 0x1812a6650: mov rcx, r8
    rcx = v16169;

    // 0x1812a6657: mov rdx, r8
    rdx = v16169;

    // 0x1812a666b: mov rbx, r12
    rbx = v16151;

    // 0x1812a666e: xor rbx, r9
    rbx = v16198;

    // 0x1812a6675: mov rcx, rbx
    rcx = v16209;

    // 0x1812a667c: mov r14, rbx
    r14 = v16209;

    // 0x1812a66ae: mov r9, r12
    r9 = v16151;

    // 0x1812a66b1: xor r9, r8
    r9 = v16276;

    // 0x1812a66b8: mov rcx, r9
    rcx = v16287;

    // 0x1812a66bf: mov rbx, r9
    rbx = v16287;

    // 0x1812a66ed: xor r12, rsi
    r12 = v16350;

    // 0x1812a66f4: mov rcx, r12
    rcx = v16359;

    // 0x1812a66fb: mov r9, r12
    r9 = v16359;

    // 0x1812a6734: imul rax, qword ptr [rbp - 0x48]
    rax = t272;

    // 0x1812a6739: add rax, qword ptr [rbp - 0xa8]
    rax = t273;

    // 0x1812a6740: mov rdx, rax
    rdx = v16462;

    // 0x1812a674d: mov rax, qword ptr [rbp - 0xb8]
    rax = v12553;

    // 0x1812a6754: mov r9, rax
    r9 = v16474;

    // 0x1812a6757: xor r9, r8
    r9 = v16472;

    // 0x1812a675e: mov rcx, r9
    rcx = v16485;

    // 0x1812a6765: mov rsi, r9
    rsi = v16485;

    // 0x1812a6779: mov rbx, rax
    rbx = v16474;

    // 0x1812a677c: mov r11, rax
    r11 = v16474;

    // 0x1812a677f: xor rbx, r10
    rbx = v16514;

    // 0x1812a6786: mov rcx, rbx
    rcx = v16527;

    // 0x1812a678d: mov rax, rbx
    rax = v16527;

    // 0x1812a67bf: mov r8, r11
    r8 = v16518;

    // 0x1812a67c2: xor r8, rsi
    r8 = v16594;

    // 0x1812a67c9: mov rcx, r8
    rcx = v16605;

    // 0x1812a67d0: mov r10, r8
    r10 = v16605;

    // 0x1812a67f1: mov r12, qword ptr [rbp - 0x50]
    r12 = v11763;

    // 0x1812a67f5: imul rdx, r12
    rdx = v16470;

    // 0x1812a6810: mov r13, qword ptr [rbp - 0xa0]
    r13 = v13041;

    // 0x1812a6817: imul r8, r13
    r8 = v16682;

    // 0x1812a682e: mov r10, r11
    r10 = v16518;

    // 0x1812a6831: mov rdx, r11
    rdx = v16518;

    // 0x1812a6834: xor r10, r9
    r10 = v16712;

    // 0x1812a683b: mov rcx, r10
    rcx = v16725;

    // 0x1812a6842: mov rbx, r10
    rbx = v16725;

    // 0x1812a686a: mov r11, r9
    r11 = v16789;

    // 0x1812a6877: mov r10, rdx
    r10 = v16716;

    // 0x1812a687a: xor r10, r9
    r10 = v16793;

    // 0x1812a6881: mov rcx, r10
    rcx = v16804;

    // 0x1812a6888: mov rbx, r10
    rbx = v16804;

    // 0x1812a68b6: mov rax, rdx
    rax = v16716;

    // 0x1812a68b9: xor rax, r10
    rax = v16868;

    // 0x1812a68c0: mov rcx, rax
    rcx = v16879;

    // 0x1812a68c7: mov r9, rax
    r9 = v16879;

    // 0x1812a68de: mov r14, rdx
    r14 = v16716;

    // 0x1812a68e1: xor r14, rbx
    r14 = v16915;

    // 0x1812a68e8: mov rcx, r14
    rcx = v16926;

    // 0x1812a68ef: mov rax, r14
    rax = v16926;

    // 0x1812a6911: mov rbx, rdx
    rbx = v16716;

    // 0x1812a6914: xor rbx, r10
    rbx = v16977;

    // 0x1812a691b: mov rcx, rbx
    rcx = v16988;

    // 0x1812a6922: mov r14, rbx
    r14 = v16988;

    // 0x1812a695a: imul r13, r9
    r13 = v17053;

    // 0x1812a696c: sub r13, rsi
    r13 = v17055;

    // 0x1812a697c: mov r9, qword ptr [rbp - 0xf8]
    r9 = v12159;

    // 0x1812a6986: mov r9, r12
    r9 = v16661;

    // 0x1812a699b: or rdi, rbx
    rdi = v17131;

    // 0x1812a69a2: imul r14, rdi
    r14 = v17092;

    // 0x1812a69b6: mov r15, rdx
    r15 = v16716;

    // 0x1812a69b9: xor r15, rdi
    r15 = v17175;

    // 0x1812a69c0: mov rcx, r15
    rcx = v17186;

    // 0x1812a69c7: mov r10, r15
    r10 = v17186;

    // 0x1812a69ee: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13526;

    // 0x1812a69f5: mov rdi, qword ptr [rbp - 0x118]
    rdi = v14446;

    // 0x1812a69fc: lea rcx, [rdi + rcx]
    rcx = t274;

    // 0x1812a6a00: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16663;

    // 0x1812a6a04: mov r15, qword ptr [rdi + rcx]
    r15 = v4018;

    // 0x1812a6a16: mov rdi, rdx
    rdi = v16716;

    // 0x1812a6a19: xor rdi, r10
    rdi = v17269;

    // 0x1812a6a20: mov rcx, rdi
    rcx = v17280;

    // 0x1812a6a27: mov rdx, rdi
    rdx = v17280;

    // 0x1812a6a45: mov rcx, rdx
    rcx = v17340;

    // 0x1812a6a4f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13373;

    // 0x1812a6a6d: sub r13, rax
    r13 = v17369;

    // 0x1812a6a84: add r8, rsi
    r8 = v17417;

    // 0x1812a6a8a: add r8, rax
    r8 = v17433;

    // 0x1812a6aa1: imul rcx, rdx
    rcx = v17409;

    // 0x1812a6aac: mov eax, r15d
    rax = t275;

    // 0x1812a6ab4: mov rcx, rax
    rcx = v17496;

    // 0x1812a6ab7: or rcx, rsi
    rcx = t276;

    // 0x1812a6aba: neg rcx
    rcx = t277;

    // 0x1812a6abd: lea rdi, [rax + rcx]
    rdi = t278;

    // 0x1812a6ac1: add rdi, 0x1ff
    rdi = t279;

    // 0x1812a6ac8: add rax, rsi
    rax = t280;

    // 0x1812a6ad0: setb cl
    rcx = t281;

    // 0x1812a6add: and rdi, rdx
    rdi = t282;

    // 0x1812a6ae3: sbb ecx, 0
    rcx = t283;

    // 0x1812a6ae6: shl rcx, 0x22
    rcx = t284;

    // 0x1812a6aea: or rcx, rdi
    rcx = t285;

    // 0x1812a6aed: mov edi, dword ptr [rbp - 0x20]
    rdi = t286;

    // 0x1812a6af0: mov rax, rdi
    rax = v17593;

    // 0x1812a6af3: or rax, rsi
    rax = t287;

    // 0x1812a6af6: add rsi, rdi
    rsi = t288;

    // 0x1812a6af9: neg rax
    rax = t289;

    // 0x1812a6afc: lea r8, [rdi + rax]
    r8 = t290;

    // 0x1812a6b00: add r8, 0x1ff
    r8 = t291;

    // 0x1812a6b0d: seta r9b
    r9 = t292;

    // 0x1812a6b11: and r8, rdx
    r8 = t293;

    // 0x1812a6b17: sbb r9d, 0
    r9 = t294;

    // 0x1812a6b1b: shl r9, 0x22
    r9 = t295;

    // 0x1812a6b1f: or r9, r8
    r9 = t296;

    // 0x1812a6b22: sub r9, rcx
    r9 = t297;

    // 0x1812a6b25: imul r9, qword ptr [rbp - 0xe8]
    r9 = v17685;

    // 0x1812a6b2d: add r9, rcx
    r9 = t298;

    // 0x1812a6b30: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13041;

    // 0x1812a6b37: or rcx, r11
    rcx = v17705;

    // 0x1812a6b3e: mov r11, qword ptr [rbp - 0x160]
    r11 = v11681;

    // 0x1812a6b45: sub r11, r9
    r11 = t299;

    // 0x1812a6b48: mov r12, r11
    r12 = v17727;

    // 0x1812a6b4b: imul r12, rcx
    r12 = v17735;

    // 0x1812a6b54: mov ecx, r15d
    rcx = t300;

    // 0x1812a6b57: or ecx, ebx
    rcx = t301;

    // 0x1812a6b59: lea edi, [r15 + rbx]
    rdi = t302;

    // 0x1812a6b62: and edi, eax
    rdi = t303;

    // 0x1812a6b64: neg ecx
    rcx = t304;

    // 0x1812a6b66: lea r8d, [r15 + rcx]
    r8 = t305;

    // 0x1812a6b6a: add r8d, 0x1ff
    r8 = t306;

    // 0x1812a6b71: and r8d, eax
    r8 = t307;

    // 0x1812a6b7d: setb cl
    rcx = t308;

    // 0x1812a6b86: seta r14b
    r14 = t309;

    // 0x1812a6b8a: mov edi, ecx
    rdi = t310;

    // 0x1812a6b8c: sub edi, r14d
    rdi = t311;

    // 0x1812a6b8f: mov r13, rdi
    r13 = v17836;

    // 0x1812a6b92: shl r13, 0x16
    r13 = t312;

    // 0x1812a6b96: or r8, r13
    r8 = t313;

    // 0x1812a6b99: mov eax, r15d
    rax = t314;

    // 0x1812a6b9c: shr eax, 0x16
    rax = t315;

    // 0x1812a6ba2: mov r10d, ecx
    r10 = t316;

    // 0x1812a6ba5: add r10d, eax
    r10 = t317;

    // 0x1812a6ba8: sete r13b
    r13 = t318;

    // 0x1812a6bac: and r13d, ecx
    r13 = t319;

    // 0x1812a6bb4: seta cl
    rcx = t320;

    // 0x1812a6bb9: add eax, r14d
    rax = t321;

    // 0x1812a6bbc: sete dil
    rdi = t322;

    // 0x1812a6bc0: and edi, r14d
    rdi = t323;

    // 0x1812a6bc3: or edi, ecx
    rdi = t324;

    // 0x1812a6bc5: sub r13d, edi
    r13 = t325;

    // 0x1812a6bc8: shl r13, 0x2c
    r13 = t326;

    // 0x1812a6bd6: and r8, r10
    r8 = t327;

    // 0x1812a6bd9: sub r8, r9
    r8 = t328;

    // 0x1812a6bdc: add r8, r13
    r8 = t329;

    // 0x1812a6bdf: sub r8, r12
    r8 = t330;

    // 0x1812a6be2: imul r8, qword ptr [rbp - 8]
    r8 = v17992;

    // 0x1812a6be7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13454;

    // 0x1812a6beb: mov eax, esi
    rax = t331;

    // 0x1812a6bed: or eax, ebx
    rax = t332;

    // 0x1812a6bef: lea ecx, [rsi + rbx]
    rcx = t333;

    // 0x1812a6bf2: and ecx, edx
    rcx = t334;

    // 0x1812a6bf4: neg eax
    rax = t335;

    // 0x1812a6bf6: lea r14d, [rsi + rax]
    r14 = t336;

    // 0x1812a6bfa: add r14d, 0x1ff
    r14 = t337;

    // 0x1812a6c01: and r14d, edx
    r14 = t338;

    // 0x1812a6c08: setb dl
    rdx = t339;

    // 0x1812a6c10: seta bl
    rbx = t340;

    // 0x1812a6c13: mov ecx, edx
    rcx = t341;

    // 0x1812a6c15: sub ecx, ebx
    rcx = t342;

    // 0x1812a6c17: mov rdi, rcx
    rdi = v18095;

    // 0x1812a6c1a: shl rdi, 0x16
    rdi = t343;

    // 0x1812a6c1e: or r14, rdi
    r14 = t344;

    // 0x1812a6c21: mov rsi, qword ptr [rbp - 0x120]
    rsi = v14484;

    // 0x1812a6c28: and esi, 0x3ff
    rsi = t345;

    // 0x1812a6c31: mov edi, edx
    rdi = t346;

    // 0x1812a6c33: add edi, esi
    rdi = t347;

    // 0x1812a6c35: sete r13b
    r13 = t348;

    // 0x1812a6c39: and r13d, edx
    r13 = t349;

    // 0x1812a6c40: seta al
    rax = t350;

    // 0x1812a6c45: add esi, ebx
    rsi = t351;

    // 0x1812a6c47: sete cl
    rcx = t352;

    // 0x1812a6c4a: and ecx, ebx
    rcx = t353;

    // 0x1812a6c4c: or ecx, eax
    rcx = t354;

    // 0x1812a6c4e: sub r13d, ecx
    r13 = t355;

    // 0x1812a6c51: shl r13, 0x2c
    r13 = t356;

    // 0x1812a6c55: and r14, r10
    r14 = t357;

    // 0x1812a6c58: sub r14, r9
    r14 = t358;

    // 0x1812a6c5b: add r14, r13
    r14 = t359;

    // 0x1812a6c5e: sub r14, r12
    r14 = t360;

    // 0x1812a6c61: sub r14, r8
    r14 = t361;

    // 0x1812a6c64: add r8, r12
    r8 = t362;

    // 0x1812a6c67: sub r11, r8
    r11 = t363;

    // 0x1812a6c6a: add r8, r9
    r8 = t364;

    // 0x1812a6c6d: mov r13, qword ptr [rbp - 0x38]
    r13 = v17131;

    // 0x1812a6c71: imul r14, r13
    r14 = v18256;

    // 0x1812a6c75: sub r11, r14
    r11 = t365;

    // 0x1812a6c78: add r8, r14
    r8 = t366;

    // 0x1812a6c7b: mov r12, qword ptr [rbp - 0x50]
    r12 = v17459;

    // 0x1812a6c7f: or r12, qword ptr [rbp - 0x48]
    r12 = v18310;

    // 0x1812a6c83: imul r11, r12
    r11 = v18294;

    // 0x1812a6c87: add r8, r11
    r8 = t367;

    // 0x1812a6c8a: mov r9, qword ptr [rbp - 0x178]
    r9 = v11707;

    // 0x1812a6c91: mov rcx, qword ptr [rbp - 0x158]
    rcx = v12526;

    // 0x1812a6c98: sub r9, rcx
    r9 = t368;

    // 0x1812a6c9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17707;

    // 0x1812a6c9f: mov rax, rdx
    rax = v18343;

    // 0x1812a6ca2: imul rax, r9
    rax = v18335;

    // 0x1812a6ca6: mov rsi, qword ptr [rbp - 0x168]
    rsi = v11836;

    // 0x1812a6cad: sub rsi, rcx
    rsi = t369;

    // 0x1812a6cb0: add rcx, rax
    rcx = t370;

    // 0x1812a6cb3: sub rsi, rax
    rsi = t371;

    // 0x1812a6cb6: sub r9, rax
    r9 = t372;

    // 0x1812a6cb9: imul rsi, qword ptr [rbp - 0x18]
    rsi = v18369;

    // 0x1812a6cbe: add rcx, rsi
    rcx = t373;

    // 0x1812a6cc1: sub r9, rsi
    r9 = t374;

    // 0x1812a6cc4: imul r9, r12
    r9 = v18397;

    // 0x1812a6cc8: add r9, rcx
    r9 = t375;

    // 0x1812a6ccb: mov rax, qword ptr [rbp - 0x140]
    rax = v13970;

    // 0x1812a6cd2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v13951;

    // 0x1812a6cd9: add rax, rcx
    rax = v18419;

    // 0x1812a6cf4: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13917;

    // 0x1812a6d05: or rcx, rax
    rcx = v18439;

    // 0x1812a6d08: mov rsi, qword ptr [rbp - 0x128]
    rsi = v14072;

    // 0x1812a6d13: add rsi, qword ptr [rbp - 0x150]
    rsi = v14044;

    // 0x1812a6d1d: mov r14, qword ptr [rbp - 0xe8]
    r14 = v14426;

    // 0x1812a6d24: imul rsi, r14
    rsi = v18495;

    // 0x1812a6d2b: mov rax, qword ptr [rbp - 0x28]
    rax = v15781;

    // 0x1812a6d2f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14891;

    // 0x1812a6d39: mov rcx, qword ptr [rbp - 0x180]
    rcx = v11720;

    // 0x1812a6d40: sub rcx, rsi
    rcx = t376;

    // 0x1812a6d43: mov rbx, rcx
    rbx = v18533;

    // 0x1812a6d46: mov rdi, rcx
    rdi = v18533;

    // 0x1812a6d49: imul rbx, rdx
    rbx = v18541;

    // 0x1812a6d5a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15857;

    // 0x1812a6d67: or rax, rcx
    rax = v18551;

    // 0x1812a6d6d: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10792;

    // 0x1812a6d74: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17476;

    // 0x1812a6d83: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v16017;

    // 0x1812a6d9e: or rax, rcx
    rax = v18654;

    // 0x1812a6da1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15949;

    // 0x1812a6da9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v15892;

    // 0x1812a6db0: or rdx, rcx
    rdx = v18684;

    // 0x1812a6dc0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v16072;

    // 0x1812a6dcb: add rdx, rcx
    rdx = v18704;

    // 0x1812a6dce: mov rcx, rax
    rcx = v18668;

    // 0x1812a6dd4: sub rcx, rbx
    rcx = t377;

    // 0x1812a6dd7: imul rcx, qword ptr [rbp - 8]
    rcx = v18737;

    // 0x1812a6ddc: sub rdx, rbx
    rdx = t378;

    // 0x1812a6ddf: sub rdx, rcx
    rdx = t379;

    // 0x1812a6de2: add rcx, rbx
    rcx = t380;

    // 0x1812a6de5: sub rdi, rcx
    rdi = t381;

    // 0x1812a6de8: add rcx, rsi
    rcx = t382;

    // 0x1812a6deb: imul rdx, r13
    rdx = v18757;

    // 0x1812a6def: sub rdi, rdx
    rdi = t383;

    // 0x1812a6df2: add rcx, rdx
    rcx = t384;

    // 0x1812a6df5: imul rdi, r12
    rdi = v18793;

    // 0x1812a6df9: add rcx, rdi
    rcx = t385;

    // 0x1812a6e03: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v12159;

    // 0x1812a6e12: mov rdx, r15
    rdx = v17265;

    // 0x1812a6e15: shr rdx, cl
    rdx = t386;

    // 0x1812a6e18: mov r11, qword ptr [rbp - 0x20]
    r11 = v13454;

    // 0x1812a6e1c: shr r11, cl
    r11 = t387;

    // 0x1812a6e26: add r11, rdx
    r11 = v18853;

    // 0x1812a6e29: mov r9, qword ptr [rbp - 0x190]
    r9 = v11849;

    // 0x1812a6e30: sub r9, r11
    r9 = t388;

    // 0x1812a6e33: mov r10, qword ptr [rbp - 0x198]
    r10 = v11888;

    // 0x1812a6e3a: mov r13, qword ptr [rbp - 0x170]
    r13 = v12487;

    // 0x1812a6e52: mov r8, qword ptr [rbp - 0x40]
    r8 = v17707;

    // 0x1812a6e56: imul r14, r8
    r14 = v18913;

    // 0x1812a6e5a: imul r8, r9
    r8 = v18891;

    // 0x1812a6e5e: mov rdx, rsi
    rdx = v18832;

    // 0x1812a6e69: shr r15, cl
    r15 = t389;

    // 0x1812a6e6c: sub r15, r11
    r15 = t390;

    // 0x1812a6e6f: sub r15, r8
    r15 = t391;

    // 0x1812a6e72: mov rdi, qword ptr [rbp - 8]
    rdi = v17106;

    // 0x1812a6e76: imul r15, rdi
    r15 = v18959;

    // 0x1812a6e7a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13454;

    // 0x1812a6e7e: shr rdx, cl
    rdx = t392;

    // 0x1812a6e81: sub rdx, r11
    rdx = t393;

    // 0x1812a6e84: sub rdx, r8
    rdx = t394;

    // 0x1812a6e87: sub rdx, r15
    rdx = t395;

    // 0x1812a6e8a: add r15, r8
    r15 = t396;

    // 0x1812a6e8d: mov rcx, r9
    rcx = v18891;

    // 0x1812a6e90: sub rcx, r15
    rcx = t397;

    // 0x1812a6e93: add r15, r11
    r15 = t398;

    // 0x1812a6e96: mov rsi, qword ptr [rbp - 0x38]
    rsi = v17131;

    // 0x1812a6e9a: imul rdx, rsi
    rdx = v18998;

    // 0x1812a6e9e: sub rcx, rdx
    rcx = t399;

    // 0x1812a6ea1: add r15, rdx
    r15 = t400;

    // 0x1812a6ea4: imul rcx, r12
    rcx = v19038;

    // 0x1812a6ea8: add r15, rcx
    r15 = t401;

    // 0x1812a6eab: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10792;

    // 0x1812a6ebc: mov rcx, rbx
    rcx = v19079;

    // 0x1812a6ec2: add rax, rcx
    rax = v18668;

    // 0x1812a6ec5: add rcx, qword ptr [rbp - 0xb8]
    rcx = v12553;

    // 0x1812a6ecf: imul rax, rdi
    rax = v19097;

    // 0x1812a6ed6: mov rdx, rsi
    rdx = v19032;

    // 0x1812a6ed9: imul rcx, rsi
    rcx = v19125;

    // 0x1812a6ee7: mov rsi, r12
    rsi = v18312;

    // 0x1812a6efa: imul rdx, rsi
    rdx = v19175;

    // 0x1812a6f1a: mov r12, r8
    r12 = v19066;

    // 0x1812a6f27: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v11875;

    // 0x1812a6f36: add rdx, rdi
    rdx = v19210;

    // 0x1812a6f47: add r14, rax
    r14 = v19121;

    // 0x1812a6f4d: add r14, rbx
    r14 = v19155;

    // 0x1812a6f68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v17311;

    // 0x1812a6f7a: sub rcx, rax
    rcx = v19298;

    // 0x1812a6f7d: add rax, qword ptr [rbp - 0x100]
    rax = v11668;

    // 0x1812a6f91: mov r9, qword ptr [rbp - 0x50]
    r9 = v17459;

    // 0x1812a6f95: imul rcx, r9
    rcx = v19300;

    // 0x1812a6fb5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v13041;

    // 0x1812a6fbc: imul r8, rsi
    r8 = v19355;

    // 0x1812a6fd1: imul rsi, rax
    rsi = v19377;

    // 0x1812a6fea: sub rsi, rax
    rsi = v19379;

    // 0x1812a6ffa: imul rcx, qword ptr [rbp - 0x18]
    rcx = v19407;

    // 0x1812a7013: sub rsi, rdx
    rsi = v19419;

    // 0x1812a7016: mov rdi, rsi
    rdi = v19441;

    // 0x1812a7026: imul rsi, r9
    rsi = v19453;

    // 0x1812a702a: add rax, r8
    rax = v19369;

    // 0x1812a7030: add rax, rdx
    rax = v19473;

    // 0x1812a704e: pop rbp
    rbp = v11641;

    // 0x1815162f6: mov rbp, rsp
    rbp = v19528;

    // 0x1815162f9: sub rsp, 0x228
    rsp = 0x7fff001fec08;

    // 0x181516300: mov r9, qword ptr [r12 + 0xc0]
    r9 = v10872;

    // 0x181516308: mov rdi, qword ptr [r12 + 0x170]
    rdi = v19263;

    // 0x18151631a: mov rax, r9
    rax = v19550;

    // 0x181516320: mov rbx, rax
    rbx = v19558;

    // 0x181516333: mov rsi, r9
    rsi = v19550;

    // 0x181516343: mov r14, rsi
    r14 = v19584;

    // 0x18151635a: mov r11, rdi
    r11 = v19552;

    // 0x18151637a: add r13, r10
    r13 = v19636;

    // 0x18151637d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v19332;

    // 0x181516399: mov rdx, r8
    rdx = v19728;

    // 0x1815163bd: mov rcx, r9
    rcx = v19550;

    // 0x1815163c6: imul r8, rdx
    r8 = v19772;

    // 0x18151642a: mov rsi, rcx
    rsi = v19883;

    // 0x18151644a: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18151645e: add rcx, rsi
    rcx = v19891;

    // 0x18151648f: mov rbx, rcx
    rbx = v19998;

    // 0x181516492: mov r14, rcx
    r14 = v19998;

    // 0x181516495: xor rbx, r11
    rbx = v20000;

    // 0x18151649c: mov rcx, rbx
    rcx = v20013;

    // 0x1815164a3: mov rdx, rbx
    rdx = v20013;

    // 0x1815164c9: mov r11, r14
    r11 = v20004;

    // 0x1815164cc: xor r11, rsi
    r11 = v20078;

    // 0x1815164d3: mov rcx, r11
    rcx = v20089;

    // 0x1815164da: mov rbx, r11
    rbx = v20089;

    // 0x1815164f1: mov rax, rdx
    rax = v20074;

    // 0x181516511: mov rdx, r14
    rdx = v20004;

    // 0x181516518: mov rbx, r14
    rbx = v20004;

    // 0x18151651b: xor rbx, r11
    rbx = v20165;

    // 0x181516522: mov rcx, rbx
    rcx = v20189;

    // 0x181516529: mov r14, rbx
    r14 = v20189;

    // 0x18151655f: mov rbx, rdx
    rbx = v20167;

    // 0x181516562: xor rbx, r11
    rbx = v20266;

    // 0x181516569: mov rcx, rbx
    rcx = v20277;

    // 0x181516570: mov r14, rbx
    r14 = v20277;

    // 0x18151659d: mov rsi, qword ptr [r12]
    rsi = v18607;

    // 0x1815165a8: mov rsi, qword ptr [r12 + 8]
    rsi = v10807;

    // 0x1815165b4: mov rsi, qword ptr [r12 + 0x38]
    rsi = v18323;

    // 0x1815165c0: mov rsi, qword ptr [r12 + 0x78]
    rsi = v18409;

    // 0x1815165cc: mov rsi, qword ptr [r12 + 0x80]
    rsi = v18813;

    // 0x1815165db: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1815165ea: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v19058;

    // 0x1815165f9: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v19191;

    // 0x181516608: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v10909;

    // 0x181516617: mov rsi, qword ptr [r12 + 0x120]
    rsi = v19220;

    // 0x181516626: mov rsi, qword ptr [r12 + 0x138]
    rsi = v11068;

    // 0x181516653: mov rax, qword ptr [r12 + 0x178]
    rax = v11267;

    // 0x181516689: mov r13, qword ptr [rbp - 0x78]
    r13 = v19667;

    // 0x181516691: add r13, r10
    r13 = v20129;

    // 0x1815166ca: mov r10, rdx
    r10 = v20545;

    // 0x1815166cd: xor r10, rsi
    r10 = v20637;

    // 0x1815166d4: mov rcx, r10
    rcx = v20648;

    // 0x1815166db: mov rax, r10
    rax = v20648;

    // 0x1815166ef: mov rbx, rdx
    rbx = v20545;

    // 0x1815166f2: xor rbx, r11
    rbx = v20677;

    // 0x1815166f9: mov rcx, rbx
    rcx = v20688;

    // 0x181516700: mov r14, rbx
    r14 = v20688;

    // 0x181516732: mov r11, rdx
    r11 = v20545;

    // 0x181516735: xor r11, r10
    r11 = v20755;

    // 0x18151673c: mov rcx, r11
    rcx = v20766;

    // 0x181516743: mov rbx, r11
    rbx = v20766;

    // 0x18151676e: mov rbx, rdx
    rbx = v20545;

    // 0x181516771: xor rbx, r11
    rbx = v20822;

    // 0x181516778: mov rcx, rbx
    rcx = v20833;

    // 0x18151677f: mov r14, rbx
    r14 = v20833;

    // 0x1815167a3: mov r14, qword ptr [rbp - 0x80]
    r14 = v19658;

    // 0x1815167b1: mov r15, rdx
    r15 = v20545;

    // 0x1815167b4: mov rax, rdx
    rax = v20545;

    // 0x1815167bb: mov rdx, rax
    rdx = v20915;

    // 0x1815167cf: mov rax, r15
    rax = v20911;

    // 0x1815167d9: mov rax, r15
    rax = v20911;

    // 0x1815167e7: sub rsi, r15
    rsi = v20974;

    // 0x18151680b: mov rax, r15
    rax = v20911;

    // 0x18151681a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v19550;

    // 0x181516821: mov r10, r9
    r10 = v21083;

    // 0x181516824: mov rdx, qword ptr [rbp - 0x20]
    rdx = v20049;

    // 0x18151682e: sub r10, r13
    r10 = v21097;

    // 0x181516852: imul rdi, rax
    rdi = v20629;

    // 0x181516860: mov rax, r10
    rax = v21176;

    // 0x18151686a: sub rax, r13
    rax = v21180;

    // 0x18151686d: lea rcx, [rdx + r13]
    rcx = v21087;

    // 0x181516871: mov r11, qword ptr [rbp - 0x110]
    r11 = v19728;

    // 0x181516878: imul r8, r11
    r8 = v21168;

    // 0x1815168a3: mov rbx, qword ptr [rbp - 0x118]
    rbx = v19584;

    // 0x1815168af: mov r9, qword ptr [rax + rcx]
    r9 = v17311;

    // 0x1815168ba: mov rsi, rdx
    rsi = v21277;

    // 0x1815168c7: mov rdx, r9
    rdx = v21268;

    // 0x1815168cd: add rdx, rdx
    rdx = v21290;

    // 0x1815168d0: add rax, r9
    rax = v21286;

    // 0x1815168d3: mov rcx, rax
    rcx = v21305;

    // 0x1815168d6: sub rax, rdx
    rax = v21305;

    // 0x1815168dd: mov rdx, r15
    rdx = v21323;

    // 0x1815168f5: mov r8, r10
    r8 = v21176;

    // 0x1815168fb: sub r8, rdx
    r8 = v21363;

    // 0x1815168fe: imul r8, r11
    r8 = v21371;

    // 0x181516909: mov r10, r9
    r10 = v21268;

    // 0x181516912: mov rdx, r9
    rdx = v21268;

    // 0x181516919: mov r8, r9
    r8 = v21268;

    // 0x181516955: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v19550;

    // 0x181516966: mov rcx, qword ptr [rbp - 0x120]
    rcx = v19558;

    // 0x181516970: mov rdi, rbx
    rdi = v21256;

    // 0x18151699a: mov rax, rcx
    rax = v21606;

    // 0x1815169a0: mov r14, rbx
    r14 = v21565;

    // 0x1815169aa: mov rsi, r15
    rsi = v21323;

    // 0x1815169b4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v20560;

    // 0x1815169b8: mov rcx, rbx
    rcx = v21668;

    // 0x1815169bf: add rcx, rax
    rcx = v21626;

    // 0x1815169c2: mov r15, rcx
    r15 = v21676;

    // 0x1815169d2: add rcx, rcx
    rcx = v21688;

    // 0x1815169df: add rax, r9
    rax = v21703;

    // 0x1815169e2: mov rsi, rax
    rsi = v21705;

    // 0x1815169e5: sub rax, rcx
    rax = v21705;

    // 0x1815169e8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v19658;

    // 0x181516a01: sub rcx, r15
    rcx = v21742;

    // 0x181516a04: imul rcx, r11
    rcx = v21750;

    // 0x181516a4e: add rax, rdx
    rax = v21841;

    // 0x181516a5c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v20049;

    // 0x181516a79: mov rsi, rbx
    rsi = v21668;

    // 0x181516a7c: or rsi, rcx
    rsi = v21921;

    // 0x181516a7f: imul rsi, rax
    rsi = v21904;

    // 0x181516a8a: mov r12, r9
    r12 = v21268;

    // 0x181516a94: mov rax, r9
    rax = v21268;

    // 0x181516aae: add rcx, r9
    rcx = v21993;

    // 0x181516ac6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v20911;

    // 0x181516ad7: mov r13, r14
    r13 = v22051;

    // 0x181516ade: mov rdi, r13
    rdi = v22060;

    // 0x181516ae1: sub rdi, r14
    rdi = v22067;

    // 0x181516ae4: sub rdi, r14
    rdi = v22069;

    // 0x181516ae7: mov r15, qword ptr [rbp - 0x40]
    r15 = v20939;

    // 0x181516afc: mov rcx, rbx
    rcx = v22096;

    // 0x181516aff: sub rcx, r15
    rcx = v22103;

    // 0x181516b02: sub rcx, r15
    rcx = v22105;

    // 0x181516b05: sub r13, r14
    r13 = v22060;

    // 0x181516b08: mov rax, r13
    rax = v22121;

    // 0x181516b0f: mov r10, rcx
    r10 = v22113;

    // 0x181516b16: add r10, rdi
    r10 = v22077;

    // 0x181516b19: mov r8, r10
    r8 = v22147;

    // 0x181516b1c: add r10, rax
    r10 = v22131;

    // 0x181516b3d: mov rax, r10
    rax = v22157;

    // 0x181516b4c: add r10, rax
    r10 = v22231;

    // 0x181516b52: sub rbx, r15
    rbx = v22096;

    // 0x181516b55: mov rdx, r13
    rdx = v22121;

    // 0x181516b60: mov rax, rbx
    rax = v22248;

    // 0x181516b67: mov r9, qword ptr [rbp - 0xb8]
    r9 = v20915;

    // 0x181516b85: add rbx, r13
    rbx = v22121;

    // 0x181516b88: add rbx, r11
    rbx = v22290;

    // 0x181516b8b: add rbx, rdx
    rbx = v22258;

    // 0x181516b8e: add rax, rcx
    rax = v22265;

    // 0x181516b91: add rax, rbx
    rax = v22327;

    // 0x181516b94: mov rcx, qword ptr [rbp - 0x88]
    rcx = v20911;

    // 0x181516ba5: sub rax, rcx
    rax = v22343;

    // 0x181516ba8: mov rdi, rcx
    rdi = v22360;

    // 0x181516baf: sub rax, rcx
    rax = v22367;

    // 0x181516bb2: mov r13, qword ptr [rbp - 0x50]
    r13 = v22213;

    // 0x181516bc9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20939;

    // 0x181516c4a: or rax, r13
    rax = v22387;

    // 0x181516c57: mov rsi, rax
    rsi = v22636;

    // 0x181516c5a: xor rsi, rdx
    rsi = v22643;

    // 0x181516c61: mov rcx, rsi
    rcx = v22654;

    // 0x181516c68: mov r10, rsi
    r10 = v22654;

    // 0x181516c7c: mov r8, rax
    r8 = v22636;

    // 0x181516c7f: xor r8, rdi
    r8 = v22683;

    // 0x181516c86: mov rcx, r8
    rcx = v22694;

    // 0x181516c8d: mov r9, r8
    r9 = v22694;

    // 0x181516cbf: mov rdi, rax
    rdi = v22636;

    // 0x181516cc2: xor rdi, rsi
    rdi = v22761;

    // 0x181516cc9: mov rcx, rdi
    rcx = v22772;

    // 0x181516cd0: mov r8, rdi
    r8 = v22772;

    // 0x181516cfe: xor rax, rdx
    rax = v22835;

    // 0x181516d05: mov rcx, rax
    rcx = v22844;

    // 0x181516d0c: mov rdi, rax
    rdi = v22844;

    // 0x181516d50: imul rax, qword ptr [rbp - 0x58]
    rax = v22167;

    // 0x181516d58: mov rsi, qword ptr [rbp - 0x100]
    rsi = v21954;

    // 0x181516d5f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20049;

    // 0x181516d67: mov rcx, qword ptr [rbp - 0x18]
    rcx = v21180;

    // 0x181516d6e: mov r12, qword ptr [rbp - 0x110]
    r12 = v19728;

    // 0x181516d79: add rdx, rax
    rdx = v22968;

    // 0x181516d80: sub rcx, rax
    rcx = v22972;

    // 0x181516d93: mov rax, r8
    rax = v23028;

    // 0x181516d96: mov rdi, qword ptr [rbp - 0x88]
    rdi = v20911;

    // 0x181516d9d: sub rax, rdi
    rax = v23030;

    // 0x181516da0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v19550;

    // 0x181516dbf: mov r13, qword ptr [rbp - 0x118]
    r13 = v19584;

    // 0x181516ddb: add r11, rax
    r11 = v23034;

    // 0x181516dde: mov rbx, qword ptr [rbp - 0x80]
    rbx = v19658;

    // 0x181516ded: mov rcx, r8
    rcx = v23116;

    // 0x181516df0: sub rcx, rdi
    rcx = v23118;

    // 0x181516df3: sub rcx, r11
    rcx = v23120;

    // 0x181516df6: add r11, rdi
    r11 = v23032;

    // 0x181516df9: imul rcx, r12
    rcx = v23128;

    // 0x181516e01: mov rax, qword ptr [rbp - 0x30]
    rax = v21649;

    // 0x181516e0d: mov rcx, r8
    rcx = v23116;

    // 0x181516e17: sub rcx, rax
    rcx = v23178;

    // 0x181516e1a: imul rcx, r12
    rcx = v23186;

    // 0x181516e42: mov rdi, qword ptr [rbp - 0x60]
    rdi = v20004;

    // 0x181516e46: xor rdi, rdx
    rdi = v23241;

    // 0x181516e4d: mov rcx, rdi
    rcx = v23252;

    // 0x181516e54: mov rsi, rdi
    rsi = v23252;

    // 0x181516e88: add r14, rax
    r14 = v23323;

    // 0x181516e98: mov r10, qword ptr [rbp - 0x140]
    r10 = v20519;

    // 0x181516e9f: mov rsi, r10
    rsi = v23343;

    // 0x181516ea2: xor rsi, rdx
    rsi = t402;

    // 0x181516ea5: imul rsi, rdx
    rsi = t403;

    // 0x181516ea9: mov rcx, rsi
    rcx = v23354;

    // 0x181516eac: shr rcx, 0x3c
    rcx = t404;

    // 0x181516eb0: mov rax, rsi
    rax = v23354;

    // 0x181516eb3: shr rax, 0x20
    rax = t405;

    // 0x181516eb7: shr rax, cl
    rax = t406;

    // 0x181516ec4: mov r8, r10
    r8 = v23343;

    // 0x181516ec7: xor r8, rdi
    r8 = t407;

    // 0x181516eca: imul r8, rdi
    r8 = t408;

    // 0x181516ece: mov rcx, r8
    rcx = v23394;

    // 0x181516ed1: shr rcx, 0x3c
    rcx = t409;

    // 0x181516ed5: mov r15, r8
    r15 = v23394;

    // 0x181516ed8: shr r15, 0x20
    r15 = t410;

    // 0x181516edc: shr r15, cl
    r15 = t411;

    // 0x181516edf: xor rax, rsi
    rax = t412;

    // 0x181516ee2: imul rax, rdx
    rax = t413;

    // 0x181516ee6: xor r15, r8
    r15 = t414;

    // 0x181516ee9: imul r15, rdi
    r15 = t415;

    // 0x181516f10: sub rsi, rdx
    rsi = v23483;

    // 0x181516f13: imul rsi, r12
    rsi = v23491;

    // 0x181516f3b: mov r13, rbx
    r13 = v23110;

    // 0x181516f3e: xor r15, rax
    r15 = t416;

    // 0x181516f4e: setne r8b
    r8 = t417;

    // 0x181516f63: mov rsi, r10
    rsi = v23343;

    // 0x181516f66: xor rsi, rdx
    rsi = t418;

    // 0x181516f69: imul rsi, rdx
    rsi = t419;

    // 0x181516f6d: mov rcx, rsi
    rcx = v23577;

    // 0x181516f70: shr rcx, 0x3c
    rcx = t420;

    // 0x181516f74: mov rdi, rsi
    rdi = v23577;

    // 0x181516f77: shr rdi, 0x20
    rdi = t421;

    // 0x181516f7b: shr rdi, cl
    rdi = t422;

    // 0x181516f7e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v21284;

    // 0x181516f85: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v21346;

    // 0x181516f8c: add rcx, rbx
    rcx = v23606;

    // 0x181516f8f: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v21379;

    // 0x181516f96: mov r9, qword ptr [rbp - 0xe0]
    r9 = v21509;

    // 0x181516fa1: xor rdi, rsi
    rdi = t423;

    // 0x181516fa4: imul rdi, rdx
    rdi = t424;

    // 0x181516fa8: xor rdi, rax
    rdi = t425;

    // 0x181516fb8: setne bl
    rbx = t426;

    // 0x181516fcb: mov rsi, r10
    rsi = v23343;

    // 0x181516fce: xor rsi, rdx
    rsi = t427;

    // 0x181516fd1: imul rsi, rdx
    rsi = t428;

    // 0x181516fd5: mov rcx, rsi
    rcx = v23678;

    // 0x181516fd8: shr rcx, 0x3c
    rcx = t429;

    // 0x181516fdc: mov rdi, rsi
    rdi = v23678;

    // 0x181516fdf: shr rdi, 0x20
    rdi = t430;

    // 0x181516fe3: shr rdi, cl
    rdi = t431;

    // 0x181516fe6: xor rdi, rsi
    rdi = t432;

    // 0x181516fe9: imul rdi, rdx
    rdi = t433;

    // 0x181516fed: xor rdi, rax
    rdi = t434;

    // 0x181516ff0: mov edx, ebx
    rdx = t435;

    // 0x181516ff2: or dl, r8b
    rdx = t436;

    // 0x181517002: setne bl
    rbx = t437;

    // 0x181517015: mov r9, qword ptr [rbp - 0x138]
    r9 = v20428;

    // 0x18151701c: mov rdi, r9
    rdi = v23753;

    // 0x18151701f: xor rdi, rsi
    rdi = t438;

    // 0x181517022: imul rdi, rsi
    rdi = t439;

    // 0x181517026: mov rcx, rdi
    rcx = v23764;

    // 0x181517029: shr rcx, 0x3c
    rcx = t440;

    // 0x18151702d: mov rax, rdi
    rax = v23764;

    // 0x181517030: shr rax, 0x20
    rax = t441;

    // 0x181517034: shr rax, cl
    rax = t442;

    // 0x181517046: xor rax, rdi
    rax = t443;

    // 0x181517049: imul rax, rsi
    rax = t444;

    // 0x181517057: mov rdi, r9
    rdi = v23753;

    // 0x18151705a: xor rdi, rsi
    rdi = t445;

    // 0x18151705d: imul rdi, rsi
    rdi = t446;

    // 0x181517061: mov rcx, rdi
    rcx = v23840;

    // 0x181517064: shr rcx, 0x3c
    rcx = t447;

    // 0x181517068: mov r15, rdi
    r15 = v23840;

    // 0x18151706b: shr r15, 0x20
    r15 = t448;

    // 0x18151706f: shr r15, cl
    r15 = t449;

    // 0x181517072: xor r15, rdi
    r15 = t450;

    // 0x181517075: imul r15, rsi
    r15 = t451;

    // 0x181517079: or dl, bl
    rdx = t452;

    // 0x18151707b: movzx ecx, dl
    rcx = t453;

    // 0x181517090: mov rbx, qword ptr [rbp - 0x10]
    rbx = v23308;

    // 0x181517094: sub rbx, r14
    rbx = v23924;

    // 0x1815170a1: add r13, rbx
    r13 = v23934;

    // 0x1815170a8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v19709;

    // 0x1815170b2: mov r14, rcx
    r14 = v23957;

    // 0x1815170b9: xor r15, rax
    r15 = t454;

    // 0x1815170c9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v21565;

    // 0x1815170d0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v21725;

    // 0x1815170d7: lea rdx, [rdx + rcx]
    rdx = v23994;

    // 0x1815170db: sete r8b
    r8 = t455;

    // 0x1815170e6: movabs rsi, 0x68b566527144e9c7
    rsi = 0x68b566527144e9c7;

    // 0x1815170f0: mov r10, r9
    r10 = v23753;

    // 0x1815170f3: mov rdi, r9
    rdi = v23753;

    // 0x1815170f6: xor rdi, rsi
    rdi = t456;

    // 0x1815170f9: imul rdi, rsi
    rdi = t457;

    // 0x1815170fd: mov rcx, rdi
    rcx = v24019;

    // 0x181517100: shr rcx, 0x3c
    rcx = t458;

    // 0x181517104: mov r15, rdi
    r15 = v24019;

    // 0x181517107: shr r15, 0x20
    r15 = t459;

    // 0x18151710b: shr r15, cl
    r15 = t460;

    // 0x18151710e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v21758;

    // 0x181517115: mov r9, qword ptr [rbp - 0xf0]
    r9 = v21881;

    // 0x181517120: xor r15, rdi
    r15 = t461;

    // 0x181517123: imul r15, rsi
    r15 = t462;

    // 0x181517127: xor r15, rax
    r15 = t463;

    // 0x18151712a: movabs rcx, 0x2f6215fd106804ef
    rcx = 0x2f6215fd106804ef;

    // 0x181517137: sete r9b
    r9 = t464;

    // 0x1803d96ce: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1803d96d3;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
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
    *(uint8_t*)0x7fff001fee7f = t472;
    *(uint8_t*)0x7fff001fee7e = t473;
    *(uint8_t*)0x7fff001fee7d = t474;
    *(uint8_t*)0x7fff001fee7c = t475;
    *(uint8_t*)0x7fff001fee7b = t476;
    *(uint8_t*)0x7fff001fee7a = t477;
    *(uint8_t*)0x7fff001fee79 = t478;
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
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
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
    *(uint8_t*)0x7fff001feebf = t486;
    *(uint8_t*)0x7fff001feebe = t487;
    *(uint8_t*)0x7fff001feebd = t488;
    *(uint8_t*)0x7fff001feebc = t489;
    *(uint8_t*)0x7fff001feebb = t490;
    *(uint8_t*)0x7fff001feeba = t491;
    *(uint8_t*)0x7fff001feeb9 = t492;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t493;
    *(uint8_t*)0x7fff001feec6 = t494;
    *(uint8_t*)0x7fff001feec5 = t495;
    *(uint8_t*)0x7fff001feec4 = t496;
    *(uint8_t*)0x7fff001feec3 = t497;
    *(uint8_t*)0x7fff001feec2 = t498;
    *(uint8_t*)0x7fff001feec1 = t499;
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
    *(uint8_t*)0x7fff001feee7 = t500;
    *(uint8_t*)0x7fff001feee6 = t501;
    *(uint8_t*)0x7fff001feee5 = t502;
    *(uint8_t*)0x7fff001feee4 = t503;
    *(uint8_t*)0x7fff001feee3 = t504;
    *(uint8_t*)0x7fff001feee2 = t505;
    *(uint8_t*)0x7fff001feee1 = t506;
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
    *(uint8_t*)0x7fff001feeff = t507;
    *(uint8_t*)0x7fff001feefe = t508;
    *(uint8_t*)0x7fff001feefd = t509;
    *(uint8_t*)0x7fff001feefc = t510;
    *(uint8_t*)0x7fff001feefb = t511;
    *(uint8_t*)0x7fff001feefa = t512;
    *(uint8_t*)0x7fff001feef9 = t513;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t514;
    *(uint8_t*)0x7fff001fef0e = t515;
    *(uint8_t*)0x7fff001fef0d = t516;
    *(uint8_t*)0x7fff001fef0c = t517;
    *(uint8_t*)0x7fff001fef0b = t518;
    *(uint8_t*)0x7fff001fef0a = t519;
    *(uint8_t*)0x7fff001fef09 = t520;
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
    *(uint8_t*)0x7fff001fef37 = t521;
    *(uint8_t*)0x7fff001fef36 = t522;
    *(uint8_t*)0x7fff001fef35 = t523;
    *(uint8_t*)0x7fff001fef34 = t524;
    *(uint8_t*)0x7fff001fef33 = t525;
    *(uint8_t*)0x7fff001fef32 = t526;
    *(uint8_t*)0x7fff001fef31 = t527;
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
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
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
    *(uint8_t*)0x7fff001fef7f = t535;
    *(uint8_t*)0x7fff001fef7e = t536;
    *(uint8_t*)0x7fff001fef7d = t537;
    *(uint8_t*)0x7fff001fef7c = t538;
    *(uint8_t*)0x7fff001fef7b = t539;
    *(uint8_t*)0x7fff001fef7a = t540;
    *(uint8_t*)0x7fff001fef79 = t541;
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
    *(uint8_t*)0x7fff001fefbf = t542;
    *(uint8_t*)0x7fff001fefbe = t543;
    *(uint8_t*)0x7fff001fefbd = t544;
    *(uint8_t*)0x7fff001fefbc = t545;
    *(uint8_t*)0x7fff001fefbb = t546;
    *(uint8_t*)0x7fff001fefba = t547;
    *(uint8_t*)0x7fff001fefb9 = t548;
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

    // 0x1803d96dd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c9bd68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c9bd79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18171cb38: push rbp
    *(uint8_t*)0x7fff001fee37 = t542;
    *(uint8_t*)0x7fff001fee36 = t543;
    *(uint8_t*)0x7fff001fee35 = t544;
    *(uint8_t*)0x7fff001fee34 = t545;
    *(uint8_t*)0x7fff001fee33 = t546;
    *(uint8_t*)0x7fff001fee32 = t547;
    *(uint8_t*)0x7fff001fee31 = t548;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18171cb4b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x18171cb74: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x18171cb9d: mov qword ptr [rbp - 0x200], rcx
    *(uint64_t*)0x7fff001fec30 = v2855;

    // 0x18171cbbe: mov qword ptr [rbp - 0x1f0], rdi
    *(uint64_t*)0x7fff001fec40 = v2886;

    // 0x18171cbcc: mov qword ptr [rbp - 0x1e0], r8
    *(uint64_t*)0x7fff001fec50 = v2907;

    // 0x18171cbd6: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x18171cbe9: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v2944;

    // 0x18171cc00: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v2969;

    // 0x18171cc11: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x18171cc18: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v2996;

    // 0x18171cc22: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171cc28: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v3020;

    // 0x18171cc37: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v3050;

    // 0x18171cc8b: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x18171cd6b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3454;

    // 0x18171cd7d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe370800922661cab;

    // 0x18171cd90: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe370800922661cac;

    // 0x18171cdc0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3508;

    // 0x18171cdd0: cmp r8, rax
    *(bytes<0>*)<sym> = 0xae20ebdb91613805;

    // 0x18171cdd7: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3579;

    // 0x18171cdea: cmp r8, rax
    *(bytes<0>*)<sym> = 0xae20ebdb91613806;

    // 0x18171ce28: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3689;

    // 0x18171ce56: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3741;

    // 0x18171ce7f: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3787;

    // 0x18171ce8f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3806;

    // 0x18171cec3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8eedb93faaa7134c;

    // 0x18171cedb: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3910;

    // 0x18171cee6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t549;
    *(uint8_t*)0x7fff001fedf6 = t550;
    *(uint8_t*)0x7fff001fedf5 = t551;
    *(uint8_t*)0x7fff001fedf4 = t552;
    *(uint8_t*)0x7fff001fedf3 = t553;
    *(uint8_t*)0x7fff001fedf2 = t554;
    *(uint8_t*)0x7fff001fedf1 = t555;
    *(uint64_t*)0x7fff001fedf0 = v3923;

    // 0x18171ceee: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t556;
    *(uint8_t*)0x7fff001fedce = t557;
    *(uint8_t*)0x7fff001fedcd = t558;
    *(uint8_t*)0x7fff001fedcc = t559;
    *(uint8_t*)0x7fff001fedcb = t560;
    *(uint8_t*)0x7fff001fedca = t561;
    *(uint8_t*)0x7fff001fedc9 = t562;
    *(uint64_t*)0x7fff001fedc8 = v3936;

    // 0x18171cef6: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3949;

    // 0x18171cf09: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t563;
    *(uint8_t*)0x7fff001fedee = t564;
    *(uint8_t*)0x7fff001feded = t565;
    *(uint8_t*)0x7fff001fedec = t566;
    *(uint8_t*)0x7fff001fedeb = t567;
    *(uint8_t*)0x7fff001fedea = t568;
    *(uint8_t*)0x7fff001fede9 = t569;
    *(uint64_t*)0x7fff001fede8 = v3966;

    // 0x18171cf14: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t570;
    *(uint8_t*)0x7fff001fed6e = t571;
    *(uint8_t*)0x7fff001fed6d = t572;
    *(uint8_t*)0x7fff001fed6c = t573;
    *(uint8_t*)0x7fff001fed6b = t574;
    *(uint8_t*)0x7fff001fed6a = t575;
    *(uint8_t*)0x7fff001fed69 = t576;
    *(uint64_t*)0x7fff001fed68 = v3979;

    // 0x18171cf22: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t577;
    *(uint8_t*)0x7fff001fed8e = t578;
    *(uint8_t*)0x7fff001fed8d = t579;
    *(uint8_t*)0x7fff001fed8c = t580;
    *(uint8_t*)0x7fff001fed8b = t581;
    *(uint8_t*)0x7fff001fed8a = t582;
    *(uint8_t*)0x7fff001fed89 = t583;
    *(uint64_t*)0x7fff001fed88 = v3992;

    // 0x18171cf30: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t584;
    *(uint8_t*)0x7fff001fed4e = t585;
    *(uint8_t*)0x7fff001fed4d = t586;
    *(uint8_t*)0x7fff001fed4c = t587;
    *(uint8_t*)0x7fff001fed4b = t588;
    *(uint8_t*)0x7fff001fed4a = t589;
    *(uint8_t*)0x7fff001fed49 = t590;
    *(uint64_t*)0x7fff001fed48 = v4005;

    // 0x18171cf3e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t591;
    *(uint8_t*)0x7fff001fec7e = t592;
    *(uint8_t*)0x7fff001fec7d = t593;
    *(uint8_t*)0x7fff001fec7c = t594;
    *(uint8_t*)0x7fff001fec7b = t595;
    *(uint8_t*)0x7fff001fec7a = t596;
    *(uint8_t*)0x7fff001fec79 = t597;
    *(uint64_t*)0x7fff001fec78 = v4018;

    // 0x18171cf4c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t598;
    *(uint8_t*)0x7fff001fed66 = t599;
    *(uint8_t*)0x7fff001fed65 = t600;
    *(uint8_t*)0x7fff001fed64 = t601;
    *(uint8_t*)0x7fff001fed63 = t602;
    *(uint8_t*)0x7fff001fed62 = t603;
    *(uint8_t*)0x7fff001fed61 = t604;
    *(uint64_t*)0x7fff001fed60 = v4031;

    // 0x18171cf5a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t605;
    *(uint8_t*)0x7fff001fed2e = t606;
    *(uint8_t*)0x7fff001fed2d = t607;
    *(uint8_t*)0x7fff001fed2c = t608;
    *(uint8_t*)0x7fff001fed2b = t609;
    *(uint8_t*)0x7fff001fed2a = t610;
    *(uint8_t*)0x7fff001fed29 = t611;
    *(uint64_t*)0x7fff001fed28 = v4044;

    // 0x18171cf76: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = t612;
    *(uint8_t*)0x7fff001fec26 = t613;
    *(uint8_t*)0x7fff001fec25 = t614;
    *(uint8_t*)0x7fff001fec24 = t615;
    *(uint8_t*)0x7fff001fec23 = t616;
    *(uint8_t*)0x7fff001fec22 = t617;
    *(uint8_t*)0x7fff001fec21 = t618;
    *(uint64_t*)0x7fff001fec20 = v4061;

    // 0x18171cf8b: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v4076;

    // 0x18171cf98: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3908;

    // 0x18171cfb1: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3609;

    // 0x18171cfeb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4209;

    // 0x18171d04f: movups xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x18171d077: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t619;
    *(uint8_t*)0x7fff001fedc6 = t620;
    *(uint8_t*)0x7fff001fedc5 = t621;
    *(uint8_t*)0x7fff001fedc4 = t622;
    *(uint8_t*)0x7fff001fedc3 = t623;
    *(uint8_t*)0x7fff001fedc2 = t624;
    *(uint8_t*)0x7fff001fedc1 = t625;
    *(uint64_t*)0x7fff001fedc0 = v4378;

    // 0x18171d1bd: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4744;

    // 0x18171d1cc: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4761;

    // 0x18171d1da: mov qword ptr [rbp - 0x208], rax
    *(uint64_t*)0x7fff001fec28 = v4778;

    // 0x18171d1e8: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v4795;

    // 0x18171d25b: mov qword ptr [rbp - 0x1e8], rdx
    *(uint64_t*)0x7fff001fec48 = v4907;

    // 0x18171d26c: mov qword ptr [rax + rdi], rdx
    *(uint64_t*)0x7fff001fece0 = v4907;

    // 0x18171d353: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5197;

    // 0x18171d37b: and edi, 0x11efd8e
    *(bytes<0>*)<sym> = t626;

    // 0x18171d387: cmp rcx, rdx
    *(bytes<0>*)<sym> = t627;

    // 0x18171d38e: or r8d, edi
    *(bytes<0>*)<sym> = t628;

    // 0x18171d391: cmp rdx, rax
    *(bytes<0>*)<sym> = t629;

    // 0x18171d397: adc eax, 0
    *(bytes<0>*)<sym> = t630;

    // 0x18171d39a: sub eax, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x18171d39d: add eax, 0x8f7ec7
    *(bytes<0>*)<sym> = t632;

    // 0x18171d3a9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t633;
    *(uint8_t*)0x7fff001fee06 = t634;
    *(uint8_t*)0x7fff001fee05 = t635;
    *(uint8_t*)0x7fff001fee04 = t636;
    *(uint8_t*)0x7fff001fee03 = t637;
    *(uint8_t*)0x7fff001fee02 = t638;
    *(uint8_t*)0x7fff001fee01 = t639;
    *(uint64_t*)0x7fff001fee00 = v5336;

    // 0x18171d3b7: mov qword ptr [rsi + r15], rax
    *(uint64_t*)0x7fff001fecf0 = v5366;

    // 0x18171d4b0: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v5646;

    // 0x18171d4b9: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v5668;

    // 0x18171d501: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v5755;

    // 0x18171d54b: mov dword ptr [rcx + rax], r10d
    *(uint8_t*)0x7fff001fece3 = t640;
    *(uint8_t*)0x7fff001fece2 = t641;
    *(uint8_t*)0x7fff001fece1 = t642;
    *(uint32_t*)0x7fff001fece0 = t643;

    // 0x18171d552: mov qword ptr [rbp - 0x1a0], r11
    *(uint64_t*)0x7fff001fec90 = v5830;

    // 0x18171d631: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6071;

    // 0x18171d639: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6095;

    // 0x18171d65b: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v6129;

    // 0x18171d68a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6167;

    // 0x18171d696: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t644;
    *(uint8_t*)0x7fff001fee2f = t644;

    // 0x18171d6c2: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v6244;

    // 0x18171d6d6: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t645;
    *(uint8_t*)0x7fff001fec8e = t646;
    *(uint8_t*)0x7fff001fec8d = t647;
    *(uint8_t*)0x7fff001fec8c = t648;
    *(uint8_t*)0x7fff001fec8b = t649;
    *(uint8_t*)0x7fff001fec8a = t650;
    *(uint8_t*)0x7fff001fec89 = t651;
    *(uint64_t*)0x7fff001fec88 = v6273;

    // 0x18171d748: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v6404;

    // 0x18171d78e: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v6484;

    // 0x18171d7c7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6563;

    // 0x18171d7e8: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v4810;

    // 0x18171d820: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v6676;

    // 0x18171d857: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6740;

    // 0x18171d865: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v6769;

    // 0x18171d888: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v6811;

    // 0x18171d95f: mov qword ptr [rbp - 0x198], r12
    *(uint64_t*)0x7fff001fec98 = v7042;

    // 0x18171d9ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3050e0526cbbba1;

    // 0x18171d9ea: mov qword ptr [rbp - 0x190], r8
    *(uint64_t*)0x7fff001feca0 = v7214;

    // 0x18171da39: mov qword ptr [rbp - 0x188], r15
    *(uint64_t*)0x7fff001feca8 = v7196;

    // 0x18171da47: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7343;

    // 0x18171da60: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7374;

    // 0x18171da6a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7394;

    // 0x18171da86: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t652;
    *(uint8_t*)0x7fff001fedae = t653;
    *(uint8_t*)0x7fff001fedad = t654;
    *(uint8_t*)0x7fff001fedac = t655;
    *(uint8_t*)0x7fff001fedab = t656;
    *(uint8_t*)0x7fff001fedaa = t657;
    *(uint8_t*)0x7fff001feda9 = t658;
    *(uint64_t*)0x7fff001feda8 = v7439;

    // 0x18171daa5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7481;

    // 0x18171dac1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7519;

    // 0x18171dae0: movzx edx, word ptr [rsi + rdx]
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x18171daf7: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7580;

    // 0x18171dc0f: sub esi, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x18171dc11: add esi, 0x2cf9914d
    *(bytes<0>*)<sym> = t662;

    // 0x18171dc22: neg ebx
    *(bytes<0>*)<sym> = t663;

    // 0x18171dc2a: and ebx, r8d
    *(bytes<0>*)<sym> = t664;

    // 0x18171dc33: sub r9d, edx
    *(bytes<0>*)<sym> = t665;

    // 0x18171dc36: and r9d, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x18171dc3c: shr r8d, 0xe
    *(bytes<0>*)<sym> = t667;

    // 0x18171dc42: test ebx, ebx
    *(bytes<0>*)<sym> = v7967;

    // 0x18171dc47: add r8d, edx
    *(bytes<0>*)<sym> = t668;

    // 0x18171dc4a: cmp r9w, bx
    *(bytes<0>*)<sym> = t669;

    // 0x18171dc55: neg ebx
    *(bytes<0>*)<sym> = t670;

    // 0x18171dc69: cmp bx, r8w
    *(bytes<0>*)<sym> = t671;

    // 0x18171dc75: movzx edx, dl
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x18171dc78: and edx, edi
    *(bytes<0>*)<sym> = t674;

    // 0x18171dc7a: imul edx, esi
    *(bytes<0>*)<sym> = t675;

    // 0x18171dc7d: add ecx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x18171dc7f: add ecx, 0xd3066eb3
    *(bytes<0>*)<sym> = t677;

    // 0x18171dc9c: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t678;
    *(uint8_t*)0x7fff001fee06 = t679;
    *(uint8_t*)0x7fff001fee05 = t680;
    *(uint8_t*)0x7fff001fee04 = t681;
    *(uint8_t*)0x7fff001fee03 = t682;
    *(uint8_t*)0x7fff001fee02 = t683;
    *(uint8_t*)0x7fff001fee01 = t684;
    *(uint64_t*)0x7fff001fee00 = v8185;

    // 0x18171dd4e: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171dd5b: cmp r8, r10
    *(bytes<0>*)<sym> = v8355;

    // 0x18171dda7: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t685;
    *(uint8_t*)0x7fff001fedee = t686;
    *(uint8_t*)0x7fff001feded = t687;
    *(uint8_t*)0x7fff001fedec = t688;
    *(uint8_t*)0x7fff001fedeb = t689;
    *(uint8_t*)0x7fff001fedea = t690;
    *(uint8_t*)0x7fff001fede9 = t691;
    *(uint64_t*)0x7fff001fede8 = v8531;

    // 0x18171de24: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171de2e: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171de6c: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171de73: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171de89: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171de96: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171df27: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t692;
    *(uint8_t*)0x7fff001fedb6 = t693;
    *(uint8_t*)0x7fff001fedb5 = t694;
    *(uint8_t*)0x7fff001fedb4 = t695;
    *(uint8_t*)0x7fff001fedb3 = t696;
    *(uint8_t*)0x7fff001fedb2 = t697;
    *(uint8_t*)0x7fff001fedb1 = t698;
    *(uint64_t*)0x7fff001fedb0 = v9088;

    // 0x18171df3d: mov eax, edx
    *(bytes<0>*)<sym> = t699;

    // 0x18171df53: movzx esi, al
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x18171df56: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t702;
    *(uint8_t*)0x7fff001fede6 = t703;
    *(uint8_t*)0x7fff001fede5 = t704;
    *(uint8_t*)0x7fff001fede4 = t705;
    *(uint8_t*)0x7fff001fede3 = t706;
    *(uint8_t*)0x7fff001fede2 = t707;
    *(uint8_t*)0x7fff001fede1 = t708;
    *(uint64_t*)0x7fff001fede0 = v9160;

    // 0x18171df7b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t709;
    *(uint8_t*)0x7fff001fed76 = t710;
    *(uint8_t*)0x7fff001fed75 = t711;
    *(uint8_t*)0x7fff001fed74 = t712;
    *(uint8_t*)0x7fff001fed73 = t713;
    *(uint8_t*)0x7fff001fed72 = t714;
    *(uint8_t*)0x7fff001fed71 = t715;
    *(uint64_t*)0x7fff001fed70 = v9216;

    // 0x18171dfd2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9306;

    // 0x18171dff4: cmp rax, qword ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x18171e068: cmp rax, qword ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = v9441;

    // 0x18171e072: adc edx, dword ptr [rbp - 0x200]
    *(bytes<0>*)<sym> = t716;

    // 0x18171e07a: shr eax, 0x1c
    *(bytes<0>*)<sym> = t717;

    // 0x18171e07d: and eax, 1
    *(bytes<0>*)<sym> = t718;

    // 0x18171e197: movzx ecx, r9b
    *(bytes<0>*)<sym> = t719;
    *(bytes<0>*)<sym> = t720;

    // 0x18171e19f: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t721;

    // 0x18171e1e6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t722;
    *(uint8_t*)0x7fff001fed4e = t723;
    *(uint8_t*)0x7fff001fed4d = t724;
    *(uint8_t*)0x7fff001fed4c = t725;
    *(uint8_t*)0x7fff001fed4b = t726;
    *(uint8_t*)0x7fff001fed4a = t727;
    *(uint8_t*)0x7fff001fed49 = t728;
    *(uint64_t*)0x7fff001fed48 = v9961;

    // 0x18171e296: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10183;

    // 0x18171e2ee: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171e2f6: test r15d, r15d
    *(bytes<0>*)<sym> = 0x1ffffc00;

    // 0x18171e31e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171e325: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18171e332: test eax, eax
    *(bytes<0>*)<sym> = 0x1ffcffff;

    // 0x18171e454: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v10794;

    // 0x18171e45f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t729;
    *(uint8_t*)0x7fff001fee4e = t730;
    *(uint8_t*)0x7fff001fee4d = t731;
    *(uint8_t*)0x7fff001fee4c = t732;
    *(uint8_t*)0x7fff001fee4b = t733;
    *(uint8_t*)0x7fff001fee4a = t734;
    *(uint8_t*)0x7fff001fee49 = t735;
    *(uint64_t*)0x7fff001fee48 = v10807;

    // 0x18171e468: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t736;
    *(uint8_t*)0x7fff001fee7e = t737;
    *(uint8_t*)0x7fff001fee7d = t738;
    *(uint8_t*)0x7fff001fee7c = t739;
    *(uint8_t*)0x7fff001fee7b = t740;
    *(uint8_t*)0x7fff001fee7a = t741;
    *(uint8_t*)0x7fff001fee79 = t742;
    *(uint64_t*)0x7fff001fee78 = v10820;

    // 0x18171e471: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t743;
    *(uint8_t*)0x7fff001feebe = t744;
    *(uint8_t*)0x7fff001feebd = t745;
    *(uint8_t*)0x7fff001feebc = t746;
    *(uint8_t*)0x7fff001feebb = t747;
    *(uint8_t*)0x7fff001feeba = t748;
    *(uint8_t*)0x7fff001feeb9 = t749;
    *(uint64_t*)0x7fff001feeb8 = v10833;

    // 0x18171e47a: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t750;
    *(uint8_t*)0x7fff001feec6 = t751;
    *(uint8_t*)0x7fff001feec5 = t752;
    *(uint8_t*)0x7fff001feec4 = t753;
    *(uint8_t*)0x7fff001feec3 = t754;
    *(uint8_t*)0x7fff001feec2 = t755;
    *(uint8_t*)0x7fff001feec1 = t756;
    *(uint64_t*)0x7fff001feec0 = v10846;

    // 0x18171e489: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t757;
    *(uint8_t*)0x7fff001feefe = t758;
    *(uint8_t*)0x7fff001feefd = t759;
    *(uint8_t*)0x7fff001feefc = t760;
    *(uint8_t*)0x7fff001feefb = t761;
    *(uint8_t*)0x7fff001feefa = t762;
    *(uint8_t*)0x7fff001feef9 = t763;
    *(uint64_t*)0x7fff001feef8 = v10859;

    // 0x18171e495: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10872;

    // 0x18171e4a4: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t764;
    *(uint8_t*)0x7fff001fef0e = t765;
    *(uint8_t*)0x7fff001fef0d = t766;
    *(uint8_t*)0x7fff001fef0c = t767;
    *(uint8_t*)0x7fff001fef0b = t768;
    *(uint8_t*)0x7fff001fef0a = t769;
    *(uint8_t*)0x7fff001fef09 = t770;
    *(uint64_t*)0x7fff001fef08 = v10885;

    // 0x18171e4ac: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v10104;

    // 0x18171e4bb: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10909;

    // 0x18171e50e: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v11026;

    // 0x18171e532: mov qword ptr [r12 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t771;
    *(uint8_t*)0x7fff001fef7e = t772;
    *(uint8_t*)0x7fff001fef7d = t773;
    *(uint8_t*)0x7fff001fef7c = t774;
    *(uint8_t*)0x7fff001fef7b = t775;
    *(uint8_t*)0x7fff001fef7a = t776;
    *(uint8_t*)0x7fff001fef79 = t777;
    *(uint64_t*)0x7fff001fef78 = v11068;

    // 0x18171e5b9: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v11232;

    // 0x18171e5d9: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t778;
    *(uint8_t*)0x7fff001fefbe = t779;
    *(uint8_t*)0x7fff001fefbd = t780;
    *(uint8_t*)0x7fff001fefbc = t781;
    *(uint8_t*)0x7fff001fefbb = t782;
    *(uint8_t*)0x7fff001fefba = t783;
    *(uint8_t*)0x7fff001fefb9 = t784;
    *(uint64_t*)0x7fff001fefb8 = v11267;

    // 0x18171e65a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11388;

    // 0x1812a5967: push rbp
    *(uint8_t*)0x7fff001fee37 = t785;
    *(uint8_t*)0x7fff001fee36 = t786;
    *(uint8_t*)0x7fff001fee35 = t787;
    *(uint8_t*)0x7fff001fee34 = t788;
    *(uint8_t*)0x7fff001fee33 = t789;
    *(uint8_t*)0x7fff001fee32 = t790;
    *(uint8_t*)0x7fff001fee31 = t791;
    *(uint64_t*)0x7fff001fee30 = v11641;

    // 0x1812a5976: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v11668;

    // 0x1812a5982: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t792;
    *(uint8_t*)0x7fff001fecd6 = t793;
    *(uint8_t*)0x7fff001fecd5 = t794;
    *(uint8_t*)0x7fff001fecd4 = t795;
    *(uint8_t*)0x7fff001fecd3 = t796;
    *(uint8_t*)0x7fff001fecd2 = t797;
    *(uint8_t*)0x7fff001fecd1 = t798;
    *(uint64_t*)0x7fff001fecd0 = v11681;

    // 0x1812a598e: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v11694;

    // 0x1812a599a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t799;
    *(uint8_t*)0x7fff001fecbe = t800;
    *(uint8_t*)0x7fff001fecbd = t801;
    *(uint8_t*)0x7fff001fecbc = t802;
    *(uint8_t*)0x7fff001fecbb = t803;
    *(uint8_t*)0x7fff001fecba = t804;
    *(uint8_t*)0x7fff001fecb9 = t805;
    *(uint64_t*)0x7fff001fecb8 = v11707;

    // 0x1812a59a9: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t806;
    *(uint8_t*)0x7fff001fecb6 = t807;
    *(uint8_t*)0x7fff001fecb5 = t808;
    *(uint8_t*)0x7fff001fecb4 = t809;
    *(uint8_t*)0x7fff001fecb3 = t810;
    *(uint8_t*)0x7fff001fecb2 = t811;
    *(uint8_t*)0x7fff001fecb1 = t812;
    *(uint64_t*)0x7fff001fecb0 = v11720;

    // 0x1812a59d1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2a46bd43f111a6f4;

    // 0x1812a5a2b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t813;
    *(uint8_t*)0x7fff001fecce = t814;
    *(uint8_t*)0x7fff001feccd = t815;
    *(uint8_t*)0x7fff001feccc = t816;
    *(uint8_t*)0x7fff001feccb = t817;
    *(uint8_t*)0x7fff001fecca = t818;
    *(uint8_t*)0x7fff001fecc9 = t819;
    *(uint64_t*)0x7fff001fecc8 = v11836;

    // 0x1812a5a3a: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t820;
    *(uint8_t*)0x7fff001feca6 = t821;
    *(uint8_t*)0x7fff001feca5 = t822;
    *(uint8_t*)0x7fff001feca4 = t823;
    *(uint8_t*)0x7fff001feca3 = t824;
    *(uint8_t*)0x7fff001feca2 = t825;
    *(uint8_t*)0x7fff001feca1 = t826;
    *(uint64_t*)0x7fff001feca0 = v11849;

    // 0x1812a5a49: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v11862;

    // 0x1812a5a58: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v11875;

    // 0x1812a5a67: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v11888;

    // 0x1812a5a80: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fec70 = v11828;

    // 0x1812a5ad2: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fec70 = v11976;

    // 0x1812a5af7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v11763;

    // 0x1812a5b18: mov word ptr [rsi + rcx], ax
    *(uint16_t*)0x7fff001fec70 = 0xa86e;

    // 0x1812a5b4a: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v11765;

    // 0x1812a5b79: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12161;

    // 0x1812a5b93: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12194;

    // 0x1812a5c87: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v12159;

    // 0x1812a5c91: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v12487;

    // 0x1812a5ca5: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v12507;

    // 0x1812a5caf: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t827;
    *(uint8_t*)0x7fff001fecde = t828;
    *(uint8_t*)0x7fff001fecdd = t829;
    *(uint8_t*)0x7fff001fecdc = t830;
    *(uint8_t*)0x7fff001fecdb = t831;
    *(uint8_t*)0x7fff001fecda = t832;
    *(uint8_t*)0x7fff001fecd9 = t833;
    *(uint64_t*)0x7fff001fecd8 = v12526;

    // 0x1812a5cc9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v12557;

    // 0x1812a5cdd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12581;

    // 0x1812a5cf5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812a5cff: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5d3b: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v10792;

    // 0x1812a5e38: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v13041;

    // 0x1812a5e57: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13071;

    // 0x1812a5e6c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v13093;

    // 0x1812a5e72: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v13115;

    // 0x1812a5e80: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13135;

    // 0x1812a5e8a: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5ea7: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5eb6: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5ec8: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a5efc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13373;

    // 0x1812a5f37: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t834;
    *(uint8_t*)0x7fff001fee16 = t835;
    *(uint8_t*)0x7fff001fee15 = t836;
    *(uint8_t*)0x7fff001fee14 = t837;
    *(uint8_t*)0x7fff001fee13 = t838;
    *(uint8_t*)0x7fff001fee12 = t839;
    *(uint8_t*)0x7fff001fee11 = t840;
    *(uint64_t*)0x7fff001fee10 = v13454;

    // 0x1812a5f60: cmp ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t841;

    // 0x1812a5f66: adc edx, -1
    *(bytes<0>*)<sym> = t842;

    // 0x1812a5f73: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t843;
    *(uint8_t*)0x7fff001fed9e = t844;
    *(uint8_t*)0x7fff001fed9d = t845;
    *(uint8_t*)0x7fff001fed9c = t846;
    *(uint8_t*)0x7fff001fed9b = t847;
    *(uint8_t*)0x7fff001fed9a = t848;
    *(uint8_t*)0x7fff001fed99 = t849;
    *(uint64_t*)0x7fff001fed98 = v13526;

    // 0x1812a5f7d: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v12553;

    // 0x1812a5fdc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t850;
    *(uint8_t*)0x7fff001fee1e = t851;
    *(uint8_t*)0x7fff001fee1d = t852;
    *(uint8_t*)0x7fff001fee1c = t853;
    *(uint8_t*)0x7fff001fee1b = t854;
    *(uint8_t*)0x7fff001fee1a = t855;
    *(uint8_t*)0x7fff001fee19 = t856;
    *(uint64_t*)0x7fff001fee18 = v13675;

    // 0x1812a6027: cmp r15, r11
    *(bytes<0>*)<sym> = v13585;

    // 0x1812a605d: cmp r12, r11
    *(bytes<0>*)<sym> = v13705;

    // 0x1812a6068: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a607e: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13917;

    // 0x1812a6090: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v13951;

    // 0x1812a609b: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v13970;

    // 0x1812a60b3: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v13992;

    // 0x1812a60bc: cmp rdx, rcx
    *(bytes<0>*)<sym> = v13951;

    // 0x1812a60c2: mov dword ptr [rbp - 0xdc], ebx
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1812a60d3: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v14044;

    // 0x1812a60da: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a60e3: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v14072;

    // 0x1812a61f2: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v14426;

    // 0x1812a6208: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t857;
    *(uint8_t*)0x7fff001fed1e = t858;
    *(uint8_t*)0x7fff001fed1d = t859;
    *(uint8_t*)0x7fff001fed1c = t860;
    *(uint8_t*)0x7fff001fed1b = t861;
    *(uint8_t*)0x7fff001fed1a = t862;
    *(uint8_t*)0x7fff001fed19 = t863;
    *(uint64_t*)0x7fff001fed18 = v14446;

    // 0x1812a6218: lea r9d, [rcx + rax]
    *(bytes<0>*)<sym> = t864;

    // 0x1812a6221: and r9d, esi
    *(bytes<0>*)<sym> = t865;

    // 0x1812a622e: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t866;
    *(uint8_t*)0x7fff001fed16 = t867;
    *(uint8_t*)0x7fff001fed15 = t868;
    *(uint8_t*)0x7fff001fed14 = t869;
    *(uint8_t*)0x7fff001fed13 = t870;
    *(uint8_t*)0x7fff001fed12 = t871;
    *(uint8_t*)0x7fff001fed11 = t872;
    *(uint64_t*)0x7fff001fed10 = v14484;

    // 0x1812a6237: cmp r9d, eax
    *(bytes<0>*)<sym> = t873;

    // 0x1812a623d: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t874;

    // 0x1812a6240: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t875;

    // 0x1812a6256: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t876;

    // 0x1812a625f: and edi, ecx
    *(bytes<0>*)<sym> = t877;

    // 0x1812a6261: not edx
    *(bytes<0>*)<sym> = t878;

    // 0x1812a6265: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t879;

    // 0x1812a626e: or eax, edi
    *(bytes<0>*)<sym> = t880;

    // 0x1812a6270: add eax, esi
    *(bytes<0>*)<sym> = t881;

    // 0x1812a6272: dec eax
    *(bytes<0>*)<sym> = t882;

    // 0x1812a62a3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14650;

    // 0x1812a62b3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v14700;

    // 0x1812a62be: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v14720;

    // 0x1812a62d1: sub qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t883;
    *(uint8_t*)0x7fff001fedee = t884;
    *(uint8_t*)0x7fff001feded = t885;
    *(uint8_t*)0x7fff001fedec = t886;
    *(uint8_t*)0x7fff001fedeb = t887;
    *(uint8_t*)0x7fff001fedea = t888;
    *(uint8_t*)0x7fff001fede9 = t889;
    *(uint64_t*)0x7fff001fede8 = t272;

    // 0x1812a62df: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t890;
    *(uint8_t*)0x7fff001fed8e = t891;
    *(uint8_t*)0x7fff001fed8d = t892;
    *(uint8_t*)0x7fff001fed8c = t893;
    *(uint8_t*)0x7fff001fed8b = t894;
    *(uint8_t*)0x7fff001fed8a = t895;
    *(uint8_t*)0x7fff001fed89 = t896;
    *(uint64_t*)0x7fff001fed88 = v14788;

    // 0x1812a62e9: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v14807;

    // 0x1812a6306: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v14830;

    // 0x1812a630d: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1812a6318: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14870;

    // 0x1812a6325: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14898;

    // 0x1812a6334: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v14891;

    // 0x1812a633f: mov dword ptr [rbp - 0xd0], r15d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1812a634e: mov dword ptr [rbp - 0x80], r11d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1812a6358: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v14983;

    // 0x1812a6365: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v15003;

    // 0x1812a6375: mov dword ptr [rbp - 0xcc], esi
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1812a6385: mov dword ptr [rbp - 0xd8], ebx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1812a63a3: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a63a9: mov dword ptr [rbp - 0xc4], r9d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1812a63bd: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a63c4: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1812a63d8: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1812a6403: mov dword ptr [rbp - 0x78], edi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1812a6411: mov dword ptr [rbp - 0xd4], esi
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1812a6428: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6435: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a645a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v15366;

    // 0x1812a646c: shr dword ptr [rbp - 0x70], 0xb
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1812a6484: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1812a648e: mov dword ptr [rbp - 0xbc], esi
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1812a6496: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a64ac: cmp r13d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a64d4: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6524: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6529: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6535: cmp eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6568: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15781;

    // 0x1812a6577: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1812a657f: cmp dword ptr [rbp - 0xd8], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6596: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v15842;

    // 0x1812a659c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15857;

    // 0x1812a65ad: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v15892;

    // 0x1812a65c9: cmp edi, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a65d1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v15949;

    // 0x1812a65d7: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a65f0: cmp eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a65f9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v16017;

    // 0x1812a6602: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6607: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v16051;

    // 0x1812a660f: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v16072;

    // 0x1812a67f9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t897;
    *(uint8_t*)0x7fff001fee26 = t898;
    *(uint8_t*)0x7fff001fee25 = t899;
    *(uint8_t*)0x7fff001fee24 = t900;
    *(uint8_t*)0x7fff001fee23 = t901;
    *(uint8_t*)0x7fff001fee22 = t902;
    *(uint8_t*)0x7fff001fee21 = t903;
    *(uint64_t*)0x7fff001fee20 = v16663;

    // 0x1812a6863: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x364d813bf472761c;

    // 0x1812a6965: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v16833;

    // 0x1812a698c: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v17106;

    // 0x1812a6997: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v17131;

    // 0x1812a699e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v17144;

    // 0x1812a69eb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd2fc1b949e78f0e8;

    // 0x1812a6a37: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17311;

    // 0x1812a6a48: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v17340;

    // 0x1812a6a9d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v17459;

    // 0x1812a6aa8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17476;

    // 0x1812a6aac: mov eax, r15d
    *(bytes<0>*)<sym> = t904;

    // 0x1812a6acd: cmp rax, rsi
    *(bytes<0>*)<sym> = t905;

    // 0x1812a6ae0: cmp rax, rdi
    *(bytes<0>*)<sym> = t906;

    // 0x1812a6ae3: sbb ecx, 0
    *(bytes<0>*)<sym> = t907;

    // 0x1812a6aed: mov edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t908;

    // 0x1812a6b0a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t909;

    // 0x1812a6b14: cmp rsi, r8
    *(bytes<0>*)<sym> = t910;

    // 0x1812a6b17: sbb r9d, 0
    *(bytes<0>*)<sym> = t911;

    // 0x1812a6b3a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v17707;

    // 0x1812a6b54: mov ecx, r15d
    *(bytes<0>*)<sym> = t904;

    // 0x1812a6b57: or ecx, ebx
    *(bytes<0>*)<sym> = t912;

    // 0x1812a6b59: lea edi, [r15 + rbx]
    *(bytes<0>*)<sym> = t913;

    // 0x1812a6b62: and edi, eax
    *(bytes<0>*)<sym> = t914;

    // 0x1812a6b64: neg ecx
    *(bytes<0>*)<sym> = t915;

    // 0x1812a6b66: lea r8d, [r15 + rcx]
    *(bytes<0>*)<sym> = t916;

    // 0x1812a6b6a: add r8d, 0x1ff
    *(bytes<0>*)<sym> = t917;

    // 0x1812a6b71: and r8d, eax
    *(bytes<0>*)<sym> = t918;

    // 0x1812a6b7b: cmp edi, ebx
    *(bytes<0>*)<sym> = t919;

    // 0x1812a6b83: cmp r8d, edi
    *(bytes<0>*)<sym> = t920;

    // 0x1812a6b8a: mov edi, ecx
    *(bytes<0>*)<sym> = t921;

    // 0x1812a6b8c: sub edi, r14d
    *(bytes<0>*)<sym> = t922;

    // 0x1812a6b99: mov eax, r15d
    *(bytes<0>*)<sym> = t904;

    // 0x1812a6b9c: shr eax, 0x16
    *(bytes<0>*)<sym> = t923;

    // 0x1812a6ba2: mov r10d, ecx
    *(bytes<0>*)<sym> = t921;

    // 0x1812a6ba5: add r10d, eax
    *(bytes<0>*)<sym> = t924;

    // 0x1812a6bac: and r13d, ecx
    *(bytes<0>*)<sym> = t925;

    // 0x1812a6bb1: cmp edi, r10d
    *(bytes<0>*)<sym> = t926;

    // 0x1812a6bb9: add eax, r14d
    *(bytes<0>*)<sym> = t927;

    // 0x1812a6bc0: and edi, r14d
    *(bytes<0>*)<sym> = t928;

    // 0x1812a6bc3: or edi, ecx
    *(bytes<0>*)<sym> = t929;

    // 0x1812a6bc5: sub r13d, edi
    *(bytes<0>*)<sym> = t930;

    // 0x1812a6beb: mov eax, esi
    *(bytes<0>*)<sym> = t931;

    // 0x1812a6bed: or eax, ebx
    *(bytes<0>*)<sym> = t932;

    // 0x1812a6bef: lea ecx, [rsi + rbx]
    *(bytes<0>*)<sym> = t933;

    // 0x1812a6bf2: and ecx, edx
    *(bytes<0>*)<sym> = t934;

    // 0x1812a6bf4: neg eax
    *(bytes<0>*)<sym> = t935;

    // 0x1812a6bf6: lea r14d, [rsi + rax]
    *(bytes<0>*)<sym> = t936;

    // 0x1812a6bfa: add r14d, 0x1ff
    *(bytes<0>*)<sym> = t937;

    // 0x1812a6c01: and r14d, edx
    *(bytes<0>*)<sym> = t938;

    // 0x1812a6c06: cmp ecx, ebx
    *(bytes<0>*)<sym> = t939;

    // 0x1812a6c0d: cmp r14d, ecx
    *(bytes<0>*)<sym> = t940;

    // 0x1812a6c13: mov ecx, edx
    *(bytes<0>*)<sym> = t941;

    // 0x1812a6c15: sub ecx, ebx
    *(bytes<0>*)<sym> = t942;

    // 0x1812a6c28: and esi, 0x3ff
    *(bytes<0>*)<sym> = t943;

    // 0x1812a6c31: mov edi, edx
    *(bytes<0>*)<sym> = t941;

    // 0x1812a6c33: add edi, esi
    *(bytes<0>*)<sym> = t944;

    // 0x1812a6c39: and r13d, edx
    *(bytes<0>*)<sym> = t945;

    // 0x1812a6c3e: cmp ecx, edi
    *(bytes<0>*)<sym> = t946;

    // 0x1812a6c45: add esi, ebx
    *(bytes<0>*)<sym> = t947;

    // 0x1812a6c4a: and ecx, ebx
    *(bytes<0>*)<sym> = t948;

    // 0x1812a6c4c: or ecx, eax
    *(bytes<0>*)<sym> = t949;

    // 0x1812a6c4e: sub r13d, ecx
    *(bytes<0>*)<sym> = t950;

    // 0x1812a6ced: cmp rax, qword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = v18439;

    // 0x1812a6d54: cmp eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x29;

    // 0x1812a6d6a: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812a6d78: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd3;
    *(uint8_t*)0x7fff001fee46 = 0x56;
    *(uint8_t*)0x7fff001fee45 = 0x36;
    *(uint8_t*)0x7fff001fee44 = 0x63;
    *(uint8_t*)0x7fff001fee43 = 0xc;
    *(uint8_t*)0x7fff001fee42 = 0x6a;
    *(uint8_t*)0x7fff001fee41 = 0x4e;
    *(uint64_t*)0x7fff001fee40 = v18607;

    // 0x1812a6d7b: mov qword ptr [r10 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t951;
    *(uint8_t*)0x7fff001fee7e = t952;
    *(uint8_t*)0x7fff001fee7d = t953;
    *(uint8_t*)0x7fff001fee7c = t954;
    *(uint8_t*)0x7fff001fee7b = t955;
    *(uint8_t*)0x7fff001fee7a = t956;
    *(uint8_t*)0x7fff001fee79 = t957;
    *(uint64_t*)0x7fff001fee78 = v18323;

    // 0x1812a6d7f: mov qword ptr [r10 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t958;
    *(uint8_t*)0x7fff001feebe = t959;
    *(uint8_t*)0x7fff001feebd = t960;
    *(uint8_t*)0x7fff001feebc = t961;
    *(uint8_t*)0x7fff001feebb = t962;
    *(uint8_t*)0x7fff001feeba = t963;
    *(uint8_t*)0x7fff001feeb9 = t964;
    *(uint64_t*)0x7fff001feeb8 = v18409;

    // 0x1812a6dfc: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t965;
    *(uint8_t*)0x7fff001feec6 = t966;
    *(uint8_t*)0x7fff001feec5 = t967;
    *(uint8_t*)0x7fff001feec4 = t968;
    *(uint8_t*)0x7fff001feec3 = t969;
    *(uint8_t*)0x7fff001feec2 = t970;
    *(uint8_t*)0x7fff001feec1 = t971;
    *(uint64_t*)0x7fff001feec0 = v18813;

    // 0x1812a6eb2: mov qword ptr [r8 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t972;
    *(uint8_t*)0x7fff001fef0e = t973;
    *(uint8_t*)0x7fff001fef0d = t974;
    *(uint8_t*)0x7fff001fef0c = t975;
    *(uint8_t*)0x7fff001fef0b = t976;
    *(uint8_t*)0x7fff001fef0a = t977;
    *(uint8_t*)0x7fff001fef09 = t978;
    *(uint64_t*)0x7fff001fef08 = v19058;

    // 0x1812a6f13: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19191;

    // 0x1812a6f39: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v19220;

    // 0x1812a6f50: mov qword ptr [r8 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19263;

    // 0x1812a6f9c: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdd;
    *(uint8_t*)0x7fff001fefde = 0xe9;
    *(uint8_t*)0x7fff001fefdd = 0x92;
    *(uint8_t*)0x7fff001fefdc = 0x84;
    *(uint8_t*)0x7fff001fefdb = 0xc3;
    *(uint8_t*)0x7fff001fefda = 0xc0;
    *(uint8_t*)0x7fff001fefd9 = 0x2f;
    *(uint64_t*)0x7fff001fefd8 = v19332;

    // 0x1815162f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t979;
    *(uint8_t*)0x7fff001fee36 = t980;
    *(uint8_t*)0x7fff001fee35 = t981;
    *(uint8_t*)0x7fff001fee34 = t982;
    *(uint8_t*)0x7fff001fee33 = t983;
    *(uint8_t*)0x7fff001fee32 = t984;
    *(uint8_t*)0x7fff001fee31 = t985;
    *(uint64_t*)0x7fff001fee30 = v19523;

    // 0x181516323: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x3;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v19558;

    // 0x18151633d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3ff001ff000;

    // 0x181516346: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19584;

    // 0x18151635d: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19552;

    // 0x18151636e: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v19667;

    // 0x181516376: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19658;

    // 0x181516392: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x380f1065c0f03d94;

    // 0x18151639c: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19728;

    // 0x1815163d4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xeb0cf1e7c51b43d9;

    // 0x1815163d7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1815163e7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xeb0cf1e7c51b43da;

    // 0x1815163ea: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xdd;
    *(uint8_t*)0x7fff001feda6 = 0xe9;
    *(uint8_t*)0x7fff001feda5 = 0x92;
    *(uint8_t*)0x7fff001feda4 = 0x84;
    *(uint8_t*)0x7fff001feda3 = 0xc3;
    *(uint8_t*)0x7fff001feda2 = 0xc0;
    *(uint8_t*)0x7fff001feda1 = 0x2f;
    *(uint64_t*)0x7fff001feda0 = v19709;

    // 0x1815163f4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v19826;

    // 0x181516419: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v19863;

    // 0x18151642d: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0xc4;
    *(uint8_t*)0x7fff001fec26 = 0x1a;
    *(uint8_t*)0x7fff001fec25 = 0xf;
    *(uint8_t*)0x7fff001fec24 = 0x20;
    *(uint8_t*)0x7fff001fec23 = 0x76;
    *(uint8_t*)0x7fff001fec22 = 0x19;
    *(uint8_t*)0x7fff001fec21 = 0xca;
    *(uint64_t*)0x7fff001fec20 = v19883;

    // 0x18151644f: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint8_t*)0x7fff001fec0b = 0x7f;
    *(uint8_t*)0x7fff001fec0a = 0xff;
    *(uint8_t*)0x7fff001fec09 = 0xb6;
    *(uint64_t*)0x7fff001fec08 = v19920;

    // 0x181516461: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0xc4;
    *(uint8_t*)0x7fff001fec36 = 0x1a;
    *(uint8_t*)0x7fff001fec35 = 0xf;
    *(uint8_t*)0x7fff001fec34 = 0x20;
    *(uint8_t*)0x7fff001fec33 = 0x76;
    *(uint8_t*)0x7fff001fec32 = 0x19;
    *(uint8_t*)0x7fff001fec31 = 0xca;
    *(uint64_t*)0x7fff001fec30 = v19941;

    // 0x18151646f: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v19550;

    // 0x181516479: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xc8;

    // 0x1815164b4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v20049;

    // 0x181516500: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x59baa8f55250dc31;

    // 0x181516514: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v20004;

    // 0x18151653d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v20144;

    // 0x18151654e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x729bdd221b67e031;

    // 0x18151657d: mov dword ptr [rbp - 0x68], r15d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181516595: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5690ccb333c82ebe;

    // 0x1815165a1: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xd3;
    *(uint8_t*)0x7fff001fecd6 = 0x56;
    *(uint8_t*)0x7fff001fecd5 = 0x36;
    *(uint8_t*)0x7fff001fecd4 = 0x63;
    *(uint8_t*)0x7fff001fecd3 = 0xc;
    *(uint8_t*)0x7fff001fecd2 = 0x6a;
    *(uint8_t*)0x7fff001fecd1 = 0x4e;
    *(uint64_t*)0x7fff001fecd0 = v20350;

    // 0x1815165ad: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t986;
    *(uint8_t*)0x7fff001fec6e = t987;
    *(uint8_t*)0x7fff001fec6d = t988;
    *(uint8_t*)0x7fff001fec6c = t989;
    *(uint8_t*)0x7fff001fec6b = t990;
    *(uint8_t*)0x7fff001fec6a = t991;
    *(uint8_t*)0x7fff001fec69 = t992;
    *(uint64_t*)0x7fff001fec68 = v20363;

    // 0x1815165b9: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t993;
    *(uint8_t*)0x7fff001fec66 = t994;
    *(uint8_t*)0x7fff001fec65 = t995;
    *(uint8_t*)0x7fff001fec64 = t996;
    *(uint8_t*)0x7fff001fec63 = t997;
    *(uint8_t*)0x7fff001fec62 = t998;
    *(uint8_t*)0x7fff001fec61 = t999;
    *(uint64_t*)0x7fff001fec60 = v20376;

    // 0x1815165c5: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t1000;
    *(uint8_t*)0x7fff001fec56 = t1001;
    *(uint8_t*)0x7fff001fec55 = t1002;
    *(uint8_t*)0x7fff001fec54 = t1003;
    *(uint8_t*)0x7fff001fec53 = t1004;
    *(uint8_t*)0x7fff001fec52 = t1005;
    *(uint8_t*)0x7fff001fec51 = t1006;
    *(uint64_t*)0x7fff001fec50 = v20389;

    // 0x1815165d4: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t1007;
    *(uint8_t*)0x7fff001fec4e = t1008;
    *(uint8_t*)0x7fff001fec4d = t1009;
    *(uint8_t*)0x7fff001fec4c = t1010;
    *(uint8_t*)0x7fff001fec4b = t1011;
    *(uint8_t*)0x7fff001fec4a = t1012;
    *(uint8_t*)0x7fff001fec49 = t1013;
    *(uint64_t*)0x7fff001fec48 = v20402;

    // 0x1815165e3: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t1014;
    *(uint8_t*)0x7fff001fed0e = t1015;
    *(uint8_t*)0x7fff001fed0d = t1016;
    *(uint8_t*)0x7fff001fed0c = t1017;
    *(uint8_t*)0x7fff001fed0b = t1018;
    *(uint8_t*)0x7fff001fed0a = t1019;
    *(uint8_t*)0x7fff001fed09 = t1020;
    *(uint64_t*)0x7fff001fed08 = v20415;

    // 0x1815165f2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t1021;
    *(uint8_t*)0x7fff001fecfe = t1022;
    *(uint8_t*)0x7fff001fecfd = t1023;
    *(uint8_t*)0x7fff001fecfc = t1024;
    *(uint8_t*)0x7fff001fecfb = t1025;
    *(uint8_t*)0x7fff001fecfa = t1026;
    *(uint8_t*)0x7fff001fecf9 = t1027;
    *(uint64_t*)0x7fff001fecf8 = v20428;

    // 0x181516601: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v20441;

    // 0x181516610: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v20454;

    // 0x18151661f: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20467;

    // 0x18151662e: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t1028;
    *(uint8_t*)0x7fff001fec3e = t1029;
    *(uint8_t*)0x7fff001fec3d = t1030;
    *(uint8_t*)0x7fff001fec3c = t1031;
    *(uint8_t*)0x7fff001fec3b = t1032;
    *(uint8_t*)0x7fff001fec3a = t1033;
    *(uint8_t*)0x7fff001fec39 = t1034;
    *(uint64_t*)0x7fff001fec38 = v20480;

    // 0x18151663d: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v20493;

    // 0x18151664c: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v20506;

    // 0x18151665b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t1035;
    *(uint8_t*)0x7fff001fecf6 = t1036;
    *(uint8_t*)0x7fff001fecf5 = t1037;
    *(uint8_t*)0x7fff001fecf4 = t1038;
    *(uint8_t*)0x7fff001fecf3 = t1039;
    *(uint8_t*)0x7fff001fecf2 = t1040;
    *(uint8_t*)0x7fff001fecf1 = t1041;
    *(uint64_t*)0x7fff001fecf0 = v20519;

    // 0x18151666a: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v20532;

    // 0x181516685: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v20560;

    // 0x1815167be: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20915;

    // 0x1815167d5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v20939;

    // 0x1815167ea: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20911;

    // 0x1815167f4: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815167fd: cmp rsi, rax
    *(bytes<0>*)<sym> = v20995;

    // 0x18151684e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21151;

    // 0x181516866: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v21180;

    // 0x1815168a0: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x3ff001ff000;

    // 0x1815168e0: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf1;
    *(uint64_t*)0x7fff001fed28 = v21284;

    // 0x1815168ee: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21346;

    // 0x181516902: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xfb;
    *(uint64_t*)0x7fff001fed38 = v21379;

    // 0x18151692e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181516937: cmp rcx, r10
    *(bytes<0>*)<sym> = v21403;

    // 0x18151694e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa6;
    *(uint8_t*)0x7fff001fed56 = 0xc0;
    *(uint8_t*)0x7fff001fed55 = 0xd8;
    *(uint8_t*)0x7fff001fed54 = 0xe4;
    *(uint8_t*)0x7fff001fed53 = 0xd2;
    *(uint8_t*)0x7fff001fed52 = 0x59;
    *(uint8_t*)0x7fff001fed51 = 0x58;
    *(uint64_t*)0x7fff001fed50 = v21509;

    // 0x18151696d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1c8;

    // 0x181516984: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x38;

    // 0x181516993: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v21606;

    // 0x1815169a3: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf1;
    *(uint64_t*)0x7fff001fed90 = v21565;

    // 0x1815169b0: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v21649;

    // 0x1815169f0: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21725;

    // 0x181516a08: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xfb;
    *(uint64_t*)0x7fff001fed80 = v21758;

    // 0x181516a19: cmp rsi, r10
    *(bytes<0>*)<sym> = v21773;

    // 0x181516a22: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181516a43: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x3b;
    *(uint8_t*)0x7fff001fedc6 = 0xe5;
    *(uint8_t*)0x7fff001fedc5 = 0xf0;
    *(uint8_t*)0x7fff001fedc4 = 0xdf;
    *(uint8_t*)0x7fff001fedc3 = 0x89;
    *(uint8_t*)0x7fff001fedc2 = 0xe6;
    *(uint8_t*)0x7fff001fedc1 = 0x35;
    *(uint64_t*)0x7fff001fedc0 = v21850;

    // 0x181516a51: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa7;
    *(uint8_t*)0x7fff001fed46 = 0x19;
    *(uint8_t*)0x7fff001fed45 = 0xfe;
    *(uint8_t*)0x7fff001fed44 = 0xed;
    *(uint8_t*)0x7fff001fed43 = 0x99;
    *(uint8_t*)0x7fff001fed42 = 0x91;
    *(uint8_t*)0x7fff001fed41 = 0x93;
    *(uint64_t*)0x7fff001fed40 = v21881;

    // 0x181516a6b: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v21921;

    // 0x181516a72: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v19206;

    // 0x181516a83: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xfd;
    *(uint64_t*)0x7fff001fed30 = v21954;

    // 0x181516a8d: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21268;

    // 0x181516ab8: cmp rcx, rax
    *(bytes<0>*)<sym> = v22003;

    // 0x181516b26: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v22167;

    // 0x181516b43: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v22213;

    // 0x181516b7e: cmp rdi, r8
    *(bytes<0>*)<sym> = v22077;

    // 0x181516bb6: cmp r13, r8
    *(bytes<0>*)<sym> = v22387;

    // 0x181516bc1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181516bd7: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22436;

    // 0x181516be4: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v22468;

    // 0x181516bef: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v22487;

    // 0x181516c09: cmp r14, rdx
    *(bytes<0>*)<sym> = v22468;

    // 0x181516c10: mov dword ptr [rbp - 0x12c], esi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x181516c21: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v22550;

    // 0x181516c28: cmp rdx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x181516c30: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v22578;

    // 0x181516d40: mov dword ptr [rbp - 0xb8], r15d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x181516d7c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xed;
    *(uint64_t*)0x7fff001fedd8 = v22986;

    // 0x181516d8b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23013;

    // 0x181516db8: cmp r11, qword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x40;

    // 0x181516dfd: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xed;
    *(uint64_t*)0x7fff001fede0 = v23144;

    // 0x181516e09: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23161;

    // 0x181516e1e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xfd;
    *(uint64_t*)0x7fff001fed58 = v23194;

    // 0x181516e2c: cmp rax, 0x30
    *(bytes<0>*)<sym> = 0x3ff001ff000;

    // 0x181516e7a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v23308;

    // 0x181516ef1: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v23281;

    // 0x181516eff: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v23466;

    // 0x181516f17: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xfd;
    *(uint64_t*)0x7fff001fecb8 = v23499;

    // 0x181516f34: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v23526;

    // 0x181516f4b: cmp r15, rcx
    *(bytes<0>*)<sym> = t1042;

    // 0x181516f9d: mov qword ptr [rbx + rcx], r9
    *(uint64_t*)0x7fff001fed60 = v23620;

    // 0x181516fb5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t1043;

    // 0x181516ff0: mov edx, ebx
    *(bytes<0>*)<sym> = t1044;

    // 0x181516fff: cmp rdi, rax
    *(bytes<0>*)<sym> = t1045;

    // 0x181517043: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x18151707b: movzx ecx, dl
    *(bytes<0>*)<sym> = t1046;
    *(bytes<0>*)<sym> = t1047;

    // 0x181517081: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23891;

    // 0x181517089: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23909;

    // 0x1815170a4: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23926;

    // 0x1815170b5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v23957;

    // 0x1815170c6: cmp r15, rcx
    *(bytes<0>*)<sym> = t1048;

    // 0x18151711c: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001fed67 = 0xa7;
    *(uint8_t*)0x7fff001fed66 = 0x19;
    *(uint8_t*)0x7fff001fed65 = 0xfe;
    *(uint8_t*)0x7fff001fed64 = 0xed;
    *(uint8_t*)0x7fff001fed63 = 0x99;
    *(uint8_t*)0x7fff001fed62 = 0x91;
    *(uint8_t*)0x7fff001fed61 = 0x93;
    *(uint64_t*)0x7fff001fed60 = v24050;

    // 0x181517134: cmp r15, rcx
    *(bytes<0>*)<sym> = t1049;
```
