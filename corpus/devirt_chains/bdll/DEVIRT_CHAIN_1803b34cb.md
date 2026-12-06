# Devirtualized pseudocode — chain bdll_1803b34cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b34cb` |
| seed | `0xfe924df98e274302` |
| insns_emulated | `3822` |
| expected_insns | `1299` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7e7b93f86fa6c1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1259 |
| raw mem_writes | 6261 |
| stmts after lifting | 2770 |
| constant-only writes before fold | 1179 |
| constant-only writes after fold  | 1179 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 688 |
| CSE duplicate RHS avoided | 90 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xc110548b55660216
   rcx = 0x0
   rdx = 0x12
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x7e7b93f86fa6c1f2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3072)
    t2 = (v3309 - v2805)
    t3 = (v3464 - v3082)
    t4 = (v3490 + v3482)
    t5 = zext<?>(v3963)
    t6 = (v4377 & v4364)
    t7 = (0x10 + v3910)
    t8 = (v4386 & v4364)
    t9 = (v4395 >> 0x23)
   t10 = zext<?>(v4412)
   t11 = (v4413 << 0x23)
   t12 = (v4421 | v4388)
   t13 = (v2805 - v4428)
   t14 = (v4478 - v4428)
   t15 = (v4486 - v4454)
   t16 = (v4506 ^ v4502)
   t17 = (v4508 * v4502)
   t18 = (v4519 >> 0x3c)
   t19 = (v4528 >> 0x20)
   t20 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t21 = (v4544 + v4494)
   t22 = (v4537 ^ v4515)
   t23 = (v4556 * v4502)
   t24 = (v4571 ^ v4569)
   t25 = (v4573 * v4569)
   t26 = (v4584 >> 0x3c)
   t27 = (v4593 >> 0x20)
   t28 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t29 = (v4611 ^ v4609)
   t30 = (v4613 * v4609)
   t31 = (v4624 >> 0x3c)
   t32 = (v4633 >> 0x20)
   t33 = (v4635 >> (zext<64>(extract<7:0>(v4626)) & 0x3f))
   t34 = (v4602 ^ v4580)
   t35 = (v4649 * v4569)
   t36 = (v4642 ^ v4620)
   t37 = (v4660 * v4609)
   t38 = (v4667 ^ v4656)
   t39 = (v4678 ^ v4671)
   t40 = (v4689 ^ v4687)
   t41 = (v4691 * v4687)
   t42 = (v4702 >> 0x3c)
   t43 = (v4711 >> 0x20)
   t44 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t45 = (v4720 ^ v4698)
   t46 = (v4727 * v4687)
   t47 = (v4734 ^ v4656)
   t48 = (v4745 ^ v4738)
   t49 = (v4567 ^ v4656)
   t50 = (v4787 + v4769)
   t51 = (v4747 | v4680)
   t52 = concat(0x0, ((v4809 == 1) ? 0x1 : 0x0))
   t53 = (v4504 ^ v4813)
   t54 = (v4815 * v4813)
   t55 = (v4826 >> 0x3c)
   t56 = (v4846 >> 0x20)
   t57 = (v4848 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
   t58 = (v4855 ^ v4822)
   t59 = (v4871 * v4813)
   t60 = (v4878 ^ v4656)
   t61 = concat(0x0, ((v4904 == 1) ? 0x1 : 0x0))
   t62 = (v4914 ^ v4910)
   t63 = (v4916 * v4910)
   t64 = (v4927 >> 0x3c)
   t65 = (v4936 >> 0x20)
   t66 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
   t67 = zext<?>(v4952)
   t68 = (v4945 ^ v4923)
   t69 = (v4971 * v4910)
   t70 = (v4984 ^ v4982)
   t71 = (v4988 * v4982)
   t72 = (v4999 >> 0x3c)
   t73 = (v5008 >> 0x20)
   t74 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
   t75 = (v5017 ^ v4995)
   t76 = (v5024 * v4982)
   t77 = (v5031 ^ v4978)
   t78 = (v5042 ^ v5035)
   t79 = (v5051 ^ v4687)
   t80 = (v5055 * v4687)
   t81 = (v5066 >> 0x3c)
   t82 = (v5075 >> 0x20)
   t83 = (v5077 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
   t84 = (v5084 ^ v5062)
   t85 = (v5091 * v4687)
   t86 = (v5098 ^ v4978)
   t87 = (v5109 ^ v5102)
   t88 = (v4789 * v4953)
   t89 = (v5159 - v5120)
   t90 = (v5118 | v5044)
   t91 = concat(extract<63:8>(v4986), ((v5178 == 1) ? 0x1 : 0x0))
   t92 = (v5195 ^ v5193)
   t93 = (v5197 * v5193)
   t94 = (v5208 >> 0x3c)
   t95 = (v5217 >> 0x20)
   t96 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t97 = (v5226 ^ v5204)
   t98 = (v5244 * v5193)
   t99 = (v5251 ^ v4978)
  t100 = (v5271 ^ v5264)
  t101 = concat(0x0, ((v5278 == 1) ? 0x1 : 0x0))
  t102 = (v5319 ^ v5317)
  t103 = (v5321 * v5317)
  t104 = (v5332 >> 0x3c)
  t105 = (v5341 >> 0x20)
  t106 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
  t107 = (v5350 ^ v5328)
  t108 = (v5357 * v5317)
  t109 = (v5364 ^ v4978)
  t110 = (v5368 - v5375)
  t111 = (v5391 + v5383)
  t112 = (v5417 ^ v5413)
  t113 = (v5419 * v5413)
  t114 = (v5430 >> 0x3c)
  t115 = (v5439 >> 0x20)
  t116 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
  t117 = (v5457 ^ v5455)
  t118 = (v5461 * v5455)
  t119 = (v5472 >> 0x3c)
  t120 = (v5481 >> 0x20)
  t121 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
  t122 = (v5448 ^ v5426)
  t123 = (v5497 * v5413)
  t124 = (v5490 ^ v5468)
  t125 = (v5508 * v5455)
  t126 = (v5504 ^ v5515)
  t127 = (v5526 ^ v5519)
  t128 = (v5550 ^ v5548)
  t129 = (v5552 * v5548)
  t130 = (v5563 >> 0x3c)
  t131 = (v5572 >> 0x20)
  t132 = (v5574 >> (zext<64>(extract<7:0>(v5565)) & 0x3f))
  t133 = (v5581 ^ v5559)
  t134 = (v5588 * v5548)
  t135 = (v5595 ^ v5515)
  t136 = (v5606 ^ v5599)
  t137 = (v5630 ^ v5628)
  t138 = (v5632 * v5628)
  t139 = (v5643 >> 0x3c)
  t140 = (v5652 >> 0x20)
  t141 = (v5654 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
  t142 = (v5661 ^ v5639)
  t143 = (v5668 * v5628)
  t144 = (v5675 ^ v5515)
  t145 = (v5686 ^ v5679)
  t146 = (v5732 - v5405)
  t147 = (v5759 | v5535)
  t148 = (v5761 | v5695)
  t149 = concat(0x0, ((v5780 == 1) ? 0x1 : 0x0))
  t150 = (v5786 ^ v5784)
  t151 = (v5788 * v5784)
  t152 = (v5799 >> 0x3c)
  t153 = (v5808 >> 0x20)
  t154 = (v5810 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
  t155 = (v5817 ^ v5795)
  t156 = (v5831 * v5784)
  t157 = (v5838 ^ v5515)
  t158 = (v5860 - v5405)
  t159 = (v5882 ^ v5878)
  t160 = (v5884 * v5878)
  t161 = (v5895 >> 0x3c)
  t162 = (v5904 >> 0x20)
  t163 = (v5906 >> (zext<64>(extract<7:0>(v5897)) & 0x3f))
  t164 = (v5920 + v5870)
  t165 = (v5913 ^ v5891)
  t166 = (v5930 * v5878)
  t167 = (v5943 ^ v5941)
  t168 = (v5945 * v5941)
  t169 = (v5956 >> 0x3c)
  t170 = (v5965 >> 0x20)
  t171 = (v5967 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
  t172 = (v5974 ^ v5952)
  t173 = (v5981 * v5941)
  t174 = (v5988 ^ v5937)
  t175 = (v5999 ^ v5992)
  t176 = (v6010 ^ v6008)
  t177 = (v6012 * v6008)
  t178 = (v6023 >> 0x3c)
  t179 = (v6032 >> 0x20)
  t180 = (v6034 >> (zext<64>(extract<7:0>(v6025)) & 0x3f))
  t181 = (v6041 ^ v6019)
  t182 = (v6048 * v6008)
  t183 = (v6055 ^ v5937)
  t184 = (v6068 ^ v6066)
  t185 = (v6070 * v6066)
  t186 = (v6081 >> 0x3c)
  t187 = (v6090 >> 0x20)
  t188 = (v6092 >> (zext<64>(extract<7:0>(v6083)) & 0x3f))
  t189 = (v6106 ^ v6059)
  t190 = (v6108 | v6001)
  t191 = (v6099 ^ v6077)
  t192 = (v6122 * v6066)
  t193 = (v6129 ^ v5937)
  t194 = (v6140 ^ v6133)
  t195 = (v6185 - v6177)
  t196 = (v6142 | v6115)
  t197 = concat(0x0, ((v6206 == 1) ? 0x1 : 0x0))
  t198 = (v6223 ^ v6221)
  t199 = (v6225 * v6221)
  t200 = (v6236 >> 0x3c)
  t201 = (v6245 >> 0x20)
  t202 = (v6247 >> (zext<64>(extract<7:0>(v6238)) & 0x3f))
  t203 = (v6254 ^ v6232)
  t204 = (v6261 * v6221)
  t205 = (v6268 ^ v5937)
  t206 = (v6290 - v5405)
  t207 = (v6324 + v6316)
  t208 = (v6177 + v2907)
  t209 = (v6350 + v6342)
  t210 = (v5880 - v6394)
  t211 = (v6433 | v5173)
  t212 = concat(extract<63:8>(v6435), ((v6440 == 0) ? 0x1 : 0x0))
  t213 = concat(extract<63:8>(v6435), (((v6440 == 0) ? 0x1 : 0x0) | 0x1))
  t214 = concat(extract<63:8>(v6435), ((((v6440 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7))
  t215 = zext<?>(v6459)
  t216 = (v6396 * v6464)
  t217 = (v6486 - v6394)
  t218 = (v6488 - v6482)
  t219 = (v6517 + v6394)
  t220 = (0x12 + v6533)
  t221 = (v6535 & v6537)
  t222 = (v6546 >> 0x23)
  t223 = zext<?>(v6565)
  t224 = (v6566 << 0x23)
  t225 = (v6574 | v6539)
  t226 = (v6588 * v6581)
  t227 = (v6590 - v6594)
  t228 = (v6581 - v6594)
  t229 = (v6640 * v6594)
  t230 = (v6727 - v6548)
  t231 = (v6720 * v6729)
  t232 = (v6741 | v5608)
  t233 = (v6737 + v6548)
  t234 = (v6760 - v6758)
  t235 = (v6743 | v5528)
  t236 = (v6799 + v6797)
  t237 = concat(v4187, v4188, v4189, v4190, v5238, v5239, v5240, v5241)
  t238 = concat(extract<63:8>(v6750), ((v6795 == 0) ? 0x1 : 0x0))
  t239 = concat(extract<63:8>(v6750), (((v6795 == 0) ? 0x1 : 0x0) | 0x1))
  t240 = concat(extract<63:8>(v6750), ((((v6795 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7))
  t241 = zext<?>(v6872)
  t242 = (v7008 - v7010)
  t243 = (v7012 * v7020)
  t244 = (v7010 + v7022)
  t245 = -(v7022)
  t246 = (v7077 - v7075)
  t247 = (v7079 * v7020)
  t248 = (v7091 - v7075)
  t249 = (v7075 + v7087)
  t250 = (v7093 - v7087)
  t251 = -(v6805)
  t252 = (v7144 * v7020)
  t253 = (v7200 - v6805)
  t254 = (v7207 - v7152)
  t255 = (v7152 + v6805)
  t256 = (v7258 + v4769)
  t257 = (v7266 * v7274)
  t258 = (v7280 - v7276)
  t259 = (v7292 + v7284)
  t260 = (v7160 - v7308)
  t261 = (v7324 + v7316)
  t262 = (v6805 - v7340)
  t263 = (v7356 + v7348)
  t264 = (v7366 + v7340)
  t265 = (v7415 + v7401)
  t266 = (v7435 + v7433)
  t267 = (v7532 + v6272)
  t268 = (v7592 * v7585)
  t269 = (v7600 * v7585)
  t270 = (v7612 + v7608)
  t271 = (v7634 + v7626)
  t272 = (v7658 + v7656)
  t273 = (v7594 + v7401)
  t274 = (v7704 + v7696)
  t275 = (v7706 + v6375)
  t276 = (v7884 ^ v7882)
  t277 = (v7886 * v7882)
  t278 = (v7897 >> 0x3c)
  t279 = (v7906 >> 0x20)
  t280 = (v7908 >> (zext<64>(extract<7:0>(v7899)) & 0x3f))
  t281 = (v7924 ^ v7922)
  t282 = (v7926 * v7922)
  t283 = (v7937 >> 0x3c)
  t284 = (v7946 >> 0x20)
  t285 = (v7948 >> (zext<64>(extract<7:0>(v7939)) & 0x3f))
  t286 = (v7915 ^ v7893)
  t287 = (v7962 * v7882)
  t288 = (v7955 ^ v7933)
  t289 = (v7973 * v7922)
  t290 = (v7980 ^ v7969)
  t291 = (v7991 + v7984)
  t292 = (v8003 ^ v8001)
  t293 = (v8005 * v8001)
  t294 = (v8016 >> 0x3c)
  t295 = (v8025 >> 0x20)
  t296 = (v8027 >> (zext<64>(extract<7:0>(v8018)) & 0x3f))
  t297 = (v8034 ^ v8012)
  t298 = (v8041 * v8001)
  t299 = (v8048 ^ v7969)
  t300 = (v8059 ^ v8052)
  t301 = (v8070 ^ v8068)
  t302 = (v8083 * v8068)
  t303 = (v8094 >> 0x3c)
  t304 = (v8103 >> 0x20)
  t305 = (v8105 >> (zext<64>(extract<7:0>(v8096)) & 0x3f))
  t306 = (v8112 ^ v8090)
  t307 = (v8119 * v8068)
  t308 = (v8152 ^ v7969)
  t309 = (v8163 ^ v8156)
  t310 = (v8165 | v8061)
  t311 = concat(0x0, ((v8205 == 1) ? 0x1 : 0x0))
  t312 = (v8211 ^ v8209)
  t313 = (v8213 * v8209)
  t314 = (v8224 >> 0x3c)
  t315 = (v8233 >> 0x20)
  t316 = (v8235 >> (zext<64>(extract<7:0>(v8226)) & 0x3f))
  t317 = (v8242 ^ v8220)
  t318 = (v8249 * v8209)
  t319 = (v8256 ^ v7969)
  t320 = concat(0x0, ((v8282 == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v8288)
  t322 = (v8298 ^ v8296)
  t323 = (v8300 * v8296)
  t324 = (v8311 >> 0x3c)
  t325 = (v8320 >> 0x20)
  t326 = (v8322 >> (zext<64>(extract<7:0>(v8313)) & 0x3f))
  t327 = (v8289 * v7993)
  t328 = (v8329 ^ v8307)
  t329 = (v8340 * v8296)
  t330 = (v8353 ^ v8351)
  t331 = (v8355 * v8351)
  t332 = (v8366 >> 0x3c)
  t333 = (v8375 >> 0x20)
  t334 = (v8377 >> (zext<64>(extract<7:0>(v8368)) & 0x3f))
  t335 = (v8384 ^ v8362)
  t336 = (v8391 * v8351)
  t337 = (v8398 ^ v8347)
  t338 = (v8409 ^ v8402)
  t339 = (v8420 ^ v8418)
  t340 = (v8422 * v8418)
  t341 = (v8433 >> 0x3c)
  t342 = (v8442 >> 0x20)
  t343 = (v8444 >> (zext<64>(extract<7:0>(v8435)) & 0x3f))
  t344 = (v8451 ^ v8429)
  t345 = (v8458 * v8418)
  t346 = (v8465 ^ v8347)
  t347 = (v8476 ^ v8469)
  t348 = (v8532 + v8336)
  t349 = (v8553 - v8336)
  t350 = (v8555 + 0x26337)
  t351 = (v8478 | v8411)
  t352 = (v8588 ^ v8586)
  t353 = (v8590 * v8586)
  t354 = (v8601 >> 0x3c)
  t355 = (v8610 >> 0x20)
  t356 = (v8612 >> (zext<64>(extract<7:0>(v8603)) & 0x3f))
  t357 = (v8619 ^ v8597)
  t358 = (v8701 * v8586)
  t359 = concat(0x0, (0x1 & ((v8580 == 1) ? 0x1 : 0x0)))
  t360 = (v8708 ^ v8347)
  t361 = concat(0x0, ((v8743 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v8748)
  t363 = zext<?>(v8751)
  t364 = (v8761 ^ v8759)
  t365 = (v8763 * v8759)
  t366 = (v8774 >> 0x3c)
  t367 = (v8783 >> 0x20)
  t368 = (v8785 >> (zext<64>(extract<7:0>(v8776)) & 0x3f))
  t369 = (v8792 ^ v8770)
  t370 = (v8799 * v8759)
  t371 = (v8806 ^ v8347)
  t372 = (v8810 - v8336)
  t373 = (v8817 - v8571)
  t374 = (v8833 + v8825)
  t375 = (v8571 + v8534)
  t376 = (v8851 + v8843)
  t377 = (v8835 * v8752)
  t378 = (v8853 + v8861)
  t379 = (v8628 - v8877)
  t380 = (v8892 + v8884)
  t381 = (v8894 * v8941)
  t382 = (v8904 + v8948)
  t383 = (v8630 - v8982)
  t384 = (v8984 * v8941)
  t385 = (v8992 + v8982)
  t386 = (v8284 - v8916)
  t387 = (v9023 + v9015)
  t388 = (v9025 * v8941)
  t389 = (v9068 - v9066)
  t390 = (v9078 | v9080)
  t391 = (v9082 * v9070)
  t392 = (v9089 + v9066)
  t393 = (v9112 & v8626)
  t394 = (v9114 + v9114)
  t395 = (v9129 + v8626)
  t396 = (v9131 - v9121)
  t397 = (v9151 & v9149)
  t398 = (v9139 & v9149)
  t399 = (v9167 >> 0x26)
  t400 = (v8626 >> 0x25)
  t401 = zext<?>(v9183)
  t402 = zext<?>(v9199)
  t403 = (v9141 & v9149)
  t404 = zext<?>(v9223)
  t405 = zext<?>(v9232)
  t406 = (v9233 << 0x26)
  t407 = (v9241 | v9208)
  t408 = (v9255 - v9248)
  t409 = (v9257 * v8941)
  t410 = (v9265 + v9248)
  t411 = (v9288 - v7833)
  t412 = (v9298 + v9290)
  t413 = (v9300 * v8941)
  t414 = (v9308 + v8174)
  t415 = (v9341 * v8752)
  t416 = (v9349 + v8513)
  t417 = (v9361 + v9353)
  t418 = (v9363 + v8865)
  t419 = (v9555 * v9553)
  t420 = (v9561 >> 0x20)
  t421 = (v9570 >> 0x3c)
  t422 = (v9579 >> (zext<64>(extract<7:0>(v9572)) & 0x3f))
  t423 = (v9588 << 0x32)
  t424 = (v9592 | v9411)
  t425 = (v9581 ^ v9557)
  t426 = (v9627 * v9553)
  t427 = (v9634 ^ v9433)
  t428 = (v9563 >> (zext<64>(extract<7:0>(v9572)) & 0x3f))
  t429 = (v9645 ^ v9557)
  t430 = (v9652 * v9553)
  t431 = (v9659 ^ v9433)
  t432 = (v9670 * v9663)
  t433 = (v9676 ^ v9433)
  t434 = (v9678 ^ v9672)
  t435 = (v9692 * v9638)
  t436 = (v9698 - v9694)
  t437 = extract<63:56>(v2059)
  t438 = extract<55:48>(v2059)
  t439 = extract<47:40>(v2059)
  t440 = extract<39:32>(v2059)
  t441 = extract<31:24>(v2059)
  t442 = extract<23:16>(v2059)
  t443 = extract<15:8>(v2059)
  t444 = extract<63:56>(v2050)
  t445 = extract<55:48>(v2050)
  t446 = extract<47:40>(v2050)
  t447 = extract<39:32>(v2050)
  t448 = extract<31:24>(v2050)
  t449 = extract<23:16>(v2050)
  t450 = extract<15:8>(v2050)
  t451 = extract<63:56>(v2056)
  t452 = extract<55:48>(v2056)
  t453 = extract<47:40>(v2056)
  t454 = extract<39:32>(v2056)
  t455 = extract<31:24>(v2056)
  t456 = extract<23:16>(v2056)
  t457 = extract<15:8>(v2056)
  t458 = extract<63:56>(v2048)
  t459 = extract<55:48>(v2048)
  t460 = extract<47:40>(v2048)
  t461 = extract<39:32>(v2048)
  t462 = extract<31:24>(v2048)
  t463 = extract<23:16>(v2048)
  t464 = extract<15:8>(v2048)
  t465 = extract<63:56>(v2049)
  t466 = extract<55:48>(v2049)
  t467 = extract<47:40>(v2049)
  t468 = extract<39:32>(v2049)
  t469 = extract<31:24>(v2049)
  t470 = extract<23:16>(v2049)
  t471 = extract<15:8>(v2049)
  t472 = extract<63:56>(v2055)
  t473 = extract<55:48>(v2055)
  t474 = extract<47:40>(v2055)
  t475 = extract<39:32>(v2055)
  t476 = extract<31:24>(v2055)
  t477 = extract<23:16>(v2055)
  t478 = extract<15:8>(v2055)
  t479 = extract<63:56>(v2054)
  t480 = extract<55:48>(v2054)
  t481 = extract<47:40>(v2054)
  t482 = extract<39:32>(v2054)
  t483 = extract<31:24>(v2054)
  t484 = extract<23:16>(v2054)
  t485 = extract<15:8>(v2054)
  t486 = extract<63:56>(v2051)
  t487 = extract<55:48>(v2051)
  t488 = extract<47:40>(v2051)
  t489 = extract<39:32>(v2051)
  t490 = extract<31:24>(v2051)
  t491 = extract<23:16>(v2051)
  t492 = extract<15:8>(v2051)
  t493 = extract<63:56>(v2247)
  t494 = extract<55:48>(v2247)
  t495 = extract<47:40>(v2247)
  t496 = extract<39:32>(v2247)
  t497 = extract<31:24>(v2247)
  t498 = extract<23:16>(v2247)
  t499 = extract<15:8>(v2247)
  t500 = extract<63:56>(v2058)
  t501 = extract<55:48>(v2058)
  t502 = extract<47:40>(v2058)
  t503 = extract<39:32>(v2058)
  t504 = extract<31:24>(v2058)
  t505 = extract<23:16>(v2058)
  t506 = extract<15:8>(v2058)
  t507 = extract<63:56>(v2053)
  t508 = extract<55:48>(v2053)
  t509 = extract<47:40>(v2053)
  t510 = extract<39:32>(v2053)
  t511 = extract<31:24>(v2053)
  t512 = extract<23:16>(v2053)
  t513 = extract<15:8>(v2053)
  t514 = extract<63:56>(v2057)
  t515 = extract<55:48>(v2057)
  t516 = extract<47:40>(v2057)
  t517 = extract<39:32>(v2057)
  t518 = extract<31:24>(v2057)
  t519 = extract<23:16>(v2057)
  t520 = extract<15:8>(v2057)
  t521 = extract<63:56>(v2981)
  t522 = extract<55:48>(v2981)
  t523 = extract<47:40>(v2981)
  t524 = extract<39:32>(v2981)
  t525 = extract<31:24>(v2981)
  t526 = extract<23:16>(v2981)
  t527 = extract<15:8>(v2981)
  t528 = extract<63:56>(v2994)
  t529 = extract<55:48>(v2994)
  t530 = extract<47:40>(v2994)
  t531 = extract<39:32>(v2994)
  t532 = extract<31:24>(v2994)
  t533 = extract<23:16>(v2994)
  t534 = extract<15:8>(v2994)
  t535 = extract<63:56>(v3020)
  t536 = extract<55:48>(v3020)
  t537 = extract<47:40>(v3020)
  t538 = extract<39:32>(v3020)
  t539 = extract<31:24>(v3020)
  t540 = extract<23:16>(v3020)
  t541 = extract<15:8>(v3020)
  t542 = extract<63:56>(v3033)
  t543 = extract<55:48>(v3033)
  t544 = extract<47:40>(v3033)
  t545 = extract<39:32>(v3033)
  t546 = extract<31:24>(v3033)
  t547 = extract<23:16>(v3033)
  t548 = extract<15:8>(v3033)
  t549 = extract<63:56>(v3046)
  t550 = extract<55:48>(v3046)
  t551 = extract<47:40>(v3046)
  t552 = extract<39:32>(v3046)
  t553 = extract<31:24>(v3046)
  t554 = extract<23:16>(v3046)
  t555 = extract<15:8>(v3046)
  t556 = extract<63:56>(v3059)
  t557 = extract<55:48>(v3059)
  t558 = extract<47:40>(v3059)
  t559 = extract<39:32>(v3059)
  t560 = extract<31:24>(v3059)
  t561 = extract<23:16>(v3059)
  t562 = extract<15:8>(v3059)
  t563 = zext<?>(v2422)
  t564 = extract<31:24>(v3072)
  t565 = extract<23:16>(v3072)
  t566 = extract<15:8>(v3072)
  t567 = extract<63:56>(v3084)
  t568 = extract<55:48>(v3084)
  t569 = extract<47:40>(v3084)
  t570 = extract<39:32>(v3084)
  t571 = extract<31:24>(v3084)
  t572 = extract<23:16>(v3084)
  t573 = extract<15:8>(v3084)
  t574 = extract<63:56>(v3082)
  t575 = extract<55:48>(v3082)
  t576 = extract<47:40>(v3082)
  t577 = extract<39:32>(v3082)
  t578 = extract<31:24>(v3082)
  t579 = extract<23:16>(v3082)
  t580 = extract<15:8>(v3082)
  t581 = extract<63:56>(v3504)
  t582 = extract<55:48>(v3504)
  t583 = extract<47:40>(v3504)
  t584 = extract<39:32>(v3504)
  t585 = extract<31:24>(v3504)
  t586 = extract<23:16>(v3504)
  t587 = extract<15:8>(v3504)
  t588 = extract<63:56>(v3662)
  t589 = extract<55:48>(v3662)
  t590 = extract<47:40>(v3662)
  t591 = extract<39:32>(v3662)
  t592 = extract<31:24>(v3662)
  t593 = extract<23:16>(v3662)
  t594 = extract<15:8>(v3662)
  t595 = extract<63:56>(v3677)
  t596 = extract<55:48>(v3677)
  t597 = extract<47:40>(v3677)
  t598 = extract<39:32>(v3677)
  t599 = extract<31:24>(v3677)
  t600 = extract<23:16>(v3677)
  t601 = extract<15:8>(v3677)
  t602 = extract<63:56>(v3799)
  t603 = extract<55:48>(v3799)
  t604 = extract<47:40>(v3799)
  t605 = extract<39:32>(v3799)
  t606 = extract<31:24>(v3799)
  t607 = extract<23:16>(v3799)
  t608 = extract<15:8>(v3799)
  t609 = extract<31:0>(v3504)
  t610 = extract<63:56>(v3910)
  t611 = extract<55:48>(v3910)
  t612 = extract<47:40>(v3910)
  t613 = extract<39:32>(v3910)
  t614 = extract<31:24>(v3910)
  t615 = extract<23:16>(v3910)
  t616 = extract<15:8>(v3910)
  t617 = (v4388 - v4379)
  t618 = (extract<31:0>(v4397) + zext<?>(v4406))
  t619 = extract<63:56>(v4428)
  t620 = extract<55:48>(v4428)
  t621 = extract<47:40>(v4428)
  t622 = extract<39:32>(v4428)
  t623 = extract<31:24>(v4428)
  t624 = extract<23:16>(v4428)
  t625 = extract<15:8>(v4428)
  t626 = extract<63:56>(v4454)
  t627 = extract<55:48>(v4454)
  t628 = extract<47:40>(v4454)
  t629 = extract<39:32>(v4454)
  t630 = extract<31:24>(v4454)
  t631 = extract<23:16>(v4454)
  t632 = extract<15:8>(v4454)
  t633 = extract<63:56>(v4769)
  t634 = extract<55:48>(v4769)
  t635 = extract<47:40>(v4769)
  t636 = extract<39:32>(v4769)
  t637 = extract<31:24>(v4769)
  t638 = extract<23:16>(v4769)
  t639 = extract<15:8>(v4769)
  t640 = extract<15:8>(v4864)
  t641 = extract<15:0>(v4864)
  t642 = (v4882 - v4889)
  t643 = (extract<31:0>(v4908) & extract<31:0>(v4811))
  t644 = extract<63:56>(v4953)
  t645 = extract<55:48>(v4953)
  t646 = extract<47:40>(v4953)
  t647 = extract<39:32>(v4953)
  t648 = extract<31:24>(v4952)
  t649 = extract<23:16>(v4952)
  t650 = extract<15:8>(v4952)
  t651 = extract<63:56>(v5173)
  t652 = extract<55:48>(v5173)
  t653 = extract<47:40>(v5173)
  t654 = extract<39:32>(v5173)
  t655 = extract<31:24>(v5173)
  t656 = extract<23:16>(v5173)
  t657 = extract<15:8>(v5173)
  t658 = extract<63:56>(v5273)
  t659 = extract<55:48>(v5273)
  t660 = extract<47:40>(v5273)
  t661 = extract<39:32>(v5273)
  t662 = extract<31:24>(v5273)
  t663 = extract<23:16>(v5273)
  t664 = extract<15:8>(v5273)
  t665 = extract<63:56>(v5528)
  t666 = extract<55:48>(v5528)
  t667 = extract<47:40>(v5528)
  t668 = extract<39:32>(v5528)
  t669 = extract<31:24>(v5528)
  t670 = extract<23:16>(v5528)
  t671 = extract<15:8>(v5528)
  t672 = extract<63:56>(v5608)
  t673 = extract<55:48>(v5608)
  t674 = extract<47:40>(v5608)
  t675 = extract<39:32>(v5608)
  t676 = extract<31:24>(v5608)
  t677 = extract<23:16>(v5608)
  t678 = extract<15:8>(v5608)
  t679 = extract<63:56>(v5688)
  t680 = extract<55:48>(v5688)
  t681 = extract<47:40>(v5688)
  t682 = extract<39:32>(v5688)
  t683 = extract<31:24>(v5688)
  t684 = extract<23:16>(v5688)
  t685 = extract<15:8>(v5688)
  t686 = extract<63:56>(v5842)
  t687 = extract<55:48>(v5842)
  t688 = extract<47:40>(v5842)
  t689 = extract<39:32>(v5842)
  t690 = extract<31:24>(v5842)
  t691 = extract<23:16>(v5842)
  t692 = extract<15:8>(v5842)
  t693 = extract<63:56>(v6272)
  t694 = extract<55:48>(v6272)
  t695 = extract<47:40>(v6272)
  t696 = extract<39:32>(v6272)
  t697 = extract<31:24>(v6272)
  t698 = extract<23:16>(v6272)
  t699 = extract<15:8>(v6272)
  t700 = extract<63:56>(v6375)
  t701 = extract<55:48>(v6375)
  t702 = extract<47:40>(v6375)
  t703 = extract<39:32>(v6375)
  t704 = extract<31:24>(v6375)
  t705 = extract<23:16>(v6375)
  t706 = extract<15:8>(v6375)
  t707 = ((((v6440 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7)
  t708 = zext<?>(v6458)
  t709 = extract<63:56>(v6464)
  t710 = extract<55:48>(v6464)
  t711 = extract<47:40>(v6464)
  t712 = extract<39:32>(v6464)
  t713 = extract<31:24>(v6459)
  t714 = extract<23:16>(v6459)
  t715 = extract<15:8>(v6459)
  t716 = (v6539 - 0x12)
  t717 = (extract<31:0>(v6550) + zext<?>(v6559))
  t718 = extract<63:56>(v6809)
  t719 = extract<55:48>(v6809)
  t720 = extract<47:40>(v6809)
  t721 = extract<39:32>(v6809)
  t722 = extract<31:24>(v6809)
  t723 = extract<23:16>(v6809)
  t724 = extract<15:8>(v6809)
  t725 = extract<63:56>(v6525)
  t726 = extract<55:48>(v6525)
  t727 = extract<47:40>(v6525)
  t728 = extract<39:32>(v6525)
  t729 = extract<31:24>(v6525)
  t730 = extract<23:16>(v6525)
  t731 = extract<15:8>(v6525)
  t732 = extract<63:56>(v6703)
  t733 = extract<55:48>(v6703)
  t734 = extract<47:40>(v6703)
  t735 = extract<39:32>(v6703)
  t736 = extract<31:24>(v6703)
  t737 = extract<23:16>(v6703)
  t738 = extract<15:8>(v6703)
  t739 = extract<63:56>(v6750)
  t740 = extract<55:48>(v6750)
  t741 = extract<47:40>(v6750)
  t742 = extract<39:32>(v6750)
  t743 = extract<31:24>(v6750)
  t744 = extract<23:16>(v6750)
  t745 = extract<15:8>(v6750)
  t746 = ((((v6795 == 0) ? 0x1 : 0x0) | 0x1) & 0xe7)
  t747 = zext<?>(v6871)
  t748 = extract<63:56>(v6893)
  t749 = extract<55:48>(v6893)
  t750 = extract<47:40>(v6893)
  t751 = extract<39:32>(v6893)
  t752 = extract<31:24>(v6893)
  t753 = extract<23:16>(v6893)
  t754 = extract<15:8>(v6893)
  t755 = extract<63:56>(v7056)
  t756 = extract<55:48>(v7056)
  t757 = extract<47:40>(v7056)
  t758 = extract<39:32>(v7056)
  t759 = extract<31:24>(v7056)
  t760 = extract<23:16>(v7056)
  t761 = extract<15:8>(v7056)
  t762 = extract<63:56>(v7121)
  t763 = extract<55:48>(v7121)
  t764 = extract<47:40>(v7121)
  t765 = extract<39:32>(v7121)
  t766 = extract<31:24>(v7121)
  t767 = extract<23:16>(v7121)
  t768 = extract<15:8>(v7121)
  t769 = extract<63:56>(v7235)
  t770 = extract<55:48>(v7235)
  t771 = extract<47:40>(v7235)
  t772 = extract<39:32>(v7235)
  t773 = extract<31:24>(v7235)
  t774 = extract<23:16>(v7235)
  t775 = extract<15:8>(v7235)
  t776 = extract<63:56>(v7380)
  t777 = extract<55:48>(v7380)
  t778 = extract<47:40>(v7380)
  t779 = extract<39:32>(v7380)
  t780 = extract<31:24>(v7380)
  t781 = extract<23:16>(v7380)
  t782 = extract<15:8>(v7380)
  t783 = extract<63:56>(v7730)
  t784 = extract<55:48>(v7730)
  t785 = extract<47:40>(v7730)
  t786 = extract<39:32>(v7730)
  t787 = extract<31:24>(v7730)
  t788 = extract<23:16>(v7730)
  t789 = extract<15:8>(v7730)
  t790 = extract<63:56>(v7796)
  t791 = extract<55:48>(v7796)
  t792 = extract<47:40>(v7796)
  t793 = extract<39:32>(v7796)
  t794 = extract<31:24>(v7796)
  t795 = extract<23:16>(v7796)
  t796 = extract<15:8>(v7796)
  t797 = (v8260 - v8267)
  t798 = (extract<31:0>(v8286) & extract<31:0>(v8207))
  t799 = extract<63:56>(v8534)
  t800 = extract<55:48>(v8534)
  t801 = extract<47:40>(v8534)
  t802 = extract<39:32>(v8534)
  t803 = extract<31:24>(v8534)
  t804 = extract<23:16>(v8534)
  t805 = extract<15:8>(v8534)
  t806 = ((v8580 == 1) ? 0x1 : 0x0)
  t807 = extract<63:56>(v8632)
  t808 = extract<55:48>(v8632)
  t809 = extract<47:40>(v8632)
  t810 = extract<39:32>(v8632)
  t811 = extract<31:24>(v8632)
  t812 = extract<23:16>(v8632)
  t813 = extract<15:8>(v8632)
  t814 = extract<63:56>(v8645)
  t815 = extract<55:48>(v8645)
  t816 = extract<47:40>(v8645)
  t817 = extract<39:32>(v8645)
  t818 = extract<31:24>(v8645)
  t819 = extract<23:16>(v8645)
  t820 = extract<15:8>(v8645)
  t821 = extract<63:56>(v8658)
  t822 = extract<55:48>(v8658)
  t823 = extract<47:40>(v8658)
  t824 = extract<39:32>(v8658)
  t825 = extract<31:24>(v8658)
  t826 = extract<23:16>(v8658)
  t827 = extract<15:8>(v8658)
  t828 = extract<63:56>(v8671)
  t829 = extract<55:48>(v8671)
  t830 = extract<47:40>(v8671)
  t831 = extract<39:32>(v8671)
  t832 = extract<31:24>(v8671)
  t833 = extract<23:16>(v8671)
  t834 = extract<15:8>(v8671)
  t835 = (v8721 - v8728)
  t836 = (0x1 & ((v8580 == 1) ? 0x1 : 0x0))
  t837 = zext<?>(v8747)
  t838 = (extract<31:0>(v8745) & v8748)
  t839 = extract<63:56>(v8865)
  t840 = extract<55:48>(v8865)
  t841 = extract<47:40>(v8865)
  t842 = extract<39:32>(v8865)
  t843 = extract<31:24>(v8865)
  t844 = extract<23:16>(v8865)
  t845 = extract<15:8>(v8865)
  t846 = extract<63:56>(v8952)
  t847 = extract<55:48>(v8952)
  t848 = extract<47:40>(v8952)
  t849 = extract<39:32>(v8952)
  t850 = extract<31:24>(v8952)
  t851 = extract<23:16>(v8952)
  t852 = extract<15:8>(v8952)
  t853 = extract<63:56>(v8996)
  t854 = extract<55:48>(v8996)
  t855 = extract<47:40>(v8996)
  t856 = extract<39:32>(v8996)
  t857 = extract<31:24>(v8996)
  t858 = extract<23:16>(v8996)
  t859 = extract<15:8>(v8996)
  t860 = extract<63:56>(v9047)
  t861 = extract<55:48>(v9047)
  t862 = extract<47:40>(v9047)
  t863 = extract<39:32>(v9047)
  t864 = extract<31:24>(v9047)
  t865 = extract<23:16>(v9047)
  t866 = extract<15:8>(v9047)
  t867 = extract<63:56>(v9093)
  t868 = extract<55:48>(v9093)
  t869 = extract<47:40>(v9093)
  t870 = extract<39:32>(v9093)
  t871 = extract<31:24>(v9093)
  t872 = extract<23:16>(v9093)
  t873 = extract<15:8>(v9093)
  t874 = (extract<31:0>(v9176) & 0x19a18cd)
  t875 = (v9160 - v9153)
  t876 = (extract<31:0>(v9169) + zext<?>(v9193))
  t877 = (v9160 - v9208)
  t878 = (v9199 - (v9183 + zext<?>(v9217)))
  t879 = (v9223 + 0xcd0c66)
  t880 = extract<63:56>(v9269)
  t881 = extract<55:48>(v9269)
  t882 = extract<47:40>(v9269)
  t883 = extract<39:32>(v9269)
  t884 = extract<31:24>(v9269)
  t885 = extract<23:16>(v9269)
  t886 = extract<15:8>(v9269)
  t887 = extract<63:56>(v9312)
  t888 = extract<55:48>(v9312)
  t889 = extract<47:40>(v9312)
  t890 = extract<39:32>(v9312)
  t891 = extract<31:24>(v9312)
  t892 = extract<23:16>(v9312)
  t893 = extract<15:8>(v9312)
  t894 = extract<63:56>(v9427)
  t895 = extract<55:48>(v9427)
  t896 = extract<47:40>(v9427)
  t897 = extract<39:32>(v9427)
  t898 = extract<31:24>(v9427)
  t899 = extract<23:16>(v9427)
  t900 = extract<15:8>(v9427)
  t901 = extract<63:56>(v9431)
  t902 = extract<55:48>(v9431)
  t903 = extract<47:40>(v9431)
  t904 = extract<39:32>(v9431)
  t905 = extract<31:24>(v9431)
  t906 = extract<23:16>(v9431)
  t907 = extract<15:8>(v9431)
  t908 = extract<63:56>(v9447)
  t909 = extract<55:48>(v9447)
  t910 = extract<47:40>(v9447)
  t911 = extract<39:32>(v9447)
  t912 = extract<31:24>(v9447)
  t913 = extract<23:16>(v9447)
  t914 = extract<15:8>(v9447)
  t915 = extract<63:56>(v9405)
  t916 = extract<55:48>(v9405)
  t917 = extract<47:40>(v9405)
  t918 = extract<39:32>(v9405)
  t919 = extract<31:24>(v9405)
  t920 = extract<23:16>(v9405)
  t921 = extract<15:8>(v9405)
  t922 = extract<63:56>(v9439)
  t923 = extract<55:48>(v9439)
  t924 = extract<47:40>(v9439)
  t925 = extract<39:32>(v9439)
  t926 = extract<31:24>(v9439)
  t927 = extract<23:16>(v9439)
  t928 = extract<15:8>(v9439)
  t929 = extract<7:0>(v9694)
  t930 = (0x2 * extract<7:0>(v9694))
  t931 = (0x3 * extract<7:0>(v9694))
  t932 = (0x4 * extract<7:0>(v9694))
  t933 = (0x5 * extract<7:0>(v9694))
  t934 = (0x6 * extract<7:0>(v9694))
  t935 = (0x7 * extract<7:0>(v9694))
  t936 = (0x8 * extract<7:0>(v9694))
  t937 = (0x9 * extract<7:0>(v9694))
  t938 = (0xa * extract<7:0>(v9694))
  t939 = (0xb * extract<7:0>(v9694))
  t940 = (0xc * extract<7:0>(v9694))
  t941 = (0xd * extract<7:0>(v9694))
  t942 = (0xe * extract<7:0>(v9694))
  t943 = (0xf * extract<7:0>(v9694))
  t944 = (0x10 * extract<7:0>(v9694))
  t945 = (0x11 * extract<7:0>(v9694))
  t946 = (0x12 * extract<7:0>(v9694))
  t947 = (0x13 * extract<7:0>(v9694))
  t948 = (0x14 * extract<7:0>(v9694))
  t949 = (0x15 * extract<7:0>(v9694))
  t950 = (0x16 * extract<7:0>(v9694))
  t951 = (0x17 * extract<7:0>(v9694))
  t952 = (0x18 * extract<7:0>(v9694))
  t953 = (0x19 * extract<7:0>(v9694))
  t954 = (0x1a * extract<7:0>(v9694))
  t955 = (0x1b * extract<7:0>(v9694))
  t956 = (0x1c * extract<7:0>(v9694))
  t957 = (0x1d * extract<7:0>(v9694))
  t958 = (0x1e * extract<7:0>(v9694))
  t959 = (0x1f * extract<7:0>(v9694))
  t960 = (0x20 * extract<7:0>(v9694))
  t961 = (0x21 * extract<7:0>(v9694))
  t962 = (0x22 * extract<7:0>(v9694))
  t963 = (0x23 * extract<7:0>(v9694))
  t964 = (0x24 * extract<7:0>(v9694))
  t965 = (0x25 * extract<7:0>(v9694))
  t966 = (0x26 * extract<7:0>(v9694))
  t967 = (0x27 * extract<7:0>(v9694))
  t968 = (0x28 * extract<7:0>(v9694))
  t969 = (0x29 * extract<7:0>(v9694))
  t970 = (0x2a * extract<7:0>(v9694))
  t971 = (0x2b * extract<7:0>(v9694))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f052a5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181409f9d: mov rbp, rsp
    rbp = v2770;

    // 0x181409fa7: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x181409faf: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181409fcb: mov rcx, r13
    rcx = v2805;

    // 0x181409fd1: mov rax, rcx
    rax = v2809;

    // 0x18140a024: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18140a04d: imul rsi, rax
    rsi = v2829;

    // 0x18140a057: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x18140a060: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x18140a069: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x18140a075: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x18140a07e: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x18140a08d: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x18140a09c: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x18140a0ab: movzx esi, byte ptr [r12 + 0xc8]
    rsi = t1;

    // 0x18140a0b7: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18140a0bf: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x18140a0ce: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18140a0f8: mov rdi, rcx
    rdi = v2809;

    // 0x18140a10b: imul r8, rax
    r8 = v3144;

    // 0x18140a130: mov rdi, rcx
    rdi = v2809;

    // 0x18140a143: imul r8, rax
    r8 = v3206;

    // 0x18140a168: mov rdi, rcx
    rdi = v2809;

    // 0x18140a17b: imul r8, rax
    r8 = v3268;

    // 0x18140a193: mov rdx, r9
    rdx = v3084;

    // 0x18140a196: sub rdx, r13
    rdx = t2;

    // 0x18140a1d1: mov rdi, rcx
    rdi = v2809;

    // 0x18140a1e4: imul r8, rax
    r8 = v3387;

    // 0x18140a212: add rdx, r9
    rdx = v3442;

    // 0x18140a229: sub rdi, rsi
    rdi = t3;

    // 0x18140a236: add r8, rdi
    r8 = t4;

    // 0x18140a23d: add r8, rsi
    r8 = v3082;

    // 0x18140a25b: mov rdi, rbx
    rdi = v2792;

    // 0x18140a27e: mov r8, rcx
    r8 = v2809;

    // 0x18140a291: imul r9, rax
    r9 = v3583;

    // 0x18140a2bf: add rdi, r10
    rdi = v3638;

    // 0x18140a2c6: mov rdx, qword ptr [rdx + r13]
    rdx = v3504;

    // 0x18140a2db: mov rdx, qword ptr [rdx + rdi]
    rdx = v3504;

    // 0x18140a2f0: mov rdi, rcx
    rdi = v2809;

    // 0x18140a303: imul r8, rax
    r8 = v3711;

    // 0x18140a335: add rdx, r9
    rdx = v3766;

    // 0x18140a342: mov rdx, qword ptr [rdi + rdx]
    rdx = v3504;

    // 0x18140a357: mov rdi, rcx
    rdi = v2809;

    // 0x18140a36a: imul r8, rax
    r8 = v3833;

    // 0x18140a398: add rdx, r9
    rdx = v3888;

    // 0x18140a3a5: mov r14, qword ptr [rdi + rdx]
    r14 = v3504;

    // 0x18140a3b6: mov rdi, rcx
    rdi = v2809;

    // 0x18140a3c9: imul r8, rax
    r8 = v3933;

    // 0x18140a3dd: mov edx, dword ptr [rdi + rdx]
    rdx = t5;

    // 0x18140a3f0: mov r8, rcx
    r8 = v2809;

    // 0x18140a42d: imul r9, rax
    r9 = v3994;

    // 0x18140a445: mov r9, r13
    r9 = v2805;

    // 0x18140a458: imul r10, rax
    r10 = v4083;

    // 0x18140a47a: mov r8, rcx
    r8 = v2809;

    // 0x18140a48d: imul r9, rax
    r9 = v4137;

    // 0x18140a4cc: mov r8, rcx
    r8 = v2809;

    // 0x18140a4df: imul r9, rax
    r9 = v4218;

    // 0x18140a4f3: mov edx, dword ptr [rbp - 0x30]
    rdx = t1;

    // 0x18140a507: mov rsi, rcx
    rsi = v2809;

    // 0x18140a51a: imul r8, rax
    r8 = v4278;

    // 0x18140a541: imul r8, rax
    r8 = v4325;

    // 0x18140a563: mov rcx, r14
    rcx = v3910;

    // 0x18140a566: and rcx, r9
    rcx = t6;

    // 0x18140a569: lea r8, [r14 + 0x10]
    r8 = t7;

    // 0x18140a56d: and r8, r9
    r8 = t8;

    // 0x18140a570: mov r10, r14
    r10 = v3910;

    // 0x18140a573: shr r10, 0x23
    r10 = t9;

    // 0x18140a57a: adc r10d, 0
    r10 = t10;

    // 0x18140a57e: shl r10, 0x23
    r10 = t11;

    // 0x18140a582: or r10, r8
    r10 = t12;

    // 0x18140a585: sub r13, r10
    r13 = t13;

    // 0x18140a58f: imul r13, rax
    r13 = v4435;

    // 0x18140a5aa: sub rax, r10
    rax = t14;

    // 0x18140a5ad: sub rax, r13
    rax = t15;

    // 0x18140a5ba: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2981;

    // 0x18140a5be: mov r9, rdx
    r9 = v4504;

    // 0x18140a5c1: xor r9, r8
    r9 = t16;

    // 0x18140a5c4: imul r9, r8
    r9 = t17;

    // 0x18140a5c8: mov rcx, r9
    rcx = v4515;

    // 0x18140a5cb: shr rcx, 0x3c
    rcx = t18;

    // 0x18140a5cf: mov r10, r9
    r10 = v4515;

    // 0x18140a5d2: shr r10, 0x20
    r10 = t19;

    // 0x18140a5d6: shr r10, cl
    r10 = t20;

    // 0x18140a5e3: add rcx, rax
    rcx = t21;

    // 0x18140a5e6: mov r13, rcx
    r13 = v4546;

    // 0x18140a5e9: xor r10, r9
    r10 = t22;

    // 0x18140a5ec: imul r10, r8
    r10 = t23;

    // 0x18140a5f0: mov r14, r10
    r14 = v4563;

    // 0x18140a5fd: mov r8, rdx
    r8 = v4504;

    // 0x18140a600: xor r8, rax
    r8 = t24;

    // 0x18140a603: imul r8, rax
    r8 = t25;

    // 0x18140a607: mov rcx, r8
    rcx = v4580;

    // 0x18140a60a: shr rcx, 0x3c
    rcx = t26;

    // 0x18140a60e: mov r10, r8
    r10 = v4580;

    // 0x18140a611: shr r10, 0x20
    r10 = t27;

    // 0x18140a615: shr r10, cl
    r10 = t28;

    // 0x18140a622: mov r11, rdx
    r11 = v4504;

    // 0x18140a625: xor r11, r9
    r11 = t29;

    // 0x18140a628: imul r11, r9
    r11 = t30;

    // 0x18140a62c: mov rcx, r11
    rcx = v4620;

    // 0x18140a62f: shr rcx, 0x3c
    rcx = t31;

    // 0x18140a633: mov rbx, r11
    rbx = v4620;

    // 0x18140a636: shr rbx, 0x20
    rbx = t32;

    // 0x18140a63a: shr rbx, cl
    rbx = t33;

    // 0x18140a63d: xor r10, r8
    r10 = t34;

    // 0x18140a640: imul r10, rax
    r10 = t35;

    // 0x18140a644: xor rbx, r11
    rbx = t36;

    // 0x18140a647: imul rbx, r9
    rbx = t37;

    // 0x18140a64b: xor rbx, r10
    rbx = t38;

    // 0x18140a658: xor r9, rbx
    r9 = t39;

    // 0x18140a665: mov rax, rdx
    rax = v4504;

    // 0x18140a668: xor rax, r8
    rax = t40;

    // 0x18140a66b: imul rax, r8
    rax = t41;

    // 0x18140a66f: mov rcx, rax
    rcx = v4698;

    // 0x18140a672: shr rcx, 0x3c
    rcx = t42;

    // 0x18140a676: mov r11, rax
    r11 = v4698;

    // 0x18140a679: shr r11, 0x20
    r11 = t43;

    // 0x18140a67d: shr r11, cl
    r11 = t44;

    // 0x18140a680: xor r11, rax
    r11 = t45;

    // 0x18140a683: imul r11, r8
    r11 = t46;

    // 0x18140a687: xor r11, r10
    r11 = t47;

    // 0x18140a694: xor rcx, r11
    rcx = t48;

    // 0x18140a6a3: xor r14, r10
    r14 = t49;

    // 0x18140a6b7: add rax, r14
    rax = t50;

    // 0x18140a6bc: or rcx, r9
    rcx = t51;

    // 0x18140a6bf: sete bl
    rbx = t52;

    // 0x18140a6cc: xor rdx, r9
    rdx = t53;

    // 0x18140a6cf: imul rdx, r9
    rdx = t54;

    // 0x18140a6d3: mov rcx, rdx
    rcx = v4822;

    // 0x18140a6d6: shr rcx, 0x3c
    rcx = t55;

    // 0x18140a6e1: mov r12, rdx
    r12 = v4822;

    // 0x18140a6e4: shr r12, 0x20
    r12 = t56;

    // 0x18140a6e8: shr r12, cl
    r12 = t57;

    // 0x18140a6f5: mov r14, qword ptr [rbp - 0x68]
    r14 = v3020;

    // 0x18140a6fe: xor r12, rdx
    r12 = t58;

    // 0x18140a701: imul r12, r9
    r12 = t59;

    // 0x18140a705: xor r12, r10
    r12 = t60;

    // 0x18140a717: sete dil
    rdi = t61;

    // 0x18140a71b: mov r14, rdi
    r14 = v4906;

    // 0x18140a728: mov r11, qword ptr [rbp - 0x40]
    r11 = v3677;

    // 0x18140a72c: mov r10, r11
    r10 = v4912;

    // 0x18140a72f: xor r10, r9
    r10 = t62;

    // 0x18140a732: imul r10, r9
    r10 = t63;

    // 0x18140a736: mov rcx, r10
    rcx = v4923;

    // 0x18140a739: shr rcx, 0x3c
    rcx = t64;

    // 0x18140a73d: mov rdi, r10
    rdi = v4923;

    // 0x18140a740: shr rdi, 0x20
    rdi = t65;

    // 0x18140a744: shr rdi, cl
    rdi = t66;

    // 0x18140a747: and r14d, ebx
    r14 = t67;

    // 0x18140a751: xor rdi, r10
    rdi = t68;

    // 0x18140a754: imul rdi, r9
    rdi = t69;

    // 0x18140a762: mov r10, r11
    r10 = v4912;

    // 0x18140a765: mov rbx, r11
    rbx = v4912;

    // 0x18140a768: xor r10, r9
    r10 = t70;

    // 0x18140a76b: imul r10, r9
    r10 = t71;

    // 0x18140a76f: mov rcx, r10
    rcx = v4995;

    // 0x18140a772: shr rcx, 0x3c
    rcx = t72;

    // 0x18140a776: mov r11, r10
    r11 = v4995;

    // 0x18140a779: shr r11, 0x20
    r11 = t73;

    // 0x18140a77d: shr r11, cl
    r11 = t74;

    // 0x18140a780: xor r11, r10
    r11 = t75;

    // 0x18140a783: imul r11, r9
    r11 = t76;

    // 0x18140a787: xor r11, rdi
    r11 = t77;

    // 0x18140a794: xor r9, r11
    r9 = t78;

    // 0x18140a797: mov r10, rbx
    r10 = v4986;

    // 0x18140a79a: mov r12, rbx
    r12 = v4986;

    // 0x18140a79d: xor r10, r8
    r10 = t79;

    // 0x18140a7a0: imul r10, r8
    r10 = t80;

    // 0x18140a7a4: mov rcx, r10
    rcx = v5062;

    // 0x18140a7a7: shr rcx, 0x3c
    rcx = t81;

    // 0x18140a7ab: mov r11, r10
    r11 = v5062;

    // 0x18140a7ae: shr r11, 0x20
    r11 = t82;

    // 0x18140a7b2: shr r11, cl
    r11 = t83;

    // 0x18140a7b5: xor r11, r10
    r11 = t84;

    // 0x18140a7b8: imul r11, r8
    r11 = t85;

    // 0x18140a7bc: xor r11, rdi
    r11 = t86;

    // 0x18140a7c9: xor rcx, r11
    rcx = t87;

    // 0x18140a7cc: mov rdx, rcx
    rdx = v5111;

    // 0x18140a7cf: imul rax, r14
    rax = t88;

    // 0x18140a7f4: sub r8, rax
    r8 = t89;

    // 0x18140a7fb: or rdx, r9
    rdx = t90;

    // 0x18140a802: sete bl
    rbx = t91;

    // 0x18140a80f: mov r10, r12
    r10 = v5053;

    // 0x18140a812: xor r10, r9
    r10 = t92;

    // 0x18140a815: imul r10, r9
    r10 = t93;

    // 0x18140a819: mov rcx, r10
    rcx = v5204;

    // 0x18140a81c: shr rcx, 0x3c
    rcx = t94;

    // 0x18140a820: mov r11, r10
    r11 = v5204;

    // 0x18140a823: shr r11, 0x20
    r11 = t95;

    // 0x18140a827: shr r11, cl
    r11 = t96;

    // 0x18140a834: mov edx, dword ptr [rbp - 0x20]
    rdx = t5;

    // 0x18140a83a: xor r11, r10
    r11 = t97;

    // 0x18140a83d: imul r11, r9
    r11 = t98;

    // 0x18140a846: xor r11, rdi
    r11 = t99;

    // 0x18140a853: xor rdx, r11
    rdx = t100;

    // 0x18140a862: sete dl
    rdx = t101;

    // 0x18140a86a: mov r10, rdx
    r10 = v5297;

    // 0x18140a87b: mov rsi, r12
    rsi = v5053;

    // 0x18140a87e: xor rsi, rdx
    rsi = t102;

    // 0x18140a881: imul rsi, rdx
    rsi = t103;

    // 0x18140a885: mov rcx, rsi
    rcx = v5328;

    // 0x18140a888: shr rcx, 0x3c
    rcx = t104;

    // 0x18140a88c: mov r9, rsi
    r9 = v5328;

    // 0x18140a88f: shr r9, 0x20
    r9 = t105;

    // 0x18140a893: shr r9, cl
    r9 = t106;

    // 0x18140a896: xor r9, rsi
    r9 = t107;

    // 0x18140a899: imul r9, rdx
    r9 = t108;

    // 0x18140a89d: xor r9, rdi
    r9 = t109;

    // 0x18140a8a0: add r8, rax
    r8 = v5120;

    // 0x18140a8a3: sub r9, r8
    r9 = t110;

    // 0x18140a8b0: add rbx, r9
    rbx = t111;

    // 0x18140a8b7: add rbx, r8
    rbx = v5375;

    // 0x18140a8c4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2994;

    // 0x18140a8c8: mov rdi, rdx
    rdi = v5415;

    // 0x18140a8cb: xor rdi, rsi
    rdi = t112;

    // 0x18140a8ce: imul rdi, rsi
    rdi = t113;

    // 0x18140a8d2: mov rcx, rdi
    rcx = v5426;

    // 0x18140a8d5: shr rcx, 0x3c
    rcx = t114;

    // 0x18140a8d9: mov rax, rdi
    rax = v5426;

    // 0x18140a8dc: shr rax, 0x20
    rax = t115;

    // 0x18140a8e0: shr rax, cl
    rax = t116;

    // 0x18140a8ed: mov r9, rdx
    r9 = v5415;

    // 0x18140a8f0: mov r10, rdx
    r10 = v5415;

    // 0x18140a8f3: xor r9, r8
    r9 = t117;

    // 0x18140a8f6: imul r9, r8
    r9 = t118;

    // 0x18140a8fa: mov rcx, r9
    rcx = v5468;

    // 0x18140a8fd: shr rcx, 0x3c
    rcx = t119;

    // 0x18140a901: mov rdx, r9
    rdx = v5468;

    // 0x18140a904: shr rdx, 0x20
    rdx = t120;

    // 0x18140a908: shr rdx, cl
    rdx = t121;

    // 0x18140a90b: xor rax, rdi
    rax = t122;

    // 0x18140a90e: imul rax, rsi
    rax = t123;

    // 0x18140a912: xor rdx, r9
    rdx = t124;

    // 0x18140a915: imul rdx, r8
    rdx = t125;

    // 0x18140a919: xor rax, rdx
    rax = t126;

    // 0x18140a926: xor rcx, rax
    rcx = t127;

    // 0x18140a929: mov r8, rcx
    r8 = v5528;

    // 0x18140a93d: mov rsi, r10
    rsi = v5459;

    // 0x18140a940: xor rsi, rax
    rsi = t128;

    // 0x18140a943: imul rsi, rax
    rsi = t129;

    // 0x18140a947: mov rcx, rsi
    rcx = v5559;

    // 0x18140a94a: shr rcx, 0x3c
    rcx = t130;

    // 0x18140a94e: mov rdi, rsi
    rdi = v5559;

    // 0x18140a951: shr rdi, 0x20
    rdi = t131;

    // 0x18140a955: shr rdi, cl
    rdi = t132;

    // 0x18140a958: xor rdi, rsi
    rdi = t133;

    // 0x18140a95b: imul rdi, rax
    rdi = t134;

    // 0x18140a95f: xor rdi, rdx
    rdi = t135;

    // 0x18140a96c: xor rax, rdi
    rax = t136;

    // 0x18140a96f: mov r9, rax
    r9 = v5608;

    // 0x18140a983: mov rsi, r10
    rsi = v5459;

    // 0x18140a986: xor rsi, rax
    rsi = t137;

    // 0x18140a989: imul rsi, rax
    rsi = t138;

    // 0x18140a98d: mov rcx, rsi
    rcx = v5639;

    // 0x18140a990: shr rcx, 0x3c
    rcx = t139;

    // 0x18140a994: mov rdi, rsi
    rdi = v5639;

    // 0x18140a997: shr rdi, 0x20
    rdi = t140;

    // 0x18140a99b: shr rdi, cl
    rdi = t141;

    // 0x18140a99e: xor rdi, rsi
    rdi = t142;

    // 0x18140a9a1: imul rdi, rax
    rdi = t143;

    // 0x18140a9a5: xor rdi, rdx
    rdi = t144;

    // 0x18140a9b2: xor rax, rdi
    rax = t145;

    // 0x18140a9b5: mov rcx, rax
    rcx = v5688;

    // 0x18140a9bc: mov r14, r15
    r14 = v2794;

    // 0x18140a9c6: mov r15, qword ptr [rbp - 0x48]
    r15 = v2868;

    // 0x18140a9d7: sub rdi, rbx
    rdi = t146;

    // 0x18140a9e5: mov rax, r9
    rax = v5615;

    // 0x18140a9e8: or rax, r8
    rax = t147;

    // 0x18140a9ed: or rax, rcx
    rax = t148;

    // 0x18140a9f0: sete sil
    rsi = t149;

    // 0x18140a9fe: mov r8, r10
    r8 = v5459;

    // 0x18140aa01: xor r8, rax
    r8 = t150;

    // 0x18140aa04: imul r8, rax
    r8 = t151;

    // 0x18140aa08: mov rcx, r8
    rcx = v5795;

    // 0x18140aa0b: shr rcx, 0x3c
    rcx = t152;

    // 0x18140aa0f: mov r9, r8
    r9 = v5795;

    // 0x18140aa12: shr r9, 0x20
    r9 = t153;

    // 0x18140aa16: shr r9, cl
    r9 = t154;

    // 0x18140aa1c: xor r9, r8
    r9 = t155;

    // 0x18140aa1f: imul r9, rax
    r9 = t156;

    // 0x18140aa23: xor r9, rdx
    r9 = t157;

    // 0x18140aa2d: mov rax, r9
    rax = v5842;

    // 0x18140aa30: sub rax, rbx
    rax = t158;

    // 0x18140aa33: sub rax, rdi
    rax = v5862;

    // 0x18140aa40: mov r9, qword ptr [rbp - 0x18]
    r9 = v2981;

    // 0x18140aa44: mov r8, r9
    r8 = v5880;

    // 0x18140aa47: xor r8, rsi
    r8 = t159;

    // 0x18140aa4a: imul r8, rsi
    r8 = t160;

    // 0x18140aa4e: mov rcx, r8
    rcx = v5891;

    // 0x18140aa51: shr rcx, 0x3c
    rcx = t161;

    // 0x18140aa55: mov r10, r8
    r10 = v5891;

    // 0x18140aa58: shr r10, 0x20
    r10 = t162;

    // 0x18140aa5c: shr r10, cl
    r10 = t163;

    // 0x18140aa69: add rdx, rax
    rdx = t164;

    // 0x18140aa6c: xor r10, r8
    r10 = t165;

    // 0x18140aa6f: imul r10, rsi
    r10 = t166;

    // 0x18140aa7d: mov rsi, r9
    rsi = v5880;

    // 0x18140aa80: xor rsi, rax
    rsi = t167;

    // 0x18140aa83: imul rsi, rax
    rsi = t168;

    // 0x18140aa87: mov rcx, rsi
    rcx = v5952;

    // 0x18140aa8a: shr rcx, 0x3c
    rcx = t169;

    // 0x18140aa8e: mov r8, rsi
    r8 = v5952;

    // 0x18140aa91: shr r8, 0x20
    r8 = t170;

    // 0x18140aa95: shr r8, cl
    r8 = t171;

    // 0x18140aa98: xor r8, rsi
    r8 = t172;

    // 0x18140aa9b: imul r8, rax
    r8 = t173;

    // 0x18140aa9f: xor r8, r10
    r8 = t174;

    // 0x18140aaac: xor rax, r8
    rax = t175;

    // 0x18140aab9: mov r11, r9
    r11 = v5880;

    // 0x18140aabc: xor r11, r8
    r11 = t176;

    // 0x18140aabf: imul r11, r8
    r11 = t177;

    // 0x18140aac3: mov rcx, r11
    rcx = v6019;

    // 0x18140aac6: shr rcx, 0x3c
    rcx = t178;

    // 0x18140aaca: mov rsi, r11
    rsi = v6019;

    // 0x18140aacd: shr rsi, 0x20
    rsi = t179;

    // 0x18140aad1: shr rsi, cl
    rsi = t180;

    // 0x18140aad4: xor rsi, r11
    rsi = t181;

    // 0x18140aad7: imul rsi, r8
    rsi = t182;

    // 0x18140aadb: xor rsi, r10
    rsi = t183;

    // 0x18140aae8: mov r13, r9
    r13 = v5880;

    // 0x18140aaeb: xor r13, r8
    r13 = t184;

    // 0x18140aaee: imul r13, r8
    r13 = t185;

    // 0x18140aaf2: mov rcx, r13
    rcx = v6077;

    // 0x18140aaf5: shr rcx, 0x3c
    rcx = t186;

    // 0x18140aaf9: mov r11, r13
    r11 = v6077;

    // 0x18140aafc: shr r11, 0x20
    r11 = t187;

    // 0x18140ab00: shr r11, cl
    r11 = t188;

    // 0x18140ab0d: xor rcx, rsi
    rcx = t189;

    // 0x18140ab10: or rcx, rax
    rcx = t190;

    // 0x18140ab13: xor r11, r13
    r11 = t191;

    // 0x18140ab16: imul r11, r8
    r11 = t192;

    // 0x18140ab1a: xor r11, r10
    r11 = t193;

    // 0x18140ab27: xor r13, r11
    r13 = t194;

    // 0x18140ab32: mov r11, qword ptr [rbp - 0x10]
    r11 = v3336;

    // 0x18140ab40: add rsi, rbx
    rsi = v5405;

    // 0x18140ab4d: sub rax, rsi
    rax = t195;

    // 0x18140ab58: or r13, rcx
    r13 = t196;

    // 0x18140ab60: sete cl
    rcx = t197;

    // 0x18140ab66: mov r8, rcx
    r8 = v6212;

    // 0x18140ab73: mov r13, r9
    r13 = v5880;

    // 0x18140ab76: xor r13, r11
    r13 = t198;

    // 0x18140ab79: imul r13, r11
    r13 = t199;

    // 0x18140ab7d: mov rcx, r13
    rcx = v6232;

    // 0x18140ab80: shr rcx, 0x3c
    rcx = t200;

    // 0x18140ab84: mov r14, r13
    r14 = v6232;

    // 0x18140ab87: shr r14, 0x20
    r14 = t201;

    // 0x18140ab8b: shr r14, cl
    r14 = t202;

    // 0x18140ab8e: xor r14, r13
    r14 = t203;

    // 0x18140ab91: imul r14, r11
    r14 = t204;

    // 0x18140ab95: xor r14, r10
    r14 = t205;

    // 0x18140ab9f: mov rcx, r14
    rcx = v6272;

    // 0x18140aba2: sub rcx, rbx
    rcx = t206;

    // 0x18140aba5: sub rcx, rdi
    rcx = v6292;

    // 0x18140aba8: sub rcx, rdx
    rcx = v6300;

    // 0x18140abab: sub rcx, rax
    rcx = v6308;

    // 0x18140abb8: add rdx, rcx
    rdx = t207;

    // 0x18140abbb: add rsi, qword ptr [rbp - 0x70]
    rsi = t208;

    // 0x18140abbf: add rsi, rax
    rsi = v6334;

    // 0x18140abcc: add rax, rsi
    rax = t209;

    // 0x18140abda: add rax, rdx
    rax = v6352;

    // 0x18140abe1: mov r13, qword ptr [rbp - 0x50]
    r13 = v2994;

    // 0x18140abe5: sub r9, r13
    r9 = t210;

    // 0x18140abe8: or r15, qword ptr [rbp - 0x20]
    r15 = v5742;

    // 0x18140abfa: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2937;

    // 0x18140ac01: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5273;

    // 0x18140ac08: or rcx, qword ptr [rbp - 0x38]
    rcx = t211;

    // 0x18140ac0c: setne cl
    rcx = t212;

    // 0x18140ac0f: or cl, sil
    rcx = t213;

    // 0x18140ac12: and cl, al
    rcx = t214;

    // 0x18140ac14: movzx r11d, cl
    r11 = t215;

    // 0x18140ac18: mov rax, r11
    rax = v6460;

    // 0x18140ac1b: or rax, r15
    rax = v6462;

    // 0x18140ac22: imul r9, rax
    r9 = t216;

    // 0x18140ac26: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3677;

    // 0x18140ac2a: sub rcx, r13
    rcx = t217;

    // 0x18140ac2d: sub rcx, r9
    rcx = t218;

    // 0x18140ac30: or r12, r8
    r12 = v6219;

    // 0x18140ac37: mov r8, r12
    r8 = v6504;

    // 0x18140ac3a: add rcx, r9
    rcx = v6482;

    // 0x18140ac3d: add rcx, r13
    rcx = t219;

    // 0x18140ac40: mov r9, qword ptr [rbp - 0x58]
    r9 = v3799;

    // 0x18140ac44: lea rdi, [r9 + 0x12]
    rdi = t220;

    // 0x18140ac52: and rdi, rax
    rdi = t221;

    // 0x18140ac55: mov rax, r9
    rax = v6533;

    // 0x18140ac58: mov r10, r9
    r10 = v6533;

    // 0x18140ac5b: shr rax, 0x23
    rax = t222;

    // 0x18140ac63: adc eax, 0
    rax = t223;

    // 0x18140ac66: shl rax, 0x23
    rax = t224;

    // 0x18140ac6a: or rax, rdi
    rax = t225;

    // 0x18140ac77: imul rdi, rax
    rdi = t226;

    // 0x18140ac7b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3020;

    // 0x18140ac7f: sub rdi, rsi
    rdi = t227;

    // 0x18140ac82: mov r9, qword ptr [rbp - 0x30]
    r9 = v5141;

    // 0x18140ac8a: sub rax, rsi
    rax = t228;

    // 0x18140ac8d: sub rax, rdi
    rax = v6610;

    // 0x18140ac90: mov r12, qword ptr [rbp - 0x28]
    r12 = v5297;

    // 0x18140ac98: add rax, rdi
    rax = v6606;

    // 0x18140aca5: imul rdi, rsi
    rdi = t229;

    // 0x18140aca9: lea r13, [rax + rsi]
    r13 = v6594;

    // 0x18140acad: sub rdi, rax
    rdi = v6642;

    // 0x18140acb3: mov rbx, r15
    rbx = v6404;

    // 0x18140acbe: add r13, rax
    r13 = v6646;

    // 0x18140acc1: sub rdi, rax
    rdi = v6648;

    // 0x18140acc4: mov r15, r8
    r15 = v6515;

    // 0x18140accb: add rdi, r13
    rdi = v6681;

    // 0x18140acce: mov rax, r8
    rax = v6515;

    // 0x18140acd1: or rax, rbx
    rax = v6664;

    // 0x18140acd4: or rax, r11
    rax = v6460;

    // 0x18140acd7: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3046;

    // 0x18140acde: sub rsi, r10
    rsi = t230;

    // 0x18140ace1: imul rax, rsi
    rax = t231;

    // 0x18140ace5: mov r11, qword ptr [rbp - 0x80]
    r11 = v5688;

    // 0x18140ace9: or r11, qword ptr [rbp - 0x90]
    r11 = t232;

    // 0x18140acf0: add rax, r10
    rax = t233;

    // 0x18140acf3: mov r8, qword ptr [rbp - 0x110]
    r8 = v3059;

    // 0x18140acfa: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3910;

    // 0x18140ad01: sub rsi, r8
    rsi = t234;

    // 0x18140ad0d: mov r10, r12
    r10 = v6626;

    // 0x18140ad13: or r11, qword ptr [rbp - 0x98]
    r11 = t235;

    // 0x18140ad1a: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4428;

    // 0x18140ad21: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4454;

    // 0x18140ad28: lea r11, [r12 + r11]
    r11 = t236;

    // 0x18140ad2c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4754;

    // 0x18140ad33: mov r11, qword ptr [r9 + r11]
    r11 = t237;

    // 0x18140ad37: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x18140ad3e: mov r9, qword ptr [rbp - 0x10]
    r9 = v6375;

    // 0x18140ad58: setne al
    rax = t238;

    // 0x18140ad5b: or al, bl
    rax = t239;

    // 0x18140ad5d: and al, r14b
    rax = t240;

    // 0x18140ad60: movzx eax, al
    rax = t241;

    // 0x18140ad66: or rax, r15
    rax = v6697;

    // 0x18140ad6d: add rax, r8
    rax = v6758;

    // 0x18140ad82: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2792;

    // 0x18140ada8: or rdx, qword ptr [rbp - 0x60]
    rdx = v2937;

    // 0x18140adac: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5742;

    // 0x18140adb0: or rdx, rbx
    rdx = v6936;

    // 0x18140adb3: mov r13, qword ptr [rbp - 0x48]
    r13 = v5824;

    // 0x18140adb7: or rdx, r13
    rdx = v6945;

    // 0x18140adba: or rdx, r15
    rdx = v6954;

    // 0x18140adbd: or rdx, r10
    rdx = v6961;

    // 0x18140adc0: imul rdx, rsi
    rdx = v6928;

    // 0x18140addc: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3082;

    // 0x18140ade3: mov rax, qword ptr [rbp - 0x40]
    rax = v3677;

    // 0x18140ade7: sub rcx, rax
    rcx = t242;

    // 0x18140adea: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6464;

    // 0x18140adee: imul rcx, rsi
    rcx = t243;

    // 0x18140adf2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3662;

    // 0x18140adfc: add rax, rcx
    rax = t244;

    // 0x18140adff: sub rdx, rcx
    rdx = t245;

    // 0x18140ae06: add rdx, rax
    rdx = v7036;

    // 0x18140ae11: mov rax, qword ptr [rbp - 0x128]
    rax = v3033;

    // 0x18140ae18: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3084;

    // 0x18140ae1f: sub rcx, rax
    rcx = t246;

    // 0x18140ae22: imul rcx, rsi
    rcx = t247;

    // 0x18140ae26: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3799;

    // 0x18140ae2a: sub rdx, rax
    rdx = t248;

    // 0x18140ae2d: add rax, rcx
    rax = t249;

    // 0x18140ae30: sub rdx, rcx
    rdx = t250;

    // 0x18140ae37: add rdx, rax
    rdx = v7101;

    // 0x18140ae42: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3097;

    // 0x18140ae49: mov rax, rdi
    rax = v7140;

    // 0x18140ae4c: sub rax, r11
    rax = t251;

    // 0x18140ae4f: imul rax, rsi
    rax = t252;

    // 0x18140ae5d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x18140ae84: or rsi, rdi
    rsi = v7198;

    // 0x18140ae87: sub rsi, r11
    rsi = t253;

    // 0x18140ae8a: sub rsi, rax
    rsi = t254;

    // 0x18140ae8d: add rax, r11
    rax = t255;

    // 0x18140ae94: add rsi, rax
    rsi = v7223;

    // 0x18140aea9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2907;

    // 0x18140aeb0: add rax, qword ptr [rbp - 0xf0]
    rax = t256;

    // 0x18140aeb7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4953;

    // 0x18140aebe: imul rax, r8
    rax = t257;

    // 0x18140aec2: mov rsi, rdi
    rsi = v7256;

    // 0x18140aec5: mov r10, rdi
    r10 = v7256;

    // 0x18140aec8: sub rsi, rax
    rsi = t258;

    // 0x18140aed5: add rdi, rsi
    rdi = t259;

    // 0x18140aed8: mov r9, qword ptr [rbp - 0x30]
    r9 = v5141;

    // 0x18140aee0: add rdi, rax
    rdi = v7276;

    // 0x18140aee3: sub rcx, rdi
    rcx = t260;

    // 0x18140aef0: add rax, rcx
    rax = t261;

    // 0x18140aef3: mov r14, qword ptr [rbp - 0x18]
    r14 = v6404;

    // 0x18140aefb: add rax, rdi
    rax = v7308;

    // 0x18140aefe: sub r11, rax
    r11 = t262;

    // 0x18140af0b: add rcx, r11
    rcx = t263;

    // 0x18140af18: add rsi, rax
    rsi = t264;

    // 0x18140af1f: add rsi, rcx
    rsi = v7368;

    // 0x18140af34: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3007;

    // 0x18140af42: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5842;

    // 0x18140af49: add rcx, rdi
    rcx = t265;

    // 0x18140af4c: sub rcx, rax
    rcx = v7417;

    // 0x18140af4f: mov rsi, rcx
    rsi = v7425;

    // 0x18140af5c: add rcx, rsi
    rcx = t266;

    // 0x18140af63: sub rdx, rax
    rdx = v7169;

    // 0x18140af66: sub rdx, rcx
    rdx = v7449;

    // 0x18140af79: add rax, r10
    rax = v7282;

    // 0x18140af7c: add rax, rcx
    rax = v7483;

    // 0x18140af90: add rcx, rsi
    rcx = v7501;

    // 0x18140afa5: add rax, qword ptr [rbp - 0xa8]
    rax = t267;

    // 0x18140afc4: add rcx, rax
    rcx = v7556;

    // 0x18140afcf: mov rcx, r8
    rcx = v7274;

    // 0x18140afd2: or rcx, r9
    rcx = v7583;

    // 0x18140afdf: imul rax, rcx
    rax = t268;

    // 0x18140aff4: imul rsi, rcx
    rsi = t269;

    // 0x18140b002: add rcx, rsi
    rcx = t270;

    // 0x18140b00a: sub rsi, rcx
    rsi = v7608;

    // 0x18140b017: add rdx, rsi
    rdx = t271;

    // 0x18140b01e: sub rsi, rdx
    rsi = v7626;

    // 0x18140b021: mov r8, rsi
    r8 = v7648;

    // 0x18140b02e: add rsi, r8
    rsi = t272;

    // 0x18140b035: add rax, rdi
    rax = t273;

    // 0x18140b038: add rax, rcx
    rax = v7672;

    // 0x18140b03b: add rax, rdx
    rax = v7680;

    // 0x18140b03e: add rax, rsi
    rax = v7688;

    // 0x18140b04b: add rcx, rax
    rcx = t274;

    // 0x18140b04e: add rcx, qword ptr [rbp - 0x10]
    rcx = t275;

    // 0x18140b059: pop rbp
    rbp = v2057;

    // 0x1816cb760: mov rbp, rsp
    rbp = v7735;

    // 0x1816cb767: mov rax, qword ptr [r12 + 0xc0]
    rax = v6989;

    // 0x1816cb76f: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v7513;

    // 0x1816cb79b: mov r14, rsi
    r14 = v7792;

    // 0x1816cb79e: mov r11, qword ptr [r12 + 0x198]
    r11 = v7380;

    // 0x1816cb7b3: mov rsi, rdx
    rsi = v7759;

    // 0x1816cb7c7: mov rbx, rsi
    rbx = v7807;

    // 0x1816cb7d1: mov r10, rdx
    r10 = v7833;

    // 0x1816cb7eb: mov r15, rcx
    r15 = v7872;

    // 0x1816cb7f8: mov rsi, r11
    rsi = v7796;

    // 0x1816cb7fb: xor rsi, rdx
    rsi = t276;

    // 0x1816cb7fe: imul rsi, rdx
    rsi = t277;

    // 0x1816cb802: mov rcx, rsi
    rcx = v7893;

    // 0x1816cb805: shr rcx, 0x3c
    rcx = t278;

    // 0x1816cb809: mov rax, rsi
    rax = v7893;

    // 0x1816cb80c: shr rax, 0x20
    rax = t279;

    // 0x1816cb810: shr rax, cl
    rax = t280;

    // 0x1816cb81d: mov r8, r11
    r8 = v7796;

    // 0x1816cb820: xor r8, rdi
    r8 = t281;

    // 0x1816cb823: imul r8, rdi
    r8 = t282;

    // 0x1816cb827: mov rcx, r8
    rcx = v7933;

    // 0x1816cb82a: shr rcx, 0x3c
    rcx = t283;

    // 0x1816cb82e: mov r9, r8
    r9 = v7933;

    // 0x1816cb831: shr r9, 0x20
    r9 = t284;

    // 0x1816cb835: shr r9, cl
    r9 = t285;

    // 0x1816cb838: xor rax, rsi
    rax = t286;

    // 0x1816cb83b: imul rax, rdx
    rax = t287;

    // 0x1816cb83f: xor r9, r8
    r9 = t288;

    // 0x1816cb842: imul r9, rdi
    r9 = t289;

    // 0x1816cb846: xor r9, rax
    r9 = t290;

    // 0x1816cb853: add rsi, r9
    rsi = t291;

    // 0x1816cb860: mov rdi, r11
    rdi = v7796;

    // 0x1816cb863: xor rdi, rdx
    rdi = t292;

    // 0x1816cb866: imul rdi, rdx
    rdi = t293;

    // 0x1816cb86a: mov rcx, rdi
    rcx = v8012;

    // 0x1816cb86d: shr rcx, 0x3c
    rcx = t294;

    // 0x1816cb871: mov r8, rdi
    r8 = v8012;

    // 0x1816cb874: shr r8, 0x20
    r8 = t295;

    // 0x1816cb878: shr r8, cl
    r8 = t296;

    // 0x1816cb87b: xor r8, rdi
    r8 = t297;

    // 0x1816cb87e: imul r8, rdx
    r8 = t298;

    // 0x1816cb882: xor r8, rax
    r8 = t299;

    // 0x1816cb88f: xor rdi, r8
    rdi = t300;

    // 0x1816cb89c: mov r8, r11
    r8 = v7796;

    // 0x1816cb8a3: xor r8, rdx
    r8 = t301;

    // 0x1816cb8a6: imul r8, rdx
    r8 = t302;

    // 0x1816cb8aa: mov rcx, r8
    rcx = v8090;

    // 0x1816cb8ad: shr rcx, 0x3c
    rcx = t303;

    // 0x1816cb8b1: mov r9, r8
    r9 = v8090;

    // 0x1816cb8b4: shr r9, 0x20
    r9 = t304;

    // 0x1816cb8b8: shr r9, cl
    r9 = t305;

    // 0x1816cb8bb: xor r9, r8
    r9 = t306;

    // 0x1816cb8be: imul r15, r14
    r15 = v7880;

    // 0x1816cb8ca: imul r9, rdx
    r9 = t307;

    // 0x1816cb8ce: xor r9, rax
    r9 = t308;

    // 0x1816cb8db: xor rcx, r9
    rcx = t309;

    // 0x1816cb8f1: or rcx, rdi
    rcx = t310;

    // 0x1816cb8f4: sete dl
    rdx = t311;

    // 0x1816cb901: mov r8, r11
    r8 = v7796;

    // 0x1816cb904: xor r8, rdi
    r8 = t312;

    // 0x1816cb907: imul r8, rdi
    r8 = t313;

    // 0x1816cb90b: mov rcx, r8
    rcx = v8220;

    // 0x1816cb90e: shr rcx, 0x3c
    rcx = t314;

    // 0x1816cb912: mov r9, r8
    r9 = v8220;

    // 0x1816cb915: shr r9, 0x20
    r9 = t315;

    // 0x1816cb919: shr r9, cl
    r9 = t316;

    // 0x1816cb91c: xor r9, r8
    r9 = t317;

    // 0x1816cb91f: imul r9, rdi
    r9 = t318;

    // 0x1816cb923: xor r9, rax
    r9 = t319;

    // 0x1816cb936: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x1816cb93e: sete r10b
    r10 = t320;

    // 0x1816cb942: and r10d, edx
    r10 = t321;

    // 0x1816cb94f: mov rdi, r11
    rdi = v8284;

    // 0x1816cb952: xor rdi, rax
    rdi = t322;

    // 0x1816cb955: imul rdi, rax
    rdi = t323;

    // 0x1816cb959: mov rcx, rdi
    rcx = v8307;

    // 0x1816cb95c: shr rcx, 0x3c
    rcx = t324;

    // 0x1816cb960: mov r8, rdi
    r8 = v8307;

    // 0x1816cb963: shr r8, 0x20
    r8 = t325;

    // 0x1816cb967: shr r8, cl
    r8 = t326;

    // 0x1816cb96a: imul r10, rsi
    r10 = t327;

    // 0x1816cb96e: xor r8, rdi
    r8 = t328;

    // 0x1816cb971: imul r8, rax
    r8 = t329;

    // 0x1816cb97f: mov rsi, r11
    rsi = v8284;

    // 0x1816cb982: xor rsi, rax
    rsi = t330;

    // 0x1816cb985: imul rsi, rax
    rsi = t331;

    // 0x1816cb989: mov rcx, rsi
    rcx = v8362;

    // 0x1816cb98c: shr rcx, 0x3c
    rcx = t332;

    // 0x1816cb990: mov rdi, rsi
    rdi = v8362;

    // 0x1816cb993: shr rdi, 0x20
    rdi = t333;

    // 0x1816cb997: shr rdi, cl
    rdi = t334;

    // 0x1816cb99a: xor rdi, rsi
    rdi = t335;

    // 0x1816cb99d: imul rdi, rax
    rdi = t336;

    // 0x1816cb9a1: xor rdi, r8
    rdi = t337;

    // 0x1816cb9ae: xor rsi, rdi
    rsi = t338;

    // 0x1816cb9bb: mov rdi, r11
    rdi = v8284;

    // 0x1816cb9be: xor rdi, rax
    rdi = t339;

    // 0x1816cb9c1: imul rdi, rax
    rdi = t340;

    // 0x1816cb9c5: mov rcx, rdi
    rcx = v8429;

    // 0x1816cb9c8: shr rcx, 0x3c
    rcx = t341;

    // 0x1816cb9cc: mov r9, rdi
    r9 = v8429;

    // 0x1816cb9cf: shr r9, 0x20
    r9 = t342;

    // 0x1816cb9d3: shr r9, cl
    r9 = t343;

    // 0x1816cb9d6: xor r9, rdi
    r9 = t344;

    // 0x1816cb9d9: imul r9, rax
    r9 = t345;

    // 0x1816cb9dd: xor r9, r8
    r9 = t346;

    // 0x1816cb9ea: xor rcx, r9
    rcx = t347;

    // 0x1816cb9fc: imul rax, rdx
    rax = v8494;

    // 0x1816cba00: mov rdi, rdx
    rdi = v8487;

    // 0x1816cba10: mov rax, qword ptr [r12]
    rax = v6809;

    // 0x1816cba14: add rax, r10
    rax = t348;

    // 0x1816cba25: sub rdx, r10
    rdx = t349;

    // 0x1816cba28: add rdx, 0x26337
    rdx = t350;

    // 0x1816cba2f: imul rdx, rdi
    rdx = v8563;

    // 0x1816cba33: or rcx, rsi
    rcx = t351;

    // 0x1816cba44: mov rax, r11
    rax = v8284;

    // 0x1816cba47: xor rax, r9
    rax = t352;

    // 0x1816cba4a: imul rax, r9
    rax = t353;

    // 0x1816cba4e: mov rcx, rax
    rcx = v8597;

    // 0x1816cba51: shr rcx, 0x3c
    rcx = t354;

    // 0x1816cba55: mov r13, rax
    r13 = v8597;

    // 0x1816cba58: shr r13, 0x20
    r13 = t355;

    // 0x1816cba5c: shr r13, cl
    r13 = t356;

    // 0x1816cba5f: mov rdi, qword ptr [r12 + 8]
    rdi = v6525;

    // 0x1816cba64: mov rbx, qword ptr [r12 + 0x38]
    rbx = v2050;

    // 0x1816cba69: mov rsi, qword ptr [r12 + 0x78]
    rsi = v6703;

    // 0x1816cba6e: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v6750;

    // 0x1816cba7a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v6893;

    // 0x1816cba86: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816cba92: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7235;

    // 0x1816cba9e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8174;

    // 0x1816cbaa6: mov r14, qword ptr [rbp - 0x50]
    r14 = v8126;

    // 0x1816cbaae: xor r13, rax
    r13 = t357;

    // 0x1816cbab1: imul r13, r9
    r13 = t358;

    // 0x1816cbab5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7794;

    // 0x1816cbab9: and cl, byte ptr [rbp - 1]
    rcx = t359;

    // 0x1816cbabc: xor r13, r8
    r13 = t360;

    // 0x1816cbacf: sete r9b
    r9 = t361;

    // 0x1816cbad3: movzx eax, cl
    rax = t362;

    // 0x1816cbad6: and r9d, eax
    r9 = t363;

    // 0x1816cbae3: mov r15, r11
    r15 = v8284;

    // 0x1816cbae6: xor r15, rax
    r15 = t364;

    // 0x1816cbae9: imul r15, rax
    r15 = t365;

    // 0x1816cbaed: mov rcx, r15
    rcx = v8770;

    // 0x1816cbaf0: shr rcx, 0x3c
    rcx = t366;

    // 0x1816cbaf4: mov r13, r15
    r13 = v8770;

    // 0x1816cbaf7: shr r13, 0x20
    r13 = t367;

    // 0x1816cbafb: shr r13, cl
    r13 = t368;

    // 0x1816cbafe: xor r13, r15
    r13 = t369;

    // 0x1816cbb01: imul r13, rax
    r13 = t370;

    // 0x1816cbb05: xor r13, r8
    r13 = t371;

    // 0x1816cbb08: sub r13, r10
    r13 = t372;

    // 0x1816cbb0b: sub r13, rdx
    r13 = t373;

    // 0x1816cbb18: add rax, r13
    rax = t374;

    // 0x1816cbb1b: add rdx, qword ptr [rbp - 0x20]
    rdx = t375;

    // 0x1816cbb29: add rcx, rdx
    rcx = t376;

    // 0x1816cbb2c: imul rax, r9
    rax = t377;

    // 0x1816cbb30: add rcx, rax
    rcx = t378;

    // 0x1816cbb3d: mov r14, qword ptr [rbp - 0x28]
    r14 = v7807;

    // 0x1816cbb44: sub rbx, rax
    rbx = t379;

    // 0x1816cbb51: add rdx, rbx
    rdx = t380;

    // 0x1816cbb6b: mov rax, r14
    rax = v8875;

    // 0x1816cbb7c: or rax, r9
    rax = v8752;

    // 0x1816cbb7f: imul rdx, rax
    rdx = t381;

    // 0x1816cbb83: add r8, rdx
    r8 = t382;

    // 0x1816cbb8f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8645;

    // 0x1816cbb93: sub rsi, rdx
    rsi = t383;

    // 0x1816cbb96: imul rsi, rax
    rsi = t384;

    // 0x1816cbb9a: add rsi, rdx
    rsi = t385;

    // 0x1816cbba2: sub r11, r10
    r11 = t386;

    // 0x1816cbbaf: add rdx, r11
    rdx = t387;

    // 0x1816cbbbf: imul rdx, rax
    rdx = t388;

    // 0x1816cbbc3: add rsi, rdx
    rsi = v9043;

    // 0x1816cbbce: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7796;

    // 0x1816cbbd2: mov r8, qword ptr [rbp - 0x38]
    r8 = v8632;

    // 0x1816cbbd6: sub r8, rsi
    r8 = t389;

    // 0x1816cbbd9: mov rdx, r9
    rdx = v8752;

    // 0x1816cbbdc: mov r14, qword ptr [rbp - 0x48]
    r14 = v8487;

    // 0x1816cbbe0: or rdx, r14
    rdx = t390;

    // 0x1816cbbe3: imul rdx, r8
    rdx = t391;

    // 0x1816cbbe7: add rdx, rsi
    rdx = t392;

    // 0x1816cbbfc: and rsi, rdi
    rsi = t393;

    // 0x1816cbbff: add rsi, rsi
    rsi = t394;

    // 0x1816cbc0c: add rdx, rdi
    rdx = t395;

    // 0x1816cbc0f: mov r8, rdx
    r8 = v9131;

    // 0x1816cbc12: sub rdx, rsi
    rdx = t396;

    // 0x1816cbc1f: mov r10, rdi
    r10 = v8626;

    // 0x1816cbc22: and r10, rsi
    r10 = t397;

    // 0x1816cbc25: and r8, rsi
    r8 = t398;

    // 0x1816cbc28: mov r11, rdi
    r11 = v8626;

    // 0x1816cbc2b: shr r11, 0x26
    r11 = t399;

    // 0x1816cbc2f: shr rdi, 0x25
    rdi = t400;

    // 0x1816cbc33: and edi, 0x19a18cd
    rdi = t401;

    // 0x1816cbc3c: adc r11d, 0
    r11 = t402;

    // 0x1816cbc40: and rdx, rsi
    rdx = t403;

    // 0x1816cbc46: sbb r11d, edi
    r11 = t404;

    // 0x1816cbc49: add r11d, 0xcd0c66
    r11 = t405;

    // 0x1816cbc50: shl r11, 0x26
    r11 = t406;

    // 0x1816cbc54: or r11, rdx
    r11 = t407;

    // 0x1816cbc57: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8658;

    // 0x1816cbc5b: sub rdx, r11
    rdx = t408;

    // 0x1816cbc5e: imul rdx, rax
    rdx = t409;

    // 0x1816cbc62: add rdx, r11
    rdx = t410;

    // 0x1816cbc6d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8671;

    // 0x1816cbc71: sub rsi, qword ptr [rbp - 0x70]
    rsi = t411;

    // 0x1816cbc7f: add rdx, rsi
    rdx = t412;

    // 0x1816cbc82: imul rdx, rax
    rdx = t413;

    // 0x1816cbc86: add rdx, qword ptr [rbp - 0x10]
    rdx = t414;

    // 0x1816cbc92: mov rdx, r14
    rdx = v9080;

    // 0x1816cbc9f: imul rdx, rax
    rdx = v9333;

    // 0x1816cbcb0: imul rax, r9
    rax = t415;

    // 0x1816cbcb4: add rax, qword ptr [rbp - 0x60]
    rax = t416;

    // 0x1816cbcc2: add rdx, rax
    rdx = t417;

    // 0x1816cbcc5: add rdx, rcx
    rdx = t418;

    // 0x1816cbccc: pop rbp
    rbp = v7730;

    // 0x1803c9f21: mov rsp, r12
    rsp = v6807;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6525;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8952;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8996;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9047;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9093;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6893;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9269;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7056;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7121;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9312;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18004ef91: mov rsi, rcx
    rsi = v9419;

    // 0x18004ef94: movabs r14, 0x94d049bb133111eb
    r14 = 0x94d049bb133111eb;

    // 0x18004ef9e: mov r15, r9
    r15 = v9433;

    // 0x18004efa1: imul r15, r14
    r15 = t419;

    // 0x18004efa5: mov r11, r15
    r11 = v9557;

    // 0x18004efa8: shr r11, 0x20
    r11 = t420;

    // 0x18004efac: mov rcx, r15
    rcx = v9557;

    // 0x18004efaf: shr rcx, 0x3c
    rcx = t421;

    // 0x18004efb3: mov r10, r11
    r10 = v9563;

    // 0x18004efb6: shr r10, cl
    r10 = t422;

    // 0x18004efb9: mov rbx, rdx
    rbx = v9421;

    // 0x18004efbc: mov rdi, qword ptr [rsp + 0x70]
    rdi = v8684;

    // 0x18004efc1: shl rbx, 0x32
    rbx = t423;

    // 0x18004efc5: or rbx, r8
    rbx = t424;

    // 0x18004efcf: sub rdx, rax
    rdx = v9608;

    // 0x18004efd7: xor r10, r15
    r10 = t425;

    // 0x18004efda: imul r10, r14
    r10 = t426;

    // 0x18004efde: xor r10, r9
    r10 = t427;

    // 0x18004efe1: shr r11, cl
    r11 = t428;

    // 0x18004efe4: xor r11, r15
    r11 = t429;

    // 0x18004efe7: imul r11, r14
    r11 = t430;

    // 0x18004efeb: xor r11, r9
    r11 = t431;

    // 0x18004eff8: imul rax, r11
    rax = t432;

    // 0x18004f006: xor r8, r9
    r8 = t433;

    // 0x18004f009: xor r8, rax
    r8 = t434;

    // 0x18004f016: imul rax, r10
    rax = t435;

    // 0x18004f021: sub r9, rax
    r9 = t436;

    // 0x18004f024: mov rcx, rsi
    rcx = v9551;

    // 0x18004f027: mov rdx, rbx
    rdx = v9599;

    // 0x18004f02a: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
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
    *(uint8_t*)0x7fff001fee7f = t444;
    *(uint8_t*)0x7fff001fee7e = t445;
    *(uint8_t*)0x7fff001fee7d = t446;
    *(uint8_t*)0x7fff001fee7c = t447;
    *(uint8_t*)0x7fff001fee7b = t448;
    *(uint8_t*)0x7fff001fee7a = t449;
    *(uint8_t*)0x7fff001fee79 = t450;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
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
    *(uint8_t*)0x7fff001feebf = t458;
    *(uint8_t*)0x7fff001feebe = t459;
    *(uint8_t*)0x7fff001feebd = t460;
    *(uint8_t*)0x7fff001feebc = t461;
    *(uint8_t*)0x7fff001feebb = t462;
    *(uint8_t*)0x7fff001feeba = t463;
    *(uint8_t*)0x7fff001feeb9 = t464;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t465;
    *(uint8_t*)0x7fff001feec6 = t466;
    *(uint8_t*)0x7fff001feec5 = t467;
    *(uint8_t*)0x7fff001feec4 = t468;
    *(uint8_t*)0x7fff001feec3 = t469;
    *(uint8_t*)0x7fff001feec2 = t470;
    *(uint8_t*)0x7fff001feec1 = t471;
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
    *(uint8_t*)0x7fff001feee7 = t472;
    *(uint8_t*)0x7fff001feee6 = t473;
    *(uint8_t*)0x7fff001feee5 = t474;
    *(uint8_t*)0x7fff001feee4 = t475;
    *(uint8_t*)0x7fff001feee3 = t476;
    *(uint8_t*)0x7fff001feee2 = t477;
    *(uint8_t*)0x7fff001feee1 = t478;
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
    *(uint8_t*)0x7fff001feeff = t479;
    *(uint8_t*)0x7fff001feefe = t480;
    *(uint8_t*)0x7fff001feefd = t481;
    *(uint8_t*)0x7fff001feefc = t482;
    *(uint8_t*)0x7fff001feefb = t483;
    *(uint8_t*)0x7fff001feefa = t484;
    *(uint8_t*)0x7fff001feef9 = t485;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t486;
    *(uint8_t*)0x7fff001fef0e = t487;
    *(uint8_t*)0x7fff001fef0d = t488;
    *(uint8_t*)0x7fff001fef0c = t489;
    *(uint8_t*)0x7fff001fef0b = t490;
    *(uint8_t*)0x7fff001fef0a = t491;
    *(uint8_t*)0x7fff001fef09 = t492;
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
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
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
    *(uint8_t*)0x7fff001fef67 = t500;
    *(uint8_t*)0x7fff001fef66 = t501;
    *(uint8_t*)0x7fff001fef65 = t502;
    *(uint8_t*)0x7fff001fef64 = t503;
    *(uint8_t*)0x7fff001fef63 = t504;
    *(uint8_t*)0x7fff001fef62 = t505;
    *(uint8_t*)0x7fff001fef61 = t506;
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
    *(uint8_t*)0x7fff001fef7f = t507;
    *(uint8_t*)0x7fff001fef7e = t508;
    *(uint8_t*)0x7fff001fef7d = t509;
    *(uint8_t*)0x7fff001fef7c = t510;
    *(uint8_t*)0x7fff001fef7b = t511;
    *(uint8_t*)0x7fff001fef7a = t512;
    *(uint8_t*)0x7fff001fef79 = t513;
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
    *(uint8_t*)0x7fff001fefbf = t514;
    *(uint8_t*)0x7fff001fefbe = t515;
    *(uint8_t*)0x7fff001fefbd = t516;
    *(uint8_t*)0x7fff001fefbc = t517;
    *(uint8_t*)0x7fff001fefbb = t518;
    *(uint8_t*)0x7fff001fefba = t519;
    *(uint8_t*)0x7fff001fefb9 = t520;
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

    // 0x1803b34e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f052b6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f052c7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181409f9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t514;
    *(uint8_t*)0x7fff001fee36 = t515;
    *(uint8_t*)0x7fff001fee35 = t516;
    *(uint8_t*)0x7fff001fee34 = t517;
    *(uint8_t*)0x7fff001fee33 = t518;
    *(uint8_t*)0x7fff001fee32 = t519;
    *(uint8_t*)0x7fff001fee31 = t520;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181409fee: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa493b061346aeaf5;

    // 0x18140a001: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa493b061346aeaf6;

    // 0x18140a008: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2868;

    // 0x18140a019: cmp r15, rax
    *(bytes<0>*)<sym> = 0xad8fdf6981172e30;

    // 0x18140a020: mov dword ptr [rbp - 0x28], r8d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18140a028: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2907;

    // 0x18140a039: cmp r15, rax
    *(bytes<0>*)<sym> = 0xad8fdf6981172e2f;

    // 0x18140a040: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2937;

    // 0x18140a05c: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t521;
    *(uint8_t*)0x7fff001fee1e = t522;
    *(uint8_t*)0x7fff001fee1d = t523;
    *(uint8_t*)0x7fff001fee1c = t524;
    *(uint8_t*)0x7fff001fee1b = t525;
    *(uint8_t*)0x7fff001fee1a = t526;
    *(uint8_t*)0x7fff001fee19 = t527;
    *(uint64_t*)0x7fff001fee18 = v2981;

    // 0x18140a065: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t528;
    *(uint8_t*)0x7fff001fede6 = t529;
    *(uint8_t*)0x7fff001fede5 = t530;
    *(uint8_t*)0x7fff001fede4 = t531;
    *(uint8_t*)0x7fff001fede3 = t532;
    *(uint8_t*)0x7fff001fede2 = t533;
    *(uint8_t*)0x7fff001fede1 = t534;
    *(uint64_t*)0x7fff001fede0 = v2994;

    // 0x18140a06e: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v3007;

    // 0x18140a07a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t535;
    *(uint8_t*)0x7fff001fedce = t536;
    *(uint8_t*)0x7fff001fedcd = t537;
    *(uint8_t*)0x7fff001fedcc = t538;
    *(uint8_t*)0x7fff001fedcb = t539;
    *(uint8_t*)0x7fff001fedca = t540;
    *(uint8_t*)0x7fff001fedc9 = t541;
    *(uint64_t*)0x7fff001fedc8 = v3020;

    // 0x18140a086: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t542;
    *(uint8_t*)0x7fff001fed0e = t543;
    *(uint8_t*)0x7fff001fed0d = t544;
    *(uint8_t*)0x7fff001fed0c = t545;
    *(uint8_t*)0x7fff001fed0b = t546;
    *(uint8_t*)0x7fff001fed0a = t547;
    *(uint8_t*)0x7fff001fed09 = t548;
    *(uint64_t*)0x7fff001fed08 = v3033;

    // 0x18140a095: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t549;
    *(uint8_t*)0x7fff001fed1e = t550;
    *(uint8_t*)0x7fff001fed1d = t551;
    *(uint8_t*)0x7fff001fed1c = t552;
    *(uint8_t*)0x7fff001fed1b = t553;
    *(uint8_t*)0x7fff001fed1a = t554;
    *(uint8_t*)0x7fff001fed19 = t555;
    *(uint64_t*)0x7fff001fed18 = v3046;

    // 0x18140a0a4: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t556;
    *(uint8_t*)0x7fff001fed26 = t557;
    *(uint8_t*)0x7fff001fed25 = t558;
    *(uint8_t*)0x7fff001fed24 = t559;
    *(uint8_t*)0x7fff001fed23 = t560;
    *(uint8_t*)0x7fff001fed22 = t561;
    *(uint8_t*)0x7fff001fed21 = t562;
    *(uint64_t*)0x7fff001fed20 = v3059;

    // 0x18140a0ab: movzx esi, byte ptr [r12 + 0xc8]
    *(bytes<0>*)<sym> = t563;

    // 0x18140a0b4: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t564;
    *(uint8_t*)0x7fff001fee02 = t565;
    *(uint8_t*)0x7fff001fee01 = t566;
    *(uint32_t*)0x7fff001fee00 = v3072;

    // 0x18140a0c7: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t567;
    *(uint8_t*)0x7fff001fed16 = t568;
    *(uint8_t*)0x7fff001fed15 = t569;
    *(uint8_t*)0x7fff001fed14 = t570;
    *(uint8_t*)0x7fff001fed13 = t571;
    *(uint8_t*)0x7fff001fed12 = t572;
    *(uint8_t*)0x7fff001fed11 = t573;
    *(uint64_t*)0x7fff001fed10 = v3084;

    // 0x18140a0d6: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3097;

    // 0x18140a0e7: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fecff = t549;
    *(uint8_t*)0x7fff001fecfe = t550;
    *(uint8_t*)0x7fff001fecfd = t551;
    *(uint8_t*)0x7fff001fecfc = t552;
    *(uint8_t*)0x7fff001fecfb = t553;
    *(uint8_t*)0x7fff001fecfa = t554;
    *(uint8_t*)0x7fff001fecf9 = t555;
    *(uint64_t*)0x7fff001fecf8 = v3046;

    // 0x18140a11f: mov qword ptr [rdi + rdx], r14
    *(uint8_t*)0x7fff001fecff = t556;
    *(uint8_t*)0x7fff001fecfe = t557;
    *(uint8_t*)0x7fff001fecfd = t558;
    *(uint8_t*)0x7fff001fecfc = t559;
    *(uint8_t*)0x7fff001fecfb = t560;
    *(uint8_t*)0x7fff001fecfa = t561;
    *(uint8_t*)0x7fff001fecf9 = t562;
    *(uint64_t*)0x7fff001fecf8 = v3059;

    // 0x18140a157: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x7fff001fecff = t567;
    *(uint8_t*)0x7fff001fecfe = t568;
    *(uint8_t*)0x7fff001fecfd = t569;
    *(uint8_t*)0x7fff001fecfc = t570;
    *(uint8_t*)0x7fff001fecfb = t571;
    *(uint8_t*)0x7fff001fecfa = t572;
    *(uint8_t*)0x7fff001fecf9 = t573;
    *(uint64_t*)0x7fff001fecf8 = v3084;

    // 0x18140a18f: mov qword ptr [rdi + rdx], r10
    *(uint8_t*)0x7fff001fecff = t521;
    *(uint8_t*)0x7fff001fecfe = t522;
    *(uint8_t*)0x7fff001fecfd = t523;
    *(uint8_t*)0x7fff001fecfc = t524;
    *(uint8_t*)0x7fff001fecfb = t525;
    *(uint8_t*)0x7fff001fecfa = t526;
    *(uint8_t*)0x7fff001fecf9 = t527;
    *(uint64_t*)0x7fff001fecf8 = v2981;

    // 0x18140a1a6: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x73d301959305512c;

    // 0x18140a222: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t574;
    *(uint8_t*)0x7fff001fed2e = t575;
    *(uint8_t*)0x7fff001fed2d = t576;
    *(uint8_t*)0x7fff001fed2c = t577;
    *(uint8_t*)0x7fff001fed2b = t578;
    *(uint8_t*)0x7fff001fed2a = t579;
    *(uint8_t*)0x7fff001fed29 = t580;
    *(uint64_t*)0x7fff001fed28 = v3082;

    // 0x18140a24a: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fecff = t581;
    *(uint8_t*)0x7fff001fecfe = t582;
    *(uint8_t*)0x7fff001fecfd = t583;
    *(uint8_t*)0x7fff001fecfc = t584;
    *(uint8_t*)0x7fff001fecfb = t585;
    *(uint8_t*)0x7fff001fecfa = t586;
    *(uint8_t*)0x7fff001fecf9 = t587;
    *(uint64_t*)0x7fff001fecf8 = v3504;

    // 0x18140a2ca: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t588;
    *(uint8_t*)0x7fff001fed3e = t589;
    *(uint8_t*)0x7fff001fed3d = t590;
    *(uint8_t*)0x7fff001fed3c = t591;
    *(uint8_t*)0x7fff001fed3b = t592;
    *(uint8_t*)0x7fff001fed3a = t593;
    *(uint8_t*)0x7fff001fed39 = t594;
    *(uint64_t*)0x7fff001fed38 = v3662;

    // 0x18140a2df: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t595;
    *(uint8_t*)0x7fff001fedf6 = t596;
    *(uint8_t*)0x7fff001fedf5 = t597;
    *(uint8_t*)0x7fff001fedf4 = t598;
    *(uint8_t*)0x7fff001fedf3 = t599;
    *(uint8_t*)0x7fff001fedf2 = t600;
    *(uint8_t*)0x7fff001fedf1 = t601;
    *(uint64_t*)0x7fff001fedf0 = v3677;

    // 0x18140a331: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3336;

    // 0x18140a346: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t602;
    *(uint8_t*)0x7fff001fedde = t603;
    *(uint8_t*)0x7fff001feddd = t604;
    *(uint8_t*)0x7fff001feddc = t605;
    *(uint8_t*)0x7fff001feddb = t606;
    *(uint8_t*)0x7fff001fedda = t607;
    *(uint8_t*)0x7fff001fedd9 = t608;
    *(uint64_t*)0x7fff001fedd8 = v3799;

    // 0x18140a3dd: mov edx, dword ptr [rdi + rdx]
    *(bytes<0>*)<sym> = t609;

    // 0x18140a3e0: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = t585;
    *(uint8_t*)0x7fff001fee12 = t586;
    *(uint8_t*)0x7fff001fee11 = t587;
    *(uint32_t*)0x7fff001fee10 = v3963;

    // 0x18140a431: mov qword ptr [r9 + r8], r10
    *(uint64_t*)0x7fff001fecf8 = v4031;

    // 0x18140a469: mov qword ptr [rdi + r10], r8
    *(uint64_t*)0x7fff001fecf8 = v4012;

    // 0x18140a4bb: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fecff = 0x7;
    *(uint8_t*)0x7fff001fecfe = 0xd1;
    *(uint8_t*)0x7fff001fecfd = 0xbb;
    *(uint8_t*)0x7fff001fecfc = 0x45;
    *(uint64_t*)0x7fff001fecf8 = v4176;

    // 0x18140a4f6: mov dword ptr [r8 + rdi], edx
    *(uint8_t*)0x7fff001fecfb = t564;
    *(uint8_t*)0x7fff001fecfa = t565;
    *(uint8_t*)0x7fff001fecf9 = t566;
    *(uint32_t*)0x7fff001fecf8 = v3072;

    // 0x18140a548: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x18140a55c: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t610;
    *(uint8_t*)0x7fff001fed56 = t611;
    *(uint8_t*)0x7fff001fed55 = t612;
    *(uint8_t*)0x7fff001fed54 = t613;
    *(uint8_t*)0x7fff001fed53 = t614;
    *(uint8_t*)0x7fff001fed52 = t615;
    *(uint8_t*)0x7fff001fed51 = t616;
    *(uint64_t*)0x7fff001fed50 = v3910;

    // 0x18140a577: cmp r8, rcx
    *(bytes<0>*)<sym> = t617;

    // 0x18140a57a: adc r10d, 0
    *(bytes<0>*)<sym> = t618;

    // 0x18140a588: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t619;
    *(uint8_t*)0x7fff001fed5e = t620;
    *(uint8_t*)0x7fff001fed5d = t621;
    *(uint8_t*)0x7fff001fed5c = t622;
    *(uint8_t*)0x7fff001fed5b = t623;
    *(uint8_t*)0x7fff001fed5a = t624;
    *(uint8_t*)0x7fff001fed59 = t625;
    *(uint64_t*)0x7fff001fed58 = v4428;

    // 0x18140a593: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t626;
    *(uint8_t*)0x7fff001fed66 = t627;
    *(uint8_t*)0x7fff001fed65 = t628;
    *(uint8_t*)0x7fff001fed64 = t629;
    *(uint8_t*)0x7fff001fed63 = t630;
    *(uint8_t*)0x7fff001fed62 = t631;
    *(uint8_t*)0x7fff001fed61 = t632;
    *(uint64_t*)0x7fff001fed60 = v4454;

    // 0x18140a69c: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4754;

    // 0x18140a6a6: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t633;
    *(uint8_t*)0x7fff001fed46 = t634;
    *(uint8_t*)0x7fff001fed45 = t635;
    *(uint8_t*)0x7fff001fed44 = t636;
    *(uint8_t*)0x7fff001fed43 = t637;
    *(uint8_t*)0x7fff001fed42 = t638;
    *(uint8_t*)0x7fff001fed41 = t639;
    *(uint64_t*)0x7fff001fed40 = v4769;

    // 0x18140a6da: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x18140a6f9: mov word ptr [rcx + rdi], r14w
    *(uint8_t*)0x7fff001fecf9 = t640;
    *(uint16_t*)0x7fff001fecf8 = t641;

    // 0x18140a714: cmp r12, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x18140a747: and r14d, ebx
    *(bytes<0>*)<sym> = t643;

    // 0x18140a74a: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t644;
    *(uint8_t*)0x7fff001fed6e = t645;
    *(uint8_t*)0x7fff001fed6d = t646;
    *(uint8_t*)0x7fff001fed6c = t647;
    *(uint8_t*)0x7fff001fed6b = t648;
    *(uint8_t*)0x7fff001fed6a = t649;
    *(uint8_t*)0x7fff001fed69 = t650;
    *(uint64_t*)0x7fff001fed68 = v4953;

    // 0x18140a7e6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5141;

    // 0x18140a7fe: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t651;
    *(uint8_t*)0x7fff001fedfe = t652;
    *(uint8_t*)0x7fff001fedfd = t653;
    *(uint8_t*)0x7fff001fedfc = t654;
    *(uint8_t*)0x7fff001fedfb = t655;
    *(uint8_t*)0x7fff001fedfa = t656;
    *(uint8_t*)0x7fff001fedf9 = t657;
    *(uint64_t*)0x7fff001fedf8 = v5173;

    // 0x18140a837: mov dword ptr [rcx + rsi], edx
    *(uint8_t*)0x7fff001fecfb = t585;
    *(uint8_t*)0x7fff001fecfa = t586;
    *(uint8_t*)0x7fff001fecf9 = t587;
    *(uint32_t*)0x7fff001fecf8 = v3963;

    // 0x18140a856: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t658;
    *(uint8_t*)0x7fff001fed96 = t659;
    *(uint8_t*)0x7fff001fed95 = t660;
    *(uint8_t*)0x7fff001fed94 = t661;
    *(uint8_t*)0x7fff001fed93 = t662;
    *(uint8_t*)0x7fff001fed92 = t663;
    *(uint8_t*)0x7fff001fed91 = t664;
    *(uint64_t*)0x7fff001fed90 = v5273;

    // 0x18140a86d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5297;

    // 0x18140a92c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t665;
    *(uint8_t*)0x7fff001fed9e = t666;
    *(uint8_t*)0x7fff001fed9d = t667;
    *(uint8_t*)0x7fff001fed9c = t668;
    *(uint8_t*)0x7fff001fed9b = t669;
    *(uint8_t*)0x7fff001fed9a = t670;
    *(uint8_t*)0x7fff001fed99 = t671;
    *(uint64_t*)0x7fff001fed98 = v5528;

    // 0x18140a972: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t672;
    *(uint8_t*)0x7fff001feda6 = t673;
    *(uint8_t*)0x7fff001feda5 = t674;
    *(uint8_t*)0x7fff001feda4 = t675;
    *(uint8_t*)0x7fff001feda3 = t676;
    *(uint8_t*)0x7fff001feda2 = t677;
    *(uint8_t*)0x7fff001feda1 = t678;
    *(uint64_t*)0x7fff001feda0 = v5608;

    // 0x18140a9b8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t679;
    *(uint8_t*)0x7fff001fedb6 = t680;
    *(uint8_t*)0x7fff001fedb5 = t681;
    *(uint8_t*)0x7fff001fedb4 = t682;
    *(uint8_t*)0x7fff001fedb3 = t683;
    *(uint8_t*)0x7fff001fedb2 = t684;
    *(uint8_t*)0x7fff001fedb1 = t685;
    *(uint64_t*)0x7fff001fedb0 = v5688;

    // 0x18140a9bf: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x16;
    *(uint8_t*)0x7fff001fedbe = 0xae;
    *(uint8_t*)0x7fff001fedbd = 0x15;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x88;
    *(uint8_t*)0x7fff001fedba = 0xe2;
    *(uint8_t*)0x7fff001fedb9 = 0xe1;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x18140a9dd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5742;

    // 0x18140aa26: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t686;
    *(uint8_t*)0x7fff001fed86 = t687;
    *(uint8_t*)0x7fff001fed85 = t688;
    *(uint8_t*)0x7fff001fed84 = t689;
    *(uint8_t*)0x7fff001fed83 = t690;
    *(uint8_t*)0x7fff001fed82 = t691;
    *(uint8_t*)0x7fff001fed81 = t692;
    *(uint64_t*)0x7fff001fed80 = v5842;

    // 0x18140ab2e: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v5824;

    // 0x18140ab98: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t693;
    *(uint8_t*)0x7fff001fed8e = t694;
    *(uint8_t*)0x7fff001fed8d = t695;
    *(uint8_t*)0x7fff001fed8c = t696;
    *(uint8_t*)0x7fff001fed8b = t697;
    *(uint8_t*)0x7fff001fed8a = t698;
    *(uint8_t*)0x7fff001fed89 = t699;
    *(uint64_t*)0x7fff001fed88 = v6272;

    // 0x18140abcf: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6219;

    // 0x18140abdd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t700;
    *(uint8_t*)0x7fff001fee26 = t701;
    *(uint8_t*)0x7fff001fee25 = t702;
    *(uint8_t*)0x7fff001fee24 = t703;
    *(uint8_t*)0x7fff001fee23 = t704;
    *(uint8_t*)0x7fff001fee22 = t705;
    *(uint8_t*)0x7fff001fee21 = t706;
    *(uint64_t*)0x7fff001fee20 = v6375;

    // 0x18140ac14: movzx r11d, cl
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x18140ac1e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t709;
    *(uint8_t*)0x7fff001fedfe = t710;
    *(uint8_t*)0x7fff001fedfd = t711;
    *(uint8_t*)0x7fff001fedfc = t712;
    *(uint8_t*)0x7fff001fedfb = t713;
    *(uint8_t*)0x7fff001fedfa = t714;
    *(uint8_t*)0x7fff001fedf9 = t715;
    *(uint64_t*)0x7fff001fedf8 = v6464;

    // 0x18140ac5f: cmp rdi, 0x12
    *(bytes<0>*)<sym> = t716;

    // 0x18140ac63: adc eax, 0
    *(bytes<0>*)<sym> = t717;

    // 0x18140acb6: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v6404;

    // 0x18140ad42: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t718;
    *(uint8_t*)0x7fff001fee46 = t719;
    *(uint8_t*)0x7fff001fee45 = t720;
    *(uint8_t*)0x7fff001fee44 = t721;
    *(uint8_t*)0x7fff001fee43 = t722;
    *(uint8_t*)0x7fff001fee42 = t723;
    *(uint8_t*)0x7fff001fee41 = t724;
    *(uint64_t*)0x7fff001fee40 = v6809;

    // 0x18140ad46: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t725;
    *(uint8_t*)0x7fff001fee4e = t726;
    *(uint8_t*)0x7fff001fee4d = t727;
    *(uint8_t*)0x7fff001fee4c = t728;
    *(uint8_t*)0x7fff001fee4b = t729;
    *(uint8_t*)0x7fff001fee4a = t730;
    *(uint8_t*)0x7fff001fee49 = t731;
    *(uint64_t*)0x7fff001fee48 = v6525;

    // 0x18140ad4b: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t732;
    *(uint8_t*)0x7fff001feebe = t733;
    *(uint8_t*)0x7fff001feebd = t734;
    *(uint8_t*)0x7fff001feebc = t735;
    *(uint8_t*)0x7fff001feebb = t736;
    *(uint8_t*)0x7fff001feeba = t737;
    *(uint8_t*)0x7fff001feeb9 = t738;
    *(uint64_t*)0x7fff001feeb8 = v6703;

    // 0x18140ad50: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t739;
    *(uint8_t*)0x7fff001feee6 = t740;
    *(uint8_t*)0x7fff001feee5 = t741;
    *(uint8_t*)0x7fff001feee4 = t742;
    *(uint8_t*)0x7fff001feee3 = t743;
    *(uint8_t*)0x7fff001feee2 = t744;
    *(uint8_t*)0x7fff001feee1 = t745;
    *(uint64_t*)0x7fff001feee0 = v6750;

    // 0x18140ad60: movzx eax, al
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x18140ad70: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t748;
    *(uint8_t*)0x7fff001feefe = t749;
    *(uint8_t*)0x7fff001feefd = t750;
    *(uint8_t*)0x7fff001feefc = t751;
    *(uint8_t*)0x7fff001feefb = t752;
    *(uint8_t*)0x7fff001feefa = t753;
    *(uint8_t*)0x7fff001feef9 = t754;
    *(uint64_t*)0x7fff001feef8 = v6893;

    // 0x18140add4: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6989;

    // 0x18140ae09: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t755;
    *(uint8_t*)0x7fff001fef36 = t756;
    *(uint8_t*)0x7fff001fef35 = t757;
    *(uint8_t*)0x7fff001fef34 = t758;
    *(uint8_t*)0x7fff001fef33 = t759;
    *(uint8_t*)0x7fff001fef32 = t760;
    *(uint8_t*)0x7fff001fef31 = t761;
    *(uint64_t*)0x7fff001fef30 = v7056;

    // 0x18140ae3a: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t762;
    *(uint8_t*)0x7fff001fef66 = t763;
    *(uint8_t*)0x7fff001fef65 = t764;
    *(uint8_t*)0x7fff001fef64 = t765;
    *(uint8_t*)0x7fff001fef63 = t766;
    *(uint8_t*)0x7fff001fef62 = t767;
    *(uint8_t*)0x7fff001fef61 = t768;
    *(uint64_t*)0x7fff001fef60 = v7121;

    // 0x18140ae97: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t769;
    *(uint8_t*)0x7fff001fefb6 = t770;
    *(uint8_t*)0x7fff001fefb5 = t771;
    *(uint8_t*)0x7fff001fefb4 = t772;
    *(uint8_t*)0x7fff001fefb3 = t773;
    *(uint8_t*)0x7fff001fefb2 = t774;
    *(uint8_t*)0x7fff001fefb1 = t775;
    *(uint64_t*)0x7fff001fefb0 = v7235;

    // 0x18140af22: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t776;
    *(uint8_t*)0x7fff001fefde = t777;
    *(uint8_t*)0x7fff001fefdd = t778;
    *(uint8_t*)0x7fff001fefdc = t779;
    *(uint8_t*)0x7fff001fefdb = t780;
    *(uint8_t*)0x7fff001fefda = t781;
    *(uint8_t*)0x7fff001fefd9 = t782;
    *(uint64_t*)0x7fff001fefd8 = v7380;

    // 0x18140af93: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7513;

    // 0x18140afc7: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7564;

    // 0x1816cb75f: push rbp
    *(uint8_t*)0x7fff001fee37 = t783;
    *(uint8_t*)0x7fff001fee36 = t784;
    *(uint8_t*)0x7fff001fee35 = t785;
    *(uint8_t*)0x7fff001fee34 = t786;
    *(uint8_t*)0x7fff001fee33 = t787;
    *(uint8_t*)0x7fff001fee32 = t788;
    *(uint8_t*)0x7fff001fee31 = t789;
    *(uint64_t*)0x7fff001fee30 = v7730;

    // 0x1816cb781: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1eb4775f5432bc13;

    // 0x1816cb784: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1816cb794: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1eb4775f5432bc14;

    // 0x1816cb7ca: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xb9;
    *(uint8_t*)0x7fff001fee0e = 0x3c;
    *(uint8_t*)0x7fff001fee0d = 0xcd;
    *(uint8_t*)0x7fff001fee0c = 0xbd;
    *(uint8_t*)0x7fff001fee0b = 0x7b;
    *(uint8_t*)0x7fff001fee0a = 0x16;
    *(uint8_t*)0x7fff001fee09 = 0x6f;
    *(uint64_t*)0x7fff001fee08 = v7807;

    // 0x1816cb7d4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xa0;
    *(uint8_t*)0x7fff001fedc6 = 0xe1;
    *(uint8_t*)0x7fff001fedc5 = 0x5e;
    *(uint8_t*)0x7fff001fedc4 = 0x3e;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xb2;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v7833;

    // 0x1816cb89f: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t790;
    *(uint8_t*)0x7fff001fedce = t791;
    *(uint8_t*)0x7fff001fedcd = t792;
    *(uint8_t*)0x7fff001fedcc = t793;
    *(uint8_t*)0x7fff001fedcb = t794;
    *(uint8_t*)0x7fff001fedca = t795;
    *(uint8_t*)0x7fff001fedc9 = t796;
    *(uint64_t*)0x7fff001fedc8 = v7796;

    // 0x1816cb8c2: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x2;
    *(uint64_t*)0x7fff001fede0 = v8126;

    // 0x1816cb8c6: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7794;

    // 0x1816cb8eb: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v8174;

    // 0x1816cb933: cmp r9, rax
    *(bytes<0>*)<sym> = t797;

    // 0x1816cb942: and r10d, edx
    *(bytes<0>*)<sym> = t798;

    // 0x1816cba03: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8487;

    // 0x1816cba0c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x70;
    *(uint8_t*)0x7fff001fedd6 = 0x67;
    *(uint8_t*)0x7fff001fedd5 = 0x4e;
    *(uint8_t*)0x7fff001fedd4 = 0x1c;
    *(uint8_t*)0x7fff001fedd3 = 0x29;
    *(uint8_t*)0x7fff001fedd2 = 0xc1;
    *(uint8_t*)0x7fff001fedd1 = 0x1c;
    *(uint64_t*)0x7fff001fedd0 = v8513;

    // 0x1816cba17: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t799;
    *(uint8_t*)0x7fff001fee16 = t800;
    *(uint8_t*)0x7fff001fee15 = t801;
    *(uint8_t*)0x7fff001fee14 = t802;
    *(uint8_t*)0x7fff001fee13 = t803;
    *(uint8_t*)0x7fff001fee12 = t804;
    *(uint8_t*)0x7fff001fee11 = t805;
    *(uint64_t*)0x7fff001fee10 = v8534;

    // 0x1816cba36: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t806;
    *(uint8_t*)0x7fff001fee2f = t806;

    // 0x1816cba76: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t807;
    *(uint8_t*)0x7fff001fedfe = t808;
    *(uint8_t*)0x7fff001fedfd = t809;
    *(uint8_t*)0x7fff001fedfc = t810;
    *(uint8_t*)0x7fff001fedfb = t811;
    *(uint8_t*)0x7fff001fedfa = t812;
    *(uint8_t*)0x7fff001fedf9 = t813;
    *(uint64_t*)0x7fff001fedf8 = v8632;

    // 0x1816cba82: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t814;
    *(uint8_t*)0x7fff001fee06 = t815;
    *(uint8_t*)0x7fff001fee05 = t816;
    *(uint8_t*)0x7fff001fee04 = t817;
    *(uint8_t*)0x7fff001fee03 = t818;
    *(uint8_t*)0x7fff001fee02 = t819;
    *(uint8_t*)0x7fff001fee01 = t820;
    *(uint64_t*)0x7fff001fee00 = v8645;

    // 0x1816cba8e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t821;
    *(uint8_t*)0x7fff001fedf6 = t822;
    *(uint8_t*)0x7fff001fedf5 = t823;
    *(uint8_t*)0x7fff001fedf4 = t824;
    *(uint8_t*)0x7fff001fedf3 = t825;
    *(uint8_t*)0x7fff001fedf2 = t826;
    *(uint8_t*)0x7fff001fedf1 = t827;
    *(uint64_t*)0x7fff001fedf0 = v8658;

    // 0x1816cba9a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t828;
    *(uint8_t*)0x7fff001fedde = t829;
    *(uint8_t*)0x7fff001feddd = t830;
    *(uint8_t*)0x7fff001feddc = t831;
    *(uint8_t*)0x7fff001feddb = t832;
    *(uint8_t*)0x7fff001fedda = t833;
    *(uint8_t*)0x7fff001fedd9 = t834;
    *(uint64_t*)0x7fff001fedd8 = v8671;

    // 0x1816cbaaa: mov qword ptr [r14 + r15], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v8684;

    // 0x1816cbacc: cmp r13, rax
    *(bytes<0>*)<sym> = t835;

    // 0x1816cbad3: movzx eax, cl
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x1816cbad6: and r9d, eax
    *(bytes<0>*)<sym> = t838;

    // 0x1816cbb86: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t839;
    *(uint8_t*)0x7fff001fee46 = t840;
    *(uint8_t*)0x7fff001fee45 = t841;
    *(uint8_t*)0x7fff001fee44 = t842;
    *(uint8_t*)0x7fff001fee43 = t843;
    *(uint8_t*)0x7fff001fee42 = t844;
    *(uint8_t*)0x7fff001fee41 = t845;
    *(uint64_t*)0x7fff001fee40 = v8865;

    // 0x1816cbb8a: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t846;
    *(uint8_t*)0x7fff001fee7e = t847;
    *(uint8_t*)0x7fff001fee7d = t848;
    *(uint8_t*)0x7fff001fee7c = t849;
    *(uint8_t*)0x7fff001fee7b = t850;
    *(uint8_t*)0x7fff001fee7a = t851;
    *(uint8_t*)0x7fff001fee79 = t852;
    *(uint64_t*)0x7fff001fee78 = v8952;

    // 0x1816cbb9d: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t853;
    *(uint8_t*)0x7fff001feebe = t854;
    *(uint8_t*)0x7fff001feebd = t855;
    *(uint8_t*)0x7fff001feebc = t856;
    *(uint8_t*)0x7fff001feebb = t857;
    *(uint8_t*)0x7fff001feeba = t858;
    *(uint8_t*)0x7fff001feeb9 = t859;
    *(uint64_t*)0x7fff001feeb8 = v8996;

    // 0x1816cbbc6: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t860;
    *(uint8_t*)0x7fff001feec6 = t861;
    *(uint8_t*)0x7fff001feec5 = t862;
    *(uint8_t*)0x7fff001feec4 = t863;
    *(uint8_t*)0x7fff001feec3 = t864;
    *(uint8_t*)0x7fff001feec2 = t865;
    *(uint8_t*)0x7fff001feec1 = t866;
    *(uint64_t*)0x7fff001feec0 = v9047;

    // 0x1816cbbea: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t867;
    *(uint8_t*)0x7fff001feee6 = t868;
    *(uint8_t*)0x7fff001feee5 = t869;
    *(uint8_t*)0x7fff001feee4 = t870;
    *(uint8_t*)0x7fff001feee3 = t871;
    *(uint8_t*)0x7fff001feee2 = t872;
    *(uint8_t*)0x7fff001feee1 = t873;
    *(uint64_t*)0x7fff001feee0 = v9093;

    // 0x1816cbc33: and edi, 0x19a18cd
    *(bytes<0>*)<sym> = t874;

    // 0x1816cbc39: cmp r8, r10
    *(bytes<0>*)<sym> = t875;

    // 0x1816cbc3c: adc r11d, 0
    *(bytes<0>*)<sym> = t876;

    // 0x1816cbc43: cmp r8, rdx
    *(bytes<0>*)<sym> = t877;

    // 0x1816cbc46: sbb r11d, edi
    *(bytes<0>*)<sym> = t878;

    // 0x1816cbc49: add r11d, 0xcd0c66
    *(bytes<0>*)<sym> = t879;

    // 0x1816cbc65: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t880;
    *(uint8_t*)0x7fff001fef0e = t881;
    *(uint8_t*)0x7fff001fef0d = t882;
    *(uint8_t*)0x7fff001fef0c = t883;
    *(uint8_t*)0x7fff001fef0b = t884;
    *(uint8_t*)0x7fff001fef0a = t885;
    *(uint8_t*)0x7fff001fef09 = t886;
    *(uint64_t*)0x7fff001fef08 = v9269;

    // 0x1816cbc8a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t887;
    *(uint8_t*)0x7fff001fefb6 = t888;
    *(uint8_t*)0x7fff001fefb5 = t889;
    *(uint8_t*)0x7fff001fefb4 = t890;
    *(uint8_t*)0x7fff001fefb3 = t891;
    *(uint8_t*)0x7fff001fefb2 = t892;
    *(uint8_t*)0x7fff001fefb1 = t893;
    *(uint64_t*)0x7fff001fefb0 = v9312;

    // 0x1803c9f24: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1803c9f29;

    // 0x1803c9f31: call 0x18004ef86
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x1803c9f36;

    // 0x18004ef86: push r15
    *(uint8_t*)0x7fff001feff7 = t894;
    *(uint8_t*)0x7fff001feff6 = t895;
    *(uint8_t*)0x7fff001feff5 = t896;
    *(uint8_t*)0x7fff001feff4 = t897;
    *(uint8_t*)0x7fff001feff3 = t898;
    *(uint8_t*)0x7fff001feff2 = t899;
    *(uint8_t*)0x7fff001feff1 = t900;
    *(uint64_t*)0x7fff001feff0 = v9427;

    // 0x18004ef88: push r14
    *(uint8_t*)0x7fff001fefef = t901;
    *(uint8_t*)0x7fff001fefee = t902;
    *(uint8_t*)0x7fff001fefed = t903;
    *(uint8_t*)0x7fff001fefec = t904;
    *(uint8_t*)0x7fff001fefeb = t905;
    *(uint8_t*)0x7fff001fefea = t906;
    *(uint8_t*)0x7fff001fefe9 = t907;
    *(uint64_t*)0x7fff001fefe8 = v9431;

    // 0x18004ef8a: push rsi
    *(uint8_t*)0x7fff001fefe7 = t908;
    *(uint8_t*)0x7fff001fefe6 = t909;
    *(uint8_t*)0x7fff001fefe5 = t910;
    *(uint8_t*)0x7fff001fefe4 = t911;
    *(uint8_t*)0x7fff001fefe3 = t912;
    *(uint8_t*)0x7fff001fefe2 = t913;
    *(uint8_t*)0x7fff001fefe1 = t914;
    *(uint64_t*)0x7fff001fefe0 = v9447;

    // 0x18004ef8b: push rdi
    *(uint8_t*)0x7fff001fefdf = t915;
    *(uint8_t*)0x7fff001fefde = t916;
    *(uint8_t*)0x7fff001fefdd = t917;
    *(uint8_t*)0x7fff001fefdc = t918;
    *(uint8_t*)0x7fff001fefdb = t919;
    *(uint8_t*)0x7fff001fefda = t920;
    *(uint8_t*)0x7fff001fefd9 = t921;
    *(uint64_t*)0x7fff001fefd8 = v9405;

    // 0x18004ef8c: push rbx
    *(uint8_t*)0x7fff001fefd7 = t922;
    *(uint8_t*)0x7fff001fefd6 = t923;
    *(uint8_t*)0x7fff001fefd5 = t924;
    *(uint8_t*)0x7fff001fefd4 = t925;
    *(uint8_t*)0x7fff001fefd3 = t926;
    *(uint8_t*)0x7fff001fefd2 = t927;
    *(uint8_t*)0x7fff001fefd1 = t928;
    *(uint64_t*)0x7fff001fefd0 = v9439;

    // 0x18004efd2: cmp rbx, rdx
    *(bytes<0>*)<sym> = v9599;

    // 0x18004f02a: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x4;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = 0x18004f02d;

    // 0x7e7b93f86fa6af0e: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t929;
    *(uint8_t*)0xc110548b55660216 = t929;

    // 0x7e7b93f86fa6af10: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t930;
    *(uint8_t*)0xc110548b55660216 = t930;

    // 0x7e7b93f86fa6af12: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t931;
    *(uint8_t*)0xc110548b55660216 = t931;

    // 0x7e7b93f86fa6af14: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t932;
    *(uint8_t*)0xc110548b55660216 = t932;

    // 0x7e7b93f86fa6af16: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t933;
    *(uint8_t*)0xc110548b55660216 = t933;

    // 0x7e7b93f86fa6af18: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t934;
    *(uint8_t*)0xc110548b55660216 = t934;

    // 0x7e7b93f86fa6af1a: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t935;
    *(uint8_t*)0xc110548b55660216 = t935;

    // 0x7e7b93f86fa6af1c: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t936;
    *(uint8_t*)0xc110548b55660216 = t936;

    // 0x7e7b93f86fa6af1e: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t937;
    *(uint8_t*)0xc110548b55660216 = t937;

    // 0x7e7b93f86fa6af20: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t938;
    *(uint8_t*)0xc110548b55660216 = t938;

    // 0x7e7b93f86fa6af22: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t939;
    *(uint8_t*)0xc110548b55660216 = t939;

    // 0x7e7b93f86fa6af24: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t940;
    *(uint8_t*)0xc110548b55660216 = t940;

    // 0x7e7b93f86fa6af26: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t941;
    *(uint8_t*)0xc110548b55660216 = t941;

    // 0x7e7b93f86fa6af28: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t942;
    *(uint8_t*)0xc110548b55660216 = t942;

    // 0x7e7b93f86fa6af2a: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t943;
    *(uint8_t*)0xc110548b55660216 = t943;

    // 0x7e7b93f86fa6af2c: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t944;
    *(uint8_t*)0xc110548b55660216 = t944;

    // 0x7e7b93f86fa6af2e: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t945;
    *(uint8_t*)0xc110548b55660216 = t945;

    // 0x7e7b93f86fa6af30: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t946;
    *(uint8_t*)0xc110548b55660216 = t946;

    // 0x7e7b93f86fa6af32: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t947;
    *(uint8_t*)0xc110548b55660216 = t947;

    // 0x7e7b93f86fa6af34: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t948;
    *(uint8_t*)0xc110548b55660216 = t948;

    // 0x7e7b93f86fa6af36: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t949;
    *(uint8_t*)0xc110548b55660216 = t949;

    // 0x7e7b93f86fa6af38: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t950;
    *(uint8_t*)0xc110548b55660216 = t950;

    // 0x7e7b93f86fa6af3a: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t951;
    *(uint8_t*)0xc110548b55660216 = t951;

    // 0x7e7b93f86fa6af3c: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t952;
    *(uint8_t*)0xc110548b55660216 = t952;

    // 0x7e7b93f86fa6af3e: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t953;
    *(uint8_t*)0xc110548b55660216 = t953;

    // 0x7e7b93f86fa6af40: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t954;
    *(uint8_t*)0xc110548b55660216 = t954;

    // 0x7e7b93f86fa6af42: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t955;
    *(uint8_t*)0xc110548b55660216 = t955;

    // 0x7e7b93f86fa6af44: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t956;
    *(uint8_t*)0xc110548b55660216 = t956;

    // 0x7e7b93f86fa6af46: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t957;
    *(uint8_t*)0xc110548b55660216 = t957;

    // 0x7e7b93f86fa6af48: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t958;
    *(uint8_t*)0xc110548b55660216 = t958;

    // 0x7e7b93f86fa6af4a: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t959;
    *(uint8_t*)0xc110548b55660216 = t959;

    // 0x7e7b93f86fa6af4c: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t960;
    *(uint8_t*)0xc110548b55660216 = t960;

    // 0x7e7b93f86fa6af4e: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t961;
    *(uint8_t*)0xc110548b55660216 = t961;

    // 0x7e7b93f86fa6af50: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t962;
    *(uint8_t*)0xc110548b55660216 = t962;

    // 0x7e7b93f86fa6af52: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t963;
    *(uint8_t*)0xc110548b55660216 = t963;

    // 0x7e7b93f86fa6af54: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t964;
    *(uint8_t*)0xc110548b55660216 = t964;

    // 0x7e7b93f86fa6af56: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t965;
    *(uint8_t*)0xc110548b55660216 = t965;

    // 0x7e7b93f86fa6af58: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t966;
    *(uint8_t*)0xc110548b55660216 = t966;

    // 0x7e7b93f86fa6af5a: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t967;
    *(uint8_t*)0xc110548b55660216 = t967;

    // 0x7e7b93f86fa6af5c: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t968;
    *(uint8_t*)0xc110548b55660216 = t968;

    // 0x7e7b93f86fa6af5e: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t969;
    *(uint8_t*)0xc110548b55660216 = t969;

    // 0x7e7b93f86fa6af60: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t970;
    *(uint8_t*)0xc110548b55660216 = t970;

    // 0x7e7b93f86fa6af62: add byte ptr [rax], al
    *(uint8_t*)0xc110548b55660216 = t971;
    *(uint8_t*)0xc110548b55660216 = t971;
```
