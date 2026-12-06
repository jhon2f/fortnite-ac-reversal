# Devirtualized pseudocode — chain bdll_1804041f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804041f3` |
| seed | `0xe03d16df045e9029` |
| insns_emulated | `4000` |
| expected_insns | `1015` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xef5111dfd43287f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1793 |
| raw mem_writes | 6041 |
| stmts after lifting | 3936 |
| constant-only writes before fold | 1814 |
| constant-only writes after fold  | 1814 |
| byte-stores coalesced | 214 |
| stmts killed by DCE | 1333 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.60 |

## Final register state (meta.final_regs)

```
   rax = 0xd583ebcd7baae251
   rcx = 0x0
   rdx = 0x691ec0607bf97e
   r12 = 0xef6b803818842368
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xef5111dfd432881
```

## CSE common sub-expressions

```
    t1 = (v2822 + v2805)
    t2 = (v2839 - v2829)
    t3 = (v2851 + v2843)
    t4 = (v3190 - v2841)
    t5 = (v3192 - v3186)
    t6 = (v3170 + v3233)
    t7 = (v4484 ^ v4480)
    t8 = (v4486 * v4480)
    t9 = (v4497 >> 0x3c)
   t10 = (v4506 >> 0x20)
   t11 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t12 = (v4524 ^ v4522)
   t13 = (v4526 * v4522)
   t14 = (v4537 >> 0x3c)
   t15 = (v4546 >> 0x20)
   t16 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t17 = (v4515 ^ v4493)
   t18 = (v4562 * v4480)
   t19 = (v4555 ^ v4533)
   t20 = (v4573 * v4522)
   t21 = (v4569 ^ v4580)
   t22 = (v4591 + v4584)
   t23 = (v4603 ^ v4601)
   t24 = (v4605 * v4601)
   t25 = (v4616 >> 0x3c)
   t26 = (v4625 >> 0x20)
   t27 = (v4627 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
   t28 = (v4634 ^ v4612)
   t29 = (v4641 * v4601)
   t30 = (v4648 ^ v4580)
   t31 = (v4659 ^ v4652)
   t32 = (v4670 ^ v4668)
   t33 = (v4672 * v4668)
   t34 = (v4683 >> 0x3c)
   t35 = (v4692 >> 0x20)
   t36 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t37 = (v4701 ^ v4679)
   t38 = (v4708 * v4668)
   t39 = (v4715 ^ v4580)
   t40 = (v4726 ^ v4719)
   t41 = (v4728 | v4661)
   t42 = concat(0x0, ((v4762 == 1) ? 0x1 : 0x0))
   t43 = (v4768 ^ v4766)
   t44 = (v4770 * v4766)
   t45 = (v4781 >> 0x3c)
   t46 = (v4790 >> 0x20)
   t47 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t48 = (v4799 ^ v4777)
   t49 = (v4806 * v4766)
   t50 = (v4813 ^ v4580)
   t51 = concat(0x0, ((v4839 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4858)
   t53 = (v4859 * v4593)
   t54 = (v4870 - v4866)
   t55 = (v4880 + v4866)
   t56 = (v4961 - v4884)
   t57 = (v4971 + v4963)
   t58 = (v4985 ^ v4981)
   t59 = (v4987 * v4981)
   t60 = (v4998 >> 0x3c)
   t61 = (v5007 >> 0x20)
   t62 = (v5009 >> (zext<64>(extract<7:0>(v5000)) & 0x3f))
   t63 = (v5016 ^ v4994)
   t64 = (v5032 ^ v5030)
   t65 = (v5034 * v5030)
   t66 = (v5045 >> 0x3c)
   t67 = (v5054 >> 0x20)
   t68 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t69 = (v5023 * v4981)
   t70 = (v5063 ^ v5041)
   t71 = (v5074 * v5030)
   t72 = (v5081 ^ v5070)
   t73 = (v5131 ^ v5124)
   t74 = concat(0x0, ((v5145 == 0) ? 0x1 : 0x0))
   t75 = (v5162 ^ v5160)
   t76 = (v5164 * v5160)
   t77 = (v5175 >> 0x3c)
   t78 = (v5184 >> 0x20)
   t79 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
   t80 = (v5193 ^ v5171)
   t81 = (v5200 * v5160)
   t82 = (v5207 ^ v5070)
   t83 = (v5218 ^ v5211)
   t84 = concat(0x0, ((v5232 == 0) ? 0x1 : 0x0))
   t85 = (v5249 ^ v5247)
   t86 = (v5251 * v5247)
   t87 = (v5262 >> 0x3c)
   t88 = (v5271 >> 0x20)
   t89 = (v5273 >> (zext<64>(extract<7:0>(v5264)) & 0x3f))
   t90 = (v5280 ^ v5258)
   t91 = (v5304 * v5247)
   t92 = (v5311 ^ v5070)
   t93 = (v5322 ^ v5315)
   t94 = concat(0x0, ((v5336 == 0) ? 0x1 : 0x0))
   t95 = (v5227 | v5140)
   t96 = (v5351 | v5331)
   t97 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5369)
   t99 = (v5392 ^ v5390)
  t100 = (v5394 * v5390)
  t101 = (v5405 >> 0x3c)
  t102 = (v5414 >> 0x20)
  t103 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
  t104 = (v5423 ^ v5401)
  t105 = (v5430 * v5390)
  t106 = (v5437 ^ v5070)
  t107 = (v5459 - v4884)
  t108 = (v5461 - v5120)
  t109 = (v5477 + v5469)
  t110 = (v5479 * v5377)
  t111 = (v5120 + v5674)
  t112 = (v5689 + v4884)
  t113 = (v5723 - v5704)
  t114 = (v5919 - v4884)
  t115 = (v5926 - v5691)
  t116 = (v5934 - v5674)
  t117 = (v5998 + v5950)
  t118 = (v6337 - v4884)
  t119 = (v6339 - v5120)
  t120 = (v6347 - v5674)
  t121 = (v6379 + v6371)
  t122 = (v6389 + v2882)
  t123 = (v6407 + v6419)
  t124 = (v6459 ^ v6467)
  t125 = (v6476 - v6469)
  t126 = (v6544 | v6551)
  t127 = (v6478 * v6553)
  t128 = -(v6469)
  t129 = (v6566 - v6560)
  t130 = (v6560 + v6469)
  t131 = (v6469 - v6632)
  t132 = (v6686 + v6632)
  t133 = (v6776 - v6690)
  t134 = (v6799 + v6791)
  t135 = (v6813 - v6690)
  t136 = (v6690 + v6809)
  t137 = (v6815 - v6809)
  t138 = -(v6467)
  t139 = (v6868 * v6839)
  t140 = (v6870 - v6864)
  t141 = (v6876 * v6884)
  t142 = (v6886 + v6864)
  t143 = (v6839 + v6890)
  t144 = -(v6890)
  t145 = (v6945 * v6938)
  t146 = (v6947 + v6823)
  t147 = (v3382 - v6613)
  t148 = (v6990 * v6970)
  t149 = (v6992 + v6996)
  t150 = (v6996 - v7006)
  t151 = (v7006 + v7016)
  t152 = (v7032 - v7020)
  t153 = (v7044 + v7036)
  t154 = (v7020 + v7054)
  t155 = (v7054 + v7028)
  t156 = -(v7066)
  t157 = (v7074 * v6938)
  t158 = (v7082 + v7058)
  t159 = (v7115 * v6970)
  t160 = (v7129 + v7123)
  t161 = (v7145 | v5147)
  t162 = (v7154 | v7147)
  t163 = (v7177 * v7170)
  t164 = (v7183 + v7179)
  t165 = (v7185 * v3105)
  t166 = -(v6922)
  t167 = concat(extract<63:8>(v7086), 0x0)
  t168 = (v7367 + v5441)
  t169 = (v7375 * v7383)
  t170 = (v7365 - v7385)
  t171 = (v7428 + v7420)
  t172 = (v7507 * v7383)
  t173 = (v7462 * v7216)
  t174 = (v7523 - v7525)
  t175 = (v7527 - v7519)
  t176 = (v7497 - v7515)
  t177 = (v7557 + v7549)
  t178 = (v7579 + v7571)
  t179 = (v7603 + v7595)
  t180 = (v7605 + 0xca6a)
  t181 = (v7621 - v7444)
  t182 = (v7519 + v7525)
  t183 = (v7654 - v7519)
  t184 = -(v7705)
  t185 = (v7705 + v7717)
  t186 = (v7723 - v7727)
  t187 = (v7743 + v7735)
  t188 = (v7727 + v7753)
  t189 = (v7753 + v7717)
  t190 = -(v7765)
  t191 = (v7773 * v6938)
  t192 = (v7781 + v7757)
  t193 = (v7804 + v7444)
  t194 = (v7888 + v7515)
  t195 = (v7928 + v7920)
  t196 = (v7930 + v6429)
  t197 = (v8064 & v8062)
  t198 = (0x8 + v7987)
  t199 = (v8073 & v8062)
  t200 = (v7987 >> 0x25)
  t201 = zext<?>(v8097)
  t202 = (v8098 << 0x25)
  t203 = (v8075 - v8113)
  t204 = (v8115 + v8106)
  t205 = (v7983 - v8154)
  t206 = (v8165 + v8158)
  t207 = (v8185 ^ v8181)
  t208 = (v8187 * v8181)
  t209 = (v8198 >> 0x3c)
  t210 = (v8207 >> 0x20)
  t211 = (v8209 >> (zext<64>(extract<7:0>(v8200)) & 0x3f))
  t212 = (v8223 + v8173)
  t213 = (v8216 ^ v8194)
  t214 = (v8233 * v8181)
  t215 = (v8246 ^ v8244)
  t216 = (v8248 * v8244)
  t217 = (v8259 >> 0x3c)
  t218 = (v8268 >> 0x20)
  t219 = (v8270 >> (zext<64>(extract<7:0>(v8261)) & 0x3f))
  t220 = (v8277 ^ v8255)
  t221 = (v8284 * v8244)
  t222 = (v8291 ^ v8240)
  t223 = (v8302 ^ v8295)
  t224 = (v8313 ^ v8311)
  t225 = (v8328 * v8311)
  t226 = (v8339 >> 0x3c)
  t227 = (v8348 >> 0x20)
  t228 = (v8350 >> (zext<64>(extract<7:0>(v8341)) & 0x3f))
  t229 = (v8357 ^ v8335)
  t230 = (v8364 * v8311)
  t231 = (v8371 ^ v8240)
  t232 = (v8382 ^ v8375)
  t233 = (v8403 - v8131)
  t234 = (v8384 | v8304)
  t235 = concat(0x0, ((v8425 == 1) ? 0x1 : 0x0))
  t236 = (v8431 ^ v8429)
  t237 = (v8433 * v8429)
  t238 = (v8444 >> 0x3c)
  t239 = (v8453 >> 0x20)
  t240 = (v8455 >> (zext<64>(extract<7:0>(v8446)) & 0x3f))
  t241 = (v8462 ^ v8440)
  t242 = (v8469 * v8429)
  t243 = (v8476 ^ v8240)
  t244 = concat(0x0, ((v8495 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v8501)
  t246 = (v8225 * v8502)
  t247 = (v8509 + v8405)
  t248 = (v8549 + v7973)
  t249 = (v8576 + 0xffffffffffffffa8)
  t250 = -(v8549)
  t251 = (v8896 * v8513)
  t252 = (v8918 + v8910)
  t253 = (v8955 * v8711)
  t254 = (v8968 ^ v8966)
  t255 = (v8972 * v8966)
  t256 = (v8983 >> 0x3c)
  t257 = (v8992 >> 0x20)
  t258 = (v8994 >> (zext<64>(extract<7:0>(v8985)) & 0x3f))
  t259 = (v9010 ^ v9008)
  t260 = (v9014 * v9008)
  t261 = (v9025 >> 0x3c)
  t262 = (v9034 >> 0x20)
  t263 = (v9036 >> (zext<64>(extract<7:0>(v9027)) & 0x3f))
  t264 = (v9001 ^ v8979)
  t265 = (v9050 * v8966)
  t266 = (v9043 ^ v9021)
  t267 = (v9061 * v9008)
  t268 = (v9074 ^ v9072)
  t269 = (v9076 * v9072)
  t270 = (v9087 >> 0x3c)
  t271 = (v9096 >> 0x20)
  t272 = (v9098 >> (zext<64>(extract<7:0>(v9089)) & 0x3f))
  t273 = (v9105 ^ v9083)
  t274 = (v9112 * v9072)
  t275 = (v9119 ^ v9068)
  t276 = (v9132 ^ v9130)
  t277 = (v9145 * v9130)
  t278 = (v9156 >> 0x3c)
  t279 = (v9165 >> 0x20)
  t280 = (v9167 >> (zext<64>(extract<7:0>(v9158)) & 0x3f))
  t281 = (v9181 ^ v9123)
  t282 = (v9174 ^ v9152)
  t283 = (v9203 * v9130)
  t284 = (v9210 ^ v9068)
  t285 = (v9223 ^ v9221)
  t286 = (v9225 * v9221)
  t287 = (v9236 >> 0x3c)
  t288 = (v9245 >> 0x20)
  t289 = (v9247 >> (zext<64>(extract<7:0>(v9238)) & 0x3f))
  t290 = (v9261 ^ v9214)
  t291 = (v9254 ^ v9232)
  t292 = (v9281 * v9221)
  t293 = (v9057 ^ v9068)
  t294 = (v9288 ^ v9068)
  t295 = (v9317 ^ v9310)
  t296 = (v9520 + v9292)
  t297 = (v9263 | v9190)
  t298 = (v9536 | v9326)
  t299 = concat(0x0, ((v9555 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v9603)
  t301 = (v9528 * v9604)
  t302 = (v9869 - v9841)
  t303 = (v9879 + v9871)
  t304 = (v9924 ^ v9922)
  t305 = (v9926 * v9922)
  t306 = (v9937 >> 0x3c)
  t307 = (v9946 >> 0x20)
  t308 = (v9948 >> (zext<64>(extract<7:0>(v9939)) & 0x3f))
  t309 = (v9955 ^ v9933)
  t310 = (v9987 * v9922)
  t311 = (v9994 ^ v8240)
  t312 = (v9510 + v9998)
  t313 = (v10016 - v9841)
  t314 = (v10034 + v10026)
  t315 = (v10069 + v10061)
  t316 = (v10083 ^ v10079)
  t317 = (v10085 * v10079)
  t318 = (v10096 >> 0x3c)
  t319 = (v10105 >> 0x20)
  t320 = (v10107 >> (zext<64>(extract<7:0>(v10098)) & 0x3f))
  t321 = (v10114 ^ v10092)
  t322 = (v10130 ^ v10128)
  t323 = (v10132 * v10128)
  t324 = (v10143 >> 0x3c)
  t325 = (v10152 >> 0x20)
  t326 = (v10154 >> (zext<64>(extract<7:0>(v10145)) & 0x3f))
  t327 = (v10121 * v10079)
  t328 = (v10161 ^ v10139)
  t329 = (v10172 * v10128)
  t330 = (v10168 ^ v10179)
  t331 = (v10192 ^ v10190)
  t332 = (v10194 * v10190)
  t333 = (v10205 >> 0x3c)
  t334 = (v10214 >> 0x20)
  t335 = (v10216 >> (zext<64>(extract<7:0>(v10207)) & 0x3f))
  t336 = (v10230 ^ v10183)
  t337 = (v10223 ^ v10201)
  t338 = (v10239 * v10190)
  t339 = (v10246 ^ v10179)
  t340 = (v10257 ^ v10250)
  t341 = (v10259 | v10232)
  t342 = (v10275 ^ v10273)
  t343 = (v10277 * v10273)
  t344 = (v10288 >> 0x3c)
  t345 = (v10297 >> 0x20)
  t346 = (v10299 >> (zext<64>(extract<7:0>(v10290)) & 0x3f))
  t347 = (v10306 ^ v10284)
  t348 = (v10313 * v10273)
  t349 = (v10320 ^ v10179)
  t350 = (v10331 ^ v10324)
  t351 = (v10333 | v10266)
  t352 = concat(0x0, ((v10382 == 1) ? 0x1 : 0x0))
  t353 = (v10388 ^ v10386)
  t354 = (v10390 * v10386)
  t355 = (v10401 >> 0x3c)
  t356 = (v10410 >> 0x20)
  t357 = (v10412 >> (zext<64>(extract<7:0>(v10403)) & 0x3f))
  t358 = (v10419 ^ v10397)
  t359 = (v10439 * v10386)
  t360 = (v10446 ^ v10179)
  t361 = (v9510 + v10450)
  t362 = (v10468 - v9841)
  t363 = (v10508 + v10500)
  t364 = (v10520 + v9495)
  t365 = (v10528 + v9841)
  t366 = (v10552 + v10564)
  t367 = (v10613 * v10615)
  t368 = (v10655 - v10648)
  t369 = (v10665 + v10657)
  t370 = (v10688 | v10677)
  t371 = (v10722 * v10667)
  t372 = (v10735 + v10729)
  t373 = (v10762 - v10764)
  t374 = zext<?>(v10814)
  t375 = zext<?>(v10817)
  t376 = zext<?>(v10825)
  t377 = (0x607bf97e + v10430)
  t378 = (v10834 - v10826)
  t379 = (v10846 & v10848)
  t380 = (v10836 & v10848)
  t381 = (v10838 & v10848)
  t382 = (v10875 * v10929)
  t383 = (v10990 >> 0x25)
  t384 = (v10430 >> 0x24)
  t385 = zext<?>(v11006)
  t386 = concat(0x0, (((~(v11023) & ~(v11027)) == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v11031)
  t388 = zext<?>(v11047)
  t389 = zext<?>(v11056)
  t390 = zext<?>(v11073)
  t391 = (v11074 << 0x25)
  t392 = (v10864 + v11089)
  t393 = (v11097 + v11082)
  t394 = (v11089 + v11126)
  t395 = (v11128 - v11115)
  t396 = (v11130 * v11119)
  t397 = (v11142 * v11126)
  t398 = (v11144 + v11089)
  t399 = (v11148 - v11115)
  t400 = (v11162 + v11115)
  t401 = (v11170 - v11138)
  t402 = (v11178 + v11138)
  t403 = (v11236 | v9263)
  t404 = (v11238 | v9183)
  t405 = concat(0x0, ((v11259 == 0) ? 0x1 : 0x0))
  t406 = concat(0x0, (((v11259 == 0) ? 0x1 : 0x0) & 0xea))
  t407 = zext<?>(v11363)
  t408 = (v11364 * v11377)
  t409 = (v11385 * v11383)
  t410 = (v11387 + v9012)
  t411 = (v11399 * v11401)
  t412 = (v11407 * v11377)
  t413 = (v11409 + v11403)
  t414 = (v11421 * v8739)
  t415 = (v11413 + v11423)
  t416 = (v11379 * v11435)
  t417 = (v11441 * v11383)
  t418 = (v11427 + v11437)
  t419 = (v11443 + v11437)
  t420 = (v11520 * v11401)
  t421 = (v11526 - v8778)
  t422 = (v11611 + v9292)
  t423 = (v11619 * v11627)
  t424 = (v11668 * v11627)
  t425 = (v11627 | v11113)
  t426 = (v11698 * v11401)
  t427 = (v11691 * v11704)
  t428 = (v11587 + v11712)
  t429 = -(v11712)
  t430 = (v11579 * v11401)
  t431 = (v11736 * v11401)
  t432 = (v11732 + v11724)
  t433 = (v11738 + v11724)
  t434 = (v11839 - v11841)
  t435 = (v11843 * v10922)
  t436 = (v11851 + v11841)
  t437 = (v11878 * v11874)
  t438 = (v11874 + v11880)
  t439 = (v11884 + 0x1)
  t440 = (v11903 - v11876)
  t441 = -(v11629)
  t442 = (v11980 + v11972)
  t443 = (v11658 - v11676)
  t444 = (v12015 + v11996)
  t445 = -(v12029)
  t446 = (v12122 * v12118)
  t447 = (v12132 + v12149)
  t448 = (v12142 * v12151)
  t449 = (v12157 * v12149)
  t450 = (v12159 + v12132)
  t451 = (v12179 * v12171)
  t452 = (v12163 - v12153)
  t453 = (v12181 + v12153)
  t454 = (v12226 * v12228)
  t455 = (v12234 * v12228)
  t456 = (v12242 * v12240)
  t457 = (v12244 + v12230)
  t458 = (v12236 * v12224)
  t459 = (v12260 * v12228)
  t460 = (v12228 * v12240)
  t461 = (v12262 + v12256)
  t462 = (v12266 + v12256)
  t463 = (v12329 - v12331)
  t464 = (v12349 + v12341)
  t465 = (v12375 + v12367)
  t466 = (v11972 + v10450)
  t467 = (v12421 + v12413)
  t468 = (v12435 + v11629)
  t469 = (v12467 + v12459)
  t470 = (v12522 + v12331)
  t471 = (v12524 + v9998)
  t472 = (v12561 + v12553)
  t473 = (v12563 + 0x6edf)
  t474 = (v12593 + v12591)
  t475 = (v12617 + v11676)
  t476 = (v12657 + v12649)
  t477 = (v12659 + v10574)
  t478 = (v12877 * v12875)
  t479 = (v12883 >> 0x20)
  t480 = (v12892 >> 0x3c)
  t481 = (v12901 >> (zext<64>(extract<7:0>(v12894)) & 0x3f))
  t482 = (v12903 ^ v12879)
  t483 = (v12919 * v12875)
  t484 = (v12926 ^ v12871)
  t485 = (v12885 >> (zext<64>(extract<7:0>(v12894)) & 0x3f))
  t486 = (v12937 ^ v12879)
  t487 = (v12944 * v12875)
  t488 = (v12951 ^ v12871)
  t489 = (v12962 * v12955)
  t490 = (v12968 ^ v12871)
  t491 = (v12970 ^ v12964)
  t492 = (v12984 * v12955)
  t493 = (v12990 ^ v12986)
  t494 = (v12999 * v12930)
  t495 = (v13005 - v13001)
  t496 = (v13015 * v12930)
  t497 = (v13021 - v13017)
  t498 = extract<63:56>(v2059)
  t499 = extract<55:48>(v2059)
  t500 = extract<47:40>(v2059)
  t501 = extract<39:32>(v2059)
  t502 = extract<31:24>(v2059)
  t503 = extract<23:16>(v2059)
  t504 = extract<15:8>(v2059)
  t505 = extract<63:56>(v2050)
  t506 = extract<55:48>(v2050)
  t507 = extract<47:40>(v2050)
  t508 = extract<39:32>(v2050)
  t509 = extract<31:24>(v2050)
  t510 = extract<23:16>(v2050)
  t511 = extract<15:8>(v2050)
  t512 = extract<63:56>(v2056)
  t513 = extract<55:48>(v2056)
  t514 = extract<47:40>(v2056)
  t515 = extract<39:32>(v2056)
  t516 = extract<31:24>(v2056)
  t517 = extract<23:16>(v2056)
  t518 = extract<15:8>(v2056)
  t519 = extract<63:56>(v2048)
  t520 = extract<55:48>(v2048)
  t521 = extract<47:40>(v2048)
  t522 = extract<39:32>(v2048)
  t523 = extract<31:24>(v2048)
  t524 = extract<23:16>(v2048)
  t525 = extract<15:8>(v2048)
  t526 = extract<63:56>(v2049)
  t527 = extract<55:48>(v2049)
  t528 = extract<47:40>(v2049)
  t529 = extract<39:32>(v2049)
  t530 = extract<31:24>(v2049)
  t531 = extract<23:16>(v2049)
  t532 = extract<15:8>(v2049)
  t533 = extract<63:56>(v2055)
  t534 = extract<55:48>(v2055)
  t535 = extract<47:40>(v2055)
  t536 = extract<39:32>(v2055)
  t537 = extract<31:24>(v2055)
  t538 = extract<23:16>(v2055)
  t539 = extract<15:8>(v2055)
  t540 = extract<63:56>(v2054)
  t541 = extract<55:48>(v2054)
  t542 = extract<47:40>(v2054)
  t543 = extract<39:32>(v2054)
  t544 = extract<31:24>(v2054)
  t545 = extract<23:16>(v2054)
  t546 = extract<15:8>(v2054)
  t547 = extract<63:56>(v2051)
  t548 = extract<55:48>(v2051)
  t549 = extract<47:40>(v2051)
  t550 = extract<39:32>(v2051)
  t551 = extract<31:24>(v2051)
  t552 = extract<23:16>(v2051)
  t553 = extract<15:8>(v2051)
  t554 = extract<63:56>(v2247)
  t555 = extract<55:48>(v2247)
  t556 = extract<47:40>(v2247)
  t557 = extract<39:32>(v2247)
  t558 = extract<31:24>(v2247)
  t559 = extract<23:16>(v2247)
  t560 = extract<15:8>(v2247)
  t561 = extract<63:56>(v2058)
  t562 = extract<55:48>(v2058)
  t563 = extract<47:40>(v2058)
  t564 = extract<39:32>(v2058)
  t565 = extract<31:24>(v2058)
  t566 = extract<23:16>(v2058)
  t567 = extract<15:8>(v2058)
  t568 = extract<63:56>(v2053)
  t569 = extract<55:48>(v2053)
  t570 = extract<47:40>(v2053)
  t571 = extract<39:32>(v2053)
  t572 = extract<31:24>(v2053)
  t573 = extract<23:16>(v2053)
  t574 = extract<15:8>(v2053)
  t575 = extract<63:56>(v2057)
  t576 = extract<55:48>(v2057)
  t577 = extract<47:40>(v2057)
  t578 = extract<39:32>(v2057)
  t579 = extract<31:24>(v2057)
  t580 = extract<23:16>(v2057)
  t581 = extract<15:8>(v2057)
  t582 = extract<63:56>(v2805)
  t583 = extract<55:48>(v2805)
  t584 = extract<47:40>(v2805)
  t585 = extract<39:32>(v2805)
  t586 = extract<31:24>(v2805)
  t587 = extract<23:16>(v2805)
  t588 = extract<15:8>(v2805)
  t589 = extract<63:56>(v3038)
  t590 = extract<55:48>(v3038)
  t591 = extract<47:40>(v3038)
  t592 = extract<39:32>(v3038)
  t593 = extract<31:24>(v3038)
  t594 = extract<23:16>(v3038)
  t595 = extract<15:8>(v3038)
  t596 = extract<63:56>(v3051)
  t597 = extract<55:48>(v3051)
  t598 = extract<47:40>(v3051)
  t599 = extract<39:32>(v3051)
  t600 = extract<31:24>(v3051)
  t601 = extract<23:16>(v3051)
  t602 = extract<15:8>(v3051)
  t603 = extract<63:56>(v3064)
  t604 = extract<55:48>(v3064)
  t605 = extract<47:40>(v3064)
  t606 = extract<39:32>(v3064)
  t607 = extract<31:24>(v3064)
  t608 = extract<23:16>(v3064)
  t609 = extract<15:8>(v3064)
  t610 = extract<63:56>(v3077)
  t611 = extract<55:48>(v3077)
  t612 = extract<47:40>(v3077)
  t613 = extract<39:32>(v3077)
  t614 = extract<31:24>(v3077)
  t615 = extract<23:16>(v3077)
  t616 = extract<15:8>(v3077)
  t617 = extract<63:56>(v3105)
  t618 = extract<55:48>(v3105)
  t619 = extract<47:40>(v3105)
  t620 = extract<39:32>(v3105)
  t621 = extract<31:24>(v3105)
  t622 = extract<23:16>(v3105)
  t623 = extract<15:8>(v3105)
  t624 = extract<63:56>(v3118)
  t625 = extract<55:48>(v3118)
  t626 = extract<47:40>(v3118)
  t627 = extract<39:32>(v3118)
  t628 = extract<31:24>(v3118)
  t629 = extract<23:16>(v3118)
  t630 = extract<15:8>(v3118)
  t631 = extract<63:56>(v3144)
  t632 = extract<55:48>(v3144)
  t633 = extract<47:40>(v3144)
  t634 = extract<39:32>(v3144)
  t635 = extract<31:24>(v3144)
  t636 = extract<23:16>(v3144)
  t637 = extract<15:8>(v3144)
  t638 = extract<63:56>(v3382)
  t639 = extract<55:48>(v3382)
  t640 = extract<47:40>(v3382)
  t641 = extract<39:32>(v3382)
  t642 = extract<31:24>(v3382)
  t643 = extract<23:16>(v3382)
  t644 = extract<15:8>(v3382)
  t645 = (v4817 - v4824)
  t646 = (extract<31:0>(v4856) & extract<31:0>(v4764))
  t647 = extract<63:56>(v5289)
  t648 = extract<55:48>(v5289)
  t649 = extract<47:40>(v5289)
  t650 = extract<39:32>(v5289)
  t651 = extract<31:24>(v5289)
  t652 = extract<23:16>(v5289)
  t653 = extract<15:8>(v5289)
  t654 = (extract<31:0>(v5367) & 0x1)
  t655 = extract<63:56>(v5370)
  t656 = extract<55:48>(v5370)
  t657 = extract<47:40>(v5370)
  t658 = extract<39:32>(v5370)
  t659 = extract<31:24>(v5369)
  t660 = extract<23:16>(v5369)
  t661 = extract<15:8>(v5369)
  t662 = extract<63:56>(v5441)
  t663 = extract<55:48>(v5441)
  t664 = extract<47:40>(v5441)
  t665 = extract<39:32>(v5441)
  t666 = extract<31:24>(v5441)
  t667 = extract<23:16>(v5441)
  t668 = extract<15:8>(v5441)
  t669 = extract<63:56>(v5120)
  t670 = extract<55:48>(v5120)
  t671 = extract<47:40>(v5120)
  t672 = extract<39:32>(v5120)
  t673 = extract<31:24>(v5120)
  t674 = extract<23:16>(v5120)
  t675 = extract<15:8>(v5120)
  t676 = extract<63:56>(v5704)
  t677 = extract<55:48>(v5704)
  t678 = extract<47:40>(v5704)
  t679 = extract<39:32>(v5704)
  t680 = extract<31:24>(v5704)
  t681 = extract<23:16>(v5704)
  t682 = extract<15:8>(v5704)
  t683 = extract<63:56>(v5801)
  t684 = extract<55:48>(v5801)
  t685 = extract<47:40>(v5801)
  t686 = extract<39:32>(v5801)
  t687 = extract<31:24>(v5801)
  t688 = extract<23:16>(v5801)
  t689 = extract<15:8>(v5801)
  t690 = extract<63:56>(v6429)
  t691 = extract<55:48>(v6429)
  t692 = extract<47:40>(v6429)
  t693 = extract<39:32>(v6429)
  t694 = extract<31:24>(v6429)
  t695 = extract<23:16>(v6429)
  t696 = extract<15:8>(v6429)
  t697 = extract<63:56>(v6594)
  t698 = extract<55:48>(v6594)
  t699 = extract<47:40>(v6594)
  t700 = extract<39:32>(v6594)
  t701 = extract<31:24>(v6594)
  t702 = extract<23:16>(v6594)
  t703 = extract<15:8>(v6594)
  t704 = extract<63:56>((v3382 - v6613))
  t705 = extract<55:48>((v3382 - v6613))
  t706 = extract<47:40>((v3382 - v6613))
  t707 = extract<39:32>((v3382 - v6613))
  t708 = extract<31:24>((v3382 - v6613))
  t709 = extract<23:16>((v3382 - v6613))
  t710 = extract<15:8>((v3382 - v6613))
  t711 = extract<63:56>(v6938)
  t712 = extract<55:48>(v6938)
  t713 = extract<47:40>(v6938)
  t714 = extract<39:32>(v6938)
  t715 = extract<63:56>(v7216)
  t716 = extract<55:48>(v7216)
  t717 = extract<47:40>(v7216)
  t718 = extract<39:32>(v7216)
  t719 = extract<31:24>(v7216)
  t720 = extract<23:16>(v7216)
  t721 = extract<15:8>(v7216)
  t722 = extract<63:56>(v7255)
  t723 = extract<55:48>(v7255)
  t724 = extract<47:40>(v7255)
  t725 = extract<39:32>(v7255)
  t726 = extract<31:24>(v7255)
  t727 = extract<23:16>(v7255)
  t728 = extract<15:8>(v7255)
  t729 = extract<63:56>(v7268)
  t730 = extract<55:48>(v7268)
  t731 = extract<47:40>(v7268)
  t732 = extract<39:32>(v7268)
  t733 = extract<31:24>(v7268)
  t734 = extract<23:16>(v7268)
  t735 = extract<15:8>(v7268)
  t736 = extract<63:56>(v6998)
  t737 = extract<55:48>(v6998)
  t738 = extract<47:40>(v6998)
  t739 = extract<39:32>(v6998)
  t740 = extract<31:24>(v6998)
  t741 = extract<23:16>(v6998)
  t742 = extract<15:8>(v6998)
  t743 = extract<63:56>(v6962)
  t744 = extract<55:48>(v6962)
  t745 = extract<47:40>(v6962)
  t746 = extract<39:32>(v6962)
  t747 = extract<31:24>(v6962)
  t748 = extract<23:16>(v6962)
  t749 = extract<15:8>(v6962)
  t750 = extract<63:56>(v7086)
  t751 = extract<55:48>(v7086)
  t752 = extract<47:40>(v7086)
  t753 = extract<39:32>(v7086)
  t754 = extract<31:24>(v7086)
  t755 = extract<23:16>(v7086)
  t756 = extract<15:8>(v7086)
  t757 = extract<63:56>(v7137)
  t758 = extract<55:48>(v7137)
  t759 = extract<47:40>(v7137)
  t760 = extract<39:32>(v7137)
  t761 = extract<31:24>(v7137)
  t762 = extract<23:16>(v7137)
  t763 = extract<15:8>(v7137)
  t764 = extract<63:56>(v7193)
  t765 = extract<55:48>(v7193)
  t766 = extract<47:40>(v7193)
  t767 = extract<39:32>(v7193)
  t768 = extract<31:24>(v7193)
  t769 = extract<23:16>(v7193)
  t770 = extract<15:8>(v7193)
  t771 = extract<63:56>(v7197)
  t772 = extract<55:48>(v7197)
  t773 = extract<47:40>(v7197)
  t774 = extract<39:32>(v7197)
  t775 = extract<31:24>(v7197)
  t776 = extract<23:16>(v7197)
  t777 = extract<15:8>(v7197)
  t778 = extract<63:56>(v7684)
  t779 = extract<55:48>(v7684)
  t780 = extract<47:40>(v7684)
  t781 = extract<39:32>(v7684)
  t782 = extract<31:24>(v7684)
  t783 = extract<23:16>(v7684)
  t784 = extract<15:8>(v7684)
  t785 = extract<63:56>(v7785)
  t786 = extract<55:48>(v7785)
  t787 = extract<47:40>(v7785)
  t788 = extract<39:32>(v7785)
  t789 = extract<31:24>(v7785)
  t790 = extract<23:16>(v7785)
  t791 = extract<15:8>(v7785)
  t792 = extract<63:56>(v7814)
  t793 = extract<55:48>(v7814)
  t794 = extract<47:40>(v7814)
  t795 = extract<39:32>(v7814)
  t796 = extract<31:24>(v7814)
  t797 = extract<23:16>(v7814)
  t798 = extract<15:8>(v7814)
  t799 = extract<63:56>(v7956)
  t800 = extract<55:48>(v7956)
  t801 = extract<47:40>(v7956)
  t802 = extract<39:32>(v7956)
  t803 = extract<31:24>(v7956)
  t804 = extract<23:16>(v7956)
  t805 = extract<15:8>(v7956)
  t806 = extract<63:56>(v7987)
  t807 = extract<55:48>(v7987)
  t808 = extract<47:40>(v7987)
  t809 = extract<39:32>(v7987)
  t810 = extract<31:24>(v7987)
  t811 = extract<23:16>(v7987)
  t812 = extract<15:8>(v7987)
  t813 = (v8075 - v8066)
  t814 = (extract<31:0>(v8082) + zext<?>(v8091))
  t815 = extract<63:56>(v8183)
  t816 = extract<55:48>(v8183)
  t817 = extract<47:40>(v8183)
  t818 = extract<39:32>(v8183)
  t819 = extract<31:24>(v8183)
  t820 = extract<23:16>(v8183)
  t821 = extract<15:8>(v8183)
  t822 = (v8480 - v8487)
  t823 = (extract<31:0>(v8499) & extract<31:0>(v8427))
  t824 = extract<63:56>(v8502)
  t825 = extract<55:48>(v8502)
  t826 = extract<47:40>(v8502)
  t827 = extract<39:32>(v8502)
  t828 = extract<31:24>(v8501)
  t829 = extract<23:16>(v8501)
  t830 = extract<15:8>(v8501)
  t831 = extract<63:56>(v8620)
  t832 = extract<55:48>(v8620)
  t833 = extract<47:40>(v8620)
  t834 = extract<39:32>(v8620)
  t835 = extract<31:24>(v8620)
  t836 = extract<23:16>(v8620)
  t837 = extract<15:8>(v8620)
  t838 = extract<63:56>(v8633)
  t839 = extract<55:48>(v8633)
  t840 = extract<47:40>(v8633)
  t841 = extract<39:32>(v8633)
  t842 = extract<31:24>(v8633)
  t843 = extract<23:16>(v8633)
  t844 = extract<15:8>(v8633)
  t845 = extract<63:56>(v8646)
  t846 = extract<55:48>(v8646)
  t847 = extract<47:40>(v8646)
  t848 = extract<39:32>(v8646)
  t849 = extract<31:24>(v8646)
  t850 = extract<23:16>(v8646)
  t851 = extract<15:8>(v8646)
  t852 = extract<63:56>(v8672)
  t853 = extract<55:48>(v8672)
  t854 = extract<47:40>(v8672)
  t855 = extract<39:32>(v8672)
  t856 = extract<31:24>(v8672)
  t857 = extract<23:16>(v8672)
  t858 = extract<15:8>(v8672)
  t859 = extract<63:56>(v8685)
  t860 = extract<55:48>(v8685)
  t861 = extract<47:40>(v8685)
  t862 = extract<39:32>(v8685)
  t863 = extract<31:24>(v8685)
  t864 = extract<23:16>(v8685)
  t865 = extract<15:8>(v8685)
  t866 = extract<63:56>(v8711)
  t867 = extract<55:48>(v8711)
  t868 = extract<47:40>(v8711)
  t869 = extract<39:32>(v8711)
  t870 = extract<31:24>(v8711)
  t871 = extract<23:16>(v8711)
  t872 = extract<15:8>(v8711)
  t873 = extract<63:56>(v8724)
  t874 = extract<55:48>(v8724)
  t875 = extract<47:40>(v8724)
  t876 = extract<39:32>(v8724)
  t877 = extract<31:24>(v8724)
  t878 = extract<23:16>(v8724)
  t879 = extract<15:8>(v8724)
  t880 = extract<63:56>(v8739)
  t881 = extract<55:48>(v8739)
  t882 = extract<47:40>(v8739)
  t883 = extract<39:32>(v8739)
  t884 = extract<31:24>(v8739)
  t885 = extract<23:16>(v8739)
  t886 = extract<15:8>(v8739)
  t887 = extract<63:56>(v8752)
  t888 = extract<55:48>(v8752)
  t889 = extract<47:40>(v8752)
  t890 = extract<39:32>(v8752)
  t891 = extract<31:24>(v8752)
  t892 = extract<23:16>(v8752)
  t893 = extract<15:8>(v8752)
  t894 = extract<63:56>(v8765)
  t895 = extract<55:48>(v8765)
  t896 = extract<47:40>(v8765)
  t897 = extract<39:32>(v8765)
  t898 = extract<31:24>(v8765)
  t899 = extract<23:16>(v8765)
  t900 = extract<15:8>(v8765)
  t901 = extract<63:56>(v8778)
  t902 = extract<55:48>(v8778)
  t903 = extract<47:40>(v8778)
  t904 = extract<39:32>(v8778)
  t905 = extract<31:24>(v8778)
  t906 = extract<23:16>(v8778)
  t907 = extract<15:8>(v8778)
  t908 = extract<63:56>(v9012)
  t909 = extract<55:48>(v9012)
  t910 = extract<47:40>(v9012)
  t911 = extract<39:32>(v9012)
  t912 = extract<31:24>(v9012)
  t913 = extract<23:16>(v9012)
  t914 = extract<15:8>(v9012)
  t915 = extract<63:56>(v9183)
  t916 = extract<55:48>(v9183)
  t917 = extract<47:40>(v9183)
  t918 = extract<39:32>(v9183)
  t919 = extract<31:24>(v9183)
  t920 = extract<23:16>(v9183)
  t921 = extract<15:8>(v9183)
  t922 = extract<63:56>(v9263)
  t923 = extract<55:48>(v9263)
  t924 = extract<47:40>(v9263)
  t925 = extract<39:32>(v9263)
  t926 = extract<31:24>(v9263)
  t927 = extract<23:16>(v9263)
  t928 = extract<15:8>(v9263)
  t929 = extract<63:56>(v9292)
  t930 = extract<55:48>(v9292)
  t931 = extract<47:40>(v9292)
  t932 = extract<39:32>(v9292)
  t933 = extract<31:24>(v9292)
  t934 = extract<23:16>(v9292)
  t935 = extract<15:8>(v9292)
  t936 = extract<63:56>(v9319)
  t937 = extract<55:48>(v9319)
  t938 = extract<47:40>(v9319)
  t939 = extract<39:32>(v9319)
  t940 = extract<31:24>(v9319)
  t941 = extract<23:16>(v9319)
  t942 = extract<15:8>(v9319)
  t943 = (extract<31:0>(v9559) & 0x1)
  t944 = extract<63:56>(v9604)
  t945 = extract<55:48>(v9604)
  t946 = extract<47:40>(v9604)
  t947 = extract<39:32>(v9604)
  t948 = extract<31:24>(v9603)
  t949 = extract<23:16>(v9603)
  t950 = extract<15:8>(v9603)
  t951 = extract<63:56>(v9998)
  t952 = extract<55:48>(v9998)
  t953 = extract<47:40>(v9998)
  t954 = extract<39:32>(v9998)
  t955 = extract<31:24>(v9998)
  t956 = extract<23:16>(v9998)
  t957 = extract<15:8>(v9998)
  t958 = extract<63:56>(v10450)
  t959 = extract<55:48>(v10450)
  t960 = extract<47:40>(v10450)
  t961 = extract<39:32>(v10450)
  t962 = extract<31:24>(v10450)
  t963 = extract<23:16>(v10450)
  t964 = extract<15:8>(v10450)
  t965 = extract<63:56>(v10574)
  t966 = extract<55:48>(v10574)
  t967 = extract<47:40>(v10574)
  t968 = extract<39:32>(v10574)
  t969 = extract<31:24>(v10574)
  t970 = extract<23:16>(v10574)
  t971 = extract<15:8>(v10574)
  t972 = extract<63:56>(v10695)
  t973 = extract<55:48>(v10695)
  t974 = extract<47:40>(v10695)
  t975 = extract<39:32>(v10695)
  t976 = extract<31:24>(v10695)
  t977 = extract<23:16>(v10695)
  t978 = extract<15:8>(v10695)
  t979 = extract<63:56>(v10743)
  t980 = extract<55:48>(v10743)
  t981 = extract<47:40>(v10743)
  t982 = extract<39:32>(v10743)
  t983 = extract<31:24>(v10743)
  t984 = extract<23:16>(v10743)
  t985 = extract<15:8>(v10743)
  t986 = extract<31:0>(v10430)
  t987 = (v10814 & 0x607bf97e)
  t988 = (v10817 + v10817)
  t989 = extract<63:56>(v10922)
  t990 = extract<55:48>(v10922)
  t991 = extract<47:40>(v10922)
  t992 = extract<39:32>(v10922)
  t993 = extract<63:56>(v10948)
  t994 = extract<55:48>(v10948)
  t995 = extract<47:40>(v10948)
  t996 = extract<39:32>(v10948)
  t997 = extract<31:24>(v10948)
  t998 = extract<23:16>(v10948)
  t999 = extract<15:8>(v10948)
  t1000 = extract<63:56>(v10430)
  t1001 = extract<55:48>(v10430)
  t1002 = extract<47:40>(v10430)
  t1003 = extract<39:32>(v10430)
  t1004 = extract<31:24>(v10430)
  t1005 = extract<23:16>(v10430)
  t1006 = extract<15:8>(v10430)
  t1007 = (extract<31:0>(v10999) & 0x691ec)
  t1008 = (v10864 - v10857)
  t1009 = (extract<31:0>(v11029) | v11006)
  t1010 = (v10857 - v10850)
  t1011 = (extract<31:0>(v10992) + zext<?>(v11041))
  t1012 = (v11047 - v11031)
  t1013 = (v11056 + 0x348f6)
  t1014 = extract<63:56>(v11261)
  t1015 = extract<55:48>(v11261)
  t1016 = extract<47:40>(v11261)
  t1017 = extract<39:32>(v11261)
  t1018 = extract<31:24>(v11261)
  t1019 = extract<23:16>(v11261)
  t1020 = extract<15:8>(v11261)
  t1021 = extract<63:56>(v10638)
  t1022 = extract<55:48>(v10638)
  t1023 = extract<47:40>(v10638)
  t1024 = extract<39:32>(v10638)
  t1025 = extract<31:24>(v10638)
  t1026 = extract<23:16>(v10638)
  t1027 = extract<15:8>(v10638)
  t1028 = extract<63:56>(v11287)
  t1029 = extract<55:48>(v11287)
  t1030 = extract<47:40>(v11287)
  t1031 = extract<39:32>(v11287)
  t1032 = extract<31:24>(v11287)
  t1033 = extract<23:16>(v11287)
  t1034 = extract<15:8>(v11287)
  t1035 = extract<63:56>(v11300)
  t1036 = extract<55:48>(v11300)
  t1037 = extract<47:40>(v11300)
  t1038 = extract<39:32>(v11300)
  t1039 = extract<31:24>(v11300)
  t1040 = extract<23:16>(v11300)
  t1041 = extract<15:8>(v11300)
  t1042 = extract<63:56>(v11208)
  t1043 = extract<55:48>(v11208)
  t1044 = extract<47:40>(v11208)
  t1045 = extract<39:32>(v11208)
  t1046 = extract<31:24>(v11208)
  t1047 = extract<23:16>(v11208)
  t1048 = extract<15:8>(v11208)
  t1049 = (((v11259 == 0) ? 0x1 : 0x0) & 0xea)
  t1050 = zext<?>(v11362)
  t1051 = extract<63:56>(v11364)
  t1052 = extract<55:48>(v11364)
  t1053 = extract<47:40>(v11364)
  t1054 = extract<39:32>(v11364)
  t1055 = extract<31:24>(v11363)
  t1056 = extract<23:16>(v11363)
  t1057 = extract<15:8>(v11363)
  t1058 = extract<63:56>(v11487)
  t1059 = extract<55:48>(v11487)
  t1060 = extract<47:40>(v11487)
  t1061 = extract<39:32>(v11487)
  t1062 = extract<31:24>(v11487)
  t1063 = extract<23:16>(v11487)
  t1064 = extract<15:8>(v11487)
  t1065 = extract<63:56>(v11676)
  t1066 = extract<55:48>(v11676)
  t1067 = extract<47:40>(v11676)
  t1068 = extract<39:32>(v11676)
  t1069 = extract<31:24>(v11676)
  t1070 = extract<23:16>(v11676)
  t1071 = extract<15:8>(v11676)
  t1072 = extract<63:56>(v11818)
  t1073 = extract<55:48>(v11818)
  t1074 = extract<47:40>(v11818)
  t1075 = extract<39:32>(v11818)
  t1076 = extract<31:24>(v11818)
  t1077 = extract<23:16>(v11818)
  t1078 = extract<15:8>(v11818)
  t1079 = extract<63:56>(v11855)
  t1080 = extract<55:48>(v11855)
  t1081 = extract<47:40>(v11855)
  t1082 = extract<39:32>(v11855)
  t1083 = extract<31:24>(v11855)
  t1084 = extract<23:16>(v11855)
  t1085 = extract<15:8>(v11855)
  t1086 = extract<63:56>(v11953)
  t1087 = extract<55:48>(v11953)
  t1088 = extract<47:40>(v11953)
  t1089 = extract<39:32>(v11953)
  t1090 = extract<31:24>(v11953)
  t1091 = extract<23:16>(v11953)
  t1092 = extract<15:8>(v11953)
  t1093 = extract<63:56>(v11996)
  t1094 = extract<55:48>(v11996)
  t1095 = extract<47:40>(v11996)
  t1096 = extract<39:32>(v11996)
  t1097 = extract<31:24>(v11996)
  t1098 = extract<23:16>(v11996)
  t1099 = extract<15:8>(v11996)
  t1100 = extract<63:56>(v12099)
  t1101 = extract<55:48>(v12099)
  t1102 = extract<47:40>(v12099)
  t1103 = extract<39:32>(v12099)
  t1104 = extract<31:24>(v12099)
  t1105 = extract<23:16>(v12099)
  t1106 = extract<15:8>(v12099)
  t1107 = extract<63:56>(v12205)
  t1108 = extract<55:48>(v12205)
  t1109 = extract<47:40>(v12205)
  t1110 = extract<39:32>(v12205)
  t1111 = extract<31:24>(v12205)
  t1112 = extract<23:16>(v12205)
  t1113 = extract<15:8>(v12205)
  t1114 = extract<63:56>(v12310)
  t1115 = extract<55:48>(v12310)
  t1116 = extract<47:40>(v12310)
  t1117 = extract<39:32>(v12310)
  t1118 = extract<31:24>(v12310)
  t1119 = extract<23:16>(v12310)
  t1120 = extract<15:8>(v12310)
  t1121 = extract<63:56>(v12477)
  t1122 = extract<55:48>(v12477)
  t1123 = extract<47:40>(v12477)
  t1124 = extract<39:32>(v12477)
  t1125 = extract<31:24>(v12477)
  t1126 = extract<23:16>(v12477)
  t1127 = extract<15:8>(v12477)
  t1128 = extract<63:56>(v12532)
  t1129 = extract<55:48>(v12532)
  t1130 = extract<47:40>(v12532)
  t1131 = extract<39:32>(v12532)
  t1132 = extract<31:24>(v12532)
  t1133 = extract<23:16>(v12532)
  t1134 = extract<15:8>(v12532)
  t1135 = extract<63:56>(v12723)
  t1136 = extract<55:48>(v12723)
  t1137 = extract<47:40>(v12723)
  t1138 = extract<39:32>(v12723)
  t1139 = extract<31:24>(v12723)
  t1140 = extract<23:16>(v12723)
  t1141 = extract<15:8>(v12723)
  t1142 = extract<63:56>(v12727)
  t1143 = extract<55:48>(v12727)
  t1144 = extract<47:40>(v12727)
  t1145 = extract<39:32>(v12727)
  t1146 = extract<31:24>(v12727)
  t1147 = extract<23:16>(v12727)
  t1148 = extract<15:8>(v12727)
  t1149 = extract<63:56>(v12747)
  t1150 = extract<55:48>(v12747)
  t1151 = extract<47:40>(v12747)
  t1152 = extract<39:32>(v12747)
  t1153 = extract<31:24>(v12747)
  t1154 = extract<23:16>(v12747)
  t1155 = extract<15:8>(v12747)
  t1156 = extract<63:56>(v12737)
  t1157 = extract<55:48>(v12737)
  t1158 = extract<47:40>(v12737)
  t1159 = extract<39:32>(v12737)
  t1160 = extract<31:24>(v12737)
  t1161 = extract<23:16>(v12737)
  t1162 = extract<15:8>(v12737)
  t1163 = extract<63:56>(v12743)
  t1164 = extract<55:48>(v12743)
  t1165 = extract<47:40>(v12743)
  t1166 = extract<39:32>(v12743)
  t1167 = extract<31:24>(v12743)
  t1168 = extract<23:16>(v12743)
  t1169 = extract<15:8>(v12743)
  t1170 = extract<63:56>(v12701)
  t1171 = extract<55:48>(v12701)
  t1172 = extract<47:40>(v12701)
  t1173 = extract<39:32>(v12701)
  t1174 = extract<31:24>(v12701)
  t1175 = extract<23:16>(v12701)
  t1176 = extract<15:8>(v12701)
  t1177 = extract<63:56>(v12735)
  t1178 = extract<55:48>(v12735)
  t1179 = extract<47:40>(v12735)
  t1180 = extract<39:32>(v12735)
  t1181 = extract<31:24>(v12735)
  t1182 = extract<23:16>(v12735)
  t1183 = extract<15:8>(v12735)
  t1184 = extract<7:0>(v12930)
  t1185 = (0x2 * extract<7:0>(v12930))
  t1186 = (0x3 * extract<7:0>(v12930))
  t1187 = (0x4 * extract<7:0>(v12930))
  t1188 = (0x5 * extract<7:0>(v12930))
  t1189 = (0x6 * extract<7:0>(v12930))
  t1190 = (0x7 * extract<7:0>(v12930))
  t1191 = (0x8 * extract<7:0>(v12930))
  t1192 = (0x9 * extract<7:0>(v12930))
  t1193 = (0xa * extract<7:0>(v12930))
  t1194 = (0xb * extract<7:0>(v12930))
  t1195 = (0xc * extract<7:0>(v12930))
  t1196 = (0xd * extract<7:0>(v12930))
  t1197 = (0xe * extract<7:0>(v12930))
  t1198 = (0xf * extract<7:0>(v12930))
  t1199 = (0x10 * extract<7:0>(v12930))
  t1200 = (0x11 * extract<7:0>(v12930))
  t1201 = (0x12 * extract<7:0>(v12930))
  t1202 = (0x13 * extract<7:0>(v12930))
  t1203 = (0x14 * extract<7:0>(v12930))
  t1204 = (0x15 * extract<7:0>(v12930))
  t1205 = (0x16 * extract<7:0>(v12930))
  t1206 = (0x17 * extract<7:0>(v12930))
  t1207 = (0x18 * extract<7:0>(v12930))
  t1208 = (0x19 * extract<7:0>(v12930))
  t1209 = (0x1a * extract<7:0>(v12930))
  t1210 = (0x1b * extract<7:0>(v12930))
  t1211 = (0x1c * extract<7:0>(v12930))
  t1212 = (0x1d * extract<7:0>(v12930))
  t1213 = (0x1e * extract<7:0>(v12930))
  t1214 = (0x1f * extract<7:0>(v12930))
  t1215 = (0x20 * extract<7:0>(v12930))
  t1216 = (0x21 * extract<7:0>(v12930))
  t1217 = (0x22 * extract<7:0>(v12930))
  t1218 = (0x23 * extract<7:0>(v12930))
  t1219 = (0x24 * extract<7:0>(v12930))
  t1220 = (0x25 * extract<7:0>(v12930))
  t1221 = (0x26 * extract<7:0>(v12930))
  t1222 = (0x27 * extract<7:0>(v12930))
  t1223 = (0x28 * extract<7:0>(v12930))
  t1224 = (0x29 * extract<7:0>(v12930))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e22a93: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181469f32: mov rbp, rsp
    rbp = v2783;

    // 0x181469f3c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181469f48: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x181469f5d: add rcx, rax
    rcx = t1;

    // 0x181469f67: mov rdx, rax
    rdx = v2837;

    // 0x181469f6a: mov r10, rax
    r10 = v2837;

    // 0x181469f6d: sub rdx, rcx
    rdx = t2;

    // 0x181469f7a: add rax, rdx
    rax = t3;

    // 0x181469f90: mov r8, rsi
    r8 = v2878;

    // 0x181469f93: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x181469fb1: mov r9, rsi
    r9 = v2912;

    // 0x181469fce: or rsi, r8
    rsi = v2880;

    // 0x181469fd1: mov r11, r8
    r11 = v2880;

    // 0x181469fdc: mov r14, rsi
    r14 = v2946;

    // 0x181469fdf: add rax, rcx
    rax = v2829;

    // 0x181469fe7: mov rbx, r9
    rbx = v2914;

    // 0x181469ffc: imul rcx, rdx
    rcx = v3013;

    // 0x18146a00c: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18146a015: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18146a021: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18146a030: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18146a03f: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18146a056: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18146a065: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18146a074: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18146a080: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18146a08f: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18146a09e: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x18146a0b4: mov rax, r8
    rax = v3174;

    // 0x18146a0ba: imul rax, rbx
    rax = v3178;

    // 0x18146a0be: mov rcx, rdx
    rcx = v3051;

    // 0x18146a0c1: sub rcx, r10
    rcx = t4;

    // 0x18146a0c4: sub rcx, rax
    rcx = t5;

    // 0x18146a11a: mov rax, r10
    rax = v3270;

    // 0x18146a143: add rdx, rcx
    rdx = v3355;

    // 0x18146a14a: add rsi, r11
    rsi = t6;

    // 0x18146a19b: mov rcx, rbx
    rcx = v3220;

    // 0x18146a1b0: mov rax, rbx
    rax = v3220;

    // 0x18146a1c4: mov rcx, r8
    rcx = v3174;

    // 0x18146a1fe: or rsi, rax
    rsi = v3655;

    // 0x18146a206: mov rax, rbx
    rax = v3220;

    // 0x18146a268: or r11, rax
    r11 = v3839;

    // 0x18146a26b: mov rax, qword ptr [rbp - 0x40]
    rax = v3174;

    // 0x18146a273: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3220;

    // 0x18146a27a: mov r8, r12
    r8 = v3862;

    // 0x18146a2c0: mov rcx, r11
    rcx = v3846;

    // 0x18146a2c3: btr rcx, 0x3f
    rcx = v3997;

    // 0x18146a2c8: or rcx, rax
    rcx = v3990;

    // 0x18146a2d5: mov rdx, rcx
    rdx = v4002;

    // 0x18146a2d8: mov r8, rcx
    r8 = v4002;

    // 0x18146a2db: xor rdx, rax
    rdx = v4009;

    // 0x18146a2e2: mov rcx, rdx
    rcx = v4022;

    // 0x18146a2e9: mov r10, rdx
    r10 = v4022;

    // 0x18146a300: mov rdi, r8
    rdi = v4013;

    // 0x18146a303: xor rdi, rsi
    rdi = v4058;

    // 0x18146a30a: mov rcx, rdi
    rcx = v4069;

    // 0x18146a311: mov rdx, rdi
    rdx = v4069;

    // 0x18146a333: mov rsi, r8
    rsi = v4013;

    // 0x18146a33d: xor rsi, rax
    rsi = v4120;

    // 0x18146a344: mov rcx, rsi
    rcx = v4142;

    // 0x18146a34b: mov rdi, rsi
    rdi = v4142;

    // 0x18146a362: mov rdx, rcx
    rdx = v4173;

    // 0x18146a38c: or rcx, rdx
    rcx = v4180;

    // 0x18146a39c: mov rsi, r8
    rsi = v4013;

    // 0x18146a39f: xor rsi, rdx
    rsi = v4247;

    // 0x18146a3a6: mov rcx, rsi
    rcx = v4258;

    // 0x18146a3ad: mov rdi, rsi
    rdi = v4258;

    // 0x18146a3b4: shr rdi, cl
    rdi = v4273;

    // 0x18146a3dc: mov rax, qword ptr [rbp - 0x78]
    rax = v3446;

    // 0x18146a3e4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3475;

    // 0x18146a3e8: imul rcx, rbx
    rcx = v4351;

    // 0x18146a3ef: mov rdx, rcx
    rdx = v4353;

    // 0x18146a3fa: mov rcx, rax
    rcx = v4367;

    // 0x18146a3fd: mov rax, qword ptr [rbp - 0x10]
    rax = v3426;

    // 0x18146a408: add rax, rcx
    rax = v4383;

    // 0x18146a419: mov rdx, r12
    rdx = v3862;

    // 0x18146a427: mov rcx, r12
    rcx = v3862;

    // 0x18146a442: add rax, rcx
    rax = v4464;

    // 0x18146a44f: mov r15, qword ptr [rbp - 0x30]
    r15 = v2805;

    // 0x18146a453: mov r8, r15
    r8 = v4482;

    // 0x18146a456: xor r8, rdi
    r8 = t7;

    // 0x18146a459: imul r8, rdi
    r8 = t8;

    // 0x18146a45d: mov rcx, r8
    rcx = v4493;

    // 0x18146a460: shr rcx, 0x3c
    rcx = t9;

    // 0x18146a464: mov rdx, r8
    rdx = v4493;

    // 0x18146a467: shr rdx, 0x20
    rdx = t10;

    // 0x18146a46b: shr rdx, cl
    rdx = t11;

    // 0x18146a478: mov r11, r15
    r11 = v4482;

    // 0x18146a47b: xor r11, r9
    r11 = t12;

    // 0x18146a47e: imul r11, r9
    r11 = t13;

    // 0x18146a482: mov rcx, r11
    rcx = v4533;

    // 0x18146a485: shr rcx, 0x3c
    rcx = t14;

    // 0x18146a489: mov rsi, r11
    rsi = v4533;

    // 0x18146a48c: shr rsi, 0x20
    rsi = t15;

    // 0x18146a490: shr rsi, cl
    rsi = t16;

    // 0x18146a493: xor rdx, r8
    rdx = t17;

    // 0x18146a496: imul rdx, rdi
    rdx = t18;

    // 0x18146a49a: xor rsi, r11
    rsi = t19;

    // 0x18146a49d: imul rsi, r9
    rsi = t20;

    // 0x18146a4a1: xor rdx, rsi
    rdx = t21;

    // 0x18146a4ae: add r8, rdx
    r8 = t22;

    // 0x18146a4bb: mov rdi, r15
    rdi = v4482;

    // 0x18146a4be: xor rdi, rdx
    rdi = t23;

    // 0x18146a4c1: imul rdi, rdx
    rdi = t24;

    // 0x18146a4c5: mov rcx, rdi
    rcx = v4612;

    // 0x18146a4c8: shr rcx, 0x3c
    rcx = t25;

    // 0x18146a4cc: mov r9, rdi
    r9 = v4612;

    // 0x18146a4cf: shr r9, 0x20
    r9 = t26;

    // 0x18146a4d3: shr r9, cl
    r9 = t27;

    // 0x18146a4d6: xor r9, rdi
    r9 = t28;

    // 0x18146a4d9: imul r9, rdx
    r9 = t29;

    // 0x18146a4dd: xor r9, rsi
    r9 = t30;

    // 0x18146a4ea: xor rdi, r9
    rdi = t31;

    // 0x18146a4f7: mov r9, r15
    r9 = v4482;

    // 0x18146a4fa: xor r9, rdx
    r9 = t32;

    // 0x18146a4fd: imul r9, rdx
    r9 = t33;

    // 0x18146a501: mov rcx, r9
    rcx = v4679;

    // 0x18146a504: shr rcx, 0x3c
    rcx = t34;

    // 0x18146a508: mov r11, r9
    r11 = v4679;

    // 0x18146a50b: shr r11, 0x20
    r11 = t35;

    // 0x18146a50f: shr r11, cl
    r11 = t36;

    // 0x18146a512: xor r11, r9
    r11 = t37;

    // 0x18146a515: imul r11, rdx
    r11 = t38;

    // 0x18146a519: xor r11, rsi
    r11 = t39;

    // 0x18146a526: xor rcx, r11
    rcx = t40;

    // 0x18146a534: or rcx, rdi
    rcx = t41;

    // 0x18146a537: sete dl
    rdx = t42;

    // 0x18146a544: mov r11, r15
    r11 = v4482;

    // 0x18146a547: xor r11, rdi
    r11 = t43;

    // 0x18146a54a: imul r11, rdi
    r11 = t44;

    // 0x18146a54e: mov rcx, r11
    rcx = v4777;

    // 0x18146a551: shr rcx, 0x3c
    rcx = t45;

    // 0x18146a555: mov r9, r11
    r9 = v4777;

    // 0x18146a558: shr r9, 0x20
    r9 = t46;

    // 0x18146a55c: shr r9, cl
    r9 = t47;

    // 0x18146a55f: xor r9, r11
    r9 = t48;

    // 0x18146a562: imul r9, rdi
    r9 = t49;

    // 0x18146a566: xor r9, rsi
    r9 = t50;

    // 0x18146a578: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3251;

    // 0x18146a57f: mov rax, qword ptr [rbp - 0x90]
    rax = v3409;

    // 0x18146a58a: sete sil
    rsi = t51;

    // 0x18146a58e: and esi, edx
    rsi = t52;

    // 0x18146a590: imul rsi, r8
    rsi = t53;

    // 0x18146a59e: sub r13, rsi
    r13 = t54;

    // 0x18146a5a1: imul r13, qword ptr [rbp - 0x50]
    r13 = v4872;

    // 0x18146a5a6: add r13, rsi
    r13 = t55;

    // 0x18146a5b3: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4013;

    // 0x18146a5ba: xor rsi, rdx
    rsi = v4892;

    // 0x18146a5c1: mov rcx, rsi
    rcx = v4903;

    // 0x18146a5c8: mov rdi, rsi
    rdi = v4903;

    // 0x18146a5e3: mov rcx, rdi
    rcx = v4943;

    // 0x18146a5e6: sub rcx, r13
    rcx = t56;

    // 0x18146a5f3: add rax, rcx
    rax = t57;

    // 0x18146a600: mov r10, qword ptr [rbp - 0x28]
    r10 = v3038;

    // 0x18146a604: mov r8, r10
    r8 = v4983;

    // 0x18146a607: xor r8, rsi
    r8 = t58;

    // 0x18146a60a: imul r8, rsi
    r8 = t59;

    // 0x18146a60e: mov rcx, r8
    rcx = v4994;

    // 0x18146a611: shr rcx, 0x3c
    rcx = t60;

    // 0x18146a615: mov rdx, r8
    rdx = v4994;

    // 0x18146a618: shr rdx, 0x20
    rdx = t61;

    // 0x18146a61c: shr rdx, cl
    rdx = t62;

    // 0x18146a61f: xor rdx, r8
    rdx = t63;

    // 0x18146a62c: mov r9, r10
    r9 = v4983;

    // 0x18146a62f: xor r9, r8
    r9 = t64;

    // 0x18146a632: imul r9, r8
    r9 = t65;

    // 0x18146a636: mov rcx, r9
    rcx = v5041;

    // 0x18146a639: shr rcx, 0x3c
    rcx = t66;

    // 0x18146a63d: mov r11, r9
    r11 = v5041;

    // 0x18146a640: shr r11, 0x20
    r11 = t67;

    // 0x18146a644: shr r11, cl
    r11 = t68;

    // 0x18146a647: imul rdx, rsi
    rdx = t69;

    // 0x18146a64b: xor r11, r9
    r11 = t70;

    // 0x18146a64e: imul r11, r8
    r11 = t71;

    // 0x18146a652: mov r12, qword ptr [rbp - 0x98]
    r12 = v2818;

    // 0x18146a662: mov r14, qword ptr [rbp - 0x20]
    r14 = v2914;

    // 0x18146a66d: imul rax, rbx
    rax = v4973;

    // 0x18146a671: xor r11, rdx
    r11 = t72;

    // 0x18146a680: xor rsi, r11
    rsi = t73;

    // 0x18146a683: setne cl
    rcx = t74;

    // 0x18146a694: mov r9, r10
    r9 = v4983;

    // 0x18146a697: xor r9, r8
    r9 = t75;

    // 0x18146a69a: imul r9, r8
    r9 = t76;

    // 0x18146a69e: mov rcx, r9
    rcx = v5171;

    // 0x18146a6a1: shr rcx, 0x3c
    rcx = t77;

    // 0x18146a6a5: mov r11, r9
    r11 = v5171;

    // 0x18146a6a8: shr r11, 0x20
    r11 = t78;

    // 0x18146a6ac: shr r11, cl
    r11 = t79;

    // 0x18146a6af: xor r11, r9
    r11 = t80;

    // 0x18146a6b2: imul r11, r8
    r11 = t81;

    // 0x18146a6b6: xor r11, rdx
    r11 = t82;

    // 0x18146a6c5: xor r8, r11
    r8 = t83;

    // 0x18146a6c8: setne cl
    rcx = t84;

    // 0x18146a6d9: mov r11, r10
    r11 = v4983;

    // 0x18146a6dc: xor r11, r9
    r11 = t85;

    // 0x18146a6df: imul r11, r9
    r11 = t86;

    // 0x18146a6e3: mov rcx, r11
    rcx = v5258;

    // 0x18146a6e6: shr rcx, 0x3c
    rcx = t87;

    // 0x18146a6ea: mov rbx, r11
    rbx = v5258;

    // 0x18146a6ed: shr rbx, 0x20
    rbx = t88;

    // 0x18146a6f1: shr rbx, cl
    rbx = t89;

    // 0x18146a6fe: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3118;

    // 0x18146a705: mov r15, qword ptr [rbp - 0x18]
    r15 = v3363;

    // 0x18146a70d: xor rbx, r11
    rbx = t90;

    // 0x18146a710: imul rbx, r9
    rbx = t91;

    // 0x18146a714: xor rbx, rdx
    rbx = t92;

    // 0x18146a723: xor rcx, rbx
    rcx = t93;

    // 0x18146a726: setne dil
    rdi = t94;

    // 0x18146a72e: or r8, rsi
    r8 = t95;

    // 0x18146a731: or r8, rcx
    r8 = t96;

    // 0x18146a739: sete cl
    rcx = t97;

    // 0x18146a73c: and ecx, r14d
    rcx = t98;

    // 0x18146a73f: mov r14, rcx
    r14 = v5370;

    // 0x18146a750: mov r8, r10
    r8 = v4983;

    // 0x18146a753: xor r8, rsi
    r8 = t99;

    // 0x18146a756: imul r8, rsi
    r8 = t100;

    // 0x18146a75a: mov rcx, r8
    rcx = v5401;

    // 0x18146a75d: shr rcx, 0x3c
    rcx = t101;

    // 0x18146a761: mov rdi, r8
    rdi = v5401;

    // 0x18146a764: shr rdi, 0x20
    rdi = t102;

    // 0x18146a768: shr rdi, cl
    rdi = t103;

    // 0x18146a76b: xor rdi, r8
    rdi = t104;

    // 0x18146a76e: imul rdi, rsi
    rdi = t105;

    // 0x18146a772: xor rdi, rdx
    rdi = t106;

    // 0x18146a77c: mov rcx, rdi
    rcx = v5441;

    // 0x18146a77f: sub rcx, r13
    rcx = t107;

    // 0x18146a782: sub rcx, rax
    rcx = t108;

    // 0x18146a78f: add r10, rcx
    r10 = t109;

    // 0x18146a79c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3131;

    // 0x18146a7a0: mov r8, rdi
    r8 = v5489;

    // 0x18146a7a3: xor r8, rsi
    r8 = v5487;

    // 0x18146a7aa: mov rcx, r8
    rcx = v5500;

    // 0x18146a7b1: mov rdx, r8
    rdx = v5500;

    // 0x18146a7c5: mov r11, rdi
    r11 = v5489;

    // 0x18146a7c8: xor r11, r9
    r11 = v5529;

    // 0x18146a7cf: mov rcx, r11
    rcx = v5540;

    // 0x18146a7d6: mov rbx, r11
    rbx = v5540;

    // 0x18146a7dd: shr rbx, cl
    rbx = v5555;

    // 0x18146a808: mov r9, rdi
    r9 = v5489;

    // 0x18146a80b: xor r9, rsi
    r9 = v5607;

    // 0x18146a812: mov rcx, r9
    rcx = v5618;

    // 0x18146a819: mov r11, r9
    r11 = v5618;

    // 0x18146a820: shr r11, cl
    r11 = v5633;

    // 0x18146a83a: imul r10, r14
    r10 = t110;

    // 0x18146a841: mov r15, qword ptr [rbp - 8]
    r15 = v2880;

    // 0x18146a848: lea rsi, [rax + r10]
    rsi = t111;

    // 0x18146a84c: mov r12, rax
    r12 = v5120;

    // 0x18146a853: add rsi, r13
    rsi = t112;

    // 0x18146a864: sub r14, rsi
    r14 = t113;

    // 0x18146a883: mov r11, rdi
    r11 = v5489;

    // 0x18146a886: xor r11, r9
    r11 = v5759;

    // 0x18146a88d: mov rcx, r11
    rcx = v5770;

    // 0x18146a894: mov rbx, r11
    rbx = v5770;

    // 0x18146a89b: shr rbx, cl
    rbx = v5785;

    // 0x18146a8a8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3105;

    // 0x18146a8af: mov rax, qword ptr [rbp - 0x10]
    rax = v4391;

    // 0x18146a8d8: mov rax, qword ptr [rbp - 0x60]
    rax = v4735;

    // 0x18146a8fb: xor rdi, rax
    rdi = v5870;

    // 0x18146a902: mov rcx, rdi
    rcx = v5879;

    // 0x18146a909: mov r8, rdi
    r8 = v5879;

    // 0x18146a91d: sub r8, r13
    r8 = t114;

    // 0x18146a920: sub r8, r12
    r8 = t115;

    // 0x18146a923: sub r8, r10
    r8 = t116;

    // 0x18146a926: sub r8, r14
    r8 = v5942;

    // 0x18146a933: mov r11, rsi
    r11 = v5855;

    // 0x18146a936: xor r11, r9
    r11 = v5958;

    // 0x18146a93d: mov rcx, r11
    rcx = v5969;

    // 0x18146a944: mov rax, r11
    rax = v5969;

    // 0x18146a958: add rdx, r8
    rdx = t117;

    // 0x18146a96c: mov r9, rsi
    r9 = v5855;

    // 0x18146a96f: xor r9, r8
    r9 = v6019;

    // 0x18146a976: mov rcx, r9
    rcx = v6030;

    // 0x18146a97d: mov r11, r9
    r11 = v6030;

    // 0x18146a9a8: mov rbx, rsi
    rbx = v5855;

    // 0x18146a9ab: xor rbx, r9
    rbx = v6086;

    // 0x18146a9b2: mov rcx, rbx
    rcx = v6097;

    // 0x18146a9b9: mov r11, rbx
    r11 = v6097;

    // 0x18146a9e2: or rcx, r8
    rcx = v6079;

    // 0x18146a9f3: mov r9, rsi
    r9 = v5855;

    // 0x18146a9f6: xor r9, r8
    r9 = v6177;

    // 0x18146a9fd: mov rcx, r9
    rcx = v6188;

    // 0x18146aa04: mov rbx, r9
    rbx = v6188;

    // 0x18146aa3a: xor rsi, rbx
    rsi = v6261;

    // 0x18146aa41: mov rcx, rsi
    rcx = v6270;

    // 0x18146aa48: mov rdi, rsi
    rdi = v6270;

    // 0x18146aa4f: shr rdi, cl
    rdi = v6285;

    // 0x18146aa67: mov rax, rdi
    rax = v6319;

    // 0x18146aa6a: sub rax, r13
    rax = t118;

    // 0x18146aa6d: sub rax, qword ptr [rbp - 0x58]
    rax = t119;

    // 0x18146aa71: sub rax, r10
    rax = t120;

    // 0x18146aa74: sub rax, r14
    rax = v6355;

    // 0x18146aa77: sub rax, rdx
    rax = v6363;

    // 0x18146aa84: add rcx, rax
    rcx = t121;

    // 0x18146aa87: mov rax, qword ptr [rbp - 0x18]
    rax = v5704;

    // 0x18146aa8b: add rax, qword ptr [rbp - 0xe0]
    rax = t122;

    // 0x18146aa92: add rax, r14
    rax = v6391;

    // 0x18146aa95: add rax, rdx
    rax = v6399;

    // 0x18146aaa6: add rax, rdx
    rax = t123;

    // 0x18146aaa9: add rax, rcx
    rax = v6421;

    // 0x18146aace: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3118;

    // 0x18146aad5: xor rax, r9
    rax = t124;

    // 0x18146aad8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3051;

    // 0x18146aadf: sub rcx, rax
    rcx = t125;

    // 0x18146aae2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5733;

    // 0x18146aae6: mov rsi, rdx
    rsi = v6486;

    // 0x18146aae9: mov r10, rdx
    r10 = v6486;

    // 0x18146aaec: or rsi, qword ptr [rbp - 0xd8]
    rsi = v2933;

    // 0x18146aafe: or rsi, r15
    rsi = v5863;

    // 0x18146ab05: or rdi, qword ptr [rbp - 0x20]
    rdi = v5370;

    // 0x18146ab09: or rdi, rsi
    rdi = v6537;

    // 0x18146ab0c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5102;

    // 0x18146ab10: or rdi, rsi
    rdi = t126;

    // 0x18146ab13: imul rcx, rdi
    rcx = t127;

    // 0x18146ab17: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3220;

    // 0x18146ab1e: sub rdx, rax
    rdx = t128;

    // 0x18146ab21: sub rdx, rcx
    rdx = t129;

    // 0x18146ab24: add rcx, rax
    rcx = t130;

    // 0x18146ab2b: add rdx, rcx
    rdx = v6582;

    // 0x18146ab32: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3090;

    // 0x18146ab3d: mov r14, qword ptr [rbp - 0x118]
    r14 = v3157;

    // 0x18146ab44: sub rax, r14
    rax = t131;

    // 0x18146ab51: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4013;

    // 0x18146ab58: mov rbx, r8
    rbx = v6644;

    // 0x18146ab5b: xor rbx, r11
    rbx = v6642;

    // 0x18146ab62: mov rcx, rbx
    rcx = v6655;

    // 0x18146ab69: mov rdx, rbx
    rdx = v6655;

    // 0x18146ab73: mov r15, qword ptr [rbp - 0x50]
    r15 = v2982;

    // 0x18146ab77: imul rax, r15
    rax = v6634;

    // 0x18146ab7b: add rax, r14
    rax = t132;

    // 0x18146ab8f: xor r8, r11
    r8 = v6709;

    // 0x18146ab96: mov rcx, r8
    rcx = v6718;

    // 0x18146ab9d: mov rbx, r8
    rbx = v6718;

    // 0x18146abd0: sub rdx, rax
    rdx = t133;

    // 0x18146abdd: add r11, rdx
    r11 = t134;

    // 0x18146abe0: imul r11, rsi
    r11 = v6801;

    // 0x18146abe4: mov r14, qword ptr [rbp - 0x120]
    r14 = v3064;

    // 0x18146abeb: sub r14, rax
    r14 = t135;

    // 0x18146abee: add rax, r11
    rax = t136;

    // 0x18146abf1: sub r14, r11
    r14 = t137;

    // 0x18146abf4: mov rbx, r9
    rbx = v6467;

    // 0x18146abf7: mov r11, qword ptr [rbp - 0x40]
    r11 = v3174;

    // 0x18146abfb: sub r11, r9
    r11 = t138;

    // 0x18146abfe: mov rdx, rsi
    rdx = v6551;

    // 0x18146ac01: mov r9, rsi
    r9 = v6551;

    // 0x18146ac04: mov rcx, r15
    rcx = v6684;

    // 0x18146ac0a: imul rdx, r11
    rdx = v6843;

    // 0x18146ac18: imul r11, rbx
    r11 = t139;

    // 0x18146ac1c: mov rsi, rbx
    rsi = v6839;

    // 0x18146ac1f: sub r11, rdx
    r11 = t140;

    // 0x18146ac22: mov r8, qword ptr [rbp - 0x20]
    r8 = v5370;

    // 0x18146ac26: imul r11, r8
    r11 = t141;

    // 0x18146ac2a: add r11, rdx
    r11 = t142;

    // 0x18146ac2d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5863;

    // 0x18146ac31: or rdx, r10
    rdx = v6490;

    // 0x18146ac34: or rdx, r12
    rdx = v6301;

    // 0x18146ac37: add rbx, r11
    rbx = t143;

    // 0x18146ac3a: mov r10, rsi
    r10 = v6874;

    // 0x18146ac3d: neg r11
    r11 = t144;

    // 0x18146ac44: mov rsi, rdx
    rsi = v6907;

    // 0x18146ac47: or rsi, r8
    rsi = v6884;

    // 0x18146ac4a: mov r15, r14
    r15 = v6831;

    // 0x18146ac4d: imul r15, rsi
    r15 = t145;

    // 0x18146ac55: add r15, rax
    r15 = t146;

    // 0x18146ac58: or rdi, r12
    rdi = v6553;

    // 0x18146ac5b: mov r8, r12
    r8 = v6301;

    // 0x18146ac65: mov r14, qword ptr [rbp - 0xb8]
    r14 = t147;

    // 0x18146ac6c: imul r14, rdi
    r14 = t148;

    // 0x18146ac70: mov rax, qword ptr [rbp - 0xc8]
    rax = v3251;

    // 0x18146ac77: add r14, rax
    r14 = t149;

    // 0x18146ac7a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3077;

    // 0x18146ac81: sub rax, rdx
    rax = t150;

    // 0x18146ac84: imul rax, rcx
    rax = v7008;

    // 0x18146ac88: add rdx, rax
    rdx = t151;

    // 0x18146ac8b: mov rcx, rax
    rcx = v7016;

    // 0x18146ac9c: sub r12, rdx
    r12 = t152;

    // 0x18146aca9: add rax, r12
    rax = t153;

    // 0x18146acac: imul rax, r9
    rax = v7046;

    // 0x18146acb0: add rdx, rax
    rdx = t154;

    // 0x18146acb3: add rax, rcx
    rax = t155;

    // 0x18146acb6: neg rax
    rax = t156;

    // 0x18146acb9: imul rax, rsi
    rax = t157;

    // 0x18146acbd: add rax, rdx
    rax = t158;

    // 0x18146acd1: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3092;

    // 0x18146ace8: imul r13, rdi
    r13 = t159;

    // 0x18146acf9: add rdi, r13
    rdi = t160;

    // 0x18146acfc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5234;

    // 0x18146ad00: or rcx, qword ptr [rbp - 0x80]
    rcx = t161;

    // 0x18146ad04: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5338;

    // 0x18146ad08: or rdx, rcx
    rdx = t162;

    // 0x18146ad0b: or rdx, qword ptr [rbp - 0x68]
    rdx = v7156;

    // 0x18146ad0f: or rdx, r8
    rdx = v7163;

    // 0x18146ad1c: imul rsi, rdx
    rsi = t163;

    // 0x18146ad2a: add r12, rsi
    r12 = t164;

    // 0x18146ad2d: imul r12, qword ptr [rbp - 0xd0]
    r12 = t165;

    // 0x18146ad35: add r11, rbx
    r11 = v6914;

    // 0x18146ad38: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4314;

    // 0x18146ad3f: or rcx, qword ptr [rbp - 0x108]
    rcx = v4173;

    // 0x18146ad46: mov r13, qword ptr [rbp - 0x48]
    r13 = v3131;

    // 0x18146ad4a: sub r13, r10
    r13 = t166;

    // 0x18146ad51: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2933;

    // 0x18146ad58: mov rbx, qword ptr [rbp - 8]
    rbx = v6499;

    // 0x18146ad5e: or rcx, qword ptr [rbp - 0x110]
    rcx = v4213;

    // 0x18146ad65: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x18146ad6c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6429;

    // 0x18146ad73: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6594;

    // 0x18146ada5: setne al
    rax = t167;

    // 0x18146ada8: or al, dl
    rax = t167;

    // 0x18146adaa: and al, bl
    rax = t167;

    // 0x18146adb6: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2882;

    // 0x18146adc0: add r11, qword ptr [rbp - 0x88]
    r11 = t168;

    // 0x18146adc7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5370;

    // 0x18146adcb: imul r11, rcx
    r11 = t169;

    // 0x18146aded: sub rbx, r11
    rbx = t170;

    // 0x18146adfa: add r10, rbx
    r10 = t171;

    // 0x18146adfd: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5733;

    // 0x18146ae05: add r10, r11
    r10 = v7385;

    // 0x18146ae10: or r14d, ecx
    r14 = t98;

    // 0x18146ae23: imul rax, qword ptr [rbp - 0x50]
    rax = v7471;

    // 0x18146ae35: imul rdx, r9
    rdx = v7485;

    // 0x18146ae49: imul r8, rcx
    r8 = t172;

    // 0x18146ae4d: imul r14, r13
    r14 = t173;

    // 0x18146ae51: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3051;

    // 0x18146ae58: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3118;

    // 0x18146ae5f: sub rcx, r15
    rcx = t174;

    // 0x18146ae62: sub rcx, r14
    rcx = t175;

    // 0x18146ae69: mov rdi, rcx
    rdi = v7543;

    // 0x18146ae6c: sub rax, r8
    rax = t176;

    // 0x18146ae79: add r11, rax
    r11 = t177;

    // 0x18146ae80: sub rax, r11
    rax = v7549;

    // 0x18146ae8d: add rbx, rax
    rbx = t178;

    // 0x18146ae90: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5863;

    // 0x18146ae98: sub rax, rbx
    rax = v7571;

    // 0x18146aea5: add r12, rax
    r12 = t179;

    // 0x18146aea8: add r12, 0xca6a
    r12 = t180;

    // 0x18146aeb9: sub r13, r10
    r13 = t181;

    // 0x18146aebc: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6301;

    // 0x18146aecf: or r9, rcx
    r9 = v7589;

    // 0x18146aed2: lea rcx, [r14 + r15]
    rcx = t182;

    // 0x18146aed6: mov rax, qword ptr [rbp - 0x48]
    rax = v7216;

    // 0x18146aeda: sub rax, r14
    rax = t183;

    // 0x18146aedd: add rcx, rdi
    rcx = v7652;

    // 0x18146aee0: sub rax, rdi
    rax = v7656;

    // 0x18146aee7: add rax, rcx
    rax = v7664;

    // 0x18146aeea: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2673;

    // 0x18146aef8: mov r14, qword ptr [rbp - 0x138]
    r14 = v3144;

    // 0x18146aeff: mov rax, qword ptr [rbp - 0xa0]
    rax = v3220;

    // 0x18146af06: sub rax, r14
    rax = t184;

    // 0x18146af09: imul rax, qword ptr [rbp - 0x50]
    rax = v7709;

    // 0x18146af1d: add r14, rax
    r14 = t185;

    // 0x18146af20: sub rcx, r14
    rcx = t186;

    // 0x18146af2d: add r9, rcx
    r9 = t187;

    // 0x18146af30: imul r9, qword ptr [rbp - 0x30]
    r9 = v7745;

    // 0x18146af35: add r14, r9
    r14 = t188;

    // 0x18146af38: add r9, rax
    r9 = t189;

    // 0x18146af3b: neg r9
    r9 = t190;

    // 0x18146af3e: imul r9, qword ptr [rbp - 0x40]
    r9 = t191;

    // 0x18146af43: add r9, r14
    r9 = t192;

    // 0x18146af57: add rcx, r10
    rcx = t193;

    // 0x18146af5a: add rcx, r13
    rcx = v7806;

    // 0x18146af6e: add rcx, rsi
    rcx = v7833;

    // 0x18146af89: mov rcx, qword ptr [rbp - 8]
    rcx = v7401;

    // 0x18146afa2: add rdx, r8
    rdx = t194;

    // 0x18146afa5: add rdx, r11
    rdx = v7896;

    // 0x18146afa8: add rdx, rbx
    rdx = v7904;

    // 0x18146afab: add rdx, r12
    rdx = v7912;

    // 0x18146afb8: add rcx, rdx
    rcx = t195;

    // 0x18146afbb: add rcx, qword ptr [rbp - 0x18]
    rcx = t196;

    // 0x18146afbf: mov r12, rdi
    r12 = v7692;

    // 0x18146afc9: pop rbp
    rbp = v2057;

    // 0x181732a16: mov rbp, rsp
    rbp = v7961;

    // 0x181732a20: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181732a28: mov r9, qword ptr [r12 + 0x120]
    r9 = v7193;

    // 0x181732a30: mov rdx, qword ptr [r12 + 0x138]
    rdx = v7197;

    // 0x181732a3f: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v7869;

    // 0x181732a82: mov rcx, rdx
    rcx = v7987;

    // 0x181732a85: and rcx, r8
    rcx = t197;

    // 0x181732a88: lea rdi, [rdx + 8]
    rdi = t198;

    // 0x181732a8c: and rdi, r8
    rdi = t199;

    // 0x181732a8f: shr rdx, 0x25
    rdx = t200;

    // 0x181732a96: adc edx, 0
    rdx = t201;

    // 0x181732a99: shl rdx, 0x25
    rdx = t202;

    // 0x181732aa1: sub rdi, rcx
    rdi = t203;

    // 0x181732aa4: add rdi, rdx
    rdi = t204;

    // 0x181732aa7: imul rdi, rsi
    rdi = v8123;

    // 0x181732ad3: sub rax, rsi
    rax = t205;

    // 0x181732ad6: add rax, rcx
    rax = t206;

    // 0x181732ae3: mov rdx, r9
    rdx = v7985;

    // 0x181732ae6: mov r11, r9
    r11 = v7985;

    // 0x181732ae9: xor r11, r10
    r11 = t207;

    // 0x181732aec: imul r11, r10
    r11 = t208;

    // 0x181732af0: mov rcx, r11
    rcx = v8194;

    // 0x181732af3: shr rcx, 0x3c
    rcx = t209;

    // 0x181732af7: mov r15, r11
    r15 = v8194;

    // 0x181732afa: shr r15, 0x20
    r15 = t210;

    // 0x181732afe: shr r15, cl
    r15 = t211;

    // 0x181732b0b: add r9, rax
    r9 = t212;

    // 0x181732b0e: xor r15, r11
    r15 = t213;

    // 0x181732b11: imul r15, r10
    r15 = t214;

    // 0x181732b1f: mov r10, rdx
    r10 = v8183;

    // 0x181732b22: xor r10, rax
    r10 = t215;

    // 0x181732b25: imul r10, rax
    r10 = t216;

    // 0x181732b29: mov rcx, r10
    rcx = v8255;

    // 0x181732b2c: shr rcx, 0x3c
    rcx = t217;

    // 0x181732b30: mov r11, r10
    r11 = v8255;

    // 0x181732b33: shr r11, 0x20
    r11 = t218;

    // 0x181732b37: shr r11, cl
    r11 = t219;

    // 0x181732b3a: xor r11, r10
    r11 = t220;

    // 0x181732b3d: imul r11, rax
    r11 = t221;

    // 0x181732b41: xor r11, r15
    r11 = t222;

    // 0x181732b4e: xor rax, r11
    rax = t223;

    // 0x181732b5b: mov r11, rdx
    r11 = v8183;

    // 0x181732b5e: mov r13, rdx
    r13 = v8183;

    // 0x181732b65: xor r11, r10
    r11 = t224;

    // 0x181732b68: imul r11, r10
    r11 = t225;

    // 0x181732b6c: mov rcx, r11
    rcx = v8335;

    // 0x181732b6f: shr rcx, 0x3c
    rcx = t226;

    // 0x181732b73: mov rbx, r11
    rbx = v8335;

    // 0x181732b76: shr rbx, 0x20
    rbx = t227;

    // 0x181732b7a: shr rbx, cl
    rbx = t228;

    // 0x181732b7d: xor rbx, r11
    rbx = t229;

    // 0x181732b80: imul rbx, r10
    rbx = t230;

    // 0x181732b84: xor rbx, r15
    rbx = t231;

    // 0x181732b91: xor rcx, rbx
    rcx = t232;

    // 0x181732b94: mov r10, rsi
    r10 = v8154;

    // 0x181732b9e: mov r11, r10
    r11 = v8395;

    // 0x181732ba1: sub r11, rdi
    r11 = t233;

    // 0x181732ba6: or rcx, rax
    rcx = t234;

    // 0x181732ba9: sete bl
    rbx = t235;

    // 0x181732bb6: mov rax, r13
    rax = v8315;

    // 0x181732bb9: xor rax, rdx
    rax = t236;

    // 0x181732bbc: imul rax, rdx
    rax = t237;

    // 0x181732bc0: mov rcx, rax
    rcx = v8440;

    // 0x181732bc3: shr rcx, 0x3c
    rcx = t238;

    // 0x181732bc7: mov r13, rax
    r13 = v8440;

    // 0x181732bca: shr r13, 0x20
    r13 = t239;

    // 0x181732bce: shr r13, cl
    r13 = t240;

    // 0x181732bd1: xor r13, rax
    r13 = t241;

    // 0x181732bd4: imul r13, rdx
    r13 = t242;

    // 0x181732bd8: xor r13, r15
    r13 = t243;

    // 0x181732bed: sete al
    rax = t244;

    // 0x181732bf0: and eax, ebx
    rax = t245;

    // 0x181732bf2: imul r9, rax
    r9 = t246;

    // 0x181732bf6: mov rbx, rax
    rbx = v8502;

    // 0x181732bfd: add r9, r11
    r9 = t247;

    // 0x181732c08: add r9, rdi
    r9 = v8131;

    // 0x181732c1f: lea rdx, [r9 + rbp]
    rdx = t248;

    // 0x181732c23: add rdx, -0x58
    rdx = t249;

    // 0x181732c27: neg r9
    r9 = t250;

    // 0x181732c39: mov rcx, qword ptr [r12]
    rcx = v7255;

    // 0x181732c44: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181732c4d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181732c56: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181732c62: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7268;

    // 0x181732c6b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6998;

    // 0x181732c89: mov r11, qword ptr [r12 + 0xa0]
    r11 = v6962;

    // 0x181732c98: mov rax, qword ptr [r12 + 0xb8]
    rax = v7086;

    // 0x181732ca7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181732caf: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v7137;

    // 0x181732cbe: mov rdi, qword ptr [r12 + 0x170]
    rdi = v7684;

    // 0x181732ccd: mov rdi, qword ptr [r12 + 0x178]
    rdi = v7785;

    // 0x181732cdc: mov rdi, qword ptr [r12 + 0x198]
    rdi = v7814;

    // 0x181732ceb: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v7835;

    // 0x181732d0e: mov rdx, rcx
    rdx = v8737;

    // 0x181732d55: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8049;

    // 0x181732d59: imul rdi, rsi
    rdi = v8861;

    // 0x181732d60: imul rax, rbx
    rax = t251;

    // 0x181732d64: add rax, r10
    rax = t252;

    // 0x181732d6b: add rax, rdi
    rax = v8906;

    // 0x181732d7f: imul rcx, r11
    rcx = t253;

    // 0x181732d8d: mov r8, rcx
    r8 = v8962;

    // 0x181732d90: mov rdx, rcx
    rdx = v8962;

    // 0x181732d93: xor r8, rdi
    r8 = t254;

    // 0x181732d96: imul r8, rdi
    r8 = t255;

    // 0x181732d9a: mov rcx, r8
    rcx = v8979;

    // 0x181732d9d: shr rcx, 0x3c
    rcx = t256;

    // 0x181732da1: mov r9, r8
    r9 = v8979;

    // 0x181732da4: shr r9, 0x20
    r9 = t257;

    // 0x181732da8: shr r9, cl
    r9 = t258;

    // 0x181732db5: mov r11, rdx
    r11 = v8970;

    // 0x181732db8: mov r12, rdx
    r12 = v8970;

    // 0x181732dbb: xor r11, r10
    r11 = t259;

    // 0x181732dbe: imul r11, r10
    r11 = t260;

    // 0x181732dc2: mov rcx, r11
    rcx = v9021;

    // 0x181732dc5: shr rcx, 0x3c
    rcx = t261;

    // 0x181732dc9: mov rdx, r11
    rdx = v9021;

    // 0x181732dcc: shr rdx, 0x20
    rdx = t262;

    // 0x181732dd0: shr rdx, cl
    rdx = t263;

    // 0x181732dd3: xor r9, r8
    r9 = t264;

    // 0x181732dd6: imul r9, rdi
    r9 = t265;

    // 0x181732dda: xor rdx, r11
    rdx = t266;

    // 0x181732ddd: imul rdx, r10
    rdx = t267;

    // 0x181732deb: mov r10, r12
    r10 = v9012;

    // 0x181732dee: xor r10, rdi
    r10 = t268;

    // 0x181732df1: imul r10, rdi
    r10 = t269;

    // 0x181732df5: mov rcx, r10
    rcx = v9083;

    // 0x181732df8: shr rcx, 0x3c
    rcx = t270;

    // 0x181732dfc: mov r8, r10
    r8 = v9083;

    // 0x181732dff: shr r8, 0x20
    r8 = t271;

    // 0x181732e03: shr r8, cl
    r8 = t272;

    // 0x181732e06: xor r8, r10
    r8 = t273;

    // 0x181732e09: imul r8, rdi
    r8 = t274;

    // 0x181732e0d: xor r8, rdx
    r8 = t275;

    // 0x181732e1a: mov r11, r12
    r11 = v9012;

    // 0x181732e24: xor r11, r10
    r11 = t276;

    // 0x181732e27: imul r11, r10
    r11 = t277;

    // 0x181732e2b: mov rcx, r11
    rcx = v9152;

    // 0x181732e2e: shr rcx, 0x3c
    rcx = t278;

    // 0x181732e32: mov rdi, r11
    rdi = v9152;

    // 0x181732e35: shr rdi, 0x20
    rdi = t279;

    // 0x181732e39: shr rdi, cl
    rdi = t280;

    // 0x181732e46: xor rcx, r8
    rcx = t281;

    // 0x181732e49: mov rbx, rcx
    rbx = v9183;

    // 0x181732e53: xor rdi, r11
    rdi = t282;

    // 0x181732e56: imul rdi, r10
    rdi = t283;

    // 0x181732e5a: xor rdi, rdx
    rdi = t284;

    // 0x181732e67: mov r10, r12
    r10 = v9012;

    // 0x181732e6a: xor r10, r8
    r10 = t285;

    // 0x181732e6d: imul r10, r8
    r10 = t286;

    // 0x181732e71: mov rcx, r10
    rcx = v9232;

    // 0x181732e74: shr rcx, 0x3c
    rcx = t287;

    // 0x181732e78: mov r11, r10
    r11 = v9232;

    // 0x181732e7b: shr r11, 0x20
    r11 = t288;

    // 0x181732e7f: shr r11, cl
    r11 = t289;

    // 0x181732e8c: xor rax, rdi
    rax = t290;

    // 0x181732e96: xor r11, r10
    r11 = t291;

    // 0x181732e99: imul r11, r8
    r11 = t292;

    // 0x181732e9d: xor r9, rdx
    r9 = t293;

    // 0x181732ea7: xor r11, rdx
    r11 = t294;

    // 0x181732eb4: xor rcx, r11
    rcx = t295;

    // 0x181732eb7: mov r8, rcx
    r8 = v9319;

    // 0x181732ec1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8934;

    // 0x181732edf: mov r10, qword ptr [rbp - 0x18]
    r10 = v8804;

    // 0x181732ef9: mov rdx, r10
    rdx = v9394;

    // 0x181732f2c: add r10, rdi
    r10 = v9452;

    // 0x181732f44: imul r10, rcx
    r10 = v9454;

    // 0x181732f5c: add r12, r9
    r12 = t296;

    // 0x181732f5f: or rax, rbx
    rax = t297;

    // 0x181732f64: or rax, r8
    rax = t298;

    // 0x181732f67: sete dl
    rdx = t299;

    // 0x181732f6a: mov r9, rdx
    r9 = v9557;

    // 0x181732f77: mov r10, qword ptr [rbp - 0x90]
    r10 = v8817;

    // 0x181732f7e: mov r11, r10
    r11 = v9563;

    // 0x181732f81: xor r11, r8
    r11 = v9561;

    // 0x181732f88: mov rcx, r11
    rcx = v9574;

    // 0x181732f8f: mov rdx, r11
    rdx = v9574;

    // 0x181732f99: and r9d, esi
    r9 = t300;

    // 0x181732fb4: mov r11, r10
    r11 = v9563;

    // 0x181732fb7: xor r11, r8
    r11 = v9633;

    // 0x181732fbe: mov rcx, r11
    rcx = v9644;

    // 0x181732fc5: mov rsi, r11
    rsi = v9644;

    // 0x181732fe3: mov r11, r10
    r11 = v9563;

    // 0x181732fe6: xor r11, r8
    r11 = v9691;

    // 0x181732fed: mov rcx, r11
    rcx = v9702;

    // 0x181732ff4: mov r13, r11
    r13 = v9702;

    // 0x18173302f: mov r8, r10
    r8 = v9563;

    // 0x181733032: xor r8, rdx
    r8 = v9774;

    // 0x181733039: mov rcx, r8
    rcx = v9785;

    // 0x181733040: mov r13, r8
    r13 = v9785;

    // 0x181733061: imul r12, r9
    r12 = t301;

    // 0x181733065: mov rax, qword ptr [rbp - 0x38]
    rax = v8152;

    // 0x18173306b: mov r10, r14
    r10 = v8000;

    // 0x181733078: mov rdx, rdi
    rdx = v9510;

    // 0x18173307b: sub rdx, r12
    rdx = t302;

    // 0x181733088: add rbx, rdx
    rbx = t303;

    // 0x1817330ab: mov r11, qword ptr [rbp - 0x48]
    r11 = v8183;

    // 0x1817330af: xor r11, rsi
    r11 = t304;

    // 0x1817330b2: imul r11, rsi
    r11 = t305;

    // 0x1817330b6: mov rcx, r11
    rcx = v9933;

    // 0x1817330b9: shr rcx, 0x3c
    rcx = t306;

    // 0x1817330bd: mov r13, r11
    r13 = v9933;

    // 0x1817330c0: shr r13, 0x20
    r13 = t307;

    // 0x1817330c4: shr r13, cl
    r13 = t308;

    // 0x1817330c7: or r8d, dword ptr [rbp - 0x40]
    r8 = t245;

    // 0x1817330d2: xor r13, r11
    r13 = t309;

    // 0x1817330d5: imul r13, rsi
    r13 = t310;

    // 0x1817330d9: xor r13, r15
    r13 = t311;

    // 0x1817330e3: lea rax, [rdi + r13]
    rax = t312;

    // 0x1817330e7: sub rax, r12
    rax = t313;

    // 0x1817330ea: sub rax, rbx
    rax = v10018;

    // 0x1817330f7: add r11, rax
    r11 = t314;

    // 0x181733106: sub rdx, rax
    rdx = v9871;

    // 0x181733113: add r15, rdx
    r15 = t315;

    // 0x181733120: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8724;

    // 0x181733127: mov rax, r9
    rax = v10081;

    // 0x18173312a: xor rax, r14
    rax = t316;

    // 0x18173312d: imul rax, r14
    rax = t317;

    // 0x181733131: mov rcx, rax
    rcx = v10092;

    // 0x181733134: shr rcx, 0x3c
    rcx = t318;

    // 0x181733138: mov rdx, rax
    rdx = v10092;

    // 0x18173313b: shr rdx, 0x20
    rdx = t319;

    // 0x18173313f: shr rdx, cl
    rdx = t320;

    // 0x181733142: xor rdx, rax
    rdx = t321;

    // 0x18173314f: mov rax, r9
    rax = v10081;

    // 0x181733152: xor rax, r13
    rax = t322;

    // 0x181733155: imul rax, r13
    rax = t323;

    // 0x181733159: mov rcx, rax
    rcx = v10139;

    // 0x18173315c: shr rcx, 0x3c
    rcx = t324;

    // 0x181733160: mov rsi, rax
    rsi = v10139;

    // 0x181733163: shr rsi, 0x20
    rsi = t325;

    // 0x181733167: shr rsi, cl
    rsi = t326;

    // 0x18173316a: imul rdx, r14
    rdx = t327;

    // 0x18173316e: xor rsi, rax
    rsi = t328;

    // 0x181733171: imul rsi, r13
    rsi = t329;

    // 0x181733175: xor rdx, rsi
    rdx = t330;

    // 0x181733182: mov r14, r9
    r14 = v10081;

    // 0x181733185: xor r14, rax
    r14 = t331;

    // 0x181733188: imul r14, rax
    r14 = t332;

    // 0x18173318c: mov rcx, r14
    rcx = v10201;

    // 0x18173318f: shr rcx, 0x3c
    rcx = t333;

    // 0x181733193: mov r13, r14
    r13 = v10201;

    // 0x181733196: shr r13, 0x20
    r13 = t334;

    // 0x18173319a: shr r13, cl
    r13 = t335;

    // 0x1817331a7: xor rcx, rdx
    rcx = t336;

    // 0x1817331aa: xor r13, r14
    r13 = t337;

    // 0x1817331ad: imul r13, rax
    r13 = t338;

    // 0x1817331b1: xor r13, rsi
    r13 = t339;

    // 0x1817331be: xor rdx, r13
    rdx = t340;

    // 0x1817331c1: or rdx, rcx
    rdx = t341;

    // 0x1817331ce: mov r14, r9
    r14 = v10081;

    // 0x1817331d1: xor r14, rax
    r14 = t342;

    // 0x1817331d4: imul r14, rax
    r14 = t343;

    // 0x1817331d8: mov rcx, r14
    rcx = v10284;

    // 0x1817331db: shr rcx, 0x3c
    rcx = t344;

    // 0x1817331df: mov r13, r14
    r13 = v10284;

    // 0x1817331e2: shr r13, 0x20
    r13 = t345;

    // 0x1817331e6: shr r13, cl
    r13 = t346;

    // 0x1817331e9: xor r13, r14
    r13 = t347;

    // 0x1817331ec: imul r13, rax
    r13 = t348;

    // 0x1817331f0: xor r13, rsi
    r13 = t349;

    // 0x1817331fd: xor rax, r13
    rax = t350;

    // 0x181733200: mov r8, qword ptr [rbp - 0x78]
    r8 = v8574;

    // 0x181733211: mov r13, rcx
    r13 = v10351;

    // 0x18173321b: or rax, rdx
    rax = t351;

    // 0x18173321e: sete r14b
    r14 = t352;

    // 0x18173322c: mov rdx, r9
    rdx = v10081;

    // 0x18173322f: xor rdx, r10
    rdx = t353;

    // 0x181733232: imul rdx, r10
    rdx = t354;

    // 0x181733236: mov rcx, rdx
    rcx = v10397;

    // 0x181733239: shr rcx, 0x3c
    rcx = t355;

    // 0x18173323d: mov rax, rdx
    rax = v10397;

    // 0x181733240: shr rax, 0x20
    rax = t356;

    // 0x181733244: shr rax, cl
    rax = t357;

    // 0x181733247: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9343;

    // 0x18173324e: mov r9, qword ptr [rbp - 0x10]
    r9 = v9370;

    // 0x181733252: mov r9, qword ptr [r9 + rcx]
    r9 = v5289;

    // 0x181733259: xor rax, rdx
    rax = t358;

    // 0x18173325c: imul rax, r10
    rax = t359;

    // 0x181733260: xor rax, rsi
    rax = t360;

    // 0x18173326a: add rdi, rax
    rdi = t361;

    // 0x18173326d: sub rdi, r12
    rdi = t362;

    // 0x181733270: sub rdi, rbx
    rdi = v10476;

    // 0x181733273: sub rdi, r11
    rdi = v10484;

    // 0x181733276: sub rdi, r15
    rdi = v10492;

    // 0x181733283: add rax, rdi
    rax = t363;

    // 0x181733286: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9416;

    // 0x18173328a: add rcx, qword ptr [rbp - 0xf0]
    rcx = v8620;

    // 0x181733291: add rcx, qword ptr [rbp - 0x68]
    rcx = t364;

    // 0x181733295: add rcx, r12
    rcx = t365;

    // 0x181733298: add rcx, qword ptr [rbp - 0x60]
    rcx = v10536;

    // 0x18173329c: add rcx, r15
    rcx = v10544;

    // 0x1817332ad: add rcx, rdx
    rcx = t366;

    // 0x1817332b0: add rcx, rax
    rcx = v10566;

    // 0x1817332b7: mov rax, r14
    rax = v10432;

    // 0x1817332be: or rax, r13
    rax = v10357;

    // 0x1817332cb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8633;

    // 0x1817332cf: imul r10, rcx
    r10 = t367;

    // 0x1817332d7: mov rsi, rax
    rsi = v10606;

    // 0x1817332de: add r10, rcx
    r10 = v10615;

    // 0x1817332f2: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8646;

    // 0x1817332f6: sub rdx, rax
    rdx = t368;

    // 0x181733303: add rcx, rdx
    rcx = t369;

    // 0x181733306: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9604;

    // 0x18173330d: or rdi, qword ptr [rbp - 0x30]
    rdi = v10675;

    // 0x181733311: mov r8, qword ptr [rbp - 0x18]
    r8 = v9394;

    // 0x181733315: mov rdx, r8
    rdx = v10684;

    // 0x181733318: or rdx, qword ptr [rbp - 0xa8]
    rdx = v9477;

    // 0x18173331f: or rdx, rdi
    rdx = t370;

    // 0x181733326: or rdx, rsi
    rdx = v10695;

    // 0x181733329: mov r11, qword ptr [rbp - 0x38]
    r11 = v9969;

    // 0x18173332d: or rdx, r11
    rdx = v10713;

    // 0x181733330: imul rdx, rcx
    rdx = t371;

    // 0x181733341: add rcx, rdx
    rcx = t372;

    // 0x181733348: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8685;

    // 0x18173334f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8791;

    // 0x181733353: sub rbx, rcx
    rbx = t373;

    // 0x18173335a: mov rsi, r8
    rsi = v10684;

    // 0x18173335d: lea rax, [rbx + rcx]
    rax = v10764;

    // 0x18173337b: mov eax, r9d
    rax = t374;

    // 0x18173337e: and eax, 0x607bf97e
    rax = t375;

    // 0x181733383: add eax, eax
    rax = t376;

    // 0x181733385: lea r8, [r9 + 0x607bf97e]
    r8 = t377;

    // 0x18173338c: mov rcx, r8
    rcx = v10834;

    // 0x18173338f: sub r8, rax
    r8 = t378;

    // 0x181733392: mov r12, r9
    r12 = v10430;

    // 0x18173339f: and r12, rax
    r12 = t379;

    // 0x1817333a2: and rcx, rax
    rcx = t380;

    // 0x1817333a5: and r8, rax
    r8 = t381;

    // 0x1817333a8: mov rax, qword ptr [rbp - 0x90]
    rax = v8817;

    // 0x1817333af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8672;

    // 0x1817333b3: sub rdx, rax
    rdx = v10873;

    // 0x1817333c2: or r15, qword ptr [rbp - 0xc8]
    r15 = v8019;

    // 0x1817333c9: or r15, qword ptr [rbp - 0x40]
    r15 = v10351;

    // 0x1817333cd: or r15, r14
    r15 = v10432;

    // 0x1817333d0: or r15, rdi
    r15 = v10677;

    // 0x1817333d3: or r15, r11
    r15 = v10915;

    // 0x1817333d6: mov r14, r15
    r14 = v10922;

    // 0x1817333dd: mov r15, r11
    r15 = v10720;

    // 0x1817333e0: imul rdx, r14
    rdx = t382;

    // 0x1817333e4: add rdx, rax
    rdx = v10944;

    // 0x1817333f9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10780;

    // 0x181733408: mov r11, r9
    r11 = v10430;

    // 0x18173340b: shr r11, 0x25
    r11 = t383;

    // 0x18173340f: shr r9, 0x24
    r9 = t384;

    // 0x181733413: and r9d, 0x691ec
    r9 = t385;

    // 0x18173341f: seta al
    rax = t386;

    // 0x181733422: or eax, r9d
    rax = t387;

    // 0x181733428: adc r11d, 0
    r11 = t388;

    // 0x18173342c: sub r11d, eax
    r11 = t389;

    // 0x18173342f: add rbx, qword ptr [rbp - 0x20]
    rbx = v10795;

    // 0x181733433: add r11d, 0x348f6
    r11 = t390;

    // 0x18173343a: shl r11, 0x25
    r11 = t391;

    // 0x18173343e: sub rbx, rdx
    rbx = v11065;

    // 0x181733441: add r8, rbx
    r8 = t392;

    // 0x181733444: add r8, r11
    r8 = t393;

    // 0x181733447: mov r14, qword ptr [rbp - 0xa8]
    r14 = v9477;

    // 0x18173344e: imul r8, r14
    r8 = v11105;

    // 0x181733452: or rdi, r15
    rdi = v10677;

    // 0x181733455: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8685;

    // 0x18173345c: lea rax, [rbx + rcx]
    rax = t394;

    // 0x181733460: sub rax, r8
    rax = t395;

    // 0x181733463: imul rax, rdi
    rax = t396;

    // 0x181733471: imul rdi, rcx
    rdi = t397;

    // 0x181733475: add rdi, rbx
    rdi = t398;

    // 0x181733486: add rcx, rdx
    rcx = v11158;

    // 0x181733489: sub rdi, r8
    rdi = t399;

    // 0x18173348c: add rcx, r8
    rcx = t400;

    // 0x18173348f: sub rdi, rax
    rdi = t401;

    // 0x181733492: add rcx, rax
    rcx = t402;

    // 0x181733495: mov r11, qword ptr [rbp - 0x10]
    r11 = v10606;

    // 0x18173349d: add rcx, rdi
    rcx = v11194;

    // 0x1817334aa: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8698;

    // 0x1817334b9: add rax, rdx
    rax = v11218;

    // 0x1817334bc: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9319;

    // 0x1817334c3: or rdi, qword ptr [rbp - 0x110]
    rdi = t403;

    // 0x1817334ca: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8019;

    // 0x1817334d4: or rdi, qword ptr [rbp - 0x118]
    rdi = t404;

    // 0x1817334db: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10574;

    // 0x1817334df: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7946;

    // 0x1817334ed: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10743;

    // 0x1817334f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10948;

    // 0x18173350b: mov r10, r8
    r10 = v11263;

    // 0x18173350e: setne al
    rax = t405;

    // 0x181733511: or al, dl
    rax = t405;

    // 0x181733513: and al, r13b
    rax = t406;

    // 0x181733516: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9889;

    // 0x18173351a: or cl, al
    rcx = t406;

    // 0x18173351c: movzx ecx, cl
    rcx = t407;

    // 0x181733523: mov r8, qword ptr [rbp - 0x128]
    r8 = v8711;

    // 0x18173352a: imul rcx, r8
    rcx = t408;

    // 0x181733538: mov rax, rcx
    rax = v11379;

    // 0x18173353b: imul rax, rdx
    rax = t409;

    // 0x18173353f: add rax, qword ptr [rbp - 0x120]
    rax = t410;

    // 0x181733550: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8724;

    // 0x181733557: imul rsi, r9
    rsi = t411;

    // 0x18173355f: imul rdi, r8
    rdi = t412;

    // 0x181733563: add rdi, rsi
    rdi = t413;

    // 0x181733570: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t414;

    // 0x181733578: add rdi, rsi
    rdi = t415;

    // 0x181733585: imul rcx, rsi
    rcx = t416;

    // 0x181733589: mov rsi, r8
    rsi = v11377;

    // 0x18173358c: imul rsi, rdx
    rsi = t417;

    // 0x181733590: add rdi, rcx
    rdi = t418;

    // 0x181733593: add rsi, rcx
    rsi = t419;

    // 0x18173359a: add rax, rdi
    rax = v11391;

    // 0x18173359d: sub rsi, rdi
    rsi = v11455;

    // 0x1817335a4: add rsi, rax
    rsi = v11467;

    // 0x1817335ce: imul rsi, r9
    rsi = t420;

    // 0x1817335d2: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8752;

    // 0x1817335d9: sub r13, qword ptr [rbp - 0xd0]
    r13 = t421;

    // 0x1817335e0: mov r8, qword ptr [rbp - 0x18]
    r8 = v9394;

    // 0x181733604: mov rax, qword ptr [rbp - 0x98]
    rax = v9433;

    // 0x181733628: mov rcx, r8
    rcx = v11575;

    // 0x18173362f: add rcx, rsi
    rcx = v11522;

    // 0x181733636: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8659;

    // 0x18173363d: add rdx, r10
    rdx = v11599;

    // 0x18173364d: add rsi, qword ptr [rbp - 0x140]
    rsi = t422;

    // 0x181733654: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9604;

    // 0x18173365b: imul rsi, r11
    rsi = t423;

    // 0x181733669: add rbx, r15
    rbx = v11633;

    // 0x18173366c: imul rbx, r14
    rbx = v11635;

    // 0x181733684: imul rbx, r11
    rbx = t424;

    // 0x18173368c: or r11, r14
    r11 = t425;

    // 0x181733699: imul r14, r9
    r14 = t426;

    // 0x18173369d: add r14, r8
    r14 = v11700;

    // 0x1817336a0: imul r11, r14
    r11 = t427;

    // 0x1817336a4: add rcx, r11
    rcx = t428;

    // 0x1817336a7: sub r8, r11
    r8 = t429;

    // 0x1817336aa: imul rax, r9
    rax = t430;

    // 0x1817336b8: imul r11, r9
    r11 = t431;

    // 0x1817336bc: add rax, r8
    rax = t432;

    // 0x1817336bf: add r11, r8
    r11 = t433;

    // 0x1817336c2: mov r8, rax
    r8 = v11742;

    // 0x1817336c5: mov r9, qword ptr [rbp - 0x30]
    r9 = v9889;

    // 0x1817336cd: add rcx, r8
    rcx = v11716;

    // 0x1817336d0: sub r11, r8
    r11 = v11750;

    // 0x1817336d3: sub rax, r8
    rax = v11742;

    // 0x1817336d6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9969;

    // 0x1817336de: add rcx, r11
    rcx = v11766;

    // 0x1817336e1: sub rax, r11
    rax = v11782;

    // 0x1817336e4: mov r14, qword ptr [rbp - 0x10]
    r14 = v10606;

    // 0x1817336ec: add rax, rcx
    rax = v11796;

    // 0x1817336ef: mov r12, qword ptr [rbp - 0xb0]
    r12 = v7946;

    // 0x1817336fe: mov rax, qword ptr [rbp - 0xe0]
    rax = v8739;

    // 0x181733705: mov r11, qword ptr [rbp - 0x100]
    r11 = v10430;

    // 0x18173370c: sub rax, r11
    rax = t434;

    // 0x18173370f: imul rax, qword ptr [rbp - 0x70]
    rax = t435;

    // 0x181733714: add rax, r11
    rax = t436;

    // 0x181733729: mov r8, qword ptr [rbp - 0x48]
    r8 = v8183;

    // 0x18173372d: mov rcx, r8
    rcx = v11876;

    // 0x181733730: imul rcx, rax
    rcx = t437;

    // 0x181733734: add rax, rcx
    rax = t438;

    // 0x181733737: inc rax
    rax = t439;

    // 0x18173373e: mov rcx, r11
    rcx = v11841;

    // 0x181733741: sub rcx, r8
    rcx = t440;

    // 0x181733744: sub rcx, rax
    rcx = v11905;

    // 0x18173374b: add rcx, rax
    rcx = v11899;

    // 0x18173374e: add r8, rcx
    r8 = v11876;

    // 0x181733758: add rcx, r8
    rcx = v11933;

    // 0x181733763: sub r10, rsi
    r10 = t441;

    // 0x181733770: add rcx, r10
    rcx = t442;

    // 0x181733773: mov rax, r9
    rax = v11760;

    // 0x18173377a: sub r15, rbx
    r15 = t443;

    // 0x18173378b: add r8, r15
    r8 = t444;

    // 0x181733792: mov r14, qword ptr [rbp - 0x150]
    r14 = v7987;

    // 0x1817337ab: add r11, r14
    r11 = v12029;

    // 0x1817337ae: mov r15, qword ptr [rbp - 0x90]
    r15 = v8817;

    // 0x1817337b5: sub r15, r14
    r15 = t445;

    // 0x1817337c6: add r15, r14
    r15 = v12051;

    // 0x1817337cd: add r11, r15
    r11 = v12041;

    // 0x1817337d0: sub r14, r15
    r14 = v12061;

    // 0x1817337d3: mov r9, qword ptr [rbp - 0x10]
    r9 = v10606;

    // 0x1817337db: add r14, r11
    r14 = v12077;

    // 0x1817337f0: mov r15, qword ptr [rbp - 0xd0]
    r15 = v8778;

    // 0x1817337f7: mov r11, r15
    r11 = v12120;

    // 0x1817337fa: imul r11, rax
    r11 = t446;

    // 0x181733802: add rax, r11
    rax = v12124;

    // 0x181733805: mov rbx, qword ptr [rbp - 0x80]
    rbx = v10695;

    // 0x181733809: or rbx, rdx
    rbx = v12140;

    // 0x18173380c: mov r14, qword ptr [rbp - 0xd8]
    r14 = v8752;

    // 0x181733813: lea r11, [rax + r14]
    r11 = t447;

    // 0x181733817: imul rbx, r11
    rbx = t448;

    // 0x181733825: imul r11, r14
    r11 = t449;

    // 0x181733829: add r11, rax
    r11 = t450;

    // 0x18173382c: add r13, r15
    r13 = v12120;

    // 0x181733839: imul rax, r13
    rax = t451;

    // 0x18173383d: sub r11, rbx
    r11 = t452;

    // 0x181733840: add rax, rbx
    rax = t453;

    // 0x181733847: add rax, r11
    rax = v12193;

    // 0x181733860: mov r13, qword ptr [rbp - 0x148]
    r13 = v8765;

    // 0x181733867: imul r11, r13
    r11 = t454;

    // 0x18173386b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v11364;

    // 0x18173386f: imul rbx, r13
    rbx = t455;

    // 0x18173387d: mov r15, rbx
    r15 = v12236;

    // 0x181733880: imul r15, r14
    r15 = t456;

    // 0x181733884: add r15, r11
    r15 = t457;

    // 0x181733887: imul rbx, rax
    rbx = t458;

    // 0x181733895: imul rax, r13
    rax = t459;

    // 0x181733899: imul r13, r14
    r13 = t460;

    // 0x18173389d: add rax, rbx
    rax = t461;

    // 0x1817338a0: add r13, rbx
    r13 = t462;

    // 0x1817338a7: add r15, rax
    r15 = v12248;

    // 0x1817338aa: sub r13, rax
    r13 = v12278;

    // 0x1817338b1: add r13, r15
    r13 = v12290;

    // 0x1817338bc: mov rax, r10
    rax = v11972;

    // 0x1817338bf: mov r15, qword ptr [rbp - 0xf0]
    r15 = v8620;

    // 0x1817338c6: sub rax, r15
    rax = t463;

    // 0x1817338c9: sub rax, rcx
    rax = v12333;

    // 0x1817338d6: add r11, rax
    r11 = t464;

    // 0x1817338e1: mov rbx, r10
    rbx = v11972;

    // 0x1817338e4: sub rbx, rax
    rbx = v12365;

    // 0x1817338f1: add r14, rbx
    r14 = t465;

    // 0x1817338f9: add r10, qword ptr [rbp - 0x88]
    r10 = t466;

    // 0x181733900: sub r10, rcx
    r10 = v12389;

    // 0x181733903: sub r10, r11
    r10 = v12397;

    // 0x181733906: sub r10, r14
    r10 = v12405;

    // 0x181733913: add rcx, r10
    rcx = t467;

    // 0x18173391b: add rdi, r15
    rdi = v12331;

    // 0x18173391e: add rdi, rsi
    rdi = t468;

    // 0x181733921: add rdi, rax
    rdi = v12443;

    // 0x181733924: add rdi, r14
    rdi = v12451;

    // 0x181733931: add rax, rdi
    rax = t469;

    // 0x181733934: add rax, rcx
    rax = v12469;

    // 0x18173396d: add rax, r15
    rax = t470;

    // 0x181733970: add rax, qword ptr [rbp - 0x138]
    rax = t471;

    // 0x18173397f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11996;

    // 0x181733983: sub rcx, r8
    rcx = v12551;

    // 0x181733990: add rax, rcx
    rax = t472;

    // 0x181733993: add rax, 0x6edf
    rax = t473;

    // 0x18173399d: sub rcx, rax
    rcx = v12553;

    // 0x1817339a0: mov rsi, rcx
    rsi = v12583;

    // 0x1817339ad: add rcx, rsi
    rcx = t474;

    // 0x1817339b4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v11556;

    // 0x1817339bb: add rsi, qword ptr [rbp - 0xe8]
    rsi = v8659;

    // 0x1817339c6: add rsi, qword ptr [rbp - 0x20]
    rsi = t475;

    // 0x1817339ca: add rsi, r8
    rsi = v12625;

    // 0x1817339cd: add rsi, rax
    rsi = v12633;

    // 0x1817339d0: add rsi, rcx
    rsi = v12641;

    // 0x1817339dd: add rax, rsi
    rax = t476;

    // 0x1817339e0: add rax, qword ptr [rbp - 0x50]
    rax = t477;

    // 0x1817339eb: pop rbp
    rbp = v7956;

    // 0x1803ecad2: mov rsp, r12
    rsp = v11826;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10638;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11287;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11300;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11208;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11228;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11487;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11818;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11855;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11953;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12099;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12205;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12310;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18016f3f9: mov rsi, rdx
    rsi = v12717;

    // 0x18016f3fc: mov rdi, rcx
    rdi = v12715;

    // 0x18016f3ff: movabs r8, 0x94d049bb133111eb
    r8 = 0x94d049bb133111eb;

    // 0x18016f409: mov r9, rdx
    r9 = v12717;

    // 0x18016f40c: imul r9, r8
    r9 = t478;

    // 0x18016f410: mov rdx, r9
    rdx = v12879;

    // 0x18016f413: shr rdx, 0x20
    rdx = t479;

    // 0x18016f417: mov rcx, r9
    rcx = v12879;

    // 0x18016f41a: shr rcx, 0x3c
    rcx = t480;

    // 0x18016f41e: mov rax, rdx
    rax = v12885;

    // 0x18016f421: shr rax, cl
    rax = t481;

    // 0x18016f42e: xor rax, r9
    rax = t482;

    // 0x18016f431: imul rax, r8
    rax = t483;

    // 0x18016f435: xor rax, rsi
    rax = t484;

    // 0x18016f438: shr rdx, cl
    rdx = t485;

    // 0x18016f43b: xor rdx, r9
    rdx = t486;

    // 0x18016f43e: imul rdx, r8
    rdx = t487;

    // 0x18016f442: xor rdx, rsi
    rdx = t488;

    // 0x18016f44f: imul rcx, rdx
    rcx = t489;

    // 0x18016f45d: xor rbx, rsi
    rbx = t490;

    // 0x18016f460: xor rbx, rcx
    rbx = t491;

    // 0x18016f46d: imul rcx, rdx
    rcx = t492;

    // 0x18016f47b: xor r14, rcx
    r14 = t493;

    // 0x18016f488: imul rcx, rax
    rcx = t494;

    // 0x18016f493: sub r15, rcx
    r15 = t495;

    // 0x18016f4a0: imul rcx, rax
    rcx = t496;

    // 0x18016f4ab: sub r12, rcx
    r12 = t497;

    // 0x18016f4ae: mov rcx, qword ptr [rdi + 0x10]
    rcx = 0x0;

    // 0x18016f4b2: mov rdx, rsi
    rdx = v12871;

    // 0x18016f4b5: call r15
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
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
    *(uint8_t*)0x7fff001fee7f = t505;
    *(uint8_t*)0x7fff001fee7e = t506;
    *(uint8_t*)0x7fff001fee7d = t507;
    *(uint8_t*)0x7fff001fee7c = t508;
    *(uint8_t*)0x7fff001fee7b = t509;
    *(uint8_t*)0x7fff001fee7a = t510;
    *(uint8_t*)0x7fff001fee79 = t511;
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
    *(uint8_t*)0x7fff001fee27 = t512;
    *(uint8_t*)0x7fff001fee26 = t513;
    *(uint8_t*)0x7fff001fee25 = t514;
    *(uint8_t*)0x7fff001fee24 = t515;
    *(uint8_t*)0x7fff001fee23 = t516;
    *(uint8_t*)0x7fff001fee22 = t517;
    *(uint8_t*)0x7fff001fee21 = t518;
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
    *(uint8_t*)0x7fff001feebf = t519;
    *(uint8_t*)0x7fff001feebe = t520;
    *(uint8_t*)0x7fff001feebd = t521;
    *(uint8_t*)0x7fff001feebc = t522;
    *(uint8_t*)0x7fff001feebb = t523;
    *(uint8_t*)0x7fff001feeba = t524;
    *(uint8_t*)0x7fff001feeb9 = t525;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t526;
    *(uint8_t*)0x7fff001feec6 = t527;
    *(uint8_t*)0x7fff001feec5 = t528;
    *(uint8_t*)0x7fff001feec4 = t529;
    *(uint8_t*)0x7fff001feec3 = t530;
    *(uint8_t*)0x7fff001feec2 = t531;
    *(uint8_t*)0x7fff001feec1 = t532;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t533;
    *(uint8_t*)0x7fff001feee6 = t534;
    *(uint8_t*)0x7fff001feee5 = t535;
    *(uint8_t*)0x7fff001feee4 = t536;
    *(uint8_t*)0x7fff001feee3 = t537;
    *(uint8_t*)0x7fff001feee2 = t538;
    *(uint8_t*)0x7fff001feee1 = t539;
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
    *(uint8_t*)0x7fff001feeff = t540;
    *(uint8_t*)0x7fff001feefe = t541;
    *(uint8_t*)0x7fff001feefd = t542;
    *(uint8_t*)0x7fff001feefc = t543;
    *(uint8_t*)0x7fff001feefb = t544;
    *(uint8_t*)0x7fff001feefa = t545;
    *(uint8_t*)0x7fff001feef9 = t546;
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
    *(uint8_t*)0x7fff001fef0f = t547;
    *(uint8_t*)0x7fff001fef0e = t548;
    *(uint8_t*)0x7fff001fef0d = t549;
    *(uint8_t*)0x7fff001fef0c = t550;
    *(uint8_t*)0x7fff001fef0b = t551;
    *(uint8_t*)0x7fff001fef0a = t552;
    *(uint8_t*)0x7fff001fef09 = t553;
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
    *(uint8_t*)0x7fff001fef37 = t554;
    *(uint8_t*)0x7fff001fef36 = t555;
    *(uint8_t*)0x7fff001fef35 = t556;
    *(uint8_t*)0x7fff001fef34 = t557;
    *(uint8_t*)0x7fff001fef33 = t558;
    *(uint8_t*)0x7fff001fef32 = t559;
    *(uint8_t*)0x7fff001fef31 = t560;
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
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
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
    *(uint8_t*)0x7fff001fef7f = t568;
    *(uint8_t*)0x7fff001fef7e = t569;
    *(uint8_t*)0x7fff001fef7d = t570;
    *(uint8_t*)0x7fff001fef7c = t571;
    *(uint8_t*)0x7fff001fef7b = t572;
    *(uint8_t*)0x7fff001fef7a = t573;
    *(uint8_t*)0x7fff001fef79 = t574;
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
    *(uint8_t*)0x7fff001fefbf = t575;
    *(uint8_t*)0x7fff001fefbe = t576;
    *(uint8_t*)0x7fff001fefbd = t577;
    *(uint8_t*)0x7fff001fefbc = t578;
    *(uint8_t*)0x7fff001fefbb = t579;
    *(uint8_t*)0x7fff001fefba = t580;
    *(uint8_t*)0x7fff001fefb9 = t581;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040420a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e22aa4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e22ab2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180e22ac7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181469f31: push rbp
    *(uint8_t*)0x7fff001fee37 = t575;
    *(uint8_t*)0x7fff001fee36 = t576;
    *(uint8_t*)0x7fff001fee35 = t577;
    *(uint8_t*)0x7fff001fee34 = t578;
    *(uint8_t*)0x7fff001fee33 = t579;
    *(uint8_t*)0x7fff001fee32 = t580;
    *(uint8_t*)0x7fff001fee31 = t581;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181469f44: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t582;
    *(uint8_t*)0x7fff001fee06 = t583;
    *(uint8_t*)0x7fff001fee05 = t584;
    *(uint8_t*)0x7fff001fee04 = t585;
    *(uint8_t*)0x7fff001fee03 = t586;
    *(uint8_t*)0x7fff001fee02 = t587;
    *(uint8_t*)0x7fff001fee01 = t588;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x181469f89: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xe71a91fc86279ba4;

    // 0x181469f97: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v2882;

    // 0x181469faa: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x227a969fd8d95d2a;

    // 0x181469fc0: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x227a969fd8d95d29;

    // 0x181469fc7: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v2933;

    // 0x181469fd4: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2880;

    // 0x181469fea: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2914;

    // 0x181469fee: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2982;

    // 0x18146a005: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3019;

    // 0x18146a011: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t589;
    *(uint8_t*)0x7fff001fee0e = t590;
    *(uint8_t*)0x7fff001fee0d = t591;
    *(uint8_t*)0x7fff001fee0c = t592;
    *(uint8_t*)0x7fff001fee0b = t593;
    *(uint8_t*)0x7fff001fee0a = t594;
    *(uint8_t*)0x7fff001fee09 = t595;
    *(uint64_t*)0x7fff001fee08 = v3038;

    // 0x18146a01a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t596;
    *(uint8_t*)0x7fff001fed4e = t597;
    *(uint8_t*)0x7fff001fed4d = t598;
    *(uint8_t*)0x7fff001fed4c = t599;
    *(uint8_t*)0x7fff001fed4b = t600;
    *(uint8_t*)0x7fff001fed4a = t601;
    *(uint8_t*)0x7fff001fed49 = t602;
    *(uint64_t*)0x7fff001fed48 = v3051;

    // 0x18146a029: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t603;
    *(uint8_t*)0x7fff001fed16 = t604;
    *(uint8_t*)0x7fff001fed15 = t605;
    *(uint8_t*)0x7fff001fed14 = t606;
    *(uint8_t*)0x7fff001fed13 = t607;
    *(uint8_t*)0x7fff001fed12 = t608;
    *(uint8_t*)0x7fff001fed11 = t609;
    *(uint64_t*)0x7fff001fed10 = v3064;

    // 0x18146a038: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t610;
    *(uint8_t*)0x7fff001fed0e = t611;
    *(uint8_t*)0x7fff001fed0d = t612;
    *(uint8_t*)0x7fff001fed0c = t613;
    *(uint8_t*)0x7fff001fed0b = t614;
    *(uint8_t*)0x7fff001fed0a = t615;
    *(uint8_t*)0x7fff001fed09 = t616;
    *(uint64_t*)0x7fff001fed08 = v3077;

    // 0x18146a04f: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3092;

    // 0x18146a05e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t617;
    *(uint8_t*)0x7fff001fed66 = t618;
    *(uint8_t*)0x7fff001fed65 = t619;
    *(uint8_t*)0x7fff001fed64 = t620;
    *(uint8_t*)0x7fff001fed63 = t621;
    *(uint8_t*)0x7fff001fed62 = t622;
    *(uint8_t*)0x7fff001fed61 = t623;
    *(uint64_t*)0x7fff001fed60 = v3105;

    // 0x18146a06d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t624;
    *(uint8_t*)0x7fff001fed8e = t625;
    *(uint8_t*)0x7fff001fed8d = t626;
    *(uint8_t*)0x7fff001fed8c = t627;
    *(uint8_t*)0x7fff001fed8b = t628;
    *(uint8_t*)0x7fff001fed8a = t629;
    *(uint8_t*)0x7fff001fed89 = t630;
    *(uint64_t*)0x7fff001fed88 = v3118;

    // 0x18146a07c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3131;

    // 0x18146a088: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t631;
    *(uint8_t*)0x7fff001fecfe = t632;
    *(uint8_t*)0x7fff001fecfd = t633;
    *(uint8_t*)0x7fff001fecfc = t634;
    *(uint8_t*)0x7fff001fecfb = t635;
    *(uint8_t*)0x7fff001fecfa = t636;
    *(uint8_t*)0x7fff001fecf9 = t637;
    *(uint64_t*)0x7fff001fecf8 = v3144;

    // 0x18146a097: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3157;

    // 0x18146a0fc: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3251;

    // 0x18146a113: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x18146a11d: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3270;

    // 0x18146a131: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v2970;

    // 0x18146a13c: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3090;

    // 0x18146a146: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3363;

    // 0x18146a14d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t638;
    *(uint8_t*)0x7fff001fed7e = t639;
    *(uint8_t*)0x7fff001fed7d = t640;
    *(uint8_t*)0x7fff001fed7c = t641;
    *(uint8_t*)0x7fff001fed7b = t642;
    *(uint8_t*)0x7fff001fed7a = t643;
    *(uint8_t*)0x7fff001fed79 = t644;
    *(uint64_t*)0x7fff001fed78 = v3382;

    // 0x18146a15b: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3409;

    // 0x18146a16f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3426;

    // 0x18146a180: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3446;

    // 0x18146a191: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3475;

    // 0x18146a1b3: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3220;

    // 0x18146a1c7: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3174;

    // 0x18146a1d2: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146a1df: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146a1e8: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x18146a21b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146a231: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146a23a: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146a28b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146a29d: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146a2a9: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146a336: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4013;

    // 0x18146a365: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4173;

    // 0x18146a383: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4213;

    // 0x18146a3d0: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4314;

    // 0x18146a40b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4391;

    // 0x18146a42e: cmp rax, rdx
    *(bytes<0>*)<sym> = v4423;

    // 0x18146a52e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4735;

    // 0x18146a575: cmp r9, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x18146a586: mov qword ptr [rax + rcx], r12
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v3862;

    // 0x18146a58e: and esi, edx
    *(bytes<0>*)<sym> = t646;

    // 0x18146a5dc: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4943;

    // 0x18146a669: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v5102;

    // 0x18146a686: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5147;

    // 0x18146a6cb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5234;

    // 0x18146a709: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001ff02f = t647;
    *(uint8_t*)0x7fff001ff02e = t648;
    *(uint8_t*)0x7fff001ff02d = t649;
    *(uint8_t*)0x7fff001ff02c = t650;
    *(uint8_t*)0x7fff001ff02b = t651;
    *(uint8_t*)0x7fff001ff02a = t652;
    *(uint8_t*)0x7fff001ff029 = t653;
    *(uint64_t*)0x7fff001ff028 = v5289;

    // 0x18146a72a: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5338;

    // 0x18146a73c: and ecx, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x18146a742: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t655;
    *(uint8_t*)0x7fff001fee16 = t656;
    *(uint8_t*)0x7fff001fee15 = t657;
    *(uint8_t*)0x7fff001fee14 = t658;
    *(uint8_t*)0x7fff001fee13 = t659;
    *(uint8_t*)0x7fff001fee12 = t660;
    *(uint8_t*)0x7fff001fee11 = t661;
    *(uint64_t*)0x7fff001fee10 = v5370;

    // 0x18146a775: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t662;
    *(uint8_t*)0x7fff001fedae = t663;
    *(uint8_t*)0x7fff001fedad = t664;
    *(uint8_t*)0x7fff001fedac = t665;
    *(uint8_t*)0x7fff001fedab = t666;
    *(uint8_t*)0x7fff001fedaa = t667;
    *(uint8_t*)0x7fff001feda9 = t668;
    *(uint64_t*)0x7fff001feda8 = v5441;

    // 0x18146a84f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t669;
    *(uint8_t*)0x7fff001fedde = t670;
    *(uint8_t*)0x7fff001feddd = t671;
    *(uint8_t*)0x7fff001feddc = t672;
    *(uint8_t*)0x7fff001feddb = t673;
    *(uint8_t*)0x7fff001fedda = t674;
    *(uint8_t*)0x7fff001fedd9 = t675;
    *(uint64_t*)0x7fff001fedd8 = v5120;

    // 0x18146a856: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t676;
    *(uint8_t*)0x7fff001fee1e = t677;
    *(uint8_t*)0x7fff001fee1d = t678;
    *(uint8_t*)0x7fff001fee1c = t679;
    *(uint8_t*)0x7fff001fee1b = t680;
    *(uint8_t*)0x7fff001fee1a = t681;
    *(uint8_t*)0x7fff001fee19 = t682;
    *(uint64_t*)0x7fff001fee18 = v5704;

    // 0x18146a86a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5733;

    // 0x18146a8b3: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecef = t683;
    *(uint8_t*)0x7fff001fecee = t684;
    *(uint8_t*)0x7fff001feced = t685;
    *(uint8_t*)0x7fff001fecec = t686;
    *(uint8_t*)0x7fff001feceb = t687;
    *(uint8_t*)0x7fff001fecea = t688;
    *(uint8_t*)0x7fff001fece9 = t689;
    *(uint64_t*)0x7fff001fece8 = v5801;

    // 0x18146a8ce: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x54aaf805e677147c;

    // 0x18146a9de: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5863;

    // 0x18146aa29: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146aa63: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6319;

    // 0x18146aaac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t690;
    *(uint8_t*)0x7fff001fee1e = t691;
    *(uint8_t*)0x7fff001fee1d = t692;
    *(uint8_t*)0x7fff001fee1c = t693;
    *(uint8_t*)0x7fff001fee1b = t694;
    *(uint8_t*)0x7fff001fee1a = t695;
    *(uint8_t*)0x7fff001fee19 = t696;
    *(uint64_t*)0x7fff001fee18 = v6429;

    // 0x18146aaf7: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6499;

    // 0x18146ab01: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6519;

    // 0x18146ab2e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t697;
    *(uint8_t*)0x7fff001fedde = t698;
    *(uint8_t*)0x7fff001feddd = t699;
    *(uint8_t*)0x7fff001feddc = t700;
    *(uint8_t*)0x7fff001feddb = t701;
    *(uint8_t*)0x7fff001fedda = t702;
    *(uint8_t*)0x7fff001fedd9 = t703;
    *(uint64_t*)0x7fff001fedd8 = v6594;

    // 0x18146ab36: sub qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t704;
    *(uint8_t*)0x7fff001fed7e = t705;
    *(uint8_t*)0x7fff001fed7d = t706;
    *(uint8_t*)0x7fff001fed7c = t707;
    *(uint8_t*)0x7fff001fed7b = t708;
    *(uint8_t*)0x7fff001fed7a = t709;
    *(uint8_t*)0x7fff001fed79 = t710;
    *(uint64_t*)0x7fff001fed78 = t147;

    // 0x18146abcc: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v6767;

    // 0x18146ac51: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t711;
    *(uint8_t*)0x7fff001fedf6 = t712;
    *(uint8_t*)0x7fff001fedf5 = t713;
    *(uint8_t*)0x7fff001fedf4 = t714;
    *(uint8_t*)0x7fff001fedf3 = t659;
    *(uint8_t*)0x7fff001fedf2 = t660;
    *(uint8_t*)0x7fff001fedf1 = t661;
    *(uint64_t*)0x7fff001fedf0 = v6938;

    // 0x18146ac5e: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v6301;

    // 0x18146ad4d: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t715;
    *(uint8_t*)0x7fff001fedee = t716;
    *(uint8_t*)0x7fff001feded = t717;
    *(uint8_t*)0x7fff001fedec = t718;
    *(uint8_t*)0x7fff001fedeb = t719;
    *(uint8_t*)0x7fff001fedea = t720;
    *(uint8_t*)0x7fff001fede9 = t721;
    *(uint64_t*)0x7fff001fede8 = v7216;

    // 0x18146ad70: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v7255;

    // 0x18146ad77: mov qword ptr [rcx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t729;
    *(uint8_t*)0x7fff001feebe = t730;
    *(uint8_t*)0x7fff001feebd = t731;
    *(uint8_t*)0x7fff001feebc = t732;
    *(uint8_t*)0x7fff001feebb = t733;
    *(uint8_t*)0x7fff001feeba = t734;
    *(uint8_t*)0x7fff001feeb9 = t735;
    *(uint64_t*)0x7fff001feeb8 = v7268;

    // 0x18146ad7b: mov qword ptr [rcx + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t736;
    *(uint8_t*)0x7fff001feec6 = t737;
    *(uint8_t*)0x7fff001feec5 = t738;
    *(uint8_t*)0x7fff001feec4 = t739;
    *(uint8_t*)0x7fff001feec3 = t740;
    *(uint8_t*)0x7fff001feec2 = t741;
    *(uint8_t*)0x7fff001feec1 = t742;
    *(uint64_t*)0x7fff001feec0 = v6998;

    // 0x18146ad82: mov qword ptr [rcx + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t743;
    *(uint8_t*)0x7fff001feee6 = t744;
    *(uint8_t*)0x7fff001feee5 = t745;
    *(uint8_t*)0x7fff001feee4 = t746;
    *(uint8_t*)0x7fff001feee3 = t747;
    *(uint8_t*)0x7fff001feee2 = t748;
    *(uint8_t*)0x7fff001feee1 = t749;
    *(uint64_t*)0x7fff001feee0 = v6962;

    // 0x18146ad89: mov qword ptr [rcx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t750;
    *(uint8_t*)0x7fff001feefe = t751;
    *(uint8_t*)0x7fff001feefd = t752;
    *(uint8_t*)0x7fff001feefc = t753;
    *(uint8_t*)0x7fff001feefb = t754;
    *(uint8_t*)0x7fff001feefa = t755;
    *(uint8_t*)0x7fff001feef9 = t756;
    *(uint64_t*)0x7fff001feef8 = v7086;

    // 0x18146ad90: mov qword ptr [rcx + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t757;
    *(uint8_t*)0x7fff001fef3e = t758;
    *(uint8_t*)0x7fff001fef3d = t759;
    *(uint8_t*)0x7fff001fef3c = t760;
    *(uint8_t*)0x7fff001fef3b = t761;
    *(uint8_t*)0x7fff001fef3a = t762;
    *(uint8_t*)0x7fff001fef39 = t763;
    *(uint64_t*)0x7fff001fef38 = v7137;

    // 0x18146ad97: mov qword ptr [rcx + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t764;
    *(uint8_t*)0x7fff001fef66 = t765;
    *(uint8_t*)0x7fff001fef65 = t766;
    *(uint8_t*)0x7fff001fef64 = t767;
    *(uint8_t*)0x7fff001fef63 = t768;
    *(uint8_t*)0x7fff001fef62 = t769;
    *(uint8_t*)0x7fff001fef61 = t770;
    *(uint64_t*)0x7fff001fef60 = v7193;

    // 0x18146ad9e: mov qword ptr [rcx + 0x138], r11
    *(uint8_t*)0x7fff001fef7f = t771;
    *(uint8_t*)0x7fff001fef7e = t772;
    *(uint8_t*)0x7fff001fef7d = t773;
    *(uint8_t*)0x7fff001fef7c = t774;
    *(uint8_t*)0x7fff001fef7b = t775;
    *(uint8_t*)0x7fff001fef7a = t776;
    *(uint8_t*)0x7fff001fef79 = t777;
    *(uint64_t*)0x7fff001fef78 = v7197;

    // 0x18146ade9: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2e = 0x80;
    *(uint8_t*)0x7fff001fee2d = 0x9a;
    *(uint8_t*)0x7fff001fee2c = 0x68;
    *(uint8_t*)0x7fff001fee2b = 0x71;
    *(uint8_t*)0x7fff001fee2a = 0x5f;
    *(uint8_t*)0x7fff001fee29 = 0x74;
    *(uint64_t*)0x7fff001fee28 = v7401;

    // 0x18146aef1: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t778;
    *(uint8_t*)0x7fff001fefb6 = t779;
    *(uint8_t*)0x7fff001fefb5 = t780;
    *(uint8_t*)0x7fff001fefb4 = t781;
    *(uint8_t*)0x7fff001fefb3 = t782;
    *(uint8_t*)0x7fff001fefb2 = t783;
    *(uint8_t*)0x7fff001fefb1 = t784;
    *(uint64_t*)0x7fff001fefb0 = v7684;

    // 0x18146af46: mov qword ptr [rdi + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t785;
    *(uint8_t*)0x7fff001fefbe = t786;
    *(uint8_t*)0x7fff001fefbd = t787;
    *(uint8_t*)0x7fff001fefbc = t788;
    *(uint8_t*)0x7fff001fefbb = t789;
    *(uint8_t*)0x7fff001fefba = t790;
    *(uint8_t*)0x7fff001fefb9 = t791;
    *(uint64_t*)0x7fff001fefb8 = v7785;

    // 0x18146af5d: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v7814;

    // 0x18146af71: mov qword ptr [rdi + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7835;

    // 0x18146af82: mov qword ptr [rdi + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7854;

    // 0x18146af94: mov qword ptr [rdi + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7869;

    // 0x181732a15: push rbp
    *(uint8_t*)0x7fff001fee37 = t799;
    *(uint8_t*)0x7fff001fee36 = t800;
    *(uint8_t*)0x7fff001fee35 = t801;
    *(uint8_t*)0x7fff001fee34 = t802;
    *(uint8_t*)0x7fff001fee33 = t803;
    *(uint8_t*)0x7fff001fee32 = t804;
    *(uint8_t*)0x7fff001fee31 = t805;
    *(uint64_t*)0x7fff001fee30 = v7956;

    // 0x181732a38: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t806;
    *(uint8_t*)0x7fff001fece6 = t807;
    *(uint8_t*)0x7fff001fece5 = t808;
    *(uint8_t*)0x7fff001fece4 = t809;
    *(uint8_t*)0x7fff001fece3 = t810;
    *(uint8_t*)0x7fff001fece2 = t811;
    *(uint8_t*)0x7fff001fece1 = t812;
    *(uint64_t*)0x7fff001fece0 = v7987;

    // 0x181732a53: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe4b566f969d8c89;

    // 0x181732a5a: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8019;

    // 0x181732a6d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe4b566f969d8c8a;

    // 0x181732a74: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8049;

    // 0x181732a93: cmp rdi, rcx
    *(bytes<0>*)<sym> = t813;

    // 0x181732a96: adc edx, 0
    *(bytes<0>*)<sym> = t814;

    // 0x181732ab8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe3fe7a7a9121f9f0;

    // 0x181732b61: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t815;
    *(uint8_t*)0x7fff001fedee = t816;
    *(uint8_t*)0x7fff001feded = t817;
    *(uint8_t*)0x7fff001fedec = t818;
    *(uint8_t*)0x7fff001fedeb = t819;
    *(uint8_t*)0x7fff001fedea = t820;
    *(uint8_t*)0x7fff001fede9 = t821;
    *(uint64_t*)0x7fff001fede8 = v8183;

    // 0x181732be5: cmp r13, rcx
    *(bytes<0>*)<sym> = t822;

    // 0x181732bf0: and eax, ebx
    *(bytes<0>*)<sym> = t823;

    // 0x181732bf9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t824;
    *(uint8_t*)0x7fff001fedf6 = t825;
    *(uint8_t*)0x7fff001fedf5 = t826;
    *(uint8_t*)0x7fff001fedf4 = t827;
    *(uint8_t*)0x7fff001fedf3 = t828;
    *(uint8_t*)0x7fff001fedf2 = t829;
    *(uint8_t*)0x7fff001fedf1 = t830;
    *(uint64_t*)0x7fff001fedf0 = v8502;

    // 0x181732c00: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v8152;

    // 0x181732c18: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x883bafe279a44bf8;

    // 0x181732c2e: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v8574;

    // 0x181732c32: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v7946;

    // 0x181732c3d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t831;
    *(uint8_t*)0x7fff001fed46 = t832;
    *(uint8_t*)0x7fff001fed45 = t833;
    *(uint8_t*)0x7fff001fed44 = t834;
    *(uint8_t*)0x7fff001fed43 = t835;
    *(uint8_t*)0x7fff001fed42 = t836;
    *(uint8_t*)0x7fff001fed41 = t837;
    *(uint64_t*)0x7fff001fed40 = v8620;

    // 0x181732c49: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t838;
    *(uint8_t*)0x7fff001fedc6 = t839;
    *(uint8_t*)0x7fff001fedc5 = t840;
    *(uint8_t*)0x7fff001fedc4 = t841;
    *(uint8_t*)0x7fff001fedc3 = t842;
    *(uint8_t*)0x7fff001fedc2 = t843;
    *(uint8_t*)0x7fff001fedc1 = t844;
    *(uint64_t*)0x7fff001fedc0 = v8633;

    // 0x181732c52: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t845;
    *(uint8_t*)0x7fff001fedb6 = t846;
    *(uint8_t*)0x7fff001fedb5 = t847;
    *(uint8_t*)0x7fff001fedb4 = t848;
    *(uint8_t*)0x7fff001fedb3 = t849;
    *(uint8_t*)0x7fff001fedb2 = t850;
    *(uint8_t*)0x7fff001fedb1 = t851;
    *(uint64_t*)0x7fff001fedb0 = v8646;

    // 0x181732c5b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v8659;

    // 0x181732c67: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t852;
    *(uint8_t*)0x7fff001fee0e = t853;
    *(uint8_t*)0x7fff001fee0d = t854;
    *(uint8_t*)0x7fff001fee0c = t855;
    *(uint8_t*)0x7fff001fee0b = t856;
    *(uint8_t*)0x7fff001fee0a = t857;
    *(uint8_t*)0x7fff001fee09 = t858;
    *(uint64_t*)0x7fff001fee08 = v8672;

    // 0x181732c73: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t859;
    *(uint8_t*)0x7fff001fed7e = t860;
    *(uint8_t*)0x7fff001fed7d = t861;
    *(uint8_t*)0x7fff001fed7c = t862;
    *(uint8_t*)0x7fff001fed7b = t863;
    *(uint8_t*)0x7fff001fed7a = t864;
    *(uint8_t*)0x7fff001fed79 = t865;
    *(uint64_t*)0x7fff001fed78 = v8685;

    // 0x181732c82: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8698;

    // 0x181732c91: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t866;
    *(uint8_t*)0x7fff001fed0e = t867;
    *(uint8_t*)0x7fff001fed0d = t868;
    *(uint8_t*)0x7fff001fed0c = t869;
    *(uint8_t*)0x7fff001fed0b = t870;
    *(uint8_t*)0x7fff001fed0a = t871;
    *(uint8_t*)0x7fff001fed09 = t872;
    *(uint64_t*)0x7fff001fed08 = v8711;

    // 0x181732ca0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t873;
    *(uint8_t*)0x7fff001fed96 = t874;
    *(uint8_t*)0x7fff001fed95 = t875;
    *(uint8_t*)0x7fff001fed94 = t876;
    *(uint8_t*)0x7fff001fed93 = t877;
    *(uint8_t*)0x7fff001fed92 = t878;
    *(uint8_t*)0x7fff001fed91 = t879;
    *(uint64_t*)0x7fff001fed90 = v8724;

    // 0x181732cb7: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t880;
    *(uint8_t*)0x7fff001fed56 = t881;
    *(uint8_t*)0x7fff001fed55 = t882;
    *(uint8_t*)0x7fff001fed54 = t883;
    *(uint8_t*)0x7fff001fed53 = t884;
    *(uint8_t*)0x7fff001fed52 = t885;
    *(uint8_t*)0x7fff001fed51 = t886;
    *(uint64_t*)0x7fff001fed50 = v8739;

    // 0x181732cc6: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t887;
    *(uint8_t*)0x7fff001fed5e = t888;
    *(uint8_t*)0x7fff001fed5d = t889;
    *(uint8_t*)0x7fff001fed5c = t890;
    *(uint8_t*)0x7fff001fed5b = t891;
    *(uint8_t*)0x7fff001fed5a = t892;
    *(uint8_t*)0x7fff001fed59 = t893;
    *(uint64_t*)0x7fff001fed58 = v8752;

    // 0x181732cd5: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t894;
    *(uint8_t*)0x7fff001fecee = t895;
    *(uint8_t*)0x7fff001feced = t896;
    *(uint8_t*)0x7fff001fecec = t897;
    *(uint8_t*)0x7fff001feceb = t898;
    *(uint8_t*)0x7fff001fecea = t899;
    *(uint8_t*)0x7fff001fece9 = t900;
    *(uint64_t*)0x7fff001fece8 = v8765;

    // 0x181732ce4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t901;
    *(uint8_t*)0x7fff001fed66 = t902;
    *(uint8_t*)0x7fff001fed65 = t903;
    *(uint8_t*)0x7fff001fed64 = t904;
    *(uint8_t*)0x7fff001fed63 = t905;
    *(uint8_t*)0x7fff001fed62 = t906;
    *(uint8_t*)0x7fff001fed61 = t907;
    *(uint64_t*)0x7fff001fed60 = v8778;

    // 0x181732cf3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8791;

    // 0x181732cff: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8804;

    // 0x181732d07: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8817;

    // 0x181732d6e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8934;

    // 0x181732e1d: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = t908;
    *(uint8_t*)0x7fff001fed16 = t909;
    *(uint8_t*)0x7fff001fed15 = t910;
    *(uint8_t*)0x7fff001fed14 = t911;
    *(uint8_t*)0x7fff001fed13 = t912;
    *(uint8_t*)0x7fff001fed12 = t913;
    *(uint8_t*)0x7fff001fed11 = t914;
    *(uint64_t*)0x7fff001fed10 = v9012;

    // 0x181732e4c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t915;
    *(uint8_t*)0x7fff001fed1e = t916;
    *(uint8_t*)0x7fff001fed1d = t917;
    *(uint8_t*)0x7fff001fed1c = t918;
    *(uint8_t*)0x7fff001fed1b = t919;
    *(uint8_t*)0x7fff001fed1a = t920;
    *(uint8_t*)0x7fff001fed19 = t921;
    *(uint64_t*)0x7fff001fed18 = v9183;

    // 0x181732e8f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t922;
    *(uint8_t*)0x7fff001fed26 = t923;
    *(uint8_t*)0x7fff001fed25 = t924;
    *(uint8_t*)0x7fff001fed24 = t925;
    *(uint8_t*)0x7fff001fed23 = t926;
    *(uint8_t*)0x7fff001fed22 = t927;
    *(uint8_t*)0x7fff001fed21 = t928;
    *(uint64_t*)0x7fff001fed20 = v9263;

    // 0x181732ea0: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t929;
    *(uint8_t*)0x7fff001fecf6 = t930;
    *(uint8_t*)0x7fff001fecf5 = t931;
    *(uint8_t*)0x7fff001fecf4 = t932;
    *(uint8_t*)0x7fff001fecf3 = t933;
    *(uint8_t*)0x7fff001fecf2 = t934;
    *(uint8_t*)0x7fff001fecf1 = t935;
    *(uint64_t*)0x7fff001fecf0 = v9292;

    // 0x181732eba: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t936;
    *(uint8_t*)0x7fff001fed2e = t937;
    *(uint8_t*)0x7fff001fed2d = t938;
    *(uint8_t*)0x7fff001fed2c = t939;
    *(uint8_t*)0x7fff001fed2b = t940;
    *(uint8_t*)0x7fff001fed2a = t941;
    *(uint8_t*)0x7fff001fed29 = t942;
    *(uint64_t*)0x7fff001fed28 = v9319;

    // 0x181732ecd: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9343;

    // 0x181732edb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9370;

    // 0x181732eeb: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v9394;

    // 0x181732f00: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9416;

    // 0x181732f13: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9433;

    // 0x181732f35: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xea;

    // 0x181732f3d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9477;

    // 0x181732f48: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v9495;

    // 0x181732f99: and r9d, esi
    *(bytes<0>*)<sym> = t943;

    // 0x181732f9c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t944;
    *(uint8_t*)0x7fff001fed76 = t945;
    *(uint8_t*)0x7fff001fed75 = t946;
    *(uint8_t*)0x7fff001fed74 = t947;
    *(uint8_t*)0x7fff001fed73 = t948;
    *(uint8_t*)0x7fff001fed72 = t949;
    *(uint8_t*)0x7fff001fed71 = t950;
    *(uint64_t*)0x7fff001fed70 = v9604;

    // 0x18173306e: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x31;
    *(uint8_t*)0x7fff001fed3e = 0x6d;
    *(uint8_t*)0x7fff001fed3d = 0xc6;
    *(uint8_t*)0x7fff001fed3c = 0xf1;
    *(uint8_t*)0x7fff001fed3b = 0xf;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0x7f;
    *(uint64_t*)0x7fff001fed38 = v8000;

    // 0x18173308f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9889;

    // 0x1817330ce: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9969;

    // 0x1817330dc: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t951;
    *(uint8_t*)0x7fff001fecfe = t952;
    *(uint8_t*)0x7fff001fecfd = t953;
    *(uint8_t*)0x7fff001fecfc = t954;
    *(uint8_t*)0x7fff001fecfb = t955;
    *(uint8_t*)0x7fff001fecfa = t956;
    *(uint8_t*)0x7fff001fecf9 = t957;
    *(uint64_t*)0x7fff001fecf8 = v9998;

    // 0x181733102: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10048;

    // 0x181733214: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10351;

    // 0x181733263: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t958;
    *(uint8_t*)0x7fff001fedae = t959;
    *(uint8_t*)0x7fff001fedad = t960;
    *(uint8_t*)0x7fff001fedac = t961;
    *(uint8_t*)0x7fff001fedab = t962;
    *(uint8_t*)0x7fff001fedaa = t963;
    *(uint8_t*)0x7fff001feda9 = t964;
    *(uint64_t*)0x7fff001feda8 = v10450;

    // 0x1817332b3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t965;
    *(uint8_t*)0x7fff001fede6 = t966;
    *(uint8_t*)0x7fff001fede5 = t967;
    *(uint8_t*)0x7fff001fede4 = t968;
    *(uint8_t*)0x7fff001fede3 = t969;
    *(uint8_t*)0x7fff001fede2 = t970;
    *(uint8_t*)0x7fff001fede1 = t971;
    *(uint64_t*)0x7fff001fede0 = v10574;

    // 0x1817332ba: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10432;

    // 0x1817332da: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10606;

    // 0x181733322: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t972;
    *(uint8_t*)0x7fff001fedb6 = t973;
    *(uint8_t*)0x7fff001fedb5 = t974;
    *(uint8_t*)0x7fff001fedb4 = t975;
    *(uint8_t*)0x7fff001fedb3 = t976;
    *(uint8_t*)0x7fff001fedb2 = t977;
    *(uint8_t*)0x7fff001fedb1 = t978;
    *(uint64_t*)0x7fff001fedb0 = v10695;

    // 0x181733344: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t979;
    *(uint8_t*)0x7fff001fedce = t980;
    *(uint8_t*)0x7fff001fedcd = t981;
    *(uint8_t*)0x7fff001fedcc = t982;
    *(uint8_t*)0x7fff001fedcb = t983;
    *(uint8_t*)0x7fff001fedca = t984;
    *(uint8_t*)0x7fff001fedc9 = t985;
    *(uint64_t*)0x7fff001fedc8 = v10743;

    // 0x181733361: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xb8;
    *(uint8_t*)0x7fff001fedd6 = 0x6b;
    *(uint8_t*)0x7fff001fedd5 = 0x64;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x9b;
    *(uint8_t*)0x7fff001fedd2 = 0xa9;
    *(uint8_t*)0x7fff001fedd1 = 0xfb;
    *(uint64_t*)0x7fff001fedd0 = v10780;

    // 0x181733373: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10795;

    // 0x18173337b: mov eax, r9d
    *(bytes<0>*)<sym> = t986;

    // 0x18173337e: and eax, 0x607bf97e
    *(bytes<0>*)<sym> = t987;

    // 0x181733383: add eax, eax
    *(bytes<0>*)<sym> = t988;

    // 0x1817333d9: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t989;
    *(uint8_t*)0x7fff001fedc6 = t990;
    *(uint8_t*)0x7fff001fedc5 = t991;
    *(uint8_t*)0x7fff001fedc4 = t992;
    *(uint8_t*)0x7fff001fedc3 = t948;
    *(uint8_t*)0x7fff001fedc2 = t949;
    *(uint8_t*)0x7fff001fedc1 = t950;
    *(uint64_t*)0x7fff001fedc0 = v10922;

    // 0x1817333e7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t993;
    *(uint8_t*)0x7fff001fee0e = t994;
    *(uint8_t*)0x7fff001fee0d = t995;
    *(uint8_t*)0x7fff001fee0c = t996;
    *(uint8_t*)0x7fff001fee0b = t997;
    *(uint8_t*)0x7fff001fee0a = t998;
    *(uint8_t*)0x7fff001fee09 = t999;
    *(uint64_t*)0x7fff001fee08 = v10948;

    // 0x181733401: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t1000;
    *(uint8_t*)0x7fff001fed36 = t1001;
    *(uint8_t*)0x7fff001fed35 = t1002;
    *(uint8_t*)0x7fff001fed34 = t1003;
    *(uint8_t*)0x7fff001fed33 = t1004;
    *(uint8_t*)0x7fff001fed32 = t1005;
    *(uint8_t*)0x7fff001fed31 = t1006;
    *(uint64_t*)0x7fff001fed30 = v10430;

    // 0x181733413: and r9d, 0x691ec
    *(bytes<0>*)<sym> = t1007;

    // 0x18173341c: cmp r8, rcx
    *(bytes<0>*)<sym> = t1008;

    // 0x181733422: or eax, r9d
    *(bytes<0>*)<sym> = t1009;

    // 0x181733425: cmp rcx, r12
    *(bytes<0>*)<sym> = t1010;

    // 0x181733428: adc r11d, 0
    *(bytes<0>*)<sym> = t1011;

    // 0x18173342c: sub r11d, eax
    *(bytes<0>*)<sym> = t1012;

    // 0x181733433: add r11d, 0x348f6
    *(bytes<0>*)<sym> = t1013;

    // 0x1817334e6: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t1014;
    *(uint8_t*)0x7fff001fee46 = t1015;
    *(uint8_t*)0x7fff001fee45 = t1016;
    *(uint8_t*)0x7fff001fee44 = t1017;
    *(uint8_t*)0x7fff001fee43 = t1018;
    *(uint8_t*)0x7fff001fee42 = t1019;
    *(uint8_t*)0x7fff001fee41 = t1020;
    *(uint64_t*)0x7fff001fee40 = v11261;

    // 0x1817334e9: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t1021;
    *(uint8_t*)0x7fff001fee4e = t1022;
    *(uint8_t*)0x7fff001fee4d = t1023;
    *(uint8_t*)0x7fff001fee4c = t1024;
    *(uint8_t*)0x7fff001fee4b = t1025;
    *(uint8_t*)0x7fff001fee4a = t1026;
    *(uint8_t*)0x7fff001fee49 = t1027;
    *(uint64_t*)0x7fff001fee48 = v10638;

    // 0x1817334f1: mov qword ptr [r8 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t1028;
    *(uint8_t*)0x7fff001fee7e = t1029;
    *(uint8_t*)0x7fff001fee7d = t1030;
    *(uint8_t*)0x7fff001fee7c = t1031;
    *(uint8_t*)0x7fff001fee7b = t1032;
    *(uint8_t*)0x7fff001fee7a = t1033;
    *(uint8_t*)0x7fff001fee79 = t1034;
    *(uint64_t*)0x7fff001fee78 = v11287;

    // 0x1817334f9: mov qword ptr [r8 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t1035;
    *(uint8_t*)0x7fff001feebe = t1036;
    *(uint8_t*)0x7fff001feebd = t1037;
    *(uint8_t*)0x7fff001feebc = t1038;
    *(uint8_t*)0x7fff001feebb = t1039;
    *(uint8_t*)0x7fff001feeba = t1040;
    *(uint8_t*)0x7fff001feeb9 = t1041;
    *(uint64_t*)0x7fff001feeb8 = v11300;

    // 0x1817334fd: mov qword ptr [r8 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1042;
    *(uint8_t*)0x7fff001feec6 = t1043;
    *(uint8_t*)0x7fff001feec5 = t1044;
    *(uint8_t*)0x7fff001feec4 = t1045;
    *(uint8_t*)0x7fff001feec3 = t1046;
    *(uint8_t*)0x7fff001feec2 = t1047;
    *(uint8_t*)0x7fff001feec1 = t1048;
    *(uint64_t*)0x7fff001feec0 = v11208;

    // 0x181733504: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11228;

    // 0x18173351c: movzx ecx, cl
    *(bytes<0>*)<sym> = t1049;
    *(bytes<0>*)<sym> = t1050;

    // 0x18173351f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1051;
    *(uint8_t*)0x7fff001fee0e = t1052;
    *(uint8_t*)0x7fff001fee0d = t1053;
    *(uint8_t*)0x7fff001fee0c = t1054;
    *(uint8_t*)0x7fff001fee0b = t1055;
    *(uint8_t*)0x7fff001fee0a = t1056;
    *(uint8_t*)0x7fff001fee09 = t1057;
    *(uint64_t*)0x7fff001fee08 = v11364;

    // 0x1817335a7: mov qword ptr [r10 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t1058;
    *(uint8_t*)0x7fff001feee6 = t1059;
    *(uint8_t*)0x7fff001feee5 = t1060;
    *(uint8_t*)0x7fff001feee4 = t1061;
    *(uint8_t*)0x7fff001feee3 = t1062;
    *(uint8_t*)0x7fff001feee2 = t1063;
    *(uint8_t*)0x7fff001feee1 = t1064;
    *(uint64_t*)0x7fff001feee0 = v11487;

    // 0x18173360f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11556;

    // 0x181733670: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0xe9;
    *(uint8_t*)0x7fff001fee1e = 0x8a;
    *(uint8_t*)0x7fff001fee1d = 0x67;
    *(uint8_t*)0x7fff001fee1c = 0xba;
    *(uint8_t*)0x7fff001fee1b = 0x5a;
    *(uint8_t*)0x7fff001fee1a = 0x2;
    *(uint8_t*)0x7fff001fee19 = 0x9f;
    *(uint64_t*)0x7fff001fee18 = v11643;

    // 0x181733688: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t1065;
    *(uint8_t*)0x7fff001fee16 = t1066;
    *(uint8_t*)0x7fff001fee15 = t1067;
    *(uint8_t*)0x7fff001fee14 = t1068;
    *(uint8_t*)0x7fff001fee13 = t1069;
    *(uint8_t*)0x7fff001fee12 = t1070;
    *(uint8_t*)0x7fff001fee11 = t1071;
    *(uint64_t*)0x7fff001fee10 = v11676;

    // 0x1817336f6: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t1072;
    *(uint8_t*)0x7fff001feefe = t1073;
    *(uint8_t*)0x7fff001feefd = t1074;
    *(uint8_t*)0x7fff001feefc = t1075;
    *(uint8_t*)0x7fff001feefb = t1076;
    *(uint8_t*)0x7fff001feefa = t1077;
    *(uint8_t*)0x7fff001feef9 = t1078;
    *(uint64_t*)0x7fff001feef8 = v11818;

    // 0x181733717: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1079;
    *(uint8_t*)0x7fff001fef3e = t1080;
    *(uint8_t*)0x7fff001fef3d = t1081;
    *(uint8_t*)0x7fff001fef3c = t1082;
    *(uint8_t*)0x7fff001fef3b = t1083;
    *(uint8_t*)0x7fff001fef3a = t1084;
    *(uint8_t*)0x7fff001fef39 = t1085;
    *(uint64_t*)0x7fff001fef38 = v11855;

    // 0x18173375b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1086;
    *(uint8_t*)0x7fff001fef66 = t1087;
    *(uint8_t*)0x7fff001fef65 = t1088;
    *(uint8_t*)0x7fff001fef64 = t1089;
    *(uint8_t*)0x7fff001fef63 = t1090;
    *(uint8_t*)0x7fff001fef62 = t1091;
    *(uint8_t*)0x7fff001fef61 = t1092;
    *(uint64_t*)0x7fff001fef60 = v11953;

    // 0x18173377d: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t1093;
    *(uint8_t*)0x7fff001fedee = t1094;
    *(uint8_t*)0x7fff001feded = t1095;
    *(uint8_t*)0x7fff001fedec = t1096;
    *(uint8_t*)0x7fff001fedeb = t1097;
    *(uint8_t*)0x7fff001fedea = t1098;
    *(uint8_t*)0x7fff001fede9 = t1099;
    *(uint64_t*)0x7fff001fede8 = v11996;

    // 0x1817337de: mov qword ptr [r12 + 0x138], r14
    *(uint8_t*)0x7fff001fef7f = t1100;
    *(uint8_t*)0x7fff001fef7e = t1101;
    *(uint8_t*)0x7fff001fef7d = t1102;
    *(uint8_t*)0x7fff001fef7c = t1103;
    *(uint8_t*)0x7fff001fef7b = t1104;
    *(uint8_t*)0x7fff001fef7a = t1105;
    *(uint8_t*)0x7fff001fef79 = t1106;
    *(uint64_t*)0x7fff001fef78 = v12099;

    // 0x18173384a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1107;
    *(uint8_t*)0x7fff001fefb6 = t1108;
    *(uint8_t*)0x7fff001fefb5 = t1109;
    *(uint8_t*)0x7fff001fefb4 = t1110;
    *(uint8_t*)0x7fff001fefb3 = t1111;
    *(uint8_t*)0x7fff001fefb2 = t1112;
    *(uint8_t*)0x7fff001fefb1 = t1113;
    *(uint64_t*)0x7fff001fefb0 = v12205;

    // 0x1817338b4: mov qword ptr [r12 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t1114;
    *(uint8_t*)0x7fff001fefbe = t1115;
    *(uint8_t*)0x7fff001fefbd = t1116;
    *(uint8_t*)0x7fff001fefbc = t1117;
    *(uint8_t*)0x7fff001fefbb = t1118;
    *(uint8_t*)0x7fff001fefba = t1119;
    *(uint8_t*)0x7fff001fefb9 = t1120;
    *(uint64_t*)0x7fff001fefb8 = v12310;

    // 0x181733937: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1121;
    *(uint8_t*)0x7fff001fefde = t1122;
    *(uint8_t*)0x7fff001fefdd = t1123;
    *(uint8_t*)0x7fff001fefdc = t1124;
    *(uint8_t*)0x7fff001fefdb = t1125;
    *(uint8_t*)0x7fff001fefda = t1126;
    *(uint8_t*)0x7fff001fefd9 = t1127;
    *(uint64_t*)0x7fff001fefd8 = v12477;

    // 0x181733949: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12496;

    // 0x18173395b: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12509;

    // 0x181733977: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1128;
    *(uint8_t*)0x7fff001feff6 = t1129;
    *(uint8_t*)0x7fff001feff5 = t1130;
    *(uint8_t*)0x7fff001feff4 = t1131;
    *(uint8_t*)0x7fff001feff3 = t1132;
    *(uint8_t*)0x7fff001feff2 = t1133;
    *(uint8_t*)0x7fff001feff1 = t1134;
    *(uint64_t*)0x7fff001feff0 = v12532;

    // 0x1803ecad5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803ecada;

    // 0x1803ecae2: call 0x18016f3ea
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x1803ecae7;

    // 0x18016f3ea: push r15
    *(uint8_t*)0x7fff001feff7 = t1135;
    *(uint8_t*)0x7fff001feff6 = t1136;
    *(uint8_t*)0x7fff001feff5 = t1137;
    *(uint8_t*)0x7fff001feff4 = t1138;
    *(uint8_t*)0x7fff001feff3 = t1139;
    *(uint8_t*)0x7fff001feff2 = t1140;
    *(uint8_t*)0x7fff001feff1 = t1141;
    *(uint64_t*)0x7fff001feff0 = v12723;

    // 0x18016f3ec: push r14
    *(uint8_t*)0x7fff001fefef = t1142;
    *(uint8_t*)0x7fff001fefee = t1143;
    *(uint8_t*)0x7fff001fefed = t1144;
    *(uint8_t*)0x7fff001fefec = t1145;
    *(uint8_t*)0x7fff001fefeb = t1146;
    *(uint8_t*)0x7fff001fefea = t1147;
    *(uint8_t*)0x7fff001fefe9 = t1148;
    *(uint64_t*)0x7fff001fefe8 = v12727;

    // 0x18016f3ee: push r13
    *(uint8_t*)0x7fff001fefe7 = t1149;
    *(uint8_t*)0x7fff001fefe6 = t1150;
    *(uint8_t*)0x7fff001fefe5 = t1151;
    *(uint8_t*)0x7fff001fefe4 = t1152;
    *(uint8_t*)0x7fff001fefe3 = t1153;
    *(uint8_t*)0x7fff001fefe2 = t1154;
    *(uint8_t*)0x7fff001fefe1 = t1155;
    *(uint64_t*)0x7fff001fefe0 = v12747;

    // 0x18016f3f0: push r12
    *(uint8_t*)0x7fff001fefdf = t1156;
    *(uint8_t*)0x7fff001fefde = t1157;
    *(uint8_t*)0x7fff001fefdd = t1158;
    *(uint8_t*)0x7fff001fefdc = t1159;
    *(uint8_t*)0x7fff001fefdb = t1160;
    *(uint8_t*)0x7fff001fefda = t1161;
    *(uint8_t*)0x7fff001fefd9 = t1162;
    *(uint64_t*)0x7fff001fefd8 = v12737;

    // 0x18016f3f2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1163;
    *(uint8_t*)0x7fff001fefd6 = t1164;
    *(uint8_t*)0x7fff001fefd5 = t1165;
    *(uint8_t*)0x7fff001fefd4 = t1166;
    *(uint8_t*)0x7fff001fefd3 = t1167;
    *(uint8_t*)0x7fff001fefd2 = t1168;
    *(uint8_t*)0x7fff001fefd1 = t1169;
    *(uint64_t*)0x7fff001fefd0 = v12743;

    // 0x18016f3f3: push rdi
    *(uint8_t*)0x7fff001fefcf = t1170;
    *(uint8_t*)0x7fff001fefce = t1171;
    *(uint8_t*)0x7fff001fefcd = t1172;
    *(uint8_t*)0x7fff001fefcc = t1173;
    *(uint8_t*)0x7fff001fefcb = t1174;
    *(uint8_t*)0x7fff001fefca = t1175;
    *(uint8_t*)0x7fff001fefc9 = t1176;
    *(uint64_t*)0x7fff001fefc8 = v12701;

    // 0x18016f3f4: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1177;
    *(uint8_t*)0x7fff001fefc6 = t1178;
    *(uint8_t*)0x7fff001fefc5 = t1179;
    *(uint8_t*)0x7fff001fefc4 = t1180;
    *(uint8_t*)0x7fff001fefc3 = t1181;
    *(uint8_t*)0x7fff001fefc2 = t1182;
    *(uint8_t*)0x7fff001fefc1 = t1183;
    *(uint64_t*)0x7fff001fefc0 = v12735;

    // 0x18016f424: cmp byte ptr [rdi + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18016f4b5: call r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x16;
    *(uint8_t*)0x7fff001fef99 = 0xf4;
    *(uint64_t*)0x7fff001fef98 = 0x18016f4b8;

    // 0xef5111dfd4318f5: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1184;
    *(uint8_t*)0xd583ebcd7baae251 = t1184;

    // 0xef5111dfd4318f7: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1185;
    *(uint8_t*)0xd583ebcd7baae251 = t1185;

    // 0xef5111dfd4318f9: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1186;
    *(uint8_t*)0xd583ebcd7baae251 = t1186;

    // 0xef5111dfd4318fb: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1187;
    *(uint8_t*)0xd583ebcd7baae251 = t1187;

    // 0xef5111dfd4318fd: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1188;
    *(uint8_t*)0xd583ebcd7baae251 = t1188;

    // 0xef5111dfd4318ff: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1189;
    *(uint8_t*)0xd583ebcd7baae251 = t1189;

    // 0xef5111dfd431901: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1190;
    *(uint8_t*)0xd583ebcd7baae251 = t1190;

    // 0xef5111dfd431903: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1191;
    *(uint8_t*)0xd583ebcd7baae251 = t1191;

    // 0xef5111dfd431905: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1192;
    *(uint8_t*)0xd583ebcd7baae251 = t1192;

    // 0xef5111dfd431907: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1193;
    *(uint8_t*)0xd583ebcd7baae251 = t1193;

    // 0xef5111dfd431909: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1194;
    *(uint8_t*)0xd583ebcd7baae251 = t1194;

    // 0xef5111dfd43190b: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1195;
    *(uint8_t*)0xd583ebcd7baae251 = t1195;

    // 0xef5111dfd43190d: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1196;
    *(uint8_t*)0xd583ebcd7baae251 = t1196;

    // 0xef5111dfd43190f: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1197;
    *(uint8_t*)0xd583ebcd7baae251 = t1197;

    // 0xef5111dfd431911: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1198;
    *(uint8_t*)0xd583ebcd7baae251 = t1198;

    // 0xef5111dfd431913: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1199;
    *(uint8_t*)0xd583ebcd7baae251 = t1199;

    // 0xef5111dfd431915: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1200;
    *(uint8_t*)0xd583ebcd7baae251 = t1200;

    // 0xef5111dfd431917: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1201;
    *(uint8_t*)0xd583ebcd7baae251 = t1201;

    // 0xef5111dfd431919: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1202;
    *(uint8_t*)0xd583ebcd7baae251 = t1202;

    // 0xef5111dfd43191b: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1203;
    *(uint8_t*)0xd583ebcd7baae251 = t1203;

    // 0xef5111dfd43191d: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1204;
    *(uint8_t*)0xd583ebcd7baae251 = t1204;

    // 0xef5111dfd43191f: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1205;
    *(uint8_t*)0xd583ebcd7baae251 = t1205;

    // 0xef5111dfd431921: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1206;
    *(uint8_t*)0xd583ebcd7baae251 = t1206;

    // 0xef5111dfd431923: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1207;
    *(uint8_t*)0xd583ebcd7baae251 = t1207;

    // 0xef5111dfd431925: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1208;
    *(uint8_t*)0xd583ebcd7baae251 = t1208;

    // 0xef5111dfd431927: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1209;
    *(uint8_t*)0xd583ebcd7baae251 = t1209;

    // 0xef5111dfd431929: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1210;
    *(uint8_t*)0xd583ebcd7baae251 = t1210;

    // 0xef5111dfd43192b: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1211;
    *(uint8_t*)0xd583ebcd7baae251 = t1211;

    // 0xef5111dfd43192d: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1212;
    *(uint8_t*)0xd583ebcd7baae251 = t1212;

    // 0xef5111dfd43192f: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1213;
    *(uint8_t*)0xd583ebcd7baae251 = t1213;

    // 0xef5111dfd431931: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1214;
    *(uint8_t*)0xd583ebcd7baae251 = t1214;

    // 0xef5111dfd431933: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1215;
    *(uint8_t*)0xd583ebcd7baae251 = t1215;

    // 0xef5111dfd431935: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1216;
    *(uint8_t*)0xd583ebcd7baae251 = t1216;

    // 0xef5111dfd431937: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1217;
    *(uint8_t*)0xd583ebcd7baae251 = t1217;

    // 0xef5111dfd431939: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1218;
    *(uint8_t*)0xd583ebcd7baae251 = t1218;

    // 0xef5111dfd43193b: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1219;
    *(uint8_t*)0xd583ebcd7baae251 = t1219;

    // 0xef5111dfd43193d: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1220;
    *(uint8_t*)0xd583ebcd7baae251 = t1220;

    // 0xef5111dfd43193f: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1221;
    *(uint8_t*)0xd583ebcd7baae251 = t1221;

    // 0xef5111dfd431941: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1222;
    *(uint8_t*)0xd583ebcd7baae251 = t1222;

    // 0xef5111dfd431943: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1223;
    *(uint8_t*)0xd583ebcd7baae251 = t1223;

    // 0xef5111dfd431945: add byte ptr [rax], al
    *(uint8_t*)0xd583ebcd7baae251 = t1224;
    *(uint8_t*)0xd583ebcd7baae251 = t1224;
```
