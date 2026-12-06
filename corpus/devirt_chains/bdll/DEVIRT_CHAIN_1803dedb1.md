# Devirtualized pseudocode — chain bdll_1803dedb1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dedb1` |
| seed | `0x71f489f0b16f0b93` |
| insns_emulated | `1502` |
| expected_insns | `1358` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1341 |
| raw mem_writes | 1608 |
| stmts after lifting | 2949 |
| constant-only writes before fold | 1457 |
| constant-only writes after fold  | 1457 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 789 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xb136be8887cf9bc6
   r13 = 0x276253ba043cb028
   rsp = 0x7fff001fef60
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2980 - v2794)
    t2 = (v3643 + v2057)
    t3 = (v4150 - v4127)
    t4 = (v4090 + v4152)
    t5 = (v4171 - v4100)
    t6 = (v4179 - v4203)
    t7 = (v4215 + v4225)
    t8 = (v4374 - v4104)
    t9 = (v4376 + v4367)
   t10 = (v4392 + v4384)
   t11 = (v5263 ^ v5261)
   t12 = (v5265 * v5261)
   t13 = (v5276 >> 0x3c)
   t14 = (v5285 >> 0x20)
   t15 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
   t16 = (v5294 ^ v5272)
   t17 = (v5310 ^ v5308)
   t18 = (v5312 * v5308)
   t19 = (v5323 >> 0x3c)
   t20 = (v5332 >> 0x20)
   t21 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
   t22 = (v5301 * v5261)
   t23 = (v5341 ^ v5319)
   t24 = (v5352 * v5308)
   t25 = (v5359 ^ v5348)
   t26 = (v5372 ^ v5370)
   t27 = (v5374 * v5370)
   t28 = (v5385 >> 0x3c)
   t29 = (v5394 >> 0x20)
   t30 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
   t31 = (v5410 ^ v5363)
   t32 = (v5403 ^ v5381)
   t33 = (v5419 * v5370)
   t34 = (v5426 ^ v5348)
   t35 = (v5437 ^ v5430)
   t36 = (v5439 | v5412)
   t37 = (v5455 ^ v5453)
   t38 = (v5457 * v5453)
   t39 = (v5468 >> 0x3c)
   t40 = (v5477 >> 0x20)
   t41 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
   t42 = (v5486 ^ v5464)
   t43 = (v5493 * v5453)
   t44 = (v5500 ^ v5348)
   t45 = (v5511 ^ v5504)
   t46 = (v5513 | v5446)
   t47 = concat(extract<63:8>(v5547), ((v5552 == 0) ? 0x1 : 0x0))
   t48 = -(v5556)
   t49 = (v5558 & v5566)
   t50 = (v5575 - v5259)
   t51 = (v5577 & v5566)
   t52 = (v5592 >> 0x28)
   t53 = zext<?>(v5609)
   t54 = zext<?>(v5626)
   t55 = zext<?>(v5635)
   t56 = zext<?>(v5644)
   t57 = zext<?>(v5652)
   t58 = (v5259 >> 0x3f)
   t59 = zext<?>(v5667)
   t60 = concat(extract<63:8>(v5668), (extract<7:0>(v5660) & extract<7:0>(v5652)))
   t61 = concat(extract<63:8>(v5668), ((extract<7:0>(v5660) & extract<7:0>(v5652)) ^ extract<7:0>(v5652)))
   t62 = concat(extract<63:8>(v5668), (((extract<7:0>(v5660) & extract<7:0>(v5652)) ^ extract<7:0>(v5652)) ^ 0x1))
   t63 = concat(extract<63:8>(v5668), ((((extract<7:0>(v5660) & extract<7:0>(v5652)) ^ extract<7:0>(v5652)) ^ 0x1) & ((v5552 == 0) ? 0x1 : 0x0)))
   t64 = concat(extract<63:8>(v5660), (extract<7:0>(v5660) & ((((extract<7:0>(v5660) & extract<7:0>(v5652)) ^ extract<7:0>(v5652)) ^ 0x1) & ((v5552 == 0) ? 0x1 : 0x0))))
   t65 = concat(extract<63:8>(v5660), ((extract<7:0>(v5660) & ((((extract<7:0>(v5660) & extract<7:0>(v5652)) ^ extract<7:0>(v5652)) ^ 0x1) & ((v5552 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v5660) & extract<7:0>(v5652)) ^ extract<7:0>(v5652)) ^ 0x1) & ((v5552 == 0) ? 0x1 : 0x0))))
   t66 = zext<?>(v5721)
   t67 = (v5539 * v5722)
   t68 = (v5684 - v5735)
   t69 = (v5751 + v5735)
   t70 = (v5799 + v5747)
   t71 = (v5830 ^ v5826)
   t72 = (v5832 * v5826)
   t73 = (v5843 >> 0x3c)
   t74 = (v5852 >> 0x20)
   t75 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
   t76 = (v5861 ^ v5839)
   t77 = (v5886 * v5826)
   t78 = (v5899 ^ v5897)
   t79 = (v5903 * v5897)
   t80 = (v5914 >> 0x3c)
   t81 = (v5923 >> 0x20)
   t82 = (v5925 >> (zext<64>(extract<7:0>(v5916)) & 0x3f))
   t83 = (v5932 ^ v5910)
   t84 = (v5939 * v5897)
   t85 = (v5946 ^ v5893)
   t86 = concat(0x0, ((v6024 == 0) ? 0x1 : 0x0))
   t87 = concat(extract<63:8>(v5585), ((v6024 == 1) ? 0x1 : 0x0))
   t88 = (v5901 ^ v6045)
   t89 = (v6049 * v6045)
   t90 = (v6060 >> 0x3c)
   t91 = (v6069 >> 0x20)
   t92 = (v6071 >> (zext<64>(extract<7:0>(v6062)) & 0x3f))
   t93 = (v6078 ^ v6056)
   t94 = (v6085 * v6045)
   t95 = (v6092 ^ v5893)
   t96 = concat(0x0, ((v6118 == 0) ? 0x1 : 0x0))
   t97 = concat(extract<63:8>(v5653), ((v6118 == 1) ? 0x1 : 0x0))
   t98 = (v6141 ^ v6139)
   t99 = (v6143 * v6139)
  t100 = (v6154 >> 0x3c)
  t101 = (v6163 >> 0x20)
  t102 = (v6165 >> (zext<64>(extract<7:0>(v6156)) & 0x3f))
  t103 = (v6172 ^ v6150)
  t104 = (v6179 * v6139)
  t105 = (v6186 ^ v5893)
  t106 = concat(0x0, ((v6212 == 0) ? 0x1 : 0x0))
  t107 = concat(0x0, ((v6212 == 1) ? 0x1 : 0x0))
  t108 = (v6235 ^ v6233)
  t109 = (v6237 * v6233)
  t110 = (v6248 >> 0x3c)
  t111 = (v6257 >> 0x20)
  t112 = (v6259 >> (zext<64>(extract<7:0>(v6250)) & 0x3f))
  t113 = (v6266 ^ v6244)
  t114 = (v6273 * v6233)
  t115 = (v6280 ^ v5893)
  t116 = (v6310 - v6302)
  t117 = (v6324 ^ v6320)
  t118 = (v6326 * v6320)
  t119 = (v6337 >> 0x3c)
  t120 = (v6346 >> 0x20)
  t121 = (v6348 >> (zext<64>(extract<7:0>(v6339)) & 0x3f))
  t122 = (v6362 + v6312)
  t123 = (v6355 ^ v6333)
  t124 = (v6372 * v6320)
  t125 = (v6385 ^ v6383)
  t126 = (v6387 * v6383)
  t127 = (v6398 >> 0x3c)
  t128 = (v6407 >> 0x20)
  t129 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
  t130 = (v6416 ^ v6394)
  t131 = (v6423 * v6383)
  t132 = concat(extract<63:8>(v5653), (((v6118 == 1) ? 0x1 : 0x0) & ((v6024 == 1) ? 0x1 : 0x0)))
  t133 = concat(extract<63:8>(v5653), ((((v6118 == 1) ? 0x1 : 0x0) & ((v6024 == 1) ? 0x1 : 0x0)) & ((v6212 == 1) ? 0x1 : 0x0)))
  t134 = zext<?>(v6449)
  t135 = zext<?>(v6452)
  t136 = (v6364 * v6453)
  t137 = (v6379 ^ v6430)
  t138 = concat(0x0, ((v6490 == 0) ? 0x1 : 0x0))
  t139 = (v6500 ^ v6498)
  t140 = (v6504 * v6498)
  t141 = (v6515 >> 0x3c)
  t142 = (v6524 >> 0x20)
  t143 = (v6526 >> (zext<64>(extract<7:0>(v6517)) & 0x3f))
  t144 = (v6533 ^ v6511)
  t145 = (v6540 * v6498)
  t146 = (v6547 ^ v6430)
  t147 = concat(extract<63:8>(v6322), ((v6566 == 0) ? 0x1 : 0x0))
  t148 = (v6576 ^ v6574)
  t149 = (v6578 * v6574)
  t150 = (v6589 >> 0x3c)
  t151 = (v6598 >> 0x20)
  t152 = (v6600 >> (zext<64>(extract<7:0>(v6591)) & 0x3f))
  t153 = (v6607 ^ v6585)
  t154 = (v6614 * v6574)
  t155 = (v6621 ^ v6430)
  t156 = concat(extract<63:8>(v6322), (((v6566 == 0) ? 0x1 : 0x0) | ((v6490 == 0) ? 0x1 : 0x0)))
  t157 = concat(extract<63:8>(v6502), ((v6647 == 0) ? 0x1 : 0x0))
  t158 = (v6471 + v6302)
  t159 = (v6667 ^ v6663)
  t160 = (v6669 * v6663)
  t161 = (v6680 >> 0x3c)
  t162 = (v6689 >> 0x20)
  t163 = (v6691 >> (zext<64>(extract<7:0>(v6682)) & 0x3f))
  t164 = (v6707 ^ v6705)
  t165 = (v6709 * v6705)
  t166 = (v6720 >> 0x3c)
  t167 = (v6729 >> 0x20)
  t168 = (v6731 >> (zext<64>(extract<7:0>(v6722)) & 0x3f))
  t169 = (v6698 ^ v6676)
  t170 = (v6745 * v6663)
  t171 = (v6738 ^ v6716)
  t172 = (v6756 * v6705)
  t173 = concat(extract<63:8>(v6322), ((((v6566 == 0) ? 0x1 : 0x0) | ((v6490 == 0) ? 0x1 : 0x0)) | ((v6647 == 0) ? 0x1 : 0x0)))
  t174 = zext<?>(v6775)
  t175 = zext<?>(v6780)
  t176 = concat(extract<63:8>(v6799), (v5720 & 0x1))
  t177 = zext<?>(v6809)
  t178 = (v6810 | v6781)
  t179 = (v6830 - v6655)
  t180 = (v6832 * v6823)
  t181 = (v6752 ^ v6763)
  t182 = (v6862 ^ v6855)
  t183 = concat(extract<63:8>(v6781), ((v6869 == 0) ? 0x1 : 0x0))
  t184 = (v6890 ^ v6888)
  t185 = (v6892 * v6888)
  t186 = (v6903 >> 0x3c)
  t187 = (v6912 >> 0x20)
  t188 = (v6914 >> (zext<64>(extract<7:0>(v6905)) & 0x3f))
  t189 = (v6921 ^ v6899)
  t190 = (v6928 * v6888)
  t191 = (v6935 ^ v6763)
  t192 = (v6946 ^ v6939)
  t193 = concat(extract<63:8>(v6322), ((v6953 == 0) ? 0x1 : 0x0))
  t194 = (v6665 ^ v6972)
  t195 = (v6974 * v6972)
  t196 = (v6985 >> 0x3c)
  t197 = (v6994 >> 0x20)
  t198 = (v6996 >> (zext<64>(extract<7:0>(v6987)) & 0x3f))
  t199 = (v7003 ^ v6981)
  t200 = (v7010 * v6972)
  t201 = (v7017 ^ v6763)
  t202 = concat(extract<63:8>(v6322), (((v6953 == 0) ? 0x1 : 0x0) | ((v6869 == 0) ? 0x1 : 0x0)))
  t203 = concat(0x0, ((v7050 == 1) ? 0x1 : 0x0))
  t204 = concat(extract<63:8>(v7021), ((v7050 == 0) ? 0x1 : 0x0))
  t205 = (v7086 - v6655)
  t206 = (v7088 - v6840)
  t207 = concat(extract<63:8>(v6322), ((((v6953 == 0) ? 0x1 : 0x0) | ((v6869 == 0) ? 0x1 : 0x0)) | ((v7050 == 0) ? 0x1 : 0x0)))
  t208 = concat(extract<63:8>(v6322), (((((v6953 == 0) ? 0x1 : 0x0) | ((v6869 == 0) ? 0x1 : 0x0)) | ((v7050 == 0) ? 0x1 : 0x0)) & 0x1))
  t209 = zext<?>(v7179)
  t210 = (v7096 * v7180)
  t211 = (v7155 - v6655)
  t212 = (v7199 - v6840)
  t213 = (v7207 - v7182)
  t214 = (v7223 + v7215)
  t215 = (v6655 + v3766)
  t216 = (v7233 + v6840)
  t217 = (v7241 + v7182)
  t218 = (v7257 + v7249)
  t219 = (v7259 + v7276)
  t220 = (v7323 - v7325)
  t221 = (v7327 + v7314)
  t222 = (v7343 + v7335)
  t223 = (v7355 + v7325)
  t224 = (v7361 - v7367)
  t225 = (v7377 + v7369)
  t226 = (v7397 - v7325)
  t227 = (v7379 * v7424)
  t228 = (v7367 + v7426)
  t229 = (v7416 - v7355)
  t230 = (v7355 + v7426)
  t231 = (v7438 - v7426)
  t232 = -(v7446)
  t233 = (v6823 * v7456)
  t234 = (v7430 + v7464)
  t235 = (v7448 - v7464)
  t236 = (v7456 - v7464)
  t237 = (v7476 * v7186)
  t238 = (v7468 + v7492)
  t239 = (v7484 - v7492)
  t240 = (v7512 + v7496)
  t241 = (v7533 - v7526)
  t242 = (v7535 + v7543)
  t243 = (v7553 + v7526)
  t244 = (v7567 - v7557)
  t245 = (v7582 + v7574)
  t246 = (v7592 | v7353)
  t247 = (v7584 * v7594)
  t248 = (v7607 * v7605)
  t249 = (v7557 + v7601)
  t250 = (v7543 - v7613)
  t251 = (v7609 + v7615)
  t252 = (v7605 * v2794)
  t253 = (v7631 + v7615)
  t254 = (v7623 * v6781)
  t255 = (v7635 - v7643)
  t256 = (v7647 * v6810)
  t257 = (v7661 - v7557)
  t258 = (v7668 - v7601)
  t259 = (v7676 - v7643)
  t260 = (v7684 - v7655)
  t261 = (v7700 + v7692)
  t262 = (v7832 - v7557)
  t263 = (v7839 - v7601)
  t264 = (v7702 * v7855)
  t265 = (v7847 - v7643)
  t266 = (v7861 - v7655)
  t267 = (v7869 - v7857)
  t268 = (v7885 + v7877)
  t269 = (v7643 + v7613)
  t270 = (v7895 + v7655)
  t271 = (v7903 + v7857)
  t272 = (v7919 + v7911)
  t273 = (v7921 + v7929)
  t274 = (v7943 * v7945)
  t275 = (v7959 * v7957)
  t276 = (v7961 + v7947)
  t277 = (v7953 * v7941)
  t278 = (v7977 * v7945)
  t279 = (v7979 + v7973)
  t280 = (v8008 + v7994)
  t281 = (v8030 + v7994)
  t282 = (v8034 - v8024)
  t283 = (v8050 + v8042)
  t284 = (v7945 * v7957)
  t285 = (v7973 - v8024)
  t286 = (v8064 + v8060)
  t287 = (v8052 * v8089)
  t288 = (v8072 - v8091)
  t289 = (v8095 * v6823)
  t290 = (v8082 + v7994)
  t291 = (v8107 - v8024)
  t292 = (v8115 - v8091)
  t293 = (v8123 - v8103)
  t294 = (v8139 + v8131)
  t295 = (v7994 + v3872)
  t296 = (v8149 - v8024)
  t297 = (v8024 + v7965)
  t298 = (v8157 - v8091)
  t299 = (v8165 + v8091)
  t300 = (v8173 - v8103)
  t301 = (v8181 + v8103)
  t302 = (v8141 * v7855)
  t303 = (v8189 - v8205)
  t304 = (v8197 + v8205)
  t305 = (v8217 + v8227)
  t306 = (v8239 + v4152)
  t307 = (v8256 | v6864)
  t308 = concat(0x0, ((v8263 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v8317)
  t310 = (v8325 | v8225)
  t311 = (v8332 * v8241)
  t312 = (v8339 + v7397)
  t313 = (v8364 - v8370)
  t314 = (v8372 + v7987)
  t315 = (v8380 + v8388)
  t316 = (v8366 - v8370)
  t317 = (v8402 - v8398)
  t318 = (v8418 + v8410)
  t319 = (v8420 * v8089)
  t320 = (v8430 + v8398)
  t321 = (v8442 | v6026)
  t322 = (v8451 | v8444)
  t323 = (v8469 - v8471)
  t324 = (v8473 * v8481)
  t325 = (v8489 - v8471)
  t326 = (v8491 - v8483)
  t327 = (v8499 * v8507)
  t328 = (v8509 + v8483)
  t329 = (v8467 * v8521)
  t330 = (v8487 * v8521)
  t331 = (v8531 | v7180)
  t332 = (v8460 | v8481)
  t333 = (v8540 | v8533)
  t334 = (v8558 | v8428)
  t335 = (v8471 + v8513)
  t336 = -(v8513)
  t337 = (v8591 * v8533)
  t338 = (v8607 * v8565)
  t339 = (v8603 - v8609)
  t340 = (v8523 + v8613)
  t341 = (v8621 * v8481)
  t342 = (v8527 + v8613)
  t343 = (v8644 - v8629)
  t344 = (v8652 * v8507)
  t345 = (v8664 - v8629)
  t346 = (v8672 - v8660)
  t347 = (v8680 * v8533)
  t348 = (v8533 | v8481)
  t349 = (v8701 + v8434)
  t350 = -(v8434)
  t351 = (v8719 | v8507)
  t352 = (v8721 * v8711)
  t353 = (v8728 + v8703)
  t354 = (v8753 | v8507)
  t355 = (v8764 * v8755)
  t356 = (v8781 + v8766)
  t357 = (v8783 * v3859)
  t358 = (v8824 | v6453)
  t359 = (v8831 | v8694)
  t360 = (v8694 | v8565)
  t361 = (v8845 | v8762)
  t362 = (v8862 * v8854)
  t363 = (v8894 * v8755)
  t364 = (v8900 + v8896)
  t365 = (v8902 * v3885)
  t366 = (v8599 + v8572)
  t367 = (v8933 + v8609)
  t368 = (v8935 + v8688)
  t369 = (v8953 + v8951)
  t370 = (v8955 + v8690)
  t371 = (v8977 + v3647)
  t372 = (v8838 | v8762)
  t373 = (v8987 * v8979)
  t374 = concat(extract<63:8>(v8755), ((v6212 == 1) ? 0x1 : 0x0))
  t375 = concat(extract<63:8>(v8755), (((v6212 == 1) ? 0x1 : 0x0) & ((v6024 == 1) ? 0x1 : 0x0)))
  t376 = concat(extract<63:8>(v8755), ((((v6212 == 1) ? 0x1 : 0x0) & ((v6024 == 1) ? 0x1 : 0x0)) & ((v6118 == 1) ? 0x1 : 0x0)))
  t377 = zext<?>(v9055)
  t378 = zext<?>(v9058)
  t379 = concat(extract<63:8>(v8755), ((v6647 == 0) ? 0x1 : 0x0))
  t380 = concat(extract<63:8>(v8755), (((v6647 == 0) ? 0x1 : 0x0) | ((v6490 == 0) ? 0x1 : 0x0)))
  t381 = concat(extract<63:8>(v8755), ((((v6647 == 0) ? 0x1 : 0x0) | ((v6490 == 0) ? 0x1 : 0x0)) | ((v6566 == 0) ? 0x1 : 0x0)))
  t382 = concat(extract<63:8>(v8755), (((((v6647 == 0) ? 0x1 : 0x0) | ((v6490 == 0) ? 0x1 : 0x0)) | ((v6566 == 0) ? 0x1 : 0x0)) & 0x1))
  t383 = zext<?>(v9091)
  t384 = zext<?>(v9096)
  t385 = concat(0x0, (0x1 | (((((v6647 == 0) ? 0x1 : 0x0) | ((v6490 == 0) ? 0x1 : 0x0)) | ((v6566 == 0) ? 0x1 : 0x0)) & 0x1)))
  t386 = zext<?>(v9114)
  t387 = (v9115 | v9059)
  t388 = (v9117 | v9097)
  t389 = concat(0x0, ((v6953 == 0) ? 0x1 : 0x0))
  t390 = concat(0x0, (((v6953 == 0) ? 0x1 : 0x0) | ((v7050 == 0) ? 0x1 : 0x0)))
  t391 = concat(0x0, ((((v6953 == 0) ? 0x1 : 0x0) | ((v7050 == 0) ? 0x1 : 0x0)) | ((v6869 == 0) ? 0x1 : 0x0)))
  t392 = concat(0x0, (((((v6953 == 0) ? 0x1 : 0x0) | ((v7050 == 0) ? 0x1 : 0x0)) | ((v6869 == 0) ? 0x1 : 0x0)) & 0x1))
  t393 = zext<?>(v9164)
  t394 = zext<?>(v9219)
  t395 = (v9447 * v8755)
  t396 = (v9453 + v9449)
  t397 = (v9494 - v9490)
  t398 = (v9504 + v9496)
  t399 = (v9506 * v9514)
  t400 = (v9516 + v9490)
  t401 = (v9528 - v9520)
  t402 = (v9520 + v3766)
  t403 = (v9546 + v9538)
  t404 = (v9530 * v9556)
  t405 = (v9548 + v9558)
  t406 = (v9617 * v9514)
  t407 = (v9607 - v9625)
  t408 = (v9637 + v9629)
  t409 = (v9639 * v9556)
  t410 = (v9629 - v9647)
  t411 = (v9659 + v9651)
  t412 = (v9661 * v7180)
  t413 = (v9651 - v9669)
  t414 = (v9681 + v9673)
  t415 = (v9703 + v9625)
  t416 = (v9711 + v9647)
  t417 = (v9719 + v9669)
  t418 = (v9727 + v9691)
  t419 = (v9735 + v7291)
  t420 = (v9751 + v9743)
  t421 = (v9992 * v9990)
  t422 = (v9998 >> 0x20)
  t423 = (v10007 >> 0x3c)
  t424 = (v10000 >> (zext<64>(extract<7:0>(v10009)) & 0x3f))
  t425 = (v10016 ^ v9994)
  t426 = (v10023 * v9990)
  t427 = (v10030 ^ v9982)
  t428 = (v10041 * v10034)
  t429 = -(v10043)
  t430 = (v10059 * v10034)
  t431 = -(v10061)
  t432 = (v9988 * v10034)
  t433 = -(v10077)
  t434 = (v10093 * v10034)
  t435 = (v10099 ^ v9982)
  t436 = (v10101 ^ v10095)
  t437 = (v9986 * v10034)
  t438 = (v10119 - v10115)
  t439 = (v10196 * v10194)
  t440 = (v10202 >> 0x20)
  t441 = (v10211 >> 0x3c)
  t442 = (v10204 >> (zext<64>(extract<7:0>(v10213)) & 0x3f))
  t443 = (v10220 ^ v10198)
  t444 = (v10227 * v10194)
  t445 = (v10234 ^ v10140)
  t446 = (v10245 * v10238)
  t447 = (v10251 ^ v10247)
  t448 = (v10260 * v10238)
  t449 = (v10266 ^ v10262)
  t450 = (v10275 * v10238)
  t451 = (v10281 ^ v10277)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2050)
  t460 = extract<55:48>(v2050)
  t461 = extract<47:40>(v2050)
  t462 = extract<39:32>(v2050)
  t463 = extract<31:24>(v2050)
  t464 = extract<23:16>(v2050)
  t465 = extract<15:8>(v2050)
  t466 = extract<63:56>(v2056)
  t467 = extract<55:48>(v2056)
  t468 = extract<47:40>(v2056)
  t469 = extract<39:32>(v2056)
  t470 = extract<31:24>(v2056)
  t471 = extract<23:16>(v2056)
  t472 = extract<15:8>(v2056)
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v2055)
  t488 = extract<55:48>(v2055)
  t489 = extract<47:40>(v2055)
  t490 = extract<39:32>(v2055)
  t491 = extract<31:24>(v2055)
  t492 = extract<23:16>(v2055)
  t493 = extract<15:8>(v2055)
  t494 = extract<63:56>(v2054)
  t495 = extract<55:48>(v2054)
  t496 = extract<47:40>(v2054)
  t497 = extract<39:32>(v2054)
  t498 = extract<31:24>(v2054)
  t499 = extract<23:16>(v2054)
  t500 = extract<15:8>(v2054)
  t501 = extract<63:56>(v2051)
  t502 = extract<55:48>(v2051)
  t503 = extract<47:40>(v2051)
  t504 = extract<39:32>(v2051)
  t505 = extract<31:24>(v2051)
  t506 = extract<23:16>(v2051)
  t507 = extract<15:8>(v2051)
  t508 = extract<63:56>(v2247)
  t509 = extract<55:48>(v2247)
  t510 = extract<47:40>(v2247)
  t511 = extract<39:32>(v2247)
  t512 = extract<31:24>(v2247)
  t513 = extract<23:16>(v2247)
  t514 = extract<15:8>(v2247)
  t515 = extract<63:56>(v2058)
  t516 = extract<55:48>(v2058)
  t517 = extract<47:40>(v2058)
  t518 = extract<39:32>(v2058)
  t519 = extract<31:24>(v2058)
  t520 = extract<23:16>(v2058)
  t521 = extract<15:8>(v2058)
  t522 = extract<63:56>(v2053)
  t523 = extract<55:48>(v2053)
  t524 = extract<47:40>(v2053)
  t525 = extract<39:32>(v2053)
  t526 = extract<31:24>(v2053)
  t527 = extract<23:16>(v2053)
  t528 = extract<15:8>(v2053)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = extract<63:56>(v2794)
  t537 = extract<55:48>(v2794)
  t538 = extract<47:40>(v2794)
  t539 = extract<39:32>(v2794)
  t540 = extract<31:24>(v2794)
  t541 = extract<23:16>(v2794)
  t542 = extract<15:8>(v2794)
  t543 = extract<63:56>(v2990)
  t544 = extract<55:48>(v2990)
  t545 = extract<47:40>(v2990)
  t546 = extract<39:32>(v2990)
  t547 = extract<31:24>(v2990)
  t548 = extract<23:16>(v2990)
  t549 = extract<15:8>(v2990)
  t550 = extract<63:56>(v3647)
  t551 = extract<55:48>(v3647)
  t552 = extract<47:40>(v3647)
  t553 = extract<39:32>(v3647)
  t554 = extract<31:24>(v3647)
  t555 = extract<23:16>(v3647)
  t556 = extract<15:8>(v3647)
  t557 = extract<63:56>(v3779)
  t558 = extract<55:48>(v3779)
  t559 = extract<47:40>(v3779)
  t560 = extract<39:32>(v3779)
  t561 = extract<31:24>(v3779)
  t562 = extract<23:16>(v3779)
  t563 = extract<15:8>(v3779)
  t564 = extract<63:56>(v3792)
  t565 = extract<55:48>(v3792)
  t566 = extract<47:40>(v3792)
  t567 = extract<39:32>(v3792)
  t568 = extract<31:24>(v3792)
  t569 = extract<23:16>(v3792)
  t570 = extract<15:8>(v3792)
  t571 = extract<63:56>(v3818)
  t572 = extract<55:48>(v3818)
  t573 = extract<47:40>(v3818)
  t574 = extract<39:32>(v3818)
  t575 = extract<31:24>(v3818)
  t576 = extract<23:16>(v3818)
  t577 = extract<15:8>(v3818)
  t578 = extract<63:56>(v3831)
  t579 = extract<55:48>(v3831)
  t580 = extract<47:40>(v3831)
  t581 = extract<39:32>(v3831)
  t582 = extract<31:24>(v3831)
  t583 = extract<23:16>(v3831)
  t584 = extract<15:8>(v3831)
  t585 = extract<63:56>(v3844)
  t586 = extract<55:48>(v3844)
  t587 = extract<47:40>(v3844)
  t588 = extract<39:32>(v3844)
  t589 = extract<31:24>(v3844)
  t590 = extract<23:16>(v3844)
  t591 = extract<15:8>(v3844)
  t592 = extract<63:56>(v3859)
  t593 = extract<55:48>(v3859)
  t594 = extract<47:40>(v3859)
  t595 = extract<39:32>(v3859)
  t596 = extract<31:24>(v3859)
  t597 = extract<23:16>(v3859)
  t598 = extract<15:8>(v3859)
  t599 = extract<63:56>(v3872)
  t600 = extract<55:48>(v3872)
  t601 = extract<47:40>(v3872)
  t602 = extract<39:32>(v3872)
  t603 = extract<31:24>(v3872)
  t604 = extract<23:16>(v3872)
  t605 = extract<15:8>(v3872)
  t606 = extract<63:56>(v3885)
  t607 = extract<55:48>(v3885)
  t608 = extract<47:40>(v3885)
  t609 = extract<39:32>(v3885)
  t610 = extract<31:24>(v3885)
  t611 = extract<23:16>(v3885)
  t612 = extract<15:8>(v3885)
  t613 = extract<63:56>(v3898)
  t614 = extract<55:48>(v3898)
  t615 = extract<47:40>(v3898)
  t616 = extract<39:32>(v3898)
  t617 = extract<31:24>(v3898)
  t618 = extract<23:16>(v3898)
  t619 = extract<15:8>(v3898)
  t620 = extract<63:56>(v4152)
  t621 = extract<55:48>(v4152)
  t622 = extract<47:40>(v4152)
  t623 = extract<39:32>(v4152)
  t624 = extract<31:24>(v4152)
  t625 = extract<23:16>(v4152)
  t626 = extract<15:8>(v4152)
  t627 = extract<63:56>(v5180)
  t628 = extract<55:48>(v5180)
  t629 = extract<47:40>(v5180)
  t630 = extract<39:32>(v5180)
  t631 = extract<31:24>(v5180)
  t632 = extract<23:16>(v5180)
  t633 = extract<15:8>(v5180)
  t634 = (v5568 - 0x1)
  t635 = (extract<31:0>(v5594) - (0xffffffff + zext<?>(v5603)))
  t636 = (v5585 - 0x8)
  t637 = (v5609 - zext<?>(v5620))
  t638 = -(v5626)
  t639 = (v5635 >> 0x17)
  t640 = (v5644 & 0x1)
  t641 = extract<31:0>(v5660)
  t642 = ((extract<7:0>(v5660) & ((((extract<7:0>(v5660) & extract<7:0>(v5652)) ^ extract<7:0>(v5652)) ^ 0x1) & ((v5552 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v5660) & extract<7:0>(v5652)) ^ extract<7:0>(v5652)) ^ 0x1) & ((v5552 == 0) ? 0x1 : 0x0)))
  t643 = zext<?>(v5720)
  t644 = extract<63:56>(v5722)
  t645 = extract<55:48>(v5722)
  t646 = extract<47:40>(v5722)
  t647 = extract<39:32>(v5722)
  t648 = extract<31:24>(v5721)
  t649 = extract<23:16>(v5721)
  t650 = extract<15:8>(v5721)
  t651 = (v6002 - v6009)
  t652 = (v6096 - v6103)
  t653 = ((v6118 == 1) ? 0x1 : 0x0)
  t654 = (v6190 - v6197)
  t655 = ((v6212 == 1) ? 0x1 : 0x0)
  t656 = extract<63:56>(v6284)
  t657 = extract<55:48>(v6284)
  t658 = extract<47:40>(v6284)
  t659 = extract<39:32>(v6284)
  t660 = extract<31:24>(v6284)
  t661 = extract<23:16>(v6284)
  t662 = extract<15:8>(v6284)
  t663 = ((((v6118 == 1) ? 0x1 : 0x0) & ((v6024 == 1) ? 0x1 : 0x0)) & ((v6212 == 1) ? 0x1 : 0x0))
  t664 = zext<?>(v6448)
  t665 = (v6449 & 0x1)
  t666 = extract<63:56>(v6453)
  t667 = extract<55:48>(v6453)
  t668 = extract<47:40>(v6453)
  t669 = extract<39:32>(v6453)
  t670 = extract<31:24>(v6452)
  t671 = extract<23:16>(v6452)
  t672 = extract<15:8>(v6452)
  t673 = (v6475 - v6482)
  t674 = ((v6490 == 0) ? 0x1 : 0x0)
  t675 = (v6551 - v6558)
  t676 = ((v6566 == 0) ? 0x1 : 0x0)
  t677 = (v6625 - v6639)
  t678 = ((v6647 == 0) ? 0x1 : 0x0)
  t679 = ((((v6566 == 0) ? 0x1 : 0x0) | ((v6490 == 0) ? 0x1 : 0x0)) | ((v6647 == 0) ? 0x1 : 0x0))
  t680 = zext<?>(v6774)
  t681 = (v6775 & 0x1)
  t682 = extract<63:56>(v6781)
  t683 = extract<55:48>(v6781)
  t684 = extract<47:40>(v6781)
  t685 = extract<39:32>(v6781)
  t686 = extract<31:24>(v6780)
  t687 = extract<23:16>(v6780)
  t688 = extract<15:8>(v6780)
  t689 = (v5720 & 0x1)
  t690 = zext<?>(v6808)
  t691 = extract<63:56>(v6810)
  t692 = extract<55:48>(v6810)
  t693 = extract<47:40>(v6810)
  t694 = extract<39:32>(v6810)
  t695 = extract<31:24>(v6809)
  t696 = extract<23:16>(v6809)
  t697 = extract<15:8>(v6809)
  t698 = extract<63:56>(v6823)
  t699 = extract<55:48>(v6823)
  t700 = extract<47:40>(v6823)
  t701 = extract<39:32>(v6823)
  t702 = extract<31:24>(v6823)
  t703 = extract<23:16>(v6823)
  t704 = extract<15:8>(v6823)
  t705 = extract<63:56>(v6864)
  t706 = extract<55:48>(v6864)
  t707 = extract<47:40>(v6864)
  t708 = extract<39:32>(v6864)
  t709 = extract<31:24>(v6864)
  t710 = extract<23:16>(v6864)
  t711 = extract<15:8>(v6864)
  t712 = ((v6869 == 0) ? 0x1 : 0x0)
  t713 = extract<63:56>(v6948)
  t714 = extract<55:48>(v6948)
  t715 = extract<47:40>(v6948)
  t716 = extract<39:32>(v6948)
  t717 = extract<31:24>(v6948)
  t718 = extract<23:16>(v6948)
  t719 = extract<15:8>(v6948)
  t720 = ((v6953 == 0) ? 0x1 : 0x0)
  t721 = (v7021 - v7035)
  t722 = extract<63:56>(v7054)
  t723 = extract<55:48>(v7054)
  t724 = extract<47:40>(v7054)
  t725 = extract<39:32>(v7054)
  t726 = extract<31:24>(v7054)
  t727 = extract<23:16>(v7054)
  t728 = extract<15:8>(v7054)
  t729 = ((v7050 == 0) ? 0x1 : 0x0)
  t730 = (((((v6953 == 0) ? 0x1 : 0x0) | ((v6869 == 0) ? 0x1 : 0x0)) | ((v7050 == 0) ? 0x1 : 0x0)) & 0x1)
  t731 = zext<?>(v7178)
  t732 = extract<63:56>(v7180)
  t733 = extract<55:48>(v7180)
  t734 = extract<47:40>(v7180)
  t735 = extract<39:32>(v7180)
  t736 = extract<31:24>(v7179)
  t737 = extract<23:16>(v7179)
  t738 = extract<15:8>(v7179)
  t739 = extract<63:56>(v7291)
  t740 = extract<55:48>(v7291)
  t741 = extract<47:40>(v7291)
  t742 = extract<39:32>(v7291)
  t743 = extract<31:24>(v7291)
  t744 = extract<23:16>(v7291)
  t745 = extract<15:8>(v7291)
  t746 = extract<63:56>(v8267)
  t747 = extract<55:48>(v8267)
  t748 = extract<47:40>(v8267)
  t749 = extract<39:32>(v8267)
  t750 = extract<31:24>(v8267)
  t751 = extract<23:16>(v8267)
  t752 = extract<15:8>(v8267)
  t753 = extract<63:56>(v7516)
  t754 = extract<55:48>(v7516)
  t755 = extract<47:40>(v7516)
  t756 = extract<39:32>(v7516)
  t757 = extract<31:24>(v7516)
  t758 = extract<23:16>(v7516)
  t759 = extract<15:8>(v7516)
  t760 = extract<63:56>(v7933)
  t761 = extract<55:48>(v7933)
  t762 = extract<47:40>(v7933)
  t763 = extract<39:32>(v7933)
  t764 = extract<31:24>(v7933)
  t765 = extract<23:16>(v7933)
  t766 = extract<15:8>(v7933)
  t767 = extract<63:56>(v8231)
  t768 = extract<55:48>(v8231)
  t769 = extract<47:40>(v8231)
  t770 = extract<39:32>(v8231)
  t771 = extract<31:24>(v8231)
  t772 = extract<23:16>(v8231)
  t773 = extract<15:8>(v8231)
  t774 = (extract<31:0>(v8315) & extract<31:0>(v8313))
  t775 = extract<63:56>(v8343)
  t776 = extract<55:48>(v8343)
  t777 = extract<47:40>(v8343)
  t778 = extract<39:32>(v8343)
  t779 = extract<31:24>(v8343)
  t780 = extract<23:16>(v8343)
  t781 = extract<15:8>(v8343)
  t782 = extract<63:56>(v8572)
  t783 = extract<55:48>(v8572)
  t784 = extract<47:40>(v8572)
  t785 = extract<39:32>(v8572)
  t786 = extract<31:24>(v8572)
  t787 = extract<23:16>(v8572)
  t788 = extract<15:8>(v8572)
  t789 = extract<63:56>(v8629)
  t790 = extract<55:48>(v8629)
  t791 = extract<47:40>(v8629)
  t792 = extract<39:32>(v8629)
  t793 = extract<31:24>(v8629)
  t794 = extract<23:16>(v8629)
  t795 = extract<15:8>(v8629)
  t796 = extract<63:56>(v8732)
  t797 = extract<55:48>(v8732)
  t798 = extract<47:40>(v8732)
  t799 = extract<39:32>(v8732)
  t800 = extract<31:24>(v8732)
  t801 = extract<23:16>(v8732)
  t802 = extract<15:8>(v8732)
  t803 = extract<63:56>(v8755)
  t804 = extract<55:48>(v8755)
  t805 = extract<47:40>(v8755)
  t806 = extract<39:32>(v8755)
  t807 = extract<31:24>(v8755)
  t808 = extract<23:16>(v8755)
  t809 = extract<15:8>(v8755)
  t810 = extract<63:56>(v8791)
  t811 = extract<55:48>(v8791)
  t812 = extract<47:40>(v8791)
  t813 = extract<39:32>(v8791)
  t814 = extract<31:24>(v8791)
  t815 = extract<23:16>(v8791)
  t816 = extract<15:8>(v8791)
  t817 = extract<63:56>(v8873)
  t818 = extract<55:48>(v8873)
  t819 = extract<47:40>(v8873)
  t820 = extract<39:32>(v8873)
  t821 = extract<31:24>(v8873)
  t822 = extract<23:16>(v8873)
  t823 = extract<15:8>(v8873)
  t824 = extract<63:56>(v8910)
  t825 = extract<55:48>(v8910)
  t826 = extract<47:40>(v8910)
  t827 = extract<39:32>(v8910)
  t828 = extract<31:24>(v8910)
  t829 = extract<23:16>(v8910)
  t830 = extract<15:8>(v8910)
  t831 = ((((v6212 == 1) ? 0x1 : 0x0) & ((v6024 == 1) ? 0x1 : 0x0)) & ((v6118 == 1) ? 0x1 : 0x0))
  t832 = zext<?>(v9054)
  t833 = (v9055 & 0x1)
  t834 = extract<31:0>(v9084)
  t835 = (v5721 & 0x1)
  t836 = (0x1 | (((((v6647 == 0) ? 0x1 : 0x0) | ((v6490 == 0) ? 0x1 : 0x0)) | ((v6566 == 0) ? 0x1 : 0x0)) & 0x1))
  t837 = zext<?>(v9113)
  t838 = extract<31:0>(v9157)
  t839 = extract<63:56>(v8925)
  t840 = extract<55:48>(v8925)
  t841 = extract<47:40>(v8925)
  t842 = extract<39:32>(v8925)
  t843 = extract<31:24>(v8925)
  t844 = extract<23:16>(v8925)
  t845 = extract<15:8>(v8925)
  t846 = (((((v6953 == 0) ? 0x1 : 0x0) | ((v7050 == 0) ? 0x1 : 0x0)) | ((v6869 == 0) ? 0x1 : 0x0)) & 0x1)
  t847 = zext<?>(v9218)
  t848 = extract<63:56>(v8963)
  t849 = extract<55:48>(v8963)
  t850 = extract<47:40>(v8963)
  t851 = extract<39:32>(v8963)
  t852 = extract<31:24>(v8963)
  t853 = extract<23:16>(v8963)
  t854 = extract<15:8>(v8963)
  t855 = extract<63:56>(v9008)
  t856 = extract<55:48>(v9008)
  t857 = extract<47:40>(v9008)
  t858 = extract<39:32>(v9008)
  t859 = extract<31:24>(v9008)
  t860 = extract<23:16>(v9008)
  t861 = extract<15:8>(v9008)
  t862 = extract<63:56>(v9562)
  t863 = extract<55:48>(v9562)
  t864 = extract<47:40>(v9562)
  t865 = extract<39:32>(v9562)
  t866 = extract<31:24>(v9562)
  t867 = extract<23:16>(v9562)
  t868 = extract<15:8>(v9562)
  t869 = extract<63:56>(v9811)
  t870 = extract<55:48>(v9811)
  t871 = extract<47:40>(v9811)
  t872 = extract<39:32>(v9811)
  t873 = extract<31:24>(v9811)
  t874 = extract<23:16>(v9811)
  t875 = extract<15:8>(v9811)
  t876 = extract<63:56>(v9815)
  t877 = extract<55:48>(v9815)
  t878 = extract<47:40>(v9815)
  t879 = extract<39:32>(v9815)
  t880 = extract<31:24>(v9815)
  t881 = extract<23:16>(v9815)
  t882 = extract<15:8>(v9815)
  t883 = extract<63:56>(v9835)
  t884 = extract<55:48>(v9835)
  t885 = extract<47:40>(v9835)
  t886 = extract<39:32>(v9835)
  t887 = extract<31:24>(v9835)
  t888 = extract<23:16>(v9835)
  t889 = extract<15:8>(v9835)
  t890 = extract<63:56>(v9831)
  t891 = extract<55:48>(v9831)
  t892 = extract<47:40>(v9831)
  t893 = extract<39:32>(v9831)
  t894 = extract<31:24>(v9831)
  t895 = extract<23:16>(v9831)
  t896 = extract<15:8>(v9831)
  t897 = extract<63:56>(v9789)
  t898 = extract<55:48>(v9789)
  t899 = extract<47:40>(v9789)
  t900 = extract<39:32>(v9789)
  t901 = extract<31:24>(v9789)
  t902 = extract<23:16>(v9789)
  t903 = extract<15:8>(v9789)
  t904 = extract<63:56>(v9845)
  t905 = extract<55:48>(v9845)
  t906 = extract<47:40>(v9845)
  t907 = extract<39:32>(v9845)
  t908 = extract<31:24>(v9845)
  t909 = extract<23:16>(v9845)
  t910 = extract<15:8>(v9845)
  t911 = extract<63:56>(v9823)
  t912 = extract<55:48>(v9823)
  t913 = extract<47:40>(v9823)
  t914 = extract<39:32>(v9823)
  t915 = extract<31:24>(v9823)
  t916 = extract<23:16>(v9823)
  t917 = extract<15:8>(v9823)
  t918 = extract<63:56>(v9805)
  t919 = extract<55:48>(v9805)
  t920 = extract<47:40>(v9805)
  t921 = extract<39:32>(v9805)
  t922 = extract<31:24>(v9805)
  t923 = extract<23:16>(v9805)
  t924 = extract<15:8>(v9805)
  t925 = extract<63:56>(v10115)
  t926 = extract<55:48>(v10115)
  t927 = extract<47:40>(v10115)
  t928 = extract<39:32>(v10115)
  t929 = extract<31:24>(v10115)
  t930 = extract<23:16>(v10115)
  t931 = extract<15:8>(v10115)
  t932 = extract<63:56>(v10108)
  t933 = extract<55:48>(v10108)
  t934 = extract<47:40>(v10108)
  t935 = extract<39:32>(v10108)
  t936 = extract<31:24>(v10108)
  t937 = extract<23:16>(v10108)
  t938 = extract<15:8>(v10108)
  t939 = (v10268 & v10253)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815deaeb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807e8f33: mov rbp, rsp
    rbp = v2770;

    // 0x1807e8f3d: mov r8, r12
    r8 = v2673;

    // 0x1807e8f40: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1807e8f4f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1807e8fe6: sub r13, rsi
    r13 = t1;

    // 0x1807e8fe9: imul r13, rcx
    r13 = v2982;

    // 0x1807e9025: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807e9037: mov rdi, rax
    rdi = v3063;

    // 0x1807e903a: mov r12, rax
    r12 = v3063;

    // 0x1807e903d: xor rdi, rdx
    rdi = v3065;

    // 0x1807e9044: mov rcx, rdi
    rcx = v3078;

    // 0x1807e904b: mov rax, rdi
    rax = v3078;

    // 0x1807e9066: mov r10, r12
    r10 = v3069;

    // 0x1807e9069: xor r10, rdi
    r10 = v3118;

    // 0x1807e9070: mov rcx, r10
    rcx = v3129;

    // 0x1807e9077: mov rsi, r10
    rsi = v3129;

    // 0x1807e908b: mov r15, r12
    r15 = v3069;

    // 0x1807e908e: xor r15, r14
    r15 = v3158;

    // 0x1807e9095: mov rcx, r15
    rcx = v3169;

    // 0x1807e909c: mov rdx, r15
    rdx = v3169;

    // 0x1807e90be: mov r10, r12
    r10 = v3069;

    // 0x1807e90c1: xor r10, rdi
    r10 = v3220;

    // 0x1807e90c8: mov rcx, r10
    rcx = v3231;

    // 0x1807e90cf: mov r14, r10
    r14 = v3231;

    // 0x1807e9154: mov r13, rbx
    r13 = v3007;

    // 0x1807e9178: mov r15, r12
    r15 = v3069;

    // 0x1807e917f: mov rdx, r12
    rdx = v3069;

    // 0x1807e9182: xor rdx, rax
    rdx = v3459;

    // 0x1807e9189: mov rcx, rdx
    rcx = v3483;

    // 0x1807e9190: mov rdi, rdx
    rdi = v3483;

    // 0x1807e91a7: xor r15, r14
    r15 = v3519;

    // 0x1807e91ae: mov rcx, r15
    rcx = v3528;

    // 0x1807e91b5: mov rdx, r15
    rdx = v3528;

    // 0x1807e91da: mov r14, rax
    r14 = v3581;

    // 0x1807e922a: add rcx, qword ptr [r8 + 0x178]
    rcx = t2;

    // 0x1807e9238: mov r9, r11
    r9 = v3340;

    // 0x1807e9275: mov r14, rax
    r14 = v3724;

    // 0x1807e927f: imul rdx, rcx
    rdx = v3706;

    // 0x1807e928a: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3023;

    // 0x1807e9296: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3044;

    // 0x1807e92a6: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x1807e92b0: mov rax, qword ptr [r8 + 8]
    rax = v2059;

    // 0x1807e92b8: mov rax, qword ptr [r8 + 0x38]
    rax = v2050;

    // 0x1807e92c3: mov rax, qword ptr [r8 + 0x50]
    rax = v2234;

    // 0x1807e92ce: mov rax, qword ptr [r8 + 0x78]
    rax = v2048;

    // 0x1807e92d9: mov rax, qword ptr [r8 + 0x80]
    rax = v2049;

    // 0x1807e92e7: mov rax, qword ptr [r8 + 0xb8]
    rax = v2054;

    // 0x1807e92f5: mov rsi, qword ptr [r8 + 0xc0]
    rsi = v2398;

    // 0x1807e92fc: mov rax, qword ptr [r8 + 0xc8]
    rax = v2051;

    // 0x1807e930a: mov rax, qword ptr [r8 + 0xf0]
    rax = v2247;

    // 0x1807e9318: mov rax, qword ptr [r8 + 0x120]
    rax = v2058;

    // 0x1807e9326: mov rax, qword ptr [r8 + 0x138]
    rax = v2053;

    // 0x1807e9350: mov r15, qword ptr [rbp - 0x88]
    r15 = v2794;

    // 0x1807e9357: mov rax, qword ptr [rbp - 0x20]
    rax = v2990;

    // 0x1807e936b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3440;

    // 0x1807e9372: sbb rax, r14
    rax = v3970;

    // 0x1807e937c: add r12, r13
    r12 = v3951;

    // 0x1807e9386: adc rcx, rax
    rcx = v3972;

    // 0x1807e93a9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2807;

    // 0x1807e93cf: imul r10, r9
    r10 = v4098;

    // 0x1807e93da: mov r9, r12
    r9 = v4104;

    // 0x1807e93e4: mov rax, rsi
    rax = v3857;

    // 0x1807e93f2: mov rsi, r15
    rsi = v3928;

    // 0x1807e93f5: sub rsi, rax
    rsi = t3;

    // 0x1807e93ff: add rdx, rsi
    rdx = t4;

    // 0x1807e9402: sub rdx, r10
    rdx = t5;

    // 0x1807e940b: imul r14, qword ptr [rbp - 0x58]
    r14 = v4142;

    // 0x1807e9410: sub rdx, r14
    rdx = t6;

    // 0x1807e9416: mov r14, qword ptr [rbp - 0x80]
    r14 = v2926;

    // 0x1807e941a: imul rdx, r14
    rdx = v4207;

    // 0x1807e941e: add rcx, rdx
    rcx = t7;

    // 0x1807e942e: mov rax, rbx
    rax = v4058;

    // 0x1807e9478: mov r10, r9
    r10 = v4270;

    // 0x1807e947b: imul r10, r14
    r10 = v4314;

    // 0x1807e94ac: mov rdi, rax
    rdi = v4246;

    // 0x1807e94b2: mov rdx, r15
    rdx = v3928;

    // 0x1807e94b5: sub rdx, r12
    rdx = t8;

    // 0x1807e94b8: add rdx, rcx
    rdx = t9;

    // 0x1807e94c5: add rcx, rdx
    rcx = t10;

    // 0x1807e94c8: imul rcx, r14
    rcx = v4394;

    // 0x1807e94e8: mov r11, qword ptr [rbp - 0x60]
    r11 = v3069;

    // 0x1807e94ec: mov r10, r11
    r10 = v4426;

    // 0x1807e94ef: xor r10, rsi
    r10 = v4424;

    // 0x1807e94f6: mov rcx, r10
    rcx = v4437;

    // 0x1807e94fd: mov r13, r10
    r13 = v4437;

    // 0x1807e9514: mov r14, r11
    r14 = v4426;

    // 0x1807e9517: xor r14, rbx
    r14 = v4473;

    // 0x1807e951e: mov rcx, r14
    rcx = v4484;

    // 0x1807e9525: mov r10, r14
    r10 = v4484;

    // 0x1807e9547: mov rbx, r11
    rbx = v4426;

    // 0x1807e954a: mov r12, r11
    r12 = v4426;

    // 0x1807e954d: xor rbx, rsi
    rbx = v4535;

    // 0x1807e9554: mov rcx, rbx
    rcx = v4548;

    // 0x1807e955b: mov r14, rbx
    r14 = v4548;

    // 0x1807e95a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v4069;

    // 0x1807e95af: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4645;

    // 0x1807e95bb: imul r10, qword ptr [rbp - 0x58]
    r10 = v4659;

    // 0x1807e95da: mov rdi, rax
    rdi = v4673;

    // 0x1807e95e4: mov rax, r11
    rax = v4682;

    // 0x1807e95f1: or r15, rcx
    r15 = v4579;

    // 0x1807e9609: mov r15, r12
    r15 = v4539;

    // 0x1807e960c: xor r15, r14
    r15 = v4739;

    // 0x1807e9613: mov rcx, r15
    rcx = v4750;

    // 0x1807e9621: mov r12, r15
    r12 = v4750;

    // 0x1807e965d: mov r12, r9
    r12 = v4643;

    // 0x1807e9664: imul rcx, r8
    rcx = v4864;

    // 0x1807e967e: mov rax, qword ptr [rbp - 0x78]
    rax = v3857;

    // 0x1807e9688: mov r9, qword ptr [rbp - 0x80]
    r9 = v2926;

    // 0x1807e968c: imul rcx, r9
    rcx = v4896;

    // 0x1807e9693: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2807;

    // 0x1807e96ab: mov r8, r9
    r8 = v4922;

    // 0x1807e96e1: mov r10, qword ptr [rbp - 0x20]
    r10 = v4038;

    // 0x1807e96e5: imul rsi, r10
    rsi = v5013;

    // 0x1807e96e9: mov r11, qword ptr [rbp - 0x18]
    r11 = v4108;

    // 0x1807e96f9: mov r9, qword ptr [rbp - 0x58]
    r9 = v2967;

    // 0x1807e96fd: imul rdx, r9
    rdx = v5031;

    // 0x1807e9751: imul rsi, r10
    rsi = v5128;

    // 0x1807e9761: imul rdx, r9
    rdx = v5142;

    // 0x1807e9772: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2794;

    // 0x1807e978a: mov rdx, r11
    rdx = v5021;

    // 0x1807e978d: mov r9, r11
    r9 = v5021;

    // 0x1807e97a9: imul r10, rsi
    r10 = v5216;

    // 0x1807e97b0: mov r8, rax
    r8 = v4904;

    // 0x1807e97c0: mov rbx, qword ptr [rdx + rcx]
    rbx = v5180;

    // 0x1807e97ce: mov r11, rbx
    r11 = v5259;

    // 0x1807e97d1: xor r11, r10
    r11 = t11;

    // 0x1807e97d4: imul r11, r10
    r11 = t12;

    // 0x1807e97d8: mov rcx, r11
    rcx = v5272;

    // 0x1807e97db: shr rcx, 0x3c
    rcx = t13;

    // 0x1807e97df: mov rdx, r11
    rdx = v5272;

    // 0x1807e97e2: shr rdx, 0x20
    rdx = t14;

    // 0x1807e97e6: shr rdx, cl
    rdx = t15;

    // 0x1807e97e9: xor rdx, r11
    rdx = t16;

    // 0x1807e97f6: mov r15, rbx
    r15 = v5259;

    // 0x1807e97f9: xor r15, r14
    r15 = t17;

    // 0x1807e97fc: imul r15, r14
    r15 = t18;

    // 0x1807e9800: mov rcx, r15
    rcx = v5319;

    // 0x1807e9803: shr rcx, 0x3c
    rcx = t19;

    // 0x1807e9807: mov r11, r15
    r11 = v5319;

    // 0x1807e980a: shr r11, 0x20
    r11 = t20;

    // 0x1807e980e: shr r11, cl
    r11 = t21;

    // 0x1807e9811: imul rdx, r10
    rdx = t22;

    // 0x1807e9815: xor r11, r15
    r11 = t23;

    // 0x1807e9818: imul r11, r14
    r11 = t24;

    // 0x1807e981c: xor r11, rdx
    r11 = t25;

    // 0x1807e9829: mov r14, rbx
    r14 = v5259;

    // 0x1807e982c: xor r14, r10
    r14 = t26;

    // 0x1807e982f: imul r14, r10
    r14 = t27;

    // 0x1807e9833: mov rcx, r14
    rcx = v5381;

    // 0x1807e9836: shr rcx, 0x3c
    rcx = t28;

    // 0x1807e983a: mov r15, r14
    r15 = v5381;

    // 0x1807e983d: shr r15, 0x20
    r15 = t29;

    // 0x1807e9841: shr r15, cl
    r15 = t30;

    // 0x1807e984e: xor rcx, r11
    rcx = t31;

    // 0x1807e9851: xor r15, r14
    r15 = t32;

    // 0x1807e9854: imul r15, r10
    r15 = t33;

    // 0x1807e9858: xor r15, rdx
    r15 = t34;

    // 0x1807e9865: xor r11, r15
    r11 = t35;

    // 0x1807e9868: or r11, rcx
    r11 = t36;

    // 0x1807e9875: mov r14, rbx
    r14 = v5259;

    // 0x1807e9878: xor r14, r10
    r14 = t37;

    // 0x1807e987b: imul r14, r10
    r14 = t38;

    // 0x1807e987f: mov rcx, r14
    rcx = v5464;

    // 0x1807e9882: shr rcx, 0x3c
    rcx = t39;

    // 0x1807e9886: mov r15, r14
    r15 = v5464;

    // 0x1807e9889: shr r15, 0x20
    r15 = t40;

    // 0x1807e988d: shr r15, cl
    r15 = t41;

    // 0x1807e9890: xor r15, r14
    r15 = t42;

    // 0x1807e9893: imul r15, r10
    r15 = t43;

    // 0x1807e9897: xor r15, rdx
    r15 = t44;

    // 0x1807e98a4: xor rcx, r15
    rcx = t45;

    // 0x1807e98c4: or rcx, r11
    rcx = t46;

    // 0x1807e98c7: setne cl
    rcx = t47;

    // 0x1807e98ca: mov r11, rbx
    r11 = v5259;

    // 0x1807e98cd: neg r11
    r11 = t48;

    // 0x1807e98da: and r11, r14
    r11 = t49;

    // 0x1807e98e3: sub r15, rbx
    r15 = t50;

    // 0x1807e98e6: and r15, r14
    r15 = t51;

    // 0x1807e98e9: mov r14, rbx
    r14 = v5259;

    // 0x1807e98ec: shr r14, 0x28
    r14 = t52;

    // 0x1807e98f4: sbb r14d, -1
    r14 = t53;

    // 0x1807e98fc: sbb r14d, 0
    r14 = t54;

    // 0x1807e9900: neg r14d
    r14 = t55;

    // 0x1807e9903: shr r14d, 0x17
    r14 = t56;

    // 0x1807e9907: and r14d, 1
    r14 = t57;

    // 0x1807e990b: shr rbx, 0x3f
    rbx = t58;

    // 0x1807e990f: mov r11d, ebx
    r11 = t59;

    // 0x1807e9912: and r11b, r14b
    r11 = t60;

    // 0x1807e9915: xor r11b, r14b
    r11 = t61;

    // 0x1807e991b: xor r11b, 1
    r11 = t62;

    // 0x1807e991f: and r11b, cl
    r11 = t63;

    // 0x1807e9922: and bl, r11b
    rbx = t64;

    // 0x1807e9925: xor bl, r11b
    rbx = t65;

    // 0x1807e9928: movzx eax, bl
    rax = t66;

    // 0x1807e9932: imul r12, rax
    r12 = t67;

    // 0x1807e9936: sub r10, r12
    r10 = t68;

    // 0x1807e9939: imul r10, rsi
    r10 = v5739;

    // 0x1807e994a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3069;

    // 0x1807e994e: xor rsi, rax
    rsi = v5759;

    // 0x1807e9955: mov rcx, rsi
    rcx = v5770;

    // 0x1807e995c: mov rdi, rsi
    rdi = v5770;

    // 0x1807e9966: add r13, r12
    r13 = t69;

    // 0x1807e9969: add r13, r10
    r13 = t70;

    // 0x1807e997d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3779;

    // 0x1807e9981: mov r8, rdx
    r8 = v5828;

    // 0x1807e9984: xor r8, rsi
    r8 = t71;

    // 0x1807e9987: imul r8, rsi
    r8 = t72;

    // 0x1807e998b: mov rcx, r8
    rcx = v5839;

    // 0x1807e998e: shr rcx, 0x3c
    rcx = t73;

    // 0x1807e9992: mov rax, r8
    rax = v5839;

    // 0x1807e9995: shr rax, 0x20
    rax = t74;

    // 0x1807e9999: shr rax, cl
    rax = t75;

    // 0x1807e99a7: xor rax, r8
    rax = t76;

    // 0x1807e99aa: imul rax, rsi
    rax = t77;

    // 0x1807e99b8: mov r8, rdx
    r8 = v5828;

    // 0x1807e99bb: mov r10, rdx
    r10 = v5828;

    // 0x1807e99be: xor r8, rsi
    r8 = t78;

    // 0x1807e99c1: imul r8, rsi
    r8 = t79;

    // 0x1807e99c5: mov rcx, r8
    rcx = v5910;

    // 0x1807e99c8: shr rcx, 0x3c
    rcx = t80;

    // 0x1807e99cc: mov r9, r8
    r9 = v5910;

    // 0x1807e99cf: shr r9, 0x20
    r9 = t81;

    // 0x1807e99d3: shr r9, cl
    r9 = t82;

    // 0x1807e99d6: xor r9, r8
    r9 = t83;

    // 0x1807e99d9: imul r9, rsi
    r9 = t84;

    // 0x1807e99ea: imul r8, qword ptr [rbp - 0x20]
    r8 = v5952;

    // 0x1807e99ef: mov r12, qword ptr [rbp - 0x58]
    r12 = v2967;

    // 0x1807e9a0d: imul rsi, rcx
    rsi = v5977;

    // 0x1807e9a11: xor r9, rax
    r9 = t85;

    // 0x1807e9a23: setne dl
    rdx = t86;

    // 0x1807e9a2d: sete r15b
    r15 = t87;

    // 0x1807e9a3f: mov rdi, r10
    rdi = v5901;

    // 0x1807e9a42: xor r10, r9
    r10 = t88;

    // 0x1807e9a45: imul r10, r9
    r10 = t89;

    // 0x1807e9a49: mov rcx, r10
    rcx = v6056;

    // 0x1807e9a4c: shr rcx, 0x3c
    rcx = t90;

    // 0x1807e9a50: mov r11, r10
    r11 = v6056;

    // 0x1807e9a53: shr r11, 0x20
    r11 = t91;

    // 0x1807e9a57: shr r11, cl
    r11 = t92;

    // 0x1807e9a5a: xor r11, r10
    r11 = t93;

    // 0x1807e9a5d: imul r11, r9
    r11 = t94;

    // 0x1807e9a61: xor r11, rax
    r11 = t95;

    // 0x1807e9a73: setne dl
    rdx = t96;

    // 0x1807e9a7d: sete r14b
    r14 = t97;

    // 0x1807e9a8f: mov r10, rdi
    r10 = v6047;

    // 0x1807e9a92: xor r10, r9
    r10 = t98;

    // 0x1807e9a95: imul r10, r9
    r10 = t99;

    // 0x1807e9a99: mov rcx, r10
    rcx = v6150;

    // 0x1807e9a9c: shr rcx, 0x3c
    rcx = t100;

    // 0x1807e9aa0: mov r11, r10
    r11 = v6150;

    // 0x1807e9aa3: shr r11, 0x20
    r11 = t101;

    // 0x1807e9aa7: shr r11, cl
    r11 = t102;

    // 0x1807e9aaa: xor r11, r10
    r11 = t103;

    // 0x1807e9aad: imul r11, r9
    r11 = t104;

    // 0x1807e9ab1: xor r11, rax
    r11 = t105;

    // 0x1807e9ac3: setne dl
    rdx = t106;

    // 0x1807e9aca: sete dl
    rdx = t107;

    // 0x1807e9ada: mov r10, rdi
    r10 = v6047;

    // 0x1807e9add: xor r10, r9
    r10 = t108;

    // 0x1807e9ae0: imul r10, r9
    r10 = t109;

    // 0x1807e9ae4: mov rcx, r10
    rcx = v6244;

    // 0x1807e9ae7: shr rcx, 0x3c
    rcx = t110;

    // 0x1807e9aeb: mov rdi, r10
    rdi = v6244;

    // 0x1807e9aee: shr rdi, 0x20
    rdi = t111;

    // 0x1807e9af2: shr rdi, cl
    rdi = t112;

    // 0x1807e9af5: xor rdi, r10
    rdi = t113;

    // 0x1807e9af8: imul rdi, r9
    rdi = t114;

    // 0x1807e9afc: xor rdi, rax
    rdi = t115;

    // 0x1807e9b09: mov r8, rdi
    r8 = v6284;

    // 0x1807e9b0c: sub r8, rsi
    r8 = t116;

    // 0x1807e9b19: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3844;

    // 0x1807e9b20: mov r11, rbx
    r11 = v6322;

    // 0x1807e9b23: xor r11, r10
    r11 = t117;

    // 0x1807e9b26: imul r11, r10
    r11 = t118;

    // 0x1807e9b2a: mov rcx, r11
    rcx = v6333;

    // 0x1807e9b2d: shr rcx, 0x3c
    rcx = t119;

    // 0x1807e9b31: mov r9, r11
    r9 = v6333;

    // 0x1807e9b34: shr r9, 0x20
    r9 = t120;

    // 0x1807e9b38: shr r9, cl
    r9 = t121;

    // 0x1807e9b45: add rax, r8
    rax = t122;

    // 0x1807e9b48: xor r9, r11
    r9 = t123;

    // 0x1807e9b4b: imul r9, r10
    r9 = t124;

    // 0x1807e9b59: mov r11, rbx
    r11 = v6322;

    // 0x1807e9b5c: xor r11, r10
    r11 = t125;

    // 0x1807e9b5f: imul r11, r10
    r11 = t126;

    // 0x1807e9b63: mov rcx, r11
    rcx = v6394;

    // 0x1807e9b66: shr rcx, 0x3c
    rcx = t127;

    // 0x1807e9b6a: mov r8, r11
    r8 = v6394;

    // 0x1807e9b6d: shr r8, 0x20
    r8 = t128;

    // 0x1807e9b71: shr r8, cl
    r8 = t129;

    // 0x1807e9b74: xor r8, r11
    r8 = t130;

    // 0x1807e9b77: imul r8, r10
    r8 = t131;

    // 0x1807e9b7b: and r14b, r15b
    r14 = t132;

    // 0x1807e9b7e: and r14b, dl
    r14 = t133;

    // 0x1807e9b81: movzx ecx, r14b
    rcx = t134;

    // 0x1807e9b85: and ecx, r12d
    rcx = t135;

    // 0x1807e9b8c: imul rax, rcx
    rax = t136;

    // 0x1807e9b90: xor r9, r8
    r9 = t137;

    // 0x1807e9ba0: setne dl
    rdx = t138;

    // 0x1807e9bb0: mov r10, rbx
    r10 = v6322;

    // 0x1807e9bb3: mov rdi, rbx
    rdi = v6322;

    // 0x1807e9bb6: xor r10, r9
    r10 = t139;

    // 0x1807e9bb9: imul r10, r9
    r10 = t140;

    // 0x1807e9bbd: mov rcx, r10
    rcx = v6511;

    // 0x1807e9bc0: shr rcx, 0x3c
    rcx = t141;

    // 0x1807e9bc4: mov r11, r10
    r11 = v6511;

    // 0x1807e9bc7: shr r11, 0x20
    r11 = t142;

    // 0x1807e9bcb: shr r11, cl
    r11 = t143;

    // 0x1807e9bce: xor r11, r10
    r11 = t144;

    // 0x1807e9bd1: imul r11, r9
    r11 = t145;

    // 0x1807e9bd5: xor r11, r8
    r11 = t146;

    // 0x1807e9be5: setne bl
    rbx = t147;

    // 0x1807e9bf5: mov r10, rdi
    r10 = v6502;

    // 0x1807e9bf8: xor r10, r9
    r10 = t148;

    // 0x1807e9bfb: imul r10, r9
    r10 = t149;

    // 0x1807e9bff: mov rcx, r10
    rcx = v6585;

    // 0x1807e9c02: shr rcx, 0x3c
    rcx = t150;

    // 0x1807e9c06: mov r11, r10
    r11 = v6585;

    // 0x1807e9c09: shr r11, 0x20
    r11 = t151;

    // 0x1807e9c0d: shr r11, cl
    r11 = t152;

    // 0x1807e9c10: xor r11, r10
    r11 = t153;

    // 0x1807e9c13: imul r11, r9
    r11 = t154;

    // 0x1807e9c17: xor r11, r8
    r11 = t155;

    // 0x1807e9c1a: or bl, dl
    rbx = t156;

    // 0x1807e9c29: setne dil
    rdi = t157;

    // 0x1807e9c31: add rax, rsi
    rax = t158;

    // 0x1807e9c3e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3779;

    // 0x1807e9c42: mov r10, rdx
    r10 = v6665;

    // 0x1807e9c45: xor r10, rsi
    r10 = t159;

    // 0x1807e9c48: imul r10, rsi
    r10 = t160;

    // 0x1807e9c4c: mov rcx, r10
    rcx = v6676;

    // 0x1807e9c4f: shr rcx, 0x3c
    rcx = t161;

    // 0x1807e9c53: mov r9, r10
    r9 = v6676;

    // 0x1807e9c56: shr r9, 0x20
    r9 = t162;

    // 0x1807e9c5a: shr r9, cl
    r9 = t163;

    // 0x1807e9c67: mov r14, rdx
    r14 = v6665;

    // 0x1807e9c6a: xor r14, r11
    r14 = t164;

    // 0x1807e9c6d: imul r14, r11
    r14 = t165;

    // 0x1807e9c71: mov rcx, r14
    rcx = v6716;

    // 0x1807e9c74: shr rcx, 0x3c
    rcx = t166;

    // 0x1807e9c78: mov r8, r14
    r8 = v6716;

    // 0x1807e9c7b: shr r8, 0x20
    r8 = t167;

    // 0x1807e9c7f: shr r8, cl
    r8 = t168;

    // 0x1807e9c82: xor r9, r10
    r9 = t169;

    // 0x1807e9c85: imul r9, rsi
    r9 = t170;

    // 0x1807e9c89: xor r8, r14
    r8 = t171;

    // 0x1807e9c8c: imul r8, r11
    r8 = t172;

    // 0x1807e9c90: or bl, dil
    rbx = t173;

    // 0x1807e9c93: movzx edi, bl
    rdi = t174;

    // 0x1807e9c99: and edi, esi
    rdi = t175;

    // 0x1807e9ca2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5722;

    // 0x1807e9ca9: and cl, sil
    rcx = t176;

    // 0x1807e9cac: movzx r15d, cl
    r15 = t177;

    // 0x1807e9cb7: or r15, rdi
    r15 = t178;

    // 0x1807e9cc4: sub rsi, rax
    rsi = t179;

    // 0x1807e9cc7: imul rsi, r15
    rsi = t180;

    // 0x1807e9cd2: xor r9, r8
    r9 = t181;

    // 0x1807e9cdf: xor rcx, r9
    rcx = t182;

    // 0x1807e9ce9: setne dil
    rdi = t183;

    // 0x1807e9cfb: mov r10, rdx
    r10 = v6665;

    // 0x1807e9cfe: xor r10, r9
    r10 = t184;

    // 0x1807e9d01: imul r10, r9
    r10 = t185;

    // 0x1807e9d05: mov rcx, r10
    rcx = v6899;

    // 0x1807e9d08: shr rcx, 0x3c
    rcx = t186;

    // 0x1807e9d0c: mov r11, r10
    r11 = v6899;

    // 0x1807e9d0f: shr r11, 0x20
    r11 = t187;

    // 0x1807e9d13: shr r11, cl
    r11 = t188;

    // 0x1807e9d16: xor r11, r10
    r11 = t189;

    // 0x1807e9d19: imul r11, r9
    r11 = t190;

    // 0x1807e9d1d: xor r11, r8
    r11 = t191;

    // 0x1807e9d2a: xor rcx, r11
    rcx = t192;

    // 0x1807e9d34: setne bl
    rbx = t193;

    // 0x1807e9d44: xor rdx, r9
    rdx = t194;

    // 0x1807e9d47: imul rdx, r9
    rdx = t195;

    // 0x1807e9d4b: mov rcx, rdx
    rcx = v6981;

    // 0x1807e9d4e: shr rcx, 0x3c
    rcx = t196;

    // 0x1807e9d52: mov r10, rdx
    r10 = v6981;

    // 0x1807e9d55: shr r10, 0x20
    r10 = t197;

    // 0x1807e9d59: shr r10, cl
    r10 = t198;

    // 0x1807e9d5c: xor r10, rdx
    r10 = t199;

    // 0x1807e9d5f: imul r10, r9
    r10 = t200;

    // 0x1807e9d63: xor r10, r8
    r10 = t201;

    // 0x1807e9d66: or bl, dil
    rbx = t202;

    // 0x1807e9d82: mov r14, qword ptr [rcx + r13]
    r14 = v5180;

    // 0x1807e9d8a: sete dl
    rdx = t203;

    // 0x1807e9d94: setne r10b
    r10 = t204;

    // 0x1807e9da6: sub rdx, rax
    rdx = t205;

    // 0x1807e9da9: sub rdx, rsi
    rdx = t206;

    // 0x1807e9db6: mov r8, qword ptr [rbp - 0x60]
    r8 = v3069;

    // 0x1807e9dba: xor r8, rdi
    r8 = v7104;

    // 0x1807e9dc1: mov rcx, r8
    rcx = v7115;

    // 0x1807e9dc8: mov r9, r8
    r9 = v7115;

    // 0x1807e9ddd: or bl, r10b
    rbx = t207;

    // 0x1807e9de0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2926;

    // 0x1807e9de4: and bl, dil
    rbx = t208;

    // 0x1807e9de7: movzx ecx, bl
    rcx = t209;

    // 0x1807e9dea: imul rdx, rcx
    rdx = t210;

    // 0x1807e9dee: mov r11, rcx
    r11 = v7180;

    // 0x1807e9df5: sub r9, rax
    r9 = t211;

    // 0x1807e9df8: sub r9, rsi
    r9 = t212;

    // 0x1807e9dfb: sub r9, rdx
    r9 = t213;

    // 0x1807e9e08: add rcx, r9
    rcx = t214;

    // 0x1807e9e0b: add rax, qword ptr [rbp - 0x100]
    rax = t215;

    // 0x1807e9e12: add rax, rsi
    rax = t216;

    // 0x1807e9e15: add rax, rdx
    rax = t217;

    // 0x1807e9e22: add rdx, rax
    rdx = t218;

    // 0x1807e9e25: mov r12, qword ptr [rbp - 0x28]
    r12 = v4844;

    // 0x1807e9e2c: imul rcx, r12
    rcx = v7225;

    // 0x1807e9e34: add rdx, rcx
    rdx = t219;

    // 0x1807e9e45: mov r13, qword ptr [rbp - 0x50]
    r13 = v2807;

    // 0x1807e9e4c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3857;

    // 0x1807e9e50: mov rdx, rsi
    rdx = v7321;

    // 0x1807e9e53: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3792;

    // 0x1807e9e5a: sub rdx, rdi
    rdx = t220;

    // 0x1807e9e5d: add rdx, rax
    rdx = t221;

    // 0x1807e9e6a: add rcx, rdx
    rcx = t222;

    // 0x1807e9e6d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5985;

    // 0x1807e9e71: imul rcx, r9
    rcx = v7345;

    // 0x1807e9e83: mov r8, rsi
    r8 = v7321;

    // 0x1807e9e86: lea rax, [rcx + rdi]
    rax = t223;

    // 0x1807e9e8a: sub rdx, rax
    rdx = t224;

    // 0x1807e9e97: add rsi, rdx
    rsi = t225;

    // 0x1807e9eb5: sub rdx, rdi
    rdx = t226;

    // 0x1807e9eb8: mov r8, qword ptr [rbp - 0x38]
    r8 = v6453;

    // 0x1807e9ebc: imul rsi, r8
    rsi = t227;

    // 0x1807e9ec0: add rax, rsi
    rax = t228;

    // 0x1807e9ec3: sub rdx, rcx
    rdx = t229;

    // 0x1807e9ec6: lea r10, [rcx + rsi]
    r10 = t230;

    // 0x1807e9eca: sub rdx, rsi
    rdx = t231;

    // 0x1807e9ecd: neg r10
    r10 = t232;

    // 0x1807e9ed0: imul r15, r10
    r15 = t233;

    // 0x1807e9ed4: add rax, r15
    rax = t234;

    // 0x1807e9ed7: sub rdx, r15
    rdx = t235;

    // 0x1807e9eda: sub r10, r15
    r10 = t236;

    // 0x1807e9edd: imul rdx, r11
    rdx = t237;

    // 0x1807e9ee1: add rax, rdx
    rax = t238;

    // 0x1807e9ee4: sub r10, rdx
    r10 = t239;

    // 0x1807e9ee7: imul r10, r12
    r10 = v7504;

    // 0x1807e9eeb: add r10, rax
    r10 = t240;

    // 0x1807e9efb: mov r11, qword ptr [rbp - 0x98]
    r11 = v3818;

    // 0x1807e9f02: sub r11, rax
    r11 = t241;

    // 0x1807e9f0f: add r11, rcx
    r11 = t242;

    // 0x1807e9f12: imul r11, qword ptr [rbp - 0x20]
    r11 = v7545;

    // 0x1807e9f17: add r11, rax
    r11 = t243;

    // 0x1807e9f27: sub rax, r11
    rax = t244;

    // 0x1807e9f34: add rdi, rax
    rdi = t245;

    // 0x1807e9f37: mov rax, r8
    rax = v7424;

    // 0x1807e9f3a: or rax, r9
    rax = t246;

    // 0x1807e9f3d: imul rdi, rax
    rdi = t247;

    // 0x1807e9f4b: mov rdx, r14
    rdx = v7054;

    // 0x1807e9f4e: imul rdx, rsi
    rdx = t248;

    // 0x1807e9f52: lea r15, [r11 + rdi]
    r15 = t249;

    // 0x1807e9f56: sub rcx, r15
    rcx = t250;

    // 0x1807e9f59: add rdx, rcx
    rdx = t251;

    // 0x1807e9f5c: imul rsi, qword ptr [rbp - 0x88]
    rsi = t252;

    // 0x1807e9f64: add rsi, rcx
    rsi = t253;

    // 0x1807e9f67: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t254;

    // 0x1807e9f6f: sub rsi, rdx
    rsi = t255;

    // 0x1807e9f72: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t256;

    // 0x1807e9f87: sub rax, r11
    rax = t257;

    // 0x1807e9f8a: sub rax, rdi
    rax = t258;

    // 0x1807e9f8d: sub rax, rdx
    rax = t259;

    // 0x1807e9f90: sub rax, rsi
    rax = t260;

    // 0x1807e9f9d: add r9, rax
    r9 = t261;

    // 0x1807e9faa: mov r12, qword ptr [rbp - 0x60]
    r12 = v3069;

    // 0x1807e9fae: mov rax, r12
    rax = v7712;

    // 0x1807e9fb1: xor rax, r14
    rax = v7710;

    // 0x1807e9fb8: mov rcx, rax
    rcx = v7723;

    // 0x1807e9fbf: mov rbx, rax
    rbx = v7723;

    // 0x1807e9fd3: xor r12, r8
    r12 = v7752;

    // 0x1807e9fda: mov rcx, r12
    rcx = v7761;

    // 0x1807e9fe1: mov r13, r12
    r13 = v7761;

    // 0x1807ea010: sub rax, r11
    rax = t262;

    // 0x1807ea013: sub rax, rdi
    rax = t263;

    // 0x1807ea016: mov r14, qword ptr [rbp - 0x30]
    r14 = v7180;

    // 0x1807ea01a: imul r9, r14
    r9 = t264;

    // 0x1807ea01e: sub rax, rdx
    rax = t265;

    // 0x1807ea021: sub rax, rsi
    rax = t266;

    // 0x1807ea024: sub rax, r9
    rax = t267;

    // 0x1807ea031: add rcx, rax
    rcx = t268;

    // 0x1807ea034: add rdx, r15
    rdx = t269;

    // 0x1807ea037: add rdx, rsi
    rdx = t270;

    // 0x1807ea03a: add rdx, r9
    rdx = t271;

    // 0x1807ea047: add r9, rdx
    r9 = t272;

    // 0x1807ea04a: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7887;

    // 0x1807ea04f: add r9, rcx
    r9 = t273;

    // 0x1807ea060: mov r12, qword ptr [rbp - 0x158]
    r12 = v3831;

    // 0x1807ea067: imul rsi, r12
    rsi = t274;

    // 0x1807ea06b: mov rax, qword ptr [rbp - 0x20]
    rax = v4038;

    // 0x1807ea06f: imul rax, r12
    rax = v7945;

    // 0x1807ea07d: mov rdx, rax
    rdx = v7953;

    // 0x1807ea080: imul rdx, rbx
    rdx = t275;

    // 0x1807ea084: add rdx, rsi
    rdx = t276;

    // 0x1807ea087: imul rax, rcx
    rax = t277;

    // 0x1807ea08f: imul rsi, r12
    rsi = t278;

    // 0x1807ea09d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2807;

    // 0x1807ea0a4: add rsi, rax
    rsi = t279;

    // 0x1807ea0a7: mov r15, qword ptr [rbp - 0x78]
    r15 = v3857;

    // 0x1807ea0bc: add r8, rsi
    r8 = t280;

    // 0x1807ea0bf: imul r8, qword ptr [rbp - 0x18]
    r8 = v8016;

    // 0x1807ea0d2: add r11, rsi
    r11 = t281;

    // 0x1807ea0d5: sub r11, r8
    r11 = t282;

    // 0x1807ea0e2: add rcx, r11
    rcx = t283;

    // 0x1807ea0e5: imul r12, rbx
    r12 = t284;

    // 0x1807ea0e9: sub rax, r8
    rax = t285;

    // 0x1807ea0ec: add rax, r12
    rax = t286;

    // 0x1807ea0fc: mov r15, qword ptr [rbp - 0x38]
    r15 = v6453;

    // 0x1807ea100: imul rcx, r15
    rcx = t287;

    // 0x1807ea104: sub rax, rcx
    rax = t288;

    // 0x1807ea107: imul rax, qword ptr [rbp - 0xd0]
    rax = t289;

    // 0x1807ea10f: add r11, rsi
    r11 = t290;

    // 0x1807ea112: sub r11, r8
    r11 = t291;

    // 0x1807ea115: sub r11, rcx
    r11 = t292;

    // 0x1807ea118: sub r11, rax
    r11 = t293;

    // 0x1807ea125: add rbx, r11
    rbx = t294;

    // 0x1807ea128: add rsi, qword ptr [rbp - 0xe8]
    rsi = t295;

    // 0x1807ea12f: sub rsi, r8
    rsi = t296;

    // 0x1807ea132: add r8, rdx
    r8 = t297;

    // 0x1807ea135: sub rsi, rcx
    rsi = t298;

    // 0x1807ea138: add r8, rcx
    r8 = t299;

    // 0x1807ea13b: sub rsi, rax
    rsi = t300;

    // 0x1807ea13e: add r8, rax
    r8 = t301;

    // 0x1807ea141: imul rbx, r14
    rbx = t302;

    // 0x1807ea145: sub rsi, rbx
    rsi = t303;

    // 0x1807ea148: add r8, rbx
    r8 = t304;

    // 0x1807ea14b: mov r11, qword ptr [rbp - 0x28]
    r11 = v7269;

    // 0x1807ea14f: imul rsi, r11
    rsi = v8209;

    // 0x1807ea153: add r8, rsi
    r8 = t305;

    // 0x1807ea156: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4682;

    // 0x1807ea15d: add rcx, qword ptr [rbp - 0x160]
    rcx = t306;

    // 0x1807ea166: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6948;

    // 0x1807ea16d: or rdx, qword ptr [rbp - 0x120]
    rdx = t307;

    // 0x1807ea174: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2792;

    // 0x1807ea17b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7291;

    // 0x1807ea195: sete al
    rax = t308;

    // 0x1807ea198: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7067;

    // 0x1807ea19f: and edx, eax
    rdx = t309;

    // 0x1807ea1a1: or rdx, qword ptr [rbp - 0x198]
    rdx = v8318;

    // 0x1807ea1a8: or rdx, r11
    rdx = t310;

    // 0x1807ea1ab: imul rdx, rcx
    rdx = t311;

    // 0x1807ea1af: add rdx, qword ptr [rbp - 0x90]
    rdx = t312;

    // 0x1807ea1c8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3857;

    // 0x1807ea1d0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3844;

    // 0x1807ea1d7: sub rdx, rcx
    rdx = t313;

    // 0x1807ea1da: add rdx, r13
    rdx = t314;

    // 0x1807ea1e7: add rdx, rsi
    rdx = t315;

    // 0x1807ea1ea: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8390;

    // 0x1807ea1ef: sub rax, rcx
    rax = t316;

    // 0x1807ea1f2: sub rax, rdx
    rax = t317;

    // 0x1807ea1ff: add rcx, rax
    rcx = t318;

    // 0x1807ea202: mov r11, r15
    r11 = v8089;

    // 0x1807ea205: imul rcx, r15
    rcx = t319;

    // 0x1807ea209: add rcx, rdx
    rcx = t320;

    // 0x1807ea20c: mov rax, qword ptr [rbp - 0x128]
    rax = v6120;

    // 0x1807ea213: or rax, qword ptr [rbp - 0x130]
    rax = t321;

    // 0x1807ea21a: mov r14, qword ptr [rbp - 0x48]
    r14 = v6214;

    // 0x1807ea21e: or r14, rax
    r14 = t322;

    // 0x1807ea221: or r14, qword ptr [rbp - 0x1c8]
    r14 = v8453;

    // 0x1807ea228: mov r10, qword ptr [rbp - 0x40]
    r10 = v7054;

    // 0x1807ea22c: mov rdx, r10
    rdx = v8467;

    // 0x1807ea22f: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3898;

    // 0x1807ea236: sub rdx, rbx
    rdx = t323;

    // 0x1807ea239: mov rax, qword ptr [rbp - 0xc0]
    rax = v6781;

    // 0x1807ea240: imul rdx, rax
    rdx = t324;

    // 0x1807ea244: mov r9, qword ptr [rbp - 0x88]
    r9 = v2794;

    // 0x1807ea24b: mov r12, r9
    r12 = v8487;

    // 0x1807ea24e: sub r12, rbx
    r12 = t325;

    // 0x1807ea251: sub r12, rdx
    r12 = t326;

    // 0x1807ea254: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6810;

    // 0x1807ea25b: imul r12, r15
    r12 = t327;

    // 0x1807ea25f: add r12, rdx
    r12 = t328;

    // 0x1807ea26c: imul r10, rdx
    r10 = t329;

    // 0x1807ea270: imul r9, rdx
    r9 = t330;

    // 0x1807ea274: mov r8, qword ptr [rbp - 0x28]
    r8 = v7269;

    // 0x1807ea278: or r8, qword ptr [rbp - 0x30]
    r8 = t331;

    // 0x1807ea27c: or r14, rax
    r14 = t332;

    // 0x1807ea27f: or r14, r8
    r14 = t333;

    // 0x1807ea282: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4038;

    // 0x1807ea286: mov r13, qword ptr [rbp - 0x18]
    r13 = v5985;

    // 0x1807ea28a: or rdi, r13
    rdi = v8554;

    // 0x1807ea28d: or rdi, r11
    rdi = t334;

    // 0x1807ea290: add rbx, r12
    rbx = t335;

    // 0x1807ea29a: neg r12
    r12 = t336;

    // 0x1807ea29d: imul r12, r8
    r12 = t337;

    // 0x1807ea2ab: mov r11, qword ptr [rbp - 0x60]
    r11 = v3069;

    // 0x1807ea2af: lea rsi, [r11 + rdx]
    rsi = v8603;

    // 0x1807ea2b3: imul rsi, rdi
    rsi = t338;

    // 0x1807ea2b7: sub rdx, rsi
    rdx = t339;

    // 0x1807ea2ba: add r10, rdx
    r10 = t340;

    // 0x1807ea2bd: imul r10, rax
    r10 = t341;

    // 0x1807ea2c5: add r9, rdx
    r9 = t342;

    // 0x1807ea2c8: sub r9, r10
    r9 = t343;

    // 0x1807ea2cb: imul r9, r15
    r9 = t344;

    // 0x1807ea2cf: add rdx, r11
    rdx = v8613;

    // 0x1807ea2d2: sub rdx, r10
    rdx = t345;

    // 0x1807ea2d5: sub rdx, r9
    rdx = t346;

    // 0x1807ea2d8: mov r10, r9
    r10 = v8660;

    // 0x1807ea2db: imul rdx, r8
    rdx = t347;

    // 0x1807ea2df: or r8, rax
    r8 = t348;

    // 0x1807ea2e2: mov rax, qword ptr [rbp - 0xa0]
    rax = v3844;

    // 0x1807ea2e9: add rax, rcx
    rax = t349;

    // 0x1807ea2ec: neg rcx
    rcx = t350;

    // 0x1807ea2ef: mov r9, r8
    r9 = v8694;

    // 0x1807ea2f2: or r9, r15
    r9 = t351;

    // 0x1807ea2f5: imul r9, rcx
    r9 = t352;

    // 0x1807ea2f9: add r9, rax
    r9 = t353;

    // 0x1807ea2fc: mov rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x1807ea30a: mov rbx, r14
    rbx = v8547;

    // 0x1807ea30d: or rbx, r15
    rbx = t354;

    // 0x1807ea310: mov r14, r15
    r14 = v8507;

    // 0x1807ea31d: imul rcx, rbx
    rcx = t355;

    // 0x1807ea32f: add r9, rcx
    r9 = t356;

    // 0x1807ea332: imul r9, qword ptr [rbp - 0x168]
    r9 = t357;

    // 0x1807ea341: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v3327;

    // 0x1807ea348: mov r15, r13
    r15 = v8556;

    // 0x1807ea34b: or r9, r13
    r9 = v8556;

    // 0x1807ea34e: or r9, qword ptr [rbp - 0x1d0]
    r9 = v8810;

    // 0x1807ea355: or r9, qword ptr [rbp - 0x1d8]
    r9 = v8817;

    // 0x1807ea35c: or r9, qword ptr [rbp - 0x38]
    r9 = t358;

    // 0x1807ea360: or r9, r8
    r9 = t359;

    // 0x1807ea363: or r8, rdi
    r8 = t360;

    // 0x1807ea366: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3872;

    // 0x1807ea36d: sub rcx, r11
    rcx = v8852;

    // 0x1807ea370: or r8, r14
    r8 = t361;

    // 0x1807ea373: imul r8, rcx
    r8 = t362;

    // 0x1807ea377: add r8, r11
    r8 = v8869;

    // 0x1807ea37a: mov r13, rax
    r13 = v8740;

    // 0x1807ea38e: imul rcx, rbx
    rcx = t363;

    // 0x1807ea39c: add rdi, rcx
    rdi = t364;

    // 0x1807ea39f: imul rdi, qword ptr [rbp - 0x180]
    rdi = t365;

    // 0x1807ea3ae: add r12, qword ptr [rbp - 0xa8]
    r12 = t366;

    // 0x1807ea3b5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8629;

    // 0x1807ea3b9: add rcx, rsi
    rcx = t367;

    // 0x1807ea3bc: add rcx, r10
    rcx = t368;

    // 0x1807ea3bf: mov rsi, rcx
    rsi = v8943;

    // 0x1807ea3cc: add rcx, rsi
    rcx = t369;

    // 0x1807ea3cf: add rcx, rdx
    rcx = t370;

    // 0x1807ea3ee: add rdx, qword ptr [rbp - 0x1a8]
    rdx = t371;

    // 0x1807ea3f5: or r9, r14
    r9 = t372;

    // 0x1807ea3f8: imul r9, rdx
    r9 = t373;

    // 0x1807ea409: add rdx, r9
    rdx = v8994;

    // 0x1807ea427: mov r10, qword ptr [rbp - 0x190]
    r10 = v4010;

    // 0x1807ea431: mov bl, byte ptr [rbp - 7]
    rbx = t374;

    // 0x1807ea434: and bl, byte ptr [rbp - 8]
    rbx = t375;

    // 0x1807ea437: and bl, byte ptr [rbp - 9]
    rbx = t376;

    // 0x1807ea43a: movzx r8d, bl
    r8 = t377;

    // 0x1807ea43e: and r8d, dword ptr [rbp - 0x58]
    r8 = t378;

    // 0x1807ea442: mov bl, byte ptr [rbp - 4]
    rbx = t379;

    // 0x1807ea445: or bl, byte ptr [rbp - 5]
    rbx = t380;

    // 0x1807ea448: or bl, byte ptr [rbp - 6]
    rbx = t381;

    // 0x1807ea44f: and bl, r11b
    rbx = t382;

    // 0x1807ea452: mov esi, ebx
    rsi = t383;

    // 0x1807ea454: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5722;

    // 0x1807ea45b: and r9d, r11d
    r9 = t384;

    // 0x1807ea461: or bl, sil
    rbx = t385;

    // 0x1807ea464: movzx esi, bl
    rsi = t386;

    // 0x1807ea467: or rsi, r8
    rsi = t387;

    // 0x1807ea46a: or rsi, r9
    rsi = t388;

    // 0x1807ea475: mov bl, byte ptr [rbp - 2]
    rbx = t389;

    // 0x1807ea478: or bl, byte ptr [rbp - 1]
    rbx = t390;

    // 0x1807ea47b: or bl, byte ptr [rbp - 3]
    rbx = t391;

    // 0x1807ea47e: mov r8, qword ptr [rbp - 0x80]
    r8 = v2926;

    // 0x1807ea482: and bl, r8b
    rbx = t392;

    // 0x1807ea485: mov edi, ebx
    rdi = t393;

    // 0x1807ea487: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v3741;

    // 0x1807ea48e: mov r14, qword ptr [rbp - 0x170]
    r14 = v4270;

    // 0x1807ea498: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v3724;

    // 0x1807ea49f: mov r15, qword ptr [rbp - 0x178]
    r15 = v4291;

    // 0x1807ea4a6: sbb r15, r11
    r15 = v9181;

    // 0x1807ea4b0: sub r14, rsi
    r14 = v9171;

    // 0x1807ea4b3: sbb r15, r10
    r15 = v9183;

    // 0x1807ea4b6: movzx eax, dil
    rax = t394;

    // 0x1807ea4fd: sub rdi, rsi
    rdi = v9257;

    // 0x1807ea500: sbb r8, r10
    r8 = v9267;

    // 0x1807ea503: sub rdi, r14
    rdi = v9275;

    // 0x1807ea506: sbb r8, r15
    r8 = v9283;

    // 0x1807ea52b: mov rax, rbx
    rax = v9167;

    // 0x1807ea535: mov r8, r11
    r8 = v9179;

    // 0x1807ea546: add rax, rsi
    rax = v9135;

    // 0x1807ea553: add rax, r14
    rax = v9226;

    // 0x1807ea559: add rax, r9
    rax = v9331;

    // 0x1807ea577: imul rax, qword ptr [rbp - 0x48]
    rax = t395;

    // 0x1807ea586: add rcx, rax
    rcx = t396;

    // 0x1807ea5a9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4038;

    // 0x1807ea5ad: imul rax, rsi
    rax = v9480;

    // 0x1807ea5b1: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6284;

    // 0x1807ea5b8: sub rdx, rax
    rdx = t397;

    // 0x1807ea5c5: add rcx, rdx
    rcx = t398;

    // 0x1807ea5c8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6453;

    // 0x1807ea5cc: imul rcx, rdi
    rcx = t399;

    // 0x1807ea5d0: add rcx, rax
    rcx = t400;

    // 0x1807ea5dd: sub rax, rcx
    rax = t401;

    // 0x1807ea5e0: add rcx, qword ptr [rbp - 0x100]
    rcx = t402;

    // 0x1807ea5f1: add rdx, rcx
    rdx = t403;

    // 0x1807ea5f4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6823;

    // 0x1807ea5fb: imul rax, r8
    rax = t404;

    // 0x1807ea5ff: add rdx, rax
    rdx = t405;

    // 0x1807ea613: imul rax, rsi
    rax = v9581;

    // 0x1807ea621: imul rdx, rsi
    rdx = v9587;

    // 0x1807ea632: imul rcx, qword ptr [rbp - 0x18]
    rcx = v9595;

    // 0x1807ea647: imul rsi, rdi
    rsi = t406;

    // 0x1807ea64b: sub rdx, rsi
    rdx = t407;

    // 0x1807ea658: add rdi, rdx
    rdi = t408;

    // 0x1807ea65b: imul rdi, r8
    rdi = t409;

    // 0x1807ea65f: sub rdx, rdi
    rdx = t410;

    // 0x1807ea66c: add r8, rdx
    r8 = t411;

    // 0x1807ea66f: imul r8, qword ptr [rbp - 0x30]
    r8 = t412;

    // 0x1807ea674: sub rdx, r8
    rdx = t413;

    // 0x1807ea681: add r9, rdx
    r9 = t414;

    // 0x1807ea684: imul r9, qword ptr [rbp - 0x28]
    r9 = v9683;

    // 0x1807ea693: add rax, rsi
    rax = t415;

    // 0x1807ea696: add rax, rdi
    rax = t416;

    // 0x1807ea699: add rax, r8
    rax = t417;

    // 0x1807ea69c: add rax, r9
    rax = t418;

    // 0x1807ea69f: add rax, qword ptr [rbp - 0x70]
    rax = t419;

    // 0x1807ea6ad: add rcx, rax
    rcx = t420;

    // 0x1807ea6b0: mov r12, r13
    r12 = v8881;

    // 0x1807ea6ba: pop rbp
    rbp = v2057;

    // 0x18039c11a: mov rsp, r12
    rsp = v9761;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7516;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7933;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8231;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8343;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8732;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8791;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8873;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8910;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8925;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8963;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9008;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9463;

    // 0x18019956d: mov r14, rcx
    r14 = v9803;

    // 0x180199570: movabs rbp, 0xf57e61d515101e84
    rbp = 0xf57e61d515101e84;

    // 0x180199598: mov rdx, rcx
    rdx = v9803;

    // 0x18019959b: imul rdx, rax
    rdx = t421;

    // 0x18019959f: mov r12, rdx
    r12 = v9994;

    // 0x1801995a2: shr r12, 0x20
    r12 = t422;

    // 0x1801995a6: mov rcx, rdx
    rcx = v9994;

    // 0x1801995a9: shr rcx, 0x3c
    rcx = t423;

    // 0x1801995ad: shr r12, cl
    r12 = t424;

    // 0x1801995b0: xor r12, rdx
    r12 = t425;

    // 0x1801995b3: imul r12, rax
    r12 = t426;

    // 0x1801995b7: xor r12, r14
    r12 = t427;

    // 0x1801995c4: imul rax, r12
    rax = t428;

    // 0x1801995cf: neg rax
    rax = t429;

    // 0x1801995e0: imul rax, r12
    rax = t430;

    // 0x1801995eb: neg rax
    rax = t431;

    // 0x1801995ee: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x1801995f2: imul r13, r12
    r13 = t432;

    // 0x1801995fd: neg r13
    r13 = t433;

    // 0x18019960e: imul rax, r12
    rax = t434;

    // 0x18019961c: xor rdi, r14
    rdi = t435;

    // 0x18019961f: xor rdi, rax
    rdi = t436;

    // 0x180199622: imul r8, r12
    r8 = t437;

    // 0x180199632: sub rax, r8
    rax = t438;

    // 0x180199635: mov r8, rdi
    r8 = v10108;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef60;

    // 0x18000fb79: mov r11, rdx
    r11 = v10091;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10057;

    // 0x18000fb89: mov rdx, r8
    rdx = v10140;

    // 0x18000fb8c: imul rdx, rax
    rdx = t439;

    // 0x18000fb90: mov r10, rdx
    r10 = v10198;

    // 0x18000fb93: shr r10, 0x20
    r10 = t440;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10198;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t441;

    // 0x18000fb9e: shr r10, cl
    r10 = t442;

    // 0x18000fba1: xor r10, rdx
    r10 = t443;

    // 0x18000fba4: imul r10, rax
    r10 = t444;

    // 0x18000fba8: xor r10, r8
    r10 = t445;

    // 0x18000fbb5: imul rax, r10
    rax = t446;

    // 0x18000fbc3: xor rcx, rax
    rcx = t447;

    // 0x18000fbd0: imul rax, r10
    rax = t448;

    // 0x18000fbde: xor r8, rax
    r8 = t449;

    // 0x18000fbeb: imul rax, r10
    rax = t450;

    // 0x18000fbf9: xor rsi, rax
    rsi = t451;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10253;

    // 0x18000fc04: mov rax, r10
    rax = v10290;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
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
    *(uint8_t*)0x7fff001fee7f = t459;
    *(uint8_t*)0x7fff001fee7e = t460;
    *(uint8_t*)0x7fff001fee7d = t461;
    *(uint8_t*)0x7fff001fee7c = t462;
    *(uint8_t*)0x7fff001fee7b = t463;
    *(uint8_t*)0x7fff001fee7a = t464;
    *(uint8_t*)0x7fff001fee79 = t465;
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
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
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
    *(uint8_t*)0x7fff001feebf = t473;
    *(uint8_t*)0x7fff001feebe = t474;
    *(uint8_t*)0x7fff001feebd = t475;
    *(uint8_t*)0x7fff001feebc = t476;
    *(uint8_t*)0x7fff001feebb = t477;
    *(uint8_t*)0x7fff001feeba = t478;
    *(uint8_t*)0x7fff001feeb9 = t479;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t480;
    *(uint8_t*)0x7fff001feec6 = t481;
    *(uint8_t*)0x7fff001feec5 = t482;
    *(uint8_t*)0x7fff001feec4 = t483;
    *(uint8_t*)0x7fff001feec3 = t484;
    *(uint8_t*)0x7fff001feec2 = t485;
    *(uint8_t*)0x7fff001feec1 = t486;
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
    *(uint8_t*)0x7fff001feee7 = t487;
    *(uint8_t*)0x7fff001feee6 = t488;
    *(uint8_t*)0x7fff001feee5 = t489;
    *(uint8_t*)0x7fff001feee4 = t490;
    *(uint8_t*)0x7fff001feee3 = t491;
    *(uint8_t*)0x7fff001feee2 = t492;
    *(uint8_t*)0x7fff001feee1 = t493;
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
    *(uint8_t*)0x7fff001feeff = t494;
    *(uint8_t*)0x7fff001feefe = t495;
    *(uint8_t*)0x7fff001feefd = t496;
    *(uint8_t*)0x7fff001feefc = t497;
    *(uint8_t*)0x7fff001feefb = t498;
    *(uint8_t*)0x7fff001feefa = t499;
    *(uint8_t*)0x7fff001feef9 = t500;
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
    *(uint8_t*)0x7fff001fef0f = t501;
    *(uint8_t*)0x7fff001fef0e = t502;
    *(uint8_t*)0x7fff001fef0d = t503;
    *(uint8_t*)0x7fff001fef0c = t504;
    *(uint8_t*)0x7fff001fef0b = t505;
    *(uint8_t*)0x7fff001fef0a = t506;
    *(uint8_t*)0x7fff001fef09 = t507;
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
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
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
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t522;
    *(uint8_t*)0x7fff001fef7e = t523;
    *(uint8_t*)0x7fff001fef7d = t524;
    *(uint8_t*)0x7fff001fef7c = t525;
    *(uint8_t*)0x7fff001fef7b = t526;
    *(uint8_t*)0x7fff001fef7a = t527;
    *(uint8_t*)0x7fff001fef79 = t528;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t529;
    *(uint8_t*)0x7fff001fefbe = t530;
    *(uint8_t*)0x7fff001fefbd = t531;
    *(uint8_t*)0x7fff001fefbc = t532;
    *(uint8_t*)0x7fff001fefbb = t533;
    *(uint8_t*)0x7fff001fefba = t534;
    *(uint8_t*)0x7fff001fefb9 = t535;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dedc8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815deafc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815deb0d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807e8f32: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807e8f48: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t536;
    *(uint8_t*)0x7fff001fedae = t537;
    *(uint8_t*)0x7fff001fedad = t538;
    *(uint8_t*)0x7fff001fedac = t539;
    *(uint8_t*)0x7fff001fedab = t540;
    *(uint8_t*)0x7fff001fedaa = t541;
    *(uint8_t*)0x7fff001feda9 = t542;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1807e8f63: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb0f46d43cf42ca71;

    // 0x1807e8f69: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v2826;

    // 0x1807e8f7c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x43a31ab8806b193b;

    // 0x1807e8f82: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2856;

    // 0x1807e8f95: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8992e3baf913346a;

    // 0x1807e8f9b: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x1807e8fa8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8992e3baf9133469;

    // 0x1807e8fbb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x43a31ab8806b193c;

    // 0x1807e8fc1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2926;

    // 0x1807e8fd1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb0f46d43cf42ca72;

    // 0x1807e8fd4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xef;
    *(uint8_t*)0x7fff001fede6 = 0x29;
    *(uint8_t*)0x7fff001fede5 = 0xfe;
    *(uint8_t*)0x7fff001fede4 = 0xf2;
    *(uint8_t*)0x7fff001fede3 = 0xcb;
    *(uint8_t*)0x7fff001fede2 = 0x61;
    *(uint8_t*)0x7fff001fede1 = 0xc7;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1807e8fdb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2967;

    // 0x1807e8fed: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t543;
    *(uint8_t*)0x7fff001fee16 = t544;
    *(uint8_t*)0x7fff001fee15 = t545;
    *(uint8_t*)0x7fff001fee14 = t546;
    *(uint8_t*)0x7fff001fee13 = t547;
    *(uint8_t*)0x7fff001fee12 = t548;
    *(uint8_t*)0x7fff001fee11 = t549;
    *(uint64_t*)0x7fff001fee10 = v2990;

    // 0x1807e900e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xd1;
    *(uint8_t*)0x7fff001fed3e = 0x69;
    *(uint8_t*)0x7fff001fed3d = 0x56;
    *(uint8_t*)0x7fff001fed3c = 0x71;
    *(uint8_t*)0x7fff001fed3b = 0x21;
    *(uint8_t*)0x7fff001fed3a = 0x83;
    *(uint8_t*)0x7fff001fed39 = 0xbe;
    *(uint64_t*)0x7fff001fed38 = v3023;

    // 0x1807e901e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v3044;

    // 0x1807e90e0: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3205;

    // 0x1807e90fc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e9103: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3327;

    // 0x1807e911d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e9124: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3366;

    // 0x1807e913b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e9141: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3398;

    // 0x1807e9150: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3007;

    // 0x1807e9167: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3440;

    // 0x1807e917b: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3069;

    // 0x1807e91dd: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x8a;
    *(uint8_t*)0x7fff001fec96 = 0x7d;
    *(uint8_t*)0x7fff001fec95 = 0xdd;
    *(uint8_t*)0x7fff001fec94 = 0xa0;
    *(uint8_t*)0x7fff001fec93 = 0x21;
    *(uint8_t*)0x7fff001fec92 = 0xd1;
    *(uint8_t*)0x7fff001fec91 = 0xec;
    *(uint64_t*)0x7fff001fec90 = v3581;

    // 0x1807e9231: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t550;
    *(uint8_t*)0x7fff001fec8e = t551;
    *(uint8_t*)0x7fff001fec8d = t552;
    *(uint8_t*)0x7fff001fec8c = t553;
    *(uint8_t*)0x7fff001fec8b = t554;
    *(uint8_t*)0x7fff001fec8a = t555;
    *(uint8_t*)0x7fff001fec89 = t556;
    *(uint64_t*)0x7fff001fec88 = v3647;

    // 0x1807e9278: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3724;

    // 0x1807e9283: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x2e;
    *(uint8_t*)0x7fff001fec86 = 0x96;
    *(uint8_t*)0x7fff001fec85 = 0xa9;
    *(uint8_t*)0x7fff001fec84 = 0x8e;
    *(uint8_t*)0x7fff001fec83 = 0xde;
    *(uint8_t*)0x7fff001fec82 = 0x7c;
    *(uint8_t*)0x7fff001fec81 = 0x41;
    *(uint64_t*)0x7fff001fec80 = v3741;

    // 0x1807e92a9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xac;
    *(uint8_t*)0x7fff001fed36 = 0xe2;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x7f;
    *(uint8_t*)0x7fff001fed33 = 0x3;
    *(uint8_t*)0x7fff001fed32 = 0x80;
    *(uint8_t*)0x7fff001fed31 = 0xbd;
    *(uint64_t*)0x7fff001fed30 = v3766;

    // 0x1807e92b4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t557;
    *(uint8_t*)0x7fff001fee06 = t558;
    *(uint8_t*)0x7fff001fee05 = t559;
    *(uint8_t*)0x7fff001fee04 = t560;
    *(uint8_t*)0x7fff001fee03 = t561;
    *(uint8_t*)0x7fff001fee02 = t562;
    *(uint8_t*)0x7fff001fee01 = t563;
    *(uint64_t*)0x7fff001fee00 = v3779;

    // 0x1807e92bc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t564;
    *(uint8_t*)0x7fff001fecf6 = t565;
    *(uint8_t*)0x7fff001fecf5 = t566;
    *(uint8_t*)0x7fff001fecf4 = t567;
    *(uint8_t*)0x7fff001fecf3 = t568;
    *(uint8_t*)0x7fff001fecf2 = t569;
    *(uint8_t*)0x7fff001fecf1 = t570;
    *(uint64_t*)0x7fff001fecf0 = v3792;

    // 0x1807e92c7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3805;

    // 0x1807e92d2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t571;
    *(uint8_t*)0x7fff001fed9e = t572;
    *(uint8_t*)0x7fff001fed9d = t573;
    *(uint8_t*)0x7fff001fed9c = t574;
    *(uint8_t*)0x7fff001fed9b = t575;
    *(uint8_t*)0x7fff001fed9a = t576;
    *(uint8_t*)0x7fff001fed99 = t577;
    *(uint64_t*)0x7fff001fed98 = v3818;

    // 0x1807e92e0: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t578;
    *(uint8_t*)0x7fff001fecde = t579;
    *(uint8_t*)0x7fff001fecdd = t580;
    *(uint8_t*)0x7fff001fecdc = t581;
    *(uint8_t*)0x7fff001fecdb = t582;
    *(uint8_t*)0x7fff001fecda = t583;
    *(uint8_t*)0x7fff001fecd9 = t584;
    *(uint64_t*)0x7fff001fecd8 = v3831;

    // 0x1807e92ee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t585;
    *(uint8_t*)0x7fff001fed96 = t586;
    *(uint8_t*)0x7fff001fed95 = t587;
    *(uint8_t*)0x7fff001fed94 = t588;
    *(uint8_t*)0x7fff001fed93 = t589;
    *(uint8_t*)0x7fff001fed92 = t590;
    *(uint8_t*)0x7fff001fed91 = t591;
    *(uint64_t*)0x7fff001fed90 = v3844;

    // 0x1807e9303: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t592;
    *(uint8_t*)0x7fff001fecce = t593;
    *(uint8_t*)0x7fff001feccd = t594;
    *(uint8_t*)0x7fff001feccc = t595;
    *(uint8_t*)0x7fff001feccb = t596;
    *(uint8_t*)0x7fff001fecca = t597;
    *(uint8_t*)0x7fff001fecc9 = t598;
    *(uint64_t*)0x7fff001fecc8 = v3859;

    // 0x1807e9311: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t599;
    *(uint8_t*)0x7fff001fed4e = t600;
    *(uint8_t*)0x7fff001fed4d = t601;
    *(uint8_t*)0x7fff001fed4c = t602;
    *(uint8_t*)0x7fff001fed4b = t603;
    *(uint8_t*)0x7fff001fed4a = t604;
    *(uint8_t*)0x7fff001fed49 = t605;
    *(uint64_t*)0x7fff001fed48 = v3872;

    // 0x1807e931f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t606;
    *(uint8_t*)0x7fff001fecb6 = t607;
    *(uint8_t*)0x7fff001fecb5 = t608;
    *(uint8_t*)0x7fff001fecb4 = t609;
    *(uint8_t*)0x7fff001fecb3 = t610;
    *(uint8_t*)0x7fff001fecb2 = t611;
    *(uint8_t*)0x7fff001fecb1 = t612;
    *(uint64_t*)0x7fff001fecb0 = v3885;

    // 0x1807e932d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t613;
    *(uint8_t*)0x7fff001fed8e = t614;
    *(uint8_t*)0x7fff001fed8d = t615;
    *(uint8_t*)0x7fff001fed8c = t616;
    *(uint8_t*)0x7fff001fed8b = t617;
    *(uint8_t*)0x7fff001fed8a = t618;
    *(uint8_t*)0x7fff001fed89 = t619;
    *(uint64_t*)0x7fff001fed88 = v3898;

    // 0x1807e933b: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3911;

    // 0x1807e935b: movdqu xmmword ptr [rax + r15], xmm0
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0xff;
    *(uint8_t*)0x7fff001fec3d = 0xff;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xff;
    *(uint8_t*)0x7fff001fec38 = 0xff;
    *(uint128_t*)0x7fff001fec30 = 0xffffffffffffffffd16956712183be04;

    // 0x1807e9364: mov qword ptr [rbp - 0x1c0], r13
    *(uint8_t*)0x7fff001fec77 = 0x6e;
    *(uint8_t*)0x7fff001fec76 = 0xf9;
    *(uint8_t*)0x7fff001fec75 = 0x97;
    *(uint8_t*)0x7fff001fec74 = 0x64;
    *(uint8_t*)0x7fff001fec73 = 0x3d;
    *(uint8_t*)0x7fff001fec72 = 0xf2;
    *(uint8_t*)0x7fff001fec71 = 0x9a;
    *(uint64_t*)0x7fff001fec70 = v3951;

    // 0x1807e9375: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x4b;
    *(uint8_t*)0x7fff001fed86 = 0x5c;
    *(uint8_t*)0x7fff001fed85 = 0x7b;
    *(uint8_t*)0x7fff001fed84 = 0xde;
    *(uint8_t*)0x7fff001fed83 = 0x52;
    *(uint8_t*)0x7fff001fed82 = 0x8c;
    *(uint8_t*)0x7fff001fed81 = 0x55;
    *(uint64_t*)0x7fff001fed80 = v3972;

    // 0x1807e937f: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x6e;
    *(uint8_t*)0x7fff001fecae = 0xf9;
    *(uint8_t*)0x7fff001fecad = 0x97;
    *(uint8_t*)0x7fff001fecac = 0x64;
    *(uint8_t*)0x7fff001fecab = 0x3d;
    *(uint8_t*)0x7fff001fecaa = 0xf2;
    *(uint8_t*)0x7fff001feca9 = 0x9a;
    *(uint64_t*)0x7fff001feca8 = v3991;

    // 0x1807e9389: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x4b;
    *(uint8_t*)0x7fff001feca6 = 0x5c;
    *(uint8_t*)0x7fff001feca5 = 0x7b;
    *(uint8_t*)0x7fff001feca4 = 0xde;
    *(uint8_t*)0x7fff001feca3 = 0x52;
    *(uint8_t*)0x7fff001feca2 = 0x8c;
    *(uint8_t*)0x7fff001feca1 = 0x55;
    *(uint64_t*)0x7fff001feca0 = v4010;

    // 0x1807e939b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4038;

    // 0x1807e93ba: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4069;

    // 0x1807e93e0: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4108;

    // 0x1807e93e7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v3857;

    // 0x1807e93f8: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t620;
    *(uint8_t*)0x7fff001fecd6 = t621;
    *(uint8_t*)0x7fff001fecd5 = t622;
    *(uint8_t*)0x7fff001fecd4 = t623;
    *(uint8_t*)0x7fff001fecd3 = t624;
    *(uint8_t*)0x7fff001fecd2 = t625;
    *(uint8_t*)0x7fff001fecd1 = t626;
    *(uint64_t*)0x7fff001fecd0 = v4152;

    // 0x1807e9459: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x2e;
    *(uint8_t*)0x7fff001fecc6 = 0x96;
    *(uint8_t*)0x7fff001fecc5 = 0xa9;
    *(uint8_t*)0x7fff001fecc4 = 0x8e;
    *(uint8_t*)0x7fff001fecc3 = 0xde;
    *(uint8_t*)0x7fff001fecc2 = 0x7c;
    *(uint8_t*)0x7fff001fecc1 = 0x41;
    *(uint64_t*)0x7fff001fecc0 = v4270;

    // 0x1807e946d: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4291;

    // 0x1807e949d: movdqu xmmword ptr [rdx + rcx], xmm1
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1807e94da: mov dword ptr [rcx + r12], ebx
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint8_t*)0x10 = 0x0;
    *(uint32_t*)0x10 = 0x0;

    // 0x1807e957c: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4513;

    // 0x1807e95dd: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4673;

    // 0x1807e95e7: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v4682;

    // 0x1807e95f8: mov dword ptr [rbp - 0xb4], r11d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x1807e961a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1807e9642: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807e9649: mov dword ptr [rbp - 0xb8], r14d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x1;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x1807e9659: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4844;

    // 0x1807e96c0: mov dword ptr [rdx + rsi], ecx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1807e972f: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec30 = v5088;

    // 0x1807e9779: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec37 = t627;
    *(uint8_t*)0x7fff001fec36 = t628;
    *(uint8_t*)0x7fff001fec35 = t629;
    *(uint8_t*)0x7fff001fec34 = t630;
    *(uint8_t*)0x7fff001fec33 = t631;
    *(uint8_t*)0x7fff001fec32 = t632;
    *(uint8_t*)0x7fff001fec31 = t633;
    *(uint64_t*)0x7fff001fec30 = v5180;

    // 0x1807e98f0: cmp r11, 1
    *(bytes<0>*)<sym> = t634;

    // 0x1807e98f4: sbb r14d, -1
    *(bytes<0>*)<sym> = t635;

    // 0x1807e98f8: cmp r15, 8
    *(bytes<0>*)<sym> = t636;

    // 0x1807e98fc: sbb r14d, 0
    *(bytes<0>*)<sym> = t637;

    // 0x1807e9900: neg r14d
    *(bytes<0>*)<sym> = t638;

    // 0x1807e9903: shr r14d, 0x17
    *(bytes<0>*)<sym> = t639;

    // 0x1807e9907: and r14d, 1
    *(bytes<0>*)<sym> = t640;

    // 0x1807e990f: mov r11d, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x1807e9928: movzx eax, bl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x1807e992b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t644;
    *(uint8_t*)0x7fff001fed5e = t645;
    *(uint8_t*)0x7fff001fed5d = t646;
    *(uint8_t*)0x7fff001fed5c = t647;
    *(uint8_t*)0x7fff001fed5b = t648;
    *(uint8_t*)0x7fff001fed5a = t649;
    *(uint8_t*)0x7fff001fed59 = t650;
    *(uint64_t*)0x7fff001fed58 = v5722;

    // 0x1807e99a0: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xa8;
    *(uint8_t*)0x7fff001fece6 = 0x73;
    *(uint8_t*)0x7fff001fece5 = 0xf3;
    *(uint8_t*)0x7fff001fece4 = 0xa1;
    *(uint8_t*)0x7fff001fece3 = 0x2;
    *(uint8_t*)0x7fff001fece2 = 0xeb;
    *(uint8_t*)0x7fff001fece1 = 0x4c;
    *(uint64_t*)0x7fff001fece0 = v5868;

    // 0x1807e9a09: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5985;

    // 0x1807e9a20: cmp r9, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x1807e9a26: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6026;

    // 0x1807e9a70: cmp r11, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x1807e9a76: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6120;

    // 0x1807e9a81: mov byte ptr [rbp - 9], r14b
    *(uint8_t*)0x7fff001fee27 = t653;
    *(uint8_t*)0x7fff001fee27 = t653;

    // 0x1807e9ac0: cmp r11, rcx
    *(bytes<0>*)<sym> = t654;

    // 0x1807e9ac6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6214;

    // 0x1807e9acd: mov byte ptr [rbp - 7], dl
    *(uint8_t*)0x7fff001fee29 = t655;
    *(uint8_t*)0x7fff001fee29 = t655;

    // 0x1807e9aff: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t656;
    *(uint8_t*)0x7fff001fecfe = t657;
    *(uint8_t*)0x7fff001fecfd = t658;
    *(uint8_t*)0x7fff001fecfc = t659;
    *(uint8_t*)0x7fff001fecfb = t660;
    *(uint8_t*)0x7fff001fecfa = t661;
    *(uint8_t*)0x7fff001fecf9 = t662;
    *(uint64_t*)0x7fff001fecf8 = v6284;

    // 0x1807e9b81: movzx ecx, r14b
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x1807e9b85: and ecx, r12d
    *(bytes<0>*)<sym> = t665;

    // 0x1807e9b88: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t666;
    *(uint8_t*)0x7fff001fedfe = t667;
    *(uint8_t*)0x7fff001fedfd = t668;
    *(uint8_t*)0x7fff001fedfc = t669;
    *(uint8_t*)0x7fff001fedfb = t670;
    *(uint8_t*)0x7fff001fedfa = t671;
    *(uint8_t*)0x7fff001fedf9 = t672;
    *(uint64_t*)0x7fff001fedf8 = v6453;

    // 0x1807e9b9d: cmp r9, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x1807e9ba3: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = t674;
    *(uint8_t*)0x7fff001fee2b = t674;

    // 0x1807e9be2: cmp r11, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x1807e9be8: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t676;
    *(uint8_t*)0x7fff001fee2a = t676;

    // 0x1807e9c26: cmp r11, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x1807e9c2d: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t678;
    *(uint8_t*)0x7fff001fee2c = t678;

    // 0x1807e9c93: movzx edi, bl
    *(bytes<0>*)<sym> = t679;
    *(bytes<0>*)<sym> = t680;

    // 0x1807e9c99: and edi, esi
    *(bytes<0>*)<sym> = t681;

    // 0x1807e9c9b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t682;
    *(uint8_t*)0x7fff001fed76 = t683;
    *(uint8_t*)0x7fff001fed75 = t684;
    *(uint8_t*)0x7fff001fed74 = t685;
    *(uint8_t*)0x7fff001fed73 = t686;
    *(uint8_t*)0x7fff001fed72 = t687;
    *(uint8_t*)0x7fff001fed71 = t688;
    *(uint64_t*)0x7fff001fed70 = v6781;

    // 0x1807e9cac: movzx r15d, cl
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x1807e9cb0: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t691;
    *(uint8_t*)0x7fff001fed6e = t692;
    *(uint8_t*)0x7fff001fed6d = t693;
    *(uint8_t*)0x7fff001fed6c = t694;
    *(uint8_t*)0x7fff001fed6b = t695;
    *(uint8_t*)0x7fff001fed6a = t696;
    *(uint8_t*)0x7fff001fed69 = t697;
    *(uint64_t*)0x7fff001fed68 = v6810;

    // 0x1807e9ccb: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t698;
    *(uint8_t*)0x7fff001fed66 = t699;
    *(uint8_t*)0x7fff001fed65 = t700;
    *(uint8_t*)0x7fff001fed64 = t701;
    *(uint8_t*)0x7fff001fed63 = t702;
    *(uint8_t*)0x7fff001fed62 = t703;
    *(uint8_t*)0x7fff001fed61 = t704;
    *(uint64_t*)0x7fff001fed60 = v6823;

    // 0x1807e9ce2: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t705;
    *(uint8_t*)0x7fff001fed16 = t706;
    *(uint8_t*)0x7fff001fed15 = t707;
    *(uint8_t*)0x7fff001fed14 = t708;
    *(uint8_t*)0x7fff001fed13 = t709;
    *(uint8_t*)0x7fff001fed12 = t710;
    *(uint8_t*)0x7fff001fed11 = t711;
    *(uint64_t*)0x7fff001fed10 = v6864;

    // 0x1807e9ced: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t712;
    *(uint8_t*)0x7fff001fee2d = t712;

    // 0x1807e9d2d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t713;
    *(uint8_t*)0x7fff001fed1e = t714;
    *(uint8_t*)0x7fff001fed1d = t715;
    *(uint8_t*)0x7fff001fed1c = t716;
    *(uint8_t*)0x7fff001fed1b = t717;
    *(uint8_t*)0x7fff001fed1a = t718;
    *(uint8_t*)0x7fff001fed19 = t719;
    *(uint64_t*)0x7fff001fed18 = v6948;

    // 0x1807e9d37: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t720;
    *(uint8_t*)0x7fff001fee2e = t720;

    // 0x1807e9d75: cmp r10, rcx
    *(bytes<0>*)<sym> = t721;

    // 0x1807e9d86: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t722;
    *(uint8_t*)0x7fff001fedf6 = t723;
    *(uint8_t*)0x7fff001fedf5 = t724;
    *(uint8_t*)0x7fff001fedf4 = t725;
    *(uint8_t*)0x7fff001fedf3 = t726;
    *(uint8_t*)0x7fff001fedf2 = t727;
    *(uint8_t*)0x7fff001fedf1 = t728;
    *(uint64_t*)0x7fff001fedf0 = v7054;

    // 0x1807e9d8d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7067;

    // 0x1807e9d98: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t729;
    *(uint8_t*)0x7fff001fee2f = t729;

    // 0x1807e9de7: movzx ecx, bl
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x1807e9df1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t732;
    *(uint8_t*)0x7fff001fee06 = t733;
    *(uint8_t*)0x7fff001fee05 = t734;
    *(uint8_t*)0x7fff001fee04 = t735;
    *(uint8_t*)0x7fff001fee03 = t736;
    *(uint8_t*)0x7fff001fee02 = t737;
    *(uint8_t*)0x7fff001fee01 = t738;
    *(uint64_t*)0x7fff001fee00 = v7180;

    // 0x1807e9e30: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7269;

    // 0x1807e9e37: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t739;
    *(uint8_t*)0x7fff001fedc6 = t740;
    *(uint8_t*)0x7fff001fedc5 = t741;
    *(uint8_t*)0x7fff001fedc4 = t742;
    *(uint8_t*)0x7fff001fedc3 = t743;
    *(uint8_t*)0x7fff001fedc2 = t744;
    *(uint8_t*)0x7fff001fedc1 = t745;
    *(uint64_t*)0x7fff001fedc0 = v7291;

    // 0x1807e9eae: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v7397;

    // 0x1807e9ffc: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0xb6;
    *(uint8_t*)0x7fff001fed9e = 0x5c;
    *(uint8_t*)0x7fff001fed9d = 0x5c;
    *(uint8_t*)0x7fff001fed9c = 0x4a;
    *(uint8_t*)0x7fff001fed9b = 0xc9;
    *(uint8_t*)0x7fff001fed9a = 0x9a;
    *(uint8_t*)0x7fff001fed99 = 0x1d;
    *(uint64_t*)0x7fff001fed98 = v7812;

    // 0x1807ea17f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t746;
    *(uint8_t*)0x7fff001fee46 = t747;
    *(uint8_t*)0x7fff001fee45 = t748;
    *(uint8_t*)0x7fff001fee44 = t749;
    *(uint8_t*)0x7fff001fee43 = t750;
    *(uint8_t*)0x7fff001fee42 = t751;
    *(uint8_t*)0x7fff001fee41 = t752;
    *(uint64_t*)0x7fff001fee40 = v8267;

    // 0x1807ea183: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t753;
    *(uint8_t*)0x7fff001fee7e = t754;
    *(uint8_t*)0x7fff001fee7d = t755;
    *(uint8_t*)0x7fff001fee7c = t756;
    *(uint8_t*)0x7fff001fee7b = t757;
    *(uint8_t*)0x7fff001fee7a = t758;
    *(uint8_t*)0x7fff001fee79 = t759;
    *(uint64_t*)0x7fff001fee78 = v7516;

    // 0x1807ea188: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t760;
    *(uint8_t*)0x7fff001feebe = t761;
    *(uint8_t*)0x7fff001feebd = t762;
    *(uint8_t*)0x7fff001feebc = t763;
    *(uint8_t*)0x7fff001feebb = t764;
    *(uint8_t*)0x7fff001feeba = t765;
    *(uint8_t*)0x7fff001feeb9 = t766;
    *(uint64_t*)0x7fff001feeb8 = v7933;

    // 0x1807ea18d: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t767;
    *(uint8_t*)0x7fff001feec6 = t768;
    *(uint8_t*)0x7fff001feec5 = t769;
    *(uint8_t*)0x7fff001feec4 = t770;
    *(uint8_t*)0x7fff001feec3 = t771;
    *(uint8_t*)0x7fff001feec2 = t772;
    *(uint8_t*)0x7fff001feec1 = t773;
    *(uint64_t*)0x7fff001feec0 = v8231;

    // 0x1807ea19f: and edx, eax
    *(bytes<0>*)<sym> = t774;

    // 0x1807ea1b6: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t775;
    *(uint8_t*)0x7fff001feee6 = t776;
    *(uint8_t*)0x7fff001feee5 = t777;
    *(uint8_t*)0x7fff001feee4 = t778;
    *(uint8_t*)0x7fff001feee3 = t779;
    *(uint8_t*)0x7fff001feee2 = t780;
    *(uint8_t*)0x7fff001feee1 = t781;
    *(uint64_t*)0x7fff001feee0 = v8343;

    // 0x1807ea293: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t782;
    *(uint8_t*)0x7fff001fed8e = t783;
    *(uint8_t*)0x7fff001fed8d = t784;
    *(uint8_t*)0x7fff001fed8c = t785;
    *(uint8_t*)0x7fff001fed8b = t786;
    *(uint8_t*)0x7fff001fed8a = t787;
    *(uint8_t*)0x7fff001fed89 = t788;
    *(uint64_t*)0x7fff001fed88 = v8572;

    // 0x1807ea2c1: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t789;
    *(uint8_t*)0x7fff001fedf6 = t790;
    *(uint8_t*)0x7fff001fedf5 = t791;
    *(uint8_t*)0x7fff001fedf4 = t792;
    *(uint8_t*)0x7fff001fedf3 = t793;
    *(uint8_t*)0x7fff001fedf2 = t794;
    *(uint8_t*)0x7fff001fedf1 = t795;
    *(uint64_t*)0x7fff001fedf0 = v8629;

    // 0x1807ea303: mov qword ptr [rax + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t796;
    *(uint8_t*)0x7fff001feefe = t797;
    *(uint8_t*)0x7fff001feefd = t798;
    *(uint8_t*)0x7fff001feefc = t799;
    *(uint8_t*)0x7fff001feefb = t800;
    *(uint8_t*)0x7fff001feefa = t801;
    *(uint8_t*)0x7fff001feef9 = t802;
    *(uint64_t*)0x7fff001feef8 = v8732;

    // 0x1807ea321: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t803;
    *(uint8_t*)0x7fff001fedee = t804;
    *(uint8_t*)0x7fff001feded = t805;
    *(uint8_t*)0x7fff001fedec = t806;
    *(uint8_t*)0x7fff001fedeb = t807;
    *(uint8_t*)0x7fff001fedea = t808;
    *(uint8_t*)0x7fff001fede9 = t809;
    *(uint64_t*)0x7fff001fede8 = v8755;

    // 0x1807ea33a: mov qword ptr [rax + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t810;
    *(uint8_t*)0x7fff001fef0e = t811;
    *(uint8_t*)0x7fff001fef0d = t812;
    *(uint8_t*)0x7fff001fef0c = t813;
    *(uint8_t*)0x7fff001fef0b = t814;
    *(uint8_t*)0x7fff001fef0a = t815;
    *(uint8_t*)0x7fff001fef09 = t816;
    *(uint64_t*)0x7fff001fef08 = v8791;

    // 0x1807ea37d: mov qword ptr [rax + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t817;
    *(uint8_t*)0x7fff001fef36 = t818;
    *(uint8_t*)0x7fff001fef35 = t819;
    *(uint8_t*)0x7fff001fef34 = t820;
    *(uint8_t*)0x7fff001fef33 = t821;
    *(uint8_t*)0x7fff001fef32 = t822;
    *(uint8_t*)0x7fff001fef31 = t823;
    *(uint64_t*)0x7fff001fef30 = v8873;

    // 0x1807ea3a7: mov qword ptr [rax + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t824;
    *(uint8_t*)0x7fff001fef66 = t825;
    *(uint8_t*)0x7fff001fef65 = t826;
    *(uint8_t*)0x7fff001fef64 = t827;
    *(uint8_t*)0x7fff001fef63 = t828;
    *(uint8_t*)0x7fff001fef62 = t829;
    *(uint8_t*)0x7fff001fef61 = t830;
    *(uint64_t*)0x7fff001fef60 = v8910;

    // 0x1807ea43a: movzx r8d, bl
    *(bytes<0>*)<sym> = t831;
    *(bytes<0>*)<sym> = t832;

    // 0x1807ea43e: and r8d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t833;

    // 0x1807ea452: mov esi, ebx
    *(bytes<0>*)<sym> = t834;

    // 0x1807ea45b: and r9d, r11d
    *(bytes<0>*)<sym> = t835;

    // 0x1807ea464: movzx esi, bl
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x1807ea485: mov edi, ebx
    *(bytes<0>*)<sym> = t838;

    // 0x1807ea4a9: mov qword ptr [rax + 0x138], r12
    *(uint8_t*)0x7fff001fef7f = t839;
    *(uint8_t*)0x7fff001fef7e = t840;
    *(uint8_t*)0x7fff001fef7d = t841;
    *(uint8_t*)0x7fff001fef7c = t842;
    *(uint8_t*)0x7fff001fef7b = t843;
    *(uint8_t*)0x7fff001fef7a = t844;
    *(uint8_t*)0x7fff001fef79 = t845;
    *(uint64_t*)0x7fff001fef78 = v8925;

    // 0x1807ea4b6: movzx eax, dil
    *(bytes<0>*)<sym> = t846;
    *(bytes<0>*)<sym> = t847;

    // 0x1807ea53f: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t848;
    *(uint8_t*)0x7fff001fefb6 = t849;
    *(uint8_t*)0x7fff001fefb5 = t850;
    *(uint8_t*)0x7fff001fefb4 = t851;
    *(uint8_t*)0x7fff001fefb3 = t852;
    *(uint8_t*)0x7fff001fefb2 = t853;
    *(uint8_t*)0x7fff001fefb1 = t854;
    *(uint64_t*)0x7fff001fefb0 = v8963;

    // 0x1807ea54c: mov qword ptr [r13 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t855;
    *(uint8_t*)0x7fff001fefbe = t856;
    *(uint8_t*)0x7fff001fefbd = t857;
    *(uint8_t*)0x7fff001fefbc = t858;
    *(uint8_t*)0x7fff001fefbb = t859;
    *(uint8_t*)0x7fff001fefba = t860;
    *(uint8_t*)0x7fff001fefb9 = t861;
    *(uint64_t*)0x7fff001fefb8 = v9008;

    // 0x1807ea55f: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9409;

    // 0x1807ea566: mov qword ptr [r13 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v9417;

    // 0x1807ea591: mov qword ptr [r13 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9463;

    // 0x1807ea602: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t862;
    *(uint8_t*)0x7fff001fefde = t863;
    *(uint8_t*)0x7fff001fefdd = t864;
    *(uint8_t*)0x7fff001fefdc = t865;
    *(uint8_t*)0x7fff001fefdb = t866;
    *(uint8_t*)0x7fff001fefda = t867;
    *(uint8_t*)0x7fff001fefd9 = t868;
    *(uint64_t*)0x7fff001fefd8 = v9562;

    // 0x18039c11d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x18039c122;

    // 0x18039c12a: call 0x180199558
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc1;
    *(uint64_t*)0x7fff001feff8 = 0x18039c12f;

    // 0x180199558: push r15
    *(uint8_t*)0x7fff001feff7 = t869;
    *(uint8_t*)0x7fff001feff6 = t870;
    *(uint8_t*)0x7fff001feff5 = t871;
    *(uint8_t*)0x7fff001feff4 = t872;
    *(uint8_t*)0x7fff001feff3 = t873;
    *(uint8_t*)0x7fff001feff2 = t874;
    *(uint8_t*)0x7fff001feff1 = t875;
    *(uint64_t*)0x7fff001feff0 = v9811;

    // 0x18019955a: push r14
    *(uint8_t*)0x7fff001fefef = t876;
    *(uint8_t*)0x7fff001fefee = t877;
    *(uint8_t*)0x7fff001fefed = t878;
    *(uint8_t*)0x7fff001fefec = t879;
    *(uint8_t*)0x7fff001fefeb = t880;
    *(uint8_t*)0x7fff001fefea = t881;
    *(uint8_t*)0x7fff001fefe9 = t882;
    *(uint64_t*)0x7fff001fefe8 = v9815;

    // 0x18019955c: push r13
    *(uint8_t*)0x7fff001fefe7 = t883;
    *(uint8_t*)0x7fff001fefe6 = t884;
    *(uint8_t*)0x7fff001fefe5 = t885;
    *(uint8_t*)0x7fff001fefe4 = t886;
    *(uint8_t*)0x7fff001fefe3 = t887;
    *(uint8_t*)0x7fff001fefe2 = t888;
    *(uint8_t*)0x7fff001fefe1 = t889;
    *(uint64_t*)0x7fff001fefe0 = v9835;

    // 0x18019955e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9825;

    // 0x180199560: push rsi
    *(uint8_t*)0x7fff001fefd7 = t890;
    *(uint8_t*)0x7fff001fefd6 = t891;
    *(uint8_t*)0x7fff001fefd5 = t892;
    *(uint8_t*)0x7fff001fefd4 = t893;
    *(uint8_t*)0x7fff001fefd3 = t894;
    *(uint8_t*)0x7fff001fefd2 = t895;
    *(uint8_t*)0x7fff001fefd1 = t896;
    *(uint64_t*)0x7fff001fefd0 = v9831;

    // 0x180199561: push rdi
    *(uint8_t*)0x7fff001fefcf = t897;
    *(uint8_t*)0x7fff001fefce = t898;
    *(uint8_t*)0x7fff001fefcd = t899;
    *(uint8_t*)0x7fff001fefcc = t900;
    *(uint8_t*)0x7fff001fefcb = t901;
    *(uint8_t*)0x7fff001fefca = t902;
    *(uint8_t*)0x7fff001fefc9 = t903;
    *(uint64_t*)0x7fff001fefc8 = v9789;

    // 0x180199562: push rbp
    *(uint8_t*)0x7fff001fefc7 = t904;
    *(uint8_t*)0x7fff001fefc6 = t905;
    *(uint8_t*)0x7fff001fefc5 = t906;
    *(uint8_t*)0x7fff001fefc4 = t907;
    *(uint8_t*)0x7fff001fefc3 = t908;
    *(uint8_t*)0x7fff001fefc2 = t909;
    *(uint8_t*)0x7fff001fefc1 = t910;
    *(uint64_t*)0x7fff001fefc0 = v9845;

    // 0x180199563: push rbx
    *(uint8_t*)0x7fff001fefbf = t911;
    *(uint8_t*)0x7fff001fefbe = t912;
    *(uint8_t*)0x7fff001fefbd = t913;
    *(uint8_t*)0x7fff001fefbc = t914;
    *(uint8_t*)0x7fff001fefbb = t915;
    *(uint8_t*)0x7fff001fefba = t916;
    *(uint8_t*)0x7fff001fefb9 = t917;
    *(uint64_t*)0x7fff001fefb8 = v9823;

    // 0x180199568: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = t918;
    *(uint8_t*)0x7fff001fefb6 = t919;
    *(uint8_t*)0x7fff001fefb5 = t920;
    *(uint8_t*)0x7fff001fefb4 = t921;
    *(uint8_t*)0x7fff001fefb3 = t922;
    *(uint8_t*)0x7fff001fefb2 = t923;
    *(uint8_t*)0x7fff001fefb1 = t924;
    *(uint64_t*)0x7fff001fefb0 = v9805;

    // 0x18019962d: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefa7 = t925;
    *(uint8_t*)0x7fff001fefa6 = t926;
    *(uint8_t*)0x7fff001fefa5 = t927;
    *(uint8_t*)0x7fff001fefa4 = t928;
    *(uint8_t*)0x7fff001fefa3 = t929;
    *(uint8_t*)0x7fff001fefa2 = t930;
    *(uint8_t*)0x7fff001fefa1 = t931;
    *(uint64_t*)0x7fff001fefa0 = v10115;

    // 0x180199638: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x19;
    *(uint8_t*)0x7fff001fef79 = 0x96;
    *(uint64_t*)0x7fff001fef78 = 0x18019963a;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef77 = t890;
    *(uint8_t*)0x7fff001fef76 = t891;
    *(uint8_t*)0x7fff001fef75 = t892;
    *(uint8_t*)0x7fff001fef74 = t893;
    *(uint8_t*)0x7fff001fef73 = t894;
    *(uint8_t*)0x7fff001fef72 = t895;
    *(uint8_t*)0x7fff001fef71 = t896;
    *(uint64_t*)0x7fff001fef70 = v9831;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef6f = t932;
    *(uint8_t*)0x7fff001fef6e = t933;
    *(uint8_t*)0x7fff001fef6d = t934;
    *(uint8_t*)0x7fff001fef6c = t935;
    *(uint8_t*)0x7fff001fef6b = t936;
    *(uint8_t*)0x7fff001fef6a = t937;
    *(uint8_t*)0x7fff001fef69 = t938;
    *(uint64_t*)0x7fff001fef68 = v10108;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef67 = t911;
    *(uint8_t*)0x7fff001fef66 = t912;
    *(uint8_t*)0x7fff001fef65 = t913;
    *(uint8_t*)0x7fff001fef64 = t914;
    *(uint8_t*)0x7fff001fef63 = t915;
    *(uint8_t*)0x7fff001fef62 = t916;
    *(uint8_t*)0x7fff001fef61 = t917;
    *(uint64_t*)0x7fff001fef60 = v9823;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t939;
```
