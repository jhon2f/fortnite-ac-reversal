# Devirtualized pseudocode — chain driver_14049d838

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049d838` |
| seed | `0x44e4c1cd935d11b7` |
| insns_emulated | `4000` |
| expected_insns | `4498` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1410e5d01` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3614 |
| raw mem_writes | 2371 |
| stmts after lifting | 5985 |
| constant-only writes before fold | 4063 |
| constant-only writes after fold  | 4063 |
| byte-stores coalesced | 332 |
| stmts killed by DCE | 3148 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0xa3cdd3de0a8800d
   rdx = 0xf115bba0b96f8313
   r12 = 0x0
   r13 = 0xd8c11a5aca31a0e9
   rsp = 0x7fff001fecc0
   rip = 0x1410e5d05
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3984)
    t2 = zext<?>(v3990)
    t3 = (v3995 ^ v3993)
    t4 = (v3999 * v3993)
    t5 = (v4010 >> 0x3c)
    t6 = (v4019 >> 0x20)
    t7 = (v4021 >> (zext<64>(extract<7:0>(v4012)) & 0x3f))
    t8 = (v4028 ^ v4006)
    t9 = (v4058 * v3993)
   t10 = (v4071 ^ v4069)
   t11 = (v4073 * v4069)
   t12 = (v4084 >> 0x3c)
   t13 = (v4093 >> 0x20)
   t14 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t15 = (v4102 ^ v4080)
   t16 = (v4109 * v4069)
   t17 = (v4065 ^ v4120)
   t18 = concat(0x0, ((v4342 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4346)
   t20 = (v4362 ^ v4349)
   t21 = (v4364 * v4349)
   t22 = (v4375 >> 0x3c)
   t23 = (v4384 >> 0x20)
   t24 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t25 = (v4393 ^ v4371)
   t26 = (v4400 * v4349)
   t27 = (v4407 ^ v4318)
   t28 = concat(0x0, ((v4444 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4448)
   t30 = (v4465 ^ v4463)
   t31 = (v4467 * v4463)
   t32 = (v4478 >> 0x3c)
   t33 = (v4487 >> 0x20)
   t34 = (v4489 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t35 = (v4496 ^ v4474)
   t36 = (v4503 * v4463)
   t37 = (v4510 ^ v4318)
   t38 = concat(0x0, ((v4529 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4544)
   t40 = (v4563 * v4545)
   t41 = (v4595 - v4565)
   t42 = (v4611 + v4565)
   t43 = concat(extract<63:8>(v4565), 0x0)
   t44 = concat(extract<63:8>(v4565), 0x1)
   t45 = (v4619 + v4638)
   t46 = (v5288 * v5290)
   t47 = (v5298 - v5292)
   t48 = (v5316 + v5292)
   t49 = (v5324 + v5332)
   t50 = (v5374 * v5290)
   t51 = (v5380 - v5376)
   t52 = (v5396 + v5376)
   t53 = (v5404 + v5412)
   t54 = (v5454 * v5290)
   t55 = (v5460 - v5456)
   t56 = (v5476 + v5456)
   t57 = (v5484 + v5492)
   t58 = (v5534 * v5290)
   t59 = (v5540 - v5536)
   t60 = (v5556 + v5536)
   t61 = (v5564 + v5572)
   t62 = (v5614 * v5290)
   t63 = (v5620 - v5616)
   t64 = (v5636 + v5616)
   t65 = (v5644 + v5652)
   t66 = (v5694 * v5290)
   t67 = (v5700 - v5696)
   t68 = (v5716 + v5696)
   t69 = (v5724 + v5732)
   t70 = (v5774 * v5290)
   t71 = (v5780 - v5776)
   t72 = (v5796 + v5776)
   t73 = (v5804 + v5812)
   t74 = (v5854 * v5290)
   t75 = (v5860 - v5856)
   t76 = (v5876 + v5856)
   t77 = (v5884 + v5892)
   t78 = (v5934 * v5290)
   t79 = (v5940 - v5936)
   t80 = (v5956 + v5936)
   t81 = (v5964 + v5972)
   t82 = (v6014 * v5290)
   t83 = (v6020 - v6016)
   t84 = (v6036 + v6016)
   t85 = (v6044 + v6052)
   t86 = (v6094 * v5290)
   t87 = (v6100 - v6096)
   t88 = (v6116 + v6096)
   t89 = (v6124 + v6132)
   t90 = (v6174 * v5290)
   t91 = (v6180 - v6176)
   t92 = (v6196 + v6176)
   t93 = (v6204 + v6212)
   t94 = (v6254 * v5290)
   t95 = (v6260 - v6256)
   t96 = (v6276 + v6256)
   t97 = (v6284 + v6292)
   t98 = (v6336 * v5290)
   t99 = (v6344 - v6352)
  t100 = (v6368 + v6352)
  t101 = (v6376 + v6364)
  t102 = (v5069 ^ v6471)
  t103 = (v6475 * v6471)
  t104 = (v6486 >> 0x3c)
  t105 = (v6495 >> 0x20)
  t106 = (v6497 >> (zext<64>(extract<7:0>(v6488)) & 0x3f))
  t107 = (v6513 ^ v6511)
  t108 = (v6517 * v6511)
  t109 = (v6528 >> 0x3c)
  t110 = (v6537 >> 0x20)
  t111 = (v6539 >> (zext<64>(extract<7:0>(v6530)) & 0x3f))
  t112 = (v6504 ^ v6482)
  t113 = (v6553 * v6471)
  t114 = (v6546 ^ v6524)
  t115 = (v6564 * v6511)
  t116 = (v6571 ^ v6560)
  t117 = (v6582 ^ v6575)
  t118 = (v6593 ^ v6591)
  t119 = (v6595 * v6591)
  t120 = (v6606 >> 0x3c)
  t121 = (v6615 >> 0x20)
  t122 = (v6617 >> (zext<64>(extract<7:0>(v6608)) & 0x3f))
  t123 = (v6624 ^ v6602)
  t124 = (v6631 * v6591)
  t125 = (v6638 ^ v6560)
  t126 = (v6649 ^ v6642)
  t127 = (v6662 ^ v6660)
  t128 = (v6664 * v6660)
  t129 = (v6675 >> 0x3c)
  t130 = (v6684 >> 0x20)
  t131 = (v6686 >> (zext<64>(extract<7:0>(v6677)) & 0x3f))
  t132 = (v6658 | v6584)
  t133 = (v6693 ^ v6671)
  t134 = (v6718 * v6660)
  t135 = (v6725 ^ v6560)
  t136 = (v6736 ^ v6729)
  t137 = concat(0x0, ((v6750 == 1) ? 0x1 : 0x0))
  t138 = (v6745 | v6700)
  t139 = concat(0x0, ((v6770 == 0) ? 0x1 : 0x0))
  t140 = (v6798 ^ v6796)
  t141 = (v6800 * v6796)
  t142 = (v6811 >> 0x3c)
  t143 = (v6820 >> 0x20)
  t144 = (v6822 >> (zext<64>(extract<7:0>(v6813)) & 0x3f))
  t145 = (v6838 ^ v6836)
  t146 = (v6840 * v6836)
  t147 = (v6851 >> 0x3c)
  t148 = (v6860 >> 0x20)
  t149 = (v6862 >> (zext<64>(extract<7:0>(v6853)) & 0x3f))
  t150 = (v6829 ^ v6807)
  t151 = (v6876 * v6796)
  t152 = (v6869 ^ v6847)
  t153 = (v6887 * v6836)
  t154 = (v6894 ^ v6883)
  t155 = (v6905 ^ v6898)
  t156 = (v6916 ^ v6914)
  t157 = (v6918 * v6914)
  t158 = (v6929 >> 0x3c)
  t159 = (v6938 >> 0x20)
  t160 = (v6940 >> (zext<64>(extract<7:0>(v6931)) & 0x3f))
  t161 = (v6947 ^ v6925)
  t162 = (v6954 * v6914)
  t163 = (v6961 ^ v6883)
  t164 = (v6972 ^ v6965)
  t165 = (v6983 ^ v6981)
  t166 = (v6985 * v6981)
  t167 = (v6996 >> 0x3c)
  t168 = (v7005 >> 0x20)
  t169 = (v7007 >> (zext<64>(extract<7:0>(v6998)) & 0x3f))
  t170 = (v6974 | v6907)
  t171 = (v7014 ^ v6992)
  t172 = (v7028 * v6981)
  t173 = (v7035 ^ v6883)
  t174 = (v7046 ^ v7039)
  t175 = (v7048 | v7021)
  t176 = concat(0x0, ((v7102 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7108)
  t178 = (v7131 ^ v7129)
  t179 = (v7133 * v7129)
  t180 = (v7144 >> 0x3c)
  t181 = (v7153 >> 0x20)
  t182 = (v7155 >> (zext<64>(extract<7:0>(v7146)) & 0x3f))
  t183 = (v7162 ^ v7140)
  t184 = (v7169 * v7129)
  t185 = (v7176 ^ v6883)
  t186 = (v7180 - v7187)
  t187 = (v7203 + v7195)
  t188 = (v7205 * v7116)
  t189 = (v7213 + v7187)
  t190 = (v7227 ^ v7225)
  t191 = (v7229 * v7225)
  t192 = (v7240 >> 0x3c)
  t193 = (v7249 >> 0x20)
  t194 = (v7251 >> (zext<64>(extract<7:0>(v7242)) & 0x3f))
  t195 = (v7258 ^ v7236)
  t196 = (v7265 * v7225)
  t197 = (v7272 ^ v4318)
  t198 = (v7309 - v7217)
  t199 = (v7283 - v7217)
  t200 = (v7336 - v7332)
  t201 = (v7354 ^ v7352)
  t202 = (v7356 * v7352)
  t203 = (v7367 >> 0x3c)
  t204 = (v7376 >> 0x20)
  t205 = (v7378 >> (zext<64>(extract<7:0>(v7369)) & 0x3f))
  t206 = (v7392 + v7344)
  t207 = (v7385 ^ v7363)
  t208 = (v7402 * v7352)
  t209 = (v7415 ^ v7413)
  t210 = (v7417 * v7413)
  t211 = (v7428 >> 0x3c)
  t212 = (v7437 >> 0x20)
  t213 = (v7439 >> (zext<64>(extract<7:0>(v7430)) & 0x3f))
  t214 = (v7446 ^ v7424)
  t215 = (v7453 * v7413)
  t216 = zext<?>(v7466)
  t217 = (v7394 * v7467)
  t218 = (v7332 + v7485)
  t219 = (v7498 + v7217)
  t220 = (v7508 - v7500)
  t221 = (v7460 ^ v7409)
  t222 = (v7569 ^ v7556)
  t223 = (v7571 * v7556)
  t224 = (v7582 >> 0x3c)
  t225 = (v7591 >> 0x20)
  t226 = (v7593 >> (zext<64>(extract<7:0>(v7584)) & 0x3f))
  t227 = (v7600 ^ v7578)
  t228 = (v7639 * v7556)
  t229 = (v7646 ^ v7409)
  t230 = concat(0x7fff001feb, ((v7665 == 1) ? 0x1 : 0x0))
  t231 = (v7675 ^ v7673)
  t232 = (v7677 * v7673)
  t233 = (v7688 >> 0x3c)
  t234 = (v7697 >> 0x20)
  t235 = (v7699 >> (zext<64>(extract<7:0>(v7690)) & 0x3f))
  t236 = (v7706 ^ v7684)
  t237 = (v7730 * v7673)
  t238 = (v7737 ^ v7409)
  t239 = concat(0x853fb191fbd35c, ((v7756 == 1) ? 0x1 : 0x0))
  t240 = (v7979 ^ v7977)
  t241 = (v7981 * v7977)
  t242 = (v7992 >> 0x3c)
  t243 = (v8001 >> 0x20)
  t244 = (v8003 >> (zext<64>(extract<7:0>(v7994)) & 0x3f))
  t245 = (v8010 ^ v7988)
  t246 = (v8017 * v7977)
  t247 = (v8024 ^ v7409)
  t248 = (v8046 - v7217)
  t249 = (v8048 - v7332)
  t250 = (v8056 - v7485)
  t251 = (v8064 - v7531)
  t252 = (v8080 + v8072)
  t253 = (v7500 + v5028)
  t254 = (v8090 + v7531)
  t255 = (v8106 + v8098)
  t256 = concat(0x7fff001feb, (((v7665 == 1) ? 0x1 : 0x0) & ((v7550 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x7fff001feb, ((((v7665 == 1) ? 0x1 : 0x0) & ((v7550 == 1) ? 0x1 : 0x0)) & ((v7756 == 1) ? 0x1 : 0x0)))
  t258 = zext<?>(v8131)
  t259 = zext<?>(v8134)
  t260 = (v8082 * v8135)
  t261 = (v8108 + v8153)
  t262 = (v8178 - v8185)
  t263 = (v8195 + v8187)
  t264 = (v8217 - v8209)
  t265 = (v8227 + v8209)
  t266 = -(v8231)
  t267 = (v8247 * v7109)
  t268 = (v8239 + v8266)
  t269 = (v18970 ^ v18966)
  t270 = (v18972 * v18966)
  t271 = (v18983 >> 0x3c)
  t272 = (v18992 >> 0x20)
  t273 = (v18994 >> (zext<64>(extract<7:0>(v18985)) & 0x3f))
  t274 = (v18968 ^ v19014)
  t275 = (v19016 * v19014)
  t276 = (v19027 >> 0x3c)
  t277 = (v19036 >> 0x20)
  t278 = (v19038 >> (zext<64>(extract<7:0>(v19029)) & 0x3f))
  t279 = (v19001 ^ v18979)
  t280 = (v19052 * v18966)
  t281 = (v19045 ^ v19023)
  t282 = (v19063 * v19014)
  t283 = (v19070 ^ v19059)
  t284 = (v19081 ^ v19074)
  t285 = (v19090 + v19083)
  t286 = -(v19100)
  t287 = zext<?>(v19118)
  t288 = zext<?>(v19121)
  t289 = zext<?>(v19131)
  t290 = zext<?>(v19134)
  t291 = (v19151 >> 0x1d)
  t292 = zext<?>(v19160)
  t293 = zext<?>(v19163)
  t294 = concat(0x0, (((~(v19180) & ~(v19184)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v19188)
  t296 = zext<?>(v19197)
  t297 = zext<?>(v19206)
  t298 = (v19198 << 0x1d)
  t299 = (v19135 | v19214)
  t300 = (v19092 >> 0x3a)
  t301 = concat(extract<63:8>(v19122), (((~(v19254) & ~(v19258)) == 1) ? 0x1 : 0x0))
  t302 = concat(extract<63:8>(v19207), ((v19267 == 1) ? 0x1 : 0x0))
  t303 = concat(0x0, ((((~(v19180) & ~(v19184)) == 1) ? 0x1 : 0x0) & ((v19267 == 1) ? 0x1 : 0x0)))
  t304 = concat(0x0, (((((~(v19180) & ~(v19184)) == 1) ? 0x1 : 0x0) & ((v19267 == 1) ? 0x1 : 0x0)) | (((~(v19254) & ~(v19258)) == 1) ? 0x1 : 0x0)))
  t305 = concat(0x0, ((((((~(v19180) & ~(v19184)) == 1) ? 0x1 : 0x0) & ((v19267 == 1) ? 0x1 : 0x0)) | (((~(v19254) & ~(v19258)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v19244)))
  t306 = (v19221 & v19293)
  t307 = zext<?>(v19303)
  t308 = (v19304 << 0x3a)
  t309 = (v19295 | v19306)
  t310 = (v19320 * v19313)
  t311 = (v19326 - v8266)
  t312 = (v19322 - v19100)
  t313 = (v19336 - v19112)
  t314 = (v19328 - v19112)
  t315 = (v19112 + v19100)
  t316 = (v19344 * v19368)
  t317 = (v19352 - v19370)
  t318 = (v19360 + v19370)
  t319 = (v19390 | v19392)
  t320 = (v19374 * v19394)
  t321 = (v19382 + v19412)
  t322 = (v19450 + v19452)
  t323 = (v19454 - v19129)
  t324 = concat(0x0, ((v19495 == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v19501)
  t326 = (v19509 * v19452)
  t327 = (v19511 + v19450)
  t328 = zext<?>(v19523)
  t329 = (v19553 | v19524)
  t330 = (v19560 | v19368)
  t331 = (v19458 * v19567)
  t332 = (v19515 - v19456)
  t333 = (v19580 - v19574)
  t334 = (v19574 + v3742)
  t335 = (v19588 * v19604)
  t336 = (v19596 + v19606)
  t337 = (v19631 + v19639)
  t338 = (v19641 - v19643)
  t339 = (v19645 * v19567)
  t340 = (v19657 * v19639)
  t341 = (v19659 + v19631)
  t342 = (v19663 - v19643)
  t343 = (v19671 - v19653)
  t344 = (v19689 + v19653)
  t345 = (v19679 * v19604)
  t346 = (v19697 + v19705)
  t347 = (v19744 | v19524)
  t348 = (v19758 * v19770)
  t349 = (v19784 | v7319)
  t350 = (v19793 - v19778)
  t351 = (v19801 * v19786)
  t352 = (v19778 + v19768)
  t353 = (v19770 - v19778)
  t354 = (v19813 + v19809)
  t355 = (v19815 - v19809)
  t356 = (v19831 * v19394)
  t357 = (v19839 + v19823)
  t358 = (v19895 - v3430)
  t359 = (v19905 + v19897)
  t360 = (v19475 | v7109)
  t361 = (v19926 | v19915)
  t362 = (v19933 | v19782)
  t363 = (v19940 * v19907)
  t364 = (v19947 + v4158)
  t365 = zext<?>(v20094)
  t366 = concat(extract<63:8>(v20095), (((v4529 == 1) ? 0x1 : 0x0) & 0x1))
  t367 = zext<?>(v20105)
  t368 = zext<?>(v20108)
  t369 = concat(0x0, ((v7665 == 1) ? 0x1 : 0x0))
  t370 = concat(0x0, (((v7665 == 1) ? 0x1 : 0x0) & ((v7756 == 1) ? 0x1 : 0x0)))
  t371 = concat(0x0, ((((v7665 == 1) ? 0x1 : 0x0) & ((v7756 == 1) ? 0x1 : 0x0)) & ((v7550 == 1) ? 0x1 : 0x0)))
  t372 = zext<?>(v20240)
  t373 = zext<?>(v20243)
  t374 = zext<?>(v20251)
  t375 = (v20332 - v20334)
  t376 = (v20336 + v20325)
  t377 = (v20354 + v20352)
  t378 = (v20366 - v20334)
  t379 = (v20393 + v20385)
  t380 = (v20417 * v20334)
  t381 = (v20423 * v20334)
  t382 = (v20429 * v20334)
  t383 = (v20334 + v20409)
  t384 = -(v20443)
  t385 = (v20445 * v20453)
  t386 = (v20419 - v20409)
  t387 = (v20459 - v20455)
  t388 = (v20455 + v20477)
  t389 = (v20435 + v20481)
  t390 = (v20425 - v20409)
  t391 = (v20481 + v20409)
  t392 = (v20431 - v20409)
  t393 = (v20491 - v20455)
  t394 = (v20507 - v20455)
  t395 = (v20515 - v20477)
  t396 = (v20523 - v20477)
  t397 = (v20531 * v20547)
  t398 = (v20483 + v20549)
  t399 = (v20499 + v20549)
  t400 = (v20539 - v20549)
  t401 = -(v20561)
  t402 = (v20553 + v20587)
  t403 = (v20569 - v20587)
  t404 = (v20599 * v20607)
  t405 = (v20609 + v20591)
  t406 = (v20640 + v7276)
  t407 = (v20648 * v20547)
  t408 = (v20634 - v20656)
  t409 = (v20668 - v20670)
  t410 = (v20680 + v20672)
  t411 = (v20660 + v8028)
  t412 = (v20690 - v20698)
  t413 = (v20710 + v20702)
  t414 = (v20726 + v20656)
  t415 = (v20734 + v20698)
  t416 = (v20750 + v20742)
  t417 = (v20712 * v20607)
  t418 = (v20752 + v20760)
  t419 = (v20842 * v20453)
  t420 = (v20832 - v20850)
  t421 = (v20862 + v20854)
  t422 = (v20854 - v20872)
  t423 = (v20884 + v20876)
  t424 = (v20886 * v20547)
  t425 = (v20876 - v20894)
  t426 = (v20906 + v20898)
  t427 = (v20898 - v20916)
  t428 = (v20928 + v20920)
  t429 = (v20930 * v20607)
  t430 = (v20950 + v20850)
  t431 = (v20958 + v20872)
  t432 = (v20966 + v20894)
  t433 = (v20974 + v20916)
  t434 = (v20982 + v20938)
  t435 = (v20998 + v20990)
  t436 = (v21000 + v8157)
  t437 = (v22794 ^ v22790)
  t438 = (v22796 * v22790)
  t439 = (v22807 >> 0x3c)
  t440 = (v22816 >> 0x20)
  t441 = (v22818 >> (zext<64>(extract<7:0>(v22809)) & 0x3f))
  t442 = (v22834 ^ v22832)
  t443 = (v22836 * v22832)
  t444 = (v22847 >> 0x3c)
  t445 = (v22856 >> 0x20)
  t446 = (v22858 >> (zext<64>(extract<7:0>(v22849)) & 0x3f))
  t447 = (v22825 ^ v22803)
  t448 = (v22872 * v22790)
  t449 = (v22865 ^ v22843)
  t450 = (v22883 * v22832)
  t451 = (v22879 ^ v22890)
  t452 = (v22901 ^ v22894)
  t453 = (v22912 ^ v22910)
  t454 = (v22914 * v22910)
  t455 = (v22925 >> 0x3c)
  t456 = (v22934 >> 0x20)
  t457 = (v22936 >> (zext<64>(extract<7:0>(v22927)) & 0x3f))
  t458 = (v22943 ^ v22921)
  t459 = (v22950 * v22910)
  t460 = (v22957 ^ v22890)
  t461 = (v22968 ^ v22961)
  t462 = (v22981 ^ v22979)
  t463 = (v22983 * v22979)
  t464 = (v22994 >> 0x3c)
  t465 = (v23003 >> 0x20)
  t466 = (v23005 >> (zext<64>(extract<7:0>(v22996)) & 0x3f))
  t467 = (v22977 | v22903)
  t468 = (v23012 ^ v22990)
  t469 = (v23037 * v22979)
  t470 = (v23044 ^ v22890)
  t471 = (v23099 ^ v23048)
  t472 = concat(0x0, ((v23113 == 1) ? 0x1 : 0x0))
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2050)
  t481 = extract<55:48>(v2050)
  t482 = extract<47:40>(v2050)
  t483 = extract<39:32>(v2050)
  t484 = extract<31:24>(v2050)
  t485 = extract<23:16>(v2050)
  t486 = extract<15:8>(v2050)
  t487 = extract<63:56>(v2054)
  t488 = extract<55:48>(v2054)
  t489 = extract<47:40>(v2054)
  t490 = extract<39:32>(v2054)
  t491 = extract<31:24>(v2054)
  t492 = extract<23:16>(v2054)
  t493 = extract<15:8>(v2054)
  t494 = extract<63:56>(v2058)
  t495 = extract<55:48>(v2058)
  t496 = extract<47:40>(v2058)
  t497 = extract<39:32>(v2058)
  t498 = extract<31:24>(v2058)
  t499 = extract<23:16>(v2058)
  t500 = extract<15:8>(v2058)
  t501 = extract<63:56>(v2056)
  t502 = extract<55:48>(v2056)
  t503 = extract<47:40>(v2056)
  t504 = extract<39:32>(v2056)
  t505 = extract<31:24>(v2056)
  t506 = extract<23:16>(v2056)
  t507 = extract<15:8>(v2056)
  t508 = extract<63:56>(v2051)
  t509 = extract<55:48>(v2051)
  t510 = extract<47:40>(v2051)
  t511 = extract<39:32>(v2051)
  t512 = extract<31:24>(v2051)
  t513 = extract<23:16>(v2051)
  t514 = extract<15:8>(v2051)
  t515 = extract<63:56>(v2053)
  t516 = extract<55:48>(v2053)
  t517 = extract<47:40>(v2053)
  t518 = extract<39:32>(v2053)
  t519 = extract<31:24>(v2053)
  t520 = extract<23:16>(v2053)
  t521 = extract<15:8>(v2053)
  t522 = extract<63:56>(v2055)
  t523 = extract<55:48>(v2055)
  t524 = extract<47:40>(v2055)
  t525 = extract<39:32>(v2055)
  t526 = extract<31:24>(v2055)
  t527 = extract<23:16>(v2055)
  t528 = extract<15:8>(v2055)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = extract<63:56>(v2403)
  t537 = extract<55:48>(v2403)
  t538 = extract<47:40>(v2403)
  t539 = extract<39:32>(v2403)
  t540 = extract<31:24>(v2403)
  t541 = extract<23:16>(v2403)
  t542 = extract<15:8>(v2403)
  t543 = extract<63:56>(v2059)
  t544 = extract<55:48>(v2059)
  t545 = extract<47:40>(v2059)
  t546 = extract<39:32>(v2059)
  t547 = extract<31:24>(v2059)
  t548 = extract<23:16>(v2059)
  t549 = extract<15:8>(v2059)
  t550 = extract<63:56>(v2049)
  t551 = extract<55:48>(v2049)
  t552 = extract<47:40>(v2049)
  t553 = extract<39:32>(v2049)
  t554 = extract<31:24>(v2049)
  t555 = extract<23:16>(v2049)
  t556 = extract<15:8>(v2049)
  t557 = extract<63:56>(v3971)
  t558 = extract<55:48>(v3971)
  t559 = extract<47:40>(v3971)
  t560 = extract<39:32>(v3971)
  t561 = extract<31:24>(v3971)
  t562 = extract<23:16>(v3971)
  t563 = extract<15:8>(v3971)
  t564 = (extract<31:0>(v3971) * 0x4c2b9ef7)
  t565 = extract<15:0>(v3984)
  t566 = zext<?>(v3989)
  t567 = (v4320 - v4327)
  t568 = extract<31:0>(v4344)
  t569 = extract<63:56>(v3997)
  t570 = extract<55:48>(v3997)
  t571 = extract<47:40>(v3997)
  t572 = extract<39:32>(v3997)
  t573 = extract<31:24>(v3990)
  t574 = extract<23:16>(v3990)
  t575 = extract<15:8>(v3984)
  t576 = extract<63:56>(v4318)
  t577 = extract<55:48>(v4318)
  t578 = extract<47:40>(v4318)
  t579 = extract<39:32>(v4318)
  t580 = extract<31:24>(v4318)
  t581 = extract<23:16>(v4318)
  t582 = extract<15:8>(v4318)
  t583 = (v4411 - v4429)
  t584 = (v4346 & extract<31:0>(v4446))
  t585 = extract<31:24>(v4448)
  t586 = extract<23:16>(v4448)
  t587 = extract<15:8>(v4448)
  t588 = extract<7:0>(v4448)
  t589 = (v4514 - v4521)
  t590 = ((v4529 == 1) ? 0x1 : 0x0)
  t591 = extract<31:0>(v4533)
  t592 = (v4448 & extract<31:0>(v4533))
  t593 = extract<63:56>(v4545)
  t594 = extract<55:48>(v4545)
  t595 = extract<47:40>(v4545)
  t596 = extract<39:32>(v4545)
  t597 = extract<31:24>(v4544)
  t598 = extract<23:16>(v4544)
  t599 = extract<15:8>(v4544)
  t600 = extract<63:56>(v4642)
  t601 = extract<55:48>(v4642)
  t602 = extract<47:40>(v4642)
  t603 = extract<39:32>(v4642)
  t604 = extract<31:24>(v4642)
  t605 = extract<23:16>(v4642)
  t606 = extract<15:8>(v4642)
  t607 = extract<63:56>(v5041)
  t608 = extract<55:48>(v5041)
  t609 = extract<47:40>(v5041)
  t610 = extract<39:32>(v5041)
  t611 = extract<31:24>(v5041)
  t612 = extract<23:16>(v5041)
  t613 = extract<15:8>(v5041)
  t614 = extract<63:56>(v5054)
  t615 = extract<55:48>(v5054)
  t616 = extract<47:40>(v5054)
  t617 = extract<39:32>(v5054)
  t618 = extract<31:24>(v5054)
  t619 = extract<23:16>(v5054)
  t620 = extract<15:8>(v5054)
  t621 = extract<63:56>(v5071)
  t622 = extract<55:48>(v5071)
  t623 = extract<47:40>(v5071)
  t624 = extract<39:32>(v5071)
  t625 = extract<31:24>(v5071)
  t626 = extract<23:16>(v5071)
  t627 = extract<15:8>(v5071)
  t628 = extract<63:56>(v5110)
  t629 = extract<55:48>(v5110)
  t630 = extract<47:40>(v5110)
  t631 = extract<39:32>(v5110)
  t632 = extract<31:24>(v5110)
  t633 = extract<23:16>(v5110)
  t634 = extract<15:8>(v5110)
  t635 = extract<63:56>(v5336)
  t636 = extract<55:48>(v5336)
  t637 = extract<47:40>(v5336)
  t638 = extract<39:32>(v5336)
  t639 = extract<31:24>(v5336)
  t640 = extract<23:16>(v5336)
  t641 = extract<15:8>(v5336)
  t642 = extract<63:56>(v5416)
  t643 = extract<55:48>(v5416)
  t644 = extract<47:40>(v5416)
  t645 = extract<39:32>(v5416)
  t646 = extract<31:24>(v5416)
  t647 = extract<23:16>(v5416)
  t648 = extract<15:8>(v5416)
  t649 = extract<63:56>(v5496)
  t650 = extract<55:48>(v5496)
  t651 = extract<47:40>(v5496)
  t652 = extract<39:32>(v5496)
  t653 = extract<31:24>(v5496)
  t654 = extract<23:16>(v5496)
  t655 = extract<15:8>(v5496)
  t656 = extract<63:56>(v5576)
  t657 = extract<55:48>(v5576)
  t658 = extract<47:40>(v5576)
  t659 = extract<39:32>(v5576)
  t660 = extract<31:24>(v5576)
  t661 = extract<23:16>(v5576)
  t662 = extract<15:8>(v5576)
  t663 = extract<63:56>(v5656)
  t664 = extract<55:48>(v5656)
  t665 = extract<47:40>(v5656)
  t666 = extract<39:32>(v5656)
  t667 = extract<31:24>(v5656)
  t668 = extract<23:16>(v5656)
  t669 = extract<15:8>(v5656)
  t670 = extract<63:56>(v5736)
  t671 = extract<55:48>(v5736)
  t672 = extract<47:40>(v5736)
  t673 = extract<39:32>(v5736)
  t674 = extract<31:24>(v5736)
  t675 = extract<23:16>(v5736)
  t676 = extract<15:8>(v5736)
  t677 = extract<63:56>(v5816)
  t678 = extract<55:48>(v5816)
  t679 = extract<47:40>(v5816)
  t680 = extract<39:32>(v5816)
  t681 = extract<31:24>(v5816)
  t682 = extract<23:16>(v5816)
  t683 = extract<15:8>(v5816)
  t684 = extract<63:56>(v5896)
  t685 = extract<55:48>(v5896)
  t686 = extract<47:40>(v5896)
  t687 = extract<39:32>(v5896)
  t688 = extract<31:24>(v5896)
  t689 = extract<23:16>(v5896)
  t690 = extract<15:8>(v5896)
  t691 = extract<63:56>(v5976)
  t692 = extract<55:48>(v5976)
  t693 = extract<47:40>(v5976)
  t694 = extract<39:32>(v5976)
  t695 = extract<31:24>(v5976)
  t696 = extract<23:16>(v5976)
  t697 = extract<15:8>(v5976)
  t698 = extract<63:56>(v6056)
  t699 = extract<55:48>(v6056)
  t700 = extract<47:40>(v6056)
  t701 = extract<39:32>(v6056)
  t702 = extract<31:24>(v6056)
  t703 = extract<23:16>(v6056)
  t704 = extract<15:8>(v6056)
  t705 = extract<63:56>(v6136)
  t706 = extract<55:48>(v6136)
  t707 = extract<47:40>(v6136)
  t708 = extract<39:32>(v6136)
  t709 = extract<31:24>(v6136)
  t710 = extract<23:16>(v6136)
  t711 = extract<15:8>(v6136)
  t712 = extract<63:56>(v6216)
  t713 = extract<55:48>(v6216)
  t714 = extract<47:40>(v6216)
  t715 = extract<39:32>(v6216)
  t716 = extract<31:24>(v6216)
  t717 = extract<23:16>(v6216)
  t718 = extract<15:8>(v6216)
  t719 = extract<63:56>(v6296)
  t720 = extract<55:48>(v6296)
  t721 = extract<47:40>(v6296)
  t722 = extract<39:32>(v6296)
  t723 = extract<31:24>(v6296)
  t724 = extract<23:16>(v6296)
  t725 = extract<15:8>(v6296)
  t726 = extract<63:56>(v6384)
  t727 = extract<55:48>(v6384)
  t728 = extract<47:40>(v6384)
  t729 = extract<39:32>(v6384)
  t730 = extract<31:24>(v6384)
  t731 = extract<23:16>(v6384)
  t732 = extract<15:8>(v6384)
  t733 = extract<63:56>(v6700)
  t734 = extract<55:48>(v6700)
  t735 = extract<47:40>(v6700)
  t736 = extract<39:32>(v6700)
  t737 = extract<31:24>(v6700)
  t738 = extract<23:16>(v6700)
  t739 = extract<15:8>(v6700)
  t740 = (extract<31:0>(v7106) & 0x1)
  t741 = extract<63:56>(v7109)
  t742 = extract<55:48>(v7109)
  t743 = extract<47:40>(v7109)
  t744 = extract<39:32>(v7109)
  t745 = extract<31:24>(v7108)
  t746 = extract<23:16>(v7108)
  t747 = extract<15:8>(v7108)
  t748 = extract<63:56>(v7276)
  t749 = extract<55:48>(v7276)
  t750 = extract<47:40>(v7276)
  t751 = extract<39:32>(v7276)
  t752 = extract<31:24>(v7276)
  t753 = extract<23:16>(v7276)
  t754 = extract<15:8>(v7276)
  t755 = (v4544 & 0x1)
  t756 = extract<63:56>(v7467)
  t757 = extract<55:48>(v7467)
  t758 = extract<47:40>(v7467)
  t759 = extract<39:32>(v7467)
  t760 = extract<31:24>(v7466)
  t761 = extract<23:16>(v7466)
  t762 = extract<15:8>(v7466)
  t763 = (v7535 - v7542)
  t764 = extract<63:56>(v6515)
  t765 = extract<55:48>(v6515)
  t766 = extract<47:40>(v6515)
  t767 = extract<39:32>(v6515)
  t768 = extract<31:24>(v6515)
  t769 = extract<23:16>(v6515)
  t770 = extract<15:8>(v6515)
  t771 = (v7650 - v7657)
  t772 = ((v7665 == 1) ? 0x1 : 0x0)
  t773 = (v7741 - v7748)
  t774 = extract<63:56>(v8028)
  t775 = extract<55:48>(v8028)
  t776 = extract<47:40>(v8028)
  t777 = extract<39:32>(v8028)
  t778 = extract<31:24>(v8028)
  t779 = extract<23:16>(v8028)
  t780 = extract<15:8>(v8028)
  t781 = ((((v7665 == 1) ? 0x1 : 0x0) & ((v7550 == 1) ? 0x1 : 0x0)) & ((v7756 == 1) ? 0x1 : 0x0))
  t782 = zext<?>(v8130)
  t783 = (v8131 & 0x1)
  t784 = extract<63:56>(v8135)
  t785 = extract<55:48>(v8135)
  t786 = extract<47:40>(v8135)
  t787 = extract<39:32>(v8135)
  t788 = extract<31:24>(v8134)
  t789 = extract<23:16>(v8134)
  t790 = extract<15:8>(v8134)
  t791 = extract<63:56>(v8157)
  t792 = extract<55:48>(v8157)
  t793 = extract<47:40>(v8157)
  t794 = extract<39:32>(v8157)
  t795 = extract<31:24>(v8157)
  t796 = extract<23:16>(v8157)
  t797 = extract<15:8>(v8157)
  t798 = extract<63:56>(v8247)
  t799 = extract<55:48>(v8247)
  t800 = extract<47:40>(v8247)
  t801 = extract<39:32>(v8247)
  t802 = extract<31:24>(v8247)
  t803 = extract<23:16>(v8247)
  t804 = extract<15:8>(v8247)
  t805 = extract<63:56>(v8266)
  t806 = extract<55:48>(v8266)
  t807 = extract<47:40>(v8266)
  t808 = extract<39:32>(v8266)
  t809 = extract<31:24>(v8266)
  t810 = extract<23:16>(v8266)
  t811 = extract<15:8>(v8266)
  t812 = extract<63:56>(v8281)
  t813 = extract<55:48>(v8281)
  t814 = extract<47:40>(v8281)
  t815 = extract<39:32>(v8281)
  t816 = extract<31:24>(v8281)
  t817 = extract<23:16>(v8281)
  t818 = extract<15:8>(v8281)
  t819 = extract<31:0>(v19092)
  t820 = (v19118 & 0x1fffffff)
  t821 = extract<31:0>((v19129 + v19092))
  t822 = (v19131 & 0x1fffffff)
  t823 = extract<31:0>(v19153)
  t824 = (v19160 & 0x1fffffff)
  t825 = (v19121 - v19134)
  t826 = (0x3fff8 + extract<31:0>(v19186))
  t827 = (extract<31:0>(v19153) + v19188)
  t828 = (0x1fffffff & v19197)
  t829 = (v19163 - v19206)
  t830 = (v19188 & 0x1fffffff)
  t831 = ((((((~(v19180) & ~(v19184)) == 1) ? 0x1 : 0x0) & ((v19267 == 1) ? 0x1 : 0x0)) | (((~(v19254) & ~(v19258)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v19244))
  t832 = zext<?>(v19302)
  t833 = extract<63:56>(v19394)
  t834 = extract<55:48>(v19394)
  t835 = extract<47:40>(v19394)
  t836 = extract<39:32>(v19394)
  t837 = extract<31:24>(v19394)
  t838 = extract<23:16>(v19394)
  t839 = extract<15:8>(v19394)
  t840 = extract<63:56>(v19426)
  t841 = extract<55:48>(v19426)
  t842 = extract<47:40>(v19426)
  t843 = extract<39:32>(v19426)
  t844 = extract<31:24>(v19426)
  t845 = extract<23:16>(v19426)
  t846 = extract<15:8>(v19426)
  t847 = extract<63:56>(v19416)
  t848 = extract<55:48>(v19416)
  t849 = extract<47:40>(v19416)
  t850 = extract<39:32>(v19416)
  t851 = extract<31:24>(v19416)
  t852 = extract<23:16>(v19416)
  t853 = extract<15:8>(v19416)
  t854 = (extract<31:0>(v19499) & extract<31:0>(v19497))
  t855 = (v19501 | v7108)
  t856 = extract<63:56>(v19610)
  t857 = extract<55:48>(v19610)
  t858 = extract<47:40>(v19610)
  t859 = extract<39:32>(v19610)
  t860 = extract<31:24>(v19610)
  t861 = extract<23:16>(v19610)
  t862 = extract<15:8>(v19610)
  t863 = extract<63:56>(v19711)
  t864 = extract<55:48>(v19711)
  t865 = extract<47:40>(v19711)
  t866 = extract<39:32>(v19711)
  t867 = extract<31:24>(v19711)
  t868 = extract<23:16>(v19711)
  t869 = extract<15:8>(v19711)
  t870 = extract<63:56>(v19843)
  t871 = extract<55:48>(v19843)
  t872 = extract<47:40>(v19843)
  t873 = extract<39:32>(v19843)
  t874 = extract<31:24>(v19843)
  t875 = extract<23:16>(v19843)
  t876 = extract<15:8>(v19843)
  t877 = extract<63:56>(v19951)
  t878 = extract<55:48>(v19951)
  t879 = extract<47:40>(v19951)
  t880 = extract<39:32>(v19951)
  t881 = extract<31:24>(v19951)
  t882 = extract<23:16>(v19951)
  t883 = extract<15:8>(v19951)
  t884 = (((v4529 == 1) ? 0x1 : 0x0) & 0x1)
  t885 = zext<?>(v20104)
  t886 = (v20105 & v4448)
  t887 = ((((v7665 == 1) ? 0x1 : 0x0) & ((v7756 == 1) ? 0x1 : 0x0)) & ((v7550 == 1) ? 0x1 : 0x0))
  t888 = zext<?>(v20239)
  t889 = (v20240 | 0xc5401b79)
  t890 = (v20243 & 0x1)
  t891 = extract<63:56>(v20613)
  t892 = extract<55:48>(v20613)
  t893 = extract<47:40>(v20613)
  t894 = extract<39:32>(v20613)
  t895 = extract<31:24>(v20613)
  t896 = extract<23:16>(v20613)
  t897 = extract<15:8>(v20613)
  t898 = extract<63:56>(v20764)
  t899 = extract<55:48>(v20764)
  t900 = extract<47:40>(v20764)
  t901 = extract<39:32>(v20764)
  t902 = extract<31:24>(v20764)
  t903 = extract<23:16>(v20764)
  t904 = extract<15:8>(v20764)
  t905 = extract<63:56>(v21024)
  t906 = extract<55:48>(v21024)
  t907 = extract<47:40>(v21024)
  t908 = extract<39:32>(v21024)
  t909 = extract<31:24>(v21024)
  t910 = extract<23:16>(v21024)
  t911 = extract<15:8>(v21024)
  t912 = extract<63:56>(v21053)
  t913 = extract<55:48>(v21053)
  t914 = extract<47:40>(v21053)
  t915 = extract<39:32>(v21053)
  t916 = extract<31:24>(v21053)
  t917 = extract<23:16>(v21053)
  t918 = extract<15:8>(v21053)
  t919 = extract<63:56>(v21253)
  t920 = extract<55:48>(v21253)
  t921 = extract<47:40>(v21253)
  t922 = extract<39:32>(v21253)
  t923 = extract<31:24>(v21253)
  t924 = extract<23:16>(v21253)
  t925 = extract<15:8>(v21253)
  t926 = extract<63:56>(v21266)
  t927 = extract<55:48>(v21266)
  t928 = extract<47:40>(v21266)
  t929 = extract<39:32>(v21266)
  t930 = extract<31:24>(v21266)
  t931 = extract<23:16>(v21266)
  t932 = extract<15:8>(v21266)
  t933 = extract<63:56>(v21279)
  t934 = extract<55:48>(v21279)
  t935 = extract<47:40>(v21279)
  t936 = extract<39:32>(v21279)
  t937 = extract<31:24>(v21279)
  t938 = extract<23:16>(v21279)
  t939 = extract<15:8>(v21279)
  t940 = extract<63:56>(v21292)
  t941 = extract<55:48>(v21292)
  t942 = extract<47:40>(v21292)
  t943 = extract<39:32>(v21292)
  t944 = extract<31:24>(v21292)
  t945 = extract<23:16>(v21292)
  t946 = extract<15:8>(v21292)
  t947 = extract<63:56>(v21318)
  t948 = extract<55:48>(v21318)
  t949 = extract<47:40>(v21318)
  t950 = extract<39:32>(v21318)
  t951 = extract<31:24>(v21318)
  t952 = extract<23:16>(v21318)
  t953 = extract<15:8>(v21318)
  t954 = extract<63:56>(v21331)
  t955 = extract<55:48>(v21331)
  t956 = extract<47:40>(v21331)
  t957 = extract<39:32>(v21331)
  t958 = extract<31:24>(v21331)
  t959 = extract<23:16>(v21331)
  t960 = extract<15:8>(v21331)
  t961 = extract<63:56>(v21344)
  t962 = extract<55:48>(v21344)
  t963 = extract<47:40>(v21344)
  t964 = extract<39:32>(v21344)
  t965 = extract<31:24>(v21344)
  t966 = extract<23:16>(v21344)
  t967 = extract<15:8>(v21344)
  t968 = extract<63:56>(v21396)
  t969 = extract<55:48>(v21396)
  t970 = extract<47:40>(v21396)
  t971 = extract<39:32>(v21396)
  t972 = extract<31:24>(v21396)
  t973 = extract<23:16>(v21396)
  t974 = extract<15:8>(v21396)
  t975 = extract<63:56>(v21435)
  t976 = extract<55:48>(v21435)
  t977 = extract<47:40>(v21435)
  t978 = extract<39:32>(v21435)
  t979 = extract<31:24>(v21435)
  t980 = extract<23:16>(v21435)
  t981 = extract<15:8>(v21435)
  t982 = extract<63:56>(v23019)
  t983 = extract<55:48>(v23019)
  t984 = extract<47:40>(v23019)
  t985 = extract<39:32>(v23019)
  t986 = extract<31:24>(v23019)
  t987 = extract<23:16>(v23019)
  t988 = extract<15:8>(v23019)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413152a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dec246: mov rbp, rsp
    rbp = v2783;

    // 0x140dec250: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140dec26f: mov rdx, rbx
    rdx = v2805;

    // 0x140dec275: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x140dec29e: mov r10, rax
    r10 = v2856;

    // 0x140dec2b2: mov rsi, rdi
    rsi = v2807;

    // 0x140dec2b5: mov r14, rdi
    r14 = v2807;

    // 0x140dec2bf: mov rcx, rsi
    rcx = v2890;

    // 0x140dec2c6: mov rdi, rsi
    rdi = v2890;

    // 0x140dec2d3: mov r11, rdi
    r11 = v2919;

    // 0x140dec2e0: mov rdi, r14
    rdi = v2881;

    // 0x140dec2ea: mov rcx, rdi
    rcx = v2939;

    // 0x140dec2f1: mov r8, rdi
    r8 = v2939;

    // 0x140dec333: mov rdi, r14
    rdi = v2881;

    // 0x140dec33d: mov rcx, rdi
    rcx = v3041;

    // 0x140dec344: mov r8, rdi
    r8 = v3041;

    // 0x140dec38a: mov rdi, r14
    rdi = v2881;

    // 0x140dec394: mov rcx, rdi
    rcx = v3155;

    // 0x140dec39b: mov r8, rdi
    r8 = v3155;

    // 0x140dec3dc: mov r10, rsi
    r10 = v3236;

    // 0x140dec403: sub rax, rcx
    rax = v3279;

    // 0x140dec413: imul rsi, r11
    rsi = v3297;

    // 0x140dec417: lea rax, [rcx + r15]
    rax = v2820;

    // 0x140dec453: mov rdi, r14
    rdi = v3374;

    // 0x140dec459: mov rax, rdi
    rax = v3378;

    // 0x140dec45c: mov r8, rdi
    r8 = v3378;

    // 0x140dec463: sub rax, rcx
    rax = v3386;

    // 0x140dec4be: mov rax, r10
    rax = v3249;

    // 0x140dec4d5: sub rcx, rsi
    rcx = v3517;

    // 0x140dec4e5: mov rcx, r8
    rcx = v3388;

    // 0x140dec4e8: sub rcx, rsi
    rcx = v3543;

    // 0x140dec4eb: add rsi, r15
    rsi = v2820;

    // 0x140dec4ee: imul rdi, r11
    rdi = v3535;

    // 0x140dec4fc: mov r15, rcx
    r15 = v3584;

    // 0x140dec509: mov r8, r9
    r8 = v2832;

    // 0x140dec55d: sub rsi, r10
    rsi = v3672;

    // 0x140dec57a: mov rdi, rsi
    rdi = v3700;

    // 0x140dec5a2: imul rdx, r11
    rdx = v3690;

    // 0x140dec5a6: mov rcx, r14
    rcx = v3374;

    // 0x140dec5b7: sub r14, r10
    r14 = v3788;

    // 0x140dec5ba: add r10, rsi
    r10 = v3742;

    // 0x140dec5f5: mov r9, qword ptr [rbp - 0x180]
    r9 = v2673;

    // 0x140dec5fc: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x140dec624: mov rbx, rax
    rbx = v3502;

    // 0x140dec62e: sub rdi, rcx
    rdi = v3910;

    // 0x140dec63e: add rcx, rsi
    rcx = v3852;

    // 0x140dec64e: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x140dec65c: imul ecx, ecx, 0x4c2b9ef7
    rcx = t1;

    // 0x140dec662: movzx ecx, cx
    rcx = t2;

    // 0x140dec66f: mov rdi, rcx
    rdi = v3991;

    // 0x140dec672: mov r9, rcx
    r9 = v3991;

    // 0x140dec675: xor rdi, rax
    rdi = t3;

    // 0x140dec678: imul rdi, rax
    rdi = t4;

    // 0x140dec67c: mov rcx, rdi
    rcx = v4006;

    // 0x140dec67f: shr rcx, 0x3c
    rcx = t5;

    // 0x140dec683: mov r10, rdi
    r10 = v4006;

    // 0x140dec686: shr r10, 0x20
    r10 = t6;

    // 0x140dec68a: shr r10, cl
    r10 = t7;

    // 0x140dec68d: imul rdx, r11
    rdx = v3945;

    // 0x140dec69b: xor r10, rdi
    r10 = t8;

    // 0x140dec69e: imul r10, rax
    r10 = t9;

    // 0x140dec6ac: mov rsi, r9
    rsi = v3997;

    // 0x140dec6af: xor rsi, rdx
    rsi = t10;

    // 0x140dec6b2: imul rsi, rdx
    rsi = t11;

    // 0x140dec6b6: mov rcx, rsi
    rcx = v4080;

    // 0x140dec6b9: shr rcx, 0x3c
    rcx = t12;

    // 0x140dec6bd: mov rax, rsi
    rax = v4080;

    // 0x140dec6c0: shr rax, 0x20
    rax = t13;

    // 0x140dec6c4: shr rax, cl
    rax = t14;

    // 0x140dec6c7: xor rax, rsi
    rax = t15;

    // 0x140dec6ca: imul rax, rdx
    rax = t16;

    // 0x140dec6ce: mov rsi, rax
    rsi = v4116;

    // 0x140dec6d1: mov r8, qword ptr [rbp - 0x178]
    r8 = v3361;

    // 0x140dec6d8: mov rax, qword ptr [rbp - 0x90]
    rax = v3409;

    // 0x140dec6df: imul rax, r8
    rax = v4124;

    // 0x140dec6ee: imul r12, r11
    r12 = v3467;

    // 0x140dec711: imul r15, r8
    r15 = v3592;

    // 0x140dec720: mov rax, qword ptr [rbp - 0x40]
    rax = v3378;

    // 0x140dec724: sub rax, r13
    rax = v4215;

    // 0x140dec72e: add r13, r12
    r13 = v4225;

    // 0x140dec735: imul rax, r11
    rax = v4217;

    // 0x140dec73d: imul r14, r8
    r14 = v3796;

    // 0x140dec752: mov r15, qword ptr [rbp - 0x100]
    r15 = v2832;

    // 0x140dec75c: mov r14, qword ptr [rbp - 0x108]
    r14 = v2805;

    // 0x140dec77a: mov r11, rsi
    r11 = v4120;

    // 0x140dec77d: xor r10, rsi
    r10 = t17;

    // 0x140dec78f: sete sil
    rsi = t18;

    // 0x140dec793: mov ebx, esi
    rbx = t19;

    // 0x140dec7a6: mov rdi, r9
    rdi = v3997;

    // 0x140dec7a9: xor rdi, rsi
    rdi = t20;

    // 0x140dec7ac: imul rdi, rsi
    rdi = t21;

    // 0x140dec7b0: mov rcx, rdi
    rcx = v4371;

    // 0x140dec7b3: shr rcx, 0x3c
    rcx = t22;

    // 0x140dec7b7: mov r8, rdi
    r8 = v4371;

    // 0x140dec7ba: shr r8, 0x20
    r8 = t23;

    // 0x140dec7be: shr r8, cl
    r8 = t24;

    // 0x140dec7c1: xor r8, rdi
    r8 = t25;

    // 0x140dec7c4: imul r8, rsi
    r8 = t26;

    // 0x140dec7c8: xor r8, r11
    r8 = t27;

    // 0x140dec7e1: sete sil
    rsi = t28;

    // 0x140dec7e5: and ebx, esi
    rbx = t29;

    // 0x140dec7f7: mov rdi, r9
    rdi = v3997;

    // 0x140dec7fa: xor rdi, rsi
    rdi = t30;

    // 0x140dec7fd: imul rdi, rsi
    rdi = t31;

    // 0x140dec801: mov rcx, rdi
    rcx = v4474;

    // 0x140dec804: shr rcx, 0x3c
    rcx = t32;

    // 0x140dec808: mov r8, rdi
    r8 = v4474;

    // 0x140dec80b: shr r8, 0x20
    r8 = t33;

    // 0x140dec80f: shr r8, cl
    r8 = t34;

    // 0x140dec812: xor r8, rdi
    r8 = t35;

    // 0x140dec815: imul r8, rsi
    r8 = t36;

    // 0x140dec819: xor r8, r11
    r8 = t37;

    // 0x140dec82e: sete cl
    rcx = t38;

    // 0x140dec837: mov esi, ebx
    rsi = t29;

    // 0x140dec839: and esi, ecx
    rsi = t39;

    // 0x140dec846: imul rcx, rsi
    rcx = t40;

    // 0x140dec867: sub rdx, rcx
    rdx = t41;

    // 0x140dec86d: add rax, rcx
    rax = t42;

    // 0x140dec870: mov cl, byte ptr [rbp - 0x28]
    rcx = t43;

    // 0x140dec873: or cl, dil
    rcx = t44;

    // 0x140dec87a: imul rdx, r9
    rdx = v4603;

    // 0x140dec87e: add rax, rdx
    rax = t45;

    // 0x140dec885: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x140dec8a5: mov rax, rsi
    rax = v4663;

    // 0x140dec8c0: add rdx, rcx
    rdx = v4687;

    // 0x140dec8d6: add r11, rdx
    r11 = v4702;

    // 0x140dec8d9: mov r10, r11
    r10 = v4727;

    // 0x140dec8ed: or rax, rdx
    rax = v4744;

    // 0x140dec8f0: mov rcx, r13
    rcx = v4746;

    // 0x140dec8f3: sub r13, rax
    r13 = v4746;

    // 0x140dec900: mov rsi, rdx
    rsi = v4744;

    // 0x140dec916: mov rax, rdx
    rax = v4785;

    // 0x140dec920: or rdx, r10
    rdx = v4737;

    // 0x140dec938: mov rcx, rdi
    rcx = v4801;

    // 0x140dec93b: add rcx, r15
    rcx = v4825;

    // 0x140dec93e: mov rsi, rcx
    rsi = v4853;

    // 0x140dec941: sub rcx, rdx
    rcx = v4853;

    // 0x140dec944: sub rcx, rbx
    rcx = v4863;

    // 0x140dec947: mov rdi, rcx
    rdi = v4871;

    // 0x140dec94a: mov r14, rcx
    r14 = v4871;

    // 0x140dec951: or rcx, r13
    rcx = v4827;

    // 0x140dec985: add r10, r15
    r10 = v4825;

    // 0x140dec9a0: mov rcx, r12
    rcx = v4661;

    // 0x140dec9a3: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x140dec9ae: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140dec9b7: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140dec9c3: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x140dec9c8: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x140dec9cf: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x140dec9dd: mov rsi, qword ptr [rcx + 0xf0]
    rsi = v2406;

    // 0x140dec9f9: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2057;

    // 0x140deca15: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3311;

    // 0x140deca19: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4126;

    // 0x140deca20: mov r15, qword ptr [rbp - 0x10]
    r15 = v4177;

    // 0x140deca28: add rdx, rbx
    rdx = v4849;

    // 0x140deca59: or rax, r11
    rax = v5240;

    // 0x140deca6d: mov r10, qword ptr [rbp - 0x100]
    r10 = v2832;

    // 0x140deca84: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4289;

    // 0x140deca8f: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4545;

    // 0x140deca96: imul rcx, r15
    rcx = t46;

    // 0x140deca9a: mov r11, qword ptr [rbp - 0x50]
    r11 = v3767;

    // 0x140decaa1: sub rax, rcx
    rax = t47;

    // 0x140decaa4: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2805;

    // 0x140decaae: add r8, rcx
    r8 = t48;

    // 0x140decab1: imul rax, r9
    rax = v5306;

    // 0x140decab5: add r8, rax
    r8 = t49;

    // 0x140decada: imul rcx, r15
    rcx = t50;

    // 0x140decae1: sub rax, rcx
    rax = t51;

    // 0x140decae7: add r8, rcx
    r8 = t52;

    // 0x140decaea: imul rax, r9
    rax = v5388;

    // 0x140decaee: add r8, rax
    r8 = t53;

    // 0x140decb13: imul rcx, r15
    rcx = t54;

    // 0x140decb1a: sub rax, rcx
    rax = t55;

    // 0x140decb20: add r8, rcx
    r8 = t56;

    // 0x140decb23: imul rax, r9
    rax = v5468;

    // 0x140decb27: add r8, rax
    r8 = t57;

    // 0x140decb4c: imul rcx, r15
    rcx = t58;

    // 0x140decb53: sub rax, rcx
    rax = t59;

    // 0x140decb59: add r8, rcx
    r8 = t60;

    // 0x140decb5c: imul rax, r9
    rax = v5548;

    // 0x140decb60: add r8, rax
    r8 = t61;

    // 0x140decb88: imul rcx, r15
    rcx = t62;

    // 0x140decb8f: sub rax, rcx
    rax = t63;

    // 0x140decb95: add r8, rcx
    r8 = t64;

    // 0x140decb98: imul rax, r9
    rax = v5628;

    // 0x140decb9c: add r8, rax
    r8 = t65;

    // 0x140decbc4: imul rcx, r15
    rcx = t66;

    // 0x140decbcb: sub rax, rcx
    rax = t67;

    // 0x140decbd1: add r8, rcx
    r8 = t68;

    // 0x140decbd4: imul rax, r9
    rax = v5708;

    // 0x140decbd8: add r8, rax
    r8 = t69;

    // 0x140decc00: imul rcx, r15
    rcx = t70;

    // 0x140decc07: sub rax, rcx
    rax = t71;

    // 0x140decc0d: add r8, rcx
    r8 = t72;

    // 0x140decc10: imul rax, r9
    rax = v5788;

    // 0x140decc14: add r8, rax
    r8 = t73;

    // 0x140decc3c: imul rcx, r15
    rcx = t74;

    // 0x140decc43: sub rax, rcx
    rax = t75;

    // 0x140decc49: add r8, rcx
    r8 = t76;

    // 0x140decc4c: imul rax, r9
    rax = v5868;

    // 0x140decc50: add r8, rax
    r8 = t77;

    // 0x140decc78: imul rcx, r15
    rcx = t78;

    // 0x140decc7f: sub rax, rcx
    rax = t79;

    // 0x140decc85: add r8, rcx
    r8 = t80;

    // 0x140decc88: imul rax, r9
    rax = v5948;

    // 0x140decc8c: add r8, rax
    r8 = t81;

    // 0x140deccb4: imul rcx, r15
    rcx = t82;

    // 0x140deccbb: sub rax, rcx
    rax = t83;

    // 0x140deccc1: add r8, rcx
    r8 = t84;

    // 0x140deccc4: imul rax, r9
    rax = v6028;

    // 0x140deccc8: add r8, rax
    r8 = t85;

    // 0x140deccf0: imul rcx, r15
    rcx = t86;

    // 0x140deccf7: sub rax, rcx
    rax = t87;

    // 0x140deccfd: add r8, rcx
    r8 = t88;

    // 0x140decd00: imul rax, r9
    rax = v6108;

    // 0x140decd04: add r8, rax
    r8 = t89;

    // 0x140decd2c: imul rcx, r15
    rcx = t90;

    // 0x140decd33: sub rax, rcx
    rax = t91;

    // 0x140decd39: add r8, rcx
    r8 = t92;

    // 0x140decd3c: imul rax, r9
    rax = v6188;

    // 0x140decd40: add r8, rax
    r8 = t93;

    // 0x140decd68: imul rcx, r15
    rcx = t94;

    // 0x140decd6f: sub rax, rcx
    rax = t95;

    // 0x140decd75: add r8, rcx
    r8 = t96;

    // 0x140decd78: imul rax, r9
    rax = v6268;

    // 0x140decd7c: add r8, rax
    r8 = t97;

    // 0x140decda0: mov rcx, rbx
    rcx = v5286;

    // 0x140decda9: imul rcx, r15
    rcx = t98;

    // 0x140decdad: sub rax, rcx
    rax = t99;

    // 0x140decdb0: imul rax, r9
    rax = v6356;

    // 0x140decdb7: add r8, rcx
    r8 = t100;

    // 0x140decdba: add r8, rax
    r8 = t101;

    // 0x140decdce: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2881;

    // 0x140decddc: mov rcx, rsi
    rcx = v6414;

    // 0x140decde3: mov rdx, rsi
    rdx = v6414;

    // 0x140decdea: shr rdx, cl
    rdx = v6429;

    // 0x140dece12: mov r11, rdi
    r11 = v5069;

    // 0x140dece15: xor rdi, rsi
    rdi = t102;

    // 0x140dece18: imul rdi, rsi
    rdi = t103;

    // 0x140dece1c: mov rcx, rdi
    rcx = v6482;

    // 0x140dece1f: shr rcx, 0x3c
    rcx = t104;

    // 0x140dece23: mov rdx, rdi
    rdx = v6482;

    // 0x140dece26: shr rdx, 0x20
    rdx = t105;

    // 0x140dece2a: shr rdx, cl
    rdx = t106;

    // 0x140dece37: mov r9, r11
    r9 = v6473;

    // 0x140dece3a: mov r13, r11
    r13 = v6473;

    // 0x140dece3d: xor r9, r8
    r9 = t107;

    // 0x140dece40: imul r9, r8
    r9 = t108;

    // 0x140dece44: mov rcx, r9
    rcx = v6524;

    // 0x140dece47: shr rcx, 0x3c
    rcx = t109;

    // 0x140dece4b: mov r14, r9
    r14 = v6524;

    // 0x140dece4e: shr r14, 0x20
    r14 = t110;

    // 0x140dece52: shr r14, cl
    r14 = t111;

    // 0x140dece55: xor rdx, rdi
    rdx = t112;

    // 0x140dece58: imul rdx, rsi
    rdx = t113;

    // 0x140dece5c: xor r14, r9
    r14 = t114;

    // 0x140dece5f: imul r14, r8
    r14 = t115;

    // 0x140dece63: xor r14, rdx
    r14 = t116;

    // 0x140dece70: xor rsi, r14
    rsi = t117;

    // 0x140dece7d: mov r8, r11
    r8 = v6473;

    // 0x140dece80: xor r8, rdi
    r8 = t118;

    // 0x140dece83: imul r8, rdi
    r8 = t119;

    // 0x140dece87: mov rcx, r8
    rcx = v6602;

    // 0x140dece8a: shr rcx, 0x3c
    rcx = t120;

    // 0x140dece8e: mov r9, r8
    r9 = v6602;

    // 0x140dece91: shr r9, 0x20
    r9 = t121;

    // 0x140dece95: shr r9, cl
    r9 = t122;

    // 0x140dece98: xor r9, r8
    r9 = t123;

    // 0x140dece9b: imul r9, rdi
    r9 = t124;

    // 0x140dece9f: xor r9, rdx
    r9 = t125;

    // 0x140deceac: xor rcx, r9
    rcx = t126;

    // 0x140deceaf: mov rbx, rcx
    rbx = v6651;

    // 0x140decebc: mov r8, r11
    r8 = v6473;

    // 0x140decebf: xor r8, rdi
    r8 = t127;

    // 0x140decec2: imul r8, rdi
    r8 = t128;

    // 0x140decec6: mov rcx, r8
    rcx = v6671;

    // 0x140decec9: shr rcx, 0x3c
    rcx = t129;

    // 0x140dececd: mov r9, r8
    r9 = v6671;

    // 0x140deced0: shr r9, 0x20
    r9 = t130;

    // 0x140deced4: shr r9, cl
    r9 = t131;

    // 0x140deced7: or rbx, rsi
    rbx = t132;

    // 0x140decee1: xor r9, r8
    r9 = t133;

    // 0x140decee4: imul r9, rdi
    r9 = t134;

    // 0x140decee8: xor r9, rdx
    r9 = t135;

    // 0x140decef7: xor rcx, r9
    rcx = t136;

    // 0x140decefa: sete dl
    rdx = t137;

    // 0x140decf04: or rcx, rbx
    rcx = t138;

    // 0x140decf0c: setne cl
    rcx = t139;

    // 0x140decf15: mov rbx, rcx
    rbx = v6776;

    // 0x140decf29: mov rdi, r12
    rdi = v5067;

    // 0x140decf2c: xor rdi, rsi
    rdi = t140;

    // 0x140decf2f: imul rdi, rsi
    rdi = t141;

    // 0x140decf33: mov rcx, rdi
    rcx = v6807;

    // 0x140decf36: shr rcx, 0x3c
    rcx = t142;

    // 0x140decf3a: mov rdx, rdi
    rdx = v6807;

    // 0x140decf3d: shr rdx, 0x20
    rdx = t143;

    // 0x140decf41: shr rdx, cl
    rdx = t144;

    // 0x140decf4e: mov r9, r12
    r9 = v5067;

    // 0x140decf51: xor r9, r8
    r9 = t145;

    // 0x140decf54: imul r9, r8
    r9 = t146;

    // 0x140decf58: mov rcx, r9
    rcx = v6847;

    // 0x140decf5b: shr rcx, 0x3c
    rcx = t147;

    // 0x140decf5f: mov r14, r9
    r14 = v6847;

    // 0x140decf62: shr r14, 0x20
    r14 = t148;

    // 0x140decf66: shr r14, cl
    r14 = t149;

    // 0x140decf69: xor rdx, rdi
    rdx = t150;

    // 0x140decf6c: imul rdx, rsi
    rdx = t151;

    // 0x140decf70: xor r14, r9
    r14 = t152;

    // 0x140decf73: imul r14, r8
    r14 = t153;

    // 0x140decf77: xor r14, rdx
    r14 = t154;

    // 0x140decf84: xor rsi, r14
    rsi = t155;

    // 0x140decf91: mov r8, r12
    r8 = v5067;

    // 0x140decf94: xor r8, rdi
    r8 = t156;

    // 0x140decf97: imul r8, rdi
    r8 = t157;

    // 0x140decf9b: mov rcx, r8
    rcx = v6925;

    // 0x140decf9e: shr rcx, 0x3c
    rcx = t158;

    // 0x140decfa2: mov r9, r8
    r9 = v6925;

    // 0x140decfa5: shr r9, 0x20
    r9 = t159;

    // 0x140decfa9: shr r9, cl
    r9 = t160;

    // 0x140decfac: xor r9, r8
    r9 = t161;

    // 0x140decfaf: imul r9, rdi
    r9 = t162;

    // 0x140decfb3: xor r9, rdx
    r9 = t163;

    // 0x140decfc0: xor rdi, r9
    rdi = t164;

    // 0x140decfcd: mov r9, r12
    r9 = v5067;

    // 0x140decfd0: xor r9, r8
    r9 = t165;

    // 0x140decfd3: imul r9, r8
    r9 = t166;

    // 0x140decfd7: mov rcx, r9
    rcx = v6992;

    // 0x140decfda: shr rcx, 0x3c
    rcx = t167;

    // 0x140decfde: mov r14, r9
    r14 = v6992;

    // 0x140decfe1: shr r14, 0x20
    r14 = t168;

    // 0x140decfe5: shr r14, cl
    r14 = t169;

    // 0x140decfe8: or rdi, rsi
    rdi = t170;

    // 0x140decfeb: xor r14, r9
    r14 = t171;

    // 0x140decfee: imul r14, r8
    r14 = t172;

    // 0x140decff2: xor r14, rdx
    r14 = t173;

    // 0x140decfff: xor rcx, r14
    rcx = t174;

    // 0x140ded006: mov r9, r10
    r9 = v5267;

    // 0x140ded00c: mov r10, qword ptr [rbp - 0x38]
    r10 = v3268;

    // 0x140ded024: sub rsi, rax
    rsi = v7083;

    // 0x140ded027: imul rsi, r8
    rsi = v7085;

    // 0x140ded02b: or rcx, rdi
    rcx = t175;

    // 0x140ded033: sete cl
    rcx = t176;

    // 0x140ded036: and ecx, r10d
    rcx = t177;

    // 0x140ded039: mov r11, rcx
    r11 = v7109;

    // 0x140ded04d: mov r10, r12
    r10 = v5067;

    // 0x140ded050: xor r10, rdi
    r10 = t178;

    // 0x140ded053: imul r10, rdi
    r10 = t179;

    // 0x140ded057: mov rcx, r10
    rcx = v7140;

    // 0x140ded05a: shr rcx, 0x3c
    rcx = t180;

    // 0x140ded05e: mov r8, r10
    r8 = v7140;

    // 0x140ded061: shr r8, 0x20
    r8 = t181;

    // 0x140ded065: shr r8, cl
    r8 = t182;

    // 0x140ded068: xor r8, r10
    r8 = t183;

    // 0x140ded06b: imul r8, rdi
    r8 = t184;

    // 0x140ded06f: xor r8, rdx
    r8 = t185;

    // 0x140ded072: add rsi, rax
    rsi = v7093;

    // 0x140ded075: sub r8, rsi
    r8 = t186;

    // 0x140ded082: add r10, r8
    r10 = t187;

    // 0x140ded085: imul r10, r11
    r10 = t188;

    // 0x140ded089: add r10, rsi
    r10 = t189;

    // 0x140ded096: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3997;

    // 0x140ded09d: xor rdx, rax
    rdx = t190;

    // 0x140ded0a0: imul rdx, rax
    rdx = t191;

    // 0x140ded0a4: mov rcx, rdx
    rcx = v7236;

    // 0x140ded0a7: shr rcx, 0x3c
    rcx = t192;

    // 0x140ded0ab: mov rsi, rdx
    rsi = v7236;

    // 0x140ded0ae: shr rsi, 0x20
    rsi = t193;

    // 0x140ded0b2: shr rsi, cl
    rsi = t194;

    // 0x140ded0b5: xor rsi, rdx
    rsi = t195;

    // 0x140ded0b8: imul rsi, rax
    rsi = t196;

    // 0x140ded0bc: xor rsi, qword ptr [rbp - 0xd0]
    rsi = t197;

    // 0x140ded0c3: mov rdx, rsi
    rdx = v7276;

    // 0x140ded0d0: mov r8, r9
    r8 = v7059;

    // 0x140ded0d3: mov r11, qword ptr [rbp - 0x178]
    r11 = v3361;

    // 0x140ded0e7: sub r12, r10
    r12 = t198;

    // 0x140ded0f4: imul r12, rax
    r12 = v7311;

    // 0x140ded0f8: sub rdx, r10
    rdx = t199;

    // 0x140ded0fb: sub rdx, r12
    rdx = t200;

    // 0x140ded108: mov r9, r13
    r9 = v6515;

    // 0x140ded10b: xor r9, rsi
    r9 = t201;

    // 0x140ded10e: imul r9, rsi
    r9 = t202;

    // 0x140ded112: mov rcx, r9
    rcx = v7363;

    // 0x140ded115: shr rcx, 0x3c
    rcx = t203;

    // 0x140ded119: mov rdi, r9
    rdi = v7363;

    // 0x140ded11c: shr rdi, 0x20
    rdi = t204;

    // 0x140ded120: shr rdi, cl
    rdi = t205;

    // 0x140ded12d: add rbx, rdx
    rbx = t206;

    // 0x140ded130: xor rdi, r9
    rdi = t207;

    // 0x140ded133: imul rdi, rsi
    rdi = t208;

    // 0x140ded141: mov rsi, r13
    rsi = v6515;

    // 0x140ded144: xor rsi, rdx
    rsi = t209;

    // 0x140ded147: imul rsi, rdx
    rsi = t210;

    // 0x140ded14b: mov rcx, rsi
    rcx = v7424;

    // 0x140ded14e: shr rcx, 0x3c
    rcx = t211;

    // 0x140ded152: mov r9, rsi
    r9 = v7424;

    // 0x140ded155: shr r9, 0x20
    r9 = t212;

    // 0x140ded159: shr r9, cl
    r9 = t213;

    // 0x140ded15c: xor r9, rsi
    r9 = t214;

    // 0x140ded15f: imul r9, rdx
    r9 = t215;

    // 0x140ded163: mov rax, r15
    rax = v5290;

    // 0x140ded166: and eax, r11d
    rax = t216;

    // 0x140ded170: imul rbx, rax
    rbx = t217;

    // 0x140ded17d: lea rdx, [r12 + rbx]
    rdx = t218;

    // 0x140ded181: add rdx, r10
    rdx = t219;

    // 0x140ded18e: sub r8, rdx
    r8 = t220;

    // 0x140ded19b: imul r8, rax
    r8 = v7510;

    // 0x140ded19f: xor r9, rdi
    r9 = t221;

    // 0x140ded1c7: mov rax, r13
    rax = v6515;

    // 0x140ded1ca: xor rax, r9
    rax = t222;

    // 0x140ded1cd: imul rax, r9
    rax = t223;

    // 0x140ded1d1: mov rcx, rax
    rcx = v7578;

    // 0x140ded1d4: shr rcx, 0x3c
    rcx = t224;

    // 0x140ded1d8: mov r14, rax
    r14 = v7578;

    // 0x140ded1db: shr r14, 0x20
    r14 = t225;

    // 0x140ded1df: shr r14, cl
    r14 = t226;

    // 0x140ded1e2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3565;

    // 0x140ded1e6: mov r11, qword ptr [rbp - 0x88]
    r11 = v4196;

    // 0x140ded1ed: mov rcx, qword ptr [r11 + rcx]
    rcx = v5140;

    // 0x140ded1f8: mov r11, qword ptr [rbp - 0x48]
    r11 = v4227;

    // 0x140ded1fc: mov r15, qword ptr [rbp - 0x40]
    r15 = v4246;

    // 0x140ded204: xor r14, rax
    r14 = t227;

    // 0x140ded207: imul r14, r9
    r14 = t228;

    // 0x140ded20b: xor r14, rdi
    r14 = t229;

    // 0x140ded21b: sete r11b
    r11 = t230;

    // 0x140ded22d: mov r9, r13
    r9 = v6515;

    // 0x140ded230: xor r9, rax
    r9 = t231;

    // 0x140ded233: imul r9, rax
    r9 = t232;

    // 0x140ded237: mov rcx, r9
    rcx = v7684;

    // 0x140ded23a: shr rcx, 0x3c
    rcx = t233;

    // 0x140ded23e: mov r14, r9
    r14 = v7684;

    // 0x140ded241: shr r14, 0x20
    r14 = t234;

    // 0x140ded245: shr r14, cl
    r14 = t235;

    // 0x140ded248: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3812;

    // 0x140ded24f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4039;

    // 0x140ded256: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4261;

    // 0x140ded261: xor r14, r9
    r14 = t236;

    // 0x140ded264: imul r14, rax
    r14 = t237;

    // 0x140ded268: xor r14, rdi
    r14 = t238;

    // 0x140ded295: mov r9, qword ptr [rbp - 0x28]
    r9 = v4642;

    // 0x140ded2a8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5336;

    // 0x140ded2c1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5416;

    // 0x140ded2d6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5496;

    // 0x140ded2ea: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5576;

    // 0x140ded302: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5656;

    // 0x140ded31a: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5736;

    // 0x140ded332: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5816;

    // 0x140ded34a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5896;

    // 0x140ded361: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5976;

    // 0x140ded379: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6056;

    // 0x140ded394: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6136;

    // 0x140ded3ac: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6216;

    // 0x140ded3c6: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6296;

    // 0x140ded3e1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6384;

    // 0x140ded3f4: sete r15b
    r15 = t239;

    // 0x140ded409: mov rax, qword ptr [rbp - 0x118]
    rax = v6515;

    // 0x140ded410: xor rax, rsi
    rax = t240;

    // 0x140ded413: imul rax, rsi
    rax = t241;

    // 0x140ded417: mov rcx, rax
    rcx = v7988;

    // 0x140ded41a: shr rcx, 0x3c
    rcx = t242;

    // 0x140ded41e: mov r9, rax
    r9 = v7988;

    // 0x140ded421: shr r9, 0x20
    r9 = t243;

    // 0x140ded425: shr r9, cl
    r9 = t244;

    // 0x140ded428: xor r9, rax
    r9 = t245;

    // 0x140ded42b: imul r9, rsi
    r9 = t246;

    // 0x140ded42f: xor r9, rdi
    r9 = t247;

    // 0x140ded439: mov rax, r9
    rax = v8028;

    // 0x140ded43c: sub rax, r10
    rax = t248;

    // 0x140ded43f: sub rax, r12
    rax = t249;

    // 0x140ded442: sub rax, rbx
    rax = t250;

    // 0x140ded445: sub rax, r8
    rax = t251;

    // 0x140ded452: add rcx, rax
    rcx = t252;

    // 0x140ded455: add rdx, qword ptr [rbp - 0x1c8]
    rdx = t253;

    // 0x140ded45c: add rdx, r8
    rdx = t254;

    // 0x140ded469: add rsi, rdx
    rsi = t255;

    // 0x140ded46c: and r11b, byte ptr [rbp - 0xf0]
    r11 = t256;

    // 0x140ded473: and r11b, r15b
    r11 = t257;

    // 0x140ded476: movzx eax, r11b
    rax = t258;

    // 0x140ded47a: and eax, dword ptr [rbp - 0xac]
    rax = t259;

    // 0x140ded487: imul rcx, rax
    rcx = t260;

    // 0x140ded48b: add rsi, rcx
    rsi = t261;

    // 0x140ded4a6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5041;

    // 0x140ded4aa: sub rax, rdx
    rax = t262;

    // 0x140ded4b7: add rcx, rax
    rcx = t263;

    // 0x140ded4c2: add rdx, rcx
    rdx = v8185;

    // 0x140ded4c5: mov rax, qword ptr [rbp - 0x1a0]
    rax = v7611;

    // 0x140ded4cc: sub rax, rdx
    rax = t264;

    // 0x140ded4cf: imul rax, qword ptr [rbp - 0xd8]
    rax = v8219;

    // 0x140ded4d7: add rcx, rax
    rcx = v8227;

    // 0x140ded4da: add rax, rdx
    rax = t265;

    // 0x140ded4dd: neg rcx
    rcx = t266;

    // 0x140ded4e7: imul rcx, qword ptr [rbp - 0x90]
    rcx = t267;

    // 0x140ded4f6: add rax, rcx
    rax = t268;

    // 0x140ded5d5: mov r15, rax
    r15 = v8614;

    // 0x140ded66e: mov rsi, r11
    rsi = v8863;

    // 0x140ded671: xor rsi, rdx
    rsi = v8865;

    // 0x140ded678: mov rcx, rsi
    rcx = v8876;

    // 0x140ded67f: mov rbx, rsi
    rbx = v8876;

    // 0x140ded69a: mov r12, r11
    r12 = v8863;

    // 0x140ded69d: xor r12, rdx
    r12 = v8916;

    // 0x140ded6a4: mov rcx, r12
    rcx = v8927;

    // 0x140ded6ab: mov rsi, r12
    rsi = v8927;

    // 0x140ded6c9: mov r13, r11
    r13 = v8863;

    // 0x140ded6cc: xor r13, r12
    r13 = v8974;

    // 0x140ded6d3: mov rcx, r13
    rcx = v8985;

    // 0x140ded6da: mov rdx, r13
    rdx = v8985;

    // 0x140ded705: xor r11, rsi
    r11 = v9041;

    // 0x140ded70c: mov rcx, r11
    rcx = v9050;

    // 0x140ded713: mov r12, r11
    r12 = v9050;

    // 0x140ded72a: or rcx, rax
    rcx = v9016;

    // 0x140ded766: or rax, rcx
    rax = v9088;

    // 0x140ded7fd: mov r8, qword ptr [rbp - 0x110]
    r8 = v8614;

    // 0x140ded82c: mov rsi, r8
    rsi = v9398;

    // 0x140ded872: mov rdi, rdx
    rdi = v9582;

    // 0x140ded875: xor rdi, rsi
    rdi = v9584;

    // 0x140ded87c: mov rcx, rdi
    rcx = v9595;

    // 0x140ded883: mov r8, rdi
    r8 = v9595;

    // 0x140ded8a4: mov r9, rdx
    r9 = v9582;

    // 0x140ded8a7: xor r9, rdi
    r9 = v9642;

    // 0x140ded8ae: mov rcx, r9
    rcx = v9653;

    // 0x140ded8b5: mov rsi, r9
    rsi = v9653;

    // 0x140ded8e0: mov r9, rdx
    r9 = v9582;

    // 0x140ded8e3: xor r9, r8
    r9 = v9709;

    // 0x140ded8ea: mov rcx, r9
    rcx = v9720;

    // 0x140ded8f1: mov r10, r9
    r10 = v9720;

    // 0x140ded91c: xor rdx, r9
    rdx = v9776;

    // 0x140ded923: mov rcx, rdx
    rcx = v9785;

    // 0x140ded92a: mov r10, rdx
    r10 = v9785;

    // 0x140ded934: or r8, rdi
    r8 = v9702;

    // 0x140ded96f: or rcx, r8
    rcx = v9814;

    // 0x140ded9c6: mov r15, rsi
    r15 = v10017;

    // 0x140deda90: mov r9, rsi
    r9 = v10348;

    // 0x140deda93: xor r9, rdi
    r9 = v10350;

    // 0x140deda9a: mov rcx, r9
    rcx = v10361;

    // 0x140dedaa1: mov r8, r9
    r8 = v10361;

    // 0x140dedac2: mov r9, rsi
    r9 = v10348;

    // 0x140dedac5: xor r9, rdi
    r9 = v10408;

    // 0x140dedacc: mov rcx, r9
    rcx = v10419;

    // 0x140dedad3: mov r10, r9
    r10 = v10419;

    // 0x140dedafe: mov r10, rsi
    r10 = v10348;

    // 0x140dedb01: xor r10, r9
    r10 = v10475;

    // 0x140dedb08: mov rcx, r10
    rcx = v10486;

    // 0x140dedb0f: mov r14, r10
    r14 = v10486;

    // 0x140dedb3a: xor rsi, r10
    rsi = v10542;

    // 0x140dedb41: mov rcx, rsi
    rcx = v10551;

    // 0x140dedb48: mov r14, rsi
    r14 = v10551;

    // 0x140dedb52: or r9, rdi
    r9 = v10468;

    // 0x140dedb8f: or rcx, r9
    rcx = v10580;

    // 0x140dedc25: mov rax, qword ptr [rbp - 0xb8]
    rax = v10017;

    // 0x140dedca7: mov rsi, r8
    rsi = v11110;

    // 0x140dedcaa: xor rsi, rdx
    rsi = v11112;

    // 0x140dedcb1: mov rcx, rsi
    rcx = v11123;

    // 0x140dedcb8: mov rdi, rsi
    rdi = v11123;

    // 0x140dedcd7: mov r10, r8
    r10 = v11110;

    // 0x140dedcda: xor r10, rsi
    r10 = v11170;

    // 0x140dedce1: mov rcx, r10
    rcx = v11181;

    // 0x140dedce8: mov rdx, r10
    rdx = v11181;

    // 0x140dedd13: mov r10, r8
    r10 = v11110;

    // 0x140dedd16: xor r10, rdi
    r10 = v11237;

    // 0x140dedd1d: mov rcx, r10
    rcx = v11248;

    // 0x140dedd24: mov rbx, r10
    rbx = v11248;

    // 0x140dedd4f: xor r8, r10
    r8 = v11304;

    // 0x140dedd56: mov rcx, r8
    rcx = v11313;

    // 0x140dedd5d: mov rbx, r8
    rbx = v11313;

    // 0x140dedd67: or rdi, rsi
    rdi = v11230;

    // 0x140dedda8: or rcx, rdi
    rcx = v11342;

    // 0x140dede31: mov r12, qword ptr [rbp - 0x98]
    r12 = v10781;

    // 0x140dedebb: mov r9, r8
    r9 = v11883;

    // 0x140dedebe: xor r9, rdx
    r9 = v11885;

    // 0x140dedec5: mov rcx, r9
    rcx = v11896;

    // 0x140dedecc: mov rsi, r9
    rsi = v11896;

    // 0x140dedef2: mov r11, r8
    r11 = v11883;

    // 0x140dedef5: xor r11, r9
    r11 = v11950;

    // 0x140dedefc: mov rcx, r11
    rcx = v11961;

    // 0x140dedf03: mov rdx, r11
    rdx = v11961;

    // 0x140dedf21: mov r14, r8
    r14 = v11883;

    // 0x140dedf24: xor r14, r11
    r14 = v12008;

    // 0x140dedf2b: mov rcx, r14
    rcx = v12019;

    // 0x140dedf32: mov r9, r14
    r9 = v12019;

    // 0x140dedf39: shr r9, cl
    r9 = v12034;

    // 0x140dedf5d: xor r8, rsi
    r8 = v12075;

    // 0x140dedf64: mov rcx, r8
    rcx = v12084;

    // 0x140dedf6b: mov r11, r8
    r11 = v12084;

    // 0x140dedf82: or rcx, r12
    rcx = v12050;

    // 0x140dedfba: or rdx, rcx
    rdx = v12122;

    // 0x140dee04b: mov r10, qword ptr [rbp - 0x60]
    r10 = v11550;

    // 0x140dee079: mov rax, r10
    rax = v12424;

    // 0x140dee0cc: mov rdi, rsi
    rdi = v12642;

    // 0x140dee0cf: xor rdi, rdx
    rdi = v12644;

    // 0x140dee0d6: mov rcx, rdi
    rcx = v12655;

    // 0x140dee0dd: mov r8, rdi
    r8 = v12655;

    // 0x140dee0ff: mov r9, rsi
    r9 = v12642;

    // 0x140dee102: xor r9, rdi
    r9 = v12702;

    // 0x140dee109: mov rcx, r9
    rcx = v12713;

    // 0x140dee110: mov rdx, r9
    rdx = v12713;

    // 0x140dee117: shr rdx, cl
    rdx = v12728;

    // 0x140dee12e: mov r10, rsi
    r10 = v12642;

    // 0x140dee131: xor r10, rdi
    r10 = v12760;

    // 0x140dee138: mov rcx, r10
    rcx = v12771;

    // 0x140dee13f: mov r9, r10
    r9 = v12771;

    // 0x140dee16a: xor rsi, rdi
    rsi = v12827;

    // 0x140dee171: mov rcx, rsi
    rcx = v12836;

    // 0x140dee178: mov r8, rsi
    r8 = v12836;

    // 0x140dee18f: or rcx, rbx
    rcx = v12802;

    // 0x140dee1c6: or rsi, rcx
    rsi = v12874;

    // 0x140dee260: mov r11, qword ptr [rbp - 0x20]
    r11 = v12311;

    // 0x140dee28e: mov r8, r11
    r8 = v13186;

    // 0x140dee2d5: mov r9, rdi
    r9 = v13368;

    // 0x140dee2d8: xor r9, r8
    r9 = v13370;

    // 0x140dee2df: mov rcx, r9
    rcx = v13381;

    // 0x140dee2e6: mov rsi, r9
    rsi = v13381;

    // 0x140dee307: mov r11, rdi
    r11 = v13368;

    // 0x140dee30a: xor r11, r9
    r11 = v13428;

    // 0x140dee311: mov rcx, r11
    rcx = v13439;

    // 0x140dee318: mov r8, r11
    r8 = v13439;

    // 0x140dee336: mov rbx, rdi
    rbx = v13368;

    // 0x140dee339: xor rbx, r11
    rbx = v13486;

    // 0x140dee340: mov rcx, rbx
    rcx = v13497;

    // 0x140dee347: mov r9, rbx
    r9 = v13497;

    // 0x140dee372: xor rdi, rsi
    rdi = v13553;

    // 0x140dee379: mov rcx, rdi
    rcx = v13562;

    // 0x140dee380: mov r11, rdi
    r11 = v13562;

    // 0x140dee397: or rcx, r14
    rcx = v13528;

    // 0x140dee3d3: or rsi, rcx
    rsi = v13600;

    // 0x140dee4e1: mov r9, rsi
    r9 = v14115;

    // 0x140dee4e4: xor r9, r8
    r9 = v14117;

    // 0x140dee4eb: mov rcx, r9
    rcx = v14128;

    // 0x140dee4f2: mov rdi, r9
    rdi = v14128;

    // 0x140dee511: mov r8, rsi
    r8 = v14115;

    // 0x140dee514: xor r8, rdx
    r8 = v14175;

    // 0x140dee51b: mov rcx, r8
    rcx = v14186;

    // 0x140dee522: mov r9, r8
    r9 = v14186;

    // 0x140dee54d: mov r9, rsi
    r9 = v14115;

    // 0x140dee550: xor r9, r8
    r9 = v14242;

    // 0x140dee557: mov rcx, r9
    rcx = v14253;

    // 0x140dee55e: mov r10, r9
    r10 = v14253;

    // 0x140dee589: xor rsi, r9
    rsi = v14309;

    // 0x140dee590: mov rcx, rsi
    rcx = v14318;

    // 0x140dee597: mov r10, rsi
    r10 = v14318;

    // 0x140dee5a1: or r8, rdx
    r8 = v14235;

    // 0x140dee5dd: or rcx, r8
    rcx = v14347;

    // 0x140dee66e: mov r11, qword ptr [rbp - 0x20]
    r11 = v13806;

    // 0x140dee6fb: mov r8, rdi
    r8 = v14886;

    // 0x140dee6fe: xor r8, r9
    r8 = v14888;

    // 0x140dee705: mov rcx, r8
    rcx = v14899;

    // 0x140dee70c: mov rsi, r8
    rsi = v14899;

    // 0x140dee723: mov r11, rdi
    r11 = v14886;

    // 0x140dee726: xor r11, r10
    r11 = v14935;

    // 0x140dee72d: mov rcx, r11
    rcx = v14946;

    // 0x140dee734: mov r8, r11
    r8 = v14946;

    // 0x140dee756: mov r10, rdi
    r10 = v14886;

    // 0x140dee759: xor r10, r9
    r10 = v14997;

    // 0x140dee760: mov rcx, r10
    rcx = v15008;

    // 0x140dee767: mov r11, r10
    r11 = v15008;

    // 0x140dee795: or rsi, rcx
    rsi = v15039;

    // 0x140dee7a2: xor rdi, r9
    rdi = v15080;

    // 0x140dee7a9: mov rcx, rdi
    rcx = v15089;

    // 0x140dee7b0: mov r10, rdi
    r10 = v15089;

    // 0x140dee7ef: or rcx, rsi
    rcx = v15073;

    // 0x140dee8f0: mov r9, rsi
    r9 = v15598;

    // 0x140dee8f3: xor r9, rdx
    r9 = v15600;

    // 0x140dee8fa: mov rcx, r9
    rcx = v15611;

    // 0x140dee901: mov r8, r9
    r8 = v15611;

    // 0x140dee920: mov r9, rsi
    r9 = v15598;

    // 0x140dee923: xor r9, rdi
    r9 = v15658;

    // 0x140dee92a: mov rcx, r9
    rcx = v15669;

    // 0x140dee931: mov rdx, r9
    rdx = v15669;

    // 0x140dee95c: mov r9, rsi
    r9 = v15598;

    // 0x140dee95f: xor r9, r8
    r9 = v15725;

    // 0x140dee966: mov rcx, r9
    rcx = v15736;

    // 0x140dee96d: mov r10, r9
    r10 = v15736;

    // 0x140dee998: xor rsi, r9
    rsi = v15792;

    // 0x140dee99f: mov rcx, rsi
    rcx = v15801;

    // 0x140dee9a6: mov r10, rsi
    r10 = v15801;

    // 0x140dee9b0: or r8, rdi
    r8 = v15718;

    // 0x140dee9f1: or rcx, r8
    rcx = v15830;

    // 0x140deeb01: mov rdi, r8
    rdi = v16354;

    // 0x140deeb04: xor rdi, rsi
    rdi = v16356;

    // 0x140deeb0b: mov rcx, rdi
    rcx = v16367;

    // 0x140deeb12: mov r9, rdi
    r9 = v16367;

    // 0x140deeb30: mov r11, r8
    r11 = v16354;

    // 0x140deeb33: xor r11, rsi
    r11 = v16414;

    // 0x140deeb3a: mov rcx, r11
    rcx = v16425;

    // 0x140deeb41: mov rdi, r11
    rdi = v16425;

    // 0x140deeb5f: mov r14, r8
    r14 = v16354;

    // 0x140deeb62: xor r14, r11
    r14 = v16472;

    // 0x140deeb69: mov rcx, r14
    rcx = v16483;

    // 0x140deeb70: mov rsi, r14
    rsi = v16483;

    // 0x140deeb77: shr rsi, cl
    rsi = v16498;

    // 0x140deeb9b: xor r8, rdi
    r8 = v16539;

    // 0x140deeba2: mov rcx, r8
    rcx = v16548;

    // 0x140deeba9: mov r11, r8
    r11 = v16548;

    // 0x140deebc0: or rcx, r12
    rcx = v16514;

    // 0x140deebfd: or rsi, rcx
    rsi = v16586;

    // 0x140deec48: mov rdi, rcx
    rdi = v16785;

    // 0x140deec5b: mov rbx, rdi
    rbx = v16792;

    // 0x140deeca0: mov r8, qword ptr [rbp - 0x18]
    r8 = v16035;

    // 0x140deed09: mov rdi, rsi
    rdi = v17100;

    // 0x140deed0c: xor rdi, rdx
    rdi = v17102;

    // 0x140deed13: mov rcx, rdi
    rcx = v17113;

    // 0x140deed1a: mov r8, rdi
    r8 = v17113;

    // 0x140deed39: mov r9, rsi
    r9 = v17100;

    // 0x140deed3c: xor r9, rdi
    r9 = v17160;

    // 0x140deed43: mov rcx, r9
    rcx = v17171;

    // 0x140deed4a: mov rdx, r9
    rdx = v17171;

    // 0x140deed75: mov r9, rsi
    r9 = v17100;

    // 0x140deed78: xor r9, r8
    r9 = v17227;

    // 0x140deed7f: mov rcx, r9
    rcx = v17238;

    // 0x140deed86: mov r10, r9
    r10 = v17238;

    // 0x140deedb1: xor rsi, r9
    rsi = v17294;

    // 0x140deedb8: mov rcx, rsi
    rcx = v17303;

    // 0x140deedbf: mov r10, rsi
    r10 = v17303;

    // 0x140deedc9: or r8, rdi
    r8 = v17220;

    // 0x140deee09: or rcx, r8
    rcx = v17332;

    // 0x140deee9c: mov r10, qword ptr [rbp - 0x38]
    r10 = v16792;

    // 0x140deef27: mov rsi, r8
    rsi = v17867;

    // 0x140deef2a: xor rsi, rdx
    rsi = v17869;

    // 0x140deef31: mov rcx, rsi
    rcx = v17880;

    // 0x140deef38: mov r9, rsi
    r9 = v17880;

    // 0x140deef59: mov r10, r8
    r10 = v17867;

    // 0x140deef5c: xor r10, rdx
    r10 = v17934;

    // 0x140deef63: mov rcx, r10
    rcx = v17945;

    // 0x140deef6a: mov rsi, r10
    rsi = v17945;

    // 0x140deef88: mov r12, r8
    r12 = v17867;

    // 0x140deef8b: xor r12, r10
    r12 = v17992;

    // 0x140deef92: mov rcx, r12
    rcx = v18003;

    // 0x140deef99: mov rdx, r12
    rdx = v18003;

    // 0x140deefc4: xor r8, rsi
    r8 = v18059;

    // 0x140deefcb: mov rcx, r8
    rcx = v18068;

    // 0x140deefd2: mov r10, r8
    r10 = v18068;

    // 0x140deefe9: or rcx, r13
    rcx = v18034;

    // 0x140def02a: or rdx, rcx
    rdx = v18106;

    // 0x140def0bf: mov r10, qword ptr [rbp - 0x18]
    r10 = v17536;

    // 0x140def119: mov rdi, rsi
    rdi = v18580;

    // 0x140def11c: xor rdi, rdx
    rdi = v18582;

    // 0x140def123: mov rcx, rdi
    rcx = v18593;

    // 0x140def12a: mov r8, rdi
    r8 = v18593;

    // 0x140def131: shr r8, cl
    r8 = v18608;

    // 0x140def149: mov r10, rsi
    r10 = v18580;

    // 0x140def14c: xor r10, rdx
    r10 = v18640;

    // 0x140def153: mov rcx, r10
    rcx = v18651;

    // 0x140def15a: mov rdi, r10
    rdi = v18651;

    // 0x140def185: mov r10, rsi
    r10 = v18580;

    // 0x140def188: xor r10, r8
    r10 = v18707;

    // 0x140def18f: mov rcx, r10
    rcx = v18718;

    // 0x140def196: mov r11, r10
    r11 = v18718;

    // 0x140def1c1: xor rsi, r10
    rsi = v18774;

    // 0x140def1c8: mov rcx, rsi
    rcx = v18783;

    // 0x140def1cf: mov r11, rsi
    r11 = v18783;

    // 0x140def1d9: or r8, rdx
    r8 = v18700;

    // 0x140def210: or rcx, r8
    rcx = v18812;

    // 0x140def23d: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3997;

    // 0x140def244: mov rdi, r10
    rdi = v18968;

    // 0x140def247: xor rdi, rdx
    rdi = t269;

    // 0x140def24a: imul rdi, rdx
    rdi = t270;

    // 0x140def24e: mov rcx, rdi
    rcx = v18979;

    // 0x140def251: shr rcx, 0x3c
    rcx = t271;

    // 0x140def255: mov rsi, rdi
    rsi = v18979;

    // 0x140def258: shr rsi, 0x20
    rsi = t272;

    // 0x140def25c: shr rsi, cl
    rsi = t273;

    // 0x140def277: xor r10, r8
    r10 = t274;

    // 0x140def27a: imul r10, r8
    r10 = t275;

    // 0x140def27e: mov rcx, r10
    rcx = v19023;

    // 0x140def281: shr rcx, 0x3c
    rcx = t276;

    // 0x140def285: mov r9, r10
    r9 = v19023;

    // 0x140def288: shr r9, 0x20
    r9 = t277;

    // 0x140def28c: shr r9, cl
    r9 = t278;

    // 0x140def28f: xor rsi, rdi
    rsi = t279;

    // 0x140def292: imul rsi, rdx
    rsi = t280;

    // 0x140def296: xor r9, r10
    r9 = t281;

    // 0x140def299: imul r9, r8
    r9 = t282;

    // 0x140def29d: xor r9, rsi
    r9 = t283;

    // 0x140def2aa: xor rcx, r9
    rcx = t284;

    // 0x140def2b7: add rdx, rcx
    rdx = t285;

    // 0x140def2ba: mov r11, qword ptr [rbp - 0x150]
    r11 = v8281;

    // 0x140def2c1: sub rax, r11
    rax = t286;

    // 0x140def2c4: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7319;

    // 0x140def2cb: imul rax, r15
    rax = v19102;

    // 0x140def2d4: mov ebx, edx
    rbx = t287;

    // 0x140def2d6: and ebx, edi
    rbx = t288;

    // 0x140def2d8: mov r14, qword ptr [rbp - 0x108]
    r14 = v2805;

    // 0x140def2df: lea ecx, [r14 + rdx]
    rcx = t289;

    // 0x140def2e3: and ecx, edi
    rcx = t290;

    // 0x140def2e5: mov r8, r14
    r8 = v19129;

    // 0x140def2ec: mov r9, rdx
    r9 = v19092;

    // 0x140def2ef: shr r9, 0x1d
    r9 = t291;

    // 0x140def2f3: mov r10d, r9d
    r10 = t292;

    // 0x140def2f6: and r10d, edi
    r10 = t293;

    // 0x140def2fd: seta sil
    rsi = t294;

    // 0x140def301: add r8d, esi
    r8 = t295;

    // 0x140def304: add r9d, r8d
    r9 = t296;

    // 0x140def307: and edi, r9d
    rdi = t297;

    // 0x140def30a: shl r9, 0x1d
    r9 = t298;

    // 0x140def30e: or rcx, r9
    rcx = t299;

    // 0x140def311: mov r9, r14
    r9 = v19129;

    // 0x140def318: shr rdx, 0x3a
    rdx = t300;

    // 0x140def31c: add dl, r9b
    rdx = v19237;

    // 0x140def322: seta bl
    rbx = t301;

    // 0x140def32c: sete dil
    rdi = t302;

    // 0x140def330: and sil, dil
    rsi = t303;

    // 0x140def333: or sil, bl
    rsi = t304;

    // 0x140def336: add sil, dl
    rsi = t305;

    // 0x140def343: and rcx, rdx
    rcx = t306;

    // 0x140def346: movzx edx, sil
    rdx = t307;

    // 0x140def34a: shl rdx, 0x3a
    rdx = t308;

    // 0x140def34e: or rcx, rdx
    rcx = t309;

    // 0x140def35b: imul rdx, rcx
    rdx = t310;

    // 0x140def35f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8247;

    // 0x140def366: sub rcx, qword ptr [rbp - 0x158]
    rcx = t311;

    // 0x140def36d: sub rdx, r11
    rdx = t312;

    // 0x140def370: sub rdx, rax
    rdx = t313;

    // 0x140def373: sub rcx, rax
    rcx = t314;

    // 0x140def376: add rax, r11
    rax = t315;

    // 0x140def379: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7467;

    // 0x140def380: imul rdx, r9
    rdx = t316;

    // 0x140def384: sub rcx, rdx
    rcx = t317;

    // 0x140def387: add rax, rdx
    rax = t318;

    // 0x140def38a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8135;

    // 0x140def391: mov r11, qword ptr [rbp - 0x198]
    r11 = v7518;

    // 0x140def398: or rdx, r11
    rdx = t319;

    // 0x140def39f: imul rcx, rdx
    rcx = t320;

    // 0x140def3a3: add rax, rcx
    rax = t321;

    // 0x140def3a6: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2673;

    // 0x140def3ad: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8157;

    // 0x140def3bb: mov rdi, qword ptr [rbp - 0x230]
    rdi = v3700;

    // 0x140def3c2: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v5054;

    // 0x140def3c9: lea rdx, [rdi + r8]
    rdx = t322;

    // 0x140def3cd: mov rax, r14
    rax = v19129;

    // 0x140def3d0: sub rdx, r14
    rdx = t323;

    // 0x140def3d3: or r11, r15
    r11 = v19392;

    // 0x140def3d6: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7065;

    // 0x140def3ea: sete sil
    rsi = t324;

    // 0x140def3ee: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v6752;

    // 0x140def3f5: and r14d, esi
    r14 = t325;

    // 0x140def402: imul rsi, r8
    rsi = t326;

    // 0x140def406: add rsi, rdi
    rsi = t327;

    // 0x140def409: or r14d, dword ptr [rbp - 0x90]
    r14 = t328;

    // 0x140def410: mov rdi, r11
    rdi = v19475;

    // 0x140def413: mov r10, qword ptr [rbp - 0x268]
    r10 = v3006;

    // 0x140def41a: or rdi, r10
    rdi = v19531;

    // 0x140def41d: mov r15, qword ptr [rbp - 0x258]
    r15 = v3115;

    // 0x140def427: mov r12, qword ptr [rbp - 0x250]
    r12 = v3219;

    // 0x140def431: or rdi, r14
    rdi = t329;

    // 0x140def434: or rdi, r9
    rdi = t330;

    // 0x140def437: imul rdx, rdi
    rdx = t331;

    // 0x140def43b: mov r9, rax
    r9 = v19456;

    // 0x140def43e: sub rsi, rax
    rsi = t332;

    // 0x140def441: sub rsi, rdx
    rsi = t333;

    // 0x140def444: add rdx, qword ptr [rbp - 0x240]
    rdx = t334;

    // 0x140def44b: mov rax, qword ptr [rbp - 0xc8]
    rax = v8135;

    // 0x140def452: imul rsi, rax
    rsi = t335;

    // 0x140def456: add rdx, rsi
    rdx = t336;

    // 0x140def46a: mov rbx, qword ptr [rbp - 0x1f0]
    rbx = v5071;

    // 0x140def471: lea rsi, [rdx + rbx]
    rsi = t337;

    // 0x140def475: mov r8, qword ptr [rbp - 0x270]
    r8 = v2836;

    // 0x140def47c: sub rsi, r8
    rsi = t338;

    // 0x140def47f: imul rsi, rdi
    rsi = t339;

    // 0x140def48d: imul rdi, rbx
    rdi = t340;

    // 0x140def491: add rdi, rdx
    rdi = t341;

    // 0x140def494: sub rdi, r8
    rdi = t342;

    // 0x140def497: sub rdi, rsi
    rdi = t343;

    // 0x140def49a: mov rdx, qword ptr [rbp - 0x260]
    rdx = v2856;

    // 0x140def4a4: add rdx, rsi
    rdx = t344;

    // 0x140def4a7: imul rdi, rax
    rdi = t345;

    // 0x140def4ab: mov rbx, rax
    rbx = v19604;

    // 0x140def4ae: add rdx, rdi
    rdx = t346;

    // 0x140def4b8: or r10, r13
    r10 = v19533;

    // 0x140def4c1: or r10, r14
    r10 = t347;

    // 0x140def4c4: mov r8, r10
    r8 = v19751;

    // 0x140def4d1: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v5084;

    // 0x140def4dc: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v7611;

    // 0x140def4e6: imul r8, rsi
    r8 = t348;

    // 0x140def4ea: mov rax, qword ptr [rbp - 0xe8]
    rax = v7467;

    // 0x140def4f1: mov rdi, rax
    rdi = v19782;

    // 0x140def4f4: or rdi, qword ptr [rbp - 0xd0]
    rdi = t349;

    // 0x140def4fe: sub rdx, r8
    rdx = t350;

    // 0x140def501: imul rdx, rdi
    rdx = t351;

    // 0x140def505: lea rdi, [r8 + r10]
    rdi = t352;

    // 0x140def509: sub rsi, r8
    rsi = t353;

    // 0x140def50c: add rdi, rdx
    rdi = t354;

    // 0x140def50f: sub rsi, rdx
    rsi = t355;

    // 0x140def512: imul rsi, qword ptr [rbp - 0x40]
    rsi = t356;

    // 0x140def517: add rsi, rdi
    rsi = t357;

    // 0x140def51a: mov r15, rcx
    r15 = v19424;

    // 0x140def52e: mov rdx, qword ptr [rbp - 0x200]
    rdx = v5097;

    // 0x140def53d: add rcx, rdx
    rcx = v19866;

    // 0x140def547: mov rdx, qword ptr [rbp - 0x208]
    rdx = v5110;

    // 0x140def54e: sub rdx, qword ptr [rbp - 0x1c0]
    rdx = t358;

    // 0x140def55f: add rcx, rdx
    rcx = t359;

    // 0x140def562: or r11, qword ptr [rbp - 0x90]
    r11 = t360;

    // 0x140def569: mov r8, rbx
    r8 = v19709;

    // 0x140def56c: mov r13, qword ptr [rbp - 0xe0]
    r13 = v6776;

    // 0x140def573: or r8, r13
    r8 = v19922;

    // 0x140def576: or r8, r11
    r8 = t361;

    // 0x140def579: or r8, rax
    r8 = t362;

    // 0x140def57c: imul r8, rcx
    r8 = t363;

    // 0x140def580: add r8, qword ptr [rbp - 0x238]
    r8 = t364;

    // 0x140def591: mov rax, qword ptr [rbp - 0x210]
    rax = v5123;

    // 0x140def5a0: add rsi, rax
    rsi = v19961;

    // 0x140def5ad: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v5247;

    // 0x140def5c2: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4890;

    // 0x140def5d0: mov rdi, rax
    rdi = v19995;

    // 0x140def5d3: mov rcx, rdx
    rcx = v19996;

    // 0x140def5d6: add rcx, r9
    rcx = v19991;

    // 0x140def5d9: add rcx, r10
    rcx = v19983;

    // 0x140def5dc: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3361;

    // 0x140def5e5: mov r14, qword ptr [rbp - 0x100]
    r14 = v2832;

    // 0x140def5ef: mov r9, qword ptr [rbp - 0x220]
    r9 = v4663;

    // 0x140def5f6: sub rdi, r9
    rdi = v20000;

    // 0x140def5f9: mov rbx, qword ptr [rbp - 0x218]
    rbx = v4710;

    // 0x140def600: sbb rcx, rbx
    rcx = v20012;

    // 0x140def612: mov r8, rdi
    r8 = v20068;

    // 0x140def615: add r8, r9
    r8 = v20033;

    // 0x140def618: mov rax, r9
    rax = v20033;

    // 0x140def61b: mov r9, rcx
    r9 = v20064;

    // 0x140def621: mov r10d, dword ptr [rbp - 0x188]
    r10 = t365;

    // 0x140def628: and r10b, dl
    r10 = t366;

    // 0x140def62b: movzx r11d, r10b
    r11 = t367;

    // 0x140def62f: and r11d, dword ptr [rbp - 0x18c]
    r11 = t368;

    // 0x140def643: add rdx, qword ptr [rbp - 0x228]
    rdx = v4687;

    // 0x140def64e: add rbx, rdx
    rbx = v20123;

    // 0x140def654: mov rdx, rdi
    rdx = v20068;

    // 0x140def65a: sbb r10, rcx
    r10 = v20143;

    // 0x140def65d: sub rax, rdi
    rax = v20118;

    // 0x140def660: sbb rbx, rcx
    rbx = v20135;

    // 0x140def66a: mov rcx, rbx
    rcx = v20176;

    // 0x140def675: add r8, rax
    r8 = v20201;

    // 0x140def67b: mov rdi, rcx
    rdi = v20197;

    // 0x140def67e: mov cl, byte ptr [rbp - 0x55]
    rcx = t369;

    // 0x140def681: and cl, byte ptr [rbp - 0x168]
    rcx = t370;

    // 0x140def687: and cl, byte ptr [rbp - 0xf0]
    rcx = t371;

    // 0x140def68d: movzx ecx, cl
    rcx = t372;

    // 0x140def690: or ecx, r14d
    rcx = t373;

    // 0x140def693: and ecx, dword ptr [rbp - 0xac]
    rcx = t374;

    // 0x140def699: sub rdx, rax
    rdx = v20152;

    // 0x140def69c: sbb r10, rdi
    r10 = v20160;

    // 0x140def6a7: add rdx, r8
    rdx = v20205;

    // 0x140def6bb: mov r12, r15
    r12 = v19851;

    // 0x140def6cb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2805;

    // 0x140def6d2: mov rdi, qword ptr [rbp - 0x248]
    rdi = v3971;

    // 0x140def6d9: sub rcx, rdi
    rcx = t375;

    // 0x140def6dc: add rcx, rax
    rcx = t376;

    // 0x140def6df: mov rax, rcx
    rax = v20344;

    // 0x140def6ec: add rcx, rax
    rcx = t377;

    // 0x140def700: sub rdx, rdi
    rdx = t378;

    // 0x140def703: sub rdx, rcx
    rdx = v20377;

    // 0x140def710: add rax, rdx
    rax = t379;

    // 0x140def713: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7065;

    // 0x140def71a: imul rax, r15
    rax = v20395;

    // 0x140def71e: add rax, rcx
    rax = v20405;

    // 0x140def72b: imul rcx, rdi
    rcx = t380;

    // 0x140def739: imul rdx, rdi
    rdx = t381;

    // 0x140def747: imul rsi, rdi
    rsi = t382;

    // 0x140def74b: add rdi, rax
    rdi = t383;

    // 0x140def74e: mov r8, rax
    r8 = v20409;

    // 0x140def751: neg r8
    r8 = t384;

    // 0x140def754: mov r10, qword ptr [rbp - 0x90]
    r10 = v7109;

    // 0x140def75b: imul r8, r10
    r8 = t385;

    // 0x140def75f: sub rcx, rax
    rcx = t386;

    // 0x140def762: sub rcx, r8
    rcx = t387;

    // 0x140def765: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7319;

    // 0x140def76c: imul rcx, rbx
    rcx = v20467;

    // 0x140def770: lea r9, [r8 + rcx]
    r9 = t388;

    // 0x140def774: add rdi, r9
    rdi = t389;

    // 0x140def777: sub rdx, rax
    rdx = t390;

    // 0x140def77a: add r9, rax
    r9 = t391;

    // 0x140def77d: sub rsi, rax
    rsi = t392;

    // 0x140def780: sub rdx, r8
    rdx = t393;

    // 0x140def783: sub rsi, r8
    rsi = t394;

    // 0x140def786: sub rdx, rcx
    rdx = t395;

    // 0x140def789: sub rsi, rcx
    rsi = t396;

    // 0x140def78c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v7467;

    // 0x140def793: imul rdx, r11
    rdx = t397;

    // 0x140def797: add rdi, rdx
    rdi = t398;

    // 0x140def79a: add r9, rdx
    r9 = t399;

    // 0x140def79d: sub rsi, rdx
    rsi = t400;

    // 0x140def7a0: neg r9
    r9 = t401;

    // 0x140def7a3: mov r14, qword ptr [rbp - 0x198]
    r14 = v7518;

    // 0x140def7aa: imul r9, r14
    r9 = v20577;

    // 0x140def7ae: add rdi, r9
    rdi = t402;

    // 0x140def7b1: sub rsi, r9
    rsi = t403;

    // 0x140def7b4: mov r13, qword ptr [rbp - 0xc8]
    r13 = v8135;

    // 0x140def7bb: imul rsi, r13
    rsi = t404;

    // 0x140def7bf: add rsi, rdi
    rsi = t405;

    // 0x140def7d4: imul rcx, rbx
    rcx = v20632;

    // 0x140def7e5: add rax, qword ptr [rbp - 0x1e0]
    rax = t406;

    // 0x140def7ec: imul rax, r11
    rax = t407;

    // 0x140def7f0: sub rcx, rax
    rcx = t408;

    // 0x140def7f3: mov rdx, rcx
    rdx = v20660;

    // 0x140def7f6: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v5028;

    // 0x140def7fd: sub rdx, rdi
    rdx = t409;

    // 0x140def80a: add rsi, rdx
    rsi = t410;

    // 0x140def80d: add rcx, qword ptr [rbp - 0x170]
    rcx = t411;

    // 0x140def814: imul rsi, r14
    rsi = v20682;

    // 0x140def818: sub rcx, rsi
    rcx = t412;

    // 0x140def825: add rdx, rcx
    rdx = t413;

    // 0x140def832: imul rcx, rbx
    rcx = v20720;

    // 0x140def839: add rcx, rax
    rcx = t414;

    // 0x140def83c: add rcx, rsi
    rcx = t415;

    // 0x140def849: add rax, rcx
    rax = t416;

    // 0x140def84c: imul rdx, r13
    rdx = t417;

    // 0x140def850: add rax, rdx
    rax = t418;

    // 0x140def87a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6776;

    // 0x140def89d: add rcx, rdx
    rcx = v20818;

    // 0x140def8a0: imul rcx, r15
    rcx = v20820;

    // 0x140def8b4: imul rsi, r10
    rsi = t419;

    // 0x140def8b8: sub rdx, rsi
    rdx = t420;

    // 0x140def8c5: add rdi, rdx
    rdi = t421;

    // 0x140def8c8: imul rdi, rbx
    rdi = v20864;

    // 0x140def8cc: sub rdx, rdi
    rdx = t422;

    // 0x140def8d9: add r8, rdx
    r8 = t423;

    // 0x140def8dc: imul r8, r11
    r8 = t424;

    // 0x140def8e0: sub rdx, r8
    rdx = t425;

    // 0x140def8ed: add r9, rdx
    r9 = t426;

    // 0x140def8f0: imul r9, r14
    r9 = v20908;

    // 0x140def8f4: sub rdx, r9
    rdx = t427;

    // 0x140def901: add r10, rdx
    r10 = t428;

    // 0x140def904: imul r10, r13
    r10 = t429;

    // 0x140def908: add rax, qword ptr [rbp - 0x278]
    rax = v3872;

    // 0x140def912: add rax, rsi
    rax = t430;

    // 0x140def915: add rax, rdi
    rax = t431;

    // 0x140def918: add rax, r8
    rax = t432;

    // 0x140def91b: add rax, r9
    rax = t433;

    // 0x140def91e: add rax, r10
    rax = t434;

    // 0x140def92b: add rcx, rax
    rcx = t435;

    // 0x140def92e: add rcx, qword ptr [rbp - 0xf8]
    rcx = t436;

    // 0x140def93c: pop rbp
    rbp = v2057;

    // 0x1410e55ed: mov rbp, rsp
    rbp = v21029;

    // 0x1410e55f0: sub rsp, 0x170
    rsp = 0x7fff001fecc0;

    // 0x1410e55f7: mov r8, r12
    r8 = v20321;

    // 0x1410e55fa: mov rax, qword ptr [r12]
    rax = v19426;

    // 0x1410e5605: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v20785;

    // 0x1410e563d: mov rdi, rdx
    rdi = v21108;

    // 0x1410e565a: mov r10, qword ptr [r8 + 0xa8]
    r10 = v2315;

    // 0x1410e5685: mov rsi, r15
    rsi = v21192;

    // 0x1410e56a3: add rax, rdi
    rax = v21226;

    // 0x1410e56ad: mov rcx, qword ptr [r8 + 8]
    rcx = v19416;

    // 0x1410e56b5: mov rcx, qword ptr [r8 + 0x30]
    rcx = v19610;

    // 0x1410e56c0: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x1410e56c8: mov rcx, qword ptr [r8 + 0x88]
    rcx = v2058;

    // 0x1410e56d6: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2390;

    // 0x1410e56e4: mov rcx, qword ptr [r8 + 0xe8]
    rcx = v19711;

    // 0x1410e56f2: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v19843;

    // 0x1410e5700: mov rcx, qword ptr [r8 + 0x100]
    rcx = v2055;

    // 0x1410e570e: mov rcx, qword ptr [r8 + 0x128]
    rcx = v19971;

    // 0x1410e5719: mov rcx, qword ptr [r8 + 0x168]
    rcx = v20291;

    // 0x1410e5727: mov rcx, qword ptr [r8 + 0x160]
    rcx = v20283;

    // 0x1410e5735: mov rcx, qword ptr [r8 + 0x170]
    rcx = v20613;

    // 0x1410e575f: mov rcx, qword ptr [r8 + 0x198]
    rcx = v20764;

    // 0x1410e5777: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x1410e5789: mov rcx, r15
    rcx = v21192;

    // 0x1410e57a3: add rax, rsi
    rax = v21485;

    // 0x1410e57b0: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x1410e57c2: mov rcx, r15
    rcx = v21192;

    // 0x1410e57dc: add rax, rsi
    rax = v21538;

    // 0x1410e57fb: mov rcx, r15
    rcx = v21192;

    // 0x1410e5815: add rax, rsi
    rax = v21608;

    // 0x1410e5834: mov rcx, r15
    rcx = v21192;

    // 0x1410e584e: add rax, rsi
    rax = v21678;

    // 0x1410e5869: mov rsi, rdx
    rsi = v21696;

    // 0x1410e586c: xor rsi, rax
    rsi = v21698;

    // 0x1410e5873: mov rcx, rsi
    rcx = v21709;

    // 0x1410e587a: mov r11, rsi
    r11 = v21709;

    // 0x1410e5891: mov r8, rdx
    r8 = v21696;

    // 0x1410e5894: xor r8, rsi
    r8 = v21745;

    // 0x1410e589b: mov rcx, r8
    rcx = v21756;

    // 0x1410e58a2: mov r13, r8
    r13 = v21756;

    // 0x1410e5904: mov rax, rdx
    rax = v21696;

    // 0x1410e590e: xor rax, rdi
    rax = v21871;

    // 0x1410e5915: mov rcx, rax
    rcx = v21893;

    // 0x1410e591c: mov r13, rax
    r13 = v21893;

    // 0x1410e594f: and eax, r8d
    rax = 0x1;

    // 0x1410e595c: xor rdx, rdi
    rdx = v21993;

    // 0x1410e5963: mov rcx, rdx
    rcx = v22002;

    // 0x1410e596a: mov r13, rdx
    r13 = v22002;

    // 0x1410e5996: sete r8b
    r8 = 0x1;

    // 0x1410e59a6: imul rcx, rdx
    rcx = v22084;

    // 0x1410e59b7: add r9, rbx
    r9 = v22127;

    // 0x1410e59db: imul rbx, rdx
    rbx = v22173;

    // 0x1410e5a06: mov r11, r12
    r11 = v21066;

    // 0x1410e5a0f: imul rdx, qword ptr [rbp - 0x10]
    rdx = v22213;

    // 0x1410e5a24: mov r9, qword ptr [rbp - 0x60]
    r9 = v21108;

    // 0x1410e5a2c: add rdi, rdx
    rdi = v22240;

    // 0x1410e5a41: mov r13, rdx
    r13 = v22293;

    // 0x1410e5a86: mov r10, rdx
    r10 = v22354;

    // 0x1410e5a97: mov r12, qword ptr [rbp - 0x38]
    r12 = v21357;

    // 0x1410e5a9b: mov rbx, r12
    rbx = v22370;

    // 0x1410e5a9e: xor rbx, r9
    rbx = v22368;

    // 0x1410e5aa5: mov rcx, rbx
    rcx = v22381;

    // 0x1410e5aac: mov rdx, rbx
    rdx = v22381;

    // 0x1410e5ab6: add r10, rsi
    r10 = v22362;

    // 0x1410e5ace: mov r9, r12
    r9 = v22370;

    // 0x1410e5ad1: xor r9, rsi
    r9 = v22440;

    // 0x1410e5ad8: mov rcx, r9
    rcx = v22451;

    // 0x1410e5adf: mov rbx, r9
    rbx = v22451;

    // 0x1410e5b0a: mov r14, r12
    r14 = v22370;

    // 0x1410e5b0d: xor r14, r9
    r14 = v22508;

    // 0x1410e5b14: mov rcx, r14
    rcx = v22519;

    // 0x1410e5b1b: mov rbx, r14
    rbx = v22519;

    // 0x1410e5b22: shr rbx, cl
    rbx = v22534;

    // 0x1410e5b39: mov r14, r12
    r14 = v22370;

    // 0x1410e5b3c: xor r14, r9
    r14 = v22566;

    // 0x1410e5b43: mov rcx, r14
    rcx = v22577;

    // 0x1410e5b4a: mov r15, r14
    r15 = v22577;

    // 0x1410e5ba7: mov rdi, r12
    rdi = v22370;

    // 0x1410e5baa: xor rdi, r9
    rdi = v22702;

    // 0x1410e5bb1: mov rcx, rdi
    rcx = v22713;

    // 0x1410e5bb8: mov r14, rdi
    r14 = v22713;

    // 0x1410e5be1: imul rdi, rsi
    rdi = 0x0;

    // 0x1410e5bef: mov r15, qword ptr [rbp - 0xa0]
    r15 = v21292;

    // 0x1410e5bf6: mov r14, r15
    r14 = v22792;

    // 0x1410e5bf9: xor r14, rsi
    r14 = t437;

    // 0x1410e5bfc: imul r14, rsi
    r14 = t438;

    // 0x1410e5c00: mov rcx, r14
    rcx = v22803;

    // 0x1410e5c03: shr rcx, 0x3c
    rcx = t439;

    // 0x1410e5c07: mov rbx, r14
    rbx = v22803;

    // 0x1410e5c0a: shr rbx, 0x20
    rbx = t440;

    // 0x1410e5c0e: shr rbx, cl
    rbx = t441;

    // 0x1410e5c1b: mov r13, r15
    r13 = v22792;

    // 0x1410e5c1e: xor r13, r9
    r13 = t442;

    // 0x1410e5c21: imul r13, r9
    r13 = t443;

    // 0x1410e5c25: mov rcx, r13
    rcx = v22843;

    // 0x1410e5c28: shr rcx, 0x3c
    rcx = t444;

    // 0x1410e5c2c: mov rdx, r13
    rdx = v22843;

    // 0x1410e5c2f: shr rdx, 0x20
    rdx = t445;

    // 0x1410e5c33: shr rdx, cl
    rdx = t446;

    // 0x1410e5c36: xor rbx, r14
    rbx = t447;

    // 0x1410e5c39: imul rbx, rsi
    rbx = t448;

    // 0x1410e5c3d: xor rdx, r13
    rdx = t449;

    // 0x1410e5c40: imul rdx, r9
    rdx = t450;

    // 0x1410e5c44: xor rbx, rdx
    rbx = t451;

    // 0x1410e5c51: xor rsi, rbx
    rsi = t452;

    // 0x1410e5c5e: mov rbx, r15
    rbx = v22792;

    // 0x1410e5c61: xor rbx, r9
    rbx = t453;

    // 0x1410e5c64: imul rbx, r9
    rbx = t454;

    // 0x1410e5c68: mov rcx, rbx
    rcx = v22921;

    // 0x1410e5c6b: shr rcx, 0x3c
    rcx = t455;

    // 0x1410e5c6f: mov r14, rbx
    r14 = v22921;

    // 0x1410e5c72: shr r14, 0x20
    r14 = t456;

    // 0x1410e5c76: shr r14, cl
    r14 = t457;

    // 0x1410e5c79: xor r14, rbx
    r14 = t458;

    // 0x1410e5c7c: imul r14, r9
    r14 = t459;

    // 0x1410e5c80: xor r14, rdx
    r14 = t460;

    // 0x1410e5c8d: xor rcx, r14
    rcx = t461;

    // 0x1410e5c90: mov r10, rcx
    r10 = v22970;

    // 0x1410e5c9d: mov rbx, r15
    rbx = v22792;

    // 0x1410e5ca0: xor rbx, r9
    rbx = t462;

    // 0x1410e5ca3: imul rbx, r9
    rbx = t463;

    // 0x1410e5ca7: mov rcx, rbx
    rcx = v22990;

    // 0x1410e5caa: shr rcx, 0x3c
    rcx = t464;

    // 0x1410e5cae: mov r14, rbx
    r14 = v22990;

    // 0x1410e5cb1: shr r14, 0x20
    r14 = t465;

    // 0x1410e5cb5: shr r14, cl
    r14 = t466;

    // 0x1410e5cb8: or r10, rsi
    r10 = t467;

    // 0x1410e5cc2: xor r14, rbx
    r14 = t468;

    // 0x1410e5cc5: imul r14, r9
    r14 = t469;

    // 0x1410e5cc9: xor r14, rdx
    r14 = t470;

    // 0x1410e5ccf: mov r9, qword ptr [rbp - 0x10]
    r9 = v21140;

    // 0x1410e5ce4: sub rdx, rdi
    rdx = v23077;

    // 0x1410e5cee: imul rdx, rcx
    rdx = v23087;

    // 0x1410e5cfe: xor rcx, r14
    rcx = t471;

    // 0x1410e5d01: sete sil
    rsi = t472;

    // 0x14049d840: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x14049d845;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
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
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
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
    *(uint8_t*)0x7fff001fee97 = t487;
    *(uint8_t*)0x7fff001fee96 = t488;
    *(uint8_t*)0x7fff001fee95 = t489;
    *(uint8_t*)0x7fff001fee94 = t490;
    *(uint8_t*)0x7fff001fee93 = t491;
    *(uint8_t*)0x7fff001fee92 = t492;
    *(uint8_t*)0x7fff001fee91 = t493;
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
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t501;
    *(uint8_t*)0x7fff001fee26 = t502;
    *(uint8_t*)0x7fff001fee25 = t503;
    *(uint8_t*)0x7fff001fee24 = t504;
    *(uint8_t*)0x7fff001fee23 = t505;
    *(uint8_t*)0x7fff001fee22 = t506;
    *(uint8_t*)0x7fff001fee21 = t507;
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
    *(uint8_t*)0x7fff001fef2f = t508;
    *(uint8_t*)0x7fff001fef2e = t509;
    *(uint8_t*)0x7fff001fef2d = t510;
    *(uint8_t*)0x7fff001fef2c = t511;
    *(uint8_t*)0x7fff001fef2b = t512;
    *(uint8_t*)0x7fff001fef2a = t513;
    *(uint8_t*)0x7fff001fef29 = t514;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t515;
    *(uint8_t*)0x7fff001fef3e = t516;
    *(uint8_t*)0x7fff001fef3d = t517;
    *(uint8_t*)0x7fff001fef3c = t518;
    *(uint8_t*)0x7fff001fef3b = t519;
    *(uint8_t*)0x7fff001fef3a = t520;
    *(uint8_t*)0x7fff001fef39 = t521;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t522;
    *(uint8_t*)0x7fff001fef46 = t523;
    *(uint8_t*)0x7fff001fef45 = t524;
    *(uint8_t*)0x7fff001fef44 = t525;
    *(uint8_t*)0x7fff001fef43 = t526;
    *(uint8_t*)0x7fff001fef42 = t527;
    *(uint8_t*)0x7fff001fef41 = t528;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t536;
    *(uint8_t*)0x7fff001fef96 = t537;
    *(uint8_t*)0x7fff001fef95 = t538;
    *(uint8_t*)0x7fff001fef94 = t539;
    *(uint8_t*)0x7fff001fef93 = t540;
    *(uint8_t*)0x7fff001fef92 = t541;
    *(uint8_t*)0x7fff001fef91 = t542;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t543;
    *(uint8_t*)0x7fff001fef9e = t544;
    *(uint8_t*)0x7fff001fef9d = t545;
    *(uint8_t*)0x7fff001fef9c = t546;
    *(uint8_t*)0x7fff001fef9b = t547;
    *(uint8_t*)0x7fff001fef9a = t548;
    *(uint8_t*)0x7fff001fef99 = t549;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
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

    // 0x14049d84f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413152b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413152c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1413152db: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140dec245: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dec261: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x140dec28a: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x91;
    *(uint8_t*)0x7fff001febc6 = 0xa4;
    *(uint8_t*)0x7fff001febc5 = 0x85;
    *(uint8_t*)0x7fff001febc4 = 0x45;
    *(uint8_t*)0x7fff001febc3 = 0x85;
    *(uint8_t*)0x7fff001febc2 = 0xa6;
    *(uint8_t*)0x7fff001febc1 = 0x79;
    *(uint64_t*)0x7fff001febc0 = v2836;

    // 0x140dec2a1: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x4f;
    *(uint8_t*)0x7fff001febd6 = 0xb7;
    *(uint8_t*)0x7fff001febd5 = 0x39;
    *(uint8_t*)0x7fff001febd4 = 0xf0;
    *(uint8_t*)0x7fff001febd3 = 0xd4;
    *(uint8_t*)0x7fff001febd2 = 0x80;
    *(uint8_t*)0x7fff001febd1 = 0x63;
    *(uint64_t*)0x7fff001febd0 = v2856;

    // 0x140dec31b: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3006;

    // 0x140dec32c: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v2881;

    // 0x140dec358: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v2968;

    // 0x140dec371: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3115;

    // 0x140dec3bb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc13cc2e2c47cf852;

    // 0x140dec3c2: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3219;

    // 0x140dec3ec: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcd08daf5d700d352;

    // 0x140dec41e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3311;

    // 0x140dec42c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x61150f1b68c5353d;

    // 0x140dec43f: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x61150f1b68c5353e;

    // 0x140dec445: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3361;

    // 0x140dec45f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3378;

    // 0x140dec469: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3409;

    // 0x140dec47d: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x63;
    *(uint8_t*)0x7fff001fec76 = 0x8f;
    *(uint8_t*)0x7fff001fec75 = 0xe7;
    *(uint8_t*)0x7fff001fec74 = 0x5b;
    *(uint8_t*)0x7fff001fec73 = 0xca;
    *(uint8_t*)0x7fff001fec72 = 0x50;
    *(uint8_t*)0x7fff001fec71 = 0xe7;
    *(uint64_t*)0x7fff001fec70 = v3430;

    // 0x140dec4f5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3565;

    // 0x140dec57d: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x4f;
    *(uint8_t*)0x7fff001fec06 = 0xb6;
    *(uint8_t*)0x7fff001fec05 = 0xb6;
    *(uint8_t*)0x7fff001fec04 = 0x11;
    *(uint8_t*)0x7fff001fec03 = 0xb;
    *(uint8_t*)0x7fff001fec02 = 0x80;
    *(uint8_t*)0x7fff001fec01 = 0x1f;
    *(uint64_t*)0x7fff001fec00 = v3700;

    // 0x140dec58e: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x140dec59b: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0xb0;
    *(uint8_t*)0x7fff001febf6 = 0x49;
    *(uint8_t*)0x7fff001febf5 = 0xc9;
    *(uint8_t*)0x7fff001febf4 = 0xed;
    *(uint8_t*)0x7fff001febf3 = 0xf4;
    *(uint8_t*)0x7fff001febf2 = 0x9f;
    *(uint8_t*)0x7fff001febf1 = 0xd0;
    *(uint64_t*)0x7fff001febf0 = v3742;

    // 0x140dec5ac: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3767;

    // 0x140dec5c0: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3812;

    // 0x140dec5ee: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0x9f;
    *(uint8_t*)0x7fff001fed35 = 0xe5;
    *(uint8_t*)0x7fff001fed34 = 0x32;
    *(uint8_t*)0x7fff001fed33 = 0xc5;
    *(uint8_t*)0x7fff001fed32 = 0x40;
    *(uint8_t*)0x7fff001fed31 = 0x1b;
    *(uint64_t*)0x7fff001fed30 = v2832;

    // 0x140dec603: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint8_t*)0x7fff001febbb = 0x40;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x3d;
    *(uint64_t*)0x7fff001febb8 = v3872;

    // 0x140dec627: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3502;

    // 0x140dec655: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t557;
    *(uint8_t*)0x7fff001febee = t558;
    *(uint8_t*)0x7fff001febed = t559;
    *(uint8_t*)0x7fff001febec = t560;
    *(uint8_t*)0x7fff001febeb = t561;
    *(uint8_t*)0x7fff001febea = t562;
    *(uint8_t*)0x7fff001febe9 = t563;
    *(uint64_t*)0x7fff001febe8 = v3971;

    // 0x140dec65c: imul ecx, ecx, 0x4c2b9ef7
    *(bytes<0>*)<sym> = t564;

    // 0x140dec662: movzx ecx, cx
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x140dec694: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4039;

    // 0x140dec6e3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4126;

    // 0x140dec6ea: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3268;

    // 0x140dec703: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0xaf;
    *(uint8_t*)0x7fff001febfe = 0xc9;
    *(uint8_t*)0x7fff001febfd = 0xbe;
    *(uint8_t*)0x7fff001febfc = 0x10;
    *(uint8_t*)0x7fff001febfb = 0xcb;
    *(uint8_t*)0x7fff001febfa = 0x80;
    *(uint8_t*)0x7fff001febf9 = 0x5f;
    *(uint64_t*)0x7fff001febf8 = v4158;

    // 0x140dec70d: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4177;

    // 0x140dec715: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x54;
    *(uint8_t*)0x7fff001fedae = 0xc4;
    *(uint8_t*)0x7fff001fedad = 0x4f;
    *(uint8_t*)0x7fff001fedac = 0xce;
    *(uint64_t*)0x7fff001feda8 = v4196;

    // 0x140dec731: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4227;

    // 0x140dec739: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4246;

    // 0x140dec741: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v4261;

    // 0x140dec766: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xfb;
    *(uint64_t*)0x7fff001fed40 = v4289;

    // 0x140dec78c: cmp r10, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x140dec793: mov ebx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x140dec79f: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t569;
    *(uint8_t*)0x7fff001fec8e = t570;
    *(uint8_t*)0x7fff001fec8d = t571;
    *(uint8_t*)0x7fff001fec8c = t572;
    *(uint8_t*)0x7fff001fec8b = t573;
    *(uint8_t*)0x7fff001fec8a = t574;
    *(uint8_t*)0x7fff001fec89 = t575;
    *(uint64_t*)0x7fff001fec88 = v3997;

    // 0x140dec7cb: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t576;
    *(uint8_t*)0x7fff001fed66 = t577;
    *(uint8_t*)0x7fff001fed65 = t578;
    *(uint8_t*)0x7fff001fed64 = t579;
    *(uint8_t*)0x7fff001fed63 = t580;
    *(uint8_t*)0x7fff001fed62 = t581;
    *(uint8_t*)0x7fff001fed61 = t582;
    *(uint64_t*)0x7fff001fed60 = v4318;

    // 0x140dec7de: cmp r8, rcx
    *(bytes<0>*)<sym> = t583;

    // 0x140dec7e5: and ebx, esi
    *(bytes<0>*)<sym> = t584;

    // 0x140dec7e7: mov dword ptr [rbp - 0x18c], ebx
    *(uint8_t*)0x7fff001feca7 = t585;
    *(uint8_t*)0x7fff001feca6 = t586;
    *(uint8_t*)0x7fff001feca5 = t587;
    *(uint8_t*)0x7fff001feca4 = t588;
    *(uint32_t*)0x7fff001feca4 = v4448;

    // 0x140dec826: cmp r8, rcx
    *(bytes<0>*)<sym> = t589;

    // 0x140dec831: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = t590;
    *(uint32_t*)0x7fff001feca8 = t591;

    // 0x140dec839: and esi, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x140dec83b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t593;
    *(uint8_t*)0x7fff001fed4e = t594;
    *(uint8_t*)0x7fff001fed4d = t595;
    *(uint8_t*)0x7fff001fed4c = t596;
    *(uint8_t*)0x7fff001fed4b = t597;
    *(uint8_t*)0x7fff001fed4a = t598;
    *(uint8_t*)0x7fff001fed49 = t599;
    *(uint64_t*)0x7fff001fed48 = v4545;

    // 0x140dec856: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xbd46f87a2c1dabe;

    // 0x140dec85d: mov dword ptr [rbp - 0xac], edi
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x140dec881: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t600;
    *(uint8_t*)0x7fff001fee0e = t601;
    *(uint8_t*)0x7fff001fee0d = t602;
    *(uint8_t*)0x7fff001fee0c = t603;
    *(uint8_t*)0x7fff001fee0b = t604;
    *(uint8_t*)0x7fff001fee0a = t605;
    *(uint8_t*)0x7fff001fee09 = t606;
    *(uint64_t*)0x7fff001fee08 = v4642;

    // 0x140dec894: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4663;

    // 0x140dec8b9: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4687;

    // 0x140dec8cb: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4710;

    // 0x140dec926: cmp rsi, rcx
    *(bytes<0>*)<sym> = v4769;

    // 0x140dec932: cmp r13, rcx
    *(bytes<0>*)<sym> = v4827;

    // 0x140dec954: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4890;

    // 0x140dec97f: cmp rax, rsi
    *(bytes<0>*)<sym> = v4794;

    // 0x140dec999: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4917;

    // 0x140dec9a7: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0xad;
    *(uint8_t*)0x7fff001fec6e = 0x1a;
    *(uint8_t*)0x7fff001fec6d = 0xe0;
    *(uint8_t*)0x7fff001fec6c = 0x1b;
    *(uint8_t*)0x7fff001fec6b = 0xe9;
    *(uint8_t*)0x7fff001fec6a = 0x5f;
    *(uint8_t*)0x7fff001fec69 = 0x9e;
    *(uint64_t*)0x7fff001fec68 = v5028;

    // 0x140dec9b3: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t607;
    *(uint8_t*)0x7fff001fee16 = t608;
    *(uint8_t*)0x7fff001fee15 = t609;
    *(uint8_t*)0x7fff001fee14 = t610;
    *(uint8_t*)0x7fff001fee13 = t611;
    *(uint8_t*)0x7fff001fee12 = t612;
    *(uint8_t*)0x7fff001fee11 = t613;
    *(uint64_t*)0x7fff001fee10 = v5041;

    // 0x140dec9bc: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t614;
    *(uint8_t*)0x7fff001fec4e = t615;
    *(uint8_t*)0x7fff001fec4d = t616;
    *(uint8_t*)0x7fff001fec4c = t617;
    *(uint8_t*)0x7fff001fec4b = t618;
    *(uint8_t*)0x7fff001fec4a = t619;
    *(uint8_t*)0x7fff001fec49 = t620;
    *(uint64_t*)0x7fff001fec48 = v5054;

    // 0x140dec9d6: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t621;
    *(uint8_t*)0x7fff001fec46 = t622;
    *(uint8_t*)0x7fff001fec45 = t623;
    *(uint8_t*)0x7fff001fec44 = t624;
    *(uint8_t*)0x7fff001fec43 = t625;
    *(uint8_t*)0x7fff001fec42 = t626;
    *(uint8_t*)0x7fff001fec41 = t627;
    *(uint64_t*)0x7fff001fec40 = v5071;

    // 0x140dec9e4: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5084;

    // 0x140dec9f2: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5097;

    // 0x140deca00: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = t628;
    *(uint8_t*)0x7fff001fec2e = t629;
    *(uint8_t*)0x7fff001fec2d = t630;
    *(uint8_t*)0x7fff001fec2c = t631;
    *(uint8_t*)0x7fff001fec2b = t632;
    *(uint8_t*)0x7fff001fec2a = t633;
    *(uint8_t*)0x7fff001fec29 = t634;
    *(uint64_t*)0x7fff001fec28 = v5110;

    // 0x140deca0e: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v5123;

    // 0x140deca24: mov qword ptr [rsi + rcx], r15
    *(uint64_t*)0x7fff001feb90 = v5140;

    // 0x140deca5c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5247;

    // 0x140decab8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t635;
    *(uint8_t*)0x7fff001fee06 = t636;
    *(uint8_t*)0x7fff001fee05 = t637;
    *(uint8_t*)0x7fff001fee04 = t638;
    *(uint8_t*)0x7fff001fee03 = t639;
    *(uint8_t*)0x7fff001fee02 = t640;
    *(uint8_t*)0x7fff001fee01 = t641;
    *(uint64_t*)0x7fff001fee00 = v5336;

    // 0x140decaf1: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t642;
    *(uint8_t*)0x7fff001fee26 = t643;
    *(uint8_t*)0x7fff001fee25 = t644;
    *(uint8_t*)0x7fff001fee24 = t645;
    *(uint8_t*)0x7fff001fee23 = t646;
    *(uint8_t*)0x7fff001fee22 = t647;
    *(uint8_t*)0x7fff001fee21 = t648;
    *(uint64_t*)0x7fff001fee20 = v5416;

    // 0x140decb2a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t649;
    *(uint8_t*)0x7fff001fedce = t650;
    *(uint8_t*)0x7fff001fedcd = t651;
    *(uint8_t*)0x7fff001fedcc = t652;
    *(uint8_t*)0x7fff001fedcb = t653;
    *(uint8_t*)0x7fff001fedca = t654;
    *(uint8_t*)0x7fff001fedc9 = t655;
    *(uint64_t*)0x7fff001fedc8 = v5496;

    // 0x140decb63: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t656;
    *(uint8_t*)0x7fff001fecc6 = t657;
    *(uint8_t*)0x7fff001fecc5 = t658;
    *(uint8_t*)0x7fff001fecc4 = t659;
    *(uint8_t*)0x7fff001fecc3 = t660;
    *(uint8_t*)0x7fff001fecc2 = t661;
    *(uint8_t*)0x7fff001fecc1 = t662;
    *(uint64_t*)0x7fff001fecc0 = v5576;

    // 0x140decb9f: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t663;
    *(uint8_t*)0x7fff001fecce = t664;
    *(uint8_t*)0x7fff001feccd = t665;
    *(uint8_t*)0x7fff001feccc = t666;
    *(uint8_t*)0x7fff001feccb = t667;
    *(uint8_t*)0x7fff001fecca = t668;
    *(uint8_t*)0x7fff001fecc9 = t669;
    *(uint64_t*)0x7fff001fecc8 = v5656;

    // 0x140decbdb: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t670;
    *(uint8_t*)0x7fff001fecd6 = t671;
    *(uint8_t*)0x7fff001fecd5 = t672;
    *(uint8_t*)0x7fff001fecd4 = t673;
    *(uint8_t*)0x7fff001fecd3 = t674;
    *(uint8_t*)0x7fff001fecd2 = t675;
    *(uint8_t*)0x7fff001fecd1 = t676;
    *(uint64_t*)0x7fff001fecd0 = v5736;

    // 0x140decc17: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t677;
    *(uint8_t*)0x7fff001fecde = t678;
    *(uint8_t*)0x7fff001fecdd = t679;
    *(uint8_t*)0x7fff001fecdc = t680;
    *(uint8_t*)0x7fff001fecdb = t681;
    *(uint8_t*)0x7fff001fecda = t682;
    *(uint8_t*)0x7fff001fecd9 = t683;
    *(uint64_t*)0x7fff001fecd8 = v5816;

    // 0x140decc53: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t684;
    *(uint8_t*)0x7fff001fece6 = t685;
    *(uint8_t*)0x7fff001fece5 = t686;
    *(uint8_t*)0x7fff001fece4 = t687;
    *(uint8_t*)0x7fff001fece3 = t688;
    *(uint8_t*)0x7fff001fece2 = t689;
    *(uint8_t*)0x7fff001fece1 = t690;
    *(uint64_t*)0x7fff001fece0 = v5896;

    // 0x140decc8f: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t691;
    *(uint8_t*)0x7fff001fecee = t692;
    *(uint8_t*)0x7fff001feced = t693;
    *(uint8_t*)0x7fff001fecec = t694;
    *(uint8_t*)0x7fff001feceb = t695;
    *(uint8_t*)0x7fff001fecea = t696;
    *(uint8_t*)0x7fff001fece9 = t697;
    *(uint64_t*)0x7fff001fece8 = v5976;

    // 0x140decccb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t698;
    *(uint8_t*)0x7fff001fecf6 = t699;
    *(uint8_t*)0x7fff001fecf5 = t700;
    *(uint8_t*)0x7fff001fecf4 = t701;
    *(uint8_t*)0x7fff001fecf3 = t702;
    *(uint8_t*)0x7fff001fecf2 = t703;
    *(uint8_t*)0x7fff001fecf1 = t704;
    *(uint64_t*)0x7fff001fecf0 = v6056;

    // 0x140decd07: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t705;
    *(uint8_t*)0x7fff001fecfe = t706;
    *(uint8_t*)0x7fff001fecfd = t707;
    *(uint8_t*)0x7fff001fecfc = t708;
    *(uint8_t*)0x7fff001fecfb = t709;
    *(uint8_t*)0x7fff001fecfa = t710;
    *(uint8_t*)0x7fff001fecf9 = t711;
    *(uint64_t*)0x7fff001fecf8 = v6136;

    // 0x140decd43: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t712;
    *(uint8_t*)0x7fff001fed06 = t713;
    *(uint8_t*)0x7fff001fed05 = t714;
    *(uint8_t*)0x7fff001fed04 = t715;
    *(uint8_t*)0x7fff001fed03 = t716;
    *(uint8_t*)0x7fff001fed02 = t717;
    *(uint8_t*)0x7fff001fed01 = t718;
    *(uint64_t*)0x7fff001fed00 = v6216;

    // 0x140decd7f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t719;
    *(uint8_t*)0x7fff001fed0e = t720;
    *(uint8_t*)0x7fff001fed0d = t721;
    *(uint8_t*)0x7fff001fed0c = t722;
    *(uint8_t*)0x7fff001fed0b = t723;
    *(uint8_t*)0x7fff001fed0a = t724;
    *(uint8_t*)0x7fff001fed09 = t725;
    *(uint64_t*)0x7fff001fed08 = v6296;

    // 0x140decdbd: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t726;
    *(uint8_t*)0x7fff001fed16 = t727;
    *(uint8_t*)0x7fff001fed15 = t728;
    *(uint8_t*)0x7fff001fed14 = t729;
    *(uint8_t*)0x7fff001fed13 = t730;
    *(uint8_t*)0x7fff001fed12 = t731;
    *(uint8_t*)0x7fff001fed11 = t732;
    *(uint64_t*)0x7fff001fed10 = v6384;

    // 0x140deceda: mov qword ptr [rbp - 0x1d0], rbx
    *(uint8_t*)0x7fff001fec67 = t733;
    *(uint8_t*)0x7fff001fec66 = t734;
    *(uint8_t*)0x7fff001fec65 = t735;
    *(uint8_t*)0x7fff001fec64 = t736;
    *(uint8_t*)0x7fff001fec63 = t737;
    *(uint8_t*)0x7fff001fec62 = t738;
    *(uint8_t*)0x7fff001fec61 = t739;
    *(uint64_t*)0x7fff001fec60 = v6700;

    // 0x140decefd: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6752;

    // 0x140decf18: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6776;

    // 0x140ded013: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7065;

    // 0x140ded036: and ecx, r10d
    *(bytes<0>*)<sym> = t740;

    // 0x140ded03c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t741;
    *(uint8_t*)0x7fff001feda6 = t742;
    *(uint8_t*)0x7fff001feda5 = t743;
    *(uint8_t*)0x7fff001feda4 = t744;
    *(uint8_t*)0x7fff001feda3 = t745;
    *(uint8_t*)0x7fff001feda2 = t746;
    *(uint8_t*)0x7fff001feda1 = t747;
    *(uint64_t*)0x7fff001feda0 = v7109;

    // 0x140ded0c6: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t748;
    *(uint8_t*)0x7fff001fec56 = t749;
    *(uint8_t*)0x7fff001fec55 = t750;
    *(uint8_t*)0x7fff001fec54 = t751;
    *(uint8_t*)0x7fff001fec53 = t752;
    *(uint8_t*)0x7fff001fec52 = t753;
    *(uint8_t*)0x7fff001fec51 = t754;
    *(uint64_t*)0x7fff001fec50 = v7276;

    // 0x140ded0ed: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7319;

    // 0x140ded166: and eax, r11d
    *(bytes<0>*)<sym> = t755;

    // 0x140ded169: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t756;
    *(uint8_t*)0x7fff001fed4e = t757;
    *(uint8_t*)0x7fff001fed4d = t758;
    *(uint8_t*)0x7fff001fed4c = t759;
    *(uint8_t*)0x7fff001fed4b = t760;
    *(uint8_t*)0x7fff001fed4a = t761;
    *(uint8_t*)0x7fff001fed49 = t762;
    *(uint64_t*)0x7fff001fed48 = v7467;

    // 0x140ded194: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7518;

    // 0x140ded1ac: cmp r9, rcx
    *(bytes<0>*)<sym> = t763;

    // 0x140ded1c0: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t764;
    *(uint8_t*)0x7fff001fed1e = t765;
    *(uint8_t*)0x7fff001fed1d = t766;
    *(uint8_t*)0x7fff001fed1c = t767;
    *(uint8_t*)0x7fff001fed1b = t768;
    *(uint8_t*)0x7fff001fed1a = t769;
    *(uint8_t*)0x7fff001fed19 = t770;
    *(uint64_t*)0x7fff001fed18 = v6515;

    // 0x140ded1f1: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x56;
    *(uint8_t*)0x7fff001fec96 = 0xba;
    *(uint8_t*)0x7fff001fec95 = 0x11;
    *(uint8_t*)0x7fff001fec94 = 0x11;
    *(uint8_t*)0x7fff001fec93 = 0xf5;
    *(uint8_t*)0x7fff001fec92 = 0x32;
    *(uint8_t*)0x7fff001fec91 = 0x61;
    *(uint64_t*)0x7fff001fec90 = v7611;

    // 0x140ded200: mov qword ptr [r15 + r11], rcx
    *(uint64_t*)0x7fff001feb90 = v7611;

    // 0x140ded218: cmp r14, rax
    *(bytes<0>*)<sym> = t771;

    // 0x140ded21f: mov byte ptr [rbp - 0x55], r11b
    *(uint8_t*)0x7fff001feddb = t772;
    *(uint8_t*)0x7fff001feddb = t772;

    // 0x140ded25d: mov qword ptr [r15 + rcx], r13
    *(uint64_t*)0x7fff001feb90 = v7715;

    // 0x140ded275: cmp r14, rax
    *(bytes<0>*)<sym> = t773;

    // 0x140ded299: movups xmmword ptr [rax + r9], xmm1
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint128_t*)0x7fff001feb90 = 0x0;

    // 0x140ded2dd: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140ded30d: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140ded36c: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140ded39f: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140ded3b6: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140ded3d1: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140ded3ed: mov dword ptr [rbp - 0x148], r13d
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x140ded432: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t774;
    *(uint8_t*)0x7fff001fecc6 = t775;
    *(uint8_t*)0x7fff001fecc5 = t776;
    *(uint8_t*)0x7fff001fecc4 = t777;
    *(uint8_t*)0x7fff001fecc3 = t778;
    *(uint8_t*)0x7fff001fecc2 = t779;
    *(uint8_t*)0x7fff001fecc1 = t780;
    *(uint64_t*)0x7fff001fecc0 = v8028;

    // 0x140ded476: movzx eax, r11b
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x140ded47a: and eax, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t783;

    // 0x140ded480: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t784;
    *(uint8_t*)0x7fff001fed6e = t785;
    *(uint8_t*)0x7fff001fed6d = t786;
    *(uint8_t*)0x7fff001fed6c = t787;
    *(uint8_t*)0x7fff001fed6b = t788;
    *(uint8_t*)0x7fff001fed6a = t789;
    *(uint8_t*)0x7fff001fed69 = t790;
    *(uint64_t*)0x7fff001fed68 = v8135;

    // 0x140ded48e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t791;
    *(uint8_t*)0x7fff001fed3e = t792;
    *(uint8_t*)0x7fff001fed3d = t793;
    *(uint8_t*)0x7fff001fed3c = t794;
    *(uint8_t*)0x7fff001fed3b = t795;
    *(uint8_t*)0x7fff001fed3a = t796;
    *(uint8_t*)0x7fff001fed39 = t797;
    *(uint64_t*)0x7fff001fed38 = v8157;

    // 0x140ded4e0: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t798;
    *(uint8_t*)0x7fff001fecd6 = t799;
    *(uint8_t*)0x7fff001fecd5 = t800;
    *(uint8_t*)0x7fff001fecd4 = t801;
    *(uint8_t*)0x7fff001fecd3 = t802;
    *(uint8_t*)0x7fff001fecd2 = t803;
    *(uint8_t*)0x7fff001fecd1 = t804;
    *(uint64_t*)0x7fff001fecd0 = v8247;

    // 0x140ded4ef: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t805;
    *(uint8_t*)0x7fff001fecde = t806;
    *(uint8_t*)0x7fff001fecdd = t807;
    *(uint8_t*)0x7fff001fecdc = t808;
    *(uint8_t*)0x7fff001fecdb = t809;
    *(uint8_t*)0x7fff001fecda = t810;
    *(uint8_t*)0x7fff001fecd9 = t811;
    *(uint64_t*)0x7fff001fecd8 = v8266;

    // 0x140ded4f9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t812;
    *(uint8_t*)0x7fff001fece6 = t813;
    *(uint8_t*)0x7fff001fece5 = t814;
    *(uint8_t*)0x7fff001fece4 = t815;
    *(uint8_t*)0x7fff001fece3 = t816;
    *(uint8_t*)0x7fff001fece2 = t817;
    *(uint8_t*)0x7fff001fece1 = t818;
    *(uint64_t*)0x7fff001fece0 = v8281;

    // 0x140ded510: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140ded51b: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140ded52b: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140ded53b: mov dword ptr [rbp - 0x120], eax
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140ded548: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x140ded552: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140ded576: mov dword ptr [rbp - 0xa4], eax
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x140ded59d: mov dword ptr [rbp - 0x54], eax
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x140ded5d8: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v8614;

    // 0x140ded5e3: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded607: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded618: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded62c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded63b: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded780: mov dword ptr [rbp - 0x184], r8d
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x140ded80c: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded826: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded835: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded986: mov dword ptr [rbp - 0x110], ebx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140ded9bc: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded9c9: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v10017;

    // 0x140ded9d5: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deda1d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deda2a: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140deda42: cmp r13b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deda4f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedbaa: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140dedbc7: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140dedbdd: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedbe7: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10781;

    // 0x140dedbf3: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedc45: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedc62: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedc6d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedd92: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140deddee: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deddf8: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v11550;

    // 0x140dede01: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dede55: cmp r8b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dede73: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dede7f: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee00c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee015: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12311;

    // 0x140dee01e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee068: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee088: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee092: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee1e2: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140dee26c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee288: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee297: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee3eb: mov dword ptr [rbp - 0x7c], r8d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140dee3fc: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140dee42c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v13806;

    // 0x140dee47c: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee49a: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee4a7: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee61b: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140dee62c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee63b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee687: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee6a9: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee6b5: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee88c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee8a5: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee8b2: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deea1f: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140deea3e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deea48: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v16035;

    // 0x140deea51: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deea95: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeab6: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeac3: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deec36: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140deec5e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v16792;

    // 0x140deecac: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deecc4: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deecd0: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deee22: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140deee32: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140deee59: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deee63: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17536;

    // 0x140deee6c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeeb8: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeedc: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeee8: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140def044: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140def054: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140def0b9: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140def0d3: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140def0df: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140def2d4: mov ebx, edx
    *(bytes<0>*)<sym> = t819;

    // 0x140def2d6: and ebx, edi
    *(bytes<0>*)<sym> = t820;

    // 0x140def2df: lea ecx, [r14 + rdx]
    *(bytes<0>*)<sym> = t821;

    // 0x140def2e3: and ecx, edi
    *(bytes<0>*)<sym> = t822;

    // 0x140def2f3: mov r10d, r9d
    *(bytes<0>*)<sym> = t823;

    // 0x140def2f6: and r10d, edi
    *(bytes<0>*)<sym> = t824;

    // 0x140def2fb: cmp ebx, ecx
    *(bytes<0>*)<sym> = t825;

    // 0x140def301: add r8d, esi
    *(bytes<0>*)<sym> = t826;

    // 0x140def304: add r9d, r8d
    *(bytes<0>*)<sym> = t827;

    // 0x140def307: and edi, r9d
    *(bytes<0>*)<sym> = t828;

    // 0x140def31f: cmp r10d, edi
    *(bytes<0>*)<sym> = t829;

    // 0x140def325: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t830;

    // 0x140def346: movzx edx, sil
    *(bytes<0>*)<sym> = t831;
    *(bytes<0>*)<sym> = t832;

    // 0x140def39b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t833;
    *(uint8_t*)0x7fff001fedf6 = t834;
    *(uint8_t*)0x7fff001fedf5 = t835;
    *(uint8_t*)0x7fff001fedf4 = t836;
    *(uint8_t*)0x7fff001fedf3 = t837;
    *(uint8_t*)0x7fff001fedf2 = t838;
    *(uint8_t*)0x7fff001fedf1 = t839;
    *(uint64_t*)0x7fff001fedf0 = v19394;

    // 0x140def3b4: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t840;
    *(uint8_t*)0x7fff001fee46 = t841;
    *(uint8_t*)0x7fff001fee45 = t842;
    *(uint8_t*)0x7fff001fee44 = t843;
    *(uint8_t*)0x7fff001fee43 = t844;
    *(uint8_t*)0x7fff001fee42 = t845;
    *(uint8_t*)0x7fff001fee41 = t846;
    *(uint64_t*)0x7fff001fee40 = v19426;

    // 0x140def3b7: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t847;
    *(uint8_t*)0x7fff001fee4e = t848;
    *(uint8_t*)0x7fff001fee4d = t849;
    *(uint8_t*)0x7fff001fee4c = t850;
    *(uint8_t*)0x7fff001fee4b = t851;
    *(uint8_t*)0x7fff001fee4a = t852;
    *(uint8_t*)0x7fff001fee49 = t853;
    *(uint64_t*)0x7fff001fee48 = v19416;

    // 0x140def3e2: cmp qword ptr [rbp - 0x1d0], 0
    *(bytes<0>*)<sym> = v6700;

    // 0x140def3f5: and r14d, esi
    *(bytes<0>*)<sym> = t854;

    // 0x140def409: or r14d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t855;

    // 0x140def459: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t856;
    *(uint8_t*)0x7fff001fee76 = t857;
    *(uint8_t*)0x7fff001fee75 = t858;
    *(uint8_t*)0x7fff001fee74 = t859;
    *(uint8_t*)0x7fff001fee73 = t860;
    *(uint8_t*)0x7fff001fee72 = t861;
    *(uint8_t*)0x7fff001fee71 = t862;
    *(uint64_t*)0x7fff001fee70 = v19610;

    // 0x140def4b1: mov qword ptr [rcx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t863;
    *(uint8_t*)0x7fff001fef2e = t864;
    *(uint8_t*)0x7fff001fef2d = t865;
    *(uint8_t*)0x7fff001fef2c = t866;
    *(uint8_t*)0x7fff001fef2b = t867;
    *(uint8_t*)0x7fff001fef2a = t868;
    *(uint8_t*)0x7fff001fef29 = t869;
    *(uint64_t*)0x7fff001fef28 = v19711;

    // 0x140def51d: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t870;
    *(uint8_t*)0x7fff001fef36 = t871;
    *(uint8_t*)0x7fff001fef35 = t872;
    *(uint8_t*)0x7fff001fef34 = t873;
    *(uint8_t*)0x7fff001fef33 = t874;
    *(uint8_t*)0x7fff001fef32 = t875;
    *(uint8_t*)0x7fff001fef31 = t876;
    *(uint64_t*)0x7fff001fef30 = v19843;

    // 0x140def540: mov qword ptr [r15 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v19876;

    // 0x140def603: mov qword ptr [r15 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t877;
    *(uint8_t*)0x7fff001fef66 = t878;
    *(uint8_t*)0x7fff001fef65 = t879;
    *(uint8_t*)0x7fff001fef64 = t880;
    *(uint8_t*)0x7fff001fef63 = t881;
    *(uint8_t*)0x7fff001fef62 = t882;
    *(uint8_t*)0x7fff001fef61 = t883;
    *(uint64_t*)0x7fff001fef60 = v19951;

    // 0x140def621: mov r10d, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t591;

    // 0x140def62b: movzx r11d, r10b
    *(bytes<0>*)<sym> = t884;
    *(bytes<0>*)<sym> = t885;

    // 0x140def62f: and r11d, dword ptr [rbp - 0x18c]
    *(bytes<0>*)<sym> = t886;

    // 0x140def663: mov qword ptr [r15 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v19971;

    // 0x140def68d: movzx ecx, cl
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x140def690: or ecx, r14d
    *(bytes<0>*)<sym> = t889;

    // 0x140def693: and ecx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t890;

    // 0x140def6ad: mov qword ptr [r15 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v20291;

    // 0x140def6b4: mov qword ptr [r15 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v20283;

    // 0x140def7c2: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t891;
    *(uint8_t*)0x7fff001fefb6 = t892;
    *(uint8_t*)0x7fff001fefb5 = t893;
    *(uint8_t*)0x7fff001fefb4 = t894;
    *(uint8_t*)0x7fff001fefb3 = t895;
    *(uint8_t*)0x7fff001fefb2 = t896;
    *(uint8_t*)0x7fff001fefb1 = t897;
    *(uint64_t*)0x7fff001fefb0 = v20613;

    // 0x140def853: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t898;
    *(uint8_t*)0x7fff001fefde = t899;
    *(uint8_t*)0x7fff001fefdd = t900;
    *(uint8_t*)0x7fff001fefdc = t901;
    *(uint8_t*)0x7fff001fefdb = t902;
    *(uint8_t*)0x7fff001fefda = t903;
    *(uint8_t*)0x7fff001fefd9 = t904;
    *(uint64_t*)0x7fff001fefd8 = v20764;

    // 0x140def868: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa0;
    *(uint8_t*)0x7fff001fefe6 = 0x99;
    *(uint8_t*)0x7fff001fefe5 = 0xf4;
    *(uint8_t*)0x7fff001fefe4 = 0x69;
    *(uint8_t*)0x7fff001fefe3 = 0x8a;
    *(uint8_t*)0x7fff001fefe2 = 0xe4;
    *(uint8_t*)0x7fff001fefe1 = 0xbe;
    *(uint64_t*)0x7fff001fefe0 = v20785;

    // 0x1410e55ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t905;
    *(uint8_t*)0x7fff001fee36 = t906;
    *(uint8_t*)0x7fff001fee35 = t907;
    *(uint8_t*)0x7fff001fee34 = t908;
    *(uint8_t*)0x7fff001fee33 = t909;
    *(uint8_t*)0x7fff001fee32 = t910;
    *(uint8_t*)0x7fff001fee31 = t911;
    *(uint64_t*)0x7fff001fee30 = v21024;

    // 0x1410e55fe: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t912;
    *(uint8_t*)0x7fff001fed6e = t913;
    *(uint8_t*)0x7fff001fed6d = t914;
    *(uint8_t*)0x7fff001fed6c = t915;
    *(uint8_t*)0x7fff001fed6b = t916;
    *(uint8_t*)0x7fff001fed6a = t917;
    *(uint8_t*)0x7fff001fed69 = t918;
    *(uint64_t*)0x7fff001fed68 = v21053;

    // 0x1410e5624: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe0bb71091122c9a5;

    // 0x1410e5627: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1410e5637: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe0bb71091122c9a6;

    // 0x1410e5640: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v21108;

    // 0x1410e5650: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4207b2d1a804a680;

    // 0x1410e5656: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21140;

    // 0x1410e566d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4207b2d1a804a67f;

    // 0x1410e5673: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1410e56a6: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v21051;

    // 0x1410e56b1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t919;
    *(uint8_t*)0x7fff001fee16 = t920;
    *(uint8_t*)0x7fff001fee15 = t921;
    *(uint8_t*)0x7fff001fee14 = t922;
    *(uint8_t*)0x7fff001fee13 = t923;
    *(uint8_t*)0x7fff001fee12 = t924;
    *(uint8_t*)0x7fff001fee11 = t925;
    *(uint64_t*)0x7fff001fee10 = v21253;

    // 0x1410e56b9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t926;
    *(uint8_t*)0x7fff001fed26 = t927;
    *(uint8_t*)0x7fff001fed25 = t928;
    *(uint8_t*)0x7fff001fed24 = t929;
    *(uint8_t*)0x7fff001fed23 = t930;
    *(uint8_t*)0x7fff001fed22 = t931;
    *(uint8_t*)0x7fff001fed21 = t932;
    *(uint64_t*)0x7fff001fed20 = v21266;

    // 0x1410e56c4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t933;
    *(uint8_t*)0x7fff001fee0e = t934;
    *(uint8_t*)0x7fff001fee0d = t935;
    *(uint8_t*)0x7fff001fee0c = t936;
    *(uint8_t*)0x7fff001fee0b = t937;
    *(uint8_t*)0x7fff001fee0a = t938;
    *(uint8_t*)0x7fff001fee09 = t939;
    *(uint64_t*)0x7fff001fee08 = v21279;

    // 0x1410e56cf: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t940;
    *(uint8_t*)0x7fff001fed96 = t941;
    *(uint8_t*)0x7fff001fed95 = t942;
    *(uint8_t*)0x7fff001fed94 = t943;
    *(uint8_t*)0x7fff001fed93 = t944;
    *(uint8_t*)0x7fff001fed92 = t945;
    *(uint8_t*)0x7fff001fed91 = t946;
    *(uint64_t*)0x7fff001fed90 = v21292;

    // 0x1410e56dd: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v21305;

    // 0x1410e56eb: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t947;
    *(uint8_t*)0x7fff001fed1e = t948;
    *(uint8_t*)0x7fff001fed1d = t949;
    *(uint8_t*)0x7fff001fed1c = t950;
    *(uint8_t*)0x7fff001fed1b = t951;
    *(uint8_t*)0x7fff001fed1a = t952;
    *(uint8_t*)0x7fff001fed19 = t953;
    *(uint64_t*)0x7fff001fed18 = v21318;

    // 0x1410e56f9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t954;
    *(uint8_t*)0x7fff001fed7e = t955;
    *(uint8_t*)0x7fff001fed7d = t956;
    *(uint8_t*)0x7fff001fed7c = t957;
    *(uint8_t*)0x7fff001fed7b = t958;
    *(uint8_t*)0x7fff001fed7a = t959;
    *(uint8_t*)0x7fff001fed79 = t960;
    *(uint64_t*)0x7fff001fed78 = v21331;

    // 0x1410e5707: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t961;
    *(uint8_t*)0x7fff001fed0e = t962;
    *(uint8_t*)0x7fff001fed0d = t963;
    *(uint8_t*)0x7fff001fed0c = t964;
    *(uint8_t*)0x7fff001fed0b = t965;
    *(uint8_t*)0x7fff001fed0a = t966;
    *(uint8_t*)0x7fff001fed09 = t967;
    *(uint64_t*)0x7fff001fed08 = v21344;

    // 0x1410e5715: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v21357;

    // 0x1410e5720: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v21370;

    // 0x1410e572e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21383;

    // 0x1410e573c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t968;
    *(uint8_t*)0x7fff001fed8e = t969;
    *(uint8_t*)0x7fff001fed8d = t970;
    *(uint8_t*)0x7fff001fed8c = t971;
    *(uint8_t*)0x7fff001fed8b = t972;
    *(uint8_t*)0x7fff001fed8a = t973;
    *(uint8_t*)0x7fff001fed89 = t974;
    *(uint64_t*)0x7fff001fed88 = v21396;

    // 0x1410e574a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21409;

    // 0x1410e5758: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21422;

    // 0x1410e5766: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t975;
    *(uint8_t*)0x7fff001fed16 = t976;
    *(uint8_t*)0x7fff001fed15 = t977;
    *(uint8_t*)0x7fff001fed14 = t978;
    *(uint8_t*)0x7fff001fed13 = t979;
    *(uint8_t*)0x7fff001fed12 = t980;
    *(uint8_t*)0x7fff001fed11 = t981;
    *(uint64_t*)0x7fff001fed10 = v21435;

    // 0x1410e57e9: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x1410e5822: movdqu xmmword ptr [rcx + rax], xmm1
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1410e58ed: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e58f3: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1410e5907: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21696;

    // 0x1410e592d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x73;
    *(uint8_t*)0x7fff001fee06 = 0xa7;
    *(uint8_t*)0x7fff001fee05 = 0x78;
    *(uint8_t*)0x7fff001fee04 = 0x8b;
    *(uint8_t*)0x7fff001fee03 = 0xec;
    *(uint8_t*)0x7fff001fee02 = 0x1c;
    *(uint8_t*)0x7fff001fee01 = 0xf5;
    *(uint64_t*)0x7fff001fee00 = v21785;

    // 0x1410e5942: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e5949: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1410e598d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e5993: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1410e59ba: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x48;
    *(uint8_t*)0x7fff001fede6 = 0x90;
    *(uint8_t*)0x7fff001fede5 = 0x88;
    *(uint8_t*)0x7fff001fede4 = 0xae;
    *(uint8_t*)0x7fff001fede3 = 0x1d;
    *(uint8_t*)0x7fff001fede2 = 0xda;
    *(uint8_t*)0x7fff001fede1 = 0x12;
    *(uint64_t*)0x7fff001fede0 = v22135;

    // 0x1410e5a3b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb281eb7ca152b24a;

    // 0x1410e5a44: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22293;

    // 0x1410e5ab9: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x1b;
    *(uint8_t*)0x7fff001fede9 = 0xd;
    *(uint64_t*)0x7fff001fede8 = v22410;

    // 0x1410e5b83: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xec;
    *(uint64_t*)0x7fff001fedf0 = v22644;

    // 0x1410e5b8e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22671;

    // 0x1410e5bd8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x37a62ed38f82d6b2;

    // 0x1410e5cbb: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t982;
    *(uint8_t*)0x7fff001fed3e = t983;
    *(uint8_t*)0x7fff001fed3d = t984;
    *(uint8_t*)0x7fff001fed3c = t985;
    *(uint8_t*)0x7fff001fed3b = t986;
    *(uint8_t*)0x7fff001fed3a = t987;
    *(uint8_t*)0x7fff001fed39 = t988;
    *(uint64_t*)0x7fff001fed38 = v23019;

    // 0x1410e5cd6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23059;
```
