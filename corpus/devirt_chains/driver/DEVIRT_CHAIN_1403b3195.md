# Devirtualized pseudocode — chain driver_1403b3195

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b3195` |
| seed | `0x93eea2a44c4797f1` |
| insns_emulated | `3896` |
| expected_insns | `1423` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcd11c4aa6c064f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1342 |
| raw mem_writes | 6405 |
| stmts after lifting | 3067 |
| constant-only writes before fold | 1499 |
| constant-only writes after fold  | 1499 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 791 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.03 |

## Final register state (meta.final_regs)

```
   rax = 0xcd11c4aa6c05258
   rcx = 0x9301a9dd92ba0e97
   rdx = 0xe904ae003939b12f
   r12 = 0x7fff001ff060
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcd11c4aa6c064f2
```

## CSE common sub-expressions

```
    t1 = (v2818 * v2792)
    t2 = (0x2 + v2820)
    t3 = (v2820 >> 0x2a)
    t4 = (v2835 & v2844)
    t5 = zext<?>(v2861)
    t6 = zext<?>(v2864)
    t7 = (v2865 << 0x2a)
    t8 = (v2873 | v2846)
    t9 = (v3010 - v2887)
   t10 = -(v3823)
   t11 = (v3825 & v3833)
   t12 = (v3844 - v3074)
   t13 = (v3867 & v3833)
   t14 = (v3846 + v3878)
   t15 = (v3894 & v3833)
   t16 = zext<?>(v3914)
   t17 = zext<?>(v3917)
   t18 = zext<?>(v3926)
   t19 = (v3946 >> 0x2a)
   t20 = -(v3955)
   t21 = (v3957 & v3833)
   t22 = (v3854 - v3842)
   t23 = (v3980 & v3833)
   t24 = concat(0x0, (((~(v4000) & ~(v4004)) == 1) ? 0x1 : 0x0))
   t25 = (v3972 - v3878)
   t26 = zext<?>(v4048)
   t27 = zext<?>(v4051)
   t28 = (v4068 & v3989)
   t29 = zext<?>(v4085)
   t30 = zext<?>(v4102)
   t31 = zext<?>(v4111)
   t32 = (v4025 + 0xfffc)
   t33 = (v4120 & v3989)
   t34 = zext<?>(v4145)
   t35 = zext<?>(v4154)
   t36 = zext<?>(v4162)
   t37 = zext<?>(v4178)
   t38 = zext<?>(v4195)
   t39 = zext<?>(v4204)
   t40 = zext<?>(v4221)
   t41 = zext<?>(v4230)
   t42 = zext<?>(v4238)
   t43 = concat(extract<63:8>(v4246), (extract<7:0>(v4238) & extract<7:0>(v4162)))
   t44 = concat(extract<63:8>(v4246), ((extract<7:0>(v4238) & extract<7:0>(v4162)) ^ extract<7:0>(v4162)))
   t45 = (v4112 << 0x2a)
   t46 = (v4262 | v4070)
   t47 = (v4278 ^ v4276)
   t48 = (v4280 * v4276)
   t49 = (v4291 >> 0x3c)
   t50 = (v4300 >> 0x20)
   t51 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t52 = (v4318 ^ v4316)
   t53 = (v4320 * v4316)
   t54 = (v4331 >> 0x3c)
   t55 = (v4340 >> 0x20)
   t56 = (v4342 >> (zext<64>(extract<7:0>(v4333)) & 0x3f))
   t57 = (v4309 ^ v4287)
   t58 = (v4356 * v4276)
   t59 = (v4349 ^ v4327)
   t60 = (v4367 * v4316)
   t61 = (v4374 ^ v4363)
   t62 = (v4385 ^ v4378)
   t63 = (v4396 ^ v4394)
   t64 = (v4398 * v4394)
   t65 = (v4409 >> 0x3c)
   t66 = (v4418 >> 0x20)
   t67 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
   t68 = (v4427 ^ v4405)
   t69 = (v4434 * v4394)
   t70 = (v4441 ^ v4363)
   t71 = (v4452 ^ v4445)
   t72 = (v4454 | v4387)
   t73 = (v4269 ^ v4468)
   t74 = (v4470 * v4468)
   t75 = (v4481 >> 0x3c)
   t76 = (v4490 >> 0x20)
   t77 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t78 = (v4499 ^ v4477)
   t79 = (v4506 * v4468)
   t80 = (v4513 ^ v4363)
   t81 = (v4524 ^ v4517)
   t82 = (v4526 | v4461)
   t83 = concat(extract<63:8>(v4246), ~(((extract<7:0>(v4238) & extract<7:0>(v4162)) ^ extract<7:0>(v4162))))
   t84 = concat(extract<63:8>(v4533), ((v4538 == 0) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v4533), (((v4538 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4238) & extract<7:0>(v4162)) ^ extract<7:0>(v4162)))))
   t86 = concat(extract<63:8>(v4239), (extract<7:0>(v4238) & (((v4538 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4238) & extract<7:0>(v4162)) ^ extract<7:0>(v4162))))))
   t87 = concat(extract<63:8>(v4239), ((extract<7:0>(v4238) & (((v4538 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4238) & extract<7:0>(v4162)) ^ extract<7:0>(v4162))))) ^ (((v4538 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4238) & extract<7:0>(v4162)) ^ extract<7:0>(v4162))))))
   t88 = zext<?>(v4566)
   t89 = zext<?>(v4571)
   t90 = zext<?>(v4578)
   t91 = zext<?>(v4587)
   t92 = zext<?>(v4636)
   t93 = zext<?>(v4639)
   t94 = zext<?>(v4644)
   t95 = zext<?>(v4652)
   t96 = zext<?>(v4661)
   t97 = zext<?>(v4666)
   t98 = zext<?>(v4669)
   t99 = zext<?>(v4680)
  t100 = zext<?>(v4688)
  t101 = concat(0x0, (((~(v4739) & ~(v4743)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4747)
  t103 = zext<?>(v4756)
  t104 = zext<?>(v4764)
  t105 = zext<?>(v4773)
  t106 = concat(v4843, v4844, v4845, v4846, v4956, v4957, v4958, v4959)
  t107 = (v6337 ^ v6335)
  t108 = (v6339 * v6335)
  t109 = (v6350 >> 0x3c)
  t110 = (v6359 >> 0x20)
  t111 = (v6361 >> (zext<64>(extract<7:0>(v6352)) & 0x3f))
  t112 = (v6368 ^ v6346)
  t113 = (v6384 ^ v6382)
  t114 = (v6386 * v6382)
  t115 = (v6397 >> 0x3c)
  t116 = (v6406 >> 0x20)
  t117 = (v6408 >> (zext<64>(extract<7:0>(v6399)) & 0x3f))
  t118 = (v6375 * v6335)
  t119 = (v6415 ^ v6393)
  t120 = (v6426 * v6382)
  t121 = (v6422 ^ v6433)
  t122 = concat(0x0, ((v6488 == 1) ? 0x1 : 0x0))
  t123 = (v6498 ^ v6496)
  t124 = (v6500 * v6496)
  t125 = (v6511 >> 0x3c)
  t126 = (v6520 >> 0x20)
  t127 = (v6522 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t128 = (v6529 ^ v6507)
  t129 = (v6536 * v6496)
  t130 = (v6543 ^ v6433)
  t131 = concat(0x0, ((v6562 == 1) ? 0x1 : 0x0))
  t132 = (v6572 ^ v6570)
  t133 = (v6574 * v6570)
  t134 = (v6585 >> 0x3c)
  t135 = (v6594 >> 0x20)
  t136 = (v6596 >> (zext<64>(extract<7:0>(v6587)) & 0x3f))
  t137 = (v6603 ^ v6581)
  t138 = (v6610 * v6570)
  t139 = (v6617 ^ v6433)
  t140 = concat(0x76418042ebd2df, ((v6636 == 1) ? 0x1 : 0x0))
  t141 = (v6646 ^ v6644)
  t142 = (v6648 * v6644)
  t143 = (v6659 >> 0x3c)
  t144 = (v6668 >> 0x20)
  t145 = (v6670 >> (zext<64>(extract<7:0>(v6661)) & 0x3f))
  t146 = (v6677 ^ v6655)
  t147 = (v6684 * v6644)
  t148 = (v6691 ^ v6433)
  t149 = (v6695 - v6327)
  t150 = (v6702 - v6469)
  t151 = (v6718 + v6710)
  t152 = zext<?>(v6728)
  t153 = concat(extract<63:8>(v6729), (((v6562 == 1) ? 0x1 : 0x0) & ((v6488 == 1) ? 0x1 : 0x0)))
  t154 = concat(extract<63:8>(v6729), ((((v6562 == 1) ? 0x1 : 0x0) & ((v6488 == 1) ? 0x1 : 0x0)) & ((v6636 == 1) ? 0x1 : 0x0)))
  t155 = zext<?>(v6746)
  t156 = zext<?>(v6749)
  t157 = (v6720 * v6750)
  t158 = (v6469 + v6768)
  t159 = (v6774 + v6776)
  t160 = (v6776 + v6327)
  t161 = -(v6797)
  t162 = (v6840 + v6832)
  t163 = (v6854 ^ v6850)
  t164 = (v6856 * v6850)
  t165 = (v6867 >> 0x3c)
  t166 = (v6876 >> 0x20)
  t167 = (v6878 >> (zext<64>(extract<7:0>(v6869)) & 0x3f))
  t168 = (v6885 ^ v6863)
  t169 = (v6901 ^ v6899)
  t170 = (v6903 * v6899)
  t171 = (v6914 >> 0x3c)
  t172 = (v6923 >> 0x20)
  t173 = (v6925 >> (zext<64>(extract<7:0>(v6916)) & 0x3f))
  t174 = (v6892 * v6850)
  t175 = (v6932 ^ v6910)
  t176 = (v6943 * v6899)
  t177 = (v6939 ^ v6950)
  t178 = (v6963 ^ v6961)
  t179 = (v6965 * v6961)
  t180 = (v6976 >> 0x3c)
  t181 = (v6985 >> 0x20)
  t182 = (v6987 >> (zext<64>(extract<7:0>(v6978)) & 0x3f))
  t183 = (v7001 ^ v6954)
  t184 = (v6994 ^ v6972)
  t185 = (v7010 * v6961)
  t186 = (v7017 ^ v6950)
  t187 = (v7028 ^ v7021)
  t188 = (v7030 | v7003)
  t189 = (v7046 ^ v7044)
  t190 = (v7048 * v7044)
  t191 = (v7059 >> 0x3c)
  t192 = (v7068 >> 0x20)
  t193 = (v7070 >> (zext<64>(extract<7:0>(v7061)) & 0x3f))
  t194 = (v7077 ^ v7055)
  t195 = (v7084 * v7044)
  t196 = (v7091 ^ v6950)
  t197 = (v7102 ^ v7095)
  t198 = zext<?>(v7121)
  t199 = zext<?>(v7124)
  t200 = (v7104 | v7037)
  t201 = concat(0x0, ((v7187 == 1) ? 0x1 : 0x0))
  t202 = (v7193 ^ v7191)
  t203 = (v7195 * v7191)
  t204 = (v7206 >> 0x3c)
  t205 = (v7215 >> 0x20)
  t206 = (v7217 >> (zext<64>(extract<7:0>(v7208)) & 0x3f))
  t207 = (v7224 ^ v7202)
  t208 = (v7231 * v7191)
  t209 = (v7238 ^ v6950)
  t210 = (v7260 - v6327)
  t211 = (v7262 - v6469)
  t212 = (v7270 - v6768)
  t213 = (v7302 + v7294)
  t214 = (v7353 * v7355)
  t215 = (v7355 * v7361)
  t216 = (v7386 + v7357)
  t217 = (v7363 + v7401)
  t218 = (v7357 - v7401)
  t219 = (v7498 + v7413)
  t220 = (v7863 + v7413)
  t221 = (v7512 + v7887)
  t222 = (v7899 + v7413)
  t223 = (v7909 - v7887)
  t224 = (v7917 * v7936)
  t225 = (v7891 + v7938)
  t226 = zext<?>(v7954)
  t227 = zext<?>(v7957)
  t228 = zext<?>(v7965)
  t229 = zext<?>(v7968)
  t230 = (v7976 >> 0x1e)
  t231 = zext<?>(v7985)
  t232 = zext<?>(v7988)
  t233 = concat(0x0, (((~(v8005) & ~(v8009)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v8013)
  t235 = zext<?>(v8022)
  t236 = zext<?>(v8031)
  t237 = (v8023 << 0x1e)
  t238 = (v7969 | v8039)
  t239 = (v8053 >> 0x3c)
  t240 = concat(extract<63:8>(v8032), (((~(v8064) & ~(v8068)) == 1) ? 0x1 : 0x0))
  t241 = concat(0x0, ((((~(v8005) & ~(v8009)) == 1) ? 0x1 : 0x0) | (((~(v8064) & ~(v8068)) == 1) ? 0x1 : 0x0)))
  t242 = concat(0x0, (((((~(v8005) & ~(v8009)) == 1) ? 0x1 : 0x0) | (((~(v8064) & ~(v8068)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8055)))
  t243 = (v8087 & v8046)
  t244 = concat(0x0, ((((((~(v8005) & ~(v8009)) == 1) ? 0x1 : 0x0) | (((~(v8064) & ~(v8068)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8055)) - 0x1))
  t245 = zext<?>(v8104)
  t246 = (v8105 << 0x3c)
  t247 = (v8089 | v8107)
  t248 = (v8114 * v8121)
  t249 = (v8123 + v7413)
  t250 = (v8135 - v7887)
  t251 = (v8143 - v7938)
  t252 = (v8159 - v7938)
  t253 = (v8364 * v8289)
  t254 = (v8375 - v8377)
  t255 = (v8371 + v8261)
  t256 = (v8261 - v8377)
  t257 = (v8460 + v8486)
  t258 = (v8476 - v8486)
  t259 = (v8498 * v8348)
  t260 = (v8506 + v8490)
  t261 = (v7952 - v8544)
  t262 = (v8559 + v8551)
  t263 = concat(extract<63:8>(v8571), (extract<7:0>(v7124) ^ 0x1))
  t264 = concat(extract<63:8>(v8571), ((extract<7:0>(v7124) ^ 0x1) | 0x1))
  t265 = zext<?>(v8588)
  t266 = (v8591 * v8561)
  t267 = (v8604 + v8598)
  t268 = (v8633 | v8635)
  t269 = (v8635 + v8631)
  t270 = (v8644 - v8637)
  t271 = (v8656 & v8658)
  t272 = (v8646 & v8658)
  t273 = (v8635 >> 0x2a)
  t274 = zext<?>(v8690)
  t275 = zext<?>(v8706)
  t276 = (v8648 & v8658)
  t277 = zext<?>(v8730)
  t278 = (v8731 << 0x2a)
  t279 = (v8739 | v8715)
  t280 = (v8760 - v8746)
  t281 = (v8770 | v8484)
  t282 = (v8762 * v8795)
  t283 = (v8802 + v8746)
  t284 = (v8834 | v8484)
  t285 = (v9028 - v8927)
  t286 = (v9030 - v4855)
  t287 = (v9046 + v9038)
  t288 = (v9048 * v8795)
  t289 = (v9056 + v4883)
  t290 = zext<?>(v9071)
  t291 = (v9068 & 0xffffffffffffff00)
  t292 = (v9074 * v8795)
  t293 = (v9081 | v9072)
  t294 = concat(extract<63:8>(v9160), (extract<7:0>(v7124) | v2989))
  t295 = concat(extract<63:8>(v9160), 0x0)
  t296 = zext<?>(v9176)
  t297 = concat(0x0, (((v6562 == 1) ? 0x1 : 0x0) & ((v6636 == 1) ? 0x1 : 0x0)))
  t298 = concat(0x0, ((((v6562 == 1) ? 0x1 : 0x0) & ((v6636 == 1) ? 0x1 : 0x0)) & ((v6488 == 1) ? 0x1 : 0x0)))
  t299 = zext<?>(v9216)
  t300 = zext<?>(v9219)
  t301 = (v9220 | v9229)
  t302 = (v9271 * v9127)
  t303 = extract<127:64>((zext<?>(v9271) * 0x2c8fbbd06ef3364c))
  t304 = (v9278 + v5315)
  t305 = ((v9286 + v5334) + zext<?>(v9296))
  t306 = (v9310 - v8865)
  t307 = zext<?>(v9352)
  t308 = zext<?>(v9355)
  t309 = zext<?>(v9363)
  t310 = zext<?>(v9372)
  t311 = zext<?>(v9377)
  t312 = zext<?>(v9385)
  t313 = zext<?>(v9394)
  t314 = zext<?>(v9403)
  t315 = zext<?>(v9412)
  t316 = (v9422 >> 0x1a)
  t317 = (v9431 >> 0x19)
  t318 = zext<?>(v9440)
  t319 = concat(0x0, ((v9457 == 1) ? 0x1 : 0x0))
  t320 = concat(0x0, (((~(v9474) & ~(v9478)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v9482)
  t322 = zext<?>(v9493)
  t323 = zext<?>(v9498)
  t324 = zext<?>(v9506)
  t325 = zext<?>(v9515)
  t326 = zext<?>(v9524)
  t327 = (v9516 << 0x1a)
  t328 = (v9413 | v9532)
  t329 = (v9546 >> 0x34)
  t330 = (v9350 >> 0x33)
  t331 = zext<?>(v9562)
  t332 = concat(0x0, ((v9579 == 1) ? 0x1 : 0x0))
  t333 = concat(0x0, ((v9599 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v9603)
  t335 = zext<?>(v9611)
  t336 = zext<?>(v9619)
  t337 = zext<?>(v9627)
  t338 = concat(0x0, ((v9648 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v9652)
  t340 = concat(0x0, (((~(v9669) & ~(v9673)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v9816)
  t342 = zext<?>(v9824)
  t343 = zext<?>(v9832)
  t344 = zext<?>(v9841)
  t345 = (v9539 & v9850)
  t346 = zext<?>(v9859)
  t347 = (v9860 << 0x34)
  t348 = (v9852 | v9868)
  t349 = (v9875 - v9882)
  t350 = (v9906 + v9902)
  t351 = (v9916 - v9902)
  t352 = (v9932 * v8348)
  t353 = (v9940 + v9924)
  t354 = (v10014 - v9992)
  t355 = (v10038 + v10030)
  t356 = (v10166 * v8836)
  t357 = (v10156 - v10174)
  t358 = (v10200 + v10192)
  t359 = (v10222 + v10214)
  t360 = (v10244 + v10174)
  t361 = (v10284 + v10276)
  t362 = (v10286 + v9677)
  t363 = zext<?>(v10382)
  t364 = (v10471 * v10469)
  t365 = (v10477 >> 0x20)
  t366 = (v10486 >> 0x3c)
  t367 = (v10479 >> (zext<64>(extract<7:0>(v10488)) & 0x3f))
  t368 = (v10495 ^ v10473)
  t369 = (v10502 * v10469)
  t370 = (v10509 ^ v10385)
  t371 = (v10533 * v10513)
  t372 = (v10539 ^ v10385)
  t373 = (v10541 ^ v10535)
  t374 = (v10513 * v10467)
  t375 = (v10559 - v10555)
  t376 = extract<63:56>(v2048)
  t377 = extract<55:48>(v2048)
  t378 = extract<47:40>(v2048)
  t379 = extract<39:32>(v2048)
  t380 = extract<31:24>(v2048)
  t381 = extract<23:16>(v2048)
  t382 = extract<15:8>(v2048)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2054)
  t391 = extract<55:48>(v2054)
  t392 = extract<47:40>(v2054)
  t393 = extract<39:32>(v2054)
  t394 = extract<31:24>(v2054)
  t395 = extract<23:16>(v2054)
  t396 = extract<15:8>(v2054)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2056)
  t405 = extract<55:48>(v2056)
  t406 = extract<47:40>(v2056)
  t407 = extract<39:32>(v2056)
  t408 = extract<31:24>(v2056)
  t409 = extract<23:16>(v2056)
  t410 = extract<15:8>(v2056)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2053)
  t419 = extract<55:48>(v2053)
  t420 = extract<47:40>(v2053)
  t421 = extract<39:32>(v2053)
  t422 = extract<31:24>(v2053)
  t423 = extract<23:16>(v2053)
  t424 = extract<15:8>(v2053)
  t425 = extract<63:56>(v2055)
  t426 = extract<55:48>(v2055)
  t427 = extract<47:40>(v2055)
  t428 = extract<39:32>(v2055)
  t429 = extract<31:24>(v2055)
  t430 = extract<23:16>(v2055)
  t431 = extract<15:8>(v2055)
  t432 = extract<63:56>(v2057)
  t433 = extract<55:48>(v2057)
  t434 = extract<47:40>(v2057)
  t435 = extract<39:32>(v2057)
  t436 = extract<31:24>(v2057)
  t437 = extract<23:16>(v2057)
  t438 = extract<15:8>(v2057)
  t439 = extract<63:56>(v2403)
  t440 = extract<55:48>(v2403)
  t441 = extract<47:40>(v2403)
  t442 = extract<39:32>(v2403)
  t443 = extract<31:24>(v2403)
  t444 = extract<23:16>(v2403)
  t445 = extract<15:8>(v2403)
  t446 = extract<63:56>(v2059)
  t447 = extract<55:48>(v2059)
  t448 = extract<47:40>(v2059)
  t449 = extract<39:32>(v2059)
  t450 = extract<31:24>(v2059)
  t451 = extract<23:16>(v2059)
  t452 = extract<15:8>(v2059)
  t453 = extract<63:56>(v2049)
  t454 = extract<55:48>(v2049)
  t455 = extract<47:40>(v2049)
  t456 = extract<39:32>(v2049)
  t457 = extract<31:24>(v2049)
  t458 = extract<23:16>(v2049)
  t459 = extract<15:8>(v2049)
  t460 = extract<63:56>(v2792)
  t461 = extract<55:48>(v2792)
  t462 = extract<47:40>(v2792)
  t463 = extract<39:32>(v2792)
  t464 = extract<31:24>(v2792)
  t465 = extract<23:16>(v2792)
  t466 = extract<15:8>(v2792)
  t467 = extract<63:56>(v2820)
  t468 = extract<55:48>(v2820)
  t469 = extract<47:40>(v2820)
  t470 = extract<39:32>(v2820)
  t471 = extract<31:24>(v2820)
  t472 = extract<23:16>(v2820)
  t473 = extract<15:8>(v2820)
  t474 = (v2846 - 0x2)
  t475 = extract<31:0>(v2837)
  t476 = (v2861 + zext<?>(v2855))
  t477 = extract<63:56>(v2880)
  t478 = extract<55:48>(v2880)
  t479 = extract<47:40>(v2880)
  t480 = extract<39:32>(v2880)
  t481 = extract<31:24>(v2880)
  t482 = extract<23:16>(v2880)
  t483 = extract<15:8>(v2880)
  t484 = extract<63:56>(v3048)
  t485 = extract<55:48>(v3048)
  t486 = extract<47:40>(v3048)
  t487 = extract<39:32>(v3048)
  t488 = extract<31:24>(v3048)
  t489 = extract<23:16>(v3048)
  t490 = extract<15:8>(v3048)
  t491 = extract<63:56>(v3076)
  t492 = extract<55:48>(v3076)
  t493 = extract<47:40>(v3076)
  t494 = extract<39:32>(v3076)
  t495 = extract<31:24>(v3076)
  t496 = extract<23:16>(v3076)
  t497 = extract<15:8>(v3076)
  t498 = extract<63:56>(v3102)
  t499 = extract<55:48>(v3102)
  t500 = extract<47:40>(v3102)
  t501 = extract<39:32>(v3102)
  t502 = extract<31:24>(v3102)
  t503 = extract<23:16>(v3102)
  t504 = extract<15:8>(v3102)
  t505 = extract<63:56>(v3128)
  t506 = extract<55:48>(v3128)
  t507 = extract<47:40>(v3128)
  t508 = extract<39:32>(v3128)
  t509 = extract<31:24>(v3128)
  t510 = extract<23:16>(v3128)
  t511 = extract<15:8>(v3128)
  t512 = extract<63:56>(v3141)
  t513 = extract<55:48>(v3141)
  t514 = extract<47:40>(v3141)
  t515 = extract<39:32>(v3141)
  t516 = extract<31:24>(v3141)
  t517 = extract<23:16>(v3141)
  t518 = extract<15:8>(v3141)
  t519 = extract<63:56>(v3154)
  t520 = extract<55:48>(v3154)
  t521 = extract<47:40>(v3154)
  t522 = extract<39:32>(v3154)
  t523 = extract<31:24>(v3154)
  t524 = extract<23:16>(v3154)
  t525 = extract<15:8>(v3154)
  t526 = extract<63:56>(v3167)
  t527 = extract<55:48>(v3167)
  t528 = extract<47:40>(v3167)
  t529 = extract<39:32>(v3167)
  t530 = extract<31:24>(v3167)
  t531 = extract<23:16>(v3167)
  t532 = extract<15:8>(v3167)
  t533 = extract<63:56>(v3180)
  t534 = extract<55:48>(v3180)
  t535 = extract<47:40>(v3180)
  t536 = extract<39:32>(v3180)
  t537 = extract<31:24>(v3180)
  t538 = extract<23:16>(v3180)
  t539 = extract<15:8>(v3180)
  t540 = extract<63:56>(v3219)
  t541 = extract<55:48>(v3219)
  t542 = extract<47:40>(v3219)
  t543 = extract<39:32>(v3219)
  t544 = extract<31:24>(v3219)
  t545 = extract<23:16>(v3219)
  t546 = extract<15:8>(v3219)
  t547 = extract<63:56>(v3074)
  t548 = extract<55:48>(v3074)
  t549 = extract<47:40>(v3074)
  t550 = extract<39:32>(v3074)
  t551 = extract<31:24>(v3074)
  t552 = extract<23:16>(v3074)
  t553 = extract<15:8>(v3074)
  t554 = extract<31:0>(v3886)
  t555 = (v3914 - 0xebd29bea)
  t556 = (v3917 + 0xffffd25a)
  t557 = extract<63:56>(v3927)
  t558 = extract<55:48>(v3927)
  t559 = extract<47:40>(v3927)
  t560 = extract<39:32>(v3927)
  t561 = extract<31:24>(v3926)
  t562 = extract<23:16>(v3926)
  t563 = extract<15:8>(v3926)
  t564 = (v3965 - v3982)
  t565 = (v3965 - 0x1)
  t566 = (v4048 - (0xffffffff + zext<?>(v4042)))
  t567 = (v4070 - v3982)
  t568 = ((extract<31:0>(v4006) + extract<31:0>(v3948)) + zext<?>(v4079))
  t569 = (v4085 + 0xffffffff)
  t570 = (v4102 - v4051)
  t571 = (v4128 - v4070)
  t572 = (v4111 + zext<?>(v4137))
  t573 = (v4145 >> 0x15)
  t574 = (v4154 & 0x1)
  t575 = (v3869 - v3835)
  t576 = (extract<31:0>(v2837) + zext<?>(v4172))
  t577 = (v3835 - 0x1)
  t578 = ((v4178 + 0xffffffff) + zext<?>(v4189))
  t579 = (v4195 - extract<31:0>(v3948))
  t580 = (v3896 - v3869)
  t581 = (v4204 + zext<?>(v4215))
  t582 = (v4221 >> 0x15)
  t583 = (v4230 & 0x1)
  t584 = ((extract<7:0>(v4238) & (((v4538 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4238) & extract<7:0>(v4162)) ^ extract<7:0>(v4162))))) ^ (((v4538 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4238) & extract<7:0>(v4162)) ^ extract<7:0>(v4162)))))
  t585 = zext<?>(v4565)
  t586 = (v3926 * v4566)
  t587 = (0xebd29bea + v4571)
  t588 = (v4578 + 0x2da6)
  t589 = extract<15:8>(v4587)
  t590 = extract<15:0>(v4587)
  t591 = extract<31:0>((0x4 + v3886))
  t592 = (v4636 * v4566)
  t593 = (extract<31:0>(v3886) >> 0xc)
  t594 = (v4644 + 0xff1)
  t595 = (v4652 * v4566)
  t596 = extract<31:0>((0xffe + v4640))
  t597 = (v4639 + 0xffc)
  t598 = (v4669 & 0xfff)
  t599 = (v4666 & 0xfff)
  t600 = (extract<15:0>(v4680) - extract<15:0>(v4688))
  t601 = (extract<31:0>(v4745) + v4661)
  t602 = (v4747 << 0xc)
  t603 = (v4688 + v4756)
  t604 = (v4764 + 0xfffff000)
  t605 = extract<15:8>(v4773)
  t606 = extract<15:0>(v4773)
  t607 = extract<63:56>(v4840)
  t608 = extract<55:48>(v4840)
  t609 = extract<47:40>(v4840)
  t610 = extract<39:32>(v4840)
  t611 = extract<31:24>(v4840)
  t612 = extract<23:16>(v4840)
  t613 = extract<15:8>(v4840)
  t614 = extract<63:56>(v5211)
  t615 = extract<55:48>(v5211)
  t616 = extract<47:40>(v5211)
  t617 = extract<39:32>(v5211)
  t618 = extract<31:24>(v5211)
  t619 = extract<23:16>(v5211)
  t620 = extract<15:8>(v5211)
  t621 = (v6473 - v6480)
  t622 = ((v6488 == 1) ? 0x1 : 0x0)
  t623 = (v6547 - v6554)
  t624 = ((v6562 == 1) ? 0x1 : 0x0)
  t625 = (v6621 - v6628)
  t626 = ((v6636 == 1) ? 0x1 : 0x0)
  t627 = extract<31:0>(v6564)
  t628 = ((((v6562 == 1) ? 0x1 : 0x0) & ((v6488 == 1) ? 0x1 : 0x0)) & ((v6636 == 1) ? 0x1 : 0x0))
  t629 = zext<?>(v6745)
  t630 = (v6746 & 0x1)
  t631 = extract<63:56>(v6750)
  t632 = extract<55:48>(v6750)
  t633 = extract<47:40>(v6750)
  t634 = extract<39:32>(v6750)
  t635 = extract<31:24>(v6749)
  t636 = extract<23:16>(v6749)
  t637 = extract<15:8>(v6749)
  t638 = extract<31:0>(v7119)
  t639 = (v7121 >> 0x1f)
  t640 = extract<31:24>(v7124)
  t641 = extract<23:16>(v7124)
  t642 = extract<15:8>(v7124)
  t643 = extract<63:56>(v7242)
  t644 = extract<55:48>(v7242)
  t645 = extract<47:40>(v7242)
  t646 = extract<39:32>(v7242)
  t647 = extract<31:24>(v7242)
  t648 = extract<23:16>(v7242)
  t649 = extract<15:8>(v7242)
  t650 = extract<63:56>(v7334)
  t651 = extract<55:48>(v7334)
  t652 = extract<47:40>(v7334)
  t653 = extract<39:32>(v7334)
  t654 = extract<31:24>(v7334)
  t655 = extract<23:16>(v7334)
  t656 = extract<15:8>(v7334)
  t657 = extract<63:56>(v7917)
  t658 = extract<55:48>(v7917)
  t659 = extract<47:40>(v7917)
  t660 = extract<39:32>(v7917)
  t661 = extract<31:24>(v7917)
  t662 = extract<23:16>(v7917)
  t663 = extract<15:8>(v7917)
  t664 = extract<31:0>(v7952)
  t665 = (v7954 & 0x3fffffff)
  t666 = extract<31:0>((0x3ffffffe + v7952))
  t667 = (v7965 & 0x3fffffff)
  t668 = extract<31:0>(v7978)
  t669 = (v7985 & 0x3fffffff)
  t670 = (v7957 - v7968)
  t671 = (extract<31:0>(v7978) + 0x3fffffff)
  t672 = (v8013 + extract<31:0>(v8011))
  t673 = (0x3fffffff & v8022)
  t674 = (v7988 - v8031)
  t675 = ((((((~(v8005) & ~(v8009)) == 1) ? 0x1 : 0x0) | (((~(v8064) & ~(v8068)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8055)) - 0x1)
  t676 = zext<?>(v8103)
  t677 = extract<63:56>(v8219)
  t678 = extract<55:48>(v8219)
  t679 = extract<47:40>(v8219)
  t680 = extract<39:32>(v8219)
  t681 = extract<31:24>(v8219)
  t682 = extract<23:16>(v8219)
  t683 = extract<15:8>(v8219)
  t684 = extract<63:56>(v8433)
  t685 = extract<55:48>(v8433)
  t686 = extract<47:40>(v8433)
  t687 = extract<39:32>(v8433)
  t688 = extract<31:24>(v8433)
  t689 = extract<23:16>(v8433)
  t690 = extract<15:8>(v8433)
  t691 = extract<63:56>(v8348)
  t692 = extract<55:48>(v8348)
  t693 = extract<47:40>(v8348)
  t694 = extract<39:32>(v8348)
  t695 = extract<63:56>(v8523)
  t696 = extract<55:48>(v8523)
  t697 = extract<47:40>(v8523)
  t698 = extract<39:32>(v8523)
  t699 = extract<31:24>(v8523)
  t700 = extract<23:16>(v8523)
  t701 = extract<15:8>(v8523)
  t702 = ((extract<7:0>(v7124) ^ 0x1) | 0x1)
  t703 = zext<?>(v8587)
  t704 = extract<63:56>(v8612)
  t705 = extract<55:48>(v8612)
  t706 = extract<47:40>(v8612)
  t707 = extract<39:32>(v8612)
  t708 = extract<31:24>(v8612)
  t709 = extract<23:16>(v8612)
  t710 = extract<15:8>(v8612)
  t711 = (0x34dc11 | extract<31:0>(v8674))
  t712 = (v8667 - v8660)
  t713 = ((0x34dc11 + extract<31:0>(v8674)) + zext<?>(v8700))
  t714 = (v8667 - v8715)
  t715 = (v8706 - (v8690 + zext<?>(v8724)))
  t716 = extract<63:56>(v8806)
  t717 = extract<55:48>(v8806)
  t718 = extract<47:40>(v8806)
  t719 = extract<39:32>(v8806)
  t720 = extract<31:24>(v8806)
  t721 = extract<23:16>(v8806)
  t722 = extract<15:8>(v8806)
  t723 = extract<63:56>(v8836)
  t724 = extract<55:48>(v8836)
  t725 = extract<47:40>(v8836)
  t726 = extract<39:32>(v8836)
  t727 = extract<31:24>(v8836)
  t728 = extract<23:16>(v8836)
  t729 = extract<15:8>(v8836)
  t730 = extract<7:0>(v9068)
  t731 = zext<?>(v9070)
  t732 = extract<63:56>(v9085)
  t733 = extract<55:48>(v9085)
  t734 = extract<47:40>(v9085)
  t735 = extract<39:32>(v9085)
  t736 = extract<31:24>(v9085)
  t737 = extract<23:16>(v9085)
  t738 = extract<15:8>(v9085)
  t739 = extract<31:0>(v9169)
  t740 = ((((v6562 == 1) ? 0x1 : 0x0) & ((v6636 == 1) ? 0x1 : 0x0)) & ((v6488 == 1) ? 0x1 : 0x0))
  t741 = zext<?>(v9215)
  t742 = (v9216 & 0x1)
  t743 = extract<63:56>(v9312)
  t744 = extract<55:48>(v9312)
  t745 = extract<47:40>(v9312)
  t746 = extract<39:32>(v9312)
  t747 = extract<31:24>(v9312)
  t748 = extract<23:16>(v9312)
  t749 = extract<15:8>(v9312)
  t750 = extract<31:0>(v9350)
  t751 = (v9352 & 0x139b12f)
  t752 = (v9355 + v9355)
  t753 = extract<31:0>((v9350 + v9348))
  t754 = (v9372 & 0x3ffffff)
  t755 = -(v9363)
  t756 = (v9385 + extract<31:0>(v9350))
  t757 = (v9394 + 0x139b12f)
  t758 = (v9403 & 0x3ffffff)
  t759 = (extract<31:0>(v9433) & 0x257001c)
  t760 = (v9377 - 0x139b12f)
  t761 = (v9412 - v9377)
  t762 = (extract<31:0>(v9424) + extract<31:0>(v9463))
  t763 = extract<31:0>((v9483 + v9491))
  t764 = (v9493 & 0x3ffffff)
  t765 = (v9493 - v9440)
  t766 = (v9506 - extract<31:0>(v9480))
  t767 = (0x3ffffff & v9515)
  t768 = (extract<31:0>(v9555) & 0xd20)
  t769 = (v9498 - 0x12b800e)
  t770 = (v9482 & 0x3ffffff)
  t771 = (extract<31:0>(v9601) & extract<31:0>(v9463))
  t772 = (v9603 | extract<31:0>(v9585))
  t773 = (v9440 | extract<31:0>(v9480))
  t774 = -(v9619)
  t775 = (v9627 & 0x3ffffff)
  t776 = (extract<31:0>(v9650) & extract<31:0>(v9480))
  t777 = (v9524 - v9498)
  t778 = extract<63:56>(v9677)
  t779 = extract<55:48>(v9677)
  t780 = extract<47:40>(v9677)
  t781 = extract<39:32>(v9677)
  t782 = extract<31:24>(v9677)
  t783 = extract<23:16>(v9677)
  t784 = extract<15:8>(v9677)
  t785 = extract<63:56>(v9690)
  t786 = extract<55:48>(v9690)
  t787 = extract<47:40>(v9690)
  t788 = extract<39:32>(v9690)
  t789 = extract<31:24>(v9690)
  t790 = extract<23:16>(v9690)
  t791 = extract<15:8>(v9690)
  t792 = extract<63:56>(v9703)
  t793 = extract<55:48>(v9703)
  t794 = extract<47:40>(v9703)
  t795 = extract<39:32>(v9703)
  t796 = extract<31:24>(v9703)
  t797 = extract<23:16>(v9703)
  t798 = extract<15:8>(v9703)
  t799 = extract<63:56>(v9716)
  t800 = extract<55:48>(v9716)
  t801 = extract<47:40>(v9716)
  t802 = extract<39:32>(v9716)
  t803 = extract<31:24>(v9716)
  t804 = extract<23:16>(v9716)
  t805 = extract<15:8>(v9716)
  t806 = extract<63:56>(v9729)
  t807 = extract<55:48>(v9729)
  t808 = extract<47:40>(v9729)
  t809 = extract<39:32>(v9729)
  t810 = extract<31:24>(v9729)
  t811 = extract<23:16>(v9729)
  t812 = extract<15:8>(v9729)
  t813 = extract<63:56>(v9742)
  t814 = extract<55:48>(v9742)
  t815 = extract<47:40>(v9742)
  t816 = extract<39:32>(v9742)
  t817 = extract<31:24>(v9742)
  t818 = extract<23:16>(v9742)
  t819 = extract<15:8>(v9742)
  t820 = extract<63:56>(v9060)
  t821 = extract<55:48>(v9060)
  t822 = extract<47:40>(v9060)
  t823 = extract<39:32>(v9060)
  t824 = extract<31:24>(v9060)
  t825 = extract<23:16>(v9060)
  t826 = extract<15:8>(v9060)
  t827 = extract<63:56>(v9779)
  t828 = extract<55:48>(v9779)
  t829 = extract<47:40>(v9779)
  t830 = extract<39:32>(v9779)
  t831 = extract<31:24>(v9779)
  t832 = extract<23:16>(v9779)
  t833 = extract<15:8>(v9779)
  t834 = extract<63:56>(v9294)
  t835 = extract<55:48>(v9294)
  t836 = extract<47:40>(v9294)
  t837 = extract<39:32>(v9294)
  t838 = extract<31:24>(v9294)
  t839 = extract<23:16>(v9294)
  t840 = extract<15:8>(v9294)
  t841 = extract<63:56>(v9302)
  t842 = extract<55:48>(v9302)
  t843 = extract<47:40>(v9302)
  t844 = extract<39:32>(v9302)
  t845 = extract<31:24>(v9302)
  t846 = extract<23:16>(v9302)
  t847 = extract<15:8>(v9302)
  t848 = (extract<31:0>(v9803) | v9652)
  t849 = (v9816 | v9562)
  t850 = (v9611 + extract<31:0>(v9548))
  t851 = (v9832 - v9824)
  t852 = (v9841 + 0xe90)
  t853 = extract<63:56>(v9944)
  t854 = extract<55:48>(v9944)
  t855 = extract<47:40>(v9944)
  t856 = extract<39:32>(v9944)
  t857 = extract<31:24>(v9944)
  t858 = extract<23:16>(v9944)
  t859 = extract<15:8>(v9944)
  t860 = concat(v9806, v9807, v9808, v9809, v9810, v9811, v9812, v9813, v9793, v9794, v9795, v9796, v9797, v9798, v9799, v9800)
  t861 = extract<63:56>(v10340)
  t862 = extract<55:48>(v10340)
  t863 = extract<47:40>(v10340)
  t864 = extract<39:32>(v10340)
  t865 = extract<31:24>(v10340)
  t866 = extract<23:16>(v10340)
  t867 = extract<15:8>(v10340)
  t868 = extract<63:56>(v10348)
  t869 = extract<55:48>(v10348)
  t870 = extract<47:40>(v10348)
  t871 = extract<39:32>(v10348)
  t872 = extract<31:24>(v10348)
  t873 = extract<23:16>(v10348)
  t874 = extract<15:8>(v10348)
  t875 = extract<63:56>(v10380)
  t876 = extract<55:48>(v10380)
  t877 = extract<47:40>(v10380)
  t878 = extract<39:32>(v10380)
  t879 = extract<31:24>(v10380)
  t880 = extract<23:16>(v10380)
  t881 = extract<15:8>(v10380)
  t882 = extract<63:56>(v10378)
  t883 = extract<55:48>(v10378)
  t884 = extract<47:40>(v10378)
  t885 = extract<39:32>(v10378)
  t886 = extract<31:24>(v10378)
  t887 = extract<23:16>(v10378)
  t888 = extract<15:8>(v10378)
  t889 = extract<63:56>(v10465)
  t890 = extract<55:48>(v10465)
  t891 = extract<47:40>(v10465)
  t892 = extract<39:32>(v10465)
  t893 = extract<31:24>(v10465)
  t894 = extract<23:16>(v10465)
  t895 = extract<15:8>(v10465)
  t896 = extract<7:0>(v10561)
  t897 = (0x2 * extract<7:0>(v10561))
  t898 = (0x3 * extract<7:0>(v10561))
  t899 = (0x4 * extract<7:0>(v10561))
  t900 = (0x5 * extract<7:0>(v10561))
  t901 = (0x6 * extract<7:0>(v10561))
  t902 = (0x7 * extract<7:0>(v10561))
  t903 = (0x8 * extract<7:0>(v10561))
  t904 = (0x9 * extract<7:0>(v10561))
  t905 = (0xa * extract<7:0>(v10561))
  t906 = (0xb * extract<7:0>(v10561))
  t907 = (0xc * extract<7:0>(v10561))
  t908 = (0xd * extract<7:0>(v10561))
  t909 = (0xe * extract<7:0>(v10561))
  t910 = (0xf * extract<7:0>(v10561))
  t911 = (0x10 * extract<7:0>(v10561))
  t912 = (0x11 * extract<7:0>(v10561))
  t913 = (0x12 * extract<7:0>(v10561))
  t914 = (0x13 * extract<7:0>(v10561))
  t915 = (0x14 * extract<7:0>(v10561))
  t916 = (0x15 * extract<7:0>(v10561))
  t917 = (0x16 * extract<7:0>(v10561))
  t918 = (0x17 * extract<7:0>(v10561))
  t919 = (0x18 * extract<7:0>(v10561))
  t920 = (0x19 * extract<7:0>(v10561))
  t921 = (0x1a * extract<7:0>(v10561))
  t922 = (0x1b * extract<7:0>(v10561))
  t923 = (0x1c * extract<7:0>(v10561))
  t924 = (0x1d * extract<7:0>(v10561))
  t925 = (0x1e * extract<7:0>(v10561))
  t926 = (0x1f * extract<7:0>(v10561))
  t927 = (0x20 * extract<7:0>(v10561))
  t928 = (0x21 * extract<7:0>(v10561))
  t929 = (0x22 * extract<7:0>(v10561))
  t930 = (0x23 * extract<7:0>(v10561))
  t931 = (0x24 * extract<7:0>(v10561))
  t932 = (0x25 * extract<7:0>(v10561))
  t933 = (0x26 * extract<7:0>(v10561))
  t934 = (0x27 * extract<7:0>(v10561))
  t935 = (0x28 * extract<7:0>(v10561))
  t936 = (0x29 * extract<7:0>(v10561))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412d7a89: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ac51ca: mov rbp, rsp
    rbp = v2770;

    // 0x142ac51d4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142ac51dd: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142ac51f6: imul r11, rax
    r11 = t1;

    // 0x142ac51fe: lea rax, [r11 + 2]
    rax = t2;

    // 0x142ac5202: shr r11, 0x2a
    r11 = t3;

    // 0x142ac5210: and rax, rcx
    rax = t4;

    // 0x142ac5217: mov ecx, r11d
    rcx = t5;

    // 0x142ac521a: adc ecx, 0
    rcx = t6;

    // 0x142ac521d: shl rcx, 0x2a
    rcx = t7;

    // 0x142ac5221: or rcx, rax
    rcx = t8;

    // 0x142ac5224: mov rsi, rcx
    rsi = v2880;

    // 0x142ac522b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142ac5297: sub rax, rsi
    rax = t9;

    // 0x142ac529a: imul rax, rbx
    rax = v3012;

    // 0x142ac52a5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142ac52b0: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142ac52c5: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x142ac52ca: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142ac52d9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142ac52e8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142ac52f7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142ac5303: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142ac530f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142ac531e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142ac532d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142ac533c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142ac5369: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142ac5386: mov rdx, rcx
    rdx = v3232;

    // 0x142ac5389: mov r13, rcx
    r13 = v3232;

    // 0x142ac538c: xor rdx, rax
    rdx = v3234;

    // 0x142ac5393: mov rcx, rdx
    rcx = v3247;

    // 0x142ac539a: mov rsi, rdx
    rsi = v3247;

    // 0x142ac53a7: mov r9, rsi
    r9 = v3276;

    // 0x142ac53b4: mov rsi, r13
    rsi = v3238;

    // 0x142ac53b7: xor rsi, rdx
    rsi = v3285;

    // 0x142ac53be: mov rcx, rsi
    rcx = v3296;

    // 0x142ac53c5: mov rdi, rsi
    rdi = v3296;

    // 0x142ac5400: mov rsi, r13
    rsi = v3238;

    // 0x142ac5403: xor rsi, rax
    rsi = v3376;

    // 0x142ac540a: mov rcx, rsi
    rcx = v3387;

    // 0x142ac5411: mov rdi, rsi
    rdi = v3387;

    // 0x142ac5441: or rcx, rdx
    rcx = v3356;

    // 0x142ac5451: mov rsi, r13
    rsi = v3238;

    // 0x142ac5454: xor rsi, rdx
    rsi = v3490;

    // 0x142ac545b: mov rcx, rsi
    rcx = v3501;

    // 0x142ac5462: mov rdi, rsi
    rdi = v3501;

    // 0x142ac54a5: mov rdi, r13
    rdi = v3238;

    // 0x142ac54a8: xor rdi, rsi
    rdi = v3587;

    // 0x142ac54af: mov rcx, rdi
    rcx = v3609;

    // 0x142ac54b6: mov rdx, rdi
    rdx = v3609;

    // 0x142ac54db: mov rsi, r13
    rsi = v3238;

    // 0x142ac54de: xor rsi, rax
    rsi = v3667;

    // 0x142ac54e5: mov rcx, rsi
    rcx = v3678;

    // 0x142ac54ec: mov rdi, rsi
    rdi = v3678;

    // 0x142ac550d: imul r10, r8
    r10 = v3002;

    // 0x142ac5533: imul rdx, rbx
    rdx = v3761;

    // 0x142ac5542: mov rdi, r14
    rdi = v3803;

    // 0x142ac5549: mov r8, r15
    r8 = v3074;

    // 0x142ac554c: neg r8
    r8 = t10;

    // 0x142ac5559: and r8, rcx
    r8 = t11;

    // 0x142ac555c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2820;

    // 0x142ac5560: mov rbx, rsi
    rbx = v3842;

    // 0x142ac5563: sub rbx, r15
    rbx = t12;

    // 0x142ac5566: mov rdx, r15
    rdx = v3074;

    // 0x142ac556d: mov r14, rbx
    r14 = v3846;

    // 0x142ac5570: and r14, rcx
    r14 = t13;

    // 0x142ac5580: add rbx, r13
    rbx = t14;

    // 0x142ac5583: mov r15, rbx
    r15 = v3886;

    // 0x142ac5586: and r15, rcx
    r15 = t15;

    // 0x142ac5590: mov eax, ebx
    rax = t16;

    // 0x142ac5592: sub eax, edi
    rax = t17;

    // 0x142ac5594: add eax, 0xffffd25a
    rax = t18;

    // 0x142ac559d: mov r10, rdx
    r10 = v3854;

    // 0x142ac55a0: shr r10, 0x2a
    r10 = t19;

    // 0x142ac55a4: mov rax, rsi
    rax = v3842;

    // 0x142ac55a7: neg rax
    rax = t20;

    // 0x142ac55aa: and rax, rcx
    rax = t21;

    // 0x142ac55ad: sub rdx, rsi
    rdx = t22;

    // 0x142ac55b0: mov rdi, rdx
    rdi = v3972;

    // 0x142ac55b3: and rdi, rcx
    rdi = t23;

    // 0x142ac55b6: mov r12, rcx
    r12 = v3833;

    // 0x142ac55be: seta sil
    rsi = t24;

    // 0x142ac55d2: sub rdx, r13
    rdx = t25;

    // 0x142ac55dd: mov r9d, r11d
    r9 = t26;

    // 0x142ac55e0: sbb r9d, -1
    r9 = t27;

    // 0x142ac55e4: add r9d, r13d
    r9 = t27;

    // 0x142ac55e7: mov rax, rdx
    rax = v4025;

    // 0x142ac55ea: and rax, r12
    rax = t28;

    // 0x142ac55f0: adc esi, r10d
    rsi = t29;

    // 0x142ac55f7: adc esi, -1
    rsi = t30;

    // 0x142ac55fa: sub esi, r9d
    rsi = t31;

    // 0x142ac55fd: add rdx, 0xfffc
    rdx = t32;

    // 0x142ac5604: and rdx, r12
    rdx = t33;

    // 0x142ac560a: mov ecx, esi
    rcx = t31;

    // 0x142ac560c: adc ecx, 0
    rcx = t34;

    // 0x142ac560f: shr ecx, 0x15
    rcx = t35;

    // 0x142ac5612: and ecx, 1
    rcx = t36;

    // 0x142ac5618: adc r11d, 0
    r11 = t37;

    // 0x142ac5620: adc r11d, -1
    r11 = t38;

    // 0x142ac5624: sub r11d, r10d
    r11 = t39;

    // 0x142ac562a: adc r11d, r13d
    r11 = t40;

    // 0x142ac562d: shr r11d, 0x15
    r11 = t41;

    // 0x142ac5631: and r11d, 1
    r11 = t42;

    // 0x142ac5635: mov r13d, r11d
    r13 = t42;

    // 0x142ac5638: and r13b, cl
    r13 = t43;

    // 0x142ac563b: xor r13b, cl
    r13 = t44;

    // 0x142ac563e: shl rsi, 0x2a
    rsi = t45;

    // 0x142ac5642: or rsi, rax
    rsi = t46;

    // 0x142ac564f: mov rdi, rsi
    rdi = v4269;

    // 0x142ac5652: xor rdi, rax
    rdi = t47;

    // 0x142ac5655: imul rdi, rax
    rdi = t48;

    // 0x142ac5659: mov rcx, rdi
    rcx = v4287;

    // 0x142ac565c: shr rcx, 0x3c
    rcx = t49;

    // 0x142ac5660: mov rdx, rdi
    rdx = v4287;

    // 0x142ac5663: shr rdx, 0x20
    rdx = t50;

    // 0x142ac5667: shr rdx, cl
    rdx = t51;

    // 0x142ac5674: mov r9, rsi
    r9 = v4269;

    // 0x142ac5677: xor r9, r8
    r9 = t52;

    // 0x142ac567a: imul r9, r8
    r9 = t53;

    // 0x142ac567e: mov rcx, r9
    rcx = v4327;

    // 0x142ac5681: shr rcx, 0x3c
    rcx = t54;

    // 0x142ac5685: mov r10, r9
    r10 = v4327;

    // 0x142ac5688: shr r10, 0x20
    r10 = t55;

    // 0x142ac568c: shr r10, cl
    r10 = t56;

    // 0x142ac568f: xor rdx, rdi
    rdx = t57;

    // 0x142ac5692: imul rdx, rax
    rdx = t58;

    // 0x142ac5696: xor r10, r9
    r10 = t59;

    // 0x142ac5699: imul r10, r8
    r10 = t60;

    // 0x142ac569d: xor r10, rdx
    r10 = t61;

    // 0x142ac56aa: xor rax, r10
    rax = t62;

    // 0x142ac56b7: mov r8, rsi
    r8 = v4269;

    // 0x142ac56ba: xor r8, rdi
    r8 = t63;

    // 0x142ac56bd: imul r8, rdi
    r8 = t64;

    // 0x142ac56c1: mov rcx, r8
    rcx = v4405;

    // 0x142ac56c4: shr rcx, 0x3c
    rcx = t65;

    // 0x142ac56c8: mov r9, r8
    r9 = v4405;

    // 0x142ac56cb: shr r9, 0x20
    r9 = t66;

    // 0x142ac56cf: shr r9, cl
    r9 = t67;

    // 0x142ac56d2: xor r9, r8
    r9 = t68;

    // 0x142ac56d5: imul r9, rdi
    r9 = t69;

    // 0x142ac56d9: xor r9, rdx
    r9 = t70;

    // 0x142ac56e6: xor rdi, r9
    rdi = t71;

    // 0x142ac56e9: or rdi, rax
    rdi = t72;

    // 0x142ac56f6: xor rsi, rax
    rsi = t73;

    // 0x142ac56f9: imul rsi, rax
    rsi = t74;

    // 0x142ac56fd: mov rcx, rsi
    rcx = v4477;

    // 0x142ac5700: shr rcx, 0x3c
    rcx = t75;

    // 0x142ac5704: mov r8, rsi
    r8 = v4477;

    // 0x142ac5707: shr r8, 0x20
    r8 = t76;

    // 0x142ac570b: shr r8, cl
    r8 = t77;

    // 0x142ac570e: xor r8, rsi
    r8 = t78;

    // 0x142ac5711: imul r8, rax
    r8 = t79;

    // 0x142ac5715: xor r8, rdx
    r8 = t80;

    // 0x142ac5722: xor rax, r8
    rax = t81;

    // 0x142ac5725: or rax, rdi
    rax = t82;

    // 0x142ac5728: not r13b
    r13 = t83;

    // 0x142ac572b: setne al
    rax = t84;

    // 0x142ac572e: and al, r13b
    rax = t85;

    // 0x142ac5731: and r11b, al
    r11 = t86;

    // 0x142ac5734: xor r11b, al
    r11 = t87;

    // 0x142ac5737: movzx ecx, r11b
    rcx = t88;

    // 0x142ac573b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3927;

    // 0x142ac573f: imul edx, ecx
    rdx = t89;

    // 0x142ac5742: mov rax, qword ptr [rbp - 0x10]
    rax = v3803;

    // 0x142ac5746: add eax, edx
    rax = t90;

    // 0x142ac5748: add eax, 0x2da6
    rax = t91;

    // 0x142ac574d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3769;

    // 0x142ac5751: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3788;

    // 0x142ac5763: mov r11, qword ptr [rbp - 0x90]
    r11 = v2900;

    // 0x142ac576d: mov r14, qword ptr [rbp - 0x28]
    r14 = v2953;

    // 0x142ac5781: lea edx, [rbx + 4]
    rdx = t92;

    // 0x142ac5784: imul edx, ecx
    rdx = t93;

    // 0x142ac5787: shr ebx, 0xc
    rbx = t94;

    // 0x142ac578a: add ebx, 0xff1
    rbx = t95;

    // 0x142ac5790: imul ebx, ecx
    rbx = t96;

    // 0x142ac5793: lea ecx, [rdx + 0xffe]
    rcx = t97;

    // 0x142ac5799: add edx, 0xffc
    rdx = t98;

    // 0x142ac57a4: and edx, esi
    rdx = t99;

    // 0x142ac57a6: and ecx, esi
    rcx = t100;

    // 0x142ac57a8: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3638;

    // 0x142ac57af: imul rax, r8
    rax = v4628;

    // 0x142ac57b3: mov r15, qword ptr [rbp - 0x98]
    r15 = v3742;

    // 0x142ac57ba: mov rsi, r15
    rsi = v4702;

    // 0x142ac57ca: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2949;

    // 0x142ac57d1: imul rsi, r10
    rsi = v4706;

    // 0x142ac57da: seta dil
    rdi = t101;

    // 0x142ac57de: add edi, ebx
    rdi = t102;

    // 0x142ac57e0: shl edi, 0xc
    rdi = t103;

    // 0x142ac57e3: add ecx, edi
    rcx = t104;

    // 0x142ac57e5: add ecx, 0xfffff000
    rcx = t105;

    // 0x142ac580c: imul rcx, r8
    rcx = v4806;

    // 0x142ac5810: mov rax, r15
    rax = v4702;

    // 0x142ac5819: imul rax, r10
    rax = v4820;

    // 0x142ac581d: mov r12, qword ptr [rbp - 0x50]
    r12 = v3074;

    // 0x142ac5854: mov rax, rcx
    rax = v4883;

    // 0x142ac585a: imul rax, r8
    rax = v4904;

    // 0x142ac585e: mov rcx, r15
    rcx = v4702;

    // 0x142ac5867: imul rcx, r10
    rcx = v4918;

    // 0x142ac589a: imul rcx, r8
    rcx = v4981;

    // 0x142ac589e: mov rax, r15
    rax = v4702;

    // 0x142ac58a7: imul rax, r10
    rax = v4995;

    // 0x142ac58ab: mov rax, qword ptr [rax + rcx]
    rax = t106;

    // 0x142ac58cc: imul rdx, r8
    rdx = v5036;

    // 0x142ac58d0: mov rcx, r15
    rcx = v4702;

    // 0x142ac58d9: imul rcx, r10
    rcx = v5050;

    // 0x142ac58fe: imul rcx, r8
    rcx = v5100;

    // 0x142ac5902: mov rax, r15
    rax = v4702;

    // 0x142ac590b: imul rax, r10
    rax = v5114;

    // 0x142ac593e: imul rcx, r8
    rcx = v5177;

    // 0x142ac5942: mov rax, r15
    rax = v4702;

    // 0x142ac594b: imul rax, r10
    rax = v5191;

    // 0x142ac594f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3128;

    // 0x142ac5973: imul rax, r8
    rax = v5248;

    // 0x142ac5977: mov rdi, r8
    rdi = v4696;

    // 0x142ac597a: mov rcx, r15
    rcx = v4702;

    // 0x142ac5980: mov rdx, r9
    rdx = v4714;

    // 0x142ac5986: imul rcx, r10
    rcx = v5264;

    // 0x142ac59df: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3089;

    // 0x142ac59e6: mov rcx, rsi
    rcx = v5387;

    // 0x142ac59ec: mov r8, rdx
    r8 = v5272;

    // 0x142ac59ff: imul rdx, rdi
    rdx = v5411;

    // 0x142ac5a03: mov rax, r15
    rax = v4702;

    // 0x142ac5a0c: imul rax, r10
    rax = v5425;

    // 0x142ac5a5e: imul rax, rdi
    rax = v5493;

    // 0x142ac5a72: mov rcx, r9
    rcx = v5466;

    // 0x142ac5a75: imul rcx, rdi
    rcx = v5540;

    // 0x142ac5a79: mov r9, rdi
    r9 = v5260;

    // 0x142ac5a7c: mov rdi, r15
    rdi = v4702;

    // 0x142ac5a8c: imul rdi, r10
    rdi = v5550;

    // 0x142ac5a9a: imul rdx, r10
    rdx = v5532;

    // 0x142ac5a9e: mov rdi, r10
    rdi = v4724;

    // 0x142ac5ad0: mov r13, r8
    r13 = v5656;

    // 0x142ac5ad3: mov rcx, r15
    rcx = v4702;

    // 0x142ac5adc: mov r10, rcx
    r10 = v5670;

    // 0x142ac5af9: mov r14, r11
    r14 = v4607;

    // 0x142ac5b1c: mov r8, rcx
    r8 = v5728;

    // 0x142ac5b1f: imul rdx, rdi
    rdx = v5710;

    // 0x142ac5b23: mov r11, rdi
    r11 = v5604;

    // 0x142ac5b30: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3238;

    // 0x142ac5b34: xor rdi, rax
    rdi = v5744;

    // 0x142ac5b3b: mov rcx, rdi
    rcx = v5755;

    // 0x142ac5b42: mov rsi, rdi
    rsi = v5755;

    // 0x142ac5b6b: mov r8, rbx
    r8 = v5445;

    // 0x142ac5b75: mov rcx, r8
    rcx = v5832;

    // 0x142ac5b7c: mov rdx, r8
    rdx = v5832;

    // 0x142ac5ba4: mov rdi, rbx
    rdi = v5445;

    // 0x142ac5bae: mov rcx, rdi
    rcx = v5893;

    // 0x142ac5bb5: mov r8, rdi
    r8 = v5893;

    // 0x142ac5bd5: imul rax, r9
    rax = v5863;

    // 0x142ac5c02: mov rdi, rbx
    rdi = v5445;

    // 0x142ac5c0c: mov rcx, rdi
    rcx = v6007;

    // 0x142ac5c13: mov r8, rdi
    r8 = v6007;

    // 0x142ac5c40: mov r9, rcx
    r9 = v6081;

    // 0x142ac5c54: mov rdi, rbx
    rdi = v5445;

    // 0x142ac5c57: mov r15, rbx
    r15 = v5445;

    // 0x142ac5c65: mov rcx, rdi
    rcx = v6120;

    // 0x142ac5c6c: mov r8, rdi
    r8 = v6120;

    // 0x142ac5cb2: mov rdi, r15
    rdi = v6100;

    // 0x142ac5cbc: mov rcx, rdi
    rcx = v6225;

    // 0x142ac5cc3: mov r8, rdi
    r8 = v6225;

    // 0x142ac5cde: mov rcx, r8
    rcx = v6265;

    // 0x142ac5cff: add rdx, rax
    rdx = v5959;

    // 0x142ac5d0c: mov rax, r12
    rax = v4840;

    // 0x142ac5d0f: xor rax, rsi
    rax = t107;

    // 0x142ac5d12: imul rax, rsi
    rax = t108;

    // 0x142ac5d16: mov rcx, rax
    rcx = v6346;

    // 0x142ac5d19: shr rcx, 0x3c
    rcx = t109;

    // 0x142ac5d1d: mov rdi, rax
    rdi = v6346;

    // 0x142ac5d20: shr rdi, 0x20
    rdi = t110;

    // 0x142ac5d24: shr rdi, cl
    rdi = t111;

    // 0x142ac5d27: xor rdi, rax
    rdi = t112;

    // 0x142ac5d34: mov r9, r12
    r9 = v4840;

    // 0x142ac5d37: xor r9, r8
    r9 = t113;

    // 0x142ac5d3a: imul r9, r8
    r9 = t114;

    // 0x142ac5d3e: mov rcx, r9
    rcx = v6393;

    // 0x142ac5d41: shr rcx, 0x3c
    rcx = t115;

    // 0x142ac5d45: mov rax, r9
    rax = v6393;

    // 0x142ac5d48: shr rax, 0x20
    rax = t116;

    // 0x142ac5d4c: shr rax, cl
    rax = t117;

    // 0x142ac5d4f: imul rdi, rsi
    rdi = t118;

    // 0x142ac5d53: xor rax, r9
    rax = t119;

    // 0x142ac5d56: imul rax, r8
    rax = t120;

    // 0x142ac5d5d: mov r15, r14
    r15 = v5698;

    // 0x142ac5d74: imul rsi, rcx
    rsi = v6461;

    // 0x142ac5d78: xor rdi, rax
    rdi = t121;

    // 0x142ac5d88: sete bl
    rbx = t122;

    // 0x142ac5d98: mov r8, r12
    r8 = v4840;

    // 0x142ac5d9b: xor r8, rdi
    r8 = t123;

    // 0x142ac5d9e: imul r8, rdi
    r8 = t124;

    // 0x142ac5da2: mov rcx, r8
    rcx = v6507;

    // 0x142ac5da5: shr rcx, 0x3c
    rcx = t125;

    // 0x142ac5da9: mov r9, r8
    r9 = v6507;

    // 0x142ac5dac: shr r9, 0x20
    r9 = t126;

    // 0x142ac5db0: shr r9, cl
    r9 = t127;

    // 0x142ac5db3: xor r9, r8
    r9 = t128;

    // 0x142ac5db6: imul r9, rdi
    r9 = t129;

    // 0x142ac5dba: xor r9, rax
    r9 = t130;

    // 0x142ac5dca: sete r10b
    r10 = t131;

    // 0x142ac5ddc: mov r8, r12
    r8 = v4840;

    // 0x142ac5ddf: xor r8, rdi
    r8 = t132;

    // 0x142ac5de2: imul r8, rdi
    r8 = t133;

    // 0x142ac5de6: mov rcx, r8
    rcx = v6581;

    // 0x142ac5de9: shr rcx, 0x3c
    rcx = t134;

    // 0x142ac5ded: mov r9, r8
    r9 = v6581;

    // 0x142ac5df0: shr r9, 0x20
    r9 = t135;

    // 0x142ac5df4: shr r9, cl
    r9 = t136;

    // 0x142ac5df7: xor r9, r8
    r9 = t137;

    // 0x142ac5dfa: imul r9, rdi
    r9 = t138;

    // 0x142ac5dfe: xor r9, rax
    r9 = t139;

    // 0x142ac5e0e: sete r14b
    r14 = t140;

    // 0x142ac5e20: mov r8, r12
    r8 = v4840;

    // 0x142ac5e23: xor r8, rdi
    r8 = t141;

    // 0x142ac5e26: imul r8, rdi
    r8 = t142;

    // 0x142ac5e2a: mov rcx, r8
    rcx = v6655;

    // 0x142ac5e2d: shr rcx, 0x3c
    rcx = t143;

    // 0x142ac5e31: mov r9, r8
    r9 = v6655;

    // 0x142ac5e34: shr r9, 0x20
    r9 = t144;

    // 0x142ac5e38: shr r9, cl
    r9 = t145;

    // 0x142ac5e3b: xor r9, r8
    r9 = t146;

    // 0x142ac5e3e: imul r9, rdi
    r9 = t147;

    // 0x142ac5e42: xor r9, rax
    r9 = t148;

    // 0x142ac5e45: sub r9, rdx
    r9 = t149;

    // 0x142ac5e48: sub r9, rsi
    r9 = t150;

    // 0x142ac5e55: add r8, r9
    r8 = t151;

    // 0x142ac5e58: mov eax, r10d
    rax = t152;

    // 0x142ac5e5b: and al, bl
    rax = t153;

    // 0x142ac5e5d: and al, r14b
    rax = t154;

    // 0x142ac5e60: movzx eax, al
    rax = t155;

    // 0x142ac5e63: and eax, r11d
    rax = t156;

    // 0x142ac5e6a: imul r8, rax
    r8 = t157;

    // 0x142ac5e6e: mov rax, qword ptr [rbp - 0x100]
    rax = v3035;

    // 0x142ac5e79: lea rcx, [rsi + r8]
    rcx = t158;

    // 0x142ac5e7d: add rdi, rcx
    rdi = t159;

    // 0x142ac5e86: mov r13, r15
    r13 = v6439;

    // 0x142ac5e89: add rcx, rdx
    rcx = t160;

    // 0x142ac5e8c: neg rcx
    rcx = t161;

    // 0x142ac5e96: mov r10, rcx
    r10 = v6805;

    // 0x142ac5e9d: sub rcx, r10
    rcx = v6805;

    // 0x142ac5eaa: add rax, rcx
    rax = t162;

    // 0x142ac5eb7: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3076;

    // 0x142ac5ebe: mov rbx, r12
    rbx = v6852;

    // 0x142ac5ec1: xor rbx, r11
    rbx = t163;

    // 0x142ac5ec4: imul rbx, r11
    rbx = t164;

    // 0x142ac5ec8: mov rcx, rbx
    rcx = v6863;

    // 0x142ac5ecb: shr rcx, 0x3c
    rcx = t165;

    // 0x142ac5ecf: mov r9, rbx
    r9 = v6863;

    // 0x142ac5ed2: shr r9, 0x20
    r9 = t166;

    // 0x142ac5ed6: shr r9, cl
    r9 = t167;

    // 0x142ac5ed9: xor r9, rbx
    r9 = t168;

    // 0x142ac5ee6: mov r15, r12
    r15 = v6852;

    // 0x142ac5ee9: xor r15, r14
    r15 = t169;

    // 0x142ac5eec: imul r15, r14
    r15 = t170;

    // 0x142ac5ef0: mov rcx, r15
    rcx = v6910;

    // 0x142ac5ef3: shr rcx, 0x3c
    rcx = t171;

    // 0x142ac5ef7: mov rbx, r15
    rbx = v6910;

    // 0x142ac5efa: shr rbx, 0x20
    rbx = t172;

    // 0x142ac5efe: shr rbx, cl
    rbx = t173;

    // 0x142ac5f01: imul r9, r11
    r9 = t174;

    // 0x142ac5f05: xor rbx, r15
    rbx = t175;

    // 0x142ac5f08: imul rbx, r14
    rbx = t176;

    // 0x142ac5f0c: xor r9, rbx
    r9 = t177;

    // 0x142ac5f19: mov r14, r12
    r14 = v6852;

    // 0x142ac5f1c: xor r14, r11
    r14 = t178;

    // 0x142ac5f1f: imul r14, r11
    r14 = t179;

    // 0x142ac5f23: mov rcx, r14
    rcx = v6972;

    // 0x142ac5f26: shr rcx, 0x3c
    rcx = t180;

    // 0x142ac5f2a: mov r15, r14
    r15 = v6972;

    // 0x142ac5f2d: shr r15, 0x20
    r15 = t181;

    // 0x142ac5f31: shr r15, cl
    r15 = t182;

    // 0x142ac5f3e: xor rcx, r9
    rcx = t183;

    // 0x142ac5f41: xor r15, r14
    r15 = t184;

    // 0x142ac5f44: imul r15, r11
    r15 = t185;

    // 0x142ac5f48: xor r15, rbx
    r15 = t186;

    // 0x142ac5f55: xor r9, r15
    r9 = t187;

    // 0x142ac5f58: or r9, rcx
    r9 = t188;

    // 0x142ac5f65: mov r14, r12
    r14 = v6852;

    // 0x142ac5f68: xor r14, r11
    r14 = t189;

    // 0x142ac5f6b: imul r14, r11
    r14 = t190;

    // 0x142ac5f6f: mov rcx, r14
    rcx = v7055;

    // 0x142ac5f72: shr rcx, 0x3c
    rcx = t191;

    // 0x142ac5f76: mov r15, r14
    r15 = v7055;

    // 0x142ac5f79: shr r15, 0x20
    r15 = t192;

    // 0x142ac5f7d: shr r15, cl
    r15 = t193;

    // 0x142ac5f80: xor r15, r14
    r15 = t194;

    // 0x142ac5f83: imul r15, r11
    r15 = t195;

    // 0x142ac5f87: xor r15, rbx
    r15 = t196;

    // 0x142ac5f94: xor rcx, r15
    rcx = t197;

    // 0x142ac5f97: add rdi, r10
    rdi = v6778;

    // 0x142ac5f9a: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3141;

    // 0x142ac5fa1: mov r15d, r11d
    r15 = t198;

    // 0x142ac5fa4: shr r15d, 0x1f
    r15 = t199;

    // 0x142ac5fac: mov r14, qword ptr [rbp - 0x60]
    r14 = v5658;

    // 0x142ac5fc2: add rdi, rax
    rdi = v7111;

    // 0x142ac5fc8: or rcx, r9
    rcx = t200;

    // 0x142ac5fcb: sete r15b
    r15 = t201;

    // 0x142ac5fd9: mov r11, r12
    r11 = v6852;

    // 0x142ac5fdc: xor r11, r9
    r11 = t202;

    // 0x142ac5fdf: imul r11, r9
    r11 = t203;

    // 0x142ac5fe3: mov rcx, r11
    rcx = v7202;

    // 0x142ac5fe6: shr rcx, 0x3c
    rcx = t204;

    // 0x142ac5fea: mov r12, r11
    r12 = v7202;

    // 0x142ac5fed: shr r12, 0x20
    r12 = t205;

    // 0x142ac5ff1: shr r12, cl
    r12 = t206;

    // 0x142ac5ff4: xor r12, r11
    r12 = t207;

    // 0x142ac5ff7: imul r12, r9
    r12 = t208;

    // 0x142ac5ffb: xor r12, rbx
    r12 = t209;

    // 0x142ac6005: mov rcx, r12
    rcx = v7242;

    // 0x142ac6008: sub rcx, rdx
    rcx = t210;

    // 0x142ac600b: sub rcx, rsi
    rcx = t211;

    // 0x142ac600e: sub rcx, r8
    rcx = t212;

    // 0x142ac6011: sub rcx, r10
    rcx = v7278;

    // 0x142ac6014: sub rcx, rax
    rcx = v7286;

    // 0x142ac6021: add rax, rcx
    rax = t213;

    // 0x142ac6032: add rax, rdi
    rax = v7167;

    // 0x142ac6046: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2880;

    // 0x142ac604a: imul r10, rdi
    r10 = t214;

    // 0x142ac6058: imul rdi, rax
    rdi = t215;

    // 0x142ac6065: mov rax, qword ptr [rbp - 0x10]
    rax = v5445;

    // 0x142ac606c: add rax, r10
    rax = t216;

    // 0x142ac606f: imul rax, qword ptr [rbp - 0xa0]
    rax = v7393;

    // 0x142ac6077: add rdi, rax
    rdi = t217;

    // 0x142ac607a: sub r10, rax
    r10 = t218;

    // 0x142ac607d: mov r12, qword ptr [rbp - 0x40]
    r12 = v3115;

    // 0x142ac6081: mov rsi, r12
    rsi = v7421;

    // 0x142ac6092: mov rax, rsi
    rax = v7425;

    // 0x142ac6098: mov rcx, rax
    rcx = v7436;

    // 0x142ac60ad: mov rdx, r12
    rdx = v7421;

    // 0x142ac60c9: mov r8, qword ptr [rbp - 0x18]
    r8 = v2820;

    // 0x142ac60cd: add r8, r10
    r8 = t219;

    // 0x142ac60d5: add rdi, r8
    rdi = v7405;

    // 0x142ac60d8: add rax, rcx
    rax = v7441;

    // 0x142ac6109: mov rsi, rax
    rsi = v7520;

    // 0x142ac611c: mov r11, rax
    r11 = v7520;

    // 0x142ac614f: mov r9, rax
    r9 = v7520;

    // 0x142ac61a4: add rcx, r10
    rcx = t220;

    // 0x142ac61a7: sub rcx, r8
    rcx = v7871;

    // 0x142ac61aa: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7879;

    // 0x142ac61af: add rdi, rcx
    rdi = t221;

    // 0x142ac61b2: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x142ac61b6: add rax, r10
    rax = t222;

    // 0x142ac61b9: sub rax, r8
    rax = v7901;

    // 0x142ac61bc: sub rax, rcx
    rax = t223;

    // 0x142ac61c3: mov r12, qword ptr [rbp - 0x20]
    r12 = v6750;

    // 0x142ac61c7: imul rax, r12
    rax = t224;

    // 0x142ac61cb: add rdi, rax
    rdi = t225;

    // 0x142ac61d3: mov r13, qword ptr [rbp - 0x50]
    r13 = v3074;

    // 0x142ac61d7: mov r9d, r13d
    r9 = t226;

    // 0x142ac61da: and r9d, ebx
    r9 = t227;

    // 0x142ac61dd: lea edx, [r13 + 0x3ffffffe]
    rdx = t228;

    // 0x142ac61e4: and edx, ebx
    rdx = t229;

    // 0x142ac61e6: mov r11, r13
    r11 = v7952;

    // 0x142ac61e9: shr r11, 0x1e
    r11 = t230;

    // 0x142ac61ed: mov r14d, r11d
    r14 = t231;

    // 0x142ac61f0: and r14d, ebx
    r14 = t232;

    // 0x142ac61f8: seta sil
    rsi = t233;

    // 0x142ac61fc: add r11d, ebx
    r11 = t234;

    // 0x142ac61ff: add r11d, esi
    r11 = t235;

    // 0x142ac6202: and ebx, r11d
    rbx = t236;

    // 0x142ac6205: shl r11, 0x1e
    r11 = t237;

    // 0x142ac6209: or rdx, r11
    rdx = t238;

    // 0x142ac620c: mov r9, r13
    r9 = v7952;

    // 0x142ac620f: shr r9, 0x3c
    r9 = t239;

    // 0x142ac6216: seta bl
    rbx = t240;

    // 0x142ac6219: or sil, bl
    rsi = t241;

    // 0x142ac621c: add sil, r9b
    rsi = t242;

    // 0x142ac6229: and r9, rdx
    r9 = t243;

    // 0x142ac622c: dec sil
    rsi = t244;

    // 0x142ac622f: movzx edx, sil
    rdx = t245;

    // 0x142ac6233: shl rdx, 0x3c
    rdx = t246;

    // 0x142ac6237: or r9, rdx
    r9 = t247;

    // 0x142ac6244: imul r9, rdx
    r9 = t248;

    // 0x142ac6248: add r9, r10
    r9 = t249;

    // 0x142ac624b: sub r9, r8
    r9 = v8127;

    // 0x142ac624e: sub r9, rcx
    r9 = t250;

    // 0x142ac6251: sub r9, rax
    r9 = t251;

    // 0x142ac6254: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7917;

    // 0x142ac6258: sub rcx, rax
    rcx = t252;

    // 0x142ac625b: mov r11, qword ptr [rbp - 0x28]
    r11 = v6813;

    // 0x142ac6263: add rdi, r9
    rdi = v7942;

    // 0x142ac6266: sub rcx, r9
    rcx = v8161;

    // 0x142ac6269: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7312;

    // 0x142ac6270: mov rax, r8
    rax = v8191;

    // 0x142ac6273: mov r9, qword ptr [rbp - 0x58]
    r9 = v7150;

    // 0x142ac6277: or rax, r9
    rax = v8195;

    // 0x142ac6282: add rcx, rdi
    rcx = v8175;

    // 0x142ac6293: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2900;

    // 0x142ac62a7: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2805;

    // 0x142ac62b4: mov rax, qword ptr [rbp - 0x80]
    rax = v3061;

    // 0x142ac62cd: mov r14, rsi
    r14 = v8240;

    // 0x142ac62da: or r10, qword ptr [rbp - 0x88]
    r10 = v2919;

    // 0x142ac62e1: mov rdi, r9
    rdi = v8195;

    // 0x142ac62e4: mov rax, r11
    rax = v8169;

    // 0x142ac62e7: or r9, r11
    r9 = v8169;

    // 0x142ac62ea: mov rsi, r12
    rsi = v7936;

    // 0x142ac62ed: or rsi, r8
    rsi = v8330;

    // 0x142ac62f0: mov r11, r8
    r11 = v8191;

    // 0x142ac62f3: or r9, rsi
    r9 = v8332;

    // 0x142ac62f6: mov rbx, r9
    rbx = v8341;

    // 0x142ac62f9: or r10, rax
    r10 = v8321;

    // 0x142ac62fc: or r10, rdi
    r10 = v8319;

    // 0x142ac62ff: or r10, rsi
    r10 = v8332;

    // 0x142ac6302: imul r10, rcx
    r10 = t253;

    // 0x142ac6306: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3048;

    // 0x142ac630d: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3167;

    // 0x142ac6314: sub r8, rdi
    r8 = t254;

    // 0x142ac6317: mov r15, qword ptr [rbp - 0x190]
    r15 = v3572;

    // 0x142ac631e: mov rcx, r15
    rcx = v8387;

    // 0x142ac6321: mov r9, qword ptr [rbp - 0x198]
    r9 = v3363;

    // 0x142ac6328: or rcx, r9
    rcx = v8391;

    // 0x142ac632b: or rcx, qword ptr [rbp - 0x70]
    rcx = v3461;

    // 0x142ac632f: mov rsi, rcx
    rsi = v8400;

    // 0x142ac6332: mov rax, qword ptr [rbp - 0x38]
    rax = v6305;

    // 0x142ac6336: or rsi, rax
    rsi = v8409;

    // 0x142ac6341: add r10, rdx
    r10 = t255;

    // 0x142ac634b: sub rdx, rdi
    rdx = t256;

    // 0x142ac634e: add rdi, rsi
    rdi = v8377;

    // 0x142ac6351: sub rdx, rsi
    rdx = v8452;

    // 0x142ac6354: sub r8, rsi
    r8 = v8379;

    // 0x142ac6357: mov r12, qword ptr [rbp - 0x30]
    r12 = v6441;

    // 0x142ac635b: imul rdx, r12
    rdx = v8468;

    // 0x142ac635f: add rdi, rdx
    rdi = t257;

    // 0x142ac6362: sub r8, rdx
    r8 = t258;

    // 0x142ac6365: imul r8, rbx
    r8 = t259;

    // 0x142ac6369: mov r10, rbx
    r10 = v8348;

    // 0x142ac6370: add r8, rdi
    r8 = t260;

    // 0x142ac6387: sub r13, rdx
    r13 = t261;

    // 0x142ac6394: add rsi, r13
    rsi = t262;

    // 0x142ac6397: mov edi, dword ptr [rbp - 0x68]
    rdi = t199;

    // 0x142ac639a: mov ebx, edi
    rbx = t199;

    // 0x142ac639c: xor bl, 1
    rbx = t263;

    // 0x142ac639f: or bl, byte ptr [rbp - 4]
    rbx = t264;

    // 0x142ac63a2: movzx edi, bl
    rdi = t265;

    // 0x142ac63a5: or rdi, r11
    rdi = v8589;

    // 0x142ac63a8: imul rdi, rsi
    rdi = t266;

    // 0x142ac63b9: add rsi, rdi
    rsi = t267;

    // 0x142ac63c0: mov r13, qword ptr [rbp - 0x10]
    r13 = v5445;

    // 0x142ac63c4: mov rdx, r13
    rdx = v8631;

    // 0x142ac63c7: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3180;

    // 0x142ac63ce: or rdx, r14
    rdx = t268;

    // 0x142ac63d1: lea rsi, [r14 + r13]
    rsi = t269;

    // 0x142ac63d5: mov rdi, rsi
    rdi = v8644;

    // 0x142ac63d8: sub rsi, rdx
    rsi = t270;

    // 0x142ac63db: mov rdx, r14
    rdx = v8635;

    // 0x142ac63e8: and rdx, r8
    rdx = t271;

    // 0x142ac63eb: and rdi, r8
    rdi = t272;

    // 0x142ac63ee: shr r14, 0x2a
    r14 = t273;

    // 0x142ac63f9: or ebx, r14d
    rbx = t274;

    // 0x142ac63ff: adc r13d, r14d
    r13 = t275;

    // 0x142ac6402: and rsi, r8
    rsi = t276;

    // 0x142ac6408: sbb r13d, ebx
    r13 = t277;

    // 0x142ac640b: shl r13, 0x2a
    r13 = t278;

    // 0x142ac640f: or r13, rsi
    r13 = t279;

    // 0x142ac6412: or r15, qword ptr [rbp - 0x70]
    r15 = v3461;

    // 0x142ac6416: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3102;

    // 0x142ac641d: sub rsi, r13
    rsi = t280;

    // 0x142ac6420: mov rdx, r10
    rdx = v8510;

    // 0x142ac6423: or rdx, r12
    rdx = t281;

    // 0x142ac6426: or rdx, r9
    rdx = v8772;

    // 0x142ac6429: mov rbx, r9
    rbx = v8391;

    // 0x142ac642c: or rdx, r15
    rdx = v8779;

    // 0x142ac642f: or rdx, rax
    rdx = v8788;

    // 0x142ac6432: imul rsi, rdx
    rsi = t282;

    // 0x142ac6436: add rsi, r13
    rsi = t283;

    // 0x142ac6440: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6185;

    // 0x142ac644e: mov rax, qword ptr [rbp - 0x20]
    rax = v6750;

    // 0x142ac6452: or rax, r12
    rax = t284;

    // 0x142ac6460: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5558;

    // 0x142ac6467: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5577;

    // 0x142ac6484: or rcx, rax
    rcx = v8836;

    // 0x142ac6487: mov r10, qword ptr [rbp - 0x40]
    r10 = v3115;

    // 0x142ac6499: mov rsi, rcx
    rsi = v8905;

    // 0x142ac64a0: add rsi, qword ptr [rbp - 0x160]
    rsi = v5233;

    // 0x142ac64b1: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2805;

    // 0x142ac64c4: add r9, r8
    r9 = v8929;

    // 0x142ac64e2: mov rax, r10
    rax = v8903;

    // 0x142ac64e9: add r8, rcx
    r8 = v8955;

    // 0x142ac64ec: add rax, rcx
    rax = v8949;

    // 0x142ac64f4: add rsi, r8
    rsi = v8985;

    // 0x142ac64f7: sub rax, r8
    rax = v8977;

    // 0x142ac64ff: add rax, rsi
    rax = v8989;

    // 0x142ac6506: mov rax, qword ptr [rbp - 0xf8]
    rax = v3141;

    // 0x142ac650d: sub rax, r14
    rax = t285;

    // 0x142ac6510: sub rax, qword ptr [rbp - 0x180]
    rax = t286;

    // 0x142ac6521: add r14, rax
    r14 = t287;

    // 0x142ac6524: imul r14, rdx
    r14 = t288;

    // 0x142ac6528: add r14, qword ptr [rbp - 0x188]
    r14 = t289;

    // 0x142ac652f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3154;

    // 0x142ac6536: movzx eax, cl
    rax = t290;

    // 0x142ac6539: and rcx, 0xffffffffffffff00
    rcx = t291;

    // 0x142ac6540: imul rcx, rdx
    rcx = t292;

    // 0x142ac6544: or rcx, rax
    rcx = t293;

    // 0x142ac654e: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3206;

    // 0x142ac6566: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3193;

    // 0x142ac6580: mov rax, qword ptr [rbp - 0x150]
    rax = v5606;

    // 0x142ac6587: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5784;

    // 0x142ac658e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5933;

    // 0x142ac6599: mov eax, dword ptr [rbp - 0x68]
    rax = t199;

    // 0x142ac659c: or al, byte ptr [rbp - 0x90]
    rax = t294;

    // 0x142ac65a2: and al, byte ptr [rbp - 0x60]
    rax = t295;

    // 0x142ac65a5: mov r8d, eax
    r8 = t296;

    // 0x142ac65b4: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6081;

    // 0x142ac65bd: mov al, byte ptr [rbp - 2]
    rax = t131;

    // 0x142ac65c0: and al, byte ptr [rbp - 1]
    rax = t297;

    // 0x142ac65c3: and al, byte ptr [rbp - 3]
    rax = t298;

    // 0x142ac65c6: movzx ecx, al
    rcx = t299;

    // 0x142ac65c9: and ecx, dword ptr [rbp - 0xe0]
    rcx = t300;

    // 0x142ac65d3: or rax, r12
    rax = v8484;

    // 0x142ac65d6: or rcx, rax
    rcx = t301;

    // 0x142ac65d9: or rcx, r11
    rcx = v9236;

    // 0x142ac65dc: or rcx, rbx
    rcx = v9243;

    // 0x142ac65df: or rcx, r15
    rcx = v9250;

    // 0x142ac65e2: or rcx, rdi
    rcx = v9257;

    // 0x142ac65e5: mov rax, rcx
    rax = v9264;

    // 0x142ac65e8: mul rdx
    rax = t302;
    rdx = t303;

    // 0x142ac65eb: mov r15, rax
    r15 = v9273;

    // 0x142ac65ee: mov r11, rdx
    r11 = v9274;

    // 0x142ac65f5: add r11, rsi
    r11 = v9280;

    // 0x142ac65f8: add r15, qword ptr [rbp - 0x170]
    r15 = t304;

    // 0x142ac65ff: adc r11, qword ptr [rbp - 0x178]
    r11 = t305;

    // 0x142ac6606: mov rax, qword ptr [rbp - 0xc8]
    rax = v3219;

    // 0x142ac660d: sub rax, r13
    rax = t306;

    // 0x142ac6617: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8411;

    // 0x142ac6628: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3076;

    // 0x142ac662f: mov ecx, r9d
    rcx = t307;

    // 0x142ac6632: and ecx, eax
    rcx = t308;

    // 0x142ac6634: add ecx, ecx
    rcx = t309;

    // 0x142ac6636: lea esi, [r9 + rax]
    rsi = t310;

    // 0x142ac663f: and esi, edx
    rsi = t311;

    // 0x142ac6641: neg ecx
    rcx = t312;

    // 0x142ac6643: add ecx, r9d
    rcx = t313;

    // 0x142ac6646: add ecx, 0x139b12f
    rcx = t314;

    // 0x142ac664c: and ecx, edx
    rcx = t315;

    // 0x142ac6654: mov rdi, r9
    rdi = v9350;

    // 0x142ac6657: shr rdi, 0x1a
    rdi = t316;

    // 0x142ac665b: mov r12, r9
    r12 = v9350;

    // 0x142ac665e: shr r12, 0x19
    r12 = t317;

    // 0x142ac6662: and r12d, 0x257001c
    r12 = t318;

    // 0x142ac666d: setb bl
    rbx = t319;

    // 0x142ac6675: seta r13b
    r13 = t320;

    // 0x142ac6679: add edi, ebx
    rdi = t321;

    // 0x142ac6680: lea r8d, [rdi + rax]
    r8 = t322;

    // 0x142ac6684: mov esi, r8d
    rsi = t322;

    // 0x142ac6687: and esi, r10d
    rsi = t323;

    // 0x142ac668a: sub r8d, r12d
    r8 = t324;

    // 0x142ac668d: sub r8d, r13d
    r8 = t325;

    // 0x142ac6690: and r10d, r8d
    r10 = t326;

    // 0x142ac6693: shl r8, 0x1a
    r8 = t327;

    // 0x142ac6697: or rcx, r8
    rcx = t328;

    // 0x142ac669a: mov r8, r9
    r8 = v9350;

    // 0x142ac669d: shr r8, 0x34
    r8 = t329;

    // 0x142ac66a1: shr r9, 0x33
    r9 = t330;

    // 0x142ac66a5: and r9d, 0xd20
    r9 = t331;

    // 0x142ac66b0: setb dl
    rdx = t332;

    // 0x142ac66bb: sete al
    rax = t333;

    // 0x142ac66be: and eax, ebx
    rax = t334;

    // 0x142ac66c0: or eax, edx
    rax = t335;

    // 0x142ac66c2: or r12d, r13d
    r12 = t336;

    // 0x142ac66c5: neg r12d
    r12 = t337;

    // 0x142ac66d1: sete dl
    rdx = t338;

    // 0x142ac66d4: and edx, r13d
    rdx = t339;

    // 0x142ac66dc: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v2673;

    // 0x142ac66e3: mov rbx, qword ptr [rbp - 0x108]
    rbx = v7334;

    // 0x142ac66ee: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8219;

    // 0x142ac66f7: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8523;

    // 0x142ac6703: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8433;

    // 0x142ac670f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8612;

    // 0x142ac6718: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8806;

    // 0x142ac6727: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9009;

    // 0x142ac673b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9085;

    // 0x142ac6752: seta dil
    rdi = t340;

    // 0x142ac675e: or edi, edx
    rdi = t341;

    // 0x142ac6760: or edi, r9d
    rdi = t342;

    // 0x142ac6763: add eax, r8d
    rax = t343;

    // 0x142ac6766: sub eax, edi
    rax = t344;

    // 0x142ac6772: and rcx, rdx
    rcx = t345;

    // 0x142ac6775: add eax, 0xe90
    rax = t346;

    // 0x142ac677a: shl rax, 0x34
    rax = t347;

    // 0x142ac677e: or rcx, rax
    rcx = t348;

    // 0x142ac6781: mov rax, qword ptr [rbp - 0x10]
    rax = v8865;

    // 0x142ac6785: sub rcx, rax
    rcx = t349;

    // 0x142ac6788: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9333;

    // 0x142ac678c: sub rcx, rsi
    rcx = v9884;

    // 0x142ac678f: imul rcx, qword ptr [rbp - 0x30]
    rcx = v9894;

    // 0x142ac6794: add rax, rsi
    rax = v9882;

    // 0x142ac6797: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9312;

    // 0x142ac679e: sub rdx, rsi
    rdx = v9914;

    // 0x142ac67a1: add rax, rcx
    rax = t350;

    // 0x142ac67a4: sub rdx, rcx
    rdx = t351;

    // 0x142ac67a7: imul rdx, qword ptr [rbp - 0x80]
    rdx = t352;

    // 0x142ac67ac: add rdx, rax
    rdx = t353;

    // 0x142ac67c1: mov r8, qword ptr [rbp - 0x158]
    r8 = v6265;

    // 0x142ac67cb: mov r11, qword ptr [rbp - 0x28]
    r11 = v6813;

    // 0x142ac67d8: imul rcx, rax
    rcx = v9967;

    // 0x142ac67e0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3035;

    // 0x142ac67f7: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7242;

    // 0x142ac67fe: sub rdx, rax
    rdx = t354;

    // 0x142ac6801: mov r9, qword ptr [rbp - 0x58]
    r9 = v7150;

    // 0x142ac6809: sub rdx, rsi
    rdx = v10016;

    // 0x142ac6816: add rax, rdx
    rax = t355;

    // 0x142ac681f: add r8, rsi
    r8 = v10056;

    // 0x142ac682f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7312;

    // 0x142ac683a: add rcx, rax
    rcx = v10074;

    // 0x142ac6864: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3638;

    // 0x142ac686b: imul rax, rcx
    rax = v10128;

    // 0x142ac6879: imul rdx, rcx
    rdx = v10136;

    // 0x142ac688f: sub rdx, rcx
    rdx = v10138;

    // 0x142ac689f: imul rsi, qword ptr [rbp - 0x20]
    rsi = t356;

    // 0x142ac68a4: sub rdx, rsi
    rdx = t357;

    // 0x142ac68a7: mov rdi, rdx
    rdi = v10178;

    // 0x142ac68ae: sub rdx, rdi
    rdx = v10178;

    // 0x142ac68bb: add r8, rdx
    r8 = t358;

    // 0x142ac68c2: sub rdx, r8
    rdx = v10192;

    // 0x142ac68cf: add r9, rdx
    r9 = t359;

    // 0x142ac68dd: add rax, rcx
    rax = v10236;

    // 0x142ac68e0: add rax, rsi
    rax = t360;

    // 0x142ac68e3: add rax, rdi
    rax = v10252;

    // 0x142ac68e6: add rax, r8
    rax = v10260;

    // 0x142ac68e9: add rax, r9
    rax = v10268;

    // 0x142ac68f6: add rcx, rax
    rcx = t361;

    // 0x142ac68f9: add rcx, rbx
    rcx = t362;

    // 0x142ac6903: pop rbp
    rbp = v2057;

    // 0x1403a7963: mov rsp, r12
    rsp = v9675;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9690;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9703;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9716;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9729;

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
    r9 = v9742;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9755;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9060;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9779;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t363;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9944;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fa95: mov rsi, r8
    rsi = v10334;

    // 0x14008fa98: mov rax, rcx
    rax = v10328;

    // 0x14008fa9b: movabs r8, 0x34bbb8017659093c
    r8 = 0x34bbb8017659093c;

    // 0x14008faa5: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008faaf: mov r10, rdx
    r10 = v10385;

    // 0x14008fab2: imul r10, r9
    r10 = t364;

    // 0x14008fab6: mov rbx, r10
    rbx = v10473;

    // 0x14008fab9: shr rbx, 0x20
    rbx = t365;

    // 0x14008fabd: mov rcx, r10
    rcx = v10473;

    // 0x14008fac0: shr rcx, 0x3c
    rcx = t366;

    // 0x14008fac4: shr rbx, cl
    rbx = t367;

    // 0x14008fac7: xor rbx, r10
    rbx = t368;

    // 0x14008faca: imul rbx, r9
    rbx = t369;

    // 0x14008face: xor rbx, rdx
    rbx = t370;

    // 0x14008fad4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fae7: imul rax, rbx
    rax = t371;

    // 0x14008faf5: xor rdi, rdx
    rdi = t372;

    // 0x14008faf8: xor rdi, rax
    rdi = t373;

    // 0x14008fafb: imul rbx, r8
    rbx = t374;

    // 0x14008fb06: sub rax, rbx
    rax = t375;

    // 0x14008fb09: mov rcx, rdi
    rcx = v10548;

    // 0x14008fb0c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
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
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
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
    *(uint8_t*)0x7fff001feecf = t397;
    *(uint8_t*)0x7fff001feece = t398;
    *(uint8_t*)0x7fff001feecd = t399;
    *(uint8_t*)0x7fff001feecc = t400;
    *(uint8_t*)0x7fff001feecb = t401;
    *(uint8_t*)0x7fff001feeca = t402;
    *(uint8_t*)0x7fff001feec9 = t403;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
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
    *(uint8_t*)0x7fff001fef97 = t439;
    *(uint8_t*)0x7fff001fef96 = t440;
    *(uint8_t*)0x7fff001fef95 = t441;
    *(uint8_t*)0x7fff001fef94 = t442;
    *(uint8_t*)0x7fff001fef93 = t443;
    *(uint8_t*)0x7fff001fef92 = t444;
    *(uint8_t*)0x7fff001fef91 = t445;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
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

    // 0x1403b31ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412d7a9a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412d7aab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ac51c9: push rbp
    *(uint8_t*)0x7fff001fee37 = t432;
    *(uint8_t*)0x7fff001fee36 = t433;
    *(uint8_t*)0x7fff001fee35 = t434;
    *(uint8_t*)0x7fff001fee34 = t435;
    *(uint8_t*)0x7fff001fee33 = t436;
    *(uint8_t*)0x7fff001fee32 = t437;
    *(uint8_t*)0x7fff001fee31 = t438;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ac51d9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t460;
    *(uint8_t*)0x7fff001fedee = t461;
    *(uint8_t*)0x7fff001feded = t462;
    *(uint8_t*)0x7fff001fedec = t463;
    *(uint8_t*)0x7fff001fedeb = t464;
    *(uint8_t*)0x7fff001fedea = t465;
    *(uint8_t*)0x7fff001fede9 = t466;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x142ac51e5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x142ac51fa: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t467;
    *(uint8_t*)0x7fff001fee1e = t468;
    *(uint8_t*)0x7fff001fee1d = t469;
    *(uint8_t*)0x7fff001fee1c = t470;
    *(uint8_t*)0x7fff001fee1b = t471;
    *(uint8_t*)0x7fff001fee1a = t472;
    *(uint8_t*)0x7fff001fee19 = t473;
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x142ac5213: cmp rax, 2
    *(bytes<0>*)<sym> = t474;

    // 0x142ac5217: mov ecx, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x142ac521a: adc ecx, 0
    *(bytes<0>*)<sym> = t476;

    // 0x142ac5227: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t477;
    *(uint8_t*)0x7fff001fedbe = t478;
    *(uint8_t*)0x7fff001fedbd = t479;
    *(uint8_t*)0x7fff001fedbc = t480;
    *(uint8_t*)0x7fff001fedbb = t481;
    *(uint8_t*)0x7fff001fedba = t482;
    *(uint8_t*)0x7fff001fedb9 = t483;
    *(uint64_t*)0x7fff001fedb8 = v2880;

    // 0x142ac523f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4701dde6b71ecf6f;

    // 0x142ac5245: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2919;

    // 0x142ac5258: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4701dde6b71ecf70;

    // 0x142ac5268: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2953;

    // 0x142ac5279: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x76;
    *(uint8_t*)0x7fff001feda6 = 0x41;
    *(uint8_t*)0x7fff001feda5 = 0x80;
    *(uint8_t*)0x7fff001feda4 = 0x42;
    *(uint8_t*)0x7fff001feda3 = 0xeb;
    *(uint8_t*)0x7fff001feda2 = 0xd2;
    *(uint8_t*)0x7fff001feda1 = 0xdf;
    *(uint64_t*)0x7fff001feda0 = v2900;

    // 0x142ac529e: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2949;

    // 0x142ac52a9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x22;
    *(uint8_t*)0x7fff001fed36 = 0xd0;
    *(uint8_t*)0x7fff001fed35 = 0xfd;
    *(uint8_t*)0x7fff001fed34 = 0x9e;
    *(uint8_t*)0x7fff001fed33 = 0x5b;
    *(uint8_t*)0x7fff001fed32 = 0x56;
    *(uint8_t*)0x7fff001fed31 = 0x9e;
    *(uint64_t*)0x7fff001fed30 = v3035;

    // 0x142ac52b5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t484;
    *(uint8_t*)0x7fff001fed86 = t485;
    *(uint8_t*)0x7fff001fed85 = t486;
    *(uint8_t*)0x7fff001fed84 = t487;
    *(uint8_t*)0x7fff001fed83 = t488;
    *(uint8_t*)0x7fff001fed82 = t489;
    *(uint8_t*)0x7fff001fed81 = t490;
    *(uint64_t*)0x7fff001fed80 = v3048;

    // 0x142ac52c1: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3061;

    // 0x142ac52d2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t491;
    *(uint8_t*)0x7fff001fed4e = t492;
    *(uint8_t*)0x7fff001fed4d = t493;
    *(uint8_t*)0x7fff001fed4c = t494;
    *(uint8_t*)0x7fff001fed4b = t495;
    *(uint8_t*)0x7fff001fed4a = t496;
    *(uint8_t*)0x7fff001fed49 = t497;
    *(uint64_t*)0x7fff001fed48 = v3076;

    // 0x142ac52e1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3089;

    // 0x142ac52f0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t498;
    *(uint8_t*)0x7fff001fed7e = t499;
    *(uint8_t*)0x7fff001fed7d = t500;
    *(uint8_t*)0x7fff001fed7c = t501;
    *(uint8_t*)0x7fff001fed7b = t502;
    *(uint8_t*)0x7fff001fed7a = t503;
    *(uint8_t*)0x7fff001fed79 = t504;
    *(uint64_t*)0x7fff001fed78 = v3102;

    // 0x142ac52ff: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3115;

    // 0x142ac530b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v3128;

    // 0x142ac5317: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t512;
    *(uint8_t*)0x7fff001fed3e = t513;
    *(uint8_t*)0x7fff001fed3d = t514;
    *(uint8_t*)0x7fff001fed3c = t515;
    *(uint8_t*)0x7fff001fed3b = t516;
    *(uint8_t*)0x7fff001fed3a = t517;
    *(uint8_t*)0x7fff001fed39 = t518;
    *(uint64_t*)0x7fff001fed38 = v3141;

    // 0x142ac5326: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t519;
    *(uint8_t*)0x7fff001fed76 = t520;
    *(uint8_t*)0x7fff001fed75 = t521;
    *(uint8_t*)0x7fff001fed74 = t522;
    *(uint8_t*)0x7fff001fed73 = t523;
    *(uint8_t*)0x7fff001fed72 = t524;
    *(uint8_t*)0x7fff001fed71 = t525;
    *(uint64_t*)0x7fff001fed70 = v3154;

    // 0x142ac5335: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t526;
    *(uint8_t*)0x7fff001fec96 = t527;
    *(uint8_t*)0x7fff001fec95 = t528;
    *(uint8_t*)0x7fff001fec94 = t529;
    *(uint8_t*)0x7fff001fec93 = t530;
    *(uint8_t*)0x7fff001fec92 = t531;
    *(uint8_t*)0x7fff001fec91 = t532;
    *(uint64_t*)0x7fff001fec90 = v3167;

    // 0x142ac5344: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t533;
    *(uint8_t*)0x7fff001fec8e = t534;
    *(uint8_t*)0x7fff001fec8d = t535;
    *(uint8_t*)0x7fff001fec8c = t536;
    *(uint8_t*)0x7fff001fec8b = t537;
    *(uint8_t*)0x7fff001fec8a = t538;
    *(uint8_t*)0x7fff001fec89 = t539;
    *(uint64_t*)0x7fff001fec88 = v3180;

    // 0x142ac5353: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3193;

    // 0x142ac5362: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3206;

    // 0x142ac5371: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t540;
    *(uint8_t*)0x7fff001fed6e = t541;
    *(uint8_t*)0x7fff001fed6d = t542;
    *(uint8_t*)0x7fff001fed6c = t543;
    *(uint8_t*)0x7fff001fed6b = t544;
    *(uint8_t*)0x7fff001fed6a = t545;
    *(uint8_t*)0x7fff001fed69 = t546;
    *(uint64_t*)0x7fff001fed68 = v3219;

    // 0x142ac53ef: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3363;

    // 0x142ac5425: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3325;

    // 0x142ac543b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3461;

    // 0x142ac5485: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac548c: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3572;

    // 0x142ac54a1: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3238;

    // 0x142ac54c3: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3638;

    // 0x142ac5522: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3742;

    // 0x142ac552f: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x4f;
    *(uint8_t*)0x7fff001fedce = 0x50;
    *(uint8_t*)0x7fff001fedcd = 0x44;
    *(uint8_t*)0x7fff001fedcc = 0x3a;
    *(uint64_t*)0x7fff001fedc8 = v3769;

    // 0x142ac5537: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3788;

    // 0x142ac5545: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3803;

    // 0x142ac5569: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t547;
    *(uint8_t*)0x7fff001fede6 = t548;
    *(uint8_t*)0x7fff001fede5 = t549;
    *(uint8_t*)0x7fff001fede4 = t550;
    *(uint8_t*)0x7fff001fede3 = t551;
    *(uint8_t*)0x7fff001fede2 = t552;
    *(uint8_t*)0x7fff001fede1 = t553;
    *(uint64_t*)0x7fff001fede0 = v3074;

    // 0x142ac5589: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x142ac5590: mov eax, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x142ac5592: sub eax, edi
    *(bytes<0>*)<sym> = t555;

    // 0x142ac5594: add eax, 0xffffd25a
    *(bytes<0>*)<sym> = t556;

    // 0x142ac5599: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t557;
    *(uint8_t*)0x7fff001fedde = t558;
    *(uint8_t*)0x7fff001feddd = t559;
    *(uint8_t*)0x7fff001feddc = t560;
    *(uint8_t*)0x7fff001feddb = t561;
    *(uint8_t*)0x7fff001fedda = t562;
    *(uint8_t*)0x7fff001fedd9 = t563;
    *(uint64_t*)0x7fff001fedd8 = v3927;

    // 0x142ac55bb: cmp rax, rdi
    *(bytes<0>*)<sym> = t564;

    // 0x142ac55d9: cmp rax, 1
    *(bytes<0>*)<sym> = t565;

    // 0x142ac55dd: mov r9d, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x142ac55e0: sbb r9d, -1
    *(bytes<0>*)<sym> = t566;

    // 0x142ac55ed: cmp rax, rdi
    *(bytes<0>*)<sym> = t567;

    // 0x142ac55f0: adc esi, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x142ac55f3: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x3fffffffffd;

    // 0x142ac55f7: adc esi, -1
    *(bytes<0>*)<sym> = t569;

    // 0x142ac55fa: sub esi, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x142ac5607: cmp rdx, rax
    *(bytes<0>*)<sym> = t571;

    // 0x142ac560c: adc ecx, 0
    *(bytes<0>*)<sym> = t572;

    // 0x142ac560f: shr ecx, 0x15
    *(bytes<0>*)<sym> = t573;

    // 0x142ac5612: and ecx, 1
    *(bytes<0>*)<sym> = t574;

    // 0x142ac5615: cmp r14, r8
    *(bytes<0>*)<sym> = t575;

    // 0x142ac5618: adc r11d, 0
    *(bytes<0>*)<sym> = t576;

    // 0x142ac561c: cmp r8, 1
    *(bytes<0>*)<sym> = t577;

    // 0x142ac5620: adc r11d, -1
    *(bytes<0>*)<sym> = t578;

    // 0x142ac5624: sub r11d, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x142ac5627: cmp r15, r14
    *(bytes<0>*)<sym> = t580;

    // 0x142ac562a: adc r11d, r13d
    *(bytes<0>*)<sym> = t581;

    // 0x142ac562d: shr r11d, 0x15
    *(bytes<0>*)<sym> = t582;

    // 0x142ac5631: and r11d, 1
    *(bytes<0>*)<sym> = t583;

    // 0x142ac5737: movzx ecx, r11b
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x142ac573f: imul edx, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x142ac5746: add eax, edx
    *(bytes<0>*)<sym> = t587;

    // 0x142ac5748: add eax, 0x2da6
    *(bytes<0>*)<sym> = t588;

    // 0x142ac5755: mov word ptr [rsi + rdx], ax
    *(uint8_t*)0x7fff001fec51 = t589;
    *(uint16_t*)0x7fff001fec50 = t590;

    // 0x142ac5781: lea edx, [rbx + 4]
    *(bytes<0>*)<sym> = t591;

    // 0x142ac5784: imul edx, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x142ac5787: shr ebx, 0xc
    *(bytes<0>*)<sym> = t593;

    // 0x142ac578a: add ebx, 0xff1
    *(bytes<0>*)<sym> = t594;

    // 0x142ac5790: imul ebx, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x142ac5793: lea ecx, [rdx + 0xffe]
    *(bytes<0>*)<sym> = t596;

    // 0x142ac5799: add edx, 0xffc
    *(bytes<0>*)<sym> = t597;

    // 0x142ac57a4: and edx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x142ac57a6: and ecx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x142ac57d7: cmp dx, cx
    *(bytes<0>*)<sym> = t600;

    // 0x142ac57de: add edi, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x142ac57e0: shl edi, 0xc
    *(bytes<0>*)<sym> = t602;

    // 0x142ac57e3: add ecx, edi
    *(bytes<0>*)<sym> = t603;

    // 0x142ac57e5: add ecx, 0xfffff000
    *(bytes<0>*)<sym> = t604;

    // 0x142ac57eb: mov word ptr [rsi + rax], cx
    *(uint8_t*)0x7fff001fec51 = t605;
    *(uint16_t*)0x7fff001fec50 = t606;

    // 0x142ac5821: mov qword ptr [rax + rcx], r12
    *(uint8_t*)0x7fff001fec57 = t607;
    *(uint8_t*)0x7fff001fec56 = t608;
    *(uint8_t*)0x7fff001fec55 = t609;
    *(uint8_t*)0x7fff001fec54 = t610;
    *(uint8_t*)0x7fff001fec53 = t611;
    *(uint8_t*)0x7fff001fec52 = t612;
    *(uint8_t*)0x7fff001fec51 = t613;
    *(uint64_t*)0x7fff001fec50 = v4840;

    // 0x142ac5832: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xd;
    *(uint8_t*)0x7fff001fecb6 = 0xa2;
    *(uint8_t*)0x7fff001fecb5 = 0x6f;
    *(uint8_t*)0x7fff001fecb4 = 0x7;
    *(uint8_t*)0x7fff001fecb3 = 0x60;
    *(uint8_t*)0x7fff001fecb2 = 0x6b;
    *(uint8_t*)0x7fff001fecb1 = 0xd2;
    *(uint64_t*)0x7fff001fecb0 = v4855;

    // 0x142ac584d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xae;
    *(uint8_t*)0x7fff001fecae = 0xd0;
    *(uint8_t*)0x7fff001fecad = 0xc3;
    *(uint8_t*)0x7fff001fecac = 0xad;
    *(uint8_t*)0x7fff001fecab = 0x61;
    *(uint8_t*)0x7fff001fecaa = 0x25;
    *(uint8_t*)0x7fff001feca9 = 0x26;
    *(uint64_t*)0x7fff001feca8 = v4883;

    // 0x142ac58dd: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fec57 = v4843;
    *(uint8_t*)0x7fff001fec56 = v4844;
    *(uint8_t*)0x7fff001fec55 = v4845;
    *(uint8_t*)0x7fff001fec54 = v4846;
    *(uint8_t*)0x7fff001fec53 = v4956;
    *(uint8_t*)0x7fff001fec52 = v4957;
    *(uint8_t*)0x7fff001fec51 = v4958;
    *(uint64_t*)0x7fff001fec50 = v5015;

    // 0x142ac591e: mov dword ptr [rax + rcx], edx
    *(uint32_t*)0x7fff001fec50 = 0x76f348fc;

    // 0x142ac5953: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fec57 = t614;
    *(uint8_t*)0x7fff001fec56 = t615;
    *(uint8_t*)0x7fff001fec55 = t616;
    *(uint8_t*)0x7fff001fec54 = t617;
    *(uint8_t*)0x7fff001fec53 = t618;
    *(uint8_t*)0x7fff001fec52 = t619;
    *(uint8_t*)0x7fff001fec51 = t620;
    *(uint64_t*)0x7fff001fec50 = v5211;

    // 0x142ac5969: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5233;

    // 0x142ac5997: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x13;
    *(uint8_t*)0x7fff001fecce = 0xf5;
    *(uint8_t*)0x7fff001feccd = 0x47;
    *(uint8_t*)0x7fff001feccc = 0xe7;
    *(uint8_t*)0x7fff001feccb = 0xb8;
    *(uint8_t*)0x7fff001fecca = 0x4f;
    *(uint8_t*)0x7fff001fecc9 = 0xb;
    *(uint64_t*)0x7fff001fecc8 = v5288;

    // 0x142ac59ad: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0xd3;
    *(uint8_t*)0x7fff001fecc6 = 0x70;
    *(uint8_t*)0x7fff001fecc5 = 0x44;
    *(uint8_t*)0x7fff001fecc4 = 0x2f;
    *(uint8_t*)0x7fff001fecc3 = 0x91;
    *(uint8_t*)0x7fff001fecc2 = 0xc;
    *(uint8_t*)0x7fff001fecc1 = 0xc9;
    *(uint64_t*)0x7fff001fecc0 = v5315;

    // 0x142ac59b8: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v5334;

    // 0x142ac59cd: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint8_t*)0x7fff001fec58 = 0xff;
    *(uint8_t*)0x7fff001fec57 = 0xd3;
    *(uint8_t*)0x7fff001fec56 = 0x70;
    *(uint8_t*)0x7fff001fec55 = 0x44;
    *(uint8_t*)0x7fff001fec54 = 0x2f;
    *(uint8_t*)0x7fff001fec53 = 0x91;
    *(uint8_t*)0x7fff001fec52 = 0xc;
    *(uint8_t*)0x7fff001fec51 = 0xc9;
    *(uint128_t*)0x7fff001fec50 = 0xffffffffffffffffd370442f910cc9b4;

    // 0x142ac5a85: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xce;
    *(uint8_t*)0x7fff001fecf6 = 0xf0;
    *(uint8_t*)0x7fff001fecf5 = 0x3c;
    *(uint8_t*)0x7fff001fecf4 = 0x4d;
    *(uint8_t*)0x7fff001fecf3 = 0xad;
    *(uint8_t*)0x7fff001fecf2 = 0x30;
    *(uint8_t*)0x7fff001fecf1 = 0x91;
    *(uint64_t*)0x7fff001fecf0 = v5558;

    // 0x142ac5a90: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x31;
    *(uint8_t*)0x7fff001fecfe = 0x10;
    *(uint8_t*)0x7fff001fecfd = 0x43;
    *(uint8_t*)0x7fff001fecfc = 0xb1;
    *(uint8_t*)0x7fff001fecfb = 0x52;
    *(uint8_t*)0x7fff001fecfa = 0xef;
    *(uint8_t*)0x7fff001fecf9 = 0x5a;
    *(uint64_t*)0x7fff001fecf8 = v5577;

    // 0x142ac5aa4: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v5606;

    // 0x142ac5ab5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfa715e1baae2348d;

    // 0x142ac5ab8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x142ac5ac9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfa715e1baae2348e;

    // 0x142ac5b4f: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x8;
    *(uint8_t*)0x7fff001fece9 = 0xfa;
    *(uint64_t*)0x7fff001fece8 = v5784;

    // 0x142ac5bca: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5658;

    // 0x142ac5bce: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5933;

    // 0x142ac5be9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xb4;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x8c;
    *(uint8_t*)0x7fff001fed0c = 0xe3;
    *(uint8_t*)0x7fff001fed0b = 0xb0;
    *(uint8_t*)0x7fff001fed0a = 0x85;
    *(uint8_t*)0x7fff001fed09 = 0xd6;
    *(uint64_t*)0x7fff001fed08 = v5972;

    // 0x142ac5bf4: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142ac5c36: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x46;
    *(uint8_t*)0x7fff001fed16 = 0x46;
    *(uint8_t*)0x7fff001fed15 = 0xc2;
    *(uint8_t*)0x7fff001fed14 = 0xcf;
    *(uint8_t*)0x7fff001fed13 = 0x5;
    *(uint8_t*)0x7fff001fed12 = 0x6f;
    *(uint8_t*)0x7fff001fed11 = 0x39;
    *(uint64_t*)0x7fff001fed10 = v6063;

    // 0x142ac5c43: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6081;

    // 0x142ac5c5a: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5445;

    // 0x142ac5c95: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x18;
    *(uint8_t*)0x7fff001fed1e = 0xc0;
    *(uint8_t*)0x7fff001fed1d = 0x2d;
    *(uint8_t*)0x7fff001fed1c = 0x99;
    *(uint8_t*)0x7fff001fed1b = 0xde;
    *(uint8_t*)0x7fff001fed1a = 0xe7;
    *(uint8_t*)0x7fff001fed19 = 0x5e;
    *(uint64_t*)0x7fff001fed18 = v6185;

    // 0x142ac5ca2: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x142ac5cd7: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0xad;
    *(uint8_t*)0x7fff001fecde = 0xf0;
    *(uint8_t*)0x7fff001fecdd = 0xa0;
    *(uint8_t*)0x7fff001fecdc = 0x6e;
    *(uint8_t*)0x7fff001fecdb = 0x94;
    *(uint8_t*)0x7fff001fecda = 0xe3;
    *(uint8_t*)0x7fff001fecd9 = 0x4c;
    *(uint64_t*)0x7fff001fecd8 = v6265;

    // 0x142ac5cf7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6305;

    // 0x142ac5d63: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6441;

    // 0x142ac5d85: cmp rdi, rcx
    *(bytes<0>*)<sym> = t621;

    // 0x142ac5d8b: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t622;
    *(uint8_t*)0x7fff001fee2d = t622;

    // 0x142ac5dc7: cmp r9, rcx
    *(bytes<0>*)<sym> = t623;

    // 0x142ac5dce: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t624;
    *(uint8_t*)0x7fff001fee2e = t624;

    // 0x142ac5e0b: cmp r9, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x142ac5e12: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t626;
    *(uint8_t*)0x7fff001fee2f = t626;

    // 0x142ac5e58: mov eax, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x142ac5e60: movzx eax, al
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x142ac5e63: and eax, r11d
    *(bytes<0>*)<sym> = t630;

    // 0x142ac5e66: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t631;
    *(uint8_t*)0x7fff001fee16 = t632;
    *(uint8_t*)0x7fff001fee15 = t633;
    *(uint8_t*)0x7fff001fee14 = t634;
    *(uint8_t*)0x7fff001fee13 = t635;
    *(uint8_t*)0x7fff001fee12 = t636;
    *(uint8_t*)0x7fff001fee11 = t637;
    *(uint64_t*)0x7fff001fee10 = v6750;

    // 0x142ac5e92: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6813;

    // 0x142ac5fa1: mov r15d, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x142ac5fa4: shr r15d, 0x1f
    *(bytes<0>*)<sym> = t639;

    // 0x142ac5fa8: mov dword ptr [rbp - 0x68], r15d
    *(uint8_t*)0x7fff001fedcb = t640;
    *(uint8_t*)0x7fff001fedca = t641;
    *(uint8_t*)0x7fff001fedc9 = t642;
    *(uint32_t*)0x7fff001fedc8 = v7124;

    // 0x142ac5fba: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7150;

    // 0x142ac5ffe: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t643;
    *(uint8_t*)0x7fff001fed26 = t644;
    *(uint8_t*)0x7fff001fed25 = t645;
    *(uint8_t*)0x7fff001fed24 = t646;
    *(uint8_t*)0x7fff001fed23 = t647;
    *(uint8_t*)0x7fff001fed22 = t648;
    *(uint8_t*)0x7fff001fed21 = t649;
    *(uint64_t*)0x7fff001fed20 = v7242;

    // 0x142ac6027: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7312;

    // 0x142ac6035: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t650;
    *(uint8_t*)0x7fff001fed2e = t651;
    *(uint8_t*)0x7fff001fed2d = t652;
    *(uint8_t*)0x7fff001fed2c = t653;
    *(uint8_t*)0x7fff001fed2b = t654;
    *(uint8_t*)0x7fff001fed2a = t655;
    *(uint8_t*)0x7fff001fed29 = t656;
    *(uint64_t*)0x7fff001fed28 = v7334;

    // 0x142ac612c: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac6132: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x1355c43;

    // 0x142ac6174: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ac617e: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x20bea63;

    // 0x142ac61bf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t657;
    *(uint8_t*)0x7fff001fedee = t658;
    *(uint8_t*)0x7fff001feded = t659;
    *(uint8_t*)0x7fff001fedec = t660;
    *(uint8_t*)0x7fff001fedeb = t661;
    *(uint8_t*)0x7fff001fedea = t662;
    *(uint8_t*)0x7fff001fede9 = t663;
    *(uint64_t*)0x7fff001fede8 = v7917;

    // 0x142ac61d7: mov r9d, r13d
    *(bytes<0>*)<sym> = t664;

    // 0x142ac61da: and r9d, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x142ac61dd: lea edx, [r13 + 0x3ffffffe]
    *(bytes<0>*)<sym> = t666;

    // 0x142ac61e4: and edx, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x142ac61ed: mov r14d, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x142ac61f0: and r14d, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x142ac61f5: cmp r9d, edx
    *(bytes<0>*)<sym> = t670;

    // 0x142ac61fc: add r11d, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x142ac61ff: add r11d, esi
    *(bytes<0>*)<sym> = t672;

    // 0x142ac6202: and ebx, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x142ac6213: cmp r14d, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x142ac622f: movzx edx, sil
    *(bytes<0>*)<sym> = t675;
    *(bytes<0>*)<sym> = t676;

    // 0x142ac627a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8197;

    // 0x142ac6285: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t677;
    *(uint8_t*)0x7fff001fedee = t678;
    *(uint8_t*)0x7fff001feded = t679;
    *(uint8_t*)0x7fff001fedec = t680;
    *(uint8_t*)0x7fff001fedeb = t681;
    *(uint8_t*)0x7fff001fedea = t682;
    *(uint8_t*)0x7fff001fede9 = t683;
    *(uint64_t*)0x7fff001fede8 = v8219;

    // 0x142ac6339: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8411;

    // 0x142ac6344: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t684;
    *(uint8_t*)0x7fff001fedae = t685;
    *(uint8_t*)0x7fff001fedad = t686;
    *(uint8_t*)0x7fff001fedac = t687;
    *(uint8_t*)0x7fff001fedab = t688;
    *(uint8_t*)0x7fff001fedaa = t689;
    *(uint8_t*)0x7fff001feda9 = t690;
    *(uint64_t*)0x7fff001feda8 = v8433;

    // 0x142ac636c: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t691;
    *(uint8_t*)0x7fff001fedb6 = t692;
    *(uint8_t*)0x7fff001fedb5 = t693;
    *(uint8_t*)0x7fff001fedb4 = t694;
    *(uint8_t*)0x7fff001fedb3 = t635;
    *(uint8_t*)0x7fff001fedb2 = t636;
    *(uint8_t*)0x7fff001fedb1 = t637;
    *(uint64_t*)0x7fff001fedb0 = v8348;

    // 0x142ac6373: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t695;
    *(uint8_t*)0x7fff001fed86 = t696;
    *(uint8_t*)0x7fff001fed85 = t697;
    *(uint8_t*)0x7fff001fed84 = t698;
    *(uint8_t*)0x7fff001fed83 = t699;
    *(uint8_t*)0x7fff001fed82 = t700;
    *(uint8_t*)0x7fff001fed81 = t701;
    *(uint64_t*)0x7fff001fed80 = v8523;

    // 0x142ac63a2: movzx edi, bl
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x142ac63bc: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t704;
    *(uint8_t*)0x7fff001fede6 = t705;
    *(uint8_t*)0x7fff001fede5 = t706;
    *(uint8_t*)0x7fff001fede4 = t707;
    *(uint8_t*)0x7fff001fede3 = t708;
    *(uint8_t*)0x7fff001fede2 = t709;
    *(uint8_t*)0x7fff001fede1 = t710;
    *(uint64_t*)0x7fff001fede0 = v8612;

    // 0x142ac63f9: or ebx, r14d
    *(bytes<0>*)<sym> = t711;

    // 0x142ac63fc: cmp rdi, rdx
    *(bytes<0>*)<sym> = t712;

    // 0x142ac63ff: adc r13d, r14d
    *(bytes<0>*)<sym> = t713;

    // 0x142ac6405: cmp rdi, rsi
    *(bytes<0>*)<sym> = t714;

    // 0x142ac6408: sbb r13d, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x142ac6439: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t716;
    *(uint8_t*)0x7fff001fed7e = t717;
    *(uint8_t*)0x7fff001fed7d = t718;
    *(uint8_t*)0x7fff001fed7c = t719;
    *(uint8_t*)0x7fff001fed7b = t720;
    *(uint8_t*)0x7fff001fed7a = t721;
    *(uint8_t*)0x7fff001fed79 = t722;
    *(uint64_t*)0x7fff001fed78 = v8806;

    // 0x142ac6455: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t723;
    *(uint8_t*)0x7fff001fee16 = t724;
    *(uint8_t*)0x7fff001fee15 = t725;
    *(uint8_t*)0x7fff001fee14 = t726;
    *(uint8_t*)0x7fff001fee13 = t727;
    *(uint8_t*)0x7fff001fee12 = t728;
    *(uint8_t*)0x7fff001fee11 = t729;
    *(uint64_t*)0x7fff001fee10 = v8836;

    // 0x142ac6472: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0xd3;
    *(uint8_t*)0x7fff001fee26 = 0x70;
    *(uint8_t*)0x7fff001fee25 = 0x44;
    *(uint8_t*)0x7fff001fee24 = 0x2f;
    *(uint8_t*)0x7fff001fee23 = 0x91;
    *(uint8_t*)0x7fff001fee22 = 0xc;
    *(uint8_t*)0x7fff001fee21 = 0xc9;
    *(uint64_t*)0x7fff001fee20 = v8865;

    // 0x142ac647f: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x142ac6502: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9009;

    // 0x142ac6536: movzx eax, cl
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x142ac6547: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t732;
    *(uint8_t*)0x7fff001fed76 = t733;
    *(uint8_t*)0x7fff001fed75 = t734;
    *(uint8_t*)0x7fff001fed74 = t735;
    *(uint8_t*)0x7fff001fed73 = t736;
    *(uint8_t*)0x7fff001fed72 = t737;
    *(uint8_t*)0x7fff001fed71 = t738;
    *(uint64_t*)0x7fff001fed70 = v9085;

    // 0x142ac6595: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v9145;

    // 0x142ac65a5: mov r8d, eax
    *(bytes<0>*)<sym> = t739;

    // 0x142ac65c6: movzx ecx, al
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x142ac65c9: and ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t742;

    // 0x142ac6610: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t743;
    *(uint8_t*)0x7fff001fed6e = t744;
    *(uint8_t*)0x7fff001fed6d = t745;
    *(uint8_t*)0x7fff001fed6c = t746;
    *(uint8_t*)0x7fff001fed6b = t747;
    *(uint8_t*)0x7fff001fed6a = t748;
    *(uint8_t*)0x7fff001fed69 = t749;
    *(uint64_t*)0x7fff001fed68 = v9312;

    // 0x142ac661f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9333;

    // 0x142ac662f: mov ecx, r9d
    *(bytes<0>*)<sym> = t750;

    // 0x142ac6632: and ecx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x142ac6634: add ecx, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x142ac6636: lea esi, [r9 + rax]
    *(bytes<0>*)<sym> = t753;

    // 0x142ac663f: and esi, edx
    *(bytes<0>*)<sym> = t754;

    // 0x142ac6641: neg ecx
    *(bytes<0>*)<sym> = t755;

    // 0x142ac6643: add ecx, r9d
    *(bytes<0>*)<sym> = t756;

    // 0x142ac6646: add ecx, 0x139b12f
    *(bytes<0>*)<sym> = t757;

    // 0x142ac664c: and ecx, edx
    *(bytes<0>*)<sym> = t758;

    // 0x142ac6662: and r12d, 0x257001c
    *(bytes<0>*)<sym> = t759;

    // 0x142ac666b: cmp esi, eax
    *(bytes<0>*)<sym> = t760;

    // 0x142ac6673: cmp ecx, esi
    *(bytes<0>*)<sym> = t761;

    // 0x142ac6679: add edi, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x142ac6680: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t763;

    // 0x142ac6687: and esi, r10d
    *(bytes<0>*)<sym> = t764;

    // 0x142ac668a: sub r8d, r12d
    *(bytes<0>*)<sym> = t765;

    // 0x142ac668d: sub r8d, r13d
    *(bytes<0>*)<sym> = t766;

    // 0x142ac6690: and r10d, r8d
    *(bytes<0>*)<sym> = t767;

    // 0x142ac66a5: and r9d, 0xd20
    *(bytes<0>*)<sym> = t768;

    // 0x142ac66ae: cmp esi, eax
    *(bytes<0>*)<sym> = t769;

    // 0x142ac66b5: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t770;

    // 0x142ac66be: and eax, ebx
    *(bytes<0>*)<sym> = t771;

    // 0x142ac66c0: or eax, edx
    *(bytes<0>*)<sym> = t772;

    // 0x142ac66c2: or r12d, r13d
    *(bytes<0>*)<sym> = t773;

    // 0x142ac66c5: neg r12d
    *(bytes<0>*)<sym> = t774;

    // 0x142ac66ca: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t775;

    // 0x142ac66d4: and edx, r13d
    *(bytes<0>*)<sym> = t776;

    // 0x142ac66d9: cmp r10d, esi
    *(bytes<0>*)<sym> = t777;

    // 0x142ac66ea: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t778;
    *(uint8_t*)0x7fff001fee46 = t779;
    *(uint8_t*)0x7fff001fee45 = t780;
    *(uint8_t*)0x7fff001fee44 = t781;
    *(uint8_t*)0x7fff001fee43 = t782;
    *(uint8_t*)0x7fff001fee42 = t783;
    *(uint8_t*)0x7fff001fee41 = t784;
    *(uint64_t*)0x7fff001fee40 = v9677;

    // 0x142ac66f2: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t785;
    *(uint8_t*)0x7fff001fee4e = t786;
    *(uint8_t*)0x7fff001fee4d = t787;
    *(uint8_t*)0x7fff001fee4c = t788;
    *(uint8_t*)0x7fff001fee4b = t789;
    *(uint8_t*)0x7fff001fee4a = t790;
    *(uint8_t*)0x7fff001fee49 = t791;
    *(uint64_t*)0x7fff001fee48 = v9690;

    // 0x142ac66fe: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t792;
    *(uint8_t*)0x7fff001fee76 = t793;
    *(uint8_t*)0x7fff001fee75 = t794;
    *(uint8_t*)0x7fff001fee74 = t795;
    *(uint8_t*)0x7fff001fee73 = t796;
    *(uint8_t*)0x7fff001fee72 = t797;
    *(uint8_t*)0x7fff001fee71 = t798;
    *(uint64_t*)0x7fff001fee70 = v9703;

    // 0x142ac670a: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t799;
    *(uint8_t*)0x7fff001fee8e = t800;
    *(uint8_t*)0x7fff001fee8d = t801;
    *(uint8_t*)0x7fff001fee8c = t802;
    *(uint8_t*)0x7fff001fee8b = t803;
    *(uint8_t*)0x7fff001fee8a = t804;
    *(uint8_t*)0x7fff001fee89 = t805;
    *(uint64_t*)0x7fff001fee88 = v9716;

    // 0x142ac6713: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t806;
    *(uint8_t*)0x7fff001fee96 = t807;
    *(uint8_t*)0x7fff001fee95 = t808;
    *(uint8_t*)0x7fff001fee94 = t809;
    *(uint8_t*)0x7fff001fee93 = t810;
    *(uint8_t*)0x7fff001fee92 = t811;
    *(uint8_t*)0x7fff001fee91 = t812;
    *(uint64_t*)0x7fff001fee90 = v9729;

    // 0x142ac671f: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t813;
    *(uint8_t*)0x7fff001fef2e = t814;
    *(uint8_t*)0x7fff001fef2d = t815;
    *(uint8_t*)0x7fff001fef2c = t816;
    *(uint8_t*)0x7fff001fef2b = t817;
    *(uint8_t*)0x7fff001fef2a = t818;
    *(uint8_t*)0x7fff001fef29 = t819;
    *(uint64_t*)0x7fff001fef28 = v9742;

    // 0x142ac672b: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9755;

    // 0x142ac6733: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t820;
    *(uint8_t*)0x7fff001fef46 = t821;
    *(uint8_t*)0x7fff001fef45 = t822;
    *(uint8_t*)0x7fff001fef44 = t823;
    *(uint8_t*)0x7fff001fef43 = t824;
    *(uint8_t*)0x7fff001fef42 = t825;
    *(uint8_t*)0x7fff001fef41 = t826;
    *(uint64_t*)0x7fff001fef40 = v9060;

    // 0x142ac6742: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t827;
    *(uint8_t*)0x7fff001fef66 = t828;
    *(uint8_t*)0x7fff001fef65 = t829;
    *(uint8_t*)0x7fff001fef64 = t830;
    *(uint8_t*)0x7fff001fef63 = t831;
    *(uint8_t*)0x7fff001fef62 = t832;
    *(uint8_t*)0x7fff001fef61 = t833;
    *(uint64_t*)0x7fff001fef60 = v9779;

    // 0x142ac674a: mov qword ptr [r12 + 0x160], r15
    *(uint8_t*)0x7fff001fefa7 = t834;
    *(uint8_t*)0x7fff001fefa6 = t835;
    *(uint8_t*)0x7fff001fefa5 = t836;
    *(uint8_t*)0x7fff001fefa4 = t837;
    *(uint8_t*)0x7fff001fefa3 = t838;
    *(uint8_t*)0x7fff001fefa2 = t839;
    *(uint8_t*)0x7fff001fefa1 = t840;
    *(uint64_t*)0x7fff001fefa0 = v9294;

    // 0x142ac6756: mov qword ptr [r12 + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = t841;
    *(uint8_t*)0x7fff001fefae = t842;
    *(uint8_t*)0x7fff001fefad = t843;
    *(uint8_t*)0x7fff001fefac = t844;
    *(uint8_t*)0x7fff001fefab = t845;
    *(uint8_t*)0x7fff001fefaa = t846;
    *(uint8_t*)0x7fff001fefa9 = t847;
    *(uint64_t*)0x7fff001fefa8 = v9302;

    // 0x142ac675e: or edi, edx
    *(bytes<0>*)<sym> = t848;

    // 0x142ac6760: or edi, r9d
    *(bytes<0>*)<sym> = t849;

    // 0x142ac6763: add eax, r8d
    *(bytes<0>*)<sym> = t850;

    // 0x142ac6766: sub eax, edi
    *(bytes<0>*)<sym> = t851;

    // 0x142ac6775: add eax, 0xe90
    *(bytes<0>*)<sym> = t852;

    // 0x142ac67af: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t853;
    *(uint8_t*)0x7fff001fefb6 = t854;
    *(uint8_t*)0x7fff001fefb5 = t855;
    *(uint8_t*)0x7fff001fefb4 = t856;
    *(uint8_t*)0x7fff001fefb3 = t857;
    *(uint8_t*)0x7fff001fefb2 = t858;
    *(uint8_t*)0x7fff001fefb1 = t859;
    *(uint64_t*)0x7fff001fefb0 = v9944;

    // 0x142ac683d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10088;

    // 0x142ac6852: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10109;

    // 0x1403a7966: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1403a796b;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t860;

    // 0x1403a7973: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7977;

    // 0x14008fa8c: push r14
    *(uint8_t*)0x7fff001feff7 = t861;
    *(uint8_t*)0x7fff001feff6 = t862;
    *(uint8_t*)0x7fff001feff5 = t863;
    *(uint8_t*)0x7fff001feff4 = t864;
    *(uint8_t*)0x7fff001feff3 = t865;
    *(uint8_t*)0x7fff001feff2 = t866;
    *(uint8_t*)0x7fff001feff1 = t867;
    *(uint64_t*)0x7fff001feff0 = v10340;

    // 0x14008fa8e: push rsi
    *(uint8_t*)0x7fff001fefef = t868;
    *(uint8_t*)0x7fff001fefee = t869;
    *(uint8_t*)0x7fff001fefed = t870;
    *(uint8_t*)0x7fff001fefec = t871;
    *(uint8_t*)0x7fff001fefeb = t872;
    *(uint8_t*)0x7fff001fefea = t873;
    *(uint8_t*)0x7fff001fefe9 = t874;
    *(uint64_t*)0x7fff001fefe8 = v10348;

    // 0x14008fa8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t875;
    *(uint8_t*)0x7fff001fefe6 = t876;
    *(uint8_t*)0x7fff001fefe5 = t877;
    *(uint8_t*)0x7fff001fefe4 = t878;
    *(uint8_t*)0x7fff001fefe3 = t879;
    *(uint8_t*)0x7fff001fefe2 = t880;
    *(uint8_t*)0x7fff001fefe1 = t881;
    *(uint64_t*)0x7fff001fefe0 = v10380;

    // 0x14008fa90: push rbx
    *(uint8_t*)0x7fff001fefdf = t882;
    *(uint8_t*)0x7fff001fefde = t883;
    *(uint8_t*)0x7fff001fefdd = t884;
    *(uint8_t*)0x7fff001fefdc = t885;
    *(uint8_t*)0x7fff001fefdb = t886;
    *(uint8_t*)0x7fff001fefda = t887;
    *(uint8_t*)0x7fff001fefd9 = t888;
    *(uint64_t*)0x7fff001fefd8 = v10378;

    // 0x14008fad1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff067 = t889;
    *(uint8_t*)0x7fff001ff066 = t890;
    *(uint8_t*)0x7fff001ff065 = t891;
    *(uint8_t*)0x7fff001ff064 = t892;
    *(uint8_t*)0x7fff001ff063 = t893;
    *(uint8_t*)0x7fff001ff062 = t894;
    *(uint8_t*)0x7fff001ff061 = t895;
    *(uint64_t*)0x7fff001ff060 = v10465;

    // 0x14008fb0c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fb0e;

    // 0xcd11c4aa6c05258: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t896;
    *(uint8_t*)0xcd11c4aa6c05258 = t896;

    // 0xcd11c4aa6c0525a: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t897;
    *(uint8_t*)0xcd11c4aa6c05258 = t897;

    // 0xcd11c4aa6c0525c: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t898;
    *(uint8_t*)0xcd11c4aa6c05258 = t898;

    // 0xcd11c4aa6c0525e: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t899;
    *(uint8_t*)0xcd11c4aa6c05258 = t899;

    // 0xcd11c4aa6c05260: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t900;
    *(uint8_t*)0xcd11c4aa6c05258 = t900;

    // 0xcd11c4aa6c05262: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t901;
    *(uint8_t*)0xcd11c4aa6c05258 = t901;

    // 0xcd11c4aa6c05264: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t902;
    *(uint8_t*)0xcd11c4aa6c05258 = t902;

    // 0xcd11c4aa6c05266: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t903;
    *(uint8_t*)0xcd11c4aa6c05258 = t903;

    // 0xcd11c4aa6c05268: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t904;
    *(uint8_t*)0xcd11c4aa6c05258 = t904;

    // 0xcd11c4aa6c0526a: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t905;
    *(uint8_t*)0xcd11c4aa6c05258 = t905;

    // 0xcd11c4aa6c0526c: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t906;
    *(uint8_t*)0xcd11c4aa6c05258 = t906;

    // 0xcd11c4aa6c0526e: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t907;
    *(uint8_t*)0xcd11c4aa6c05258 = t907;

    // 0xcd11c4aa6c05270: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t908;
    *(uint8_t*)0xcd11c4aa6c05258 = t908;

    // 0xcd11c4aa6c05272: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t909;
    *(uint8_t*)0xcd11c4aa6c05258 = t909;

    // 0xcd11c4aa6c05274: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t910;
    *(uint8_t*)0xcd11c4aa6c05258 = t910;

    // 0xcd11c4aa6c05276: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t911;
    *(uint8_t*)0xcd11c4aa6c05258 = t911;

    // 0xcd11c4aa6c05278: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t912;
    *(uint8_t*)0xcd11c4aa6c05258 = t912;

    // 0xcd11c4aa6c0527a: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t913;
    *(uint8_t*)0xcd11c4aa6c05258 = t913;

    // 0xcd11c4aa6c0527c: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t914;
    *(uint8_t*)0xcd11c4aa6c05258 = t914;

    // 0xcd11c4aa6c0527e: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t915;
    *(uint8_t*)0xcd11c4aa6c05258 = t915;

    // 0xcd11c4aa6c05280: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t916;
    *(uint8_t*)0xcd11c4aa6c05258 = t916;

    // 0xcd11c4aa6c05282: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t917;
    *(uint8_t*)0xcd11c4aa6c05258 = t917;

    // 0xcd11c4aa6c05284: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t918;
    *(uint8_t*)0xcd11c4aa6c05258 = t918;

    // 0xcd11c4aa6c05286: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t919;
    *(uint8_t*)0xcd11c4aa6c05258 = t919;

    // 0xcd11c4aa6c05288: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t920;
    *(uint8_t*)0xcd11c4aa6c05258 = t920;

    // 0xcd11c4aa6c0528a: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t921;
    *(uint8_t*)0xcd11c4aa6c05258 = t921;

    // 0xcd11c4aa6c0528c: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t922;
    *(uint8_t*)0xcd11c4aa6c05258 = t922;

    // 0xcd11c4aa6c0528e: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t923;
    *(uint8_t*)0xcd11c4aa6c05258 = t923;

    // 0xcd11c4aa6c05290: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t924;
    *(uint8_t*)0xcd11c4aa6c05258 = t924;

    // 0xcd11c4aa6c05292: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t925;
    *(uint8_t*)0xcd11c4aa6c05258 = t925;

    // 0xcd11c4aa6c05294: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t926;
    *(uint8_t*)0xcd11c4aa6c05258 = t926;

    // 0xcd11c4aa6c05296: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t927;
    *(uint8_t*)0xcd11c4aa6c05258 = t927;

    // 0xcd11c4aa6c05298: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t928;
    *(uint8_t*)0xcd11c4aa6c05258 = t928;

    // 0xcd11c4aa6c0529a: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t929;
    *(uint8_t*)0xcd11c4aa6c05258 = t929;

    // 0xcd11c4aa6c0529c: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t930;
    *(uint8_t*)0xcd11c4aa6c05258 = t930;

    // 0xcd11c4aa6c0529e: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t931;
    *(uint8_t*)0xcd11c4aa6c05258 = t931;

    // 0xcd11c4aa6c052a0: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t932;
    *(uint8_t*)0xcd11c4aa6c05258 = t932;

    // 0xcd11c4aa6c052a2: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t933;
    *(uint8_t*)0xcd11c4aa6c05258 = t933;

    // 0xcd11c4aa6c052a4: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t934;
    *(uint8_t*)0xcd11c4aa6c05258 = t934;

    // 0xcd11c4aa6c052a6: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t935;
    *(uint8_t*)0xcd11c4aa6c05258 = t935;

    // 0xcd11c4aa6c052a8: add byte ptr [rax], al
    *(uint8_t*)0xcd11c4aa6c05258 = t936;
    *(uint8_t*)0xcd11c4aa6c05258 = t936;
```
