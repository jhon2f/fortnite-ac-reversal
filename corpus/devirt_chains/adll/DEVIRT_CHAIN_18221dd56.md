# Devirtualized pseudocode — chain adll_18221dd56

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221dd56` |
| seed | `0xa8933050caf78602` |
| insns_emulated | `1595` |
| expected_insns | `1534` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18221a2fd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1393 |
| raw mem_writes | 1739 |
| stmts after lifting | 3132 |
| constant-only writes before fold | 1712 |
| constant-only writes after fold  | 1712 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1215 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2059), 0x0)
    t2 = concat(extract<63:8>(v2665), 0x1)
    t3 = (v3586 >> 0x1b)
    t4 = zext<?>(v3675)
    t5 = zext<?>(v3678)
    t6 = zext<?>(v3688)
    t7 = zext<?>(v3691)
    t8 = zext<?>(v3699)
    t9 = zext<?>(v3708)
   t10 = zext<?>(v3716)
   t11 = zext<?>(v3725)
   t12 = zext<?>(v3734)
   t13 = zext<?>(v3745)
   t14 = concat(0x0, (((~(v3762) & ~(v3766)) == 1) ? 0x1 : 0x0))
   t15 = concat(0x0, (((~(v3779) & ~(v3783)) == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3787)
   t17 = zext<?>(v3790)
   t18 = (v3799 << 0x1a)
   t19 = (v3746 | v3801)
   t20 = zext<?>(v3815)
   t21 = zext<?>(v3818)
   t22 = zext<?>(v3826)
   t23 = concat(0x0, (((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3859)
   t25 = zext<?>(v3862)
   t26 = concat(0x0, ((v3869 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3873)
   t28 = zext<?>(v3881)
   t29 = concat(extract<63:16>(v3882), (extract<15:0>(v3881) - zext<?>(v3891)))
   t30 = (v3808 & v3402)
   t31 = zext<?>(v3912)
   t32 = (v3913 << 0x34)
   t33 = (v3905 | v3921)
   t34 = (v4773 ^ v4771)
   t35 = (v4775 * v4771)
   t36 = (v4786 >> 0x3c)
   t37 = (v4795 >> 0x20)
   t38 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
   t39 = (v4804 ^ v4782)
   t40 = (v4820 ^ v4818)
   t41 = (v4822 * v4818)
   t42 = (v4833 >> 0x3c)
   t43 = (v4842 >> 0x20)
   t44 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
   t45 = (v4811 * v4771)
   t46 = (v4851 ^ v4829)
   t47 = (v4862 * v4818)
   t48 = (v4858 ^ v4869)
   t49 = (v4882 ^ v4880)
   t50 = (v4884 * v4880)
   t51 = (v4895 >> 0x3c)
   t52 = (v4904 >> 0x20)
   t53 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t54 = (v4920 ^ v4873)
   t55 = (v4913 ^ v4891)
   t56 = (v4942 * v4880)
   t57 = (v4949 ^ v4869)
   t58 = (v4960 ^ v4953)
   t59 = (v5031 | v4962)
   t60 = concat(0x5c656448c5636a, ((v5038 == 1) ? 0x1 : 0x0))
   t61 = (v5044 ^ v5042)
   t62 = (v5046 * v5042)
   t63 = (v5057 >> 0x3c)
   t64 = (v5066 >> 0x20)
   t65 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t66 = (v5075 ^ v5053)
   t67 = (v5082 * v5042)
   t68 = (v5089 ^ v4869)
   t69 = (v5107 ^ v5100)
   t70 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
   t71 = (v5129 ^ v5127)
   t72 = (v5131 * v5127)
   t73 = (v5142 >> 0x3c)
   t74 = (v5151 >> 0x20)
   t75 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
   t76 = (v5160 ^ v5138)
   t77 = (v5187 * v5127)
   t78 = (v5194 ^ v4869)
   t79 = (v5198 - v4763)
   t80 = (v5225 ^ v5221)
   t81 = (v5227 * v5221)
   t82 = (v5238 >> 0x3c)
   t83 = (v5247 >> 0x20)
   t84 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
   t85 = (v5263 + v5213)
   t86 = (v5256 ^ v5234)
   t87 = (v5273 * v5221)
   t88 = (v5286 ^ v5284)
   t89 = (v5288 * v5284)
   t90 = (v5299 >> 0x3c)
   t91 = (v5308 >> 0x20)
   t92 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
   t93 = (v5317 ^ v5295)
   t94 = (v5324 * v5284)
   t95 = (v5331 ^ v5280)
   t96 = (v5342 ^ v5335)
   t97 = (v5353 ^ v5351)
   t98 = (v5355 * v5351)
   t99 = (v5366 >> 0x3c)
  t100 = (v5375 >> 0x20)
  t101 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
  t102 = (v5384 ^ v5362)
  t103 = (v5391 * v5351)
  t104 = (v5398 ^ v5280)
  t105 = (v5409 ^ v5402)
  t106 = (v5411 | v5344)
  t107 = concat(0xb33dbb, ((v5475 == 1) ? 0x1 : 0x0))
  t108 = (v5481 ^ v5479)
  t109 = (v5483 * v5479)
  t110 = (v5494 >> 0x3c)
  t111 = (v5503 >> 0x20)
  t112 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t113 = (v5512 ^ v5490)
  t114 = (v5519 * v5479)
  t115 = (v5526 ^ v5280)
  t116 = concat(0x0, ((v5559 == 1) ? 0x1 : 0x0))
  t117 = (v5565 ^ v5563)
  t118 = (v5567 * v5563)
  t119 = (v5578 >> 0x3c)
  t120 = (v5587 >> 0x20)
  t121 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t122 = (v5596 ^ v5574)
  t123 = (v5612 * v5563)
  t124 = (v5619 ^ v5280)
  t125 = (v5630 - v4763)
  t126 = (v5664 + v5656)
  t127 = (v5116 | v4922)
  t128 = (v5727 - v5223)
  t129 = concat(extract<63:8>(v5574), 0x1)
  t130 = (v5712 | v4962)
  t131 = concat(0xb33dbb, ((v5762 == 0) ? 0x1 : 0x0))
  t132 = concat(0xb33dbb, (((v5762 == 0) ? 0x1 : 0x0) | 0x1))
  t133 = concat(0xb33dbb, ((((v5762 == 0) ? 0x1 : 0x0) | 0x1) & 0xf3))
  t134 = zext<?>(v5794)
  t135 = (v5729 * v5797)
  t136 = (v5804 + v5223)
  t137 = (v5875 * v5797)
  t138 = (v5951 * v5797)
  t139 = (v5959 + v3502)
  t140 = -(v5816)
  t141 = (v5984 * v5797)
  t142 = (v5992 + v5816)
  t143 = (v6006 - v5725)
  t144 = (v6008 * v5797)
  t145 = (v6016 + v5725)
  t146 = (v6147 + v6139)
  t147 = zext<?>(v6404)
  t148 = zext<?>(v6465)
  t149 = zext<?>(v6556)
  t150 = zext<?>(v6617)
  t151 = zext<?>(v6738)
  t152 = zext<?>(v6949)
  t153 = zext<?>(v6980)
  t154 = zext<?>(v7041)
  t155 = zext<?>(v7072)
  t156 = zext<?>(v7133)
  t157 = (v8064 >> 0x29)
  t158 = zext<?>(v8153)
  t159 = zext<?>(v8156)
  t160 = zext<?>(v8166)
  t161 = zext<?>(v8169)
  t162 = zext<?>(v8177)
  t163 = zext<?>(v8186)
  t164 = zext<?>(v8194)
  t165 = zext<?>(v8203)
  t166 = zext<?>(v8212)
  t167 = zext<?>(v8223)
  t168 = concat(0x0, (((~(v8240) & ~(v8244)) == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((~(v8257) & ~(v8261)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v8265)
  t171 = zext<?>(v8268)
  t172 = (v8277 << 0x1a)
  t173 = (v8224 | v8279)
  t174 = zext<?>(v8293)
  t175 = zext<?>(v8296)
  t176 = zext<?>(v8304)
  t177 = concat(0x0, (((~(v8322) & ~(v8326)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v8337)
  t179 = zext<?>(v8340)
  t180 = concat(0x0, ((v8347 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v8351)
  t182 = zext<?>(v8359)
  t183 = concat(extract<63:16>(v8360), (extract<15:0>(v8359) - zext<?>(v8369)))
  t184 = (v8286 & v7880)
  t185 = zext<?>(v8390)
  t186 = (v8391 << 0x34)
  t187 = (v8383 | v8399)
  t188 = (v8417 ^ v8413)
  t189 = (v8419 * v8413)
  t190 = (v8430 >> 0x3c)
  t191 = (v8439 >> 0x20)
  t192 = (v8441 >> (zext<64>(extract<7:0>(v8432)) & 0x3f))
  t193 = (v8448 ^ v8426)
  t194 = (v8464 ^ v8462)
  t195 = (v8468 * v8462)
  t196 = (v8479 >> 0x3c)
  t197 = (v8488 >> 0x20)
  t198 = (v8490 >> (zext<64>(extract<7:0>(v8481)) & 0x3f))
  t199 = (v8455 * v8413)
  t200 = (v8497 ^ v8475)
  t201 = (v8508 * v8462)
  t202 = (v8504 ^ v8515)
  t203 = (v8528 ^ v8526)
  t204 = (v8530 * v8526)
  t205 = (v8541 >> 0x3c)
  t206 = (v8550 >> 0x20)
  t207 = (v8552 >> (zext<64>(extract<7:0>(v8543)) & 0x3f))
  t208 = (v8566 + v8519)
  t209 = (v8559 ^ v8537)
  t210 = (v8576 * v8526)
  t211 = (v8583 ^ v8515)
  t212 = (v8594 ^ v8587)
  t213 = (v8605 ^ v8603)
  t214 = (v8607 * v8603)
  t215 = (v8618 >> 0x3c)
  t216 = (v8627 >> 0x20)
  t217 = (v8629 >> (zext<64>(extract<7:0>(v8620)) & 0x3f))
  t218 = (v8636 ^ v8614)
  t219 = (v8643 * v8603)
  t220 = (v8650 ^ v8515)
  t221 = (v8661 ^ v8654)
  t222 = (v8663 | v8596)
  t223 = concat(0x0, ((v8682 == 1) ? 0x1 : 0x0))
  t224 = (v8688 ^ v8686)
  t225 = (v8690 * v8686)
  t226 = (v8701 >> 0x3c)
  t227 = (v8710 >> 0x20)
  t228 = (v8712 >> (zext<64>(extract<7:0>(v8703)) & 0x3f))
  t229 = (v8719 ^ v8697)
  t230 = (v8739 * v8686)
  t231 = (v8746 ^ v8515)
  t232 = concat(0x0, ((v8772 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v8776)
  t234 = (v8777 * v8568)
  t235 = (v8809 ^ v8807)
  t236 = (v8811 * v8807)
  t237 = (v8822 >> 0x3c)
  t238 = (v8831 >> 0x20)
  t239 = (v8833 >> (zext<64>(extract<7:0>(v8824)) & 0x3f))
  t240 = (v8840 ^ v8818)
  t241 = (v8856 ^ v8854)
  t242 = (v8858 * v8854)
  t243 = (v8869 >> 0x3c)
  t244 = (v8878 >> 0x20)
  t245 = (v8880 >> (zext<64>(extract<7:0>(v8871)) & 0x3f))
  t246 = (v8847 * v8807)
  t247 = (v8887 ^ v8865)
  t248 = (v8898 * v8854)
  t249 = (v8905 ^ v8894)
  t250 = (v8918 ^ v8916)
  t251 = (v8920 * v8916)
  t252 = (v8931 >> 0x3c)
  t253 = (v8940 >> 0x20)
  t254 = (v8942 >> (zext<64>(extract<7:0>(v8933)) & 0x3f))
  t255 = (v8956 ^ v8909)
  t256 = (v8949 ^ v8927)
  t257 = (v8965 * v8916)
  t258 = (v8972 ^ v8894)
  t259 = (v8983 ^ v8976)
  t260 = (v9012 - v8784)
  t261 = (v8985 | v8958)
  t262 = concat(0x0, ((v9031 == 1) ? 0x1 : 0x0))
  t263 = (v9037 ^ v9035)
  t264 = (v9039 * v9035)
  t265 = (v9050 >> 0x3c)
  t266 = (v9059 >> 0x20)
  t267 = (v9061 >> (zext<64>(extract<7:0>(v9052)) & 0x3f))
  t268 = (v9068 ^ v9046)
  t269 = (v9075 * v9035)
  t270 = (v9082 ^ v8894)
  t271 = concat(0x0, ((v9115 == 1) ? 0x1 : 0x0))
  t272 = (v9125 ^ v9123)
  t273 = (v9127 * v9123)
  t274 = (v9138 >> 0x3c)
  t275 = (v9147 >> 0x20)
  t276 = (v9149 >> (zext<64>(extract<7:0>(v9140)) & 0x3f))
  t277 = (v9156 ^ v9134)
  t278 = (v9181 * v9123)
  t279 = (v9188 ^ v8894)
  t280 = (v9218 - v9210)
  t281 = (v9228 + v9220)
  t282 = (v9252 ^ v9250)
  t283 = (v9254 * v9250)
  t284 = (v9265 >> 0x3c)
  t285 = (v9274 >> 0x20)
  t286 = (v9276 >> (zext<64>(extract<7:0>(v9267)) & 0x3f))
  t287 = (v9283 ^ v9261)
  t288 = (v9299 ^ v9297)
  t289 = (v9301 * v9297)
  t290 = (v9312 >> 0x3c)
  t291 = (v9321 >> 0x20)
  t292 = (v9323 >> (zext<64>(extract<7:0>(v9314)) & 0x3f))
  t293 = (v9290 * v9250)
  t294 = (v9330 ^ v9308)
  t295 = (v9341 * v9297)
  t296 = (v9337 ^ v9348)
  t297 = (v9361 ^ v9359)
  t298 = (v9363 * v9359)
  t299 = (v9374 >> 0x3c)
  t300 = (v9383 >> 0x20)
  t301 = (v9385 >> (zext<64>(extract<7:0>(v9376)) & 0x3f))
  t302 = (v9399 ^ v9352)
  t303 = (v9392 ^ v9370)
  t304 = (v9421 * v9359)
  t305 = (v9428 ^ v9348)
  t306 = (v9439 ^ v9432)
  t307 = (v9483 - v9242)
  t308 = (v9510 | v9441)
  t309 = concat(0x5c656448c5636a, ((v9517 == 1) ? 0x1 : 0x0))
  t310 = (v9523 ^ v9521)
  t311 = (v9525 * v9521)
  t312 = (v9536 >> 0x3c)
  t313 = (v9545 >> 0x20)
  t314 = (v9547 >> (zext<64>(extract<7:0>(v9538)) & 0x3f))
  t315 = (v9554 ^ v9532)
  t316 = (v9561 * v9521)
  t317 = (v9568 ^ v9348)
  t318 = (v9586 ^ v9579)
  t319 = concat(0x0, ((v9600 == 1) ? 0x1 : 0x0))
  t320 = (v9608 ^ v9606)
  t321 = (v9610 * v9606)
  t322 = (v9621 >> 0x3c)
  t323 = (v9630 >> 0x20)
  t324 = (v9632 >> (zext<64>(extract<7:0>(v9623)) & 0x3f))
  t325 = (v9639 ^ v9617)
  t326 = (v9666 * v9606)
  t327 = (v9673 ^ v9348)
  t328 = (v9677 - v9242)
  t329 = (v9704 ^ v9700)
  t330 = (v9706 * v9700)
  t331 = (v9717 >> 0x3c)
  t332 = (v9726 >> 0x20)
  t333 = (v9728 >> (zext<64>(extract<7:0>(v9719)) & 0x3f))
  t334 = (v9742 + v9692)
  t335 = (v9735 ^ v9713)
  t336 = (v9752 * v9700)
  t337 = (v9765 ^ v9763)
  t338 = (v9767 * v9763)
  t339 = (v9778 >> 0x3c)
  t340 = (v9787 >> 0x20)
  t341 = (v9789 >> (zext<64>(extract<7:0>(v9780)) & 0x3f))
  t342 = (v9796 ^ v9774)
  t343 = (v9803 * v9763)
  t344 = (v9810 ^ v9759)
  t345 = (v9821 ^ v9814)
  t346 = (v9832 ^ v9830)
  t347 = (v9834 * v9830)
  t348 = (v9845 >> 0x3c)
  t349 = (v9854 >> 0x20)
  t350 = (v9856 >> (zext<64>(extract<7:0>(v9847)) & 0x3f))
  t351 = (v9863 ^ v9841)
  t352 = (v9870 * v9830)
  t353 = (v9877 ^ v9759)
  t354 = (v9888 ^ v9881)
  t355 = (v9922 - v9914)
  t356 = (v9890 | v9823)
  t357 = concat(0x77d194, ((v9954 == 1) ? 0x1 : 0x0))
  t358 = (v9960 ^ v9958)
  t359 = (v9962 * v9958)
  t360 = (v9973 >> 0x3c)
  t361 = (v9982 >> 0x20)
  t362 = (v9984 >> (zext<64>(extract<7:0>(v9975)) & 0x3f))
  t363 = (v9991 ^ v9969)
  t364 = (v9998 * v9958)
  t365 = (v10005 ^ v9759)
  t366 = concat(0x0, ((v10038 == 1) ? 0x1 : 0x0))
  t367 = (v10044 ^ v10042)
  t368 = (v10046 * v10042)
  t369 = (v10057 >> 0x3c)
  t370 = (v10066 >> 0x20)
  t371 = (v10068 >> (zext<64>(extract<7:0>(v10059)) & 0x3f))
  t372 = (v10075 ^ v10053)
  t373 = (v10091 * v10042)
  t374 = (v10098 ^ v9759)
  t375 = (v10109 - v9242)
  t376 = (v10143 + v10135)
  t377 = (v9914 + v7272)
  t378 = (v10169 + v10161)
  t379 = (v9595 | v9401)
  t380 = (v10206 - v9702)
  t381 = concat(extract<63:8>(v10053), 0x1)
  t382 = (v10191 | v9441)
  t383 = concat(0x77d194, ((v10241 == 0) ? 0x1 : 0x0))
  t384 = concat(0x77d194, (((v10241 == 0) ? 0x1 : 0x0) | 0x1))
  t385 = concat(0x77d194, ((((v10241 == 0) ? 0x1 : 0x0) | 0x1) & 0x61))
  t386 = zext<?>(v10273)
  t387 = (v10208 * v10276)
  t388 = (v10283 + v9702)
  t389 = (v10352 - v10345)
  t390 = (v10354 * v10276)
  t391 = (v10362 + v10345)
  t392 = (v10387 * v10276)
  t393 = (v10395 + v10345)
  t394 = (v10418 - v7960)
  t395 = (v10428 + v10420)
  t396 = (v10430 * v10276)
  t397 = (v10438 + v7980)
  t398 = (v10461 - v10295)
  t399 = (v10463 * v10276)
  t400 = (v10471 + v10295)
  t401 = (v10485 - v10204)
  t402 = (v10487 * v10276)
  t403 = (v10495 + v10204)
  t404 = (v10580 + v9192)
  t405 = (v10626 + v10618)
  t406 = (v10799 + v10183)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2054)
  t436 = extract<55:48>(v2054)
  t437 = extract<47:40>(v2054)
  t438 = extract<39:32>(v2054)
  t439 = extract<31:24>(v2054)
  t440 = extract<23:16>(v2054)
  t441 = extract<15:8>(v2054)
  t442 = extract<63:56>(v2050)
  t443 = extract<55:48>(v2050)
  t444 = extract<47:40>(v2050)
  t445 = extract<39:32>(v2050)
  t446 = extract<31:24>(v2050)
  t447 = extract<23:16>(v2050)
  t448 = extract<15:8>(v2050)
  t449 = extract<63:56>(v2059)
  t450 = extract<55:48>(v2059)
  t451 = extract<47:40>(v2059)
  t452 = extract<39:32>(v2059)
  t453 = extract<31:24>(v2059)
  t454 = extract<23:16>(v2059)
  t455 = extract<15:8>(v2059)
  t456 = extract<63:56>(v2058)
  t457 = extract<55:48>(v2058)
  t458 = extract<47:40>(v2058)
  t459 = extract<39:32>(v2058)
  t460 = extract<31:24>(v2058)
  t461 = extract<23:16>(v2058)
  t462 = extract<15:8>(v2058)
  t463 = extract<63:56>(v2057)
  t464 = extract<55:48>(v2057)
  t465 = extract<47:40>(v2057)
  t466 = extract<39:32>(v2057)
  t467 = extract<31:24>(v2057)
  t468 = extract<23:16>(v2057)
  t469 = extract<15:8>(v2057)
  t470 = extract<63:56>(v2048)
  t471 = extract<55:48>(v2048)
  t472 = extract<47:40>(v2048)
  t473 = extract<39:32>(v2048)
  t474 = extract<31:24>(v2048)
  t475 = extract<23:16>(v2048)
  t476 = extract<15:8>(v2048)
  t477 = extract<63:56>(v2051)
  t478 = extract<55:48>(v2051)
  t479 = extract<47:40>(v2051)
  t480 = extract<39:32>(v2051)
  t481 = extract<31:24>(v2051)
  t482 = extract<23:16>(v2051)
  t483 = extract<15:8>(v2051)
  t484 = extract<63:56>(v2807)
  t485 = extract<55:48>(v2807)
  t486 = extract<47:40>(v2807)
  t487 = extract<39:32>(v2807)
  t488 = extract<31:24>(v2807)
  t489 = extract<23:16>(v2807)
  t490 = extract<15:8>(v2807)
  t491 = extract<63:56>(v2820)
  t492 = extract<55:48>(v2820)
  t493 = extract<47:40>(v2820)
  t494 = extract<39:32>(v2820)
  t495 = extract<31:24>(v2820)
  t496 = extract<23:16>(v2820)
  t497 = extract<15:8>(v2820)
  t498 = extract<63:56>(v2990)
  t499 = extract<55:48>(v2990)
  t500 = extract<47:40>(v2990)
  t501 = extract<39:32>(v2990)
  t502 = extract<31:24>(v2990)
  t503 = extract<23:16>(v2990)
  t504 = extract<15:8>(v2990)
  t505 = extract<63:56>(v3588)
  t506 = extract<55:48>(v3588)
  t507 = extract<47:40>(v3588)
  t508 = extract<39:32>(v3588)
  t509 = extract<31:24>(v3588)
  t510 = extract<23:16>(v3588)
  t511 = extract<15:8>(v3588)
  t512 = extract<31:0>(v3673)
  t513 = (v3675 & 0x3ffffff)
  t514 = (v3688 | 0x1ffff)
  t515 = (0x1ffff + extract<31:0>(v3673))
  t516 = (v3699 & 0x3ffffff)
  t517 = -(v3691)
  t518 = (v3716 + extract<31:0>(v3584))
  t519 = (v3725 + 0x1ffff)
  t520 = (v3734 & 0x3ffffff)
  t521 = (v3678 - v3708)
  t522 = (v3745 - v3708)
  t523 = extract<31:0>(v3768)
  t524 = (v3787 - extract<31:0>(v3785))
  t525 = extract<31:0>(v3743)
  t526 = (v3815 >> 0x1a)
  t527 = (extract<31:0>(v3768) + v3818)
  t528 = (v3790 - v3826)
  t529 = extract<31:0>(v3785)
  t530 = (v3859 + v3818)
  t531 = (extract<31:0>(v3871) & extract<31:0>(v3785))
  t532 = (v3873 | extract<31:0>(v3850))
  t533 = (v3826 - v3818)
  t534 = -(extract<31:0>(v3897))
  t535 = extract<63:56>(v3928)
  t536 = extract<55:48>(v3928)
  t537 = extract<47:40>(v3928)
  t538 = extract<39:32>(v3928)
  t539 = extract<31:24>(v3928)
  t540 = extract<23:16>(v3928)
  t541 = extract<15:8>(v3928)
  t542 = extract<63:56>(v4922)
  t543 = extract<55:48>(v4922)
  t544 = extract<47:40>(v4922)
  t545 = extract<39:32>(v4922)
  t546 = extract<31:24>(v4922)
  t547 = extract<23:16>(v4922)
  t548 = extract<15:8>(v4922)
  t549 = extract<63:56>(v4962)
  t550 = extract<55:48>(v4962)
  t551 = extract<47:40>(v4962)
  t552 = extract<39:32>(v4962)
  t553 = extract<31:24>(v4962)
  t554 = extract<23:16>(v4962)
  t555 = extract<15:8>(v4962)
  t556 = (v5537 - v5544)
  t557 = ((((v5762 == 0) ? 0x1 : 0x0) | 0x1) & 0xf3)
  t558 = zext<?>(v5793)
  t559 = extract<63:56>(v5808)
  t560 = extract<55:48>(v5808)
  t561 = extract<47:40>(v5808)
  t562 = extract<39:32>(v5808)
  t563 = extract<31:24>(v5808)
  t564 = extract<23:16>(v5808)
  t565 = extract<15:8>(v5808)
  t566 = extract<63:56>(v5887)
  t567 = extract<55:48>(v5887)
  t568 = extract<47:40>(v5887)
  t569 = extract<39:32>(v5887)
  t570 = extract<31:24>(v5887)
  t571 = extract<23:16>(v5887)
  t572 = extract<15:8>(v5887)
  t573 = extract<63:56>(v5963)
  t574 = extract<55:48>(v5963)
  t575 = extract<47:40>(v5963)
  t576 = extract<39:32>(v5963)
  t577 = extract<31:24>(v5963)
  t578 = extract<23:16>(v5963)
  t579 = extract<15:8>(v5963)
  t580 = extract<63:56>(v6020)
  t581 = extract<55:48>(v6020)
  t582 = extract<47:40>(v6020)
  t583 = extract<39:32>(v6020)
  t584 = extract<31:24>(v6020)
  t585 = extract<23:16>(v6020)
  t586 = extract<15:8>(v6020)
  t587 = extract<63:56>(v6004)
  t588 = extract<55:48>(v6004)
  t589 = extract<47:40>(v6004)
  t590 = extract<39:32>(v6004)
  t591 = extract<31:24>(v6004)
  t592 = extract<23:16>(v6004)
  t593 = extract<15:8>(v6004)
  t594 = concat(v6040, v6041, v6042, v6043, v6044, v6045, v6046, v6047, v2588, v2589, v2590, v2591, v2592, v2593, v2594, v2595)
  t595 = concat(v6029, v6030, v6031, v6032, v6033, v6034, v6035, v6036, v2520, v2521, v2522, v2523, v2524, v2525, v2526, v2527)
  t596 = concat(v2462, v2463, v2464, v2465, v2466, v2467, v2468, v2469, v2443, v2444, v2445, v2446, v2447, v2448, v2449, v2450)
  t597 = concat(v2413, v2414, v2415, v2416, v2417, v2418, v2419, v2420, v5972, v5973, v5974, v5975, v5976, v5977, v5978, v5979)
  t598 = concat(v2334, v2335, v2336, v2337, v2338, v2339, v2340, v2341, v2315, v2316, v2317, v2318, v2319, v2320, v2321, v2322)
  t599 = concat(v5896, v5897, v5898, v5899, v5900, v5901, v5902, v5903, v2179, v2180, v2181, v2182, v2183, v2184, v2185, v2186)
  t600 = concat(v2187, v2188, v2189, v2190, v2191, v2192, v2193, v2194, v2168, v2169, v2170, v2171, v2172, v2173, v2174, v2175)
  t601 = concat(v2138, v2139, v2140, v2141, v2142, v2143, v2144, v2145, v5819, v5820, v5821, v5822, v5823, v5824, v5825, v5826)
  t602 = concat(v2116, v2117, v2118, v2119, v2120, v2121, v2122, v2123, v2097, v2098, v2099, v2100, v2101, v2102, v2103, v2104)
  t603 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5783, v5784, v5785, v5786, v5787, v5788, v5789, v5790)
  t604 = extract<63:56>(v6344)
  t605 = extract<55:48>(v6344)
  t606 = extract<47:40>(v6344)
  t607 = extract<39:32>(v6344)
  t608 = extract<31:24>(v6344)
  t609 = extract<23:16>(v6344)
  t610 = extract<15:8>(v6344)
  t611 = extract<63:56>(v7285)
  t612 = extract<55:48>(v7285)
  t613 = extract<47:40>(v7285)
  t614 = extract<39:32>(v7285)
  t615 = extract<31:24>(v7285)
  t616 = extract<23:16>(v7285)
  t617 = extract<15:8>(v7285)
  t618 = extract<63:56>(v7298)
  t619 = extract<55:48>(v7298)
  t620 = extract<47:40>(v7298)
  t621 = extract<39:32>(v7298)
  t622 = extract<31:24>(v7298)
  t623 = extract<23:16>(v7298)
  t624 = extract<15:8>(v7298)
  t625 = extract<63:56>(v7455)
  t626 = extract<55:48>(v7455)
  t627 = extract<47:40>(v7455)
  t628 = extract<39:32>(v7455)
  t629 = extract<31:24>(v7455)
  t630 = extract<23:16>(v7455)
  t631 = extract<15:8>(v7455)
  t632 = extract<63:56>(v7468)
  t633 = extract<55:48>(v7468)
  t634 = extract<47:40>(v7468)
  t635 = extract<39:32>(v7468)
  t636 = extract<31:24>(v7468)
  t637 = extract<23:16>(v7468)
  t638 = extract<15:8>(v7468)
  t639 = extract<63:56>(v7481)
  t640 = extract<55:48>(v7481)
  t641 = extract<47:40>(v7481)
  t642 = extract<39:32>(v7481)
  t643 = extract<31:24>(v7481)
  t644 = extract<23:16>(v7481)
  t645 = extract<15:8>(v7481)
  t646 = extract<63:56>(v8066)
  t647 = extract<55:48>(v8066)
  t648 = extract<47:40>(v8066)
  t649 = extract<39:32>(v8066)
  t650 = extract<31:24>(v8066)
  t651 = extract<23:16>(v8066)
  t652 = extract<15:8>(v8066)
  t653 = extract<31:0>(v8151)
  t654 = (v8153 & 0x3ffffff)
  t655 = (v8166 | 0x1ffff)
  t656 = (0x1ffff + extract<31:0>(v8151))
  t657 = (v8177 & 0x3ffffff)
  t658 = -(v8169)
  t659 = (v8194 + extract<31:0>(v8062))
  t660 = (v8203 + 0x1ffff)
  t661 = (v8212 & 0x3ffffff)
  t662 = (v8156 - v8186)
  t663 = (v8223 - v8186)
  t664 = extract<31:0>(v8246)
  t665 = (v8265 - extract<31:0>(v8263))
  t666 = extract<31:0>(v8221)
  t667 = (v8293 >> 0x1a)
  t668 = (extract<31:0>(v8246) + v8296)
  t669 = (v8268 - v8304)
  t670 = extract<31:0>(v8263)
  t671 = (v8337 + v8296)
  t672 = (extract<31:0>(v8349) & extract<31:0>(v8263))
  t673 = (v8351 | extract<31:0>(v8328))
  t674 = (v8304 - v8296)
  t675 = -(extract<31:0>(v8375))
  t676 = extract<63:56>(v8406)
  t677 = extract<55:48>(v8406)
  t678 = extract<47:40>(v8406)
  t679 = extract<39:32>(v8406)
  t680 = extract<31:24>(v8406)
  t681 = extract<23:16>(v8406)
  t682 = extract<15:8>(v8406)
  t683 = (v8750 - v8757)
  t684 = (extract<31:0>(v8774) & extract<31:0>(v8684))
  t685 = (v9093 - v9100)
  t686 = extract<63:56>(v9192)
  t687 = extract<55:48>(v9192)
  t688 = extract<47:40>(v9192)
  t689 = extract<39:32>(v9192)
  t690 = extract<31:24>(v9192)
  t691 = extract<23:16>(v9192)
  t692 = extract<15:8>(v9192)
  t693 = extract<63:56>(v9401)
  t694 = extract<55:48>(v9401)
  t695 = extract<47:40>(v9401)
  t696 = extract<39:32>(v9401)
  t697 = extract<31:24>(v9401)
  t698 = extract<23:16>(v9401)
  t699 = extract<15:8>(v9401)
  t700 = extract<63:56>(v9441)
  t701 = extract<55:48>(v9441)
  t702 = extract<47:40>(v9441)
  t703 = extract<39:32>(v9441)
  t704 = extract<31:24>(v9441)
  t705 = extract<23:16>(v9441)
  t706 = extract<15:8>(v9441)
  t707 = (v10016 - v10023)
  t708 = extract<63:56>(v10183)
  t709 = extract<55:48>(v10183)
  t710 = extract<47:40>(v10183)
  t711 = extract<39:32>(v10183)
  t712 = extract<31:24>(v10183)
  t713 = extract<23:16>(v10183)
  t714 = extract<15:8>(v10183)
  t715 = ((((v10241 == 0) ? 0x1 : 0x0) | 0x1) & 0x61)
  t716 = zext<?>(v10272)
  t717 = extract<63:56>(v10287)
  t718 = extract<55:48>(v10287)
  t719 = extract<47:40>(v10287)
  t720 = extract<39:32>(v10287)
  t721 = extract<31:24>(v10287)
  t722 = extract<23:16>(v10287)
  t723 = extract<15:8>(v10287)
  t724 = extract<63:56>(v10366)
  t725 = extract<55:48>(v10366)
  t726 = extract<47:40>(v10366)
  t727 = extract<39:32>(v10366)
  t728 = extract<31:24>(v10366)
  t729 = extract<23:16>(v10366)
  t730 = extract<15:8>(v10366)
  t731 = extract<63:56>(v10399)
  t732 = extract<55:48>(v10399)
  t733 = extract<47:40>(v10399)
  t734 = extract<39:32>(v10399)
  t735 = extract<31:24>(v10399)
  t736 = extract<23:16>(v10399)
  t737 = extract<15:8>(v10399)
  t738 = extract<63:56>(v10442)
  t739 = extract<55:48>(v10442)
  t740 = extract<47:40>(v10442)
  t741 = extract<39:32>(v10442)
  t742 = extract<31:24>(v10442)
  t743 = extract<23:16>(v10442)
  t744 = extract<15:8>(v10442)
  t745 = extract<63:56>(v10499)
  t746 = extract<55:48>(v10499)
  t747 = extract<47:40>(v10499)
  t748 = extract<39:32>(v10499)
  t749 = extract<31:24>(v10499)
  t750 = extract<23:16>(v10499)
  t751 = extract<15:8>(v10499)
  t752 = extract<63:56>(v10483)
  t753 = extract<55:48>(v10483)
  t754 = extract<47:40>(v10483)
  t755 = extract<39:32>(v10483)
  t756 = extract<31:24>(v10483)
  t757 = extract<23:16>(v10483)
  t758 = extract<15:8>(v10483)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822b1220: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822532eb: mov rbp, rsp
    rbp = v2770;

    // 0x1822532f5: mov rcx, r12
    rcx = v2673;

    // 0x1822532f8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182253300: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18225330c: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182253324: mov r12, qword ptr [r12 + 0x148]
    r12 = v2484;

    // 0x18225332c: mov rax, qword ptr [rcx + 0x198]
    rax = v2731;

    // 0x182253333: mov r9, rcx
    r9 = v2792;

    // 0x182253350: seta dil
    rdi = t1;

    // 0x182253376: setb bl
    rbx = t2;

    // 0x18225337c: or bl, dil
    rbx = t2;

    // 0x182253389: mov rsi, rdx
    rsi = v2916;

    // 0x18225339f: imul r8, rdi
    r8 = v2936;

    // 0x1822533bb: mov rsi, qword ptr [r9 + 0x168]
    rsi = v2051;

    // 0x1822533c6: mov rsi, qword ptr [r9 + 0x188]
    rsi = v2598;

    // 0x1822533d1: mov rsi, qword ptr [r9 + 0x190]
    rsi = v2652;

    // 0x182253401: mov rsi, rdx
    rsi = v2916;

    // 0x182253414: imul r8, rdi
    r8 = v3065;

    // 0x182253453: mov rsi, rdx
    rsi = v2916;

    // 0x182253466: imul r8, rdi
    r8 = v3146;

    // 0x182253470: mov r9, r15
    r9 = v3031;

    // 0x182253499: or rsi, r10
    rsi = v3212;

    // 0x18225350a: or rsi, r11
    rsi = v3395;

    // 0x182253528: mov rsi, rdx
    rsi = v2916;

    // 0x18225353b: imul r9, rdi
    r9 = v3452;

    // 0x182253585: mov rcx, rdx
    rcx = v2916;

    // 0x182253598: imul r9, rdi
    r9 = v3555;

    // 0x1822535a4: mov r11, qword ptr [rbp - 0x18]
    r11 = v2820;

    // 0x1822535a8: mov r10, r11
    r10 = v3584;

    // 0x1822535ab: shr r10, cl
    r10 = t3;

    // 0x1822535cf: mov r14, rax
    r14 = v2848;

    // 0x1822535e2: imul rcx, rdi
    rcx = v3645;

    // 0x1822535ec: mov rcx, r11
    rcx = v3584;

    // 0x1822535ef: mov edx, ecx
    rdx = t4;

    // 0x1822535f1: and edx, ebx
    rdx = t5;

    // 0x1822535f8: mov eax, ecx
    rax = t6;

    // 0x1822535fa: or eax, edi
    rax = t7;

    // 0x1822535fc: add edi, ecx
    rdi = t8;

    // 0x1822535fe: and edi, ebx
    rdi = t9;

    // 0x182253600: neg eax
    rax = t10;

    // 0x182253602: add eax, r11d
    rax = t11;

    // 0x182253605: add eax, 0x1ffff
    rax = t12;

    // 0x18225360a: mov r15, r11
    r15 = v3584;

    // 0x18225360d: and eax, ebx
    rax = t13;

    // 0x182253613: seta cl
    rcx = t14;

    // 0x18225361a: seta dl
    rdx = t15;

    // 0x18225361d: mov edi, ecx
    rdi = t16;

    // 0x18225361f: sub edi, edx
    rdi = t17;

    // 0x182253621: mov r9, rdi
    r9 = v3791;

    // 0x182253624: shl r9, 0x1a
    r9 = t18;

    // 0x182253628: or rax, r9
    rax = t19;

    // 0x18225362b: mov ebx, r15d
    rbx = t20;

    // 0x18225362e: shr ebx, 0x1a
    rbx = t21;

    // 0x182253631: add ecx, ebx
    rcx = t22;

    // 0x182253638: seta r9b
    r9 = t23;

    // 0x18225363e: mov r10d, edx
    r10 = t24;

    // 0x182253641: add r10d, ebx
    r10 = t25;

    // 0x182253644: sete dil
    rdi = t26;

    // 0x182253648: and edi, edx
    rdi = t27;

    // 0x18225364a: or edi, r9d
    rdi = t28;

    // 0x18225364f: sbb di, 0
    rdi = t29;

    // 0x182253653: and rax, r8
    rax = t30;

    // 0x182253656: neg edi
    rdi = t31;

    // 0x182253658: shl rdi, 0x34
    rdi = t32;

    // 0x18225365c: or rax, rdi
    rax = t33;

    // 0x182253669: mov r11, qword ptr [rbp - 0x20]
    r11 = v3003;

    // 0x18225366d: mov rdx, r11
    rdx = v3937;

    // 0x182253670: xor rdx, rdi
    rdx = v3935;

    // 0x182253677: mov rcx, rdx
    rcx = v3948;

    // 0x18225367e: mov r8, rdx
    r8 = v3948;

    // 0x182253695: mov r10, r11
    r10 = v3937;

    // 0x182253698: mov r12, r11
    r12 = v3937;

    // 0x18225369b: xor r10, r9
    r10 = v3984;

    // 0x1822536a2: mov rcx, r10
    rcx = v3997;

    // 0x1822536a9: mov rdx, r10
    rdx = v3997;

    // 0x1822536cb: mov r10, r11
    r10 = v3937;

    // 0x1822536ce: xor r10, r9
    r10 = v4048;

    // 0x1822536d5: mov rcx, r10
    rcx = v4059;

    // 0x1822536dc: mov r11, r10
    r11 = v4059;

    // 0x182253714: mov r10, r12
    r10 = v3988;

    // 0x182253717: xor r10, r9
    r10 = v4125;

    // 0x18225371e: mov rcx, r10
    rcx = v4136;

    // 0x182253725: mov r11, r10
    r11 = v4136;

    // 0x182253758: mov r9, r12
    r9 = v3988;

    // 0x18225375b: xor r9, r8
    r9 = v4208;

    // 0x182253762: mov rcx, r9
    rcx = v4219;

    // 0x182253769: mov r10, r9
    r10 = v4219;

    // 0x1822537c0: mov r8, r12
    r8 = v3988;

    // 0x1822537c3: xor r8, rdi
    r8 = v4328;

    // 0x1822537ca: mov rcx, r8
    rcx = v4339;

    // 0x1822537d1: mov rdx, r8
    rdx = v4339;

    // 0x1822537e8: mov r10, r12
    r10 = v3988;

    // 0x1822537eb: xor r10, r9
    r10 = v4375;

    // 0x1822537f2: mov rcx, r10
    rcx = v4386;

    // 0x1822537f9: mov r8, r10
    r8 = v4386;

    // 0x182253800: shr r8, cl
    r8 = v4401;

    // 0x18225381b: mov r9, r12
    r9 = v3988;

    // 0x18225381e: xor r9, rdi
    r9 = v4437;

    // 0x182253825: mov rcx, r9
    rcx = v4448;

    // 0x18225382c: mov r10, r9
    r10 = v4448;

    // 0x18225386e: sub rdi, rax
    rdi = v4533;

    // 0x182253871: imul rdi, r9
    rdi = v4535;

    // 0x182253885: mov r9, r12
    r9 = v3988;

    // 0x182253888: xor r9, r8
    r9 = v4556;

    // 0x18225388f: mov rcx, r9
    rcx = v4567;

    // 0x182253896: mov r10, r9
    r10 = v4567;

    // 0x1822538c1: mov r10, r8
    r10 = v4638;

    // 0x1822538d2: mov r9, r12
    r9 = v3988;

    // 0x1822538d5: xor r9, r8
    r9 = v4644;

    // 0x1822538dc: mov rcx, r9
    rcx = v4655;

    // 0x1822538e3: mov r11, r9
    r11 = v4655;

    // 0x182253902: add rdi, rax
    rdi = v4543;

    // 0x182253905: mov rax, r11
    rax = v4713;

    // 0x18225391c: add r11, rdi
    r11 = v4731;

    // 0x182253929: mov rax, r15
    rax = v3743;

    // 0x18225392c: xor rax, rsi
    rax = t34;

    // 0x18225392f: imul rax, rsi
    rax = t35;

    // 0x182253933: mov rcx, rax
    rcx = v4782;

    // 0x182253936: shr rcx, 0x3c
    rcx = t36;

    // 0x18225393a: mov rdx, rax
    rdx = v4782;

    // 0x18225393d: shr rdx, 0x20
    rdx = t37;

    // 0x182253941: shr rdx, cl
    rdx = t38;

    // 0x182253944: xor rdx, rax
    rdx = t39;

    // 0x182253951: mov r9, r15
    r9 = v3743;

    // 0x182253954: xor r9, rdi
    r9 = t40;

    // 0x182253957: imul r9, rdi
    r9 = t41;

    // 0x18225395b: mov rcx, r9
    rcx = v4829;

    // 0x18225395e: shr rcx, 0x3c
    rcx = t42;

    // 0x182253962: mov rax, r9
    rax = v4829;

    // 0x182253965: shr rax, 0x20
    rax = t43;

    // 0x182253969: shr rax, cl
    rax = t44;

    // 0x18225396c: imul rdx, rsi
    rdx = t45;

    // 0x182253970: xor rax, r9
    rax = t46;

    // 0x182253973: imul rax, rdi
    rax = t47;

    // 0x182253977: xor rdx, rax
    rdx = t48;

    // 0x182253984: mov rdi, r15
    rdi = v3743;

    // 0x182253987: xor rdi, rsi
    rdi = t49;

    // 0x18225398a: imul rdi, rsi
    rdi = t50;

    // 0x18225398e: mov rcx, rdi
    rcx = v4891;

    // 0x182253991: shr rcx, 0x3c
    rcx = t51;

    // 0x182253995: mov r9, rdi
    r9 = v4891;

    // 0x182253998: shr r9, 0x20
    r9 = t52;

    // 0x18225399c: shr r9, cl
    r9 = t53;

    // 0x1822539a9: xor rcx, rdx
    rcx = t54;

    // 0x1822539ac: mov r10, rcx
    r10 = v4922;

    // 0x1822539b3: xor r9, rdi
    r9 = t55;

    // 0x1822539b6: imul r9, rsi
    r9 = t56;

    // 0x1822539ba: xor r9, rax
    r9 = t57;

    // 0x1822539c7: xor rdx, r9
    rdx = t58;

    // 0x1822539ce: mov r8, r14
    r8 = v3633;

    // 0x1822539f5: mov rcx, r10
    rcx = v4929;

    // 0x1822539f8: or rcx, rdx
    rcx = t59;

    // 0x1822539fb: sete sil
    rsi = t60;

    // 0x182253a09: mov rdi, r15
    rdi = v3743;

    // 0x182253a0c: xor rdi, rdx
    rdi = t61;

    // 0x182253a0f: imul rdi, rdx
    rdi = t62;

    // 0x182253a13: mov rcx, rdi
    rcx = v5053;

    // 0x182253a16: shr rcx, 0x3c
    rcx = t63;

    // 0x182253a1a: mov r10, rdi
    r10 = v5053;

    // 0x182253a1d: shr r10, 0x20
    r10 = t64;

    // 0x182253a21: shr r10, cl
    r10 = t65;

    // 0x182253a24: xor r10, rdi
    r10 = t66;

    // 0x182253a27: imul r10, rdx
    r10 = t67;

    // 0x182253a2e: xor r10, rax
    r10 = t68;

    // 0x182253a3d: xor r12, r10
    r12 = t69;

    // 0x182253a40: sete cl
    rcx = t70;

    // 0x182253a43: mov r9, rcx
    r9 = v5123;

    // 0x182253a50: mov r10, r15
    r10 = v3743;

    // 0x182253a53: xor r10, rdi
    r10 = t71;

    // 0x182253a56: imul r10, rdi
    r10 = t72;

    // 0x182253a5a: mov rcx, r10
    rcx = v5138;

    // 0x182253a5d: shr rcx, 0x3c
    rcx = t73;

    // 0x182253a61: mov rdx, r10
    rdx = v5138;

    // 0x182253a64: shr rdx, 0x20
    rdx = t74;

    // 0x182253a68: shr rdx, cl
    rdx = t75;

    // 0x182253a76: xor rdx, r10
    rdx = t76;

    // 0x182253a79: imul rdx, rdi
    rdx = t77;

    // 0x182253a7d: xor rdx, rax
    rdx = t78;

    // 0x182253a80: sub rdx, r11
    rdx = t79;

    // 0x182253a83: sub rdx, r14
    rdx = v5205;

    // 0x182253a90: mov r15, qword ptr [rbp - 0x78]
    r15 = v2990;

    // 0x182253a94: mov r10, r15
    r10 = v5223;

    // 0x182253a97: xor r10, rsi
    r10 = t80;

    // 0x182253a9a: imul r10, rsi
    r10 = t81;

    // 0x182253a9e: mov rcx, r10
    rcx = v5234;

    // 0x182253aa1: shr rcx, 0x3c
    rcx = t82;

    // 0x182253aa5: mov rax, r10
    rax = v5234;

    // 0x182253aa8: shr rax, 0x20
    rax = t83;

    // 0x182253aac: shr rax, cl
    rax = t84;

    // 0x182253ab9: add rdi, rdx
    rdi = t85;

    // 0x182253abc: xor rax, r10
    rax = t86;

    // 0x182253abf: imul rax, rsi
    rax = t87;

    // 0x182253acd: mov rsi, r15
    rsi = v5223;

    // 0x182253ad0: xor rsi, rdx
    rsi = t88;

    // 0x182253ad3: imul rsi, rdx
    rsi = t89;

    // 0x182253ad7: mov rcx, rsi
    rcx = v5295;

    // 0x182253ada: shr rcx, 0x3c
    rcx = t90;

    // 0x182253ade: mov r10, rsi
    r10 = v5295;

    // 0x182253ae1: shr r10, 0x20
    r10 = t91;

    // 0x182253ae5: shr r10, cl
    r10 = t92;

    // 0x182253ae8: xor r10, rsi
    r10 = t93;

    // 0x182253aeb: imul r10, rdx
    r10 = t94;

    // 0x182253aef: xor r10, rax
    r10 = t95;

    // 0x182253afc: xor rsi, r10
    rsi = t96;

    // 0x182253b09: mov r10, r15
    r10 = v5223;

    // 0x182253b0c: xor r10, rdx
    r10 = t97;

    // 0x182253b0f: imul r10, rdx
    r10 = t98;

    // 0x182253b13: mov rcx, r10
    rcx = v5362;

    // 0x182253b16: shr rcx, 0x3c
    rcx = t99;

    // 0x182253b1a: mov rbx, r10
    rbx = v5362;

    // 0x182253b1d: shr rbx, 0x20
    rbx = t100;

    // 0x182253b21: shr rbx, cl
    rbx = t101;

    // 0x182253b24: xor rbx, r10
    rbx = t102;

    // 0x182253b27: imul rbx, rdx
    rbx = t103;

    // 0x182253b2b: xor rbx, rax
    rbx = t104;

    // 0x182253b38: xor rcx, rbx
    rcx = t105;

    // 0x182253b4d: add rdx, r11
    rdx = v4763;

    // 0x182253b69: or rcx, rsi
    rcx = t106;

    // 0x182253b6c: sete bl
    rbx = t107;

    // 0x182253b79: mov r9, r15
    r9 = v5223;

    // 0x182253b7c: xor r9, rsi
    r9 = t108;

    // 0x182253b7f: imul r9, rsi
    r9 = t109;

    // 0x182253b83: mov rcx, r9
    rcx = v5490;

    // 0x182253b86: shr rcx, 0x3c
    rcx = t110;

    // 0x182253b8a: mov r10, r9
    r10 = v5490;

    // 0x182253b8d: shr r10, 0x20
    r10 = t111;

    // 0x182253b91: shr r10, cl
    r10 = t112;

    // 0x182253b94: xor r10, r9
    r10 = t113;

    // 0x182253b97: imul r10, rsi
    r10 = t114;

    // 0x182253b9e: xor r10, rax
    r10 = t115;

    // 0x182253bb1: sete r9b
    r9 = t116;

    // 0x182253bbf: mov rsi, r15
    rsi = v5223;

    // 0x182253bc2: xor rsi, r10
    rsi = t117;

    // 0x182253bc5: imul rsi, r10
    rsi = t118;

    // 0x182253bc9: mov rcx, rsi
    rcx = v5574;

    // 0x182253bcc: shr rcx, 0x3c
    rcx = t119;

    // 0x182253bd0: mov r8, rsi
    r8 = v5574;

    // 0x182253bd3: shr r8, 0x20
    r8 = t120;

    // 0x182253bd7: shr r8, cl
    r8 = t121;

    // 0x182253be0: xor r8, rsi
    r8 = t122;

    // 0x182253be3: imul r8, r10
    r8 = t123;

    // 0x182253be7: xor r8, rax
    r8 = t124;

    // 0x182253bea: mov rax, r8
    rax = v5623;

    // 0x182253bed: sub rax, r11
    rax = t125;

    // 0x182253bf0: sub rax, r14
    rax = v5632;

    // 0x182253bf3: sub rax, rdi
    rax = v5640;

    // 0x182253bf6: sub rax, r13
    rax = v5648;

    // 0x182253c03: add rcx, rax
    rcx = t126;

    // 0x182253c0a: add rdx, r13
    rdx = v5674;

    // 0x182253c1e: add r10, rcx
    r10 = v5692;

    // 0x182253c21: or r12, qword ptr [rbp - 0x40]
    r12 = t127;

    // 0x182253c25: mov r13, qword ptr [rbp - 0x38]
    r13 = v3633;

    // 0x182253c2e: mov r14, qword ptr [rbp - 0x98]
    r14 = v2807;

    // 0x182253c35: mov rdx, r14
    rdx = v5725;

    // 0x182253c38: sub rdx, r15
    rdx = t128;

    // 0x182253c3b: mov rax, r9
    rax = v5605;

    // 0x182253c3e: mov r11, qword ptr [rbp - 0x30]
    r11 = v5453;

    // 0x182253c42: or rax, r11
    rax = v5739;

    // 0x182253c45: mov sil, byte ptr [rbp - 2]
    rsi = t129;

    // 0x182253c4c: or r12, qword ptr [rbp - 0x48]
    r12 = t130;

    // 0x182253c50: setne bl
    rbx = t131;

    // 0x182253c53: or bl, sil
    rbx = t132;

    // 0x182253c56: and bl, cl
    rbx = t133;

    // 0x182253c58: mov r12, qword ptr [rbp - 0x68]
    r12 = v2850;

    // 0x182253c60: movzx esi, bl
    rsi = t134;

    // 0x182253c63: or rsi, rax
    rsi = v5795;

    // 0x182253c66: imul rdx, rsi
    rdx = t135;

    // 0x182253c6a: add rdx, r15
    rdx = t136;

    // 0x182253c6d: mov rbx, r15
    rbx = v5223;

    // 0x182253c7f: mov rcx, r13
    rcx = v5719;

    // 0x182253c98: mov r15, qword ptr [rbp - 0x90]
    r15 = v3031;

    // 0x182253ca2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2820;

    // 0x182253ca6: sub rcx, r15
    rcx = v5873;

    // 0x182253ca9: imul rcx, rsi
    rcx = t137;

    // 0x182253cad: add rcx, r15
    rcx = v5883;

    // 0x182253cb5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2833;

    // 0x182253cbc: sub rcx, r15
    rcx = v5906;

    // 0x182253cc3: add rcx, r15
    rcx = v5866;

    // 0x182253cce: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2977;

    // 0x182253ce6: imul rcx, rsi
    rcx = t138;

    // 0x182253cea: add rcx, qword ptr [rbp - 0x88]
    rcx = t139;

    // 0x182253cf9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3003;

    // 0x182253cfd: sub rcx, rbx
    rcx = t140;

    // 0x182253d00: imul rcx, rsi
    rcx = t141;

    // 0x182253d04: add rcx, rbx
    rcx = t142;

    // 0x182253d07: mov r15, rcx
    r15 = v5996;

    // 0x182253d0a: mov rcx, rbx
    rcx = v5816;

    // 0x182253d0d: sub rcx, r14
    rcx = t143;

    // 0x182253d10: imul rcx, rsi
    rcx = t144;

    // 0x182253d14: add rcx, r14
    rcx = t145;

    // 0x182253d48: add rsi, rcx
    rsi = v6070;

    // 0x182253d61: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4684;

    // 0x182253d70: sub rdx, rcx
    rdx = v6117;

    // 0x182253d77: sub r8, rcx
    r8 = v5623;

    // 0x182253d7a: sub r8, rdx
    r8 = v6131;

    // 0x182253d87: add rsi, r8
    rsi = t146;

    // 0x182253d8e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2794;

    // 0x182253d92: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3016;

    // 0x182253d9c: add rdi, rcx
    rdi = v6165;

    // 0x182253d9f: add rdi, rdx
    rdi = v6173;

    // 0x182253daf: add rcx, rsi
    rcx = v6191;

    // 0x182253dba: mov rdx, rbx
    rdx = v6111;

    // 0x182253dbd: or rdx, qword ptr [rbp - 0x70]
    rdx = v4515;

    // 0x182253dc1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5169;

    // 0x182253dc5: or rdi, qword ptr [rbp - 0x50]
    rdi = v5014;

    // 0x182253dd3: imul rcx, rdx
    rcx = v6236;

    // 0x182253de8: imul rsi, rdx
    rsi = v6244;

    // 0x182253dfd: sub rsi, rdx
    rsi = v6252;

    // 0x182253e00: mov rdi, rsi
    rdi = v6270;

    // 0x182253e17: add rcx, rdx
    rcx = v6294;

    // 0x182253e1a: add rcx, rsi
    rcx = v6302;

    // 0x182253e34: pop rbp
    rbp = v2057;

    // 0x18221a1a8: mov rax, qword ptr [r12 + 0x198]
    rax = v6082;

    // 0x18221a1b0: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v6199;

    // 0x18221a1bf: mov rsp, r12
    rsp = v5780;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;

    // 0x18221a1f6: mov r12, rsp
    r12 = v7156;

    // 0x1822532eb: mov rbp, rsp
    rbp = v7248;

    // 0x1822532f5: mov rcx, r12
    rcx = v7165;

    // 0x1822532f8: mov rax, qword ptr [r12]
    rax = v7188;

    // 0x182253300: mov rax, qword ptr [r12 + 0x30]
    rax = v5808;

    // 0x18225330c: mov rax, qword ptr [r12 + 0x68]
    rax = v5887;

    // 0x18225332c: mov rax, qword ptr [rcx + 0x198]
    rax = v7209;

    // 0x182253333: mov r9, rcx
    r9 = v7270;

    // 0x182253389: mov rsi, rdx
    rsi = v7394;

    // 0x18225339f: imul r8, rdi
    r8 = v7414;

    // 0x1822533ad: mov rsi, qword ptr [r9 + 0x110]
    rsi = v5963;

    // 0x1822533bb: mov rsi, qword ptr [r9 + 0x168]
    rsi = v6020;

    // 0x1822533c6: mov rsi, qword ptr [r9 + 0x188]
    rsi = v6004;

    // 0x1822533e9: mov r15, qword ptr [rsi + rcx]
    r15 = v2850;

    // 0x182253401: mov rsi, rdx
    rsi = v7394;

    // 0x182253414: imul r8, rdi
    r8 = v7543;

    // 0x182253453: mov rsi, rdx
    rsi = v7394;

    // 0x182253466: imul r8, rdi
    r8 = v7624;

    // 0x182253470: mov r9, r15
    r9 = v7509;

    // 0x18225350a: or rsi, r11
    rsi = v7882;

    // 0x182253528: mov rsi, rdx
    rsi = v7394;

    // 0x18225353b: imul r9, rdi
    r9 = v7930;

    // 0x182253585: mov rcx, rdx
    rcx = v7394;

    // 0x182253598: imul r9, rdi
    r9 = v8033;

    // 0x1822535a4: mov r11, qword ptr [rbp - 0x18]
    r11 = v7298;

    // 0x1822535a8: mov r10, r11
    r10 = v8062;

    // 0x1822535ab: shr r10, cl
    r10 = t157;

    // 0x1822535cf: mov r14, rax
    r14 = v7326;

    // 0x1822535e2: imul rcx, rdi
    rcx = v8123;

    // 0x1822535ec: mov rcx, r11
    rcx = v8062;

    // 0x1822535ef: mov edx, ecx
    rdx = t158;

    // 0x1822535f1: and edx, ebx
    rdx = t159;

    // 0x1822535f8: mov eax, ecx
    rax = t160;

    // 0x1822535fa: or eax, edi
    rax = t161;

    // 0x1822535fc: add edi, ecx
    rdi = t162;

    // 0x1822535fe: and edi, ebx
    rdi = t163;

    // 0x182253600: neg eax
    rax = t164;

    // 0x182253602: add eax, r11d
    rax = t165;

    // 0x182253605: add eax, 0x1ffff
    rax = t166;

    // 0x18225360a: mov r15, r11
    r15 = v8062;

    // 0x18225360d: and eax, ebx
    rax = t167;

    // 0x182253613: seta cl
    rcx = t168;

    // 0x18225361a: seta dl
    rdx = t169;

    // 0x18225361d: mov edi, ecx
    rdi = t170;

    // 0x18225361f: sub edi, edx
    rdi = t171;

    // 0x182253621: mov r9, rdi
    r9 = v8269;

    // 0x182253624: shl r9, 0x1a
    r9 = t172;

    // 0x182253628: or rax, r9
    rax = t173;

    // 0x18225362b: mov ebx, r15d
    rbx = t174;

    // 0x18225362e: shr ebx, 0x1a
    rbx = t175;

    // 0x182253631: add ecx, ebx
    rcx = t176;

    // 0x182253638: seta r9b
    r9 = t177;

    // 0x18225363e: mov r10d, edx
    r10 = t178;

    // 0x182253641: add r10d, ebx
    r10 = t179;

    // 0x182253644: sete dil
    rdi = t180;

    // 0x182253648: and edi, edx
    rdi = t181;

    // 0x18225364a: or edi, r9d
    rdi = t182;

    // 0x18225364f: sbb di, 0
    rdi = t183;

    // 0x182253653: and rax, r8
    rax = t184;

    // 0x182253656: neg edi
    rdi = t185;

    // 0x182253658: shl rdi, 0x34
    rdi = t186;

    // 0x18225365c: or rax, rdi
    rax = t187;

    // 0x182253669: mov r11, qword ptr [rbp - 0x20]
    r11 = v7481;

    // 0x18225366d: mov rdx, r11
    rdx = v8415;

    // 0x182253670: xor rdx, rdi
    rdx = t188;

    // 0x182253673: imul rdx, rdi
    rdx = t189;

    // 0x182253677: mov rcx, rdx
    rcx = v8426;

    // 0x18225367a: shr rcx, 0x3c
    rcx = t190;

    // 0x18225367e: mov r8, rdx
    r8 = v8426;

    // 0x182253681: shr r8, 0x20
    r8 = t191;

    // 0x182253685: shr r8, cl
    r8 = t192;

    // 0x182253688: xor r8, rdx
    r8 = t193;

    // 0x182253695: mov r10, r11
    r10 = v8415;

    // 0x182253698: mov r12, r11
    r12 = v8415;

    // 0x18225369b: xor r10, r9
    r10 = t194;

    // 0x18225369e: imul r10, r9
    r10 = t195;

    // 0x1822536a2: mov rcx, r10
    rcx = v8475;

    // 0x1822536a5: shr rcx, 0x3c
    rcx = t196;

    // 0x1822536a9: mov rdx, r10
    rdx = v8475;

    // 0x1822536ac: shr rdx, 0x20
    rdx = t197;

    // 0x1822536b0: shr rdx, cl
    rdx = t198;

    // 0x1822536b3: imul r8, rdi
    r8 = t199;

    // 0x1822536b7: xor rdx, r10
    rdx = t200;

    // 0x1822536ba: imul rdx, r9
    rdx = t201;

    // 0x1822536be: xor r8, rdx
    r8 = t202;

    // 0x1822536cb: mov r10, r11
    r10 = v8415;

    // 0x1822536ce: xor r10, r9
    r10 = t203;

    // 0x1822536d1: imul r10, r9
    r10 = t204;

    // 0x1822536d5: mov rcx, r10
    rcx = v8537;

    // 0x1822536d8: shr rcx, 0x3c
    rcx = t205;

    // 0x1822536dc: mov r11, r10
    r11 = v8537;

    // 0x1822536df: shr r11, 0x20
    r11 = t206;

    // 0x1822536e3: shr r11, cl
    r11 = t207;

    // 0x1822536f0: add rdi, r8
    rdi = t208;

    // 0x1822536f3: xor r11, r10
    r11 = t209;

    // 0x1822536f6: imul r11, r9
    r11 = t210;

    // 0x1822536fa: xor r11, rdx
    r11 = t211;

    // 0x182253707: xor r8, r11
    r8 = t212;

    // 0x182253714: mov r10, r12
    r10 = v8466;

    // 0x182253717: xor r10, r9
    r10 = t213;

    // 0x18225371a: imul r10, r9
    r10 = t214;

    // 0x18225371e: mov rcx, r10
    rcx = v8614;

    // 0x182253721: shr rcx, 0x3c
    rcx = t215;

    // 0x182253725: mov r11, r10
    r11 = v8614;

    // 0x182253728: shr r11, 0x20
    r11 = t216;

    // 0x18225372c: shr r11, cl
    r11 = t217;

    // 0x18225372f: xor r11, r10
    r11 = t218;

    // 0x182253732: imul r11, r9
    r11 = t219;

    // 0x182253736: xor r11, rdx
    r11 = t220;

    // 0x182253743: xor rcx, r11
    rcx = t221;

    // 0x182253748: or rcx, r8
    rcx = t222;

    // 0x18225374b: sete bl
    rbx = t223;

    // 0x182253758: mov r9, r12
    r9 = v8466;

    // 0x18225375b: xor r9, r8
    r9 = t224;

    // 0x18225375e: imul r9, r8
    r9 = t225;

    // 0x182253762: mov rcx, r9
    rcx = v8697;

    // 0x182253765: shr rcx, 0x3c
    rcx = t226;

    // 0x182253769: mov r10, r9
    r10 = v8697;

    // 0x18225376c: shr r10, 0x20
    r10 = t227;

    // 0x182253770: shr r10, cl
    r10 = t228;

    // 0x182253781: xor r10, r9
    r10 = t229;

    // 0x182253784: imul r10, r8
    r10 = t230;

    // 0x182253788: xor r10, rdx
    r10 = t231;

    // 0x18225379a: sete al
    rax = t232;

    // 0x18225379d: and eax, ebx
    rax = t233;

    // 0x18225379f: imul rax, rdi
    rax = t234;

    // 0x1822537c0: mov r8, r12
    r8 = v8466;

    // 0x1822537c3: xor r8, rdi
    r8 = t235;

    // 0x1822537c6: imul r8, rdi
    r8 = t236;

    // 0x1822537ca: mov rcx, r8
    rcx = v8818;

    // 0x1822537cd: shr rcx, 0x3c
    rcx = t237;

    // 0x1822537d1: mov rdx, r8
    rdx = v8818;

    // 0x1822537d4: shr rdx, 0x20
    rdx = t238;

    // 0x1822537d8: shr rdx, cl
    rdx = t239;

    // 0x1822537db: xor rdx, r8
    rdx = t240;

    // 0x1822537e8: mov r10, r12
    r10 = v8466;

    // 0x1822537eb: xor r10, r9
    r10 = t241;

    // 0x1822537ee: imul r10, r9
    r10 = t242;

    // 0x1822537f2: mov rcx, r10
    rcx = v8865;

    // 0x1822537f5: shr rcx, 0x3c
    rcx = t243;

    // 0x1822537f9: mov r8, r10
    r8 = v8865;

    // 0x1822537fc: shr r8, 0x20
    r8 = t244;

    // 0x182253800: shr r8, cl
    r8 = t245;

    // 0x182253803: imul rdx, rdi
    rdx = t246;

    // 0x182253807: xor r8, r10
    r8 = t247;

    // 0x18225380a: imul r8, r9
    r8 = t248;

    // 0x18225380e: xor r8, rdx
    r8 = t249;

    // 0x18225381b: mov r9, r12
    r9 = v8466;

    // 0x18225381e: xor r9, rdi
    r9 = t250;

    // 0x182253821: imul r9, rdi
    r9 = t251;

    // 0x182253825: mov rcx, r9
    rcx = v8927;

    // 0x182253828: shr rcx, 0x3c
    rcx = t252;

    // 0x18225382c: mov r10, r9
    r10 = v8927;

    // 0x18225382f: shr r10, 0x20
    r10 = t253;

    // 0x182253833: shr r10, cl
    r10 = t254;

    // 0x182253840: xor rcx, r8
    rcx = t255;

    // 0x182253843: xor r10, r9
    r10 = t256;

    // 0x182253846: imul r10, rdi
    r10 = t257;

    // 0x18225384a: xor r10, rdx
    r10 = t258;

    // 0x182253857: xor r8, r10
    r8 = t259;

    // 0x18225386e: sub rdi, rax
    rdi = t260;

    // 0x182253875: or r8, rcx
    r8 = t261;

    // 0x182253878: sete bl
    rbx = t262;

    // 0x182253885: mov r9, r12
    r9 = v8466;

    // 0x182253888: xor r9, r8
    r9 = t263;

    // 0x18225388b: imul r9, r8
    r9 = t264;

    // 0x18225388f: mov rcx, r9
    rcx = v9046;

    // 0x182253892: shr rcx, 0x3c
    rcx = t265;

    // 0x182253896: mov r10, r9
    r10 = v9046;

    // 0x182253899: shr r10, 0x20
    r10 = t266;

    // 0x18225389d: shr r10, cl
    r10 = t267;

    // 0x1822538a0: xor r10, r9
    r10 = t268;

    // 0x1822538a3: imul r10, r8
    r10 = t269;

    // 0x1822538aa: xor r10, rdx
    r10 = t270;

    // 0x1822538bd: sete r8b
    r8 = t271;

    // 0x1822538c1: mov r10, r8
    r10 = v9117;

    // 0x1822538d2: mov r9, r12
    r9 = v8466;

    // 0x1822538d5: xor r9, r8
    r9 = t272;

    // 0x1822538d8: imul r9, r8
    r9 = t273;

    // 0x1822538dc: mov rcx, r9
    rcx = v9134;

    // 0x1822538df: shr rcx, 0x3c
    rcx = t274;

    // 0x1822538e3: mov r11, r9
    r11 = v9134;

    // 0x1822538e6: shr r11, 0x20
    r11 = t275;

    // 0x1822538ea: shr r11, cl
    r11 = t276;

    // 0x1822538f4: xor r11, r9
    r11 = t277;

    // 0x1822538f7: imul r11, r8
    r11 = t278;

    // 0x1822538fb: xor r11, rdx
    r11 = t279;

    // 0x182253902: add rdi, rax
    rdi = v8784;

    // 0x182253905: mov rax, r11
    rax = v9192;

    // 0x182253908: sub rax, rdi
    rax = t280;

    // 0x182253915: add r11, rax
    r11 = t281;

    // 0x18225391c: add r11, rdi
    r11 = v9210;

    // 0x182253929: mov rax, r15
    rax = v8221;

    // 0x18225392c: xor rax, rsi
    rax = t282;

    // 0x18225392f: imul rax, rsi
    rax = t283;

    // 0x182253933: mov rcx, rax
    rcx = v9261;

    // 0x182253936: shr rcx, 0x3c
    rcx = t284;

    // 0x18225393a: mov rdx, rax
    rdx = v9261;

    // 0x18225393d: shr rdx, 0x20
    rdx = t285;

    // 0x182253941: shr rdx, cl
    rdx = t286;

    // 0x182253944: xor rdx, rax
    rdx = t287;

    // 0x182253951: mov r9, r15
    r9 = v8221;

    // 0x182253954: xor r9, rdi
    r9 = t288;

    // 0x182253957: imul r9, rdi
    r9 = t289;

    // 0x18225395b: mov rcx, r9
    rcx = v9308;

    // 0x18225395e: shr rcx, 0x3c
    rcx = t290;

    // 0x182253962: mov rax, r9
    rax = v9308;

    // 0x182253965: shr rax, 0x20
    rax = t291;

    // 0x182253969: shr rax, cl
    rax = t292;

    // 0x18225396c: imul rdx, rsi
    rdx = t293;

    // 0x182253970: xor rax, r9
    rax = t294;

    // 0x182253973: imul rax, rdi
    rax = t295;

    // 0x182253977: xor rdx, rax
    rdx = t296;

    // 0x182253984: mov rdi, r15
    rdi = v8221;

    // 0x182253987: xor rdi, rsi
    rdi = t297;

    // 0x18225398a: imul rdi, rsi
    rdi = t298;

    // 0x18225398e: mov rcx, rdi
    rcx = v9370;

    // 0x182253991: shr rcx, 0x3c
    rcx = t299;

    // 0x182253995: mov r9, rdi
    r9 = v9370;

    // 0x182253998: shr r9, 0x20
    r9 = t300;

    // 0x18225399c: shr r9, cl
    r9 = t301;

    // 0x1822539a9: xor rcx, rdx
    rcx = t302;

    // 0x1822539ac: mov r10, rcx
    r10 = v9401;

    // 0x1822539b3: xor r9, rdi
    r9 = t303;

    // 0x1822539b6: imul r9, rsi
    r9 = t304;

    // 0x1822539ba: xor r9, rax
    r9 = t305;

    // 0x1822539c7: xor rdx, r9
    rdx = t306;

    // 0x1822539ce: mov r8, r14
    r8 = v8111;

    // 0x1822539e7: sub r14, r11
    r14 = t307;

    // 0x1822539f5: mov rcx, r10
    rcx = v9408;

    // 0x1822539f8: or rcx, rdx
    rcx = t308;

    // 0x1822539fb: sete sil
    rsi = t309;

    // 0x182253a09: mov rdi, r15
    rdi = v8221;

    // 0x182253a0c: xor rdi, rdx
    rdi = t310;

    // 0x182253a0f: imul rdi, rdx
    rdi = t311;

    // 0x182253a13: mov rcx, rdi
    rcx = v9532;

    // 0x182253a16: shr rcx, 0x3c
    rcx = t312;

    // 0x182253a1a: mov r10, rdi
    r10 = v9532;

    // 0x182253a1d: shr r10, 0x20
    r10 = t313;

    // 0x182253a21: shr r10, cl
    r10 = t314;

    // 0x182253a24: xor r10, rdi
    r10 = t315;

    // 0x182253a27: imul r10, rdx
    r10 = t316;

    // 0x182253a2e: xor r10, rax
    r10 = t317;

    // 0x182253a3d: xor r12, r10
    r12 = t318;

    // 0x182253a40: sete cl
    rcx = t319;

    // 0x182253a43: mov r9, rcx
    r9 = v9602;

    // 0x182253a50: mov r10, r15
    r10 = v8221;

    // 0x182253a53: xor r10, rdi
    r10 = t320;

    // 0x182253a56: imul r10, rdi
    r10 = t321;

    // 0x182253a5a: mov rcx, r10
    rcx = v9617;

    // 0x182253a5d: shr rcx, 0x3c
    rcx = t322;

    // 0x182253a61: mov rdx, r10
    rdx = v9617;

    // 0x182253a64: shr rdx, 0x20
    rdx = t323;

    // 0x182253a68: shr rdx, cl
    rdx = t324;

    // 0x182253a76: xor rdx, r10
    rdx = t325;

    // 0x182253a79: imul rdx, rdi
    rdx = t326;

    // 0x182253a7d: xor rdx, rax
    rdx = t327;

    // 0x182253a80: sub rdx, r11
    rdx = t328;

    // 0x182253a83: sub rdx, r14
    rdx = v9684;

    // 0x182253a90: mov r15, qword ptr [rbp - 0x78]
    r15 = v7468;

    // 0x182253a94: mov r10, r15
    r10 = v9702;

    // 0x182253a97: xor r10, rsi
    r10 = t329;

    // 0x182253a9a: imul r10, rsi
    r10 = t330;

    // 0x182253a9e: mov rcx, r10
    rcx = v9713;

    // 0x182253aa1: shr rcx, 0x3c
    rcx = t331;

    // 0x182253aa5: mov rax, r10
    rax = v9713;

    // 0x182253aa8: shr rax, 0x20
    rax = t332;

    // 0x182253aac: shr rax, cl
    rax = t333;

    // 0x182253ab9: add rdi, rdx
    rdi = t334;

    // 0x182253abc: xor rax, r10
    rax = t335;

    // 0x182253abf: imul rax, rsi
    rax = t336;

    // 0x182253acd: mov rsi, r15
    rsi = v9702;

    // 0x182253ad0: xor rsi, rdx
    rsi = t337;

    // 0x182253ad3: imul rsi, rdx
    rsi = t338;

    // 0x182253ad7: mov rcx, rsi
    rcx = v9774;

    // 0x182253ada: shr rcx, 0x3c
    rcx = t339;

    // 0x182253ade: mov r10, rsi
    r10 = v9774;

    // 0x182253ae1: shr r10, 0x20
    r10 = t340;

    // 0x182253ae5: shr r10, cl
    r10 = t341;

    // 0x182253ae8: xor r10, rsi
    r10 = t342;

    // 0x182253aeb: imul r10, rdx
    r10 = t343;

    // 0x182253aef: xor r10, rax
    r10 = t344;

    // 0x182253afc: xor rsi, r10
    rsi = t345;

    // 0x182253b09: mov r10, r15
    r10 = v9702;

    // 0x182253b0c: xor r10, rdx
    r10 = t346;

    // 0x182253b0f: imul r10, rdx
    r10 = t347;

    // 0x182253b13: mov rcx, r10
    rcx = v9841;

    // 0x182253b16: shr rcx, 0x3c
    rcx = t348;

    // 0x182253b1a: mov rbx, r10
    rbx = v9841;

    // 0x182253b1d: shr rbx, 0x20
    rbx = t349;

    // 0x182253b21: shr rbx, cl
    rbx = t350;

    // 0x182253b24: xor rbx, r10
    rbx = t351;

    // 0x182253b27: imul rbx, rdx
    rbx = t352;

    // 0x182253b2b: xor rbx, rax
    rbx = t353;

    // 0x182253b38: xor rcx, rbx
    rcx = t354;

    // 0x182253b4d: add rdx, r11
    rdx = v9242;

    // 0x182253b5a: sub r13, rdx
    r13 = t355;

    // 0x182253b69: or rcx, rsi
    rcx = t356;

    // 0x182253b6c: sete bl
    rbx = t357;

    // 0x182253b79: mov r9, r15
    r9 = v9702;

    // 0x182253b7c: xor r9, rsi
    r9 = t358;

    // 0x182253b7f: imul r9, rsi
    r9 = t359;

    // 0x182253b83: mov rcx, r9
    rcx = v9969;

    // 0x182253b86: shr rcx, 0x3c
    rcx = t360;

    // 0x182253b8a: mov r10, r9
    r10 = v9969;

    // 0x182253b8d: shr r10, 0x20
    r10 = t361;

    // 0x182253b91: shr r10, cl
    r10 = t362;

    // 0x182253b94: xor r10, r9
    r10 = t363;

    // 0x182253b97: imul r10, rsi
    r10 = t364;

    // 0x182253b9e: xor r10, rax
    r10 = t365;

    // 0x182253bb1: sete r9b
    r9 = t366;

    // 0x182253bbf: mov rsi, r15
    rsi = v9702;

    // 0x182253bc2: xor rsi, r10
    rsi = t367;

    // 0x182253bc5: imul rsi, r10
    rsi = t368;

    // 0x182253bc9: mov rcx, rsi
    rcx = v10053;

    // 0x182253bcc: shr rcx, 0x3c
    rcx = t369;

    // 0x182253bd0: mov r8, rsi
    r8 = v10053;

    // 0x182253bd3: shr r8, 0x20
    r8 = t370;

    // 0x182253bd7: shr r8, cl
    r8 = t371;

    // 0x182253be0: xor r8, rsi
    r8 = t372;

    // 0x182253be3: imul r8, r10
    r8 = t373;

    // 0x182253be7: xor r8, rax
    r8 = t374;

    // 0x182253bea: mov rax, r8
    rax = v10102;

    // 0x182253bed: sub rax, r11
    rax = t375;

    // 0x182253bf0: sub rax, r14
    rax = v10111;

    // 0x182253bf3: sub rax, rdi
    rax = v10119;

    // 0x182253bf6: sub rax, r13
    rax = v10127;

    // 0x182253c03: add rcx, rax
    rcx = t376;

    // 0x182253c06: add rdx, qword ptr [rbp - 0x28]
    rdx = t377;

    // 0x182253c0a: add rdx, r13
    rdx = v10153;

    // 0x182253c17: add r10, rdx
    r10 = t378;

    // 0x182253c1e: add r10, rcx
    r10 = v10171;

    // 0x182253c21: or r12, qword ptr [rbp - 0x40]
    r12 = t379;

    // 0x182253c25: mov r13, qword ptr [rbp - 0x38]
    r13 = v8111;

    // 0x182253c2e: mov r14, qword ptr [rbp - 0x98]
    r14 = v7285;

    // 0x182253c35: mov rdx, r14
    rdx = v10204;

    // 0x182253c38: sub rdx, r15
    rdx = t380;

    // 0x182253c3b: mov rax, r9
    rax = v10084;

    // 0x182253c3e: mov r11, qword ptr [rbp - 0x30]
    r11 = v9932;

    // 0x182253c42: or rax, r11
    rax = v10218;

    // 0x182253c45: mov sil, byte ptr [rbp - 2]
    rsi = t381;

    // 0x182253c4c: or r12, qword ptr [rbp - 0x48]
    r12 = t382;

    // 0x182253c50: setne bl
    rbx = t383;

    // 0x182253c53: or bl, sil
    rbx = t384;

    // 0x182253c56: and bl, cl
    rbx = t385;

    // 0x182253c58: mov r12, qword ptr [rbp - 0x68]
    r12 = v7328;

    // 0x182253c60: movzx esi, bl
    rsi = t386;

    // 0x182253c63: or rsi, rax
    rsi = v10274;

    // 0x182253c66: imul rdx, rsi
    rdx = t387;

    // 0x182253c6a: add rdx, r15
    rdx = t388;

    // 0x182253c6d: mov rbx, r15
    rbx = v9702;

    // 0x182253c7f: mov rcx, r13
    rcx = v10198;

    // 0x182253c98: mov r15, qword ptr [rbp - 0x90]
    r15 = v7509;

    // 0x182253ca2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7298;

    // 0x182253ca6: sub rcx, r15
    rcx = t389;

    // 0x182253ca9: imul rcx, rsi
    rcx = t390;

    // 0x182253cad: add rcx, r15
    rcx = t391;

    // 0x182253cb5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7311;

    // 0x182253cbf: imul rcx, rsi
    rcx = t392;

    // 0x182253cc3: add rcx, r15
    rcx = t393;

    // 0x182253cce: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7455;

    // 0x182253cd5: sub r15, qword ptr [rbp - 0x80]
    r15 = t394;

    // 0x182253ce3: add rcx, r15
    rcx = t395;

    // 0x182253ce6: imul rcx, rsi
    rcx = t396;

    // 0x182253cea: add rcx, qword ptr [rbp - 0x88]
    rcx = t397;

    // 0x182253cf9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7481;

    // 0x182253cfd: sub rcx, rbx
    rcx = t398;

    // 0x182253d00: imul rcx, rsi
    rcx = t399;

    // 0x182253d04: add rcx, rbx
    rcx = t400;

    // 0x182253d07: mov r15, rcx
    r15 = v10475;

    // 0x182253d0a: mov rcx, rbx
    rcx = v10295;

    // 0x182253d0d: sub rcx, r14
    rcx = t401;

    // 0x182253d10: imul rcx, rsi
    rcx = t402;

    // 0x182253d14: add rcx, r14
    rcx = t403;

    // 0x182253d48: add rsi, rcx
    rsi = v10549;

    // 0x182253d5d: add rcx, qword ptr [rbp - 0x60]
    rcx = t404;

    // 0x182253d61: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9163;

    // 0x182253d70: sub rdx, rcx
    rdx = v10596;

    // 0x182253d77: sub r8, rcx
    r8 = v10102;

    // 0x182253d7a: sub r8, rdx
    r8 = v10610;

    // 0x182253d87: add rsi, r8
    rsi = t405;

    // 0x182253d8e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7272;

    // 0x182253d92: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7494;

    // 0x182253d9c: add rdi, rcx
    rdi = v10644;

    // 0x182253d9f: add rdi, rdx
    rdi = v10652;

    // 0x182253daf: add rcx, rsi
    rcx = v10670;

    // 0x182253dba: mov rdx, rbx
    rdx = v10590;

    // 0x182253dbd: or rdx, qword ptr [rbp - 0x70]
    rdx = v8994;

    // 0x182253dc1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9648;

    // 0x182253dc5: or rdi, qword ptr [rbp - 0x50]
    rdi = v9493;

    // 0x182253df6: add rdx, rsi
    rdx = v10735;

    // 0x182253dfd: sub rsi, rdx
    rsi = v10731;

    // 0x182253e00: mov rdi, rsi
    rdi = v10749;

    // 0x182253e0d: add rsi, rdi
    rsi = v10759;

    // 0x182253e14: add rcx, r8
    rcx = v10642;

    // 0x182253e17: add rcx, rdx
    rcx = v10773;

    // 0x182253e1a: add rcx, rsi
    rcx = v10781;

    // 0x182253e2a: add rax, r10
    rax = t406;

    // 0x182253e34: pop rbp
    rbp = v6344;

    // 0x18221a2ed: mov rsp, r12
    rsp = v10259;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v10287;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v10366;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a24e: mov r10, qword ptr [rsp + 0x98]
    r10 = v10399;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = v10442;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v2048;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v10499;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v10483;

    // 0x18221a2fd: ret
    rsp = 0x7fff001ff060;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t414;
    *(uint8_t*)0x7fff001fee6e = t415;
    *(uint8_t*)0x7fff001fee6d = t416;
    *(uint8_t*)0x7fff001fee6c = t417;
    *(uint8_t*)0x7fff001fee6b = t418;
    *(uint8_t*)0x7fff001fee6a = t419;
    *(uint8_t*)0x7fff001fee69 = t420;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t421;
    *(uint8_t*)0x7fff001fee76 = t422;
    *(uint8_t*)0x7fff001fee75 = t423;
    *(uint8_t*)0x7fff001fee74 = t424;
    *(uint8_t*)0x7fff001fee73 = t425;
    *(uint8_t*)0x7fff001fee72 = t426;
    *(uint8_t*)0x7fff001fee71 = t427;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t428;
    *(uint8_t*)0x7fff001fee7e = t429;
    *(uint8_t*)0x7fff001fee7d = t430;
    *(uint8_t*)0x7fff001fee7c = t431;
    *(uint8_t*)0x7fff001fee7b = t432;
    *(uint8_t*)0x7fff001fee7a = t433;
    *(uint8_t*)0x7fff001fee79 = t434;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t435;
    *(uint8_t*)0x7fff001fee96 = t436;
    *(uint8_t*)0x7fff001fee95 = t437;
    *(uint8_t*)0x7fff001fee94 = t438;
    *(uint8_t*)0x7fff001fee93 = t439;
    *(uint8_t*)0x7fff001fee92 = t440;
    *(uint8_t*)0x7fff001fee91 = t441;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t442;
    *(uint8_t*)0x7fff001feeae = t443;
    *(uint8_t*)0x7fff001feead = t444;
    *(uint8_t*)0x7fff001feeac = t445;
    *(uint8_t*)0x7fff001feeab = t446;
    *(uint8_t*)0x7fff001feeaa = t447;
    *(uint8_t*)0x7fff001feea9 = t448;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t449;
    *(uint8_t*)0x7fff001fef1e = t450;
    *(uint8_t*)0x7fff001fef1d = t451;
    *(uint8_t*)0x7fff001fef1c = t452;
    *(uint8_t*)0x7fff001fef1b = t453;
    *(uint8_t*)0x7fff001fef1a = t454;
    *(uint8_t*)0x7fff001fef19 = t455;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t456;
    *(uint8_t*)0x7fff001fef5e = t457;
    *(uint8_t*)0x7fff001fef5d = t458;
    *(uint8_t*)0x7fff001fef5c = t459;
    *(uint8_t*)0x7fff001fef5b = t460;
    *(uint8_t*)0x7fff001fef5a = t461;
    *(uint8_t*)0x7fff001fef59 = t462;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t463;
    *(uint8_t*)0x7fff001fef76 = t464;
    *(uint8_t*)0x7fff001fef75 = t465;
    *(uint8_t*)0x7fff001fef74 = t466;
    *(uint8_t*)0x7fff001fef73 = t467;
    *(uint8_t*)0x7fff001fef72 = t468;
    *(uint8_t*)0x7fff001fef71 = t469;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t470;
    *(uint8_t*)0x7fff001fefa6 = t471;
    *(uint8_t*)0x7fff001fefa5 = t472;
    *(uint8_t*)0x7fff001fefa4 = t473;
    *(uint8_t*)0x7fff001fefa3 = t474;
    *(uint8_t*)0x7fff001fefa2 = t475;
    *(uint8_t*)0x7fff001fefa1 = t476;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t477;
    *(uint8_t*)0x7fff001fefae = t478;
    *(uint8_t*)0x7fff001fefad = t479;
    *(uint8_t*)0x7fff001fefac = t480;
    *(uint8_t*)0x7fff001fefab = t481;
    *(uint8_t*)0x7fff001fefaa = t482;
    *(uint8_t*)0x7fff001fefa9 = t483;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221dd6d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822b1231: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822b1242: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822532ea: push rbp
    *(uint8_t*)0x7fff001fee37 = t463;
    *(uint8_t*)0x7fff001fee36 = t464;
    *(uint8_t*)0x7fff001fee35 = t465;
    *(uint8_t*)0x7fff001fee34 = t466;
    *(uint8_t*)0x7fff001fee33 = t467;
    *(uint8_t*)0x7fff001fee32 = t468;
    *(uint8_t*)0x7fff001fee31 = t469;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822532fc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x182253305: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t484;
    *(uint8_t*)0x7fff001fed9e = t485;
    *(uint8_t*)0x7fff001fed9d = t486;
    *(uint8_t*)0x7fff001fed9c = t487;
    *(uint8_t*)0x7fff001fed9b = t488;
    *(uint8_t*)0x7fff001fed9a = t489;
    *(uint8_t*)0x7fff001fed99 = t490;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x182253311: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t491;
    *(uint8_t*)0x7fff001fee1e = t492;
    *(uint8_t*)0x7fff001fee1d = t493;
    *(uint8_t*)0x7fff001fee1c = t494;
    *(uint8_t*)0x7fff001fee1b = t495;
    *(uint8_t*)0x7fff001fee1a = t496;
    *(uint8_t*)0x7fff001fee19 = t497;
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x18225331d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2833;

    // 0x18225334d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x7c5a57b6f82d2d8e;

    // 0x182253362: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xddbf0eb6e583391e;

    // 0x182253373: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xddbf0eb6e583391d;

    // 0x1822533a9: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2850;

    // 0x1822533b4: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2977;

    // 0x1822533c2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t498;
    *(uint8_t*)0x7fff001fedbe = t499;
    *(uint8_t*)0x7fff001fedbd = t500;
    *(uint8_t*)0x7fff001fedbc = t501;
    *(uint8_t*)0x7fff001fedbb = t502;
    *(uint8_t*)0x7fff001fedba = t503;
    *(uint8_t*)0x7fff001fedb9 = t504;
    *(uint64_t*)0x7fff001fedb8 = v2990;

    // 0x1822533cd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3003;

    // 0x1822533d8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xbd;
    *(uint64_t*)0x7fff001fed80 = v3016;

    // 0x1822533ed: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3031;

    // 0x182253442: mov qword ptr [rsi + rcx], r8
    *(uint64_t*)0x7fff001fed78 = v3104;

    // 0x1822534b9: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x1822534d0: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1822534dd: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x1822534ee: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x182253517: mov qword ptr [r9 + rcx], rsi
    *(uint64_t*)0x7fff001fed78 = v3411;

    // 0x182253552: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x14;
    *(uint8_t*)0x7fff001fedb6 = 0x3f;
    *(uint8_t*)0x7fff001fedb5 = 0x46;
    *(uint8_t*)0x7fff001fedb4 = 0xc8;
    *(uint8_t*)0x7fff001fedb3 = 0xa7;
    *(uint8_t*)0x7fff001fedb2 = 0x40;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v3482;

    // 0x182253563: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x25;
    *(uint8_t*)0x7fff001fedae = 0x7b;
    *(uint8_t*)0x7fff001fedad = 0xb8;
    *(uint8_t*)0x7fff001fedac = 0xd7;
    *(uint8_t*)0x7fff001fedab = 0xc7;
    *(uint8_t*)0x7fff001fedaa = 0x93;
    *(uint8_t*)0x7fff001feda9 = 0xdb;
    *(uint64_t*)0x7fff001feda8 = v3502;

    // 0x182253574: mov qword ptr [rsi + rcx], r9
    *(uint64_t*)0x7fff001fed78 = v3502;

    // 0x1822535be: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001fed7f = t505;
    *(uint8_t*)0x7fff001fed7e = t506;
    *(uint8_t*)0x7fff001fed7d = t507;
    *(uint8_t*)0x7fff001fed7c = t508;
    *(uint8_t*)0x7fff001fed7b = t509;
    *(uint8_t*)0x7fff001fed7a = t510;
    *(uint8_t*)0x7fff001fed79 = t511;
    *(uint64_t*)0x7fff001fed78 = v3588;

    // 0x1822535ef: mov edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1822535f1: and edx, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x1822535f8: mov eax, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1822535fa: or eax, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1822535fc: add edi, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1822535fe: and edi, ebx
    *(bytes<0>*)<sym> = t516;

    // 0x182253600: neg eax
    *(bytes<0>*)<sym> = t517;

    // 0x182253602: add eax, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x182253605: add eax, 0x1ffff
    *(bytes<0>*)<sym> = t519;

    // 0x18225360d: and eax, ebx
    *(bytes<0>*)<sym> = t520;

    // 0x182253611: cmp edx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x182253618: cmp eax, edi
    *(bytes<0>*)<sym> = t522;

    // 0x18225361d: mov edi, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x18225361f: sub edi, edx
    *(bytes<0>*)<sym> = t524;

    // 0x18225362b: mov ebx, r15d
    *(bytes<0>*)<sym> = t525;

    // 0x18225362e: shr ebx, 0x1a
    *(bytes<0>*)<sym> = t526;

    // 0x182253631: add ecx, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x182253636: cmp edi, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x18225363e: mov r10d, edx
    *(bytes<0>*)<sym> = t529;

    // 0x182253641: add r10d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x182253648: and edi, edx
    *(bytes<0>*)<sym> = t531;

    // 0x18225364a: or edi, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x18225364d: cmp ecx, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x182253656: neg edi
    *(bytes<0>*)<sym> = t534;

    // 0x18225377d: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fed7f = t535;
    *(uint8_t*)0x7fff001fed7e = t536;
    *(uint8_t*)0x7fff001fed7d = t537;
    *(uint8_t*)0x7fff001fed7c = t538;
    *(uint8_t*)0x7fff001fed7b = t539;
    *(uint8_t*)0x7fff001fed7a = t540;
    *(uint8_t*)0x7fff001fed79 = t541;
    *(uint64_t*)0x7fff001fed78 = v3928;

    // 0x182253797: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65ac855cd32e350a;

    // 0x1822537af: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x140973b470529408;

    // 0x182253860: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4515;

    // 0x1822538ba: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe08c89fa492ddc40;

    // 0x1822538f0: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4684;

    // 0x1822538fe: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4713;

    // 0x1822539af: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t542;
    *(uint8_t*)0x7fff001fedf6 = t543;
    *(uint8_t*)0x7fff001fedf5 = t544;
    *(uint8_t*)0x7fff001fedf4 = t545;
    *(uint8_t*)0x7fff001fedf3 = t546;
    *(uint8_t*)0x7fff001fedf2 = t547;
    *(uint8_t*)0x7fff001fedf1 = t548;
    *(uint64_t*)0x7fff001fedf0 = v4922;

    // 0x1822539ca: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t549;
    *(uint8_t*)0x7fff001fedee = t550;
    *(uint8_t*)0x7fff001feded = t551;
    *(uint8_t*)0x7fff001fedec = t552;
    *(uint8_t*)0x7fff001fedeb = t553;
    *(uint8_t*)0x7fff001fedea = t554;
    *(uint8_t*)0x7fff001fede9 = t555;
    *(uint64_t*)0x7fff001fede8 = v4962;

    // 0x1822539d1: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3633;

    // 0x1822539ed: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5014;

    // 0x182253a72: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5169;

    // 0x182253b61: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5453;

    // 0x182253bae: cmp r10, rcx
    *(bytes<0>*)<sym> = t556;

    // 0x182253c5c: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v5704;

    // 0x182253c60: movzx esi, bl
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x182253c70: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t559;
    *(uint8_t*)0x7fff001fee76 = t560;
    *(uint8_t*)0x7fff001fee75 = t561;
    *(uint8_t*)0x7fff001fee74 = t562;
    *(uint8_t*)0x7fff001fee73 = t563;
    *(uint8_t*)0x7fff001fee72 = t564;
    *(uint8_t*)0x7fff001fee71 = t565;
    *(uint64_t*)0x7fff001fee70 = v5808;

    // 0x182253cb0: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = t566;
    *(uint8_t*)0x7fff001feeae = t567;
    *(uint8_t*)0x7fff001feead = t568;
    *(uint8_t*)0x7fff001feeac = t569;
    *(uint8_t*)0x7fff001feeab = t570;
    *(uint8_t*)0x7fff001feeaa = t571;
    *(uint8_t*)0x7fff001feea9 = t572;
    *(uint64_t*)0x7fff001feea8 = v5887;

    // 0x182253cc6: mov qword ptr [r12 + 0x90], rcx
    *(uint64_t*)0x7fff001feed0 = v5920;

    // 0x182253cf1: mov qword ptr [r12 + 0x110], rcx
    *(uint8_t*)0x7fff001fef57 = t573;
    *(uint8_t*)0x7fff001fef56 = t574;
    *(uint8_t*)0x7fff001fef55 = t575;
    *(uint8_t*)0x7fff001fef54 = t576;
    *(uint8_t*)0x7fff001fef53 = t577;
    *(uint8_t*)0x7fff001fef52 = t578;
    *(uint8_t*)0x7fff001fef51 = t579;
    *(uint64_t*)0x7fff001fef50 = v5963;

    // 0x182253d17: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t580;
    *(uint8_t*)0x7fff001fefae = t581;
    *(uint8_t*)0x7fff001fefad = t582;
    *(uint8_t*)0x7fff001fefac = t583;
    *(uint8_t*)0x7fff001fefab = t584;
    *(uint8_t*)0x7fff001fefaa = t585;
    *(uint8_t*)0x7fff001fefa9 = t586;
    *(uint64_t*)0x7fff001fefa8 = v6020;

    // 0x182253d1f: mov qword ptr [r12 + 0x188], r15
    *(uint8_t*)0x7fff001fefcf = t587;
    *(uint8_t*)0x7fff001fefce = t588;
    *(uint8_t*)0x7fff001fefcd = t589;
    *(uint8_t*)0x7fff001fefcc = t590;
    *(uint8_t*)0x7fff001fefcb = t591;
    *(uint8_t*)0x7fff001fefca = t592;
    *(uint8_t*)0x7fff001fefc9 = t593;
    *(uint64_t*)0x7fff001fefc8 = v6004;

    // 0x182253d4b: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6082;

    // 0x182253db2: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6199;

    // 0x18221a1c6: test rax, rax
    *(bytes<0>*)<sym> = v6348;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x7f;
    *(uint8_t*)0x7fff001ff02a = 0xff;
    *(uint8_t*)0x7fff001ff029 = 0xbd;
    *(uint128_t*)0x7fff001ff028 = 0x58000000017fffbd3d;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t594;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v6040;
    *(uint8_t*)0x7fff001ff026 = v6041;
    *(uint8_t*)0x7fff001ff025 = v6042;
    *(uint8_t*)0x7fff001ff024 = v6043;
    *(uint8_t*)0x7fff001ff023 = v6044;
    *(uint8_t*)0x7fff001ff022 = v6045;
    *(uint8_t*)0x7fff001ff021 = v6046;
    *(uint8_t*)0x7fff001ff01f = v2588;
    *(uint8_t*)0x7fff001ff01e = v2589;
    *(uint8_t*)0x7fff001ff01d = v2590;
    *(uint8_t*)0x7fff001ff01c = v2591;
    *(uint8_t*)0x7fff001ff01b = v2592;
    *(uint8_t*)0x7fff001ff01a = v2593;
    *(uint8_t*)0x7fff001ff019 = v2594;
    *(uint128_t*)0x7fff001ff018 = v6404;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t595;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v6029;
    *(uint8_t*)0x7fff001ff006 = v6030;
    *(uint8_t*)0x7fff001ff005 = v6031;
    *(uint8_t*)0x7fff001ff004 = v6032;
    *(uint8_t*)0x7fff001ff003 = v6033;
    *(uint8_t*)0x7fff001ff002 = v6034;
    *(uint8_t*)0x7fff001ff001 = v6035;
    *(uint8_t*)0x7fff001fefff = v2520;
    *(uint8_t*)0x7fff001feffe = v2521;
    *(uint8_t*)0x7fff001feffd = v2522;
    *(uint8_t*)0x7fff001feffc = v2523;
    *(uint8_t*)0x7fff001feffb = v2524;
    *(uint8_t*)0x7fff001feffa = v2525;
    *(uint8_t*)0x7fff001feff9 = v2526;
    *(uint128_t*)0x7fff001feff8 = v6465;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x7fff001ff0000000000000000000;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2462;
    *(uint8_t*)0x7fff001fefd6 = v2463;
    *(uint8_t*)0x7fff001fefd5 = v2464;
    *(uint8_t*)0x7fff001fefd4 = v2465;
    *(uint8_t*)0x7fff001fefd3 = v2466;
    *(uint8_t*)0x7fff001fefd2 = v2467;
    *(uint8_t*)0x7fff001fefd1 = v2468;
    *(uint8_t*)0x7fff001fefcf = v2443;
    *(uint8_t*)0x7fff001fefce = v2444;
    *(uint8_t*)0x7fff001fefcd = v2445;
    *(uint8_t*)0x7fff001fefcc = v2446;
    *(uint8_t*)0x7fff001fefcb = v2447;
    *(uint8_t*)0x7fff001fefca = v2448;
    *(uint8_t*)0x7fff001fefc9 = v2449;
    *(uint128_t*)0x7fff001fefc8 = v6556;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2413;
    *(uint8_t*)0x7fff001fefb6 = v2414;
    *(uint8_t*)0x7fff001fefb5 = v2415;
    *(uint8_t*)0x7fff001fefb4 = v2416;
    *(uint8_t*)0x7fff001fefb3 = v2417;
    *(uint8_t*)0x7fff001fefb2 = v2418;
    *(uint8_t*)0x7fff001fefb1 = v2419;
    *(uint8_t*)0x7fff001fefaf = v5972;
    *(uint8_t*)0x7fff001fefae = v5973;
    *(uint8_t*)0x7fff001fefad = v5974;
    *(uint8_t*)0x7fff001fefac = v5975;
    *(uint8_t*)0x7fff001fefab = v5976;
    *(uint8_t*)0x7fff001fefaa = v5977;
    *(uint8_t*)0x7fff001fefa9 = v5978;
    *(uint128_t*)0x7fff001fefa8 = v6617;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2334;
    *(uint8_t*)0x7fff001fef76 = v2335;
    *(uint8_t*)0x7fff001fef75 = v2336;
    *(uint8_t*)0x7fff001fef74 = v2337;
    *(uint8_t*)0x7fff001fef73 = v2338;
    *(uint8_t*)0x7fff001fef72 = v2339;
    *(uint8_t*)0x7fff001fef71 = v2340;
    *(uint8_t*)0x7fff001fef6f = v2315;
    *(uint8_t*)0x7fff001fef6e = v2316;
    *(uint8_t*)0x7fff001fef6d = v2317;
    *(uint8_t*)0x7fff001fef6c = v2318;
    *(uint8_t*)0x7fff001fef6b = v2319;
    *(uint8_t*)0x7fff001fef6a = v2320;
    *(uint8_t*)0x7fff001fef69 = v2321;
    *(uint128_t*)0x7fff001fef68 = v6738;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v5896;
    *(uint8_t*)0x7fff001fef06 = v5897;
    *(uint8_t*)0x7fff001fef05 = v5898;
    *(uint8_t*)0x7fff001fef04 = v5899;
    *(uint8_t*)0x7fff001fef03 = v5900;
    *(uint8_t*)0x7fff001fef02 = v5901;
    *(uint8_t*)0x7fff001fef01 = v5902;
    *(uint8_t*)0x7fff001feeff = v2179;
    *(uint8_t*)0x7fff001feefe = v2180;
    *(uint8_t*)0x7fff001feefd = v2181;
    *(uint8_t*)0x7fff001feefc = v2182;
    *(uint8_t*)0x7fff001feefb = v2183;
    *(uint8_t*)0x7fff001feefa = v2184;
    *(uint8_t*)0x7fff001feef9 = v2185;
    *(uint128_t*)0x7fff001feef8 = v6949;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2187;
    *(uint8_t*)0x7fff001feef6 = v2188;
    *(uint8_t*)0x7fff001feef5 = v2189;
    *(uint8_t*)0x7fff001feef4 = v2190;
    *(uint8_t*)0x7fff001feef3 = v2191;
    *(uint8_t*)0x7fff001feef2 = v2192;
    *(uint8_t*)0x7fff001feef1 = v2193;
    *(uint8_t*)0x7fff001feef0 = v2194;
    *(uint8_t*)0x7fff001feeef = v2168;
    *(uint8_t*)0x7fff001feeee = v2169;
    *(uint8_t*)0x7fff001feeed = v2170;
    *(uint8_t*)0x7fff001feeec = v2171;
    *(uint8_t*)0x7fff001feeeb = v2172;
    *(uint8_t*)0x7fff001feeea = v2173;
    *(uint8_t*)0x7fff001feee9 = v2174;
    *(uint128_t*)0x7fff001feee8 = v6980;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t601;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2138;
    *(uint8_t*)0x7fff001feed6 = v2139;
    *(uint8_t*)0x7fff001feed5 = v2140;
    *(uint8_t*)0x7fff001feed4 = v2141;
    *(uint8_t*)0x7fff001feed3 = v2142;
    *(uint8_t*)0x7fff001feed2 = v2143;
    *(uint8_t*)0x7fff001feed1 = v2144;
    *(uint8_t*)0x7fff001feecf = v5819;
    *(uint8_t*)0x7fff001feece = v5820;
    *(uint8_t*)0x7fff001feecd = v5821;
    *(uint8_t*)0x7fff001feecc = v5822;
    *(uint8_t*)0x7fff001feecb = v5823;
    *(uint8_t*)0x7fff001feeca = v5824;
    *(uint8_t*)0x7fff001feec9 = v5825;
    *(uint128_t*)0x7fff001feec8 = v7041;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2116;
    *(uint8_t*)0x7fff001feec6 = v2117;
    *(uint8_t*)0x7fff001feec5 = v2118;
    *(uint8_t*)0x7fff001feec4 = v2119;
    *(uint8_t*)0x7fff001feec3 = v2120;
    *(uint8_t*)0x7fff001feec2 = v2121;
    *(uint8_t*)0x7fff001feec1 = v2122;
    *(uint8_t*)0x7fff001feebf = v2097;
    *(uint8_t*)0x7fff001feebe = v2098;
    *(uint8_t*)0x7fff001feebd = v2099;
    *(uint8_t*)0x7fff001feebc = v2100;
    *(uint8_t*)0x7fff001feebb = v2101;
    *(uint8_t*)0x7fff001feeba = v2102;
    *(uint8_t*)0x7fff001feeb9 = v2103;
    *(uint128_t*)0x7fff001feeb8 = v7072;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x60;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x4;
    *(uint128_t*)0x7fff001feea8 = 0x600000000400;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t603;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2075;
    *(uint8_t*)0x7fff001feea6 = v2076;
    *(uint8_t*)0x7fff001feea5 = v2077;
    *(uint8_t*)0x7fff001feea4 = v2078;
    *(uint8_t*)0x7fff001feea3 = v2079;
    *(uint8_t*)0x7fff001feea2 = v2080;
    *(uint8_t*)0x7fff001feea1 = v2081;
    *(uint8_t*)0x7fff001feea0 = v2082;
    *(uint8_t*)0x7fff001fee9f = v5783;
    *(uint8_t*)0x7fff001fee9e = v5784;
    *(uint8_t*)0x7fff001fee9d = v5785;
    *(uint8_t*)0x7fff001fee9c = v5786;
    *(uint8_t*)0x7fff001fee9b = v5787;
    *(uint8_t*)0x7fff001fee9a = v5788;
    *(uint8_t*)0x7fff001fee99 = v5789;
    *(uint128_t*)0x7fff001fee98 = v7133;

    // 0x1822c8225: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v7188;

    // 0x1822c8236: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff030 = v7209;

    // 0x1822532ea: push rbp
    *(uint8_t*)0x7fff001fee87 = t604;
    *(uint8_t*)0x7fff001fee86 = t605;
    *(uint8_t*)0x7fff001fee85 = t606;
    *(uint8_t*)0x7fff001fee84 = t607;
    *(uint8_t*)0x7fff001fee83 = t608;
    *(uint8_t*)0x7fff001fee82 = t609;
    *(uint8_t*)0x7fff001fee81 = t610;
    *(uint64_t*)0x7fff001fee80 = v6344;

    // 0x1822532fc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = 0xdd;
    *(uint8_t*)0x7fff001fee5e = 0x2d;
    *(uint8_t*)0x7fff001fee5d = 0xbf;
    *(uint8_t*)0x7fff001fee5c = 0x35;
    *(uint8_t*)0x7fff001fee5b = 0x1c;
    *(uint8_t*)0x7fff001fee5a = 0xab;
    *(uint8_t*)0x7fff001fee59 = 0xe;
    *(uint64_t*)0x7fff001fee58 = v7272;

    // 0x182253305: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fedef = t611;
    *(uint8_t*)0x7fff001fedee = t612;
    *(uint8_t*)0x7fff001feded = t613;
    *(uint8_t*)0x7fff001fedec = t614;
    *(uint8_t*)0x7fff001fedeb = t615;
    *(uint8_t*)0x7fff001fedea = t616;
    *(uint8_t*)0x7fff001fede9 = t617;
    *(uint64_t*)0x7fff001fede8 = v7285;

    // 0x182253311: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t618;
    *(uint8_t*)0x7fff001fee6e = t619;
    *(uint8_t*)0x7fff001fee6d = t620;
    *(uint8_t*)0x7fff001fee6c = t621;
    *(uint8_t*)0x7fff001fee6b = t622;
    *(uint8_t*)0x7fff001fee6a = t623;
    *(uint8_t*)0x7fff001fee69 = t624;
    *(uint64_t*)0x7fff001fee68 = v7298;

    // 0x18225331d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7311;

    // 0x18225334d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x5982abfebcc10720;

    // 0x182253354: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee7f = 0x0;

    // 0x182253362: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xbae762feaa1712b0;

    // 0x182253373: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xbae762feaa1712af;

    // 0x182253379: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee7e = 0x1;

    // 0x1822533a9: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v7328;

    // 0x1822533b4: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fede7 = t625;
    *(uint8_t*)0x7fff001fede6 = t626;
    *(uint8_t*)0x7fff001fede5 = t627;
    *(uint8_t*)0x7fff001fede4 = t628;
    *(uint8_t*)0x7fff001fede3 = t629;
    *(uint8_t*)0x7fff001fede2 = t630;
    *(uint8_t*)0x7fff001fede1 = t631;
    *(uint64_t*)0x7fff001fede0 = v7455;

    // 0x1822533c2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fee0f = t632;
    *(uint8_t*)0x7fff001fee0e = t633;
    *(uint8_t*)0x7fff001fee0d = t634;
    *(uint8_t*)0x7fff001fee0c = t635;
    *(uint8_t*)0x7fff001fee0b = t636;
    *(uint8_t*)0x7fff001fee0a = t637;
    *(uint8_t*)0x7fff001fee09 = t638;
    *(uint64_t*)0x7fff001fee08 = v7468;

    // 0x1822533cd: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t639;
    *(uint8_t*)0x7fff001fee66 = t640;
    *(uint8_t*)0x7fff001fee65 = t641;
    *(uint8_t*)0x7fff001fee64 = t642;
    *(uint8_t*)0x7fff001fee63 = t643;
    *(uint8_t*)0x7fff001fee62 = t644;
    *(uint8_t*)0x7fff001fee61 = t645;
    *(uint64_t*)0x7fff001fee60 = v7481;

    // 0x1822533d8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xbd;
    *(uint64_t*)0x7fff001fedd0 = v7494;

    // 0x1822533ed: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v7509;

    // 0x182253442: mov qword ptr [rsi + rcx], r8
    *(uint64_t*)0x7fff001fedc8 = v7582;

    // 0x1822534b9: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1822534d0: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xff800000;

    // 0x1822534dd: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x800000;

    // 0x1822534ee: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x800000;

    // 0x182253517: mov qword ptr [r9 + rcx], rsi
    *(uint64_t*)0x7fff001fedc8 = v7889;

    // 0x182253552: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fee07 = 0x73;
    *(uint8_t*)0x7fff001fee06 = 0xe7;
    *(uint8_t*)0x7fff001fee05 = 0x3a;
    *(uint8_t*)0x7fff001fee04 = 0x90;
    *(uint8_t*)0x7fff001fee03 = 0x63;
    *(uint8_t*)0x7fff001fee02 = 0xac;
    *(uint8_t*)0x7fff001fee01 = 0xa2;
    *(uint64_t*)0x7fff001fee00 = v7960;

    // 0x182253563: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedff = 0x85;
    *(uint8_t*)0x7fff001fedfe = 0x23;
    *(uint8_t*)0x7fff001fedfd = 0xac;
    *(uint8_t*)0x7fff001fedfc = 0x9f;
    *(uint8_t*)0x7fff001fedfb = 0x83;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7980;

    // 0x182253574: mov qword ptr [rsi + rcx], r9
    *(uint64_t*)0x7fff001fedc8 = v7980;

    // 0x1822535be: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001fedcf = t646;
    *(uint8_t*)0x7fff001fedce = t647;
    *(uint8_t*)0x7fff001fedcd = t648;
    *(uint8_t*)0x7fff001fedcc = t649;
    *(uint8_t*)0x7fff001fedcb = t650;
    *(uint8_t*)0x7fff001fedca = t651;
    *(uint8_t*)0x7fff001fedc9 = t652;
    *(uint64_t*)0x7fff001fedc8 = v8066;

    // 0x1822535ef: mov edx, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x1822535f1: and edx, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x1822535f8: mov eax, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x1822535fa: or eax, edi
    *(bytes<0>*)<sym> = t655;

    // 0x1822535fc: add edi, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x1822535fe: and edi, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x182253600: neg eax
    *(bytes<0>*)<sym> = t658;

    // 0x182253602: add eax, r11d
    *(bytes<0>*)<sym> = t659;

    // 0x182253605: add eax, 0x1ffff
    *(bytes<0>*)<sym> = t660;

    // 0x18225360d: and eax, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x182253611: cmp edx, edi
    *(bytes<0>*)<sym> = t662;

    // 0x182253618: cmp eax, edi
    *(bytes<0>*)<sym> = t663;

    // 0x18225361d: mov edi, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x18225361f: sub edi, edx
    *(bytes<0>*)<sym> = t665;

    // 0x18225362b: mov ebx, r15d
    *(bytes<0>*)<sym> = t666;

    // 0x18225362e: shr ebx, 0x1a
    *(bytes<0>*)<sym> = t667;

    // 0x182253631: add ecx, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x182253636: cmp edi, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x18225363e: mov r10d, edx
    *(bytes<0>*)<sym> = t670;

    // 0x182253641: add r10d, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x182253648: and edi, edx
    *(bytes<0>*)<sym> = t672;

    // 0x18225364a: or edi, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x18225364d: cmp ecx, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x182253656: neg edi
    *(bytes<0>*)<sym> = t675;

    // 0x18225377d: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fedcf = t676;
    *(uint8_t*)0x7fff001fedce = t677;
    *(uint8_t*)0x7fff001fedcd = t678;
    *(uint8_t*)0x7fff001fedcc = t679;
    *(uint8_t*)0x7fff001fedcb = t680;
    *(uint8_t*)0x7fff001fedca = t681;
    *(uint8_t*)0x7fff001fedc9 = t682;
    *(uint64_t*)0x7fff001fedc8 = v8406;

    // 0x182253797: cmp r10, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x18225379d: and eax, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x1822537af: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf131c7fc34e66d9a;

    // 0x182253860: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8994;

    // 0x1822538ba: cmp r10, rcx
    *(bytes<0>*)<sym> = t685;

    // 0x1822538f0: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9163;

    // 0x1822538fe: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fee27 = t686;
    *(uint8_t*)0x7fff001fee26 = t687;
    *(uint8_t*)0x7fff001fee25 = t688;
    *(uint8_t*)0x7fff001fee24 = t689;
    *(uint8_t*)0x7fff001fee23 = t690;
    *(uint8_t*)0x7fff001fee22 = t691;
    *(uint8_t*)0x7fff001fee21 = t692;
    *(uint64_t*)0x7fff001fee20 = v9192;

    // 0x1822539af: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee47 = t693;
    *(uint8_t*)0x7fff001fee46 = t694;
    *(uint8_t*)0x7fff001fee45 = t695;
    *(uint8_t*)0x7fff001fee44 = t696;
    *(uint8_t*)0x7fff001fee43 = t697;
    *(uint8_t*)0x7fff001fee42 = t698;
    *(uint8_t*)0x7fff001fee41 = t699;
    *(uint64_t*)0x7fff001fee40 = v9401;

    // 0x1822539ca: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fee3f = t700;
    *(uint8_t*)0x7fff001fee3e = t701;
    *(uint8_t*)0x7fff001fee3d = t702;
    *(uint8_t*)0x7fff001fee3c = t703;
    *(uint8_t*)0x7fff001fee3b = t704;
    *(uint8_t*)0x7fff001fee3a = t705;
    *(uint8_t*)0x7fff001fee39 = t706;
    *(uint64_t*)0x7fff001fee38 = v9441;

    // 0x1822539d1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fee4f = 0x3a;
    *(uint8_t*)0x7fff001fee4e = 0x87;
    *(uint8_t*)0x7fff001fee4d = 0xeb;
    *(uint8_t*)0x7fff001fee4c = 0x71;
    *(uint8_t*)0x7fff001fee4b = 0x77;
    *(uint8_t*)0x7fff001fee4a = 0xd1;
    *(uint8_t*)0x7fff001fee49 = 0x94;
    *(uint64_t*)0x7fff001fee48 = v8111;

    // 0x1822539ed: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v9493;

    // 0x182253a72: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9648;

    // 0x182253b61: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9932;

    // 0x182253bae: cmp r10, rcx
    *(bytes<0>*)<sym> = t707;

    // 0x182253c5c: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee9f = t708;
    *(uint8_t*)0x7fff001fee9e = t709;
    *(uint8_t*)0x7fff001fee9d = t710;
    *(uint8_t*)0x7fff001fee9c = t711;
    *(uint8_t*)0x7fff001fee9b = t712;
    *(uint8_t*)0x7fff001fee9a = t713;
    *(uint8_t*)0x7fff001fee99 = t714;
    *(uint64_t*)0x7fff001fee98 = v10183;

    // 0x182253c60: movzx esi, bl
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x182253c70: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001feecf = t717;
    *(uint8_t*)0x7fff001feece = t718;
    *(uint8_t*)0x7fff001feecd = t719;
    *(uint8_t*)0x7fff001feecc = t720;
    *(uint8_t*)0x7fff001feecb = t721;
    *(uint8_t*)0x7fff001feeca = t722;
    *(uint8_t*)0x7fff001feec9 = t723;
    *(uint64_t*)0x7fff001feec8 = v10287;

    // 0x182253cb0: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001fef07 = t724;
    *(uint8_t*)0x7fff001fef06 = t725;
    *(uint8_t*)0x7fff001fef05 = t726;
    *(uint8_t*)0x7fff001fef04 = t727;
    *(uint8_t*)0x7fff001fef03 = t728;
    *(uint8_t*)0x7fff001fef02 = t729;
    *(uint8_t*)0x7fff001fef01 = t730;
    *(uint64_t*)0x7fff001fef00 = v10366;

    // 0x182253cc6: mov qword ptr [r12 + 0x90], rcx
    *(uint8_t*)0x7fff001fef2f = t731;
    *(uint8_t*)0x7fff001fef2e = t732;
    *(uint8_t*)0x7fff001fef2d = t733;
    *(uint8_t*)0x7fff001fef2c = t734;
    *(uint8_t*)0x7fff001fef2b = t735;
    *(uint8_t*)0x7fff001fef2a = t736;
    *(uint8_t*)0x7fff001fef29 = t737;
    *(uint64_t*)0x7fff001fef28 = v10399;

    // 0x182253cf1: mov qword ptr [r12 + 0x110], rcx
    *(uint8_t*)0x7fff001fefaf = t738;
    *(uint8_t*)0x7fff001fefae = t739;
    *(uint8_t*)0x7fff001fefad = t740;
    *(uint8_t*)0x7fff001fefac = t741;
    *(uint8_t*)0x7fff001fefab = t742;
    *(uint8_t*)0x7fff001fefaa = t743;
    *(uint8_t*)0x7fff001fefa9 = t744;
    *(uint64_t*)0x7fff001fefa8 = v10442;

    // 0x182253d17: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001ff007 = t745;
    *(uint8_t*)0x7fff001ff006 = t746;
    *(uint8_t*)0x7fff001ff005 = t747;
    *(uint8_t*)0x7fff001ff004 = t748;
    *(uint8_t*)0x7fff001ff003 = t749;
    *(uint8_t*)0x7fff001ff002 = t750;
    *(uint8_t*)0x7fff001ff001 = t751;
    *(uint64_t*)0x7fff001ff000 = v10499;

    // 0x182253d1f: mov qword ptr [r12 + 0x188], r15
    *(uint8_t*)0x7fff001ff027 = t752;
    *(uint8_t*)0x7fff001ff026 = t753;
    *(uint8_t*)0x7fff001ff025 = t754;
    *(uint8_t*)0x7fff001ff024 = t755;
    *(uint8_t*)0x7fff001ff023 = t756;
    *(uint8_t*)0x7fff001ff022 = t757;
    *(uint8_t*)0x7fff001ff021 = t758;
    *(uint64_t*)0x7fff001ff020 = v10483;

    // 0x182253d4b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = 0x1c;
    *(uint8_t*)0x7fff001ff036 = 0x27;
    *(uint8_t*)0x7fff001ff035 = 0xeb;
    *(uint8_t*)0x7fff001ff034 = 0xd8;
    *(uint8_t*)0x7fff001ff033 = 0x44;
    *(uint8_t*)0x7fff001ff032 = 0xd4;
    *(uint8_t*)0x7fff001ff031 = 0x2b;
    *(uint64_t*)0x7fff001ff030 = v10561;

    // 0x182253db2: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x1;
    *(uint8_t*)0x7fff001ff03b = 0x82;
    *(uint8_t*)0x7fff001ff03a = 0x22;
    *(uint8_t*)0x7fff001ff039 = 0x2f;
    *(uint64_t*)0x7fff001ff038 = v10678;

    // 0x18221a2f0: call 0x18221a20d
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x82;
    *(uint8_t*)0x7fff001fee92 = 0x21;
    *(uint8_t*)0x7fff001fee91 = 0xa2;
    *(uint64_t*)0x7fff001fee90 = 0x18221a2f5;
```
