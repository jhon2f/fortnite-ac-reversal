# Devirtualized pseudocode — chain driver_14039f5ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039f5ed` |
| seed | `0xc0c6dfb98855be34` |
| insns_emulated | `4205` |
| expected_insns | `944` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25886` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1653 |
| raw mem_writes | 6536 |
| stmts after lifting | 3545 |
| constant-only writes before fold | 1526 |
| constant-only writes after fold  | 1526 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 1031 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25888
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2952)
    t3 = (v2975 * v2953)
    t4 = (v3284 - v2987)
    t5 = (v3767 * v3787)
    t6 = (v3741 + v3789)
    t7 = (v3760 - v3793)
    t8 = (v3809 + v3801)
    t9 = (v3811 + v3819)
   t10 = (v3831 - v3789)
   t11 = (v3839 - v3849)
   t12 = (v3793 + v3324)
   t13 = (v3861 + v3849)
   t14 = (v4096 * v4092)
   t15 = (v4120 + v4098)
   t16 = (v4122 + v4113)
   t17 = (v4278 * v4094)
   t18 = (v4387 + v4385)
   t19 = (v4745 + v4737)
   t20 = (v4755 + v5032)
   t21 = (v5050 - v4757)
   t22 = (v5060 + v5052)
   t23 = (v4755 + v5141)
   t24 = (v5174 - v4757)
   t25 = (v5192 + v5184)
   t26 = (v5219 - v5206)
   t27 = (v5221 - v5202)
   t28 = (v5237 + v5229)
   t29 = (v5251 ^ v5247)
   t30 = (v5253 * v5247)
   t31 = (v5264 >> 0x3c)
   t32 = (v5273 >> 0x20)
   t33 = (v5275 >> (zext<64>(extract<7:0>(v5266)) & 0x3f))
   t34 = (v5282 ^ v5260)
   t35 = (v5298 ^ v5296)
   t36 = (v5300 * v5296)
   t37 = (v5311 >> 0x3c)
   t38 = (v5320 >> 0x20)
   t39 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t40 = (v5289 * v5247)
   t41 = (v5329 ^ v5307)
   t42 = (v5340 * v5296)
   t43 = (v5336 ^ v5347)
   t44 = (v5360 ^ v5358)
   t45 = (v5362 * v5358)
   t46 = (v5373 >> 0x3c)
   t47 = (v5382 >> 0x20)
   t48 = (v5384 >> (zext<64>(extract<7:0>(v5375)) & 0x3f))
   t49 = (v5398 ^ v5351)
   t50 = (v5391 ^ v5369)
   t51 = (v5407 * v5358)
   t52 = (v5414 ^ v5347)
   t53 = (v5425 ^ v5418)
   t54 = (v5427 | v5400)
   t55 = (v5443 ^ v5441)
   t56 = (v5445 * v5441)
   t57 = (v5456 >> 0x3c)
   t58 = (v5465 >> 0x20)
   t59 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
   t60 = (v5474 ^ v5452)
   t61 = (v5481 * v5441)
   t62 = (v5488 ^ v5347)
   t63 = (v5499 ^ v5492)
   t64 = (v5501 | v5434)
   t65 = concat(0x0, ((v5539 == 1) ? 0x1 : 0x0))
   t66 = (v5249 ^ v5543)
   t67 = (v5545 * v5543)
   t68 = (v5556 >> 0x3c)
   t69 = (v5565 >> 0x20)
   t70 = (v5567 >> (zext<64>(extract<7:0>(v5558)) & 0x3f))
   t71 = (v5574 ^ v5552)
   t72 = (v5588 * v5543)
   t73 = (v5595 ^ v5347)
   t74 = (v5617 + v5599)
   t75 = (v5619 - v4757)
   t76 = (v5635 - v5202)
   t77 = (v5661 + v5659)
   t78 = (v5671 + v4393)
   t79 = (v5681 + v5206)
   t80 = (v5689 + v5202)
   t81 = (v5715 + v5713)
   t82 = (v5761 * v5763)
   t83 = (v5763 - v5769)
   t84 = (v5818 * v5771)
   t85 = (v5822 + v5769)
   t86 = -(v5826)
   t87 = (v5822 + v5838)
   t88 = (v5771 - v5842)
   t89 = (v5765 - v5826)
   t90 = (v5826 + v5838)
   t91 = (v5858 - v5838)
   t92 = (v5866 + v5900)
   t93 = (v5868 - v5900)
   t94 = (v5939 - v5941)
   t95 = (v5951 * v5943)
   t96 = (v5970 - v5941)
   t97 = (v5941 + v5966)
   t98 = (v5972 - v5966)
   t99 = (v5943 - v5966)
  t100 = (v5980 + v6004)
  t101 = (v6016 - v6004)
  t102 = (v6055 + v6008)
  t103 = (v6220 * v6212)
  t104 = (v6188 & v6234)
  t105 = (v6177 >> 0x28)
  t106 = zext<?>(v6268)
  t107 = zext<?>(v6284)
  t108 = zext<?>(v6308)
  t109 = (v6309 << 0x28)
  t110 = -(v6226)
  t111 = (v6324 + v6317)
  t112 = (v6222 + v6340)
  t113 = (v6212 - v6344)
  t114 = (v6360 * v6206)
  t115 = (v6362 - v6226)
  t116 = (v6226 + v6340)
  t117 = (v6366 - v6340)
  t118 = (v6374 + v6384)
  t119 = (v6376 - v6384)
  t120 = (v6420 - v6427)
  t121 = (v6479 + v6429)
  t122 = (v6567 * v6565)
  t123 = (v6584 * v6427)
  t124 = (v6481 * v5820)
  t125 = (v6427 + v6590)
  t126 = -(v6594)
  t127 = (v6590 + v6606)
  t128 = (v6580 - v6610)
  t129 = (v6618 - v6427)
  t130 = (v6569 - v6610)
  t131 = (v6654 + v6646)
  t132 = (v6586 - v6610)
  t133 = (v6606 + v6594)
  t134 = (v6680 - v6696)
  t135 = (v6688 + v6696)
  t136 = zext<?>(v6730)
  t137 = zext<?>(v6735)
  t138 = zext<?>(v6743)
  t139 = zext<?>(v6746)
  t140 = zext<?>(v6754)
  t141 = zext<?>(v6763)
  t142 = zext<?>(v6766)
  t143 = zext<?>(v6774)
  t144 = zext<?>(v6783)
  t145 = zext<?>(v6786)
  t146 = zext<?>(v6795)
  t147 = (v6803 >> 0x19)
  t148 = zext<?>(v6812)
  t149 = zext<?>(v6815)
  t150 = (v6825 >> 0x18)
  t151 = zext<?>(v6834)
  t152 = concat(0x0, (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6867)
  t154 = zext<?>(v6878)
  t155 = zext<?>(v6887)
  t156 = (v6888 << 0x19)
  t157 = (v6796 | v6898)
  t158 = zext<?>(v6912)
  t159 = zext<?>(v6920)
  t160 = (v6928 >> 0x32)
  t161 = (v6728 >> 0x31)
  t162 = zext<?>(v6944)
  t163 = zext<?>(v6952)
  t164 = zext<?>(v6961)
  t165 = concat(0x0, ((v6982 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6986)
  t167 = concat(0x0, (((~(v7003) & ~(v7007)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7028)
  t169 = zext<?>(v7036)
  t170 = concat(extract<63:16>(v6930), (extract<15:0>(v6930) + zext<?>(v7047)))
  t171 = zext<?>(v7146)
  t172 = (v6905 & v7155)
  t173 = zext<?>(v7164)
  t174 = (v7165 << 0x32)
  t175 = (v7157 | v7173)
  t176 = (v7187 - v7180)
  t177 = (v7197 * v7189)
  t178 = -(v7180)
  t179 = (v7199 + v7180)
  t180 = (v7205 - v7199)
  t181 = (v7189 - v7199)
  t182 = (v7213 + v7233)
  t183 = (v7223 - v7233)
  t184 = (v7253 + v7237)
  t185 = (v7377 + v5599)
  t186 = (v7424 * v7432)
  t187 = (v7432 * v7438)
  t188 = (v7444 + v7440)
  t189 = (v7466 + v7458)
  t190 = (v7458 - v7476)
  t191 = (v7488 + v7480)
  t192 = (v7480 - v7498)
  t193 = (v7512 + v7510)
  t194 = (v7434 + v3562)
  t195 = (v7534 + v7476)
  t196 = (v7542 + v7498)
  t197 = (v7566 + v7558)
  t198 = (v7568 + v7055)
  t199 = (v7821 + v7813)
  t200 = zext<?>(v7975)
  t201 = zext<?>(v7978)
  t202 = (v7949 * v7979)
  t203 = (v7967 + v7997)
  t204 = (v8018 - v8190)
  t205 = (v8190 + v7669)
  t206 = (v8221 + v8194)
  t207 = (v8760 ^ v8756)
  t208 = (v8762 * v8756)
  t209 = (v8773 >> 0x3c)
  t210 = (v8782 >> 0x20)
  t211 = (v8784 >> (zext<64>(extract<7:0>(v8775)) & 0x3f))
  t212 = (v8791 ^ v8769)
  t213 = (v8807 ^ v8805)
  t214 = (v8811 * v8805)
  t215 = (v8822 >> 0x3c)
  t216 = (v8831 >> 0x20)
  t217 = (v8833 >> (zext<64>(extract<7:0>(v8824)) & 0x3f))
  t218 = (v8798 * v8756)
  t219 = (v8840 ^ v8818)
  t220 = (v8851 * v8805)
  t221 = (v8858 ^ v8847)
  t222 = (v8871 ^ v8869)
  t223 = (v8873 * v8869)
  t224 = (v8884 >> 0x3c)
  t225 = (v8893 >> 0x20)
  t226 = (v8895 >> (zext<64>(extract<7:0>(v8886)) & 0x3f))
  t227 = (v8909 ^ v8862)
  t228 = (v8902 ^ v8880)
  t229 = (v8918 * v8869)
  t230 = (v8925 ^ v8847)
  t231 = (v8936 ^ v8929)
  t232 = concat(0x0, (0x1 & v7994))
  t233 = zext<?>(v8965)
  t234 = (v8956 * v8966)
  t235 = (v8938 | v8911)
  t236 = concat(0x0, ((v8988 == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((v8988 == 1) ? 0x1 : 0x0) & 0x1))
  t238 = (v9012 ^ v9010)
  t239 = (v9014 * v9010)
  t240 = (v9025 >> 0x3c)
  t241 = (v9034 >> 0x20)
  t242 = (v9036 >> (zext<64>(extract<7:0>(v9027)) & 0x3f))
  t243 = (v9043 ^ v9021)
  t244 = (v9050 * v9010)
  t245 = (v9057 ^ v8847)
  t246 = (v9068 ^ v9061)
  t247 = concat(0x0, ((v9082 == 1) ? 0x1 : 0x0))
  t248 = (v9099 ^ v9097)
  t249 = (v9101 * v9097)
  t250 = (v9112 >> 0x3c)
  t251 = (v9121 >> 0x20)
  t252 = (v9123 >> (zext<64>(extract<7:0>(v9114)) & 0x3f))
  t253 = zext<?>(v9138)
  t254 = zext<?>(v9141)
  t255 = (v9130 ^ v9108)
  t256 = (v9160 * v9097)
  t257 = (v9167 ^ v8847)
  t258 = (v9193 ^ v9189)
  t259 = (v9195 * v9189)
  t260 = (v9206 >> 0x3c)
  t261 = (v9215 >> 0x20)
  t262 = (v9217 >> (zext<64>(extract<7:0>(v9208)) & 0x3f))
  t263 = (v9233 ^ v9231)
  t264 = (v9235 * v9231)
  t265 = (v9246 >> 0x3c)
  t266 = (v9255 >> 0x20)
  t267 = (v9257 >> (zext<64>(extract<7:0>(v9248)) & 0x3f))
  t268 = (v9224 ^ v9202)
  t269 = (v9271 * v9189)
  t270 = (v9264 ^ v9242)
  t271 = (v9282 * v9231)
  t272 = (v9289 ^ v9278)
  t273 = (v9300 ^ v9293)
  t274 = (v9311 ^ v9309)
  t275 = (v9313 * v9309)
  t276 = (v9324 >> 0x3c)
  t277 = (v9333 >> 0x20)
  t278 = (v9335 >> (zext<64>(extract<7:0>(v9326)) & 0x3f))
  t279 = (v9342 ^ v9320)
  t280 = (v9349 * v9309)
  t281 = (v9356 ^ v9278)
  t282 = (v9367 ^ v9360)
  t283 = (v9376 - v8748)
  t284 = (v9378 - v8979)
  t285 = (v9386 + v9394)
  t286 = (v9396 * v9142)
  t287 = (v8979 + v9404)
  t288 = (v9430 + v8748)
  t289 = (v9440 - v9432)
  t290 = (v9369 | v9302)
  t291 = concat(extract<63:8>(v9302), ((v9472 == 1) ? 0x1 : 0x0))
  t292 = concat(extract<63:8>(v9302), (((v9472 == 1) ? 0x1 : 0x0) & 0x1))
  t293 = (v9485 ^ v9483)
  t294 = (v9487 * v9483)
  t295 = (v9498 >> 0x3c)
  t296 = (v9518 >> 0x20)
  t297 = (v9520 >> (zext<64>(extract<7:0>(v9500)) & 0x3f))
  t298 = (v9527 ^ v9494)
  t299 = (v9534 * v9483)
  t300 = (v9541 ^ v9278)
  t301 = concat(0x0, ((v9560 == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v9567)
  t303 = zext<?>(v9570)
  t304 = (v9191 ^ v9580)
  t305 = (v9582 * v9580)
  t306 = (v9593 >> 0x3c)
  t307 = (v9602 >> 0x20)
  t308 = (v9604 >> (zext<64>(extract<7:0>(v9595)) & 0x3f))
  t309 = (v9611 ^ v9589)
  t310 = (v9618 * v9580)
  t311 = (v9625 ^ v9278)
  t312 = (v9647 - v8748)
  t313 = (v9649 - v8979)
  t314 = (v9657 - v9404)
  t315 = (v9665 - v9463)
  t316 = (v9681 + v9673)
  t317 = (v9432 + v8026)
  t318 = (v9691 + v9463)
  t319 = (v9707 + v9699)
  t320 = (v9683 * v9578)
  t321 = (v9709 + v9717)
  t322 = zext<?>(v9744)
  t323 = zext<?>(v9747)
  t324 = zext<?>(v9757)
  t325 = zext<?>(v9760)
  t326 = zext<?>(v9768)
  t327 = zext<?>(v9777)
  t328 = zext<?>(v9786)
  t329 = zext<?>(v9794)
  t330 = zext<?>(v9803)
  t331 = zext<?>(v9812)
  t332 = zext<?>(v9821)
  t333 = (v9829 >> 0x16)
  t334 = zext<?>(v9838)
  t335 = zext<?>(v9841)
  t336 = (v9849 >> 0x15)
  t337 = zext<?>(v9858)
  t338 = concat(0x0, (((~(v9875) & ~(v9879)) == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v9891)
  t340 = zext<?>(v9902)
  t341 = zext<?>(v9911)
  t342 = (v9912 << 0x16)
  t343 = (v9822 | v9922)
  t344 = zext<?>(v9936)
  t345 = (v9944 >> 0x2c)
  t346 = (v9742 >> 0x2b)
  t347 = zext<?>(v9960)
  t348 = zext<?>(v9968)
  t349 = zext<?>(v9983)
  t350 = concat(0x0, ((v9989 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v9993)
  t352 = concat(0x0, (((~(v10010) & ~(v10014)) == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v10018)
  t354 = zext<?>(v10026)
  t355 = zext<?>(v10042)
  t356 = zext<?>(v10051)
  t357 = zext<?>(v10060)
  t358 = (v10061 << 0x2c)
  t359 = (v9929 & v10076)
  t360 = (v10078 - v10085)
  t361 = (v10087 + v10069)
  t362 = (v10109 * v10107)
  t363 = (v10111 - v10103)
  t364 = (v10115 * v10123)
  t365 = (v10125 + v10103)
  t366 = (v10129 + v10085)
  t367 = -(v10129)
  t368 = (v10141 - v10139)
  t369 = (v10177 * v10214)
  t370 = (v10137 + v10216)
  t371 = (v10198 - v10216)
  t372 = (v10206 - v10216)
  t373 = (v10220 + v10246)
  t374 = (v10236 - v10246)
  t375 = (v10258 * v9578)
  t376 = (v10266 + v10250)
  t377 = (v10278 - v10280)
  t378 = (v10290 | v10244)
  t379 = (v10282 * v10292)
  t380 = (v10310 + v10280)
  t381 = (v10348 * v10367)
  t382 = concat(0x0, (0xe8 & v8964))
  t383 = (v10444 | v8983)
  t384 = concat(extract<63:8>(v10446), ((v10451 == 0) ? 0x1 : 0x0))
  t385 = concat(0x0, ((v10451 == 0) ? 0x1 : 0x0))
  t386 = zext<?>(v10467)
  t387 = zext<?>(v10471)
  t388 = zext<?>(v10474)
  t389 = zext<?>(v10482)
  t390 = (v10494 * v10483)
  t391 = (v10498 + v10492)
  t392 = (v10514 * v10510)
  t393 = concat(extract<63:8>(v10520), (extract<7:0>(v7978) ^ 0x1))
  t394 = zext<?>(v10530)
  t395 = (v10531 | v10535)
  t396 = (v10553 * v10512)
  t397 = (v10566 * v10560)
  t398 = (v10568 + v10516)
  t399 = (v10512 * v10564)
  t400 = (v10595 * v10560)
  t401 = (v10597 + v10591)
  t402 = zext<?>(v10624)
  t403 = zext<?>(v10632)
  t404 = zext<?>(v10656)
  t405 = (v10689 >> 0x16)
  t406 = zext<?>(v10698)
  t407 = zext<?>(v10701)
  t408 = concat(0x0, (((~(v10718) & ~(v10722)) == 1) ? 0x1 : 0x0))
  t409 = concat(0x0, (((~(v10735) & ~(v10739)) == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v10760)
  t411 = zext<?>(v10771)
  t412 = zext<?>(v10779)
  t413 = zext<?>(v10788)
  t414 = zext<?>(v10797)
  t415 = (v10789 << 0x16)
  t416 = (v10839 >> 0x2c)
  t417 = zext<?>(v10852)
  t418 = concat(0x0, (((~(v10869) & ~(v10873)) == 1) ? 0x1 : 0x0))
  t419 = zext<?>(v10877)
  t420 = concat(0x0, ((v10898 == 1) ? 0x1 : 0x0))
  t421 = zext<?>(v10902)
  t422 = zext<?>(v10910)
  t423 = concat(0x0, (((~(v10927) & ~(v10931)) == 1) ? 0x1 : 0x0))
  t424 = zext<?>(v11000)
  t425 = zext<?>(v11009)
  t426 = concat(0x0, ((v11030 == 1) ? 0x1 : 0x0))
  t427 = zext<?>(v11034)
  t428 = zext<?>(v11042)
  t429 = zext<?>(v11050)
  t430 = zext<?>(v11061)
  t431 = zext<?>(v11070)
  t432 = zext<?>(v11079)
  t433 = (v11088 & v11090)
  t434 = (v11080 << 0x2c)
  t435 = (v11092 | v11099)
  t436 = (v10510 * v11106)
  t437 = (v11113 + v11117)
  t438 = (v11117 + v11106)
  t439 = (v11141 + v11137)
  t440 = (v11119 - v11137)
  t441 = (v11151 * v9578)
  t442 = (v11159 + v11143)
  t443 = (v11201 & 0xffffffffffffff00)
  t444 = (v11210 | v11203)
  t445 = (v11231 * v11229)
  t446 = (v11212 * v11259)
  t447 = (v11293 * v11199)
  t448 = (v11229 * v11199)
  t449 = (v11303 * v11199)
  t450 = (v11309 * v11199)
  t451 = (v11199 + v11285)
  t452 = (v11295 + v11285)
  t453 = (v11299 + v11285)
  t454 = (v11305 + v11285)
  t455 = (v11311 + v11285)
  t456 = (v11267 + v11357)
  t457 = (v11323 - v11357)
  t458 = (v11331 - v11357)
  t459 = (v11339 - v11357)
  t460 = (v11347 - v11357)
  t461 = (v11369 * v11401)
  t462 = (v11361 + v11403)
  t463 = (v11377 - v11403)
  t464 = (v11385 - v11403)
  t465 = (v11393 - v11403)
  t466 = (v11415 * v11439)
  t467 = (v11407 + v11441)
  t468 = (v11423 - v11441)
  t469 = (v11431 - v11441)
  t470 = (v11445 + v11469)
  t471 = (v11461 - v11469)
  t472 = (v11481 * v11489)
  t473 = (v11491 + v11473)
  t474 = (v11516 - v11106)
  t475 = (v11518 * v10367)
  t476 = (v11526 + v11106)
  t477 = (v11555 | v10535)
  t478 = (v11562 * v7823)
  t479 = (v11573 - v11569)
  t480 = (v11575 * v10292)
  t481 = (v11569 + v7727)
  t482 = (v11597 + v11589)
  t483 = (v11599 + v11587)
  t484 = (v11640 - v11638)
  t485 = (v11650 * v11551)
  t486 = (v11628 - v11652)
  t487 = (v11656 + v11664)
  t488 = (v11642 - v11652)
  t489 = (v11652 + v11638)
  t490 = (v11666 * v11439)
  t491 = (v11674 - v11690)
  t492 = (v11682 + v11690)
  t493 = (v11710 + v11702)
  t494 = (v11694 * v11489)
  t495 = (v11712 + v11720)
  t496 = (v11743 + v9629)
  t497 = (v11753 + v11636)
  t498 = (v11745 * v11489)
  t499 = (v11755 + v11763)
  t500 = (v11810 * v11551)
  t501 = (v11800 - v11812)
  t502 = (v11824 * v11816)
  t503 = (v11816 - v11826)
  t504 = (v11840 + v11830)
  t505 = (v11830 - v11850)
  t506 = (v11854 + v11808)
  t507 = (v11862 * v11489)
  t508 = (v11882 + v11812)
  t509 = (v11890 + v11838)
  t510 = (v11898 + v11850)
  t511 = (v11906 + v11870)
  t512 = (v11922 + v11914)
  t513 = (v11924 + v9721)
  t514 = (v12106 * v12104)
  t515 = (v12112 >> 0x20)
  t516 = (v12121 >> 0x3c)
  t517 = (v12114 >> (zext<64>(extract<7:0>(v12123)) & 0x3f))
  t518 = (v12130 ^ v12108)
  t519 = (v12139 * v12104)
  t520 = (v12146 ^ v12100)
  t521 = (v12102 << 0x30)
  t522 = (v12157 | v11996)
  t523 = (v12171 * v12150)
  t524 = -(v12173)
  t525 = (v12189 * v12150)
  t526 = (v12195 ^ v12100)
  t527 = (v12197 ^ v12191)
  t528 = (v12211 * v12150)
  t529 = (v12217 - v12213)
  t530 = extract<63:56>(v2048)
  t531 = extract<55:48>(v2048)
  t532 = extract<47:40>(v2048)
  t533 = extract<39:32>(v2048)
  t534 = extract<31:24>(v2048)
  t535 = extract<23:16>(v2048)
  t536 = extract<15:8>(v2048)
  t537 = extract<63:56>(v2050)
  t538 = extract<55:48>(v2050)
  t539 = extract<47:40>(v2050)
  t540 = extract<39:32>(v2050)
  t541 = extract<31:24>(v2050)
  t542 = extract<23:16>(v2050)
  t543 = extract<15:8>(v2050)
  t544 = extract<63:56>(v2054)
  t545 = extract<55:48>(v2054)
  t546 = extract<47:40>(v2054)
  t547 = extract<39:32>(v2054)
  t548 = extract<31:24>(v2054)
  t549 = extract<23:16>(v2054)
  t550 = extract<15:8>(v2054)
  t551 = extract<63:56>(v2058)
  t552 = extract<55:48>(v2058)
  t553 = extract<47:40>(v2058)
  t554 = extract<39:32>(v2058)
  t555 = extract<31:24>(v2058)
  t556 = extract<23:16>(v2058)
  t557 = extract<15:8>(v2058)
  t558 = extract<63:56>(v2056)
  t559 = extract<55:48>(v2056)
  t560 = extract<47:40>(v2056)
  t561 = extract<39:32>(v2056)
  t562 = extract<31:24>(v2056)
  t563 = extract<23:16>(v2056)
  t564 = extract<15:8>(v2056)
  t565 = extract<63:56>(v2051)
  t566 = extract<55:48>(v2051)
  t567 = extract<47:40>(v2051)
  t568 = extract<39:32>(v2051)
  t569 = extract<31:24>(v2051)
  t570 = extract<23:16>(v2051)
  t571 = extract<15:8>(v2051)
  t572 = extract<63:56>(v2053)
  t573 = extract<55:48>(v2053)
  t574 = extract<47:40>(v2053)
  t575 = extract<39:32>(v2053)
  t576 = extract<31:24>(v2053)
  t577 = extract<23:16>(v2053)
  t578 = extract<15:8>(v2053)
  t579 = extract<63:56>(v2055)
  t580 = extract<55:48>(v2055)
  t581 = extract<47:40>(v2055)
  t582 = extract<39:32>(v2055)
  t583 = extract<31:24>(v2055)
  t584 = extract<23:16>(v2055)
  t585 = extract<15:8>(v2055)
  t586 = extract<63:56>(v2057)
  t587 = extract<55:48>(v2057)
  t588 = extract<47:40>(v2057)
  t589 = extract<39:32>(v2057)
  t590 = extract<31:24>(v2057)
  t591 = extract<23:16>(v2057)
  t592 = extract<15:8>(v2057)
  t593 = extract<63:56>(v2403)
  t594 = extract<55:48>(v2403)
  t595 = extract<47:40>(v2403)
  t596 = extract<39:32>(v2403)
  t597 = extract<31:24>(v2403)
  t598 = extract<23:16>(v2403)
  t599 = extract<15:8>(v2403)
  t600 = extract<63:56>(v2059)
  t601 = extract<55:48>(v2059)
  t602 = extract<47:40>(v2059)
  t603 = extract<39:32>(v2059)
  t604 = extract<31:24>(v2059)
  t605 = extract<23:16>(v2059)
  t606 = extract<15:8>(v2059)
  t607 = extract<63:56>(v2049)
  t608 = extract<55:48>(v2049)
  t609 = extract<47:40>(v2049)
  t610 = extract<39:32>(v2049)
  t611 = extract<31:24>(v2049)
  t612 = extract<23:16>(v2049)
  t613 = extract<15:8>(v2049)
  t614 = extract<31:0>(v2057)
  t615 = (v2796 >> 0x1f)
  t616 = extract<63:56>(v2953)
  t617 = extract<55:48>(v2953)
  t618 = extract<47:40>(v2953)
  t619 = extract<39:32>(v2953)
  t620 = extract<31:24>(v2952)
  t621 = extract<23:16>(v2952)
  t622 = extract<15:8>(v2952)
  t623 = extract<63:56>(v2983)
  t624 = extract<55:48>(v2983)
  t625 = extract<47:40>(v2983)
  t626 = extract<39:32>(v2983)
  t627 = extract<31:24>(v2983)
  t628 = extract<23:16>(v2983)
  t629 = extract<15:8>(v2983)
  t630 = extract<63:56>(v3300)
  t631 = extract<55:48>(v3300)
  t632 = extract<47:40>(v3300)
  t633 = extract<39:32>(v3300)
  t634 = extract<31:24>(v3300)
  t635 = extract<23:16>(v3300)
  t636 = extract<15:8>(v3300)
  t637 = extract<63:56>(v3881)
  t638 = extract<55:48>(v3881)
  t639 = extract<47:40>(v3881)
  t640 = extract<39:32>(v3881)
  t641 = extract<31:24>(v3881)
  t642 = extract<23:16>(v3881)
  t643 = extract<15:8>(v3881)
  t644 = extract<63:56>(v4098)
  t645 = extract<55:48>(v4098)
  t646 = extract<47:40>(v4098)
  t647 = extract<39:32>(v4098)
  t648 = extract<31:24>(v4098)
  t649 = extract<23:16>(v4098)
  t650 = extract<15:8>(v4098)
  t651 = extract<63:56>(v4286)
  t652 = extract<55:48>(v4286)
  t653 = extract<47:40>(v4286)
  t654 = extract<39:32>(v4286)
  t655 = extract<31:24>(v4286)
  t656 = extract<23:16>(v4286)
  t657 = extract<15:8>(v4286)
  t658 = extract<63:56>(v4406)
  t659 = extract<55:48>(v4406)
  t660 = extract<47:40>(v4406)
  t661 = extract<39:32>(v4406)
  t662 = extract<31:24>(v4406)
  t663 = extract<23:16>(v4406)
  t664 = extract<15:8>(v4406)
  t665 = extract<63:56>(v4419)
  t666 = extract<55:48>(v4419)
  t667 = extract<47:40>(v4419)
  t668 = extract<39:32>(v4419)
  t669 = extract<31:24>(v4419)
  t670 = extract<23:16>(v4419)
  t671 = extract<15:8>(v4419)
  t672 = extract<63:56>(v4432)
  t673 = extract<55:48>(v4432)
  t674 = extract<47:40>(v4432)
  t675 = extract<39:32>(v4432)
  t676 = extract<31:24>(v4432)
  t677 = extract<23:16>(v4432)
  t678 = extract<15:8>(v4432)
  t679 = extract<63:56>(v4445)
  t680 = extract<55:48>(v4445)
  t681 = extract<47:40>(v4445)
  t682 = extract<39:32>(v4445)
  t683 = extract<31:24>(v4445)
  t684 = extract<23:16>(v4445)
  t685 = extract<15:8>(v4445)
  t686 = extract<63:56>(v4458)
  t687 = extract<55:48>(v4458)
  t688 = extract<47:40>(v4458)
  t689 = extract<39:32>(v4458)
  t690 = extract<31:24>(v4458)
  t691 = extract<23:16>(v4458)
  t692 = extract<15:8>(v4458)
  t693 = extract<63:56>(v4471)
  t694 = extract<55:48>(v4471)
  t695 = extract<47:40>(v4471)
  t696 = extract<39:32>(v4471)
  t697 = extract<31:24>(v4471)
  t698 = extract<23:16>(v4471)
  t699 = extract<15:8>(v4471)
  t700 = extract<63:56>(v4484)
  t701 = extract<55:48>(v4484)
  t702 = extract<47:40>(v4484)
  t703 = extract<39:32>(v4484)
  t704 = extract<31:24>(v4484)
  t705 = extract<23:16>(v4484)
  t706 = extract<15:8>(v4484)
  t707 = extract<63:56>(v4497)
  t708 = extract<55:48>(v4497)
  t709 = extract<47:40>(v4497)
  t710 = extract<39:32>(v4497)
  t711 = extract<31:24>(v4497)
  t712 = extract<23:16>(v4497)
  t713 = extract<15:8>(v4497)
  t714 = extract<63:56>(v4510)
  t715 = extract<55:48>(v4510)
  t716 = extract<47:40>(v4510)
  t717 = extract<39:32>(v4510)
  t718 = extract<31:24>(v4510)
  t719 = extract<23:16>(v4510)
  t720 = extract<15:8>(v4510)
  t721 = extract<63:56>(v4755)
  t722 = extract<55:48>(v4755)
  t723 = extract<47:40>(v4755)
  t724 = extract<39:32>(v4755)
  t725 = extract<31:24>(v4755)
  t726 = extract<23:16>(v4755)
  t727 = extract<15:8>(v4755)
  t728 = extract<63:56>(v5206)
  t729 = extract<55:48>(v5206)
  t730 = extract<47:40>(v5206)
  t731 = extract<39:32>(v5206)
  t732 = extract<31:24>(v5206)
  t733 = extract<23:16>(v5206)
  t734 = extract<15:8>(v5206)
  t735 = extract<63:56>(v5599)
  t736 = extract<55:48>(v5599)
  t737 = extract<47:40>(v5599)
  t738 = extract<39:32>(v5599)
  t739 = extract<31:24>(v5599)
  t740 = extract<23:16>(v5599)
  t741 = extract<15:8>(v5599)
  t742 = extract<63:56>(v5742)
  t743 = extract<55:48>(v5742)
  t744 = extract<47:40>(v5742)
  t745 = extract<39:32>(v5742)
  t746 = extract<31:24>(v5742)
  t747 = extract<23:16>(v5742)
  t748 = extract<15:8>(v5742)
  t749 = extract<63:56>(v5820)
  t750 = extract<55:48>(v5820)
  t751 = extract<47:40>(v5820)
  t752 = extract<39:32>(v5820)
  t753 = extract<63:56>(v6059)
  t754 = extract<55:48>(v6059)
  t755 = extract<47:40>(v6059)
  t756 = extract<39:32>(v6059)
  t757 = extract<31:24>(v6059)
  t758 = extract<23:16>(v6059)
  t759 = extract<15:8>(v6059)
  t760 = extract<31:0>(v6252)
  t761 = (extract<31:0>(v6252) + zext<?>(v6278))
  t762 = (v6284 - (v6268 + zext<?>(v6302)))
  t763 = extract<31:0>(v6728)
  t764 = (v6730 & 0x1ffffff)
  t765 = (v6743 & 0x72739e)
  t766 = (v6746 + v6746)
  t767 = extract<31:0>((0x172739e + v6728))
  t768 = (v6763 & 0x1ffffff)
  t769 = -(v6754)
  t770 = extract<31:0>((v6728 + v6775))
  t771 = (v6783 + 0x172739e)
  t772 = (v6786 & 0x1ffffff)
  t773 = extract<31:0>(v6805)
  t774 = (v6812 & 0x1ffffff)
  t775 = (extract<31:0>(v6827) & 0x1e00945)
  t776 = (v6795 - v6766)
  t777 = (v6766 - v6735)
  t778 = ((extract<31:0>(v6805) + 0x1f004a2) + zext<?>(v6861))
  t779 = (v6867 - v6834)
  t780 = (v6878 - extract<31:0>(v6857))
  t781 = (v6887 & 0x1ffffff)
  t782 = (v6867 & 0x1ffffff)
  t783 = (extract<31:0>(v6937) & 0x17ab)
  t784 = (v6834 + extract<31:0>(v6857))
  t785 = -(v6952)
  t786 = (v6961 & 0x1ffffff)
  t787 = (extract<31:0>(v6984) & extract<31:0>(v6857))
  t788 = (v6912 - v6920)
  t789 = (extract<31:0>(v7009) | v6986)
  t790 = (v7028 + v6944)
  t791 = (v6920 - v6815)
  t792 = extract<63:56>(v7055)
  t793 = extract<55:48>(v7055)
  t794 = extract<47:40>(v7055)
  t795 = extract<39:32>(v7055)
  t796 = extract<31:24>(v7055)
  t797 = extract<23:16>(v7055)
  t798 = extract<15:8>(v7055)
  t799 = extract<63:56>(v5931)
  t800 = extract<55:48>(v5931)
  t801 = extract<47:40>(v5931)
  t802 = extract<39:32>(v5931)
  t803 = extract<31:24>(v5931)
  t804 = extract<23:16>(v5931)
  t805 = extract<15:8>(v5931)
  t806 = extract<63:56>(v7079)
  t807 = extract<55:48>(v7079)
  t808 = extract<47:40>(v7079)
  t809 = extract<39:32>(v7079)
  t810 = extract<31:24>(v7079)
  t811 = extract<23:16>(v7079)
  t812 = extract<15:8>(v7079)
  t813 = extract<63:56>(v6410)
  t814 = extract<55:48>(v6410)
  t815 = extract<47:40>(v6410)
  t816 = extract<39:32>(v6410)
  t817 = extract<31:24>(v6410)
  t818 = extract<23:16>(v6410)
  t819 = extract<15:8>(v6410)
  t820 = extract<63:56>(v6720)
  t821 = extract<55:48>(v6720)
  t822 = extract<47:40>(v6720)
  t823 = extract<39:32>(v6720)
  t824 = extract<31:24>(v6720)
  t825 = extract<23:16>(v6720)
  t826 = extract<15:8>(v6720)
  t827 = (extract<31:0>(v7127) - v7036)
  t828 = (v7146 + 0x2bd5)
  t829 = extract<63:56>(v7257)
  t830 = extract<55:48>(v7257)
  t831 = extract<47:40>(v7257)
  t832 = extract<39:32>(v7257)
  t833 = extract<31:24>(v7257)
  t834 = extract<23:16>(v7257)
  t835 = extract<15:8>(v7257)
  t836 = extract<63:56>(v7592)
  t837 = extract<55:48>(v7592)
  t838 = extract<47:40>(v7592)
  t839 = extract<39:32>(v7592)
  t840 = extract<31:24>(v7592)
  t841 = extract<23:16>(v7592)
  t842 = extract<15:8>(v7592)
  t843 = extract<63:56>(v7823)
  t844 = extract<55:48>(v7823)
  t845 = extract<47:40>(v7823)
  t846 = extract<39:32>(v7823)
  t847 = extract<31:24>(v7823)
  t848 = extract<23:16>(v7823)
  t849 = extract<15:8>(v7823)
  t850 = (v7975 >> 0x1f)
  t851 = extract<63:56>(v7979)
  t852 = extract<55:48>(v7979)
  t853 = extract<47:40>(v7979)
  t854 = extract<39:32>(v7979)
  t855 = extract<31:24>(v7978)
  t856 = extract<23:16>(v7978)
  t857 = extract<15:8>(v7978)
  t858 = extract<63:56>(v8026)
  t859 = extract<55:48>(v8026)
  t860 = extract<47:40>(v8026)
  t861 = extract<39:32>(v8026)
  t862 = extract<31:24>(v8026)
  t863 = extract<23:16>(v8026)
  t864 = extract<15:8>(v8026)
  t865 = extract<63:56>(v8039)
  t866 = extract<55:48>(v8039)
  t867 = extract<47:40>(v8039)
  t868 = extract<39:32>(v8039)
  t869 = extract<31:24>(v8039)
  t870 = extract<23:16>(v8039)
  t871 = extract<15:8>(v8039)
  t872 = extract<63:56>(v8052)
  t873 = extract<55:48>(v8052)
  t874 = extract<47:40>(v8052)
  t875 = extract<39:32>(v8052)
  t876 = extract<31:24>(v8052)
  t877 = extract<23:16>(v8052)
  t878 = extract<15:8>(v8052)
  t879 = extract<63:56>(v8065)
  t880 = extract<55:48>(v8065)
  t881 = extract<47:40>(v8065)
  t882 = extract<39:32>(v8065)
  t883 = extract<31:24>(v8065)
  t884 = extract<23:16>(v8065)
  t885 = extract<15:8>(v8065)
  t886 = extract<63:56>(v8078)
  t887 = extract<55:48>(v8078)
  t888 = extract<47:40>(v8078)
  t889 = extract<39:32>(v8078)
  t890 = extract<31:24>(v8078)
  t891 = extract<23:16>(v8078)
  t892 = extract<15:8>(v8078)
  t893 = extract<63:56>(v8091)
  t894 = extract<55:48>(v8091)
  t895 = extract<47:40>(v8091)
  t896 = extract<39:32>(v8091)
  t897 = extract<31:24>(v8091)
  t898 = extract<23:16>(v8091)
  t899 = extract<15:8>(v8091)
  t900 = extract<63:56>(v8106)
  t901 = extract<55:48>(v8106)
  t902 = extract<47:40>(v8106)
  t903 = extract<39:32>(v8106)
  t904 = extract<31:24>(v8106)
  t905 = extract<23:16>(v8106)
  t906 = extract<15:8>(v8106)
  t907 = extract<63:56>(v8119)
  t908 = extract<55:48>(v8119)
  t909 = extract<47:40>(v8119)
  t910 = extract<39:32>(v8119)
  t911 = extract<31:24>(v8119)
  t912 = extract<23:16>(v8119)
  t913 = extract<15:8>(v8119)
  t914 = extract<63:56>(v8132)
  t915 = extract<55:48>(v8132)
  t916 = extract<47:40>(v8132)
  t917 = extract<39:32>(v8132)
  t918 = extract<31:24>(v8132)
  t919 = extract<23:16>(v8132)
  t920 = extract<15:8>(v8132)
  t921 = extract<63:56>(v8202)
  t922 = extract<55:48>(v8202)
  t923 = extract<47:40>(v8202)
  t924 = extract<39:32>(v8202)
  t925 = extract<31:24>(v8202)
  t926 = extract<23:16>(v8202)
  t927 = extract<15:8>(v8202)
  t928 = extract<63:56>(v8563)
  t929 = extract<55:48>(v8563)
  t930 = extract<47:40>(v8563)
  t931 = extract<39:32>(v8563)
  t932 = extract<31:24>(v8563)
  t933 = extract<23:16>(v8563)
  t934 = extract<15:8>(v8563)
  t935 = (0x1 & v7994)
  t936 = zext<?>(v8964)
  t937 = extract<63:56>(v8966)
  t938 = extract<55:48>(v8966)
  t939 = extract<47:40>(v8966)
  t940 = extract<39:32>(v8966)
  t941 = extract<31:24>(v8965)
  t942 = extract<23:16>(v8965)
  t943 = extract<15:8>(v8965)
  t944 = extract<63:56>(v8983)
  t945 = extract<55:48>(v8983)
  t946 = extract<47:40>(v8983)
  t947 = extract<39:32>(v8983)
  t948 = extract<31:24>(v8983)
  t949 = extract<23:16>(v8983)
  t950 = extract<15:8>(v8983)
  t951 = extract<63:56>(v9077)
  t952 = extract<55:48>(v9077)
  t953 = extract<47:40>(v9077)
  t954 = extract<39:32>(v9077)
  t955 = extract<31:24>(v9077)
  t956 = extract<23:16>(v9077)
  t957 = extract<15:8>(v9077)
  t958 = (((v8988 == 1) ? 0x1 : 0x0) & 0x1)
  t959 = zext<?>(v9137)
  t960 = (extract<31:0>(v9095) & v9138)
  t961 = extract<63:56>(v9142)
  t962 = extract<55:48>(v9142)
  t963 = extract<47:40>(v9142)
  t964 = extract<39:32>(v9142)
  t965 = extract<31:24>(v9141)
  t966 = extract<23:16>(v9141)
  t967 = extract<15:8>(v9141)
  t968 = extract<63:56>(v9171)
  t969 = extract<55:48>(v9171)
  t970 = extract<47:40>(v9171)
  t971 = extract<39:32>(v9171)
  t972 = extract<31:24>(v9171)
  t973 = extract<23:16>(v9171)
  t974 = extract<15:8>(v9171)
  t975 = (v9545 - v9552)
  t976 = (((v9472 == 1) ? 0x1 : 0x0) & 0x1)
  t977 = zext<?>(v9566)
  t978 = (extract<31:0>(v9564) & v9567)
  t979 = extract<63:56>(v9629)
  t980 = extract<55:48>(v9629)
  t981 = extract<47:40>(v9629)
  t982 = extract<39:32>(v9629)
  t983 = extract<31:24>(v9629)
  t984 = extract<23:16>(v9629)
  t985 = extract<15:8>(v9629)
  t986 = extract<63:56>(v9721)
  t987 = extract<55:48>(v9721)
  t988 = extract<47:40>(v9721)
  t989 = extract<39:32>(v9721)
  t990 = extract<31:24>(v9721)
  t991 = extract<23:16>(v9721)
  t992 = extract<15:8>(v9721)
  t993 = extract<31:0>(v9742)
  t994 = (v9744 & 0x3fffff)
  t995 = (v9757 & 0xa5e52)
  t996 = (v9760 + v9760)
  t997 = (0xa5e52 + extract<31:0>(v9742))
  t998 = (v9777 & 0x3fffff)
  t999 = -(v9768)
  t1000 = (v9794 + extract<31:0>(v9742))
  t1001 = (v9803 + 0xa5e52)
  t1002 = (v9812 & 0x3fffff)
  t1003 = extract<31:0>(v9831)
  t1004 = (v9838 & 0x3fffff)
  t1005 = (extract<31:0>(v9851) & 0x77260)
  t1006 = (v9821 - v9786)
  t1007 = (v9786 - v9747)
  t1008 = ((extract<31:0>(v9831) + 0x3b930) + zext<?>(v9885))
  t1009 = (v9891 - v9858)
  t1010 = (v9902 - extract<31:0>(v9881))
  t1011 = (v9911 & 0x3fffff)
  t1012 = (extract<31:0>(v9953) & 0xf92de)
  t1013 = (v9891 & 0x3fffff)
  t1014 = (v9858 | extract<31:0>(v9881))
  t1015 = (extract<31:0>(v9991) & extract<31:0>(v9881))
  t1016 = (v9936 - v9968)
  t1017 = (extract<31:0>(v10016) | v9993)
  t1018 = (v10018 | v9960)
  t1019 = (v9968 - v9841)
  t1020 = (extract<31:0>(v9946) + zext<?>(v10036))
  t1021 = (v10042 - v10026)
  t1022 = (v10051 + 0xfc96f)
  t1023 = extract<63:56>(v10292)
  t1024 = extract<55:48>(v10292)
  t1025 = extract<47:40>(v10292)
  t1026 = extract<39:32>(v10292)
  t1027 = extract<31:24>(v10292)
  t1028 = extract<23:16>(v10292)
  t1029 = extract<15:8>(v10292)
  t1030 = extract<63:56>(v10314)
  t1031 = extract<55:48>(v10314)
  t1032 = extract<47:40>(v10314)
  t1033 = extract<39:32>(v10314)
  t1034 = extract<31:24>(v10314)
  t1035 = extract<23:16>(v10314)
  t1036 = extract<15:8>(v10314)
  t1037 = extract<63:56>(v10367)
  t1038 = extract<55:48>(v10367)
  t1039 = extract<47:40>(v10367)
  t1040 = extract<39:32>(v10367)
  t1041 = extract<31:24>(v9570)
  t1042 = extract<23:16>(v9570)
  t1043 = extract<15:8>(v9570)
  t1044 = extract<63:56>(v9578)
  t1045 = extract<55:48>(v9578)
  t1046 = extract<47:40>(v9578)
  t1047 = extract<39:32>(v9578)
  t1048 = extract<63:56>(v10400)
  t1049 = extract<55:48>(v10400)
  t1050 = extract<47:40>(v10400)
  t1051 = extract<39:32>(v10400)
  t1052 = extract<31:24>(v10400)
  t1053 = extract<23:16>(v10400)
  t1054 = extract<15:8>(v10400)
  t1055 = (0xe8 & v8964)
  t1056 = zext<?>(v10466)
  t1057 = ((v10451 == 0) ? 0x1 : 0x0)
  t1058 = zext<?>(v10470)
  t1059 = (v10471 & v10467)
  t1060 = (v10474 | v9570)
  t1061 = (extract<7:0>(v7978) ^ 0x1)
  t1062 = zext<?>(v10529)
  t1063 = extract<63:56>(v10535)
  t1064 = extract<55:48>(v10535)
  t1065 = extract<47:40>(v10535)
  t1066 = extract<39:32>(v10535)
  t1067 = extract<63:56>(v10572)
  t1068 = extract<55:48>(v10572)
  t1069 = extract<47:40>(v10572)
  t1070 = extract<39:32>(v10572)
  t1071 = extract<31:24>(v10572)
  t1072 = extract<23:16>(v10572)
  t1073 = extract<15:8>(v10572)
  t1074 = extract<63:56>(v10601)
  t1075 = extract<55:48>(v10601)
  t1076 = extract<47:40>(v10601)
  t1077 = extract<39:32>(v10601)
  t1078 = extract<31:24>(v10601)
  t1079 = extract<23:16>(v10601)
  t1080 = extract<15:8>(v10601)
  t1081 = extract<31:0>(v10622)
  t1082 = (v10632 & 0x3fffff)
  t1083 = extract<31:0>(v10691)
  t1084 = -(v10656)
  t1085 = (v10698 + extract<31:0>(v10724))
  t1086 = (v10760 & 0x3fffff)
  t1087 = (v10760 - v10701)
  t1088 = (v10779 - extract<31:0>(v10741))
  t1089 = (0x3fffff & v10788)
  t1090 = extract<63:56>(v10812)
  t1091 = extract<55:48>(v10812)
  t1092 = extract<47:40>(v10812)
  t1093 = extract<39:32>(v10812)
  t1094 = extract<31:24>(v10812)
  t1095 = extract<23:16>(v10812)
  t1096 = extract<15:8>(v10812)
  t1097 = extract<31:0>(v10841)
  t1098 = -(v10771)
  t1099 = (extract<31:0>(v10691) + extract<31:0>(v10724))
  t1100 = (v10877 & 0x3fffff)
  t1101 = (extract<31:0>(v10900) & extract<31:0>(v10724))
  t1102 = (v10902 | extract<31:0>(v10875))
  t1103 = (v10797 - v10771)
  t1104 = extract<63:56>(v10935)
  t1105 = extract<55:48>(v10935)
  t1106 = extract<47:40>(v10935)
  t1107 = extract<39:32>(v10935)
  t1108 = extract<31:24>(v10935)
  t1109 = extract<23:16>(v10935)
  t1110 = extract<15:8>(v10935)
  t1111 = extract<63:56>(v10270)
  t1112 = extract<55:48>(v10270)
  t1113 = extract<47:40>(v10270)
  t1114 = extract<39:32>(v10270)
  t1115 = extract<31:24>(v10270)
  t1116 = extract<23:16>(v10270)
  t1117 = extract<15:8>(v10270)
  t1118 = extract<63:56>(v10959)
  t1119 = extract<55:48>(v10959)
  t1120 = extract<47:40>(v10959)
  t1121 = extract<39:32>(v10959)
  t1122 = extract<31:24>(v10959)
  t1123 = extract<23:16>(v10959)
  t1124 = extract<15:8>(v10959)
  t1125 = extract<63:56>(v10972)
  t1126 = extract<55:48>(v10972)
  t1127 = extract<47:40>(v10972)
  t1128 = extract<39:32>(v10972)
  t1129 = extract<31:24>(v10972)
  t1130 = extract<23:16>(v10972)
  t1131 = extract<15:8>(v10972)
  t1132 = extract<63:56>(v10502)
  t1133 = extract<55:48>(v10502)
  t1134 = extract<47:40>(v10502)
  t1135 = extract<39:32>(v10502)
  t1136 = extract<31:24>(v10502)
  t1137 = extract<23:16>(v10502)
  t1138 = extract<15:8>(v10502)
  t1139 = (v10701 + extract<31:0>(v10741))
  t1140 = -(v11000)
  t1141 = (v11009 & 0x3fffff)
  t1142 = (extract<31:0>(v11032) & extract<31:0>(v10741))
  t1143 = (v11034 | extract<31:0>(v10985))
  t1144 = (v11042 + v10852)
  t1145 = (v11061 + v10910)
  t1146 = (v11070 - v11050)
  t1147 = extract<63:56>(v11163)
  t1148 = extract<55:48>(v11163)
  t1149 = extract<47:40>(v11163)
  t1150 = extract<39:32>(v11163)
  t1151 = extract<31:24>(v11163)
  t1152 = extract<23:16>(v11163)
  t1153 = extract<15:8>(v11163)
  t1154 = extract<63:56>(v11495)
  t1155 = extract<55:48>(v11495)
  t1156 = extract<47:40>(v11495)
  t1157 = extract<39:32>(v11495)
  t1158 = extract<31:24>(v11495)
  t1159 = extract<23:16>(v11495)
  t1160 = extract<15:8>(v11495)
  t1161 = extract<63:56>(v11530)
  t1162 = extract<55:48>(v11530)
  t1163 = extract<47:40>(v11530)
  t1164 = extract<39:32>(v11530)
  t1165 = extract<31:24>(v11530)
  t1166 = extract<23:16>(v11530)
  t1167 = extract<15:8>(v11530)
  t1168 = extract<63:56>(v11607)
  t1169 = extract<55:48>(v11607)
  t1170 = extract<47:40>(v11607)
  t1171 = extract<39:32>(v11607)
  t1172 = extract<31:24>(v11607)
  t1173 = extract<23:16>(v11607)
  t1174 = extract<15:8>(v11607)
  t1175 = extract<63:56>(v11724)
  t1176 = extract<55:48>(v11724)
  t1177 = extract<47:40>(v11724)
  t1178 = extract<39:32>(v11724)
  t1179 = extract<31:24>(v11724)
  t1180 = extract<23:16>(v11724)
  t1181 = extract<15:8>(v11724)
  t1182 = extract<63:56>(v11767)
  t1183 = extract<55:48>(v11767)
  t1184 = extract<47:40>(v11767)
  t1185 = extract<39:32>(v11767)
  t1186 = extract<31:24>(v11767)
  t1187 = extract<23:16>(v11767)
  t1188 = extract<15:8>(v11767)
  t1189 = extract<63:56>(v11978)
  t1190 = extract<55:48>(v11978)
  t1191 = extract<47:40>(v11978)
  t1192 = extract<39:32>(v11978)
  t1193 = extract<31:24>(v11978)
  t1194 = extract<23:16>(v11978)
  t1195 = extract<15:8>(v11978)
  t1196 = extract<63:56>(v11986)
  t1197 = extract<55:48>(v11986)
  t1198 = extract<47:40>(v11986)
  t1199 = extract<39:32>(v11986)
  t1200 = extract<31:24>(v11986)
  t1201 = extract<23:16>(v11986)
  t1202 = extract<15:8>(v11986)
  t1203 = extract<63:56>(v12018)
  t1204 = extract<55:48>(v12018)
  t1205 = extract<47:40>(v12018)
  t1206 = extract<39:32>(v12018)
  t1207 = extract<31:24>(v12018)
  t1208 = extract<23:16>(v12018)
  t1209 = extract<15:8>(v12018)
  t1210 = extract<63:56>(v12016)
  t1211 = extract<55:48>(v12016)
  t1212 = extract<47:40>(v12016)
  t1213 = extract<39:32>(v12016)
  t1214 = extract<31:24>(v12016)
  t1215 = extract<23:16>(v12016)
  t1216 = extract<15:8>(v12016)
  t1217 = extract<7:0>(v12164)
  t1218 = (0x2 * extract<7:0>(v12164))
  t1219 = (0x3 * extract<7:0>(v12164))
  t1220 = (0x4 * extract<7:0>(v12164))
  t1221 = (0x5 * extract<7:0>(v12164))
  t1222 = (0x6 * extract<7:0>(v12164))
  t1223 = (0x7 * extract<7:0>(v12164))
  t1224 = (0x8 * extract<7:0>(v12164))
  t1225 = (0x9 * extract<7:0>(v12164))
  t1226 = (0xa * extract<7:0>(v12164))
  t1227 = (0xb * extract<7:0>(v12164))
  t1228 = (0xc * extract<7:0>(v12164))
  t1229 = (0xd * extract<7:0>(v12164))
  t1230 = (0xe * extract<7:0>(v12164))
  t1231 = (0xf * extract<7:0>(v12164))
  t1232 = (0x10 * extract<7:0>(v12164))
  t1233 = (0x11 * extract<7:0>(v12164))
  t1234 = (0x12 * extract<7:0>(v12164))
  t1235 = (0x13 * extract<7:0>(v12164))
  t1236 = (0x14 * extract<7:0>(v12164))
  t1237 = (0x15 * extract<7:0>(v12164))
  t1238 = (0x16 * extract<7:0>(v12164))
  t1239 = (0x17 * extract<7:0>(v12164))
  t1240 = (0x18 * extract<7:0>(v12164))
  t1241 = (0x19 * extract<7:0>(v12164))
  t1242 = (0x1a * extract<7:0>(v12164))
  t1243 = (0x1b * extract<7:0>(v12164))
  t1244 = (0x1c * extract<7:0>(v12164))
  t1245 = (0x1d * extract<7:0>(v12164))
  t1246 = (0x1e * extract<7:0>(v12164))
  t1247 = (0x1f * extract<7:0>(v12164))
  t1248 = (0x20 * extract<7:0>(v12164))
  t1249 = (0x21 * extract<7:0>(v12164))
  t1250 = (0x22 * extract<7:0>(v12164))
  t1251 = (0x23 * extract<7:0>(v12164))
  t1252 = (0x24 * extract<7:0>(v12164))
  t1253 = (0x25 * extract<7:0>(v12164))
  t1254 = (0x26 * extract<7:0>(v12164))
  t1255 = (0x27 * extract<7:0>(v12164))
  t1256 = (0x28 * extract<7:0>(v12164))
  t1257 = (0x29 * extract<7:0>(v12164))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ef9c65: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a93bb6: mov rbp, rsp
    rbp = v2770;

    // 0x141a93bc5: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141a93bcd: mov edx, dword ptr [r12 + 0x120]
    rdx = t1;

    // 0x141a93be5: mov rcx, rsi
    rcx = v2792;

    // 0x141a93be8: mov r8, rsi
    r8 = v2792;

    // 0x141a93c0b: mov rcx, r8
    rcx = v2821;

    // 0x141a93c18: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141a93c34: or r9, rax
    r9 = v2927;

    // 0x141a93c3b: shr edx, 0x1f
    rdx = t2;

    // 0x141a93c49: mov rcx, rax
    rcx = v2971;

    // 0x141a93c4f: imul rcx, rdx
    rcx = t3;

    // 0x141a93c53: mov r14, rcx
    r14 = v2983;

    // 0x141a93c82: mov r11, rdx
    r11 = v3047;

    // 0x141a93c93: mov rdi, r15
    rdi = v2794;

    // 0x141a93c96: xor rdi, rsi
    rdi = v3062;

    // 0x141a93c9d: mov rcx, rdi
    rcx = v3073;

    // 0x141a93ca4: mov rdx, rdi
    rdx = v3073;

    // 0x141a93cb8: mov r9, r15
    r9 = v2794;

    // 0x141a93cbb: xor r9, r8
    r9 = v3102;

    // 0x141a93cc2: mov rcx, r9
    rcx = v3113;

    // 0x141a93cc9: mov r10, r9
    r10 = v3113;

    // 0x141a93cfb: mov rdi, r15
    rdi = v2794;

    // 0x141a93d02: xor rdi, rsi
    rdi = v3180;

    // 0x141a93d09: mov rcx, rdi
    rcx = v3202;

    // 0x141a93d10: mov r9, rdi
    r9 = v3202;

    // 0x141a93d40: mov rsi, r9
    rsi = v3269;

    // 0x141a93d47: sub rsi, r14
    rsi = t4;

    // 0x141a93d4a: imul rsi, r11
    rsi = v3292;

    // 0x141a93d5f: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x141a93d67: mov rdi, rax
    rdi = v2971;

    // 0x141a93d7d: or rcx, r8
    rcx = v3173;

    // 0x141a93d8e: xor r15, r8
    r15 = v3362;

    // 0x141a93d95: mov rcx, r15
    rcx = v3371;

    // 0x141a93d9c: mov r13, r15
    r13 = v3371;

    // 0x141a93dcc: imul r8, rcx
    r8 = v3439;

    // 0x141a93dd0: mov r13, rcx
    r13 = v3432;

    // 0x141a93deb: mov r11, r9
    r11 = v3269;

    // 0x141a93e04: mov r15, qword ptr [rbp - 0x40]
    r15 = v3017;

    // 0x141a93e08: or r15, r10
    r15 = v3464;

    // 0x141a93e0f: add r14, rsi
    r14 = v3522;

    // 0x141a93e1f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x141a93e23: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x141a93e3e: imul r10, r13
    r10 = v3582;

    // 0x141a93e42: mov rcx, r13
    rcx = v3445;

    // 0x141a93e58: add r8, rsi
    r8 = v3622;

    // 0x141a93e7b: imul rax, r13
    rax = v3661;

    // 0x141a93e97: add r10, rsi
    r10 = v3723;

    // 0x141a93ed5: mov r12, qword ptr [rbp - 0x70]
    r12 = v2953;

    // 0x141a93ed9: imul r9, r12
    r9 = t5;

    // 0x141a93edd: add r13, r9
    r13 = t6;

    // 0x141a93ee0: sub rsi, r13
    rsi = t7;

    // 0x141a93eed: add rdi, rsi
    rdi = t8;

    // 0x141a93ef0: imul r15, rcx
    r15 = v3779;

    // 0x141a93ef4: add rdi, r15
    rdi = t9;

    // 0x141a93efa: sub rax, r9
    rax = t10;

    // 0x141a93efd: mov r9, qword ptr [rbp - 8]
    r9 = v3047;

    // 0x141a93f01: imul rdi, r9
    rdi = v3823;

    // 0x141a93f05: sub rax, rdi
    rax = t11;

    // 0x141a93f08: add r13, qword ptr [rbp - 0x88]
    r13 = t12;

    // 0x141a93f0f: add r13, rdi
    r13 = t13;

    // 0x141a93f17: add r13, rax
    r13 = v3869;

    // 0x141a93f5f: imul rsi, r9
    rsi = v3939;

    // 0x141a93f77: mov r11, qword ptr [rbp - 0x78]
    r11 = v2794;

    // 0x141a93f7b: mov r9, r11
    r9 = v3990;

    // 0x141a93f7e: xor r9, rsi
    r9 = v3988;

    // 0x141a93f85: mov rcx, r9
    rcx = v4001;

    // 0x141a93f8c: mov rdi, r9
    rdi = v4001;

    // 0x141a93fa0: mov r13, r11
    r13 = v3990;

    // 0x141a93fa3: xor r13, r15
    r13 = v4030;

    // 0x141a93faa: mov rcx, r13
    rcx = v4041;

    // 0x141a93fb1: mov rdx, r13
    rdx = v4041;

    // 0x141a93fd3: mov rax, r12
    rax = v3787;

    // 0x141a93fd6: mov rsi, r12
    rsi = v3787;

    // 0x141a93fd9: imul rsi, rcx
    rsi = t14;

    // 0x141a93fee: add r12, rsi
    r12 = t15;

    // 0x141a93ff1: add r12, rdi
    r12 = t16;

    // 0x141a93ffe: mov r9, r11
    r9 = v3990;

    // 0x141a94001: xor r9, rdi
    r9 = v4138;

    // 0x141a94008: mov rcx, r9
    rcx = v4149;

    // 0x141a9400f: mov r13, r9
    r13 = v4149;

    // 0x141a9403a: mov r9, r11
    r9 = v3990;

    // 0x141a9403d: mov rsi, r11
    rsi = v3990;

    // 0x141a94040: xor r9, rdi
    r9 = v4205;

    // 0x141a94047: mov rcx, r9
    rcx = v4218;

    // 0x141a9404e: mov r13, r9
    r13 = v4218;

    // 0x141a94082: imul rdi, rax
    rdi = t17;

    // 0x141a9409d: mov rax, r11
    rax = v3990;

    // 0x141a940a0: xor rax, r15
    rax = v4317;

    // 0x141a940a7: mov rcx, rax
    rcx = v4328;

    // 0x141a940ae: mov r13, rax
    r13 = v4328;

    // 0x141a940cf: mov rax, qword ptr [rbp - 0x10]
    rax = v2934;

    // 0x141a940d3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2983;

    // 0x141a940d7: lea rax, [rcx + rax]
    rax = t18;

    // 0x141a940db: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x141a940df: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x141a940e9: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x141a940f4: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x141a940fc: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x141a94107: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x141a94112: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141a94120: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x141a9412e: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x141a94139: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x141a94147: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x141a94155: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3300;

    // 0x141a941a6: mov r9, rax
    r9 = v4576;

    // 0x141a941ba: mov rdi, rbx
    rdi = v4570;

    // 0x141a941bd: xor rdi, rax
    rdi = v4596;

    // 0x141a941c4: mov rcx, rdi
    rcx = v4607;

    // 0x141a941cb: mov rdx, rdi
    rdx = v4607;

    // 0x141a941df: mov r10, rbx
    r10 = v4570;

    // 0x141a941e2: xor r10, r8
    r10 = v4636;

    // 0x141a941e9: mov rcx, r10
    rcx = v4647;

    // 0x141a941f0: mov r14, r10
    r14 = v4647;

    // 0x141a94213: mov rax, qword ptr [rbp - 0x60]
    rax = v2914;

    // 0x141a94217: mov r9, qword ptr [rbp - 8]
    r9 = v3047;

    // 0x141a94222: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4098;

    // 0x141a94226: sub rcx, r12
    rcx = v4735;

    // 0x141a94233: add r13, rcx
    r13 = t19;

    // 0x141a94236: mov r12, rcx
    r12 = v4737;

    // 0x141a94239: imul r13, rax
    r13 = v4747;

    // 0x141a9425c: mov r8, rbx
    r8 = v4570;

    // 0x141a9425f: xor r8, rdi
    r8 = v4787;

    // 0x141a94266: mov rcx, r8
    rcx = v4798;

    // 0x141a9426d: mov r14, r8
    r14 = v4798;

    // 0x141a942a1: mov r14, rbx
    r14 = v4570;

    // 0x141a942ab: xor r14, r8
    r14 = v4871;

    // 0x141a942b2: mov rcx, r14
    rcx = v4893;

    // 0x141a942b9: mov r15, r14
    r15 = v4893;

    // 0x141a942e6: mov r10, rcx
    r10 = v4961;

    // 0x141a942f7: mov rdi, rbx
    rdi = v4570;

    // 0x141a942fa: xor rdi, rax
    rdi = v4981;

    // 0x141a94301: mov rcx, rdi
    rcx = v4992;

    // 0x141a94308: mov r8, rdi
    r8 = v4992;

    // 0x141a94323: lea rax, [r12 + r8]
    rax = t20;

    // 0x141a94327: sub rax, r13
    rax = t21;

    // 0x141a94334: add r11, rax
    r11 = t22;

    // 0x141a94337: mov r8, qword ptr [rbp - 0x38]
    r8 = v3445;

    // 0x141a9434c: mov rdx, rsi
    rdx = v4209;

    // 0x141a9434f: xor rdx, rax
    rdx = v5090;

    // 0x141a94356: mov rcx, rdx
    rcx = v5101;

    // 0x141a9435d: mov rdi, rdx
    rdi = v5101;

    // 0x141a9437e: lea rax, [r12 + rdi]
    rax = t23;

    // 0x141a94382: sub rax, r13
    rax = t24;

    // 0x141a94385: sub rax, r11
    rax = v5176;

    // 0x141a94392: add r9, rax
    r9 = t25;

    // 0x141a94395: imul r9, r8
    r9 = v5194;

    // 0x141a94399: lea rcx, [r11 + r13]
    rcx = v4757;

    // 0x141a943a1: mov rax, r12
    rax = v4755;

    // 0x141a943a4: sub rax, rcx
    rax = t26;

    // 0x141a943a7: sub rax, r9
    rax = t27;

    // 0x141a943b4: add r10, rax
    r10 = t28;

    // 0x141a943c1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4445;

    // 0x141a943c5: mov rax, rdi
    rax = v5249;

    // 0x141a943c8: xor rax, r15
    rax = t29;

    // 0x141a943cb: imul rax, r15
    rax = t30;

    // 0x141a943cf: mov rcx, rax
    rcx = v5260;

    // 0x141a943d2: shr rcx, 0x3c
    rcx = t31;

    // 0x141a943d6: mov r14, rax
    r14 = v5260;

    // 0x141a943d9: shr r14, 0x20
    r14 = t32;

    // 0x141a943dd: shr r14, cl
    r14 = t33;

    // 0x141a943e0: xor r14, rax
    r14 = t34;

    // 0x141a943ed: mov rax, rdi
    rax = v5249;

    // 0x141a943f0: xor rax, r12
    rax = t35;

    // 0x141a943f3: imul rax, r12
    rax = t36;

    // 0x141a943f7: mov rcx, rax
    rcx = v5307;

    // 0x141a943fa: shr rcx, 0x3c
    rcx = t37;

    // 0x141a943fe: mov rdx, rax
    rdx = v5307;

    // 0x141a94401: shr rdx, 0x20
    rdx = t38;

    // 0x141a94405: shr rdx, cl
    rdx = t39;

    // 0x141a94408: imul r14, r15
    r14 = t40;

    // 0x141a9440c: xor rdx, rax
    rdx = t41;

    // 0x141a9440f: imul rdx, r12
    rdx = t42;

    // 0x141a94413: xor r14, rdx
    r14 = t43;

    // 0x141a94420: mov r15, rdi
    r15 = v5249;

    // 0x141a94423: xor r15, rax
    r15 = t44;

    // 0x141a94426: imul r15, rax
    r15 = t45;

    // 0x141a9442a: mov rcx, r15
    rcx = v5369;

    // 0x141a9442d: shr rcx, 0x3c
    rcx = t46;

    // 0x141a94431: mov r12, r15
    r12 = v5369;

    // 0x141a94434: shr r12, 0x20
    r12 = t47;

    // 0x141a94438: shr r12, cl
    r12 = t48;

    // 0x141a94445: xor rcx, r14
    rcx = t49;

    // 0x141a94448: xor r12, r15
    r12 = t50;

    // 0x141a9444b: imul r12, rax
    r12 = t51;

    // 0x141a9444f: xor r12, rdx
    r12 = t52;

    // 0x141a9445c: xor r14, r12
    r14 = t53;

    // 0x141a9445f: or r14, rcx
    r14 = t54;

    // 0x141a9446c: mov r15, rdi
    r15 = v5249;

    // 0x141a9446f: xor r15, rax
    r15 = t55;

    // 0x141a94472: imul r15, rax
    r15 = t56;

    // 0x141a94476: mov rcx, r15
    rcx = v5452;

    // 0x141a94479: shr rcx, 0x3c
    rcx = t57;

    // 0x141a9447d: mov r12, r15
    r12 = v5452;

    // 0x141a94480: shr r12, 0x20
    r12 = t58;

    // 0x141a94484: shr r12, cl
    r12 = t59;

    // 0x141a94487: xor r12, r15
    r12 = t60;

    // 0x141a9448a: imul r12, rax
    r12 = t61;

    // 0x141a9448e: xor r12, rdx
    r12 = t62;

    // 0x141a9449b: xor rax, r12
    rax = t63;

    // 0x141a9449e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3464;

    // 0x141a944a5: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2914;

    // 0x141a944b5: or rax, r14
    rax = t64;

    // 0x141a944b8: sete sil
    rsi = t65;

    // 0x141a944c6: xor rdi, r8
    rdi = t66;

    // 0x141a944c9: imul rdi, r8
    rdi = t67;

    // 0x141a944cd: mov rcx, rdi
    rcx = v5552;

    // 0x141a944d0: shr rcx, 0x3c
    rcx = t68;

    // 0x141a944d4: mov r14, rdi
    r14 = v5552;

    // 0x141a944d7: shr r14, 0x20
    r14 = t69;

    // 0x141a944db: shr r14, cl
    r14 = t70;

    // 0x141a944e1: xor r14, rdi
    r14 = t71;

    // 0x141a944e4: imul r14, r8
    r14 = t72;

    // 0x141a944e8: xor r14, rdx
    r14 = t73;

    // 0x141a944f2: mov rax, qword ptr [rbp - 0x18]
    rax = v4755;

    // 0x141a944f6: add rax, r14
    rax = t74;

    // 0x141a944f9: sub rax, r13
    rax = t75;

    // 0x141a944fc: sub rax, r11
    rax = v5627;

    // 0x141a944ff: sub rax, r9
    rax = t76;

    // 0x141a94502: sub rax, r10
    rax = v5643;

    // 0x141a94505: mov rcx, rax
    rcx = v5651;

    // 0x141a94512: add rax, rcx
    rax = t77;

    // 0x141a94515: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4286;

    // 0x141a94519: add rcx, qword ptr [rbp - 0x98]
    rcx = t78;

    // 0x141a94520: add rcx, qword ptr [rbp - 0xa0]
    rcx = v5673;

    // 0x141a94527: add rcx, qword ptr [rbp - 8]
    rcx = t79;

    // 0x141a9452b: add rcx, r9
    rcx = t80;

    // 0x141a9452e: add rcx, r10
    rcx = v5697;

    // 0x141a94531: mov rdx, rcx
    rdx = v5705;

    // 0x141a9453e: add rcx, rdx
    rcx = t81;

    // 0x141a94545: mov r10, rsi
    r10 = v5581;

    // 0x141a9454f: add rcx, rax
    rcx = v5717;

    // 0x141a94560: mov rax, qword ptr [rbp - 0xb0]
    rax = v4406;

    // 0x141a94567: imul r15, rax
    r15 = t82;

    // 0x141a9456b: mov r8, qword ptr [rbp - 0x110]
    r8 = v2792;

    // 0x141a94572: sub rax, r8
    rax = t83;

    // 0x141a94575: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4576;

    // 0x141a9457c: or rdi, qword ptr [rbp - 0x70]
    rdi = v2953;

    // 0x141a94580: mov rsi, rbx
    rsi = v5512;

    // 0x141a9458b: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4555;

    // 0x141a94592: mov rdx, r13
    rdx = v5807;

    // 0x141a94598: mov rcx, rdi
    rcx = v5781;

    // 0x141a9459b: mov r11, rdi
    r11 = v5781;

    // 0x141a9459e: imul rcx, rax
    rcx = t84;

    // 0x141a945a2: lea rdi, [rcx + r8]
    rdi = t85;

    // 0x141a945a6: sub rdx, rdi
    rdx = t86;

    // 0x141a945a9: mov r9, qword ptr [rbp - 0x10]
    r9 = v4717;

    // 0x141a945ad: imul rdx, r9
    rdx = v5828;

    // 0x141a945b1: add rcx, rdx
    rcx = t87;

    // 0x141a945b4: sub rax, rcx
    rax = t88;

    // 0x141a945b7: sub r15, rdi
    r15 = t89;

    // 0x141a945ba: lea rcx, [rdi + rdx]
    rcx = t90;

    // 0x141a945be: sub r15, rdx
    r15 = t91;

    // 0x141a945c1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4961;

    // 0x141a945c5: mov rdx, rbx
    rdx = v5876;

    // 0x141a945c8: mov r14, qword ptr [rbp - 0x38]
    r14 = v5072;

    // 0x141a945cc: or rdx, r14
    rdx = v5880;

    // 0x141a945d3: imul rax, rdx
    rax = v5850;

    // 0x141a945d7: add rcx, rax
    rcx = t92;

    // 0x141a945da: sub r15, rax
    r15 = t93;

    // 0x141a945dd: or r12, r10
    r12 = v5729;

    // 0x141a945e4: add r15, rcx
    r15 = v5904;

    // 0x141a945e7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4419;

    // 0x141a945eb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4432;

    // 0x141a945f2: sub rdx, rcx
    rdx = t94;

    // 0x141a945f5: mov rax, r11
    rax = v5820;

    // 0x141a945f8: mov r10, r11
    r10 = v5820;

    // 0x141a945ff: imul rax, rdx
    rax = t95;

    // 0x141a94603: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4484;

    // 0x141a94607: sub rdi, rcx
    rdi = t96;

    // 0x141a9460a: add rcx, rax
    rcx = t97;

    // 0x141a9460d: sub rdi, rax
    rdi = t98;

    // 0x141a94610: sub rdx, rax
    rdx = t99;

    // 0x141a94613: imul rdi, r9
    rdi = v5988;

    // 0x141a94617: add rcx, rdi
    rcx = t100;

    // 0x141a9461a: mov rax, rdx
    rax = v5996;

    // 0x141a9461d: sub rax, rdi
    rax = t101;

    // 0x141a94620: mov r9, r12
    r9 = v5920;

    // 0x141a94623: mov rdi, r14
    rdi = v5880;

    // 0x141a94626: or r9, r14
    r9 = v5880;

    // 0x141a94629: or r9, rbx
    r9 = v6030;

    // 0x141a94630: imul rax, r9
    rax = v6018;

    // 0x141a94634: add rax, rcx
    rax = t102;

    // 0x141a94647: or r14, qword ptr [rbp - 0x40]
    r14 = v3017;

    // 0x141a9464b: mov r11, qword ptr [rbp - 0x78]
    r11 = v2794;

    // 0x141a9464f: sub r8, r11
    r8 = v5769;

    // 0x141a94652: or r14, rdi
    r14 = v6028;

    // 0x141a94659: or r14, r12
    r14 = v6108;

    // 0x141a9465c: or r14, rbx
    r14 = v6126;

    // 0x141a9465f: imul r14, r8
    r14 = v6100;

    // 0x141a9466d: mov rax, qword ptr [rbp - 0x88]
    rax = v3324;

    // 0x141a9467c: add rcx, rax
    rcx = v6146;

    // 0x141a94683: mov rax, r13
    rax = v5807;

    // 0x141a94686: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4497;

    // 0x141a9468d: or rax, rdx
    rax = v6177;

    // 0x141a94690: lea rcx, [rdx + r13]
    rcx = v6177;

    // 0x141a94694: mov rsi, rcx
    rsi = v6186;

    // 0x141a9469a: add r14, r11
    r14 = v6140;

    // 0x141a9469d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4458;

    // 0x141a946a4: mov r8, r12
    r8 = v6206;

    // 0x141a946a7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4525;

    // 0x141a946ae: sub r8, rdi
    r8 = v6208;

    // 0x141a946b1: mov rax, r10
    rax = v5953;

    // 0x141a946b4: imul rax, r8
    rax = t103;

    // 0x141a946b8: add rdi, rax
    rdi = v6222;

    // 0x141a946c5: mov r9, r13
    r9 = v5807;

    // 0x141a946cb: and rsi, rbx
    rsi = t104;

    // 0x141a946ce: shr rdx, 0x28
    rdx = t105;

    // 0x141a946d9: or r10d, edx
    r10 = t106;

    // 0x141a946df: adc r13d, edx
    r13 = t107;

    // 0x141a946e8: sbb r13d, r10d
    r13 = t108;

    // 0x141a946eb: shl r13, 0x28
    r13 = t109;

    // 0x141a946ef: sub rcx, rdi
    rcx = t110;

    // 0x141a946f2: add rcx, r13
    rcx = t111;

    // 0x141a946f5: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6332;

    // 0x141a946fa: add rax, rcx
    rax = t112;

    // 0x141a946fd: sub r8, rax
    r8 = t113;

    // 0x141a9470a: imul rbx, r12
    rbx = t114;

    // 0x141a9470e: sub rbx, rdi
    rbx = t115;

    // 0x141a94711: lea rax, [rdi + rcx]
    rax = t116;

    // 0x141a94715: sub rbx, rcx
    rbx = t117;

    // 0x141a94718: imul r8, qword ptr [rbp - 0x18]
    r8 = v6352;

    // 0x141a9471d: add rax, r8
    rax = t118;

    // 0x141a94720: sub rbx, r8
    rbx = t119;

    // 0x141a94723: mov r12, qword ptr [rbp - 8]
    r12 = v5920;

    // 0x141a9472b: add rbx, rax
    rbx = v6388;

    // 0x141a9473c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4471;

    // 0x141a94743: sub rax, rsi
    rax = t120;

    // 0x141a94750: mov r13, r11
    r13 = v6098;

    // 0x141a94753: mov r10, r11
    r10 = v6098;

    // 0x141a94756: xor r10, rdx
    r10 = v6437;

    // 0x141a9475d: mov rcx, r10
    rcx = v6450;

    // 0x141a94764: mov r9, r10
    r9 = v6450;

    // 0x141a94778: add r8, rax
    r8 = t121;

    // 0x141a94785: xor r13, rax
    r13 = v6489;

    // 0x141a9478c: mov rcx, r13
    rcx = v6498;

    // 0x141a94793: mov r11, r13
    r11 = v6498;

    // 0x141a947c5: mov rax, rsi
    rax = v6427;

    // 0x141a947c8: imul rax, rdx
    rax = t122;

    // 0x141a947dd: imul rcx, rsi
    rcx = t123;

    // 0x141a947e1: imul r8, qword ptr [rbp - 0x20]
    r8 = t124;

    // 0x141a947e6: lea r9, [rsi + r8]
    r9 = t125;

    // 0x141a947ea: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4540;

    // 0x141a947f1: sub rdi, r9
    rdi = t126;

    // 0x141a947f4: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6598;

    // 0x141a947f9: add r8, rdi
    r8 = t127;

    // 0x141a947fc: sub rdx, r8
    rdx = t128;

    // 0x141a947ff: sub rdx, rsi
    rdx = t129;

    // 0x141a94802: sub rax, r8
    rax = t130;

    // 0x141a9480a: sub rdx, rax
    rdx = v6626;

    // 0x141a94817: add r10, rdx
    r10 = t131;

    // 0x141a9481a: sub rcx, r8
    rcx = t132;

    // 0x141a9481d: add rdi, r9
    rdi = t133;

    // 0x141a94820: sub rcx, rax
    rcx = v6664;

    // 0x141a94823: add rdi, rax
    rdi = v6672;

    // 0x141a94826: imul r10, qword ptr [rbp - 0x38]
    r10 = v6656;

    // 0x141a9482b: sub rcx, r10
    rcx = t134;

    // 0x141a9482e: add rdi, r10
    rdi = t135;

    // 0x141a94835: add rdi, rcx
    rdi = v6708;

    // 0x141a94838: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4445;

    // 0x141a9483c: mov edx, esi
    rdx = t136;

    // 0x141a94844: and edx, r11d
    rdx = t137;

    // 0x141a94847: mov eax, esi
    rax = t138;

    // 0x141a94849: and eax, 0x72739e
    rax = t139;

    // 0x141a9484e: add eax, eax
    rax = t140;

    // 0x141a94850: lea r10d, [rsi + 0x172739e]
    r10 = t141;

    // 0x141a94857: and r10d, r11d
    r10 = t142;

    // 0x141a9485a: neg eax
    rax = t143;

    // 0x141a9485c: lea ecx, [rsi + rax]
    rcx = t144;

    // 0x141a9485f: add ecx, 0x172739e
    rcx = t145;

    // 0x141a94865: and ecx, r11d
    rcx = t146;

    // 0x141a94868: mov r8, rsi
    r8 = v6728;

    // 0x141a9486b: shr r8, 0x19
    r8 = t147;

    // 0x141a9486f: mov r9d, r8d
    r9 = t148;

    // 0x141a94872: and r9d, r11d
    r9 = t149;

    // 0x141a9487b: mov r11, rsi
    r11 = v6728;

    // 0x141a9487e: shr r11, 0x18
    r11 = t150;

    // 0x141a94882: and r11d, 0x1e00945
    r11 = t151;

    // 0x141a9488e: seta al
    rax = t152;

    // 0x141a94894: adc r8d, 0x1f004a2
    r8 = t153;

    // 0x141a9489b: mov r10d, r8d
    r10 = t153;

    // 0x141a9489e: sub r10d, r11d
    r10 = t154;

    // 0x141a948a1: sub r10d, eax
    r10 = t155;

    // 0x141a948a4: mov edx, r10d
    rdx = t155;

    // 0x141a948a7: shl r10, 0x19
    r10 = t156;

    // 0x141a948ab: or rcx, r10
    rcx = t157;

    // 0x141a948ae: and edx, r13d
    rdx = t158;

    // 0x141a948b1: and r8d, r13d
    r8 = t159;

    // 0x141a948b4: mov r10, rsi
    r10 = v6728;

    // 0x141a948b7: shr r10, 0x32
    r10 = t160;

    // 0x141a948bb: shr rsi, 0x31
    rsi = t161;

    // 0x141a948bf: and esi, 0x17ab
    rsi = t162;

    // 0x141a948c5: add r11d, eax
    r11 = t163;

    // 0x141a948c8: neg r11d
    r11 = t164;

    // 0x141a948d5: sete r13b
    r13 = t165;

    // 0x141a948d9: and r13d, eax
    r13 = t166;

    // 0x141a948e1: seta al
    rax = t167;

    // 0x141a948ee: mov r11, qword ptr [rbp - 0x120]
    r11 = v3881;

    // 0x141a948f5: mov r12, qword ptr [rbp - 0x118]
    r12 = v3969;

    // 0x141a94900: or eax, r13d
    rax = t168;

    // 0x141a94903: add eax, esi
    rax = t169;

    // 0x141a94908: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x141a9490c: mov r11, qword ptr [rbp - 0x48]
    r11 = v5742;

    // 0x141a94919: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6059;

    // 0x141a94927: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6156;

    // 0x141a9493b: adc r10w, 0
    r10 = t170;

    // 0x141a94948: sub r10d, eax
    r10 = t171;

    // 0x141a94955: and rcx, rax
    rcx = t172;

    // 0x141a94958: add r10d, 0x2bd5
    r10 = t173;

    // 0x141a9495f: shl r10, 0x32
    r10 = t174;

    // 0x141a94963: or rcx, r10
    rcx = t175;

    // 0x141a94966: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4510;

    // 0x141a9496d: sub rdx, rcx
    rdx = t176;

    // 0x141a94970: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5820;

    // 0x141a94974: imul rdi, rdx
    rdi = t177;

    // 0x141a94978: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4570;

    // 0x141a9497f: sub rsi, rcx
    rsi = t178;

    // 0x141a94982: lea rax, [rdi + rcx]
    rax = t179;

    // 0x141a94986: sub rsi, rdi
    rsi = t180;

    // 0x141a94989: sub rdx, rdi
    rdx = t181;

    // 0x141a9498c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4717;

    // 0x141a94990: imul rsi, rdi
    rsi = v7215;

    // 0x141a94994: add rax, rsi
    rax = t182;

    // 0x141a94997: sub rdx, rsi
    rdx = t183;

    // 0x141a9499a: imul rdx, qword ptr [rbp - 0x50]
    rdx = v7245;

    // 0x141a9499f: add rdx, rax
    rdx = t184;

    // 0x141a949c0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5141;

    // 0x141a949c4: sub rdx, rax
    rdx = v7290;

    // 0x141a949d4: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7302;

    // 0x141a949d9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4393;

    // 0x141a949e0: add rax, rsi
    rax = v7314;

    // 0x141a94a00: mov r10, qword ptr [rbp - 8]
    r10 = v5920;

    // 0x141a94a08: add rdx, rcx
    rdx = v7344;

    // 0x141a94a1d: add rax, qword ptr [rbp - 0xe0]
    rax = t185;

    // 0x141a94a39: add rcx, rax
    rcx = v7393;

    // 0x141a94a56: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2953;

    // 0x141a94a5a: imul r8, rsi
    r8 = t186;

    // 0x141a94a68: imul rsi, rax
    rsi = t187;

    // 0x141a94a76: add rax, rsi
    rax = t188;

    // 0x141a94a81: sub rsi, rax
    rsi = v7440;

    // 0x141a94a8e: add rcx, rsi
    rcx = t189;

    // 0x141a94a91: imul rcx, rdi
    rcx = v7468;

    // 0x141a94a95: sub rsi, rcx
    rsi = t190;

    // 0x141a94aa2: add rdx, rsi
    rdx = t191;

    // 0x141a94aa5: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7490;

    // 0x141a94aaa: sub rsi, rdx
    rsi = t192;

    // 0x141a94aad: mov rdi, rsi
    rdi = v7502;

    // 0x141a94aba: add rsi, rdi
    rsi = t193;

    // 0x141a94ac1: add r8, qword ptr [rbp - 0x128]
    r8 = t194;

    // 0x141a94ac8: add r8, rax
    r8 = v7526;

    // 0x141a94acb: add r8, rcx
    r8 = t195;

    // 0x141a94ace: add r8, rdx
    r8 = t196;

    // 0x141a94ad1: add r8, rsi
    r8 = v7550;

    // 0x141a94ade: add rax, r8
    rax = t197;

    // 0x141a94ae1: add rax, r11
    rax = t198;

    // 0x141a94aeb: pop rbp
    rbp = v2057;

    // 0x141277f7b: mov rbp, rsp
    rbp = v7597;

    // 0x141277f85: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v7103;

    // 0x141277f8d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141277f9c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7358;

    // 0x141277fd0: mov rax, rcx
    rax = v7619;

    // 0x141277fd3: mov rbx, rcx
    rbx = v7619;

    // 0x141277ffa: imul rdi, r14
    rdi = v7713;

    // 0x14127800b: mov r11, rsi
    r11 = v7727;

    // 0x141278015: mov rsi, r8
    rsi = v7621;

    // 0x141278062: mov r10, qword ptr [r12 + 0x170]
    r10 = v7257;

    // 0x14127806a: add r10, rsi
    r10 = t199;

    // 0x141278074: mov r13, rsi
    r13 = v7813;

    // 0x14127807b: imul r9, r14
    r9 = v7776;

    // 0x14127807f: imul r8, r14
    r8 = v7803;

    // 0x1412780e7: mov r10d, dword ptr [r12 + 0x120]
    r10 = t200;

    // 0x1412780ef: shr r10d, 0x1f
    r10 = t201;

    // 0x1412780f7: imul rbx, r10
    rbx = t202;

    // 0x1412780fb: add rcx, rbx
    rcx = t203;

    // 0x14127810e: mov rax, qword ptr [r12]
    rax = v7055;

    // 0x141278119: mov rax, qword ptr [r12 + 8]
    rax = v5931;

    // 0x141278122: mov rax, qword ptr [r12 + 0x30]
    rax = v7079;

    // 0x14127812e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141278137: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141278146: mov rax, qword ptr [r12 + 0xe8]
    rax = v6410;

    // 0x141278155: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14127815d: mov r11, qword ptr [r12 + 0x100]
    r11 = v6720;

    // 0x14127816c: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x141278178: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x141278197: add r13, qword ptr [r8 + r15]
    r13 = v7842;

    // 0x1412781a2: imul rcx, rsi
    rcx = v8001;

    // 0x1412781a6: sub r10, rcx
    r10 = t204;

    // 0x1412781a9: add rcx, r15
    rcx = t205;

    // 0x1412781ba: add rcx, r10
    rcx = t206;

    // 0x1412781bd: mov rbx, rcx
    rbx = v8223;

    // 0x1412781ca: mov rdi, rdx
    rdi = v7634;

    // 0x1412781dd: mov r14, rdi
    r14 = v8235;

    // 0x141278208: mov r15, qword ptr [rbp - 8]
    r15 = v7667;

    // 0x14127820c: imul r8, r15
    r8 = v8276;

    // 0x141278224: mov r9, rax
    r9 = v8104;

    // 0x141278227: xor r9, r8
    r9 = v8327;

    // 0x14127822e: mov rcx, r9
    rcx = v8338;

    // 0x141278235: mov rdi, r9
    rdi = v8338;

    // 0x141278249: mov r11, rax
    r11 = v8104;

    // 0x14127824c: xor r11, r10
    r11 = v8367;

    // 0x141278253: mov rcx, r11
    rcx = v8378;

    // 0x14127825a: mov rdx, r11
    rdx = v8378;

    // 0x14127827c: mov r10, rax
    r10 = v8104;

    // 0x14127827f: xor r10, r9
    r10 = v8429;

    // 0x141278286: mov rcx, r10
    rcx = v8440;

    // 0x14127828d: mov r8, r10
    r8 = v8440;

    // 0x1412782ab: mov r10, rax
    r10 = v8104;

    // 0x1412782ae: xor r10, r9
    r10 = v8487;

    // 0x1412782b5: mov rcx, r10
    rcx = v8498;

    // 0x1412782bc: mov r11, r10
    r11 = v8498;

    // 0x1412782ea: imul rbx, r15
    rbx = v8231;

    // 0x14127831e: xor rax, r9
    rax = v8622;

    // 0x141278325: mov rcx, rax
    rcx = v8631;

    // 0x14127832c: mov r10, rax
    r10 = v8631;

    // 0x141278378: sub rax, r8
    rax = v8734;

    // 0x14127837b: imul rax, rcx
    rax = v8736;

    // 0x14127837f: add rax, r8
    rax = v8744;

    // 0x14127838c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8132;

    // 0x141278390: mov r9, rdi
    r9 = v8758;

    // 0x141278393: xor r9, rdx
    r9 = t207;

    // 0x141278396: imul r9, rdx
    r9 = t208;

    // 0x14127839a: mov rcx, r9
    rcx = v8769;

    // 0x14127839d: shr rcx, 0x3c
    rcx = t209;

    // 0x1412783a1: mov r8, r9
    r8 = v8769;

    // 0x1412783a4: shr r8, 0x20
    r8 = t210;

    // 0x1412783a8: shr r8, cl
    r8 = t211;

    // 0x1412783ab: xor r8, r9
    r8 = t212;

    // 0x1412783b8: mov r11, rdi
    r11 = v8758;

    // 0x1412783bb: mov r15, rdi
    r15 = v8758;

    // 0x1412783be: xor r11, r10
    r11 = t213;

    // 0x1412783c1: imul r11, r10
    r11 = t214;

    // 0x1412783c5: mov rcx, r11
    rcx = v8818;

    // 0x1412783c8: shr rcx, 0x3c
    rcx = t215;

    // 0x1412783cc: mov r9, r11
    r9 = v8818;

    // 0x1412783cf: shr r9, 0x20
    r9 = t216;

    // 0x1412783d3: shr r9, cl
    r9 = t217;

    // 0x1412783d6: imul r8, rdx
    r8 = t218;

    // 0x1412783da: xor r9, r11
    r9 = t219;

    // 0x1412783dd: imul r9, r10
    r9 = t220;

    // 0x1412783e1: xor r9, r8
    r9 = t221;

    // 0x1412783ee: mov r10, rdi
    r10 = v8758;

    // 0x1412783f1: xor r10, rdx
    r10 = t222;

    // 0x1412783f4: imul r10, rdx
    r10 = t223;

    // 0x1412783f8: mov rcx, r10
    rcx = v8880;

    // 0x1412783fb: shr rcx, 0x3c
    rcx = t224;

    // 0x1412783ff: mov r11, r10
    r11 = v8880;

    // 0x141278402: shr r11, 0x20
    r11 = t225;

    // 0x141278406: shr r11, cl
    r11 = t226;

    // 0x141278413: xor rcx, r9
    rcx = t227;

    // 0x141278416: xor r11, r10
    r11 = t228;

    // 0x141278419: imul r11, rdx
    r11 = t229;

    // 0x14127841d: xor r11, r8
    r11 = t230;

    // 0x14127842a: xor r9, r11
    r9 = t231;

    // 0x14127842f: and bl, byte ptr [rbp - 0x10]
    rbx = t232;

    // 0x14127843f: movzx edx, bl
    rdx = t233;

    // 0x141278446: imul r14, rdx
    r14 = t234;

    // 0x14127844a: or r9, rcx
    r9 = t235;

    // 0x141278454: sete bl
    rbx = t236;

    // 0x141278457: and bl, sil
    rbx = t237;

    // 0x141278464: mov r9, rdi
    r9 = v8758;

    // 0x141278467: xor r9, rsi
    r9 = t238;

    // 0x14127846a: imul r9, rsi
    r9 = t239;

    // 0x14127846e: mov rcx, r9
    rcx = v9021;

    // 0x141278471: shr rcx, 0x3c
    rcx = t240;

    // 0x141278475: mov r10, r9
    r10 = v9021;

    // 0x141278478: shr r10, 0x20
    r10 = t241;

    // 0x14127847c: shr r10, cl
    r10 = t242;

    // 0x14127847f: xor r10, r9
    r10 = t243;

    // 0x141278482: imul r10, rsi
    r10 = t244;

    // 0x141278486: xor r10, r8
    r10 = t245;

    // 0x141278496: xor rsi, r10
    rsi = t246;

    // 0x1412784a0: sete r13b
    r13 = t247;

    // 0x1412784ae: mov r9, rdi
    r9 = v8758;

    // 0x1412784b1: xor r9, rsi
    r9 = t248;

    // 0x1412784b4: imul r9, rsi
    r9 = t249;

    // 0x1412784b8: mov rcx, r9
    rcx = v9108;

    // 0x1412784bb: shr rcx, 0x3c
    rcx = t250;

    // 0x1412784bf: mov rdi, r9
    rdi = v9108;

    // 0x1412784c2: shr rdi, 0x20
    rdi = t251;

    // 0x1412784c6: shr rdi, cl
    rdi = t252;

    // 0x1412784c9: movzx ecx, bl
    rcx = t253;

    // 0x1412784cc: and r13d, ecx
    r13 = t254;

    // 0x1412784d3: xor rdi, r9
    rdi = t255;

    // 0x1412784d6: imul rdi, rsi
    rdi = t256;

    // 0x1412784da: xor rdi, r8
    rdi = t257;

    // 0x1412784ee: mov rdx, r15
    rdx = v8809;

    // 0x1412784f1: mov r9, r15
    r9 = v8809;

    // 0x1412784f4: xor r9, r8
    r9 = t258;

    // 0x1412784f7: imul r9, r8
    r9 = t259;

    // 0x1412784fb: mov rcx, r9
    rcx = v9202;

    // 0x1412784fe: shr rcx, 0x3c
    rcx = t260;

    // 0x141278502: mov rsi, r9
    rsi = v9202;

    // 0x141278505: shr rsi, 0x20
    rsi = t261;

    // 0x141278509: shr rsi, cl
    rsi = t262;

    // 0x141278516: mov r11, r15
    r11 = v8809;

    // 0x141278519: xor r11, r10
    r11 = t263;

    // 0x14127851c: imul r11, r10
    r11 = t264;

    // 0x141278520: mov rcx, r11
    rcx = v9242;

    // 0x141278523: shr rcx, 0x3c
    rcx = t265;

    // 0x141278527: mov rbx, r11
    rbx = v9242;

    // 0x14127852a: shr rbx, 0x20
    rbx = t266;

    // 0x14127852e: shr rbx, cl
    rbx = t267;

    // 0x141278531: xor rsi, r9
    rsi = t268;

    // 0x141278534: imul rsi, r8
    rsi = t269;

    // 0x141278538: xor rbx, r11
    rbx = t270;

    // 0x14127853b: imul rbx, r10
    rbx = t271;

    // 0x14127853f: xor rbx, rsi
    rbx = t272;

    // 0x14127854c: xor r10, rbx
    r10 = t273;

    // 0x141278559: mov r9, r15
    r9 = v8809;

    // 0x14127855c: xor r9, r8
    r9 = t274;

    // 0x14127855f: imul r9, r8
    r9 = t275;

    // 0x141278563: mov rcx, r9
    rcx = v9320;

    // 0x141278566: shr rcx, 0x3c
    rcx = t276;

    // 0x14127856a: mov r11, r9
    r11 = v9320;

    // 0x14127856d: shr r11, 0x20
    r11 = t277;

    // 0x141278571: shr r11, cl
    r11 = t278;

    // 0x141278574: xor r11, r9
    r11 = t279;

    // 0x141278577: imul r11, r8
    r11 = t280;

    // 0x14127857b: xor r11, rsi
    r11 = t281;

    // 0x141278588: xor rcx, r11
    rcx = t282;

    // 0x14127858b: mov rbx, rdi
    rbx = v9171;

    // 0x14127858e: sub rbx, rax
    rbx = t283;

    // 0x141278591: sub rbx, r14
    rbx = t284;

    // 0x14127859e: add rbx, rdi
    rbx = t285;

    // 0x1412785a1: imul rbx, r13
    rbx = t286;

    // 0x1412785a5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8235;

    // 0x1412785b3: mov r9, qword ptr [rbp - 8]
    r9 = v7667;

    // 0x1412785ba: lea r8, [r14 + rbx]
    r8 = t287;

    // 0x1412785be: add r8, rax
    r8 = t288;

    // 0x1412785cb: sub r15, r8
    r15 = t289;

    // 0x1412785d6: imul r15, rdi
    r15 = v9442;

    // 0x1412785da: or rcx, r10
    rcx = t290;

    // 0x1412785dd: sete r10b
    r10 = t291;

    // 0x1412785e1: and r10b, r9b
    r10 = t292;

    // 0x1412785ee: mov r11, rdx
    r11 = v9191;

    // 0x1412785f1: xor r11, rdi
    r11 = t293;

    // 0x1412785f4: imul r11, rdi
    r11 = t294;

    // 0x1412785f8: mov rcx, r11
    rcx = v9494;

    // 0x1412785fb: shr rcx, 0x3c
    rcx = t295;

    // 0x141278606: mov r12, r11
    r12 = v9494;

    // 0x141278609: shr r12, 0x20
    r12 = t296;

    // 0x14127860d: shr r12, cl
    r12 = t297;

    // 0x141278610: xor r12, r11
    r12 = t298;

    // 0x141278613: imul r12, rdi
    r12 = t299;

    // 0x141278617: xor r12, rsi
    r12 = t300;

    // 0x14127862c: sete dil
    rdi = t301;

    // 0x141278630: movzx ecx, r10b
    rcx = t302;

    // 0x141278634: and edi, ecx
    rdi = t303;

    // 0x141278636: mov r12, rdi
    r12 = v9571;

    // 0x141278643: xor rdx, rdi
    rdx = t304;

    // 0x141278646: imul rdx, rdi
    rdx = t305;

    // 0x14127864a: mov rcx, rdx
    rcx = v9589;

    // 0x14127864d: shr rcx, 0x3c
    rcx = t306;

    // 0x141278651: mov r9, rdx
    r9 = v9589;

    // 0x141278654: shr r9, 0x20
    r9 = t307;

    // 0x141278658: shr r9, cl
    r9 = t308;

    // 0x14127865b: xor r9, rdx
    r9 = t309;

    // 0x14127865e: imul r9, rdi
    r9 = t310;

    // 0x141278662: xor r9, rsi
    r9 = t311;

    // 0x14127866c: mov rcx, r9
    rcx = v9629;

    // 0x14127866f: sub rcx, rax
    rcx = t312;

    // 0x141278672: sub rcx, r14
    rcx = t313;

    // 0x141278675: sub rcx, rbx
    rcx = t314;

    // 0x141278678: sub rcx, r15
    rcx = t315;

    // 0x141278685: add rax, rcx
    rax = t316;

    // 0x141278688: add r8, qword ptr [rbp - 0xa8]
    r8 = t317;

    // 0x14127868f: add r8, r15
    r8 = t318;

    // 0x14127869c: add rcx, r8
    rcx = t319;

    // 0x14127869f: imul rax, r12
    rax = t320;

    // 0x1412786a3: add rcx, rax
    rcx = t321;

    // 0x1412786b0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8078;

    // 0x1412786b7: mov esi, r9d
    rsi = t322;

    // 0x1412786ba: and esi, r10d
    rsi = t323;

    // 0x1412786c3: mov eax, r9d
    rax = t324;

    // 0x1412786c6: and eax, r8d
    rax = t325;

    // 0x1412786c9: add eax, eax
    rax = t326;

    // 0x1412786cb: add r8d, r9d
    r8 = t327;

    // 0x1412786ce: and r8d, r10d
    r8 = t328;

    // 0x1412786d1: neg eax
    rax = t329;

    // 0x1412786d3: add eax, r9d
    rax = t330;

    // 0x1412786d6: add eax, 0xa5e52
    rax = t331;

    // 0x1412786db: and eax, r10d
    rax = t332;

    // 0x1412786de: mov rcx, r9
    rcx = v9742;

    // 0x1412786e1: shr rcx, 0x16
    rcx = t333;

    // 0x1412786e5: mov edx, ecx
    rdx = t334;

    // 0x1412786e7: and edx, r10d
    rdx = t335;

    // 0x1412786ea: mov rdi, r9
    rdi = v9742;

    // 0x1412786ed: shr rdi, 0x15
    rdi = t336;

    // 0x1412786f1: and edi, 0x77260
    rdi = t337;

    // 0x1412786fc: seta bl
    rbx = t338;

    // 0x141278702: adc ecx, 0x3b930
    rcx = t339;

    // 0x141278708: mov esi, ecx
    rsi = t339;

    // 0x14127870a: sub esi, edi
    rsi = t340;

    // 0x14127870c: sub esi, ebx
    rsi = t341;

    // 0x14127870e: mov r8d, esi
    r8 = t341;

    // 0x141278711: shl rsi, 0x16
    rsi = t342;

    // 0x141278715: or rax, rsi
    rax = t343;

    // 0x141278718: and r8d, r10d
    r8 = t344;

    // 0x14127871b: mov rsi, r9
    rsi = v9742;

    // 0x14127871e: shr rsi, 0x2c
    rsi = t345;

    // 0x141278722: shr r9, 0x2b
    r9 = t346;

    // 0x141278726: and r9d, 0xf92de
    r9 = t347;

    // 0x14127872d: and ecx, r10d
    rcx = t348;

    // 0x141278733: or edi, ebx
    rdi = t349;

    // 0x141278735: sete r10b
    r10 = t350;

    // 0x141278739: and r10d, ebx
    r10 = t351;

    // 0x141278741: seta dil
    rdi = t352;

    // 0x141278745: or edi, r10d
    rdi = t353;

    // 0x141278748: or edi, r9d
    rdi = t354;

    // 0x14127874d: adc esi, 0
    rsi = t355;

    // 0x141278750: sub esi, edi
    rsi = t356;

    // 0x141278752: add esi, 0xfc96f
    rsi = t357;

    // 0x141278758: shl rsi, 0x2c
    rsi = t358;

    // 0x141278766: and rax, rcx
    rax = t359;

    // 0x141278769: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8039;

    // 0x14127876d: sub rax, rcx
    rax = t360;

    // 0x141278770: add rax, rsi
    rax = t361;

    // 0x141278773: imul rax, qword ptr [rbp - 0x98]
    rax = v10095;

    // 0x141278785: mov rdx, rcx
    rdx = v10085;

    // 0x141278788: imul rdx, r14
    rdx = t362;

    // 0x14127878c: sub rdx, rax
    rdx = t363;

    // 0x14127878f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8966;

    // 0x141278793: imul rdx, rdi
    rdx = t364;

    // 0x141278797: add rdx, rax
    rdx = t365;

    // 0x14127879a: lea rax, [rdx + rcx]
    rax = t366;

    // 0x14127879e: mov r8, rcx
    r8 = v10085;

    // 0x1412787a1: neg rdx
    rdx = t367;

    // 0x1412787a4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8235;

    // 0x1412787ae: mov r15, qword ptr [rbp - 0x90]
    r15 = v8158;

    // 0x1412787b5: mov rsi, r15
    rsi = v10166;

    // 0x1412787bb: mov rcx, rdx
    rcx = v10141;

    // 0x1412787be: sub rdx, r8
    rdx = t368;

    // 0x1412787c8: add rsi, rdx
    rsi = v10179;

    // 0x1412787cb: add r14, rdx
    r14 = v10179;

    // 0x1412787ce: mov r10, qword ptr [rbp - 0x70]
    r10 = v9142;

    // 0x1412787d2: imul rcx, r10
    rcx = t369;

    // 0x1412787d6: add rax, rcx
    rax = t370;

    // 0x1412787d9: sub rsi, rcx
    rsi = t371;

    // 0x1412787dc: sub r14, rcx
    r14 = t372;

    // 0x1412787df: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9450;

    // 0x1412787e3: imul rsi, rcx
    rsi = v10228;

    // 0x1412787e7: add rax, rsi
    rax = t373;

    // 0x1412787ea: sub r14, rsi
    r14 = t374;

    // 0x1412787ed: imul r14, r12
    r14 = t375;

    // 0x1412787f1: add r14, rax
    r14 = t376;

    // 0x1412787f4: mov rax, qword ptr [rbp - 0x50]
    rax = v8119;

    // 0x1412787f8: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8052;

    // 0x1412787ff: sub rax, rdx
    rax = t377;

    // 0x141278802: mov rsi, r12
    rsi = v9578;

    // 0x141278805: or rsi, rcx
    rsi = t378;

    // 0x14127880c: imul rax, rsi
    rax = t379;

    // 0x141278810: add rax, rdx
    rax = t380;

    // 0x141278820: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8065;

    // 0x141278824: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8145;

    // 0x141278828: sub rcx, rdx
    rcx = v10344;

    // 0x141278835: or r8, r12
    r8 = v9578;

    // 0x141278840: imul rcx, r8
    rcx = t381;

    // 0x141278844: add rcx, rdx
    rcx = v10396;

    // 0x141278852: and al, dil
    rax = t382;

    // 0x141278855: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9077;

    // 0x14127885c: or rcx, qword ptr [rbp - 0xc0]
    rcx = t383;

    // 0x141278863: setne cl
    rcx = t384;

    // 0x141278866: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7880;

    // 0x14127886c: or dl, cl
    rdx = t385;

    // 0x14127886e: movzx eax, al
    rax = t386;

    // 0x141278871: movzx ecx, dl
    rcx = t387;

    // 0x141278874: and ecx, eax
    rcx = t388;

    // 0x141278876: or ecx, r12d
    rcx = t389;

    // 0x141278883: mov rax, qword ptr [rbp - 0x30]
    rax = v7619;

    // 0x14127888b: imul r13, rcx
    r13 = t390;

    // 0x14127888f: add r13, rax
    r13 = t391;

    // 0x14127889c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8091;

    // 0x1412788a3: mov rax, rdi
    rax = v10512;

    // 0x1412788a6: imul rax, r9
    rax = t392;

    // 0x1412788aa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7979;

    // 0x1412788ae: xor cl, 1
    rcx = t393;

    // 0x1412788b1: movzx ecx, cl
    rcx = t394;

    // 0x1412788b4: mov rdx, rsi
    rdx = v10455;

    // 0x1412788b7: or rdx, r10
    rdx = v10214;

    // 0x1412788be: or rcx, rdx
    rcx = t395;

    // 0x1412788c1: imul rcx, rdi
    rcx = t396;

    // 0x1412788d3: imul rsi, rcx
    rsi = t397;

    // 0x1412788d7: add rsi, rax
    rsi = t398;

    // 0x1412788de: imul rdi, rdx
    rdi = t399;

    // 0x1412788e6: imul rax, rcx
    rax = t400;

    // 0x1412788ea: add rax, rdi
    rax = t401;

    // 0x1412788f4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8132;

    // 0x1412788f8: or eax, ecx
    rax = t402;

    // 0x1412788fa: lea esi, [r15 + rcx]
    rsi = t403;

    // 0x1412788fe: mov edx, esi
    rdx = t403;

    // 0x14127890c: and edx, eax
    rdx = t404;

    // 0x141278920: mov rax, rcx
    rax = v10622;

    // 0x141278923: shr rax, 0x16
    rax = t405;

    // 0x141278927: lea edi, [r15 + rax]
    rdi = t406;

    // 0x14127892b: or r15d, eax
    r15 = t407;

    // 0x141278933: seta r8b
    r8 = t408;

    // 0x14127893b: seta bl
    rbx = t409;

    // 0x14127893e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8202;

    // 0x141278942: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8308;

    // 0x141278949: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8563;

    // 0x141278954: add edi, r8d
    rdi = t410;

    // 0x141278957: mov edx, edi
    rdx = t410;

    // 0x141278959: and edx, r12d
    rdx = t411;

    // 0x14127895c: sub edi, r15d
    rdi = t412;

    // 0x14127895f: sub edi, ebx
    rdi = t413;

    // 0x141278961: and r12d, edi
    r12 = t414;

    // 0x141278964: shl rdi, 0x16
    rdi = t415;

    // 0x141278968: or rsi, rdi
    rsi = v10805;

    // 0x14127896f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8158;

    // 0x14127897a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8132;

    // 0x14127897e: shr rdi, 0x2c
    rdi = t416;

    // 0x141278985: mov rsi, rcx
    rsi = v10832;

    // 0x141278988: or r11d, edi
    r11 = t417;

    // 0x141278990: seta cl
    rcx = t418;

    // 0x141278993: add eax, r8d
    rax = t419;

    // 0x14127899e: sete r10b
    r10 = t420;

    // 0x1412789a2: and r10d, r8d
    r10 = t421;

    // 0x1412789a5: or r10d, ecx
    r10 = t422;

    // 0x1412789ad: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7053;

    // 0x1412789b4: mov rdx, qword ptr [rbp - 8]
    rdx = v9721;

    // 0x1412789bf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10314;

    // 0x1412789c7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10400;

    // 0x1412789cf: seta al
    rax = t423;

    // 0x1412789d9: mov rdx, rcx
    rdx = v10933;

    // 0x1412789dc: add r15d, ebx
    r15 = t424;

    // 0x1412789df: neg r15d
    r15 = t425;

    // 0x1412789eb: sete cl
    rcx = t426;

    // 0x1412789ee: and ecx, ebx
    rcx = t427;

    // 0x1412789f0: or ecx, eax
    rcx = t428;

    // 0x1412789f2: add ecx, r11d
    rcx = t429;

    // 0x1412789f5: mov rax, rsi
    rax = v10850;

    // 0x1412789f8: add eax, edi
    rax = t430;

    // 0x1412789fa: add eax, r10d
    rax = t431;

    // 0x1412789fd: sub eax, ecx
    rax = t432;

    // 0x1412789ff: mov r12, qword ptr [rbp - 0x38]
    r12 = v10812;

    // 0x141278a0d: and r12, rcx
    r12 = t433;

    // 0x141278a10: shl rax, 0x2c
    rax = t434;

    // 0x141278a14: or r12, rax
    r12 = t435;

    // 0x141278a17: imul r9, r12
    r9 = t436;

    // 0x141278a1b: mov rax, qword ptr [rbp - 0x30]
    rax = v10601;

    // 0x141278a1f: add r9, rax
    r9 = t437;

    // 0x141278a22: add rax, r12
    rax = t438;

    // 0x141278a25: mov r15, qword ptr [rbp - 0x68]
    r15 = v9450;

    // 0x141278a29: imul rax, r15
    rax = v11127;

    // 0x141278a2d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10572;

    // 0x141278a31: add rcx, rax
    rcx = t439;

    // 0x141278a34: sub r9, rax
    r9 = t440;

    // 0x141278a37: imul r9, qword ptr [rbp - 0x78]
    r9 = t441;

    // 0x141278a3c: add r9, rcx
    r9 = t442;

    // 0x141278a46: mov rax, qword ptr [rbp - 0x48]
    rax = v8235;

    // 0x141278a4e: mov rbx, qword ptr [rbp - 0x108]
    rbx = v8106;

    // 0x141278a55: mov rcx, rbx
    rcx = v11199;

    // 0x141278a58: and rcx, 0xffffffffffffff00
    rcx = t443;

    // 0x141278a62: or rax, rcx
    rax = t444;

    // 0x141278a80: mov r8, rax
    r8 = v11212;

    // 0x141278a83: imul r8, rdi
    r8 = t445;

    // 0x141278a87: mov r10, qword ptr [rbp - 0xf8]
    r10 = v8692;

    // 0x141278ac4: add r9, r8
    r9 = v11233;

    // 0x141278ac7: imul rax, r11
    rax = t446;

    // 0x141278ad3: add r8, rax
    r8 = v11275;

    // 0x141278ae0: imul rax, rbx
    rax = t447;

    // 0x141278ae4: imul rdi, rbx
    rdi = t448;

    // 0x141278af2: imul r10, rbx
    r10 = t449;

    // 0x141278b00: imul r11, rbx
    r11 = t450;

    // 0x141278b04: add rbx, r8
    rbx = t451;

    // 0x141278b07: add rax, r8
    rax = t452;

    // 0x141278b0a: add rdi, r8
    rdi = t453;

    // 0x141278b0d: add r10, r8
    r10 = t454;

    // 0x141278b10: add r11, r8
    r11 = t455;

    // 0x141278b13: mov r14, qword ptr [rbp - 0x98]
    r14 = v8716;

    // 0x141278b1a: imul rbx, r14
    rbx = v11315;

    // 0x141278b1e: add r9, rbx
    r9 = t456;

    // 0x141278b21: sub rax, rbx
    rax = t457;

    // 0x141278b24: sub rdi, rbx
    rdi = t458;

    // 0x141278b27: sub r10, rbx
    r10 = t459;

    // 0x141278b2a: sub r11, rbx
    r11 = t460;

    // 0x141278b2d: mov r8, qword ptr [rbp - 0x80]
    r8 = v8966;

    // 0x141278b31: imul rax, r8
    rax = t461;

    // 0x141278b35: add r9, rax
    r9 = t462;

    // 0x141278b38: sub rdi, rax
    rdi = t463;

    // 0x141278b3b: sub r10, rax
    r10 = t464;

    // 0x141278b3e: sub r11, rax
    r11 = t465;

    // 0x141278b41: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9142;

    // 0x141278b45: imul rdi, rbx
    rdi = t466;

    // 0x141278b49: add r9, rdi
    r9 = t467;

    // 0x141278b4c: sub r10, rdi
    r10 = t468;

    // 0x141278b4f: sub r11, rdi
    r11 = t469;

    // 0x141278b52: imul r10, r15
    r10 = v11453;

    // 0x141278b56: add r9, r10
    r9 = t470;

    // 0x141278b59: sub r11, r10
    r11 = t471;

    // 0x141278b5c: mov r13, qword ptr [rbp - 0x78]
    r13 = v9578;

    // 0x141278b60: imul r11, r13
    r11 = t472;

    // 0x141278b64: add r11, r9
    r11 = t473;

    // 0x141278b67: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7053;

    // 0x141278b75: mov rax, qword ptr [rbp - 0x18]
    rax = v8132;

    // 0x141278b79: sub rax, r12
    rax = t474;

    // 0x141278b7c: imul rax, qword ptr [rbp - 0x40]
    rax = t475;

    // 0x141278b81: add rax, r12
    rax = t476;

    // 0x141278b8b: mov r12, rdi
    r12 = v11503;

    // 0x141278b8e: mov r9, r8
    r9 = v11401;

    // 0x141278b91: mov r8, qword ptr [rbp - 0x28]
    r8 = v10419;

    // 0x141278b95: or r8, r9
    r8 = v11551;

    // 0x141278b98: or r8, qword ptr [rbp - 0x60]
    r8 = t477;

    // 0x141278b9c: imul r8, qword ptr [rbp - 0x118]
    r8 = t478;

    // 0x141278ba4: mov rax, qword ptr [rbp - 0x110]
    rax = v8171;

    // 0x141278bab: sub rax, r8
    rax = t479;

    // 0x141278bae: imul rax, qword ptr [rbp - 0x20]
    rax = t480;

    // 0x141278bb3: mov rdi, rax
    rdi = v11583;

    // 0x141278bb6: add r8, qword ptr [rbp - 0x120]
    r8 = t481;

    // 0x141278bc7: add rax, r8
    rax = t482;

    // 0x141278bca: add rax, rdi
    rax = t483;

    // 0x141278bd5: mov r11, qword ptr [rbp - 0xe0]
    r11 = v9171;

    // 0x141278bdc: sub r11, rsi
    r11 = v11626;

    // 0x141278bdf: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8026;

    // 0x141278be6: lea rax, [r8 + rsi]
    rax = v11636;

    // 0x141278bf4: sub rsi, rax
    rsi = t484;

    // 0x141278bf7: mov rdi, rsi
    rdi = v11642;

    // 0x141278bfa: imul rdi, r9
    rdi = t485;

    // 0x141278bfe: sub r11, rdi
    r11 = t486;

    // 0x141278c0b: add r11, r10
    r11 = t487;

    // 0x141278c0e: sub rsi, rdi
    rsi = t488;

    // 0x141278c11: add rdi, rax
    rdi = t489;

    // 0x141278c14: imul r11, rbx
    r11 = t490;

    // 0x141278c18: sub rsi, r11
    rsi = t491;

    // 0x141278c1b: add rdi, r11
    rdi = t492;

    // 0x141278c28: add rax, rdi
    rax = t493;

    // 0x141278c2b: imul rsi, r13
    rsi = t494;

    // 0x141278c2f: add rax, rsi
    rax = t495;

    // 0x141278c44: add rax, qword ptr [rbp - 0xd0]
    rax = t496;

    // 0x141278c55: add rsi, r8
    rsi = t497;

    // 0x141278c58: imul rax, r13
    rax = t498;

    // 0x141278c5c: add rsi, rax
    rsi = t499;

    // 0x141278c71: add rax, rdx
    rax = v11786;

    // 0x141278c74: imul rax, r14
    rax = v11788;

    // 0x141278c89: imul rdi, r9
    rdi = t500;

    // 0x141278c8d: sub rdx, rdi
    rdx = t501;

    // 0x141278c90: mov r8, rbx
    r8 = v11439;

    // 0x141278c93: imul r8, rdx
    r8 = t502;

    // 0x141278c97: sub rdx, r8
    rdx = t503;

    // 0x141278c9a: mov r9, r8
    r9 = v11826;

    // 0x141278ca7: add r8, rdx
    r8 = t504;

    // 0x141278caa: imul r8, r15
    r8 = v11842;

    // 0x141278cae: sub rdx, r8
    rdx = t505;

    // 0x141278cb1: add rdx, rsi
    rdx = t506;

    // 0x141278cb4: imul rdx, r13
    rdx = t507;

    // 0x141278cb8: add rcx, qword ptr [rbp - 0xa0]
    rcx = v7621;

    // 0x141278cc2: add rcx, rdi
    rcx = t508;

    // 0x141278cc5: add rcx, r9
    rcx = t509;

    // 0x141278cc8: add rcx, r8
    rcx = t510;

    // 0x141278ccb: add rcx, rdx
    rcx = t511;

    // 0x141278cd8: add rax, rcx
    rax = t512;

    // 0x141278cdb: add rax, qword ptr [rbp - 8]
    rax = t513;

    // 0x141278ce6: pop rbp
    rbp = v7592;

    // 0x1403f06d6: mov rsp, r12
    rsp = v11549;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10270;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10959;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6198;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10972;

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
    r9 = v11163;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11495;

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
    rdi = v11530;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11607;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11972;

    // 0x14014ff7b: mov rax, rcx
    rax = v11966;

    // 0x14014ff88: mov r10, rsi
    r10 = v12100;

    // 0x14014ff8b: imul r10, r8
    r10 = t514;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12108;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t515;

    // 0x14014ff96: mov rcx, r10
    rcx = v12108;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t516;

    // 0x14014ff9d: shr rbx, cl
    rbx = t517;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12022;

    // 0x14014ffa3: xor rbx, r10
    rbx = t518;

    // 0x14014ffa6: imul rbx, r8
    rbx = t519;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t520;

    // 0x14014ffad: shl rax, 0x30
    rax = t521;

    // 0x14014ffb1: or rax, r9
    rax = t522;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t523;

    // 0x14014ffc9: neg rcx
    rcx = t524;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t525;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t526;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t527;

    // 0x14014fff8: imul rdx, rbx
    rdx = t528;

    // 0x140150003: sub r9, rdx
    r9 = t529;

    // 0x140150006: mov rdx, rax
    rdx = v12164;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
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
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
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
    *(uint8_t*)0x7fff001fee97 = t544;
    *(uint8_t*)0x7fff001fee96 = t545;
    *(uint8_t*)0x7fff001fee95 = t546;
    *(uint8_t*)0x7fff001fee94 = t547;
    *(uint8_t*)0x7fff001fee93 = t548;
    *(uint8_t*)0x7fff001fee92 = t549;
    *(uint8_t*)0x7fff001fee91 = t550;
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
    *(uint8_t*)0x7fff001feecf = t551;
    *(uint8_t*)0x7fff001feece = t552;
    *(uint8_t*)0x7fff001feecd = t553;
    *(uint8_t*)0x7fff001feecc = t554;
    *(uint8_t*)0x7fff001feecb = t555;
    *(uint8_t*)0x7fff001feeca = t556;
    *(uint8_t*)0x7fff001feec9 = t557;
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
    *(uint8_t*)0x7fff001fee27 = t558;
    *(uint8_t*)0x7fff001fee26 = t559;
    *(uint8_t*)0x7fff001fee25 = t560;
    *(uint8_t*)0x7fff001fee24 = t561;
    *(uint8_t*)0x7fff001fee23 = t562;
    *(uint8_t*)0x7fff001fee22 = t563;
    *(uint8_t*)0x7fff001fee21 = t564;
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
    *(uint8_t*)0x7fff001fef2f = t565;
    *(uint8_t*)0x7fff001fef2e = t566;
    *(uint8_t*)0x7fff001fef2d = t567;
    *(uint8_t*)0x7fff001fef2c = t568;
    *(uint8_t*)0x7fff001fef2b = t569;
    *(uint8_t*)0x7fff001fef2a = t570;
    *(uint8_t*)0x7fff001fef29 = t571;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t572;
    *(uint8_t*)0x7fff001fef3e = t573;
    *(uint8_t*)0x7fff001fef3d = t574;
    *(uint8_t*)0x7fff001fef3c = t575;
    *(uint8_t*)0x7fff001fef3b = t576;
    *(uint8_t*)0x7fff001fef3a = t577;
    *(uint8_t*)0x7fff001fef39 = t578;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t579;
    *(uint8_t*)0x7fff001fef46 = t580;
    *(uint8_t*)0x7fff001fef45 = t581;
    *(uint8_t*)0x7fff001fef44 = t582;
    *(uint8_t*)0x7fff001fef43 = t583;
    *(uint8_t*)0x7fff001fef42 = t584;
    *(uint8_t*)0x7fff001fef41 = t585;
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
    *(uint8_t*)0x7fff001fef67 = t586;
    *(uint8_t*)0x7fff001fef66 = t587;
    *(uint8_t*)0x7fff001fef65 = t588;
    *(uint8_t*)0x7fff001fef64 = t589;
    *(uint8_t*)0x7fff001fef63 = t590;
    *(uint8_t*)0x7fff001fef62 = t591;
    *(uint8_t*)0x7fff001fef61 = t592;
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
    *(uint8_t*)0x7fff001fef97 = t593;
    *(uint8_t*)0x7fff001fef96 = t594;
    *(uint8_t*)0x7fff001fef95 = t595;
    *(uint8_t*)0x7fff001fef94 = t596;
    *(uint8_t*)0x7fff001fef93 = t597;
    *(uint8_t*)0x7fff001fef92 = t598;
    *(uint8_t*)0x7fff001fef91 = t599;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t600;
    *(uint8_t*)0x7fff001fef9e = t601;
    *(uint8_t*)0x7fff001fef9d = t602;
    *(uint8_t*)0x7fff001fef9c = t603;
    *(uint8_t*)0x7fff001fef9b = t604;
    *(uint8_t*)0x7fff001fef9a = t605;
    *(uint8_t*)0x7fff001fef99 = t606;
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
    *(uint8_t*)0x7fff001fefb7 = t607;
    *(uint8_t*)0x7fff001fefb6 = t608;
    *(uint8_t*)0x7fff001fefb5 = t609;
    *(uint8_t*)0x7fff001fefb4 = t610;
    *(uint8_t*)0x7fff001fefb3 = t611;
    *(uint8_t*)0x7fff001fefb2 = t612;
    *(uint8_t*)0x7fff001fefb1 = t613;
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

    // 0x14039f604: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ef9c76: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ef9c87: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a93bb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t586;
    *(uint8_t*)0x7fff001fee36 = t587;
    *(uint8_t*)0x7fff001fee35 = t588;
    *(uint8_t*)0x7fff001fee34 = t589;
    *(uint8_t*)0x7fff001fee33 = t590;
    *(uint8_t*)0x7fff001fee32 = t591;
    *(uint8_t*)0x7fff001fee31 = t592;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a93bcd: mov edx, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t614;

    // 0x141a93beb: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x141a93bfa: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x2;

    // 0x141a93c12: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a93c37: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2934;

    // 0x141a93c3b: shr edx, 0x1f
    *(bytes<0>*)<sym> = t615;

    // 0x141a93c3e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t616;
    *(uint8_t*)0x7fff001fedc6 = t617;
    *(uint8_t*)0x7fff001fedc5 = t618;
    *(uint8_t*)0x7fff001fedc4 = t619;
    *(uint8_t*)0x7fff001fedc3 = t620;
    *(uint8_t*)0x7fff001fedc2 = t621;
    *(uint8_t*)0x7fff001fedc1 = t622;
    *(uint64_t*)0x7fff001fedc0 = v2953;

    // 0x141a93c56: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t623;
    *(uint8_t*)0x7fff001fee06 = t624;
    *(uint8_t*)0x7fff001fee05 = t625;
    *(uint8_t*)0x7fff001fee04 = t626;
    *(uint8_t*)0x7fff001fee03 = t627;
    *(uint8_t*)0x7fff001fee02 = t628;
    *(uint8_t*)0x7fff001fee01 = t629;
    *(uint64_t*)0x7fff001fee00 = v2983;

    // 0x141a93c66: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x45c519144a2c0b1d;

    // 0x141a93c6c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3017;

    // 0x141a93c7c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x45c519144a2c0b1e;

    // 0x141a93c85: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3047;

    // 0x141a93cfe: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x141a93d24: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3149;

    // 0x141a93d3c: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141a93d4e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t630;
    *(uint8_t*)0x7fff001fee0e = t631;
    *(uint8_t*)0x7fff001fee0d = t632;
    *(uint8_t*)0x7fff001fee0c = t633;
    *(uint8_t*)0x7fff001fee0b = t634;
    *(uint8_t*)0x7fff001fee0a = t635;
    *(uint8_t*)0x7fff001fee09 = t636;
    *(uint64_t*)0x7fff001fee08 = v3300;

    // 0x141a93dba: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a93de0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xefe348b90058e154;

    // 0x141a93de7: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3464;

    // 0x141a93dee: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3324;

    // 0x141a93e7f: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3445;

    // 0x141a93e8d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3562;

    // 0x141a93f1a: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t637;
    *(uint8_t*)0x7fff001fed16 = t638;
    *(uint8_t*)0x7fff001fed15 = t639;
    *(uint8_t*)0x7fff001fed14 = t640;
    *(uint8_t*)0x7fff001fed13 = t641;
    *(uint8_t*)0x7fff001fed12 = t642;
    *(uint8_t*)0x7fff001fed11 = t643;
    *(uint64_t*)0x7fff001fed10 = v3881;

    // 0x141a93f2b: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2914;

    // 0x141a93f66: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3969;

    // 0x141a93fdd: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t644;
    *(uint8_t*)0x7fff001fee1e = t645;
    *(uint8_t*)0x7fff001fee1d = t646;
    *(uint8_t*)0x7fff001fee1c = t647;
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint64_t*)0x7fff001fee18 = v4098;

    // 0x141a94086: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t651;
    *(uint8_t*)0x7fff001fedee = t652;
    *(uint8_t*)0x7fff001feded = t653;
    *(uint8_t*)0x7fff001fedec = t654;
    *(uint8_t*)0x7fff001fedeb = t655;
    *(uint8_t*)0x7fff001fedea = t656;
    *(uint8_t*)0x7fff001fede9 = t657;
    *(uint64_t*)0x7fff001fede8 = v4286;

    // 0x141a940cc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5f3da30c2e8080dc;

    // 0x141a940e2: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4393;

    // 0x141a940ed: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t658;
    *(uint8_t*)0x7fff001fed86 = t659;
    *(uint8_t*)0x7fff001fed85 = t660;
    *(uint8_t*)0x7fff001fed84 = t661;
    *(uint8_t*)0x7fff001fed83 = t662;
    *(uint8_t*)0x7fff001fed82 = t663;
    *(uint8_t*)0x7fff001fed81 = t664;
    *(uint64_t*)0x7fff001fed80 = v4406;

    // 0x141a940f8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t665;
    *(uint8_t*)0x7fff001fee06 = t666;
    *(uint8_t*)0x7fff001fee05 = t667;
    *(uint8_t*)0x7fff001fee04 = t668;
    *(uint8_t*)0x7fff001fee03 = t669;
    *(uint8_t*)0x7fff001fee02 = t670;
    *(uint8_t*)0x7fff001fee01 = t671;
    *(uint64_t*)0x7fff001fee00 = v4419;

    // 0x141a94100: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t672;
    *(uint8_t*)0x7fff001fed76 = t673;
    *(uint8_t*)0x7fff001fed75 = t674;
    *(uint8_t*)0x7fff001fed74 = t675;
    *(uint8_t*)0x7fff001fed73 = t676;
    *(uint8_t*)0x7fff001fed72 = t677;
    *(uint8_t*)0x7fff001fed71 = t678;
    *(uint64_t*)0x7fff001fed70 = v4432;

    // 0x141a9410e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t679;
    *(uint8_t*)0x7fff001fedb6 = t680;
    *(uint8_t*)0x7fff001fedb5 = t681;
    *(uint8_t*)0x7fff001fedb4 = t682;
    *(uint8_t*)0x7fff001fedb3 = t683;
    *(uint8_t*)0x7fff001fedb2 = t684;
    *(uint8_t*)0x7fff001fedb1 = t685;
    *(uint64_t*)0x7fff001fedb0 = v4445;

    // 0x141a94119: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t686;
    *(uint8_t*)0x7fff001fed5e = t687;
    *(uint8_t*)0x7fff001fed5d = t688;
    *(uint8_t*)0x7fff001fed5c = t689;
    *(uint8_t*)0x7fff001fed5b = t690;
    *(uint8_t*)0x7fff001fed5a = t691;
    *(uint8_t*)0x7fff001fed59 = t692;
    *(uint64_t*)0x7fff001fed58 = v4458;

    // 0x141a94127: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t693;
    *(uint8_t*)0x7fff001fed4e = t694;
    *(uint8_t*)0x7fff001fed4d = t695;
    *(uint8_t*)0x7fff001fed4c = t696;
    *(uint8_t*)0x7fff001fed4b = t697;
    *(uint8_t*)0x7fff001fed4a = t698;
    *(uint8_t*)0x7fff001fed49 = t699;
    *(uint64_t*)0x7fff001fed48 = v4471;

    // 0x141a94135: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t700;
    *(uint8_t*)0x7fff001fede6 = t701;
    *(uint8_t*)0x7fff001fede5 = t702;
    *(uint8_t*)0x7fff001fede4 = t703;
    *(uint8_t*)0x7fff001fede3 = t704;
    *(uint8_t*)0x7fff001fede2 = t705;
    *(uint8_t*)0x7fff001fede1 = t706;
    *(uint64_t*)0x7fff001fede0 = v4484;

    // 0x141a94140: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t707;
    *(uint8_t*)0x7fff001fed6e = t708;
    *(uint8_t*)0x7fff001fed6d = t709;
    *(uint8_t*)0x7fff001fed6c = t710;
    *(uint8_t*)0x7fff001fed6b = t711;
    *(uint8_t*)0x7fff001fed6a = t712;
    *(uint8_t*)0x7fff001fed69 = t713;
    *(uint64_t*)0x7fff001fed68 = v4497;

    // 0x141a9414e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t714;
    *(uint8_t*)0x7fff001fed2e = t715;
    *(uint8_t*)0x7fff001fed2d = t716;
    *(uint8_t*)0x7fff001fed2c = t717;
    *(uint8_t*)0x7fff001fed2b = t718;
    *(uint8_t*)0x7fff001fed2a = t719;
    *(uint8_t*)0x7fff001fed29 = t720;
    *(uint64_t*)0x7fff001fed28 = v4510;

    // 0x141a9415d: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4525;

    // 0x141a94172: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4540;

    // 0x141a94187: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4555;

    // 0x141a941a9: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4576;

    // 0x141a9420c: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v4698;

    // 0x141a9421e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4717;

    // 0x141a9424c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5365674009a300cf;

    // 0x141a94290: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdbffb7448403ac44;

    // 0x141a942a4: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v4570;

    // 0x141a942d7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x45f14f500444d631;

    // 0x141a942e9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4961;

    // 0x141a9431c: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v5032;

    // 0x141a9433e: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5072;

    // 0x141a94372: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5141;

    // 0x141a9437a: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t721;
    *(uint8_t*)0x7fff001fee1e = t722;
    *(uint8_t*)0x7fff001fee1d = t723;
    *(uint8_t*)0x7fff001fee1c = t724;
    *(uint8_t*)0x7fff001fee1b = t725;
    *(uint8_t*)0x7fff001fee1a = t726;
    *(uint8_t*)0x7fff001fee19 = t727;
    *(uint64_t*)0x7fff001fee18 = v4755;

    // 0x141a9439d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t728;
    *(uint8_t*)0x7fff001fee2e = t729;
    *(uint8_t*)0x7fff001fee2d = t730;
    *(uint8_t*)0x7fff001fee2c = t731;
    *(uint8_t*)0x7fff001fee2b = t732;
    *(uint8_t*)0x7fff001fee2a = t733;
    *(uint8_t*)0x7fff001fee29 = t734;
    *(uint64_t*)0x7fff001fee28 = v5206;

    // 0x141a944eb: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t735;
    *(uint8_t*)0x7fff001fed56 = t736;
    *(uint8_t*)0x7fff001fed55 = t737;
    *(uint8_t*)0x7fff001fed54 = t738;
    *(uint8_t*)0x7fff001fed53 = t739;
    *(uint8_t*)0x7fff001fed52 = t740;
    *(uint8_t*)0x7fff001fed51 = t741;
    *(uint64_t*)0x7fff001fed50 = v5599;

    // 0x141a94548: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5581;

    // 0x141a94552: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t742;
    *(uint8_t*)0x7fff001fedee = t743;
    *(uint8_t*)0x7fff001feded = t744;
    *(uint8_t*)0x7fff001fedec = t745;
    *(uint8_t*)0x7fff001fedeb = t746;
    *(uint8_t*)0x7fff001fedea = t747;
    *(uint8_t*)0x7fff001fede9 = t748;
    *(uint64_t*)0x7fff001fede8 = v5742;

    // 0x141a945cf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5882;

    // 0x141a945fb: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t749;
    *(uint8_t*)0x7fff001fee16 = t750;
    *(uint8_t*)0x7fff001fee15 = t751;
    *(uint8_t*)0x7fff001fee14 = t752;
    *(uint8_t*)0x7fff001fee13 = t620;
    *(uint8_t*)0x7fff001fee12 = t621;
    *(uint8_t*)0x7fff001fee11 = t622;
    *(uint64_t*)0x7fff001fee10 = v5820;

    // 0x141a9462c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6037;

    // 0x141a94637: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t753;
    *(uint8_t*)0x7fff001fee06 = t754;
    *(uint8_t*)0x7fff001fee05 = t755;
    *(uint8_t*)0x7fff001fee04 = t756;
    *(uint8_t*)0x7fff001fee03 = t757;
    *(uint8_t*)0x7fff001fee02 = t758;
    *(uint8_t*)0x7fff001fee01 = t759;
    *(uint64_t*)0x7fff001fee00 = v6059;

    // 0x141a94655: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v5920;

    // 0x141a9467f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6156;

    // 0x141a946d9: or r10d, edx
    *(bytes<0>*)<sym> = t760;

    // 0x141a946dc: cmp rsi, r9
    *(bytes<0>*)<sym> = v6245;

    // 0x141a946df: adc r13d, edx
    *(bytes<0>*)<sym> = t761;

    // 0x141a946e5: cmp rsi, rcx
    *(bytes<0>*)<sym> = v6245;

    // 0x141a946e8: sbb r13d, r10d
    *(bytes<0>*)<sym> = t762;

    // 0x141a9483c: mov edx, esi
    *(bytes<0>*)<sym> = t763;

    // 0x141a94844: and edx, r11d
    *(bytes<0>*)<sym> = t764;

    // 0x141a94847: mov eax, esi
    *(bytes<0>*)<sym> = t763;

    // 0x141a94849: and eax, 0x72739e
    *(bytes<0>*)<sym> = t765;

    // 0x141a9484e: add eax, eax
    *(bytes<0>*)<sym> = t766;

    // 0x141a94850: lea r10d, [rsi + 0x172739e]
    *(bytes<0>*)<sym> = t767;

    // 0x141a94857: and r10d, r11d
    *(bytes<0>*)<sym> = t768;

    // 0x141a9485a: neg eax
    *(bytes<0>*)<sym> = t769;

    // 0x141a9485c: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t770;

    // 0x141a9485f: add ecx, 0x172739e
    *(bytes<0>*)<sym> = t771;

    // 0x141a94865: and ecx, r11d
    *(bytes<0>*)<sym> = t772;

    // 0x141a9486f: mov r9d, r8d
    *(bytes<0>*)<sym> = t773;

    // 0x141a94872: and r9d, r11d
    *(bytes<0>*)<sym> = t774;

    // 0x141a94882: and r11d, 0x1e00945
    *(bytes<0>*)<sym> = t775;

    // 0x141a9488b: cmp ecx, r10d
    *(bytes<0>*)<sym> = t776;

    // 0x141a94891: cmp r10d, edx
    *(bytes<0>*)<sym> = t777;

    // 0x141a94894: adc r8d, 0x1f004a2
    *(bytes<0>*)<sym> = t778;

    // 0x141a9489e: sub r10d, r11d
    *(bytes<0>*)<sym> = t779;

    // 0x141a948a1: sub r10d, eax
    *(bytes<0>*)<sym> = t780;

    // 0x141a948ae: and edx, r13d
    *(bytes<0>*)<sym> = t781;

    // 0x141a948b1: and r8d, r13d
    *(bytes<0>*)<sym> = t782;

    // 0x141a948bf: and esi, 0x17ab
    *(bytes<0>*)<sym> = t783;

    // 0x141a948c5: add r11d, eax
    *(bytes<0>*)<sym> = t784;

    // 0x141a948c8: neg r11d
    *(bytes<0>*)<sym> = t785;

    // 0x141a948ce: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t786;

    // 0x141a948d9: and r13d, eax
    *(bytes<0>*)<sym> = t787;

    // 0x141a948de: cmp edx, r8d
    *(bytes<0>*)<sym> = t788;

    // 0x141a948fc: mov qword ptr [rdx + r11], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v7015;

    // 0x141a94900: or eax, r13d
    *(bytes<0>*)<sym> = t789;

    // 0x141a94903: add eax, esi
    *(bytes<0>*)<sym> = t790;

    // 0x141a94905: cmp r8d, r9d
    *(bytes<0>*)<sym> = t791;

    // 0x141a94910: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t792;
    *(uint8_t*)0x7fff001fee46 = t793;
    *(uint8_t*)0x7fff001fee45 = t794;
    *(uint8_t*)0x7fff001fee44 = t795;
    *(uint8_t*)0x7fff001fee43 = t796;
    *(uint8_t*)0x7fff001fee42 = t797;
    *(uint8_t*)0x7fff001fee41 = t798;
    *(uint64_t*)0x7fff001fee40 = v7055;

    // 0x141a94914: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t799;
    *(uint8_t*)0x7fff001fee4e = t800;
    *(uint8_t*)0x7fff001fee4d = t801;
    *(uint8_t*)0x7fff001fee4c = t802;
    *(uint8_t*)0x7fff001fee4b = t803;
    *(uint8_t*)0x7fff001fee4a = t804;
    *(uint8_t*)0x7fff001fee49 = t805;
    *(uint64_t*)0x7fff001fee48 = v5931;

    // 0x141a9491d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t806;
    *(uint8_t*)0x7fff001fee76 = t807;
    *(uint8_t*)0x7fff001fee75 = t808;
    *(uint8_t*)0x7fff001fee74 = t809;
    *(uint8_t*)0x7fff001fee73 = t810;
    *(uint8_t*)0x7fff001fee72 = t811;
    *(uint8_t*)0x7fff001fee71 = t812;
    *(uint64_t*)0x7fff001fee70 = v7079;

    // 0x141a94922: mov qword ptr [r12 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6198;

    // 0x141a9492b: mov qword ptr [r12 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v7103;

    // 0x141a94933: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t813;
    *(uint8_t*)0x7fff001fef2e = t814;
    *(uint8_t*)0x7fff001fef2d = t815;
    *(uint8_t*)0x7fff001fef2c = t816;
    *(uint8_t*)0x7fff001fef2b = t817;
    *(uint8_t*)0x7fff001fef2a = t818;
    *(uint8_t*)0x7fff001fef29 = t819;
    *(uint64_t*)0x7fff001fef28 = v6410;

    // 0x141a94940: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t820;
    *(uint8_t*)0x7fff001fef46 = t821;
    *(uint8_t*)0x7fff001fef45 = t822;
    *(uint8_t*)0x7fff001fef44 = t823;
    *(uint8_t*)0x7fff001fef43 = t824;
    *(uint8_t*)0x7fff001fef42 = t825;
    *(uint8_t*)0x7fff001fef41 = t826;
    *(uint64_t*)0x7fff001fef40 = v6720;

    // 0x141a94948: sub r10d, eax
    *(bytes<0>*)<sym> = t827;

    // 0x141a94958: add r10d, 0x2bd5
    *(bytes<0>*)<sym> = t828;

    // 0x141a949a2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t829;
    *(uint8_t*)0x7fff001fefb6 = t830;
    *(uint8_t*)0x7fff001fefb5 = t831;
    *(uint8_t*)0x7fff001fefb4 = t832;
    *(uint8_t*)0x7fff001fefb3 = t833;
    *(uint8_t*)0x7fff001fefb2 = t834;
    *(uint8_t*)0x7fff001fefb1 = t835;
    *(uint64_t*)0x7fff001fefb0 = v7257;

    // 0x141a94a0b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7358;

    // 0x141a94a3c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7401;

    // 0x141277f7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t836;
    *(uint8_t*)0x7fff001fee36 = t837;
    *(uint8_t*)0x7fff001fee35 = t838;
    *(uint8_t*)0x7fff001fee34 = t839;
    *(uint8_t*)0x7fff001fee33 = t840;
    *(uint8_t*)0x7fff001fee32 = t841;
    *(uint8_t*)0x7fff001fee31 = t842;
    *(uint64_t*)0x7fff001fee30 = v7592;

    // 0x141277f95: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v7621;

    // 0x141277fae: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3336f9fdb0459033;

    // 0x141277fc2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3336f9fdb0459034;

    // 0x141277fd6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7619;

    // 0x14127800e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x40;
    *(uint8_t*)0x7fff001fed16 = 0x89;
    *(uint8_t*)0x7fff001fed15 = 0x91;
    *(uint8_t*)0x7fff001fed14 = 0x32;
    *(uint8_t*)0x7fff001fed13 = 0xf4;
    *(uint8_t*)0x7fff001fed12 = 0x9b;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v7727;

    // 0x14127806d: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t843;
    *(uint8_t*)0x7fff001fed1e = t844;
    *(uint8_t*)0x7fff001fed1d = t845;
    *(uint8_t*)0x7fff001fed1c = t846;
    *(uint8_t*)0x7fff001fed1b = t847;
    *(uint8_t*)0x7fff001fed1a = t848;
    *(uint8_t*)0x7fff001fed19 = t849;
    *(uint64_t*)0x7fff001fed18 = v7823;

    // 0x141278077: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v7667;

    // 0x14127808f: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x5583dfd8a956db31;

    // 0x141278095: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7880;

    // 0x1412780a5: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x5583dfd8a956db32;

    // 0x1412780e7: mov r10d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t614;

    // 0x1412780ef: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t850;

    // 0x1412780f3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t851;
    *(uint8_t*)0x7fff001fee26 = t852;
    *(uint8_t*)0x7fff001fee25 = t853;
    *(uint8_t*)0x7fff001fee24 = t854;
    *(uint8_t*)0x7fff001fee23 = t855;
    *(uint8_t*)0x7fff001fee22 = t856;
    *(uint8_t*)0x7fff001fee21 = t857;
    *(uint64_t*)0x7fff001fee20 = v7979;

    // 0x141278112: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t858;
    *(uint8_t*)0x7fff001fed8e = t859;
    *(uint8_t*)0x7fff001fed8d = t860;
    *(uint8_t*)0x7fff001fed8c = t861;
    *(uint8_t*)0x7fff001fed8b = t862;
    *(uint8_t*)0x7fff001fed8a = t863;
    *(uint8_t*)0x7fff001fed89 = t864;
    *(uint64_t*)0x7fff001fed88 = v8026;

    // 0x14127811e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t865;
    *(uint8_t*)0x7fff001fee16 = t866;
    *(uint8_t*)0x7fff001fee15 = t867;
    *(uint8_t*)0x7fff001fee14 = t868;
    *(uint8_t*)0x7fff001fee13 = t869;
    *(uint8_t*)0x7fff001fee12 = t870;
    *(uint8_t*)0x7fff001fee11 = t871;
    *(uint64_t*)0x7fff001fee10 = v8039;

    // 0x141278127: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t872;
    *(uint8_t*)0x7fff001fed5e = t873;
    *(uint8_t*)0x7fff001fed5d = t874;
    *(uint8_t*)0x7fff001fed5c = t875;
    *(uint8_t*)0x7fff001fed5b = t876;
    *(uint8_t*)0x7fff001fed5a = t877;
    *(uint8_t*)0x7fff001fed59 = t878;
    *(uint64_t*)0x7fff001fed58 = v8052;

    // 0x141278133: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t879;
    *(uint8_t*)0x7fff001fedde = t880;
    *(uint8_t*)0x7fff001feddd = t881;
    *(uint8_t*)0x7fff001feddc = t882;
    *(uint8_t*)0x7fff001feddb = t883;
    *(uint8_t*)0x7fff001fedda = t884;
    *(uint8_t*)0x7fff001fedd9 = t885;
    *(uint64_t*)0x7fff001fedd8 = v8065;

    // 0x14127813f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t886;
    *(uint8_t*)0x7fff001fed86 = t887;
    *(uint8_t*)0x7fff001fed85 = t888;
    *(uint8_t*)0x7fff001fed84 = t889;
    *(uint8_t*)0x7fff001fed83 = t890;
    *(uint8_t*)0x7fff001fed82 = t891;
    *(uint8_t*)0x7fff001fed81 = t892;
    *(uint64_t*)0x7fff001fed80 = v8078;

    // 0x14127814e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t893;
    *(uint8_t*)0x7fff001fed4e = t894;
    *(uint8_t*)0x7fff001fed4d = t895;
    *(uint8_t*)0x7fff001fed4c = t896;
    *(uint8_t*)0x7fff001fed4b = t897;
    *(uint8_t*)0x7fff001fed4a = t898;
    *(uint8_t*)0x7fff001fed49 = t899;
    *(uint64_t*)0x7fff001fed48 = v8091;

    // 0x141278165: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t900;
    *(uint8_t*)0x7fff001fed2e = t901;
    *(uint8_t*)0x7fff001fed2d = t902;
    *(uint8_t*)0x7fff001fed2c = t903;
    *(uint8_t*)0x7fff001fed2b = t904;
    *(uint8_t*)0x7fff001fed2a = t905;
    *(uint8_t*)0x7fff001fed29 = t906;
    *(uint64_t*)0x7fff001fed28 = v8106;

    // 0x141278174: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t907;
    *(uint8_t*)0x7fff001fede6 = t908;
    *(uint8_t*)0x7fff001fede5 = t909;
    *(uint8_t*)0x7fff001fede4 = t910;
    *(uint8_t*)0x7fff001fede3 = t911;
    *(uint8_t*)0x7fff001fede2 = t912;
    *(uint8_t*)0x7fff001fede1 = t913;
    *(uint64_t*)0x7fff001fede0 = v8119;

    // 0x141278180: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t914;
    *(uint8_t*)0x7fff001fee1e = t915;
    *(uint8_t*)0x7fff001fee1d = t916;
    *(uint8_t*)0x7fff001fee1c = t917;
    *(uint8_t*)0x7fff001fee1b = t918;
    *(uint8_t*)0x7fff001fee1a = t919;
    *(uint8_t*)0x7fff001fee19 = t920;
    *(uint64_t*)0x7fff001fee18 = v8132;

    // 0x141278188: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8145;

    // 0x141278190: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8158;

    // 0x14127819b: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x36;
    *(uint8_t*)0x7fff001fed26 = 0x1d;
    *(uint8_t*)0x7fff001fed25 = 0x1f;
    *(uint8_t*)0x7fff001fed24 = 0xcc;
    *(uint8_t*)0x7fff001fed23 = 0x3f;
    *(uint8_t*)0x7fff001fed22 = 0x32;
    *(uint8_t*)0x7fff001fed21 = 0xcf;
    *(uint64_t*)0x7fff001fed20 = v8171;

    // 0x1412781ac: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t921;
    *(uint8_t*)0x7fff001fedfe = t922;
    *(uint8_t*)0x7fff001fedfd = t923;
    *(uint8_t*)0x7fff001fedfc = t924;
    *(uint8_t*)0x7fff001fedfb = t925;
    *(uint8_t*)0x7fff001fedfa = t926;
    *(uint8_t*)0x7fff001fedf9 = t927;
    *(uint64_t*)0x7fff001fedf8 = v8202;

    // 0x1412781e0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xfe;
    *(uint8_t*)0x7fff001fedee = 0xb3;
    *(uint8_t*)0x7fff001feded = 0x2d;
    *(uint8_t*)0x7fff001fedec = 0x95;
    *(uint8_t*)0x7fff001fedeb = 0xe5;
    *(uint8_t*)0x7fff001fedea = 0xf8;
    *(uint8_t*)0x7fff001fede9 = 0xa2;
    *(uint64_t*)0x7fff001fede8 = v8235;

    // 0x141278213: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v8308;

    // 0x1412782ee: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t928;
    *(uint8_t*)0x7fff001fed6e = t929;
    *(uint8_t*)0x7fff001fed6d = t930;
    *(uint8_t*)0x7fff001fed6c = t931;
    *(uint8_t*)0x7fff001fed6b = t932;
    *(uint8_t*)0x7fff001fed6a = t933;
    *(uint8_t*)0x7fff001fed69 = t934;
    *(uint64_t*)0x7fff001fed68 = v8563;

    // 0x1412782f8: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x34;
    *(uint8_t*)0x7fff001fed36 = 0xfd;
    *(uint8_t*)0x7fff001fed35 = 0x4c;
    *(uint8_t*)0x7fff001fed34 = 0x64;
    *(uint8_t*)0x7fff001fed33 = 0xb3;
    *(uint8_t*)0x7fff001fed32 = 0x5b;
    *(uint8_t*)0x7fff001fed31 = 0x4b;
    *(uint64_t*)0x7fff001fed30 = v8578;

    // 0x14127834a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xba4129864b2f5a52;

    // 0x141278357: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8692;

    // 0x141278367: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8716;

    // 0x14127843f: movzx edx, bl
    *(bytes<0>*)<sym> = t935;
    *(bytes<0>*)<sym> = t936;

    // 0x141278442: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t937;
    *(uint8_t*)0x7fff001fedb6 = t938;
    *(uint8_t*)0x7fff001fedb5 = t939;
    *(uint8_t*)0x7fff001fedb4 = t940;
    *(uint8_t*)0x7fff001fedb3 = t941;
    *(uint8_t*)0x7fff001fedb2 = t942;
    *(uint8_t*)0x7fff001fedb1 = t943;
    *(uint64_t*)0x7fff001fedb0 = v8966;

    // 0x14127844d: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t944;
    *(uint8_t*)0x7fff001fed76 = t945;
    *(uint8_t*)0x7fff001fed75 = t946;
    *(uint8_t*)0x7fff001fed74 = t947;
    *(uint8_t*)0x7fff001fed73 = t948;
    *(uint8_t*)0x7fff001fed72 = t949;
    *(uint8_t*)0x7fff001fed71 = t950;
    *(uint64_t*)0x7fff001fed70 = v8983;

    // 0x141278499: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t951;
    *(uint8_t*)0x7fff001fed7e = t952;
    *(uint8_t*)0x7fff001fed7d = t953;
    *(uint8_t*)0x7fff001fed7c = t954;
    *(uint8_t*)0x7fff001fed7b = t955;
    *(uint8_t*)0x7fff001fed7a = t956;
    *(uint8_t*)0x7fff001fed79 = t957;
    *(uint64_t*)0x7fff001fed78 = v9077;

    // 0x1412784c9: movzx ecx, bl
    *(bytes<0>*)<sym> = t958;
    *(bytes<0>*)<sym> = t959;

    // 0x1412784cc: and r13d, ecx
    *(bytes<0>*)<sym> = t960;

    // 0x1412784cf: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t961;
    *(uint8_t*)0x7fff001fedc6 = t962;
    *(uint8_t*)0x7fff001fedc5 = t963;
    *(uint8_t*)0x7fff001fedc4 = t964;
    *(uint8_t*)0x7fff001fedc3 = t965;
    *(uint8_t*)0x7fff001fedc2 = t966;
    *(uint8_t*)0x7fff001fedc1 = t967;
    *(uint64_t*)0x7fff001fedc0 = v9142;

    // 0x1412784dd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t968;
    *(uint8_t*)0x7fff001fed56 = t969;
    *(uint8_t*)0x7fff001fed55 = t970;
    *(uint8_t*)0x7fff001fed54 = t971;
    *(uint8_t*)0x7fff001fed53 = t972;
    *(uint8_t*)0x7fff001fed52 = t973;
    *(uint8_t*)0x7fff001fed51 = t974;
    *(uint64_t*)0x7fff001fed50 = v9171;

    // 0x1412785d2: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9450;

    // 0x1412785ff: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v7053;

    // 0x141278624: cmp r12, rcx
    *(bytes<0>*)<sym> = t975;

    // 0x141278630: movzx ecx, r10b
    *(bytes<0>*)<sym> = t976;
    *(bytes<0>*)<sym> = t977;

    // 0x141278634: and edi, ecx
    *(bytes<0>*)<sym> = t978;

    // 0x141278665: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t979;
    *(uint8_t*)0x7fff001fed66 = t980;
    *(uint8_t*)0x7fff001fed65 = t981;
    *(uint8_t*)0x7fff001fed64 = t982;
    *(uint8_t*)0x7fff001fed63 = t983;
    *(uint8_t*)0x7fff001fed62 = t984;
    *(uint8_t*)0x7fff001fed61 = t985;
    *(uint64_t*)0x7fff001fed60 = v9629;

    // 0x1412786a6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t986;
    *(uint8_t*)0x7fff001fee2e = t987;
    *(uint8_t*)0x7fff001fee2d = t988;
    *(uint8_t*)0x7fff001fee2c = t989;
    *(uint8_t*)0x7fff001fee2b = t990;
    *(uint8_t*)0x7fff001fee2a = t991;
    *(uint8_t*)0x7fff001fee29 = t992;
    *(uint64_t*)0x7fff001fee28 = v9721;

    // 0x1412786b7: mov esi, r9d
    *(bytes<0>*)<sym> = t993;

    // 0x1412786ba: and esi, r10d
    *(bytes<0>*)<sym> = t994;

    // 0x1412786c3: mov eax, r9d
    *(bytes<0>*)<sym> = t993;

    // 0x1412786c6: and eax, r8d
    *(bytes<0>*)<sym> = t995;

    // 0x1412786c9: add eax, eax
    *(bytes<0>*)<sym> = t996;

    // 0x1412786cb: add r8d, r9d
    *(bytes<0>*)<sym> = t997;

    // 0x1412786ce: and r8d, r10d
    *(bytes<0>*)<sym> = t998;

    // 0x1412786d1: neg eax
    *(bytes<0>*)<sym> = t999;

    // 0x1412786d3: add eax, r9d
    *(bytes<0>*)<sym> = t1000;

    // 0x1412786d6: add eax, 0xa5e52
    *(bytes<0>*)<sym> = t1001;

    // 0x1412786db: and eax, r10d
    *(bytes<0>*)<sym> = t1002;

    // 0x1412786e5: mov edx, ecx
    *(bytes<0>*)<sym> = t1003;

    // 0x1412786e7: and edx, r10d
    *(bytes<0>*)<sym> = t1004;

    // 0x1412786f1: and edi, 0x77260
    *(bytes<0>*)<sym> = t1005;

    // 0x1412786f9: cmp eax, r8d
    *(bytes<0>*)<sym> = t1006;

    // 0x1412786ff: cmp r8d, esi
    *(bytes<0>*)<sym> = t1007;

    // 0x141278702: adc ecx, 0x3b930
    *(bytes<0>*)<sym> = t1008;

    // 0x14127870a: sub esi, edi
    *(bytes<0>*)<sym> = t1009;

    // 0x14127870c: sub esi, ebx
    *(bytes<0>*)<sym> = t1010;

    // 0x141278718: and r8d, r10d
    *(bytes<0>*)<sym> = t1011;

    // 0x141278726: and r9d, 0xf92de
    *(bytes<0>*)<sym> = t1012;

    // 0x14127872d: and ecx, r10d
    *(bytes<0>*)<sym> = t1013;

    // 0x141278733: or edi, ebx
    *(bytes<0>*)<sym> = t1014;

    // 0x141278739: and r10d, ebx
    *(bytes<0>*)<sym> = t1015;

    // 0x14127873e: cmp r8d, ecx
    *(bytes<0>*)<sym> = t1016;

    // 0x141278745: or edi, r10d
    *(bytes<0>*)<sym> = t1017;

    // 0x141278748: or edi, r9d
    *(bytes<0>*)<sym> = t1018;

    // 0x14127874b: cmp ecx, edx
    *(bytes<0>*)<sym> = t1019;

    // 0x14127874d: adc esi, 0
    *(bytes<0>*)<sym> = t1020;

    // 0x141278750: sub esi, edi
    *(bytes<0>*)<sym> = t1021;

    // 0x141278752: add esi, 0xfc96f
    *(bytes<0>*)<sym> = t1022;

    // 0x141278808: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t1023;
    *(uint8_t*)0x7fff001fee16 = t1024;
    *(uint8_t*)0x7fff001fee15 = t1025;
    *(uint8_t*)0x7fff001fee14 = t1026;
    *(uint8_t*)0x7fff001fee13 = t1027;
    *(uint8_t*)0x7fff001fee12 = t1028;
    *(uint8_t*)0x7fff001fee11 = t1029;
    *(uint64_t*)0x7fff001fee10 = v10292;

    // 0x141278813: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1030;
    *(uint8_t*)0x7fff001fede6 = t1031;
    *(uint8_t*)0x7fff001fede5 = t1032;
    *(uint8_t*)0x7fff001fede4 = t1033;
    *(uint8_t*)0x7fff001fede3 = t1034;
    *(uint8_t*)0x7fff001fede2 = t1035;
    *(uint8_t*)0x7fff001fede1 = t1036;
    *(uint64_t*)0x7fff001fede0 = v10314;

    // 0x141278838: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t1037;
    *(uint8_t*)0x7fff001fedf6 = t1038;
    *(uint8_t*)0x7fff001fedf5 = t1039;
    *(uint8_t*)0x7fff001fedf4 = t1040;
    *(uint8_t*)0x7fff001fedf3 = t1041;
    *(uint8_t*)0x7fff001fedf2 = t1042;
    *(uint8_t*)0x7fff001fedf1 = t1043;
    *(uint64_t*)0x7fff001fedf0 = v10367;

    // 0x14127883c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t1044;
    *(uint8_t*)0x7fff001fedbe = t1045;
    *(uint8_t*)0x7fff001fedbd = t1046;
    *(uint8_t*)0x7fff001fedbc = t1047;
    *(uint8_t*)0x7fff001fedbb = t1041;
    *(uint8_t*)0x7fff001fedba = t1042;
    *(uint8_t*)0x7fff001fedb9 = t1043;
    *(uint64_t*)0x7fff001fedb8 = v9578;

    // 0x141278847: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1048;
    *(uint8_t*)0x7fff001fedde = t1049;
    *(uint8_t*)0x7fff001feddd = t1050;
    *(uint8_t*)0x7fff001feddc = t1051;
    *(uint8_t*)0x7fff001feddb = t1052;
    *(uint8_t*)0x7fff001fedda = t1053;
    *(uint8_t*)0x7fff001fedd9 = t1054;
    *(uint64_t*)0x7fff001fedd8 = v10400;

    // 0x14127884e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10419;

    // 0x14127886e: movzx eax, al
    *(bytes<0>*)<sym> = t1055;
    *(bytes<0>*)<sym> = t1056;

    // 0x141278871: movzx ecx, dl
    *(bytes<0>*)<sym> = t1057;
    *(bytes<0>*)<sym> = t1058;

    // 0x141278874: and ecx, eax
    *(bytes<0>*)<sym> = t1059;

    // 0x141278876: or ecx, r12d
    *(bytes<0>*)<sym> = t1060;

    // 0x1412788b1: movzx ecx, cl
    *(bytes<0>*)<sym> = t1061;
    *(bytes<0>*)<sym> = t1062;

    // 0x1412788ba: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t1063;
    *(uint8_t*)0x7fff001fedd6 = t1064;
    *(uint8_t*)0x7fff001fedd5 = t1065;
    *(uint8_t*)0x7fff001fedd4 = t1066;
    *(uint8_t*)0x7fff001fedd3 = t965;
    *(uint8_t*)0x7fff001fedd2 = t966;
    *(uint8_t*)0x7fff001fedd1 = t967;
    *(uint64_t*)0x7fff001fedd0 = v10535;

    // 0x1412788da: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t1067;
    *(uint8_t*)0x7fff001fee26 = t1068;
    *(uint8_t*)0x7fff001fee25 = t1069;
    *(uint8_t*)0x7fff001fee24 = t1070;
    *(uint8_t*)0x7fff001fee23 = t1071;
    *(uint8_t*)0x7fff001fee22 = t1072;
    *(uint8_t*)0x7fff001fee21 = t1073;
    *(uint64_t*)0x7fff001fee20 = v10572;

    // 0x1412788ed: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1074;
    *(uint8_t*)0x7fff001fee06 = t1075;
    *(uint8_t*)0x7fff001fee05 = t1076;
    *(uint8_t*)0x7fff001fee04 = t1077;
    *(uint8_t*)0x7fff001fee03 = t1078;
    *(uint8_t*)0x7fff001fee02 = t1079;
    *(uint8_t*)0x7fff001fee01 = t1080;
    *(uint64_t*)0x7fff001fee00 = v10601;

    // 0x1412788f8: or eax, ecx
    *(bytes<0>*)<sym> = t1081;

    // 0x1412788fa: lea esi, [r15 + rcx]
    *(bytes<0>*)<sym> = t1081;

    // 0x14127890c: and edx, eax
    *(bytes<0>*)<sym> = t1082;

    // 0x141278927: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t1083;

    // 0x14127892b: or r15d, eax
    *(bytes<0>*)<sym> = t1083;

    // 0x141278931: cmp ebx, edx
    *(bytes<0>*)<sym> = t1084;

    // 0x141278939: cmp esi, edx
    *(bytes<0>*)<sym> = t1084;

    // 0x141278950: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10745;

    // 0x141278954: add edi, r8d
    *(bytes<0>*)<sym> = t1085;

    // 0x141278959: and edx, r12d
    *(bytes<0>*)<sym> = t1086;

    // 0x14127895c: sub edi, r15d
    *(bytes<0>*)<sym> = t1087;

    // 0x14127895f: sub edi, ebx
    *(bytes<0>*)<sym> = t1088;

    // 0x141278961: and r12d, edi
    *(bytes<0>*)<sym> = t1089;

    // 0x14127896b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t1090;
    *(uint8_t*)0x7fff001fedfe = t1091;
    *(uint8_t*)0x7fff001fedfd = t1092;
    *(uint8_t*)0x7fff001fedfc = t1093;
    *(uint8_t*)0x7fff001fedfb = t1094;
    *(uint8_t*)0x7fff001fedfa = t1095;
    *(uint8_t*)0x7fff001fedf9 = t1096;
    *(uint64_t*)0x7fff001fedf8 = v10812;

    // 0x141278988: or r11d, edi
    *(bytes<0>*)<sym> = t1097;

    // 0x14127898d: cmp r10d, edx
    *(bytes<0>*)<sym> = t1098;

    // 0x141278993: add eax, r8d
    *(bytes<0>*)<sym> = t1099;

    // 0x141278999: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t1100;

    // 0x1412789a2: and r10d, r8d
    *(bytes<0>*)<sym> = t1101;

    // 0x1412789a5: or r10d, ecx
    *(bytes<0>*)<sym> = t1102;

    // 0x1412789aa: cmp r12d, edx
    *(bytes<0>*)<sym> = t1103;

    // 0x1412789b8: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t1104;
    *(uint8_t*)0x7fff001fee46 = t1105;
    *(uint8_t*)0x7fff001fee45 = t1106;
    *(uint8_t*)0x7fff001fee44 = t1107;
    *(uint8_t*)0x7fff001fee43 = t1108;
    *(uint8_t*)0x7fff001fee42 = t1109;
    *(uint8_t*)0x7fff001fee41 = t1110;
    *(uint64_t*)0x7fff001fee40 = v10935;

    // 0x1412789bb: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t1111;
    *(uint8_t*)0x7fff001fee4e = t1112;
    *(uint8_t*)0x7fff001fee4d = t1113;
    *(uint8_t*)0x7fff001fee4c = t1114;
    *(uint8_t*)0x7fff001fee4b = t1115;
    *(uint8_t*)0x7fff001fee4a = t1116;
    *(uint8_t*)0x7fff001fee49 = t1117;
    *(uint64_t*)0x7fff001fee48 = v10270;

    // 0x1412789c3: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1118;
    *(uint8_t*)0x7fff001fee76 = t1119;
    *(uint8_t*)0x7fff001fee75 = t1120;
    *(uint8_t*)0x7fff001fee74 = t1121;
    *(uint8_t*)0x7fff001fee73 = t1122;
    *(uint8_t*)0x7fff001fee72 = t1123;
    *(uint8_t*)0x7fff001fee71 = t1124;
    *(uint64_t*)0x7fff001fee70 = v10959;

    // 0x1412789cb: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t1125;
    *(uint8_t*)0x7fff001fee96 = t1126;
    *(uint8_t*)0x7fff001fee95 = t1127;
    *(uint8_t*)0x7fff001fee94 = t1128;
    *(uint8_t*)0x7fff001fee93 = t1129;
    *(uint8_t*)0x7fff001fee92 = t1130;
    *(uint8_t*)0x7fff001fee91 = t1131;
    *(uint64_t*)0x7fff001fee90 = v10972;

    // 0x1412789d2: mov qword ptr [rcx + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = t1132;
    *(uint8_t*)0x7fff001feeee = t1133;
    *(uint8_t*)0x7fff001feeed = t1134;
    *(uint8_t*)0x7fff001feeec = t1135;
    *(uint8_t*)0x7fff001feeeb = t1136;
    *(uint8_t*)0x7fff001feeea = t1137;
    *(uint8_t*)0x7fff001feee9 = t1138;
    *(uint64_t*)0x7fff001feee8 = v10502;

    // 0x1412789dc: add r15d, ebx
    *(bytes<0>*)<sym> = t1139;

    // 0x1412789df: neg r15d
    *(bytes<0>*)<sym> = t1140;

    // 0x1412789e4: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t1141;

    // 0x1412789ee: and ecx, ebx
    *(bytes<0>*)<sym> = t1142;

    // 0x1412789f0: or ecx, eax
    *(bytes<0>*)<sym> = t1143;

    // 0x1412789f2: add ecx, r11d
    *(bytes<0>*)<sym> = t1144;

    // 0x1412789f8: add eax, edi
    *(bytes<0>*)<sym> = t1097;

    // 0x1412789fa: add eax, r10d
    *(bytes<0>*)<sym> = t1145;

    // 0x1412789fd: sub eax, ecx
    *(bytes<0>*)<sym> = t1146;

    // 0x141278a3f: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t1147;
    *(uint8_t*)0x7fff001fef2e = t1148;
    *(uint8_t*)0x7fff001fef2d = t1149;
    *(uint8_t*)0x7fff001fef2c = t1150;
    *(uint8_t*)0x7fff001fef2b = t1151;
    *(uint8_t*)0x7fff001fef2a = t1152;
    *(uint8_t*)0x7fff001fef29 = t1153;
    *(uint64_t*)0x7fff001fef28 = v11163;

    // 0x141278b6e: mov qword ptr [rdi + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t1154;
    *(uint8_t*)0x7fff001fef46 = t1155;
    *(uint8_t*)0x7fff001fef45 = t1156;
    *(uint8_t*)0x7fff001fef44 = t1157;
    *(uint8_t*)0x7fff001fef43 = t1158;
    *(uint8_t*)0x7fff001fef42 = t1159;
    *(uint8_t*)0x7fff001fef41 = t1160;
    *(uint64_t*)0x7fff001fef40 = v11495;

    // 0x141278b84: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1161;
    *(uint8_t*)0x7fff001fef9e = t1162;
    *(uint8_t*)0x7fff001fef9d = t1163;
    *(uint8_t*)0x7fff001fef9c = t1164;
    *(uint8_t*)0x7fff001fef9b = t1165;
    *(uint8_t*)0x7fff001fef9a = t1166;
    *(uint8_t*)0x7fff001fef99 = t1167;
    *(uint64_t*)0x7fff001fef98 = v11530;

    // 0x141278bcd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1168;
    *(uint8_t*)0x7fff001fefb6 = t1169;
    *(uint8_t*)0x7fff001fefb5 = t1170;
    *(uint8_t*)0x7fff001fefb4 = t1171;
    *(uint8_t*)0x7fff001fefb3 = t1172;
    *(uint8_t*)0x7fff001fefb2 = t1173;
    *(uint8_t*)0x7fff001fefb1 = t1174;
    *(uint64_t*)0x7fff001fefb0 = v11607;

    // 0x141278c32: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1175;
    *(uint8_t*)0x7fff001fefde = t1176;
    *(uint8_t*)0x7fff001fefdd = t1177;
    *(uint8_t*)0x7fff001fefdc = t1178;
    *(uint8_t*)0x7fff001fefdb = t1179;
    *(uint8_t*)0x7fff001fefda = t1180;
    *(uint8_t*)0x7fff001fefd9 = t1181;
    *(uint64_t*)0x7fff001fefd8 = v11724;

    // 0x141278c5f: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t1182;
    *(uint8_t*)0x7fff001fefe6 = t1183;
    *(uint8_t*)0x7fff001fefe5 = t1184;
    *(uint8_t*)0x7fff001fefe4 = t1185;
    *(uint8_t*)0x7fff001fefe3 = t1186;
    *(uint8_t*)0x7fff001fefe2 = t1187;
    *(uint8_t*)0x7fff001fefe1 = t1188;
    *(uint64_t*)0x7fff001fefe0 = v11767;

    // 0x1403f06d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403f06de;

    // 0x1403f06e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403f06ea;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1189;
    *(uint8_t*)0x7fff001feff6 = t1190;
    *(uint8_t*)0x7fff001feff5 = t1191;
    *(uint8_t*)0x7fff001feff4 = t1192;
    *(uint8_t*)0x7fff001feff3 = t1193;
    *(uint8_t*)0x7fff001feff2 = t1194;
    *(uint8_t*)0x7fff001feff1 = t1195;
    *(uint64_t*)0x7fff001feff0 = v11978;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1196;
    *(uint8_t*)0x7fff001fefee = t1197;
    *(uint8_t*)0x7fff001fefed = t1198;
    *(uint8_t*)0x7fff001fefec = t1199;
    *(uint8_t*)0x7fff001fefeb = t1200;
    *(uint8_t*)0x7fff001fefea = t1201;
    *(uint8_t*)0x7fff001fefe9 = t1202;
    *(uint64_t*)0x7fff001fefe8 = v11986;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1203;
    *(uint8_t*)0x7fff001fefe6 = t1204;
    *(uint8_t*)0x7fff001fefe5 = t1205;
    *(uint8_t*)0x7fff001fefe4 = t1206;
    *(uint8_t*)0x7fff001fefe3 = t1207;
    *(uint8_t*)0x7fff001fefe2 = t1208;
    *(uint8_t*)0x7fff001fefe1 = t1209;
    *(uint64_t*)0x7fff001fefe0 = v12018;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1210;
    *(uint8_t*)0x7fff001fefde = t1211;
    *(uint8_t*)0x7fff001fefdd = t1212;
    *(uint8_t*)0x7fff001fefdc = t1213;
    *(uint8_t*)0x7fff001fefdb = t1214;
    *(uint8_t*)0x7fff001fefda = t1215;
    *(uint8_t*)0x7fff001fefd9 = t1216;
    *(uint64_t*)0x7fff001fefd8 = v12016;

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
    *(uint8_t*)0x0 = t1217;
    *(uint8_t*)0x0 = t1217;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1218;
    *(uint8_t*)0x0 = t1218;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1219;
    *(uint8_t*)0x0 = t1219;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1220;
    *(uint8_t*)0x0 = t1220;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1221;
    *(uint8_t*)0x0 = t1221;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1222;
    *(uint8_t*)0x0 = t1222;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1223;
    *(uint8_t*)0x0 = t1223;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1224;
    *(uint8_t*)0x0 = t1224;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1225;
    *(uint8_t*)0x0 = t1225;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1226;
    *(uint8_t*)0x0 = t1226;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1227;
    *(uint8_t*)0x0 = t1227;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1228;
    *(uint8_t*)0x0 = t1228;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1229;
    *(uint8_t*)0x0 = t1229;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1230;
    *(uint8_t*)0x0 = t1230;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1231;
    *(uint8_t*)0x0 = t1231;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1232;
    *(uint8_t*)0x0 = t1232;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1233;
    *(uint8_t*)0x0 = t1233;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1234;
    *(uint8_t*)0x0 = t1234;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1235;
    *(uint8_t*)0x0 = t1235;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1236;
    *(uint8_t*)0x0 = t1236;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1237;
    *(uint8_t*)0x0 = t1237;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1238;
    *(uint8_t*)0x0 = t1238;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1239;
    *(uint8_t*)0x0 = t1239;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1240;
    *(uint8_t*)0x0 = t1240;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1241;
    *(uint8_t*)0x0 = t1241;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1242;
    *(uint8_t*)0x0 = t1242;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1243;
    *(uint8_t*)0x0 = t1243;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1244;
    *(uint8_t*)0x0 = t1244;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1245;
    *(uint8_t*)0x0 = t1245;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1246;
    *(uint8_t*)0x0 = t1246;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1247;
    *(uint8_t*)0x0 = t1247;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1248;
    *(uint8_t*)0x0 = t1248;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1249;
    *(uint8_t*)0x0 = t1249;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1250;
    *(uint8_t*)0x0 = t1250;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1251;
    *(uint8_t*)0x0 = t1251;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1252;
    *(uint8_t*)0x0 = t1252;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1253;
    *(uint8_t*)0x0 = t1253;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1254;
    *(uint8_t*)0x0 = t1254;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1255;
    *(uint8_t*)0x0 = t1255;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1256;
    *(uint8_t*)0x0 = t1256;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1257;
    *(uint8_t*)0x0 = t1257;
```
